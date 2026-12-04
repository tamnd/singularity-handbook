---
title: A conditional route to the step by a p-th root
nodes: []
sources: [Kuh10, San17, KK05, KK09, Tem13, Kap42, Kuh-book, Cut15, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A conditional route to the step by a $p$-th root

This section gives a conditional theorem on (UP$_m$), the step by a $p$-th root. It does not prove (UP$_m$) for any $m \ge 3$. Theorem 7.12.7 says this: if five named results of this handbook hold, then (D$_m$) holds when the value group is not finitely generated, and (UP$_m$) holds for each $m \ge 1$. We call the five results H1 to H5 and state them as Hypotheses 7.12.1 to 7.12.5. Each of them is a result of this handbook with a written proof. Each had checks only inside the project. No outside expert has read H1 to H5 or the route of this section. The first version of this section also assumed a sixth result, H6 (Hypothesis 7.12.6), for the case of a finitely generated value group. That case is now proved in Lean, with no named hypothesis, by the theorem `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834). Its proof applies Target T1 to a dense function field, and it does not use H6. So H1 to H5 are needed only when the value group is not finitely generated. In Lean, also Theorem 7.4.5 and Lemma 7.4.10, parts 1 to 4, are proved, in tamnd/singularity-lean#775 and tamnd/singularity-lean#778. So the reader must treat Theorem 7.12.7 as a reduction of (UP$_m$) to H1 to H5, and not as a proof of (UP$_m$).

The source of the section is the research note A11, revision 4. It puts together the note A10 and nine referee reports on it, which we call VA10a to VA10g, VA11a and VA11b. The Lean proof of the finitely generated case comes from the note L1 and its referee report VL1. Each referee did not write the note, and each one read the proof steps and the citations. We use only the results that a referee marked as verified, or as verified with fixes, and we apply each fix. The only new mathematics of the note is Lemma 7.12.14. The other new statements put together results of Sections 7.5, 7.10 and 7.11 and of Chapters 3, 4 and 6.

The idea is short. Section 7.11 reduced (D$_m$) to a principal module $J$ for a line of derivations in one good ring of the rational function field $K = k(\zeta)$ (Lemma 7.11.93). In case (A), Theorem 7.11.103 builds a toric chart at a high level and reduces $J$ to a comparison of one element with one monomial. Here we show that this comparison is never needed: in each toric chart of Section 7.5, $J$ equals the module $\Lambda$ of the logarithmic derivatives of the chain (Lemma 7.12.13), and $\Lambda$ is a nonzero principal module in the chart that is built after the line (Lemma 7.12.14). The chart must be built after the line. Example 7.12.25 gives a toric chart, chosen first, in which $J$ is not principal.

The section has these parts.

1. The hypotheses H1 to H5, the former hypothesis H6, the theorem and a corollary on Question 6.7.11.
2. The step when the value group is not finitely generated: the polynomial line, the chart adapted to it, the module $J$ in a toric chart, and the passage from the chart to the step.
3. The step by a $p$-th root: the Frobenius map, the descent, and the finitely generated case, which is proved in Lean.
4. The proofs of Theorem 7.12.7 and Corollary 7.12.8, and remarks on the split, on kernel K1 and on Lean.
5. Examples: a chart that is not adapted, a fixed ring, and a defect step for $m = 1$.

This section continues item C6 of the checklist of tamnd/singularity-handbook#715.

### Setting and notation

We use the Setting and notation of Sections 7.10 and 7.11. So $k$ is an algebraically closed field of characteristic $p > 0$. A *rational field* is a rational complete field of rational rank $m$ of the analytic regime (Definition 6.11.7, Definitions 7.4.8 and 7.4.26). It is complete for a valuation $\nu$ of rank one that is trivial on $k$, its residue field is $k$, it has a rational coordinate system $\zeta = (T, X_1, \dots, X_m)$, and its $p$-degree is $p^{m+1}$. For a rational field $\mathbb{F}$, the set $\mathcal{G}(\mathbb{F})$ of good elements is the set of $s \in \mathbb{F} \setminus \mathbb{F}^p$ such that $\mathbb{F}(s^{1/p})$ is a rational field. Chapter 6 writes it $\mathcal{S}$.

- (UP$_m$) is the statement that $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each rational field $\mathbb{F}$ of rational rank $m$ (Problem 6.11.13, which asks it for $m \ge 3$).
- (D$_m$) is the statement of Proposition 7.10.33: for each rational field $\mathbb{G}$ of rational rank $m$ and each field $\mathbb{E}$ with $\mathbb{G}^p \subseteq \mathbb{E} \subseteq \mathbb{G}$ and $[\mathbb{G} : \mathbb{E}] = p$, the field $\mathbb{E}$ is rational. By Proposition 7.10.33, (UP$_m$) holds if and only if (D$_m$) holds.

A step of index $p$, its line $\ell = \operatorname{Der}_{\mathbb{E}}(\mathbb{G})$ and positive systems are those of Section 7.11. Good rings and their parameters are those of Definition 7.5.32. For a good ring $S$ of a field $K$ with parameters $(x_1, \dots, x_m, t)$ and a derivation $D$ of $K$, the module $J_S(D)$ is the $S$-submodule of $K$ generated by $D(t), D(x_1)/x_1, \dots, D(x_m)/x_m$, as in Definition 6.7.2 and in the part "Principalization of the log minors" of Section 7.11. *Principal* means principal as an $S$-submodule of $K$. So a principal module $J_S(D)$ can be a fractional ideal that does not lie in $S$. By Lemma 6.7.3, part 4, $J_S(fD) = fJ_S(D)$ for $f \in K^\times$.

The notation of Section 7.5 for Setting RF is that of the subsection "The level criterion in case (A)" of Section 7.11, with $u = X$ and $y = T$: the ring $L_0 = k[X^{\pm 1}]$, admissible sequences $Q_1, Q_2, \dots$ with $d_l = \deg_yQ_l$, the box monomials $M_l$, the data (D1), the map $\operatorname{ev}$, the expansions $\operatorname{Exp}$, $a_0$ and $\operatorname{Dif}$, the set $S_{\mathrm{rel}}$, the linear form $w$ and the vectors $b(a)$ of Lemma 7.5.26. A *toric chart at the level $i$* is the ring $R$ of Proposition 7.5.27 for the data (D1) with $n = i$ and $\psi = Q_{i+1}$, and for some finite set $W \supseteq S_{\mathrm{rel}}$ with $w \ge 0$ on $W$. Its parameters are $(x_1, \dots, x_m, t)$ with $t = Q_{i+1}/M_i$. At the level $i$ we put
$$\rho = (\rho_1, \dots, \rho_{m+i}) = (X_1, \dots, X_m, Q_1, \dots, Q_i), \qquad \Lambda_D = \sum_kR\,\frac{D(\rho_k)}{\rho_k}$$
for a derivation $D$ of $K$. This is the module of Lemma 7.11.97.

### The hypotheses

The theorem assumes the first five results below, H1 to H5. They are results of this handbook, with written proofs. H1 to H4 had checks inside the project, by the referees of this section and by earlier readers, as the status of each one tells. H5 contains basic facts: the referees of this section checked each use, but not the lemmas again. None of H1 to H5 had an outside reading. The sixth result, H6, is the form of the finitely generated case that the first version of the theorem assumed. The theorem does not assume it now, because that case is proved in Lean by another route (Proposition 7.12.20). We keep H6 and its route through Chapter 4 (Proposition 7.12.21) as a second route on paper. The proof also uses statements of Sections 7.10 and 7.11 that are proved there, each checked inside the project by referees: Propositions 7.10.33, 7.11.3, 7.11.4, 7.11.94 and 7.11.102, Theorems 7.10.35, 7.11.5 and 7.11.103, and Lemmas 7.11.93 and 7.11.97. The referees of this section checked them again where the route uses them.

**Hypothesis 7.12.1 (H1, the case (a) charts).** The results of Section 7.5 on case (A) hold: Lemma 7.5.14, part 1, with [Kuh10] Theorem 1.1; Lemmas 7.5.17, 7.5.18 and 7.5.21, the last with the lemma of [NN] on the rank one case; Proposition 7.5.22 with [Nar21]; Lemma 7.5.26; Proposition 7.5.27; Lemma 7.5.28; and Proposition 7.5.34.

Status: a hypothesis. These are handbook results with written proofs, checked inside the project only (VA10c read them, and VA10b read them as written). Two citations need a fix. Lemma 7.5.21 cites [NN] by a label of its source file and not by a number, and the lemma of [NN] assumes rank one, which holds here. Proposition 7.5.22 cites [Nar21] by the numbers of the arXiv version 4, which nobody checked against the published version. No outside expert has read them. In Lean, Lemmas 7.5.17 and 7.5.18 are proved (tamnd/singularity-lean#841), and Lemma 7.5.21 and Proposition 7.5.22, parts 1 and 2, are proved with the named hypothesis `LimitStepFacts` (tamnd/singularity-lean#850). Lemma 7.5.26, Proposition 7.5.27 and Lemma 7.5.28 are proved over an abstract admissible sequence (tamnd/singularity-lean#840, tamnd/singularity-lean#860), and the link to the admissible sequences is tamnd/singularity-lean#937, with Lemma 7.5.20 as the hypothesis that the coefficients lie in $L_0$. The embedding $E' \subseteq F \subseteq E'^h$ of Proposition 7.5.34 is proved in Lean with no named hypothesis, as `Singularity.T7GoodRing.goodRingLeHenselization` (tamnd/singularity-lean#861). Lemma 7.5.14, part 1, and the other claims of Proposition 7.5.34 are not in Lean in this form.

**Hypothesis 7.12.2 (H2, the step down).** Lemma 6.7.1, Lemma 6.7.3 and Theorem 6.7.4 hold, for the conclusion HR($F$) of Theorem 6.7.4, with Proposition 3.50.5 and Lemma 3.52.1. The main route of Theorem 7.12.17 uses only Steps 1 to 6 of Case 2 of Theorem 6.7.4, inside Theorem 7.10.35.

Status: a hypothesis. These are handbook results with written proofs, checked inside the project only. VA10e checked all steps of Theorem 6.7.4 for HR($F$), and VA10d checked Steps 1 to 5 of Case 1 and Steps 3 and 7 of Case 2 again. The conclusions M($F$) and "a good ring of $F$" in Case 2 rest on Proposition 3.50.7 and Theorem 3.47.2, and we do not use them. No outside expert has read these results. In Lean, Lemma 6.7.1 and the steps of Theorem 6.7.4 that the route uses are proved, with no named hypothesis (tamnd/singularity-lean#852, tamnd/singularity-lean#869, tamnd/singularity-lean#888). Lemma 6.7.3, parts 2, 4 and 5, is proved for an abstract ring (tamnd/singularity-lean#829), and Lemma 3.52.1, part 1, is proved (tamnd/singularity-lean#892). Proposition 3.50.5 is proved in Lean with no named hypothesis, as `Singularity.T7GoodRing.goodRingLeHenselization` (tamnd/singularity-lean#861). The steps of Theorem 6.7.4 that apply it (Case 1, Step 6, and Case 2, Steps 7 and 8) are not in Lean, so the conclusion HR($F$) of Theorem 6.7.4 is not in Lean.

**Hypothesis 7.12.3 (H3, rational complete fields).** Theorem 7.4.5, Lemma 7.4.10, parts 1 to 4, and Theorem 7.4.9, part 1, hold. These are Theorem 6.11.5, Lemma 6.11.9, parts 1 to 4, and Theorem 6.11.8, part 1.

Status: a hypothesis. These are handbook results with written proofs, checked inside the project only (VA10f). Theorem 7.4.5 and Lemma 7.4.10, parts 1 to 4, are proved in Lean (tamnd/singularity-lean#775, tamnd/singularity-lean#778). Theorem 7.4.9 is proved in Lean as well (tamnd/singularity-lean#799). No outside expert has read them.

**Hypothesis 7.12.4 (H4, positive systems).** Lemma 6.12.3 and Proposition 6.12.4 hold.

Status: a hypothesis. These are handbook results with written proofs, checked inside the project only, through Lemma 7.11.93 and Theorem 7.10.35. No outside expert has read them. Lemma 6.12.3, part 1, is in Lean (tamnd/singularity-lean#894). Lemma 6.12.3, part 2, and Proposition 6.12.4 are not in Lean. They need the structure theorem of Cohen and the dimension of $k[[Y]]$, which are not in Mathlib.

**Hypothesis 7.12.5 (H5, basic facts).** Lemma 3.45.5, part 2, Lemma 3.55.6, part 4, and Lemma 6.2.1 hold.

Status: a hypothesis. These are handbook results with written proofs. The referees of this section used them and found each use correct, but they did not check the lemmas again. No outside expert has read them. In Lean, the three lemmas are proved with no named hypothesis. Lemma 3.45.5, part 2, is `Singularity.DenseSubfield.image_eq_range` and `Singularity.DenseSubfield.exists_valuation_sub_lt_one`. Lemma 3.55.6, part 4, is `Singularity.T3BasicFacts.nonempty_basis_of_fg` and `free_and_finrank_eq_of_fg` (tamnd/singularity-lean#944). Lemma 6.2.1 is `Singularity.T3BasicFacts.pDegree_eq_of_finiteDimensional` (tamnd/singularity-lean#944) for an abstract finite extension, and `Singularity.T3ClosurePDegree.pDegree_eq_of_relfinrank_ne_zero` (tamnd/singularity-lean#811) for subfields of one field.

**Hypothesis 7.12.6 (H6, the finitely generated case).** Let $\mathbb{F}$ be a rational field with $\Gamma_{\mathbb{F}}$ finitely generated, let $(T, X)$ be a rational coordinate system of $\mathbb{F}$, and let $R' = k(T, X)(g_0^{1/p})$ be a field that Lemma 7.4.10, part 4, gives for some $s \in \mathbb{F} \setminus \mathbb{F}^p$. Then HR($R'$) holds: there are $x_1, \dots, x_m, t$ in $R'$, with $\nu(x_1), \dots, \nu(x_m)$ linearly independent over $\mathbb{Q}$, such that $k(x, t) \subseteq R' \subseteq k(x, t)^h$.

Status: no longer a hypothesis of Theorem 7.12.7. The finitely generated case, which is the use of H6 in the route (link L12 of A11), is proved in Lean by the theorem `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834), with no named hypothesis and only the axioms `propext`, `Classical.choice` and `Quot.sound`. The Lean proof applies Target T1 to the function field $K = k(T^p, X^p, g_0)$, which is the image of $R'$ under the Frobenius map. So it gives HR($K$) in Lean, and HR($R'$) follows from HR($K$) by this isomorphism, which is a step on paper. The route does not need HR($R'$) itself. The subsection "The finitely generated case in Lean" below sketches the proof.

The route of Chapter 4 (Proposition 7.12.21) is a second proof of H6 on paper. Its inputs are these.

- The core of Chapter 4: Theorem 4.1.2, part 1, that is, Theorem 4.4.4 with Sections 4.2 to 4.4, Propositions 4.5.12, 4.5.14 and 4.6.2, and Lemmas 4.5.1 to 4.5.11 and 4.6.1. Proposition 4.5.12 also uses Lemma 3.54.2. This is new mathematics of the project. It had readings inside the project only, and it has no second reading: VA11b checked the statements and their use, not the proofs line by line.
- The end of the route, which VA11b read in full and found correct: Proposition 3.55.7, part 2, Proposition 4.6.4 with paragraph (5) of its proof, Lemma 3.45.5, part 4, Lemmas 3.52.11 and 3.52.12, and Theorem 3.52.6.
- Volume 5, Corollary 4.5.6, inside Lemma 3.52.12.
- The literature: [Kuh10] Theorem 1.1, Theorems 2.3 and 5.1 of Kuhlmann's paper "The defect", [Kap42] Theorem 3, and [Kuh-book]. The handbook compared the first two with their sources. It did not compare [Kap42] and [Kuh-book], and it gives a way around [Kap42] in Remark 4.2.42 and Proposition 4.2.41.

Not used: Theorem 5.1.1, Proposition 3.50.7, Lemma 3.50.6, Theorem 3.47.2, Theorem 5.8.6 and Proposition 3.55.3. No outside expert has read this route or its inputs. The Lean proof does not use this route.

### The theorem

**Theorem 7.12.7 (a conditional route to (UP$_m$)).** Assume H1 to H5. Let $m \ge 1$.

1. Let $\mathbb{G}$ be a rational field of rational rank $m$ with $\Gamma_{\mathbb{G}}$ not finitely generated. Then each field $\mathbb{E}$ with $\mathbb{G}^p \subseteq \mathbb{E} \subseteq \mathbb{G}$ and $[\mathbb{G} : \mathbb{E}] = p$ is a rational field. This part uses only H1 to H5.
2. Let $\mathbb{F}$ be a rational field of rational rank $m$. Then $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. If $\Gamma_{\mathbb{F}}$ is not finitely generated, this part uses H1 to H5. If $\Gamma_{\mathbb{F}}$ is finitely generated, this part uses none of H1 to H5: it is proved in Lean (Proposition 7.12.20).

So (UP$_m$) follows from H1 to H5, for each $m \ge 1$.

The proof is in the subsection "The proofs" below, after Proposition 7.12.21.

Status: a conditional theorem. It is not a proof of (UP$_m$). It holds if H1 to H5 hold, and H1 to H5 are handbook results checked only inside the project. They are needed only for the fields whose value group is not finitely generated. For the other fields, part 2 is proved in Lean (tamnd/singularity-lean#834). Each step of the proof had a check inside the project by at least one referee who did not write it. No outside expert has read it. From A11, Theorem A11.1.

Lean: part 2 for a finitely generated value group is proved, by `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834). Among the other inputs, Theorem 7.4.5 and Lemma 7.4.10, parts 1 to 4, are proved (tamnd/singularity-lean#775, tamnd/singularity-lean#778), and some parts of H1, H2 and H4 are proved, as their status lines say. Remark 7.12.24 gives the state of the Lean boxes of the route. Part 1, and part 2 for a value group that is not finitely generated, are not in Lean.

**Corollary 7.12.8 (a conditional answer to Question 6.7.11 for rational fields).** Assume H1 and H2. Let $K = k(X_1, \dots, X_m, y)$ be in Setting RF (Definition 7.5.9), with $u = X$, and assume that $\Gamma_K$ is not finitely generated. Then each field $F$ with $K^p \subseteq F \subseteq K$ and $[K : F] = p$ satisfies HR($F$). More precisely, for each nonzero $D \in \operatorname{Der}_F(K)$ there is a good ring $R$ of $K$ with $J_R(D)$ principal.

The proof is in the subsection "The proofs" below.

Status: a conditional result. It holds if H1 and H2 hold, and these are handbook results checked only inside the project. From A11, Corollary A11.2, which VA10d first stated as a consequence. The proof below replaces the set $W$ of Theorem 7.11.103 by a smaller set, without the vectors $a_0(X_j)$ and $a_0(y)$. The referee report VA12a, a second reader, checked this change and found it correct. It also computed the chart of the smaller set in Example 7.12.25, and there $J$ is principal. No outside expert has read it.

This statement is not in Lean.

Corollary 7.12.8 gives a positive answer to Question 6.7.11 for $F' = K$ rational in case (A), under H1 and H2. This includes the immediate case $\Gamma_F = \Gamma_{F'}$, which Section 6.7 calls the open case (Example 7.12.27). Question 6.7.11 for a general $F'$ in the Setting stays open. The test of VA10d looked for a consequence of Corollary 7.12.8 that is known to be false, and it found none. The consequences that it found are known for $m \le 2$ and open for $m \ge 3$.

### The step when the value group is not finitely generated

In this part we prove part 1 of Theorem 7.12.7. Fix a rational field $\mathbb{G}$ of rational rank $m$ with $\Gamma_{\mathbb{G}}$ not finitely generated, a field $\mathbb{E}$ with $\mathbb{G}^p \subseteq \mathbb{E} \subseteq \mathbb{G}$ and $[\mathbb{G} : \mathbb{E}] = p$, and a positive system $\zeta = (T, X_1, \dots, X_m)$ of $\mathbb{G}$ (Section 6.12).

#### The polynomial line

**Proposition 7.12.9 (reduction to a polynomial line).**

1. There are $c'_1, \dots, c'_m \in k[\zeta]$, $p$-independent in $\mathbb{G}$, such that $\mathbb{E}$ is rational if and only if $\mathbb{E}' = \mathbb{G}^p(c')$ is rational.
2. The field $K = k(\zeta)$ is dense in $\mathbb{G}$, and $\Gamma_K = \Gamma_{\mathbb{G}}$. So $\Gamma_K$ is not finitely generated. $K$ is in Setting RF with $u = X$ and $y = T$.
3. The field $E_0 = K^p(c') = k(\zeta^p, c')$ has $[K : E_0] = p$, and $\ell_K = \operatorname{Der}_{E_0}(K)$ is a $K$-vector space of dimension $1$. Each $D \in \ell_K \setminus 0$ has $D^p = \kappa D$ for some $\kappa \in E_0$.
4. Let $\partial_0, \dots, \partial_m$ be the derivations of the $p$-basis $\zeta$ of $K$, let $M = (\partial_lc'_i)$, and let $M^{(l)}$ be $M$ without column $l$. Then $D' = \sum_l(-1)^l\det(M^{(l)})\,\partial_l$ lies in $\ell_K \setminus 0$, and its coefficients $D'(\zeta_l)$ lie in $k[\zeta]$.
5. $E_0$ is in the Setting with $d(E_0) = m + 1$, and its completion is $\mathbb{E}'$.

*Proof.* (1) Proposition 7.11.4, parts 1 and 2, gives $c'_i \in k[\zeta]$ and an automorphism $\varphi$ of the valued field $\mathbb{G}$ over $k$ with $\varphi(\mathbb{E}) = \mathbb{E}'$. The $c'_i$ are $p$-independent, since $\varphi$ maps a $p$-basis of $\mathbb{E}$ over $\mathbb{G}^p$ onto one of $\mathbb{E}'$. Theorem 7.11.5 says that $\mathbb{E}$ is rational if and only if $\mathbb{E}'$ is rational. Proposition 7.11.4 rests on Proposition 7.11.3, which rests on Theorem 7.4.5.

(2) $K$ is dense in $\mathbb{G}$ by the definition of a rational coordinate system (Definition 7.4.8). So $\Gamma_K = \Gamma_{\mathbb{G}}$ by Lemma 3.45.5, part 2. The rest is in the subsection "Conventions" of the part "Principalization of the log minors" of Section 7.11.

(3) and (4) The same subsection proves $[K : E_0] = p$, $\dim_K\ell_K = 1$ and $D' \in \ell_K \setminus 0$. The coefficients of $D'$ are minors of $M$, and $M$ has its entries in $k[\zeta]$. Lemma 6.7.1, part 4, with $L = K$ and the subfield $E_0$, gives $D^p = \kappa D$ with $\kappa \in E_0$.

(5) This is Proposition 7.11.102, first sentence. $\square$

Status: a claim with a written proof, checked inside the project by the referee reports VA7, VA9, VA10b and VA10f. VA10f also checked that the Lean statement of Theorem 7.4.5 gives what Proposition 7.11.3 needs. From A11, links L1 and L2. No outside expert has read it.

Lean: part 1 is link L1, `Singularity.T3PolynomialLine.exists_polynomial_line_of_isRationalCoordinateSystem_of_finrank_eq` (tamnd/singularity-lean#883), which builds on tamnd/singularity-lean#855. Parts 3 and 4 are link L2 in the module `T3MinorDerivation` (tamnd/singularity-lean#854), for example `minorDerivation_ne_zero`, `finrank_derivationsKilling` and `exists_pow_eq_smul`. No named hypothesis. Parts 2 and 5 are not in Lean in this form.

The vector $c'$ is fixed here, once and for all. Everything below depends on $c'$: the derivation $D'$, the bound $C$, the level $i$, the set $W$ and the chart. A different $c'$ needs a new chart. A multiple $fD'$ with $f \in K^\times$ needs no new chart, since $J_R(fD') = fJ_R(D')$.

**Proposition 7.12.10 (case (A)).** There is an infinite admissible sequence $Q_1, Q_2, \dots$ in $L_0[y]$. We have $d_1 = 1$, $d_{l+1} = e_ld_l$ with $e_l \ge 2$, and $d_l \to \infty$.

*Proof.* $\Gamma_K$ is not finitely generated (Proposition 7.12.9, part 2). So Proposition 7.5.22 gives the sequence in $L_0[y]$, with $d_l \to \infty$. By Definition 7.5.15, $d_1 = 1$ and $d_{l+1} = e_ld_l$. By Lemma 7.5.17, part 1, $\gamma_l = \max S(d_l)$ is not in $\Gamma_{l-1}$, so $e_l = (\Gamma_l : \Gamma_{l-1}) \ge 2$. $\square$

Status: a claim with a written proof, checked inside the project by VA10c and VA10b, with the two citation fixes of Hypothesis 7.12.1. From A11, link L3. No outside expert has read it.

Lean: this is link L3, box D5 of tamnd/singularity-lean#673. Proposition 7.5.22 gives the sequence, `Singularity.T3CaseAInfinite.exists_isAdmissible_of_not_fg` (tamnd/singularity-lean#850), with the named hypothesis `LimitStepFacts`. Lemma 7.5.20 in rank one puts it in $L_0[y]$, `Singularity.T3RFKeyChain.exists_isCaseA_coeff_mem` (tamnd/singularity-lean#881). The valuation here has rank one, so this case is enough. The claims on $d_l$ and $e_l$ are in the module `T3AdmissibleSequence` (tamnd/singularity-lean#841), for example `two_le_idx` and `deg_lt_deg_succ`.

#### The chart adapted to the line

**Definition 7.12.11 (the chart adapted to $D'$).** Let $C$ be the largest $y$-degree of the coefficients of $D'$, as elements of $k[X][y]$. Choose a level $i$ with $d_i > C$, which exists by Proposition 7.12.10. Divide $g = D'(Q_{i+1})$ by the monic polynomial $Q_{i+1}$: $g = g_0 + g_1Q_{i+1}$ with $\deg_yg_0, \deg_yg_1 < d_{i+1}$. Let $Z$ and $W$ be the finite sets of the proof of Theorem 7.11.103 for these data. So $W$ is the union of $S_{\mathrm{rel}}$, the sets $\operatorname{Dif}(f)$ for $f \in Z$, the vectors $a_0(X_j)$ and $a_0(y)$, and the differences $a(q) - a(q')$ with $w(a(q) - a(q')) \ge 0$, where $q$ and $q'$ run over the nonzero quotients $D'(X_j)/X_j$, $D'(Q_k)/Q_k$ for $k \le i$, $g_0/M_i$ and $g_1$. The *chart adapted to $D'$* at the level $i$ is the toric chart $R$ at the level $i$ with this set $W$, given by Proposition 7.5.27. Its parameters are $(x, t)$ with $t = Q_{i+1}/M_i$.

Status: a definition. It names the chart $R_i$ of Theorem 7.11.103. The word "adapted" is the fix of VA10g: the chart is built after $D'$, and a chart built before $D'$ does not work in general (Example 7.12.25).

**Proposition 7.12.12 (the adapted chart).** Let $R$ be the chart adapted to $D'$ at a level $i$ with $d_i > C$.

1. $R$ is a good ring of $K$ with parameters $(x, t)$, and $k[\zeta]_{(\zeta)} \subseteq R$.
2. Each $x_j$ is a Laurent monomial in $\rho$, and each $\rho_k$ is $x^{b_k}v_k$ with $b_k \in \mathbb{Z}^m$ and $v_k \in R^\times$. So the conditions (i) and (ii) of Lemma 7.11.97 hold. This part, and the claim of part 1 that $R$ is a good ring with parameters $(x, t)$, hold in each toric chart at the level $i$.
3. The nonzero quotients $D'(\rho_k)/\rho_k$ are monomials in $x$ times units of $R$, and they are totally ordered by divisibility in $R$. So $\Lambda_{D'}$ is $0$ or $x^\delta R$ for some $\delta \in \mathbb{Z}^m$.

*Proof.* (1) and (3) are Theorem 7.11.103, parts 1 and 2, and their proofs. (2) Let $R$ be any toric chart at the level $i$. Proposition 7.5.27, part 2, makes $R$ a good ring with parameters $(x, t)$. By Proposition 7.5.27, part 3, $X_j = \operatorname{ev}(\mathcal{X}^{\varepsilon_j})$ and $Q_k = \operatorname{ev}(\mathcal{X}^{\varepsilon_{m+k}})$ are of the form $x^{b(\varepsilon)}z^{\theta(\varepsilon)}$ with $z^{\theta(\varepsilon)} \in R^\times$, and $x_j = \operatorname{ev}(\mathcal{X}^{\beta_j})$ is a Laurent monomial in $\rho$. $\square$

Status: a claim with a written proof, checked inside the project by VA9 and VA10b, and by VA10g, who fixed it: part 3 holds in the adapted chart only. From A11, link L5. No outside expert has read it.

This statement is not in Lean.

The vector $\delta$ can have negative entries. Then $\Lambda_{D'}$ is a principal fractional ideal that does not lie in $R$. This happens at the level $4$ of Example 7.11.104, where $\nu(x^\delta)$ is about $-0.023$ (a computation of VA10a). This is why we rescale $D'$ in Proposition 7.12.15.

#### The module $J$ in a toric chart

**Lemma 7.12.13 ($J = \Lambda$ in each toric chart).** Let $R$ be a toric chart at a level $i \ge 1$, for any finite set $W \supseteq S_{\mathrm{rel}}$ with $w \ge 0$ on $W$, and let $D$ be a derivation of $K$. Then $D(t) \in \Lambda_D$ and $J_R(D) = \Lambda_D$.

*Proof.* Lemma 7.5.18, divided by $M_i$, and the proof of Proposition 7.5.27, part 2, give
$$t = \frac{Q_{i+1}}{M_i} = z_i - c_i + \sum_Nc_N\frac{N}{M_i}.$$
Here $z_i = Q_i^{e_i}/M_i = \operatorname{ev}(\mathcal{X}^{r_i})$ is a unit of $R$, $c_i$ and the $c_N$ lie in $k$, and the sum runs over the finitely many box monomials $N$ of $H_{Q_{i+1}}$. The exponent of $N/M_i$ is $\exp(N) - \exp(M_i)$, which lies in $S_{\mathrm{rel}} \subseteq W$. So $N/M_i \in R$ by Proposition 7.5.27, part 3. The elements $z_i$, $N$ and $M_i$ are box monomials of level at most $i$ or quotients of them, so they are Laurent monomials in $\rho$.

For a Laurent monomial $\mu = \rho^a$ we have $D(\mu)/\mu = \sum_ka_kD(\rho_k)/\rho_k$. If also $\mu \in R$, then $D(\mu) = \mu \cdot D(\mu)/\mu \in R\Lambda_D = \Lambda_D$. Each derivation of $K$ kills $k$, because $k = k^p$. So $D(z_i) \in \Lambda_D$, $D(c_i) = D(c_N) = 0$, and $D(N/M_i) \in \Lambda_D$. Hence $D(t) \in \Lambda_D$.

By Proposition 7.12.12, part 2, the conditions (i) and (ii) of Lemma 7.11.97 hold. That lemma is stated for $D \in \ell_K \setminus 0$, but its proof uses only that $D$ is a derivation of $K$: it uses the Leibniz rule and Lemma 7.11.93, part 3. So $J_R(D) = D(t)R + \Lambda_D = \Lambda_D$. $\square$

Status: a claim with a written proof, checked inside the project by two readers: VA10a, who found the argument, and VA10g, who read it again and confirmed the form of $t$. From A11, Lemma A11.4. No outside expert has read it.

This statement is not in Lean.

The proof uses no $p$-closedness, and it does not use that the chart is adapted to $D$. Principality is a separate point. It comes from Proposition 7.12.12, part 3, and so it holds in the adapted chart only.

**Lemma 7.12.14 ($\Lambda$ is not zero).** Let $R$ be a toric chart at a level $i \ge 1$. Then $\Lambda_{D'} \ne 0$. If $R$ is the chart adapted to $D'$ at a level $i$ with $d_i > C$, then $J_R(D') = x^\delta R$ for some $\delta \in \mathbb{Z}^m$.

*Proof.* The list $\rho$ contains $X_1, \dots, X_m$ and $Q_1$, because $i \ge 1$. By Definition 7.5.15, $d_1 = 1$, so $Q_1 = T - c$ with $c \in L_0 \subseteq k(X)$. Assume that $\Lambda_{D'} = 0$. Then each generator $D'(\rho_k)/\rho_k$ is $0$. Since each $\rho_k \ne 0$, we get $D'(X_j) = 0$ for each $j$ and $D'(Q_1) = 0$. The derivation $D'$ kills $k$, because $k = k^p$, and it kills each $X_j$. So it kills $k(X)$ and $c$, and $D'(T) = D'(Q_1) + D'(c) = 0$. So $D'$ kills the $p$-basis $\zeta = (T, X)$ of $K$. Each derivation of $K$ kills $K^p$, and $K = K^p[\zeta]$, so $D' = 0$. This contradicts Proposition 7.12.9, part 4.

For the second claim, Lemma 7.12.13 gives $J_R(D') = \Lambda_{D'}$, and Proposition 7.12.12, part 3, gives $\Lambda_{D'} = 0$ or $x^\delta R$. The first claim excludes $0$. $\square$

Status: a claim with a written proof, checked inside the project by VA11a, who gave this short proof, and by VA10g, whose item 2 gives the same argument. There is no third reading. From A11, Lemma A11.5. This is the only new mathematics of the note A11. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.12.15 (the rescaling).** Let $R$ be the chart adapted to $D'$ at a level $i$ with $d_i > C$, with $J_R(D') = x^\delta R$ as in Lemma 7.12.14. Put $D'' = x^{-\delta}D'$. Then $D'' \in \ell_K \setminus 0$, and $J_R(D'') = R$. So $J_R(D'')$ is principal and lies in $R$, and $D''$ is log-adapted in $R$.

*Proof.* $\ell_K$ is a $K$-vector space, so $D'' \in \ell_K \setminus 0$. By Lemma 6.7.3, part 4, $J_R(D'') = x^{-\delta}J_R(D') = x^{-\delta}x^\delta R = R$. All generators of $J_R(D'')$ lie in $R$, so $D''$ is log-adapted. $\square$

Status: a claim with a written proof, checked inside the project by VA10a, who asked for the rescaling, and by VA10g, who confirmed that one adapted chart, built after $c'$, is enough. From A11, link L8. No outside expert has read it.

This statement is not in Lean.

**Corollary 7.12.16 (two consequences in case (a)).** Assume H1.

1. In Theorem 7.11.103, part 4, the case $\beta < \min(\alpha, \chi)$ never occurs. So $J_{R_i}(D')$ is principal at each level $i$ with $d_i > C$.
2. In the situation of Conjecture 7.11.105, assume that $\Gamma_{\mathbb{G}}$ is not finitely generated. Then the conclusion of Conjecture 7.11.105 holds for these data: the chart adapted to $D'$ is a good ring $S \supseteq k[\zeta]$ of $K$ with $\Delta_S$ principal.

*Proof.* (1) By Lemma 7.12.14, $\Lambda \ne 0$ and $J_{R_i}(D') = x^\delta R_i$ is principal. By Theorem 7.11.103, part 4, with $\Lambda \ne 0$, $J_{R_i}(D')$ is principal if and only if $\beta \ge \min(\alpha, \chi)$. We give a second argument, that of VA10g. We have $D'(Q_{i+1})/M_i = D'(t) + t\,D'(M_i)/M_i$. Here $D'(t) \in \Lambda$ by Lemma 7.12.13, $D'(M_i)/M_i \in \Lambda$ because $M_i$ is a Laurent monomial in $\rho$, and $t \in R_i$. So $g_0/M_i + g_1t = D'(Q_{i+1})/M_i$ lies in $\Lambda = x^\delta R_i$.

(2) By Proposition 7.12.12, part 1, $S = R_i$ is a good ring with $k[\zeta] \subseteq S$. By part 1, $J_S(D')$ is principal, and $D' \in \ell_K \setminus 0$. By Proposition 7.11.94, part 2, $\Delta_S$ is principal. $\square$

Status: a claim with a written proof, checked inside the project by VA10a and VA10g. From A11, Section 1.5, items 1 and 2. Part 2 corrects a statement of the note A10, which said "every toric chart at a level $i$ with $d_i > C$". That form is false for $m \ge 2$ (Example 7.12.25). No outside expert has read it.

This statement is not in Lean.

Conjecture 7.11.105 is open in case (b), where $\Gamma_{\mathbb{G}}$ is finitely generated. Part 2 says nothing there.

#### From the chart to the step

**Theorem 7.12.17 (from the chart to the step).** Assume H1 to H5. Then $\mathbb{E}'$ and $\mathbb{E}$ are rational fields.

*Proof.* Fix a level $i$ with $d_i > C$, the chart $R$ adapted to $D'$, and the derivation $D''$ of Proposition 7.12.15. We give two routes.

The main route. $R$ is a good ring of $K$ with parameters $(x, t)$ (Proposition 7.12.12, part 1), and $J_R(D'') = R$ is principal, with $D'' \in \ell_K \setminus 0$. Lemma 7.11.93, part 5, shows that $\mathbb{E}'$ is rational and that $\mathbb{E}$ is rational too. Inside that lemma, $\omega = (t, x)$ is a positive system of $\mathbb{G}$ (part 1), $D''$ extends to $\hat D'' \in \ell'$ with $J_{A_\omega}(\hat D'') = A_\omega$ (part 4), Theorem 7.10.35 makes $\mathbb{E}'$ rational, and Theorem 7.11.5 passes to $\mathbb{E}$. Case 1 of Theorem 7.10.35 applies if $\hat D''(t)$ generates, and Case 2 applies otherwise. Case 2 follows Steps 1 to 6 of Case 2 of Theorem 6.7.4 on $A_\omega$.

The second route. Apply Theorem 6.7.4 with $F' = K$, $F = E_0$, the good ring $R$ and $D = D''$. Its hypotheses hold: $K$ is in the Setting of Section 3.50 with the good ring $R$, $K^p \subseteq E_0$ with $[K : E_0] = p$, $D'' \ne 0$ with $D''(E_0) = 0$, and $J_R(D'') = R$ is principal. We use only its conclusion HR($E_0$). By Proposition 7.12.9, part 5, $E_0$ is in the Setting with $d(E_0) = m + 1$ and with the completion $\mathbb{E}'$. So Theorem 7.4.9, part 1, makes $\mathbb{E}'$ a rational field. Theorem 7.11.5 gives $\mathbb{E}$. Both cases of Theorem 6.7.4 use that $D''$ is $p$-closed, and this holds by Proposition 7.12.9, part 3. $\square$

Status: a claim with a written proof. The main route was checked inside the project by VA9, VA10b and VA10f, and the steps of Theorem 6.7.4 that it uses by VA10e. The second route was checked by VA10d and VA10e. It does not use the conclusions M($F$) and "a good ring of $F$" of Theorem 6.7.4, which rest on Proposition 3.50.7 and Theorem 3.47.2. From A11, link L9. No outside expert has read it.

This statement is not in Lean.

This ends the proof of part 1 of Theorem 7.12.7.

### The step by a $p$-th root

In this part $\mathbb{F}$ is a rational field of rational rank $m$, and $s \in \mathbb{F} \setminus \mathbb{F}^p$.

**Proposition 7.12.18 (the Frobenius map).** Let $\mathbb{G} = \mathbb{F}^{1/p}$, with the valuation $\nu'(a) = \nu(a^p)/p$. Then $\mathbb{G}$ is a rational field of rational rank $m$, with the rational coordinate system $(T^{1/p}, X^{1/p})$, and $\mathbb{G}^p = \mathbb{F}$. Its value group is $p^{-1}\Gamma_{\mathbb{F}}$, which is isomorphic to $\Gamma_{\mathbb{F}}$. The field $\mathbb{E} = \mathbb{F}(s^{1/p})$ satisfies $\mathbb{G}^p \subseteq \mathbb{E} \subseteq \mathbb{G}$ and $[\mathbb{G} : \mathbb{E}] = p^m$.

*Proof.* The map $a \mapsto a^{1/p}$ is an isomorphism of fields $\mathbb{F} \to \mathbb{G}$. It maps $k$ onto $k$, since $k$ is perfect, and it divides the values by $p$. So it carries completeness, the residue field, the rank, the density of $k(T, X)$, the linear independence of the values of the $X_j$ and the $p$-degree from $\mathbb{F}$ to $\mathbb{G}$. So $\mathbb{G}$ is a rational field with the system $(T^{1/p}, X^{1/p})$, and its value group is $p^{-1}\Gamma_{\mathbb{F}} \cong \Gamma_{\mathbb{F}}$. We have $\mathbb{G}^p = \mathbb{F} \subseteq \mathbb{E}$, and $s^{1/p} \in \mathbb{G}$, so $\mathbb{E} \subseteq \mathbb{G}$. Finally $[\mathbb{G} : \mathbb{F}] = [\mathbb{F} : \mathbb{F}^p] = p^{m+1}$ and $[\mathbb{E} : \mathbb{F}] = p$, so $[\mathbb{G} : \mathbb{E}] = p^m$. $\square$

Status: a claim with a written proof. It is the half of Proposition 6.12.16 that we use, which VA10f checked directly, without the forward half. VA10b and VA10g also checked it. From A11, link L10. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.12.19 (the descent when the value group is not finitely generated).** Assume H1 to H5, and assume that $\Gamma_{\mathbb{F}}$ is not finitely generated. Then $\mathbb{F}(s^{1/p})$ is a rational field. So $s \in \mathcal{G}(\mathbb{F})$.

*Proof.* Let $\mathbb{G}$ and $\mathbb{E}$ be as in Proposition 7.12.18. Choose a $p$-basis $a_1, \dots, a_m$ of $\mathbb{G}$ over $\mathbb{E}$, and put $\mathbb{E}_s = \mathbb{E}(a_{s+1}, \dots, a_m)$ for $0 \le s \le m$, as in the proof of Proposition 7.10.33. Then $\mathbb{E}_0 = \mathbb{G}$, $\mathbb{E}_m = \mathbb{E}$, $[\mathbb{E}_{s-1} : \mathbb{E}_s] = p$, and $\mathbb{E}_{s-1}^p \subseteq \mathbb{G}^p = \mathbb{F} \subseteq \mathbb{E} \subseteq \mathbb{E}_s$. We show by induction on $s$ that $\mathbb{E}_s$ is a rational field of rational rank $m$. For $s = 0$ this is Proposition 7.12.18.

Let $s \ge 1$, and assume that $\mathbb{E}_{s-1}$ is a rational field of rational rank $m$. Let $H$ be its value group. Since $\mathbb{F} \subseteq \mathbb{E}_{s-1} \subseteq \mathbb{G}$, we have $p\Gamma_{\mathbb{G}} = \Gamma_{\mathbb{F}} \subseteq H \subseteq \Gamma_{\mathbb{G}}$. If $H$ were finitely generated, then its subgroup $p\Gamma_{\mathbb{G}}$ would be finitely generated, and so would $\Gamma_{\mathbb{G}} \cong p\Gamma_{\mathbb{G}}$, and so would $\Gamma_{\mathbb{F}} \cong \Gamma_{\mathbb{G}}$. So $H$ is not finitely generated. The field $\mathbb{E}_{s-1}$ is finite over $\mathbb{G}^p$, so its $p$-degree is $p^{m+1}$ by Lemma 6.2.1, and it is of the analytic regime. Part 1 of Theorem 7.12.7, which we proved with Theorem 7.12.17, applies to $\mathbb{E}_{s-1}$ and $\mathbb{E}_s$. So $\mathbb{E}_s$ is a rational field. Its rational rank is $m$, since its value group lies between $p\Gamma_{\mathbb{G}}$ and $\Gamma_{\mathbb{G}}$.

So $\mathbb{E} = \mathbb{E}_m = \mathbb{F}(s^{1/p})$ is a rational field, and $s \in \mathcal{G}(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked inside the project by VA10b, VA10f and VA10g. VA10g checked that each field to which part 1 is applied is of the analytic regime. From A11, link L11. No outside expert has read it.

This statement is not in Lean.

#### The finitely generated case in Lean

The Lean statement `Singularity.StepByPthRootProblemFinite p m` is the statement `Singularity.StepByPthRootProblem p m` of Section 7.9, which is (UP$_m$) by `T3StepCriterion.stepByPthRootStatement_iff` (Definition 7.4.26), with one more hypothesis: the value group of the valuation is finitely generated. The theorem `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834, release 0.8.7 of the Lean package) proves this statement for every $p$ and every $m$. It has no named hypothesis, and it depends only on the axioms `propext`, `Classical.choice` and `Quot.sound`. In the language of this section it says: for each rational field $\mathbb{F}$ of rational rank $m$ with $\Gamma_{\mathbb{F}}$ finitely generated, $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$.

The proof has three steps. Let $(T, X)$ be a rational coordinate system of $\mathbb{F}$, put $R = k(T, X)$, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$.

1. The exchange step. Lemma 7.4.10, parts 1, 2 and 4, gives $g_0 \in R \setminus R^p$ and an automorphism of the valued field $\mathbb{F}$ over $k$ that maps $s$ to $g_0$. By Proposition 7.4.28, part 1, $s$ is good if and only if $g_0$ is good. This is the only step that uses the completeness of $\mathbb{F}$.
2. The density of $K$. Put $K = k(T^p, X^p, g_0)$. Since $k = k^p$, $K \subseteq \mathbb{F}^p(g_0)$. For $c \in R$ we have $c^p \in k(T^p, X^p)$, so $K$ is purely inseparable of exponent one over $k(T^p, X^p)$, and $K$ is a function field of transcendence degree $m + 1$ over $k$. Since $R$ is dense in $\mathbb{F}$ and $\nu(a^p - b^p) = p\,\nu(a - b)$, the field $R^p$ is dense in $\mathbb{F}^p$. The closure of $K$ in $\mathbb{F}$ is a subfield that contains $\mathbb{F}^p$ and $g_0$, so $K$ is dense in $\mathbb{F}^p(g_0)$. The restriction of $\nu$ to $K$ has rank one and residue field $k$, and its rational rank is $m$. Its value group is a subgroup of $\Gamma_{\mathbb{F}}$, so it is finitely generated. Here $m \ge 1$, because $\nu$ is not trivial.
3. Target T1. So $K$ satisfies the hypotheses of Target T1 (Theorem 4.1.1). The Lean lemma `T1PropertyM.exists_support_of_isValueBasis` gives $w, x_1, \dots, x_m \in K$, with $\nu(x_1), \dots, \nu(x_m)$ linearly independent over $\mathbb{Q}$, such that $K \subseteq k(x, w)^h$. By Lemma 4.5.1, $k(x, w)$ is dense in $K$. This density holds also for the values of $\mathbb{F}$, because $K$ has elements of arbitrarily large positive value. So $k(x, w)$ is dense in $\mathbb{F}^p(g_0)$, and $(w, x)$ is a rational coordinate system of $\mathbb{F}^p(g_0)$. In the Lean form, this says that $g_0$ is good. By step 1, $s$ is good.

This is the proof of Proposition 6.12.1, part 2, with Target T1 in the place of Theorem 5.1.1 and Proposition 3.50.7. The Frobenius map is an isomorphism from $R' = R(g_0^{1/p})$ onto $K = R^p(g_0)$, so step 3 is HR($R'$) carried to $K$. The proof does not use Theorem 5.1.1, H6, the route of Proposition 7.12.21, or Theorem 7.4.9 as a whole: it needs only the density of $k(x, w)$ in $K$.

