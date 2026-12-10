---
title: The property M across the step
nodes: []
sources: [KK09, CP19, CJS20, Kuh10, Ful93, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The property M across the step

Target T7 asks that local uniformization goes up along one step $K \subseteq K(a^{1/p})$. Chapter 3 works with a stronger property than local uniformization, the property M of Definition 3.45.3. For the pairs with the transcendence defect $s = 1$, Proposition 3.50.7 says that M is the same as a good ring, and that it gives local uniformization. So it is natural to ask that the property M goes up along one step. This section states this form of Target T7 and collects what Section 2.8, Section 3.50 and Chapter 4 prove on it. Case R keeps a good ring. The Frobenius map moves a good ring between $L$ and $K_0$. One step of case D over a rational base keeps a good ring. The general step of case D is Problem 2.8.19, and we show that the form M of Target T7 is equivalent to it. In the cell 3, and for $n \le 3$, the form M holds. Section 11.12 proves it for the tame fields from Theorem 5.1.1, which is a claim by its Status. In the other cases it is open, and Section 11.9 states the smallest open cases.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $m \ge 1$. We say that a valued field $(F, \nu)$ is *in the Setting* if it is in the Setting of Section 3.50 for this $m$: $F/k$ is a function field of transcendence degree $m + 1$, $\nu$ is a valuation of $F/k$ of rank one, $\operatorname{rr}\Gamma_F = m$, and $F\nu = k$. We use M($F$) of Definition 3.45.3, the good rings of Definition 3.50.1, the invariant $d$ of Definition 7.1.1 and the notation of Section 11.3 for a step: $a \in E \setminus E^p$, $E' = E(\theta)$ with $\theta^p = a$, and the unique extension of the valuation to $E'$ (Lemma 11.3.1). We write $\nu$ also for this extension.

**Lemma 11.8.1 (the Setting and the class).** Let $n = m + 1$.

1. A valued field $(F, \nu)$ is in the Setting if and only if $(F, \nu) \in \mathcal{C}(n, k)$ with $s = 1$.
2. For $m \ge 3$ the pairs of the Setting are the pairs of the cells 3 and 4. For $m \le 2$ they lie in the cell 1.
3. The pair is tame in the sense of Definition 7.1.1 if and only if $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = n - 1$. Each pair of the Setting with a finitely generated value group is tame. So for $m \ge 3$ the wild pairs of the Setting are exactly the wild pairs of the cell 4.
4. If $(E, \nu)$ is in the Setting and $a \in E \setminus E^p$, then $(E(a^{1/p}), \nu)$ is in the Setting, with the same $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$. The value group of $E(a^{1/p})$ is finitely generated if and only if $\Gamma_E$ is.

Parts 1 to 3 are not in Lean. Part 4 is in Lean, except the claim on $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$, with no open Prop. `Singularity.IsInT7Class.of_finiteDimensional` puts $(E(a^{1/p}), \nu)$ in the class for $k$ algebraically closed, and `Singularity.IsInT7Class.rationalRank_eq_and_index_le` gives the same rational rank and the last sentence (tamnd/singularity-lean#827). The step is finite by `Singularity.T7ClassClosure.finiteDimensional_of_adjoin_eq_top`. The earlier forms for $E'^{p^e} \subseteq E$ are in the module `Singularity.Valuation.T7ClassClosure` (#783).

Status: proved in this handbook. It is bookkeeping with the definitions and Proposition 11.2.6.

*Proof.* Part 1. Both conditions say: a function field of transcendence degree $n = m + 1$, a valuation of rank one, the residue field $k$, and $\operatorname{rr}\Gamma_F = m = n - 1$, that is, $s = 1$. Part 2 is Definition 11.1.4 with $s = 1$.

Part 3. In Definition 7.1.1 the pair is tame if $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = m = n - 1$, and this is the condition of Definition 11.1.4. If $\Gamma_F$ is finitely generated, then $\Gamma_F \cong \mathbb{Z}^m$, because it is torsion-free of rational rank $m$. Then $\Gamma_F/p\Gamma_F \cong (\mathbb{Z}/p\mathbb{Z})^m$, and the pair is tame. So a wild pair has a value group that is not finitely generated, and for $m \ge 3$ it lies in the cell 4.

Part 4. Proposition 11.2.6 for the finite extension $E(a^{1/p})/E$ gives the class, the rational rank, finite generation and the dimension of $\Gamma/p\Gamma$. $\square$

### The form M of Target T7

**Definition 11.8.2 (Target T7 for the property M).** Let $n = m + 1 \ge 2$. *Target T7$^{\mathrm{M}}$ for $n$ over $k$*, written T7$^{\mathrm{M}}$($n, k$), is this statement. Let $(K, \nu) \in \mathcal{C}(n, k)$ with $s = 1$, let $a \in K \setminus K^p$, and let $K' = K(\theta)$ with $\theta^p = a$. If M($K$) holds, then M($K'$) holds. Let $c$ be a set of pairs of $\mathcal{C}(n, k)$ with $s = 1$. We say that T7$^{\mathrm{M}}$ *holds in $c$* if the statement holds for each $(K, \nu)$ in $c$.

Lean: `Singularity.PropertyMPthRootStep p m` (tamnd/singularity-lean#787), a Prop. Lean proves it for each $p$ and each $m$ with no named hypothesis (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`), from the Lean forms of Theorem 7.14.1, part 1, and Theorem 5.1.1 (`Singularity.T3Main.propertyMWildCorankOne_holds`, `Singularity.T2Proof.propertyMTameCorankOne_holds`). In Lean $k$ is algebraically closed of characteristic $p$, $K$ is a function field of transcendence degree $m + 1$, the valuation ring $V$ has dimension one, residue field $k$ and rational rank $m$, and $K'$ is a field generated over $K$ by one $z$ with $z^p = a$. The conclusion is M for each valuation ring of $K'$ over $V$. The property M is `Singularity.HasPropertyM`. The forms in case R, in case D and for a finitely generated value group are the Props `Singularity.PropertyMPthRootStepRamified`, `Singularity.PropertyMPthRootStepDefect` and `Singularity.PropertyMPthRootStepFinitelyGenerated`. Lean proves the form in case D in the same way (`Singularity.T7OpenProblems.propertyMPthRootStepDefect_holds`). The step from M to local uniformization is `Singularity.hasLocalUniformization_of_hasPropertyM`. The form for a set $c$ is not in Lean.

By Proposition 3.50.7, M($K$) holds if and only if $K$ has a good ring, and M($K'$) gives local uniformization of the valuation of $K'$. So T7$^{\mathrm{M}}$ in a set $c$ that is closed under steps gives the conclusion of Target T7 in $c$ for the pairs $(K, \nu)$ with M($K$). We do not know that local uniformization of $\nu$ gives M($K$) for a pair of the Setting. Section 3.50 says this. So T7$^{\mathrm{M}}$ does not give T7 in a direct way, and T7 does not give T7$^{\mathrm{M}}$.

### Case R keeps a good ring

**Proposition 11.8.3 (case R keeps a good ring).** Let $(E, \nu)$ be in the Setting with a good ring, let $a \in E \setminus E^p$, and assume that the step $E' = E(\theta)$ with $\theta^p = a$ is in case R. Then $E'$ has a good ring, M($E'$) holds, and the valuation of $E'$ has local uniformization.

This statement is not in Lean. Good rings are defined in Lean (`Singularity.IsGoodRing`, tamnd/singularity-lean#830), but the claim that $E'$ has a good ring is not proved there. Its form for the property M is `Singularity.T7PropertyMStep.propertyM_pthRootStep_ramified` (#787). It proves the Prop `Singularity.PropertyMPthRootStepRamified` from the Prop `Singularity.PropertyMRamifiedRadicalStep`, which is Lemma 3.50.10 with $\ell = p$ together with Proposition 3.50.7. `Singularity.T7RadicalStepM.propertyMRamifiedRadicalStep` (tamnd/singularity-lean#1128) proves that Prop with no hypothesis, by Theorem 11.31.6, part 1, with $s = 1$ and $\ell = p$, and Proposition 11.31.4. So `Singularity.T7RadicalStepM.propertyMPthRootStepRamified` proves the form for the property M with no open Prop. Lemma 3.50.6 for $A = k$ (`Singularity.T7GoodRing.goodRingMonomialOfPropertyM`) and Proposition 3.50.5 (`Singularity.T7GoodRing.goodRingLeHenselization`) are proved in Lean with no hypothesis. The chart of Lemma 3.50.10 is proved in Lean with no open Prop (`Singularity.T7RamifiedStep.exists_isGoodRing_of_pow_eq`). `Singularity.T7OpenProblems.propertyMPthRootStepRamified_holds` (tamnd/singularity-lean#2996) gives the same form by the route of Lemma 3.50.10, with `RationalM` supplied, also with no named hypothesis.

Status: a result of this project, with cited input (Theorem 3.47.2, with its cited input [Kuh10, Theorem 1.1], [Nar21], [NN, Section 7], and [Ful93, Section 2.6] through Lemma 3.50.2). The proof is new, and it is not yet in a journal. It is Proposition 2.8.17, part 3, and it rests on Lemma 3.50.10 and Proposition 3.50.7.

*Proof.* The field $E$ has rank one and the perfect residue field $k$, so the setting of Section 11.3 holds for $E$ and $a$. In case R choose $h \in E$ with $\nu(a - h^p) = \delta(a)$. By Theorem 11.3.6, part 1, $\nu(a - h^p) \notin p\Gamma_E$. Let $g = a - h^p$ and $\theta' = \theta - h$. Then $g \ne 0$, because $a \notin E^p$, and $\theta'^p = \theta^p - h^p = g$, because the Frobenius map is additive. Also $E(\theta') = E(\theta) = E'$. Lemma 3.50.10 with $\ell = p$, the element $g$ and the root $\theta'$ gives a good ring of $E'$, M($E'$) and local uniformization. $\square$

The proof uses only that $\nu(g) \notin p\Gamma_E$ for one $g$ with $E' = E(g^{1/p})$. By Theorem 11.3.6, part 3, case R is the case $e(E'/E) = p$, and Corollary 3.50.11, part 2, gives the same proof from a $y \in E'$ with $\nu(y) \notin \Gamma_E$. Example 11.8.11 below shows a step of case R with $\nu(a) = 0 \in p\Gamma_E$. There one must first subtract the $p$-th power $h^p = 1$.

### The Frobenius twist and the tower

In Proposition 11.1.6 the field $K_0 = L^q$ is the image of $L$ under $\varphi(y) = y^q$. The next proposition moves a good ring along $\varphi$.

**Proposition 11.8.4 (the Frobenius twist).** Let $(F, \nu)$ be in the Setting, let $S \subseteq \mathcal{O}_\nu$ be finite, and let $L$, $w$, $q$, $\varphi$ and $K_0 = M_0 \subsetneq \dots \subsetneq M_r = F$ be as in Proposition 11.1.6.

1. $(L, w)$, $(K_0, \nu)$ and each $(M_i, \nu)$ are in the Setting.
2. $L$ has a good ring if and only if $K_0$ has a good ring. So M($L$) holds if and only if M($K_0$) holds.

This statement is not in Lean.

Status: part 1 is proved in this handbook. Part 2 is proved in this handbook for good rings, and its last sentence uses Proposition 3.50.7, a result of this project with cited input. It is Proposition 2.8.17, parts 1 and 2.

*Proof.* Part 1. By Lemma 11.8.1, part 1, $(F, \nu) \in \mathcal{C}(m + 1, k)$ with $s = 1$. By Proposition 11.2.5, parts 1 and 4, applied to the subfields $K_0 \subseteq M_i \subseteq F$ of finite index, each $(M_i, \nu)$ lies in $\mathcal{C}(m + 1, k)$ with the same rational rank $m$. By Proposition 11.2.6, the same holds for $(L, w)$. Lemma 11.8.1, part 1, gives part 1.

Part 2. Let $S_L$ be a good ring of $L$ with the parameters $(x_1, \dots, x_m, t)$. The map $\varphi \colon L \to K_0$ is a ring isomorphism with $\varphi(k) = k$ (Proposition 11.1.6, part 1). If $S_L$ is a localization of $k[c_1, \dots, c_l]$ at a prime, then $\varphi(S_L)$ is a localization of $k[\varphi(c_1), \dots, \varphi(c_l)]$ at the image prime. So $\varphi(S_L)$ is essentially of finite type over $k$. A ring isomorphism keeps regularity, so $\varphi(S_L)$ is a regular local ring with the regular system of parameters $(\varphi(x_1), \dots, \varphi(x_m), \varphi(t))$. Its fraction field is $\varphi(L) = K_0$. By Proposition 11.1.6, part 1, $\varphi(\mathcal{O}_w) = \mathcal{O}_\nu \cap K_0$ and $\varphi(\mathfrak{m}_w) = \mathfrak{m}_\nu \cap K_0$. So $\varphi(S_L) \subseteq \mathcal{O}_\nu$, and the maximal ideal $\varphi(\mathfrak{m}_{S_L})$ lies in $\mathfrak{m}_\nu$. Thus $\nu$ dominates $\varphi(S_L)$. The values $\nu(\varphi(x_i)) = q\,w(x_i)$ are linearly independent over $\mathbb{Q}$, because the values $w(x_i)$ are. So $\varphi(S_L)$ is a good ring of $K_0$. The converse is the same argument with $\varphi^{-1}$, which maps $\mathcal{O}_\nu \cap K_0$ onto $\mathcal{O}_w$ and divides each value by $q$. The last sentence is Proposition 3.50.7 for $L$ and for $K_0$. $\square$

**Proposition 11.8.5 (good rings along the tower).** In the situation of Proposition 11.8.4:

1. If $M_j$ has a good ring and each step $M_i/M_{i-1}$ with $i > j$ is in case R, then $F$ has a good ring, M($F$) holds, and $\nu$ has local uniformization.
2. If $K_0$ has a good ring and $(\Gamma_F : \Gamma_{K_0}) = [F : K_0]$, then $F$ has a good ring, M($F$) holds, and $\nu$ has local uniformization.
3. If $K_0$ has a good ring and T7$^{\mathrm{M}}$($m + 1, k$) holds in a set of pairs that contains each $(M_i, \nu)$, then each $M_i$ has a good ring, M($F$) holds, and $\nu$ has local uniformization.

This statement is not in Lean as a whole. The step of part 3 from M($K_0$) to M($F$) along a finite purely inseparable extension in the class is `Singularity.T7OpenProblems.hasPropertyM_of_propertyMPthRootStep_holds` (tamnd/singularity-lean#2996), with the form M of Target T7 supplied by `Singularity.T7OpenProblems.propertyMPthRootStep_holds`, with no named hypothesis. The claims on good rings are not in Lean.

Status: a result of this project, with the cited input of Proposition 11.8.3. The proof is new, and it is not yet in a journal. Part 1 is Proposition 2.8.17, part 4.

*Proof.* Part 1. By induction on $i \ge j$, Proposition 11.8.3 for the step $M_i = M_{i-1}(b_i)$, with $a_i = b_i^p \in M_{i-1} \setminus M_{i-1}^p$, gives a good ring of $M_i$. Each $M_{i-1}$ is in the Setting by Proposition 11.8.4, part 1. For $i = r$ we get a good ring of $F$, and Proposition 3.50.7 gives M($F$) and local uniformization.

Part 2. By Corollary 11.3.8, the number of the steps in case D is $\log_p[F : K_0] - \log_p(\Gamma_F : \Gamma_{K_0}) = 0$. So each step is in case R, and part 1 with $j = 0$ applies.

Part 3. By induction on $i$: M($M_0$) holds by Proposition 3.50.7, and T7$^{\mathrm{M}}$ for the pair $(M_{i-1}, \nu)$ and the element $a_i$ gives M($M_i$). Proposition 3.50.7 turns M into a good ring and gives local uniformization for $i = r$. $\square$

The hypothesis of part 2 says that the tower has no step of case D. It holds when $s = 0$ (Lemma 11.7.1), but the Setting has $s = 1$. In Example 11.2.11 it fails, and in the cell 3 it can fail (Example 11.3.10). In parts 1 to 3 the hard hypothesis is a good ring of $K_0$. By Proposition 11.8.4 it is the same as M($L$), and $L$ is a field of the Setting in the same cell as $F$. Theorem 11.1.5 gives a regular center of $w$ on $L$, but its local ring need not have parameters with values that are linearly independent over $\mathbb{Q}$. So the tower reduces M($F$) to M($L$) and to the steps, and it does not give a good ring of $K_0$. This is the arrow "a good ring of $K_0$" of the chain table of Section 2.8, and it is open (Problem 11.9.8). Given claims of Chapter 7, Corollary 11.28.6 gives one choice of $L$ for which $K_0$ has a good ring, but for that choice the tower can have steps of case D (Example 11.28.13).

### One step of case D over a rational base

**Proposition 11.8.6 (case D over a rational base).** Let $(F, \nu)$ be in the Setting. Let $u_1, \dots, u_m, x \in F$ be algebraically independent over $k$, such that $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$ and $\Gamma_F = \bigoplus_i\mathbb{Z}\nu(u_i)$. Let $K_0' = k(u_1, \dots, u_m)$ and $E = K_0'(x)$, and assume that $F = E(\theta)$ with $\theta^p \in E \setminus E^p$. Then the step $F/E$ is in case D, and $F$ has a good ring. So M($F$) holds, and $\nu$ has local uniformization.

This statement is not in Lean in this form. `Singularity.T7PropertyMStep.propertyM_pthRootStep_rationalBase` (tamnd/singularity-lean#787) proves a form for the property M, with no open Prop. Its hypotheses are: $k$ is algebraically closed, $\operatorname{trdeg}_k F = m + 1$, $\nu$ has rank one, $F\nu = k$, the rational rank is $m$, the values of nonzero elements $u_1, \dots, u_m$ generate $\Gamma_F$, and $\theta^p \in k(u, x)$ is not a $p$-th power in $k(u, x)$. It gives case D for the step $E(\theta)/E$, the property M of $F$ and local uniformization of $\nu$. It does not ask that $u, x$ are algebraically independent, that the values $\nu(u_i)$ are linearly independent, or that $F = E(\theta)$. Its proof uses Target T1 in place of Volume 5, Theorem 4.8.6. The good ring of the statement is not in Lean, although good rings are defined there (`Singularity.IsGoodRing`).

Status: a consequence of results of this project. It is Proposition 2.8.18. It rests on Volume 5, Theorem 4.8.6, a result of this project, and on Proposition 3.50.7, a result of this project with cited input. Neither is in a journal.

*Proof.* The group $\Gamma_E$ contains the values $\nu(u_i)$, so $\Gamma_E \supseteq \bigoplus_i\mathbb{Z}\nu(u_i) = \Gamma_F \supseteq \Gamma_E$, and $\Gamma_E = \Gamma_F$. Both residue fields are $k$. So $F/E$ is immediate, and by Theorem 11.3.6, part 3, the step is in case D. In the same way $\Gamma_{K_0'} = \Gamma_F$ and $K_0'\nu = k$, so $F/K_0'$ is immediate. The field $F$ is purely inseparable of degree $p$ over $K_0'(x)$, and it has the transcendence degree $1$ over $K_0'$. Volume 5, Theorem 4.8.6, gives $y \in F$ with $F \subseteq K_0'(y)^h$, where the henselization is taken in a henselization of $F$. Then $k(u, y) = K_0'(y) \subseteq F \subseteq k(u, y)^h$, and the values $\nu(u_i)$ are linearly independent over $\mathbb{Q}$. This is statement 3 of Proposition 3.50.7 with the parameters $(u, y)$. So $F$ has a good ring, M($F$) holds, and $\nu$ has local uniformization. $\square$

The hypothesis $\Gamma_F = \bigoplus_i\mathbb{Z}\nu(u_i)$ asks that the value group is finitely generated, and that $m$ elements of a transcendence basis carry it. So the pairs of this proposition lie in the cell 3 or, for $m \le 2$, in the cell 1. There Theorem 11.7.5 gives M($F$) with no condition on the step. Proposition 11.8.6 has a different proof: it finds the parameter $y$ of the henselization directly, and it does not use Theorem 4.1.3. Volume 5, Theorem 4.10.20, treats one more case of one step, with a finite distance. It gives a generator of a henselization that need not lie in the field above, and so it does not give a good ring (Section 2.8).

### The form M and Problem 2.8.19

**Theorem 11.8.7 (the form M is the step of case D).** Let $n = m + 1$. These statements are equivalent.

1. T7$^{\mathrm{M}}$($n, k$) holds.
2. For each $(E, \nu)$ in the Setting with M($E$) and each $a \in E \setminus E^p$ such that the step $E(a^{1/p})/E$ is in case D, M($E(a^{1/p})$) holds.
3. Problem 2.8.19 holds for each $(E, \nu)$ in the Setting with this $m$.

The same equivalence holds in each set $c$ of pairs of the Setting that is closed under steps, with T7$^{\mathrm{M}}$ in $c$ and the fields $E$ in $c$.

Lean: statements 1 and 2 are `Singularity.T7PropertyMStep.propertyMPthRootStep_iff_defect` (tamnd/singularity-lean#787): `Singularity.PropertyMPthRootStep p m` holds if and only if `Singularity.PropertyMPthRootStepDefect p m` holds. It is proved from the Prop `Singularity.PropertyMRamifiedRadicalStep`, and `Singularity.T7RadicalStepM.propertyMPthRootStep_iff_defect` (tamnd/singularity-lean#1128) proves it with no open Prop. Statement 2 reduces further in Lean: by `Singularity.T7UnobstructedStep.propertyMPthRootStep_iff_obstructed` (tamnd/singularity-lean#1133), statement 1 holds if and only if the Prop `Singularity.PropertyMObstructedStep` holds. This Prop is the form M of Problem 11.29.17, and Lean proves it (`Singularity.T7OpenProblems.propertyMObstructedStep_holds`). Lean also proves statements 1 and 2 with no named hypothesis (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`, `Singularity.T7OpenProblems.propertyMPthRootStepDefect_holds`), by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields. The step from the two cases to statement 1 is `Singularity.T7PropertyMStep.propertyMPthRootStep_of_cases`, with no open Prop. `Singularity.T7OpenProblems.propertyMPthRootStep_iff_defect_holds` (tamnd/singularity-lean#2996) is the equivalence of statements 1 and 2 by the route of Lemma 3.50.10, with `RationalM` supplied, and `Singularity.T7OpenProblems.goodRingPthRootStepDefect_iff_holds` proves that the Lean form of Problem 11.9.9 is equivalent to the form M of Target T7 for the wild fields, both with no named hypothesis. Statement 3 and the form for a set $c$ are not in Lean. Good rings are defined in Lean (`Singularity.IsGoodRing`, #830), but Problem 2.8.19 is not stated there.

Status: a result of this project, with the cited input of Proposition 11.8.3. The proof is new, and it is not yet in a journal. It is short once Proposition 11.8.3 is given.

*Proof.* (1) gives (2), because (2) is a case of (1) by Lemma 11.8.1, part 1. (2) gives (1): let $(K, \nu)$, $a$ and $K'$ be as in Definition 11.8.2, with M($K$). If the step is in case R, then $K$ has a good ring by Lemma 3.50.6 with $A = k$ and $Z = \emptyset$, and Proposition 11.8.3 gives M($K'$). If the step is in case D, then (2) gives M($K'$).

(2) and (3) are the same statement. In Problem 2.8.19 the field $E$ is in the Setting with a good ring, which is M($E$) by Proposition 3.50.7. The extension $F = E(a^{1/p})$ is immediate, which is case D by Theorem 11.3.6, part 3. The conclusion asks a good ring of $F$, which is M($F$) by Proposition 3.50.7.

For a set $c$ that is closed under steps, the same proof works, because $E(a^{1/p})$ lies in $c$ when $E$ does. $\square$

So the form M of Target T7 is exactly the step of case D, in the form of Problem 2.8.19. Case R adds nothing.

### The known cases of the form M

**Theorem 11.8.8 (the form M in the known cases).** Let $n = m + 1$, let $(E, \nu)$ be in the Setting, let $a \in E \setminus E^p$, and let $E' = E(a^{1/p})$.

1. If $\Gamma_E$ is finitely generated, then M($E$) and M($E'$) hold, and $E$ and $E'$ have good rings. So T7$^{\mathrm{M}}$ holds in the cell 3 for each $n \ge 4$, and Problem 2.8.19 holds when $\Gamma_E$ is finitely generated.
2. If $m \le 2$, then M($E$) and M($E'$) hold, and $E$ and $E'$ have good rings. So T7$^{\mathrm{M}}$($n, k$) holds for $n \le 3$, and Problem 2.8.19 holds for $m \le 2$.
3. Let $(F, \nu)$ be in the Setting with a finitely generated value group, or with $m \le 2$, and let $L$, $K_0$ and $M_i$ be as in Proposition 11.8.4. Then each of these fields has a good ring.

Lean: part 1 for the property M is `Singularity.T7PropertyMStep.propertyM_pthRootStep_finitelyGenerated` (tamnd/singularity-lean#787), which proves the Prop `Singularity.PropertyMPthRootStepFinitelyGenerated p m` for each prime $p$ and each $m$, with no open Prop. Its case D is `Singularity.T7PropertyMStep.propertyM_pthRootStepDefect_finitelyGenerated`. Both use Target T1 in Lean, `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds`, which also gives M($E$). The good rings of part 1, part 2 and part 3 are not in Lean.

Status: part 1 and its case of part 3 are proved in this handbook from Theorem 4.1.3, a result of this project with cited input that no outside expert has read. Part 2 and its case of part 3 are proved from Theorem 3.48.7, a result of this project that depends on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4], and from Proposition 3.50.7. None of these results is in a journal.

*Proof.* Part 1. Theorem 4.1.3 applies to $E$: a function field of transcendence degree $m + 1$, a valuation of rank one, a finitely generated value group of rational rank $m$, and the residue field $k$. It gives M($E$) and a good ring. By Lemma 11.8.1, part 4, $E'$ is in the Setting with a finitely generated value group, and Theorem 4.1.3 applies to it too. So the conclusion of T7$^{\mathrm{M}}$ holds with no use of its hypothesis. For $n \ge 4$ the pairs of the Setting with a finitely generated value group are the pairs of the cell 3 (Lemma 11.8.1, part 2). The last claim is Theorem 11.8.7 for the set of the pairs with a finitely generated value group, which is closed under steps by Lemma 11.8.1, part 4.

Part 2. The fields $E$ and $E'$ have the transcendence degree $m + 1 \le 3$. Theorem 3.48.7 gives M($E$) and M($E'$), and Proposition 3.50.7 gives the good rings. The last claim is Theorem 11.8.7.

Part 3. By Proposition 11.8.4, part 1, these fields are in the Setting. If $\Gamma_F$ is finitely generated, then the value groups of $K_0$ and $M_i$ are subgroups of $\Gamma_F$, and they are finitely generated. The group $\Gamma_L = \frac{1}{q}\Gamma_{K_0}$ is finitely generated too (Proposition 11.2.9, part 2). So part 1 applies to each field. If $m \le 2$, part 2 applies to each field. $\square$

Part 3 says that in the cell 3 the open arrow "a good ring of $K_0$" of Section 2.8 holds. This is Theorem 11.7.5, part 3, in the language of good rings. In the cell 3 the whole chain of Section 2.8 holds: a good ring of $K_0$ by part 3, case R by Proposition 11.8.3, and case D by part 1.

**Corollary 11.8.9 (the tame part and the fields with $d \le m$).** Let $(E, \nu)$ be in the Setting, let $a \in E \setminus E^p$, and let $E' = E(a^{1/p})$.

1. If $E$ is tame, then Theorem 5.1.1 gives M($E$) and M($E'$). So, given Theorem 5.1.1, T7$^{\mathrm{M}}$ and Problem 2.8.19 hold for the tame fields of the Setting.
2. If $d(E') \le m$, then Theorem 7.1.3, parts 1 and 3, give M($E'$).

This statement is not in Lean. The M form of Theorem 5.1.1 is stated in Lean as `Singularity.PropertyMTameCorankOne p r`. The theorem `Singularity.T2Assembly.propertyMTameCorankOne_of_hypotheses` derives it from the structure `Singularity.T2Assembly.T2Hypotheses p r`, and each field of this structure has a Lean proof on the main branch for a prime $p$ (Remark 11.12.5). The theorem `Singularity.T2Proof.propertyMTameCorankOne_holds` (tamnd/singularity-lean#698, Volume 9, Section 5.18) puts them together. So the M form of Theorem 5.1.1 is proved in Lean for each prime $p$, as a result of this project. The case $p = 0$ is proved in Lean too, as a result of this project (tamnd/singularity-lean#744, Volume 9, Section 5.19).

Status: part 1 is now Theorem 11.12.2, parts 1 and 2. It is proved in this handbook from Theorem 5.1.1, which is a claim by its Status: a result of this project with a complete written proof that no outside expert has read. So part 1 has the standing of Theorem 5.1.1. The proof of Theorem 11.12.2 does not use Theorem 11.8.7 or Proposition 3.50.7. Part 2 is a claim with a written proof. It depends on Theorem 7.3.12 through Theorem 7.1.3, part 1, a result of this project that no outside expert has read, and until an outside reading the reader must treat it as a claim (Remark 11.12.6).

*Proof.* Part 1. By Lemma 11.8.1, part 4, $E'$ is in the Setting with $\dim_{\mathbb{F}_p}\Gamma_{E'}/p\Gamma_{E'} = \dim_{\mathbb{F}_p}\Gamma_E/p\Gamma_E = m$. So $E'$ is tame, and Theorem 5.1.1 applies to $E$ and to $E'$. Theorem 11.8.7 for the set of the tame fields, which is closed under steps, gives the rest.

Part 2. By Lemma 11.8.1, part 4, $E'$ is in the Setting. Theorem 7.1.3, part 1, gives HR($E'$), and part 3 gives M($E'$). $\square$

**Remark 11.8.10 (what stays open in the form M).** By Theorem 11.8.8, the form M of Target T7 is proved for $m \le 2$ and for the fields with a finitely generated value group. Theorem 11.12.2 adds the tame fields, with the standing of Theorem 5.1.1, which is a claim by its Status. If we accept the claim Theorem 7.1.3, Corollary 11.8.9, part 2, adds the steps with $d(E(a^{1/p})) \le m$. What is left is the steps of case D over a wild field $E$ of the Setting with $m \ge 3$ and $d(E(a^{1/p})) = m + 1$. Without the claims Theorem 5.1.1 and Theorem 7.1.3, the form M is open for each field of the cell 4. Two general tools of Chapter 3 do not reach these steps.

1. Lemma 3.45.8 moves M from $E$ to a finite extension inside the henselization $E^h$. In case D the element $\theta$ is purely inseparable over $E$ and not in $E$, while $E^h/E$ is separable. So $\theta \notin E^h$ (Corollary 3.50.11, part 2), and the lemma does not apply.
2. Theorem 3.45.12 moves M from a dense subfield $E$ to $F$ if $F$ is separably generated over $E$. Here $E'/E$ is algebraic, so a separating family over $E$ is empty, and $E'$ would have to be separable over $E$. It is purely inseparable of degree $p$. So the theorem does not apply (Exercise 4).

Chapter 7 reduces the wild case to the step by a $p$-th root (UP$_m$) of Definition 7.1.2. That step is a step of the same kind in a complete field. It was open for $m \ge 3$ (Problem 6.11.13), and Theorem 7.14.1, part 2, now proves it, as a result of this project that no outside expert has read. Theorem 7.14.1, part 1, also gives M on each wild field of the Setting, so the steps that this remark leaves are now done. With Theorem 5.1.1 for the tame fields, T7$^{\mathrm{M}}$($n, k$) holds for each $n \ge 2$, and Problem 2.8.19 holds in the form M, with the standing of Theorems 7.14.1 and 5.1.1. Lean proves the form M with no named hypothesis (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`).

### Worked examples

**Example 11.8.11 (case R with a value in $p\Gamma$).** This is Example 3.50.19 seen through Proposition 11.8.3. Let $m = 1$, $E = k(x, t)$ with the valuation of Example 3.50.16, so $\nu(x) = 1$, $\Gamma_E = \mathbb{Z}$ and $R = k[x, t]_{(x, t)}$ is a good ring of $E$ with the parameters $(x; t)$. Let $a = 1 + x$. Then $\nu(a) = 0 \in p\Gamma_E$, so Lemma 3.50.10 does not apply to $a$ itself. With $h = 1$ we get $\nu(a - h^p) = \nu(x) = 1 \notin p\mathbb{Z}$. By Lemma 11.3.3, part 3, the step is in case R. The proof of Proposition 11.8.3 takes $g = x$ and $\theta' = \theta - 1 = y$ with $y^p = x$. Example 3.50.19 computes the good ring $S = k[y, t]_{(y, t)}$ of $E' = k(y, t)$, with $\nu(y) = 1/p$. It contains $\theta = 1 + y$. The value group of $E'$ is $\frac{1}{p}\mathbb{Z}$, and $e(E'/E) = p$, as Theorem 11.3.6, part 1, says.

**Example 11.8.12 (case D over a rational base).** We take Example 11.3.10 with $m = 3$. There $K = k(t, u, x_2, x_3)$, $\Gamma_K = \mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$, and $K' = K(u^{1/p})$ is a step of case D. Put $u_1 = t$, $u_2 = x_2$, $u_3 = x_3$ and $x = u$. The four elements are algebraically independent, the values $1, \sqrt{2}, \sqrt{3}$ are linearly independent over $\mathbb{Q}$, and $\Gamma_{K'} = \Gamma_K = \bigoplus_i\mathbb{Z}\nu(u_i)$, because the step is immediate. The field $E = k(u_1, u_2, u_3)(x)$ is $K$, and $K' = E(\theta)$ with $\theta^p = u \in E \setminus E^p$. So Proposition 11.8.6 applies, and $K'$ has a good ring. Example 11.7.9 gives one by hand: $k[t, v, x_2, x_3]$ localized at $(t, v - c, x_2, x_3)$, with $v = \theta$ and $c = c_0^{1/p}$. In the notation of the proof, $y = v - c$ works: $K' = k(t, x_2, x_3, y)$, so $K' \subseteq k(u_1, u_2, u_3, y)^h$ holds with equality before the henselization.

### Exercises

1. In the proof of Proposition 11.8.3, show that $E(\theta') = E(\theta)$ and that $\theta'^p = a - h^p$. Show that if $\nu(a) \notin p\Gamma_E$, one can take $h = 0$. Hint: the Frobenius map is a ring homomorphism in characteristic $p$.
2. Let $(F, \nu)$ be in the Setting and let $F_1/F$ be a finite purely inseparable extension. Show that $F_1/F$ is a tower of steps $E \subseteq E(a^{1/p})$ with $a \in E \setminus E^p$, and conclude from Theorem 11.8.7 that T7$^{\mathrm{M}}$($m + 1, k$) gives: M($F$) implies M($F_1$). Hint: the proof of Proposition 11.1.6, part 3.
3. For $m = 3$, give a group $\Gamma \subseteq \mathbb{R}$ of rational rank $3$ that is not finitely generated with $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 3$, and one with $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 2$. Hint: $\mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$ for a prime $\ell \ne p$, and $\mathbb{Z}[1/p] + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$.
4. Let $E \subseteq F$ be valued fields with $F/E$ purely inseparable of degree $p$. Show that $F$ is not separably generated over $E$ in the sense of Theorem 3.45.12, part 2. Hint: a family $y_1, \dots, y_s$ that is algebraically independent over $E$ is empty, because $F/E$ is algebraic, and then $F/E$ would be separable.
5. In Example 11.8.12, check that the good ring of Example 11.7.9 has the parameters $(t, x_2, x_3; v - c)$ in the order of Definition 3.50.1, and compute $w(a)$ of Definition 3.50.1 for $a = (1, 1, 1)$. Hint: $w(a) = 1 + \sqrt{2} + \sqrt{3}$.

### What this section does not prove

- It does not solve Problem 2.8.19. The step of case D with a good ring below was open here for the wild fields of the Setting with $m \ge 3$. It is now solved in the form M by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 2.8.19 and Remark 11.8.10).
- It does not prove that local uniformization of a pair of the Setting gives M or a good ring. So it does not derive T7 from T7$^{\mathrm{M}}$, or the converse.
- It does not give a good ring of $K_0$ outside the cell 3 and the cases $m \le 2$. Problem 11.9.6 states this.
- It does not prove Theorem 5.1.1 or Theorem 7.1.3. Part 1 of Corollary 11.8.9 is now Theorem 11.12.2, which is proved from Theorem 5.1.1, a claim by its Status. Part 2 depends on Theorem 7.1.3, a result of this project that no outside expert has read.
- It does not treat the Artin-Schreier defect step of Problem 3.50.20. The steps of this chapter are purely inseparable.

### Status

- Lemma 11.8.1 is proved in this handbook.
- Proposition 11.8.3 is a result of this project with cited input. It is Proposition 2.8.17, part 3.
- Proposition 11.8.4 is proved in this handbook. Its last sentence uses Proposition 3.50.7.
- Proposition 11.8.5 is a result of this project with the cited input of Proposition 11.8.3.
- Proposition 11.8.6 is a consequence of Volume 5, Theorem 4.8.6, and Proposition 3.50.7. It is Proposition 2.8.18.
- Theorem 11.8.7 is a result of this project with the cited input of Proposition 11.8.3.
- Theorem 11.8.8 rests on Theorem 4.1.3 (part 1) and on Theorem 3.48.7 (part 2), results of this project that no outside expert has read.
- Corollary 11.8.9, part 1, is now Theorem 11.12.2. It is proved from Theorem 5.1.1, which is a claim by its Status. Part 2 is a claim. It rests on Theorem 7.1.3.
- Remark 11.8.10 reports what is open. It is not a theorem.
- In Lean (tamnd/singularity-lean#787): Definition 11.8.2 is the Prop `Singularity.PropertyMPthRootStep`, and Lean proves it with no named hypothesis (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`). Theorem 11.8.8, part 1, for the property M is proved with no open Prop. Proposition 11.8.6 for the property M is proved with no open Prop, in a form with other hypotheses. Proposition 11.8.3 and the equivalence of statements 1 and 2 of Theorem 11.8.7 for the property M are proved from the Prop `Singularity.PropertyMRamifiedRadicalStep`, and this Prop is proved with no open Prop (`Singularity.T7RadicalStepM.propertyMRamifiedRadicalStep`, tamnd/singularity-lean#1128). Part 4 of Lemma 11.8.1 is in Lean, except the claim on $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$ (#827). Good rings are defined in Lean (`Singularity.IsGoodRing`, #830), but the claims on good rings in this section are not proved there. Lemma 3.50.6 for $A = k$ and Proposition 3.50.5 are proved in Lean (#861). The form M of Target T7 is equivalent in Lean to the Prop `Singularity.PropertyMObstructedStep` (tamnd/singularity-lean#1133), and Lean proves this Prop (`Singularity.T7OpenProblems.propertyMObstructedStep_holds`). Propositions 11.8.4 and 11.8.5, Corollary 11.8.9 and part 2 of Theorem 11.8.8 are not in Lean.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: through Theorem 3.45.12, which collects steps of this paper, in Remark 11.8.10.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Theorem 1.1, through Theorem 3.48.7, in Theorem 11.8.8, part 2.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: Corollary 0.4, through Theorem 3.48.7, in Theorem 11.8.8, part 2.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727, arXiv 1003.5678. Used: Theorem 1.1, through Theorem 3.47.2 and Proposition 3.50.7.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press, 1993. Used: Section 2.6, through Lemma 3.50.2, in Lemma 3.50.10.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the facts on henselizations through Section 3.45 and Lemma 11.3.7.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: the facts on regular local rings through Definition 3.50.1.
