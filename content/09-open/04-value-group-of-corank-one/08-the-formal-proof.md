---
title: The formal proof
nodes: []
sources: [Kap42, Kuh-book, KK09, Kuh10, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof

This section describes the Lean proof of Theorem 4.1.1 in the project tamnd/singularity-lean (tracking issue tamnd/singularity-lean#509). The formal proof is not complete, and Target T1 is not proved in Lean. One statement is still open in Lean, the rational case `CaseOneRational` of Case 1 of Theorem 4.4.4 off the values, and the handbook proves it on paper. The irrational case `CaseOneIrrational` is proved in Lean. Lean reduces `CaseOneRational` to two named hypotheses that are not proved: `FrobeniusDescentRational` and `TameRootChange`. Theorem 4.8.1 states Target T1, the Lean form of Theorem 4.1.1. Definition 4.8.2 and Proposition 4.8.3 reduce it to a descent statement. Definition 4.8.4 lists the eight statements B1 to B8, and Theorem 4.8.5 gets the descent statement from them. Propositions 4.8.7 to 4.8.14 and Lemma 4.8.9 prove B1, the fact (M1) of Section 3.55, B2, B3, B4, B7 and B8, with the Lean proofs in full where they are short. Propositions 4.8.16 to 4.8.19 reduce B5 and B6 to six statements. Definition 4.8.20 states these six statements and gives the place where the handbook proves each. Five of them are now proved in Lean. The sixth, `CaseOneDichotomy`, is equivalent to its two cases `CaseOneIrrational` and `CaseOneRational`, and only `CaseOneRational` is open. Theorem 4.8.22 is the assembly, and Remark 4.8.23 says what is left. A table at the end lists each handbook result with its Lean name, its module and its status.

### Conventions

Lean writes valuations multiplicatively, and a smaller value means a nearer point. We translate each Lean statement into the additive valuation $\nu$ of this chapter. So the Lean inequality $w(a) < w(b)$ is $\nu(a) > \nu(b)$ here, and a greatest lower bound in Lean is a supremum here. Each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean. A number like #578 is a pull request of that project. "In main" means that the statement and its proof are in the branch `main` at commit 93e9d2b (after #654 and #656). Release 0.4.112 is the commit 1bc3628, after #644 and before #653.

In Lean, the function field is called $K$, and $k(x)$ is the field of the monomials. This is the field $F$ of Theorem 4.1.2, with $K = k(x)$ there. In this section we keep the Lean names: $K$ is the function field, $\Omega$ is an algebraic closure of $K$, $W$ is the valuation of $\Omega$ that extends the valuation of $K$, and $E^h = h_\Omega(E)$ for a subfield $E \subseteq \Omega$. A henselian monomial base is $B = k(z)^h$, where $z = (z_1, \dots, z_r) \in \Omega^r$ is algebraically independent over $k$ and has free values, that is, $\nu(z_1), \dots, \nu(z_r)$ are linearly independent over $\mathbb{Z}$ (Lean: `HasFreeValues`).

A *coordinate of $L$ over $B$* in Lean (`Singularity.T1DescentAssembly.IsCoordinate`) is an element $\theta$ with $z_1, \dots, z_r, \theta$ algebraically independent over $k$, $L = k(z, \theta)^h$, and $L | B$ immediate (each value and each residue of $L$ is a value and a residue of $B$). The Lean form does not ask for a finite distance. For $g \in B[X]$ and a coordinate $\theta_0$ with $\delta = \sup\nu(\theta_0 - B)$ we write $\beta_j = \nu(g^{[j]}(\theta_0))$, as in Section 4.5. The Lean `endpointWeight` at the index $j$ is the additive $\beta_j + j\delta$.

### The statement and the descent

**Theorem 4.8.1 (Target T1).** Let $p$ be a prime, let $k$ be an algebraically closed field of characteristic $p$, and let $K | k$ be a function field of transcendence degree $r + 1$. Let $V$ be a valuation ring of $K$ that contains $k$, of Krull dimension $1$, with residue field $k$, and with a finitely generated value group of rational rank $r$. Then $V$ has local uniformization on $K$.

Status: this is Theorem 4.1.1 with $n = r + 1$, for local uniformization only. A finitely generated torsion free abelian group of rational rank $r$ is $\mathbb{Z}^r$. The Lean statement does not include the property M of Theorem 4.1.1. Theorem 4.8.1 is not proved in Lean.

Lean: the statement is `Singularity.LocalUniformizationDefectOneFinitelyGenerated p r` in the module `DefectOneFinitelyGenerated`, with the conclusion `HasLocalUniformization k V`. Theorem 4.8.22 proves it from the six statements of Definition 4.8.20. One of them, `CaseOneDichotomy`, is still open in Lean, in the form of its two cases (Remark 4.8.23).

**Definition 4.8.2 (the descent statement).** `T1Descent p r` says: in the setting of Theorem 4.8.1 there are a subfield $E \subseteq K$ and elements $x_1, \dots, x_r, t \in E$ such that $K | E$ is finite and separable, $E$ is dense in $K$, and $(x, t)$ is rational chart data for $V \cap E$. Rational chart data (`IsRationalChartData`) means: the $x_i$ are not zero, their values are linearly independent over $\mathbb{Z}$, each value of $E$ is the value of a Laurent monomial in $x$, $E = k(x, t)$, $t$ is transcendental over $k(x)$, and $t$ has Taylor points over $k(x)$. The element $t$ has *Taylor points over $k(x)$* (`HasTaylorPoints`) if for each finite set $S$ of nonzero polynomials in $k(x)[X]$ there is $c \in k(x)$ with $\nu(P^{[j]}(c)(t - c)^j) > \nu(P(t))$ for each $P \in S$ and each $j \ge 1$.

Lean: `Singularity.T1LocalUniformization.T1Descent` in the module `T1LocalUniformization` (#562, in main).

**Proposition 4.8.3 (Target T1 from the descent).** `T1Descent p r` implies Theorem 4.8.1.

Status: the Lean form of Theorem 4.6.15, parts 2 and 3. Proved in main.

Lean: `Singularity.T1LocalUniformization.localUniformizationDefectOneFinitelyGenerated_of_descent` (#562), with `T1RationalChart.hasLocalUniformization` and `T1EtaleLift.hasLocalUniformization_of_denseSubfield`.

*Proof.* Proposition 4.6.13 gives local uniformization on $E$ from the rational chart data. Lemma 4.6.14 lifts it to $K$, because $K | E$ is finite and separable and $E$ is dense in $K$. The Lean proofs follow these two proofs. $\square$

**Definition 4.8.4 (the eight statements).** The structure `Singularity.T1DescentAssembly.DescentHypotheses p r` has eight fields. Each field is a statement in the setting of Theorem 4.8.1 for all fields, as follows.

- B1, `dense` = `HenselizationDense` (Lemma 4.5.1). For each intermediate field $F$ of $\Omega | k$, $F$ is dense in $F^h$.
- B2, `pBasis` = `PBasisExists` (Proposition 3.55.7, parts 1 and 2). If the values of $x_1, \dots, x_r \in K$ are a basis of the value group, then there is $t \in K$ such that $x, t$ are algebraically independent over $k$ and $K | k(x, t)$ is separable.
- B3, `complete` = `CompleteCase` (Proposition 3.55.3, part 2). For $x$ and $t$ as in B2: if $t$ is a limit of elements of $k(x)$, then $K \subseteq k(x, t)^h$.
- B4, `chain` = `ChainExists` (Proposition 4.5.14, parts 2 and 3). For $x$ and $t$ as in B2: if $\nu(t - c) \le \nu(y)$ for some $y \in K^\times$ and all $c \in k(x)$, then there are $n_0 \ge 1$ prime to $p$, $y \in \Omega^r$ with $y_i^{n_0} = x_i$, and a tower $L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = K^h(y)$ of defect steps, such that $t$ is a coordinate of $L_0$ over $k(y)^h$.
- B5, `defect` = `DefectStep` (Proposition 4.5.12). Let $\theta_0$ be a coordinate of $L$ over a henselian monomial base $B$, and let $L(\theta) | L$ be a defect step. Then there is $c \in L$ such that $\theta - c$ is a coordinate of $L(\theta)$ over $B$.
- B6, `tame` = `TameDescent` (Proposition 4.6.2, with Proposition 4.5.14, part 1). Let $n_0$ be prime to $p$, let $y_i^{n_0} = x_i$, and let $\theta$ be a coordinate of $K^h(y)$ over $k(y)^h$. Then $K^h$ has a coordinate over $k(x)^h$.
- B7, `perturb` = `Perturbation` (Lemma 4.5.18). Let $\theta$ be a coordinate of $L$ over $B$, let $\theta' \in L$, and let $y_0 \in \Omega^\times$ with $\nu(\theta - b) \le \nu(y_0)$ for each $b \in B$ and $\nu(\theta' - \theta) > \nu(y_0)$. Then $\theta'$ is a coordinate of $L$ over $B$.
- B8, `taylor` = `TaylorPoints` (Lemma 4.6.12). If $s \in K$ is a coordinate of $K^h$ over $k(x)^h$, then $s$ has Taylor points over $k(x)$.

**Theorem 4.8.5 (the descent from B1 to B8).** `DescentHypotheses p r` implies `T1Descent p r`.

Status: the Lean form of Theorem 4.6.15, part 1, in the strong form of Remark 4.6.18. Proved in main.

Lean: `Singularity.T1DescentAssembly.t1Descent_of_hypotheses` (#565).

*Proof.* Let $\Omega$ be an algebraic closure of $K$ with an extension $W$ of the valuation. The value group is free of rank $r$, so there are $x_1, \dots, x_r \in K$ whose values are a basis of it (`exists_isValueBasis`). B2 gives $t$. There are two cases.

(a) For each $y \in K^\times$ there is $c \in k(x)$ with $\nu(t - c) > \nu(y)$. Then B3 gives $K \subseteq k(x, t)^h$. Put $s = t$. The element $t$ has Taylor points over $k(x)$, because for a finite set of polynomials we can take $c \in k(x)$ so near $t$ that each term $P^{[j]}(c)(t - c)^j$ with $j \ge 1$ has a value larger than $\nu(P(t))$ (`hasTaylorPoints_of_dense`).

(b) There is $y \in K^\times$ with $\nu(t - c) \le \nu(y)$ for each $c \in k(x)$ (`exists_point_of_finite_distance`). B4 gives $n_0$, $y$ and the tower $L_0 \subseteq \dots \subseteq L_n = K^h(y)$, with a coordinate $t$ of $L_0$ over $K' = k(y)^h$. Induction on $i$ with B5 gives a coordinate of $L_i$ over $K'$ for each $i$, and so a coordinate of $K^h(y)$ (`exists_coordinate_of_chain`, Proposition 4.5.14, part 4). B6 gives a coordinate $V'$ of $K^h$ over $B = k(x)^h$. Its distance to $B$ is finite: otherwise $B$ is dense in $B(V')$, so by B1 the field $k(x)$ is dense in $K^h = B(V')^h$, and this is false for $t$ by the choice of $y$. So there is $y_2 \in \Omega^\times$ with $\nu(V' - b) \le \nu(y_2)$ for each $b \in B$. B1 for $F = K$ gives $s \in K$ with $\nu(V' - s) > \nu(y_2)$. B7 says that $s$ is a coordinate of $K^h$ over $B$, and B8 gives Taylor points of $s$ over $k(x)$.

In both cases $s \in K$, $s$ has Taylor points over $k(x)$, and $K \subseteq k(x, s)^h$. Put $E = k(x, s)$ (`exists_chart_of_le_henselization`). Then $K$ lies in $E^h$, which is separable and algebraic over $E$, and $K$ is finitely generated over $k$, so $K | E$ is finite and separable. By B1, $E$ is dense in $E^h$, so $E$ is dense in $K$. Each value of $E$ is a value of $K$, so it is the value of a Laurent monomial in $x$. The element $s$ is transcendental over $k(x)$, because $\operatorname{trdeg}_kE = \operatorname{trdeg}_kK = r + 1$. So $(x, s)$ is rational chart data for $V \cap E$. $\square$

**Remark 4.8.6 (the dependence between B1 to B8).** B1 uses only the rank one. B2 uses only the values. B3, B4, B7 and B8 use B1, and B3, B7 and B8 also use the fact (M1) of Section 3.55 (Proposition 4.8.8). B5 is reduced to the two statements of Definition 4.8.15. B6 uses B1 and B7, and two statements that are proved in Lean (#611). So in Lean, B1, B2, B3, B4, B6, B7 and B8 hold for $p$ prime with no hypothesis (for B7 and B8 with the one step `monomialBaseMaximal_holds` of #593), and B5 is reduced to the two statements `CaseOneIrrational` and `CaseOneRational`. The first is proved in Lean (#656). The second is open, and it is reduced to the two open named hypotheses `FrobeniusDescentRational` and `TameRootChange` (Remark 4.8.23). The order of the proof of Theorem 4.8.5 is B2, then B3 or the chain B4, B5, B6, then B1, B7 and B8.

### The proved statements

**Proposition 4.8.7 (B1, density of the henselization).** In the setting of Theorem 4.8.1, each subfield $F \subseteq \Omega$ that contains $k$ is dense in $F^h$.

Status: the Lean form of Lemma 4.5.1. Proved in main. The proof below does not use the completion, and it does not need $\nu$ to be nontrivial on $F$. It is a standard argument, and we do not claim that it is new.

Lean: `Singularity.T1HenselizationDense.henselizationDense_holds` (#578).

*Proof.* (1) The value group of $\Omega$ is archimedean. Let $\Gamma_K$ be the value group of $K$, and let $b \in K$ with $\nu(b) > 0$. Let $P$ be the set of the elements $u$ of $V$ such that $n\nu(u) \ge \nu(b)$ for some $n \ge 1$. Then $P$ is an ideal of $V$. It is prime: if $u, v \notin P$, then $2n\nu(u) < \nu(b)$ and $2n\nu(v) < \nu(b)$ for each $n$, so $n\nu(uv) < \nu(b)$ for each $n$, and $uv \notin P$. Also $b \in P$, so $P \ne 0$. The ring $V$ has Krull dimension $1$, so $P$ is the maximal ideal. So for each $u$ with $\nu(u) > 0$ there is $n$ with $n\nu(u) \ge \nu(b)$, and $\Gamma_K$ is archimedean. Each value of $\Omega$ has a multiple in $\Gamma_K$, because $\Omega | K$ is algebraic. So the value group of $\Omega$ is archimedean.

(2) Let $C$ be the closure of $F$ in $\Omega$, that is, the set of the limits of elements of $F$. Sums, products and inverses of nonzero limits are limits, so $C$ is a field.

(3) $C$ is henselian. Let $g \in \mathcal{O}_C[X]$ be monic, and let $a_0 \in \mathcal{O}_C$ with $\nu(g(a_0)) > 0$ and $\nu(g'(a_0)) = 0$. Write $g = \prod_i(X - \alpha_i)$ in $\Omega[X]$. Then $\sum_i\nu(a_0 - \alpha_i) > 0$, and since $a_0$ is a simple root modulo the maximal ideal, exactly one root $\alpha$ has $\nu(\alpha - a_0) > 0$, and $g'(\alpha)$ is a unit. Let $u \in C$ with $\nu(u - \alpha) > 0$. Then $g'(u)$ is a unit, and $u' = u - g(u)/g'(u) \in C$. Write $g(u) = g'(\alpha)(u - \alpha) + (u - \alpha)^2h$ with $\nu(h) \ge 0$. Then
$$u' - \alpha = \frac{(u - \alpha)(g'(u) - g'(\alpha)) - (u - \alpha)^2h}{g'(u)},$$
and $\nu(g'(u) - g'(\alpha)) \ge \nu(u - \alpha)$. So $\nu(u' - \alpha) \ge 2\nu(u - \alpha)$. Start with $u_0 = a_0$ and repeat. Then $\nu(u_n - \alpha) \ge 2^n\nu(a_0 - \alpha)$. The value group is archimedean, so $2^n\nu(a_0 - \alpha)$ is larger than each given value for $n$ large. So $\alpha$ is a limit of elements of $C$, and $\alpha \in C$.

(4) $F^h$ is the smallest henselian subfield of $\Omega$ that contains $F$. So $F^h \subseteq C$, and $F$ is dense in $F^h$. $\square$

**Proposition 4.8.8 ((M1) by transport).** Let $p$ be a prime, and let $z \in \Omega^r$ be algebraically independent over $k$ with free values, in the setting of Theorem 4.8.1. Then $k(z)^h$ is algebraically maximal in $\Omega$: each $\beta \in \Omega$ such that $k(z)^h(\beta) | k(z)^h$ is immediate lies in $k(z)^h$.

Status: this is (M1) of Section 3.55, the case of Volume 5, Corollary 4.5.6 that this chapter uses. The proof below is the Lean proof. Proved in main.

Lean: `Singularity.isAlgebraicallyMaximalIn_henselization_of_isT1Setting` and its general form `Singularity.isAlgebraicallyMaximalIn_henselization_of_hasFreeValues` in the module `T1MonomialAlgMax` (#575). The model is `Singularity.isAlgebraicallyMaximalWithin_t1Base` in the module `T1KummerArtinSchreier` (#569, with #552 and #568).

*Proof.* Let $X = (X_1, \dots, X_r)$, give $X_i$ the value $\nu(z_i)$, and let $\Omega_0$ be an algebraic closure of the field of the locally finite Hahn series in $X$ over $k$, with the unique extension of the valuation. Put $H_0 = h_{\Omega_0}(k(X))$. For $p$ prime, $H_0$ is algebraically maximal in $\Omega_0$ (`isAlgebraicallyMaximalWithin_t1Base`). Its proof follows the plan of Volume 5, Theorem 4.5.24, with Kummer and Artin-Schreier extensions.

(1) The map $X_i \mapsto z_i$ is an isomorphism $\varphi \colon k(X) \to k(z)$ of valued fields. Indeed, the values are free, so the value of a polynomial is the value of its dominant monomial, on both sides.

(2) $\varphi$ extends to an isomorphism $\Phi$ of valued fields from the separable closure of $k(X)$ in $\Omega_0$ onto the separable closure of $k(z)$ in $\Omega$. Let $N_0 \supseteq N_1$ be finite normal extensions of $k(X)$, and let $\varphi_1$ be a valued extension of $\varphi$ to $N_1$. Extend $\varphi_1$ to a field embedding $\varphi'$ of $N_0$. Let $v_0$ be the valuation of $N_0$. The valuations $v_0$ and $w \circ \varphi'$ agree on $N_1$. So $w \circ \varphi' = v_0 \circ \tau$ for some $\tau \in \mathrm{Aut}(N_0 | N_1)$ (`exists_smul_eq_of_comap_eq`; this is the conjugacy of the extensions of a valuation to a normal extension, [Kuh-book]). Then $w \circ (\varphi' \circ \tau^{-1}) = v_0$, so $\varphi' \circ \tau^{-1}$ is a valued extension of $\varphi_1$. Zorn's lemma gives $\Phi$ (`exists_valued_separableClosure`).

(3) $\Phi(H_0) = k(z)^h$. The field $\Phi(H_0)$ is henselian and contains $k(z)$, so it contains $k(z)^h$. The field $\Phi^{-1}(k(z)^h)$ is henselian and contains $k(X)$, so it contains $H_0$.

(4) Let $\beta \in \Omega$ with $k(z)^h(\beta) | k(z)^h$ immediate. Extend $\Phi^{-1}$ on $k(z)^h$ to a field embedding $\psi$ of $k(z)^h(\beta)$ into $\Omega_0$. The valuation of $\Omega_0$ pulled back by $\psi$ extends the valuation of the henselian field $k(z)^h$, so it is the valuation of $k(z)^h(\beta)$. So $\psi$ is valued, and $H_0(\psi(\beta)) | H_0$ is immediate. So $\psi(\beta) \in H_0$, and $\beta \in k(z)^h$. $\square$

Section 3.55 describes this proof in "The Lean proof of (M1)". The conjugacy in step (2) is a standard fact of valuation theory [Kuh-book]. Volume 5 does not prove it: Volume 5, Theorem 4.5.24 is a second proof of algebraic maximality, not the conjugacy theorem. Section 3.55 and the Lean documentation also cite [Kuh-book] for this step.

**Lemma 4.8.9 (a point nearer than the roots).** Let $B$ be a henselian monomial base and let $\theta$ be a coordinate of $L$ over $B$.

1. For each $\alpha \in \Omega$ that is algebraic over $B$ there is $a \in B$ with $\nu(\theta - a) \ge \nu(\theta - \alpha)$. For a finite set of such $\alpha$ there is one such $a$.
2. Let $\varepsilon$ be real with $\nu(\theta - b) \le \varepsilon$ for each $b \in B$, and let $G \in B[X]$ be nonconstant. Then $\beta_i(G) + i\varepsilon \ge \nu(G(\theta))$ for each $i \ge 1$, where $\beta_i(G) = \nu(G^{[i]}(\theta))$.

Status: the Lean form of the root bounds in the proofs of Lemmas 4.5.6 and 4.6.12. Proved in main.

Lean: `Singularity.T1Perturbation.IsCoordinate.exists_le`, `Singularity.T1Perturbation.exists_le_of_finset` and `Singularity.T1Perturbation.valuation_hasseDeriv_mul_pow_le`, with `Singularity.exists_bestApprox_of_isAlgebraicallyMaximalIn` (module `KaplanskyAlgebraic`) and `Singularity.T1Perturbation.IsCoordinate.exists_lt` (Lemma 4.5.2).

*Proof.* (1) By Proposition 4.8.8, $B$ is algebraically maximal. So $\nu(\alpha - B)$ has a largest element $\nu(\alpha - b)$ [Kap42]. Assume that $\nu(\theta - a) < \nu(\theta - \alpha)$ for each $a \in B$. Then $\nu(\alpha - b) = \nu(\theta - b)$. By Lemma 4.5.2, $\nu(\theta - B)$ has no largest element, so there is $b' \in B$ with $\nu(\theta - b') > \nu(\theta - b)$. Also $\nu(\theta - b') < \nu(\theta - \alpha)$, so $\nu(\alpha - b') = \nu(\theta - b') > \nu(\alpha - b)$. This contradicts the choice of $b$. For a finite set, take the $a$ that is nearest to $\theta$.

(2) Write $G = c\prod_l(X - \alpha_l)$ in $\Omega[X]$. Each $\alpha_l$ is algebraic over $B$, so by part 1, $\nu(\theta - \alpha_l) \le \nu(\theta - a) \le \varepsilon$ for some $a \in B$. Then $G^{[i]}(\theta) = c\sum_{|S| = i}\prod_{l \notin S}(\theta - \alpha_l)$, and the term of the set $S$ has the value $\nu(G(\theta)) - \sum_{l \in S}\nu(\theta - \alpha_l) \ge \nu(G(\theta)) - i\varepsilon$. $\square$

**Proposition 4.8.10 (B2, the $p$-basis).** If the values of $x_1, \dots, x_r \in K$ are a basis of the value group, then there is $t \in K$ with $x, t$ algebraically independent over $k$ and $K | k(x, t)$ separable.

Status: the Lean form of Proposition 3.55.7, parts 1 and 2. Proved in main.

Lean: `Singularity.T1PBasisExists.pBasisExists_holds` (#567).

*Proof.* See the proof of Proposition 3.55.7, parts 1 and 2. By Lemma 3.55.4, $x$ is $p$-independent. The field $K$ has a $p$-basis of $r + 1$ elements, so $x$ extends to a $p$-basis $(x, t)$, and then $K | k(x, t)$ is separable. $\square$

**Proposition 4.8.11 (B3, the complete case).** Let $p$ be a prime, and let $x$, $t$ be as in B2, with $t$ a limit of elements of $k(x)$. Then $K \subseteq k(x, t)^h$, and so $K^h = k(x, t)^h$.

Status: the Lean form of Proposition 3.55.3, part 2. Proved in main.

Lean: `Singularity.T1CompleteCase.le_henselization_of_isAlgebraicallyMaximalIn`, `Singularity.T1CompleteCase.completeCase_of_algebraicallyMaximal` (#571), and `Singularity.completeCase_of_henselizationDense` (module `T1MonomialAlgMax`, #575).

*Proof.* Put $E = k(x, t)$, $K_0 = k(x)$, $N = E^h$, $K_B = K_0^h$ and $H = K^h$. The element $t$ is a limit of elements of $K_0$, so $K_0$ is dense in $E$, and by B1 it is dense in $N$. Let $\alpha \in K$, and let $f$ be its minimal polynomial over $N$, of degree $d$. It is separable, because $K | E$ is separable. By Lemma 3.55.1 there is a monic $g \in K_0[X]$ of degree $d$ with a root $\beta$ so near $\alpha$ that Krasner's lemma for the henselian field $N$ gives $N(\alpha) \subseteq N(\beta)$. Then $[N(\beta) : N] \le d$, so $N(\beta) = N(\alpha) \subseteq H$. The extension $H | K_0$ is immediate, so $K_B(\beta) | K_B$ is immediate. By Proposition 4.8.8, $\beta \in K_B \subseteq N$. So $\alpha \in N(\beta) = N$. So $K \subseteq N$, and then $H \subseteq N \subseteq H$. $\square$

This is the Lean proof of part 2 in Section 3.55. It does not show first that $F.N | N$ is finite and separable, and it does not use that $t$ is transcendental over $K_0$.

**Proposition 4.8.12 (B4, the chain).** Let $p$ be a prime. For $x$ and $t$ as in B2 with $\nu(t - c) \le \nu(y)$ for some $y \in K^\times$ and all $c \in k(x)$, the tower of B4 exists.

Status: the Lean form of Proposition 4.5.14, parts 2 and 3. Proved in main.

Lean: `Singularity.T1ChainTower.chainExists_of_henselizationDense` (#579), from B1.

*Proof.* See steps (a) to (e) of the proof of Proposition 4.5.14. The Lean proof follows steps (b), (c) and (e): the Galois closure, the normal $p$-Sylow subgroup (Lemma 4.5.16), the Kummer part inside $N(y)$, and a tower of Artin-Schreier steps for the $p$-group (`isGalois_isPGroup_sup`, `Singularity.exists_artinSchreier_tower_le_of_isPGroup`). $\square$

**Proposition 4.8.13 (B7, perturbation).** Let $\theta$ be a coordinate of $L$ over a henselian monomial base $B$, let $\theta' \in L$, and let $y_0 \in \Omega^\times$ with $\varepsilon = \nu(y_0) \ge \nu(\theta - b)$ for each $b \in B$ and $\kappa = \nu(\theta' - \theta) > \varepsilon$. Then $\theta'$ is a coordinate of $L$ over $B$, and $\nu(\theta' - b) = \nu(\theta - b)$ for each $b \in B$.

Status: the Lean form of Lemma 4.5.18, with $\varepsilon$ in place of $\delta$. Proved in main from B1 and `MonomialBaseMaximal` (Proposition 4.8.8 for the base $B$). The one line that gets `MonomialBaseMaximal` from #575 is `monomialBaseMaximal_holds` (#593, in main).

Lean: `Singularity.T1PerturbationSeparable.perturbation_of_two` (#576), which joins `Singularity.T1PerturbationSeparable.perturbationSeparable_holds` (parts (ii') and (iii') below) and `Singularity.T1Perturbation.perturbation_holds` (#573, part (iv') below).

*Proof.* This proof does not use the derivation of part (ii) or Krasner's lemma in part (v) of the first proof of Lemma 4.5.18.

(i') For $b \in B$ we have $\nu(\theta - b) \le \varepsilon < \kappa$, so $\nu(\theta' - b) = \nu(\theta - b)$. If $\theta'$ were algebraic over $B$, then Lemma 4.8.9, part 1, would give $a \in B$ with $\nu(\theta - a) \ge \kappa > \varepsilon$. So $\theta'$ is transcendental over $B$. The field $L$ is henselian, so $D_0 = B(\theta')^h \subseteq L$. The extension $L | B$ is immediate. It remains to show $L = D_0$, and for this it is enough to show $\theta \in D_0$.

(ii') $\theta'$ is algebraic over $B(\theta)$, because $L$ is algebraic over $B(\theta)$. By the exchange property, $\theta$ is algebraic over $B(\theta')$, and so over $D_0$.

(iii') $\theta$ is separable over $D_0$. Let $u = r(\theta^p)/s(\theta^p) \in B(\theta^p)$ with $s \ne 0$. Put $Q = Xs(X^p) - r(X^p)$. It is not constant, $Q^{[1]} = s(X^p)$, and $Q(\theta) = s(\theta^p)(\theta - u)$. Lemma 4.8.9, part 2, for $i = 1$ gives $\nu(s(\theta^p)) + \varepsilon \ge \nu(s(\theta^p)) + \nu(\theta - u)$. So $\nu(\theta - u) \le \varepsilon$. Let $M = B(\theta^p)^h$. By B1, $\nu(\theta - m) \le \varepsilon$ for each $m \in M$ as well. So $\theta \notin M$ and $\theta' \notin M$. As in part (iii'b) of Lemma 4.5.18, $[M(\theta) : M] = p$, $M(\theta) = L$, and $\theta \in M(\theta')$. Then $D_0(\theta^p)$ is henselian and contains $M$ and $\theta'$, so it contains $\theta$, and $D_0(\theta) = D_0(\theta^p)$. If $\theta$ were not separable over $D_0$, then $[D_0(\theta^p) : D_0] < [D_0(\theta) : D_0]$. So $\theta$ is separable over $D_0$.

(iv') Assume that $\theta \notin D_0$. Then there is a root $\theta^* \ne \theta$ of the minimal polynomial of $\theta$ over $D_0$, and a field embedding $\sigma$ of $D_0(\theta)$ over $D_0$ with $\sigma(\theta) = \theta^*$. The field $D_0$ is henselian, so $\nu \circ \sigma = \nu$. Put $\Lambda = \nu(\theta^* - \theta)$. Since $\theta' \in D_0$, $\nu(\theta^* - \theta') = \kappa$, so $\Lambda \ge \kappa > \varepsilon$. By B1, $B(\theta)$ is dense in $L$, so there are $P, R \in B[X]$ with $R(\theta) \ne 0$ and $\nu(\theta' - P(\theta)/R(\theta)) > \Lambda$. Put $g = P - \theta'R \in D_0[X]$ and $G = P - XR \in B[X]$. Then $\nu(g(\theta)) > \Lambda + \nu(R(\theta))$, and $g(\theta^*) = \sigma(g(\theta))$ has the same value. So $\nu(g(\theta^*) - g(\theta)) > \Lambda + \nu(R(\theta))$. But
$$g(\theta^*) - g(\theta) = (G(\theta^*) - G(\theta)) + (\theta^* - \theta)R(\theta^*) + (\theta - \theta')(R(\theta^*) - R(\theta)).$$
The middle term has the value $\Lambda + \nu(R(\theta))$, because $\nu(R(\theta^*)) = \nu(R(\theta))$. We have $G(\theta) = g(\theta) + (\theta' - \theta)R(\theta)$, so $\nu(G(\theta)) \ge \kappa + \nu(R(\theta))$. If $G$ is not constant, the Taylor formula and Lemma 4.8.9, part 2, give for the term of index $i \ge 1$ of $G(\theta^*) - G(\theta)$ a value at least
$$\nu(G(\theta)) - i\varepsilon + i\Lambda \ge \Lambda + \nu(R(\theta)) + (\kappa - \varepsilon) + (i - 1)(\Lambda - \varepsilon) > \Lambda + \nu(R(\theta)).$$
In the same way each term of $R(\theta^*) - R(\theta)$ has a value at least $\nu(R(\theta)) + (\Lambda - \varepsilon)$, so the last term has a value larger than $\Lambda + \nu(R(\theta))$. A constant $G$ or $R$ gives the term $0$. So $\nu(g(\theta^*) - g(\theta)) = \Lambda + \nu(R(\theta))$. This is a contradiction. So $\theta \in D_0$. $\square$

**Proposition 4.8.14 (B8, Taylor points).** Let $p$ be a prime, let the values of $x$ be a basis of the value group, and let $s \in K$ be a coordinate of $K^h$ over $B = k(x)^h$. Then $s$ has Taylor points over $k(x)$.

Status: the Lean form of Lemma 4.6.12. The proof below is the Lean proof, and it is the second proof that the reading status of Lemma 4.6.12 mentions. Proved in main from B1 and `MonomialBaseMaximal`, as Proposition 4.8.13.

Lean: `Singularity.T1Perturbation.taylorPoints_holds` (#573), with `Singularity.T1Perturbation.exists_taylorPoint`.

*Proof.* Let $S$ be a finite set of nonzero polynomials in $k(x)[X]$. A constant $R \in S$ has $R^{[j]} = 0$ for $j \ge 1$, so we may assume that each $R \in S$ is not constant. Then $R(s) \ne 0$. Since $K^h | B$ is immediate, there is $b_R \in B$ with $\nu(R(s) - b_R) > \nu(R(s))$. Put $Q_R = R - b_R$. By Lemma 4.8.9, part 1, there is one $a \in B$ with $\nu(s - a) \ge \nu(s - \alpha)$ for each root $\alpha$ of each $Q_R$. By B1 there is $c \in k(x)$ with $\nu(a - c) > \nu(s - a)$, so $\nu(s - c) = \nu(s - a)$. As in Lemma 4.8.9, part 2, with the roots of $Q_R$, for each $i \ge 1$:
$$\nu(R^{[i]}(s)) + i\nu(s - c) = \nu(Q_R^{[i]}(s)) + i\nu(s - c) \ge \nu(Q_R(s)) > \nu(R(s)).$$
The Taylor formula $R^{[j]}(c) = \sum_{i \ge j}\binom{i}{j}R^{[i]}(s)(c - s)^{i - j}$ then gives $\nu(R^{[j]}(c)(s - c)^j) > \nu(R(s))$ for each $j \ge 1$. $\square$

### The defect step

**Definition 4.8.15 (three forms of dominance).** Let $B$ be a henselian monomial base, let $\theta_0$ be a coordinate of $L$ over $B$ with $\delta = \sup\nu(\theta_0 - B)$, and let $L(\theta) | L$ be a defect step.

- `DominantRepresentative` (the point form): there are $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$, $g^{[1]}(\theta_0) \ne 0$, and some $a \in B$ with $\beta_j + (j - 1)\nu(\theta_0 - a) > \beta_1$ for $2 \le j \le \deg g$.
- `DominanceAtValue`: if $\delta = \nu(y_0)$ for some $y_0 \in B^\times$, then there are $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$ and $\beta_j + j\delta > \beta_1 + \delta$ for each $j \ge 2$ (`IsLinearlyDominant`). This forces $g^{[1]}(\theta_0) \ne 0$, so it is $J(g) = 1$ in the sense of Definition 4.2.3.
- `DominanceOffValue`: if $\delta$ is the value of no element of $B^\times$, then the point form holds.

Lean: in the module `T1DefectStep` (#570). These are the forms of Theorem 4.4.4 that Proposition 4.5.12 uses.

**Proposition 4.8.16 (B5 from the two forms of dominance).** `DominanceAtValue` and `DominanceOffValue` imply B5.

Status: the Lean form of Proposition 4.5.12, from Theorem 4.4.4 in point form. Proved in main.

Lean: `Singularity.T1DefectStep.defectStep_of_dominance` (#570), which is `dominantRepresentative_of_dominance` and then `defectStep_of_dominantRepresentative` with `isCoordinate_sup_of_dominant`.

*Proof.* (1) The point form. If $\delta = \nu(y_0)$ with $y_0 \in B^\times$, then `DominanceAtValue` gives $c$ and $g$. There are finitely many $j$ with $2 \le j \le \deg g$ and $\beta_j < \infty$, and for each of them $\beta_j + (j - 1)\delta > \beta_1$. Since $\delta$ is the supremum of $\nu(\theta_0 - B)$, there is $a \in B$ with $\nu(\theta_0 - a)$ so near $\delta$ that $\beta_j + (j - 1)\nu(\theta_0 - a) > \beta_1$ for all these $j$ (`exists_point_of_isGLB`). In the other case `DominanceOffValue` gives the point form.

(2) The coordinate (Proposition 4.5.12, part 2; `isCoordinate_sup_of_dominant`). Put $\theta' = \theta - c$ and $D = B(\theta')^h$. The field $L(\theta)$ is finite over the henselian field $L$, so it is henselian, and $D \subseteq L(\theta)$. The element $\theta_0$ is a root of $g(X) - \wp(\theta') \in D[X]$, and the point form says that it is the only root near $a$ and a simple root. A Hensel argument in $D$ then gives $\theta_0 \in D$ (`Singularity.mem_of_isHenselianIn_of_dominantIndex_one`, module `T1SwapHensel`). So $L = B(\theta_0)^h \subseteq D$, and $\theta = \theta' + c \in D$. So $L(\theta) = D$. If $\theta'$ were algebraic over $B$, then $D$ would be algebraic over $B$, but $\theta_0 \in D$ is transcendental over $B$. So $z, \theta'$ are algebraically independent over $k$. The extensions $L(\theta) | L$ and $L | B$ are immediate, so $L(\theta) | B$ is immediate. Last, the distance is finite: the conjugate $\theta' + 1$ of $\theta'$ over $L$ gives $\nu(\theta' - b) = \nu(\theta' + 1 - b)$ for $b \in B$, because $L$ is henselian, so $\nu(\theta' - b) \le 0$. $\square$

**Proposition 4.8.17 (DominanceAtValue from TieValue).** `TieValue` (Definition 4.8.20) implies `DominanceAtValue`.

Status: proved in main.

Lean: `Singularity.T1DominanceInputs.dominanceAtValue_of_tieValue` (#586), through `Singularity.T1DominanceAtValue.dominanceAtValue_of_hypotheses` (#584) and kernel 13, `Singularity.exists_dominantIndex_one_of_descent_of_radical_of_artinSchreierRep` (module `T1ZeroDistanceData`, #550).

*Proof.* The Lean proof follows the proof of Theorem 4.4.4 in the case $\delta \in \Gamma_B$. It uses the radical base $K_E = B(y)$ with $y_i^{p^n} = z_i$, the Frobenius reduction of Section 4.3 (Corollary 4.3.11), and Lemma 4.2.30 over $K_E$. Kernel 13 has six hypotheses H1 to H6. H1 (`baseValues_holds`), H2 (`transcendentalLimit_holds`), H3 (`polynomialRepresentative_holds`), H5 (`rootFieldMaximal_holds`, which is (M1) for $K_E = k(y)^h$ by Proposition 4.8.8) and H6 (`archimedeanValues_holds`) are proved in #586. H4 is `TieValue`. $\square$

`TieValue` is now proved in Lean with no hypothesis (Remark 4.8.21). So `DominanceAtValue` holds with no hypothesis: `Singularity.T1OddPart.dominanceAtValue_holds` (#620).

**Proposition 4.8.18 (DominanceOffValue from three statements).** `BaseAlgebraicallyMaximal`, `CaseOneDichotomy` and `CaseTwoOffValue` (Definition 4.8.20) imply `DominanceOffValue`.

Status: proved in main.

Lean: `Singularity.T1DominanceOffValue.dominanceOffValue_of_cases` (#587), with `exists_dominant_of_not_isGLB`. The module `T1DominanceOffCases` (#613) proves `BaseAlgebraicallyMaximal` and reduces `CaseTwoOffValue` to `SubCaseTwoB` (Definition 4.8.20). So `Singularity.T1DominanceOffCases.dominanceOffValue_of_caseOne_of_subCaseTwoB` gets `DominanceOffValue` from `CaseOneDichotomy` and `SubCaseTwoB`. The module `T1SubCaseTwoB` (#623) proves `SubCaseTwoB` and `CaseTwoOffValue` with no hypothesis, so `Singularity.T1SubCaseTwoB.dominanceOffValue_of_caseOne` gets `DominanceOffValue` from `CaseOneDichotomy` alone. The module `T1CaseOne` (#618) splits `CaseOneDichotomy` into two cases, and `Singularity.T1SubCaseTwoB.dominanceOffValue_of_caseOne_cases` gets `DominanceOffValue` from `CaseOneIrrational` and `CaseOneRational` (Definition 4.8.20, item 2). Remark 4.8.23 gives the Lean reductions of these two cases.

*Proof.* Let $\delta$ be the value of no element of $B^\times$. `CaseOneDichotomy` gives $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$, and either the point form (case (i)) or case (ii). In case (i) we are done. We show that case (ii) is impossible. In case (ii), for each $\gamma < 0$ there is $a \in B$ with $\beta_j + j\nu(\theta_0 - a) > \gamma$ for $1 \le j \le \deg g$. Since $\nu(\theta_0 - a) \le \delta$, we get $\beta_j + j\delta \ge 0$ for each $j \ge 1$.

(1) Lemma 4.2.30 (2) in this setting: $\nu(g(\theta_0) - b) \le 0$ for each $b \in B$. Assume that $\nu(\wp(\theta - c) - b) > 0$. The polynomial $\wp(Y) - (\wp(\theta - c) - b)$ has coefficients in $L$, and its reduction $Y^p - Y$ has the simple root $0$. So Hensel's lemma in $L$ gives $y \in L$ with $\wp(y) = \wp(\theta - c) - b$. Put $\eta = \theta - c - y$. Then $\wp(\eta) = b$, and $B(\eta) \subseteq L(\theta)$ is immediate over $B$. By `BaseAlgebraicallyMaximal`, $\eta \in B$. So $\theta = \eta + c + y \in L$. This is false, because $[L(\theta) : L] = p$.

(2) Some $j$ has $\beta_j + j\delta = 0$. Otherwise $\beta_j + j\delta > 0$ for all $j$ with $\beta_j < \infty$, and there is $a \in B$ with $\beta_j + j\nu(\theta_0 - a) > 0$ for all these $j$. Then the Taylor formula $g(a) - g(\theta_0) = \sum_{j \ge 1}g^{[j]}(\theta_0)(a - \theta_0)^j$ gives $\nu(g(\theta_0) - g(a)) > 0$, against part (1).

(3) Let $j$ be as in part (2). Then $j\delta = -\beta_j$ is a value of $\Omega$, and the value group of $\Omega$ is divisible, so $\delta$ is a value of $\Omega$. (If $\delta$ is not a value of $\Omega$, part (2) already gives the contradiction, and `CaseTwoOffValue` is not used.) Let $\varpi \in \Omega$ with $\varpi^j = 1/g^{[j]}(\theta_0)$. Then $\nu(\varpi) = \delta$. If $j = 1$, then $\varpi \in L$, and since $L | B$ is immediate, $\delta = \nu(b)$ for some $b \in B^\times$, which is false. So each such $j$ is at least $2$, and $\beta_1 + \delta > 0$. So $g$ has $\beta_j + j\delta \ge 0$ for each $j$, $\beta_1 + \delta > 0$ and $\beta_j + j\delta = 0$ for some $j \ge 2$. `CaseTwoOffValue` says that no such $g$ exists. $\square$

### The tame descent

**Proposition 4.8.19 (B6 from two statements).** B1, B7, `ConjugateApproximation` and `SwapCoordinate` (Definition 4.8.20) imply B6.

Status: the Lean form of Proposition 4.6.2 with Proposition 4.6.4, parts 1 and 2. Proved in main.

Lean: `Singularity.T1TameComponent.tameDescent_holds` (#585), which is `Singularity.T1ChainTameDescent.tameDescent_of_tameComponent` (#574) applied to `Singularity.T1TameComponent.tameComponent_holds`. The module `T1ConjugateSwap` (#611) proves `ConjugateApproximation` and `SwapCoordinate` for $p$ prime. So `Singularity.T1ConjugateSwap.tameComponent_of_prime` and `Singularity.T1ConjugateSwap.tameDescent_of_prime` give `TameComponent` and B6 for $p$ prime with no hypothesis.

*Proof.* Let $M = K^h(y)$, $K' = k(y)^h$, and let $\theta$ be a coordinate of $M$ over $K'$. `TameComponent` is the statement: there are $a \in \{0, \dots, n_0 - 1\}^r$ and $s \in K^h$ such that $y^as$ is a coordinate of $M$ over $K'$. Given it, $s$ is a coordinate of $K^h$ over $k(x)^h$ (`isCoordinate_of_component`, Steps 4 and 5 of Proposition 4.6.2 and Proposition 4.6.4, parts 1 and 2): the field $k(x, s)^h$ is $K^h$, because $M$ is the sum of the cosets $y^bK^h$. We prove `TameComponent`. This is Steps 1 to 3 of Proposition 4.6.2 in a form that does not divide by $|G|$.

(1) Let $G = \mathrm{Gal}(M | K^h)$, and lift each $\sigma \in G$ to an automorphism $\sigma'$ of $\Omega$ over $K^h$, with $1' = 1$. Since $K^h$ is henselian, $\sigma'$ keeps $\nu$, and it maps $K'$ onto $K'$. So $\sigma'(\theta)$ is a coordinate of $M$ over $K'$ with the same distance bounds as $\theta$ (`isCoordinate_apply`).

(2) For each $\sigma$, `ConjugateApproximation` for $\theta$ and $\sigma'(\theta)$ gives $P_\sigma \in K'[X]$, $y_0(\sigma) \in \Omega^\times$ and $b(\sigma) \in K'$. Let $b$ be the $b(\sigma)$ nearest to $\theta$, and let $y_0$ be the $y_0(\sigma)$ with the smallest value. Then for each $\sigma$: $\nu(y_0) \ge \nu(\theta - b')$ for each $b' \in K'$, $\nu(\sigma'(\theta) - P_\sigma(\theta)) > \nu(y_0)$, $\nu(P_\sigma^{[1]}(\theta)) = 0$, and $\beta_i(P_\sigma) + (i - 1)\nu(\theta - b) > 0$ for $i \ge 2$.

(3) For $a \in \{0, \dots, n_0 - 1\}^r$ and $\sigma \in G$ put $\psi_a(\sigma) = y^a/\sigma'(y^a)$. This is a root of unity in $k$. Put
$$P_{(a)} = \sum_{\sigma \in G}\psi_a(\sigma)P_\sigma, \qquad T_a = \sum_{\sigma \in G}\psi_a(\sigma)\sigma'(\theta) = y^a\sum_{\sigma \in G}\sigma'(\theta/y^a).$$
So $T_a = y^as_a$ with $s_a = \mathrm{Tr}_{M | K^h}(\theta/y^a) \in K^h$. Each term of $T_a - P_{(a)}(\theta)$ has a value larger than $\nu(y_0)$, so $\nu(T_a - P_{(a)}(\theta)) > \nu(y_0)$. Also $\nu(P_{(a)}^{[1]}(\theta)) \ge 0$ and $\beta_i(P_{(a)}) + (i - 1)\nu(\theta - b) > 0$ for $i \ge 2$.

(4) The sum $\sum_a\psi_a(\sigma)$ is $n_0^r$ for $\sigma = 1$ and $0$ for $\sigma \ne 1$ (`sum_prod_pow_eq_ite`), because $\sigma$ is determined by the roots of unity $\sigma(y_i)/y_i$. So
$$\sum_aP_{(a)}^{[1]}(\theta) = n_0^rP_1^{[1]}(\theta),$$
and this has the value $0$, because $p$ does not divide $n_0$. So some $a$ has $\nu(P_{(a)}^{[1]}(\theta)) = 0$.

(5) For this $a$, `SwapCoordinate` says that $P_{(a)}(\theta)$ is a coordinate of $M$ over $K'$, and that $\nu(y_0) \ge \nu(P_{(a)}(\theta) - b')$ for each $b' \in K'$. B7 for $P_{(a)}(\theta)$, $T_a$ and $y_0$ says that $T_a = y^as_a$ is a coordinate of $M$ over $K'$. $\square$

### The six statements

**Definition 4.8.20 (the six statements).** In each item, $B$ is a henselian monomial base, $\theta_0$ is a coordinate of $L$ over $B$ with $\delta = \sup\nu(\theta_0 - B)$, and $L(\theta) | L$ is a defect step, unless the item says otherwise.

1. `TieValue` (module `T1DominanceAtValue`, #584). Let $\delta = \nu(y_0)$ with $y_0 \in B^\times$, let $s \in L$, and let $g \in B[X]$ with $g(\theta_0) = \wp(\theta) - \wp(s)$. Let $J \ge 2$. If $\beta_j + j\delta \ge \beta_1 + \delta$ for each $j \ge 1$ and $\beta_J + J\delta = \beta_1 + \delta$, then $\beta_J = p\nu(b)$ for some $b \in B$. The handbook proves this as Theorem 4.4.2 (with Lemma 4.4.1 for Step 2), in the field of Hahn series of Section 4.2. Proved in Lean with no hypothesis: `Singularity.T1OddPart.tieValue_holds` (#620), through `OddPartObstruction` (Remark 4.8.21).
2. `CaseOneDichotomy` (module `T1DominanceOffValue`, #587). Let $\delta$ be the value of no element of $B^\times$. Then there are $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$ such that (i) the point form of Definition 4.8.15 holds, or (ii) for each $\gamma < 0$ there is $a \in B$ with $\beta_j + j\nu(\theta_0 - a) > \gamma$ for $1 \le j \le \deg g$. The handbook proves this in the proof of Theorem 4.4.4: the reduction to a representative (Lemmas 4.2.29 and 4.2.19), the Frobenius reduction of Section 4.3, the components (a) and (b), and Case 1 with Theorem 4.4.2. In Lean, the module `T1CaseOne` (#618) splits this statement into two cases, and `Singularity.T1CaseOne.caseOneDichotomy_iff` says that `CaseOneDichotomy` holds if and only if both cases hold. The first case is `CaseOneIrrational`, for $\delta \notin \mathbb{Q}\Gamma_B$: there are $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$ and $g^{[1]}(\theta_0) \ne 0$ such that for each $j \ge 2$ some $a \in B$ has $\beta_j + (j - 1)\nu(\theta_0 - a) > \beta_1$. Case (ii) does not occur when $\delta \notin \mathbb{Q}\Gamma_B$, because the base is algebraically maximal (`baseAlgebraicallyMaximal_holds`), so `CaseOneIrrational` does not contain it. In the handbook this case is the reduction, the Frobenius reduction of Section 4.3, Corollary 4.3.11 (5) and Case 1, and it does not need Theorem 4.4.2, because no two limit weights $\beta_j + j\delta$ are equal (the paragraph after Example 4.4.14). The second case is `CaseOneRational`, for $\delta \in \mathbb{Q}\Gamma_B$ and $\delta \notin \Gamma_B$: let $\delta = \nu(\varpi)$ with $\varpi \in \Omega^\times$; then there are $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$ such that $g^{[1]}(\theta_0) \ne 0$ and $\beta_j + (j - 1)\delta > \beta_1$ for each $j \ge 2$, or $\beta_j + j\delta \ge 0$ for each $j \ge 1$. This is the limit form of the dichotomy. In the handbook this case needs the same steps, and also Theorem 4.4.2 with the tame base change $K' = K(x^\lambda)$ (Lemmas 4.3.4 and 4.4.11), or with the root base $K_d$ of Lemma 4.3.4A, to exclude a tie of the index $1$ with an index $j \ge 2$. `CaseOneIrrational` is proved in Lean with no hypothesis (#656). `CaseOneRational` is open in Lean. Remark 4.8.23 gives the Lean proof of the first case and the Lean reduction of the second case to `FrobeniusDescentRational` and `TameRootChange`.
3. `CaseTwoOffValue` (module `T1DominanceOffValue`, #587). Let $\delta$ be the value of no element of $B^\times$, and let $\delta = \nu(\varpi)$ with $\varpi \in \Omega^\times$. Then no $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$ have $\beta_j + j\delta \ge 0$ for each $j \ge 1$, $\beta_1 + \delta > 0$, and $\beta_j + j\delta = 0$ for some $j \ge 2$. The handbook proves this in Case 2 of the proof of Theorem 4.4.4: Sub-case 2a lowers $J$ with $\wp(bX^{J/p})$, and Sub-case 2b uses Lemma 4.4.3 and Corollary 4.2.37. In Lean, `Singularity.T1DominanceOffCases.caseTwoOffValue_of_subCaseTwoB` (#613) proves it from the smaller statement `SubCaseTwoB`, with kernel 12, `Singularity.exists_isLinearlyDominant_of_zeroDistance`, for the induction of Sub-case 2a. `SubCaseTwoB` says: let $\delta = \nu(\varpi)$, let $c \in L$ and $g \in B[X]$ with $g(\theta_0) = \wp(\theta - c)$, let $\beta_j + j\delta \ge 0$ for each $j \ge 1$, and let $J = p^{e + 1} \ge 2$ with $\beta_J + J\delta = 0$ and $\beta_j + j\delta > 0$ for each $j > J$. Then $\beta_J = p\nu(b)$ for some $b \in B$. This is Sub-case 2b. Proved in Lean with no hypothesis: `Singularity.T1SubCaseTwoB.subCaseTwoB_holds` and `Singularity.T1SubCaseTwoB.caseTwoOffValue_holds` (#623). The Lean proof is the second proof of Sub-case 2b in Section 4.4, which does not use the Hahn field, Lemma 4.4.3 or Corollary 4.2.37.
4. `BaseAlgebraicallyMaximal` (module `T1DominanceOffValue`, #587). For $p$ prime, in the setting of Theorem 4.8.1, and $z$ algebraically independent with free values, $k(z)^h$ is algebraically maximal in $\Omega$. This is Proposition 4.8.8, and so (M1) of Section 3.55 and Volume 5, Corollary 4.5.6. Proved in Lean: `Singularity.T1DominanceOffCases.baseAlgebraicallyMaximal_holds` (#613).
5. `ConjugateApproximation` (module `T1TameComponent`, #585). Let $\theta$ and $\theta'$ be coordinates of the same field $L$ over $B$ with the same distance bounds: for each $c \in \Omega$, $\nu(c) \ge \nu(\theta - b)$ for all $b \in B$ if and only if $\nu(c) \ge \nu(\theta' - b)$ for all $b \in B$. Then there are $P \in B[X]$, $y_0 \in \Omega^\times$ and $b \in B$ with $\nu(y_0) \ge \nu(\theta - b')$ for each $b' \in B$, $\nu(\theta' - P(\theta)) > \nu(y_0)$, $\nu(P^{[1]}(\theta)) = 0$, and $\beta_i(P) + (i - 1)\nu(\theta - b) > 0$ for each $i \ge 2$. The handbook proves this as Step 1 of Proposition 4.6.2, from Lemmas 4.5.8 and 4.5.11. Proved in Lean for $p$ prime: `Singularity.T1ConjugateSwap.conjugateApproximation_holds` (#611), from `exists_conjugate_approx`.
6. `SwapCoordinate` (module `T1TameComponent`, #585). Let $\theta$ be a coordinate of $L$ over $B$, and let $P \in B[X]$ and $b \in B$ with $\nu(P^{[1]}(\theta)) = 0$ and $\beta_i(P) + (i - 1)\nu(\theta - b) > 0$ for each $i \ge 2$. Then $P(\theta)$ is a coordinate of $L$ over $B$, and each bound of the distance of $\theta$ is a bound of the distance of $P(\theta)$. The handbook proves this as Lemma 4.5.10 with $\beta_1 = 0$. Its proof uses Krasner's lemma. Proved in Lean for $p$ prime: `Singularity.T1ConjugateSwap.swapCoordinate_holds` (#611), from `isCoordinate_eval`.

Statements 1, 2 and 3 are in the abstract field $\Omega$. The handbook proves Theorem 4.4.4 in the field of Hahn series of Section 4.2, and it moves the result to each henselian monomial base in the proof of Proposition 4.5.12 (Remark 4.4.12). This move (item B5.3 of tamnd/singularity-lean#509) is part of the handbook proof of statements 1 to 3. The Lean proofs of statements 1 and 3 (#620, #623) do not make this move: they work directly over $B = k(z)^h$, with the Laurent polynomials in $z$, which are dense in $B$, in place of the Hahn field. For statement 2 the move is not in Lean. The Lean proofs and reductions of statement 2 (#633 to #656, Remark 4.8.23) also work directly over $B$, over the radical bases $K_E = B(y)$ with $y_i^{p^n} = z_i$, and over the root bases $B(y)$ with $y_i^d = z_i$ and $\gcd(d, p) = 1$. The two named hypotheses that they leave are not proved, so statement 2 is not proved in Lean.

Statement 4 was not a mathematical gap. Its content is `Singularity.isAlgebraicallyMaximalIn_henselization_of_isT1Setting` (#575, in main), and #613 connects it. Theorem 4.8.22 in main (#593) still has it as a hypothesis.

Statement 1 asks more than Theorem 4.4.2 in one respect. Theorem 4.4.2 is for the index $J = J(g) = \max M(g)$ (Definition 4.2.3). `TieValue` asks the conclusion for each index $J \ge 2$ in $M(g)$. So the handbook proves `TieValue` only for $J = J(g)$. We have not checked whether the reduction of Proposition 4.8.17 needs the other indices. The Lean proof of #620 gives `TieValue` as it is stated, that is, for each index $J \ge 2$ with the tie.

**Remark 4.8.21 (TieValue from TieRootObstruction).** The pull request #595 (in main) proves `TieValue` from a further statement `TieRootObstruction` (H4a): `Singularity.T1TieValue.tieValue_holds`, and `Singularity.T1TieValue.dominanceAtValue_of_tieRootObstruction`. In the setting of `TieValue`, let $\beta_j + j\delta \ge \beta_1 + \delta$ for each $j \ge 1$, let $\beta_1 + \delta = \nu(z^\mu)$ for a Laurent monomial $z^\mu$, and let $\nu(z^\mu) \ne p\nu(u)$ for each $u \in L$. Then `TieRootObstruction` says: for each $c \in k^\times$ and $A \in B$ there is no $X \in L$ with $X^p - X = (cz^\mu)^{-1}(g(\theta_0) - A)$. This is Steps 1, 3 and 4 of Theorem 4.4.2 (Lemmas 4.2.26 and 4.2.28, Corollary 4.2.37). Step 2 (Lemma 4.4.1) is proved in Lean as `Singularity.tie_value_mem_pGroup`. So `TieValue` may be replaced by `TieRootObstruction`. The pull request #599 (in main) proves `TieRootObstruction` from a smaller statement `OddPartObstruction` (module `T1TieRootObstruction`): `Singularity.T1TieRootObstruction.tieRootObstruction_of_oddPartObstruction`, `tieValue_of_oddPartObstruction` and `dominanceAtValue_of_oddPartObstruction`. `OddPartObstruction` is Step 2 of Theorem 5.7.9 over $B = k(z)^h$ with $N' = L$. The pull request #620 (in main) proves it with no hypothesis: `Singularity.T1OddPart.oddPartObstruction_holds`. The proof uses that $B$ is the union base of the Laurent monomials in $z$ (`unionBase_monomialHom`), the odd distance of #616 (Section 5.7, Theorem 5.7.15, part 1, with Lemmas 5.7.12 to 5.7.14), and then `Singularity.tieOddReduction_of_oddDistance` with the best approximation in the algebraically maximal field $B$. It does not use a Hahn field. So `TieRootObstruction`, `TieValue` and `DominanceAtValue` hold with no hypothesis: `Singularity.T1OddPart.tieRootObstruction_holds`, `Singularity.T1OddPart.tieValue_holds` and `Singularity.T1OddPart.dominanceAtValue_holds`.

**Theorem 4.8.22 (Target T1 from the six statements).** Let $p$ be a prime. The six statements of Definition 4.8.20 imply Theorem 4.8.1.

Status: this is not a proof of Theorem 4.8.1. It is the assembly of the Lean proof, with all proved parts in place. It is in main (#593).

Lean: `Singularity.T1Assembly.localUniformizationDefectOneFinitelyGenerated_of_open [Fact p.Prime] (hO : OddPartObstruction) (h₁ : CaseOneDichotomy) (h₂ : CaseTwoOffValue) (hM : BaseAlgebraicallyMaximal) (hA : ConjugateApproximation) (hW : SwapCoordinate)` in the module `T1Assembly` (#593, merged). Here `OddPartObstruction` (Remark 4.8.21) takes the place of `TieValue`. The module also has the structure `T1Remaining` with the four fields `atValue`, `offValue`, `conjugate` and `swap`, and `descentHypotheses_of_remaining`. The module `T1Assembly` does not import `T1OddPart`, `T1CaseOne` or `T1SubCaseTwoB`, and this theorem still takes all six hypotheses. The module `T1Final` (#624) puts the five proved statements into it. For $p$ prime, `Singularity.T1Final.localUniformizationDefectOneFinitelyGenerated_of_caseOneDichotomy` gives Theorem 4.8.1 from `CaseOneDichotomy`, and `Singularity.T1Final.localUniformizationDefectOneFinitelyGenerated_of_caseOne` gives it from `CaseOneIrrational` and `CaseOneRational`. The module `T1CutTranscendental` (#653) gives it from `RadicalComponentDistance` and `CaseOneRational`, by `Singularity.T1CutTranscendental.localUniformizationDefectOneFinitelyGenerated_of_radicalComponentDistance`. The module `T2RadicalBase` (#656) gives it from `CaseOneRational` alone, by `Singularity.T2RadicalBase.localUniformizationDefectOneFinitelyGenerated_of_caseOneRational`. These are not proofs of Theorem 4.8.1, because their hypotheses are not proved.

*Proof.* The fields of `DescentHypotheses` are: B1 by Proposition 4.8.7; B2 by Proposition 4.8.10; B3 by Proposition 4.8.11; B4 by Proposition 4.8.12; B5 by Propositions 4.8.16, 4.8.17 and 4.8.18; B6 by Proposition 4.8.19; B7 by Proposition 4.8.13; B8 by Proposition 4.8.14. Theorem 4.8.5 and Proposition 4.8.3 give Theorem 4.8.1. $\square$

**Remark 4.8.23 (what is left).** The formal proof of Theorem 4.1.1 is not complete, and Target T1 is not proved in Lean. Of the six statements of Definition 4.8.20, five are proved in Lean with no hypothesis: `TieValue` and `OddPartObstruction` (#620), `CaseTwoOffValue` and `SubCaseTwoB` (#623), `BaseAlgebraicallyMaximal` (#613), and `ConjugateApproximation` and `SwapCoordinate` for $p$ prime (#611). So `DominanceAtValue` holds with no hypothesis, and `DominanceOffValue` follows from `CaseOneDichotomy`. The module `T1Final` (#624) joins the five proved statements to Theorem 4.8.22. So for $p$ prime, Target T1 follows in Lean from `CaseOneDichotomy`, or from its two cases `CaseOneIrrational` and `CaseOneRational` (#618). They are the reduction, the Frobenius reduction of Section 4.3 and Case 1 of the proof of Theorem 4.4.4, with Theorem 4.4.2 and the tame base change in the rational case, and the handbook proves them on paper. The first case is now proved in Lean, and the second case is open. The details are as follows.

1. `CaseOneIrrational`. The module `T1CaseOneIrrational` (#633) proves Lemma X in the cut form (`exists_valuation_eq_pow_of_cut` and `valuation_eq_pow_of_not_isGLB`). By `caseOneIrrational_of_oddDominantRepresentative` it reduces the case to the named hypothesis `OddDominantRepresentative`: a representative $f^0$ with $M(f^0) = \{1\}$ in the cut form. The modules `T1CutKernels` (#638) and `T2GoodCentreCut` (#640) prove kernels 10 and 11 in the cut form, the absence of ties (`isTieFreeCut_of_comap_eq`), the existence of a good centre (`exists_goodCentre_of_cut`), and the passage to $f^0$ from a bound on the components (`isCutLinearlyDominant_of_negativeDescent_of_componentDistance`). The module `T1CaseOneOddDominant` (#644) reduces `OddDominantRepresentative` to three named hypotheses. They are `CutValueConstant` (Corollary 4.2.24 in the cut form, over $B$), `CutTaylorBound` (Lemma 4.2.26, the lower half, in the cut form, over the radical bases $K_E = B(y)$ with $y_i^{p^n} = z_i$) and `RadicalComponentDistance` (Lemmas A3.15 and A3.16 of the research notes, with Corollary 4.3.11 (1), over $K_E$). The module `T1CutTranscendental` (#653) proves `CutValueConstant` and `CutTaylorBound` for $p$ prime (`cutValueConstant_holds` and `cutTaylorBound_holds`). Its proof uses that $B$ is algebraically maximal (`isAlgebraicallyMaximalIn_henselization_of_isT1Setting`), the lemmas of Kaplansky on the values of a polynomial near a limit, and the fact that the $p^n$-th power of each element of $K_E$ is in $B$. A defect step makes $p$ prime. So `CaseOneIrrational` follows from `RadicalComponentDistance` alone, by `Singularity.T1CutTranscendental.caseOneIrrational_of_radicalComponentDistance`. The module `T2RadicalBase` (#656) proves `RadicalComponentDistance` with no hypothesis, as `Singularity.T2RadicalBase.radicalComponentDistance_holds`. Its main step is `Singularity.T2RadicalBase.exists_radicalComponent_sub_lt`, which uses a value grading of the field in the place of the Hahn field $H_E$. So `CaseOneIrrational` is proved in Lean with no hypothesis, as `Singularity.T2RadicalBase.caseOneIrrational_holds`. The unnumbered block after the proof of Theorem 4.4.4 in Section 4.4 gives this route on paper.
2. `CaseOneRational`. The module `T2CaseOneRational` (#636) reduces the case to two named hypotheses, by `Singularity.T2CaseOneRational.caseOneRational_of_frobeniusDescent`. The first is `FrobeniusDescentRational`: some representative is the result of a Frobenius reduction at the weight $\delta$, in the form `Singularity.IsFrobeniusDescent` (Definition 4.3.10, Corollary 4.3.11 and the descent of Case 1). The second is `TieRational`: each representative satisfies Theorem 4.4.2 in its top form `Singularity.IsTopTie`. The step from these two to `CaseOneRational` is kernel 11 with the top form of the tie theorem (`caseOne_of_isFrobeniusDescent`). The module `T2TieRational` (#654) reduces `TieRational` to the named hypothesis `Singularity.T2TieRational.TameRootChange`, by `Singularity.T2TieRational.tieRational_of_tameRootChange`. `TameRootChange` is Lemma 4.3.4A (2) to (4) for the roots $y_i^d = z_i$ with $\gcd(d, p) = 1$: there is a field $L' \supseteq L$ such that $\theta_0$ is a coordinate of $L'$ over $B(y)$, $L'(\theta)/L'$ is a defect step, and the supremum of $\nu(\theta_0 - b)$ over $b \in B(y)$ is still $\delta$. The proof of the reduction is the root base form of Step 0 of Theorem 4.4.2. It takes $d = J - 1$ with $J = p^{e + 1}$ (`exists_pow_of_tie`, Lemma 4.2.27), so that $\delta$ is the value of an element of $B(y)$. It applies `Singularity.T1OddPart.tieValue_holds` over $B(y)$, and it descends to $B$ by Lemma 4.3.3 (`exists_eq_pow_of_coprime`). All the other steps of this reduction are proved in Lean.

So, for $p$ prime, Target T1 depends in Lean on two named hypotheses, and on nothing else: `FrobeniusDescentRational` and `TameRootChange`. No single Lean theorem takes exactly these two. `Singularity.T2RadicalBase.localUniformizationDefectOneFinitelyGenerated_of_caseOneRational` takes `CaseOneRational`, `caseOneRational_of_frobeniusDescent` gives `CaseOneRational` from `FrobeniusDescentRational` and `TieRational`, and `tieRational_of_tameRootChange` gives `TieRational` from `TameRootChange`. Neither of the two is proved in Lean at commit 93e9d2b, and Lean proofs of both are in progress. The module `T2RadicalBase` proves the analog `unionFrobeniusDescentRational_holds` over the union base of Target T2, and it says that the same proof applies to `FrobeniusDescentRational` with the field of roots $B(y)$ of Target T1, but this is not in `main`. The handbook proves `TameRootChange` on paper as Lemma 4.3.4A, in the field of Hahn series of Section 4.2, so in the setting of this section it needs the move of Proposition 4.5.12 (Remark 4.4.12). The property M of Theorem 4.1.1 is not a Lean target.

### The table

| Handbook result | Lean name | Module | Status |
|---|---|---|---|
| Theorem 4.1.1, local uniformization (Theorem 4.8.1) | `LocalUniformizationDefectOneFinitelyGenerated` | `DefectOneFinitelyGenerated` | statement only, not proved |
| Theorem 4.6.15, parts 2 and 3 (Proposition 4.8.3) | `localUniformizationDefectOneFinitelyGenerated_of_descent` | `T1LocalUniformization` (#562) | proved in main |
| Theorem 4.6.15, part 1, Remark 4.6.18 (Theorem 4.8.5) | `t1Descent_of_hypotheses` | `T1DescentAssembly` (#565) | proved in main |
| Lemma 4.5.1, B1 (Proposition 4.8.7) | `henselizationDense_holds` | `T1HenselizationDense` (#578) | proved in main |
| (M1), Volume 5, Corollary 4.5.6 (Proposition 4.8.8) | `isAlgebraicallyMaximalIn_henselization_of_isT1Setting` | `T1MonomialAlgMax` (#575) | proved in main |
| (M1) for the Hahn model | `isAlgebraicallyMaximalWithin_t1Base` | `T1KummerArtinSchreier` (#569) | proved in main |
| Root bounds of Lemmas 4.5.6 and 4.6.12 (Lemma 4.8.9) | `IsCoordinate.exists_le`, `valuation_hasseDeriv_mul_pow_le` | `T1Perturbation` (#573) | proved in main |
| Proposition 3.55.7, parts 1 and 2, B2 (Proposition 4.8.10) | `pBasisExists_holds` | `T1PBasisExists` (#567) | proved in main |
| Proposition 3.55.3, part 2, B3 (Proposition 4.8.11) | `completeCase_of_henselizationDense` | `T1MonomialAlgMax` (#575), `T1CompleteCase` (#571) | proved in main |
| Proposition 4.5.14, parts 2 and 3, B4 (Proposition 4.8.12) | `chainExists_of_henselizationDense` | `T1ChainTower` (#579) | proved in main |
| Proposition 4.5.14, part 4 | `exists_coordinate_of_chain` | `T1DescentAssembly` (#565) | proved in main from B5 |
| Lemma 4.5.18, B7 (Proposition 4.8.13) | `perturbation_of_two` | `T1PerturbationSeparable` (#576) | proved in main from B1 and `MonomialBaseMaximal` |
| Lemma 4.6.12, B8 (Proposition 4.8.14) | `taylorPoints_holds` | `T1Perturbation` (#573) | proved in main from B1 and `MonomialBaseMaximal` |
| `MonomialBaseMaximal` from (M1) | `monomialBaseMaximal_holds` | `T1Assembly` (#593) | proved in main |
| Proposition 4.5.12, B5 (Proposition 4.8.16) | `defectStep_of_dominance` | `T1DefectStep` (#570) | proved in main from the two forms of dominance |
| Proposition 4.5.12, part 2 | `isCoordinate_sup_of_dominant` | `T1DefectStep` (#570) | proved in main |
| Theorem 4.4.4, $\delta \in \Gamma_B$ (Proposition 4.8.17) | `dominanceAtValue_of_tieValue` | `T1DominanceInputs` (#586) | proved in main from `TieValue` |
| Theorem 4.4.4, $\delta \in \Gamma_B$ (Proposition 4.8.17) | `dominanceAtValue_holds` | `T1OddPart` (#620) | proved in main |
| Theorem 4.4.2, Steps 1, 3 and 4 (Remark 4.8.21) | `tieValue_holds` | `T1TieValue` (#595) | proved in main from `TieRootObstruction` |
| `TieRootObstruction` (Remark 4.8.21) | `tieRootObstruction_of_oddPartObstruction` | `T1TieRootObstruction` (#599) | proved in main from `OddPartObstruction` |
| Theorem 5.7.9, Step 2, over $k(z)^h$ (Remark 4.8.21) | `oddPartObstruction_holds` | `T1OddPart` (#620) | proved in main |
| Theorem 4.4.2 (Remark 4.8.21) | `tieRootObstruction_holds`, `tieValue_holds` | `T1OddPart` (#620) | proved in main |
| $B = k(z)^h$ is the union base of the Laurent monomials | `unionBase_monomialHom`, `injective_valuation_monomialHom` | `T1OddPart` (#620) | proved in main |
| Theorem 5.7.15, part 1, with Lemmas 5.7.12 to 5.7.14 | `exists_one_lt_le_valuation`, `tieOddDistance_unionBase` | `T2TieOddDistance` (#616) | proved in main |
| Lemma 4.4.1 | `exists_auxiliary_root_of_tie` | `T1TieTheorem` (#516) | proved in main |
| Theorem 4.4.2 from Lemma 4.4.1 and Steps 5 and 6 | `tie_value_mem_pGroup` | `T1TieTheorem` (#516), `T1TieLink` | proved in main from `TieObstruction` |
| Theorem 4.4.4, $\delta \notin \Gamma_B$ (Proposition 4.8.18) | `dominanceOffValue_of_cases` | `T1DominanceOffValue` (#587) | proved in main from three statements |
| Theorem 4.4.4, $\delta \notin \Gamma_B$ (Proposition 4.8.18) | `dominanceOffValue_of_caseOne_of_subCaseTwoB` | `T1DominanceOffCases` (#613) | proved in main from `CaseOneDichotomy` and `SubCaseTwoB` |
| Theorem 4.4.4, $\delta \notin \Gamma_B$ (Proposition 4.8.18) | `dominanceOffValue_of_caseOne` | `T1SubCaseTwoB` (#623) | proved in main from `CaseOneDichotomy` |
| Theorem 4.4.4, $\delta \notin \Gamma_B$ (Proposition 4.8.18) | `dominanceOffValue_of_caseOne_cases` | `T1SubCaseTwoB` (#623), `T1CaseOne` (#618) | proved in main from `CaseOneIrrational` and `CaseOneRational` |
| Theorem 4.4.4, Case 1, the two cases (Definition 4.8.20) | `caseOneDichotomy_iff`, `caseOneDichotomy_of_cases` | `T1CaseOne` (#618) | proved in main |
| Theorem 4.4.4, Case 1, Lemma X in the cut form | `exists_valuation_eq_pow_of_cut`, `valuation_eq_pow_of_not_isGLB` | `T1CaseOneIrrational` (#633) | proved in main |
| Theorem 4.4.4, Case 1, $\delta \notin \mathbb{Q}\Gamma_B$ (Remark 4.8.23) | `caseOneIrrational_of_oddDominantRepresentative` | `T1CaseOneIrrational` (#633) | proved in main from `OddDominantRepresentative` |
| Kernels 10 and 11 in the cut form, no ties (Section 4.4, the block after Theorem 4.4.4) | `exists_frobeniusReduction_isCutLinearlyDominant`, `isCutLinearlyDominant_of_negativeDescent`, `isTieFreeCut_of_comap_eq` | `T1CutKernels` (#638) | proved in main |
| A good centre and the passage to $f^0$ (Section 4.4, the block after Theorem 4.4.4) | `exists_goodCentre_of_cut`, `isCutLinearlyDominant_of_negativeDescent_of_componentDistance`, `forall_endpointWeight_pow_le_of_componentDistance` | `T2GoodCentreCut` (#640) | proved in main |
| A good centre over $B$, fact (F2) in the cut form ($\mu' \le 0$) | `exists_isCutGoodCentre_of_cut`, `one_lt_endpointWeight_of_cut` | `T1CaseOneOddDominant` (#644) | proved in main |
| Theorem 4.4.4, Case 1, $\delta \notin \mathbb{Q}\Gamma_B$, the route of Section 4.4 | `exists_isCutLinearlyDominant_of_goodCentre`, `oddDominantRepresentative_of_cutValueConstant`, `caseOneIrrational_of_cutValueConstant` | `T1CaseOneOddDominant` (#644) | proved in main from `CutValueConstant`, `RadicalComponentDistance` and `CutTaylorBound` |
| Corollary 4.2.24 in the cut form, over an algebraically maximal base | `cutEventually_valuation_eval_eq_of_isAlgebraicallyMaximalIn` | `T1CutTranscendental` (#653) | proved in main |
| Lemma 4.2.26, the lower half, in the cut form | `exists_valuation_hasseDeriv_mul_pow_lt_sub_of_isAlgebraicallyMaximalIn` | `T1CutTranscendental` (#653) | proved in main |
| Theorem 4.4.4, Case 1, $\delta \notin \mathbb{Q}\Gamma_B$ (Remark 4.8.23) | `oddDominantRepresentative_of_radicalComponentDistance`, `caseOneIrrational_of_radicalComponentDistance` | `T1CutTranscendental` (#653) | proved in main from `RadicalComponentDistance` |
| Theorem 4.4.4, Case 1, $\delta \in \mathbb{Q}\Gamma_B \setminus \Gamma_B$ (Remark 4.8.23) | `caseOneRational_of_frobeniusDescent`, `caseOne_of_isFrobeniusDescent` | `T2CaseOneRational` (#636) | proved in main from `FrobeniusDescentRational` and `TieRational` |
| Corollary 4.3.11 (1) to (5) over a base with a graded $p$-basis | `exists_isFrobeniusDescent_of_radical` | `T2RadicalBase` (#656) | proved in main |
| Lemmas A3.15 and A3.16 with Corollary 4.3.11 (1) and (5), over $K_E$ (Remark 4.8.23) | `exists_radicalComponent_sub_lt`, `radicalComponentDistance_holds` | `T2RadicalBase` (#656) | proved in main |
| Theorem 4.4.4, Case 1, $\delta \notin \mathbb{Q}\Gamma_B$ (Remark 4.8.23) | `caseOneIrrational_holds` | `T2RadicalBase` (#656) | proved in main |
| Theorem 4.4.2, Step 0 with the root base, $\delta \in \mathbb{Q}\Gamma_B \setminus \Gamma_B$ (Remark 4.8.23) | `tieRational_of_tameRootChange` | `T2TieRational` (#654) | proved in main from `TameRootChange` |
| Lemma 4.2.27 at a lower bound of the distance, Lemma 4.3.3 | `exists_pow_of_tie`, `exists_eq_pow_of_coprime` | `T2TieRational` (#654) | proved in main |
| Proposition 4.6.2, Proposition 4.6.4, B6 (Proposition 4.8.19) | `tameDescent_holds` | `T1TameComponent` (#585) | proved in main from two statements, B1 and B7 |
| Proposition 4.6.2, Proposition 4.6.4, B6 (Proposition 4.8.19) | `tameComponent_of_prime`, `tameDescent_of_prime` | `T1ConjugateSwap` (#611) | proved in main for $p$ prime |
| Lemma 4.5.7, part 1 | `exists_dominant` | `T1ConjugateSwap` (#611) | proved in main |
| Lemma 4.5.8 | `exists_approx` | `T1ConjugateSwap` (#611) | proved in main, with the density and an archimedean value group as hypotheses |
| Lemma 4.5.10 with $\beta_1 = 0$ | `isCoordinate_eval` | `T1ConjugateSwap` (#611) | proved in main, with (M1) for $B$ as a hypothesis |
| Lemmas 4.5.8 and 4.5.11 | `exists_conjugate_approx` | `T1ConjugateSwap` (#611) | proved in main, with (M1) for $B$, the density and an archimedean value group as hypotheses |
| Proposition 4.6.2, Steps 4 and 5 | `isCoordinate_of_component`, `tameDescent_of_tameComponent` | `T1ChainTameDescent` (#574) | proved in main |
| Theorem 4.4.2 | `TieValue` | `T1DominanceAtValue` (#584) | proved in main (`tieValue_holds`, #620) |
| Theorem 5.7.9, Step 2, over $k(z)^h$ | `OddPartObstruction` | `T1TieRootObstruction` (#599) | proved in main (`oddPartObstruction_holds`, #620) |
| Theorem 4.4.4, Case 1 and the reduction | `CaseOneDichotomy` | `T1DominanceOffValue` (#587) | open hypothesis, equivalent to the next two rows (`caseOneDichotomy_iff`, #618), so equivalent to `CaseOneRational` (#656) |
| Theorem 4.4.4, Case 1, $\delta \notin \mathbb{Q}\Gamma_B$ | `CaseOneIrrational` | `T1CaseOne` (#618) | proved in main (`caseOneIrrational_holds`, #656) |
| Theorem 4.4.4, Case 1, $f^0$ with $M(f^0) = \{1\}$ in the cut form | `OddDominantRepresentative` | `T1CaseOneIrrational` (#633) | follows from `RadicalComponentDistance` (#653), which is proved (#656) |
| Corollary 4.2.24 in the cut form, over $B$ | `CutValueConstant` | `T1CaseOneOddDominant` (#644) | proved in main for $p$ prime (`cutValueConstant_holds`, #653) |
| Lemma 4.2.26, the lower half, in the cut form, over $K_E$ | `CutTaylorBound` | `T1CaseOneOddDominant` (#644) | proved in main for $p$ prime (`cutTaylorBound_holds`, #653) |
| Lemmas A3.15 and A3.16 with Corollary 4.3.11 (1), over $K_E$ | `RadicalComponentDistance` | `T1CaseOneOddDominant` (#644) | proved in main (`radicalComponentDistance_holds`, #656) |
| Theorem 4.4.4, Case 1 with Theorem 4.4.2, $\delta \in \mathbb{Q}\Gamma_B \setminus \Gamma_B$ | `CaseOneRational` | `T1CaseOne` (#618) | open hypothesis, follows from the next two rows (#636) |
| Definition 4.3.10 and Corollary 4.3.11, the Frobenius reduction, $\delta \in \mathbb{Q}\Gamma_B \setminus \Gamma_B$ | `FrobeniusDescentRational` | `T2CaseOneRational` (#636) | open hypothesis |
| Theorem 4.4.2 in its top form, $\delta \in \mathbb{Q}\Gamma_B \setminus \Gamma_B$ | `TieRational` | `T2CaseOneRational` (#636) | open hypothesis, follows from `TameRootChange` (`tieRational_of_tameRootChange`, #654) |
| Lemma 4.3.4A, parts 2 to 4, the root base $B(y)$ with $y_i^d = z_i$ and $\gcd(d, p) = 1$ | `TameRootChange` | `T2TieRational` (#654) | open hypothesis |
| Theorem 4.4.4, Case 2 | `CaseTwoOffValue` | `T1DominanceOffValue` (#587) | proved in main (`caseTwoOffValue_holds`, #623; from `SubCaseTwoB` by `caseTwoOffValue_of_subCaseTwoB`, #613) |
| Theorem 4.4.4, Sub-case 2b | `SubCaseTwoB` | `T1DominanceOffCases` (#613) | proved in main (`subCaseTwoB_holds`, #623) |
| Theorem 4.4.4, Sub-case 2b, the second proof, the leading monomial and steps (a) and (b) | `exists_valuation_eq_pow`, `dvd_of_pow_eq_pow` | `T1SubCaseTwoB` (#623) | proved in main |
| Theorem 4.4.4, Sub-case 2b, the second proof, step (h) | `exists_sub_le_of_pow_sub_le` | `T1SubCaseTwoB` (#623) | proved in main |
| (M1) for the base | `BaseAlgebraicallyMaximal` | `T1DominanceOffValue` (#587) | proved in main (`baseAlgebraicallyMaximal_holds`, #613) |
| Lemmas 4.5.8 and 4.5.11, Step 1 of Proposition 4.6.2 | `ConjugateApproximation` | `T1TameComponent` (#585) | proved in main for $p$ prime (`conjugateApproximation_holds`, #611) |
| Lemma 4.5.10 with $\beta_1 = 0$ | `SwapCoordinate` | `T1TameComponent` (#585) | proved in main for $p$ prime (`swapCoordinate_holds`, #611) |
| Assembly (Theorem 4.8.22) | `localUniformizationDefectOneFinitelyGenerated_of_open` | `T1Assembly` (#593) | in main, from the six statements |
| Assembly with the five proved statements (Theorem 4.8.22) | `localUniformizationDefectOneFinitelyGenerated_of_caseOneDichotomy`, `localUniformizationDefectOneFinitelyGenerated_of_caseOne` | `T1Final` (#624) | in main for $p$ prime, from `CaseOneDichotomy`, or from `CaseOneIrrational` and `CaseOneRational` |
| Assembly (Theorem 4.8.22, Remark 4.8.23) | `localUniformizationDefectOneFinitelyGenerated_of_radicalComponentDistance` | `T1CutTranscendental` (#653) | in main for $p$ prime, from `RadicalComponentDistance` and `CaseOneRational`; not a proof of Target T1 |
| Assembly (Theorem 4.8.22, Remark 4.8.23) | `localUniformizationDefectOneFinitelyGenerated_of_caseOneRational` | `T2RadicalBase` (#656) | in main for $p$ prime, from `CaseOneRational`; not a proof of Target T1 |

### What this section does not prove

- Target T1 is not proved in Lean. Theorem 4.8.22 proves it from the six statements of Definition 4.8.20. One of them, `CaseOneDichotomy`, is still open in Lean: its case `CaseOneIrrational` is proved (#656), and its case `CaseOneRational` is open (Remark 4.8.23). For $p$ prime, Lean proves Target T1 from `CaseOneRational` (#656), `CaseOneRational` from `FrobeniusDescentRational` and `TieRational` (#636), and `TieRational` from `TameRootChange` (#654). The two named hypotheses `FrobeniusDescentRational` and `TameRootChange` are not proved in Lean. Lean proofs of both are in progress.
- This section does not prove `FrobeniusDescentRational` or `TameRootChange` in the setting of Section 4.8. The handbook proofs (Corollary 4.3.11 and Lemma 4.3.4A) go through the Hahn field and the move of Proposition 4.5.12.
- This section does not give new proofs of the six statements. It gives the places where the handbook proves them.
- The property M of Theorem 4.1.1 is not in Lean.
- Local uniformization in characteristic $p$ in dimension 4 or more is open in general. This section does not prove it.

### Status

- The Lean statements, names, modules and pull requests in this section were read from tamnd/singularity-lean at commit 93e9d2b of `main` (after #654 and #656). The Lean proofs were not run for this section. Later pull requests of tamnd/singularity-lean are not described in this section.
- The proofs of Propositions 4.8.7, 4.8.8, 4.8.11, 4.8.13, 4.8.14, 4.8.16, 4.8.18 and 4.8.19 are the Lean proofs, written in the language of this chapter. Their author checked them against the Lean files. No second reader has checked this section.
- Section 3.55, "The Lean proof of (M1)", step 3, and the Lean documentation of `T1MonomialAlgMax` cited Volume 5, Theorem 4.5.24 for the conjugacy of valuations. This citation was wrong: Theorem 4.5.24 is a second proof of algebraic maximality. Both now cite [Kuh-book] for the conjugacy.
- Older texts of Sections 3.55, 4.4 and 4.5 called #570 to #579 open. These pull requests are merged into `main`, and these sections now say so.
- An older text of this section called #593 an open pull request, and called `BaseAlgebraicallyMaximal`, `ConjugateApproximation`, `SwapCoordinate` and `CaseTwoOffValue` open hypotheses. The pull requests #593, #599, #611 and #613 are merged into `main`, and this section now says so.
- An older text of this section called `TieValue`, `OddPartObstruction`, `CaseTwoOffValue` and `SubCaseTwoB` open hypotheses, and called `CaseOneDichotomy` a single open statement. The pull requests #616, #618, #620 and #623 are merged into `main`. They prove the first four statements and split `CaseOneDichotomy` into `CaseOneIrrational` and `CaseOneRational`, and this section now says so. These two statements are open in Lean.
- An older text of this section described `main` at commit 93f2e9e (after #623), and it said that no Lean theorem joins the five proved statements to Theorem 4.8.22. The pull requests #624, #633, #636, #638, #640, #644 and #653 are merged into `main`. #624 joins the five proved statements to Theorem 4.8.22. The others reduce the two Case 1 statements to `RadicalComponentDistance`, `FrobeniusDescentRational` and `TieRational`, and #653 proves `CutValueConstant` and `CutTaylorBound` for $p$ prime. This section now says so. These three named hypotheses are open in Lean, and Target T1 is not proved in Lean.
- An older text of this section described `main` at commit 57c7a3b (after #653), and it called `RadicalComponentDistance`, `FrobeniusDescentRational` and `TieRational` the open inputs. The pull requests #654 and #656 are merged into `main`. #656 proves `RadicalComponentDistance` and `CaseOneIrrational` with no hypothesis, and it gives Target T1 for $p$ prime from `CaseOneRational` alone. #654 reduces `TieRational` to `TameRootChange`, which is Lemma 4.3.4A (2) to (4). This section now says so. The open inputs are `FrobeniusDescentRational` and `TameRootChange`, and Target T1 is not proved in Lean.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. The best approximation in an algebraically maximal field, used in Lemma 4.8.9.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. The conjugacy of the extensions of a valuation to a normal extension, used in Proposition 4.8.8.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Theorem 1.5 covers the case of Proposition 4.8.11, as Section 3.55 explains.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Used through Volume 5, Corollary 4.5.6, which Proposition 4.8.8 replaces in Lean.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used in Lemma 4.6.14, and so in Proposition 4.8.3.
- The tracking issue of the Lean proof is tamnd/singularity-lean#509. Its items B1 to B8 are the fields of Definition 4.8.4.
