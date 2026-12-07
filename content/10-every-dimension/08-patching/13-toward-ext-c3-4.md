---
title: 'Toward $\mathrm{Ext}^{\mathrm{c3}}_4$: reduction to one prime and the example B′'
nodes: []
sources: [CJS20, CLS, CP19, Cut15, EGA2, EGA4, Ful93, Hir64, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Toward $\mathrm{Ext}^{\mathrm{c3}}_4$: reduction to one prime and the example B′

Section 8.12 reduced the local form of $\mathrm{RelRes}_{4, \mathrm{closed}}$ at a closed point to the extension problem $\mathrm{Ext}^{\mathrm{c3}}_4$ (Definition 8.12.3), given weak principalization in dimension 4, and left it open (Problem 8.12.17). The solved cases in Proposition 8.12.16 are of three kinds: composites of blowups along regular centers, toric models over $\mathbb{A}^4_K$, and the cases where a repair is already known. This section takes the next steps. It has five results and one list of open problems.

First, it is enough to treat a contraction over one prime of height 3 (Proposition 8.13.2). The proof splits the blowup ideal of the contraction into factors with disjoint cosupports. A gluing lemma (Lemma 8.13.3) says that the model of the punctured spectrum is then fixed by its restriction away from the prime and by its germ at the prime.

Second, the toric case extends to every regular local ring and every regular system of parameters, in every characteristic, with no condition on the residue field (Proposition 8.13.7). This extends Proposition 8.12.16, part 2.

Third, a germ at the prime that is a composite of blowups along regular centers is the germ of some regular model of $X$ (Proposition 8.13.9). With the gluing lemma, the problem then becomes a gluing problem across the closed point (Corollary 8.13.10). This is a reformulation, and not a proof.

Fourth, the test case suggested in Problem 8.12.17, the change of coordinates $b \mapsto b + t a^2$, gives nothing new for $\mathrm{Ext}$ (Lemma 8.13.11).

Fifth, we construct a model B′ of the punctured spectrum of $\mathbb{A}^4_K$ at the origin, for every field $K$ (Construction 8.13.12). Its germs at two curves are the ring $S_0$ of Theorem 8.4.5, so no composite of blowups along regular centers reaches it (Lemma 8.13.15). It is not the pullback of a toric model along any regular system of parameters (Lemma 8.13.16). We prove $\mathrm{Ext}$ for it, with an explicit regular model obtained by four blowups over the closed point, and we prove $\mathrm{Ext}$ for the same construction over every regular local ring of dimension 4 and every regular system of parameters (Theorem 8.13.20). This is the first case in the handbook of $\mathrm{Ext}^{\mathrm{c3}}_4$ with $s \ge 1$ that lies outside parts 1, 2 and 4 of Proposition 8.12.16 and outside Proposition 8.13.7.

We then list three candidate obstructions and say what is known about each (Remark 8.13.24), compare $\mathrm{Ext}^{\mathrm{c3}}_4$ with weak principalization (Proposition 8.13.26), and state the open problems precisely (Problem 8.13.27).

The results of this section are results of this project, from a research note and its referee report. They are not in a journal. We did not run Lean for this section. Every claim that a computer checked also has a proof by hand in the text, valid in every characteristic. The computer checks are two independent pure Python scripts with exact arithmetic, on server1: the script `~/n54/n54.py` of the research note (25 checks) and the referee's script `~/ref54/mine/ref54.py` (21 checks). All checks pass (Example 8.13.21).

### Setting

We keep the notation of Section 8.12 with $n = 4$. So $K$ is a field of characteristic $p \ge 0$, $U$ is a regular quasi-projective 4-fold over $K$, $x \in U$ is a closed point, $R = \mathcal{O}_{U, x}$ with maximal ideal $\mathfrak{m}$, $X = \operatorname{Spec} R$, and $U^\circ = X \setminus \{\mathfrak{m}\}$. The points of $U^\circ$ that are closed in $U^\circ$ are the primes of height 3 of $R$, that is, the generic points of the curves in $X$ through $x$. For a scheme $W$ over $X$ we write $W^\circ = W \times_X U^\circ$, and for a prime $P$ of $R$ we write $W_P = W \times_X \operatorname{Spec} R_P$. A *model* of an integral scheme $S$ is an integral scheme with a projective birational morphism to $S$, and two models are isomorphic if there is an isomorphism over $S$. We say that *$\mathrm{Ext}$ holds for $Y^\circ$* if, for this one regular integral model $Y^\circ$ of $U^\circ$, there is a regular integral model $W$ of $X$ with $W^\circ \cong Y^\circ$ over $U^\circ$. We call $W$ an *extension* of $Y^\circ$. For data $(W_1, \psi^\circ)$ as in Definition 8.12.3 we write $\rho \colon Y^\circ \to U^\circ$ for the structure morphism and $P_1, \dots, P_s$ for the primes of height 3 over which $\psi^\circ$ is not an isomorphism.

### Reduction to one prime

**Lemma 8.13.1 (the non-isomorphism locus).** For data $(W_1, \psi^\circ)$ as in Definition 8.12.3, $\psi^\circ$ is an isomorphism over $Y^\circ \setminus \bigcup_j \rho^{-1}(P_j)$.

Lean: not in Lean.

Status: proved here.

*Proof.* By hypothesis $F_{\psi^\circ} \subseteq \rho^{-1}(\{P_1, \dots, P_s\})$. The fibres $\rho^{-1}(P_j)$ are closed, because the $P_j$ are closed points of $U^\circ$. $\square$

So the exact content of $\mathrm{Ext}^{\mathrm{c3}}_4$ is this. We know a regular model $W_1$ of $X$. We change $W_1^\circ$ only over the generic points of finitely many curves $C_j = V(P_j)$ through $x$. We must fill in the closed fibre over $x$ for the changed model and keep it regular. For $s_0 \ge 0$ let $\mathrm{Ext}^{\mathrm{c3}, s \le s_0}_4(R)$ be the statement $\mathrm{Ext}^{\mathrm{c3}}_4(R)$ restricted to data with $s \le s_0$.

**Proposition 8.13.2 (reduction to one prime).** $\mathrm{Ext}^{\mathrm{c3}, s \le 1}_4(R)$ implies $\mathrm{Ext}^{\mathrm{c3}}_4(R)$.

Lean: not in Lean.

Status: proved here, given Theorem 8.6.1.

*Proof.* We use induction on $s$. Let $(W_1, \psi^\circ)$ be data for $Y^\circ$ with $s \ge 2$. The scheme $Y^\circ$ is quasi-projective over $R$, so by Theorem 8.6.1 over $Y^\circ$ we have $W_1^\circ \cong \mathrm{Bl}_{\mathcal{M}} Y^\circ$ for a coherent ideal $\mathcal{M}$. The scheme $Y^\circ$ is regular, so it is locally factorial, and we can write $\mathcal{M} = \mathcal{O}(-D) \mathcal{M}'$ with $D$ an effective divisor and $V(\mathcal{M}')$ of codimension at least 2. Then $\mathrm{Bl}_{\mathcal{M}} Y^\circ = \mathrm{Bl}_{\mathcal{M}'} Y^\circ$.

Step 1: $F_{\psi^\circ} = V(\mathcal{M}')$. At a point outside $V(\mathcal{M}')$ the ideal $\mathcal{M}'$ is the unit ideal, so $\psi^\circ$ is an isomorphism there. Let $y \in V(\mathcal{M}')$. If $\psi^\circ$ were an isomorphism over a neighborhood of $y$, then $\mathcal{M}' \mathcal{O}_{Y^\circ}$ would be invertible at $y$, so principal and proper. A proper principal ideal of the regular local ring $\mathcal{O}_{Y^\circ, y}$ cuts out a set of codimension 1 through $y$. This contradicts $\operatorname{codim} V(\mathcal{M}') \ge 2$.