For $m = 0$ and $m = 1$ the Lean statement is vacuous. For $m = 0$ the condition on the rational rank makes $\nu$ trivial. For $m = 1$ a finitely generated $\Gamma_{\mathbb{F}}$ is cyclic (Lemma 3.55.6, part 4), so $[\mathbb{F} : \mathbb{F}^p] = p$ (Lemma 6.10.3), and the analytic regime fails. For each $m \ge 2$ the statement has content: Remark 7.10.47 and Corollary 6.23.25 give rational fields of the analytic regime with value group $\mathbb{Z}^m$. The theorem does not touch the open class of Corollary 6.12.2, part 2, whose value groups are not finitely generated, and (UP$_m$) stays open for $m \ge 3$.

**Proposition 7.12.20 (the finitely generated case).** Assume that $\Gamma_{\mathbb{F}}$ is finitely generated. Then $s \in \mathcal{G}(\mathbb{F})$. Under H5, also $m \ge 2$ and $\Gamma_{\mathbb{F}} \cong \mathbb{Z}^m$.

*Proof.* The first claim is the Lean theorem `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds`, whose proof is sketched above. For the second claim, Lemma 3.55.6, part 4, gives $\Gamma_{\mathbb{F}} \cong \mathbb{Z}^m$. If $m = 1$, then $\Gamma_{\mathbb{F}} \cong \mathbb{Z}$, and by Cohen's theorem $\mathbb{F}$ is isomorphic to $k((u))$, whose $p$-degree is $p$ and not $p^2$. This is false in the analytic regime, so $m \ge 2$. $\square$

