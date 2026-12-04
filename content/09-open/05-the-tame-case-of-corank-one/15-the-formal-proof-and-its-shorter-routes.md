---
title: The formal proof and its shorter routes
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof and its shorter routes

This section describes the Lean proof of Theorem 5.1.1 in the project tamnd/singularity-lean (tracking issue tamnd/singularity-lean#580). When this section was written, the formal proof was not complete. Section 5.18 gives the complete formal proof for a prime $p$ (the module `T2Proof`, #698). Lean reduces Theorem 5.1.1 to the statement of Target T1 and to fourteen named statements B1 to B14. Target T1 is now proved in Lean for $p$ prime (Section 4.8). Its property M is also proved in Lean for $p$ prime (Theorem 4.8.24, `T1PropertyM.propertyMDefectOneFinitelyGenerated_holds`, #712), from the descent of Target T1 with B13 and B14. That proof does not use B6. Each of B1 to B14 is now proved in Lean, some of them only for $p$ prime (Section 5.17 gives B12). Remark 5.15.1 gives the map. Four of the Lean proofs take a shorter route than the handbook. Each of them avoids an input of the handbook proof, for example the Hahn field or a count of subgroups. We give these four proofs in mathematical language: (a) Lemma 5.5.2, part 3; (b) Lemma 3.55.18; (c) the dominance at a value and Case 2 off the values in Proposition 5.4.9; (d) the tame descent of Proposition 5.4.12. The last part says what this section does not prove.

### Conventions

Lean writes valuations multiplicatively, and a smaller value means a nearer point. We translate each Lean statement into the additive valuation $\nu$ of this chapter. So a greatest lower bound in Lean is a supremum here. Each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean, and we write a Lean name without the prefix `Singularity.`. A number like #631 is a pull request of tamnd/singularity-lean. "In main" means the commit 8b96021 of the branch main (after #672). In Lean the function field is called $K$ and the number of monomials is called $r$. In this section they are the field $F$ and the number $m$ of Theorem 5.1.1.

We use the setting of Section 5.4. So $G = \Gamma_F$, the values $g_i = \nu(x_i)$ form a basis of $G/pG$ over $\mathbb{F}_p$, $\Gamma = \bigoplus_i\mathbb{Z}g_i$, $\varphi \colon G \to (F^h)^\times$ is the map of Lemma 3.55.11 with $x^g = \varphi(g)$, and $B = K_G^h$. Let $n_0 \ge 1$ be prime to $p$, let $G' = n_0^{-1}G$, and let $\varphi'$ extend $\varphi$ to $G'$ as in Lemma 5.4.1. We write $x^{g'} = \varphi'(g')$ for $g' \in G'$, $K' = K_{G'}^h$ and $M = F^h(x^{G'})$. Lean writes $\psi(u) = x^{u/n_0}$ for $u \in G$. So $\psi(u)^{n_0} = \varphi(u)$, and the field $K'$ is `unionBase k W ψ` in Lean. The map $g' \mapsto \nu(x^{g'}) = g'$ is injective. So a finite sum $\sum_gc_gx^g$ with $c_g \in k$ and pairwise distinct $g \in G'$ has the value $\min\{g : c_g \ne 0\}$ (Lemma 5.4.1, part 2, and Lemma 5.7.12, part 1). We call this fact (V). Let $\Lambda = k[x^{G'}]$ be the ring of these finite sums. A sum is *odd* if none of its exponents lies in $pG'$ (Section 5.7).

For a subfield $B_1 \subseteq \Omega$ and $\theta \in \Omega$ we put $\operatorname{dist}(\theta, B_1) = \sup_{b \in B_1}\nu(\theta - b)$. An element $\theta$ is a *coordinate of $L$ over $B_1$* (`T2Assembly.IsCoordinateOver`) if $\theta$ is transcendental over $B_1$, $L = B_1(\theta)^h$, each value and each residue of $L$ is a value and a residue of $B_1$, and some $y \in \Omega^\times$ has $\nu(\theta - b) \le \nu(y)$ for each $b \in B_1$. So the distance is a real number. A *defect step* $L(\theta) | L$ (`T1DefectStep.IsDefectStep`) has $\wp(\theta) \in L$, $\theta \notin L$, and $L(\theta) | L$ immediate. For $f \in K'[X]$ we write $f^{[j]}$ for the Hasse derivatives and $\beta_j = \nu(f^{[j]}(\theta_0))$. A *representative* of a defect step $L(\theta) | L$ with $L = K'(\theta_0)^h$ is a pair $(f, c)$ with $f \in K'[X]$, $c \in L$ and $f(\theta_0) = \wp(\theta - c)$.

An element $w \in \Omega$ has the *support* $(a_n, c_n)_{n \ge 1}$ (`T2Assembly.IsSupport`) if $c_n \in k^\times$, $a_1 < a_2 < \cdots$ in $G$, $\nu(w - w_{(n)}) = a_{n + 1}$ for each $n \ge 0$ with $w_{(n)} = \sum_{i \le n}c_ix^{a_i}$, and for each $b \in B$ there is $n$ with $a_n > \nu(w - b)$. Lean counts from $0$, and we count from $1$. We put $G_w = \Gamma + \sum_n\mathbb{Z}a_n$. Lemma 5.15.5, part 1, shows that the support is unique, so $G_w$ depends only on $w$. In Section 3.55 this group is $G(w)$.

### The map

**Remark 5.15.1 (the map of the formal proof).** The main theorems are in the module `T2Assembly`. The theorem `T2Assembly.localUniformizationTameCorankOne_of_hypotheses` gets local uniformization from the fourteen statements `T2Assembly.T2Hypotheses p r` and the statement of Target T1. It splits on the value group $G$. If $G$ is finitely generated, then it uses Target T1. If not, then it uses B12 and `T1EtaleLift.hasLocalUniformization_of_denseSubfield`. The theorem `T2Assembly.localUniformizationTameCorankOne_of_descentHypotheses` replaces the statement of Target T1 by the eight statements `T1DescentAssembly.DescentHypotheses p r` of Section 4.8. The theorem `T2Assembly.propertyMTameCorankOne_of_hypotheses` gets the property M from B13 or B12, and then B14. The table gives the state of each input in main. "Proved for $p$ prime" means that the Lean theorem has the hypothesis that $p$ is prime.

| Item | Lean statement | Handbook statement | State in main | Lean proof |
|---|---|---|---|---|
| B0 | `LocalUniformizationDefectOneFinitelyGenerated` | Target T1 (Theorem 4.8.1) | proved for $p$ prime | `T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (#667), through `DescentHypotheses` and `T1DescentAssembly.localUniformizationDefectOneFinitelyGenerated_of_hypotheses` |
| B1 | `PBasisExists` | Proposition 3.55.7, part 1 | proved | `T2PBasis.pBasisExists_holds` (#617) |
| B2 | `MonomialSection` | Lemma 3.55.11 | proved | `T2MonomialSection.monomialSection_holds` (#617) |
| B3 | `CompleteChoice` | Lemma 3.55.18, the first part of the proof of Proposition 3.55.19, Theorem 5.8.3, part 1 | proved for $p$ prime | `T2SupportChoice.completeChoice_holds` (#642), from `T2SupportChoice.supportChoice_holds` (#642) and `T2CompleteChoice.completeChoice_of_supportChoice` with `T2CompleteChoice.le_henselization_of_closure_eq_top` (#629) |
| B4 | `CompleteSupport` | Lemma 3.55.15, part 4 | proved | `T2SupportSequence.completeSupport_holds` (#607) |
| B5 | `ChainExists` | Proposition 5.4.10 | proved for $p$ prime | `T2ChainExists.chainExists_holds` (#645), with `exists_root_hom` for the root monomials $\psi$ and `exists_sum_of_mem_sup` and `exists_max` for the coset decomposition of Lemma 5.4.5; the induction of step (f) is `T2Assembly.exists_coordinate_of_chain` |
| B6 | `DefectStep` | Proposition 5.4.9 | proved | `T2CaseOneIrrational.defectStep_holds` (#672), from `T2CaseOneIrrational.caseOneDichotomy_holds` (Theorem 5.16.10) and `T2DominanceAtValue.defectStep_of_caseOne`, with `T2DefectStep.defectStep_of_cases` (#625), `T2Dominance.caseTwoOffValue_holds` (#635) and `T2DominanceAtValue.dominanceAtValue_holds` (#641) |
| B7 | `TameDescent` | Proposition 5.4.12 with Lemma 5.4.11 | proved for $p$ prime | `T2ConjugateSwap.tameDescent_holds` (#637), from `T2TameDescent.tameDescent_of_prime` (#632), `T2ConjugateSwap.conjugateApproximation_holds` and `T2ConjugateSwap.swapCoordinate_holds` |
| B8 | `SupportSequence` | Lemma 5.5.1, part 2 | proved | `T2SupportSequence.supportSequence_holds` (#607) |
| B9 | `Perturbation` | Lemma 5.4.3 | proved for $p$ prime | `T2UnionPerturbation.perturbation_holds` (#615, with #606) |
| B10 | `MonomialChange` | Theorem 5.5.3, step 2, with Lemma 5.5.2, part 3 | proved for $p$ prime | `T2SupportFiniteIndex.monomialChange_holds` and `T2SupportFiniteIndex.supportFiniteIndex_holds` (#631) |
| B11 | `RationalSubfield` | Lemma 5.5.2, parts 1 and 2 in the form used, Theorem 5.5.3, step 4 | proved | `T2RationalSubfield.rationalSubfield_holds` (#612) |
| B12 | `ChainM` | Lemma 5.5.6, Proposition 5.5.8 | proved | `T2MonomialTransform.chainM_holds` (#675, Section 5.17), which is `T2ChartStep.chainM_of_monomialTransform` (#664) applied to `T2MonomialTransform.monomialTransform` (Theorem 5.17.6, the statement `MonomialTransform`, that is Lemma 5.13.7 with a valuation as in part 2); `chainM_of_monomialTransform` is `T2ChainCharts.chainM_of_chartStep` (#647) with `T2ChartStep.chartStep_of_monomialTransform`; also `T2ChainCharts.hasFullCharts_zero` for level $0$ and `T2KeyChain.keyChain_holds` (#643) |
| B13 | `FiniteChainM` | Proposition 5.9.2, Lemma 5.9.3 | proved for each prime $p$ | `T2FiniteChainM.finiteChainM_holds_of_prime` (#610) |
| B14 | `Transfer` | Theorem 5.10.3 | proved | `T2Transfer.transfer_holds` (#602) |

The Lean form of B11 asks for less than Lemma 5.5.2, part 2: Lean does not state that the value group of $k(x, W)$ equals $G_W$. The Lean form of B7 asks only for a coordinate of $F^h$ over $B$, without the distance formula of Proposition 5.4.12. The algebraic maximality of the union base (Theorem 5.11.3, part 1) is proved in Lean for $p$ prime (`T2UnionMaximal.isAlgebraicallyMaximalIn_unionBase`, #606). The statement that the union base is defectless (Theorem 5.11.9) is not proved in Lean. B13 for the characteristic $0$ needs the statement `T1CompleteCase.MonomialAlgebraicallyMaximal 0 r`. Section 5.19 proves it (Corollary 5.19.3). In the setting of Theorem 5.1.1 the number $p$ is a prime, so the hypothesis "$p$ prime" of the Lean theorems is always true there.

### Route (a): the finite index of the group of a support

In this route $s \in F$ is a coordinate of $F^h$ over $B$ with the support $(a_n, c_n)$, and $s_{(n)} = \sum_{i \le n}c_ix^{a_i}$. The handbook proof of Lemma 5.5.2, part 3, uses part 2 of that lemma. The proof below uses only best approximations of algebraic elements.

**Lemma 5.15.2 (the partial sums and an algebraic element).** Let $\beta \in \Omega$.

1. If $a_{n + 1} > \nu(\beta - s_{(n)})$, then $\nu(s - \beta) = \nu(s_{(N)} - \beta)$ for each $N \ge n$.
2. If $\beta$ has a best approximation $b \in B$, that is $\nu(\beta - b) \ge \nu(\beta - b')$ for each $b' \in B$, then some $n$ has $a_{n + 1} > \nu(\beta - s_{(n)})$.
3. Let $p$ be a prime. If $\beta$ is algebraic over $B$, then $\beta$ has a best approximation in $B$. So the conclusion of part 1 holds for some $n$.

Status: a result of this project. It is elementary, and we do not claim that it is new. It had no check by a reader of the project who did not write it.

*Proof.* (1) Let $N \ge n$. Then $\nu(s_{(N)} - s_{(n)}) \ge a_{n + 1}$ and $\nu(s - s_{(n)}) = a_{n + 1}$. Both are larger than $\nu(\beta - s_{(n)})$. So $\nu(s - \beta) = \nu(s_{(n)} - \beta) = \nu(s_{(N)} - \beta)$.

(2) Assume that $a_{n + 1} \le \nu(\beta - s_{(n)})$ for each $n$. The support gives $m$ with $a_{m + 1} > \nu(s - b)$. Now $s - b = (s - s_{(m)}) + (s_{(m)} - \beta) + (\beta - b)$. The first term has the value $a_{m + 1}$. The second term has a value at least $a_{m + 1}$ by the assumption. The third term has a value at least $\nu(\beta - s_{(m)}) \ge a_{m + 1}$, because $s_{(m)} \in B$ and $b$ is a best approximation. So $\nu(s - b) \ge a_{m + 1}$, which is false. The argument holds also for $\beta \in B$.

(3) The field $B$ is algebraically maximal for $p$ prime (Theorem 5.11.3, part 1). By [Kap42] (Theorem 4.2.6), an element algebraic over an algebraically maximal field has a best approximation in it: otherwise a pseudo Cauchy sequence in $B$ without a limit in $B$ has $\beta$ as a limit, it is of algebraic type, and it gives a proper immediate algebraic extension of $B$. $\square$

*Lean.* Part 1 is `T2SupportFiniteIndex.valuation_sub_eq_of_lt`, and parts 2 and 3 are `T2SupportFiniteIndex.exists_valuation_sub_lt` (#631), with the hypothesis that $p$ is prime for part 3.

**Lemma 5.15.3 (values of polynomials in $s$).** Let $p$ be a prime, let $H \subseteq G$ be a subgroup that contains $\Gamma$ and each $a_n$, and let $R = k[x^H]$ be the $k$-span of the monomials $x^h$ with $h \in H$. Then each nonzero element of $R[s]$ has its value in $H$. In particular the value group of $k(x, s)$ lies in $G_s$.

Status: a result of this project. We do not claim that it is new. It had no check by a reader of the project who did not write it.

*Proof.* By (V), a nonzero element of $R$ has its value in $H$. Let $P \in R[X]$ be nonzero, and write $P = c\prod_j(X - \beta_j)$ in $\Omega[X]$, with $c \in R$ and $\beta_j$ algebraic over $B$. By Lemma 5.15.2, parts 1 and 3, there is $N$ with $\nu(s - \beta_j) = \nu(s_{(N)} - \beta_j)$ for each $j$. So $\nu(P(s)) = \nu(c) + \sum_j\nu(s - \beta_j) = \nu(P(s_{(N)}))$. The element $s$ is transcendental over $B \supseteq R$, so $P(s) \ne 0$, and so $P(s_{(N)}) \ne 0$. Since $c_i \in k$ and $a_i \in H$, we have $s_{(N)} \in R$ and $P(s_{(N)}) \in R$. So $\nu(P(s)) \in H$. Take $H = G_s$. Then $x_i = x^{g_i} \in R$, so each element of $k(x, s)^\times$ is a quotient of two nonzero elements of $R[s]$, and its value lies in $G_s$. $\square$

*Lean.* `T2SupportFiniteIndex.exists_valuation_eval_eq` (the equality $\nu(P(s)) = \nu(P(s_{(N)}))$), `exists_valuation_eq_of_mem_adjoin` and `exists_valuation_eq_of_mem_adjoin_insert` (#631).

**Theorem 5.15.4 (Lemma 5.5.2, part 3).** Let $p$ be a prime, and let $s \in F$ be a coordinate of $F^h$ over $B$ with a support. Then $F | k(x, s)$ is finite, and $(G : G_s) \le [F : k(x, s)]$.

Status: a result of this project, with cited input [Kap42, Theorem 3] (Theorem 4.2.6) and Theorem 5.11.3, part 1. The proof is new, and it is not yet in a journal. It had no check by a reader of the project who did not write it.

*Proof.* The element $s$ is transcendental over $B \supseteq k(x)$, so $x_1, \dots, x_m, s$ are algebraically independent over $k$. Since $\operatorname{trdeg}_kF = m + 1$ and $F | k$ is finitely generated, $F | k(x, s)$ is finite. By Lemma 5.15.3 the value group of $k(x, s)$ lies in $G_s$. The fundamental inequality for the finite extension $F | k(x, s)$ gives $(G : G_s) \le (G : \Gamma_{k(x, s)}) \le [F : k(x, s)]$. $\square$

The proof uses neither part 2 of Lemma 5.5.2, nor the algebraic maximality of $h(k(x^{G_s}))$, nor Theorem 4.2.6 over that field. It uses Theorem 4.2.6 only over $B$.

*Lean.* `T2SupportFiniteIndex.supportFiniteIndex_holds` (#631), with the hypothesis that $p$ is prime. The Lean statement `T2RationalSubfield.SupportFiniteIndex` says only that $G_s$ has a finite index in $G$. The bound comes from `UnionLevels.relIndex_le_relfinrank`. Then `T2RationalSubfield.monomialChange_of_supportFiniteIndex` gives B10 (`T2SupportFiniteIndex.monomialChange_holds`).

### Route (b): the choice of $t'$ by strong induction

In this route $t \in F$ has these properties: $x_1, \dots, x_m, t$ are algebraically independent over $k$, $F | k(x, t)$ is separable, and each element of $F$ is a limit of elements of $B$ (this is $F \subseteq C$ of Section 3.55, Proposition 3.55.16). By B4 (Lemma 3.55.15, part 4) each $w \in F$ with $x, w$ algebraically independent has a support. The handbook proof of Lemma 3.55.18 uses the Hahn field, perturbations $t + \varepsilon^pw$ and a count of the subgroups of prime index (Lemma 3.55.6, part 3). The proof below uses finite sums of monomials and a pigeonhole argument.

**Lemma 5.15.5 (the support and the index).**

1. An element $w \in \Omega$ has at most one support.
2. Let $w \in F$ be a limit of elements of $B$ with a support $(a_n, c_n)$, with $x, w$ algebraically independent. Then $a_n \to \infty$, the value group of $k(x, w)$ lies in $G_w$, and $(G : G_w) \le [F : k(x, w)] < \infty$.

Status: elementary. We give the proof, and we do not claim that it is new. It had no check by a reader of the project who did not write it.

*Proof.* (1) Let $(a_n, c_n)$ and $(a'_n, c'_n)$ be supports of $w$. Assume that they agree for $i \le n$. Then $w_{(n)} = w'_{(n)}$, so $a_{n + 1} = \nu(w - w_{(n)}) = a'_{n + 1}$. If $c_{n + 1} \ne c'_{n + 1}$, then $(c_{n + 1} - c'_{n + 1})x^{a_{n + 1}} = (w - w'_{(n + 1)}) - (w - w_{(n + 1)})$ has a value larger than $a_{n + 1}$, but by (V) its value is $a_{n + 1}$. So $c_{n + 1} = c'_{n + 1}$, and induction gives the claim.

(2) Let $\gamma$ be real. Some $b \in B$ has $\nu(w - b) > \gamma$, and some $a_n$ is larger than $\nu(w - b)$. Since the $a_n$ increase, $a_n \to \infty$. Let $R = k[x^{G_w}]$ and $P \in R[X]$ nonzero. Then $P(w) - P(w_{(n)}) = (w - w_{(n)})Q_n$, where $Q_n$ is a polynomial in $w$ and $w_{(n)}$ with fixed coefficients. Since $\nu(w_{(n)}) \ge \min(\nu(w), a_1)$, the values $\nu(Q_n)$ are bounded below, and so $\nu(P(w) - P(w_{(n)})) \to \infty$. The field $k(x^{G_w})$ is algebraic over $k(x)$, so $w$ is transcendental over it, and $P(w) \ne 0$. For large $n$ we get $\nu(P(w)) = \nu(P(w_{(n)}))$, and $P(w_{(n)}) \in R$ has its value in $G_w$ by (V). As in Lemma 5.15.3, the value group of $k(x, w)$ lies in $G_w$, and the fundamental inequality gives the bound. $\square$

*Lean.* `T2SupportChoice.isSupport_unique` (part 1) and `T2SupportChoice.index_le_finrank` (part 2), in #642.

**Lemma 5.15.6 (a finite quotient).** Let $G^*$ be a torsion free abelian group of rational rank at most $m$, and let $N \ge 1$. Then $G^*/NG^*$ has at most $N^m$ elements. So $G^*$ has only finitely many subgroups $H$ with $NG^* \subseteq H$.

Status: elementary. We give the proof, and we do not claim that it is new.

*Proof.* Let $u_1, \dots, u_q \in G^*$ be pairwise distinct modulo $NG^*$, and let $A_0$ be the group that they generate. It is finitely generated and torsion free of rank at most $m$, so $A_0 \cong \mathbb{Z}^e$ with $e \le m$, and $A_0/NA_0$ has $N^e \le N^m$ elements. Since $NA_0 \subseteq NG^*$, the $u_i$ are pairwise distinct modulo $NA_0$. So $q \le N^m$. The subgroups $H \supseteq NG^*$ correspond to the subgroups of the finite group $G^*/NG^*$. $\square$

*Lean.* This is the finiteness used in `T2SupportChoice.exists_eq_of_sup_eq`, with `T2SupportChoice.index_range_pow_ne_zero` (#642).

**Lemma 5.15.7 (one step).** Let $p$ be a prime, and let $t$ be as above with the support $(a_n, c_n)$. Assume that $G_t \ne G$. Then there is $t' \in F$ with the same three properties as $t$ and $G_{t'} \supsetneq G_t$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It had no check by a reader of the project who did not write it.

*Proof.* Step 1 (a new value). Take $\delta \in G \setminus G_t$ and $z_0 \in F$ with $\nu(z_0) = \delta$. If $z_0$ is transcendental over $k(x)$, put $z = z_0$. If not, put $z = z_0t$. Then $z$ is transcendental over $k(x)$, and $\nu(z) = \delta + a_1 \notin G_t$, because $\nu(t) = a_1 \in G_t$. Let $u = \nu(z)$. The group $G/\Gamma$ is a torsion group in which each order is prime to $p$ (Section 3.55), so $du \in \Gamma$ for some $d$ prime to $p$. Write $1 = \alpha d + \beta p$ with integers $\alpha, \beta$. Then $u = \alpha(du) + \beta(pu) \in G_t + \mathbb{Z}pu$. So $pu \notin G_t$, and $u \in G_t + \mathbb{Z}pu$.

Step 2 (the larger group). Put $w = z^p \in F$. It is transcendental over $k(x)$, and by B4 it has a support $(a'_n, d_n)$ with $a'_1 = \nu(w) = pu$. Put $G^* = G_t + \sum_n\mathbb{Z}a'_n$. By Step 1, $u \in G^*$ and $G^* \supsetneq G_t$.

Step 3 (the perturbations). For $c \in k$ put $t_c = t + cw$. If $c_1 \ne c_2$ and both $x, t_{c_1}$ and $x, t_{c_2}$ are algebraically dependent, then $w = (t_{c_1} - t_{c_2})/(c_1 - c_2)$ and $t = t_{c_1} - c_1w$ are algebraic over $k(x)$, which is false. So all $c$ except at most one are *good*: $x, t_c$ are algebraically independent. Let $c$ be good, and put $F' = k(x, t_c)$ and $L = F'(w) = k(x, t, w)$. Then $L \supseteq k(x, t)$, so $F | L$ is separable. The element $z$ is separable over $L$, and $z^p = w \in L$. So $z \in L$. Then $F'(z) \subseteq L = F'(z^p) \subseteq F'(z)$, so $z \in F'(z^p)$, and $z$ is separable over $F'$. So $L = F'(z)$ is separable over $F'$, and $F | F'$ is separable. Each element of $F$ is a limit of $B$, so $t_c$ has a support.

Step 4 (the coefficients). For an element $y$ with a support, let $\operatorname{coef}_y(\gamma)$ be the coefficient of $x^\gamma$ in its support, and $0$ if $\gamma$ is not a point of it. We show $\operatorname{coef}_{t_c} = \operatorname{coef}_t + c\operatorname{coef}_w$. Let $\gamma$ be real, and let $y_{<\gamma}$ be the finite sum of the terms of the support of $y$ with exponent less than $\gamma$. It is finite because the exponents go to $\infty$ (Lemma 5.15.5, part 2). Then $\nu(y - y_{<\gamma}) \ge \gamma$. So the finite sum $(t_c)_{<\gamma} - t_{<\gamma} - cw_{<\gamma}$ has a value at least $\gamma$, and all its exponents are less than $\gamma$. By (V) it is $0$. This holds for each $\gamma$. So each point of the support of $t_c$ is a point of the support of $t$ or of $w$, and $G_{t_c} \subseteq G^*$. Let $c_1 \ne c_2$ be good, and let $a$ be a point of the support of $t$ or of $w$. If $\operatorname{coef}_{t_{c_1}}(a) = \operatorname{coef}_{t_{c_2}}(a) = 0$, then $(c_1 - c_2)\operatorname{coef}_w(a) = 0$, so $\operatorname{coef}_w(a) = 0$ and $\operatorname{coef}_t(a) = 0$, which is false. So $G_{t_{c_1}} + G_{t_{c_2}} = G^*$.

Step 5 (a uniform degree bound). The element $w$ is algebraic over $k(x, t)$. Let $P \in k(x)[T, W]$ be nonzero with $P(t, w) = 0$, of total degree $D_0$. For good $c$ the polynomial $P(T - cW, W)$ is nonzero, and $P(t_c - cW, W)$ is a nonzero polynomial in $W$ over $k(x, t_c)$, of degree at most $D_0$, with the root $w$. Since $k(x, t_c, w) = k(x, t, w)$, we get $[F : k(x, t_c)] \le [F : k(x, t)]D_0 = D$. By Lemma 5.15.5, part 2, $(G^* : G_{t_c}) \le (G : G_{t_c}) \le D$.

Step 6 (pigeonhole). Put $N = D!$. For good $c$ the order of $G^*/G_{t_c}$ is at most $D$, so it divides $N$, and $NG^* \subseteq G_{t_c} \subseteq G^*$. By Lemma 5.15.6 there are finitely many such groups. The field $k$ is infinite, so there are good $c_1 \ne c_2$ with $G_{t_{c_1}} = G_{t_{c_2}}$. By Step 4, $G_{t_{c_1}} = G^*$. Put $t' = t_{c_1}$. $\square$

*Lean.* `T2SupportChoice.supportStep_holds` (#642), with the hypothesis that $p$ is prime. The steps are `T2SupportChoice.pow_not_mem` (Step 1), `isSeparable_add_pow` (Step 3), `coeff_add` and `exists_trunc` (Step 4), `range_subset_of_ne` (Step 4), `exists_finrank_le` (Step 5) and `exists_eq_of_sup_eq` (Step 6).

**Theorem 5.15.8 (Lemma 3.55.18).** Let $p$ be a prime, and let $t$ be as above. Then there is $t' \in F$ such that $x, t'$ are algebraically independent over $k$, $F | k(x, t')$ is separable, and $G_{t'} = G$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It had no check by a reader of the project who did not write it.

*Proof.* By Lemma 5.15.5, part 2, the index $(G : G_t)$ is finite. We use strong induction on it. If $G_t = G$, put $t' = t$. If not, Lemma 5.15.7 gives $t_1$ with the same properties and $G_{t_1} \supsetneq G_t$. So $(G : G_{t_1}) < (G : G_t)$, and the induction hypothesis applies to $t_1$. $\square$

The proof differs from the handbook proof in four points. It perturbs by $cw$ with $c \in k$ in place of $\varepsilon^pw$. It uses no Hahn field. It uses no count of subgroups of index $\ell$ (Lemma 3.55.6, part 3), only Lemma 5.15.6. It chooses $z$ transcendental over $k(x)$, because B4 needs this.

*Lean.* `T2SupportChoice.supportChoice_holds` (B3.1) is `T2SupportChoice.supportChoice_of_supportStep` applied to `supportStep_holds` (#642). With Proposition 3.55.16 and Proposition 3.55.19 (`T2CompleteChoice.le_henselization_of_closure_eq_top`, #629) it gives B3 (`T2SupportChoice.completeChoice_holds`). All of these have the hypothesis that $p$ is prime.

### Route (c): the defect step over the union base of $G'$

In this route $\theta_0$ is a coordinate of $L$ over $K'$, $\delta = \operatorname{dist}(\theta_0, K')$, and $L(\theta) | L$ is a defect step. Then $p$ is a prime (`T1DefectStep.prime_of_isDefectStep`). The field $L$ is henselian, with the value group $G'$ and the residue field $k$. Since $L | K'$ is immediate and $\theta_0 \notin K'$, no $b \in K'$ has $\nu(\theta_0 - b) = \delta$. We say that $\delta$ is *at a value* if $\delta \in G'$, and *off the values* if not.

**Proposition 5.15.9 (the reduction).** Assume three statements in the setting above: (i) the dominance at a value (Theorem 5.15.12), (ii) the dichotomy of Case 1 off the values (`CaseOneDichotomy`, Theorem 5.3.8, Case 1, for $\delta \notin G'$), and (iii) Case 2 off the values (Theorem 5.15.15). Then there is $c \in L$ such that $\theta - c$ is a coordinate of $L(\theta)$ over $K'$. This is Proposition 5.4.9 in the form of B6.

Status: the proofs of Propositions 4.8.16 and 4.8.18, word for word, with $K'$ in place of the monomial base. Proved in main.

*Proof.* Propositions 4.8.16 and 4.8.18 use of the base only these facts: it is algebraically maximal, $L | K'$ is immediate, and $L$ is henselian. For $K'$ the first fact is Lemma 5.15.10, part 2. If $\delta$ is not a value of $\Omega$, then part (2) of the proof of Proposition 4.8.18 gives a contradiction in the case (ii) of the dichotomy, and (iii) is not used. $\square$

*Lean.* `T2DefectStep.defectStep_of_cases` (#625). With (i) and (iii) proved, `T2DominanceAtValue.defectStep_of_caseOne` gets B6 from `CaseOneDichotomy` alone. Section 5.16 proves `CaseOneDichotomy` (Theorem 5.16.10), and `T2CaseOneIrrational.defectStep_holds` (#672) then proves B6.

**Lemma 5.15.10 (the union base of $G'$).**

1. $\nu(x^{g'}) = g'$ for $g' \in G'$. So $\nu(x^{g'}) = 0$ only for $g' = 0$.
2. $K'$ is algebraically maximal.
3. Put $y_i = x^{g_i/n_0}$. Each element of $K'$ is $\sum_ab_a^py^a$ for exactly one family $(b_a)$ in $K'$, with $a \in \{0, \dots, p - 1\}^m$, and $\nu(\sum_ab_a^py^a) = \min_a\nu(b_a^py^a)$.

Status: part 2 is Lemma 5.4.1, part 3, for $G_0 = G'$ (with Lemma 5.4.5, part 3), through Theorem 5.11.3, part 1. Part 3 is Lemma 5.3.1 for $K'$, with a proof that uses no Hahn field. We give the proof of parts 1 and 3, and we do not claim that it is new.

*Proof.* (1) This is Lemma 5.4.1, part 1.

(2) The Lean proof of Theorem 5.11.3, part 1, uses of the monomial map only that it is a homomorphism into $\Omega^\times$ and part 1. So it applies to $\varphi'$.

(3) The map $g \mapsto g/n_0$ is an isomorphism $G \to G'$, and $n_0$ is prime to $p$. So the classes of the $g_i/n_0$ form a basis of $G'/pG'$. Let $S$ be the set of the sums $\sum_ab_a^py^a$. It is the ring $K'^p[y_1, \dots, y_m]$, because $y_i^p \in K'^p$. It is a domain of finite dimension over the field $K'^p$, so it is a field. Each $g' \in G'$ is $g' = \sum_id_ig_i/n_0 + pv$ with $d_i \in \{0, \dots, p - 1\}$ and $v \in G'$, so $x^{g'} = y^d(x^v)^p \in S$. Also $k = k^p \subseteq S$. So $S \supseteq K_{G'}$ and $S \supseteq K'^p$. The field $K'$ is separable algebraic over $K_{G'}$, so $K' = K_{G'}K'^p \subseteq S$. So $K' = S$. The value $\nu(b_a^py^a) = p\nu(b_a) + \sum_ia_ig_i/n_0$ determines $a$, because $\sum_i(a_i - a'_i)g_i/n_0 \in pG'$ gives $a_i \equiv a'_i \pmod p$. So the nonzero terms have distinct values. This gives the formula for the value, and the uniqueness. $\square$

*Lean.* Part 2 is `T2DefectStep.rootBaseMaximal_holds`, from `T2DefectStep.isAlgebraicallyMaximalIn_unionBase_of_eq_one`. It has no hypothesis on $p$ beyond the one in `RootBaseMaximal`, which assumes that $p$ is prime. Part 3 is `T2Dominance.gradedPBasis_unionBase`, with `T2Dominance.powSumSubfield` (the field $S$) and `exists_eq_sum_nsmul_add_nsmul`.

**Lemma 5.15.11 (the field of roots).** Let $n \ge 0$ and $q = p^n$. The Frobenius map of $\Omega$ is bijective, so $x^{g'/q} = (x^{g'})^{1/q}$ defines a homomorphism $q^{-1}G' \to \Omega^\times$. Let $K'_q = h(k(x^{q^{-1}G'}))$ and $z_i = x^{g_i/(n_0q)}$, so $z_i^q = y_i$.

1. $K' \subseteq K'_q \subseteq K'(z_1, \dots, z_m)$.
2. $K'_q$ is algebraically maximal, and $(z_i)$ is a graded $p$-basis of it as in Lemma 5.15.10, part 3.
3. Let $c, c' \in K'^\times$ and $a, b \in \{0, \dots, q - 1\}^m$ with $\nu(cz^a) = \nu(c'z^b)$. Then $a = b$.
4. The residue field of $K'_q$ is $k$.

Status: elementary, with cited input Lemma 5.15.10. We give the proof, and we do not claim that it is new.

*Proof.* (1) $K'_q$ is henselian and contains $x^{g'} = (x^{g'/q})^q$, so it contains $K'$. The field $K'(z)$ is algebraic over the henselian field $K'$, so it is henselian. It contains each $x^{g'/q}$ with $g' \in G'$. Indeed, put $\Gamma' = n_0^{-1}\Gamma$. The group $G'/\Gamma' \cong G/\Gamma$ is a torsion group in which each order is prime to $p$ (Section 3.55). So $Ng' \in \Gamma'$ for some $N$ prime to $p$. Write $1 = \alpha N + \beta q$ with integers $\alpha$ and $\beta$. Then $g'/q = \alpha Ng'/q + \beta g'$. Here $\alpha Ng'/q \in q^{-1}\Gamma' = \sum_i\mathbb{Z}g_i/(n_0q)$, so $\alpha Ng'/q = \sum_id_ig_i/(n_0q)$ with $d_i \in \mathbb{Z}$, and $\beta g' \in G'$. So $x^{g'/q} = z^dx^{\beta g'} \in K'(z)$. So $K'_q \subseteq K'(z)$.

(2) Lemma 5.15.10, parts 2 and 3, for the map $g'' \mapsto x^{g''}$ on $q^{-1}G'$ with the basis $g_i/(n_0q)$.

(3) Let $s = \nu(c)$ and $s' = \nu(c')$ in $G'$. Equality gives $\sum_i(a_i - b_i)g_i/n_0 = q(s' - s)$. Put $\gamma_i = g_i/n_0$. The classes of the $\gamma_i$ are independent modulo $p$, and $G'$ is torsion free. We show by induction on $n$: if $\sum_ie_i\gamma_i = p^nh$ with $e_i \in \mathbb{Z}$ and $h \in G'$, then $p^n$ divides each $e_i$. For $n = 0$ there is nothing to show. For $n \ge 1$, reduction modulo $pG'$ gives $p \mid e_i$, so $e_i = pe'_i$, and $p(\sum_ie'_i\gamma_i - p^{n - 1}h) = 0$. So $\sum_ie'_i\gamma_i = p^{n - 1}h$, and the induction hypothesis gives $p^{n - 1} \mid e'_i$. With $e_i = a_i - b_i$ and $|a_i - b_i| < q$ we get $a = b$.

(4) This is Lemma 5.4.1, part 2, for the map on $q^{-1}G'$. $\square$

*Lean.* `T2DominanceAtValue.unionBase_le_of_pow` and `unionBase_le_sup` (part 1), `T2DefectStep.isAlgebraicallyMaximalIn_unionBase_of_eq_one` and `T2Dominance.gradedPBasis_unionBase` (part 2), `T2DominanceAtValue.valuation_mul_prod_ne` with `pow_dvd_of_sum_eq_pow_nsmul` (part 3). Part 3 gives that the radical grading is a value grading (`isValueGrading_radicalGrading_of_ne`).

**Theorem 5.15.12 (the dominance at a value).** In the setting of this route assume that $\delta = \nu(y_0)$ for some $y_0 \in K'^\times$. Then there is a representative $(f, c)$ with $\beta_1 + \delta < \beta_j + j\delta$ for each $j \ge 2$. This is Theorem 5.3.8 for $\delta \in G'$.

Status: a result of this project, with cited input [Kap42, Theorem 3] (Theorem 4.2.6). The proof is the proof of Theorem 4.4.4 at a value, with the changes below. It had no check by a reader of the project who did not write it.

*Proof.* The proof of Theorem 4.4.4 in the case $\delta \in \Gamma_B$ uses six inputs over its base, H1 to H6 (Proposition 4.8.17). We give them over $K'$.

- The values. The value group $G'$ is archimedean, and the values of $L$ and of $L(\theta)$ lie in $G'$, because the extensions are immediate.
- The pseudo Cauchy sequence. Since $K'$ is algebraically maximal (Lemma 5.15.10, part 2) and $\theta_0$ is transcendental over $K'$ with $L | K'$ immediate, Theorem 4.2.6 gives a pseudo Cauchy sequence in $K'$ of transcendental type with the limit $\theta_0$.
- The polynomial representative. $K'$ is dense in $L$ in the sense of Lemma 4.5.1. Lemma 4.2.29 then gives $g_0 \in K'[X]$ with $\nu(\wp(\theta) - g_0(\theta_0)) > 0$, and Lemma 4.2.19 gives $s_0 \in L$ with $\wp(\theta - s_0) = g_0(\theta_0)$. So $(g_0, s_0)$ is a representative. Choose $n$ with $\deg g_0 < p^{n + 1}$, and put $q = p^n$.
- The field of roots. In place of the field $B(y)$ with $y_i^{p^n} = z_i$, the proof uses $K'_q$ of Lemma 5.15.11. Part 1 puts it in $K'(z)$, part 2 gives its algebraic maximality and its graded $p$-basis, part 3 gives the value grading of $L(\theta, z)$, and part 4 gives its residue field.
- The tie values. Theorem 4.4.2 holds over $K'$: for a tie $J > 1$ of a representative with $1 \in M(f)$, $\beta_J \in pG'$. Its proof uses the odd part obstruction of Theorem 5.7.9, Step 2, in the form of Theorem 5.7.15, part 1, over $K'$. Step 0 of Theorem 5.7.9 extends the base by roots of the value $\delta$. Here $\delta \in G'$, so Step 0 does not change the base.

With these inputs the argument of Theorem 4.4.4 at the value $\delta$ goes through word for word over $K'$, with $K'_q$ in place of $B(y)$. It gives the representative $(f, c)$. $\square$

*Lean.* `T2DominanceAtValue.dominanceAtValue_holds` (#641). The inputs are `T2Dominance.exists_isTranscendentalPseudoLimit` (the pseudo Cauchy sequence), `T2DominanceAtValue.exists_polynomialRepresentative` (the representative, with the density from `T2Assembly.exists_valuation_sub_lt`), `exists_valuation_eq_pow_of_tie`, `not_root_of_oddPart` and `oddPart_rootBase` (the tie values, from `T2Dominance.tieOddPartObstruction_rootBase`). The core is kernel 13 over a general base, `T2DominanceAtValue.exists_isLinearlyDominant_of_roots`, which uses `T1DominanceAtValue.exists_dominantIndex_one_of_radical_of_isGLB`.

The next three statements prove Case 2 off the values. In them $\delta$ is off the values, and $\delta = \nu(\varpi)$ for some $\varpi \in \Omega$.

**Lemma 5.15.13 (descent by $p$-th powers).** Let $u \in L$, $i \ge 0$, and $P \in K'$ with $\nu(u^{p^i} - P) \ge p^i\delta$. Then some $T \in K'$ has $\nu(u - T) \ge \delta$.

Status: Lemma 5.3.1 used $i$ times, in the form of Lemma 5.7.12, parts 4 and 5. Elementary. We give the proof, and we do not claim that it is new.

*Proof.* Induction on $i$. For $i = 0$ put $T = P$. Let $i \ge 1$. By Lemma 5.7.12, part 2, there is $P' \in \Lambda$ with $\nu(P - P') \ge p^i\delta$, so $\nu(u^{p^i} - P') \ge p^i\delta$. By Lemma 5.7.12, part 5, $P' = t^p + O$ with $t \in \Lambda$ and $O$ odd. Then $u^{p^i} - P' = (u^{p^{i - 1}} - t)^p - O$. The first term is $0$ or has the value $p\nu(u^{p^{i - 1}} - t)$, which is $p$ times a value of $K'$, because $L | K'$ is immediate. If $O \ne 0$, then $\nu(O)$ is not $p$ times a value of $K'$ (Lemma 5.7.12, part 4). So the two values differ, and $\nu(u^{p^i} - P')$ is their minimum. So $p\nu(u^{p^{i - 1}} - t) \ge p^i\delta$, that is $\nu(u^{p^{i - 1}} - t) \ge p^{i - 1}\delta$. The induction hypothesis with $t \in K'$ gives $T$. $\square$

*Lean.* `T1SubCaseTwoB.exists_sub_le_of_pow_sub_le`, used through `T1SubCaseTwoB.exists_valuation_eq_pow` in #635.

**Lemma 5.15.14 (Sub-case 2b).** Let $\delta$ be off the values, and let $(f, c)$ be a representative with $\beta_j + j\delta \ge 0$ for each $j \ge 1$. Let $J = p^n \ge 2$ with $\beta_J + J\delta = 0$ and $\beta_j + j\delta > 0$ for each $j > J$. Then $\beta_J \in pG'$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It uses no Hahn field, no Lemma 4.4.3, no Corollary 4.2.37 and no best approximation. It had no check by a reader of the project who did not write it.

*Proof.* Assume that $\beta_J \notin pG'$.

Step 1. The element $f^{[J]}(\theta_0) \in L$ has the value $\beta_J \in G'$. Since $L | K'$ is immediate, Lemma 5.7.12, part 3, gives $\mu \in G'$ and $c_0 \in k^\times$ with $\nu(x^\mu) = \beta_J$ and $\nu(f^{[J]}(\theta_0) - \kappa_0) > \beta_J$ for $\kappa_0 = c_0x^\mu$. Here $\mu = \beta_J \notin pG'$.

Step 2 (no other tie). Let $1 \le j < J$ with $\beta_j + j\delta = 0$. Then $\beta_j = j\beta_J/J$, so $J\beta_j = j\mu$. Write $j = p^ej'$ with $p \nmid j'$ and $e < n$. Then $p^{n - e}\beta_j = j'\mu$ in the torsion free group $G'$, so $j'\mu \in pG'$, and $\mu \in pG'$ because $j'$ is prime to $p$. This is false. So $\beta_j + j\delta > 0$ for each $j \ge 1$ with $j \ne J$.

Step 3 (one point). Choose $b_1 \in K'$ with $\nu(\theta_0 - b_1)$ so near $\delta$ that $\beta_j + j\nu(\theta_0 - b_1) > 0$ for each $j \ne J$ with $\beta_j < \infty$, and $\nu(f^{[J]}(\theta_0) - \kappa_0) + J\nu(\theta_0 - b_1) > 0$. Taylor's formula gives $f(b_1) = \sum_jf^{[j]}(\theta_0)(b_1 - \theta_0)^j$. Since $J$ is odd or $p = 2$, $-(b_1 - \theta_0)^J = (\theta_0 - b_1)^J$. So $\nu(f(\theta_0) - f(b_1) - \kappa_0(\theta_0 - b_1)^J) > 0$.

Step 4 (the odd part). Lemma 5.7.12, part 2, gives $P_1 \in \Lambda$ with $\nu(f(b_1) - P_1) > 0$, and Lemma 5.7.13, part 2, gives an odd $F_1 \in \Lambda$ for $P_1$. We claim: $\nu(F_1 + \kappa_0(\theta_0 - b_1)^J) \ge \rho_b = \beta_J + J\nu(\theta_0 - b)$ for each $b \in K'$. Assume that $\eta = \nu(F_1 + \kappa_0(\theta_0 - b_1)^J) < \rho_b$ for some $b$. Since $\nu(\theta_0 - b) < \delta$, we have $\rho_b < 0$. Now $(\theta_0 - b_1)^J = (\theta_0 - b)^J + (b - b_1)^J$, and $\nu(\kappa_0(\theta_0 - b)^J) = \rho_b > \eta$. Take $Q \in \Lambda$ so near $(b - b_1)^{p^{n - 1}}$ that $\nu(\kappa_0((b - b_1)^J - Q^p)) > \eta$, and put $O = F_1 + \kappa_0Q^p$. By Lemma 5.7.12, part 6, $O$ is odd, and $\nu(O - F_1 - \kappa_0(\theta_0 - b_1)^J) > \eta$. So $\nu(O) = \eta$ and $O \ne 0$. Lemma 5.7.13, part 2, with $\gamma = \eta$ gives $E \in \Lambda$ with $\nu(P_1 - \wp(E) - F_1) > \eta$. Put $\vartheta = \theta - c - E \in L(\theta)$. Then $\wp(\vartheta) - O$ is the sum of $f(\theta_0) - f(b_1) - \kappa_0(\theta_0 - b_1)^J$, $f(b_1) - P_1$, $P_1 - \wp(E) - F_1$ and $F_1 + \kappa_0(\theta_0 - b_1)^J - O$, and each has a value larger than $\eta$. So $\nu(\wp(\vartheta)) = \eta < 0$. Then $\nu(\vartheta) < 0$, and $\eta = p\nu(\vartheta)$. Since $L(\theta) | K'$ is immediate, $\nu(\vartheta)$ is a value of $K'$. This contradicts Lemma 5.7.12, part 4. So the claim holds. The supremum of $\rho_b$ over $b \in K'$ is $\beta_J + J\delta = 0$. So $\nu(F_1 + \kappa_0(\theta_0 - b_1)^J) \ge 0$.

Step 5 (the contradiction). Multiply by $\kappa_1 = \kappa_0^{-1} \in K'$, of value $-\beta_J = J\delta$. Then $\nu((\theta_0 - b_1)^J + \kappa_1F_1) \ge J\delta$. Lemma 5.15.13 with $u = \theta_0 - b_1$, $i = n$ and $P = -\kappa_1F_1$ gives $T \in K'$ with $\nu(\theta_0 - b_1 - T) \ge \delta$. But $b_1 + T \in K'$, and no element of $K'$ has the distance $\delta$ to $\theta_0$. This is false. So $\beta_J \in pG'$. $\square$

*Lean.* `T2Dominance.exists_valuation_eq_pow_of_top` (#635), from `T1SubCaseTwoB.exists_valuation_eq_pow`. Step 2 uses `dvd_of_pow_eq_pow`.

**Theorem 5.15.15 (Case 2 off the values).** Let $\delta$ be off the values. Then no representative $(f, c)$ has $\beta_j + j\delta \ge 0$ for each $j \ge 1$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It had no check by a reader of the project who did not write it.

*Proof.* Assume that such representatives exist. Let $J(f)$ be the largest $j \ge 1$ with $\beta_j + j\delta = 0$, and $J(f) = 0$ if there is none. Take a representative with the least $J = J(f)$.

The case $J = 0$. Then $\beta_j + j\delta > 0$ for each $j$ with $\beta_j < \infty$, and some $a \in K'$ has $\beta_j + j\nu(\theta_0 - a) > 0$ for all these $j$. Taylor's formula gives $\nu(f(\theta_0) - f(a)) > 0$. Put $b = f(a) \in K'$. Hensel's lemma in $L$ gives $y \in L$ with $\wp(y) = \wp(\theta - c) - b$. Put $\eta = \theta - c - y$. Then $\wp(\eta) = b$, and $K'(\eta) \subseteq L(\theta)$ is immediate over $K'$. Since $K'$ is algebraically maximal, $\eta \in K'$, and $\theta \in L$. This is false. This is Lemma 4.2.30, part 2, as in part (1) of the proof of Proposition 4.8.18.

The case $J = 1$. Then $\delta = -\beta_1$ is the value of $f^{[1]}(\theta_0)^{-1} \in L$. Since $L | K'$ is immediate, $\delta \in G'$, which is false.

The case $J \ge 2$. By Lemma 4.2.27 (read over $K'$ by Proposition 5.3.3), $J$ is a power of $p$. By Lemma 5.15.14, $\beta_J \in pG'$. Since $L | K'$ is immediate and $k$ is algebraically closed, there is $b \in K'$ with $\nu(f^{[J]}(\theta_0) - b^p) > \beta_J$. Put $f' = f - \wp(bX^{J/p}) = f - b^pX^J + bX^{J/p}$ and $c' = c + b\theta_0^{J/p}$. Then $f'(\theta_0) = \wp(\theta - c')$, so $(f', c')$ is a representative. By Lucas' theorem, the binomial coefficients $\binom{J}{j}$ for $0 < j < J$ and $\binom{J/p}{j}$ for $0 < j < J/p$ are $0$ in $k$. So only the derivatives at $J$ and at $J/p$ change. At $J$ the new value is larger than $\beta_J$. At $J/p$ the new derivative is $f^{[J/p]}(\theta_0) + b$, and $\nu(b) + (J/p)\delta = (\beta_J + J\delta)/p = 0$. So $\beta'_j + j\delta \ge 0$ for each $j$, and $J(f') < J$. This contradicts the choice of $J$. $\square$

*Lean.* `T2Dominance.caseTwoOffValue_holds` (#635), which is `false_of_le_one` (kernel 12). The Lean statement `CaseTwoOffValue` asks in addition that $\beta_1 + \delta > 0$ and that some $j \ge 2$ has $\beta_j + j\delta = 0$. So it is weaker than Theorem 5.15.15.

**Remark 5.15.16 (Case 1 off the values in route (c)).** Theorem 5.15.12 uses $\delta \in G'$ to keep the base $K'$ in the tie theorem. Off the values $\delta \notin G'$, and Step 0 of Theorem 5.7.9 would change the base. So the proof of Theorem 5.15.12 does not give Case 1 off the values. Section 5.16 proves this case. A tame root change moves the base to a union base $K''$ that has $\delta$ as a value (Proposition 5.16.2), and a Bezout argument brings the tie values back to $K'$ (Theorem 5.16.4). The dichotomy `T2DefectStep.CaseOneDichotomy` is then Theorem 5.16.10, proved in Lean as `T2CaseOneIrrational.caseOneDichotomy_holds` (#672).

### Route (d): the tame descent with coset representatives

In this route $\theta$ is a coordinate of $M = F^h(x^{G'})$ over $K'$. The handbook proof of Proposition 5.4.12 uses the full group $\Pi$ with $|\Pi| = |A|$ and a degree count. The proof below uses a finite part of $M$ and coset representatives.

**Lemma 5.15.17 (cosets).** Let $B_1 \subseteq F_1 \subseteq \Omega$ be fields with $x^u \in B_1$ for each $u \in G$, $F_1 \subseteq B_1(x^{G'})$, and $\nu(F_1^\times) \subseteq G$. Then $F_1 = B_1$.

Status: elementary. We give the proof, and we do not claim that it is new. It does not use that $G'/G$ is finite.

*Proof.* Fix a representative $u_Q \in G'$ of each class $Q \in G'/G$, with $u_Q = 0$ for $Q = G$. Each $x^{g'}$ is $x^{u_Q}x^t$ with $t \in G$ and $x^t \in B_1$. The field $B_1(x^{G'})$ is algebraic over $B_1$, so it is the $B_1$-span of the monomials. So each $f \in F_1$ is $f = \sum_Qb_Qx^{u_Q}$, a finite sum with $b_Q \in B_1$. The elements $x^{u_Q}$ are linearly independent over $F_1$: in a sum $\sum_Qe_Qx^{u_Q}$ with $e_Q \in F_1$, the nonzero terms have the values $\nu(e_Q) + u_Q$ in pairwise distinct classes modulo $G$, so the sum is not $0$. The equation $f = f \cdot x^{u_G}$ is a second expression of $f$ with coefficients in $F_1$. Comparing the coefficients at $x^{u_G} = 1$ gives $f = b_G \in B_1$. $\square$

*Lean.* `T2TameDescent.le_of_le_sup_of_cosets` (#632), with `exists_eq_out_mul` and `valuation_out_ne_mul`. Lean takes the representative of the class of $G$ as some $\psi(u_{Q_0}) = \varphi(t_0) \in B_1$.

**Lemma 5.15.18 (descent of a coordinate).** Let $s \in F^h$ and $a \in G'$, and let $x^as$ be a coordinate of $M$ over $K'$. Then $s$ is a coordinate of $F^h$ over $B$, and $F^h = B(s)^h$.

Status: a result of this project. We do not claim that it is new. It had no check by a reader of the project who did not write it.

*Proof.* If $s$ were algebraic over $B$, then $x^as$ would be algebraic over $K'$. So $s$ is transcendental over $B$. Let $D = B(s)^h \subseteq F^h$. The field $D(x^{G'})$ is algebraic over $D$, so it is henselian. It contains $K'$ and $x^as$, so it contains $K'(x^as)^h = M \supseteq F^h$. Lemma 5.15.17 with $B_1 = D$ and $F_1 = F^h$ gives $F^h = D$. The fields $F^h$ and $B$ both have the value group $G$ and the residue field $k$, so $F^h | B$ is immediate. Last, let $y_0$ bound the distance of $x^as$ to $K'$. For $b \in B$ we have $x^ab \in K'$, so $\nu(s - b) = \nu(x^as - x^ab) - a \le \nu(y_0) - a$. $\square$

*Lean.* `T2TameDescent.henselization_eq_of_component` and `isCoordinateOver_of_component` (#632), with `transcendental_of_mul` and `isHenselianIn_sup_monomial`. Lean does not prove the equality of the distance with $\lambda' - \tilde a$ of Proposition 5.4.12.

**Proposition 5.15.19 (the graded component).** Assume two statements over an algebraically maximal base $B_1$:

- (CA) Let $\vartheta$ and $\vartheta'$ be coordinates of the same field over $B_1$, with the same upper bounds of their distances. Then there are $P \in B_1[X]$, $y_0 \in \Omega^\times$ and $b \in B_1$ such that $\nu(y_0) \ge \operatorname{dist}(\vartheta, B_1)$, $\nu(\vartheta' - P(\vartheta)) > \nu(y_0)$, $\beta_1(P) = 0$, and $\beta_i(P) + (i - 1)\nu(\vartheta - b) > 0$ for each $i \ge 2$. Here $\beta_i(P) = \nu(P^{[i]}(\vartheta))$.
- (SW) Let $\vartheta$ be a coordinate over $B_1$, and let $P \in B_1[X]$ and $b \in B_1$ with $\beta_1(P) = 0$ and $\beta_i(P) + (i - 1)\nu(\vartheta - b) > 0$ for each $i \ge 2$. Then $P(\vartheta)$ is a coordinate of the same field over $B_1$, and each upper bound of the distance of $\vartheta$ is an upper bound of the distance of $P(\vartheta)$.

Let $\theta$ be a coordinate of $M$ over $K'$. Then there are $a \in G'$ and $s \in F^h$ such that $x^as$ is a coordinate of $M$ over $K'$.

Status: a result of this project, from (CA) and (SW). These are Lemmas 4.5.8, 4.5.11 and 4.5.10 over an algebraically maximal base. It had no check by a reader of the project who did not write it.

*Proof.* The base $K'$ is algebraically maximal (Lemma 5.15.10, part 2). The element $\theta$ lies in $M' = F^h(x^{u_t} : t \in T)$ for a finite set $T$ of elements $u_t \in G'$. Since $(x^{u_t})^{n_0} \in F^h$, $n_0$ is prime to $p$ and $\mu_{n_0} \subseteq k$, the extension $M' | F^h$ is finite, Galois and abelian. Let $\Pi'$ be its Galois group. Each $\sigma \in \Pi'$ lifts to an automorphism $\sigma'$ of $\Omega$ over $F^h$. Since $F^h$ is henselian, $\sigma'$ keeps $\nu$. It maps each monomial $x^{g'}$ to a root of unity times $x^{g'}$, so $\sigma'(K') = K'$ and $\sigma'(M) = M$. So $\sigma'\theta$ is a coordinate of $M$ over $K'$, with the same upper bounds of the distance as $\theta$.

For each $\sigma$, (CA) with $\vartheta = \theta$ and $\vartheta' = \sigma'\theta$ gives $P_\sigma$, $y_\sigma$ and $b_\sigma$. For $a \in A = \{0, \dots, n_0 - 1\}^T$ put $m_a = x^{\sum_ta_tu_t}$, $\chi_a(\sigma) = m_a/\sigma'(m_a) \in \mu_{n_0}$, $P_{(a)} = \sum_\sigma\chi_a(\sigma)P_\sigma$ and $T_a = \sum_\sigma\chi_a(\sigma)\sigma'\theta$. Write $\sigma'(x^{u_t}) = \zeta_t(\sigma)x^{u_t}$. Then $\sum_a\chi_a(\sigma) = \prod_t\sum_{e = 0}^{n_0 - 1}\zeta_t(\sigma)^{-e}$. This is $n_0^{|T|}$ if $\sigma = \mathrm{id}$, and $0$ if not, because $\sigma$ is the identity on $M'$ only if each $\zeta_t(\sigma) = 1$. So $\sum_aP_{(a)}^{[1]}(\theta) = n_0^{|T|}P_{\mathrm{id}}^{[1]}(\theta)$, and this has the value $0$. Each $P_{(a)}^{[1]}(\theta)$ has a value at least $0$. So some $a$ has $\beta_1(P_{(a)}) = 0$. Fix it.

Let $b$ be the $b_\sigma$ with the largest $\nu(\theta - b_\sigma)$. For $i \ge 2$ and each $\sigma$ we get $\beta_i(P_\sigma) + (i - 1)\nu(\theta - b) > 0$, so $\beta_i(P_{(a)}) + (i - 1)\nu(\theta - b) > 0$. By (SW), $P_{(a)}(\theta)$ is a coordinate of $M$ over $K'$, and each $\nu(y_\sigma)$ is an upper bound of its distance. Now $\nu(T_a - P_{(a)}(\theta)) \ge \min_\sigma\nu(\sigma'\theta - P_\sigma(\theta)) > \min_\sigma\nu(y_\sigma) \ge \operatorname{dist}(P_{(a)}(\theta), K')$. The perturbation lemma (Lemma 5.4.3 over $K'$, which uses the algebraic maximality of $K'$ and the density of $K'$) gives that $T_a$ is a coordinate of $M$ over $K'$. Last, $T_a = m_a\sum_\sigma\sigma'(\theta/m_a) = m_a\operatorname{Tr}_{M' | F^h}(\theta/m_a)$. So $T_a = x^{a'}s$ with $a' = \sum_ta_tu_t \in G'$ and $s = \operatorname{Tr}_{M' | F^h}(\theta/m_a) \in F^h$. $\square$

With Lemma 5.15.18 this gives B7: a coordinate $\theta$ of $M$ over $K'$ gives a coordinate $s$ of $F^h$ over $B$.

*Lean.* `T2TameDescent.tameComponent_of_powerBaseMaximal` (#632), with `isCoordinateOver_apply` and the perturbation `T2Perturbation.IsCoordinateOver.of_perturbation`. (CA) is `T2TameDescent.ConjugateApproximation` and (SW) is `T2TameDescent.SwapCoordinate`. Both are proved in Lean in #637, as `T2ConjugateSwap.conjugateApproximation_holds` and `T2ConjugateSwap.swapCoordinate_holds`. The algebraic maximality is `T2TameDescent.powerBaseMaximal_of_prime`, which is `T2DefectStep.rootBaseMaximal_holds`. So `T2TameDescent.tameDescent_of_prime` gets B7 from (CA) and (SW), with the hypothesis that $p$ is prime, and `T2ConjugateSwap.tameDescent_holds` is B7 for $p$ prime.

**Remark 5.15.20 (comparison with Proposition 5.4.12).** The handbook proof averages over the full group $\Pi = \operatorname{Gal}(M | F^h)$ with $|\Pi| = |A|$, and it uses a degree count in Step 4 to find a good $a$. The proof above averages over the finite group $\Pi'$ of a finite part $M'$ of $M$, and it finds a good $a$ from the identity for $\sum_a\chi_a$. It gets $F^h = B(s)^h$ from Lemma 5.15.17, without the finiteness of $G'/G$.

### What this section does not prove

- The Lean theorems of Remark 5.15.1 take B1 to B14 and the statement of Target T1 (B0) as hypotheses. Each of them is now proved in Lean for $p$ prime (#667, Section 4.8, Section 5.16 and Section 5.17), and Remark 5.17.9 gives the consequence for Theorem 5.1.1. When this section was written, the final theorems without hypotheses were planned in the module T2Proof. They are now `T2Proof.localUniformizationTameCorankOne_holds` and `T2Proof.propertyMTameCorankOne_holds` (#698), for a prime $p$ (Section 5.18).
- `MonomialTransform`, the regularity of a monomial transform of a regular local ring (Lemma 5.13.7 with a valuation as in part 2), is proved in Lean by the dimension formula (`T2MonomialTransform.monomialTransform`, #675, Theorem 5.17.6), and this gives B12. Lean does not prove the flatness statements of the first proof of Lemma 5.13.7 in Section 5.13. Lean does not prove part 1 of Lemma 5.13.7 without such a valuation. Theorem 5.13.10 uses only the form with the valuation.
- The union base is not proved defectless in Lean (Theorem 5.11.9). The Lean proof of B6 does not use this.
- Several Lean theorems assume that $p$ is prime. B13 in the characteristic $0$ needs `T1CompleteCase.MonomialAlgebraicallyMaximal 0 r`, and Section 5.19 proves it.
- Lean does not prove the value group equality of Lemma 5.5.2, part 2, nor the residue statement there, nor the distance formula of Proposition 5.4.12.
- Theorem 5.15.12 does not repeat the argument of Theorem 4.4.4 at a value. It gives its inputs over $K'$ and refers to that proof.
- For a prime $p$ the Lean statements of Target T2 are proved in Lean as a result of this project (Section 5.18, #698). Section 5.19 treats the characteristic $0$. No reader outside the project has checked these results. No outside expert has read this section, and its results are not in a journal.

### Status

Remark 5.15.1 reports the state of the Lean project in main at commit 8b96021 (after #672), with row B12 updated to commit ecc8141 (after #675). The proofs of routes (a) to (d) are results of this project, with the cited inputs named in each statement. They had no check by a reader of the project who did not write them. They follow the Lean proofs, and the Lean proofs check the formal statements named in the final remark of each proof. The translation of each Lean statement into the language of this section is ours, and it had no independent check.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Theorem 3 gives the limit of a pseudo Cauchy sequence of transcendental type, and the best approximation of an algebraic element over an algebraically maximal field (Theorem 4.2.6).
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. The fundamental inequality, henselizations and immediate extensions.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Theorems 14.4, 15.1, 17.8, 23.1 and 23.7 give the flatness and regularity facts that Lemma 5.13.7 uses.
- The formal proof: tamnd/singularity-lean, issue #580, with the pull requests #602, #606, #607, #610, #612, #615, #617, #625, #629, #631, #632, #635, #636, #638, #640, #641, #642, #643, #644, #645, #647, #653, #654, #656, #662, #664, #667, #672 and #675, and #637 for B7. Section 5.16 describes #654, #656, #662 and #672, and Section 5.17 describes #675.
