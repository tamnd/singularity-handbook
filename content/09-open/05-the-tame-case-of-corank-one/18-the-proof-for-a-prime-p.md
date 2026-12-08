---
title: The proof of Theorem 5.1.1 for a prime p
nodes: []
sources: [Kap42, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The proof of Theorem 5.1.1 for a prime p

This section puts the proof of Theorem 5.1.1 together in one place, in the form of the Lean proof. Section 5.15 reduces the theorem to Target T1 and to fourteen statements B1 to B14 (Remark 5.15.1). Sections 4.8, 5.15, 5.16 and 5.17 complete the Lean proofs of these inputs for a prime $p$. The module `T2Proof` of tamnd/singularity-lean (pull request #698) collects them. Here we state each input in mathematical language, we say where the handbook writes its proof, and we give the final deduction. We also show that the property M gives local uniformization without Target T1 (Lemma 3.45.6), and that the statement is empty for $p \ne 0$ not prime. A reading guide lists the sections in the order of their use. The results of this section are results of this project; a reader outside the project has not checked them.

### Conventions

We use the conventions of Section 5.15 for Lean names: each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean, a Lean name is written without the prefix `Singularity.`, and a number like #698 is a pull request of tamnd/singularity-lean. In Lean the function field is called $K$ and the number of monomials is called $r$. Here they are the field $F$ and the number $m$ of Theorem 5.1.1. We translate each Lean statement into the additive valuation $\nu$ of this chapter.

We use the setting of Section 5.4 and the words of Section 5.15, "The conventions". So $\Omega$ is an algebraic closure of $F$, with an extension of $\nu$, and $F^h \subseteq \Omega$ is the henselization. The elements $x_1, \dots, x_m \in F$ have the values $g_i = \nu(x_i)$, and $g_1, \dots, g_m$ are linearly independent modulo $p$ in $G = \Gamma_F$. We put $\Gamma = \bigoplus_i\mathbb{Z}g_i$. A *monomial map* is a homomorphism $\varphi \colon G \to \Omega^\times$ with $\nu(\varphi(g)) = g$ and $\varphi(g) \in F^h$ for each $g \in G$, and with $\varphi(g_i) = x_i$. We write $x^g = \varphi(g)$ and $B = k(x^G)^h$, the union base. For $n_0 \ge 1$ prime to $p$ and a homomorphism $\psi \colon G \to \Omega^\times$ with $\psi(u)^{n_0} = \varphi(u)$, we write $K' = k(\psi(G))^h$, the union base of $G' = n_0^{-1}G$. Coordinates, defect steps and supports are as in Section 5.15: an element $\theta$ is a *coordinate of $L$ over $B_1$* if $\theta$ is transcendental over $B_1$, $L = B_1(\theta)^h$, $L | B_1$ is immediate and $\operatorname{dist}(\theta, B_1) < \infty$. An element $w \in \Omega$ has the *support* $(a_n, c_n)_{n \ge 1}$ if $c_n \in k^\times$, $a_1 < a_2 < \cdots$ in $G$, $\nu(w - \sum_{i \le n}c_ix^{a_i}) = a_{n + 1}$ for each $n \ge 0$, and the $a_n$ pass each value $\nu(w - b)$ with $b \in B$. The support is unique (Lemma 5.15.5, part 1). We put $G_w = \Gamma + \sum_n\mathbb{Z}a_n$, and we say that the support is *full* if $G_w = G$.

### The theorem

We recall the statement.

**Theorem 5.18.1 (the tame case of corank one).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 1$. Let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, with a valuation of rank one and the residue field $k$. Let $G = \Gamma_F$ be its value group, and assume that $G$ has the rational rank $m$ and that $\dim_{\mathbb{F}_p}G/pG = m$. Then M($F$) holds (Definition 3.45.3), and $\nu$ has local uniformization on $F$.

Status: a result of this project, proved in this section from the cited sections, and proved in Lean for each prime $p$ (#698). A reader outside the project has not checked the proof or the Lean proof.

The Lean statements are `PropertyMTameCorankOne p m` and `LocalUniformizationTameCorankOne p m` in the module `TameCorankOne`. They differ from Theorem 5.1.1 in two points of form. First, the residue field is $k$ in the form "the map $k \to \mathcal{O}_F/\mathfrak{m}_F$ is onto", the rank one is $\dim\mathcal{O}_F = 1$, and $\nu$ is a valuation subring $V$ of $F$. Second, the hypothesis on $G/pG$ is that $m$ elements of $G$ are linearly independent modulo $p$, that is $\dim_{\mathbb{F}_p}G/pG \ge m$. Since $G$ has the rational rank $m$, Lemma 3.55.6, part 1, gives $\dim_{\mathbb{F}_p}G/pG \le m$. So the two hypotheses are equivalent. The characteristic is a hypothesis `CharP k p` with a natural number $p$. So the Lean statement also has the cases $p = 0$ and $p$ not prime.

### The reduction

Remark 5.15.1 gives the map of the formal proof. We recall its shape. The Lean structure `T2Assembly.T2Hypotheses p m` has fourteen fields, the statements B1 to B14. The statement B0 is Target T1. Two theorems of the module `T2Assembly` give the conclusions.

1. `T2Assembly.localUniformizationTameCorankOne_of_hypotheses`: B0 to B14 give local uniformization.
2. `T2Assembly.propertyMTameCorankOne_of_hypotheses`: B1 to B14 give the property M. This theorem does not use B0.

Both theorems split on whether $G$ is finitely generated. Both use one lemma on the rational subfield, which is steps (ii) to (v) of the proof of Theorem 5.1.1 in Section 5.5.

**Lemma 5.18.2 (the rational subfield).** Assume B1 to B11. Let $x_1, \dots, x_m \in F$ have values that are linearly independent modulo $p$, and let $\varphi$ be a monomial map. Then there is $w \in F$ such that $x_1, \dots, x_m, w$ are algebraically independent over $k$, $F \subseteq k(x, w)^h$, and $w$ has a full support.

Status: a result of this project. The proof is the Lean proof `T2Assembly.exists_rationalSubfield`.

*Proof.* B1 gives $t \in F$ such that $x, t$ are algebraically independent over $k$ and $F$ is separable over $k(x, t)$. Put $\lambda = \operatorname{dist}(t, B)$.

Case $\lambda = \infty$. B3 gives $t' \in F$ with $x, t'$ algebraically independent, $F \subseteq k(x, t')^h$, $\operatorname{dist}(t', B) = \infty$, and with the property that each support of $t'$ is full. B4 gives a support of $t'$. Put $w = t'$.

Case $\lambda < \infty$. B5 gives $n_0$ prime to $p$, a root $\psi$ of $\varphi$ of order $n_0$, and a chain $L_0 \subseteq L_1 \subseteq \cdots \subseteq L_n$ in which $t$ is a coordinate of $L_0$ over $K'$, each $L_{i + 1} = L_i(\theta_i)$ is a defect step, and $L_n = F^h(x^{G'})$. By induction on $i$, B6 gives a coordinate of each $L_i$ over $K'$ (`T2Assembly.exists_coordinate_of_chain`, the step (f) of the proof of Proposition 5.4.10). So $F^h(x^{G'})$ has a coordinate over $K'$, and B7 gives a coordinate $V'$ of $F^h$ over $B$. B8 gives a support $(a_n, c_n)$ of $V'$.