*A second proof of the first claim, under H3 and H6.* Let $(T, X)$ be a rational coordinate system of $\mathbb{F}$, and put $R = k(T, X)$. By Lemma 7.4.10, part 4, there is $g_0 \in R \setminus R^p$ such that $R' = R(g_0^{1/p})$ is in the Setting with $d(R') = m + 1$, its completion is $\mathbb{F}(g_0^{1/p})$, and $\mathbb{F}(s^{1/p})$ is isomorphic to $\mathbb{F}(g_0^{1/p})$ as a valued field over $k$. By H6, HR($R'$) holds. By Theorem 7.4.9, part 1, the completion $\mathbb{F}(g_0^{1/p})$ of $R'$ is a rational field. The isomorphism maps a rational coordinate system to a rational coordinate system, as in the proof of Theorem 7.4.9, part 2. So $\mathbb{F}(s^{1/p})$ is a rational field, and $s \in \mathcal{G}(\mathbb{F})$. $\square$

Status: the first claim is proved in Lean (tamnd/singularity-lean#834), with no named hypothesis and only the axioms `propext`, `Classical.choice` and `Quot.sound`. The referee report VL1 compared the Lean proof with the handbook statements that it uses. The second claim has a written proof under H5. The second proof of the first claim was checked inside the project by VA10b, VA10f, VA11a and VA11b. It is the proof of Proposition 6.12.1, part 2, with H6 in the place of Theorem 5.1.1 and Proposition 3.50.7, and it rests on H6, whose core has no second reading. From A11, link L12. No outside expert has read it or the Lean proof.

Lean: the first claim is `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834). The second claim is not in Lean.

**Proposition 7.12.21 (the route of Chapter 4 to H6).** Let $\mathbb{F}$, $s$ and $R'$ be as in the second proof of Proposition 7.12.20, so that $m \ge 2$. Assume Theorem 4.1.2, part 1. Then HR($R'$) holds. The proof uses also the results of the end of the route listed in Hypothesis 7.12.6.

*Proof.* Step 1 (the value group). $R'$ is a valued function field over $k$ of transcendence degree $m + 1$, of rank one, with residue field $k$, and with $d(R') = m + 1$. Its value group $\Gamma'$ satisfies $\Gamma_{\mathbb{F}} \subseteq \Gamma' \subseteq p^{-1}\Gamma_{\mathbb{F}}$, by Lemma 3.45.5, part 2, and because $p$-th powers of elements of $\mathbb{F}(s^{1/p})$ lie in $\mathbb{F}$. So $\Gamma'$ is a subgroup of $p^{-1}\Gamma_{\mathbb{F}} \cong \mathbb{Z}^m$ that contains a lattice of rank $m$, and $\Gamma' \cong \mathbb{Z}^m$.

Step 2 (a $p$-basis, and a finite distance). Proposition 3.55.7, part 2, gives a $p$-basis $(x, t)$ of $R'$ over $k$, with $x = (x_1, \dots, x_m)$, such that $\nu(x_1), \dots, \nu(x_m)$ is a $\mathbb{Z}$-basis of $\Gamma'$. Put $L = k(x)$ and $\lambda = \sup\nu(t - L)$. We show $\lambda < \infty$. Assume $\lambda = \infty$. Then $t$ lies in the completion $\hat L$ of $L$. The field $R'$ is finite and separable over $L(t)$ (Remark 4.6.8), and $\hat L$ is henselian, since it is complete of rank one. So $R' \subseteq \hat L$ by Krasner's lemma, and the completion of $R'$ is $\hat L$. Since $k$ is perfect, $x$ is a $p$-basis of $L$, so $L = L^p(x)$. The field $\hat L^p(x)$ is a finite dimensional vector space over the complete field $\hat L^p$, so it is complete and closed in $\hat L$. It contains $L$, which is dense in $\hat L$. So $\hat L^p(x) = \hat L$, and $[\hat L : \hat L^p] \le p^m$. This contradicts $d(R') = m + 1$. So $\lambda < \infty$.

Step 3 (the hypotheses of Theorem 4.1.2). The values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$, and $m \ge 2$. Since $\nu$ has rank one, $k(x)^h$ lies in the completion of $k(x)$, so $\operatorname{dist}(t, k(x)^h) = \lambda < \infty$. The field $R'$ is finite and separable over $k(x, t)$ (Remark 4.6.8). The extension $R' | k(x, t)$ is immediate: both residue fields are $k$, and the values of $x$ already generate $\Gamma'$. For the same reason $k(x)^h(t) | k(x)^h$ is immediate, since both value groups lie between $\sum_j\mathbb{Z}\nu(x_j)$ and $\Gamma'$, which are equal.

Step 4 (the core). Theorem 4.1.2, part 1, gives $V \in R'^h$, transcendental over $k(x)$, with $R'^h = k(x, V)^h$ and $\lambda_V = \operatorname{dist}(V, k(x)) < \infty$. This is the step that rests on Theorem 4.4.4 and Propositions 4.5.12, 4.5.14 and 4.6.2.

Step 5 (from $V$ to elements of $R'$; Proposition 4.6.4, paragraph (5) of the proof). Put $\zeta = (V, x_1, \dots, x_m)$. Lemma 3.52.12, with Lemma 3.52.11, gives the bounds $C_0 = \lambda_V$ and $C_j = \nu(x_j) + \lambda_V - \nu(V)$ for $1 \le j \le m$. The field $R'$ is dense in $R'^h$ (Lemma 4.5.1). So Lemma 3.45.5, part 4, gives $\zeta' \in R'^{m+1}$ with $\nu(\zeta'_l - \zeta_l) > C_l$ for each $l$. Theorem 3.52.6 gives: $\zeta'$ is algebraically independent over $k$, and $k(x', t') \subseteq R' \subseteq k(x', t')^h$, with $x' = (\zeta'_1, \dots, \zeta'_m)$ and $t' = \zeta'_0$.

Step 6 (the new $x'$ keep their values). Since $0 \in k(x)^h$, we have $\lambda_V \ge \nu(V)$. By Lemma 4.5.2 with $c = 0$ the supremum is not attained, so $\lambda_V > \nu(V)$. So $C_j - \nu(x_j) = \lambda_V - \nu(V) > 0$, and $\nu(x'_j - x_j) > C_j > \nu(x_j)$. The ultrametric inequality gives $\nu(x'_j) = \nu(x_j)$. So $\nu(x'_1), \dots, \nu(x'_m)$ are linearly independent over $\mathbb{Q}$, and $x'$, $t'$ give HR($R'$). $\square$

Status: a claim with a written proof, conditional on Theorem 4.1.2, part 1. VA11b read Steps 2, 3 and 5 in full and found them correct, with fixes: Step 2 replaces a citation of Theorem 5.8.6 and removes the case $\lambda = \infty$ of Proposition 3.55.3, and Step 6 is written out at its request. VA11a checked the argument on the value group in Step 1, and VA11b agreed with it. The referee report VA12a read Step 6 as written and found it correct. VA11b checked the statement and the use of Theorem 4.1.2, part 1, and not its proof line by line. Its verdict on the core is a gap relative to accepted mathematics, not a false step. Paragraph (5) of the proof of Proposition 4.6.4 comes before any use of Proposition 3.50.7 (Remark 4.6.5). From A11, link L12, steps 1 to 6. Theorem 7.12.7 does not use it now, since Proposition 7.12.20 is proved in Lean by another route. No outside expert has read it.

This statement is not in Lean.

### The proofs

*Proof of Theorem 7.12.7.* (1) Let $\mathbb{G}$ and $\mathbb{E}$ be as in part 1. Theorem 7.12.17 shows that $\mathbb{E}$ is rational. Its proof uses Propositions 7.12.9 to 7.12.15 and the statements of Sections 7.10 and 7.11 that they cite, and among the hypotheses only H1 to H5.

(2) Let $\mathbb{F}$ be a rational field of rational rank $m$, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. If $\Gamma_{\mathbb{F}}$ is not finitely generated, then $s \in \mathcal{G}(\mathbb{F})$ by Proposition 7.12.19, which uses only H1 to H5. If $\Gamma_{\mathbb{F}}$ is finitely generated, then $s \in \mathcal{G}(\mathbb{F})$ by Proposition 7.12.20, which is proved in Lean and uses none of the hypotheses. So $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. $\square$

*Proof of Corollary 7.12.8.* Let $D \in \operatorname{Der}_F(K)$ be nonzero. Since $[K : F] = p$ and $[K : K^p] = p^{m+1}$, we have $[F : K^p] = p^m$. Choose a $p$-basis $c'_1, \dots, c'_m$ of $F$ over $K^p$. Write $c'_i = f_i/h_i$ with $f_i, h_i \in k[X, y]$. Then $c'_ih_i^p = f_ih_i^{p-1}$ lies in $k[X, y]$ and generates the same field over $K^p$ together with the other $c'_j$. So we can assume $c'_i \in k[X, y]$, and $F = K^p(c')$.

The field $K$ is in case (A) of Proposition 7.5.19, by Proposition 7.5.22. So $\Gamma_K$ is the union of the groups $\Gamma_l$, each of which lies in $\mathbb{Q}\Gamma_0$. So $\Gamma_K$ has the rational rank $m$, and $K$ is in the Setting of Section 3.50. The family $\zeta = (y, X)$ is a $p$-basis of $K$, and the derivation $D'$ of Proposition 7.12.9, part 4, built from $c'$ with this $p$-basis, lies in $\operatorname{Der}_F(K) \setminus 0$ and has its coefficients in $k[X, y]$. The proof of Proposition 7.12.9, parts 3 and 4, uses only these facts. Let $C$ be the largest $y$-degree of these coefficients. Proposition 7.12.10 holds with the same proof.

Define the chart as in Definition 7.12.11, but leave the vectors $a_0(X_j)$ and $a_0(y)$ out of $W$. They serve only to get $k[\zeta] \subseteq R$, and Lemma 7.5.26 needs $w \ge 0$ on $W$, which fails for them if $\nu(X_j)$ or $\nu(y)$ is negative. The other vectors of $W$ have $w \ge 0$. With this set, the proofs of Theorem 7.11.103, the claim on good rings in part 1 and part 2, go through without change: they use Proposition 7.5.27, Lemma 7.5.28 and Lemma 7.5.26, part 3, and the elements of $Z$ lie in $L_0[y]$ and have degree less than $d_{i+1}$. So $R$ is a good ring of $K$, and Proposition 7.12.12, parts 2 and 3, hold. Lemma 7.12.13 holds with the same proof, with Lemma 6.7.3, part 1, in the place of Lemma 7.11.93, part 3. That is, for a unit $v$ of $R$, $D(v) = \partial_t(v)D(t) + \sum_jx_j\partial_{x_j}(v) \cdot D(x_j)/x_j$ with $\partial_t(v)$ and $x_j\partial_{x_j}(v)$ in $R$. Lemma 7.12.14 holds with the same proof. So $J_R(D') = x^\delta R$, and $D'' = x^{-\delta}D'$ has $J_R(D'') = R$. Since $D = fD''$ for some $f \in K^\times$, $J_R(D) = fR$ is principal.

Theorem 6.7.4, with $F' = K$, the subfield $F$, the good ring $R$ and the derivation $D''$, gives HR($F$). $\square$

**Remark 7.12.22 (why the split is by finite generation).** The note A10 split part 2 by the open class of Corollary 6.12.2, and sent the fields outside the open class to Proposition 6.12.1, part 2. VA10f showed that this split is wrong for the route. Take $m = 1$, $p = 3$ and a rational field with $\Gamma = \mathbb{Z}[1/2]$. Then $\dim_{\mathbb{F}_3}\Gamma/3\Gamma = 1 = m$, so the field is outside the open class, but $\Gamma$ is not finitely generated. Here the field goes to Proposition 7.12.19. For a field of the open class, $\Gamma$ is not finitely generated (Corollary 6.12.2, part 2), so Propositions 7.12.18 and 7.12.19 alone give $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ there, under H1 to H5. Proposition 7.12.19 also covers the fields of the analytic regime with $\Gamma$ not finitely generated and $\dim\Gamma/p\Gamma = m$. Only the fields with $\Gamma$ finitely generated are left, and they exist only for $m \ge 2$ (Proposition 7.12.20). For them Proposition 7.12.20 is proved in Lean. So for $m = 1$ the theorem uses H1 to H5 for all fields. This is consistent with Theorem 7.7.15, which gives (UP$_1$) under the readings (G1) to (G4). We do not claim that this section removes (G1) to (G4) from (UP$_1$), since H1 to H5 had no outside reading either.

**Remark 7.12.23 (where kernel K1 enters, and the literature).** For $m = 3$ the field $R'$ of H6 lies in the cell of kernel K1: it has transcendence degree $4$, rank one, residue field $k$ and $\Gamma \cong \mathbb{Z}^3$, and it is not in the complete case, by Step 2 of the proof of Proposition 7.12.21. In the first version of the route, kernel K1 entered at H6 and nowhere else. The Lean proof of Proposition 7.12.20 does not use H6: it applies Target T1, in Lean, to the Frobenius image $K$ of $R'$. But the handbook states K1 as Conjecture 2.7.10, a statement of local uniformization, and H6 asks for HR($R'$), which is stronger. VA11b knows no argument from local uniformization of $R'$ to HR($R'$), and [KK09] Theorem 1.6 does not give one. So Conjecture 2.7.10 as stated would not be enough for H6. H6 is the HR form of K1, which is what Chapter 4 proves (Theorem 4.1.2, part 1, with paragraph (5) of the proof of Proposition 4.6.4). For $m \ge 4$ the same holds for the analogue of K1 in transcendence degree $m + 1$ (Theorem 4.1.3).

For $m = 2$ the case $\Gamma \cong \mathbb{Z}^2$ is known through project results that rest on published theorems: Theorem 3.48.7, which uses [CP19] Theorem 1.1 and [CJS20] Corollary 0.4, gives M, and Proposition 3.50.7 gives HR. For $m \ge 3$ the case $\Gamma \cong \mathbb{Z}^m$ is not in the literature, as far as VA11b found. [KK05], [KK09] Theorems 1.1, 1.2, 1.5 and 1.6, the inseparable local uniformization of [Tem13], Theorem 1.4 of Kuhlmann's paper "Elimination of ramification II" and the papers of Cutkosky do not cover $R'$. The search was not exhaustive.

**Remark 7.12.24 (Lean).** Among the inputs of Theorem 7.12.7, Theorem 7.4.5 and Lemma 7.4.10, parts 1 to 4, are proved in Lean (tamnd/singularity-lean#775, tamnd/singularity-lean#778). Proposition 7.12.20, the finitely generated case, is proved in Lean by `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834). Its proof uses the Lean lemma `exists_support_of_isValueBasis` in `Singularity/Valuation/T1PropertyM.lean`, which concludes `HasRationalHenselianSubfield`, the Lean form of HR, for fields of transcendence degree $r + 1$, rank one, residue field $k$ and finitely generated value group of rational rank $r$. The Lean build of the module passed, and `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`. Theorem 7.4.9 is proved in Lean as well (tamnd/singularity-lean#799). Proposition 6.12.1, part 1, is in Lean, and part 2 is in Lean when $\Gamma$ is finitely generated. The Lean plan for the class that is not finitely generated is box B9.6 of tamnd/singularity-lean#673, with the boxes D1 to D12. The checklist of that issue is the source of truth for the state of the boxes. Boxes D1 to D6, D9 and D11 are done in Lean, and D2 and D9 are complete. D1, the modules $J_R(D)$ and $\Lambda_D$ for an abstract ring, is tamnd/singularity-lean#829. D2, Lemma 6.7.1 and the steps of Theorem 6.7.4 that H2 uses, is tamnd/singularity-lean#852, tamnd/singularity-lean#869 and tamnd/singularity-lean#888. D3, the minor derivation $D'$ of link L2, is tamnd/singularity-lean#854. D4, the admissible sequences of Definition 7.5.15 and Lemmas 7.5.16 to 7.5.18, is tamnd/singularity-lean#841. D5, Lemma 7.5.21 and Proposition 7.5.22, parts 1 and 2, is tamnd/singularity-lean#850. D9, the polynomial line of link L1 (Propositions 7.11.3 and 7.11.4, Theorem 7.11.5 without statement (i), and Lemma 6.12.3, part 1), is tamnd/singularity-lean#855, tamnd/singularity-lean#883, tamnd/singularity-lean#894, tamnd/singularity-lean#904 and tamnd/singularity-lean#909. D11, the chain of link L11, is tamnd/singularity-lean#846. Link L3 needs Lemma 7.5.20, and tamnd/singularity-lean#881 proves it in rank one (`Singularity.T3RFKeyChain.exists_isCaseA_coeff_mem`). The valuation of the route has rank one, so the route needs only this case. D6, the toric chart of Proposition 7.5.27, is tamnd/singularity-lean#840, tamnd/singularity-lean#860 and tamnd/singularity-lean#937. The last one, `Singularity.T3ToricChartData.exists_isToricChartData` in `Singularity/Valuation/T3ToricChartData.lean`, is the link to the admissible sequences of D4. It follows Lemmas 7.5.24 and 7.5.26 and the proof of Proposition 7.5.27 for the data (D1). Lemma 7.5.20 enters there as the hypothesis that the coefficients of the $Q_j$ and of $\psi$ lie in $L_0$. Boxes D7, D8, D10 and D12 are open. D7 is the chart adapted to $D'$, D8 is the step from a good ring to HR, D10 is the Frobenius field of link L10, and D12 is the assembly. The only named hypothesis on the route so far is `Singularity.T3CaseAInfinite.LimitStepFacts`, which states the results of [Kuh10], [Nar21] and [NN] that Lemma 7.5.21 quotes. It is a hypothesis of the theorems, not an axiom. Statement (i) of Theorem 7.11.5 (A7, Corollary A7.7) in the frame $\zeta$ is the conjecture (J$_m$), Conjecture 7.10.37. tamnd/singularity-lean#909 proves that (i) is equivalent to (ii), but it does not prove (i). The route does not use (i), because it gets a principal $J$ only in the chart adapted to $D'$ (Proposition 7.12.12, part 3). Example 7.12.25 shows that $J$ need not be principal in a chart that is not adapted. So (UP$_m$) for $m \ge 3$ with a value group that is not finitely generated is not proved, in Lean or on paper outside this conditional route. A Lean proof of Propositions 7.12.12 to 7.12.15 would check the choice of the chart without any reader. It needs boxes D6 and D7, and D7 is open.

### Examples

**Example 7.12.25 (a chart that is not adapted, $m = 2$, $p = 3$).** Take the field of Example 7.11.104: $p = 3$, $K = k(X_1, X_2, T)$ with $X_1 = s$, $X_2 = s^{\sqrt 2}$ and $T = y = \sum_{i \ge 1}s^{1 - 2^{-i}}$ in a field of generalized power series, $c'_1 = X_2$ and $c'_2 = X_1^2y + X_2y$. Then $D' = X_1y\,\partial_y + (X_1^2 + X_2)\,\partial_{X_1}$ and $C = 1$. At the level $2$, with $d_2 = 2 > C$, there is a toric chart $R$ with $k[\zeta]_{(\zeta)} \subseteq R$ in which $J_R(D')$ is not principal. In the chart adapted to $D'$ at the same level, $J$ is principal.

*Proof.* Use the coordinates $e_1, e_2, e_3, e_4$ of $\mathbb{Z}^4$ for $X_1, X_2, Q_1, Q_2$, with $Q_1 = y$ and $Q_2 = y^2 - X_1$, so that $w = (1, \sqrt 2, 1/2, 5/4)$. Here $M_1 = X_1$, $M_2 = X_1^2y$, $Q_2 = Q_1^2 - M_1$ and $Q_3 = Q_2^2 - M_2$ (Example 7.11.104), so $H_1 = H_{Q_3} = 0$ and $S_{\mathrm{rel}} = \{e_4 - e_1\}$. The kernel of $w$ has the basis $r_1 = 2e_3 - e_1$ and $r_2 = 2e_4 - 2e_1 - e_3$. Take $W = S_{\mathrm{rel}} \cup \{e_1, e_2, e_3, e_4\}$, $\beta_1 = e_4 - e_1$ and $\beta_2 = e_2$. Then $e_1 = 4\beta_1 - r_1 - 2r_2$, $e_3 = 2\beta_1 - r_2$ and $e_4 = 5\beta_1 - r_1 - 2r_2$. So $\beta_1, \beta_2, r_1, r_2$ is a basis of $\mathbb{Z}^4$, $w(\beta_1) = 1/4$ and $w(\beta_2) = \sqrt 2$ are positive, and $b(e_4 - e_1) = (1, 0)$, $b(e_1) = (4, 0)$, $b(e_2) = (0, 1)$, $b(e_3) = (2, 0)$ and $b(e_4) = (5, 0)$ are $\ge 0$. VA10g checked that these choices satisfy Lemma 7.5.26. So Proposition 7.5.27 gives a toric chart $R$ at the level $2$ with $x_1 = Q_2/X_1$ and $x_2 = X_2$, and $X_1, X_2, y \in R$. By Proposition 7.5.27, part 3, $X_1 = x_1^4v_1$ and $Q_2 = x_1^5v_2$ with $v_1, v_2 \in R^\times$.

In characteristic $3$ we have $D'(X_1)/X_1 = (X_1^2 + X_2)/X_1$, $D'(X_2)/X_2 = 0$, $D'(y)/y = X_1$ and $D'(Q_2) = 2X_1Q_2 + X_1^2 + 2X_2$ (Example 7.11.104). So $D'(Q_2)/Q_2 = 2X_1 + (X_1^2 - X_2)/Q_2$. Multiply the generators of $\Lambda = \Lambda_{D'}$ by $f = x_1^5v_1v_2$. We get the generators
$$x_1v_2(x_1^8v_1^2 + x_2), \qquad x_1^9v_1^2v_2, \qquad v_1(2x_1^9v_1v_2 + x_1^8v_1^2 - x_2)$$
of $f\Lambda$. Assume that $f\Lambda = hR$. The ring $R$ is regular, so it is factorial, and $x_1$ is a prime element. Since $h$ divides $x_1^9v_1^2v_2$, $h = x_1^au$ with $u \in R^\times$. Since $h$ divides the third generator, whose image in $R/x_1R$ is $-v_1x_2 \ne 0$, we get $a = 0$. Then $f\Lambda = R$. But all three generators lie in the maximal ideal of $R$. This is a contradiction. So $\Lambda$ is not principal, and $J_R(D') = \Lambda$ by Lemma 7.12.13.

In this chart, $X_1^2 + X_2 = x_1^8v_1^2 + x_2$ is not a monomial times a unit: the vector $2e_1 - e_2$ of $\operatorname{Dif}(X_1^2 + X_2)$ has $b(2e_1 - e_2) = (8, -1)$, which is not $\ge 0$. The chart adapted to $D'$ puts $\operatorname{Dif}(X_1^2 + X_2)$ into $W$, and Example 7.11.104 shows with Theorem 7.11.103 that $J$ is principal in it. $\square$

Status: a computation with a written proof. The chart and the generators are from VA10g, computation C1, which also certified the failure with exact arithmetic modulo $3$. We checked by hand the basis, the vectors $b$, the generators of $\Lambda$ and the argument of factoriality. VA10g found that the adapted chart has $x_1 = X_1y/X_2$ and $x_2 = X_2/Q_2$, of values $3/2 - \sqrt 2$ and $\sqrt 2 - 5/4$, and $J = x_2R$. It also found a family of charts chosen without $D'$ in which $J$ is not principal at the levels $2$ and $3$, with $X_1^2 + X_2 = x_1^{2^{n+1}}u + x_2$ at each level. We did not check these two computations by hand. No outside expert has read it.

This statement is not in Lean.

Example 7.12.25 refutes the form "every toric chart at a level $i$ with $d_i > C$" of the note A10. It does not refute Theorem 7.11.103 or Corollary 7.12.16, whose chart is built from $D'$.

**Example 7.12.26 (a fixed ring).** Let $m = 1$, let $p$ be odd, and let $S = k[x_1, t]_{(x_1, t)}$ in $K = k(x_1, t)$. Put $D = t\,x_1\partial_{x_1} + x_1^2\partial_t$ and $c = t^2 - x_1^2$. Then $D(c) = 0$, $D \in \operatorname{Der}_{K^p(c)}(K) \setminus 0$, and $J_S(D) = (t, x_1^2)S$, which is not principal.

*Proof.* $D(c) = 2t \cdot x_1^2 - 2x_1 \cdot tx_1 = 0$. Since $p$ is odd, $c \notin K^p$, so $[K : K^p(c)] = p$, and $D \ne 0$ lies in the line $\operatorname{Der}_{K^p(c)}(K)$. The generators of $J_S(D)$ are $D(t) = x_1^2$ and $D(x_1)/x_1 = t$. Let $I = (t, x_1^2)S$ and let $\mathfrak{m} = (x_1, t)S$. Then $\mathfrak{m}I = (x_1t, t^2, x_1^3, x_1^2t)S$, and the images of $t$ and $x_1^2$ in $I/\mathfrak{m}I$ are linearly independent over $k$. By Nakayama's lemma $I$ needs two generators. $\square$

Status: a computation with a written proof. From VA10e. VA10g pointed out that it does not contradict Theorem 7.11.103 or Lemma 7.12.14, because $S$ is fixed before $D$ and is not built from $D$. No outside expert has read it.

This statement is not in Lean.

The same shape occurs in the toric charts of Example 7.12.27. VA10g took the derivation $D_2 = Xy^4(tx\,\partial_x + 2x^2\partial_t)$, written in the chart at the level $1$ with $x = X/y$ and $t = y^2/X - 1$. It kills $c' = (t^2 + x^2)(Xy)^3$, and $C = 7$. In the chart at the level $1$, $J = (t, x^2)$ is not principal. In the charts at the levels $2$, $3$ and $4$ it is principal. So the chart that works depends on the derivation. For a fixed derivation each level $i$ with $d_i > C$ works (Corollary 7.12.16).

**Example 7.12.27 (a defect step for $m = 1$, $p = 3$).** Let $p = 3$ and $K = k(X, y)$, with the valuation from the embedding $X = s$ and $y = \sum_{i \ge 1}s^{1 - 2^{-i}}$ into a field of generalized power series. Let $c = Xy^2 + X^2$ and $F = K^3(c)$. Then $\Gamma_K = \mathbb{Z}[1/2]$, so Corollary 7.12.8 applies to $F$. In the toric chart at the level $3$, $J = xR$, Case 1 of Theorem 6.7.4 applies, and $K | F$ is immediate of degree $3$.

*Proof.* The value group. We have $\nu(y - \sum_{i < n}X^{1 - 2^{-i}}) = 1 - 2^{-n}$, so $2^{-n} \in \Gamma_K$ for each $n$. All exponents of the series lie in $\mathbb{Z}[1/2]$, so $\Gamma_K = \mathbb{Z}[1/2]$, which is not finitely generated. If $y$ were algebraic over $k(X)$, then $\Gamma_K$ would contain $\mathbb{Z}$ with finite index and would be finitely generated. So $y$ is transcendental, and $K$ is in Setting RF with $u = X$.

The line. For $m = 1$ the matrix $M$ is the row $(\partial_yc, \partial_Xc) = (2Xy, y^2 + 2X)$. So $D' = (y^2 - X)\,\partial_y + Xy\,\partial_X$ in characteristic $3$, and $D'(c) = Xy(y^2 + 2X) + 2Xy(y^2 - X) = 3Xy^3 = 0$. The largest $y$-degree of a coefficient is $C = 2$. At the good ring $S_0 = k[y, X]_{(y, X)}$ with parameters $(X, y)$, the generators of $J_{S_0}(D')$ are $D'(y) = y^2 - X$ and $D'(X)/X = y$. So $J_{S_0}(D') = (y, X)S_0$, which is not principal.

The key polynomials. As in Example 7.11.104, with $X$ in the place of $X_1$, we have $Q_1 = y$, $Q_2 = y^2 - X$, $Q_3 = Q_2^2 - X^2y = y^4 + Xy^2 + X^2 - X^2y$, and $Q_4 = Q_3^2 - 2X^4Q_2$ of degree $8$, with the values $1/2$, $5/4$, $21/8$ and $85/16$, and $M_1 = X$, $M_2 = X^2y$, $M_3 = X^4Q_2$. Here $d_3 = 4 > C$, so we take the level $3$.

The chart. For $m = 1$ the set $W$ does not matter, since $b(a) = w(a)/w(\beta)$ is $\ge 0$ exactly when $w(a) \ge 0$. The chart at the level $3$ has the parameters $x = Q_3/Q_2^2$, of value $1/8$, which generates $\Gamma_3 = \frac18\mathbb{Z}$, and $t = Q_4/M_3$, of value $1/16$. The logarithmic derivatives $D'(X)/X = y$, $D'(Q_1)/Q_1 = Q_2/Q_1$ and $D'(Q_2)/Q_2 = 2y^3/Q_2$ have the values $1/2$, $3/4$ and $1/4$, and $D'(Q_3)/Q_3$ has the value $1/8$. So $\Lambda = xR$. Since $H_3 = 0$, $t = z_3 - 2$ with $z_3 = Q_3^2/(X^4Q_2)$, and $D'(t) = z_3(2\lambda_3 - 4\mu - \lambda_2)$ with $\mu = D'(X)/X$ and $\lambda_k = D'(Q_k)/Q_k$. This lies in $\Lambda$, as Lemma 7.12.13 says. Its value is $1/8$, so $D'(t)$ is $x$ times a unit, and it generates $J_R(D') = xR$.

The step. Case 1 of Theorem 6.7.4 applies to $D'$. So $S = R \cap F$ is a good ring of $F$ with parameters $(x', t^3)$, where $x' = xw$ with $w \in R^\times$, and $R = S \oplus St \oplus St^2$. Since $\nu(x') = 1/8 \in \Gamma_F$ and $3\Gamma_K \subseteq \Gamma_F \subseteq \Gamma_K$ with $(\Gamma_K : 3\Gamma_K) = 3$, and $1/8 \notin 3\Gamma_K$, we get $\Gamma_F = \Gamma_K$. Both residue fields are $k$. So $K | F$ is immediate of degree $3$. $\square$