Step 2: splitting. Put $V_j = V(\mathcal{M}') \cap \rho^{-1}(P_j)$. By Step 1 and Lemma 8.13.1, $V(\mathcal{M}') = V_1 \sqcup \dots \sqcup V_s$, a disjoint union of closed sets. Let $\mathcal{M}'_j$ be the ideal that equals $\mathcal{M}'$ on $Y^\circ \setminus \bigcup_{i \ne j} V_i$ and equals $\mathcal{O}$ on $Y^\circ \setminus V_j$. The two definitions agree on the overlap $Y^\circ \setminus V(\mathcal{M}')$, where $\mathcal{M}' = \mathcal{O}$. Then $\mathcal{M}' = \mathcal{M}'_1 \cdots \mathcal{M}'_s$.

Step 3: the intermediate model. Put $Z^\circ = \mathrm{Bl}_{\mathcal{M}'_2 \cdots \mathcal{M}'_s} Y^\circ$. Over $Y^\circ \setminus (V_2 \cup \dots \cup V_s)$ it is $Y^\circ$, and over $Y^\circ \setminus V_1$ it is $\mathrm{Bl}_{\mathcal{M}'} Y^\circ = W_1^\circ$. These two open sets cover $Y^\circ$, so $Z^\circ$ is regular and integral. It is projective and birational over $Y^\circ$, and so over $U^\circ$. The ideal $\mathcal{M}'_2 \cdots \mathcal{M}'_s \mathcal{O}_{W_1^\circ}$ is locally either $\mathcal{M}' \mathcal{O}_{W_1^\circ}$ or the unit ideal, so it is invertible, and the universal property of blowing up gives a morphism $\chi \colon W_1^\circ \to Z^\circ$ over $Y^\circ$. Over $Y^\circ \setminus V_1$ the morphism $\chi$ is the identity of $\mathrm{Bl}_{\mathcal{M}'} Y^\circ$, so $F_\chi$ lies over $P_1$ only. Also $F_{Z^\circ \to Y^\circ} = V_2 \sqcup \dots \sqcup V_s$ lies over $P_2, \dots, P_s$.

Step 4: induction. The data $(W_1, \chi)$ for $Z^\circ$ have $s = 1$. So by hypothesis there is a regular model $W_Z$ of $X$ with $W_Z^\circ \cong Z^\circ$. Then $W_Z$ and $Z^\circ \to Y^\circ$ are data for $Y^\circ$ with $s - 1$ primes, and induction finishes the proof. $\square$

**Lemma 8.13.3 (gluing of germs).** Let $Y_1^\circ$ and $Y_2^\circ$ be regular integral models of $U^\circ$, and let $P$ be a prime of height 3. If $Y_1^\circ$ and $Y_2^\circ$ are isomorphic as models over $U^\circ \setminus \{P\}$, and $(Y_1^\circ)_P \cong (Y_2^\circ)_P$ as models over $\operatorname{Spec} R_P$, then $Y_1^\circ \cong Y_2^\circ$ as models over $U^\circ$.

Lean: not in Lean.

Status: proved here, given [EGA4, 8.8.2].

*Proof.* The scheme $\operatorname{Spec} R_P$ is the limit of the open neighborhoods $N$ of $P$ in $U^\circ$. By [EGA4, 8.8.2] the isomorphism of germs comes from an isomorphism $\alpha_N \colon Y_1^\circ|_N \to Y_2^\circ|_N$ over some $N$. Both $\alpha_N$ and the given isomorphism $\beta$ over $U^\circ \setminus \{P\}$ induce the identity on the common function field, because they are isomorphisms of models. Two morphisms from a reduced scheme to a separated scheme that agree on a dense open set are equal, so $\alpha_N = \beta$ on $N \setminus \{P\}$, and $\alpha_N$ and $\beta$ glue. $\square$

So in the case $s = 1$ the model $Y^\circ$ is fixed by $W_1^\circ$ away from $P$ and by the germ $Y^\circ_P$. Lemma 8.13.3 says nothing about existence. An arbitrary germ at $P$ glued to $W_1^\circ$ need not be projective over $U^\circ$, and we do not claim that it is.

### The case split

By Proposition 8.13.2 we may assume $s = 1$, with one prime $P$ of height 3. Let $C = V(P) \subseteq X$, a curve through $x$. The germ $\rho_P \colon Y^\circ_P \to \operatorname{Spec} R_P$ is a regular model of a regular local ring of dimension 3. Its residue field $\kappa(P)$ has transcendence degree 1 over $K$. When $p > 0$ the field $\kappa(P)$ is imperfect, for every $K$, because a finitely generated field of positive transcendence degree over a field of characteristic $p$ is not perfect.

**Definition 8.13.4 (invariants of the case $s = 1$).**

1. The multiplicity $e = e(R / P)$ of $C$ at $x$, and the number $b$ of minimal primes of the completion of $R / P$, the number of branches. The curve $C$ is regular at $x$ if and only if $e = 1$.
2. The type of the germ $\rho_P$. It is of type (T0) if $\rho_P$ is a composite of blowups along regular centers. It is of type (T1) if $\rho_P$ is the pullback of a toric model along some regular system of parameters of $R_P$. It is of type (T1g) if $Y^\circ$ itself is the pullback of a toric model along a regular system of parameters of $R$. It is of type (T2) otherwise.

Lean: not in Lean.

The following table gives the status of the cases. It uses the results of this section.

| case | status | where |
|---|---|---|
| $s = 0$ | proved | Proposition 8.12.16, part 1 |
| (T1g) with regular boundary cones | proved | Proposition 8.13.7 |
| (T0), any $e$ and $b$ | reduced to a gluing problem (a reformulation only) | Proposition 8.13.9, Corollary 8.13.10 |
| (T1), $e = 1$, the family $\Phi_u = (u_1, u_2, u_1 + u_3 u_4)$ with the fan $\Sigma_3$, for every $R$ and every regular system of parameters $u$ | proved | Theorem 8.13.20 |
| (T1) in general | open | Problem 8.13.27 |
| (T2) | open | Problem 8.13.27 |
| any case, characteristic 0 | proved, given Remark 8.7.7 [U] and [Hir64] | Proposition 8.12.16, part 3 |

**Remark 8.13.5 (tie points and defect).** This remark is a heuristic. It states no result. The notions "tie point" and "defect" of targets G5 and G6 are attributes of one valuation of rank one and of an extension of degree $p$ at a point. At the prime $P$ the data are of dimension 3: $R_P$ is a regular excellent local ring of dimension 3, and strong principalization and resolution are known there in every characteristic, by Theorem 8.4.1 and [CP19]. In particular $Y^\circ_P$ is dominated by a composite of blowups of $\operatorname{Spec} R_P$ along regular centers, and the imperfect residue field $\kappa(P)$ is covered, because [CP19] works over excellent bases of dimension 3. So no valuation centered at $P$ is an obstruction. At $x$ we show nothing. $\mathrm{Ext}^{\mathrm{c3}}_4$ is equivalent to $\mathrm{RelRes}^{\mathrm{loc}}_4$ under weak principalization (Corollary 8.12.11), local uniformization in dimension 4 and characteristic $p$ is open, and valuations centered at $x$, with tie points or defect, are not excluded as the source of the obstruction (O3) of Remark 8.13.24. As in Remark 8.12.18, no reduction of $\mathrm{Ext}^{\mathrm{c3}}_4$ to G5 or G6 is known, and we do not claim independence. All the examples of this section and of Section 8.12 (Theorem 8.12.14, Proposition 8.13.7, Theorem 8.13.20) work in every characteristic. This is evidence only. It does not show that $\mathrm{Ext}^{\mathrm{c3}}_4$ has no phenomena of characteristic $p$.

Lean: not in Lean.

**Lemma 8.13.6 (a slice parameter).** Let $(W_1, \psi^\circ)$ be data for $Y^\circ$. There is $t \in \mathfrak{m} \setminus (\mathfrak{m}^2 \cup P_1 \cup \dots \cup P_s)$. For such $t$, $X_\eta = \operatorname{Spec} R[1/t]$ is a regular excellent scheme of dimension 3 in which every $P_j$ is a closed point, and $Y^\circ$ agrees with $W_1^\circ$ over $V(t) \setminus \{x\}$.

Lean: not in Lean.

Status: proved here.

*Proof.* Prime avoidance, with the one ideal $\mathfrak{m}^2$ that is not prime, applies because $\mathfrak{m} \not\subseteq \mathfrak{m}^2$ and $\mathfrak{m} \not\subseteq P_j$. A prime of $R[1/t]$ that contains $P_j$ is $P_j$ or $\mathfrak{m}$, and $t \in \mathfrak{m}$, so $P_j$ is maximal in $R[1/t]$. The last claim is Lemma 8.13.1, because $V(t)$ contains no $P_j$. $\square$

So $Y^\circ$ is obtained by gluing a model of the scheme $X_\eta$ of dimension 3 to $W_1^\circ$ along $X_\eta \cap U^\circ$. The results of [CP19] in dimension 3 (Theorem 8.4.1) apply on $X_\eta$ and on $\operatorname{Spec} R_P$, in every characteristic. Other results in dimension 3 do not apply in this generality. Abhyankar's resolution of 3-folds is for 3-folds over algebraically closed fields of characteristic greater than 5, and $X_\eta$ is not of this kind. Cutkosky's local factorization in dimension 3 is a theorem of characteristic 0. Local monomialization fails in positive characteristic in general [Cut15]. Strong factorization over $\kappa(P_j)$ is open (Remark 8.4.6). None of these results sees $x$: the point $x$ is not in $X_\eta$, and the curve germ $\operatorname{Spec} R / P$ consists of $P$ and $x$ only. So they give again a regular $W_1$ that dominates $Y^\circ$ (Theorem 8.12.10), and they say nothing about the closed fibre.

A regular divisor $H = V(h)$ through $x$ with $H \cap C = \{x\}$ carries no information about the contraction: $H \cap U^\circ$ misses $\rho^{-1}(P)$, so $Y^\circ$ and $W_1^\circ$ agree over it by Lemma 8.13.1. If $H \supseteq C$, then the strict transform of $H \cap U^\circ$ in $Y^\circ$ need not be regular, and even when it is, a regular model of $H$ that extends it does not determine a model of $X$ near $x$. We know no way to lift a model of $H$ to $X$ and keep $Y^\circ$.

### The monomial case

The first proved case is the pullback of a toric model along any regular system of parameters. It extends Proposition 8.12.16, part 2, from $\mathbb{A}^4_K$ at the origin to every $R$.

**Proposition 8.13.7 (the monomial case).** Let $u_1, \dots, u_4$ be a regular system of parameters of $R$, let $k_0$ be the prime field of $K$, and let $\varphi \colon X \to \mathbb{A}^4_{k_0}$ be the morphism with $T_i \mapsto u_i$. Let $\Sigma$ be a fan in $\mathbb{R}^4$ with support the orthant $\mathbb{R}^4_{\ge 0}$ such that $X(\Sigma) \to \mathbb{A}^4_{k_0}$ is projective. Assume

(H) every cone of $\Sigma$ that lies in a proper face of the orthant is regular.

Put $Y^\circ = X(\Sigma) \times_{\mathbb{A}^4, \varphi} U^\circ$. Then $Y^\circ$ is a regular integral model of $U^\circ$, and $\mathrm{Ext}$ holds for $Y^\circ$. There is no condition on $p$ or on the residue field $\kappa(x)$.

Lean: not in Lean.

Status: proved here, given [Mat, Theorems 23.1 and 23.7(ii)], [CLS, Theorem 11.1.9] and [EGA4, 7.8.6].

*Proof.* Step 1 ($\varphi$ is flat). The local homomorphism $k_0[T_1, \dots, T_4]_{(T)} \to R$ has a regular source of dimension 4, a regular target of dimension 4, and closed fibre $R / (u) = \kappa(x)$ of dimension 0. By miracle flatness [Mat, Theorem 23.1] it is flat. Every local ring of $X$ is a localization of $R$, so $\varphi$ is flat.

Step 2 (the model). By [CLS, Theorem 11.1.9] there is a regular fan $\Sigma'$ that refines $\Sigma$, obtained by star subdivisions, and that keeps every regular cone of $\Sigma$. Then $X(\Sigma') \to X(\Sigma)$ is projective, so $X(\Sigma') \to \mathbb{A}^4_{k_0}$ is projective. Put $W = X(\Sigma') \times_{\mathbb{A}^4, \varphi} X$. It is projective over $X$. Since $\varphi^{-1}(0) = V(u_1, \dots, u_4) = \{x\}$, every point of $U^\circ$ maps into the open set $U_\tau = \{T_i \ne 0 \text{ for } e_i \notin \tau\}$ of $\mathbb{A}^4$ for some proper face $\tau$ of the orthant. The preimage of $U_\tau$ in $X(\Sigma)$ or $X(\Sigma')$ is the toric variety of the cones contained in $\tau$. A cone of $\Sigma'$ in $\tau$ lies in a cone of $\Sigma$ in $\tau$, which is regular by (H) and so is a cone of $\Sigma'$. Hence the cone of $\Sigma'$ is a face of it, and the cones of $\Sigma'$ in $\tau$ are the cones of $\Sigma$ in $\tau$. So $X(\Sigma')$ and $X(\Sigma)$ agree over $\mathbb{A}^4 \setminus \{0\}$, and $W^\circ = Y^\circ$.

Step 3 ($W$ is regular at the points over $x$). Let $w \in W$ lie over $x$, with image $\zeta \in X(\Sigma')$ over $0 \in \mathbb{A}^4$. The morphism $W \to X(\Sigma')$ is a base change of the flat $\varphi$, so $\mathcal{O}_{X(\Sigma'), \zeta} \to \mathcal{O}_{W, w}$ is flat and local. Its source is regular, because $\Sigma'$ is regular. Its closed fibre is a localization of $R \otimes_{k_0[T]} \kappa(\zeta) = (R / (u)) \otimes_{k_0} \kappa(\zeta) = \kappa(x) \otimes_{k_0} \kappa(\zeta)$. The field $\kappa(\zeta)$ is finitely generated over the perfect field $k_0$, so it is a finite separable extension of a purely transcendental extension $k_0(y_1, \dots, y_d)$. The ring $\kappa(x) \otimes_{k_0} k_0(y_1, \dots, y_d)$ is a localization of the polynomial ring $\kappa(x)[y_1, \dots, y_d]$, so it is regular, and $\kappa(x) \otimes_{k_0} \kappa(\zeta)$ is finite étale over it, so it is regular. By [Mat, Theorem 23.7(ii)] the ring $\mathcal{O}_{W, w}$ is regular.

Step 4 ($W$ is regular). The scheme $W$ is of finite type over the excellent ring $R$, so its regular locus is open [EGA4, 7.8.6]. Every closed point of $W$ lies over $x$, because $W \to X$ is proper and $X$ is local. A nonempty closed subset of the Noetherian scheme $W$ contains a closed point, so the singular locus is empty.

Step 5 ($W$ is integral and birational over $X$). The morphism $W \to X(\Sigma')$ is flat, so by going down every generic point of $W$ maps to the generic point of $X(\Sigma')$, which lies over the torus $\mathbb{G}_m^4$. Over the torus $X(\Sigma') \to \mathbb{A}^4$ is an isomorphism, so the part of $W$ over the torus is the nonempty open set $X[1 / (u_1 u_2 u_3 u_4)]$, which is integral. Hence $W$ is irreducible, and it is reduced because it is regular. It is birational over $X$ for the same reason.

So $W$ is a regular integral model of $X$ with $W^\circ = Y^\circ$. This also shows that $Y^\circ$ is regular and integral. $\square$

**Remark 8.13.8 (the converse).** Proposition 8.13.7 contains Proposition 8.12.16, part 2 (take $R = K[T]_{(T)}$ and $u = T$), and it covers the model of Theorem 8.12.14. Condition (H) is equivalent to the regularity of $Y^\circ$, with no condition on $\kappa(x)$. Proof of the converse: let $\sigma$ be a cone of $\Sigma$ in a proper face $\tau$ of the orthant that is not regular. Then $X(\Sigma)$ is singular along $O(\sigma)$. The morphism $\varphi$ is flat, so some point of $U^\circ$ maps to the generic point of $O(\tau)$, and some point of $Y^\circ$ maps to the generic point of $O(\sigma)$. By descent of regularity [Mat, Theorem 23.7(i)], $Y^\circ$ is singular there. The proof of Proposition 8.13.7 does not need this converse, and it allows inseparable residue fields.

Lean: not in Lean.

Status: proved here, given [Mat, Theorem 23.7(i)].

### Germs reachable by blowups along regular centers

**Proposition 8.13.9 (reachable germs).** Let $P$ be a prime of height 3 of $R$, and let $Y_P \to \operatorname{Spec} R_P$ be a composite of blowups along regular closed centers. Then there is a regular integral model $W$ of $X$ with $W_P \cong Y_P$ as models of $\operatorname{Spec} R_P$.

Lean: not in Lean.

Status: proved here, given [EGA4, 8.8.2 and 8.10.5] and [CJS20, Theorems 0.1 and 0.2] through Lemma 8.12.8.

*Proof.* Step 1 (spreading out). By [EGA4, 8.8.2, 8.10.5] the composite comes from a composite of blowups $N_r \to \dots \to N_0 = N$ of an open neighborhood $N$ of $P$ in $U^\circ$ along closed centers $Z_i \subseteq N_i$. The non-regular locus of $Z_i$ is closed, by excellence, and it contains no point over a generization of $P$. So its image in $N$ is a closed set that does not contain $P$, and after we shrink $N$ all $Z_i$ are regular.

Step 2 (extension to $U^\circ$). We build a composite $V_r \to \dots \to V_0 = U^\circ$ of blowups along regular centers with $V_i \times_{U^\circ} N \cong N_i$. Given $V_i$, let $\bar Z_i$ be the closure of $Z_i$ in $V_i$, with the reduced structure. It has dimension at most 2, and it is regular over $N$. By embedded resolution [CJS20, Theorems 0.1 and 0.2, with the paragraph after Theorem 0.2], used exactly as in the proof of Lemma 8.12.8, there is a composite of blowups of $V_i$ along regular centers over the non-regular locus of $\bar Z_i$, and so over $U^\circ \setminus N$, after which the strict transform of $\bar Z_i$ is regular. Then we blow up that strict transform. The result is $V_{i + 1}$, and over $N$ it is $\mathrm{Bl}_{Z_i} N_i = N_{i + 1}$.

Step 3. By Lemma 8.12.8 there is a regular integral model $W$ of $X$ with $W^\circ \cong V_r$. Localization at $P$ gives $W_P \cong Y_P$. $\square$

**Corollary 8.13.10 (the gluing problem).** Let $Y^\circ$ have data $(W_1, \psi^\circ)$ with $s = 1$ and a germ $Y^\circ_P$ of type (T0), and let $W_2$ be the model of Proposition 8.13.9 for $Y_P = Y^\circ_P$. Then $\mathrm{Ext}$ holds for $Y^\circ$ if and only if there is a regular integral model $W$ of $X$ that agrees with $W_1$ over $U^\circ \setminus \{P\}$ and with $W_2$ over $\operatorname{Spec} R_P$.

Lean: not in Lean.

Status: proved here, given Proposition 8.13.9.

*Proof.* Apply Lemma 8.13.3 to $W^\circ$ and $Y^\circ$. $\square$

This is a reformulation. Both local pieces exist as regular models of $X$, and the content is to glue them across $x$. It isolates the obstruction (O3) of Remark 8.13.24.

### The test case $b \mapsto b + t a^2$

Problem 8.12.17 suggests, as a first test case that is not toric, to change $Y$ of Theorem 8.12.14 near $\Gamma$ by the change of coordinates $b \mapsto b + t a^2$ over $F = K(t)$. The next lemma shows that this change gives nothing new for $\mathrm{Ext}$.

**Lemma 8.13.11 (the twist).** Let $F$ be a field and $\lambda \in F$. Let $S_0 = F[a, b, c]_{(a, b, c)}$, and let $R_0 \subseteq S_0$ be the local ring generated by $x = b c^2$, $y = a b c$, $z = a^3 b$, as in Theorem 8.4.5. Put $b' = b + \lambda a^2$, and let $R'_0$ be the local ring generated by $x' = b' c^2$, $y' = a b' c$, $z' = a^3 b'$. Then $S_0 = F[a, b', c]_{(a, b', c)}$, and the $F$-automorphism $\theta$ of $S_0$ with $a \mapsto a$, $b \mapsto b'$, $c \mapsto c$ maps $R_0$ onto $R'_0$. So the pair $(R'_0, S_0)$ is isomorphic to $(R_0, S_0)$, and every statement of Theorem 8.4.5 and of Construction 8.12.13 holds for it.

Lean: not in Lean.

Status: proved here. The inverse of the exponent matrix was also checked by computer with exact arithmetic (server1 `~/n54/n54.py`, check P2.1).

*Proof.* We have $b = b' - \lambda a^2$, so $F[a, b, c] = F[a, b', c]$ and $(a, b, c) = (a, b', c)$. The elements $a, b', c$ are algebraically independent and generate the same maximal ideal, so $\theta$ is well defined. It maps $x, y, z$ to $x', y', z'$. The exponent matrix of $(x, y, z)$ in $(a, b, c)$ has rows $(0, 1, 2)$, $(1, 1, 1)$, $(3, 1, 0)$. It is invertible over $\mathbb{Z}$, with inverse rows $(1, -2, 1)$, $(-3, 6, -2)$, $(2, -3, 1)$. So $a$, $b'$ and $c$ are the Laurent monomials $x' y'^{-2} z'$, $x'^{-3} y'^6 z'^{-2}$ and $x'^2 y'^{-3} z'$, with the same formulas as for $a, b, c$ in $x, y, z$. $\square$

So a change of coordinates of $S_0$ alone gives nothing new. For $\mathrm{Ext}$ the reason is this. The twisted germ is the same subring $F[a, b', c] = F[a, b, c]$ of the fraction field of $R_P$, with the same Laurent monomials in $x, y, z$. So by Lemma 8.13.3 the twisted $Y^\circ$, if it agrees with the old one away from $P$, is the old one. Problem 8.12.17 allows a second reading of "before the blowups": twist the center of the star subdivision at $r$ in Construction 8.12.13. That twist changes $Y$ only over the closed point and does not change $Y^\circ$. So it is not new for $\mathrm{Ext}$ either. It can still be a test case that is not toric for a repair, that is, for $\mathrm{RelRes}^{\mathrm{loc}}_4$. What can change $Y^\circ$ is the way the parameters of $R_P$ sit inside $R$. The example B′ below changes exactly this.

### Example B′: the construction

In this example and in its lemmas, $U = \mathbb{A}^4_K$ with coordinates $t, x, y, z$, and the closed point is the origin $0$. So $x$ is a coordinate here, and $R = K[t, x, y, z]_{(t, x, y, z)}$.

**Construction 8.13.12 (the example B′).** Let $K$ be any field. Put
$$g = x + t z, \qquad \Phi = (x, y, g) \colon \mathbb{A}^4_K \to \mathbb{A}^3_K,$$
with coordinates $(T_1, T_2, T_3)$ on $\mathbb{A}^3$, so that $T_1 = x$, $T_2 = y$ and $T_3 = g$. Let $M = X(\Sigma_3)$ over $K$, for the fan $\Sigma_3$ of Construction 8.12.13, Step 1, and let $\pi \colon M \to \mathbb{A}^3$ be the toric morphism. It is projective, by Construction 8.12.13, Step 2. The fan coordinates $(x, y, z)$ of that construction are our $(T_1, T_2, T_3)$. Put
$$Y^\circ = M \times_{\mathbb{A}^3, \Phi} U^\circ, \qquad \widetilde W = M \times_{\mathbb{A}^3, \Phi} X.$$
Let $A_X = V(T_2, T_3)$ and $A_Z = V(T_1, T_2)$ in $\mathbb{A}^3$. Let $E_{111}$ and $E_{112}$ be the toric divisors of $M$ for the rays $(1, 1, 1)$ and $(1, 1, 2)$, the two rays of $\Sigma_3$ in the open orthant. Let $\Pi = V(T_3 - T_1) \subseteq \mathbb{A}^3$, and let $H' \subseteq M$ be the strict transform of the plane $\Pi$. For a maximal cone $\sigma = \langle v_1, v_2, v_3 \rangle$ of $\Sigma_3$, the chart $U_\sigma$ is $\mathbb{A}^3$ with coordinates $w_1, w_2, w_3$, and $T_i = \prod_j w_j^{(v_j)_i}$. We number the charts as in the table of Lemma 8.13.17. Chart 8 is the chart of $\sigma_0 = \langle (0,1,3), (1,1,1), (2,1,0) \rangle$.

Lean: not in Lean.

The idea is this. Over the $t$-axis the function $t$ is a unit, so $x, y, g$ are parameters of the local ring of $\mathbb{A}^4$ at the generic point of the $t$-axis, and the toric model $M$ pulled back along $\Phi$ puts the ring $S_0$ of Theorem 8.4.5 there, as in Theorem 8.12.14. But $g = x + t z$ and $x$ have the same linear part at the origin, so $(x, y, g)$ is not part of a regular system of parameters of $R$, and Proposition 8.13.7 does not apply.

**Lemma 8.13.13 (where $\pi$ is not an isomorphism).** The morphism $\pi$ is an isomorphism over $\mathbb{A}^3 \setminus (A_X \cup A_Z)$, and its fibre over every point of $A_X \cup A_Z$ has positive dimension.

Lean: not in Lean.

Status: proved here, given the toric facts of [Ful93] and the fan data of Construction 8.12.13. The faces of the orthant that are cones of $\Sigma_3$ were also checked by computer with exact arithmetic (server1 `~/n54/n54.py`, checks P1.1 to P1.6; referee script `~/ref54/mine/ref54.py`, checks R1.1 to R1.5).

*Proof.* The faces of the orthant that are cones of $\Sigma_3$ are the three rays and the face $\langle e_1, e_3 \rangle$: the face $\langle e_1, e_3 \rangle$ is a face of the cone $\langle (0,0,1), (1,0,0), (2,1,0) \rangle$, while the faces $\langle e_2, e_3 \rangle$ and $\langle e_1, e_2 \rangle$ contain the rays $(0,1,1), (0,1,2), (0,1,3)$ and $(1,1,0), (2,1,0)$ of $\Sigma_3$ in their relative interiors, and the orthant itself is not a cone. The morphism $\pi$ is an isomorphism over the union of the orbits $O(\tau)$ of $\mathbb{A}^3$ for the faces $\tau \in \Sigma_3$ and for $\tau = 0$. The orbits left out are those of $\langle e_1, e_2 \rangle$, $\langle e_2, e_3 \rangle$ and $\langle e_1, e_2, e_3 \rangle$, whose union is $\{T_2 = 0, T_1 T_3 = 0\} = A_X \cup A_Z$. Over a point of the orbit $O(\tau)$ of a face $\tau \notin \Sigma_3$, the fibre of the proper birational toric morphism $\pi$ is the union of its intersections with the orbits $O(\sigma)$ for the cones $\sigma$ with relative interior in the relative interior of $\tau$, and each intersection has dimension $\dim \tau - \dim \sigma$ [Ful93, Section 3.1]. Since $\tau$ is subdivided, at least one such $\sigma$ has $\dim \sigma < \dim \tau$, so the fibre has positive dimension. $\square$

**Lemma 8.13.14 (B′ is a regular model).** $Y^\circ$ is a regular integral model of $U^\circ$, and
$$F_{Y^\circ \to U^\circ} = (V(x, y) \cup V(y, x + t z)) \cap U^\circ.$$

Lean: not in Lean.

Status: proved here, in every characteristic. The Jacobian minors and the identity $g - x = t z$ were also checked by computer (server1 `~/n54/n54.py`, checks P3.1 and P3.2).

*Proof.* The Jacobian matrix of $(x, y, g)$ with respect to $(t, x, y, z)$ has rows $(0, 1, 0, 0)$, $(0, 0, 1, 0)$ and $(z, 1, 0, t)$. Its $3 \times 3$ minors are $\pm t$, $0$, $0$ and $\pm z$, with coefficients $\pm 1$. So $\Phi$ is smooth at a point $q$ if and only if $t \notin q$ or $z \notin q$, in every characteristic. Let $q \in U^\circ$ with $\Phi(q) \in A_X \cup A_Z$. Then $y \in q$, and $g \in q$ or $x \in q$. If also $t, z \in q$, then $x = g - t z$ and $g = x + t z$ both lie in $q$, so $q \supseteq (t, x, y, z) = \mathfrak{m}$, which is impossible in $U^\circ$. So $\Phi$ is smooth at every point of $U^\circ$ over $A_X \cup A_Z$. Over $\mathbb{A}^3 \setminus (A_X \cup A_Z)$ the morphism $Y^\circ \to U^\circ$ is an isomorphism by Lemma 8.13.13. Near the other points $Y^\circ \to M$ is smooth, as a base change of the smooth locus of $\Phi$, and $M$ is regular, so $Y^\circ$ is regular. Every generic point of $Y^\circ$ either lies over the open set where $Y^\circ \cong U^\circ$, or is a point where $Y^\circ \to M$ is flat. In the second case it maps to the generic point of $M$ by going down, which lies over the torus, and so over the same open set. Hence $Y^\circ$ is irreducible, and it is reduced because it is regular. It is projective and birational over $U^\circ$ as a base change of $\pi$. Fibre dimension is preserved by base change, so the description of $F$ follows from Lemma 8.13.13, with $\Phi^{-1}(A_X) = V(y, x + t z)$ and $\Phi^{-1}(A_Z) = V(x, y)$. $\square$

### Example B′ is new

**Lemma 8.13.15 (B′ is not reachable).** Let $P = (x, y, z)$ and $Q = (x, y, t)$, the primes of height 3 of the $t$-axis and of the $z$-axis. Then $R_P = K(t)[x, y, g]_{(x, y, g)}$ and $R_Q = K(z)[x, y, g]_{(x, y, g)}$. The scheme $Y^\circ$ has a point over $P$ whose local ring is the ring $S_0$ of Theorem 8.4.5 over $F = K(t)$, with $(x, y, z)$ of Theorem 8.4.5 replaced by $(x, y, g)$, and a point over $Q$ whose local ring is $S_0$ over $F = K(z)$. Hence $Y^\circ \to U^\circ$ is not a composite of blowups along regular centers. For any data $(W_1, \psi^\circ)$ for $Y^\circ$ in which $W_1^\circ \to U^\circ$ is a composite of blowups along regular centers, both $P$ and $Q$ are among the $P_j$.

Lean: not in Lean.

Status: proved here, given Theorem 8.4.5 and [Stacks, Tag 0805]. The chart formulas were also checked by the referee's script (server1 `~/ref54/mine/ref54.py`, check R7.1).

*Proof.* In $R_P$ the element $t$ is a unit, so $z = (g - x) / t$, and $K[t, x, y, z]$ localized at $P$ equals $K[t, x, y, g]$ localized at $(x, y, g)$. Every nonzero polynomial in $t$ alone is inverted, so this is $K(t)[x, y, g]_{(x, y, g)}$. The same argument with $z$ a unit gives $R_Q$. Hence $Y^\circ_P = M_{K(t)} \times_{\mathbb{A}^3_{K(t)}} \operatorname{Spec} R_P$. In chart 8 we have $T_1 = w_2 w_3^2$, $T_2 = w_1 w_2 w_3$ and $T_3 = w_1^3 w_2$. So the point of $Y^\circ_P$ over the fixed point of chart 8 has local ring $K(t)[w_1, w_2, w_3]_{(w_1, w_2, w_3)}$ with $x = w_2 w_3^2$, $y = w_1 w_2 w_3$ and $g = w_1^3 w_2$. With $a = w_1$, $b = w_2$, $c = w_3$ this is $S_0$ over $F = K(t)$. The same holds at $Q$ with $F = K(z)$.

Suppose that $Y^\circ \to U^\circ$ is a composite of blowups along regular centers. By flat base change [Stacks, Tag 0805], $Y^\circ_P \to \operatorname{Spec} R_P$ is a composite of blowups along regular centers. Follow the point with local ring $S_0$ through the steps, as in the proof of Theorem 8.12.14, part 3. A step whose center does not pass through the image of the point, or has height 1 there, is an isomorphism near the point. Every other step is a monoidal transform. So $S_0$ is an iterated monoidal transform of $R_P$, and this contradicts Theorem 8.4.5 (see also Theorem 8.4.7, part 1). For the last claim, if $P$ is not among the $P_j$, then $\psi^\circ$ is an isomorphism near the fibre over $P$, so $S_0$ is a local ring of $W_1^\circ$, and the same argument applied to $W_1^\circ \to U^\circ$ gives a contradiction. The same holds for $Q$. $\square$

**Lemma 8.13.16 (B′ is not monomial).** There are no regular system of parameters $u$ of $R$ and no fan $\Sigma$ with support the orthant and $X(\Sigma) \to \mathbb{A}^4$ proper such that $Y^\circ \cong X(\Sigma) \times_{\mathbb{A}^4, u} U^\circ$ over $U^\circ$. So neither Proposition 8.13.7 nor Proposition 8.12.16, part 2, applies to $Y^\circ$, for any choice of parameters.

Lean: not in Lean.

Status: proved here.

*Proof.* Suppose that such $u$ and $\Sigma$ exist. As in the proof of Lemma 8.13.13, the non-isomorphism locus of $X(\Sigma) \to \mathbb{A}^4$ is the union of the orbits $O(\tau)$ for the faces $\tau$ of the orthant with $\tau \notin \Sigma$. A face of the orthant that contains a face not in $\Sigma$ is not in $\Sigma$, so this union is closed, and it is a union of coordinate subspaces $V(T_I)$. Fibre dimension is preserved by base change, so $F_{Y^\circ \to U^\circ}$ is a union of sets $V(u_I) \cap U^\circ$. Each $R / (u_I)$ is a regular local ring, so each $V(u_I)$ is irreducible, and the intersection of two of them is $V(u_{I \cup J})$, which is again irreducible. Hence the irreducible components of $F_{Y^\circ \to U^\circ}$ are sets $V(u_I) \cap U^\circ$, and any two of them meet in an irreducible set or not at all. An isomorphism over $U^\circ$ preserves $F$. By Lemma 8.13.14 the components are $V(x, y) \cap U^\circ$ and $V(y, x + t z) \cap U^\circ$. Both are irreducible, because $R / (x, y)$ and $R / (y, x + t z)$ are regular local rings, and neither contains the other. Their intersection is $V(x, y, t z) \cap U^\circ = (V(x, y, z) \cup V(x, y, t)) \cap U^\circ$, which has two components. This is a contradiction. $\square$

So the germs of B′ at $P$ and $Q$ are of type (T1), because they are monomial in the parameters $x, y, g$ of $R_P$ and $R_Q$. They are not of type (T0), by Lemma 8.13.15, and $Y^\circ$ is not of type (T1g), by Lemma 8.13.16. The parameter $g = x + t z$ of $R_P$ has the same linear part as $x$ at the origin, so the parameters of $R_P$ do not extend to parameters of $R$. This is the obstruction (O2) of Remark 8.13.24.

### Example B′: the natural local input and its repair

**Lemma 8.13.17 (the divisor of $T_3 - T_1$).**

1. $E_{111} \cap E_{112} = \emptyset$.
2. $\operatorname{div}(T_3 - T_1) = H' + E_{111} + E_{112}$ on $M$.
3. In every chart $U_\sigma$ we have $T_3 - T_1 = u h'$, where $u$ is the coordinate of $E_{111}$ or $E_{112}$ if $\sigma$ has one of these rays, $u = 1$ otherwise, and $h'$ is the binomial of the table below. In each chart $H' = V(h')$.
4. $\mathrm{Sing}\, H'$ is the origin of chart 3 together with the line $w_1 = w_3 = 0$ in charts 8 and 9. It lies over $0 \in \mathbb{A}^3$. This holds over every field $K$.

| chart | cone | $u$ | $h'$ |
|---|---|---|---|
| 1 | $(0,0,1), (0,1,3), (1,1,2)$ | $w_3$ | $w_1 w_2^3 w_3 - 1$ |
| 2 | $(0,0,1), (1,0,0), (2,1,0)$ | $1$ | $w_1 - w_2 w_3^2$ |
| 3 | $(0,0,1), (1,1,2), (2,1,0)$ | $w_2$ | $w_1 w_2 - w_3^2$ |
| 4 | $(0,1,0), (0,1,1), (1,1,1)$ | $w_3$ | $w_2 - 1$ |
| 5 | $(0,1,0), (1,1,0), (1,1,1)$ | $w_3$ | $1 - w_2$ |
| 6 | $(0,1,1), (0,1,2), (1,1,1)$ | $w_3$ | $w_1 w_2^2 - 1$ |
| 7 | $(0,1,2), (0,1,3), (1,1,1)$ | $w_3$ | $w_1^2 w_2^3 - 1$ |
| 8 | $(0,1,3), (1,1,1), (2,1,0)$ | $w_2$ | $w_1^3 - w_3^2$ |
| 9 | $(0,1,3), (1,1,2), (2,1,0)$ | $w_2$ | $w_1^3 w_2 - w_3^2$ |
| 10 | $(1,1,0), (1,1,1), (2,1,0)$ | $w_2$ | $1 - w_1 w_3^2$ |

Lean: not in Lean.

Status: proved here by hand, in every characteristic. The table and the singular sets were also checked by computer with exact arithmetic (server1 `~/n54/n54.py`, checks P5.1 to P5.5, for $p = 0, 2, 3, 5, 7$; referee script `~/ref54/mine/ref54.py`, checks R2.1 and R2.2 for the table, and checks R4.1 and R4.2 for the singular set $\{s = z = 0\} \times \mathrm{Sing}\, H'$ of Theorem 8.13.20, Step 3, by a search over the points over $\mathbb{F}_q$ for $q = 2, 4, 8, 3, 9, 5, 7$).

*Proof.* 1. In the list of Construction 8.12.13 the ray $(1, 1, 1)$ lies in charts 4, 5, 6, 7, 8 and 10, and the ray $(1, 1, 2)$ lies in charts 1, 3 and 9. No cone contains both, so the orbit closures $E_{111}$ and $E_{112}$ do not meet.

2. The function $T_3 - T_1$ is the difference of two distinct characters. Its order along the toric divisor of a ray $v$ is $\min(v_1, v_3)$, because after division by the smaller monomial the difference of two distinct monomials does not vanish on the divisor. This order is 1 for $(1, 1, 1)$ and $(1, 1, 2)$, and 0 for the other eight rays. The remaining part of the divisor is the strict transform of $\Pi$.

3. In the chart of $\sigma = \langle v_1, v_2, v_3 \rangle$ we have $T_3 - T_1 = w^a - w^b$ with $a_j = (v_j)_3$ and $b_j = (v_j)_1$. Division by $w^{\min(a, b)}$, taken coordinatewise, gives the table. For example, in chart 3, $T_1 = w_2 w_3^2$ and $T_3 = w_1 w_2^2$, so $T_3 - T_1 = w_2 (w_1 w_2 - w_3^2)$. By part 2, $h'$ has order 0 along every toric divisor, so $V(h')$ is the strict transform $H'$ in the chart.

4. A point of a hypersurface $V(f)$ in a regular scheme is singular exactly when $f$ lies in the square of the maximal ideal of the point. A nonzero gradient gives $f \notin \mathfrak{m}^2$, over every field. We first show that $\mathrm{Sing}\, H'$ lies in the listed sets. In charts 1, 6 and 10 the partial derivative of $h'$ with respect to $w_1$ is a monomial that is a unit on $h' = 0$. Chart 2 is linear in $w_1$, and charts 4 and 5 are linear in $w_2$. In chart 7 the partial derivatives are $2 w_1 w_2^3$ and $3 w_1^2 w_2^2$, and $w_1 w_2$ is a unit on $h' = 0$, so one of them is a unit for every $p$. In chart 3 the gradient $(w_2, w_1, -2 w_3)$ and $h' = 0$ force $w_1 = w_2 = 0$ and then $w_3^2 = 0$. In chart 8 the partial derivatives $3 w_1^2$ and $-2 w_3$ and $h' = 0$ force $w_1 = w_3 = 0$ for every $p$: for $p = 2$ use $h'$ and $\partial_{w_1} h'$, and for $p = 3$ use $h'$ and $\partial_{w_3} h'$. In chart 9 the partial derivative $\partial_{w_2} h' = w_1^3$ forces $w_1 = 0$, and then $h' = 0$ forces $w_3 = 0$.

For the converse we do not use the gradient, because over an imperfect field a zero gradient alone does not show that a point is singular. On the origin of chart 3 and on the line $w_1 = w_3 = 0$ of charts 8 and 9, the equation $h'$ lies in the square of the ideal of the set: $w_1 w_2 - w_3^2 \in (w_1, w_2, w_3)^2$, and $w_1^3 - w_3^2$ and $w_1^3 w_2 - w_3^2$ lie in $(w_1, w_3)^2$. So every point of these sets is singular. On each of these sets all $T_i$ vanish, so it lies over $0$. $\square$

**Lemma 8.13.18 (the natural local input).** $\widetilde W$ is a local input over $R$ (Definition 8.12.1) with $\widetilde W^\circ = Y^\circ$. Over the chart $U_\sigma$ of a maximal cone of $\Sigma_3$, $\widetilde W$ is the localization over $R$ of the hypersurface
$$t z = T_3(w) - T_1(w) \quad \text{in } \mathbb{A}^2_{t, z} \times \mathbb{A}^3_w.$$
Let $D = V(T_3 - T_1) \subseteq M$. Then $\mathrm{Sing}\, \widetilde W = \{t = z = 0\} \times \mathrm{Sing}\, D$, and $\mathrm{Sing}\, D = (H' \cap (E_{111} \cup E_{112})) \cup \mathrm{Sing}\, H'$. This set has dimension at most 1 and lies over the origin, in every characteristic.

Lean: not in Lean.

Status: proved here by hand, in every characteristic. The singular strata were also computed by computer with exact arithmetic (server1 `~/n54/n54.py`, checks P4.0 to P4.7, for $p = 0, 2, 3, 5, 7$; referee script `~/ref54/mine/ref54.py`, checks R3.1 and R3.2, over $\mathbb{F}_q$ for $q = 2, 4, 8, 3, 9, 5, 7$).

*Proof.* We have $M \times_{\mathbb{A}^3} \mathbb{A}^4 = \{(m, t, x, y, z) : T_1(m) = x, \ T_2(m) = y, \ T_3(m) = x + t z\}$, and elimination of $x$ and $y$ gives $t z = T_3 - T_1$. The polynomial $t z - (T_3 - T_1)$ is irreducible, because it has degree 1 in $t$ and $z$ does not divide $T_3 - T_1 \ne 0$. So each chart is integral, and the charts meet in the dense part over the torus, so $\widetilde W$ is integral.

At a point with $t \ne 0$ or $z \ne 0$ the gradient of $t z - (T_3 - T_1)$, which contains the entries $z$ and $t$, is not zero, so the point is regular. At a point with $t = z = 0$ the local ring of the ambient scheme is a localization of $\mathcal{O}_{M, m}[t, z]$, and $t z$ lies in the square of its maximal ideal. So the equation lies in the square of the maximal ideal if and only if $T_3 - T_1$ lies in $\mathfrak{m}_{M, m}^2$, that is, if and only if $m \in \mathrm{Sing}\, D$. This proves the formula for $\mathrm{Sing}\, \widetilde W$, over every field. In a chart, $T_3 - T_1 = u h'$ by Lemma 8.13.17. If $u$ and $h'$ both vanish at $m$, the product lies in $\mathfrak{m}^2$. If $u$ is a unit at $m$, the product lies in $\mathfrak{m}^2$ if and only if $m \in \mathrm{Sing}\, H'$. If $h'$ is a unit at $m$, it does not, because $u$ is a coordinate. This gives the formula for $\mathrm{Sing}\, D$. The divisors $E_{111}$ and $E_{112}$ lie over $0 \in \mathbb{A}^3$, because their rays are in the open orthant, and $H'$ is an irreducible surface that is not contained in them, so $H' \cap (E_{111} \cup E_{112})$ is a curve over $0$. By Lemma 8.13.17, part 4, $\mathrm{Sing}\, H'$ has dimension at most 1 and lies over $0$. With $t = z = 0$, the set $\mathrm{Sing}\, \widetilde W$ lies over the origin of $\mathbb{A}^4$ and has dimension at most 1. So $\widetilde W$, a hypersurface and so Cohen-Macaulay, is regular in codimension 1, and it is normal by Serre's criterion. By definition $\widetilde W^\circ = Y^\circ$, which is regular by Lemma 8.13.14, and $\widetilde W \to X$ is projective and birational as a base change of $\pi$. $\square$

By Proposition 8.12.16, part 3, $\mathrm{Ext}$ holds for $Y^\circ$ as soon as $\widetilde W$ has a repair. We now construct one.

**Remark 8.13.19 (the surface $H'$).** $H'$ is the closure in $M$ of the subtorus $\{T_1 = T_3\}$. Its normalization is the toric surface of the fan cut out of $\Sigma_3$ by the plane $v_1 = v_3$. In the lattice basis $(1, 0, 1), (0, 1, 0)$ of this plane, its rays are $(1, 0)$, $(2, 1)$, $(4, 3)$, $(6, 5)$, $(1, 1)$ and $(0, 1)$, with consecutive determinants $1, 2, 2, 1, 1$. The cut has two cones of determinant 2, $\langle (2, 1), (4, 3) \rangle$ and $\langle (4, 3), (6, 5) \rangle$. The first lies in the cone of chart 3, the second in the cone of chart 9. So the normalization of $H'$ has two singular points of type $A_1$, over the fixed points of charts 3 and 9. The first is the singular point of $H'$ in chart 3. The second matches the point $q_9$ of Theorem 8.13.20. Along the curve $C_0 = V(\langle (0,1,3), (2,1,0) \rangle) \cong \mathbb{P}^1$ the plane crosses the wall at $(6, 5, 6) = 2 (0, 1, 3) + 3 (2, 1, 0)$, and $H'$ is not normal there: in chart 8 it is the cusp $w_1^3 = w_3^2$ times a line. This remark explains the shape of the repair. The proof of Theorem 8.13.20 does not use it. The cut was checked by both scripts (server1 `~/n54/n54.py`, check P5.11; `~/ref54/mine/ref54.py`, check R8.1).

Lean: not in Lean.

**Theorem 8.13.20 (Ext for the example B′).**

1. Let $K$ be any field. Then $\widetilde W$ has a repair, and so $\mathrm{Ext}$ holds for $Y^\circ$. Explicitly, a regular model $W$ of $X$ with $W^\circ = Y^\circ$ is obtained from $\widetilde W$ by four blowups, all with centers over the origin:
    1. $V_1 = \mathrm{Bl}_{\mathcal{J}} \widetilde W$ with $\mathcal{J} = (t) + \mathcal{I}_{E_{111} + E_{112}} \mathcal{O}_{\widetilde W}$;
    2. $V_2 = \mathrm{Bl}_C V_1$, where $C \cong \mathbb{P}^1_K$ is the part of dimension 1 of $\mathrm{Sing}\, V_1$;
    3. $W = \mathrm{Bl}_{\{q_3, q_9\}} V_2$, the blowup of two closed points, which counts as two blowups.
2. Let $R$ be as in the Setting, let $u_1, \dots, u_4$ be any regular system of parameters of $R$, let $k_0$ be the prime field of $K$, and let $\varphi \colon X \to \mathbb{A}^4_{k_0}$ be the morphism with $T_i \mapsto u_i$. Put $\Phi_{k_0} = (T_1, T_2, T_1 + T_3 T_4) \colon \mathbb{A}^4_{k_0} \to \mathbb{A}^3_{k_0}$, let $M_{k_0} = X(\Sigma_3)$ over $k_0$, and put $Y^\circ = M_{k_0} \times_{\mathbb{A}^3, \Phi_{k_0} \circ \varphi} U^\circ$. This is the model of $U^\circ$ defined by $\Phi_u = (u_1, u_2, u_1 + u_3 u_4)$ and the fan $\Sigma_3$. Then $Y^\circ$ is a regular integral model of $U^\circ$, and $\mathrm{Ext}$ holds for $Y^\circ$.

Part 1 is the case $u = (x, y, t, z)$ of part 2, with an explicit repair of the natural local input.

Lean: not in Lean.

Status: proved here, in every characteristic. Part 1 is proved by hand in all charts. The chart identities were also checked by computer with exact arithmetic: server1 `~/n54/n54.py`, checks P5.6 to P5.10, and the referee's independent script `~/ref54/mine/ref54.py`, checks R4.1 to R6.2, in all charts of the blowups, including the $z$- and $w_2$-charts, over $\mathbb{F}_q$ for $q = 2, 4, 8, 3, 9, 5, 7$. Part 2 is proved here from part 1, given [Mat, Theorems 23.1 and 23.7(ii)] and [EGA4, 7.8.6], by the argument of Proposition 8.13.7.

*Proof of part 1.* All schemes are of finite type over $R$ and all statements are local, so we compute in the charts of the varieties over $\mathbb{A}^4_K$ and then localize. Localization preserves regularity and the form of the equations. Let $e$ be a local generator of $\mathcal{I}_{E_{111} + E_{112}}$. By Lemma 8.13.17, parts 1 and 3, we may take $e = u$ in each chart. Throughout, we use two facts that hold over every field. A point of a hypersurface in a regular scheme where some partial derivative of the equation is a unit is regular. A point where the equation lies in the square of the maximal ideal is singular.

Step 1 ($\mathcal{J}$ is invertible over $U^\circ$). Let $w \in \widetilde W$ with image $q \in U^\circ$. If $t$ or $u$ is a unit at $w$, then $\mathcal{J}$ is the unit ideal near $w$. Otherwise $t(w) = 0$ and $w \in E_{111} \cup E_{112}$, which maps to $0 \in \mathbb{A}^3$, so $x, y, g, t \in q$. As $q \ne \mathfrak{m}$, we have $z \notin q$. So $z$ is a unit at $w$, and $t = u h' / z \in (u)$. Hence $\mathcal{J} = (u)$ near $w$, which is invertible. So $V_1 \to \widetilde W$ is an isomorphism over $Y^\circ$.

Step 2 (the charts of $V_1$). Over chart 2, where $u = 1$, we have $\mathcal{J} = \mathcal{O}$, so $V_1 = \widetilde W$ there, given by $t z = w_1 - w_2 w_3^2$, which is linear in $w_1$ and so regular. Over a chart with $u = w_j$, $V_1$ is covered by $\operatorname{Spec} A[u / t]$ and $\operatorname{Spec} A[t / u]$, where $A$ is the coordinate ring of the chart of $\widetilde W$. In $A[u / t]$ put $s' = u / t$. Then $u = t s'$ and $z = s' h'$, so $K[t, s', w_{i \ne j}] \to A[u / t]$ is surjective. It is injective, because both rings are domains of dimension 4. So this chart is regular. In $A[t / u]$ put $s = t / u = h' / z$. Then $t = u s$ and $s z = h'$. The ring $B = K[s, z, w_1, w_2, w_3] / (s z - h')$ is a domain of dimension 4, because $s z - h'$ is irreducible, and it maps onto $A[t / u]$. So $A[t / u] \cong B$.

Step 3 ($\mathrm{Sing}\, V_1$). By Step 2, $\mathrm{Sing}\, V_1$ lies in the charts $\operatorname{Spec} B$. The gradient of $s z - h'$ contains the entries $z$ and $s$, so a singular point has $s = z = 0$, and then $h'$ lies in the square of the maximal ideal of the point in the $w$-coordinates, as in the proof of Lemma 8.13.18. So $\mathrm{Sing}\, V_1 = \{s = z = 0\} \times \mathrm{Sing}\, H'$. On these sets the equation $s z - h'$ lies in the square of their ideal, so they are singular, also over an imperfect field. This fixes the centers. On $\mathrm{Sing}\, V_1$ we have $t = u s = 0$, $z = 0$, and $T_1 = T_2 = T_3 = 0$ by Lemma 8.13.17, part 4, so it lies over the origin. By Lemma 8.13.17, part 4, it consists of:

- the point $q_3 = \{s = z = w_1 = w_2 = w_3 = 0\}$ of chart 3, where $V_1$ is $s z = w_1 w_2 - w_3^2$;
- the curve $C = \{s = z = w_1 = w_3 = 0\}$ in charts 8 and 9, where $V_1$ is $s z = w_1^3 - w_3^2$ and $s z = w_1^3 w_2 - w_3^2$.

The curve $C$ maps isomorphically onto the orbit closure $C_0 \cong \mathbb{P}^1_K$ of the cone $\langle (0,1,3), (2,1,0) \rangle$, which is covered by charts 8 and 9. It is closed in $V_1$: on the overlap of the two charts of Step 2 the function $s$ is a unit, so $C$ does not meet $\operatorname{Spec} A[u / t]$. The point $q_3$ is not on $C$, because the cone of chart 3 does not contain the cone $\langle (0,1,3), (2,1,0) \rangle$.

Step 4 ($V_2 = \mathrm{Bl}_C V_1$). The ideal of $C$ in the chart of dimension 5 is $(s, z, w_1, w_3)$. It contains the equation, and $V_2$ is the strict transform of $V_1$ in the blowup of the regular ambient scheme along this regular center. The equation has order 2 along $C$.

In chart 8, $V_1 = \mathbb{A}^1_{w_2} \times \{s z + w_3^2 - w_1^3 = 0\}$. The charts of the blowup are as follows.

- The $w_1$-chart: $s' z' + w_3'^2 - w_1 = 0$. It is linear in $w_1$, so it is regular.
- The $s$-chart: $z' - s w_1'^3 + w_3'^2 = 0$. It is linear in $z'$, so it is regular. The $z$-chart is the same with $s$ and $z$ exchanged.
- The $w_3$-chart: $s' z' - w_3 w_1'^3 + 1 = 0$. Its gradient with respect to $(s', z', w_1', w_3)$ is $(z', s', -3 w_3 w_1'^2, -w_1'^3)$. If $z'$, $s'$ and $w_1'^3$ vanish at a point, the equation reads $1 = 0$ there. So some entry of the gradient is a unit at every point, and the chart is regular.

This holds for every $p$. It is the classical fact that one blowup of the point resolves the 3-fold singularity $s z + w_3^2 = w_1^3$, here times a line.

In chart 9, $V_1$ is $s z - w_1^3 w_2 + w_3^2 = 0$, and $C$ is $s = z = w_1 = w_3 = 0$ with $w_2$ free. The charts of the blowup are as follows.

- The $s$-chart: $z' - s w_1'^3 w_2 + w_3'^2 = 0$, linear in $z'$. The $z$-chart is symmetric. Both are regular.
- The $w_3$-chart: $s' z' - w_3 w_1'^3 w_2 + 1 = 0$. If $z'$ and $s'$ vanish at a point, then $w_3 w_1'^3 w_2 = 1$ there, and $\partial_{w_2} = -w_3 w_1'^3$ is a unit. So the chart is regular.
- The $w_1$-chart: $s' z' - w_1 w_2 + w_3'^2 = 0$. The gradient is $(z', s', -w_2, -w_1, 2 w_3')$. If $s', z', w_1, w_2$ vanish at a point, the equation gives $w_3'^2 = 0$, so the only point where the entries $z', s', w_2, w_1$ all vanish is $q_9 = \{s' = z' = w_1 = w_2 = w_3' = 0\}$. This also covers $p = 2$. At $q_9$ the equation lies in the square of the maximal ideal, so $q_9$ is singular. It lies over the fixed point of chart 9, and so over the origin.

Away from $C$ we have $V_2 = V_1$, which is regular except at $q_3$. So $\mathrm{Sing}\, V_2 = \{q_3, q_9\}$.

Step 5 ($W = \mathrm{Bl}_{\{q_3, q_9\}} V_2$). At $q_3$ and at $q_9$, $V_2$ is, in a regular ambient scheme of dimension 5 with coordinates $(s, z, w_1, w_2, w_3)$ centered at the point, the hypersurface $s z - w_1 w_2 + w_3^2 = 0$. At $q_3$ this is $s z = w_1 w_2 - w_3^2$, and at $q_9$ it is the equation of the $w_1$-chart of Step 4 with the primes dropped. The blowup of the point has the following charts.

- The $s$-chart: $z' - w_1' w_2' + w_3'^2 = 0$, linear in $z'$.
- The $w_1$-chart: $s' z' - w_2' + w_3'^2 = 0$, linear in $w_2'$.
- The $w_3$-chart: $s' z' - w_1' w_2' + 1 = 0$. The entries $z', s', -w_2', -w_1'$ of its gradient all vanish only where $s' = z' = w_1' = w_2' = 0$, and there the equation reads $1 = 0$.
- The $z$-chart and the $w_2$-chart are symmetric to the $s$-chart and the $w_1$-chart.

All charts are regular, for every $p$.

Step 6 (conclusion). $W$ is regular. Each step is the blowup of a closed subscheme of an integral scheme that does not contain the generic point, so $W$ is integral and $W \to \widetilde W$ is projective and birational. Since $X$ is affine, $W \to X$ is projective [EGA2, 5.5.5(ii)]. By Step 1, and because $C$, $q_3$ and $q_9$ lie over the origin, $W \to \widetilde W$ is an isomorphism over $Y^\circ = \widetilde W^\circ$. So $W$ is a repair of $\widetilde W$, and $W^\circ = Y^\circ$. $\square$

*Proof of part 2.* We work over the prime field. Put $\widetilde W_{k_0} = M_{k_0} \times_{\mathbb{A}^3, \Phi_{k_0}} \mathbb{A}^4_{k_0}$. It is the global form of $\widetilde W$ over $k_0$, with coordinates $(T_1, T_2, T_3, T_4)$ in place of $(x, y, t, z)$. The proofs of Lemmas 8.13.14, 8.13.17 and 8.13.18 and of part 1 are computations in charts of varieties over $\mathbb{A}^4_{k_0}$, valid over every field. They show the following. $\widetilde W_{k_0}$ is singular only over $0 \in \mathbb{A}^4_{k_0}$ (Lemma 8.13.18 with $t = z = 0$ and all $T_i = 0$, and Lemma 8.13.14 for the points over $\mathbb{A}^4 \setminus \{0\}$). The four blowups of part 1 are defined over $\mathbb{A}^4_{k_0}$, and they give a regular integral scheme $W_{k_0}$, projective over $\mathbb{A}^4_{k_0}$, such that $W_{k_0} \to \widetilde W_{k_0}$ is an isomorphism over $\mathbb{A}^4 \setminus \{0\}$. For the last claim, Step 1 of part 1 holds with $q$ any point of $\mathbb{A}^4 \setminus \{0\}$.

Put $W = W_{k_0} \times_{\mathbb{A}^4, \varphi} X$. It is projective over $X$. We repeat Steps 1 and 3 to 5 of the proof of Proposition 8.13.7, with $W_{k_0}$ in place of $X(\Sigma')$. The morphism $\varphi$ is flat (Step 1). At a point of $W$ over $x$, the local ring of $W_{k_0}$ is regular and the closed fibre is a localization of $\kappa(x) \otimes_{k_0} \kappa(\zeta)$, which is regular, so [Mat, Theorem 23.7(ii)] gives regularity (Step 3). Every closed point of $W$ lies over $x$ and the regular locus is open, so $W$ is regular (Step 4). $W$ is integral and birational over $X$ by going down, with the dense open set of $\mathbb{A}^4_{k_0}$ over which $W_{k_0} \to \mathbb{A}^4_{k_0}$ is an isomorphism in place of the torus (Step 5). Since $\varphi^{-1}(0) = \{x\}$, we have $\varphi(U^\circ) \subseteq \mathbb{A}^4 \setminus \{0\}$, so $W^\circ = \widetilde W_{k_0} \times_{\mathbb{A}^4, \varphi} U^\circ = Y^\circ$. So $Y^\circ$ is regular and integral, and $W$ is an extension of it. $\square$

This is the first case in the handbook of $\mathrm{Ext}^{\mathrm{c3}}_4$ with $s \ge 1$ outside parts 1, 2 and 4 of Proposition 8.12.16 and outside Proposition 8.13.7. By Lemma 8.13.15 it is not in part 1. By Lemma 8.13.16 it is not in part 2 or in Proposition 8.13.7, and part 4 is about dimension 3. Example B′ falls under Proposition 8.12.16, part 3, only after the fact, because Theorem 8.13.20 builds the repair. This is why part 3 is not in the list. We did not search the literature outside the handbook.

Two limits of Theorem 8.13.20, part 2. The non-reachability of Lemma 8.13.15 is not proved for a general $R$: it needs Theorem 8.4.5 for a regular local ring $R_P$ that need not contain a coefficient field, and we do not have this. Lemma 8.13.16 is also proved only for B′ itself.

**Example 8.13.21 (the computer checks).** Two scripts check the computations of Lemmas 8.13.11 to 8.13.18, Remark 8.13.19 and Theorem 8.13.20, part 1. Both are pure Python 3 with exact arithmetic (integers and `fractions.Fraction`), run as `python3 -I` with Python 3.12.3 on server1. No computer algebra system is used.

- The script of the research note, server1 `~/n54/n54.py`, SHA-256 `f6e5aa4ed86d4e664932bf6950d35249ee04fad035eebeae520257c3cb187d32`. It has 25 checks, and all pass. P1.1 to P1.6 check the fan $\Sigma_3$: 10 regular cones and 10 rays, the cone $\sigma_0$, the support by a volume count and a wall count, and the faces of the orthant that are cones. P2.1 checks the inverse exponent matrix of Lemma 8.13.11. P3.1 and P3.2 check the Jacobian minors and the identity of Lemma 8.13.14. P4.0 to P4.7 compute the singular strata of $T_3 - T_1$ in all 10 charts for $p = 0, 2, 3, 5, 7$, by exact solution of binomial systems on each torus orbit (Lemma 8.13.18). P5.1 to P5.5 check Lemma 8.13.17, with the table. P5.6 to P5.10 check the blowup charts of Steps 4 and 5 of Theorem 8.13.20, by exact substitution and division by the exceptional factor. P5.11 checks the cut of Remark 8.13.19.
- The referee's independent script, server1 `~/ref54/mine/ref54.py`, SHA-256 `99cf783231b847317fe60fce71006c2f4836de8b8d9e192cab05ab24a1247af1`, with output `~/ref54/mine/ref54.out`. It does not import or copy the first script. It starts from the list of the 10 cones of $\Sigma_3$ in Construction 8.12.13 and uses its own polynomial substitution and its own arithmetic in finite fields. It has 21 checks, and all pass. R1.1 to R1.5 check the fan, with the support tested on random lattice points of the open orthant. R2.1 and R2.2 check the table of Lemma 8.13.17. R3.1 and R3.2 search all points of $\mathbb{A}^5(\mathbb{F}_q)$ in every chart of $\widetilde W$ for $q = 2, 4, 8, 3, 9, 5, 7$, and find every singular point over the origin. R4.1 and R4.2 find $\mathrm{Sing}\, V_1$ in all charts over the same fields. R5.1 to R5.3 check the blowup of $C$ in all four charts of charts 8 and 9, and find $q_9$ as the only singular point. R6.1 and R6.2 check the blowup of the quadric at $q_3$ and $q_9$ in all five charts. R7.1 to R7.3 check the formulas of chart 8 (the ring $S_0$) and that $C$ is one $\mathbb{P}^1$. R8.1 checks the two cones of determinant 2 in Remark 8.13.19. R9.1 checks the claim on $(u_1, u_2, u_1^2 + u_3 u_4)$ in Problem 8.13.27.

The checks over particular fields are a cross-check only. The proofs in the text cover every characteristic by hand.

Lean: not in Lean.

**Remark 8.13.22 (what the proof of Theorem 8.13.20 uses).** The proof uses only three facts. First, $\widetilde W$ has the form $t z = F$ over a regular toric 3-fold $M$, with $F = T_3 - T_1$ a binomial. Second, the reduced exceptional part of $\operatorname{div} F$ is a disjoint union of toric divisors, so the first blowup removes it. Third, the remaining surface $H'$ has singularities whose double suspensions $s z = h'$ are resolved by blowing up their singular loci. We expect the same three steps to work for the same $\Phi_u$ and any other regular fan with support the orthant whose boundary is subdivided only over $A_X \cup A_Z$ [U]. A proof would need a uniform resolution of the 4-folds $s z = w^a - w^b$ along their singular curves, with centers over the closed point. We have not done this.

Lean: not in Lean.

### The candidate obstructions

**Lemma 8.13.23 (extensions and repairs of $Y_{\mathfrak{a}}$).** Let $Y^\circ = \mathrm{Bl}_{\mathcal{K}^\circ} U^\circ$ be a regular integral model of $U^\circ$, let $\mathfrak{a} = \Gamma(U^\circ, \mathcal{K}^\circ)$, and let $Y_{\mathfrak{a}}$ be the normalization of $\mathrm{Bl}_{\mathfrak{a}} X$, as in the proof of Theorem 8.12.5.

1. A repair of $Y_{\mathfrak{a}}$ is an extension of $Y^\circ$.
2. If $\mathrm{Fib}_4(R)$ holds, for example if $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ holds over $K$ (Corollary 8.12.6), then every extension $W$ of $Y^\circ$ gives a repair of $Y_{\mathfrak{a}}$.

Lean: not in Lean.

Status: proved here, given Theorem 8.12.5 and its proof.

*Proof.* 1. This is the proof of Theorem 8.12.5, the part $\mathrm{Ext}_n$ of ($\Rightarrow$).

2. Let $\alpha \colon W^\circ \to Y^\circ$ be an isomorphism over $U^\circ$. The ideal $\mathfrak{a} \mathcal{O}_{Y^\circ} = \mathcal{K}^\circ \mathcal{O}_{Y^\circ}$ is invertible, so $\mathfrak{a} \mathcal{O}_W$ is invertible on $W^\circ$. $\mathrm{Fib}_4(R)$ gives a regular $W' \to W$, an isomorphism over $W^\circ$, with $\mathfrak{a} \mathcal{O}_{W'}$ invertible. By the universal property of blowing up, $W' \to X$ factors through $\mathrm{Bl}_{\mathfrak{a}} X$. The scheme $W'$ is normal, so the factorization lifts to the normalization $Y_{\mathfrak{a}}$. The morphism $W' \to Y_{\mathfrak{a}}$ is projective (Lemma 8.6.6) and birational. Over $U^\circ$ it is a $U^\circ$-morphism $W'^\circ \to Y_{\mathfrak{a}}^\circ = \mathrm{Bl}_{\mathcal{K}^\circ} U^\circ$, so it equals $\alpha$ composed with $W'^\circ \cong W^\circ$, by the uniqueness in the universal property, as in the proof of Theorem 8.12.5 ($\Leftarrow$). So it is an isomorphism over $Y_{\mathfrak{a}}^\circ$, and it is a repair. $\square$

Without $\mathrm{Fib}_4(R)$ we know no argument for the converse in part 2. This identification is item 2 of Problem 8.12.17, made precise. It is not new.

**Remark 8.13.24 (three candidate obstructions).** We list three candidate obstructions for the case $s = 1$ (Proposition 8.13.2) and say what is known about each.

(O1) The germ $Y^\circ_P$ is not reachable by blowups of $\operatorname{Spec} R_P$ along regular centers, as for the ring $S_0$ of Theorem 8.4.5. This blocks the route "build $W$ by blowups of $X$ along regular centers" (Proposition 8.12.16, part 1, Lemma 8.12.8, Proposition 8.13.9). It does not block $\mathrm{Ext}$ by itself: Theorem 8.12.14 and Theorem 8.13.20 have such germs, and $\mathrm{Ext}$ holds for them.

(O2) The parameters of $R_P$ in which $Y^\circ_P$ is simple do not extend to parameters of $R$. In B′ the parameters $x$ and $x + t z$ have the same linear part at the origin. For a singular curve $C$ no system of parameters of $R_P$ adapted to $C$ extends. This blocks the route of Proposition 8.13.7 (Lemma 8.13.16). It does not block $\mathrm{Ext}$ by itself: Theorem 8.13.20.

(O3) Gluing across $x$. By Lemma 8.13.3 and Corollary 8.13.10, in the case $s = 1$ the model $Y^\circ$ is fixed by $W_1^\circ$ away from $P$ and by the germ $Y^\circ_P$, and both pieces exist as regular models of $X$ when $Y^\circ_P$ is of type (T0). What is missing is one regular model of $X$ that restricts to both. As stated, (O3) is the problem $\mathrm{Ext}$ for $Y^\circ$ itself, after Lemma 8.13.3 and Corollary 8.13.10. So it is a reformulation. Its link to the local input $Y_{\mathfrak{a}}$ is Lemma 8.13.23: a repair of $Y_{\mathfrak{a}}$ gives an extension, and under $\mathrm{Fib}_4(R)$ an extension gives a repair. This is item 2 of Problem 8.12.17, so it is not new. Every general approach to $\mathrm{Ext}^{\mathrm{c3}}_4$ that we tried returns to (O3). In B′ we overcame (O3) only because $Y_{\mathfrak{a}}$ could be replaced by the explicit local input $\widetilde W$, a family of hypersurfaces $t z = F$ over a toric 3-fold, with a singular locus of dimension 1 and of known type. For a general $Y^\circ$ there is no such presentation, and the singular locus of $Y_{\mathfrak{a}}$ over $x$ can have dimension up to 2.

A repair over the completion $\hat R$ need not descend to $R$: a small resolution of a 3-fold node is not the blowup of an ideal supported in the singular fibre (Problem 8.12.17). In B′ the issue does not arise, because every center is defined over $R$, and even over $\mathbb{A}^4_K$.

Lean: not in Lean.

### Principalization and $\mathrm{Ext}^{\mathrm{c3}}_4$

**Definition 8.13.25 (weak principalization, local form).** $\mathrm{Princ}^{\mathrm{w}}_{\mathrm{loc}}(R)$ is the statement: for every nonzero ideal $I = \mathcal{O}(-D) I'$ of $R$, with $D$ an effective divisor and $V(I')$ of codimension at least 2, there is a regular integral model $W$ of $X$ with $I \mathcal{O}_W$ invertible such that $W \to X$ is an isomorphism over $X \setminus V(I')$.

Lean: not in Lean.

The global statement $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ is Definition 8.2.1, part 1. Corollary 8.12.6 gives $\mathrm{Princ}^{\mathrm{w}}(p, 4) \Rightarrow \mathrm{Fib}_4(R)$, and Corollary 8.12.11 gives, under $\mathrm{Princ}^{\mathrm{w}}(p, 4)$, $\mathrm{RelRes}^{\mathrm{loc}}_4(K) \Leftrightarrow \mathrm{Ext}^{\mathrm{c3}}_4(R)$ for all $R$. The next proposition closes the chain in the other direction.

**Proposition 8.13.26 ($\mathrm{Fib}_4$ gives local principalization).** $\mathrm{Fib}_4(R)$ implies $\mathrm{Princ}^{\mathrm{w}}_{\mathrm{loc}}(R)$. So
$$\mathrm{Princ}^{\mathrm{w}}(p, 4) \Rightarrow \mathrm{Fib}_4(R) \Rightarrow \mathrm{Princ}^{\mathrm{w}}_{\mathrm{loc}}(R).$$

Lean: not in Lean.

Status: proved here, given Theorem 8.4.1 ([CP19, Proposition 4.4]) and Lemma 8.12.8, with $\mathrm{Fib}_4(R)$ as the hypothesis.

*Proof.* Let $I = \mathcal{O}(-D) I'$ be a nonzero ideal of $R$. If $x \notin V(I')$, then $I' = R$, the ideal $I$ is invertible, and $W = X$ works. Otherwise apply strong principalization on the regular excellent scheme $U^\circ$ of dimension 3 (Theorem 8.4.1) to $I|_{U^\circ}$. This gives a composite $V^\circ \to U^\circ$ of blowups along regular centers in the locus where the transform of $I$ is not invertible, with $I \mathcal{O}_{V^\circ}$ invertible. These centers lie over $V(I') \cap U^\circ$, so $V^\circ \to U^\circ$ is an isomorphism over $U^\circ \setminus V(I')$. By Lemma 8.12.8 there is a regular model $W$ of $X$ with $W^\circ \cong V^\circ$. Then $I \mathcal{O}_W$ is invertible on $W^\circ$, and $\mathrm{Fib}_4(R)$ gives a regular $W' \to W$, an isomorphism over $W^\circ$, with $I \mathcal{O}_{W'}$ invertible. Then $W' \to X$ is an isomorphism over $U^\circ \setminus V(I') = X \setminus V(I')$. $\square$

So the known implications are
$$\mathrm{Princ}^{\mathrm{w}}(p, 4) \Rightarrow \mathrm{Fib}_4(R) \Rightarrow \mathrm{Princ}^{\mathrm{w}}_{\mathrm{loc}}(R), \qquad \mathrm{Fib}_4(R) \wedge \mathrm{Ext}_4(R) \Leftrightarrow \mathrm{RelRes}^{\mathrm{loc}}_4(R),$$
and $\mathrm{Ext}_4(R) \Leftrightarrow \mathrm{Ext}^{\mathrm{c3}}_4(R)$ by Theorem 8.12.10.

Does $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ imply $\mathrm{Ext}^{\mathrm{c3}}_4$? We do not know. A principalization of $\mathfrak{a}$ on $X$ gives a regular model of $X$ that dominates $Y^\circ$ over $U^\circ$. Theorem 8.12.10 already gives such a model $W_1$ with no hypothesis. What $\mathrm{Ext}$ needs is a contraction of $W_1^\circ$ to $Y^\circ$ that extends over $x$, and a principalization only adds blowups. In Theorem 8.13.20 the regular model comes from a resolution of a singular contraction $\widetilde W$, a step of the type $\mathrm{RelRes}$, and no principalization on $X$ enters.

Does $\mathrm{Ext}^{\mathrm{c3}}_4$ imply $\mathrm{Princ}^{\mathrm{w}}(p, 4)$? We do not know. $\mathrm{Ext}_4(R)$ is a statement about models of $U^\circ$ only, and it is empty for $Y^\circ = U^\circ$. For an $\mathfrak{m}$-primary ideal $I$, $\mathrm{Princ}^{\mathrm{w}}_{\mathrm{loc}}$ for $I$ is exactly $\mathrm{Fib}_4$ for the pair $(X, I)$, which happens entirely in the closed fibre, where $\mathrm{Ext}$ has no content. So an implication would need $\mathrm{Ext}_4 \Rightarrow \mathrm{Fib}_4$ in some form, and we know no such argument. The passage from $\mathrm{Princ}^{\mathrm{w}}_{\mathrm{loc}}$ at closed points to $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ is a further patching step. We do not claim that the two statements are logically independent.

### Open problems

**Problem 8.13.27 (what stays open).**

1. $\mathrm{Ext}^{\mathrm{c3}}_4(R)$ in general, in every characteristic $p > 0$ (Problem 8.12.17). By Proposition 8.13.2 it is enough to treat one contraction over one prime $P$ of height 3.
2. The gluing problem (O3). Given regular models $W_1$ and $W_2$ of $X$ and a prime $P$ of height 3 such that $W_1^\circ$ away from $P$ and $(W_2)_P$ come from one regular model $Y^\circ$ of $U^\circ$, find one regular model of $X$ that restricts to both. A repair of the local input $Y_{\mathfrak{a}}$ gives such a model. Under $\mathrm{Fib}_4(R)$, for example under $\mathrm{Princ}^{\mathrm{w}}(p, 4)$, the converse holds, so the problem is then equivalent to a repair of $Y_{\mathfrak{a}}$ (Lemma 8.13.23, item 2 of Problem 8.12.17). Without $\mathrm{Fib}_4(R)$ only the first direction is known. The problem is open even for germs of type (T0) (Corollary 8.13.10).
3. Type (T1) in general: $Y^\circ_P$ monomial in some parameters of $R_P$ that do not extend to $R$, in particular when $C = V(P)$ is singular at $x$ ($e \ge 2$) or has several branches. Theorem 8.13.20 settles one family with $e = 1$: $\Phi_u = (u_1, u_2, u_1 + u_3 u_4)$ with the fan $\Sigma_3$, for every $R$ and every regular system of parameters $u$. Other fans for the same $\Phi_u$ stay open (Remark 8.13.22) [U]. For a general $R$ the non-reachability of Lemma 8.13.15 is not proved, because it needs Theorem 8.4.5 for a regular local ring $R_P$ that need not contain a coefficient field.
4. Type (T2): germs $Y^\circ_P$ that are not monomial in any parameters of $R_P$. We have no example in positive characteristic for which $\mathrm{Ext}$ is proved. In characteristic 0 all cases are proved, given Remark 8.7.7 [U] and [Hir64].
5. A uniform resolution, with centers over the closed point, of the 4-folds $s z = w^a - w^b$, and more generally $s z = h$ with $h$ a binomial in local toric coordinates, along their singular loci. This would prove Remark 8.13.22, and it is a natural step that does not depend on the characteristic.
6. Descent of repairs from $\hat R$ to $R$ (Remark 8.13.24).
7. Whether $\mathrm{Princ}^{\mathrm{w}}(p, 4) \Rightarrow \mathrm{Ext}^{\mathrm{c3}}_4$ or $\mathrm{Ext}^{\mathrm{c3}}_4 \Rightarrow \mathrm{Princ}^{\mathrm{w}}(p, 4)$. Neither is known, and we do not claim independence.
8. A route through log or toroidal structures, such as toric singularities in the sense of Kato or the resolution of log regular schemes, would need $Y^\circ$ to be log regular for a log structure that extends over $x$. Example B′ is not of this form in the coordinates of $R$ (Lemma 8.13.16). We have not checked whether some other log structure on $X$ makes $\widetilde W$ log regular [U].
9. A test case of type (T1) over a singular curve. The first candidate $\Phi = (u_1, u_2, u_1^2 + u_3 u_4)$ does not give one: the ideal $(u_1, u_2, u_1^2 + u_3 u_4)$ equals $(u_1, u_2, u_3 u_4)$, so $\Phi^{-1}(0)$ is the two regular lines $V(u_1, u_2, u_3)$ and $V(u_1, u_2, u_4)$, with $e = 1$, as in B′ (referee check R9.1). Take instead $\Phi = (u_1, u_2, u_1 + f(u_3, u_4))$ with $f$ singular at $0$, for example $f = u_3^2 - u_4^3$, and the fan $\Sigma_3$. Then $C = V(u_1, u_2, f)$ is a cusp, with $e = 2$ and one branch. The first open task is the regularity of $Y^\circ$ for this $\Phi$. The Jacobian minors become $\partial f / \partial u_3 = 2 u_3$ and $\partial f / \partial u_4 = -3 u_4^2$, and in characteristic 2 or 3 one of them is identically 0, so the argument of Lemma 8.13.14 does not carry over. We have not done this check, and we claim nothing about this example.

Status: open.

### Exercises

1. In the proof of Proposition 8.13.2, show that the ideals $\mathcal{M}'_j$ are coherent and that $\mathcal{M}' = \mathcal{M}'_1 \cdots \mathcal{M}'_s$.
2. Show that the field $\kappa(P)$ of the case split is imperfect when $p > 0$, for every field $K$. Hint: if $\kappa(P)$ were perfect, it would contain $s^{1/p^k}$ for every $k$ and every $s$ transcendental over $K$.
3. Check the row of chart 9 in the table of Lemma 8.13.17 from the cone $\langle (0,1,3), (1,1,2), (2,1,0) \rangle$.
4. In chart 8 of Theorem 8.13.20, Step 4, write out the $z$-chart of the blowup of $C$ and show that it is regular.
5. Show that for $\Phi = (u_1, u_2, u_1^2 + u_3 u_4)$ the ideal $(u_1, u_2, u_1^2 + u_3 u_4)$ equals $(u_1, u_2, u_3 u_4)$, and find the two primes of height 3 over which the model of $\Phi$ and $\Sigma_3$ is not an isomorphism.
6. In Remark 8.13.8, find a cone $\sigma$ in a face of the orthant of $\mathbb{R}^4$ that is not regular, and describe the points of $Y^\circ$ that map to the generic point of $O(\sigma)$.

### What this section does not prove

- It does not prove $\mathrm{Ext}^{\mathrm{c3}}_4(R)$ in general, and it does not prove $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ for any field of positive characteristic.
- It does not prove that a germ at $P$ glued to $W_1^\circ$ is projective over $U^\circ$ (Lemma 8.13.3 is a uniqueness statement only), and it does not solve the gluing problem of Corollary 8.13.10.
- It does not prove the converse of Lemma 8.13.23, part 1, without $\mathrm{Fib}_4(R)$.
- It does not prove Remark 8.13.22 for fans other than $\Sigma_3$, and it does not prove Lemmas 8.13.15 and 8.13.16 for a general $R$.
- It does not prove the regularity of $Y^\circ$ for the cusp example of Problem 8.13.27, part 9, and it claims nothing about that example.
- It does not reduce $\mathrm{Ext}^{\mathrm{c3}}_4$ to targets G5 or G6, and it does not prove independence from them (Remark 8.13.5).
- It does not prove either implication between $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ and $\mathrm{Ext}^{\mathrm{c3}}_4$.

### Status

- Lemma 8.13.1, Proposition 8.13.2, Lemma 8.13.6 and Lemma 8.13.16 are proved here.
- Lemma 8.13.3 is proved here, given [EGA4, 8.8.2]. Proposition 8.13.7 is proved here, given [Mat, Theorems 23.1 and 23.7(ii)], [CLS, Theorem 11.1.9] and [EGA4, 7.8.6]. Remark 8.13.8 is proved, given [Mat, Theorem 23.7(i)]. Proposition 8.13.9 and Corollary 8.13.10 are proved here, given [EGA4] and [CJS20] through Lemma 8.12.8.
- Lemma 8.13.11, Lemmas 8.13.13, 8.13.14, 8.13.17 and 8.13.18, and Theorem 8.13.20, part 1, are proved here by hand in every characteristic. Their fan data, chart tables and substitution identities were also checked by computer with exact arithmetic, by the script server1 `~/n54/n54.py` of the research note (25 of 25 checks pass) and by the referee's independent script server1 `~/ref54/mine/ref54.py` (21 of 21 checks pass) (Example 8.13.21).
- Lemma 8.13.15 is proved here, given Theorem 8.4.5 and [Stacks, Tag 0805].
- Theorem 8.13.20, part 2, is proved here from part 1, given [Mat, Theorems 23.1 and 23.7(ii)] and [EGA4, 7.8.6].
- Lemma 8.13.23 is proved here. Its part 2 uses $\mathrm{Fib}_4(R)$ as a hypothesis.
- Proposition 8.13.26 is proved here, given Theorem 8.4.1 ([CP19, Proposition 4.4]) and Lemma 8.12.8, with $\mathrm{Fib}_4(R)$ as the hypothesis.
- Remarks 8.13.5, 8.13.19 and 8.13.24 state no result. Remark 8.13.5 is a heuristic.
- Remark 8.13.22 is [U] for fans other than $\Sigma_3$.
- Problem 8.13.27 is open. So are $\mathrm{Ext}^{\mathrm{c3}}_4$ in general, both implications between $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ and $\mathrm{Ext}^{\mathrm{c3}}_4$, the converse of Lemma 8.13.23, part 1, without $\mathrm{Fib}_4(R)$, and the regularity of $Y^\circ$ for the cusp example.
- None of these results is in Lean.

### Notes and references

- [CJS20] V. Cossart, U. Jannsen, S. Saito, Desingularization: Invariants and Strategy, Lecture Notes in Mathematics 2270 (2020), arXiv:0905.2191. Used: Theorems 0.1 and 0.2, with the paragraph after Theorem 0.2, through Lemma 8.12.8, in Proposition 8.13.9.
- [CLS] D. Cox, J. Little, H. Schenck, Toric Varieties, American Mathematical Society (2011). Used: Theorem 11.1.9 (a regular refinement by star subdivisions that keeps the regular cones), in Proposition 8.13.7.
- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Proposition 4.4, through Theorem 8.4.1, in Proposition 8.13.26 and Remark 8.13.5.
- [Cut15] S. D. Cutkosky, Math. Ann. 362 (2015), arXiv:1404.7459. Cited for the failure of local monomialization in positive characteristic, after Lemma 8.13.6.
- [EGA2] A. Grothendieck, Éléments de géométrie algébrique II. Used: 5.5.5(ii) (composites of projective morphisms over an affine base), in Theorem 8.13.20.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: 7.8.6 (the regular locus of an excellent scheme is open), and 8.8.2 and 8.10.5 (spreading out).
- [Ful93] W. Fulton, Introduction to Toric Varieties, Princeton University Press (1993). Used: Section 3.1 (orbits and fibres of toric morphisms), in Lemma 8.13.13.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero I, II, Ann. of Math. 79 (1964). Used for characteristic 0 only, through Proposition 8.12.16, part 3.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Theorem 23.1 (miracle flatness), Theorem 23.7(i) (descent of regularity along a flat local homomorphism) and Theorem 23.7(ii) (ascent of regularity: a flat local homomorphism with regular source and regular closed fibre has a regular target).
- [Stacks] The Stacks project. Used: Tag 0805 (blowing up commutes with flat base change), in Lemma 8.13.15.
- This section is the research note on the extension problem $\mathrm{Ext}^{\mathrm{c3}}_4$, revised with the fixes of its referee report. The fixes include: only the proved direction of the link between (O3) and a repair of $Y_{\mathfrak{a}}$ is stated, with the converse under $\mathrm{Fib}_4(R)$ (Lemma 8.13.23); the remark on tie points and defect is a heuristic with no result (Remark 8.13.5); the cusp example replaces a wrong test case (Problem 8.13.27, part 9); Theorem 8.13.20, part 2, extends the example to every $R$ and every regular system of parameters; and several citations and proofs over imperfect fields are corrected. The referee checked the computations with an independent script.