Next we move $V'$ into $F$ (`T2Assembly.exists_point_of_coordinate`). Let $y_0 \in \Omega^\times$ with $\nu(y_0) \ge \operatorname{dist}(V', B)$. By Lemma 4.5.1, $F$ is dense in $F^h$, so there is $s \in F$ with $\nu(s - V') > \nu(y_0)$. B9 shows that $s$ is a coordinate of $F^h$ over $B$. For each $b \in B$ we have $\nu(V' - b) \le \operatorname{dist}(V', B) \le \nu(y_0) < \nu(s - V')$, so $\nu(s - b) = \nu(V' - b)$. The partial sums $\sum_{i \le n}c_ix^{a_i}$ lie in $B$. So the conditions on the support of $V'$ hold for $s$ with the same $(a_n, c_n)$, and $s$ has the same support as $V'$ (`T2Assembly.IsSupport.of_valuation_sub_lt`).

B10 applied to $s$ gives a coordinate $V_1$ of $F^h$ over $B$ with a full support. The same move gives $V'' \in F$, a coordinate of $F^h$ over $B$ with the support of $V_1$, so a full support. B11 shows that $x, V''$ are algebraically independent and $F \subseteq k(x, V'')^h$. Put $w = V''$. $\square$

### The hypotheses

We state each input in mathematical language, in the setting of the conventions. "Proved" means proved in Lean in main with no hypothesis on $p$. "Proved for $p$ prime" means that the Lean theorem has the hypothesis that $p$ is prime. The table of Remark 5.15.1 gives the Lean proofs in more detail.

**B0 (Target T1).** Let $k$ be algebraically closed of characteristic $p$, and let $(F, \nu)$ be as in Theorem 5.1.1 with $G \cong \mathbb{Z}^m$. Then $\nu$ has local uniformization on $F$. This is Theorem 4.8.1, with the proof in Section 4.8. Lean: `LocalUniformizationDefectOneFinitelyGenerated`, proved for $p$ prime by `T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (#667). The property M in this setting is Theorem 4.8.24 (#712). The proof of the property M below does not use B0.

**B1 (the $p$-basis).** If $g_1, \dots, g_m$ are linearly independent modulo $p$, then there is $t \in F$ such that $x_1, \dots, x_m, t$ are algebraically independent over $k$ and $F$ is separable over $k(x, t)$. This is Proposition 3.55.7, part 1, with the proof in Section 3.55. Lean: `T2Assembly.PBasisExists`, proved by `T2PBasis.pBasisExists_holds` (#617).

**B2 (the monomials).** There is a monomial map $\varphi \colon G \to \Omega^\times$. This is Lemma 3.55.11, with the proof in Section 3.55. Lean: `T2Assembly.MonomialSection`, proved by `T2MonomialSection.monomialSection_holds` (#617).

**B3 (the complete choice).** Let $t$ be as in B1 with $\operatorname{dist}(t, B) = \infty$. Then there is $t' \in F$ such that $x, t'$ are algebraically independent, $F \subseteq k(x, t')^h$, $\operatorname{dist}(t', B) = \infty$, and each support of $t'$ is full. This is Lemma 3.55.18 with the first part of the proof of Proposition 3.55.19 (Section 3.55), and Theorem 5.8.3, part 1 (Section 5.8). The Lean proof takes route (b) of Section 5.15, Theorem 5.15.8, which avoids the Hahn field. Lean: `T2Assembly.CompleteChoice`, proved for $p$ prime by `T2SupportChoice.completeChoice_holds` (#642).

**B4 (the support in the complete case).** If $x, t'$ are algebraically independent and $\operatorname{dist}(t', B) = \infty$, then $t'$ has a support. This is Lemma 3.55.15, part 4, with the proof in Section 3.55. Lean: `T2Assembly.CompleteSupport`, proved by `T2SupportSequence.completeSupport_holds` (#607).

**B5 (the chain).** Let $t$ be as in B1 with $\operatorname{dist}(t, B) < \infty$. Then there are $n_0 \ge 1$ prime to $p$, a homomorphism $\psi$ with $\psi(u)^{n_0} = \varphi(u)$, and fields $L_0 \subseteq \cdots \subseteq L_n$ in $\Omega$ such that $t$ is a coordinate of $L_0$ over $K'$, each $L_{i + 1} = L_i(\theta_i)$ is a defect step, and $L_n = F^h(x^{G'})$. This is Proposition 5.4.10 with Lemma 5.4.5, with the proofs in Section 5.4. Lean: `T2Assembly.ChainExists`, proved for $p$ prime by `T2ChainExists.chainExists_holds` (#645).

**B6 (one defect step).** Let $\theta_0$ be a coordinate of $L$ over $K'$, and let $L(\theta) | L$ be a defect step. Then there is $c \in L$ such that $\theta - c$ is a coordinate of $L(\theta)$ over $K'$. This is Proposition 5.4.9 (Section 5.4). The Lean proof follows route (c) of Section 5.15 (Proposition 5.15.9 and Theorems 5.15.12 and 5.15.15) for the dominance at a value and Case 2 off the values, and Section 5.16 (Theorems 5.16.10 and 5.16.12) for Case 1 off the values. Lean: `T2Assembly.DefectStep`, proved by `T2CaseOneIrrational.defectStep_holds` (#672).

**B7 (the tame descent).** If $F^h(x^{G'})$ has a coordinate over $K'$, then $F^h$ has a coordinate over $B$. This is Proposition 5.4.12 with Lemma 5.4.11 (Section 5.4). The Lean proof follows route (d) of Section 5.15, Proposition 5.15.19. Lean: `T2Assembly.TameDescent`, proved for $p$ prime by `T2ConjugateSwap.tameDescent_holds` (#637).

**B8 (the support of a coordinate).** Each coordinate of $F^h$ over $B$ has a support. This is Lemma 5.5.1, part 2, with the proof in Section 5.5. Lean: `T2Assembly.SupportSequence`, proved by `T2SupportSequence.supportSequence_holds` (#607).

**B9 (the perturbation).** Let $\theta$ be a coordinate of $L$ over $B$, let $y_0 \in \Omega^\times$ with $\nu(\theta - b) \le \nu(y_0)$ for each $b \in B$, and let $\theta' \in L$ with $\nu(\theta' - \theta) > \nu(y_0)$. Then $\theta'$ is a coordinate of $L$ over $B$. This is Lemma 5.4.3, with the proof in Section 5.4. The proof uses the algebraic maximality of $B$, Theorem 5.11.3, part 1 (Section 5.11). Lean: `T2Assembly.Perturbation`, proved for $p$ prime by `T2UnionPerturbation.perturbation_holds` (#615, with #606 for Theorem 5.11.3).

**B10 (the change of the coordinate).** Let $s \in F$ be a coordinate of $F^h$ over $B$ with a support. Then $F^h$ has a coordinate over $B$ with a full support. This is step 2 of the proof of Theorem 5.5.3, with Lemma 5.5.2, part 3 (Section 5.5). The Lean proof follows route (a) of Section 5.15, Theorem 5.15.4. Lean: `T2Assembly.MonomialChange`, proved for $p$ prime by `T2SupportFiniteIndex.monomialChange_holds` (#631).

**B11 (the rational subfield).** Let $w \in F$ be a coordinate of $F^h$ over $B$ with a full support. Then $x, w$ are algebraically independent over $k$, and $F \subseteq k(x, w)^h$. This is Lemma 5.5.2, parts 1 and 2, and step 4 of the proof of Theorem 5.5.3 (Section 5.5). Lean: `T2Assembly.RationalSubfield`, proved by `T2RationalSubfield.rationalSubfield_holds` (#612).

**B12 (the property M for an infinite chain).** Let $G$ be not finitely generated. Let $w \in F$ be such that $x, w$ are algebraically independent and $w$ has a full support, and let $E' = k(x, w)$ with the restriction of $\nu$. Then M($E'$) holds, and $\nu$ has local uniformization on $E'$. This is Lemma 5.5.6 with Theorem 5.13.11 (Section 5.13), with Lemma 5.13.7 in the form of Theorem 5.17.6 (Section 5.17). Corollary 5.17.8 is B12. Lean: `T2Assembly.ChainM`, proved by `T2MonomialTransform.chainM_holds` (#675).

**B13 (the property M at the level zero).** Let $g_1, \dots, g_m$ be a basis of $G$, let $x, w$ be algebraically independent, and let $w$ have a support. Then M($k(x, w)$) holds. This is Proposition 5.9.2 and Lemma 5.9.3 (Section 5.9). Corollary 5.14.6 (Section 5.14) gives a second proof of the same case. Lean: `T2Assembly.FiniteChainM`, proved for $p$ prime by `T2FiniteChainM.finiteChainM_holds_of_prime` (#610).

**B14 (the transfer).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with the residue field $k$. Let $E \subseteq F$ be a subfield that contains $k$, such that $F | E$ is finite and separable and $E$ is dense in $F$. If M($E$) holds, then M($F$) holds. This is Theorem 5.10.3, with the proof in Section 5.10, and Corollary 5.10.4. Lean: `T2Assembly.Transfer`, proved by `T2Transfer.transfer_holds` (#602).

For a prime $p$ all fourteen fields hold: this is `T2Proof.t2Hypotheses_holds` (#698). B3, B5, B7, B9, B10 and B13 are the inputs whose Lean proofs use that $p$ is prime.

### The final deduction

**Proposition 5.18.3 (the two conclusions from the inputs).** Let $p$ and $m$ be natural numbers, and let $k$, $(F, \nu)$ and $G$ be as in Theorem 5.1.1, with $k$ of characteristic $p$.

1. If B1 to B14 hold, then M($F$) holds.
2. If M($F$) holds, then $\nu$ has local uniformization on $F$.

Status: part 1 is a result of this project, and its proof is the Lean proof `T2Assembly.propertyMTameCorankOne_of_hypotheses`. Part 2 is Lemma 3.45.6.

*Proof.* (1) Since $G$ has the rational rank $m$ and $\dim_{\mathbb{F}_p}G/pG \ge m$, there are $x_1, \dots, x_m \in F$ whose values are linearly independent modulo $p$. We choose them as follows.

If $G$ is finitely generated, then $G \cong \mathbb{Z}^m$ (Lemma 3.55.6, part 4). We take $x_1, \dots, x_m$ whose values form a basis of $G$ (`T2Assembly.exists_isMonomialData_isValueBasis`, step (i) of the proof of Theorem 5.1.1). A basis of $G$ gives a basis of $G/pG$, so the values are independent modulo $p$. If $G$ is not finitely generated, we take any $x_1, \dots, x_m$ whose values are independent modulo $p$.

B2 gives a monomial map $\varphi$, and Lemma 5.18.1 gives $w$. Put $E' = k(x, w)$. If $G$ is finitely generated, B13 gives M($E'$). If not, B12 gives M($E'$).

Now $E'$ has the transcendence degree $m + 1$ over $k$, as $F$ has. So $F | E'$ is finite. Since $F \subseteq E'^h$ and $E'^h | E'$ is separable, $F | E'$ is separable. By Lemma 4.5.1, $E'$ is dense in $E'^h$, so $E'$ is dense in $F$ (`T2Assembly.finite_separable_dense_of_le_henselization`). B14 gives M($F$).

(2) Lemma 3.45.6 (`hasLocalUniformization_of_hasPropertyM`, #683). $\square$

**Remark 5.18.4 (the role of Target T1).** The Lean theorem `T2Assembly.localUniformizationTameCorankOne_of_hypotheses` was written before Lemma 3.45.6 was in Lean. It proves local uniformization directly. If $G$ is finitely generated, it uses B0. If not, B12 gives local uniformization on $E'$, and the étale lift of Lemma 4.6.14 (`T1EtaleLift.hasLocalUniformization_of_denseSubfield`) moves it to $F$. Part 2 of Proposition 5.18.2 gives a second route, and this route does not use B0. The theorem `T2Proof.localUniformizationTameCorankOne_of_propertyMTameCorankOne` states this route in Lean. It holds for each $p$, also for $p = 0$. So for local uniformization in the setting of Theorem 5.1.1, Target T1 is not needed. The first route remains in Lean as `T2Proof.localUniformizationTameCorankOne_holds`.

**Remark 5.18.5 (the case $p \ne 0$ not prime).** The characteristic of a field is $0$ or a prime. So if $p \ne 0$ is not a prime, no field $k$ has the characteristic $p$, and the Lean statements for this $p$ hold with no content (`CharP.char_is_prime_or_zero`). The theorems `T2Proof.localUniformizationTameCorankOne_of_ne_zero` and `T2Proof.propertyMTameCorankOne_of_ne_zero` state the two conclusions for each $p \ne 0$ in this way. In the setting of Theorem 5.1.1 the number $p$ is the characteristic of $k$ and $p > 0$, so it is a prime.

*Proof of Theorem 5.1.1.* The characteristic $p$ of $k$ is a prime. For a prime $p$, each of B1 to B14 holds: the paragraphs of the section "The hypotheses" name the handbook proof of each, and `T2Proof.t2Hypotheses_holds` checks the fourteen statements in Lean. Proposition 5.18.2, part 1, gives M($F$). Part 2 gives local uniformization on $F$. $\square$

This proof is Corollary 5.10.5 in the order of the Lean proof. Sections 5.15 to 5.17 replace some handbook proofs of the inputs by the shorter Lean routes, and they do not change the statement.

### A reading guide

A reader who wants to check the proof for a prime $p$ can read the sections in this order. Each item uses only items above it and the known input of Section 5.1, "The quoted input".

1. Section 3.45: Definition 3.45.3 (the property M) and Lemma 3.45.6 (M gives local uniformization).
2. Section 3.55: Lemma 3.55.6, Proposition 3.55.7 (B1), Lemma 3.55.11 (B2), Lemma 3.55.15 (B4), Lemma 3.55.18 and Proposition 3.55.19 (B3), and (M1) in characteristic $p$.
3. Section 5.1: the theorem, Lemma 5.1.2 and the notation.
4. Sections 5.2, 5.11 and 5.12: the union base. Theorem 5.11.3 gives its algebraic maximality without [Kuh10], and Section 5.12 traces each former use of [Kuh10].
5. Sections 5.3 and 5.7: the dominant index theorem over a union base, and the ties.
6. Section 5.4: Lemma 5.4.3 (B9), Lemma 5.4.5 and Proposition 5.4.10 (B5), Proposition 5.4.9 (B6), Lemma 5.4.11 and Proposition 5.4.12 (B7).
7. Sections 5.15 and 5.16: the Lean routes (a) to (d) and Case 1 off the values. Route (b) is B3, route (c) with Section 5.16 is B6, route (d) is B7, and route (a) is B10.
8. Section 5.5: Lemma 5.5.1 (B8), Lemma 5.5.2 and Theorem 5.5.3 (B10, B11), Lemma 5.5.6, and the proof of Theorem 5.1.1.
9. Section 5.8: Theorem 5.8.3, the case of an infinite distance (B3).
10. Sections 5.9 and 5.14: the property M at the level zero (B13).
11. Sections 5.13 and 5.17: the property M for an infinite chain (B12).
12. Section 5.10: the transfer (B14) and Corollary 5.10.5.
13. Sections 4.6 and 4.8: Lemma 4.5.1 (density), Lemma 4.6.14 (the étale lift) and Target T1 (B0). These are needed only for the first route of Remark 5.18.3.
14. This section.

### Lean

The module `T2Proof` (#698) has six theorems.

- `T2Proof.t2Hypotheses_holds`: for a prime $p$ and each $m$, the fourteen statements `T2Assembly.T2Hypotheses p m` hold.
- `T2Proof.localUniformizationTameCorankOne_holds`: for a prime $p$ and each $m$, the statement `LocalUniformizationTameCorankOne p m` holds. The proof uses B0.
- `T2Proof.propertyMTameCorankOne_holds`: for a prime $p$ and each $m$, the statement `PropertyMTameCorankOne p m` holds.
- `T2Proof.localUniformizationTameCorankOne_of_propertyMTameCorankOne`: for each $p$ and $m$, the property M gives local uniformization (Remark 5.18.3).
- `T2Proof.localUniformizationTameCorankOne_of_ne_zero` and `T2Proof.propertyMTameCorankOne_of_ne_zero`: the two statements for each $p \ne 0$ (Remark 5.18.4).

The module only puts merged results together. The command `#print axioms` for the main theorems shows only `propext`, `Classical.choice` and `Quot.sound`.

### What this section does not prove

- It does not treat the characteristic $0$, and Section 5.19 does. Theorem 5.1.1 assumes $p > 0$, but the Lean statements also have the case $p = 0$, and the modules of this section do not prove `LocalUniformizationTameCorankOne 0 m` or `PropertyMTameCorankOne 0 m`. With the modules of this section alone, six fields of `T2Assembly.T2Hypotheses 0 m` are not proved in Lean: B3, B5, B7, B9, B10 and B13. B0 for $p = 0$ is not proved in Lean either. Each of these gaps reduces to one fact, (M1) of Section 3.55 in the characteristic $0$: the algebraic maximality of the henselian Hahn model base with the residue characteristic $0$. For B13 this is the statement `T1CompleteCase.MonomialAlgebraicallyMaximal 0 m`. Section 5.19 proves this fact, the six fields and the two Lean statements for $p = 0$. In the characteristic $0$, local uniformization itself is a theorem of Zariski.
- No reader outside the project has checked the proofs that this section cites, the Lean proofs, or the translation of the Lean statements into the language of this section.
- The proof is not published, and it is not in a journal.
- It does not treat Target T3, the wild case $\dim_{\mathbb{F}_p}G/pG < m$ of corank one. Target T3 is the hard part of the problem. Theorem 7.14.1 in Section 7.14 proves it, as a result of this project that no outside expert has read. Under the policy of Theorem 13.9.7 such results do not close the kernel K2 (Conjecture 2.7.11), so K2 stays open, and the open problem is not solved.

### Status

This section reports the Lean project with the module `T2Proof` of #698. Lemma 5.18.1 and Proposition 5.18.2, part 1, are results of this project, and they follow the Lean proofs. Proposition 5.18.2, part 2, is Lemma 3.45.6. Remark 5.18.4 is elementary. For a prime $p$, the Lean statements of Target T2 are proved in Lean as a result of this project. A reader outside the project has not checked them. Section 5.19 treats the characteristic $0$. Theorem 7.14.1 proves Target T3, as a result of this project that no outside expert has read (Section 7.14).

### Notes and references

The structure of the proof comes from the Lean modules `T2Assembly` and `T2Proof`. The handbook proof of Theorem 5.1.1 is at the end of Section 5.5, and Corollary 5.10.5 gives the form through Sections 5.9 and 5.10. The order of the inputs here is the order of the Lean proof.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303 to 321. Used through Theorem 4.2.6 in Sections 5.3 to 5.5. Not compared with the source here.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used for the standard facts on henselizations, immediate extensions and algebraic maximality. Not compared with the source here.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used through Section 5.17 for the dimension of local rings. Not compared with the source here.
- The formal proof: tamnd/singularity-lean, issue #580, with the pull requests #698 (`T2Proof`), #602, #606, #607, #610, #612, #615, #617, #631, #637, #642, #645, #672 and #675 (B1 to B14), #667 (Target T1), #683 (Lemma 3.45.6) and #712 (Theorem 4.8.24).