Status: a computation with a written proof. The key polynomials, the values at the levels $3$ and $4$ and the value of $D'(t)$ are from VA10d, which computed them with exact arithmetic modulo $3$, and VA10g computed $J$ again at the levels $1$ to $4$. We checked by hand $D'$, $D'(c) = 0$, $J_{S_0}(D')$, $Q_3$, the first three logarithmic derivatives and the value group of $F$. No outside expert has read it.

This statement is not in Lean.

This is the immediate case that Section 6.7 calls open, and Theorem 6.7.4 handles it here. HR($F$) is known in this example by other means, since $m = 1$ (Theorem 3.48.7 and Proposition 3.50.7). So the example tests consistency, and it cannot refute anything. VA10g found $J$ principal already at the levels $1$ and $2$, where $d_i \le C$. So the condition $d_i > C$ is sufficient and not necessary. At the level $4$ the least value of a logarithmic derivative is $1/16$, and in general it is $2^{-i}$ at the level $i$. It tends to $0$, which is the mark of the defect, and still $J$ is principal at each level. The output $u = x'$, $v = t^3$ has the stable form of Cutkosky for defect extensions with $d = p$, and not the strongly monomial form. So the example does not claim a strong monomialization of a defect extension, and it does not conflict with [Cut15].

**Remark 7.12.28 (other tests).** These tests check consistency. They are not evidence for $m \ge 3$, since (UP$_1$) and (UP$_2$) are known (Theorem 7.7.15, Corollary 7.7.21).

1. In Example 7.11.104 the log-minor ideal in the frame $\zeta$ is $X_2(X_1^2T, X_1^2 + X_2)$, which is not principal. In the adapted chart at the level $2$, $J = x_2R$, and in the chart of Example 7.12.25 $J$ is not principal. So the chart does real work, and it must be the adapted one. At the level $4$ the module $\Lambda$ is fractional, which is why Proposition 7.12.15 rescales.
2. VA10a ran random tests for $m = 1$ and $m = 2$ over $\mathbb{F}_3$, also for derivations that are not $p$-closed, and VA10b checked $10778$ levels on a field of the type of Example 7.11.104. No test found a level with $d_i > C$ at which the adapted chart failed. A computation at high precision is evidence, not a proof. The proof is Corollary 7.12.16.
3. For a derivation that is not $p$-closed, $J$ is still principal in the adapted chart, but Theorem 6.7.4 does not apply. Its kernel has index at least $p^2$, and Step 1 of each case of Theorem 6.7.4 blocks a false conclusion (VA10d).
4. In the field of Corollary 6.10.17, $g_1 = 0$ at each level (VA10b), so Theorem 7.11.103 alone gives a principal $J$. Its version for $m = 3$, after Corollary 6.12.2, is in the open class. Theorem 7.12.7 then gives the steps of index $p$ over that field, under H1 to H5. Nobody has checked this consequence on its own.

### Exercises

1. Show that a derivation of $K = k(\zeta)$ that kills a $p$-basis of $K$ is $0$. Hint: each derivation kills $K^p$, and $K = K^p[\zeta]$.
2. Let $\Gamma$ be a subgroup of $\mathbb{R}$ that is not finitely generated, and let $p\Gamma \subseteq H \subseteq \Gamma$. Show that $H$ is not finitely generated. Hint: subgroups of finitely generated abelian groups are finitely generated, and $\Gamma \cong p\Gamma$.
3. In Example 7.12.25, check that $e_1 = 4\beta_1 - r_1 - 2r_2$ and $e_3 = 2\beta_1 - r_2$, and compute $b(e_1)$, $b(e_3)$ and $b(e_4)$. Hint: $r_1 = 2e_3 - e_1$ and $r_2 = 2e_4 - 2e_1 - e_3$.
4. In Example 7.12.25, show that $b(2e_1 - e_2) = (8, -1)$, and deduce that $X_1^2 + X_2$ is not a monomial in $x$ times a unit of $R$. Hint: $X_1^2 + X_2 = x_1^8v_1^2 + x_2$, and neither monomial divides the other.
5. In Example 7.12.27, show that $D'(Q_2) = 2y^3$, and find the value of $D'(Q_2)/Q_2$. Hint: $D'(Q_2) = 2yD'(y) - D'(X)$ and $3 = 0$.
6. Show that no rational field of rational rank $1$ has a finitely generated value group. Hint: Cohen's theorem, and the $p$-degree of $k((u))$.
7. Let $m = 1$. Show that for a toric chart at the level $n$ the condition $b(a) \ge 0$ is the same as $w(a) \ge 0$, so that the chart does not depend on $W$. Hint: here $b(a)$ is one integer with $b(a)w(\beta_1) = w(a)$.
8. In Example 7.12.26, show that $(t, x_1^2)S$ is principal after the quadratic transform $t = x_1t_1$. Hint: then $(t, x_1^2) = x_1(t_1, x_1)$, and look at the generators again in the new ring.

### What this section does not prove

- It does not prove (UP$_m$) for any $m \ge 3$. Theorem 7.12.7 is a conditional theorem: it reduces (UP$_m$) to H1 to H5, and it does not prove them. The case of a finitely generated value group is proved in Lean, and the class with a value group that is not finitely generated stays open for $m \ge 3$. For that class, (UP$_m$) with $m \ge 3$ is not proved in Lean, and it is not proved on paper outside this conditional route. The Lean boxes D6, D7, D8, D10 and D12 of the route are open (Remark 7.12.24).
- It does not give an outside reading of H1 to H5 or of H6. The core of H6, Theorem 4.4.4 and Propositions 4.5.12, 4.5.14 and 4.6.2, has no second reading.
- It does not check the quoted literature: [Kuh10], [Nar21], [NN] and the sources of H6. It does not fix the two citations of Hypothesis 7.12.1 in Section 7.5.
- It does not answer Question 6.7.11 for a general $F'$ in the Setting. Corollary 7.12.8 treats only $F' = K$ rational in case (A), under H1 and H2.
- It does not prove Conjecture 7.11.105 in case (b).
- It does not test the route on a step whose smaller field is known not to be rational. VA10c asked for such a test, to see which hypothesis the route really uses, and nobody did it.

### Status

- Theorem 7.12.7 and Corollary 7.12.8 are conditional theorems. (UP$_m$) is not proved here. The theorem holds if H1 to H5 hold, and the corollary holds if H1 and H2 hold. The theorem needs H1 to H5 only for the fields whose value group is not finitely generated.
- Hypotheses 7.12.1 to 7.12.6 name handbook results with written proofs, checked only inside the project. Theorem 7.12.7 does not assume H6. The core of H6 (Theorem 4.4.4 and Propositions 4.5.12, 4.5.14 and 4.6.2) has no second reading.
- Definition 7.12.11 is a definition. Propositions 7.12.9 to 7.12.21, Lemmas 7.12.13 and 7.12.14, Corollary 7.12.16 and Theorem 7.12.17 are claims with written proofs, each checked inside the project by at least one referee, with the fixes of the referees applied. The first claim of Proposition 7.12.20 is also proved in Lean. Proposition 7.12.21 is conditional on Theorem 4.1.2, part 1. The change of the set $W$ in the proof of Corollary 7.12.8 is ours, and the referee report VA12a checked it and found it correct.
- Examples 7.12.25 to 7.12.27 are computations with written proofs. Their status lines say which parts we checked by hand. Remarks 7.12.22 to 7.12.24 and 7.12.28 record the checks and the tests.
- No outside expert has read this section or any statement of the route.
- In Lean, Theorem 7.4.5 and Lemma 7.4.10, parts 1 to 4, are proved (tamnd/singularity-lean#775, tamnd/singularity-lean#778), and so is the first claim of Proposition 7.12.20, the finitely generated case (tamnd/singularity-lean#834). No other statement of this section is in Lean. The Lean plan for the class that is not finitely generated is box B9.6 of tamnd/singularity-lean#673, with the boxes D1 to D12. Boxes D1 to D6, D9 and D11 are done, and D2 and D9 are complete. Box D6 has the link from the admissible sequences to the toric chart (tamnd/singularity-lean#937). Boxes D7, D8, D10 and D12 are open. The only named hypothesis on the route so far is `LimitStepFacts` ([Kuh10], [Nar21], [NN]). Remark 7.12.24 gives the pull requests.

### Notes and references

The source of this section is the research note A11, revision 4, with the referee reports VA10a to VA10g on the note A10 and VA11a and VA11b on the note A11. VA10a found Lemma 7.12.13 and asked for the rescaling. VA10b checked the chain link by link. VA10c checked the case (a) charts and the citations of Section 7.5. VA10d tested the route for false consequences and computed Example 7.12.27. VA10e checked Theorem 6.7.4 and gave Example 7.12.26. VA10f checked the split, Theorem 7.4.9 and the Frobenius map. VA10g settled the choice of the chart and gave Example 7.12.25. VA11a traced the finitely generated case and gave the proof of Lemma 7.12.14. VA11b checked the route of Chapter 4 to H6. The note L1 gives the Lean proof of the finitely generated case, and the referee report VL1 compared it with the handbook. The note A10 and its errors are not used: its statement on every toric chart is false (Example 7.12.25), and its split by the open class is replaced by the split of Remark 7.12.22. The route continues Sections 7.10 and 7.11, in particular Lemma 7.11.93 and Theorem 7.11.103. Three works are cited in the text and are not in the map of papers: E. Nart, MacLane-Vaquié chains of valuations on a polynomial ring, Pacific J. Math. 311 (2021), arXiv 1911.01714 ([Nar21], read in the arXiv version 4); E. Nart and J. Novacoski, The defect formula, arXiv 2207.11119 ([NN], read in version 1); and F.-V. Kuhlmann and A. Vlahu ([KV], Theorem 14.5, a published analogue of Proposition 4.6.2 without the distance formula). Kuhlmann's papers "The defect" (arXiv 1004.2135) and "Elimination of ramification II" (arXiv 1701.05508) are cited as the handbook cites them.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Lemma 7.5.14, part 1, in H1 and H6.
- [San17] J.-C. San Saturnino, Defect of an extension, key polynomials and local uniformization, J. Algebra 481 (2017), 91-119. Used: Proposition 5.1 and Section 6 as an independent confirmation of Lemma 7.5.21 and Theorem 7.5.30, read in VA10c. No proof here depends on it.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: in Remark 7.12.23, as a work that does not cover $R'$.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: in Remark 7.12.23, Theorems 1.1, 1.2, 1.5 and 1.6, which do not cover $R'$ and do not give HR from local uniformization.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: in Remark 7.12.23, as a work that does not cover $R'$.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Used: Theorem 3, inside Theorem 4.4.4 and Volume 5, Corollary 4.5.6, in H6. Not compared with the source in this series.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: inside Theorem 4.4.4 and Proposition 4.5.14, in H6. Not compared with the source in this series.
- [Cut15] S. D. Cutkosky, Counterexamples to local monomialization in positive characteristic, Math. Ann. 362 (2015), 321-334, arXiv 1404.7459. Used: for context after Example 7.12.27. No proof here depends on it.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Theorem 1.1, through Theorem 3.48.7, in Remark 7.12.23 for $m = 2$.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: Corollary 0.4, through Theorem 3.48.7, in Remark 7.12.23 for $m = 2$.
