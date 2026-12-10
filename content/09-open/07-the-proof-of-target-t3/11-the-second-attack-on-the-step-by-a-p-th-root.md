---
title: The second attack on the step by a p-th root
nodes: []
sources: [HP19b, HP19a, Cut15, CP09, CP19, CJS20, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The second attack on the step by a $p$-th root

Section 7.10 gave reductions of (UP$_m$), the step by a $p$-th root, for $m \ge 3$. This section gives the results of a third research round on the same question. (UP$_m$) for $m \ge 3$ was still open when this section was written, and Section 7.14 later proves it (Theorem 7.14.1, part 2). This section does not prove it, for any $m \ge 3$, and it does not prove (UP) for any field of the open class that Chapter 6 did not already settle. What the section gives is equivalences, partial results, conjectures and counterexamples to one earlier conjecture.

The round had ten research notes. We use nine of them, which we call A1 to A9. Each of these nine notes had one referee who did not write it, and who read each proof step and each citation. The note A10 has no referee report yet, and we do not use it. We use only the results that the referee marked as verified, or as verified with fixes. Each fix is applied in the text below. A result that the referee marked as false, or as a gap, does not appear as a result. Where a result of a note restates an item of this handbook, we say so and cite the item. A conjecture of a note appears here as a Conjecture, and a heuristic appears as a Remark. Each new statement with a proof has the status line "a claim with a written proof, checked by one referee".

The section has nine parts.

1. The descent criterion and the set $\mathcal{A}$ (A4, A7). We show that a principal log module in some chart is the same as membership in $\mathcal{A}$, that (J$_m$) is the same as $\mathcal{A} = \mathbb{F} \setminus \mathbb{F}^p$ in rank $m$, and that it is enough to treat lines given by polynomials in one fixed chart.
2. The straightening of a $p$-closed line (A1). We study the module $J$ under the moves of a chart, we prove (J$_1$) under (G1) to (G4), and we state the straightening conjecture and its obstruction.
3. The hypersurface view (A2, A6). We study good regular local rings along $\nu$, a pointwise monomial form, and chains of Perron steps with the invariant $\sigma$.
4. The norm view (A3). We separate an orthogonal basis of $\Omega_{\mathbb{F}}$ from an orthogonal $p$-basis, we give a pivot criterion, and we show that the first form of a conjecture of A3 is false.
5. The split by value group (A5). We split the open class into three cases and reduce the first case to a statement (T$_m$) on ties.
6. The tie elements (A7, A8). We show that the named tie elements of Chapter 6 are members of systems.
7. The uncovered set (A8). We study the set of the elements that have a tie in every splitting, and for one test field of rational rank $2$ we reduce its emptiness to a sharp alternative.
8. Principalization of the log minors (A9). We show that algebraic charts suffice for polynomial lines, we treat log-nilpotent points, and we state a sufficient condition for (J$_m$).
9. What remains. We list the conjectures that would close (UP$_m$).

This section is the third research round on item C6 of the checklist of tamnd/singularity-handbook#715.

### Setting and notation

We use the Setting and notation of Section 7.6 and of Section 7.10. So $k$ is an algebraically closed field of characteristic $p > 0$, and $\mathbb{F}$ is a rational complete field of rational rank $m \ge 1$ of the analytic regime, with value group $\Gamma$. A *system* is a rational coordinate system $\zeta = (\zeta_0, \dots, \zeta_m) = (T, X_1, \dots, X_m)$ (Definition 6.11.7), with $\tau_l = \nu(\zeta_l)$ and $\delta_l = \operatorname{dist}(\zeta_l)$. Only the values of the $X$-slots must be linearly independent over $\mathbb{Q}$. The set of good elements is $\mathcal{G}(\mathbb{F})$, written $\mathcal{S}$ in Chapter 6. A system is *positive* if all $\tau_l > 0$, and then $A = k[[\zeta]] \subseteq \mathbb{F}$ by Lemma 6.12.3. We write $\mathfrak{m}_A$ for its maximal ideal.

For a field $\mathbb{E}$ with $\mathbb{G}^p \subseteq \mathbb{E} \subseteq \mathbb{G}$ and $[\mathbb{G} : \mathbb{E}] = p$ we call the pair $(\mathbb{G}, \mathbb{E})$ a *step of index $p$*, and we put $\ell = \operatorname{Der}_{\mathbb{E}}(\mathbb{G})$, the *line* of the step. The derivations $\partial_0, \dots, \partial_m$ of a system are those of Lemma 7.10.30, and the module $J_A(D)$ is that of Definition 7.10.34. The set $\mathcal{A}(\mathbb{F})$ is that of Corollary 7.10.32: the set of $c \in \mathbb{F} \setminus \mathbb{F}^p$ with $\mathbb{F}^p(c) = \mathbb{F}^p(\zeta_j)$ for a system $\zeta$ and a slot $j$. A member of a system is not in $\mathbb{F}^p$, since a system is a $p$-basis (Lemma 6.11.9, part 1). So (NF) for $c$ (Definition 6.26.15) is the same as $c \in \mathcal{A}$, by (P5). Conjecture (J$_m$) is Conjecture 7.10.37, and (D$_m$) is the statement of Proposition 7.10.33. We write $\mathcal{A}_m$ for the statement "$\mathcal{A}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each rational $\mathbb{F}$ of rational rank $m$ of the analytic regime", and $\mathcal{A}{=}\mathcal{G}_m$ for Conjecture 7.10.38 restricted to rank $m$.

The readings (G1) to (G4) of Giraud's normal forms are those of Section 6.13 and Remark 7.7.10. A result that uses them says so in its status line.

### The descent criterion and the set $\mathcal{A}$

Theorem 7.10.35 gives one direction: a principal module $J$ in some chart makes the smaller field of the step rational. Here we prove the converse, and we see that (J$_m$) is a statement on $\mathcal{A}$.

#### The pair form of (J$_m$)

**Theorem 7.11.1 (the pair form of (J$_m$)).** Let $\mathbb{G}$ be rational of the analytic regime, let $(\mathbb{G}, \mathbb{E})$ be a step of index $p$, and let $D \in \ell \setminus 0$. These are equivalent.

1. Some positive system $\omega$ of $\mathbb{G}$ makes $J_{k[[\omega]]}(D)$ principal.
2. $\mathbb{G}$ has a system $\omega$ and a slot $j$ with $\omega_i \in \mathbb{E}$ for each $i \ne j$.
3. $\mathbb{E}$ is rational, and it has a system $\zeta$ with some $\zeta_j \in \mathbb{G}^p$.
4. $\mathbb{E}$ is rational, and $c \in \mathcal{A}(\mathbb{E})$ for some $c \in \mathbb{G}^p \setminus \mathbb{E}^p$.
5. $\mathbb{E}$ is rational, and $c \in \mathcal{A}(\mathbb{E})$ for each $c \in \mathbb{G}^p \setminus \mathbb{E}^p$.

Condition 1 does not depend on the choice of $D$.

Status: a claim with a written proof, checked by one referee. From A4, Theorem A. No outside expert has read it.

This statement is not in Lean.

*Proof.* From 2 to 1. Let $\omega$ be as in part 2. We make $\omega$ positive and keep the property. For $l \ge 1$ we have $\tau_l \ne 0$, since the $X$-values are independent over $\mathbb{Q}$. If $\tau_l < 0$, replace $\omega_l$ by $\omega_l^{-1}$. If $\tau_0 < 0$, replace $\omega_0$ by $\omega_0^{-1}$. If $\tau_0 = 0$, the residue field is $k$, so there is $\lambda \in k$ with $\nu(\omega_0 - \lambda) > 0$, and we replace $\omega_0$ by $\omega_0 - \lambda$. The new family $\omega'$ has $k(\omega') = k(\omega)$, so it is algebraically independent and generates a dense subfield, and its $X$-values are the old ones up to sign. So $\omega'$ is a positive system. Since $k$ is perfect, $k \subseteq \mathbb{G}^p \subseteq \mathbb{E}$, so $\omega'_i \in \mathbb{E}$ for $i \ne j$. The derivation $D$ kills $\mathbb{E}$, so each generator of $J_A(D)$ except the one at slot $j$ is $0$, and $J_A(D)$ is generated by one element. That element is not $0$. Otherwise $D$ kills each $\omega'_i$, and $D = \sum_iD(\omega'_i)\partial_i = 0$ by Lemma 7.10.30, part 1.

From 1 to 3. By Theorem 7.10.35, $\mathbb{E}$ is rational of the analytic regime. In case 1 of that theorem, $(T^p, y)$ is a system of $\mathbb{E}$, and $T^p \in \mathbb{G}^p$. In case 2, the theorem gives the system $(t^*, x)$ of $\mathbb{E}$ with $x_j = X'^{\beta^{(j)}}$ for a basis $(\beta^{(j)})$ of $\Lambda_0 = \{\beta \in \mathbb{Z}^m : \sum_i\beta_ia_i \equiv 0 \bmod p\}$, where $a_1 = 1$. The proof uses only that the $\beta^{(j)}$ form a basis, that $\mathbb{Z}^m = \Lambda_0 + \mathbb{Z}e_1$, and that $pe_1 \in \Lambda_0$. So we may choose $\beta^{(1)} = pe_1$ and $\beta^{(i)} = e_i - a_ie_1$ for $i \ge 2$, with integer representatives $a_i$. This is a basis of $\Lambda_0$. The $m$ vectors are independent. For $\beta \in \Lambda_0$ we have $\beta - \sum_{i \ge 2}\beta_i\beta^{(i)} = (\beta_1 + \sum_{i \ge 2}\beta_ia_i)e_1$, and the coefficient is divisible by $p$ because $\beta \in \Lambda_0$. With this basis, $x_1 = X_1'^p \in \mathbb{G}^p$.

Parts 2 and 3 are equivalent by Lemma 7.10.31 with the slot $j$.

Parts 3, 4 and 5. Frobenius is an isomorphism from $\mathbb{G}$ onto $\mathbb{G}^p$ that maps $\mathbb{E}$ onto $\mathbb{E}^p$. So $[\mathbb{G}^p : \mathbb{E}^p] = p$ and $\mathbb{E}^p \subseteq \mathbb{G}^p \subseteq \mathbb{E}$. Let $\mathbb{E}$ be rational. It is of the analytic regime, since it is finite over $\mathbb{G}^p$ (Lemma 6.2.1). The degree $p$ is prime, so $\mathbb{G}^p = \mathbb{E}^p(c)$ for each $c \in \mathbb{G}^p \setminus \mathbb{E}^p$. From 3 to 5: let $\zeta_j \in \mathbb{G}^p$. A system is a $p$-basis, so $\zeta_j \notin \mathbb{E}^p$, and $\mathbb{E}^p(\zeta_j) = \mathbb{G}^p = \mathbb{E}^p(c)$. This is $c \in \mathcal{A}(\mathbb{E})$. From 5 to 4 holds since $\mathbb{G}^p \setminus \mathbb{E}^p$ is not empty. From 4 to 3: if $\mathbb{E}^p(c) = \mathbb{E}^p(\zeta_j)$ for a system $\zeta$ of $\mathbb{E}$, then $\zeta_j \in \mathbb{E}^p(c) = \mathbb{G}^p$.

Finally, $\ell = \mathbb{G}D$ and $J_A(\lambda D) = \lambda J_A(D)$, so condition 1 does not depend on $D$. $\square$

**Corollary 7.11.2 (what (J$_m$) is).**

1. (J$_m$) holds if and only if $\mathcal{A}_m$ holds, if and only if (UP$_m$) and $\mathcal{A}{=}\mathcal{G}_m$ both hold.
2. If (UP$_m$) holds, then (J$_m$) holds if and only if $\mathcal{A}{=}\mathcal{G}_m$ holds. This answers Problem 7.10.65 in the form "(J$_m$) is (UP$_m$) together with Conjecture 7.10.38 in rank $m$".
3. Under (G1) to (G4), (J$_1$) holds.
4. Assume Corollary 7.7.21. Then (J$_2$) holds if and only if Problem 7.10.63 has a positive answer.

Status: a claim with a written proof, checked by one referee. From A4, Corollary B. Part 3 depends on (G1) to (G4). Part 4 depends on Corollary 7.7.21, with the status given there. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Assume (J$_m$). By Theorem 7.10.35 and Proposition 7.10.33, (UP$_m$) holds. Let $\mathbb{F}$ be rational of rank $m$ of the analytic regime, and let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Then $\mathbb{G} = \mathbb{F}(c^{1/p})$ is rational of rank $m$ by (UP$_m$), and of the analytic regime, since it is finite over $\mathbb{F}$ (Lemma 6.2.1). We have $\mathbb{G}^p = \mathbb{F}^p(c) \subseteq \mathbb{F}$ and $[\mathbb{G} : \mathbb{F}] = p$. (J$_m$) gives condition 1 of Theorem 7.11.1 for $(\mathbb{G}, \mathbb{F})$, and condition 5 gives $c \in \mathcal{A}(\mathbb{F})$, since $c \in \mathbb{G}^p \setminus \mathbb{F}^p$. So $\mathcal{A}_m$ holds.

Conversely, assume $\mathcal{A}_m$. Since $\mathcal{A} \subseteq \mathcal{G}$ (Proposition 6.26.17), (UP$_m$) holds, and so (D$_m$) holds by Proposition 7.10.33. Let $(\mathbb{G}, \mathbb{E}, D)$ be as in (J$_m$). By (D$_m$) the field $\mathbb{E}$ is rational. Its value group lies between $p\Gamma_{\mathbb{G}}$ and $\Gamma_{\mathbb{G}}$, so it has rational rank $m$, and $\mathbb{E}$ is of the analytic regime. So $\mathcal{A}(\mathbb{E}) = \mathbb{E} \setminus \mathbb{E}^p$, condition 4 of Theorem 7.11.1 holds, and condition 1 follows.

The second equivalence holds because $\mathcal{A} \subseteq \mathcal{G}$: the equality $\mathcal{A} = \mathbb{F} \setminus \mathbb{F}^p$ holds if and only if $\mathcal{G} = \mathbb{F} \setminus \mathbb{F}^p$ and $\mathcal{A} = \mathcal{G}$.

(2) This follows from part 1.

(3) Under (G1) to (G4), the paragraph after Corollary 7.10.32 gives $\mathcal{A}_1$, and part 1 applies.

(4) Corollary 7.7.21 gives (UP$_2$), and a positive answer to Problem 7.10.63 is $\mathcal{A}_2$. Part 1 applies. $\square$

So a counterexample to (J$_m$) is exactly a rational $\mathbb{F}$ of rank $m$ and an element $c \in \mathbb{F} \setminus \mathbb{F}^p$ with $\mathbb{F}^p(c) \ne \mathbb{F}^p(\zeta_j)$ for each system $\zeta$ and each slot $j$. For $m = 2$ such a $c$ is good by Corollary 7.7.21, so it would break (J$_2$) and Conjecture 7.10.38, and not (UP$_2$). The round found no such $c$.

The note A1 states the equivalence of conditions 1 and 4 of Theorem 7.11.1 separately, as its item A1.7, with the same proof. We do not repeat it.

#### Lines given by polynomials in one chart

The next three statements show that for (J$_m$) it is enough to treat lines whose field is generated over $\mathbb{G}^p$ by polynomials in one fixed positive system. This answers Question A1.Q1 of the note A1, which asked whether each line is defined over the power series ring of some positive system.

**Proposition 7.11.3 (conjugacy of several elements).** Let $\mathbb{G}$ be a complete field that contains $k$, with a valuation of rank one that is trivial on $k$, and with $[\mathbb{G} : \mathbb{G}^p] = p^{n+1} < \infty$. Let $c_1, \dots, c_r \in \mathbb{G}$ be $p$-independent, that is, $[\mathbb{G}^p(c_1, \dots, c_r) : \mathbb{G}^p] = p^r$. Then there is a real number $C$ with this property. If $c'_1, \dots, c'_r \in \mathbb{G}$ satisfy $\nu(c'_i - c_i) > C$ for each $i$, then:

1. some automorphism $\varphi$ of the valued field $\mathbb{G}$ over $k$ has $\varphi(c_i) = c'_i$ for each $i$;
2. $\varphi(\mathbb{G}^p(c_1, \dots, c_r)) = \mathbb{G}^p(c'_1, \dots, c'_r)$;
3. $c'_1, \dots, c'_r$ are $p$-independent.

The map $\varphi$ can be taken to be a map $\varphi_\delta$ of Theorem 6.11.5 for a $p$-basis that contains $c_1, \dots, c_r$.

Status: a claim with a written proof, checked by one referee. From A7, Theorem A7.5. It extends Lemma 6.11.9, part 3, slot by slot, with the same proof. For $r = 1$ it is that lemma. No outside expert has read it.

Lean: `Singularity.T3PolynomialLine.exists_algEquiv_slots` (tamnd/singularity-lean#855) gives parts 1 to 3 for the slots of a $p$-basis. Step 1 of the proof, the $p$-basis, is `Singularity.T3RationalComplete.IsPBasisFamily.exists_adjoin_eq` (tamnd/singularity-lean#883). No named hypothesis. This is part of box D9 of tamnd/singularity-lean#673.

*Proof.* Step 1: a $p$-basis through the $c_i$. Let $\xi'$ be a finite $p$-basis of $\mathbb{G}$. Put $K_0 = \mathbb{G}^p(c_1, \dots, c_r)$. While $K_j \ne \mathbb{G}$, some member of $\xi'$ is not in $K_j$, since $\mathbb{G} = \mathbb{G}^p(\xi')$. Adjoin it to get $K_{j+1}$. Each adjunction has degree exactly $p$. Indeed, let $e \notin K$ with $e^p \in K$. The minimal polynomial of $e$ over $K$ divides $X^p - e^p = (X - e)^p$, so it is $(X - e)^d$ with $d \le p$, and its constant term $\pm e^d$ lies in $K$. If $d < p$, choose integers $u, v$ with $ud + vp = 1$; then $e = (e^d)^u(e^p)^v \in K$, which is false. So exactly $n + 1 - r$ members of $\xi'$ are adjoined. Together with $c_1, \dots, c_r$ they give $n + 1$ elements $\xi = (\xi_0, \dots, \xi_n)$ with $\mathbb{G} = \mathbb{G}^p(\xi)$. The $p^{n+1}$ monomials $\xi^\beta$ with $\beta < p$ span $\mathbb{G}$ over $\mathbb{G}^p$, and the dimension is $p^{n+1}$, so they form a basis, and $\xi$ is a $p$-basis.

Step 2: the automorphism. Lemma 6.11.4 needs only that $\mathbb{G}$ is complete, that the valuation has rank one and is trivial on $k$, and that the $p$-basis is finite. Apply it to $\xi$. It gives constants $C_0, \dots, C_n$. Let $C$ be the largest $C_l$ over the slots $l$ of the $c_i$. Let $\delta \in \mathbb{G}^{n+1}$ have the entry $c'_i - c_i$ in the slot of $c_i$ and $0$ in the other slots. Then $\nu(\delta_l) - C_l > 0$ for each $l$, with $\nu(0) = \infty$, as in Lemma 6.11.9, part 3. If $\delta = 0$, take $\varphi$ to be the identity. Otherwise Theorem 6.11.5 gives an automorphism $\varphi = \varphi_\delta$ of the valued field over $k$ with $\varphi(\xi_l) = \xi_l + \delta_l$. So $\varphi(c_i) = c'_i$. The map $\varphi$ is additive and keeps the values, so $\nu(\varphi(a) - \varphi(b)) = \nu(a - b)$. So $\varphi$ is an isometry, and $\varphi$ and $\varphi^{-1}$ are continuous, as at the end of the proof of Theorem 7.4.5. In particular, if $g_n \to g$ and $\varphi(g_n) \to h$, then $\varphi(g) = h$. Proposition 7.12.9, part 1, uses this to carry rational coordinate systems from $\mathbb{E}$ to $\varphi(\mathbb{E})$.

Step 3: the fields. A field automorphism maps $\mathbb{G}^p$ onto $\mathbb{G}^p$, since $\varphi(a^p) = \varphi(a)^p$ and $\varphi$ is onto. So $\varphi(\mathbb{G}^p(c)) = \mathbb{G}^p(c')$. The degree over $\mathbb{G}^p$ does not change, so $c'$ is $p$-independent. $\square$

Along a fixed coordinate system the equations $\varphi_\delta(c_i) = c'_i$ are not linear in $\delta$. Along the $p$-basis $\xi$ of Step 1 they are linear and diagonal. Theorem 6.11.5 does not need the $p$-basis to be a system.

**Proposition 7.11.4 (each line is a polynomial line up to conjugacy).** Let $\mathbb{G}$ be rational of rational rank $m \ge 1$ of the analytic regime, let $(\mathbb{G}, \mathbb{E})$ be a step of index $p$ with line $\ell$, let $\zeta$ be a positive system of $\mathbb{G}$, and put $A = k[[\zeta]]$.

1. $\mathbb{E} = \mathbb{G}^p(c_1, \dots, c_m)$ for some $p$-independent $c_1, \dots, c_m$.
2. There are $c'_1, \dots, c'_m \in k[\zeta]$ and an automorphism $\varphi$ of the valued field $\mathbb{G}$ over $k$ with $\varphi(\mathbb{E}) = \mathbb{E}' = \mathbb{G}^p(c'_1, \dots, c'_m)$.
3. Let $M = (\partial_lc'_i)$ be the $m \times (m + 1)$ matrix with rows $1 \le i \le m$ and columns $0 \le l \le m$. Let $M^{(l)}$ be $M$ without column $l$, and put $D' = \sum_{l=0}^m(-1)^l\det(M^{(l)})\,\partial_l$. Then $D'$ spans $\operatorname{Der}_{\mathbb{E}'}(\mathbb{G})$, and $D'(A) \subseteq A$.
4. Put $\psi = \varphi^{-1}$, $\zeta'' = \psi(\zeta)$ and $D = \psi \circ D' \circ \varphi$. Then $\zeta''$ is a positive system with $k[[\zeta'']] = \psi(A)$, $D \in \ell \setminus 0$, and $D(k[[\zeta'']]) \subseteq k[[\zeta'']]$.

Status: a claim with a written proof, checked by one referee. From A7, Corollary A7.6, with the referee's fix in part 3: the fact that $[\mathbb{G} : \mathbb{E}'] = p$ already makes the derivations that kill $\mathbb{E}'$ a line. No outside expert has read it.

Lean: part 1 is `Singularity.T3RationalComplete.IsPBasisFamily.exists_adjoin_compl_eq` and `Singularity.T3RationalComplete.exists_adjoin_compl_eq_of_finrank_eq` (tamnd/singularity-lean#883). Part 2 is `Singularity.T3PolynomialLine.exists_polynomial_algEquiv` (tamnd/singularity-lean#855). Part 3 for the ring $k[\zeta]$ is in the module `T3MinorDerivation` (tamnd/singularity-lean#854), and the claim $D'(A) \subseteq A$ for $A = k[[\zeta]]$ is `Singularity.T3PowerSeriesLine.minorDerivation_mem_powerSeriesRing` (tamnd/singularity-lean#904). Part 4 is `Singularity.T3PolynomialLine.exists_conj_line` for the ring $k[\zeta]$ (tamnd/singularity-lean#883) and `Singularity.T3PowerSeriesLine.exists_conj_powerSeries_line` for $k[[\zeta]]$ (tamnd/singularity-lean#904). No named hypothesis.

*Proof.* (1) We have $[\mathbb{E} : \mathbb{G}^p] = p^{m+1}/p = p^m$. Choose $c_1 \in \mathbb{E} \setminus \mathbb{G}^p$, then $c_2 \in \mathbb{E} \setminus \mathbb{G}^p(c_1)$, and so on. Each step has degree $p$, as in Step 1 of the proof of Proposition 7.11.3. After $m$ steps the degree is $p^m$, so $\mathbb{E} = \mathbb{G}^p(c_1, \dots, c_m)$, and the $c_i$ are $p$-independent.

(2) Proposition 7.11.3 with $n = r = m$ gives $C$. Since $k(\zeta)$ is dense in $\mathbb{G}$, choose $r_i \in k(\zeta)$ with $\nu(r_i - c_i) > C$. Proposition 7.11.3 gives $\varphi$ with $\varphi(\mathbb{E}) = \mathbb{G}^p(r_1, \dots, r_m)$. Write $r_i = f_i/g_i$ with $f_i, g_i \in k[\zeta]$ and $g_i \ne 0$, and put $c'_i = g_i^pr_i = f_ig_i^{p-1} \in k[\zeta]$. Then $\mathbb{G}^p(c') = \mathbb{G}^p(r)$.

(3) For each $i$, the sum $D'(c'_i) = \sum_l(-1)^l\det(M^{(l)})\,\partial_lc'_i$ is the Laplace expansion along the first row of the determinant of the $(m + 1) \times (m + 1)$ matrix whose first row is row $i$ of $M$ and whose other rows are the rows of $M$. That matrix has two equal rows, so $D'(c'_i) = 0$. Each derivation kills $\mathbb{G}^p$, so by the Leibniz rule $D'$ kills $\mathbb{E}' = \mathbb{G}^p[c']$. Since $[\mathbb{G} : \mathbb{E}'] = p$, the derivations of $\mathbb{G}$ that kill $\mathbb{E}'$ form a line, by the argument of Lemma 7.10.30, part 1, for a $p$-basis that contains $c'$. In the basis $\partial_0, \dots, \partial_m$, the map $D \mapsto (D(c'_i))_i$ is $a \mapsto Ma$ on the vectors $a = (D(\zeta_l))_l$. Its kernel is that line, of dimension $1$, so $M$ has rank $m$. So some maximal minor is not $0$, and $D' \ne 0$ spans the line. Finally $c'_i \in k[\zeta] \subseteq A$ and $\partial_l(A) \subseteq A$ by Lemma 7.10.30, part 3. So each minor lies in $A$, $D'(\zeta_l) = (-1)^l\det(M^{(l)}) \in A$, and Lemma 7.10.30, part 3, gives $D'(A) \subseteq A$.

(4) The map $\psi$ is an automorphism of the valued field over $k$, so $\nu \circ \psi = \nu$. Hence $\zeta''$ is algebraically independent over $k$, it has the values of $\zeta$, and $k(\zeta'') = \psi(k(\zeta))$ is dense, because $\psi$ is an isometry onto $\mathbb{G}$. So $\zeta''$ is a positive system. Let $\varepsilon$ be the embedding of Lemma 6.12.3 for $\zeta$. Then $\psi \circ \varepsilon$ is a homomorphism of $k$-algebras that sends the variable $Y_i$ to $\zeta''_i$, and for $f \in \mathfrak{m}^n$ we get $\nu(\psi\varepsilon(f)) = \nu(\varepsilon(f)) \ge n\mu$, with the same least value $\mu$ for $\zeta''$. By the uniqueness in Lemma 6.12.3, part 1, $\psi \circ \varepsilon$ is the embedding for $\zeta''$, so $k[[\zeta'']] = \psi(A)$. The map $D$ is additive and satisfies the Leibniz rule, because $\varphi$ and $\psi$ are ring isomorphisms. For $e \in \mathbb{E}$ we have $\varphi(e) \in \mathbb{E}'$, so $D(e) = \psi(D'(\varphi(e))) = 0$. So $D \in \ell$, and $D \ne 0$ because $D' \ne 0$. Finally $D(\psi(A)) = \psi(D'(A)) \subseteq \psi(A)$. $\square$

**Theorem 7.11.5 (reduction of (J$_m$) to polynomial lines in one chart).** Let $\mathbb{G}$ be rational of rational rank $m$ of the analytic regime, and fix a positive system $\zeta$ of $\mathbb{G}$. These are equivalent.

1. For each step $(\mathbb{G}, \mathbb{E})$ of index $p$, some positive system of $\mathbb{G}$ makes $J$ principal for the line of the step.
2. The same holds for each step $(\mathbb{G}, \mathbb{E}')$ with $\mathbb{E}' = \mathbb{G}^p(c'_1, \dots, c'_m)$ and $c'_i \in k[\zeta]$.

Also, in the setting of Proposition 7.11.4:

- $\mathbb{E}'$ is the closure in $\mathbb{G}$ of the finitely generated field $R' = k(\zeta_0^p, \dots, \zeta_m^p, c'_1, \dots, c'_m)$;
- $\mathbb{E}$ is rational if and only if $\mathbb{E}'$ is rational;
- for $\mathbb{G} = \mathbb{F}(c^{1/p})$ and $\mathbb{E} = \mathbb{F}$, the element $c$ lies in $\mathcal{A}(\mathbb{E})$ if and only if $\varphi(c)$ lies in $\mathcal{A}(\mathbb{E}')$.

Status: a claim with a written proof, checked by one referee. From A7, Corollary A7.7. No outside expert has read it.

Lean: the equivalence of statements 1 and 2 is `Singularity.T3LineIdeal.forall_isPrincipalFor_iff` (tamnd/singularity-lean#909). The closure claim is `Singularity.T3PolynomialLine.approxSubfield_adjoin_eq`, and the claim on $\mathcal{A}$ is `isDescentElement_map_iff` with `IsRationalCoordinateSystem.map_algEquiv` (tamnd/singularity-lean#883). The rationality claim is `Singularity.T3PolynomialLine.isRationalCompleteField_map_iff` (tamnd/singularity-lean#855). No named hypothesis. Statement 1 itself is the conjecture (J$_m$), Conjecture 7.10.37, and it is not proved in Lean or on paper.

*Proof.* From 2 to 1. Let $\ell = \operatorname{Der}_{\mathbb{E}}(\mathbb{G})$, and take $\varphi$ and $\mathbb{E}'$ as in Proposition 7.11.4, part 2. By part 2 of the theorem, some positive system $\omega$ and some $D' \ne 0$ in the line $\ell'$ of $\mathbb{E}'$ make $J_{k[[\omega]]}(D')$ principal. Put $\psi = \varphi^{-1}$ and $D = \psi D'\varphi \in \ell$. As in Proposition 7.11.4, part 4, $\psi(\omega)$ is a positive system with ring $\psi(k[[\omega]])$. Also $D(\psi(\omega_l)) = \psi(D'(\omega_l))$, and the slots keep their roles. So $J_{\psi(k[[\omega]])}(D) = \psi(J_{k[[\omega]]}(D'))$, which is principal, since $\psi$ is a ring isomorphism. From 1 to 2 is clear.

The closure. Since $\zeta_l^p \in \mathbb{G}^p$ and $c'_i \in \mathbb{E}'$, we have $R' \subseteq \mathbb{E}'$. Let $e \in \mathbb{E}'$. Since $\mathbb{E}' = \mathbb{G}^p[c']$, we can write $e = \sum_\beta a_\beta^pc'^\beta$, a finite sum over $\beta \in \{0, \dots, p - 1\}^m$ with $a_\beta \in \mathbb{G}$. Let $\Lambda$ be real. Since $k(\zeta)$ is dense, choose $h_\beta \in k(\zeta)$ with $p\,\nu(a_\beta - h_\beta) + \nu(c'^\beta) > \Lambda$, and put $e' = \sum_\beta h_\beta^pc'^\beta$. Then $h_\beta^p \in k(\zeta^p)$, so $e' \in R'$. Since $a^p - b^p = (a - b)^p$, each term of $e - e' = \sum_\beta(a_\beta^p - h_\beta^p)c'^\beta$ has value greater than $\Lambda$, and so has $e - e'$. So $R'$ is dense in $\mathbb{E}'$. The field $\mathbb{G}^p$ is complete, since $a \mapsto a^p$ maps $\mathbb{G}$ onto it and multiplies values by $p$. The field $\mathbb{E}'$ is finite over $\mathbb{G}^p$, so it is complete by (F1), hence closed in $\mathbb{G}$. So $\mathbb{E}'$ is the closure of $R'$.

The last two claims. The restriction of $\varphi$ is an isomorphism of valued fields over $k$ from $\mathbb{E}$ onto $\mathbb{E}'$. Rationality is invariant under such isomorphisms, and so is $\mathcal{A}$, as noted after Corollary 7.10.32. $\square$

So, after Theorem 7.11.5, (J$_m$) is exactly the straightening Conjecture 7.11.19 below for polynomial lines in one chart. Theorem 7.11.5 gives no evidence for or against that conjecture. Example 7.11.18, part 2, gives a polynomial line in its own chart where $J$ is not principal. So the polynomial form alone carries the whole difficulty.

### The straightening of a $p$-closed line

In this part $\mathbb{G}$ is rational of rational rank $m$ of the analytic regime, $(\mathbb{G}, \mathbb{E})$ is a step of index $p$, and $\ell$ is its line. For a positive system $\zeta = (T, X)$ with ring $A$ we also use the module $L_A(D)$, generated by $D(T)/T$ and $D(X_1)/X_1, \dots, D(X_m)/X_m$. The ring $A$ is factorial, since it is isomorphic to $k[[Y_0, \dots, Y_m]]$. As in Definition 7.10.34, a finitely generated submodule of $\mathbb{G}$ over the local domain $A$ is principal if and only if one of its given generators generates it.

#### The line and its charts

**Lemma 7.11.6 (the line).** Let $D \in \ell \setminus 0$.

1. $\ell = \mathbb{G}D$ and $\ker D = \mathbb{E}$.
2. $D^p = \kappa D$ with $\kappa \in \mathbb{E}$, and $D(\kappa) = 0$.
3. $J_A(fD) = fJ_A(D)$ and $L_A(fD) = fL_A(D)$ for $f \in \mathbb{G}^\times$.
4. If $m = 1$ and $s \in \mathbb{E} \setminus \mathbb{G}^p$, then $\mathbb{E} = \mathbb{G}^p(s)$.

Status: a claim with a written proof, checked by one referee. From A1, Lemma A1.1. Parts 1 and 2 restate Lemma 6.7.1 and Lemma 7.7.6, part 5. No outside expert has read it.

Lean: for $J$, the consequence of part 3 that $J_A(fD)$ is principal if and only if $J_A(D)$ is principal is `Singularity.T3LineIdeal.isPrincipal_lineIdeal_smul_iff` (tamnd/singularity-lean#909). No named hypothesis. The rest of the lemma is not in Lean in this form.

*Proof.* Part 1 and $\kappa \in \mathbb{E}$ are Lemma 6.7.1, parts 3 and 4, with $L = \mathbb{G}$ and $K = \mathbb{E}$. For $D(\kappa) = 0$ we compute $D^{p+1}(h)$ in two ways. First, $D^{p+1}(h) = D(\kappa D(h)) = D(\kappa)D(h) + \kappa D^2(h)$. Second, $D^{p+1}(h) = D^p(D(h)) = \kappa D^2(h)$. So $D(\kappa)D = 0$, and $D(\kappa) = 0$. In part 3 each generator is multiplied by $f$. For part 4, $[\mathbb{G} : \mathbb{G}^p] = p^2$, so $[\mathbb{E} : \mathbb{G}^p] = p$, and $[\mathbb{G}^p(s) : \mathbb{G}^p] = p$ by (P5). $\square$

By part 3, whether $J_A(D)$ is principal depends only on $\ell$ and $\zeta$, and the same holds for $L_A(D)$. We say that $J$ is principal for $(\ell, \zeta)$.

**Lemma 7.11.7 (the slot lemma).** Let $\zeta$ be a system of $\mathbb{G}$ with $\zeta_i \in \mathbb{E}$ for each $i \ne j$.

1. The positive system that Section 6.12 attaches to $\zeta$ has the same property.
2. If $\zeta$ is positive, then $\ell = \mathbb{G}\partial_j$.
3. If $\zeta$ is positive, then $J_A(\partial_j) = A$ for $j = 0$, and $J_A(\partial_j) = X_j^{-1}A$ for $j \ge 1$. In both cases $J$ is principal.

Status: a claim with a written proof, checked by one referee. From A1, Lemma A1.2. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The normalization of Section 6.12 replaces an entry $z$ by $z^{-1}$ or by $z - \lambda$ with $\lambda \in k$. Both lie in $\mathbb{E}$ when $z$ does, since $k = k^p \subseteq \mathbb{G}^p \subseteq \mathbb{E}$. (2) The system $\zeta$ is a $p$-basis. The field $\mathbb{E}' = \mathbb{G}^p(\zeta_i : i \ne j)$ has degree $p^m$ over $\mathbb{G}^p$, so $[\mathbb{G} : \mathbb{E}'] = p$. Since $\mathbb{E}' \subseteq \mathbb{E}$ and both have index $p$, $\mathbb{E}' = \mathbb{E}$. The derivation $\partial_j$ kills $\mathbb{G}^p$ and each $\zeta_i$ with $i \ne j$, so it lies in $\ell \setminus 0$, and Lemma 7.11.6, part 1, gives $\ell = \mathbb{G}\partial_j$. (3) We have $\partial_j(\zeta_i) = \delta_{ij}$. For $j = 0$ the generators are $1, 0, \dots, 0$. For $j \ge 1$ they are $0$, $X_j^{-1}$ and zeros. $\square$

**Lemma 7.11.8 (transport).** Let $\varphi$ be an automorphism of the valued field $\mathbb{G}$ over $k$, and let $\zeta$ be a positive system.

1. $\varphi(\zeta)$ is a positive system, and $k[[\varphi\zeta]] = \varphi(k[[\zeta]])$.
2. $(\mathbb{G}, \varphi(\mathbb{E}))$ is a step of index $p$.
3. For $D \in \operatorname{Der}_{\mathbb{E}}(\mathbb{G})$, the derivation $D^\varphi = \varphi D\varphi^{-1}$ lies in $\operatorname{Der}_{\varphi\mathbb{E}}(\mathbb{G})$, and $J_{k[[\varphi\zeta]]}(D^\varphi) = \varphi(J_{k[[\zeta]]}(D))$.

So $J$ is principal for $(\ell, \zeta)$ if and only if it is principal for $(\varphi\ell\varphi^{-1}, \varphi\zeta)$.

Status: a claim with a written proof, checked by one referee. From A1, Lemma A1.3. Part 1 is the argument of Proposition 7.11.4, part 4. No outside expert has read it.

Lean: the second claim of part 1, $k[[\varphi\zeta]] = \varphi(k[[\zeta]])$, is `Singularity.T3PowerSeriesEmbedding.map_powerSeriesRing` (tamnd/singularity-lean#894). The equation of $J$ in part 3 and the last claim are `Singularity.T3LineIdeal.isPrincipal_lineIdeal_conj_iff` (tamnd/singularity-lean#909). No named hypothesis. Part 2 is not in Lean.

*Proof.* Part 1 is proved as Proposition 7.11.4, part 4, with $\psi$ replaced by $\varphi$. For part 2, $\varphi(\mathbb{G}^p) = \mathbb{G}^p$, and degrees do not change. For part 3, $D^\varphi$ is a derivation that kills $\varphi(\mathbb{E})$. It sends $\varphi(X_i)$ to $\varphi(D(X_i))$ and $\varphi(T)$ to $\varphi(D(T))$. So the generators of the new module are the images under $\varphi$ of the old generators. $\square$

**Definition 7.11.9 (log-adapted derivations).** Let $\zeta$ be a positive system with ring $A$. A derivation $D \in \ell$ is *log-adapted* if $D(T) \in A$ and $D(X_i) = X_iu_i$ with $u_i \in A$ for each $i$. Then $D(A) \subseteq A$ by Lemma 7.10.30, part 3. The elements $D(T), u_1, \dots, u_m$ are its *log-coefficients*, and $I(D) = (D(T), u_1, \dots, u_m)A$ is its *log-coefficient ideal*, so $J_A(D) = I(D)$. The derivation $D$ is *log-primitive* if no prime element of $A$ divides all its log-coefficients. The line $\ell$ is *defined over $A$* if some $D \in \ell \setminus 0$ has $D(A) \subseteq A$.

**Lemma 7.11.10 (the log form of principality).** Let $\zeta$ be a positive system with ring $A$.

1. If $J_A(D)$ is principal for some $D \in \ell \setminus 0$, then $\ell$ contains a log-adapted $D'$ with $J_A(D') = A$. In particular, $\ell$ is defined over $A$.
2. If $\ell$ is defined over $A$, then $\ell$ has a log-adapted, log-primitive element $D_\zeta$, unique up to a factor in $A^\times$. We put $I_\zeta(\ell) = I(D_\zeta)$.
3. $J$ is principal for $(\ell, \zeta)$ if and only if $\ell$ is defined over $A$ and $I_\zeta(\ell) = A$, that is, $D_\zeta(T)(0) \ne 0$ or $u_i(0) \ne 0$ for some $i$.
4. Let $\zeta'$ be another positive system with $k[[\zeta']] = A$ and $X'_i \in X_iA^\times$ for each $i$. If $D$ is log-adapted for $\zeta$, then it is log-adapted for $\zeta'$, and $I(D)$ is the same ideal for both systems.

Status: a claim with a written proof, checked by one referee. From A1, Lemma A1.8, with the referee's fix: part 1 uses the lemma of Nakayama. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The module $J_A(D)$ is finitely generated and cyclic. By the lemma of Nakayama over the local ring $A$, the images of the given generators span $J_A(D)/\mathfrak{m}_AJ_A(D)$, which has dimension $1$. So one image is not $0$, and that generator $g$ generates $J_A(D)$. Also $g \ne 0$, since $D \ne 0$ makes some generator nonzero. Put $D' = g^{-1}D$. Then $D'(T) \in A$, $D'(X_i)/X_i \in A$, and $J_A(D') = A$.

(2) Existence. Let $D_1 \in \ell \setminus 0$ with $D_1(A) \subseteq A$. Then $D_2 = X_1 \cdots X_mD_1$ is log-adapted, and its log-coefficients are not all $0$, since $D_2 \ne 0$. Divide $D_2$ by a greatest common divisor of its log-coefficients. The result is log-adapted and log-primitive. Uniqueness. Let $D$ and $D' = fD$ both be log-adapted and log-primitive. Then $f = D'(\zeta_l)/D(\zeta_l)$ lies in the fraction field of $A$, for an index $l$ with $D(\zeta_l) \ne 0$. Write $f = a/b$ with $a$ and $b$ coprime. Then $b$ divides each log-coefficient of $D$, and $a$ divides each log-coefficient of $D'$. So both are units.

(3) By Lemma 7.11.6, part 3, $J_A(fD_\zeta) = fI_\zeta(\ell)$. If $I_\zeta(\ell) = gA$ with $g \in \mathfrak{m}_A$, then $g$ is not a unit and divides each log-coefficient of $D_\zeta$, which is false. So $I_\zeta(\ell)$ is principal if and only if it is $A$. Combine this with part 1.

(4) Write $X'_i = X_iw_i$ with $w_i \in A^\times$. Then $D(X'_i) = X'_i(u_i + D(w_i)/w_i)$. By Lemma 7.10.30, part 1, $D(f) = \sum_l\partial_l(f)D(\zeta_l)$ with $\partial_l(f) \in A$, and $D(\zeta_l) \in I(D)$, since $D(X_i) = X_iu_i$. So $D(A) \subseteq I(D)$. Hence the new log-coefficients $D(T')$ and $u_i + D(w_i)/w_i$ lie in $A$ and in $I(D)$. So the ideal for $\zeta'$ lies in $I(D)$. The situation is symmetric, since $X_i \in X'_iA^\times$. $\square$

So (J$_m$) asks, for each line $\ell$, for one positive system over whose ring $\ell$ is defined, and in which the log-primitive element does not vanish logarithmically at the closed point.

**Proposition 7.11.11 (the $L$-criterion).** Assume that $L_A(D)$ is principal for a positive system $\zeta = (T, X)$ and some $D \in \ell \setminus 0$. Then there is a positive system $\zeta' = (T, X')$ with $X'_i \in X_i(1 + \mathfrak{m}_A)$ and $k[[\zeta']] = A$ such that $J$ is principal for $(\ell, \zeta')$. So $\mathbb{E}$ is rational, by Theorem 7.10.35.

Status: a claim with a written proof, checked by one referee. From A1, Proposition A1.9. For $m = 1$ it is Theorem 6.14.6 under (B), read through Proposition 7.11.13. No outside expert has read it.

This statement is not in Lean.

*Proof.* Each generator of $J_A(D)$ lies in $L_A(D)$, since $D(T) = T \cdot D(T)/T$.

Case 1: some $D(X_j)/X_j$ generates $L_A(D)$. Then it lies in $J_A(D) \subseteq L_A(D)$, so $J_A(D) = L_A(D)$ is principal, and we take $\zeta' = \zeta$.

Case 2: $D(T)/T$ generates $L_A(D)$. Then $D(T) \ne 0$. Put $E = (T/D(T))D \in \ell$. Then $E(T) = T$ and $E(X_i) = X_iu_i$ with $u_i \in A$. So $E(A) \subseteq A$ by Lemma 7.10.30, part 3, $E(\mathfrak{m}_A) \subseteq \mathfrak{m}_A$ by the Leibniz rule, and $E$ kills $k$, so $E(w) = E(w - w(0)) \in \mathfrak{m}_A$ for each $w \in A$. By Lemma 7.11.6, part 2, $E^p = \kappa E$, and $\kappa = E^p(T)/E(T) = 1$. So $E^p = E$. Put $a_i = u_i(0)$. The rule $E(X_iw) = X_i(E(w) + u_iw)$ gives $E^n(X_i) \equiv a_i^nX_i$ modulo $X_i\mathfrak{m}_A$, and $E^p = E$ gives $a_i^p = a_i$, so $a_i \in \mathbb{F}_p$. Let $P_a(Z) = 1 - (Z - a)^{p-1}$, as in the proof of Theorem 7.7.7, part 2. There $(Z - a)P_a(Z) = -(Z^p - Z)$. So $X'_i = P_{a_i}(E)(X_i)$ satisfies $(E - a_i)(X'_i) = -(E^p - E)(X_i) = 0$, that is, $E(X'_i) = a_iX'_i$. The rule $(E - a_i)(X_iw) = X_i(E(w) + (u_i - a_i)w)$ shows that $E - a_i$ maps $X_iA$ into $X_i\mathfrak{m}_A$, and $X_i\mathfrak{m}_A$ into itself. So $X'_i = X_i - (E - a_i)^{p-1}(X_i) \in X_i(1 + \mathfrak{m}_A)$. Hence $(T, X')$ is a regular system of parameters of $A$ with $\nu(X'_i) = \nu(X_i)$, and Proposition 6.12.4 makes $\zeta' = (T, X')$ a positive system with ring $A$. For $\zeta'$ the generators of $J_A(E)$ are $E(T) = T$ and $E(X'_i)/X'_i = a_i$. So $J_A(E) = A$ if some $a_i \ne 0$, and $J_A(E) = TA$ otherwise. Both are principal. $\square$

**Proposition 7.11.12 (charts).** Let $\zeta = (T, X)$ be a positive system with ring $A$, and let $D \in \ell$. Below, $M \cdot A'$ is the $A'$-module generated by the listed generators of $M$.

1. ($X$-chart.) Let $M \in GL_m(\mathbb{Z})$ and $X'_i = X^{M_i}$ with $\nu(X'_i) > 0$. Then $\zeta' = (T, X')$ is a positive system, $J_{A'}(D) = J_A(D) \cdot A'$, and $L_{A'}(D) = L_A(D) \cdot A'$.
2. ($T$-blowup.) Let $a \in \mathbb{Z}^m$ and $T = X^aT_1$ with $\nu(T_1) > 0$. Then $\zeta_1 = (T_1, X)$ is a positive system, $J_{A_1}(D) = \langle D(X_i)/X_i, X^{-a}D(T)\rangle A_1$, and $L_{A_1}(D) = L_A(D) \cdot A_1$.
3. (Translation.) Let $a \in \mathbb{Z}^m$, $\lambda \in k^\times$ and $T = X^a(T_1 + \lambda)$ with $\nu(T_1) > 0$. Then $\zeta_1 = (T_1, X)$ is a positive system, and $J_{A_1}(D) = L_A(D) \cdot A_1$.
4. (Full monomial change.) Let $B \in GL_{m+1}(\mathbb{Z})$ and $\zeta' = \zeta^B$, with the slots arranged so that $\zeta'$ is a positive system. Then $L_{A'}(D) = L_A(D) \cdot A'$.
5. (Inclusion.) Let $\zeta$ and $\zeta'$ be positive systems with $\zeta_l = \zeta'^{C_l}$ and $C_l \in \mathbb{N}^{m+1} \setminus 0$ for each $l$. Then $k[[\zeta]] \subseteq k[[\zeta']]$ and $A^\times \subseteq A'^\times$.

Status: a claim with a written proof, checked by one referee. From A1, Proposition A1.10. For $m = 1$, parts 1 and 3 are Remark 6.14.8, parts 1 and 2, read through Proposition 7.11.13. No outside expert has read it.

This statement is not in Lean.

*Proof.* In parts 1 to 4 the new family generates $k(\zeta)$ and keeps the $X$-values independent over $\mathbb{Q}$, so it is a system by Remark 6.12.5, part 2, and it is positive by hypothesis. The formulas come from logarithmic derivatives. (1) $D(X'_i)/X'_i = \sum_lM_{il}D(X_l)/X_l$, and $M^{-1}$ is integral, so the two sets of generators have the same $\mathbb{Z}$-span. (2) $D(T_1) = X^{-a}D(T) - T_1\sum_ia_iD(X_i)/X_i$ gives the formula for $J$, and $D(T_1)/T_1 = D(T)/T - \sum_ia_iD(X_i)/X_i$ gives the formula for $L$. (3) $D(T_1) = D(TX^{-a}) = (T_1 + \lambda)(D(T)/T - \sum_ia_iD(X_i)/X_i)$, and $T_1 + \lambda \in A_1^\times$. (4) $D(\zeta'_j)/\zeta'_j = \sum_lB_{jl}D(\zeta_l)/\zeta_l$. (5) Let $\psi : k[[Y]] \to k[[Y']]$ be the continuous homomorphism of $k$-algebras with $Y_l \mapsto Y'^{C_l}$. It maps $\mathfrak{m}^n$ into $\mathfrak{m}'^n$. So, with $\varepsilon$ and $\varepsilon'$ the embeddings of Lemma 6.12.3, $\varepsilon' \circ \psi$ is a homomorphism with $Y_l \mapsto \zeta_l$ and $\nu \ge n\mu'$ on $\mathfrak{m}^n$, where $\mu' = \min_l\nu(\zeta'_l)$. The uniqueness proof of Lemma 6.12.3, part 1, uses only such a bound. So $\varepsilon' \circ \psi = \varepsilon$, and $k[[\zeta]] \subseteq k[[\zeta']]$. A unit of $A$ has value $0$, and the non-units of $A'$ have value at least $\mu' > 0$. So a unit of $A$ is a unit of $A'$. $\square$

The $T$-blowup and the translation together form the chart that $\nu$ chooses when it compares $\nu(T)$ with $\nu(X^a)$. With an $X$-chart they give the steps of Lemma 7.7.5 in rank $m$.

#### The case $m = 1$

**Proposition 7.11.13 (the dictionary for $m = 1$).** Let $m = 1$, let $\zeta = (T, X)$ be a positive system, and let $s \in \mathbb{G} \setminus \mathbb{G}^p$. Put $D_s = \partial_1(s)\partial_0 - \partial_0(s)\partial_1$.

1. $D_s$ is a nonzero element of the line of $\mathbb{G}^p(s)$.
2. $J_A(D_s) = X^{-1}\langle h_0, h_1\rangle$ and $L_A(D_s) = (TX)^{-1}\langle\eta_0, \eta_1\rangle$, where $(h_0, h_1)$ is the gradient and $(\eta_0, \eta_1)$ the logarithmic gradient of Section 6.14. So $h_0 = \partial_0s$, $h_1 = \eta_1 = X\partial_1s$ and $\eta_0 = T\partial_0s$.
3. So $J_A(D_s)$ is principal if and only if condition (A) of Section 6.14 holds for $s$ and $\zeta$, and $L_A(D_s)$ is principal if and only if condition (B) holds.

Status: a claim with a written proof, checked by one referee. From A1, Proposition A1.5. It translates Section 6.14 into the language of lines. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) $D_s(s) = \partial_1s\,\partial_0s - \partial_0s\,\partial_1s = 0$, and $D_s$ kills $\mathbb{G}^p$. Write $s = \sum_\beta a_\beta^p\zeta^\beta$ with $\beta \in \{0, \dots, p - 1\}^2$. Since $s \notin \mathbb{G}^p$, some $a_\beta \ne 0$ with $\beta \ne 0$. For an index $l$ with $\beta_l \ne 0$, the element $\partial_ls$ is a nonzero combination of distinct monomials of the $p$-basis, so $\partial_ls \ne 0$ and $D_s \ne 0$. (2) The generators of $J$ are $D_s(X)/X = -\partial_0s/X$ and $D_s(T) = \partial_1s = h_1/X$. The generators of $L$ are $D_s(T)/T = \eta_1/(TX)$ and $D_s(X)/X = -\eta_0/(TX)$. (3) Condition (A) says that some $h_j \ne 0$ generates $\langle h_0, h_1\rangle$, and (B) says the same for $\eta$. Use the fact on generators. $\square$

**Corollary 7.11.14 (Problem 6.14.9 for $m = 1$).** For $m = 1$ these are equivalent.

1. (J$_1$).
2. Problem 6.14.9 has the answer yes for each $\mathbb{G}$ and each $s \in \mathbb{G} \setminus \mathbb{G}^p$: some positive system satisfies condition (A) or condition (B) for $s$.

Status: a claim with a written proof, checked by one referee. From A1, Corollary A1.6, with the referee's fix: the step from polynomials to all $s$ is already in the paragraph after Corollary 7.10.32, in the language of $\mathcal{A}$, through Proposition 6.11.11, part 2. The note adds only the translation into the language of Section 6.14. Both conditions hold under (G1) to (G4) and the quoted statements of Giraud (Proposition 7.11.15). Problem 6.14.9 for $m = 1$ stays open. No outside expert has read it.

This statement is not in Lean.

*Proof.* By Lemma 7.11.6, part 4, each $\mathbb{E}$ is $\mathbb{G}^p(s)$ for some $s \in \mathbb{G} \setminus \mathbb{G}^p$, and each such $s$ gives a step. The line of $\mathbb{G}^p(s)$ contains $D_s$ (Proposition 7.11.13, part 1). From 1 to 2: if $J$ is principal for $(\ell, \zeta)$, then $J_A(D_s)$ is principal, so (A) holds. From 2 to 1: fix $s$ and a positive system $\zeta$. If (A) holds, $J_A(D_s)$ is principal. If (B) holds, $L_A(D_s)$ is principal, and Proposition 7.11.11 gives a positive system $\zeta'$ with the same ring for which $J$ is principal. $\square$

**Proposition 7.11.15 ((J$_1$) under (G1) to (G4)).** Assume (G1) to (G4) of Remark 7.7.10, and the two statements of Giraud that the handbook quotes and does not prove: the one behind Theorem 7.7.14, and the one that the paragraph after Corollary 7.10.32 uses through Theorem 7.7.15. Let $m = 1$. Then for each step $(\mathbb{G}, \mathbb{E})$ of index $p$ there is a positive system $\zeta$ such that $J$ is principal for $(\ell, \zeta)$.

Status: a claim with a written proof, checked by one referee. From A1, Theorem A1.4, with the referee's fix: the result is conditional on (G1) to (G4) and on the two quoted statements of Giraud, and neither is checked in this project. It is also part 3 of Corollary 7.11.2. No outside expert has read it.

This statement is not in Lean.

*First proof.* Pick $c \in \mathbb{E} \setminus \mathbb{G}^p$. Then $\mathbb{E} = \mathbb{G}^p(c)$ by Lemma 7.11.6, part 4. The paragraph after Corollary 7.10.32, applied to $\mathbb{F} = \mathbb{G}$, gives $c \in \mathcal{A}(\mathbb{G})$. So $\mathbb{G}^p(c) = \mathbb{G}^p(\zeta_j)$ for an entry $\zeta_j$ of a system $\zeta$. Then $\zeta_j \in \mathbb{E}$, and Lemma 7.11.7 with the other slot finishes the proof. $\square$

*Second proof.* This proof is explicit, and it shows that the two cases of Giraud are the two cases of Theorem 7.10.35.

Step 1: a polynomial. Let $(\xi, \eta)$ be a positive system, and write $\mathbb{E} = \mathbb{G}^p(c)$. Since $k(\xi, \eta)$ is dense, there is $c' \in k(\xi, \eta)$ with $\nu(c' - c) > C_c$, and Proposition 6.11.11, part 2, gives an automorphism $\varphi$ of the valued field with $\varphi(c) = c'$, so $\varphi(\mathbb{E}) = \mathbb{G}^p(c')$. Write $c' = h/b$ with $h, b \in k[\xi, \eta]$. Then $\mathbb{G}^p(c') = \mathbb{G}^p(b^pc') = \mathbb{G}^p(c'')$ with $c'' = hb^{p-1} \in k[\xi, \eta]$. Also $c'' \notin \mathbb{G}^p$, since $\varphi(c) \notin \mathbb{G}^p$, so $c'' \notin k[\xi^p, \eta^p]$. By Lemma 7.11.8 it is enough to treat $\mathbb{E}'' = \mathbb{G}^p(c'')$.

Step 2: the generator. Theorem 7.7.14 gives $n$ such that the generator $E$ of $c''$ on $R_n$ (Lemma 7.7.6) is in case (R) or in case (N). By Lemma 7.7.6, part 3, $\ker E = \mathbb{G}^p(c'') = \mathbb{E}''$, so $E$ lies in the line of $\mathbb{E}''$. Let $A_n = k[[\xi_n, \eta_n]]$.

Case (R). Theorem 7.7.7, part 1, gives a regular system of parameters $(x, y)$ of $R_n$ with $E = E(x)\partial_x$ and $E(x) \in R_n^\times \subseteq A_n^\times$. By Lemma 7.7.6, part 1, Lemma 7.7.5, part 4, and Proposition 6.12.4, $\zeta = (T, X) = (x, y)$ is a positive system with $k[[\zeta]] = A_n$. Then $J_{A_n}(E) = \langle E(y)/y, E(x)\rangle = \langle 0, E(x)\rangle = A_n$. This is case 1 of Theorem 7.10.35.

Case (N). By Lemma 7.7.6, part 8, $E$ is in case (N) on $A_n$. Theorem 7.7.7, part 2, gives a unit $\gamma$ and a regular system of parameters $(y_1, y_2)$ of $A_n$ with $\gamma E = \lambda_1y_1\partial_{y_1} + \lambda_2y_2\partial_{y_2}$ and $\lambda_1, \lambda_2 \in \mathbb{F}_p^\times$. Take $\zeta = (T, X) = (y_1, y_2)$, a positive system with ring $A_n$ (Lemma 7.7.6, part 1). Then $J_{A_n}(\gamma E) = \langle\lambda_2, \lambda_1y_1\rangle = A_n$, since $\lambda_2$ is a unit. This is case 2 of Theorem 7.10.35. $\square$

Lemma 7.7.5 builds the rings $R_n$ by charts of Proposition 7.11.12, after an exchange of the two entries when needed, which is allowed for $m = 1$. So, under the same hypotheses, for $m = 1$ and $\mathbb{E} = \mathbb{G}^p(c)$ with $c \in k[\zeta]$, finitely many charts and one formal change reach a principal $J$. This is Conjecture 7.11.19 below for $m = 1$, restricted to a polynomial $c$ in the starting chart.

#### The log dichotomy

**Theorem 7.11.16 (the log dichotomy).** Let $\zeta$ be a positive system with ring $A$, and let $D \in \ell$ be log-adapted and log-primitive with $I(D) \ne A$, that is, $D(T)(0) = 0$ and $u_i(0) = 0$ for each $i$. Then:

1. $D(T) \in (X_1, \dots, X_m)A + \mathfrak{m}_A^2$;
2. the map $L_D$ that $D$ induces on $\mathfrak{m}_A/\mathfrak{m}_A^2$ satisfies $L_D^2 = 0$.

So for a log-adapted, log-primitive $D$ exactly one of two things holds. Either $J_A(D) = A$, or $D$ is *log-nilpotent*: $D(\mathfrak{m}_A) \subseteq \mathfrak{m}_A$ and $L_D$ is nilpotent.

Status: a claim with a written proof, checked by one referee. From A1, Theorem A1.11. No outside expert has read it.

This statement is not in Lean.

*Proof.* We have $D(A) \subseteq A$, and $D(\mathfrak{m}_A) \subseteq \mathfrak{m}_A$ since $D(T), D(X_i) \in \mathfrak{m}_A$. So $D(\mathfrak{m}_A^2) \subseteq \mathfrak{m}_A^2$, and $L_D$ is defined. In the basis $\bar T, \bar X_1, \dots, \bar X_m$ we have $L_D(\bar X_i) = u_i(0)\bar X_i = 0$. Write $L_D(\bar T) = c_0\bar T + \bar w$ with $\bar w$ in the span of the $\bar X_i$. It is enough to show $c_0 = 0$. Then $L_D$ maps everything into the span of the $\bar X_i$ and kills that span, so $L_D^2 = 0$, and part 1 is the statement $c_0 = 0$. Assume $c_0 \ne 0$.

Step 1: $\kappa \in A$. By Lemma 7.11.6, part 2, $D^p = \kappa D$. Since $D(X_iA) \subseteq X_iA$, we have $D^p(X_i) = X_iv_i$ with $v_i \in A$, and $\kappa u_i = v_i$. Also $\kappa D(T) = D^p(T) \in A$. Some log-coefficient is not $0$, so $\kappa$ lies in the fraction field of $A$. Write $\kappa = a/b$ with $a$ and $b$ coprime. Then $b$ divides $D(T)$ and each $u_i$, so $b$ is a unit, since $D$ is log-primitive. Hence $\kappa \in A$.

Step 2: $\kappa(0) \ne 0$. As in Lemma 7.7.6, part 7, $L_D^p = \kappa(0)L_D$, because $(\kappa - \kappa(0))D(\mathfrak{m}_A) \subseteq \mathfrak{m}_A^2$. By induction, $L_D^n(\bar T) = c_0^n\bar T + c_0^{n-1}\bar w$ for $n \ge 1$. Comparing the coefficients of $\bar T$ in $L_D^p(\bar T) = \kappa(0)L_D(\bar T)$ gives $\kappa(0) = c_0^{p-1} \ne 0$.

Step 3: a rescaled derivation. The construction in the proof of Theorem 7.7.7, part 2, uses only that the ring is a formal power series ring over the algebraically closed field $k$. So it gives $\gamma \in A^\times$ with $\gamma^{p-1} = \kappa^{-1}$. Apply $D$ to $\gamma^{p-1}\kappa = 1$. Since $D(\kappa) = 0$, we get $(p - 1)\gamma^{p-2}\kappa D(\gamma) = 0$, so $D(\gamma) = 0$. Put $E_1 = \gamma D$. Then $E_1^p = \gamma^pD^p = \gamma^p\kappa D = \gamma D = E_1$.

Step 4: eigenvectors. The map $L_1 = \gamma(0)L_D$ satisfies $L_1^p = L_1$, so it is diagonalizable with eigenvalues in $\mathbb{F}_p$. Its eigenvalue on each $\bar X_i$ is $0$. The vector $\bar f_0 = \bar T + c_0^{-1}\bar w$ is an eigenvector with eigenvalue $\lambda_0 = \gamma(0)c_0 \ne 0$, and $\lambda_0 \in \mathbb{F}_p$. Let $f_0 = T + \sum_ib_iX_i$ represent $\bar f_0$. Put $y_0 = P_{\lambda_0}(E_1)(f_0)$ and $y_i = P_0(E_1)(X_i)$, with $P_a$ as in the proof of Proposition 7.11.11. As there, $E_1(y_0) = \lambda_0y_0$ and $y_0 \equiv f_0$ modulo $\mathfrak{m}_A^2$, because $P_{\lambda_0}(L_1)$ fixes $\bar f_0$. Also $E_1(y_i) = 0$ and $y_i \in X_i(1 + \mathfrak{m}_A)$, because $E_1 = \gamma D$ maps $X_iA$ into $X_i\mathfrak{m}_A$, since $u_i(0) = 0$. So $\zeta' = (y_0, y)$ is a regular system of parameters with $\nu(y_i) = \nu(X_i)$, and Proposition 6.12.4 makes it a positive system with ring $A$. By Lemma 7.10.30, part 1, $E_1 = \lambda_0y_0\partial_{y_0}$.

Step 5: the contradiction. By Lemma 7.11.10, part 4, $I(D)$ is the same for $\zeta$ and $\zeta'$. For $\zeta'$ it is generated by $\gamma^{-1}\lambda_0y_0$ and zeros, so it is $y_0A$. So the prime $y_0$ divides each log-coefficient of $D$ for $\zeta$, against log-primitivity. $\square$

In Theorem 7.7.7, part 2, for $m = 1$, the eigencoordinates choose a new divisor. Theorem 7.11.16 shows that, with the divisor $X_1 \cdots X_m = 0$ fixed up to units, a log-primitive line is either log-smooth, with $J = A$, or has a nilpotent linear part. Formal changes that keep the divisor cannot repair a log-nilpotent point. Only charts that change the divisor can: an $X$-chart, a $T$-blowup with its translation, or a new choice of the $X$-slots.

**Proposition 7.11.17 (modules free of $T$).** Let $\zeta$ be a positive system with ring $A$. Assume that the generators of $J_A(D)$ are $\lambda h_0, \dots, \lambda h_m$, with one common $\lambda \in \mathbb{G}^\times$ and with $h_l \in k[[X]]$, the image under the embedding of Lemma 6.12.3 of $k[[Y_1, \dots, Y_m]]$. Then an $X$-chart with $A \subseteq A'$ makes $J_{A'}(D) = \lambda X^nA'$ principal, for some $n \in \mathbb{Z}^m$.

Status: a claim with a written proof, checked by one referee. From A1, Proposition A1.12, with the referee's fix: the factor $\lambda$ is common to all generators, and each $h_l$ lies in $k[[X]]$. No outside expert has read it.

This statement is not in Lean.

*Proof.* Order $\mathbb{Z}^m$ by $\gamma \mapsto \nu(X^\gamma)$. This map is injective, since the values $\nu(X_i)$ are independent over $\mathbb{Q}$.

Step 1: exponents. For each $h_l \ne 0$, the lemma of Dickson gives finitely many minimal exponents $\beta_{l,1}, \dots, \beta_{l,r_l}$ of its support, and each exponent of the support dominates one of them. So $h_l = \sum_jX^{\beta_{l,j}}g_{l,j}$ with $g_{l,j} \in k[[X]]$. Let $\beta_{l,1}$ be the one of least value. It is the unique exponent of least value in the support, so we may take $g_{l,1}(0) \ne 0$. Let $l_0$ minimize $\nu(X^{\beta_{l,1}})$.

Step 2: the lattice lemma. Apply Volume 5, Lemma 2.1.4, as quoted in the proof of Proposition 6.12.10, to the finite set of positive elements made of the vectors $e_i$, the nonzero vectors $\beta_{l,j} - \beta_{l,1}$, and the nonzero vectors $\beta_{l,1} - \beta_{l_0,1}$. It gives a basis $e'_1, \dots, e'_m$ of $\mathbb{Z}^m$ with $\nu(X^{e'_k}) > 0$ such that each listed vector is a combination of the $e'_k$ with coefficients in $\mathbb{N}$. Put $X'_k = X^{e'_k}$. As in the proof of Proposition 6.12.10, $(T, X')$ is a positive system.

Step 3: the new ring. Each $X_i$ is a monomial in $X'$ with exponent in $\mathbb{N}^m \setminus 0$. So $A \subseteq A'$ and $A^\times \subseteq A'^\times$ by Proposition 7.11.12, part 5. Then $h_l = X^{\beta_{l,1}}(g_{l,1} + \sum_{j \ge 2}X'^{n_{l,j}}g_{l,j})$ with $n_{l,j} \in \mathbb{N}^m \setminus 0$, which is $X^{\beta_{l,1}}$ times a unit of $A'$. Also $X^{\beta_{l,1}} = X^{\beta_{l_0,1}}X'^{n'_l}$ with $n'_l \in \mathbb{N}^m$.

Step 4. By Proposition 7.11.12, part 1, $J_{A'}(D) = J_A(D) \cdot A' = \lambda X^{\beta_{l_0,1}}A'$. $\square$

So a module free of $T$ is principalized by the lattice lemma. All the difficulty lies in the dependence of the module on $T$.

**Example 7.11.18 (two lines for $m = 2$).** Let $m = 2$, and let $\zeta = (T, X_1, X_2)$ be a positive system with ring $A$ and $\nu(T) > \nu(X_1)$.

1. *A chart chosen by $\nu$ can destroy $J = A$.* Put $S = T + X_2$. Then $(S, X_1, X_2)$ is a positive system with ring $A$ (Proposition 6.12.4), and a $p$-basis. Put $\mathbb{E} = \mathbb{G}^p(X_1/S, X_2)$, of index $p$. The derivation $D = S\partial_S + X_1\partial_{X_1}$, in the $p$-basis $(S, X_1, X_2)$, kills $X_1/S$ and $X_2$, so it spans $\ell$. In $\zeta$ we have $D(T) = T + X_2$, $D(X_1) = X_1$ and $D(X_2) = 0$, so $J_A(D) = A$. The chart that $\nu$ chooses is $T_1 = T/X_1$, with $\nu(T_1) > 0$. By Proposition 7.11.12, part 2, $D(T_1) = X_2/X_1$, so $J_{A_1}(D) = X_1^{-1}(X_1, X_2)A_1$. This is not principal, since $X_1$ and $X_2$ are part of a regular system of parameters of $A_1$. The log-primitive element is $D_1 = X_1D$, with $D_1(T_1) = X_2$, $D_1(X_1) = X_1^2$ and $D_1(X_2) = 0$. It is log-nilpotent, as Theorem 7.11.16 predicts. One more $X$-chart repairs it. If $\nu(X_2) > \nu(X_1)$, put $X_2 = X_1X'_2$. Then $D(X'_2)/X'_2 = -1$ and $J = A$. If $\nu(X_1) > \nu(X_2)$, put $X_1 = X_2X'_1$. Then $D_1(T_1) = X_2$ and $D_1(X'_1)/X'_1 = X_2X'_1$, so $I(D_1) = X_2A$ and $I(D_1/X_2) = A$. This is Proposition 7.11.17.
2. *A line defined over $A$ whose log-primitive element is log-nilpotent.* Let $D = \partial_{X_1} + T\partial_{X_2}$. The derivations $\partial_{X_1}$ and $T\partial_{X_2}$ commute and have $p$-th power $0$, so $D^p = 0$. Also $D(T) = 0$ and $D(X_2 - TX_1) = T - T = 0$. So $D$ spans the line of $\mathbb{E} = \mathbb{G}^p(T, X_2 - TX_1)$, which has index $p$, since $(T, X_1, X_2 - TX_1)$ is a $p$-basis. The line is defined over $A$. But $J_A(D) = \langle 1/X_1, T/X_2\rangle$ is not principal, since neither $TX_1/X_2$ nor $X_2/(TX_1)$ lies in $A$. The log-primitive element $X_1X_2D$ has the log-coefficients $0$, $X_2$ and $X_1T$, and it is log-nilpotent. Write $\nu(T) = q_1\nu(X_1) + q_2\nu(X_2)$ with $q_1, q_2 \in \mathbb{Q}$. A single move makes $J$ principal.
   - If $\nu(X_2) < \nu(TX_1)$, or if $\nu(X_2) > \nu(TX_1)$ and $q_2 \ne 0$, then $(T, X_1, Y)$ with $Y = X_2 - TX_1$ is a positive system with ring $A$ (Proposition 6.12.4), since $\nu(X_1)$ and $\nu(Y)$ are independent over $\mathbb{Q}$ in both subcases. Since $D(Y) = 0$, $J = X_1^{-1}A$. This move is a formal change, not a chart.
   - If $\nu(X_2) > \nu(TX_1)$ and $q_2 = 0$, take $X'_2 = X_2/T$. The $X$-values $\nu(X_1)$ and $\nu(X_2) - q_1\nu(X_1)$ are independent, and $D(X'_2) = 1$. Then take $X''_2 = X'_2/X_1$, of positive value by the hypothesis of the case. This gives $J = \langle 1/X_1, 1/X'_2\rangle = (X_1X''_2)^{-1}A''$.
   - If $\nu(X_2) = \nu(TX_1)$, then $\nu(X_2) > \nu(X_1)$, and $TX_1/X_2$ has a residue $\lambda \ne 0$. Put $T'' = TX_1/X_2 - \lambda$, with the system $(T'', X_1, X_2)$. Then $D(T'') = (T/X_2)(1 - \lambda - T'')$ and $T/X_2 = (T'' + \lambda)/X_1$, so $J = X_1^{-1}A''$.

Status: a claim with a written proof, checked by one referee. From A1, Example A1.13, with the referee's fix in part 2: the move in the first case is the formal change $Y = X_2 - TX_1$, which is not a chart. No outside expert has read it.

This statement is not in Lean.

#### The straightening conjecture

**Conjecture 7.11.19 (straightening of $p$-closed lines).** Let $\zeta$ be a positive system of $\mathbb{G}$ over whose ring the line $\ell$ is defined. Then a finite sequence of the following moves reaches a positive system $\zeta'$ with $I_{\zeta'}(\ell) = k[[\zeta']]$: formal changes (Proposition 6.12.4), $X$-charts, $T$-blowups and translations, and full monomial changes (Proposition 7.11.12, parts 1 to 4).

Status: an open conjecture. From A1, Conjecture A1.C1.

This statement is not in Lean.

By Proposition 7.11.4, part 4, each line is conjugate to a line defined over the ring of a positive system, and by Theorem 7.11.5 it is enough to treat polynomial lines in one chart. So Conjecture 7.11.19 for these lines gives (J$_m$), and then (UP$_m$) by Theorem 7.10.35 and Proposition 7.10.33. The referee checked this implication. The evidence is weak. For $m = 1$ the conjecture holds under (G1) to (G4) and the quoted statements of Giraud, and only for $\mathbb{E} = \mathbb{G}^p(c)$ with $c \in k[\zeta]$ in the starting chart (after Proposition 7.11.15). The general case for $m = 1$ goes through an automorphism $\varphi$, and $\varphi$ is not one of the moves. For $m \ge 2$ the evidence is Proposition 7.11.17, Example 7.11.18, and Example 7.10.36.

**Remark 7.11.20 (the obstruction).** By Theorem 7.11.16, the case left open by Conjecture 7.11.19 is the log-nilpotent one: $D(T) \in (X) + \mathfrak{m}_A^2$, each $u_i \in \mathfrak{m}_A$, and $L_D^2 = 0$. For such points we know no invariant that drops under the moves. Example 7.11.18, part 1, shows that the chart chosen by $\nu$ can raise the order of the log-coefficient ideal from $0$ to $1$. So the usual order of the ideal does not decrease along the moves. This is the side of the vector field of the obstruction that the next part finds for the element $c$. This remark records a gap. It is not a theorem.


### The hypersurface view

Here we look at $c$ as the equation $W^p = c$ of a hypersurface, as in the resolution programme of [HP19a] and [HP19b]. The aim is a monomial form $c = g^p + h^p\zeta^a u$ in a positive system $\zeta$, with $a \notin p\mathbb{Z}^{m+1}$ and $u$ a unit. By Proposition 6.12.7 such a form gives $c \in \mathcal{G}(\mathbb{F})$. First we study the good rings of Definition 7.5.32 under blowups along $\nu$. Then we study chains of Perron steps with translations.

#### Good rings along $\nu$

In this subsection $L$ is a field in the Setting (Definition 7.1.1) with rational rank $m$ and $\operatorname{trdeg}_k L = m + 1$. A good ring of $L$ is as in Definition 7.5.32. We call its parameters $(x_1, \dots, x_m, t)$ with $\mathbb{Q}$-independent values $\nu(x_i)$ the *designated* parameters.

Let $S$ be a regular local ring of $L$ of dimension $m + 1$ with regular parameters $z_0, \dots, z_m$. The *point blowup of $S$ along $\nu$* is the following ring. Choose $j$ with $\nu(z_j) = \min_i \nu(z_i)$. For $i \ne j$ put $\xi_i = z_i/z_j$, with residue $\lambda_i \in k$. Let $C = S[\xi_i : i \ne j]$, and let $S' = C_{\mathfrak{m}_L \cap C}$. Let $\Sigma$ be a set of $s \ge 2$ indices. The *blowup along $\nu$ at the center $(z_i : i \in \Sigma)$* is the same construction, with $j \in \Sigma$ of least value on $\Sigma$, and with the ratios $\xi_i$ for $i \in \Sigma \setminus \{j\}$ only.

**Lemma 7.11.21 (good rings and the rank of the parameter values).** Let $S$ be a regular local ring of $L$ of dimension $m + 1$, essentially of finite type over $k$, with fraction field $L$ and dominated by $\nu$. Then $S$ is a good ring of $L$ if and only if some regular system of parameters $z_0, \dots, z_m$ of $S$ has values that span a $\mathbb{Q}$-vector space of dimension $m$.

*Proof.* Assume that the values $\nu(z_0), \dots, \nu(z_m)$ span a $\mathbb{Q}$-space $V$ of dimension $m$. A spanning family of a finite-dimensional vector space contains a basis. So there is $i_0$ such that the $m$ values $\nu(z_i)$, $i \ne i_0$, are a basis of $V$. Put $t = z_{i_0}$, and let $x$ be the other $z_i$. Then $(x, t)$ is a regular system of parameters, and the values $\nu(x)$ are linearly independent over $\mathbb{Q}$. The other conditions of Definition 7.5.32 are hypotheses. Conversely, let $S$ be good with designated parameters $(x, t)$. Their values lie in $\Gamma \otimes \mathbb{Q}$, which has dimension $m$. They contain the $m$ independent values $\nu(x_i)$. So they span a space of dimension $m$. $\square$

Status: a claim with a written proof, checked by one referee. From A2, Result A2.1, with the converse from its comment. It restates Definition 7.5.32. No outside expert has read it.

This statement is not in Lean.

The existential quantifier matters. In the good ring $k[T, x_1, x_2]_{(T, x_1, x_2)}$ of Example 7.7.28, the regular system $(T, y_+, y_-)$ has the values $(1/p, 1, 1)$, which span a space of dimension $1$. For *weak* local uniformization, which gives one regular local ring that contains given elements, the gap between local uniformization and a good ring is exactly the rank condition of Lemma 7.11.21. *Embedded* local uniformization closes this gap. Pick $z_1, \dots, z_m \in L$ with independent values, and ask that each $z_i$ be a monomial in a regular system of parameters $y_0, \dots, y_m$ times a unit. Then each $\nu(z_i)$ is an integer combination of the $\nu(y_l)$, so the span of the $\nu(y_l)$ has dimension $m$, and Lemma 7.11.21 applies. A monomial change of parameters does not change the $\mathbb{Q}$-span of the parameter values, because the old values and the new values are integer combinations of each other. So the rank can grow only at translations.

**Proposition 7.11.22 (blowups of good rings along $\nu$).** Let $S$ be a good ring of $L$ with designated parameters $(x_1, \dots, x_m, t)$, and let $S'$ be the point blowup of $S$ along $\nu$.

1. $S'$ is a good ring of $L$, and $S \subseteq S'$.
2. At most one ratio $\xi_i$ has a nonzero residue. If one does, then for a suitable choice of $j$ we have $z_j = x_j$ and $\nu(t) = \nu(x_j)$, and $S'$ has the regular parameters $x_j$, $x_i/x_j$ for $i \ne j$, and $t' = t/x_j - \lambda$ with $\lambda \in k^\times$.
3. If no ratio has a nonzero residue, then the regular parameters of $S'$ are $z_j$ and the $z_i/z_j$, with no translation.
4. Let $\Sigma$ be a set of $s \ge 2$ of the designated parameters, and let $S'$ be the blowup of $S$ along $\nu$ at the center $(\Sigma)$. Choose $z_j$ among the $x$-parameters of least value on $\Sigma$ whenever one of them has the least value. Then $S'$ is a good ring of $L$, $S \subseteq S'$, and at most one ratio has a nonzero residue. If one does, it is $t/x_j - \lambda$ with $\nu(t) = \nu(x_j)$. For $s = m + 1$ this is parts 1 to 3.

*Proof.* We prove part 4. Parts 1 to 3 are the case $s = m + 1$. Write the designated parameters as $z_0, \dots, z_m$. For $i \in \Sigma \setminus \{j\}$ we have $\nu(\xi_i) = \nu(z_i) - \nu(z_j) \ge 0$, so $\xi_i$ has a residue $\lambda_i$.

Regularity. Apply the chart lemma, Lemma 7.5.33, with $R = S$, $d = n = m + 1$ and $e = s - 1$. Use the ratios $\xi_i$ for $i \in \Sigma \setminus \{j\}$, the $c = s - 1$ relations $h_i = z_i - z_jX_i$ for $i \in \Sigma \setminus \{j\}$, and the $n = m + 1$ elements $z_j$, $X_i - \lambda_i$ for $i \in \Sigma \setminus \{j\}$, and $z_l$ for $l \notin \Sigma$. Then $c + n = d + e$. The ideal generated by the relations and these elements contains $z_j$, the $z_l$ with $l \notin \Sigma$, the $X_i - \lambda_i$, and $z_i = h_i + z_jX_i$. So it is the ideal that the lemma requires. The ring $C$ contains $S$, so its fraction field is $L$. By Lemma 7.5.33, $S'$ is a regular local ring of dimension $m + 1$, essentially of finite type over $k$, dominated by $\nu$, with fraction field $L$ and with $S \subseteq S'$. Its regular parameters are $z_j$, the $\xi_i - \lambda_i$ for $i \in \Sigma \setminus \{j\}$, and the $z_l$ for $l \notin \Sigma$.

Residues. We have $\lambda_i \ne 0$ if and only if $\nu(z_i) = \nu(z_j)$. The values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$, so they are pairwise distinct. So two designated parameters can have equal values only if they are $t$ and one $x_l$. Thus at most one $i$ has $\lambda_i \ne 0$. If there is one, then $t$ and $x_l$ both have the least value on $\Sigma$, and by our choice $z_j = x_l$. So the translated ratio is $t/x_l - \lambda$. The ring $S'$ does not depend on the choice of $j$ among the indices of least value, because the ratio of two parameters of equal value is a unit of $S'$.

Goodness. There are three cases. The $z_l$ with $l \notin \Sigma$ do not change.

- $z_j = x_j$ with no tie. The new $x$-values are $\nu(x_j)$, the $\nu(x_i) - \nu(x_j)$ for $x_i \in \Sigma$ with $i \ne j$, and the $\nu(x_l)$ for $x_l \notin \Sigma$. They are the image of the basis $\nu(x_1), \dots, \nu(x_m)$ under a matrix in $GL_m(\mathbb{Z})$. So they are linearly independent over $\mathbb{Q}$.
- $z_j = x_j$ tied with $t$. The same $m$ values work, with $t' = t/x_j - \lambda$ in place of $t$.
- $z_j = t$. The new values $\nu(t)$, the $\nu(x_i) - \nu(t)$ for $x_i \in \Sigma$, and the $\nu(x_l)$ for $x_l \notin \Sigma$ span the same $\mathbb{Q}$-space as the old values. That space is $\Gamma \otimes \mathbb{Q}$, of dimension $m$. Lemma 7.11.21 applies.

$\square$

Status: a claim with a written proof, checked by one referee. From A2, Result A2.2. It is an application of the chart lemma. No outside expert has read it.

This statement is not in Lean.

In the language of [HP19b], a chart sends $x_1 \mapsto x_1$ and $x_i \mapsto x_1(x_i + t_i)$ for $i$ in a set $T$ of the chart index and the translated indices. If the subordinate parameters of [HP19b] are the designated parameters, then Proposition 7.11.22 says $|T| \le 2$, and if $|T| = 2$, then $T = \{x_j, t\}$. For a center spanned by members of another regular system of parameters, the chart lemma still gives a regular local ring, but its goodness is not proved: the three cases above use the independence of the $x$-part. The system $(T, y_+, y_-)$ of Example 7.7.28 shows that another system need not have it.

#### A pointwise monomial form

Now $\zeta$ is a positive system of $\mathbb{F}$ and $A = k[[\zeta]]$. Each $c \in A$ has an expansion $c = \sum_\alpha c_\alpha\zeta^\alpha$ through the map $\varepsilon$ of Lemma 6.12.3.

**Proposition 7.11.23 (the cleaning criterion).** Let $c = \sum_\alpha c_\alpha\zeta^\alpha \in A \setminus \mathbb{F}^p$. Put
$$g = \sum_{\alpha \in p\mathbb{N}^{m+1}} c_\alpha^{1/p}\zeta^{\alpha/p} \in A, \qquad F_c = c - g^p.$$

1. $F_c \ne 0$, and $F_c$ is *clean*: no exponent in $p\mathbb{N}^{m+1}$ occurs in its expansion. Also $c \in \mathcal{G}(\mathbb{F})$ if and only if $F_c \in \mathcal{G}(\mathbb{F})$.
2. If $F_c = \zeta^r u$ with $r \in \mathbb{N}^{m+1}$ and $u \in A^\times$, then $r \notin p\mathbb{Z}^{m+1}$ and $c \in \mathcal{G}(\mathbb{F})$.

*Proof.* (1) Frobenius is a ring endomorphism of $k[[Y]]$, and it is continuous for the $\mathfrak{m}$-adic topology. Since $k$ is perfect, $(\sum_\beta a_\beta Y^\beta)^p = \sum_\beta a_\beta^pY^{p\beta}$ with $a_\beta = c_{p\beta}^{1/p}$. The map $\varepsilon$ is a ring homomorphism (Lemma 6.12.3). So $g^p = \sum_{\alpha \in p\mathbb{N}^{m+1}} c_\alpha\zeta^\alpha$, and $F_c = \sum_{\alpha \notin p\mathbb{N}^{m+1}} c_\alpha\zeta^\alpha$ is clean. If $F_c = 0$, then $c = g^p \in \mathbb{F}^p$, which is false. The equivalence is Proposition 7.4.28, part 3, with $a = 1$ and $b = -g$.

(2) Write $u = \sum_\beta u_\beta\zeta^\beta$ with $u_0 \ne 0$. By the uniqueness of expansions (Lemma 6.12.3, part 2), the coefficient of $\zeta^r$ in $\zeta^r u$ is $u_0 \ne 0$. Since $F_c$ is clean, $r \notin p\mathbb{N}^{m+1}$, so $r \notin p\mathbb{Z}^{m+1}$. Then $c = g^p + 1^p\zeta^r u$, and Proposition 6.12.7 gives $c \in \mathcal{G}(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked by one referee. From A2, Result A2.3, with the referee's fixes to its comment, which we apply in the paragraph below. No outside expert has read it.

This statement is not in Lean.

In the terms of [HP19a, Section 2] and [HP19b], take the divisor $V(\zeta_0 \cdots \zeta_m)$, the ideal $J = (z^p + F_c)$ with $z = W - g$, and $F_c = \zeta^r G$ with $r_i = \operatorname{ord}_{\zeta_i}F_c$. The coefficient ideal of $J$ is $(F_c^{(p-1)!})$. So the residual order in the normalization of [HP19b] is $(p-1)!\operatorname{ord}G$. It vanishes exactly when $\operatorname{ord}G = 0$. So Proposition 7.11.23 says: residual order $0$ in some positive system gives $c \in \mathcal{G}(\mathbb{F})$. It is a pointwise variant of the sufficient condition after Remark 6.12.14, not a special case of it. That condition uses good rings of the fixed field $k(T, X)$, while Proposition 7.11.23 uses any positive system.

**Lemma 7.11.24 (a monomial form survives one translation).** Let $w_0, \dots, w_m \in \mathbb{F}^\times$ with $w_0 = \lambda + w'_0$, where $\lambda \in k^\times$ and $\nu(w'_0) > 0$. Let $a \in \mathbb{Z}^{m+1} \setminus p\mathbb{Z}^{m+1}$, let $g, h \in \mathbb{F}$ with $h \ne 0$, and let $c = g^p + h^pw^a$. Then there are $g' \in \mathbb{F}$, $a' \in \mathbb{Z}^{m+1} \setminus p\mathbb{Z}^{m+1}$ and $\Psi \in k[[Y]]$ with $\Psi(0) \ne 0$ such that
$$c = g'^p + h^p\, w_0'^{\,a'_0}w_1^{a'_1}\cdots w_m^{a'_m}\,\Psi(w'_0).$$
Here $\Psi(w'_0)$ is the limit of the partial sums. It exists because $\mathbb{F}$ is complete and $\nu(w'_0) > 0$. The evaluation $k[[Y]] \to \mathbb{F}$, $Y \mapsto w'_0$, is a ring homomorphism, by the proof of Lemma 6.12.3, part 1, with one variable.

*Proof.* Put $\Phi(Y) = \lambda^{a_0}\sum_{j \ge 0}\binom{a_0}{j}\lambda^{-j}Y^j \in k[[Y]]$. In $\mathbb{Z}[[Y]]$ we have $(1 + Y)^{a_0} = \sum_j\binom{a_0}{j}Y^j$ for every $a_0 \in \mathbb{Z}$. For $a_0 < 0$ this series is the inverse of the polynomial $(1 + Y)^{-a_0}$. So $\Phi(w'_0) = \lambda^{a_0}(1 + w'_0/\lambda)^{a_0} = w_0^{a_0}$. Put $\bar a = (a_1, \dots, a_m)$.

- Case 1: $\bar a \notin p\mathbb{Z}^m$. Then $c = g^p + h^pw_1^{a_1}\cdots w_m^{a_m}\Phi(w'_0)$. Take $g' = g$, $a' = (0, \bar a)$ and $\Psi = \Phi$. Here $\Psi(0) = \lambda^{a_0} \ne 0$.
- Case 2: $\bar a = p\bar b$. Then $p \nmid a_0$. Let $\mu = \lambda^{a_0/p} \in k$, so that $\mu^p = \lambda^{a_0}$, and write $\bar w^{\bar b} = w_1^{b_1}\cdots w_m^{b_m}$. Then $c = (g + h\mu\bar w^{\bar b})^p + h^p\bar w^{p\bar b}(\Phi(w'_0) - \Phi(0))$. Write $\Phi(Y) - \Phi(0) = Y\Psi(Y)$. Then $\Psi(0) = \Phi'(0) = a_0\lambda^{a_0 - 1}$, which is not $0$ in $k$, because $p \nmid a_0$ and $\lambda \ne 0$. So $c = g'^p + h^pw'_0\bar w^{p\bar b}\Psi(w'_0)$ with $a' = (1, p\bar b) \notin p\mathbb{Z}^{m+1}$.

$\square$

Status: a claim with a written proof, checked by one referee. From A2, Result A2.4. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.25 (one Perron step and one translation).** Let $\zeta$ be a positive system, $A = k[[\zeta]]$, and let $z = (z_0, \dots, z_m)$ be a regular system of parameters of $A$. Let $c = g^p + h^pz^a u$ with $a \notin p\mathbb{Z}^{m+1}$, $h \ne 0$ and $u \in A^\times$. Let $C \in GL_{m+1}(\mathbb{Z})$ have entries $\ge 0$. Let $w_0 = \lambda + w'_0$ and $w_1, \dots, w_m \in \mathbb{F}^\times$, and assume:

- $z_i = w_0^{C_{i0}}w_1^{C_{i1}}\cdots w_m^{C_{im}}$ for each $i$;
- $\lambda \in k^\times$;
- $(C_{i1}, \dots, C_{im}) \ne 0$ for each $i$;
- $\zeta' = (w'_0, w_1, \dots, w_m)$ is a positive system after a reordering.

Put $a'' = C^{\mathsf T}a$ and $\bar a'' = (a''_1, \dots, a''_m)$. Then $c \in \mathcal{G}(\mathbb{F})$ in each of the following cases:

1. $\bar a'' \notin p\mathbb{Z}^m$, for any unit $u$;
2. $\bar a'' \in p\mathbb{Z}^m$ and $u \in k^\times$.

Corollary 7.11.37 adds more cases with $\bar a'' \in p\mathbb{Z}^m$.

*Proof.* Step 1. We have $z^a = w^{a''}$, since $a''_l = \sum_i a_iC_{il}$. The matrix $C$ is invertible over $\mathbb{Z}$, so it is invertible modulo $p$. So $a'' \notin p\mathbb{Z}^{m+1}$.

Step 2. Let $A' = k[[\zeta']]$, with its map $\varepsilon'$. The ring $A'$ and its units do not depend on the order of the entries of $\zeta'$. Since $z$ is a regular system of parameters of $A$, there is a $k$-automorphism $\psi$ of $k[[Y]]$ with $\varepsilon(\psi(Y_i)) = z_i$ (proof of Proposition 6.12.4). Put $\varepsilon_z = \varepsilon \circ \psi$. Let $\varphi \colon k[[Y]] \to k[[Y']]$ send $Y_i$ to $(\lambda + Y'_0)^{C_{i0}}Y_1'^{C_{i1}}\cdots Y_m'^{C_{im}}$. Some $C_{il}$ with $l \ge 1$ is positive, so each image lies in the maximal ideal. So $\varphi$ is a well-defined continuous local homomorphism, and it maps units to units. The maps $\varepsilon' \circ \varphi$ and $\varepsilon_z$ agree on polynomials. Both send $\mathfrak{m}^n$ to elements of value $\ge n\mu''$ for some $\mu'' > 0$. The uniqueness argument of Lemma 6.12.3, part 1, uses only such a bound. So the two maps are equal, and $u$ is a unit $u'$ of $A'$.

Step 3. Now $c = g^p + h^pw^{a''}u'$. In case 1, $\Phi(w'_0) = w_0^{a''_0}$ as in the proof of Lemma 7.11.24. So $c = g^p + h^p\zeta'^{(0, \bar a'')}\Phi(w'_0)u'$. The element $\Phi(w'_0)u'$ lies in $A'$ and has value $0$, so it is a unit of $A'$. In case 2, $u = \kappa^p$ with $\kappa \in k^\times$, because $k$ is perfect. So $c = g^p + (h\kappa)^pw^{a''}$, and Lemma 7.11.24 gives $c = g'^p + (h\kappa)^p\zeta'^{a'}\Psi(w'_0)$ with $a' \notin p\mathbb{Z}^{m+1}$ and $\Psi(w'_0)$ a unit of $A'$. In both cases the exponent is not in $p\mathbb{Z}^{m+1}$. Proposition 6.12.7 for $\zeta'$, reordered to a positive system with the exponent reordered in the same way, gives $c \in \mathcal{G}(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked by one referee. From A2, Result A2.5, in the cases that the second referee confirmed (A6, Corollary A6.10, and its review). The first proof of A2.5 also claimed the case $\bar a'' \in p\mathbb{Z}^m$ with any unit $u$. That step had a gap, and we do not claim that case. No outside expert has read it.

This statement is not in Lean.

The gap is real. In Example 7.7.28 take $a = (0, 1, p - 1)$ and $u = 1 + y_-$, so $c = y_+y_-^{p-1}(1 + y_-)$. With the matrix $C$ below, $a'' = (1, 0, p)$, so $\bar a'' \in p\mathbb{Z}^2$. The term left after the $p$-th power is $y_-^p(w'_0 + y_- + w'_0y_-)$. Its second factor has a linear part in two coordinates, so it is not a coordinate times a unit. Corollary 7.11.37 still gives $c \in \mathcal{G}(\mathbb{F})$ in this example.

In Example 7.7.28 the element $c = y_+y_-$ has the dependent values $(1/p, 1, 1)$ in the system $(T, y_+, y_-)$. Take $w = (y_+/y_-, T, y_-)$. Since $y_+/y_- = 1 + 2ix_2/y_-$ and $\nu(y_-) = \nu(x_1) = 1 < \sqrt2$, the residue of $w_0$ is $\lambda = 1$, and $w'_0 = 2ix_2/y_-$ has value $\sqrt2 - 1$. The matrix is
$$C = \begin{pmatrix}0&1&0\\1&0&1\\0&0&1\end{pmatrix},$$
with entries $\ge 0$ and $\det C = -1$. Each row has a nonzero entry in columns $1$ and $2$. In the order $(T; w'_0, y_-)$ the $X$-values $(\sqrt2 - 1, 1)$ are independent, and $k(T, w'_0, y_-) = k(T, x_1, x_2)$. So the reordered $\zeta'$ is a positive system. Here $a = (0, 1, 1)$ and $a'' = (1, 0, 2)$, so case 1 applies and gives $c = y_-^2(1 + w'_0)$. This agrees with the remark in Section 7.7 that the blowup $x'_2 = x_2/x_1$ fixes the example.

#### The valuative monomial form

**Conjecture 7.11.26 (valuative monomial form, VMF$_m$).** Let $\zeta$ be a positive system of $\mathbb{F}$, and let $c \in k[\zeta] \setminus k[\zeta^p]$. Put $R = k(\zeta)$. It is in the Setting (Lemma 6.11.9), and $S_0 = k[\zeta]_{(\zeta)}$ is a good ring of $R$ with designated parameters $x = (\zeta_1, \dots, \zeta_m)$ and $t = \zeta_0$. Then there are:

- a finite chain $S_0 \subseteq S_1 \subseteq \dots \subseteq S_N$, where $S_i$ is the blowup of $S_{i-1}$ along $\nu$ at a center spanned by $s \ge 2$ of the designated parameters of $S_{i-1}$, and the designated parameters of $S_i$ are those of the proof of Proposition 7.11.22, part 4;
- a positive system $\zeta'$ that is a regular system of parameters of $k[[t_N, x_N]]$, where $(x_N, t_N)$ are the designated parameters of $S_N$;
- $g, h \in \mathbb{F}$ with $h \ne 0$, $a \notin p\mathbb{Z}^{m+1}$ and $u \in k[[\zeta']]^\times$;

such that $c = g^p + h^p\zeta'^a u$.

Status: an open conjecture. From A2, Conjecture A2.6, with the referee's fix: each ring $S_i$ is good by Proposition 7.11.22, part 4, and this is proved only because the centers are spanned by designated parameters.

This statement is not in Lean.

Lemma 6.12.12 puts $S_N$ in $k[[t_N, x_N]] \subseteq \mathbb{F}$, and the passage to $\zeta'$ is a formal change of coordinates (Proposition 6.12.4). The conjecture implies (UP$_m$). For each $c \in k[\zeta] \setminus k[\zeta^p]$, Proposition 6.12.7, applied to $\zeta'$ with the exponent $a$, gives $c \in \mathcal{G}(\mathbb{F})$. Proposition 6.12.11, part 2, holds for one system $\zeta$, which can be taken positive (Section 6.12), and it then gives $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. This is (UP) for $\mathbb{F}$, by the proof of Corollary 6.12.2, part 1. The blowup chain plays no role in the implication. Only the final $\zeta'$ matters. Neither proposition uses Proposition 7.4.28, part 5, or Theorem 3.47.2, so the implication does not depend on case (a) of Theorem 3.47.2. The referee checked this implication. The conjecture also implies (NF) for each $c \in k[\zeta] \setminus k[\zeta^p]$. We do not claim that it is stronger than (NF). For $m = 2$ we do not know whether [CP09], which treats the purely inseparable coverings $z^p = f$ of regular threefolds, gives this form.

**Theorem 7.11.27 (VMF$_1$ under (G1) to (G4)).** Assume the readings (G1) to (G4). Let $m = 1$, let $(\xi, \eta)$ be a positive system of $\mathbb{F}$, let $R_n$ be the rings of Lemma 7.7.5, and let $c \in k[\xi, \eta] \setminus k[\xi^p, \eta^p]$. Then there are $n_0 \ge 0$, a regular system of parameters $(x, y)$ of $R_{n_0}$, $g' \in R_{n_0}$, $b \in \mathbb{N}^2 \setminus p\mathbb{Z}^2$ and $u' \in R_{n_0}^\times$ with
$$c = g'^p + x^{b_1}y^{b_2}u'.$$
Also, $R_0 \subseteq R_1 \subseteq \dots \subseteq R_{n_0}$ is a chain as in Conjecture 7.11.26, $(x, y)$ is a positive system in either order and a regular system of parameters of $k[[\xi_{n_0}, \eta_{n_0}]] = k[[x, y]]$, and $u'$ is a unit of $k[[x, y]]$. So Conjecture 7.11.26 holds for $m = 1$, with $\zeta' = (x, y)$, $h = 1$ and $a = b$.

*Proof.* Step 1: the normal form at $R_{n_0}$. This is the first part of the proof of Theorem 7.7.14. By Proposition 6.12.11, part 1, $c \notin \mathbb{F}^p$, and $c$ is not a $p$-th power in $k[\xi, \eta]$. Giraud's hypothesis holds on $X_0 = \operatorname{Spec}k[\xi, \eta]$ and on each surface of a chain as in (G1) (proof of Theorem 7.7.14). Theorem 7.7.8 with (G1) and (G2) gives a chain $X_N \to \dots \to X_0$ such that condition (i) of Proposition 7.7.9 holds for $c$ at every point of $X_N$. Lemma 7.7.13 gives a closed point $Q \in X_N$ with residue field $k$ and $\mathcal{O}_{X_N, Q} = R_{n_0}$ for some $n_0 \le N$. Proposition 7.7.9 at $Q$ gives an affine open $\operatorname{Spec}B \ni Q$ and elements $g, x_1, \dots, x_r, u \in B$ with $c = g^p + x_1^{a(1)}\cdots x_r^{a(r)}u$ and conditions (a), (b), (c) at $Q$. These elements lie in $R_{n_0}$, a localization of $B$, and $u$ is a unit of $R_{n_0}$ in either reading (proof of Theorem 7.7.14). Let $\mathfrak{m}$ be the maximal ideal of $R_{n_0}$ and $u_0 = u(0) \in k$. Since $Q$ is closed with residue field $k$, (G3) and (G4) give:

- (a) $x_1, \dots, x_r$ is part of a regular system of parameters of $R_{n_0}$, so $r \le 2$;
- (c) either (c-1): $r \ge 1$, $p \nmid a(i)$ for some $i$, and $u$ is a unit; or (c-2): the classes of $x_1, \dots, x_r, u - u_0$ in $\mathfrak{m}/\mathfrak{m}^2$ are linearly independent over $k$.

We do not use condition (b). In a regular local ring of dimension $2$, two elements whose classes are a basis of $\mathfrak{m}/\mathfrak{m}^2$ are a regular system of parameters (Nakayama), and an element with a nonzero class is part of one (proof of Lemma 7.7.11).

Step 2: the cases. Since $k$ is perfect, $u_0^{1/p} \in k$.

- $r = 0$. By (G3), (c-1) fails, so (c-2) holds, and $y = u - u_0$ has a nonzero class. Choose $x$ such that $(x, y)$ is a regular system of parameters. Then $c = (g + u_0^{1/p})^p + y$, with exponent $(0, 1)$ and unit $1$.
- $r = 1$ under (c-1). Put $x = x_1$ and $e = a(1)$. Then $p \nmid e$, and $u$ is a unit. Complete $x$ to a regular system $(x, y)$. Then $c = g^p + x^eu$, with exponent $(e, 0)$.
- $r = 1$ under (c-2). Put $x = x_1$, $e = a(1)$ and $y = u - u_0$. The classes of $x$ and $y$ are a basis of $\mathfrak{m}/\mathfrak{m}^2$, so $(x, y)$ is a regular system of parameters, and $c = g^p + x^e(u_0 + y)$. If $u_0 = 0$, then $c = g^p + x^ey$, with exponent $(e, 1)$. If $u_0 \ne 0$ and $p \nmid e$, then $u_0 + y = u$ is a unit, and the exponent is $(e, 0)$. If $u_0 \ne 0$ and $p \mid e$, then $c = (g + u_0^{1/p}x^{e/p})^p + x^ey$, with exponent $(e, 1)$.
- $r = 2$. Put $x = x_1$ and $y = x_2$. By (a) they are a regular system of parameters. Under (G4), (c-2) would need three independent classes in the space $\mathfrak{m}/\mathfrak{m}^2$ of dimension $2$. So (c-1) holds: $u$ is a unit, and $p$ does not divide both $a(1)$ and $a(2)$. Then $c = g^p + x^{a(1)}y^{a(2)}u$.

In every case $c = g'^p + x^{b_1}y^{b_2}u'$ with $g' \in R_{n_0}$, $b \in \mathbb{N}^2 \setminus p\mathbb{Z}^2$, $u' \in R_{n_0}^\times$, and $(x, y)$ a regular system of parameters of $R_{n_0}$.

Step 3: the shape of Conjecture 7.11.26.

- The chain. By Lemma 7.7.5, part 2, $R_i = (B_z)_{P_z}$ with $B_z = R_{i-1}[\mathfrak{m}_{i-1}/z]$, where $z \in \{\xi_{i-1}, \eta_{i-1}\}$ has least value on $\mathfrak{m}_{i-1}$ and $P_z$ is the set of elements of positive value. Since $\mathfrak{m}_{i-1} = (\xi_{i-1}, \eta_{i-1})$, the ring $B_z$ is $R_{i-1}$ with the other parameter divided by $z$ adjoined, and $P_z = \mathfrak{m}_L \cap B_z$. This is the point blowup along $\nu$ at the center $(\xi_{i-1}, \eta_{i-1})$.
- Goodness. Each $R_i$ is a regular local ring of dimension $2$, a localization of $k[\xi_i, \eta_i]$, so it is essentially of finite type over $k$. Its fraction field is $k(\xi, \eta)$, and it is dominated by $\nu$ (Lemma 7.7.5, part 1). For $m = 1$ the condition of Definition 7.5.32 asks for one parameter with a nonzero value, and both parameters have positive values. So each $R_i$ is a good ring of $R = k(\xi, \eta)$, which is in the Setting (Lemma 6.11.9).
- The pair $(x, y)$ is a positive system in either order, by Lemma 7.7.6, part 1, with $R = R_{n_0}$.
- Units. Lemma 6.12.12, with the dense subfield $k(\xi, \eta)$ and the good ring $R_{n_0}$, gives $R_{n_0} \subseteq k[[x, y]]$, and each unit of $R_{n_0}$ is a unit of $k[[x, y]]$. So $u' \in k[[x, y]]^\times$.
- The power series ring. By Lemma 7.7.5, part 4, $R_{n_0} \subseteq A_{n_0} = k[[\xi_{n_0}, \eta_{n_0}]]$, and $\mathfrak{m}_{n_0}A_{n_0}$ is the maximal ideal of $A_{n_0}$. So $(x, y)$, which generates $\mathfrak{m}_{n_0}$, is a regular system of parameters of $A_{n_0}$. Proposition 6.12.4 gives $k[[x, y]] = A_{n_0}$.

$\square$

Status: a claim with a written proof, checked by two referees. From A2, Proposition A2.8. The first referee found that the note under-claimed: the statement is proved under (G1) to (G4), not only expected. A6, Proposition A6.13, checked each step again. The theorem depends on the quoted Theorem 7.7.8, with the corrections of Section 3.37, on Proposition 7.7.9, and on the readings (G1) to (G4). It does not use Lemmas 7.7.11 and 7.7.12 or Theorem 7.7.7. No outside expert has read it.

This statement is not in Lean.

With the implication after Conjecture 7.11.26, Theorem 7.11.27 gives (UP$_1$) under (G1) to (G4). This is Theorem 7.7.15, with the same inputs. The conclusion $\mathbb{F}^p(c) = \mathbb{F}^p(y)$ of Theorem 7.7.15 would not be enough for the monomial form. An element $a_0^p + a_1^py + a_2^py^2$ with $a_i \in \mathbb{F}$ need not be $g^p$ plus $h^p$ times a monomial times a unit of $k[[\zeta']]$. So the proof must go through Proposition 7.7.9. In Example 7.7.26, after two blowups, $c = \xi^3(1 + \xi\eta_2^2)$ has the shape of the case $r = 1$ under (c-1), with $e = 3$, for $p \ge 5$. In Example 7.7.24, $c = \xi\eta^{p-1}$ already has the shape of the case $r = 2$ in $R_0$, with exponent $(1, p - 1)$.

#### Chains of Perron steps

Proposition 7.11.25 treats one Perron step and one translation. To treat chains we need families that behave like systems but whose values may be dependent. In this subsection $Y = (Y_0, \dots, Y_m)$ are variables, $\mathfrak{m} = (Y)$ in $k[[Y]]$, and $e_l$ is the $l$-th unit vector. For a family $w$ and $b \in \mathbb{Z}^{m+1}$ we put $w^b = \prod_i w_i^{b_i}$. We write $C_c$ for the constant of Proposition 6.11.11, part 6.

**Definition 7.11.28 (positive dense systems, Perron steps, monomial data).**

1. A *positive dense system* of $\mathbb{F}$ is a family $w = (w_0, \dots, w_m)$ of elements of $\mathbb{F}$ with $\nu(w_i) > 0$ for each $i$ and with $k(w)$ dense in $\mathbb{F}$. We put $\mu(w) = \min_i\nu(w_i)$, and we let $r(w)$ be the dimension of the $\mathbb{Q}$-span $W(w)$ of $\nu(w_0), \dots, \nu(w_m)$.
2. A *Perron step with translations* from a positive dense system $w$ consists of a matrix $C \in GL_{m+1}(\mathbb{Z})$ with entries $\ge 0$, the elements $\tilde w_l = \prod_i w_i^{(C^{-1})_{li}}$, so that $w_i = \prod_l\tilde w_l^{C_{il}}$, which must satisfy $\nu(\tilde w_l) \ge 0$, the set $\Lambda = \{l : \nu(\tilde w_l) = 0\}$, and, for $l \in \Lambda$, the residue $\lambda_l \in k^\times$ of $\tilde w_l$. Put $\lambda_l = 0$ for $l \notin \Lambda$, and $w'_l = \tilde w_l - \lambda_l$ for each $l$. The step *raises the rank* if $r(w') > r(w)$.
3. Let $c \in \mathbb{F}$. *Monomial data* for $c$ is a triple $(w, b, U)$ with elements $G, H \in \mathbb{F}$, $H \ne 0$, such that $w$ is a positive dense system, $b \in \mathbb{Z}^{m+1} \setminus p\mathbb{Z}^{m+1}$, $U$ is a unit of the ring $A_w$ of Lemma 7.11.29, and $c = G^p + H^pw^bU$. Its *distance value* is $\sigma = \nu(c - G^p) = p\nu(H) + \langle b, \nu(w)\rangle$.

Each $w'_l$ in part 2 is nonzero. For $l \notin \Lambda$, $w'_l = \tilde w_l \ne 0$. For $l \in \Lambda$, $\tilde w_l$ is a Laurent monomial in $w$ whose exponent is row $l$ of $C^{-1}$, which is nonzero. The family $w$ is algebraically independent over $k$ (Lemma 7.11.29, part 2). So $\tilde w_l \notin k$, and $\tilde w_l \ne \lambda_l$. Hence $\nu(w'_l)$ is finite and positive.

Status: definitions. From A6, Definition A6.1, with the referee's fix: the reason that $w'_l \ne 0$ is stated.

**Lemma 7.11.29 (a positive dense system behaves like a system).** Let $w$ be a positive dense system.

1. There is exactly one $k$-algebra map $\varepsilon_w \colon k[[Y]] \to \mathbb{F}$ with $\varepsilon_w(Y_i) = w_i$ and $\nu(\varepsilon_w(f)) \ge n\mu(w)$ for $f \in \mathfrak{m}^n$. It is injective. We put $A_w = \varepsilon_w(k[[Y]])$.
2. The family $w$ is algebraically independent over $k$, and it is a $p$-basis of $\mathbb{F}$.
3. An element of $A_w$ is a unit of $A_w$ if and only if its value is $0$, if and only if its constant coefficient is nonzero.
4. After a reordering, $w$ is a positive system if and only if $r(w) = m$. In that case $A_w$ is the ring $k[[w]]$ of Lemma 6.12.3.

*Proof.* (1) The proof of Lemma 6.12.3, part 1, uses only that $\mathbb{F}$ is complete and that the values are positive with minimum $\mu$. So it gives existence and uniqueness here. The proof of Lemma 6.12.3, part 2, uses only these facts: the kernel is prime; $\mathbb{F}^p$ is complete; (F1); the closed field $\mathbb{F}^p(\ell)$ contains $k$ and the $w_i$, hence the dense field $k(w)$; and $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$. All of them hold for a positive dense system. So $\varepsilon_w$ is injective.

(2) Injectivity on $k[Y]$ is algebraic independence. The field $\mathbb{F}^p(w)$ is finite over the complete field $\mathbb{F}^p$, so it is closed by (F1). It contains $k = k^p$ and $w$, so it contains the dense field $k(w)$. So $\mathbb{F}^p(w) = \mathbb{F}$. Since $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$ and $w$ has $m + 1$ members, $w$ is $p$-independent.

(3) If $f(0) \ne 0$, then $f$ is invertible in $k[[Y]]$, so $\varepsilon_w(f)$ is a unit of value $0$. If $f(0) = 0$, then $f \in \mathfrak{m}$, and the value of $\varepsilon_w(f)$ is at least $\mu(w) > 0$.

(4) Definition 7.4.8 asks for algebraic independence, density, and $\mathbb{Q}$-independent values of the $m$ entries in the $X$-slots. The first two hold by (2) and by definition. The span $W(w)$ lies in $\Gamma \otimes \mathbb{Q}$, which has dimension $m$. So some $m$ of the values are independent if and only if $r(w) = m$. The statement on the ring is the uniqueness in (1). $\square$

Status: a claim with a written proof, checked by one referee. From A6, Lemma A6.2. No outside expert has read it.

This statement is not in Lean.

**Lemma 7.11.30 (regular systems, and absorbing a unit).** Let $w$ be a positive dense system.

1. Let $\psi$ be a $k$-automorphism of $k[[Y]]$, and put $w'_i = \varepsilon_w(\psi(Y_i))$. Then $w'$ is a positive dense system, $\varepsilon_{w'} = \varepsilon_w \circ \psi$, and $A_{w'} = A_w$.
2. Let $b \in \mathbb{Z}^{m+1}$ with $p \nmid b_j$, and let $U \in A_w^\times$. Choose $e \in \mathbb{Z}$ with $eb_j \equiv 1 \pmod p$, and let $\tilde w$ be $w$ with $w_j$ replaced by $w_jU^e$. Then $\tilde w$ is a positive dense system, $A_{\tilde w} = A_w$, $\nu(\tilde w_i) = \nu(w_i)$ for each $i$, and $\mathbb{F}^p(w^bU) = \mathbb{F}^p(\tilde w^b)$.
3. If $b \notin p\mathbb{Z}^{m+1}$ and $U \in A_w^\times$, then $w^bU \notin \mathbb{F}^p$.

*Proof.* (1) The $w'_i$ lie in $\varepsilon_w(\mathfrak{m})$, so their values are at least $\mu(w) > 0$. Since $\psi(\mathfrak{m}^n) = \mathfrak{m}^n$, the map $\varepsilon_w \circ \psi$ satisfies the bound of Lemma 7.11.29, part 1, with $\mu(w)$. For $f \in k[[Y]]$, the difference between $\varepsilon_w\psi(f)$ and the image of a truncation of $f$ in degrees $< n$ lies in $\varepsilon_w(\mathfrak{m}^n)$. So $k[w']$ is dense in $A_w$. The closure of $k(w')$ is a field that contains $A_w$, so it contains $k(w)$, and it is $\mathbb{F}$. So $w'$ is a positive dense system. The maps $\varepsilon_w \circ \psi$ and $\varepsilon_{w'}$ agree on $k[Y]$, and both satisfy a bound $\nu \ge n\min(\mu(w), \mu(w'))$ on $\mathfrak{m}^n$. The uniqueness argument of Lemma 6.12.3, part 1, gives equality.

(2) The map that sends $Y_j$ to $Y_j\varepsilon_w^{-1}(U)^e$ and fixes the other $Y_i$ is an automorphism of $k[[Y]]$, because $\varepsilon_w^{-1}(U)$ is a unit. So (1) applies. The values agree because $\nu(U) = 0$. Next, $\tilde w^b = w^bU^{eb_j} = w^bU \cdot U^{eb_j - 1}$, and $U^{eb_j - 1} = (U^q)^p$ with $q = (eb_j - 1)/p \in \mathbb{Z}$. This is a nonzero $p$-th power, so $\mathbb{F}^p(w^bU) = \mathbb{F}^p(\tilde w^b)$.

(3) By (2), $\mathbb{F}^p(w^bU) = \mathbb{F}^p(\tilde w^b)$. The family $\tilde w$ is a $p$-basis (Lemma 7.11.29, part 2). The element $\tilde w^b$ is a nonzero $p$-th power times $\tilde w^{\bar b}$, with $\bar b \in \{0, \dots, p - 1\}^{m+1}$ and $\bar b \ne 0$. The monomials $\tilde w^\beta$ with $\beta \in \{0, \dots, p - 1\}^{m+1}$ are a basis over $\mathbb{F}^p$. So $\tilde w^{\bar b} \notin \mathbb{F}^p$. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Lemma A6.3. No outside expert has read it.

This statement is not in Lean.

**Lemma 7.11.31 (a Perron step keeps a positive dense system).** Let $w$ be a positive dense system, and let a Perron step with translations $(C, \Lambda, \lambda)$ give $w'$.

1. For each $i$ there is $l \notin \Lambda$ with $C_{il} > 0$.
2. $w'$ is a positive dense system, and $k(w') = k(w)$.
3. The substitution $\varphi \colon k[[Y]] \to k[[Y']]$, $Y_i \mapsto \prod_l(\lambda_l + Y'_l)^{C_{il}}$, is a well-defined local homomorphism, and $\varepsilon_{w'} \circ \varphi = \varepsilon_w$. So $A_w \subseteq A_{w'}$, $A_w^\times \subseteq A_{w'}^\times$, and $\varepsilon_w(\mathfrak{m}) \subseteq I$, where $I = \varepsilon_{w'}((Y'_l : l \notin \Lambda))$.
4. $W(w)$ is the $\mathbb{Q}$-span of the $\nu(w'_l)$ with $l \notin \Lambda$. So $r(w) \le r(w') \le r(w) + |\Lambda|$. Also $|\Lambda| \le m + 1 - r(w)$.

*Proof.* (1) We have $\nu(w_i) = \sum_lC_{il}\nu(\tilde w_l) > 0$, and the terms with $l \in \Lambda$ vanish. So some $l \notin \Lambda$ has $C_{il} > 0$.

(2) For $l \notin \Lambda$, $\nu(w'_l) = \nu(\tilde w_l) > 0$. For $l \in \Lambda$, $w'_l \ne 0$ by the paragraph after Definition 7.11.28, and $\nu(w'_l) > 0$ because $\lambda_l$ is the residue of $\tilde w_l$. Since the $\lambda_l$ are in $k$, $k(w') = k(\tilde w)$. Each of the families $w$ and $\tilde w$ consists of Laurent monomials in the other, so $k(\tilde w) = k(w)$. So $k(w')$ is dense.

(3) By (1), $\varphi(Y_i)$ has a factor $Y_l'^{C_{il}}$ with $l \notin \Lambda$ and $C_{il} > 0$. So $\varphi(Y_i)$ lies in the ideal $(Y'_l : l \notin \Lambda)$, which lies in the maximal ideal. So substitution defines a local homomorphism. It maps $\mathfrak{m}^n$ into $\mathfrak{m}'^n$, and $\mathfrak{m}$ into the closed ideal $(Y'_l : l \notin \Lambda)$. Also $\varepsilon_{w'}(\varphi(Y_i)) = \prod_l\tilde w_l^{C_{il}} = w_i$. So $\varepsilon_{w'} \circ \varphi$ and $\varepsilon_w$ agree on $k[Y]$. Both satisfy a bound $\nu \ge n\min(\mu(w), \mu(w'))$ on $\mathfrak{m}^n$, so they are equal by the uniqueness argument of Lemma 6.12.3, part 1. Units of $A_w$ have value $0$, so they are units of $A_{w'}$ by Lemma 7.11.29, part 3.

(4) We have $\nu(w) = C\nu(\tilde w)$ with $C$ invertible over $\mathbb{Z}$. So $\nu(w)$ and $\nu(\tilde w)$ span the same space. That space is spanned by the $\nu(\tilde w_l) = \nu(w'_l)$ with $l \notin \Lambda$. The $|\Lambda|$ values $\nu(w'_l)$ with $l \in \Lambda$ raise the dimension by at most $|\Lambda|$. The $m + 1 - |\Lambda|$ nonzero entries of $\nu(\tilde w)$ span $W(w)$, so $m + 1 - |\Lambda| \ge r(w)$. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Lemma A6.4, with the referee's fix on $w'_l \ne 0$. No outside expert has read it.

This statement is not in Lean.

**Lemma 7.11.32 (bookkeeping along a step).** Let $(w, b, U)$ with $G, H$ be monomial data for $c$, and let a Perron step give $w'$. Put $\beta = C^{\mathsf T}b$, let $b'$ be $\beta$ with the entries in $\Lambda$ set to $0$, and put $U' = U\prod_{l \in \Lambda}(\lambda_l + w'_l)^{\beta_l}$. Then $\beta \notin p\mathbb{Z}^{m+1}$, $U' \in A_{w'}^\times$, and $c = G^p + H^pw'^{b'}U'$. So if $b' \notin p\mathbb{Z}^{m+1}$, then $(w', b', U')$ with the same $G$ and $H$ is monomial data for $c$, with the same distance value.

*Proof.* We have $w^b = \prod_i\prod_l\tilde w_l^{C_{il}b_i} = \prod_l\tilde w_l^{\beta_l}$. Here $\tilde w_l = \lambda_l + w'_l$ for $l \in \Lambda$, and $\tilde w_l = w'_l$ otherwise. The matrix $C^{\mathsf T}$ is invertible modulo $p$, so $\beta \notin p\mathbb{Z}^{m+1}$. By Lemma 7.11.31, part 3, $U \in A_{w'}^\times$. Each $\lambda_l + w'_l$ lies in $A_{w'}$ and has value $0$, so it is a unit by Lemma 7.11.29, part 3. This holds also when $\beta_l < 0$. The element $c - G^p$ does not change, so $\sigma$ does not change. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Lemma A6.5. No outside expert has read it.

This statement is not in Lean.

**Theorem 7.11.33 (a chain without loss that reaches rank $m$).** Let $z$ be a positive dense system. For example, $z$ can be a regular system of parameters of $k[[\zeta]]$ for a positive system $\zeta$ (Lemma 7.11.30, part 1). Let $c = g^p + h^pz^au$ with $h \ne 0$, $a \in \mathbb{Z}^{m+1} \setminus p\mathbb{Z}^{m+1}$ and $u \in A_z^\times$. Let $z = w^{(0)}, w^{(1)}, \dots, w^{(N)}$ come from $N$ Perron steps with translations, with exponents $b^{(0)} = a$ and $b^{(s+1)} = (b^{(s)})'$ as in Lemma 7.11.32. Assume that $b^{(s)} \notin p\mathbb{Z}^{m+1}$ for all $s \le N$, and that $r(w^{(N)}) = m$. Then $c \in \mathcal{G}(\mathbb{F})$, and $c = g^p + h^p(w^{(N)})^{b^{(N)}}U_N$ with $U_N \in k[[w^{(N)}]]^\times$.

*Proof.* Induction on $s$ with Lemma 7.11.32 gives monomial data $(w^{(s)}, b^{(s)}, U_s)$ with $G = g$, $H = h$ and $U_0 = u$. At $s = N$, Lemma 7.11.29, part 4, makes $w^{(N)}$ a positive system after a reordering, with $A_{w^{(N)}} = k[[w^{(N)}]]$. Proposition 6.12.7, applied to the reordered system with the exponent $b^{(N)}$ reordered in the same way, gives $c \in \mathcal{G}(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Theorem A6.6, with the referee's fixes: it is a way around requirement (b) of Remark 7.7.23, not a proof of (b) as stated, and the hypothesis $r(w^{(N)}) = m$ is exactly the open rank question. No outside expert has read it.

This statement is not in Lean.

Requirement (b) of Remark 7.7.23 asks for eigencoordinates of $\mathfrak{D}_c$ whose last values are independent. Theorem 7.11.33 assumes instead a chain that reaches rank $m$. The theorem does not provide such a chain. This is the rank question after Lemma 7.11.21, and it is Conjecture 7.11.41 below. Nothing is needed about the values in the middle of the chain: positivity and density are enough. The unit $u$ is arbitrary, and so is the number of translations in each step.

**Proposition 7.11.34 (a loss, and the restart).** Let $(w, b, U)$ with $G, H$ be monomial data for $c$, and let a Perron step give $w'$, $\beta$, $b'$ and $U'$ as in Lemma 7.11.32, with $b' \in p\mathbb{Z}^{m+1}$. We call this a *loss*. Put $M = \prod_{l \notin \Lambda}w_l'^{\beta_l/p}$, $\kappa = U(0)\prod_{l \in \Lambda}\lambda_l^{\beta_l} \in k^\times$, and $\Omega = U' - \kappa$.

1. $c = (G + HM\kappa^{1/p})^p + (HM)^p\Omega$, with $\Omega \in \varepsilon_{w'}(\mathfrak{m}) \setminus \{0\}$. So $\mathbb{F}^p(c) = \mathbb{F}^p(\Omega)$, and the distance value rises: $\nu(c - (G + HM\kappa^{1/p})^p) = \sigma + \nu(\Omega) > \sigma$. Also $\sigma = p\nu(HM) \in p\Gamma$.
2. Some $l_1 \in \Lambda$ has $p \nmid \beta_{l_1}$. The linear part of $\Omega$ has the coefficient $\kappa\beta_{l_1}/\lambda_{l_1} \ne 0$ at $Y'_{l_1}$. Let $\omega$ be $w'$ with $w'_{l_1}$ replaced by $\Omega$. Then $\omega$ is a regular system of parameters of $A_{w'}$, so it is a positive dense system with $A_\omega = A_{w'}$. So $(\omega, e_{l_1}, 1)$ with $G + HM\kappa^{1/p}$ and $HM$ is monomial data for $c$. We call this the *restart*.
3. If $U \in k^\times$ and $\Lambda = \{l_1\}$, then $\Omega = w'_{l_1}\epsilon$ with $\epsilon$ a unit of $k[[w'_{l_1}]] \subseteq A_{w'}$. So $(w', e_{l_1}, \epsilon)$ is monomial data for $c$ in the system $w'$ itself.

*Proof.* (1) By Lemma 7.11.32, $c = G^p + H^pw'^{b'}U'$. Here $w'^{b'} = M^p$, and $\kappa = U'(0)$ is a $p$-th power in $k$. If $\Omega = 0$, then $c \in \mathbb{F}^p$. But $c - G^p = H^pw^bU$ is not in $\mathbb{F}^p$ by Lemma 7.11.30, part 3. So $\Omega \ne 0$, and $\nu(\Omega) > 0$ by Lemma 7.11.29, part 3. Proposition 6.11.11, part 3, gives $\mathbb{F}^p(c) = \mathbb{F}^p(\Omega)$. Also $\sigma = p\nu(H) + \nu(w^bU) = p\nu(HM)$, since $\nu(U') = 0$.

(2) The entries $\beta_l$ with $l \notin \Lambda$ lie in $p\mathbb{Z}$, and $\beta \notin p\mathbb{Z}^{m+1}$. So some $l_1 \in \Lambda$ has $p \nmid \beta_{l_1}$. By Lemma 7.11.31, part 3, $U - U(0) \in \varepsilon_w(\mathfrak{m}) \subseteq I$. So, modulo $I$,
$$\Omega \equiv \kappa\Big(\prod_{l \in \Lambda}(1 + w'_l/\lambda_l)^{\beta_l} - 1\Big),$$
a power series in the $w'_l$ with $l \in \Lambda$ alone. Its linear coefficient at $l$ is $\kappa\beta_l/\lambda_l$. Elements of $I$ have no linear terms at the $l \in \Lambda$. So the linear parts of $\Omega$ and of the $w'_l$ with $l \ne l_1$ are linearly independent. As in the proof of Proposition 6.12.9 (Nakayama), they are a regular system of parameters of $A_{w'} \cong k[[Y']]$. Lemma 7.11.30, part 1, applies. Finally $\omega^{e_{l_1}} = \Omega$.

(3) Here $I$ plays no role: $\Omega = \kappa((1 + w'_{l_1}/\lambda_{l_1})^{\beta_{l_1}} - 1) = w'_{l_1}\epsilon(w'_{l_1})$ with $\epsilon(0) = \kappa\beta_{l_1}/\lambda_{l_1} \ne 0$. This is case 2 of Lemma 7.11.24. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Proposition A6.7, with the referee's fix: the fact $\Omega \ne 0$ needs only $c \notin \mathbb{F}^p$. No outside expert has read it.

This statement is not in Lean.

**Theorem 7.11.35 (adapted chains).** An *adapted chain* for $c$ is a sequence $D_0, D_1, \dots$ of monomial data in which each $D_{s+1}$ comes from $D_s$ by one Perron step with translations, followed, if there is a loss, by the restart of Proposition 7.11.34, part 2, or by part 3 when it applies. Let $c = g^p + h^pz^au$ as in Theorem 7.11.33, with $D_0 = (z, a, u)$.

1. Each Perron step from the system of $D_s$ extends the adapted chain by one term.
2. If some $D_s = (w, b, U)$ has $r(w) = m$, then $c \in \mathcal{G}(\mathbb{F})$, and $c = G^p + H^pw^bU$ with $w$ a positive system after a reordering.
3. Along the chain, $r$ does not decrease, and $A_{w^{(s)}} \subseteq A_{w^{(s+1)}}$.

*Proof.* (1) is Lemma 7.11.32 and Proposition 7.11.34. (2) is Lemma 7.11.29, part 4, and Proposition 6.12.7, as in Theorem 7.11.33. (3) Lemma 7.11.31, part 4, gives $r(w') \ge r(w)$. A restart replaces one $w'_{l_1}$ with $l_1 \in \Lambda$. It keeps the $w'_l$ with $l \notin \Lambda$, whose values span $W(w)$. So $r(\omega) \ge r(w)$. The inclusions of rings come from Lemma 7.11.31, part 3, and Lemma 7.11.30, part 1. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Theorem A6.8. No outside expert has read it.

This statement is not in Lean.

A restart can drop a coordinate that a translation had just made free. So $r(\omega) < r(w')$ can occur. Part 3 claims only $r(\omega) \ge r(w)$. As for Theorem 7.11.33, part 2 is a way around requirement (b), not a proof of it. We do not know that some adapted chain reaches rank $m$. This is Conjecture 7.11.41. A restart changes one value, so the hypothesis of Proposition 7.11.25 that the chain without restarts ends at a positive system does not pass to the adapted chain.

**Proposition 7.11.36 (order one, extended).** Let $\zeta$ be a positive system, and let $s \in k[[\zeta]]$ have constant coefficient $\lambda$ and linear part $\sum_l\beta_l\zeta_l$. Call an index $j_0$ *free* if the $m$ values $\nu(\zeta_l)$ with $l \ne j_0$ are linearly independent over $\mathbb{Q}$. Assume that there is a free $j_0$ such that

- (i) $\beta_{j_0} \ne 0$, or
- (ii) $\beta_j \ne 0$ for some $j \ne j_0$ with $\nu(\zeta_j) < \nu(\zeta_{j_0})$.

Then $s \in \mathcal{G}(\mathbb{F})$, and $\mathbb{F}^p(s) = \mathbb{F}^p(T')$ for the first member $T'$ of a positive system.

*Proof.* Put $\theta = s - \lambda$. In case (i), let $\zeta'$ be $\zeta$ with $\zeta_{j_0}$ replaced by $\theta$. The linear parts of its members are independent. In case (ii) with $\beta_{j_0} = 0$, let $\zeta'$ be $\zeta$ with $\zeta_{j_0}$ replaced by $\theta$ and $\zeta_j$ replaced by $\zeta_j + \zeta_{j_0}$. Assume a linear relation
$$a\bar\theta + b(\bar\zeta_j + \bar\zeta_{j_0}) + \sum_{l \ne j, j_0}c_l\bar\zeta_l = 0$$
among the linear parts. The coefficient at $j_0$ gives $a\beta_{j_0} + b = b = 0$. The coefficient at $j$ then gives $a\beta_j = 0$, so $a = 0$, and then all $c_l = 0$. Also $\nu(\zeta_j + \zeta_{j_0}) = \nu(\zeta_j)$, since $\nu(\zeta_{j_0}) > \nu(\zeta_j)$.

In both cases $\zeta'$ is a regular system of parameters of $k[[\zeta]]$ (Nakayama, as in the proof of Proposition 6.12.9). The members other than $\theta$ have the values $\nu(\zeta_l)$ with $l \ne j_0$, which are independent since $j_0$ is free. Proposition 6.12.4, with $T' = \theta$, makes $\zeta'$ a positive system. Proposition 6.11.11, part 4, gives $\theta \in \mathcal{G}(\mathbb{F})$, and part 3 gives $s \in \mathcal{G}(\mathbb{F})$ with $\mathbb{F}^p(s) = \mathbb{F}^p(\theta)$. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Proposition A6.9. No outside expert has read it.

This statement is not in Lean.

For $\zeta = (T, X)$ with $\nu(T) = \sum_iq_i\nu(X_i)$, the free indices are $T$ and the $X_i$ with $q_i \ne 0$. So case (i) is Proposition 6.12.9, parts 1 and 2. Case (ii) is new. An example is a linear part $X_j$ with $q_j = 0$ and $\nu(X_j) < \nu(T)$.

**Corollary 7.11.37 (more cases of Proposition 7.11.25).** Assume the hypotheses of Proposition 7.11.25, with $\bar a'' \in p\mathbb{Z}^m$. Let $\zeta' = (w'_0, w_1, \dots, w_m)$, and let $\Omega$ be as in Proposition 7.11.34, with $l_1 = 0$. Then $c \in \mathcal{G}(\mathbb{F})$ if one of the following holds:

- (a) $u \in k^\times$;
- (b) $0$ is a free index of $\zeta'$, that is, $\nu(w_1), \dots, \nu(w_m)$ are independent;
- (c) some free index $j_0 \ne 0$ of $\zeta'$ has $\nu(\zeta'_{j_0}) > \nu(w'_0)$;
- (d) the linear part of $\Omega$ is nonzero at some free index;
- (e) some free $j_0$ and some $j \ne j_0$ satisfy $\beta_j \ne 0$ and $\nu(\zeta'_j) < \nu(\zeta'_{j_0})$, where $\beta$ is the linear part of $\Omega$.

*Proof.* The data of Proposition 7.11.25 are one Perron step with $\Lambda = \{0\}$ and $\lambda_0 = \lambda$ from the positive dense system $z$ (Lemma 7.11.30, part 1). The hypotheses of Proposition 7.11.25 give the data of Definition 7.11.28, part 2. The case $\bar a'' \in p\mathbb{Z}^m$ is a loss. By Proposition 7.11.34, $\mathbb{F}^p(c) = \mathbb{F}^p(\Omega)$, where $\Omega \in k[[\zeta']]$ (Lemma 7.11.29, part 4) has a nonzero linear coefficient at the index $0$. Case (a) is Proposition 7.11.25, case 2. Cases (b) to (e) are Proposition 7.11.36 applied to $s = \Omega$ in $\zeta'$. In (b) and (c) the index $0$ gives $\beta_0 \ne 0$, through (i) and (ii). Then $c \in \mathcal{G}(\mathbb{F})$ by Proposition 6.11.11, part 3. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Corollary A6.10. The referee also confirmed the gap in the first proof of A2.5 that the note found. No outside expert has read it.

This statement is not in Lean.

Only one configuration is left open: $u \notin k^\times$; the index $0$ is not free; every free index has a value below $\nu(w'_0)$; and the linear part of $\Omega$ vanishes at every free index and at every index whose value is below some free value. A value equal to $\nu(w'_0)$ cannot occur at a free index when $0$ is not free: if $j_0$ is free and $\nu(\zeta'_j) = \nu(\zeta'_{j_0})$, then $j$ is free too. Conjecture 7.11.40 covers this configuration. No instance of it is known, so we do not know that it is non-empty. In Example 7.7.28, $\zeta' = (w'_0, T, y_-)$ has the values $(\sqrt2 - 1, 1/p, 1)$. The free indices are $T$ and $y_-$, and $\nu(y_-) = 1 > \sqrt2 - 1$. So (c) holds, and $c \in \mathcal{G}(\mathbb{F})$ for every unit $u$ and every exponent $a$. For $u = 1 + T^2$, the linear part of $\Omega = w'_0 + T^2 + w'_0T^2$ is $w'_0$ alone, and $w'_0$ is not free. So Proposition 6.12.9 does not apply, and case (ii) of Proposition 7.11.36 is needed.

**Proposition 7.11.38 (the case $m = 1$).** Let $m = 1$. Each positive dense system is a positive system. So for each positive dense system $z$, each $a \in \mathbb{Z}^2 \setminus p\mathbb{Z}^2$, each $u \in A_z^\times$ and each $h \ne 0$, the element $g^p + h^pz^au$ lies in $\mathcal{G}(\mathbb{F})$. Each index is free, so Proposition 7.11.36 covers each $s \in k[[\zeta]]$ of order $1$.

*Proof.* For $m = 1$ a single nonzero value is $\mathbb{Q}$-independent, and the values of a positive dense system are positive. So $r(z) = 1 = m$, and Lemma 7.11.29, part 4, and Proposition 6.12.7 apply. For freeness, drop either index: the remaining value is positive. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Proposition A6.11. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.39 (invariants of adapted chains).** Consider an adapted chain $D_0, D_1, \dots$ for $c$ with systems $w^{(s)}$ and distance values $\sigma_s$.

1. (Rank.) $r(w^{(s)})$ does not decrease. It rises at most $m - r(z)$ times. Once it equals $m$, the chain can stop with $c \in \mathcal{G}(\mathbb{F})$ (Theorem 7.11.35, part 2).
2. (Distance.) $\sigma_s$ is constant along steps without loss, and it rises strictly at each restart, by $\nu(\Omega) \ge \mu(w^{(s+1)})$. At each restart, $\sigma_s \in p\Gamma$. Always $\sigma_s \le C_c$.
3. If some $\sigma_s \notin p\Gamma$, then $c \in \mathcal{G}(\mathbb{F})$.
4. If $\mu(w^{(s+1)}) \ge \delta > 0$ at each restart, then there are at most $(C_c - \sigma_0)/\delta$ restarts.
5. (Failure modes.) Suppose that an infinite adapted chain has no system of rank $m$. Then from some index on, the rank is a constant $r < m$, and one of the following holds. Either there are infinitely many restarts, $\liminf\mu(w^{(s+1)}) = 0$ along the restarts, and the values of $\sigma$ at the restarts are a strictly increasing sequence bounded by $C_c$. Or there are finitely many restarts, and from some index on, each step is a Perron step without loss that does not raise the rank.

*Proof.* (1) This is Theorem 7.11.35, part 3, with $r \le m$. (2) This is Lemma 7.11.32 and Proposition 7.11.34, part 1. The element $\Omega$ lies in the maximal ideal of $A_{w^{(s+1)}}$, so its value is at least $\mu(w^{(s+1)})$. The bound is Proposition 6.11.11, part 6, since $c \notin \mathbb{F}^p$ (Lemma 7.11.30, part 3). (3) This is Lemma 6.11.12, part 2. (4) By (2), if $n$ restarts occur before the index $N$, then $C_c \ge \sigma_N \ge \sigma_0 + n\delta$, so $n \le (C_c - \sigma_0)/\delta$. (5) By (1) the rank becomes constant. Suppose there are infinitely many restarts, and that $\mu(w^{(s+1)}) \ge \delta > 0$ at each restart after some index $s_1$. Part 4, applied to the tail chain that starts at $D_{s_1}$, gives at most $(C_c - \sigma_{s_1})/\delta$ restarts, which is a contradiction. So $\liminf\mu = 0$ along the restarts. By (2), $\sigma$ is constant between restarts and rises strictly at each one. So it is strictly increasing along the restarts. The second alternative is the negation of the first, given that the rank is constant. $\square$

Status: a claim with a written proof, checked by one referee. From A6, Proposition A6.12, with the referee's fixes: part 3 has the status of Proposition 6.11.11, part 5, and Lemma 6.11.12, part 2, which depend on Proposition 3.50.7 and Lemma 3.50.10, and through them on Theorem 3.47.2 in case (a) when the value group is not finitely generated; part 5 applies part 4 to tail chains; and the proposition lists failure modes, so it is not a termination result. No outside expert has read it.

This statement is not in Lean.

Part 2 identifies the regress of Remark 6.12.14 with the restarts. Part 5 proves no termination. It names the two ways a chain can fail to end: restarts with coordinate values that tend to $0$, and infinitely many steps without loss that do not raise the rank.

**Conjecture 7.11.40 (order one).** Let $\zeta$ be a positive system. Then each element of order $1$ of $k[[\zeta]]$ lies in $\mathcal{G}(\mathbb{F})$.

Status: an open conjecture. From A6, Conjecture A6.C1, with the referee's fix on the case $m = 2$.

This statement is not in Lean.

By Proposition 7.11.36 only one case is open: the linear part is supported on indices that are not free and whose values exceed each free value. For $m = 1$ the conjecture holds, by Proposition 7.11.38. For $m = 2$ it follows from (UP$_2$), by Remark 6.11.14, part 2, and Corollary 7.7.21, with their status. These rest on Theorem 3.48.7, which depends on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4] as quoted in Section 3.48, and on Proposition 3.50.7. Theorem 5.1.1 and Proposition 6.11.11, part 5, use Theorem 3.47.2 in case (a). Remark 6.11.14 has had no check by a second person. Conjecture 7.11.40 is a special case of (UP$_m$).

**Conjecture 7.11.41 (rank raising for adapted chains).** For each monomial data $D_0 = (z, a, u)$ with $z$ a positive dense system, some finite adapted chain reaches a system of rank $m$.

Status: an open conjecture. From A6, Conjecture A6.C2.

This statement is not in Lean.

With Theorem 7.11.35, part 2, Conjecture 7.11.41 gives $c \in \mathcal{G}(\mathbb{F})$ for each element of the form $c = g^p + h^pz^au$. It is the rank question after Lemma 7.11.21, for adapted chains. Proposition 7.11.39, part 5, lists the two ways it can fail.

### The norm view

This part studies the norm of Definition 6.19.2 on $\Omega_{\mathbb{F}}$. We separate two properties: an orthogonal basis of $\Omega_{\mathbb{F}}$, and a $p$-basis whose differentials are orthogonal. Then we give a pivot criterion for Conjecture 7.10.55, we reduce Conjecture 7.10.12 to a conjecture on one slot of a system, and we show that the first form of that conjecture is false.

**Definition 7.11.42 (slot fields, orthogonal bases, pseudo Cauchy sequences).** Let $\mathbb{F}$ be as in the Setting, put $N = m + 1$, and let $\zeta = (T, X_1, \dots, X_m)$ be a system.

1. For $0 \le j \le m$ we put $K_j = k(\zeta_i : i \ne j)$, we write $\overline{K}_j$ for its closure in $\mathbb{F}$, and we put $\Gamma_{K_j} = \nu(K_j^\times)$. For $i \ge 1$ we put $w_i = \tau_i$, and we put $\Gamma_X = \bigoplus_{i \ge 1}\mathbb{Z}w_i$. For each $i$ we put $\varepsilon_i = \delta_i - \tau_i$.
2. Let $V$ be an $\mathbb{F}$-vector space. A map $|\cdot| \colon V \to \mathbb{R} \cup \{\infty\}$ has the property (N) if $|fv| = \nu(f) + |v|$, $|v + v'| \ge \min(|v|, |v'|)$, and $|v| = \infty$ only for $v = 0$, for all $f \in \mathbb{F}$ and $v, v' \in V$. A family $(u_i)$ in $V$ is *orthogonal* if $|\sum_ia_iu_i| = \min_i(\nu(a_i) + |u_i|)$ for all $a_i \in \mathbb{F}$.
3. An *OB* is an orthogonal basis of $\Omega_{\mathbb{F}}$ for the norm of Definition 6.19.2. An *OPB* is a $p$-basis $(s_0, \dots, s_m)$ of $\mathbb{F}$ such that $ds_0, \dots, ds_m$ are orthogonal. An *ORCS* is a system with orthogonal differentials, as in Section 7.10.
4. A sequence $(d_n)$ in $\mathbb{F}$ is *pseudo Cauchy* if $\nu(d_l - d_j) > \nu(d_j - d_i)$ for $i < j < l$, and $y \in \mathbb{F}$ is a *limit* of it if $\nu(y - d_n)$ is strictly increasing. These are the notions of Section 3.23, after Kaplansky.

Status: definitions. From A3, the Setting.

Some facts on these objects. A dense subfield has the same value group, so $\Gamma_{K_j}$ is also the value group of $\overline{K}_j$, and $\Gamma_{K_0} = \Gamma_X$ (proof of Proposition 7.10.51). We have $\varepsilon_i \ge 0$, since $\delta_i = \operatorname{dist}(\zeta_i) \ge \nu(\zeta_i - 0^p) = \tau_i$. The norm on $\Omega_{\mathbb{F}}$ has the property (N) by Proposition 6.19.3, parts 1 and 2. By (K1) and (K2) of Section 6.19, the differentials of a $p$-basis are a basis of $\Omega_{\mathbb{F}}$. So an OPB gives an OB. A system is a $p$-basis (Lemma 6.11.9, part 1), so an ORCS gives an OPB. By Remark 6.22.9, part 2, an OPB exists if and only if a distance basis of length $m + 1$ exists. So Problem 6.22.22 asks for an OPB, and the first question of Problem 6.22.23 asks for an ORCS. Whether an OB gives an OPB is open. Problem 7.10.68 asks for a property of the graded pieces that would give it, and Problem 7.10.67 asks for an OPB when $m = 1$.

#### The norm is intrinsic, and the flag test is exact

**Lemma 7.11.43 (no coordinates in the norm).**

1. The space $\operatorname{Der}(\mathbb{F})$, the space $\Omega_{\mathbb{F}}$, the map $d$, the norms $|D|$ and $|\omega|$, and the distance $\operatorname{dist}(s)$ depend only on the valued field $\mathbb{F}$. They do not depend on a system.
2. Let $W \subset W'$ be subspaces of $\Omega_{\mathbb{F}}$ with $\dim W'/W = 1$. Then either the supremum $\sup_{v \in W}|\omega - v|$ is attained for each $\omega \in W' \setminus W$, or it is attained for no $\omega \in W' \setminus W$.
3. So "$\Omega_{\mathbb{F}}$ has an OB" is a property of the valued field $\mathbb{F}$. A change of the system does not change $\Omega_{\mathbb{F}}$ or its norm. It changes only the flags $\langle d\zeta_0\rangle \subset \langle d\zeta_0, d\zeta_1\rangle \subset \dots$ to which we apply Proposition 7.10.45, part 4.

*Proof.* (1) The space $\operatorname{Der}(\mathbb{F})$ is the space of the derivations of the field $\mathbb{F}$. By (K2), $\Omega_{\mathbb{F}} = \operatorname{Hom}_{\mathbb{F}}(\operatorname{Der}(\mathbb{F}), \mathbb{F})$, and $ds$ is the map $D \mapsto D(s)$. By Section 6.19, $|D| = \inf_{h \ne 0}(\nu(D(h)) - \nu(h))$. Definition 6.19.2 defines $|\omega|$ from the numbers $|D|$ and from $\nu$. The distance is $\operatorname{dist}(s) = \sup_b\nu(s - b^p)$. None of these definitions refers to a system. The derivations $\partial_i$ of (K1) depend on a $p$-basis, but they enter only as a basis of $\operatorname{Der}(\mathbb{F})$. The text after Proposition 6.19.3 says the same.

(2) Let $\omega, \omega' \in W' \setminus W$. Then $\omega' = a\omega + u$ with $a \in \mathbb{F}^\times$ and $u \in W$. For $v \in W$, Proposition 6.19.3, part 1, gives $|\omega' - v| = \nu(a) + |\omega - (v - u)/a|$. The map $v \mapsto (v - u)/a$ is a bijection of $W$ onto $W$. So $\sup_{v \in W}|\omega' - v| = \nu(a) + \sup_{v \in W}|\omega - v|$, and one supremum is attained if and only if the other is attained.

(3) By part 1 the norm does not depend on a system, so the orthogonality of a basis of $\Omega_{\mathbb{F}}$ does not depend on a system. The rest follows from part 2 and Proposition 7.10.45, part 4. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Lemma A3.1. Part 1 restates the remark after Proposition 6.19.3. No outside expert has read it.

This statement is not in Lean.

**Lemma 7.11.44 (closest centre).** Let $V$ be a finite-dimensional $\mathbb{F}$-vector space with a map $|\cdot|$ that has the property (N), and assume that $V$ has an orthogonal basis $u_1, \dots, u_N$. Let $W$ be a linear subspace of $V$, let $\omega \in V \setminus W$, and put $A = \omega + W$. Then $\sup_{a \in A}|a|$ is attained.

*Proof.* Write $x_i(a)$ for the $i$-th coordinate of $a$ in the basis $(u_i)$. By orthogonality, $|a| = \min_i(|u_i| + \nu(x_i(a)))$. We use induction on $k = \dim W$. For $k = 0$ the set $A$ is one point.

First we study one line. Let $a \in A$ and $w \in W \setminus \{0\}$, and put $I = \{i : x_i(w) \ne 0\}$. This set is not empty. For $i \in I$ put $c_i = -x_i(a)/x_i(w)$. Then $x_i(a + fw) = x_i(w)(f - c_i)$ for $i \in I$, and $x_i(a + fw) = x_i(a)$ for $i \notin I$. So for each $f \in \mathbb{F}$
$$|a + fw| = \min\Bigl(\min_{i \notin I}\bigl(|u_i| + \nu(x_i(a))\bigr),\ \min_{i \in I}\bigl(|u_i| + \nu(x_i(w)) + \nu(f - c_i)\bigr)\Bigr).$$
Fix $f$, and choose $i_1 \in I$ such that $\nu(f - c_{i_1})$ is maximal among the $\nu(f - c_i)$ with $i \in I$. For each $i \in I$,
$$\nu(c_{i_1} - c_i) \ge \min\bigl(\nu(c_{i_1} - f), \nu(f - c_i)\bigr) = \nu(f - c_i).$$
So each term of the minimum for $c_{i_1}$ in place of $f$ is at least the same term for $f$, and $|a + c_{i_1}w| \ge |a + fw|$. The point $a + c_{i_1}w$ lies in $A$, and its coordinate $x_{i_1}$ is $0$.

Now let $k \ge 1$. Fix $w \in W \setminus \{0\}$ and the set $I$ of $w$. For $i \in I$ put $A_i = \{a \in A : x_i(a) = 0\}$. By the study of the line (applied with $f = 0$), for each $a \in A$ there are $i \in I$ and $a' \in A_i$ with $|a'| \ge |a|$. Let $i \in I$ with $A_i \ne \emptyset$, and pick $a_i \in A_i$. Then $A_i = a_i + W_i$ with $W_i = W \cap \ker x_i$. Since $x_i(w) \ne 0$, $\dim W_i = k - 1$. Also $a_i \notin W_i$, because $a_i \in A$ and $A \cap W = \emptyset$. By the induction hypothesis, $\sup_{a \in A_i}|a|$ is attained. So $\sup_{a \in A}|a|$ is the largest of the finitely many attained suprema $\sup_{a \in A_i}|a|$, and it is attained. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Lemma A3.1a, with the referee's fix: the referee found that the direction from an OB to attained flag steps needs an argument, and gave this closest-centre argument in outline. The written induction is from the revised note and had no second check. No outside expert has read it.

This statement is not in Lean.

**Corollary 7.11.45 (subspaces and flags).** Let $V$ be as in Lemma 7.11.44.

1. Each linear subspace $U$ of $V$ has an orthogonal basis.
2. For each basis $e_1, \dots, e_N$ of $V$ and each $j$, the supremum $\sup_{v \in \langle e_1, \dots, e_{j-1}\rangle}|e_j - v|$ is attained.

*Proof.* (2) This is Lemma 7.11.44 with $W = \langle e_1, \dots, e_{j-1}\rangle$ and $\omega = e_j$, since $e_j - v$ runs over $e_j + W$ when $v$ runs over $W$.

(1) Let $e_1, \dots, e_r$ be a basis of $U$, and put $U_j = \langle e_1, \dots, e_j\rangle$. We show by induction on $j$ that $U_j$ has an orthogonal basis. For $j = 1$ take $e_1$. Let $j \ge 2$, and let $e'_1, \dots, e'_{j-1}$ be an orthogonal basis of $U_{j-1}$. By Lemma 7.11.44 there is $v_j \in U_{j-1}$ with $|e_j - v_j| = \delta := \sup_{v \in U_{j-1}}|e_j - v|$. Since $e_j \notin U_{j-1}$, $\delta$ is a real number. We use the rule: if $|y| > |z|$, then $|y + z| = |z|$. It follows from (N), since $|z| \ge \min(|y + z|, |-y|)$ and $|-y| = |y|$. Let $f \in \mathbb{F}^\times$ and $u \in U_{j-1}$. Then $|f(e_j - v_j) + u| = \nu(f) + |e_j - (v_j - u/f)| \le \nu(f) + \delta$. If $|u| < \nu(f) + \delta$, the rule gives $|f(e_j - v_j) + u| = |u|$. If $|u| \ge \nu(f) + \delta$, then (N) gives $|f(e_j - v_j) + u| \ge \nu(f) + \delta$, so equality holds. In each case $|f(e_j - v_j) + u| = \min(\nu(f) + \delta, |u|)$, and this also holds for $f = 0$. With $u = \sum_ia_ie'_i$ and $|u| = \min_i(\nu(a_i) + |e'_i|)$, the family $(e'_1, \dots, e'_{j-1}, e_j - v_j)$ is orthogonal. It spans $U_j$. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Corollary A3.1b. Part 1 is the referee's remark on subspaces. The argument for part 1 is the proof of Proposition 7.10.45, part 2, for a space with the property (N). No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.46 (the flag test is exact).** These conditions are equivalent.

- (a) $\Omega_{\mathbb{F}}$ has an OB.
- (b) For each system $\zeta$ and each order of its members, each step of the flag $\langle d\zeta_0\rangle \subset \langle d\zeta_0, d\zeta_1\rangle \subset \dots$ is attained, that is, $\sup_{v \in \langle d\zeta_0, \dots, d\zeta_{j-1}\rangle}|d\zeta_j - v|$ is attained for each $j$.
- (c) For some basis of $\Omega_{\mathbb{F}}$, each step of its flag is attained.

*Proof.* (a) implies (b): the norm of Definition 6.19.2 has the property (N), and $(d\zeta_i)$ is a basis of $\Omega_{\mathbb{F}}$ by (K1) and (K2), since a system is a $p$-basis. Apply Corollary 7.11.45, part 2. (b) implies (c), because systems exist. (c) implies (a) by Proposition 7.10.45, part 4. $\square$

Status: a claim with a written proof, checked by one referee. From A3, the Consequence of Lemma A3.1, with the referee's fixes: the direction from (a) to (b) is proved by the closest-centre argument, and the statement is about an OB of $\Omega_{\mathbb{F}}$, not about Problem 6.22.22. No outside expert has read it.

This statement is not in Lean.

So the plan "make each distance attained by a change of coordinates" is the same as "$\Omega_{\mathbb{F}}$ has an OB". The change of coordinates adds nothing. This is not Problem 6.22.22, which asks for an OPB. An OB is necessary for an OPB, and an OPB exists if an OB exists and Problem 7.10.68 has a positive answer. The first question of Problem 6.22.23 asks for more: an OPB that is a system. In two families of examples there is an ORCS, so there are an OPB and an OB: the base of Section 6.20 (Corollary 6.20.16) and the fields of Section 6.32 (Remark 6.32.16, part 1). For $m = 1$, Proposition 7.11.46 is part of Proposition 7.10.46, part 1.

#### Completeness does not give an orthogonal basis

**Proposition 7.11.47 (pseudo Cauchy sequences without a limit).** Let $\Gamma = p\Gamma$, and let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Then there are $b_n \in \mathbb{F}$, $n \ge 1$, with these properties.

1. The values $\gamma_n = \nu(c - b_n^p)$ are strictly increasing, with the limit $\operatorname{dist}(c)$.
2. The sequence $(b_n)$ is pseudo Cauchy, and $\nu(b_{n+1} - b_n) = \gamma_n/p$.
3. The sequence $(b_n)$ has no limit in $\mathbb{F}$.

Also the balls $B_n = \{y \in \mathbb{F} : \nu(y - b_n) \ge \gamma_n/p\}$ are nested and have no common point. So $\mathbb{F}$ is not spherically complete.

*Proof.* Put $\delta = \operatorname{dist}(c)$. By (D1), $\delta$ is a real number. By (E4), $\delta$ is not attained, since $\Gamma = p\Gamma$, $c \notin \mathbb{F}^p$ and $k$ is perfect. So for each real $\gamma < \delta$ there is $b \in \mathbb{F}$ with $\gamma < \nu(c - b^p) < \delta$. Choose $b_1$ with $\nu(c - b_1^p) > \delta - 1$. When $b_n$ is chosen, choose $b_{n+1}$ with $\nu(c - b_{n+1}^p) > \max(\gamma_n, \delta - 1/(n+1))$. Then $(\gamma_n)$ is strictly increasing, and $\delta - 1/n < \gamma_n < \delta$, so its limit is $\delta$.

Since $\gamma_{n+1} > \gamma_n$, we get $\nu(b_{n+1}^p - b_n^p) = \nu((c - b_n^p) - (c - b_{n+1}^p)) = \gamma_n$. As $b_{n+1}^p - b_n^p = (b_{n+1} - b_n)^p$, this gives $\nu(b_{n+1} - b_n) = \gamma_n/p$. For $i < j$ we have $b_j - b_i = \sum_{r=i}^{j-1}(b_{r+1} - b_r)$, and the summands have strictly increasing values $\gamma_r/p$. So $\nu(b_j - b_i) = \gamma_i/p$. For $i < j < l$ this gives $\nu(b_l - b_j) = \gamma_j/p > \gamma_i/p = \nu(b_j - b_i)$. So $(b_n)$ is pseudo Cauchy.

Let $y \in \mathbb{F}$ with $\nu(y - b_n) \ge \gamma_n/p$ for each $n$. Then $\nu(y^p - b_n^p) \ge \gamma_n$, so $\nu(c - y^p) \ge \min(\nu(c - b_n^p), \nu(b_n^p - y^p)) \ge \gamma_n$ for each $n$. Hence $\nu(c - y^p) \ge \delta$. Also $\nu(c - y^p) \le \delta$ by the definition of the distance. So the distance of $c$ is attained at $y$. This contradicts (E4). So no such $y$ exists, and the balls $B_n$ have no common point. The balls are nested: if $\nu(y - b_{n+1}) \ge \gamma_{n+1}/p$, then $\nu(y - b_n) \ge \min(\gamma_{n+1}/p, \gamma_n/p) = \gamma_n/p$.

Let $y$ be a limit of $(b_n)$. If $\nu(y - b_n) < \gamma_n/p = \nu(b_{n+1} - b_n)$ for some $n$, then $\nu(y - b_{n+1}) = \nu(y - b_n)$, and the values $\nu(y - b_n)$ are not strictly increasing. So $\nu(y - b_n) \ge \gamma_n/p$ for each $n$, and this is impossible by the last paragraph. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Proposition A3.2. It is classical in spirit, and we do not claim it as new. It uses (D1) and (E4) of Section 6.19, and the proof of (E4) had no check by a second person. No outside expert has read it.

This statement is not in Lean.

For the base of Section 6.20 the proposition applies to $c = t$. For the fields of Sections 6.22 and 6.32 it applies to each member of a system. If $\Gamma \ne p\Gamma$, it does not apply to a ramified $c$, since a ramified element is attained (Proposition 7.6.2, part 2).

**Lemma 7.11.48 (eventual constancy).** Let $(f_n)$ be a pseudo Cauchy sequence in $\mathbb{F}$, put $\rho_n = \nu(f_{n+1} - f_n)$, and let $y \in \mathbb{F}$.

1. The sequence $(\rho_n)$ is strictly increasing, and $\nu(f_{n'} - f_n) = \rho_n$ for $n' > n$.
2. If $\nu(y - f_n) \ge \rho_n$ for each $n$, then $y$ is a limit of $(f_n)$.
3. If $y$ is not a limit of $(f_n)$, then there are $n_0$ and $\mu(y) \in \Gamma$ with $\nu(y - f_n) = \mu(y) < \rho_{n_0} \le \rho_n$ for each $n \ge n_0$.

*Proof.* (1) The definition with the indices $n < n + 1 < n + 2$ gives $\rho_{n+1} > \rho_n$. For $n' > n$, $f_{n'} - f_n$ is the sum of the $f_{r+1} - f_r$ with $n \le r < n'$, and these have strictly increasing values. So $\nu(f_{n'} - f_n) = \rho_n$.

(2) We have $\nu(y - f_{n+1}) \ge \rho_{n+1} > \rho_n$. So $\nu(y - f_n) = \nu((y - f_{n+1}) + (f_{n+1} - f_n)) = \rho_n$ for each $n$, and this is strictly increasing.

(3) By part 2 there is $n_0$ with $\nu(y - f_{n_0}) < \rho_{n_0}$. Then $y \ne f_{n_0}$, so $\mu(y) := \nu(y - f_{n_0})$ lies in $\Gamma$. For $n > n_0$, part 1 gives $\nu(f_n - f_{n_0}) = \rho_{n_0} > \mu(y)$, so $\nu(y - f_n) = \mu(y)$. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Lemma A3.3. No outside expert has read it.

This statement is not in Lean.

**Theorem 7.11.49 (spaces of dimension two without an orthogonal basis).** Let $V$ be an $\mathbb{F}$-vector space of dimension $2$ with a map $|\cdot|$ that has the property (N). For example, $V$ can be a subspace of dimension $2$ of $\Omega_{\mathbb{F}}$.

1. Assume that $V$ has no orthogonal basis, and let $e_1, e_2$ be a basis of $V$. Then there is a pseudo Cauchy sequence $(f_n)$ in $\mathbb{F}$ with no limit in $\mathbb{F}$ such that for all $a, b \in \mathbb{F}$
$$|ae_1 + be_2| = |e_2| + \lim_n\nu(b - af_n).$$
For $(a, b) \ne (0, 0)$ the sequence on the right is constant for large $n$.
2. Conversely, let $(f_n)$ be a pseudo Cauchy sequence in $\mathbb{F}$ with no limit in $\mathbb{F}$, and let $c \in \mathbb{R}$. On $V = \mathbb{F}^2$ with the basis $e_1, e_2$ put $|ae_1 + be_2| = c + \lim_n\nu(b - af_n)$. This map is well defined, it has the property (N), and $V$ has no orthogonal basis for it.

*Proof.* (1) Put $\delta = \sup_{f \in \mathbb{F}}|e_1 + fe_2|$. We show that $\delta < \infty$. Otherwise there are $f_n$ with $|e_1 + f_ne_2| \to \infty$. Then $\nu(f_n - f_{n'}) + |e_2| = |(e_1 + f_ne_2) - (e_1 + f_{n'}e_2)| \ge \min(|e_1 + f_ne_2|, |e_1 + f_{n'}e_2|)$, and this tends to $\infty$. So $(f_n)$ is a Cauchy sequence. It has a limit $f$ in the complete field $\mathbb{F}$, and $|e_1 + fe_2| \ge \min(|e_1 + f_ne_2|, \nu(f - f_n) + |e_2|)$ tends to $\infty$. So $e_1 + fe_2 = 0$, which is false. Next, $\delta$ is not attained. If it were attained at $f_0$, then by Lemma 6.19.6, part 2, which holds for each space with the property (N), the basis $(e_1 + f_0e_2, e_2)$ would be orthogonal.

So we can choose $f_n \in \mathbb{F}$ such that $\gamma_n = |e_1 + f_ne_2|$ is strictly increasing with the limit $\delta$. Since $\gamma_{n+1} > \gamma_n$, we get $|(f_{n+1} - f_n)e_2| = \gamma_n$. So $\rho_n := \nu(f_{n+1} - f_n) = \gamma_n - |e_2|$ is strictly increasing. As in the proof of Proposition 7.11.47, $\nu(f_j - f_i) = \rho_i$ for $i < j$, so $\nu(f_l - f_j) = \rho_j > \rho_i = \nu(f_j - f_i)$ for $i < j < l$, and $(f_n)$ is pseudo Cauchy.

Suppose that $y$ is a limit of $(f_n)$. If $\nu(y - f_n) < \rho_n$ for some $n$, then the proof of Lemma 7.11.48, part 3, shows that $\nu(y - f_{n'})$ is constant for $n' \ge n$, which is false. So $\nu(y - f_n) \ge \rho_n$ for each $n$. Then $|e_1 + ye_2| \ge \min(\gamma_n, \rho_n + |e_2|) = \gamma_n$ for each $n$. So $|e_1 + ye_2| \ge \delta$, and $\delta$ is attained at $y$, which is false. So $(f_n)$ has no limit in $\mathbb{F}$.

Now the formula. Let $a \ne 0$ and $y = b/a$. By Lemma 7.11.48, part 3, $\nu(y - f_n) = \mu(y) < \rho_n$ for large $n$. Write $e_1 + ye_2 = (e_1 + f_ne_2) + (y - f_n)e_2$. The two terms have the norms $\gamma_n$ and $\mu(y) + |e_2| < \rho_n + |e_2| = \gamma_n$. So $|e_1 + ye_2| = \mu(y) + |e_2|$. Hence $|ae_1 + be_2| = \nu(a) + \mu(b/a) + |e_2|$. For large $n$ we have $\nu(b - af_n) = \nu(a) + \nu(b/a - f_n) = \nu(a) + \mu(b/a)$. This gives the formula. For $a = 0$ both sides are $\nu(b) + |e_2|$.

(2) For $a \ne 0$, $\nu(b - af_n) = \nu(a) + \nu(b/a - f_n)$, and this is constant for large $n$ by Lemma 7.11.48, part 3, since $b/a$ is not a limit. For $a = 0$ it is $\nu(b)$. So the map is well defined, and its value is a real number for $(a, b) \ne (0, 0)$ and $\infty$ for $(a, b) = (0, 0)$. The rule for scaling is clear. For the ultrametric inequality take $n$ so large that the three sequences for $v = ae_1 + be_2$, $v' = a'e_1 + b'e_2$ and $v + v'$ are constant, and use $\nu((b + b') - (a + a')f_n) \ge \min(\nu(b - af_n), \nu(b' - a'f_n))$.

For each $k$, $|e_1 + f_ke_2| = c + \lim_n\nu(f_k - f_n) = c + \rho_k$, because $\nu(f_n - f_k) = \rho_k$ for $n > k$. For each $f \in \mathbb{F}$, $f$ is not a limit, so $|e_1 + fe_2| = c + \mu(f)$ with $\mu(f) < \rho_n$ for large $n$. So $\sup_f|e_1 + fe_2| = c + \sup_k\rho_k$, and this supremum is not attained. If $V$ had an orthogonal basis, then Corollary 7.11.45, part 2, for the basis $e_2, e_1$ would show that it is attained. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Theorem A3.4. Part 1 uses Lemma 6.19.6, part 2, with its status. No outside expert has read it.

This statement is not in Lean.

So a space of dimension $2$ with the property (N) and no orthogonal basis always has the form of part 1. Its norm is the distance to the "missing limit" of a pseudo Cauchy sequence.

**Corollary 7.11.50 (the formal properties do not give an OB).** Let $\Gamma = p\Gamma$. Then there is an $\mathbb{F}$-vector space $V$ of dimension $N$ with a map that has the property (N), whose values at nonzero vectors all lie in $\Gamma$, and such that $V$ has no orthogonal basis. So no argument that uses only the following facts can prove that $\Omega_{\mathbb{F}}$ has an OB, and so no such argument can prove that an OPB exists:

- the property (N) of the norm;
- the completeness of $\mathbb{F}$;
- the fact that $k$ is algebraically closed;
- the fact that the norms lie in finitely many cosets of $\Gamma$.

A proof that an OB or an OPB exists must use a property of the norm of Definition 6.19.2 itself, for example $|ds| = \operatorname{dist}(s)$ on the exact forms (Proposition 6.19.3, part 3), or the duality with the derivations.

*Proof.* Proposition 7.11.47, applied to some $c \in \mathbb{F} \setminus \mathbb{F}^p$, gives a pseudo Cauchy sequence with no limit in $\mathbb{F}$. Theorem 7.11.49, part 2, with $c = 0$, gives a map $|\cdot|_2$ on $V_2 = \mathbb{F}^2$ with the property (N) and no orthogonal basis. Its values at nonzero vectors are values $\nu(b - af_n)$ for large $n$, so they lie in $\Gamma$. If $N = 2$, put $V = V_2$. Otherwise put $V = V_2 \oplus \mathbb{F}^{N-2}$ with
$$|(v, y_1, \dots, y_{N-2})| = \min\bigl(|v|_2, \nu(y_1), \dots, \nu(y_{N-2})\bigr).$$
The rule for scaling and the ultrametric inequality hold for each of the terms, so they hold for the minimum. The value is $\infty$ only if $v = 0$ and each $y_i = 0$. The values at nonzero vectors lie in $\Gamma$. If $V$ had an orthogonal basis, then by Corollary 7.11.45, part 1, its subspace $V_2 \oplus 0$ would have an orthogonal basis. The map restricted to that subspace is $|\cdot|_2$, so this contradicts Theorem 7.11.49, part 2. The space $V$ has all four listed properties of $\Omega_{\mathbb{F}}$, so an argument that uses only them would also apply to $V$. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Corollary A3.5, with the referee's fix: the space has dimension $N$, as the orthogonal sum of $V_2$ and $\mathbb{F}^{N-2}$, and the conclusion says that such arguments cannot prove that an OB, and so an OPB, exists (the note first said that they cannot decide Problem 6.22.22). No outside expert has read it.

This statement is not in Lean.

**Corollary 7.11.51 (the case $m = 1$ without an OB).** Let $m = 1$, and assume that $\Omega_{\mathbb{F}}$ has no OB. Let $(T, X)$ be a system, and put $\delta_X = \operatorname{dist}(X)$. Then there is a pseudo Cauchy sequence $(f_n)$ in $\mathbb{F}$ with no limit in $\mathbb{F}$ such that
$$|a\,dT + b\,dX| = \delta_X + \lim_n\nu(b - af_n) \quad (a, b \in \mathbb{F}).$$
In particular $\operatorname{dist}(T + c^pX) = \delta_X + \lim_n\nu(c^p - f_n)$ for each $c \in \mathbb{F}$.

*Proof.* A system is a $p$-basis, so $dT, dX$ is a basis of $\Omega_{\mathbb{F}}$ by (K1) and (K2). Apply Theorem 7.11.49, part 1, with $e_1 = dT$ and $e_2 = dX$, and use $|dX| = \delta_X$ (Proposition 6.19.3, part 3). For the last claim, (K2) gives $d(T + c^pX) = dT + c^p\,dX$, and Proposition 6.19.3, part 3, gives $\operatorname{dist}(T + c^pX) = |dT + c^p\,dX|$. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Corollary A3.6, with the referee's fix: the statement describes a field with $m = 1$ and no OB, and it does not assume $\Gamma = p\Gamma$. No outside expert has read it.

This statement is not in Lean.

For the base of Section 6.20 there is an OB (Corollary 6.20.16), so the corollary says nothing there. This agrees with Proposition 7.10.46, part 1. The corollary describes $\Omega_{\mathbb{F}}$ for a field with $m = 1$ and no OB. It says nothing on a field with an OB and no OPB. Such a field can exist only if the answer to Problem 7.10.68 is negative.

#### Pivots for Conjecture 7.10.55

**Lemma 7.11.52 (slot dichotomy).** Let $\zeta$ be a system and $1 \le j \le m$. Then the rational rank of $\Gamma_{K_j}$ is $m - 1$ or $m$. Assume that it is $m - 1$. Then:

1. $w_j \notin \mathbb{Q}\Gamma_{K_j}$, and $\nu(\sum_ia_iX_j^i) = \min_i(\nu(a_i) + iw_j)$ for all $a_i \in K_j$;
2. $\Gamma = \Gamma_{K_j} \oplus \mathbb{Z}w_j$, so $\Gamma/p\Gamma \cong \Gamma_{K_j}/p\Gamma_{K_j} \oplus \mathbb{F}_p$ and $\Gamma_{K_j} \cap p\Gamma = p\Gamma_{K_j}$;
3. $X_j$ is transcendental over $\overline{K}_j$;
4. $w_j \notin p\Gamma$, so $\Gamma \ne p\Gamma$.

In other words: if $\Gamma = p\Gamma$, then for each system and each $j \ge 1$ the rational rank of $\Gamma_{K_j}$ is $m$.

*Proof.* The group $\Gamma_{K_j}$ contains $\bigoplus_{i \ge 1, i \ne j}\mathbb{Z}w_i$, which has the rational rank $m - 1$, and it lies in $\Gamma$, which has the rational rank $m$. This gives the first claim.

(1) If the rational rank is $m - 1$, then $\mathbb{Q}\Gamma_{K_j}$ is the $\mathbb{Q}$-span of the $w_i$ with $i \ge 1$, $i \ne j$. The value $w_j$ is not in it, because $w_1, \dots, w_m$ are linearly independent over $\mathbb{Q}$. Let $a_i, a_{i'} \ne 0$ with $\nu(a_i) + iw_j = \nu(a_{i'}) + i'w_j$. Then $(i - i')w_j \in \Gamma_{K_j}$, so $i = i'$. So the nonzero terms of $\sum_ia_iX_j^i$ have pairwise different values, and the value of the sum is the minimum.

(2) By part 1, $\nu(K_j[X_j] \setminus \{0\}) \subseteq \Gamma_{K_j} + \mathbb{Z}w_j$. So $\nu(k(\zeta)^\times) = \Gamma_{K_j} + \mathbb{Z}w_j$, since $k(\zeta) = K_j(X_j)$. The field $k(\zeta)$ is dense in $\mathbb{F}$, so this group is $\Gamma$. The sum is direct by part 1. The other claims follow by linear algebra over a direct sum.

(3) Let $L$ be a valued field and $x \ne 0$ algebraic over $L$, with $\sum_{i \le n}c_ix^i = 0$, $c_i \in L$, $c_n = 1$. Then two nonzero terms have the same minimal value, so $(i - i')\nu(x) \in \Gamma_L$ with $i \ne i'$, and $\nu(x) \in \mathbb{Q}\Gamma_L$. Here $L = \overline{K}_j$, $\Gamma_L = \Gamma_{K_j}$ and $w_j \notin \mathbb{Q}\Gamma_{K_j}$.

(4) Suppose that $w_j = p\gamma$ with $\gamma \in \Gamma$. By part 2, $\gamma = \gamma' + aw_j$ with $\gamma' \in \Gamma_{K_j}$ and $a \in \mathbb{Z}$. Then $(1 - pa)w_j = p\gamma' \in \Gamma_{K_j}$. The sum in part 2 is direct, so $(1 - pa)w_j = 0$. Since $w_j \ne 0$ and $\Gamma$ has no torsion, $pa = 1$, which is impossible in $\mathbb{Z}$. The last claim is the contrapositive of part 4. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Lemma A3.7, with the referee's fix: part 4, the fact (K), is due to the referee. No outside expert has read it.

This statement is not in Lean.

For $m = 1$ the rank $0$ would mean that $\nu$ is trivial on $k(T)$, and then $\Gamma = \mathbb{Z}w_1 \ne p\Gamma$. So for $m = 1$ in the open class the rank is always $m$, as part 4 says. A spectator field $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2 has slots of rank $m - 1$, namely the slots of the spectators. Its value group is not $p$-divisible by Proposition 6.16.4, part 2, as part 4 requires.

**Proposition 7.11.53 (the pivot criterion).** Let $\Gamma = p\Gamma$, let $\zeta$ be an ORCS, let $C$ be a class of Theorem 7.10.50, let $S \subseteq C$ be nonempty, and let $j \in S$. Assume that for each $l \in S \setminus \{j\}$ there are $M_l \in K_j^\times$ and $n_l \in \mathbb{Z}$ with
$$\nu(M_l) + n_l\tau_j = (\delta_j - \delta_l)/p.$$
Assume also:

- (P1) $\varepsilon_l < \varepsilon_j$ for each $l \in S \setminus \{j\}$ with $n_l \ne 0$;
- (P2) one of these holds: (a) $j = 0$; (b) $j \ge 1$, and $n_l = 0$ for each $l \in S \setminus \{j\}$; (c) $j \ge 1$, and $\varepsilon_l < \varepsilon_j$ for each $l \in S \setminus \{j\}$.

Then $g_\lambda \in \mathcal{G}(\mathbb{F})$ for each $\lambda \in k^C$ with the support $S$, for each admissible choice of $i_C$ and of the $M_i$ in Theorem 7.10.50.

*Proof.* Step 1: the choice does not matter. Let $(i_C, M_i)$ and $(i'_C, M'_i)$ be two admissible choices. Then $\nu(M'_i/M_i) = (\delta_{i'_C} - \delta_{i_C})/p$ does not depend on $i$, and it lies in $\Gamma$, since $\delta_{i'_C} - \delta_{i_C} \in \Gamma = p\Gamma$. Fix $c \in \mathbb{F}^\times$ with this value. Then $M'_i/(cM_i)$ has the value $0$. The residue field is $k$, so $M'_i = c\mu_iM_i(1 + u_i)$ with $\mu_i \in k^\times$ and $\nu(u_i) > 0$. Hence
$$g'_\lambda = \sum_{i \in S}\lambda_iM_i'^p\zeta_i = c^p\sum_{i \in S}\lambda_i\mu_i^p\bigl(M_i(1 + u_i)\bigr)^p\zeta_i.$$
Apply Lemma 7.10.49 with $c_i = M_i$, $c'_i = M_i(1 + u_i)$ and the coefficients $\lambda_i\mu_i^p \in k^\times$. Its hypotheses hold, since $p\nu(M_i) + \delta_i = \delta_{i_C}$ for each $i$ and $\nu(M_iu_i) > \nu(M_i)$. It gives $c^{-p}g'_\lambda \parallel g_{\lambda''}$ with $\lambda''_i = \lambda_i\mu_i^p$, where $g_{\lambda''}$ is formed with the first choice. The vector $\lambda''$ has the support $S$. Goodness does not change under $\parallel$ (Lemma 6.22.2, part 3), nor under multiplication by a nonzero $p$-th power (Proposition 6.11.11, part 3). The map $\lambda \mapsto \lambda''$ is a bijection of the set of vectors with the support $S$. So it is enough to prove the claim for one admissible choice and for each $\lambda$ with the support $S$.

Step 2: the normal form. Take $i_C = j$, $M_j = 1$, $M'_l = M_l\zeta_j^{n_l}$ for $l \in S \setminus \{j\}$, and any admissible $M_i$ for $i \in C \setminus S$. Then $p\nu(M'_l) = \delta_j - \delta_l$, so this choice is admissible. Let $\lambda$ have the support $S$. Then $\lambda_j \ne 0$, and $\lambda_j^{-1}$ is a $p$-th power, since $k$ is perfect. By Proposition 6.11.11, part 3, it is enough to show that this element is good:
$$g' = \lambda_j^{-1}g_\lambda = \zeta_j + \sum_{n \in F}N_n\zeta_j^n, \qquad F = \{pn_l : l \in S \setminus \{j\}\}, \qquad N_n = \sum_{l : pn_l = n}\frac{\lambda_l}{\lambda_j}M_l^p\zeta_l.$$
Each $N_n$ lies in $K_j$. Each summand $t_l = (\lambda_l/\lambda_j)M_l^p\zeta_j^{pn_l}\zeta_l$ has the value $(\delta_j - \delta_l) + \tau_l = \delta_j - \varepsilon_l$, and $\tau_j = \delta_j - \varepsilon_j$. We remove from $F$ the $n$ with $N_n = 0$. If $F$ is empty, then $g' = \zeta_j$ is good by Proposition 6.11.11, part 4.

Step 3: each $n_l = 0$. Then $g' = \zeta_j + N_0$ with $N_0 \in K_j$, so $K_j(g') = k(\zeta)$. Hence the $\zeta_i$ with $i \ne j$ and $g'$ generate a field of transcendence degree $m + 1$, so they are algebraically independent, and the field is dense in $\mathbb{F}$. These are the hypotheses of Lemma 7.6.10 in the slot $j$. In case (a), case (i) of Lemma 7.6.10 applies. In case (b), the rational rank of $\Gamma_{K_j}$ is $m$ by Lemma 7.11.52, part 4, so case (ii) applies. In case (c), $\nu(N_0) \ge \min_l(\delta_j - \varepsilon_l) > \delta_j - \varepsilon_j = \tau_j$, so $\nu(g') = \tau_j = w_j$. This value is not in the $\mathbb{Q}$-span of the other $w_i$, so case (iii) applies. So $g'$ is good.

Step 4: some $n_l \ne 0$. Then (b) fails, so (a) or (c) holds. We apply Lemma 7.6.11 in the slot $j$ with the finite set $F$. For $n \in F \setminus \{0\}$ it needs $\nu(N_n\zeta_j^n) > \tau_j$. This holds, since $N_n\zeta_j^n$ is the sum of the $t_l$ with $pn_l = n$, so $\nu(N_n\zeta_j^n) \ge \min(\delta_j - \varepsilon_l)$ over these $l$, and (P1) applies to them because $n_l \ne 0$. For $j \ge 1$ the lemma also needs $0 \notin F$ or $\nu(N_0) > \tau_j$. In case (c) this holds as in Step 3. So $g'$ is good. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Proposition A3.8, with the referee's fix: the scope is stated (Steps 2 to 4 hold for each system and each $\Gamma$), and the rank condition in (P2)(b) is dropped, since it always holds when $\Gamma = p\Gamma$. It depends on Lemmas 7.6.10 and 7.6.11, which had no check by a second person, and on Lemma 7.10.49 and Lemma 6.22.2, part 3, with their status. No outside expert has read it.

This statement is not in Lean.

The orthogonality of $\zeta$ and the condition $\Gamma = p\Gamma$ are used only to define $g_\lambda$ and its admissible choices (Theorem 7.10.50) and in Step 1. Steps 2 to 4 prove a statement for each system and each $\Gamma$: an element $\zeta_j + \sum_{n \in F}N_n\zeta_j^n$ with $N_n \in K_j$ that satisfies the value conditions of Steps 3 and 4 is good. In that form, case (b) needs the rank condition of Lemma 7.6.10, case (ii). This general form is a statement on Lemmas 7.6.10 and 7.6.11, not on Conjecture 7.10.55. The criterion does not apply when for each $j \in S$ some $(\delta_j - \delta_l)/p$ is not in $\Gamma_{K_j} + \mathbb{Z}\tau_j$, or the conditions (P1) and (P2) fail. Ties $\varepsilon_l = \varepsilon_j$ at the maximum are not covered.

**Corollary 7.11.54 (the slot $0$, and the known cases).** Let $\Gamma = p\Gamma$, let $\zeta$ be an ORCS, let $C$ be a class of Theorem 7.10.50, and let $\lambda \in k^C$ have the support $S$.

1. Assume that $0 \in S$, and that for each $l \in S \setminus \{0\}$ there are $M_l \in k(X)^\times$ and $n_l \in \mathbb{Z}$ with $\nu(M_l) + n_l\tau_0 = (\delta_0 - \delta_l)/p$, such that $\varepsilon_l < \varepsilon_0$ whenever $n_l \ne 0$. Then $g_\lambda \in \mathcal{G}(\mathbb{F})$.
2. Proposition 7.10.51 is the case of Proposition 7.11.53 with $j = 0$ and each $n_l = 0$.
3. Let $i \ne j$ lie in $C$, and let $g = \zeta_i + \lambda a^p\zeta_j$ be the element of Corollary 7.6.14 for this $\zeta$. If (B1) of Corollary 7.6.14 holds, then the hypotheses of Proposition 7.11.53 hold for $S = \{i, j\}$ with the pivot $i$. So under $\Gamma = p\Gamma$ and for an ORCS, the goodness in Corollary 7.6.14 under (B1) also follows from Proposition 7.11.53.

*Proof.* (1) We have $K_0 = k(X)$ and $\Gamma_{K_0} = \Gamma_X$. Apply Proposition 7.11.53 with $j = 0$ and (P2)(a). The condition on $\varepsilon_0$ is (P1).

(2) In Proposition 7.10.51, $\lambda_0 \ne 0$, so $0 \in S$. Each $(\delta_0 - \delta_i)/p$ lies in $\Gamma_X = \nu(k(X)^\times)$, so it is $\nu(M_i)$ with $M_i \in k(X)^\times$, and we can take $n_i = 0$. Then (P1) is empty, and (P2)(a) holds.

(3) Put $\gamma = (\delta_i - \delta_j)/p = \nu(a)$. With $i_C = i$, $M_i = 1$ and $M_j = a$, the choice is admissible, and $g = g_\lambda$ for the vector with $\lambda_i = 1$ and $\lambda_j = \lambda$. Its support is $\{i, j\}$. Condition (B1) gives $M \in K_i$ and $n \in \mathbb{Z}$ with $\nu(M) + n\tau_i = \gamma$. This is the representation of Proposition 7.11.53 with the pivot $i$, $M_j = M$ and $n_j = n$. First let $n \ne 0$. Then (B1) asks for $p\gamma + \tau_j > \tau_i$. Since $p\gamma = \delta_i - \delta_j$, this is $\delta_i - \tau_i > \delta_j - \tau_j$, that is, $\varepsilon_j < \varepsilon_i$. This is (P1), and (P2) holds by (a) if $i = 0$ and by (c) if $i \ge 1$. Now let $n = 0$. Then (P1) is empty. If $i = 0$, (P2)(a) holds. If $i \ge 1$, (P2)(b) holds. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Corollary A3.9, parts 2 and 3, with the referee's fix: part 3 claims only the case of Corollary 7.6.14 under (B1) with $\Gamma = p\Gamma$ and an ORCS. It depends on Proposition 7.11.53 with its status. No outside expert has read it.

This statement is not in Lean.

Corollary 7.6.14 itself assumes only that the pair $(d\zeta_i, d\zeta_j)$ is orthogonal, and it allows each $\Gamma$. So it is not a case of Proposition 7.11.53. A first form of the note had one more part, a pivot $j \ge 1$ with $\Gamma_{K_j}$ of rational rank $m - 1$. By Lemma 7.11.52, part 4, no such slot exists when $\Gamma = p\Gamma$, so that part said nothing, and we leave it out. For the fields of Section 6.32 the classes are single indices, so $S = \{j\}$ and the criterion holds with $g' = \zeta_j$. Spectator fields have $\Gamma \ne p\Gamma$, so Theorem 7.10.50 and Proposition 7.11.53 do not apply to them. Only the general form of Steps 2 to 4 applies there.

#### Monomial classes from one slot

Conjecture 7.10.12 asks: for each coset $C \ne p\Gamma$ of $p\Gamma$ in $\Gamma$, is there a system $\zeta$ and $v \in \mathbb{Z}^N$ with $\nu(\zeta^v) \in C$? By Proposition 7.10.9 it would prove the ramified half of (UP$_m$) without Section 3.50. Here we reach the cosets from one slot of rank $m - 1$.

**Theorem 7.11.55 (monomial classes from one slot).** Let $\mathbb{F}$ be as in the Setting with $m \ge 2$, let $\zeta$ be a system, and let $1 \le l \le m$ be such that $\Gamma_{K_l}$ has the rational rank $m - 1$.

1. Let $\gamma \in \Gamma$ with $\gamma \notin \Gamma_{K_l} + p\Gamma$. Then there are $h \in K_l^\times$ and $a \in \mathbb{Z}$ with $p \nmid a$ such that the family $\zeta'$, which is $\zeta$ with $X_l$ replaced by $X_lh$, is a system, and $\nu((X_lh)^a) \in \gamma + p\Gamma$.
2. If $\Gamma_{K_l} = p\Gamma_{K_l}$, then Conjecture 7.10.12 holds for $\mathbb{F}$, and $\Gamma/p\Gamma \cong \mathbb{F}_p$.
3. The field $\overline{K}_l$ is a rational complete field of rational rank $m - 1$ with the system $(T, X_i : i \ne l)$. If $\overline{K}_l$ is of the analytic regime, that is, $[\overline{K}_l : \overline{K}_l^p] = p^m$, and Conjecture 7.10.12 holds for $\overline{K}_l$, then Conjecture 7.10.12 holds for $\mathbb{F}$.
4. If $\mathbb{F}$ is in the open class, then so is $\overline{K}_l$.
5. If the hypotheses of part 2 or of part 3 hold, then each ramified $c \in \mathbb{F}$ is good, by a proof without Section 3.50.

*Proof.* By Lemma 7.11.52, part 2, each $\gamma \in \Gamma$ is $\gamma' + aw_l$ with unique $\gamma' \in \Gamma_{K_l}$ and $a \in \mathbb{Z}$, and $\Gamma_{K_l} + p\Gamma = \Gamma_{K_l} + p\mathbb{Z}w_l$.

(1) Let $h \in K_l^\times$. Since $h \in K_l$, $k(\zeta_i : i \ne l)(X_lh) = k(\zeta)$. So the $m + 1$ members of $\zeta'$ are algebraically independent, and they generate a dense field. The values of the $X$-slots of $\zeta'$ are the $w_i$ with $i \ne l$ and $w_l + \nu(h)$. They are linearly independent over $\mathbb{Q}$, because $\nu(h)$ lies in $\mathbb{Q}\Gamma_{K_l}$, which is the span of the $w_i$ with $i \ne l$, and $w_l$ is not in that span (Lemma 7.11.52, part 1). So $\zeta'$ is a system by Definition 6.11.7 and Remark 6.12.5, part 2. Now write $\gamma = \gamma' + aw_l$. The condition $\gamma \notin \Gamma_{K_l} + p\Gamma$ means $p \nmid a$. Take $a' \in \mathbb{Z}$ with $aa' \equiv 1 \pmod p$, and take $h \in K_l^\times$ with $\nu(h) = a'\gamma'$. Then $\nu((X_lh)^a) = aw_l + aa'\gamma'$, and $\nu((X_lh)^a) - \gamma = (aa' - 1)\gamma' \in p\Gamma_{K_l} \subseteq p\Gamma$.

(2) Here $\Gamma_{K_l} = p\Gamma_{K_l} \subseteq p\Gamma$, so $\Gamma_{K_l} + p\Gamma = p\Gamma$. So each coset other than $p\Gamma$ is reached by part 1, with $v = ae_l$ for the system $\zeta'$. By Lemma 7.11.52, part 2, $\Gamma/p\Gamma \cong 0 \oplus \mathbb{F}_p$.

(3) We check Definition 6.11.7 for $\overline{K}_l$. The rank $m - 1$ is at least $1$. The field $\overline{K}_l$ is complete, as a closed subfield of a complete field. The valuation has rank one and is trivial on $k$. The residue field lies between $k$ and the residue field $k$ of $\mathbb{F}$, so it is $k$. The value group is $\Gamma_{K_l}$, of rational rank $m - 1$. The family $(T, X_i : i \ne l)$ is algebraically independent, its $X$-values are linearly independent over $\mathbb{Q}$, and it generates $K_l$, which is dense in $\overline{K}_l$.

Let $\eta$ be a system of $\overline{K}_l$. Then $\eta$ together with $X_l$, as one more $X$-slot, is a system of $\mathbb{F}$. Indeed, $\eta$ is algebraically independent, and $X_l$ is transcendental over $\overline{K}_l \supseteq k(\eta)$ by Lemma 7.11.52, part 3. The $X$-values of $\eta$ lie in $\mathbb{Q}\Gamma_{K_l}$ and are linearly independent over $\mathbb{Q}$, and $w_l \notin \mathbb{Q}\Gamma_{K_l}$. The closure of $k(\eta, X_l)$ contains $\overline{K}_l$ and $X_l$, so it contains $k(\zeta)$, and it is $\mathbb{F}$.

Now let $\gamma = \gamma' + aw_l \notin p\Gamma$. If $p \nmid a$, use part 1. If $p \mid a$, then $\gamma' \notin p\Gamma_{K_l}$, since otherwise $\gamma \in p\Gamma$. By Conjecture 7.10.12 for $\overline{K}_l$ there are a system $\eta$ of $\overline{K}_l$ and an exponent vector $u$ with $\nu(\eta^u) \in \gamma' + p\Gamma_{K_l}$. This set lies in $\gamma' + p\Gamma = \gamma + p\Gamma$, since $aw_l \in p\Gamma$. And $\eta^u$ is a monomial in the system $(\eta, X_l)$ of $\mathbb{F}$.

(4) By Lemma 7.11.52, part 2, $\dim_{\mathbb{F}_p}\Gamma_{K_l}/p\Gamma_{K_l} = \dim_{\mathbb{F}_p}\Gamma/p\Gamma - 1 < m - 1$.

(5) Let $c$ be ramified. By Proposition 7.6.2, part 2, there is $b \in \mathbb{F}$ with $\gamma = \nu(c - b^p) \in \Gamma \setminus p\Gamma$. By part 2 or part 3, Conjecture 7.10.12 holds for $\mathbb{F}$, so there are a system $\zeta''$ and $v$ with $\nu(\zeta''^v) \in \gamma + p\Gamma$. Then Proposition 7.10.9 shows that $c$ is good. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Theorem A3.10, with the referee's fix: the remark that the hypothesis forces $\Gamma \ne p\Gamma$ is added. Part 5 depends on Proposition 7.10.9, which depends on Lemma 6.12.6 and Corollary 6.15.6, and on Proposition 7.6.2, part 2, whose step from (c) to (b) had no check by a second person, all with their status. No outside expert has read it.

This statement is not in Lean.

By Lemma 7.11.52, part 4, the hypothesis of the theorem forces $\Gamma \ne p\Gamma$. So the theorem says nothing on fields with $\Gamma = p\Gamma$, where Conjecture 7.10.12 is empty. For $m = 2$ in the open class, a slot of rank $1$ has $\dim_{\mathbb{F}_p}\Gamma_{K_l}/p\Gamma_{K_l} = \dim_{\mathbb{F}_p}\Gamma/p\Gamma - 1 \le 0$, so part 2 applies. For a spectator field $\mathbb{F}_0\langle y\rangle$ with one spectator and $\Gamma_0 = p\Gamma_0$, the slot of $y$ has $K_y = k(T, X)$, which is dense in $\mathbb{F}_0$, so $\Gamma_{K_y} = \Gamma_0$, and part 2 gives Conjecture 7.10.12. This agrees with Proposition 7.10.11, part 2, which reaches these fields by another route.

**Conjecture 7.11.56 (slot rank when $\Gamma \ne p\Gamma$).** Let $\mathbb{F}$ be as in the Setting, of the open class, of rational rank $m \ge 2$, with $\Gamma \ne p\Gamma$. Then $\mathbb{F}$ has a system $\zeta$ and an $X$-slot $l$ such that $\Gamma_{K_l}$ has the rational rank $m - 1$, and, if $\Gamma_{K_l} \ne p\Gamma_{K_l}$, also $[\overline{K}_l : \overline{K}_l^p] = p^m$.

Status: an open conjecture. From A3, Conjecture A3.12'.

This statement is not in Lean.

Proposition 7.11.68 shows that this conjecture is the same as the statement that case (β) of Corollary 7.11.61 is empty. The evidence is weak. The conjecture holds for the spectator fields over a $p$-divisible base with one spectator, by the remark after Theorem 7.11.55. We know no reason why a system must have such a slot when $\Gamma \ne p\Gamma$. If each $X$-slot of each system has the rational rank $m$, then Theorem 7.11.55 gives nothing. When $\Gamma = p\Gamma$, Lemma 7.11.52, part 4, forces this case, and that is why the conjecture assumes $\Gamma \ne p\Gamma$. Without this assumption the statement is false (Proposition 7.11.58).

**Corollary 7.11.57 (the induction on the rank).** Assume Conjecture 7.11.56 for each field of the open class of rational rank $m'$ with $2 \le m' \le m$ and $\Gamma \ne p\Gamma$. Then Conjecture 7.10.12 holds for each field as in the Setting of the open class and of rational rank at most $m$. So each ramified element of such a field is good, by a proof without Section 3.50.

*Proof.* We use induction on the rational rank $m'$ of the field $\mathbb{F}$. If $m' = 1$, the open class means $\dim_{\mathbb{F}_p}\Gamma/p\Gamma < 1$, so $\Gamma = p\Gamma$, and Conjecture 7.10.12 is empty, since there is no coset other than $p\Gamma$. If $m' \ge 2$ and $\Gamma = p\Gamma$, the conjecture is empty for the same reason.

Let $m' \ge 2$ and $\Gamma \ne p\Gamma$. Conjecture 7.11.56 gives a system $\zeta$ and an $X$-slot $l$ such that $\Gamma_{K_l}$ has the rational rank $m' - 1$. If $\Gamma_{K_l} = p\Gamma_{K_l}$, Theorem 7.11.55, part 2, gives Conjecture 7.10.12 for $\mathbb{F}$. Here we do not need the analytic regime for $\overline{K}_l$. Otherwise, $\overline{K}_l$ is a rational complete field of rational rank $m' - 1$ (Theorem 7.11.55, part 3), it is in the open class (Theorem 7.11.55, part 4), and it is of the analytic regime by Conjecture 7.11.56. Since $1 \le m' - 1 < m'$, the induction hypothesis gives Conjecture 7.10.12 for $\overline{K}_l$, and Theorem 7.11.55, part 3, gives it for $\mathbb{F}$.

The last claim follows from Theorem 7.11.55, part 5, or directly from Proposition 7.6.2, part 2, and Proposition 7.10.9, as in the proof of that part. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Corollary A3.11, with the referee's fix: the hypothesis is Conjecture 7.11.56, which assumes $\Gamma \ne p\Gamma$; the case $\Gamma = p\Gamma$ is empty; and the case $\Gamma_{K_l} = p\Gamma_{K_l}$ uses part 2 of Theorem 7.11.55 without the analytic regime for $\overline{K}_l$. It depends on Theorem 7.11.55 with its status. No outside expert has read it.

This statement is not in Lean.

For $m' = 2$ the first case always applies. A slot of rank $1$ has $\dim_{\mathbb{F}_p}\Gamma_{K_l}/p\Gamma_{K_l} = \dim_{\mathbb{F}_p}\Gamma/p\Gamma - 1 < 1$ in the open class, so $\Gamma_{K_l} = p\Gamma_{K_l}$.

**Proposition 7.11.58 (the first form of the slot conjecture is false).** Let $\mathbb{F}$ be as in the Setting with $m \ge 2$ and $\Gamma = p\Gamma$. Then $\mathbb{F}$ is in the open class, and no $X$-slot $l$ of any system of $\mathbb{F}$ has $\Gamma_{K_l}$ of rational rank $m - 1$. So $\mathbb{F}$ is a counterexample to this statement, which is therefore false: "each field of the open class of rational rank $m \ge 2$ has a system $\zeta$ and an $X$-slot $l$ such that $\Gamma_{K_l}$ has the rational rank $m - 1$ and $[\overline{K}_l : \overline{K}_l^p] = p^m$". Such fields $\mathbb{F}$ exist:

1. the fields $\mathbb{F}_m$ of Section 6.32, for each $m \ge 2$;
2. the field of Theorem 6.31.10, with $m = 2$;
3. the fields of Theorem 6.22.18, for each $m \ge 2$.

*Proof.* We have $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 0 < m$, so $\mathbb{F}$ is in the open class. By Lemma 7.11.52, part 4, each $X$-slot of each system has the rational rank $m$. For the examples: (1) by Theorem 6.32.15, part 1, $\mathbb{F}_m$ is a rational complete field of rational rank $m$ of the analytic regime with $\Gamma = p\Gamma$. (2) By Theorem 6.31.10, with Propositions 6.31.3 and 6.31.6, the field is a rational complete field of rational rank $2$ of the analytic regime with $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2 = p\Gamma$. (3) By Proposition 6.22.16, parts 2 and 5, these fields are rational complete of rational rank $m$ and of the analytic regime, with $\Gamma = \bigoplus_i\mathbb{Z}[1/p]w_i = p\Gamma$. $\square$

Status: a claim with a written proof, checked by one referee. From A3, Result A3.13, which writes out the referee's finding that the first form of Conjecture A3.12 is false. It depends on Theorem 6.32.15, on Theorem 6.31.10 with Propositions 6.31.3 and 6.31.6, and on Proposition 6.22.16, with their status. The referee did not check Section 6.31 in detail. No outside expert has read it.

This statement is not in Lean.

So the slot method of Theorem 7.11.55 says nothing on the fields where Conjecture 7.10.55 and Problem 6.22.22 live, the fields with $\Gamma = p\Gamma$. On these fields Conjecture 7.10.12 is empty. The first form of Corollary 7.11.57 assumed the false statement above, and its hypothesis was never met for these fields. That is why Conjecture 7.11.56 assumes $\Gamma \ne p\Gamma$.

### The split by value group

In this part we split the open class into three cases. The first case is given by the essential rank, and the other two cases are given by the value group. We reduce the first case to one statement (T$_m$) on ties over a base of rank $m - 1$. We show that the second case is empty if and only if Conjecture 7.11.56 holds. In the third case we replace the orthogonal system of Theorem 7.10.50 by a weaker object, a member distance basis. All results of this part are reductions. None of them proves (UP) for a field for which Chapter 6 or Section 7.10 does not already give it.

In this part $k$ is algebraically closed, and a field means a rational complete field of rational rank $m$ of the analytic regime, as in the Setting. We put $s_{\mathbb{F}} = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$. The field $\mathbb{F}$ is in the *open class* if $s_{\mathbb{F}} < m$. If $s_{\mathbb{F}} = m$, then $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ by Proposition 6.12.1, part 2. We say that (UP) holds for $\mathbb{F}$ if $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$, and (UP$_j$) means that (UP) holds for each field of rational rank $j$. (UP$_1$) and (UP$_2$) hold by Remark 6.11.14, part 2, which uses Theorem 3.48.7. We write $d(s) = \operatorname{dist}(s, \mathbb{F}^p)$, and $\operatorname{er}(\mathbb{F})$ is the essential rank of Definition 6.26.5. The relation $s' \parallel s$ is that of Definition 7.6.5. By Lemma 7.6.6 it is an equivalence relation on $\mathbb{F} \setminus \mathbb{F}^p$, and an element is good if and only if each element of its class is good. The classes are the *directions*.

#### Splittings and the three cases

**Definition 7.11.59 (splittings and split monomials).** A *splitting* of $\mathbb{F}$ is an isomorphism of valued fields $\sigma \colon \mathbb{F}_0\langle y\rangle \to \mathbb{F}$ over $k$. Here $\mathbb{F}_0$ is a rational complete field of rational rank $m_0 = m - |J| \ge 1$ of the analytic regime, and $\mathbb{F}_0\langle y\rangle$ is the field of Definition 6.16.2, with a finite set $J \ne \emptyset$ and weights $w \in \mathbb{R}^J$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$. We call $\mathbb{F}_0$ the *base* of $\sigma$. The splitting is a *one-spectator splitting* if $|J| = 1$. For $s \in \mathbb{F}_0\langle y\rangle$ we use the notation of Section 6.16: $g_a = c_a(s) \in \mathbb{F}_0$ is the coefficient of $s$ at $a \in \mathbb{Z}^J$ (Proposition 6.16.3), $d_0(g) = \operatorname{dist}(g, \mathbb{F}_0^p)$ for $g \in \mathbb{F}_0$, $e_a(s) = d_0(g_a) + a \cdot w$ if $a \in p\mathbb{Z}^J$, and $e_a(s) = \nu(g_a) + a \cdot w$ if $a \notin p\mathbb{Z}^J$. For $s \notin \mathbb{F}_0\langle y\rangle^p$, $A(s)$ is the set of the $a$ with $e_a(s) = d(s)$. The element $s$ has a *tie* if $|A(s)| \ge 2$. The tie is *pure* if $A(s) \subseteq p\mathbb{Z}^J$, and *mixed* otherwise (Definition 6.16.9). For $s \in \mathbb{F} \setminus \mathbb{F}^p$, the coefficients, the set $A(s)$ and the ties of $s$ *for* $\sigma$ are those of $\sigma^{-1}(s)$. A *split monomial* for $\sigma$ is an element $\sigma(gy^a)$ with $g \in \mathbb{F}_0^\times$, $a \in \mathbb{Z}^J$ and $gy^a \notin \mathbb{F}_0\langle y\rangle^p$.

Status: definitions. From A5, the Setting of A5.

By Lemma 6.26.1 a splitting maps $p$-th powers to $p$-th powers and good elements to good elements, and it keeps values. So it keeps distances and the relation $\parallel$. When we fix one splitting, we identify $\mathbb{F}$ with $\mathbb{F}_0\langle y\rangle$ through it. For a one-spectator splitting we write $\mathbb{F}_1$, $\Gamma_1$ and $d_1$ for the base, its value group and its distance.

**Proposition 7.11.60 (slots, essential rank and spectators).** Let $m \ge 2$. These conditions are equivalent.

1. There are a system $(T, X)$ of $\mathbb{F}$ and a slot $l \in \{1, \dots, m\}$ such that the value group of $K_l = k(T, X_i : i \ne l)$ has the rational rank $m - 1$.
2. $\operatorname{er}(\mathbb{F}) \le m - 1$.
3. $\mathbb{F}$ has a one-spectator splitting.

Also these claims hold.

- (a) In condition 1, the closure $\bar K_l$ of $K_l$ in $\mathbb{F}$ is a rational complete field of rational rank $m - 1$ of the analytic regime, with the system $(T, X_i : i \ne l)$. There is an isomorphism of valued fields $\bar K_l\langle y\rangle \to \mathbb{F}$ over $\bar K_l$ with $y \mapsto X_l$, for the weight $\nu(X_l)$.
- (b) If the conditions hold, then $\Gamma \ne p\Gamma$.
- (c) Let $\sigma \colon \mathbb{F}_0\langle y\rangle \to \mathbb{F}$ be a splitting with $|J| \ge 2$, let $(T, X)$ be a system of $\mathbb{F}_0$, and let $n \in J$. Let $\mathbb{F}_{I'}$ be the closure of $k(T, X, y_j : j \ne n)$ in $\mathbb{F}_0\langle y\rangle$. Then $\mathbb{F}_{I'}$ is a rational complete field of rational rank $m - 1$ of the analytic regime, and it contains $\mathbb{F}_0$ and the $y_j$ with $j \ne n$. There is a one-spectator splitting $\tau \colon \mathbb{F}_{I'}\langle u\rangle \to \mathbb{F}$ with the base $\mathbb{F}_{I'}$ and the weight $w_n$, such that $\tau = \sigma$ on $\mathbb{F}_{I'}$ and $\tau(u) = \sigma(y_n)$.

*Proof.* (1) implies (2). Put $I = \{1, \dots, m\} \setminus \{l\}$. Then $|I| = m - 1 \ge 1$, and $k(T, X_I) = K_l$ has a value group of rational rank $|I|$. So $I$ is essential for $(T, X)$ (Definition 6.26.5), and $\operatorname{er}(\mathbb{F}) \le m - 1$.

(2) implies (1). There are a system $(T, X)$ and a set $I$ that is essential for $(T, X)$ with $1 \le |I| \le m - 1$. Choose $I' \supseteq I$ with $|I'| = m - 1$. By Lemma 6.26.3, $\Gamma_{k(T, X_{I'})}$ has the rational rank $|I'| = m - 1$. Let $l$ be the index outside $I'$. Then $K_l = k(T, X_{I'})$, and condition 1 holds.

(2) is equivalent to (3). This is Proposition 6.26.7, part 1 if and only if part 2, with $r = m - 1$. Part 2 there is the existence of a splitting with a base of rational rank $m - 1$, so with $|J| = 1$.

(a) Put $I = \{1, \dots, m\} \setminus \{l\}$. The hypothesis of Proposition 6.26.2 holds for $I$, and $\mathbb{F}_I = \bar K_l$. Part 1 of Proposition 6.26.2 says that $\bar K_l$ is a rational complete field of rational rank $m - 1$ of the analytic regime, with the system $(T, X_I)$. Part 3 gives the isomorphism.

(b) By Proposition 6.26.8, part 2, $\Gamma = p\Gamma$ implies $\operatorname{er}(\mathbb{F}) = m$. So condition 2 implies $\Gamma \ne p\Gamma$.

(c) By Proposition 6.16.4, part 1, $(T, X, y)$ is a system of $\mathbb{F}_0\langle y\rangle$, with the $y_j$ after the $X_i$. Let $I_0$ be the set of the slots of $X$, so $|I_0| = m_0 \ge 1$. The field $k(T, X)$ is dense in $\mathbb{F}_0$, so it has the value group $\Gamma_0$ (Lemma 3.45.5, part 2), of rational rank $m_0$. So $\Gamma_{k(T, X)}$ has the rational rank $|I_0|$. Put $I' = I_0 \cup (J \setminus \{n\})$. By Lemma 6.26.3, $\Gamma_{k(T, X, y_j : j \ne n)}$ has the rational rank $|I'| = m - 1$, and $1 \le |I'| \le m - 1$. Proposition 6.26.2, parts 1 and 2, applied to $\mathbb{F}_0\langle y\rangle$ and $I'$, says that $\mathbb{F}_{I'}$ is a rational complete field of rational rank $m - 1$ of the analytic regime, and that $w_n$ is independent modulo $\Gamma_{\mathbb{F}_{I'}} \otimes \mathbb{Q}$. Part 3 gives an isomorphism of valued fields $\rho \colon \mathbb{F}_{I'}\langle u\rangle \to \mathbb{F}_0\langle y\rangle$ over $\mathbb{F}_{I'}$ with $\rho(u) = y_n$. Put $\tau = \sigma \circ \rho$. The field $\mathbb{F}_{I'}$ is closed and contains $k(T, X)$, so it contains the closure $\mathbb{F}_0$ of $k(T, X)$. It contains the $y_j$ with $j \ne n$ by its definition. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Proposition A5.1. Note A8 checked the proof again and found no false step. No outside expert has read it.

This statement is not in Lean.

Part (a) shows that in condition 1 the base $\bar K_l$ is always of the analytic regime. So this need not be assumed where Conjecture 7.11.56 or the slot results of A3 use a slot.

**Corollary 7.11.61 (the three cases).** Let $m \ge 1$, and let $\mathbb{F}$ be in the open class. Then exactly one of these conditions holds.

- (α) $\operatorname{er}(\mathbb{F}) \le m - 1$. In this case $\Gamma \ne p\Gamma$.
- (β) $\operatorname{er}(\mathbb{F}) = m$ and $\Gamma \ne p\Gamma$.
- (b) $\Gamma = p\Gamma$. In this case $\operatorname{er}(\mathbb{F}) = m$.

We say that $\mathbb{F}$ is *of case* (α), (β) or (b). Also $s_{\mathbb{F}} \ge m - \operatorname{er}(\mathbb{F})$. If $m = 1$, only case (b) occurs.

*Proof.* First, $1 \le \operatorname{er}(\mathbb{F}) \le m$. The lower bound holds because an essential set is not empty. For the upper bound, let $(T, X)$ be a system. Then $k(T, X)$ is dense in $\mathbb{F}$, so its value group is $\Gamma$ (Lemma 3.45.5, part 2), of rational rank $m$. So the set $\{1, \dots, m\}$ is essential.

Let $m \ge 2$. In case (α), Proposition 7.11.60, part (b), gives $\Gamma \ne p\Gamma$. In case (b), Proposition 6.26.8, part 2, gives $\operatorname{er}(\mathbb{F}) = m$. So the three conditions exclude each other. If $\Gamma = p\Gamma$, case (b) holds. If $\Gamma \ne p\Gamma$, then $\operatorname{er}(\mathbb{F}) \le m - 1$ or $\operatorname{er}(\mathbb{F}) = m$, and case (α) or case (β) holds. The inequality $s_{\mathbb{F}} \ge m - \operatorname{er}(\mathbb{F})$ is Proposition 6.26.8, part 1.

Let $m = 1$. Then $\operatorname{er}(\mathbb{F}) = 1 = m$, so case (α) does not occur. The open class means $s_{\mathbb{F}} = 0$, that is $\Gamma = p\Gamma$. So case (b) holds. The inequality holds because $m - \operatorname{er}(\mathbb{F}) = 0$. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Corollary A5.2, with the referee's fix: the statement is for $m \ge 1$, and for $m = 1$ only case (b) occurs. No outside expert has read it.

This statement is not in Lean.

By Proposition 7.11.60, a field of case (α) is a field with a one-spectator splitting. Case (β) is the open class with $\Gamma \ne p\Gamma$ and no splitting. Case (b) is the case of Section 6.22 and of Theorem 7.10.50.

#### Elements with no tie

**Proposition 7.11.62 (no tie means parallel to a split monomial).** Fix a splitting of $\mathbb{F}$, and identify $\mathbb{F}$ with $\mathbb{F}_0\langle y\rangle$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$. Then $s$ has no tie if and only if $s \parallel gy^a$ for a split monomial $gy^a$.

*Proof.* Assume that $s$ has no tie, so $A(s) = \{a\}$. Put $\delta = d(s)$. By Lemma 6.16.7, parts 3 and 4, $\delta = e_a(s) < \infty$. Put $c = g_ay^a$, with $g_a = c_a(s)$. By Proposition 6.16.3, part 4, the only nonzero coefficient of $c$ is $g_a$, at the index $a$. So $e_a(c) = e_a(s) = \delta < \infty$, and $c \notin \mathbb{F}^p$ by Lemma 6.16.7, part 4. Also $g_a \ne 0$. So $c$ is a split monomial. The maps $c_b$ are linear (Proposition 6.16.3, part 3). So the coefficients of $s - c$ are $g_b$ at each $b \ne a$, and $0$ at $a$. So $e_b(s - c) = e_b(s)$ for $b \ne a$, and $e_a(s - c) = \infty$. By Lemma 6.16.7, parts 1 and 3, $d(s - c) = \min_{b \ne a}e_b(s)$, and this minimum exists. It is larger than $\delta$, because $a$ is the only index with $e_a(s) = \delta$. So $d(s - 1^pc) > d(s)$, and $s \parallel c$ (Definition 7.6.5).

Conversely, let $c = gy^a$ be a split monomial with $s \parallel c$. By Definition 7.6.5 there is $u \in \mathbb{F}^\times$ with $d(s - u^pc) > d(s)$. Put $s' = u^pc$ and $r = s - s'$. By Lemma 7.6.6, part 1, $d(s) = p\nu(u) + d(c)$. By Lemma 6.16.17, part 2, applied in $L = \mathbb{F}$, $d(s') = p\nu(u) + d(c)$. So $d(s') = d(s)$, $s' \notin \mathbb{F}^p$, and $d(r) > d(s')$. Lemma 6.16.17, part 4, applied to $s'$ and $r$, gives $A(s) = A(s' + r) = A(s')$. So it is enough to show that $s'$ has no tie.

We compute the coefficients of $s'$. Write $u_b = c_b(u)$ for $b \in \mathbb{Z}^J$. By Proposition 6.16.3, part 4, $c_{pb}(u^p) = u_b^p$, and $c_e(u^p) = 0$ for $e \notin p\mathbb{Z}^J$. By Proposition 6.16.3, parts 3 and 4, multiplication by $gy^a$ moves each coefficient from the index $e$ to the index $a + e$ and multiplies it by $g$. So the coefficient of $s'$ at $a + pb$ is $gu_b^p$, and the coefficient of $s'$ at each index outside $a + p\mathbb{Z}^J$ is $0$.

We compute the values $e_{a + pb}(s')$ for the $b$ with $u_b \ne 0$. The other indices have $e = \infty$. If $a \notin p\mathbb{Z}^J$, then $a + pb \notin p\mathbb{Z}^J$, and $e_{a + pb}(s') = \nu(g) + a \cdot w + p(\nu(u_b) + b \cdot w)$. If $a \in p\mathbb{Z}^J$, write $a = pa'$. Then $gy^a = (y^{a'})^pg \notin \mathbb{F}^p$, so $g \notin \mathbb{F}^p$, and $g \notin \mathbb{F}_0^p$. So $d_0(g) < \infty$. By Lemma 6.16.17, part 2, applied in $L = \mathbb{F}_0$, $d_0(gu_b^p) = d_0(g) + p\nu(u_b)$. So $e_{a + pb}(s') = d_0(g) + a \cdot w + p(\nu(u_b) + b \cdot w)$. In both cases $e_{a + pb}(s') = K + p(\nu(u_b) + b \cdot w)$, where the real number $K$ does not depend on $b$.

Assume that $b \ne b'$ give the same finite value. Then $(b' - b) \cdot w = \nu(u_b) - \nu(u_{b'}) \in \Gamma_0$. The weights are independent modulo $\Gamma_0 \otimes \mathbb{Q}$, so $b' = b$. This is a contradiction. So the least value of $e(s')$ is taken at exactly one index, and $|A(s')| = 1$. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Proposition A5.3. Note A8 checked the proof again and found no false step. The first direction is a sharper form of the proof of Theorem 6.16.10, and the converse is new. No outside expert has read it.

This statement is not in Lean.

**Corollary 7.11.63 (what Theorem 6.16.10 covers).** Fix a splitting $\sigma$ of $\mathbb{F}$ with the base $\mathbb{F}_0$.

1. Assume (UP) for $\mathbb{F}_0$. Then each split monomial for $\sigma$ is good, and each $s \in \mathbb{F} \setminus \mathbb{F}^p$ with no tie for $\sigma$ is good.
2. The set of the $s \in \mathbb{F} \setminus \mathbb{F}^p$ with a tie for $\sigma$ is a union of directions. For each such $s$ the distance is not attained, $\nu(s - b^p) \in p\Gamma$ for each $b \in \mathbb{F}$, and $s$ is not ramified.

Now let $\mathbb{F}$ be of case (α), so that $\mathbb{F}$ has a splitting (Proposition 7.11.60). The *uncovered set* $N(\mathbb{F})$ is the set of the $s \in \mathbb{F} \setminus \mathbb{F}^p$ that have a tie for each splitting of $\mathbb{F}$. We define $N(\mathbb{F})$ only in case (α).

3. $N(\mathbb{F})$ is a union of directions, and $\varphi(N(\mathbb{F})) = N(\mathbb{F})$ for each automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$. Each $s \in \mathbb{F} \setminus (\mathbb{F}^p \cup N(\mathbb{F}))$ has no tie for some splitting, and $s$ is good if (UP) holds for the base of that splitting.
4. Each ramified element of $\mathbb{F} \setminus \mathbb{F}^p$ lies outside $N(\mathbb{F})$.

*Proof.* We identify $\mathbb{F}$ with $\mathbb{F}_0\langle y\rangle$ through $\sigma$ in parts 1 and 2.

(1) Let $gy^a$ be a split monomial. If $a \notin p\mathbb{Z}^J$, then $gy^a$ is good by Proposition 6.16.6, part 2, with no hypothesis. If $a = pa'$, then $gy^a = (y^{a'})^pg$, so $g \notin \mathbb{F}^p$ and $g \notin \mathbb{F}_0^p$. By Proposition 6.16.6, part 1, $g$ is good, and by Proposition 6.11.11, part 3, $(y^{a'})^pg$ is good. Now let $s$ have no tie. By Proposition 7.11.62, $s \parallel gy^a$ for a split monomial $gy^a$, and $s$ is good by Lemma 7.6.6, part 3.

(2) By Proposition 7.11.62, the set of the elements with no tie is the union of the directions of the split monomials. So its complement in $\mathbb{F} \setminus \mathbb{F}^p$ is also a union of directions. Let $s$ have a tie. By Proposition 6.16.18, part 4, the distance $d(s)$ is not attained, and $\nu(s - b^p) \in p\Gamma$ for each $b \in \mathbb{F}$. By Proposition 7.6.2, part 2, $s$ is not ramified.

(3) $N(\mathbb{F})$ is the intersection, over all splittings, of the sets of part 2, transported to $\mathbb{F}$ by the splitting. A splitting keeps the relation $\parallel$, so each of these sets is a union of directions, and an intersection of unions of directions is a union of directions. Let $\varphi$ be an automorphism of the valued field $\mathbb{F}$ over $k$. For each splitting $\sigma$, $\varphi \circ \sigma$ is a splitting, and $(\varphi \circ \sigma)^{-1}(\varphi(s)) = \sigma^{-1}(s)$. So $s$ has a tie for $\sigma$ if and only if $\varphi(s)$ has a tie for $\varphi \circ \sigma$. Since $\sigma \mapsto \varphi \circ \sigma$ is a bijection on the splittings, $s \in N(\mathbb{F})$ if and only if $\varphi(s) \in N(\mathbb{F})$. The last claim is the definition of $N(\mathbb{F})$ and part 1.

(4) Let $s$ be ramified. By Proposition 7.6.2, part 2, $s$ is attained. The field $\mathbb{F}$ has a splitting, and by part 2 an element with a tie for it is not attained. So $s$ has no tie for this splitting, and $s \notin N(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Corollary A5.4, with the referee's fix: $N(\mathbb{F})$ is defined only in case (α); the elements with a tie are called not ramified (the note said immediate); and part 4 uses a splitting, which case (α) gives. Part 1 restates Theorem 6.16.10. No outside expert has read it.

This statement is not in Lean.

With Proposition 7.11.64 below, parts 3 and 4 show that in case (α) each ramified element is good under (UP$_{m-1}$). This does not use Proposition 6.11.11, part 5. The elements of $N(\mathbb{F})$ are not ramified, so a tool that needs a value outside $p\Gamma$, such as Proposition 7.10.9 or Conjecture 7.10.12, says nothing about $N(\mathbb{F})$. The part on the uncovered set studies $N(\mathbb{F})$ further.

**Proposition 7.11.64 (one spectator is enough).** Let $\mathbb{F}$ be of case (α), so $m \ge 2$. If $s \in \mathbb{F} \setminus \mathbb{F}^p$ has no tie for some splitting, then $s$ has no tie for some one-spectator splitting, whose base has the rational rank $m - 1$. So $N(\mathbb{F})$ is the set of the $s \in \mathbb{F} \setminus \mathbb{F}^p$ that have a tie for each one-spectator splitting. Under (UP$_{m-1}$), each $s \in \mathbb{F} \setminus (\mathbb{F}^p \cup N(\mathbb{F}))$ is good.

*Proof.* Let $s$ have no tie for the splitting $\sigma \colon \mathbb{F}_0\langle y\rangle \to \mathbb{F}$. If $|J| = 1$, there is nothing to prove. Let $|J| \ge 2$. By Proposition 7.11.62, $s \parallel \sigma(gy^a)$ for a split monomial $gy^a$ with $g \in \mathbb{F}_0^\times$. Choose $n \in J$, and let $\tau \colon \mathbb{F}_{I'}\langle u\rangle \to \mathbb{F}$ be the one-spectator splitting of Proposition 7.11.60, part (c). Put $h = g\prod_{j \ne n}y_j^{a_j}$. The field $\mathbb{F}_{I'}$ contains $\mathbb{F}_0$ and the $y_j$ with $j \ne n$, so $h \in \mathbb{F}_{I'}^\times$. Then $\tau(hu^{a_n}) = \sigma(h)\sigma(y_n)^{a_n} = \sigma(gy^a)$. This element is not in $\mathbb{F}^p$, so $hu^{a_n} \notin \mathbb{F}_{I'}\langle u\rangle^p$, and $\tau(hu^{a_n})$ is a split monomial for $\tau$. By Proposition 7.11.62, $s$ has no tie for $\tau$. The base $\mathbb{F}_{I'}$ has the rational rank $m - 1$.

Each one-spectator splitting is a splitting. So an element with a tie for each splitting has a tie for each one-spectator splitting. The first claim gives the converse. For the last claim, let $s \notin \mathbb{F}^p \cup N(\mathbb{F})$. By the first claim, $s$ has no tie for a one-spectator splitting with a base of rational rank $m - 1$. Under (UP$_{m-1}$), (UP) holds for this base, and Corollary 7.11.63, part 1, shows that $s$ is good. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Proposition A5.5. No outside expert has read it.

This statement is not in Lean.

#### Case (α) and the statement (T$_m$)

**Conjecture 7.11.65 (the statement (T$_m$)).** Let $m \ge 2$. The statement (T$_m$) is this. Let $\mathbb{F}_1$ be a rational complete field of rational rank $m - 1$ of the analytic regime in the open class with $\mathcal{G}(\mathbb{F}_1) = \mathbb{F}_1 \setminus \mathbb{F}_1^p$. Let $w \in \mathbb{R} \setminus \Gamma_1 \otimes \mathbb{Q}$, and let $\mathbb{F} = \mathbb{F}_1\langle y\rangle$ be the field of Definition 6.16.2 with $J = \{1\}$ and the weight $w$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ be a finite sum $s = \sum_{a \in A}g_ay^a$ with $g_a \in \mathbb{F}_1$, $A(s) = A$ and $|A| \ge 2$. Then $s \in \mathcal{G}(\mathbb{F})$. The conjecture is that (T$_m$) holds for each $m \ge 3$.

Status: proved for each $m \ge 2$ by Theorem 7.14.1, part 2. The field $\mathbb{F} = \mathbb{F}_1\langle y\rangle$ is a rational complete field of rational rank $m$ of the analytic regime (Proposition 6.16.4, parts 1 and 3), and (UP$_m$) gives $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$, so each $s$ of the statement lies in $\mathcal{G}(\mathbb{F})$. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The conjecture was open when this section was written, and we keep its statement as it was. It comes from A5, the statement (T$_m$) of Theorem A5.6. Lean proves (UP$_m$) for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035).

This statement is not in Lean.

(T$_2$) holds. Indeed, Theorem 7.11.66 below shows that (T$_m$) is a part of (UP$_m$), and (UP$_2$) holds by Remark 6.11.14, part 2, which uses Theorem 3.48.7. So the cases of Problems 6.16.15 and 6.16.16 with an open-class base of rational rank 1 hold, but only through Remark 6.11.14, part 2, and not through a method for ties. For $m \ge 3$ the evidence is listed after Proposition 7.11.67.

**Theorem 7.11.66 (case (α) is the statement (T$_m$)).** Let $m \ge 2$, and assume (UP$_{m-1}$). Then (UP) holds for each field of case (α) of rational rank $m$ if and only if (T$_m$) holds.

*Proof.* Assume (T$_m$). Let $\mathbb{F}$ be of case (α) and of rational rank $m$. By Proposition 7.11.60, $\mathbb{F}$ has a one-spectator splitting $\sigma \colon \mathbb{F}_1\langle y\rangle \to \mathbb{F}$, where $\mathbb{F}_1$ has the rational rank $m - 1$ and $w \notin \Gamma_1 \otimes \mathbb{Q}$. The splitting keeps the value group, and $\mathbb{F}$ is in the open class. So $\mathbb{F}_1\langle y\rangle$ is in the open class, and so is $\mathbb{F}_1$, by Proposition 6.16.4, part 5. By (UP$_{m-1}$), $\mathcal{G}(\mathbb{F}_1) = \mathbb{F}_1 \setminus \mathbb{F}_1^p$. By Lemma 6.26.1, part 2, it is enough to show that each $s \in \mathbb{F}_1\langle y\rangle$ with $s \notin \mathbb{F}_1\langle y\rangle^p$ is good. If $s$ has no tie, then $s$ is good by Theorem 6.16.10. Let $s$ have a tie, and put $A = A(s)$ and $s_A = \sum_{a \in A}g_ay^a$. By Proposition 6.16.18, parts 1 and 2, $A$ is finite, $s_A \notin \mathbb{F}_1\langle y\rangle^p$, $A(s_A) = A$, and $s$ is good if and only if $s_A$ is good. Here $|A| \ge 2$. So (T$_m$) applies to $s_A$, and $s_A$ is good. So $s$ is good.

Conversely, assume (UP) for each field of case (α) of rational rank $m$. Let $\mathbb{F}_1$, $w$, $\mathbb{F} = \mathbb{F}_1\langle y\rangle$ and $s$ be as in (T$_m$). By Proposition 6.16.4, parts 1 and 3, $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime. The identity of $\mathbb{F}$ is a splitting with a base of rational rank $m - 1$, so $\operatorname{er}(\mathbb{F}) \le m - 1$ by Proposition 6.26.7, part 2 implies part 1, with $r = m - 1$. The field $\mathbb{F}$ is in the open class by Proposition 6.16.4, part 5, since $\mathbb{F}_1$ is. So $\mathbb{F}$ is of case (α), (UP) holds for $\mathbb{F}$, and $s \in \mathcal{G}(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Theorem A5.6. It depends on Theorem 6.16.10 and on Proposition 6.16.18, part 2, with their status. The induction uses only (UP$_{m-1}$), and not (UP$_j$) for all $j < m$. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.67 (the shape of the ties in (T$_m$)).** Let $m \ge 2$, and let $\mathbb{F}_1$, $w$, $\mathbb{F} = \mathbb{F}_1\langle y\rangle$ and $s = \sum_{a \in A}g_ay^a$ be as in (T$_m$).

1. Let $b \in \mathbb{Z}$. Then $y^{-pb}s$ is again an element as in (T$_m$), with the set $A - pb$, and $y^{-pb}s$ is good if and only if $s$ is good.
2. $|A \cap p\mathbb{Z}| \le m$ and $|A| \le m + 1$.
3. At most one index of $A$ lies outside $p\mathbb{Z}$, and at least one lies in $p\mathbb{Z}$. So by part 1 we may assume $0 \in A$.
4. The numbers $d_1(g_a)$ with $a \in A \cap p\mathbb{Z}$ lie in pairwise different cosets of $\Gamma_1 \otimes \mathbb{Q}$ in $\mathbb{R}$. At least one of them lies outside $\Gamma_1 \otimes \mathbb{Q}$, and each of them does if the tie is mixed.
5. Let $0 \in A$. Then $s$ is in exactly one of these subcases.
   - (T-i) $A = \{0, p\}$, $A = \{0, -p\}$, or $A = \{0, n\}$ with $p \nmid n$. The elements with $A = \{0, p\}$ are the elements $g + g'y^p$ of Problem 6.16.15, and the elements with $A = \{0, n\}$ are the elements $g + g'y^n$ of Problem 6.16.16, for the base $\mathbb{F}_1$. The case $A = \{0, -p\}$ reduces to the case $A = \{0, p\}$ by part 1.
   - (T-ii) $A = \{0, pb\}$ with $b \in \mathbb{Z}$ and $|b| \ge 2$. These are pure ties with two terms.
   - (T-iii) $3 \le |A| \le m + 1$. These are pure ties with 3 to $m$ terms, or mixed ties with 3 to $m + 1$ terms. For $m = 2$ only mixed ties with 3 terms occur here.

So (T$_m$) contains the cases of Problems 6.16.15 and 6.16.16 whose base is in the open class and has the rational rank $m - 1$. It is not the same statement, because it also covers the subcases (T-ii) and (T-iii).

*Proof.* (1) By Proposition 6.16.3, part 4, $c_{a - pb}(y^{-pb}s) = c_a(s)$ for each $a$. An index $a - pb$ is in $p\mathbb{Z}$ if and only if $a$ is in $p\mathbb{Z}$. So $e_{a - pb}(y^{-pb}s) = e_a(s) - pbw$ for each $a$. By Lemma 6.16.7, part 3, $d(y^{-pb}s) = d(s) - pbw$, and $A(y^{-pb}s) = A - pb$. The element $y^{-pb}s = (y^{-b})^ps$ is a finite sum and is not in $\mathbb{F}^p$. By Proposition 6.11.11, part 3, it is good if and only if $s$ is good.

(2) This is Proposition 6.19.14, part 2, with $\mathbb{F}_0 = \mathbb{F}_1$, $J = \{1\}$ and $m_0 = m - 1$.

(3) The first sentence is Proposition 6.16.18, part 1. For the second sentence, choose $pb \in A \cap p\mathbb{Z}$ and apply part 1.

(4) The first sentence is Proposition 6.19.14, part 1. The second sentence is Proposition 6.16.18, part 3.

(5) Let $0 \in A$. If $|A| = 2$, then $A = \{0, a\}$ with $a \ne 0$. If $a \in p\mathbb{Z}$, write $a = pb$ with $b \ne 0$. Then $|b| = 1$ gives (T-i), and $|b| \ge 2$ gives (T-ii). If $a \notin p\mathbb{Z}$, then $a = n$ with $p \nmid n$, which is (T-i). If $|A| \ge 3$, then $|A| \le m + 1$ by part 2, and this is (T-iii). By part 3 at most one index lies outside $p\mathbb{Z}$. So a pure tie in (T-iii) has at most $m$ terms by part 2, and a mixed tie has at most $m + 1$ terms. For $m = 2$ a pure tie has at most 2 terms, so (T-iii) holds only mixed ties with 3 terms.

We compare (T-i) with the two problems. Let $g, g' \in \mathbb{F}_1 \setminus \mathbb{F}_1^p$ with $d_1(g) = d_1(g') + pw$, and put $s = g + g'y^p$. Then $e_0(s) = d_1(g)$ and $e_p(s) = d_1(g') + pw$ are equal and finite, and $e_a(s) = \infty$ for the other $a$. By Lemma 6.16.7, parts 3 and 4, $s \notin \mathbb{F}^p$, $d(s) = e_0(s)$ and $A(s) = \{0, p\}$. Conversely, if $A(s) = \{0, p\}$, then $e_0(s) = e_p(s) < \infty$, so $g_0, g_p \notin \mathbb{F}_1^p$, and $s$ is an element of Problem 6.16.15. In the same way, the elements $g + g'y^n$ of Problem 6.16.16, with $g \in \mathbb{F}_1 \setminus \mathbb{F}_1^p$, $g' \in \mathbb{F}_1^\times$, $p \nmid n$ and $d_1(g) = \nu(g') + nw$, are the elements with $A = \{0, n\}$. Let $A = \{0, -p\}$. Part 1 with $b = -1$ shows that $y^ps = g_{-p} + g_0y^p$ has the set $\{0, p\}$, and that it is good if and only if $s$ is good. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Theorem A5.6 (the shape of the elements of (T$_m$)), with the referee's fix: (T$_m$) contains Problems 6.16.15 and 6.16.16 for these bases but is not the same statement, since it also has the pure ties $g + g'y^{pb}$ with two terms for each $b \ne 0$ (the case $b = -1$ reduces to $b = 1$) and the ties with 3 to $m + 1$ terms. No outside expert has read it.

This statement is not in Lean.

So a solution of Problems 6.16.15 and 6.16.16 alone does not settle case (α). For (T-ii), Proposition 6.19.15, part 3, reduces a pure tie $g + g'y^{pb}$ to the case where $b$ is a power of $p$. That proposition depends on Theorem 6.18.1, part 4, and so on Theorem 3.47.2 in case (a). The case $b = p^q$ with $q \ge 1$ is the case where Theorem 6.32.20 needs (B1) and Theorem 7.10.23 needs its condition (L). For (T-iii), Problem 6.30.30 asks whether ties with three or more terms exist at all. Remark 6.32.24, part 4, and Problem 6.32.27 show that they are open even over the bases of Section 6.32 when (Q2') fails.

What is known about (T$_m$) for $m \ge 3$ is this. With no hypothesis on $\mathbb{F}_1$: the pure ties that satisfy conditions (a) and (b) of Theorem 6.29.13; the pure ties with two terms that satisfy the hypotheses of Theorem 7.10.23, also after the descent of the vector in Theorem 7.10.25; and the elements $g + y$ of Proposition 6.17.18, with $g = c^p\zeta + b^p$ for a member $\zeta$ of a system. Under (NF) at the coefficient $g_{pb}$ in $\mathbb{F}_1$: the mixed ties with two terms (Theorem 6.29.7). If $D_1 \subseteq \Gamma_1 \otimes \mathbb{Q}$, there is no tie by Proposition 6.16.18, part 3, so (T$_m$) says nothing over that base (compare Proposition 6.26.9). Every other case is open. Each known criterion for a tie needs a structure at the coefficients, such as a coefficient parallel to a member of a system, or (NF) at a coefficient. The hypothesis $\mathcal{G}(\mathbb{F}_1) = \mathbb{F}_1 \setminus \mathbb{F}_1^p$ gives no such structure. A link from (UP) to (NF) would be an answer to Problem 6.26.27, which is open.

#### Case (β)

**Proposition 7.11.68 (case (β) and Conjecture 7.11.56).** Let $m \ge 2$. These statements are equivalent.

1. No field of rational rank $m$ is of case (β).
2. Conjecture 7.11.56 holds for the fields of rational rank $m$.
3. Each field of rational rank $m$ in the open class with $\Gamma \ne p\Gamma$ has $\operatorname{er}(\mathbb{F}) \le m - 1$.

Also these claims hold.

- (a) Let $\mathbb{F}$ be in the open class, and assume that $\Gamma$ has no direct summand isomorphic to $\mathbb{Z}$ and that $s_{\mathbb{F}} = 1$. Then $\mathbb{F}$ is of case (β).
- (b) For $m = 2$, statement 1 implies that no field of rational rank 2 has a value group isomorphic to the group of Proposition 6.28.14. This is a negative answer to Problem 6.28.21.
- (c) For $m = 3$, statement 1 is the same as a negative answer to Problem 6.26.31.

*Proof.* Statements 1 and 3 are the same, by the definition of case (β) in Corollary 7.11.61. Conjecture 7.11.56 for rational rank $m$ says that each field of rational rank $m$ in the open class with $\Gamma \ne p\Gamma$ has a system $(T, X)$ and a slot $l$ such that $\Gamma_{K_l}$ has the rational rank $m - 1$, where $K_l = k(T, X_i : i \ne l)$, and such that $[\bar K_l : \bar K_l^p] = p^m$ if $\Gamma_{K_l} \ne p\Gamma_{K_l}$. By Proposition 7.11.60, part (a), the last condition holds for each such slot, because $\bar K_l$ is of the analytic regime. So Conjecture 7.11.56 for rational rank $m$ says that each such field satisfies condition 1 of Proposition 7.11.60. By that proposition, this is condition 2 there, $\operatorname{er}(\mathbb{F}) \le m - 1$. So statements 2 and 3 are the same.

(a) By Proposition 6.26.8, part 1, $\Gamma \cong \Gamma' \oplus \mathbb{Z}^{m - \operatorname{er}(\mathbb{F})}$. Since $\Gamma$ has no direct summand isomorphic to $\mathbb{Z}$, $\operatorname{er}(\mathbb{F}) = m$. Since $s_{\mathbb{F}} = 1$, $\Gamma \ne p\Gamma$. So $\mathbb{F}$ is of case (β).

(b) By Proposition 6.28.14, part 3, a field of rational rank 2 with that value group has $\operatorname{er}(\mathbb{F}) = 2$ and $s_{\mathbb{F}} = 1$. So it is in the open class, $\Gamma \ne p\Gamma$, and it is of case (β). Statement 1 says that there is no such field.

(c) Problem 6.26.31 asks for a field of rational rank 3 of the analytic regime in the open class with $\operatorname{er}(\mathbb{F}) = 3$ and $s_{\mathbb{F}} \ge 1$. The condition $s_{\mathbb{F}} \ge 1$ is the condition $\Gamma \ne p\Gamma$. So such a field is a field of case (β) of rational rank 3, and conversely. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Conjecture A5.7 and Proposition A5.1, with the referee's fix: for $m = 3$ statement 1 is exactly a negative answer to Problem 6.26.31, and each field in the open class whose value group has no summand $\mathbb{Z}$ and $s_{\mathbb{F}} = 1$ is of case (β). It does not prove Conjecture 7.11.56. No outside expert has read it.

This statement is not in Lean.

So "case (β) is empty" is Conjecture 7.11.56 in another form, and we do not state it again. For $m = 2$ the group $\mathbb{Z}[1/p] + \mathbb{Z}[1/q]w$, with a prime $q \ne p$ and an irrational $w$, has no summand $\mathbb{Z}$ and $s = 1$. So by part (a) a field with this value group would be of case (β). No field of case (β) is known, and no proof that case (β) is empty is known. The evidence for Conjecture 7.11.56 is weak. Proposition 6.28.14 shows that the value group alone cannot force $\operatorname{er}(\mathbb{F}) < m$: its group has $s = 1$ and no summand $\mathbb{Z}$, so each field with this group has $\operatorname{er}(\mathbb{F}) = 2 = m$. So a proof must build a splitting from the field and not only from $\Gamma$, unless Problem 6.28.21 has a negative answer. In case (β) no tool of this part applies: there is no splitting, and $\Gamma \ne p\Gamma$, so Section 6.22 does not apply.

#### Case (b) and member distance bases

**Definition 7.11.69 (member distance basis).** Let $\Gamma = p\Gamma$. Then the condition (A) of Section 6.22 holds with the residue field $k$. Let $r$ be the length of a distance basis of $\mathbb{F}$ (Theorem 6.22.5, part 1). A *member distance basis* (MDB) of $\mathbb{F}$ is a pair $(\zeta, I)$, where $\zeta = (\zeta_0, \dots, \zeta_m)$ is a system and $I \subseteq \{0, \dots, m\}$ is a set with $|I| = r$ such that $(d\zeta_i)_{i \in I}$ is orthogonal (Definition 6.22.4). For an MDB we put $\delta_i = d(\zeta_i)$ for $i \in I$, and we use only indices in $I$. For $i, j \in I$ we write $i \sim j$ if $\delta_i - \delta_j \in \Gamma$, and the classes of $\sim$ are the *classes* of $I$. For each class $C$ we fix $i_C \in C$, and for each $i \in C$ we fix $M_i \in \mathbb{F}^\times$ with $p\nu(M_i) = \delta_{i_C} - \delta_i$. For $\lambda \in k^C \setminus \{0\}$ we put $g_\lambda = \sum_{i \in C}\lambda_iM_i^p\zeta_i$. We call $\lambda$ *mixed* if its support contains two indices $i, j$ with $\delta_i \ne \delta_j$.

Status: definitions. From A5, Theorem A5.9, with the referee's fix: the classes, the $M_i$ and the $g_\lambda$ use only the indices in $I$.

The elements $M_i$ exist, because $\delta_{i_C} - \delta_i \in \Gamma = p\Gamma$. An ORCS is the same as an MDB with $I = \{0, \dots, m\}$. Indeed, a family of $m + 1$ elements with orthogonal differentials has the largest possible size (Definition 6.22.4), so then $r = m + 1$.

**Theorem 7.11.70 (the exact reduction with a member distance basis).** Let $\Gamma = p\Gamma$, and let $(\zeta, I)$ be an MDB of $\mathbb{F}$, with the notation of Definition 7.11.69.

1. The family $(M_i^p\zeta_i)_{i \in I}$ is a distance basis with the classes of $I$. So (UP) holds for $\mathbb{F}$ if and only if $g_\lambda \in \mathcal{G}(\mathbb{F})$ for each class $C$ and each $\lambda \in k^C \setminus \{0\}$.
2. If $\delta_i$ is constant on the support of $\lambda$, then $g_\lambda \in \mathcal{G}(\mathbb{F})$.
3. So (UP) holds for $\mathbb{F}$ if and only if $g_\lambda \in \mathcal{G}(\mathbb{F})$ for each class $C$ and each mixed $\lambda \in k^C$.

*Proof.* (1) Each $\zeta_i$ is not in $\mathbb{F}^p$, because a system is a $p$-basis (Lemma 6.11.9, part 1). So $M_i^p\zeta_i \notin \mathbb{F}^p$. By Proposition 6.19.3, parts 1 and 3, $|M_i^pd\zeta_i| = p\nu(M_i) + \delta_i$. So for $f_i \in \mathbb{F}$ the orthogonality of $(d\zeta_i)_{i \in I}$ gives $|\sum_{i \in I}f_iM_i^pd\zeta_i| = \min_i(\nu(f_iM_i^p) + \delta_i) = \min_i(\nu(f_i) + |M_i^pd\zeta_i|)$. So the family $(d(M_i^p\zeta_i))_{i \in I} = (M_i^pd\zeta_i)_{i \in I}$ is orthogonal, and property 1 of Definition 6.22.4 holds. The family has $r$ elements, and $r$ is the largest size of a family with orthogonal differentials (Theorem 6.22.5, part 1). So property 2 holds. For $i \in C$, $d(M_i^p\zeta_i) = |M_i^pd\zeta_i| = \delta_{i_C}$. Let $i \in C$ and $j \in C'$ with $d(M_i^p\zeta_i) - d(M_j^p\zeta_j) \in \Gamma$, that is $\delta_{i_C} - \delta_{i_{C'}} \in \Gamma$. Since $\delta_i - \delta_{i_C}$ and $\delta_j - \delta_{i_{C'}}$ are in $\Gamma$, we get $\delta_i - \delta_j \in \Gamma$, so $C = C'$, and the two distances are equal. So property 3 holds, and the classes of the new family are the classes of $I$. So $(M_i^p\zeta_i)_{i \in I}$ is a distance basis. Corollary 6.22.7 gives the second sentence.

(2) Let $S$ be the support of $\lambda$, let $C$ be its class, and let $\delta$ be the common value of $\delta_i$ on $S$. Choose $c \in \mathbb{F}^\times$ with $p\nu(c) = \delta_{i_C} - \delta$. Then $\nu(M_i) = \nu(c)$ for $i \in S$. The residue field of $\mathbb{F}$ is $k \subseteq \mathbb{F}$, so for $i \in S$ there is $\mu_i \in k^\times$ with $\nu(M_i - c\mu_i) > \nu(c)$. Put $g' = c^p\sum_{i \in S}\lambda_i\mu_i^p\zeta_i$. The family $(d\zeta_i)_{i \in S}$ is a part of an orthogonal family, so it is orthogonal (Definition 6.22.4). By Proposition 6.19.3, $|\lambda_iM_i^pd\zeta_i| = \delta_{i_C}$ and $|\lambda_i(c\mu_i)^pd\zeta_i| = \delta_{i_C}$ for $i \in S$. So $d(g_\lambda) = |dg_\lambda| = \delta_{i_C}$ and $d(g') = \delta_{i_C}$. In particular $g_\lambda, g' \notin \mathbb{F}^p$. Also $d(g_\lambda - g') = |\sum_{i \in S}\lambda_i(M_i - c\mu_i)^pd\zeta_i| = \min_{i \in S}(p\nu(M_i - c\mu_i) + \delta_i) > p\nu(c) + \delta = \delta_{i_C}$. So $g_\lambda \parallel g'$ (Definition 7.6.5, with the constant $1$). This is the proof of Lemma 7.10.49, which uses orthogonality only on $S$. The element $\sum_{i \in S}\lambda_i\mu_i^p\zeta_i$ is a combination of members of the system $\zeta$ with coefficients in $k$, not all $0$, so it is good by Lemma 7.10.48. By Proposition 6.11.11, part 3, $g'$ is good. By Lemma 7.6.6, part 3, $g_\lambda$ is good.

(3) Let $\lambda$ be not mixed. Then $\delta_i$ is constant on its support, and $g_\lambda$ is good by part 2. So part 1 gives part 3. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Theorem A5.9, with the referee's fix: the classes, the $M_i$ and the $g_\lambda$ are indexed by $I$ only. It extends Theorem 7.10.50 from an ORCS to an MDB, with the same proof. It depends on Theorem 6.22.5 and Corollary 6.22.7, with their status. No outside expert has read it.

This statement is not in Lean.

The only new point compared with Theorem 7.10.50 is that orthogonality is needed only on a set of $r$ members. This is weaker than an ORCS only if $r < m + 1$ can occur, and this is the open Problem 6.22.22. If Problem 6.22.22 has a positive answer, an MDB is the same as an ORCS.

**Conjecture 7.11.71 (the statement (B$_m$)).** Let $\mathbb{F}$ be a field of rational rank $m$ with $\Gamma = p\Gamma$. Then these hold.

- (B-exist) $\mathbb{F}$ has an MDB.
- (B-mix) For each MDB of $\mathbb{F}$, each class $C$ and each mixed $\lambda \in k^C$, the element $g_\lambda$ is good.

Status: an open conjecture. From A5, Conjecture A5.10.

This statement is not in Lean.

By Theorem 7.11.70, part 3, (B$_m$) implies (UP) for the fields of case (b) of rational rank $m$. On a field with an MDB, (B-mix) is equivalent to (UP). A positive answer to the first question of Problem 6.22.23 gives (B-exist). For an ORCS, (B-mix) is Conjecture 7.10.55. For $m \le 2$, (B-mix) holds, because (UP$_1$) and (UP$_2$) hold. The proved partial cases of (B-mix) are all stated for an ORCS: Theorem 6.22.11 (no mixed class), Proposition 7.10.51, the conditions (B1) and (B2) of Corollary 7.6.14, and the pivot criterion 7.11.53 with its scope fix. Nobody has checked whether their proofs use orthogonality beyond the support of $\lambda$. So for a field with an MDB and $r < m + 1$, none of these partial cases applies yet. Until this transfer is checked, Theorem 7.11.70 gives nothing new on (B-mix), and its only gain is that it states the problem for fields where Theorem 7.10.50 says nothing. Corollary 6.22.7 gives a form of (UP) for each field with $\Gamma = p\Gamma$ with no existence hypothesis, but that form has no member structure, and no element of it is known to be good in general.

#### The full split

**Corollary 7.11.72 (the full split).** Let $m \ge 2$, and assume (UP$_{m-1}$). Then (UP$_m$) holds if and only if these three statements hold.

1. (T$_m$).
2. (UP) for the fields of case (β) of rational rank $m$.
3. (UP) for the fields of case (b) of rational rank $m$.

If Conjecture 7.11.56 and Conjecture 7.11.71 hold for rational rank $m$, then (UP$_m$) follows from (UP$_{m-1}$) and (T$_m$).

*Proof.* Assume (UP$_m$). Then statements 2 and 3 hold, and (UP) holds for the fields of case (α) of rational rank $m$, so (T$_m$) holds by Theorem 7.11.66. Conversely, assume statements 1 to 3, and let $\mathbb{F}$ be a field of rational rank $m$. If $\mathbb{F}$ is not in the open class, then $s_{\mathbb{F}} = m$, and (UP) holds for $\mathbb{F}$ by Proposition 6.12.1, part 2. If $\mathbb{F}$ is in the open class, it is of case (α), (β) or (b) by Corollary 7.11.61. In case (α), (UP) holds by Theorem 7.11.66 and statement 1. In cases (β) and (b), (UP) holds by statements 2 and 3.

For the last claim, Conjecture 7.11.56 for rational rank $m$ says that case (β) of rational rank $m$ is empty (Proposition 7.11.68), so statement 2 holds. Conjecture 7.11.71 gives an MDB for each field of case (b), and it gives statement 3 by Theorem 7.11.70, part 3. $\square$

Status: a claim with a written proof, checked by one referee. From A5, Corollary A5.11. Its last sentence holds only under Conjecture 7.11.56, Conjecture 7.11.71 and (UP$_{m-1}$). It depends on Proposition 6.12.1, part 2, which depends on Theorem 5.1.1 and, when $\Gamma$ is not finitely generated, on Theorem 3.47.2 in case (a). No outside expert has read it.

This statement is not in Lean.

A stronger induction hypothesis gives more. Assume $\mathcal{A}_{m-1}$, that is (NF) for each field of rational rank $m - 1$, which is equivalent to (J$_{m-1}$) by Corollary 7.11.2. Then Theorem 6.29.17, part 1, settles the elements with no tie and the mixed ties with two terms, and (T$_m$) reduces to the pure ties and the mixed ties with three or more terms. Theorem 7.10.23, Theorem 7.10.25 and Conjecture 7.10.28 reduce the pure ties with two terms to a two-point condition on the base. When the vector has a factor $p^q$ with $q \ge 1$, this needs the condition (L) of Theorem 7.10.23. To continue this induction one also needs (NF) at rank $m$ in the cases (β) and (b). (UP) does not give this, unless Problem 6.26.27 has a positive answer.

### The tie elements

Chapter 6 names several elements with a tie: the ties of Example 6.32.23, of Proposition 6.20.17 and of Corollary 6.31.13. Here we show that each of them is the first member of an explicit system, and so lies in $\mathcal{A}$ of its field. This includes the mixed tie $t + Y$ of Corollary 6.31.13 for every field of Theorem 6.31.10. That case corrects a stale remark of Section 6.31. The argument is the proof of Proposition 6.20.17, part 3, applied once more. We also say why this gives no evidence for (J$_m$).

**Lemma 7.11.73 (affine members).** Let $\mathbb{G}$ be a rational complete field of rational rank $m$ with a system $(T, X)$. Let $a, b \in k(X)$ with $b \ne 0$, and put $s = a + bT$. Then $(s, X)$ is a system of $\mathbb{G}$. So $s \in \mathcal{A}(\mathbb{G})$ and $s \in \mathcal{G}(\mathbb{G})$. Also $\gamma^ps + \beta^p \in \mathcal{A}(\mathbb{G})$ for all $\beta, \gamma \in \mathbb{G}$ with $\gamma \ne 0$, with the explicit member $s$.

*Proof.* We have $s \in k(T, X)$ and $T = (s - a)/b \in k(s, X)$. So $k(s, X) = k(T, X)$. The $X$-slots do not change, so their values are still linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, $(s, X)$ is a system of $\mathbb{G}$. So $s \in \mathcal{G}(\mathbb{G})$ by Proposition 6.11.11, part 4. Since $s$ is a member of a system, $s \in \mathcal{A}(\mathbb{G})$. Finally $\gamma^ps + \beta^p \notin \mathbb{G}^p$ and $\mathbb{G}^p(\gamma^ps + \beta^p) = \mathbb{G}^p(s)$. $\square$

Status: a claim with a written proof, checked by one referee. From A7, Lemma A7.1, with the referee's fix: the last field is $\mathbb{G}^p(s)$, not $\mathbb{F}^p(s)$. It is the proof of Proposition 6.20.17, part 3, written for any system. No outside expert has read it.

This statement is not in Lean.

**Theorem 7.11.74 (the named ties of Sections 6.20 and 6.32 are members of systems).** Each element $s$ below is the first member of the system shown. So $s \in \mathcal{A}(\mathbb{G})$ and $s \in \mathcal{G}(\mathbb{G})$ for its field $\mathbb{G}$.

1. (Example 6.32.23, parts 1 and 2.) Let $m \ge 2$, let $n \ge 1$, let $\mathbb{G} = \mathbb{F}_m\langle y\rangle$ with $J = \{1\}$ and $w = (d(x_1) - \delta)/(pn)$, where $\delta = d(t)$, and let $s = x_1 + ty^{pn}$. The system is $(s, x_1, \dots, x_m, y)$.
2. (Example 6.32.23, part 4.) Let $m \ge 2$, let $\mathbb{G} = \mathbb{F}_m\langle y\rangle$ with $J = \{1\}$ and $w = \delta$, and let $s = t + y$. The system is $(t + y, x_1, \dots, x_m, y)$.
3. (Proposition 6.20.17, parts 1 to 3.) Let $g$ be as in Theorem 6.20.15, let $\mathbb{G} = \mathbb{F}_0\langle z\rangle$ with $J = \{1\}$ and $w = \alpha$, and let $s = t + z$. The system is $(t + z, x, z)$.
4. (Proposition 6.20.17, part 4.) Let $g$ be as in Theorem 6.20.15, let $\mathbb{G} = \mathbb{F}_0\langle z_1, z_2\rangle$ with $w = (\alpha, w_2)$ as there, and let $s = t + z_1$. The system is $(t + z_1, x, z_1, z_2)$.

*Proof.* In each case the weights are independent modulo the rational span of the base value group: Example 6.32.23, parts 1 and 4, and Proposition 6.20.17, parts 1 and 4, say so. So Proposition 6.16.4, part 1, applies. It says that the base system followed by the spectator coordinates is a system of $\mathbb{G}$, with $T$-slot $t$. In cases 1 and 2 this system is $(t, x_1, \dots, x_m, y)$, from the system $(t, x_1, \dots, x_m)$ of $\mathbb{F}_m$. In case 3 it is $(t, x, z)$, and in case 4 it is $(t, x, z_1, z_2)$. The spectator coordinates sit in $X$-slots. Now apply Lemma 7.11.73 with $T = t$. In case 1 take $a = x_1$ and $b = y^{pn}$. In case 2 take $a = y$ and $b = 1$. In case 3 take $a = z$ and $b = 1$. In case 4 take $a = z_1$ and $b = 1$. In each case $a, b \in k(X)$ and $b \ne 0$. $\square$

Status: a claim with a written proof, checked by one referee. From A7, Theorem A7.2, cases 1 to 4. Goodness of these elements is already in Example 6.32.23, parts 1 and 4, and Proposition 6.20.17, parts 3 and 4; the new point is the explicit member. Cases 3 and 4 are the handbook's own proofs of Proposition 6.20.17, parts 3 and 4. No outside expert has read it.

This statement is not in Lean.

Case 1 also covers $n \ge 2$. These ties do not satisfy condition (a) of Theorem 6.29.13 (Example 6.32.23, part 2), and Section 6.32 decides them only through Theorem 6.32.20. Here they are members of systems directly.

**Proposition 7.11.75 (the mixed tie of Corollary 6.31.13 is good for every field of Theorem 6.31.10).** Let $\mathbb{F}$ be a field of Theorem 6.31.10, with the system $(t, x_1, x_2)$, the dyadic data included. Let $\mathbb{F}\langle Y\rangle$ be the field of Corollary 6.31.13, with $J = \{1\}$ and the weight $d(t)$. Then $(t + Y, x_1, x_2, Y)$ is a system of $\mathbb{F}\langle Y\rangle$. So $t + Y \in \mathcal{A}(\mathbb{F}\langle Y\rangle)$ and $t + Y \in \mathcal{G}(\mathbb{F}\langle Y\rangle)$. The proof uses neither (U2) nor (DIR) for $\mathbb{F}$.

*Proof.* By Corollary 6.31.13, part 1, the weight $d(t)$ is independent modulo $\Gamma_{\mathbb{F}} \otimes \mathbb{Q}$, and $\mathbb{F}\langle Y\rangle$ is a rational complete field of rational rank $3$ of the analytic regime. By Proposition 6.16.4, part 1, $(t, x_1, x_2, Y)$ is a system of it. We check the values directly. The values $\nu(x_1)$ and $\nu(x_2)$ are linearly independent over $\mathbb{Q}$, and they span $\Gamma_{\mathbb{F}} \otimes \mathbb{Q} = \mathbb{Q} + \mathbb{Q}w_2$ (Theorem 6.31.10). By Lemma 6.31.9, $\nu(Y) = d(t) \notin \mathbb{Q} + \mathbb{Q}w_2$. So $\nu(x_1)$, $\nu(x_2)$ and $\nu(Y)$ are linearly independent over $\mathbb{Q}$. Now Lemma 7.11.73 with $T = t$, $X = (x_1, x_2, Y)$, $a = Y$ and $b = 1$ gives the claim. In detail: $k(t + Y, x_1, x_2, Y) = k(t, x_1, x_2, Y)$, Remark 6.12.5, part 2, makes $(t + Y, x_1, x_2, Y)$ a system, and Proposition 6.11.11, part 4, gives $t + Y \in \mathcal{G}(\mathbb{F}\langle Y\rangle)$. $\square$

Status: a claim with a written proof, checked by one referee for each of two notes. From A7, Theorem A7.2, case 5, and A8, Proposition 10, with the referee's fix: Problem 6.31.17 asks for (UP) on all of $\mathbb{F}\langle Y\rangle$ and not about $t + Y$, so it is not cited as leaving this element undecided. The argument is the proof of Proposition 6.20.17, part 3, applied once more. No outside expert has read it.

This statement is not in Lean.

This corrects a stale remark. The text after Corollary 6.31.13 says that Section 6.31 does not decide whether $t + Y$ lies in $\mathcal{G}(\mathbb{F}\langle Y\rangle)$, and the list of what Section 6.31 does not prove says the same. The note after Problem 6.31.16 proposes (DIR) for $\mathbb{F}$ as a route, through Proposition 6.26.23. Section 6.32 settles the element only for the one field $\mathbb{F}_2$ (Example 6.32.23, part 4). But the one-line proof of Proposition 6.20.17, part 3, applies to every field of Theorem 6.31.10, and Proposition 7.11.75 only applies it. It is not a new method. It does not give (UP) for $\mathbb{F}\langle Y\rangle$, so Problem 6.31.17 stays open. It does not answer Problem 6.31.16 either.

**Proposition 7.11.76 (all elements over $\mathbb{F}_m$ and $\mathbb{F}_m\langle y\rangle$).** Let $m \ge 2$, and let $\mathbb{F}_m$ be the field of Section 6.32.

1. $\mathcal{A}(\mathbb{F}_m) = \mathbb{F}_m \setminus \mathbb{F}_m^p$.
2. Let $J$ be finite and not empty, let the weights $w$ be independent modulo $\Gamma \otimes \mathbb{Q}$, and put $\mathbb{G} = \mathbb{F}_m\langle y\rangle$. Then $\mathcal{A}(\mathbb{G}) = \mathbb{G} \setminus \mathbb{G}^p$. In particular, each pure tie $g + g'y^p$ of Example 6.32.23, part 3, lies in $\mathcal{A}(\mathbb{G})$.

*Proof.* (1) By Theorem 6.32.15, part 4, $\mathbb{F}_m$ has (DIR) and satisfies (NF). By the Setting of this section, (NF) for an element is membership in $\mathcal{A}$.

(2) By Corollary 6.32.22, part 1, $\mathbb{F}_m$ satisfies (B1), (C) and (Q2). Since (Q2) implies (Q2'), Theorem 6.32.21, part 2, applies, and it gives (NF) for each $s \in \mathbb{G} \setminus \mathbb{G}^p$. $\square$

Status: a claim with a written proof, checked by one referee. From A7, Theorem A7.3. It restates Theorem 6.32.15, part 4, and Theorem 6.32.21, part 2, in the language of $\mathcal{A}$. No outside expert has read it.

This statement is not in Lean.

The member in part 2 is not explicit in general. For a pure tie of Example 6.32.23, part 3, the proof of Theorem 6.32.20 passes along a chain from $s$ to $s_A$, $s_1$, $M_1$ and $\mu$. The last element $\mu = T + \rho^p\theta^pX_lZ^{pu}$ is the first member of the system $(\mu, \eta, Z)$, and it has the affine form of Lemma 7.11.73. But the steps of the chain use Proposition 6.27.1, and so the automorphisms of Theorem 6.15.3. So the member of $\mathbb{G}^p(s)$ is $\varphi'(\mu)$ for a composite $\varphi'$ of such automorphisms, and $\varphi'$ has no closed form. This does not affect membership.

**Corollary 7.11.77 (the named ties give no counterexample).** Let $s$ be one of the elements of Theorem 7.11.74, Proposition 7.11.75 or Proposition 7.11.76, part 2, in its field $\mathbb{F}$ of rational rank $m'$.

1. $s \in \mathcal{A}(\mathbb{F})$. So no tie element of Example 6.32.23, Proposition 6.20.17 or Corollary 6.31.13 is a counterexample to (J$_{m'}$) or to Conjecture 7.10.38.
2. Put $\mathbb{G} = \mathbb{F}(s^{1/p})$. Then $\mathbb{G}$ is a rational complete field of rational rank $m'$ of the analytic regime, $(\mathbb{G}, \mathbb{F})$ is a step of index $p$, and some positive system $\omega$ of $\mathbb{G}$ makes $J_{k[[\omega]]}(D)$ principal for each $D \in \ell \setminus 0$.

*Proof.* (1) This is Theorem 7.11.74, Proposition 7.11.75 and Proposition 7.11.76. By Corollary 7.11.2, part 1, and by the remark after it, a counterexample to (J$_{m'}$) needs an element outside $\mathcal{A}$. Conjecture 7.10.38 says that $\mathcal{A} = \mathcal{G}$, and these elements lie in both sets.

(2) By part 1 there are a system $\zeta$ of $\mathbb{F}$ and a slot $j$ with $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta_j)$. Frobenius is an isomorphism from $\mathbb{G}$ onto $\mathbb{G}^p = \mathbb{F}^p(s)$ that maps $\mathbb{F}(\zeta_j^{1/p})$ onto $\mathbb{F}^p(\zeta_j)$. So $\mathbb{G} = \mathbb{F}(\zeta_j^{1/p})$, and $[\mathbb{G} : \mathbb{F}] = p$, since $s \notin \mathbb{F}^p$. Let $\omega$ be $\zeta$ with $\zeta_j$ replaced by $\zeta_j^{1/p}$. The field $\mathbb{G}$ is finite over the complete field $\mathbb{F}$, so it is complete (F1). The closure of $k(\omega)$ in $\mathbb{G}$ is a field. It contains the closure $\mathbb{F}$ of $k(\zeta)$, and it contains $\zeta_j^{1/p}$, so it is $\mathbb{G}$. The family $\omega$ is algebraically independent over $k$, since $\zeta$ is. The values of its $X$-slots are those of $\zeta$, or one of them divided by $p$, so they are still linearly independent over $\mathbb{Q}$. So $\omega$ is a system of $\mathbb{G}$, and $\mathbb{G}$ is rational of rational rank $m'$. It is of the analytic regime by Lemma 6.2.1. We have $\mathbb{G}^p \subseteq \mathbb{F}$, so $(\mathbb{G}, \mathbb{F})$ is a step of index $p$. Each $\omega_i$ with $i \ne j$ lies in $\mathbb{F}$. This is condition 2 of Theorem 7.11.1, and condition 1 of that theorem follows for each $D \in \ell \setminus 0$. $\square$

Status: a claim with a written proof, checked by one referee. From A7, Corollary A7.4. Part 2 uses Theorem 7.11.1, which restates A1.7 for this case. No outside expert has read it.

This statement is not in Lean.

Corollary 7.11.77 is true, but it is no evidence for (J$_m$). Each named tie is affine in a coordinate, so it is itself a member of a system, and its line is a coordinate line. These elements were never candidates for a counterexample. Also, whether an element has a tie depends on the series description (Remark 6.20.21). (J$_m$) stays open for $m \ge 2$. (UP$_2$) is known (Corollary 7.7.21), and Theorem 7.14.1, part 2, proves (UP$_m$) for each $m$ by another route.

**Example 7.11.78 (the translation $t \mapsto t + z$ and the constant of Proposition 7.11.3).** Let $g$ be as in Theorem 6.20.15, and let $\mathbb{G} = \mathbb{F}_0\langle z\rangle$ with $J = \{1\}$ and $w = \alpha$, as in Proposition 6.20.20. Take $c = (t, x)$, $c' = (t + z, x)$ and the $p$-basis $\xi = (z, t, x)$. Let $C_t$ be the constant of Lemma 6.11.4 for $\xi$ at the slot of $t$. Then $\alpha \le C_t$. So the map $\varphi_\delta$ of Proposition 7.11.3 does not exist for this pair. But the fields are still conjugate: the automorphism $\Psi$ of Proposition 6.20.20, part 2, maps $\mathbb{G}^p(t, x)$ onto $\mathbb{G}^p(t + z, x)$. So this is not an example where conjugacy of the fields fails. It shows only that the conjugating map need not be a map $\varphi_\delta$.

*Proof.* The family $(t, x, z)$ is a system of $\mathbb{G}$ (Proposition 6.20.17, part 1), so $\xi$ is a $p$-basis (Lemma 6.11.9, part 1). Suppose $\alpha > C_t$. Let $\delta$ have the entry $z$ at the slot of $t$ and $0$ at the other slots. Since $\nu(z) = \alpha > C_t$, Theorem 6.11.5 gives an automorphism $\varphi_\delta$ of the valued field $\mathbb{G}$ over $k$ with $\varphi_\delta(t) = t + z$, $\varphi_\delta(x) = x$ and $\varphi_\delta(z) = z$. By the uniqueness in Proposition 6.20.20, part 2, $\varphi_\delta = \Psi$. This contradicts Proposition 6.20.20, part 5, which says that $\Psi$ is not a map $\varphi_\delta$ for any finite $p$-basis. So $\alpha \le C_t$. Next, $\Psi$ is a field automorphism, so $\Psi(\mathbb{G}^p) = \mathbb{G}^p$, and $\Psi(\mathbb{G}^p(t, x)) = \mathbb{G}^p(t + z, x)$. $\square$

Status: a claim with a written proof, checked by one referee. From A7, Test A7.8, part 4, with the referee's fix: the claim says in its own statement that only the $\varphi_\delta$ form fails and that conjugacy holds. No outside expert has read it.

This statement is not in Lean.

In this example the tie element $t + z$ is a member of a system anyway (Theorem 7.11.74, case 3).

**Question 7.11.79 ($\mathcal{A}$ for the fields of Section 6.31).** Let $\mathbb{F}$ be a field of Theorem 6.31.10 with the dyadic data. Is $\mathcal{A}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$? For the field $\mathbb{F}\langle Y\rangle$ of Corollary 6.31.13, is $\mathcal{A}(\mathbb{F}\langle Y\rangle) = \mathbb{F}\langle Y\rangle \setminus \mathbb{F}\langle Y\rangle^p$?

Status: an open question. From A7, Question in Open step 1.

The first equality is (NF) for $\mathbb{F}$. It follows from (DIR) for $\mathbb{F}$ (Corollary 6.27.2, part 1), which is the last question of Problem 6.31.16. For $\mathbb{F}\langle Y\rangle$, only $t + Y$ and the elements of Lemma 7.11.73 are known to lie in $\mathcal{A}$. Section 6.31 gives no other named tie over $\mathbb{F}$: the text after Corollary 6.31.13 says that it gives no pair for a pure tie.

### The uncovered set

Theorem 6.16.10 decides an element that has no tie in some series description over a base with (UP). Theorem 7.11.66 reduces (UP) for the first case of the split by value group (Corollary 7.11.61) to ties, and Corollary 7.11.63 leaves only the elements that have a tie in every such description. Here we study this set. We describe the elements without a tie by a graded space, and we study one test field of rational rank $2$ in detail. For it the set is empty or it is the whole set of ties, and a sharp alternative decides which. We also give one frame for the known criteria that decide ties through a system, and we show that the frame adds no new case.

#### Splittings and the graded pieces

**Definition 7.11.80 (splittings, the uncovered set, the graded pieces).** Let $\mathbb{F}$ be a rational complete field of rational rank $m \ge 2$ of the analytic regime.

1. A *splitting* of $\mathbb{F}$ is an isomorphism of valued fields over $k$ from a field $\mathbb{F}_1\langle y\rangle$ of Definition 6.16.2 onto $\mathbb{F}$, where $\mathbb{F}_1$ is a rational complete field of rational rank $m - |J|$ of the analytic regime. It is a *one-spectator splitting* if $|J| = 1$. When one splitting is fixed, we identify $\mathbb{F}$ with $\mathbb{F}_1\langle y\rangle$. We write $d_1$ for the distance to $\mathbb{F}_1^p$ in $\mathbb{F}_1$, and $g_a = c_a(s)$, $e_a(s)$ and $A(s)$ as in Section 6.16. Section 6.16 writes $\mathbb{F}_0$ for the base; we keep $\mathbb{F}_0$ for the base of Section 6.20.
2. An element $s \in \mathbb{F} \setminus \mathbb{F}^p$ is *immediate* if $d(s)$ is not attained, that is, if $\nu(s - b^p) < d(s)$ for each $b \in \mathbb{F}$.
3. Assume that $\mathbb{F}$ has a splitting. The *uncovered set* $N(\mathbb{F})$ is the set of the elements $s \in \mathbb{F} \setminus \mathbb{F}^p$ that have a tie in every splitting of $\mathbb{F}$. If $\mathbb{F}$ has no splitting, we do not define $N(\mathbb{F})$.
4. For $\delta \in \mathbb{R}$ put $G_\delta(\mathbb{F}) = \{s \in \mathbb{F} : d(s) \ge \delta\}/\{s \in \mathbb{F} : d(s) > \delta\}$, with $d(s) = \infty$ for $s \in \mathbb{F}^p$. For $s$ with $d(s) \ge \delta$ we write $[s]$ for its class.

Status: definitions. From A8, Setting and notation, and from the definitions of A5.

By Proposition 7.11.64, $N(\mathbb{F})$ is also the set of the elements with a tie in every one-spectator splitting with a base of rational rank $m - 1$. By Corollary 7.11.63, $N(\mathbb{F})$ is a union of directions, and it is stable under the automorphisms of the valued field $\mathbb{F}$ over $k$. If (UP) holds for the bases, then each element outside $N(\mathbb{F})$ is good (Corollary 7.11.63). An element with a tie is immediate, by Proposition 6.16.18, part 4. The set $G_\delta(\mathbb{F})$ is a $k$-vector space. Indeed $d(s + s') \ge \min(d(s), d(s'))$ by Lemma 6.16.17, part 1. Each $\rho \in k^\times$ is $\rho'^p$ with $\rho' \in k^\times$, since $k$ is perfect, and $\nu(\rho') = 0$, so $d(\rho s) = d(s)$ by Lemma 6.16.17, part 2. For $c \in \mathbb{F}^\times$, the map $s \mapsto c^ps$ is a $k$-linear isomorphism $G_\delta(\mathbb{F}) \to G_{\delta + p\nu(c)}(\mathbb{F})$, by the same part.

**Proposition 7.11.81 (immediate elements without a tie).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ be immediate, and fix a splitting $\mathbb{F} = \mathbb{F}_1\langle y\rangle$. Then $s$ has no tie in it if and only if $d(s - c^pg) > d(s)$ for some $c \in \mathbb{F}^\times$ and some $g \in \mathbb{F}_1 \setminus \mathbb{F}_1^p$. In this case one can take $c = y^b$ for some $b \in \mathbb{Z}^J$.

*Proof.* Put $\delta = d(s)$. Assume that $s$ has no tie, so $A(s) = \{a\}$. Put $g = g_a$ and $r = s - gy^a$. Then $g \ne 0$, since $e_a(s) = \delta$ is finite. The coefficient maps are additive (Proposition 6.16.3). So $e_a(r) = \infty$ and $e_{a'}(r) = e_{a'}(s) > \delta$ for $a' \ne a$. By Lemma 6.16.7, parts 1 and 3, $d(r) > \delta$. Suppose $a \notin p\mathbb{Z}^J$. The element $gy^a$ has the one coefficient $g$, at an index outside $p\mathbb{Z}^J$. So Lemma 6.16.7, part 3, gives $d(gy^a) = e_a(gy^a) = \nu(g) + a \cdot w = \nu(gy^a)$. Since $gy^a = s - r$ and $d(r) > d(s)$, Lemma 6.16.17, part 1, gives $d(gy^a) = \delta$. So $\nu(gy^a) = \delta$. Choose $b' \in \mathbb{F}$ with $\nu(r - b'^p) > \delta$. Then $\nu(s - b'^p) = \nu(gy^a + (r - b'^p)) = \delta$, so $d(s)$ is attained. This contradicts the hypothesis. So $a = pb$ with $b \in \mathbb{Z}^J$, and $d(s - (y^b)^pg) = d(r) > d(s)$. If $g \in \mathbb{F}_1^p$, then $(y^b)^pg \in \mathbb{F}^p$, and Lemma 6.16.17, part 2, gives $d(s) = d(r) > d(s)$, which is false. So $g \notin \mathbb{F}_1^p$.

Conversely, assume $d(s - c^pg) > d(s)$ with $g \in \mathbb{F}_1 \setminus \mathbb{F}_1^p$. Then $s \parallel g$ (Definition 6.22.1). The element $g = gy^0$ is a split monomial. By Proposition 7.11.62, $s$ has no tie. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Result 1, with the referee's fix: the proof takes $c = 1$ in the first step, since for a general $c \in \mathbb{F}$ the element $c^pgy^a$ need not have one coefficient. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.82 (the graded splitting).** Fix a splitting $\mathbb{F} = \mathbb{F}_1\langle y\rangle$, and let $\delta \in \mathbb{R}$. For $b \in \mathbb{Z}^J$, let $W_b \subseteq G_\delta(\mathbb{F})$ be the image of $\{g \in \mathbb{F}_1 : d_1(g) \ge \delta - pb \cdot w\}$ under $g \mapsto [gy^{pb}]$. For $a \in \mathbb{Z}^J \setminus p\mathbb{Z}^J$, let $V_a$ be the image of $\{g \in \mathbb{F}_1 : \nu(g) \ge \delta - a \cdot w\}$ under $g \mapsto [gy^a]$.

1. These maps are well defined and $k$-linear.
2. $G_\delta(\mathbb{F}) = \bigoplus_bW_b \oplus \bigoplus_aV_a$.
3. An element $s$ with $d(s) = \delta$ has no tie if and only if $[s]$ lies in one summand.

So the classes of the elements without a tie form the union of the subspaces $W_b$ and $V_a$, which are in direct sum.

*Proof.* (1) An element $gy^{pb}$ with $g \in \mathbb{F}_1$ has the one coefficient $g$, so $d(gy^{pb}) = e_{pb}(gy^{pb}) = d_1(g) + pb \cdot w$ by Lemma 6.16.7, part 3. In the same way $d(gy^a) = \nu(g) + a \cdot w$. So both maps take values in $G_\delta(\mathbb{F})$. The sets of the $g$ are $k$-vector spaces by Lemma 6.16.17, parts 1 and 2, and the maps are additive and $k$-linear.

(2) Directness. Take finitely many nonzero elements of distinct summands, and write them as $[g_ly^{c_l}]$ with distinct indices $c_l$. Each has $d(g_ly^{c_l}) = \delta$, so each $e_{c_l} = \delta$. The sum $r = \sum_lg_ly^{c_l}$ has the coefficient $g_l$ at $c_l$ and $0$ elsewhere. By Lemma 6.16.7, part 3, $d(r) = \delta$, so $[r] \ne 0$. Spanning. Let $d(s) = \delta$. If $s$ has a tie, Proposition 6.16.18, part 2, gives $b' \in \mathbb{F}$ with $s - b'^p = s_A + r'$ and $\nu(r') > \delta$. So $[s] = [s_A] = \sum_{a \in A}[g_ay^a]$. If $A(s) = \{a\}$, the proof of Proposition 7.11.81 gives $[s] = [g_ay^a]$. Each $e_a(s) = \delta$ for $a \in A$, so each $[g_ay^a]$ lies in $W_b$ if $a = pb$, and in $V_a$ otherwise.

(3) If $A(s) = \{a\}$, then $[s] = [g_ay^a]$ lies in one summand. If $s$ has a tie, then $[s] = \sum_{a \in A}[g_ay^a]$ has at least two nonzero components in distinct summands, so it lies in no single summand, by (2). $\square$

Status: a claim with a written proof, checked by one referee. From A8, Result 2. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.83 (a slot criterion).** Let $(T', X')$ be a system of $\mathbb{F}$, and let $l$ be an $X$-slot such that the value group of $k(T', X'_i : i \ne l)$ has rational rank $m - 1$. Then each $s \in \mathbb{F} \setminus \mathbb{F}^p$ with $s \parallel T'$ lies outside $N(\mathbb{F})$. Conversely, let $s$ be immediate, let $\mathbb{F} = \mathbb{F}_1\langle y\rangle$ be a one-spectator splitting with a base of rational rank $m - 1$ in which $s$ has no tie, let $g$ be as in Proposition 7.11.81, and assume that (DIR) holds for $g$ in $\mathbb{F}_1$. Then there are a system $(T', X')$ and a slot $l$ as above with $s \parallel T'$.

*Proof.* Put $I = \{1, \dots, m\} \setminus \{l\}$. By Proposition 6.26.2, parts 1 and 3, the closure $\mathbb{F}_I$ of $k(T', X'_I)$ is a rational complete field of rational rank $m - 1$ of the analytic regime, and there is an isomorphism $\mathbb{F}_I\langle y\rangle \to \mathbb{F}$ over $\mathbb{F}_I$ with $y \mapsto X'_l$. This is a splitting, and $T' \in \mathbb{F}_I$. In it $T'$ has the one coefficient $T'$, at the index $0$, and $T' \notin \mathbb{F}^p$. So $T' = T'y^0$ is a split monomial. By Proposition 7.11.62, each $s \parallel T'$ has no tie in this splitting. So $s \notin N(\mathbb{F})$.

Conversely, Proposition 7.11.81 gives $c \in \mathbb{F}^\times$ and $g \in \mathbb{F}_1 \setminus \mathbb{F}_1^p$ with $s \parallel g$. By (DIR) for $g$ in $\mathbb{F}_1$ and Lemma 6.26.4, $g \parallel \zeta$ in $\mathbb{F}_1$ for the first member $\zeta$ of a system $(\zeta, X)$ of $\mathbb{F}_1$. For an element $h$ of $\mathbb{F}_1$, $d(h) = d_1(h)$ by Lemma 6.16.7, part 3, so $g \parallel \zeta$ also holds in $\mathbb{F}$. The relation $\parallel$ is an equivalence relation (Lemma 6.22.2, part 2), so $s \parallel \zeta$. By Proposition 6.16.4, part 1, $(\zeta, X, y)$ is a system of $\mathbb{F}$. Take $T' = \zeta$, $X' = (X, y)$, and $l$ the slot of $y$. The value group of $k(\zeta, X)$ contains the $m - 1$ values $\nu(X_j)$, which are linearly independent over $\mathbb{Q}$, and it lies in $\Gamma_{\mathbb{F}_1}$, of rational rank $m - 1$. So it has rational rank $m - 1$. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Result 3. The first part uses Proposition 7.11.60, part (a), in the form of Proposition 6.26.2. No outside expert has read it.

This statement is not in Lean.

#### A test field

Let $g$ be a disjunctive sequence (Example 6.21.10), and let $\mathbb{F}_0$ be its field of Section 6.20, with the system $(t, x)$. By Corollary 6.21.20, part 1, and Section 6.20, $\Gamma_0 = \mathbb{Z}[1/p]$, $\nu(x) = 1$, $d_0(t) = \alpha \notin \mathbb{Q}$ and $d_0(x) = p/(p - 1)$. Put $w = (\alpha - p/(p - 1))/p$, let $J = \{1\}$, and let $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ with the weight $w$. Since $w \notin \mathbb{Q}$, the weight is independent modulo $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$. So $\mathbb{F}$ is a rational complete field of rational rank $2$ of the analytic regime (Corollary 6.21.20, part 2), with the system $(t, x, z)$ and $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}w$ (Proposition 6.16.4, parts 1 and 2). We have $\alpha = p/(p - 1) + pw$. By Corollary 6.21.20, part 3, $s_1 = t + xz^p$ has the pure tie $\{0, p\}$, and $d(s_1) = \alpha$. We write $\mathcal{T}$ for the set of the elements of $\mathbb{F} \setminus \mathbb{F}^p$ with a tie in $\mathbb{F}_0\langle z\rangle$. The field $\mathbb{F}_0$ satisfies (B1), (C) and (Q2) of Section 6.32: $\Gamma_0 = p\Gamma_0$, the distances $\alpha$ and $p/(p - 1)$ lie in different cosets of $\Gamma_0$, and the second is rational. So each $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has a type $t$ or $x$ (Lemma 6.32.18). An element of type $t$ has $d_0(h) \in \alpha + \mathbb{Z}[1/p]$, and an element of type $x$ has $d_0(h) \in p/(p - 1) + \mathbb{Z}[1/p]$. The splitting $\mathbb{F}_0\langle z\rangle$ exists, so $N(\mathbb{F})$ is defined.

**Proposition 7.11.84 (the ties of the test field).**

1. Each $s \in \mathcal{T}$ has $A(s) = \{pb, p(b + 1)\}$ for some $b \in \mathbb{Z}$, and $s \parallel t + \lambda xz^p$ for some $\lambda \in k^\times$. No element of $\mathbb{F}$ has a mixed tie in $\mathbb{F}_0\langle z\rangle$.
2. $G_\alpha(\mathbb{F}) = W_0 \oplus W_1 = k \cdot [t] \oplus k \cdot [xz^p]$, of dimension $2$.

*Proof.* (1) Let $s$ have a mixed tie. By Proposition 6.32.19, part 2, $A(s) = \{pb, a_1\}$ with $a_1 \notin p\mathbb{Z}$ and $d_0(g_{pb}) \notin \mathbb{Q}$. So $g_{pb}$ has type $t$, and $d_0(g_{pb}) = p/(p - 1) + pw + r$ with $r \in \mathbb{Z}[1/p]$. The tie gives $d_0(g_{pb}) + pbw = \nu(g_{a_1}) + a_1w$, with $\nu(g_{a_1}) \in \mathbb{Z}[1/p]$. So $(p + pb - a_1)w \in \mathbb{Q}$. Since $w \notin \mathbb{Q}$, $a_1 = p(b + 1) \in p\mathbb{Z}$, a contradiction. Now let $s$ have a pure tie. By Proposition 6.32.19, part 1, $A(s) = \{pb_0, pb_1\}$ with $d_0(g_{pb_0}) \notin \mathbb{Q}$ and $d_0(g_{pb_1}) \in \mathbb{Q}$. So $g_{pb_0}$ has type $t$ and $g_{pb_1}$ has type $x$. The tie gives $p(1 + b_0 - b_1)w \in \mathbb{Q}$, so $b_1 = b_0 + 1$. By Lemma 6.32.18, part 2, $g_{pb_0} = c_0^pt + h_0$ and $g_{pb_1} = c_1^px + h_1$, with $c_0, c_1 \in \mathbb{F}_0^\times$ and $d_0(h_i) > d_0(g_{pb_i})$. By Proposition 6.16.18, part 2, $s \parallel s_A = g_{pb_0}z^{pb_0} + g_{pb_1}z^{pb_1}$. The element $h_0z^{pb_0} + h_1z^{pb_1}$ has $e > d(s)$ at both indices, so $d$ of it exceeds $d(s)$ (Lemma 6.16.7, part 3). So $s \parallel c_0^pz^{pb_0}(t + \kappa^pxz^p)$ with $\kappa = c_1/c_0$. The tie gives $p\nu(c_0) + \alpha = p\nu(c_1) + p/(p - 1) + pw$, so $p\nu(\kappa) = \alpha - p/(p - 1) - pw = 0$. So $\kappa = \rho(1 + \omega)$ with $\rho \in k^\times$ and $\nu(\omega) > 0$. Then $\kappa^pxz^p - \rho^pxz^p = \rho^p\omega^pxz^p$, and its $e_p$ is $p\nu(\omega) + p/(p - 1) + pw = \alpha + p\nu(\omega) > \alpha$. So $s \parallel t + \rho^pxz^p$.

(2) We use Proposition 7.11.82 with $\delta = \alpha$. For $a \notin p\mathbb{Z}$, $V_a \ne 0$ needs $g \in \mathbb{F}_0$ with $\nu(g) = \alpha - aw = p/(p - 1) + (p - a)w$. This value is not rational, so $V_a = 0$. Next, $W_b \ne 0$ needs $h$ with $d_0(h) = \alpha - pbw$. If $h$ has type $t$, then $\alpha - pbw \in \alpha + \mathbb{Z}[1/p]$, so $b = 0$. If $h$ has type $x$, then $p/(p - 1) + p(1 - b)w \in p/(p - 1) + \mathbb{Z}[1/p]$, so $b = 1$. Let $d_0(h) = \alpha$. Then $h$ has type $t$, and Lemma 6.32.18, part 2, gives $h = c^pt + h'$ with $p\nu(c) + \alpha = \alpha$ and $d_0(h') > \alpha$. So $\nu(c) = 0$, $c = \rho(1 + \omega)$ as in (1), and $[h] = \rho^p[t]$. So $W_0 = k \cdot [t]$. In the same way $W_1 = k \cdot [xz^p]$. Both are nonzero, and they are in direct sum. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Result 4. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.85 (all or nothing).** For the test field, $N(\mathbb{F}) = \emptyset$ or $N(\mathbb{F}) = \mathcal{T}$. So $t + xz^p \in N(\mathbb{F})$ if and only if $N(\mathbb{F}) \ne \emptyset$.

*Proof.* By definition $N(\mathbb{F}) \subseteq \mathcal{T}$. For $u \in k^\times$, the map $\varphi_u$ with $z \mapsto uz$ is an automorphism of the valued field $\mathbb{F}$ over $\mathbb{F}_0$ (Proposition 6.16.19, part 3), and $\varphi_u(t + \lambda xz^p) = t + u^p\lambda xz^p$. Since $k$ is perfect, for $\lambda, \lambda' \in k^\times$ there is $u$ with $u^p\lambda = \lambda'$. The set $N(\mathbb{F})$ is a union of directions and is stable under automorphisms (Corollary 7.11.63). By Proposition 7.11.84, part 1, each element of $\mathcal{T}$ is $\parallel$ to some $t + \lambda xz^p$. So if one element of $\mathcal{T}$ lies in $N(\mathbb{F})$, all of them do. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Result 5. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.86 (the two types of splittings).** Let $\mathbb{F} = \mathbb{F}_1\langle y'\rangle$ be a one-spectator splitting of the test field, with the weight $w'$.

1. $\Gamma_{\mathbb{F}_1} = \mathbb{Z}[1/p]$, and $w' \equiv \pm w$ modulo $\mathbb{Z}[1/p]$.
2. $G_\alpha(\mathbb{F}) = \bigoplus_bW_b$ for this splitting, and exactly one of these holds. Type (i): some $W_b$ is all of $G_\alpha(\mathbb{F})$; then no element of $\mathcal{T}$ has a tie in this splitting, and $N(\mathbb{F}) = \emptyset$. Type (ii): exactly two of the $W_b$ are lines, and the classes without a tie form two points of $\mathbb{P}(G_\alpha(\mathbb{F})) = \mathbb{P}^1(k)$.
3. $N(\mathbb{F}) \ne \emptyset$ if and only if each one-spectator splitting is of type (ii), with the two points $[t]$ and $[xz^p]$.

*Proof.* (1) By Proposition 6.16.4, part 2, $\Gamma = \Gamma_{\mathbb{F}_1} \oplus \mathbb{Z}w'$. The group $\mathbb{Z}[1/p]$ is $p$-divisible, and the only $p$-divisible subgroup of $\mathbb{Z}$ is $0$. So the projection of $\mathbb{Z}[1/p]$ to $\mathbb{Z}w'$ is $0$, and $\mathbb{Z}[1/p] \subseteq \Gamma_{\mathbb{F}_1}$. The group $\Gamma_{\mathbb{F}_1}$ has rational rank $1$ and contains $1$, so $\Gamma_{\mathbb{F}_1} \subseteq \Gamma \cap \mathbb{Q} = \mathbb{Z}[1/p]$. So $\Gamma_{\mathbb{F}_1} = \mathbb{Z}[1/p]$. Both $w$ and $w'$ generate $\Gamma/\mathbb{Z}[1/p] \cong \mathbb{Z}$, so $w' \equiv \pm w$.

(2) Write $w' = \varepsilon w + r$ with $\varepsilon = \pm 1$ and $r \in \mathbb{Z}[1/p]$. For $a \notin p\mathbb{Z}$, $V_a \ne 0$ needs $\alpha - aw' \in \mathbb{Z}[1/p]$, that is, $p/(p - 1) + (p - \varepsilon a)w - ar \in \mathbb{Z}[1/p]$. This forces $a = \varepsilon p \in p\mathbb{Z}$, which is excluded. So $G_\alpha(\mathbb{F}) = \bigoplus_bW_b$ by Proposition 7.11.82, part 2, and it has dimension $2$ by Proposition 7.11.84, part 2. So either one $W_b$ is everything, or exactly two $W_b$ are lines. In the first case each class lies in one summand, so by Proposition 7.11.82, part 3, no element $s$ with $d(s) = \alpha$ has a tie in this splitting. In particular $t + xz^p \notin N(\mathbb{F})$, and $N(\mathbb{F}) = \emptyset$ by Proposition 7.11.85. In the second case the classes in one summand are the two lines, that is, two points.

(3) Assume $N(\mathbb{F}) \ne \emptyset$. By Proposition 7.11.85, each $t + \lambda xz^p$ with $\lambda \in k^\times$ lies in $N(\mathbb{F})$, and $d(t + \lambda xz^p) = \alpha$. So no splitting is of type (i), and in each splitting the points $[t + \lambda xz^p]$ are not free of ties. These points are all the points of $\mathbb{P}^1(k)$ except $[t]$ and $[xz^p]$. So the two points without a tie are $[t]$ and $[xz^p]$. Conversely, assume that each one-spectator splitting is of type (ii) with these two points. Then $[t + xz^p]$ is neither point, so $t + xz^p$ has a tie in each one-spectator splitting. Here $m - 1 = 1$, so the base of such a splitting has rational rank $m - 1$, and Proposition 7.11.64 gives $t + xz^p \in N(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Result 6. No outside expert has read it.

This statement is not in Lean.

**Theorem 7.11.87 (the moves that cannot remove the tie).** Let $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ be the test field. The prime $p$ is arbitrary, and $p = 2$ is included.

1. Let $\varphi$ be an automorphism of the valued field $\mathbb{F}$ over $k$ with $\varphi(x) = x$. Then $d(\varphi(t) - t) > d(\varphi(t))$, so $\varphi(t) \parallel t$ with $c = 1$.
2. For $\varphi$ as in part 1, the splitting $\varphi(\mathbb{F}_0)\langle\varphi(z)\rangle$ is of type (ii), with the points $[t]$ and $[xz^p]$.
3. Each one-spectator splitting whose base contains $t$ and $x$ is of type (ii), with the points $[t]$ and $[xz^p]$. This holds in particular for each splitting with the base $\mathbb{F}_0$ and any spectator.
4. There is no automorphism of the valued field $\mathbb{F}$ over $k$ that maps $t$ to $t + h$ with $\nu(h) < \alpha$ and fixes $x$ and $z$. Since $\nu(xz^p) = \alpha - 1/(p - 1) < \alpha$, no such automorphism maps $t$ to $t + \lambda xz^p$ with $\lambda \in k^\times$.
5. For each $\lambda \in k^\times$, the element $t + \lambda xz^p$ has a tie in each splitting that comes from $\mathbb{F}_0\langle z\rangle$ by an automorphism that fixes $x$, and in each splitting with the base $\mathbb{F}_0$.

*Proof.* (1) We use the notation of Section 6.20, so $t_j = \sum_{l \le j}x^{q_l}$ and $q_l$ increases to $\alpha$. By Lemma 6.20.1, part 3, $t_j^{p^{n_j}} \in k[x]$ and $(t - t_j)^{p^{n_j}} = x^{N_j}y_j$, which has the value $N_j + p^{-g_j} = p^{n_j}q_{j+1}$. The map $\varphi$ fixes $k[x]$, so $(\varphi(t) - t_j)^{p^{n_j}} = \varphi(t)^{p^{n_j}} - t_j^{p^{n_j}} = \varphi(x^{N_j}y_j)$. Since $\varphi$ preserves $\nu$, $\nu(\varphi(t) - t_j) = q_{j+1}$, and also $\nu(t - t_j) = q_{j+1}$. So $\nu(\varphi(t) - t) \ge q_{j+1}$ for each $j$, that is, $\nu(\varphi(t) - t) \ge \alpha$. Put $h = \varphi(t) - t$. Since $\varphi$ preserves $\nu$ and maps $\mathbb{F}^p$ onto $\mathbb{F}^p$, $d(\varphi(t)) = d(t) = \alpha$. Also $d(h) \ge \nu(h) \ge \alpha$. Suppose $d(h) = \alpha$. Then $\nu(h - 0^p) = d(h)$, so the distance of $h$ is attained. An attained distance never lies in $p\Gamma$. Indeed, let $\nu(h - b^p) = d(h) = p\nu(c)$ with $c \in \mathbb{F}^\times$. Then $(h - b^p)/c^p$ has the value $0$, and its residue is $a^p$ for some $a \in k^\times$, because $k$ is perfect. So $\nu(h - (b + ca)^p) > p\nu(c) = d(h)$, which contradicts the definition of $d(h)$ as a supremum. An attained distance also lies in $\Gamma$, since it is a value. Now $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}w$ and $\alpha = p/(p - 1) + pw$, and this is the only way to write $\alpha$ as $r + nw$ with $r \in \mathbb{Q}$ and $n \in \mathbb{Z}$. If $p$ is odd, $p/(p - 1) \notin \mathbb{Z}[1/p]$, so $\alpha \notin \Gamma$. If $p = 2$, then $\alpha = 2 + 2w = 2(1 + w) \in 2\Gamma$. In both cases $\alpha$ is not an attained distance. So $d(h) > \alpha = d(\varphi(t))$.

(2) The automorphism $\varphi$ carries the splitting $\mathbb{F}_0\langle z\rangle$ to the splitting $\varphi(\mathbb{F}_0)\langle\varphi(z)\rangle$. An element $s$ has a tie in the second if and only if $\varphi^{-1}(s)$ has a tie in the first. The map $\varphi$ preserves $d$, so it induces a $k$-linear bijection of $G_\alpha(\mathbb{F})$. By Proposition 7.11.84, part 2, the first splitting is of type (ii) with the points $[t]$ and $[xz^p]$. So the second is of type (ii) with the points $[\varphi(t)]$ and $[x\varphi(z)^p]$. By part 1, $[\varphi(t)] = [t]$. Since $\nu(\varphi(z)) = \nu(z)$, we can write $\varphi(z) = z\rho(1 + \omega)$ with $\rho \in k^\times$ and $\nu(\omega) > 0$. Then $x\varphi(z)^p - \rho^pxz^p = \rho^p\omega^pxz^p$ has $d = \alpha + p\nu(\omega) > \alpha$. So $[x\varphi(z)^p] = \rho^p[xz^p]$, the same point.

(3) Let $\mathbb{F} = \mathbb{F}_1\langle y'\rangle$ with $t, x \in \mathbb{F}_1$. For $h \in \mathbb{F}_1$ we have $d(h) = d_1(h)$ (Lemma 6.16.7, part 3). So $d_1(t) = \alpha$, and $0 \ne [t] \in W_0$. By Proposition 7.11.86, part 1, $\Gamma_{\mathbb{F}_1} = \mathbb{Z}[1/p]$ and $w' = \varepsilon w + r$ with $\varepsilon = \pm 1$ and $r \in \mathbb{Z}[1/p]$. Take $b = \varepsilon$. Then $\alpha - pbw' - p/(p - 1) = -p\varepsilon r \in p\mathbb{Z}[1/p]$. So there is $c \in \mathbb{F}_1^\times$ with $p\nu(c) = \alpha - pbw' - p/(p - 1)$. Since $d_1(x) = d(x) = p/(p - 1)$, the element $c^px$ has $d_1(c^px) = \alpha - pbw'$, and $0 \ne [c^pxy'^{pb}] \in W_b$ with $b \ne 0$. Two nonzero summands in a space of dimension $2$ are two lines, so the splitting is of type (ii). Its points are $[t]$ and $[c^pxy'^{pb}]$. We have $\nu(cy'^b) = \nu(c) + \varepsilon w' = w = \nu(z)$, so $cy'^b = z\rho(1 + \omega)$ with $\rho \in k^\times$ and $\nu(\omega) > 0$. As in (2), $[c^pxy'^{pb}] = \rho^p[xz^p]$.

(4) Such an automorphism fixes $x$, so the proof of part 1 gives $\nu(h) = \nu(\varphi(t) - t) \ge \alpha$. Also $\nu(xz^p) = 1 + pw = \alpha - 1/(p - 1)$.

(5) By parts 2 and 3, these splittings are of type (ii) with the points $[t]$ and $[xz^p]$. The element $t + \lambda xz^p$ has $d = \alpha$, and its class is neither point. By Proposition 7.11.82, part 3, it has a tie. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Result 7, with the referee's fix: parts 1 and 5 hold for every prime $p$, since for $p = 2$ the number $\alpha = 2(1 + w)$ lies in $2\Gamma$ and is not an attained distance; the restriction to odd $p$ is removed. No outside expert has read it.

This statement is not in Lean.

**Conjecture 7.11.88 (the test tie is uncovered).** For every prime $p$, the element $t + xz^p$ of the test field lies in $N(\mathbb{F})$. Equivalently, by Proposition 7.11.86, part 3, each one-spectator splitting of the test field is of type (ii), with the points $[t]$ and $[xz^p]$.

Status: an open conjecture. From A8, Conjecture C1.

The evidence is Theorem 7.11.87, and a computation in the note which suggests that the tower base has few automorphisms; that computation is a heuristic, not a proof. The evidence covers only the moves of Theorem 7.11.87. It says nothing on splittings whose base contains neither $t$ nor $x$ and that do not come from $\mathbb{F}_0\langle z\rangle$ by an automorphism that fixes $x$. The element $t + xz^p$ is good (Corollary 6.21.20, part 2, and Theorem 6.29.13), and (UP) holds for this field. So the conjecture would contradict nothing proved. It would show only that the statement (T$_2$) of Theorem 7.11.66 is not redundant.

**Question 7.11.89 (a base of type (i)).** Let $\mathbb{F}$ be the test field. Is there a closed subfield $\mathbb{F}_1$ of rational rank $1$ with a one-spectator splitting $\mathbb{F} = \mathbb{F}_1\langle y'\rangle$ of type (i)? Is there one whose base $\mathbb{F}_1$ contains an element $g$ with $g \parallel t + xz^p$?

Status: an open question. From A8, Question in Open step 2.

A positive answer to the first question gives $N(\mathbb{F}) = \emptyset$ (Proposition 7.11.86, part 2). A negative answer to both questions proves Conjecture 7.11.88. Indeed, assume both answers are negative, and suppose that $t + xz^p$ has no tie in some one-spectator splitting. That splitting is of type (ii), and $[t + xz^p]$ lies in some line $W_b$. So $t + xz^p \parallel gy'^{pb}$ for some $g \in \mathbb{F}_1$, and then $t + xz^p \parallel g$, which the second answer excludes.

#### A common frame for the tie criteria

Chapter 6 and Section 7.10 decide several kinds of ties through a system of the base: Theorem 6.29.13, Theorem 6.32.20, Theorem 6.29.7 and Theorem 7.10.23. The next theorem is one frame for them. It proves no tie good that was not good before; we explain why after Proposition 7.11.92.

Let $\mathbb{F}_1$ be a rational complete field of rational rank $m_1$ of the analytic regime, let $J$ be finite and not empty, and let $\mathbb{F} = \mathbb{F}_1\langle y\rangle$ with weights $w$ independent modulo $\Gamma_1 \otimes \mathbb{Q}$, where $\Gamma_1 = \Gamma_{\mathbb{F}_1}$. Let $(T, X) = (T, X_1, \dots, X_{m_1})$ be a system of $\mathbb{F}_1$, and let $\Lambda(T, X) = \bigoplus_j\mathbb{Z}\nu(X_j)$ be its lattice, as in Section 6.29. Put
$$\Lambda'(X) = \{\lambda \in \Gamma_1 : D\lambda \in \Lambda(T, X) \text{ for some integer } D \ge 1 \text{ with } p \nmid D\}, \qquad P = \Gamma_1/\Lambda'(X).$$
This is the group $\Lambda'(X)$ of Theorem 7.10.23. It is a subgroup, since $D\lambda, D'\lambda' \in \Lambda(T, X)$ give $DD'(\lambda + \lambda') \in \Lambda(T, X)$. The group $P$ is a $p$-primary torsion group. Indeed, $\Gamma_1 \subseteq \Lambda(T, X) \otimes \mathbb{Q}$, so each $\lambda \in \Gamma_1$ has $N\lambda \in \Lambda(T, X)$ for some $N = p^eD$ with $p \nmid D$, and then $p^e\lambda \in \Lambda'(X)$.

**Theorem 7.11.90 (a common frame for ties with coefficients rational in a system).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie, with $A = A(s)$, and let $pb_0 \in A$. Assume these conditions.

- (H0) There is $c_0 \in \mathbb{F}_1^\times$ with $d_1(g_{pb_0} - c_0^pT) > d_1(g_{pb_0})$.
- (H1) For each index $a = pb \in A \cap p\mathbb{Z}^J$ with $a \ne pb_0$, there are $c_a \in \mathbb{F}_1^\times$ and $h_a \in k(X) \setminus \mathbb{F}_1^p$ with $d_1(g_a - c_a^ph_a) > d_1(g_a)$. Put $\gamma_a = \nu(c_a/c_0)$ and $u_a = b - b_0$.
- For the index $a_* \in A \setminus p\mathbb{Z}^J$, if there is one, put $\gamma_{a_*} = \nu(g_{a_*}) - p\nu(c_0)$ and $u_{a_*} = a_* - pb_0$.
- (S) There is $\chi \in \Gamma_1^J$ with $\gamma_a - u_a \cdot \chi \in \Lambda'(X)$ for each $a \in A \setminus \{pb_0\}$.

Then (NF) holds for $s$, and $s \in \mathcal{G}(\mathbb{F})$.

*Proof.* We follow Steps 1 to 6 of the proof of Theorem 6.32.20, with several terms. Put $\delta^* = d(s)$. By Proposition 6.16.18, part 1, $A$ is finite and has at most one index outside $p\mathbb{Z}^J$.

Step 1. By Proposition 6.16.18, part 2, there is $b \in \mathbb{F}$ with $s - b^p = s_A + r'$, $\nu(r') > \delta^*$ and $d(s_A) = \delta^*$, where $s_A = \sum_{a \in A}g_ay^a$. By Proposition 6.27.1, parts 1 and 2, (NF) holds for $s$ if and only if it holds for $s_A$.

Step 2. Let $s_2$ be $s_A$ with $g_{pb_0}$ replaced by $c_0^pT$ and each other pure coefficient $g_a$ replaced by $c_a^ph_a$. The difference $s_A - s_2$ has the coefficients $g_{pb_0} - c_0^pT$ and $g_a - c_a^ph_a$, at distinct indices of $A$, and $0$ elsewhere. By (H0) and (H1), each of its numbers $e$ exceeds the number $e$ of $s_A$ at the same index, which is $\delta^*$. By Lemma 6.16.7, parts 3 and 4, $\operatorname{dist}(s_A - s_2, \mathbb{F}^p) > \delta^*$. By Proposition 6.27.1, part 1, $s_2 \notin \mathbb{F}^p$, and (NF) holds for $s_A$ if and only if it holds for $s_2$. By Lemma 6.16.17, part 4, $A(s_2) = A$, $d(s_2) = \delta^*$, and $e_a(s_2) = \delta^*$ for $a \in A$.

Step 3. Put $\kappa_a = c_a/c_0$ for the pure $a \ne pb_0$ and $q = g_{a_*}/c_0^p$. Then $s_2 = (c_0y^{b_0})^ps_3$ with
$$s_3 = T + \sum_a\kappa_a^ph_ay^{pu_a} + qy^{u_{a_*}},$$
where the last term is absent if there is no index $a_*$. By Proposition 6.27.1, part 2, (NF) holds for $s_2$ if and only if it holds for $s_3$. We have $\nu(\kappa_a) = \gamma_a$ and $\nu(q) = \gamma_{a_*}$. The numbers $e$ of $s_3$ at its indices all equal $d(s_3) = \delta^* - p\nu(c_0) - pb_0 \cdot w$, by Lemma 6.16.17, part 2.

Step 4. Choose $\psi_j \in \mathbb{F}_1^\times$ with $\nu(\psi_j) = \chi_j$, and put $Z_j = \psi_jy_j$. By Proposition 6.16.19, part 3, $\mathbb{F} = \mathbb{F}_1\langle Z\rangle$ with the weights $w + \chi$, and the numbers $e_a$ do not change. In the coordinates $Z$,
$$s_3 = T + \sum_a\kappa_a'^ph_aZ^{pu_a} + q'Z^{u_{a_*}}, \qquad \kappa'_a = \kappa_a\psi^{-u_a}, \quad q' = q\psi^{-u_{a_*}}.$$
The values $\lambda_a = \nu(\kappa'_a) = \gamma_a - u_a \cdot \chi$ and $\lambda_{a_*} = \nu(q') = \gamma_{a_*} - u_{a_*} \cdot \chi$ lie in $\Lambda'(X)$ by (S). So the group $\Lambda_1 = \Lambda(T, X) + \sum_a\mathbb{Z}\lambda_a$ contains $\Lambda(T, X)$ with a finite index prime to $p$. By Lemma 6.29.2 there is a system $(T, \eta)$ of $\mathbb{F}_1$ with $\Lambda(T, \eta) = \Lambda_1$ and $X_l \in k(\eta)$ for each $l$. Choose Laurent monomials $\theta_a$ in $\eta$ with $\nu(\theta_a) = \lambda_a$. Then $\kappa'_a = \rho_a\theta_a(1 + \omega_a)$ and $q' = \rho_{a_*}\theta_{a_*}(1 + \omega_{a_*})$, with $\rho \in k^\times$ and $\nu(\omega) > 0$.

Step 5. Put
$$\mu = T + \sum_a\rho_a^p\theta_a^ph_aZ^{pu_a} + \rho_{a_*}\theta_{a_*}Z^{u_{a_*}}.$$
The pure error $\kappa_a'^ph_a - \rho_a^p\theta_a^ph_a$ equals $\rho_a^p\theta_a^p\omega_a^ph_a$, so its number $e$ is $d(s_3) + p\nu(\omega_a)$. The mixed error $q' - \rho_{a_*}\theta_{a_*}$ equals $\rho_{a_*}\theta_{a_*}\omega_{a_*}$, so its number $e$ is $d(s_3) + \nu(\omega_{a_*})$. The errors sit at distinct indices. By Lemma 6.16.7, parts 3 and 4, $\operatorname{dist}(s_3 - \mu, \mathbb{F}^p) > d(s_3)$. By Proposition 6.27.1, part 1, (NF) holds for $s_3$ if and only if it holds for $\mu$.

Step 6. By Proposition 6.16.4, part 1, $(T, \eta, Z)$ is a system of $\mathbb{F}$. Each $h_a$ lies in $k(X) \subseteq k(\eta)$, so $\mu - T \in k(\eta, Z)$. By Lemma 7.11.73 with $a = \mu - T$ and $b = 1$, $(\mu, \eta, Z)$ is a system of $\mathbb{F}$. So (NF) holds for $\mu$, and by Steps 1 to 5 for $s$. Proposition 6.26.17 gives $s \in \mathcal{G}(\mathbb{F})$. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Theorem 8, with the referee's fix: the list of new cases in the note is dropped, since one case is empty, one has no instance, and one is Theorem 7.10.23. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.91 (under (H0), (H1) and $P = 0$ each tie has two terms).** Let $\mathbb{F} = \mathbb{F}_1\langle y\rangle$, $(T, X)$, $\Lambda'(X)$ and $P$ be as above. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie, with $pb_0 \in A = A(s)$, and assume (H0) and (H1).

1. If $P = 0$ and $h \in k(X) \setminus \mathbb{F}_1^p$, then $d_1(h) \in \Lambda(T, X)$, and $d_1(h)$ is attained.
2. If $d_1(h_a) \in \Gamma_1 \otimes \mathbb{Q}$ for each pure $a \in A \setminus \{pb_0\}$, then $|A| = 2$.
3. If $P = 0$, then $|A| = 2$. So a tie with three or more terms that satisfies (H0) and (H1) needs $P \ne 0$ and some pure $a \in A \setminus \{pb_0\}$ with $d_1(h_a) \notin \Gamma_1 \otimes \mathbb{Q}$.

*Proof.* (1) The values $\nu(X_j)$ are linearly independent over $\mathbb{Q}$, so distinct Laurent monomials $X^e$ have distinct values $e \cdot \nu(X)$. The valuation is trivial on $k$. So a finite sum $f = \sum_ea_eX^e$ with $a_e \in k^\times$ has $\nu(f) = \min_ee \cdot \nu(X) \in \Lambda(T, X)$. Write $h = f/g$ with $f, g \in k[X]$ and $g \ne 0$, and put $f' = g^ph = fg^{p-1} \in k[X]$. By Lemma 6.16.17, part 2, $d_1(h) = d_1(f') - p\nu(g)$, and $\nu(g) \in \Lambda(T, X)$. Write $f' = f'_p + f''$, where $f'_p$ is the sum of the terms $a_eX^e$ with $e \in p\mathbb{Z}^{m_1}$. Since $k$ is perfect, $f'_p = (\sum_ea_e^{1/p}X^{e/p})^p \in \mathbb{F}_1^p$. By Lemma 6.16.17, part 2, $d_1(f') = d_1(f'')$. Also $f'' \ne 0$, since otherwise $h = f'/g^p \in \mathbb{F}_1^p$. Let $X^{e^*}$ be the term of $f''$ of least value. Then $e^* \notin p\mathbb{Z}^{m_1}$, and $\nu(f'') = e^* \cdot \nu(X)$. Suppose $\nu(f'') = p\gamma$ with $\gamma \in \Gamma_1$. Since $P = 0$, $\gamma \in \Lambda'(X)$, so $D\gamma \in \Lambda(T, X)$ for some $D \ge 1$ with $p \nmid D$. Also $p\gamma \in \Lambda(T, X)$. Write $1 = xD + yp$ with $x, y \in \mathbb{Z}$. Then $\gamma = x(D\gamma) + y(p\gamma) \in \Lambda(T, X)$, say $\gamma = f_0 \cdot \nu(X)$ with $f_0 \in \mathbb{Z}^{m_1}$. Then $(e^* - pf_0) \cdot \nu(X) = 0$, so $e^* = pf_0$, a contradiction. So $\nu(f'') \notin p\Gamma_1$. For each $b \in \mathbb{F}_1$, the value $\nu(b^p)$ lies in $p\Gamma_1 \cup \{\infty\}$, so $\nu(f'' - b^p) = \min(\nu(f''), p\nu(b)) \le \nu(f'')$. With $b = 0$ we get $d_1(f'') = \nu(f'')$, attained. So $d_1(h) = e^* \cdot \nu(X) - p\nu(g) \in \Lambda(T, X)$, and it is attained at $f_p'^{1/p}/g$.

(2) Let $a \in A \setminus \{pb_0\}$. If $a = pb$ is pure, (H1) gives $g_a = c_a^ph_a + r_a$ with $d_1(r_a) > d_1(g_a)$. Lemma 6.16.17, part 1, gives $d_1(c_a^ph_a) = d_1(g_a)$, and part 2 gives $d_1(c_a^ph_a) = d_1(h_a) + p\nu(c_a)$. So $e_a = d_1(h_a) + p\nu(c_a) + a \cdot w \in \Gamma_1 \otimes \mathbb{Q} + a \cdot w$. If $a \notin p\mathbb{Z}^J$, then $e_a = \nu(g_a) + a \cdot w \in \Gamma_1 + a \cdot w$. Let $a \ne a'$ in $A \setminus \{pb_0\}$. By Definition 6.16.9, $e_a = e_{a'} = d(s)$. So $(a - a') \cdot w \in \Gamma_1 \otimes \mathbb{Q}$ with $0 \ne a - a' \in \mathbb{Z}^J$. This contradicts the independence of $w$ modulo $\Gamma_1 \otimes \mathbb{Q}$. So $|A \setminus \{pb_0\}| \le 1$. A tie has $|A| \ge 2$, so $|A| = 2$.

(3) If $P = 0$, each $h_a$ lies in $k(X) \setminus \mathbb{F}_1^p$, so $d_1(h_a) \in \Lambda(T, X) \subseteq \Gamma_1 \otimes \mathbb{Q}$ by (1), and (2) applies. The last sentence follows from (2) and this. $\square$

Status: a claim with a written proof, checked by one referee. From A8, Proposition 9, which the referee asked for and sketched in the report. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.92 (Theorem 7.11.90 contains four criteria).** Let $\mathbb{F} = \mathbb{F}_1\langle y\rangle$ be as above, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie.

1. If $s$ satisfies the hypotheses of Theorem 6.29.13, then for a suitable system $(T, X)$ of $\mathbb{F}_1$ and a suitable choice of $b_0$, the conditions (H0), (H1) and (S) hold.
2. If $\mathbb{F}_1$ satisfies (B1) and (C), and $s$ has a pure tie with two terms, as in Theorem 6.32.20, then (H0), (H1) and (S) hold for a suitable system.
3. If $A(s) = \{pb_0, a_*\}$ with $a_* \notin p\mathbb{Z}^J$, and (H0) holds, then (H1) and (S) hold. So Theorem 7.11.90 gives the case of Theorem 6.29.7 in which $g_{pb_0}$ satisfies (H0).
4. If $s$ satisfies the hypotheses of Theorem 7.10.23 with $h' \in k(X)$, then (H0) and (H1) hold, and (S) is the condition (L) of Theorem 7.10.23.

*Proof.* We first show a fact on the vectors. Let $u \in \mathbb{Z}^J \setminus \{0\}$, and write $u = nv$ with $n \ge 1$ and $v$ primitive. Then $\{u \cdot \chi : \chi \in \Gamma_1^J\} = n\Gamma_1$: choose $\chi_0 \in \mathbb{Z}^J$ with $v \cdot \chi_0 = 1$, and take $\chi = \lambda\chi_0$. The group $P$ is $p$-primary, so each integer $n'$ with $p \nmid n'$ acts bijectively on $P$. Indeed, if $p^kz = 0$, choose $n''$ with $n'n'' \equiv 1$ modulo $p^k$; then $z = n'(n''z)$, and $n'z = 0$ gives $z = n''n'z = 0$. So if $A \setminus \{pb_0\}$ has one element $a$, then (S) says $\bar\gamma_a \in nP$, and $nP = p^qP$ if $n = p^qn'$ with $p \nmid n'$.

(1) Let the $b_i$, the system $(T^*, X^*)$, the members $\xi_0, \dots, \xi_r$ and the $c_i$ be as in Theorem 6.29.13, with its conditions (a) and (b). Condition (a) does not depend on the choice of the base point. For each $j$, the vectors $b_i - b_j$ with $i \ne j$ generate the same subgroup $L$ of $\mathbb{Z}^J$ as the vectors $b_i - b_0$, since $b_i - b_j = (b_i - b_0) - (b_j - b_0)$. By (a), $L$ is a direct summand of rank $r$, and $r$ elements that generate a free group of rank $r$ form a basis of it. If some $\xi_j = T^*$, keep $(T^*, X^*)$ and take $b_j$ as the base point. Otherwise all $\xi_i$ are entries of $X^*$, say $\xi_0 = X^*_\beta$. Lemma 6.26.4 gives a system $(\xi_0, X')$ with $X'_\beta = T^*\xi_0^N$ and $X'_l = X^*_l$ for $l \ne \beta$. The other $\xi_i$ are entries $X^*_l$ with $l \ne \beta$, so they stay entries of $X'$. Lemma 6.26.4 is needed only in this second case. The relations $d_1(g_i - c_i^p\xi_i) > d_1(g_i)$ do not depend on the system. With this system and this base point, (H0) holds, and (H1) holds with $h_i = \xi_i \in k(X)$; a member of a system is not in $\mathbb{F}_1^p$ (Lemma 6.11.9, part 1). For (S), put $u_i = b_i - b_0$, and extend $u_1, \dots, u_r$ to a basis $u_1, \dots, u_N$ of $\mathbb{Z}^J$. The matrix with the rows $u_i$ lies in $\mathrm{GL}_N(\mathbb{Z})$, so $\chi \mapsto (u_i \cdot \chi)_i$ is a bijection of $\Gamma_1^J$. Choose $\chi$ with $u_i \cdot \chi = \gamma_i$ for $i \le r$. Then $\gamma_i - u_i \cdot \chi = 0 \in \Lambda'(X)$. The tie is pure, so there is no index $a_*$.

(2) Under (B1) and (C), Step 0 of the proof of Theorem 6.32.20 and Lemma 6.32.18, part 2, give a system $(T, X)$ of $\mathbb{F}_1$ with $g_0 = c_0^pT + h_0$ and $g_1 = c_1^pX_l + h_1$, where $d_1(h_i) > d_1(g_i)$. So (H0) holds, and (H1) holds with $h = X_l$. By the fact above, (S) says $\bar\gamma \in nP$. (B1) says $\Gamma_1 = p\Gamma_1$, so $pP = P$, and so $nP = P$. So (S) holds.

(3) There is no pure index besides $pb_0$, so (H1) is empty. The vector $u_{a_*} = a_* - pb_0$ is not in $p\mathbb{Z}^J$, so $u_{a_*} = nv$ with $v$ primitive and $p \nmid n$. By the fact above, (S) says $\bar\gamma_{a_*} \in nP = P$, which always holds. Theorem 6.29.7 needs only (NF) for $g_{pb_0}$ in $\mathbb{F}_1$, which is weaker than (H0). So this is a special case of Theorem 6.29.7.

(4) Theorem 7.10.23 gives $(T, X)$ and $c_0$ with (H0), and $c_1$ and $h' \in k(X) \setminus \mathbb{F}_1^p$ with (H1) for $h_1 = h'$. Its base field $\mathbb{F}_0$ is our $\mathbb{F}_1$. Write $u = b_1 - b_0 = nv$ with $n = p^qn'$. By the fact above, (S) says $\gamma \in \Lambda'(X) + p^q\Gamma_1$. This is the condition (L). $\square$

Status: a claim with a written proof, checked by one referee. From A8, the text "Theorem 8 as a common frame", with the referee's fix: in part 1 the base point is chosen at the coefficient parallel to $T$, the proof says that condition (a) does not depend on the base point, and it says that Lemma 6.26.4 is needed only when $T$ is not among the $\xi_i$. No outside expert has read it.

This statement is not in Lean.

Theorem 7.11.90 proves no tie good that was not good before. A tie with two terms in its scope is covered by part 3 or part 4 of Proposition 7.11.92, that is, by Theorem 6.29.7 or Theorem 7.10.23. Theorem 7.10.23 is more general in one direction: it allows $h'$ in the closure $M_X$ of $k(X)$. So the theorem could add only ties with three or more terms. By Proposition 7.11.91, such a tie needs $P \ne 0$ and some pure $a \ne pb_0$ with $d_1(h_a) \notin \Gamma_1 \otimes \mathbb{Q}$. By Proposition 6.30.25, a tie with three or more terms needs two coefficient distances outside $\Gamma_1 \otimes \mathbb{Q}$, in different cosets of $\Gamma_1 \otimes \mathbb{Q}$. No such tie is known over any base; this is Problem 6.30.30. The note A8 listed three "new cases" of the theorem. The referee found that the first is empty by Proposition 7.11.91, that the second has no instance, and that the third is Theorem 7.10.23. We do not state them.

### Principalization of the log minors

This part comes from note A9. Theorem 7.11.5 reduces (J$_m$) to polynomial lines in one chart. For such a line we show that algebraic charts are enough: a good ring of the rational function field $K = k(\zeta)$ in which an ideal of logarithmic minors is principal makes the step rational. The plain minors of the line can always be made monomial, but this does not make $J$ principal. The right object is the ideal of log minors, and it does not move like an ideal under a change of chart. We also treat log-nilpotent points, we give a criterion at one level of the key polynomials when the value group is not finitely generated, and we state a sufficient condition for (J$_m$) as a conjecture. The note found no principalization theorem in the literature that applies to $\nu$ on $K$. The only one that we can use is the property M($K$) of this handbook (Theorem 7.5.30, and the quoted Theorem 3.47.2, part 3, when the value group is finitely generated). It uses toric charts, not blowups with regular centers.

#### Conventions

In this part $\mathbb{G}$ is a rational complete field of rational rank $m$ of the analytic regime, and $\zeta = (T, X_1, \dots, X_m)$ is a positive system of $\mathbb{G}$ (Section 6.12). The definition of a positive system at the start of Section 6.12, and the construction of a positive system from a rational coordinate system, are elementary: they come before Lemma 6.12.3 and do not use it. The ring $A_\zeta = k[[\zeta]]$ of Lemma 6.12.3 rests on the structure theorem of Cohen. In this part it enters only Lemma 7.11.93, parts 2, 4 and 5, and the results that cite them. For a system $\omega$ we write $\partial^\omega_0, \dots, \partial^\omega_m$ for the derivations of Lemma 7.10.30.

Let $c'_1, \dots, c'_m \in k[\zeta]$ be $p$-independent in $\mathbb{G}$, let $\mathbb{E}' = \mathbb{G}^p(c'_1, \dots, c'_m)$, and let $\ell' = \operatorname{Der}_{\mathbb{E}'}(\mathbb{G})$. This is the situation of Theorem 7.11.5, part 2. Let $\mathrm{Jac} = (\partial^\zeta_lc'_i)$ be the plain Jacobian, an $m \times (m + 1)$ matrix with rows $i = 1, \dots, m$ and columns $l = 0, \dots, m$. Let $\mathrm{Jac}^{(l)}$ be the matrix without column $l$, and put $D' = \sum_l(-1)^l\det(\mathrm{Jac}^{(l)})\,\partial^\zeta_l$. The coefficients of $D'$ lie in $k[\zeta]$.

Let $K = k(\zeta)$. The family $\zeta$ is a rational coordinate system, so it is algebraically independent over $k$ (Definition 7.4.8), and $K$ is a rational function field in $m + 1$ variables. It is dense in $\mathbb{G}$ (Definition 7.4.8), so it has, by Lemma 3.45.5, part 2, the value group $\Gamma_K = \Gamma_{\mathbb{G}}$, of rational rank $m$, and the residue field $k$. So $K$ is in the Setting of Definition 7.1.1, and with $u = X$ and $y = T$ it is in Setting RF (Definition 7.5.9). Case (V) of Proposition 7.5.19 does not occur, since $\Gamma_K$ has the rational rank $m$. We say that we are in case (a) if $\Gamma_K$ is not finitely generated, and in case (b) if it is finitely generated. By Proposition 7.5.22, case (a) is case (A) of Proposition 7.5.19.

Let $E_0 = K^p(c') = k(\zeta^p, c')$ and $\ell_K = \operatorname{Der}_{E_0}(K)$. Since $K^p \subseteq \mathbb{G}^p$ and the $c'_i$ are $p$-independent over $\mathbb{G}^p$, they are $p$-independent over $K^p$. Since $[K : K^p] = p^{m+1}$, we get $[K : E_0] = p$, and $\ell_K$ is a $K$-vector space of dimension $1$. The derivations $\partial^\zeta_l$ map $K = K^p[\zeta]$ into $K$, and on $K$ they are the derivations of the $p$-basis $\zeta$. The rows of $\mathrm{Jac}$ are the coordinates of $dc'_1, \dots, dc'_m$ in the basis $d\zeta_0, \dots, d\zeta_m$ of $\Omega_K$. These forms are linearly independent, since the $c'_i$ are $p$-independent in $K$. So $\mathrm{Jac}$ has rank $m$, and $D' \ne 0$. The Laplace expansion of a determinant with two equal rows gives $D'(c'_i) = 0$. So the restriction of $D'$ to $K$ lies in $\ell_K \setminus 0$, and $D'$ itself lies in $\ell'$.

Good rings and their parameters are those of Definition 7.5.32. For a good ring $S$ of $K$ with parameters $(x_1, \dots, x_m, t)$ we put $\vartheta_0 = \partial_t$ and $\vartheta_j = x_j\partial_{x_j}$ for $1 \le j \le m$. These are the derivations of the $p$-basis $(t, x)$ of $K$ in logarithmic form. That $(t, x)$ is a $p$-basis is the first claim of Lemma 7.11.93, part 3, and its proof uses only Proposition 7.5.34. For a derivation $D$ of $K$ let $J_S(D)$ be the $S$-submodule of $K$ generated by $D(t), D(x_1)/x_1, \dots, D(x_m)/x_m$. We say that $D$ is *log-adapted in $S$* if all these generators lie in $S$. Log-adapted and log-primitive derivations, $I(D)$, $L_D$ and log-nilpotent derivations are those of Definition 7.11.9 and Theorem 7.11.16.

#### Algebraic charts and the log minors

**Lemma 7.11.93 (algebraization).** Let $S$ be a good ring of $K$ with parameters $(x, t)$, and put $\omega = (t, x)$, with $t$ in the $T$-slot and $x$ in the $X$-slots.

1. The field $k(t, x)$ is dense in $\mathbb{G}$, and $\omega$ is a positive rational coordinate system of $\mathbb{G}$.
2. We have $S \subseteq A_\omega = k[[\omega]]$. The map $\hat S \to A_\omega$ that sends a power series in $(x, t)$ to its value is an isomorphism over $S$. Also $A_\omega \cap K = S$.
3. The family $(t, x)$ is a $p$-basis of $K$. The derivations $\partial_t, \partial_{x_j}$ of this $p$-basis are the restrictions to $K$ of the derivations $\partial^\omega_l$ of $\mathbb{G}$. Also $\vartheta_l(S) \subseteq S$ for each $l$.
4. Each $D \in \ell_K$ has exactly one extension to a derivation $\hat D$ of $\mathbb{G}$, and $\hat D \in \ell'$. Also $J_{A_\omega}(\hat D) = J_S(D)A_\omega$.
5. If $J_S(D)$ is principal for some $D \in \ell_K \setminus 0$, then $J$ is principal for $(\ell', \omega)$, and $\mathbb{E}'$ is rational. If $\mathbb{E}'$ comes from a step $(\mathbb{G}, \mathbb{E})$ as in Proposition 7.11.4, then $\mathbb{E}$ is rational too.

*Proof.* (1) The field $K$ is a dense subfield of $\mathbb{G}$, and it is in the Setting. So Lemma 6.12.12 applies to $S$: $\omega$ is a positive rational coordinate system of $\mathbb{G}$. In particular $k(t, x)$ is dense in $\mathbb{G}$. We also give the direct argument for density. Let $\mu > 0$ be the least value of the parameters. Since $\mathfrak{m}_S = (x, t)$, each element of $\mathfrak{m}_S^n$ has a value of at least $n\mu$. By Step 2 of the proof of Proposition 7.5.34, $\hat S = k[[x, t]]$. So for $f \in S$ and each $n$ there is $f_n \in k[x, t]$ with $f - f_n \in \mathfrak{m}_S^n$. Then $f = \lim f_n$. So $S$ lies in the closure of $k[x, t]$, and $K = \operatorname{Frac}(S)$ lies in the closure of $k(x, t)$. Since $K$ is dense in $\mathbb{G}$, so is $k(x, t)$.

(2) Let $\varepsilon$ be the embedding of Lemma 6.12.3 for $\omega$, so that $A_\omega = \varepsilon(k[[Y]])$. Let $f \in S$, with image $F \in \hat S = k[[Y]]$. The truncations satisfy $f - F_{\le n}(\omega) \in \mathfrak{m}_S^{n+1}$, so $\nu(f - F_{\le n}(\omega)) \ge (n + 1)\mu$. Hence $\varepsilon(F) = \lim F_{\le n}(\omega) = f$. So $S \subseteq A_\omega$, and the map $\hat S = k[[Y]] \to A_\omega$ given by $\varepsilon$ is the identity on $S$. It is onto by the definition of $A_\omega$ and injective by Lemma 6.12.3, part 2. Now let $f = a/b \in A_\omega \cap K$ with $a, b \in S$ and $b \ne 0$. Then $a \in bA_\omega \cap S$. Through the isomorphism this is $b\hat S \cap S$, which is $bS$ because $S \to \hat S$ is faithfully flat. So $f \in S$, and $A_\omega \cap K = S$.

(3) By Proposition 7.5.34, $K$ is finite over $k(x, t)$ and lies in the henselization $k(x, t)^h$, which is separable algebraic over $k(x, t)$. So $K$ is finite and separable over $k(x, t)$. Hence $K = K^pk(x, t) = K^p[x, t]$. The family $(t, x)$ has $m + 1$ members and $[K : K^p] = p^{m+1}$, so it is a $p$-basis of $K$. Each $\partial^\omega_l$ kills $K^p \subseteq \mathbb{G}^p$ and maps each member of $\omega$ into $k$. So it maps $K = K^p[\omega]$ into $K$, and its restriction to $K$ is the derivation of the $p$-basis. By Lemma 7.10.30, part 3, $\partial^\omega_l(A_\omega) \subseteq A_\omega$. So $\partial^\omega_l(S) \subseteq A_\omega \cap K = S$ by part 2. Then $\vartheta_j = x_j\partial_{x_j}$ also maps $S$ into $S$.

(4) Put $\hat D = \sum_lD(\omega_l)\partial^\omega_l$. This is a derivation of $\mathbb{G}$, so it kills $\mathbb{G}^p$. It agrees with $D$ on $K^p$, where both are $0$, and on $\omega$. So it agrees with $D$ on $K = K^p[\omega]$. It kills each $c'_i \in K$, so it kills $\mathbb{E}' = \mathbb{G}^p(c')$, and $\hat D \in \ell'$. Each derivation of $\mathbb{G}$ is determined by its values on $\omega$ (Lemma 7.10.30, part 1), so the extension is unique. The generators $\hat D(t), \hat D(x_j)/x_j$ of $J_{A_\omega}(\hat D)$ are the generators of $J_S(D)$.

(5) Let $J_S(D) = fS$. By part 4, $J_{A_\omega}(\hat D) = fA_\omega$ is principal, and $\hat D \in \ell' \setminus 0$. Theorem 7.10.35, applied to the step $(\mathbb{G}, \mathbb{E}')$ and the positive system $\omega$, shows that $\mathbb{E}'$ is rational. Theorem 7.11.5 shows that $\mathbb{E}$ is rational if and only if $\mathbb{E}'$ is rational. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Lemma A9.2. Part 1 restates part of Lemma 6.12.12. No outside expert has read it.

This statement is not in Lean.

**Proposition 7.11.94 (the log-minor criterion).** Let $S$ be a good ring of $K$ with parameters $(x, t)$ and with $c'_i \in S$ for each $i$. For example, this holds if $k[\zeta] \subseteq S$. Let $N = (\vartheta_lc'_i)$, an $m \times (m + 1)$ matrix over $S$, let $N^{(l)}$ be the matrix without column $l$, and let $\Delta_S$ be the ideal of $S$ generated by the maximal minors of $N$. Put
$$D_{\log} = \sum_{l=0}^m(-1)^l\det(N^{(l)})\,\vartheta_l.$$

1. $D_{\log} \in \ell_K \setminus 0$.
2. $J_S(D_{\log}) = \Delta_S$. So $J_S(D)$ is principal for one $D \in \ell_K \setminus 0$ if and only if it is principal for each $D \in \ell_K \setminus 0$, if and only if $\Delta_S$ is principal, if and only if $\Delta_S\hat S$ is principal.
3. Let $c''_1, \dots, c''_m \in S$ with $K^p(c'') = K^p(c')$. Then the ideal $\Delta_S$ for $c''$ is $f\Delta_S$ for some $f \in K^\times$. So whether $\Delta_S$ is principal depends only on $S$ and $E_0$.
4. Assume that the nonzero maximal minors of $N$ are monomials in $x$ times units of $S$, and that they are totally ordered by divisibility in $S$. Then $D_{\log} = x^\delta uD_S$ with $u \in S^\times$, $D_S$ log-adapted in $S$, and $J_S(D_S) = S$.

*Proof.* By Lemma 7.11.93, part 3, the $\vartheta_l$ map $S$ into $S$, so $N$ has its entries in $S$.

(1) The sum $D_{\log}(c'_i) = \sum_l(-1)^l\det(N^{(l)})\vartheta_l(c'_i)$ is the Laplace expansion along the first row of the $(m + 1) \times (m + 1)$ matrix whose first row is $(\vartheta_l(c'_i))_l$ and whose other rows are the rows of $N$. This matrix has two equal rows, so the sum is $0$. Also $D_{\log}$ kills $K^p$. So $D_{\log}$ kills $E_0$, and $D_{\log} \in \ell_K$. Since $(t, x)$ is a $p$-basis of $K$, the module $\Omega_K$ is free on $\eta = (dt, dx_1/x_1, \dots, dx_m/x_m)$, and $df = \sum_l\vartheta_l(f)\eta_l$ for $f \in K$. So row $i$ of $N$ gives the coordinates of $dc'_i$. The $c'_i$ are $p$-independent in $K$, so the $dc'_i$ are linearly independent, and $N$ has rank $m$. So some maximal minor is not $0$. The $\vartheta_l$ are linearly independent over $K$, so $D_{\log} \ne 0$.

(2) Since $\vartheta_l(t) = \delta_{l0}$ and $\vartheta_l(x_j) = \delta_{lj}x_j$, we get $D_{\log}(t) = \det N^{(0)}$ and $D_{\log}(x_j)/x_j = (-1)^j\det N^{(j)}$. So $J_S(D_{\log}) = \Delta_S$. Each $D \in \ell_K \setminus 0$ is $fD_{\log}$ with $f \in K^\times$, and $J_S(fD_{\log}) = fJ_S(D_{\log})$ because each generator is multiplied by $f$. So principality does not depend on $D$. A finitely generated ideal $I$ of the local ring $S$ is principal if and only if $\dim_kI/\mathfrak{m}_SI \le 1$, by Nakayama's lemma. Since $\hat S$ is flat over $S$, we have $I\hat S = I \otimes_S\hat S$, and $I\hat S/\mathfrak{m}_{\hat S}I\hat S = I/\mathfrak{m}_SI$. So $I$ is principal if and only if $I\hat S$ is principal.

(3) Let $D''_{\log}$ be the derivation of part 1 for $c''$. Both $D_{\log}$ and $D''_{\log}$ lie in the line $\ell_K \setminus 0$, so $D''_{\log} = fD_{\log}$ with $f \in K^\times$. By part 2, the two ideals are $J_S(D''_{\log}) = fJ_S(D_{\log})$.

(4) Let $x^\delta u$ be a nonzero maximal minor of least value, with $u \in S^\times$. It divides each maximal minor. Put $D_S = D_{\log}/(x^\delta u)$. By the formulas of part 2, the generators of $J_S(D_S)$ are the quotients $\pm\det N^{(l)}/(x^\delta u)$. They lie in $S$, and one of them is $\pm 1$. So $D_S$ is log-adapted in $S$, and $J_S(D_S) = S$. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.3. No outside expert has read it.

This statement is not in Lean.

With Lemma 7.11.93, part 5, this gives the main point of the subsection: a good ring $S \supseteq k[\zeta]$ of $K$ with $\Delta_S$ principal makes $\mathbb{E}'$ rational, and so it makes the original step rational.

**Proposition 7.11.95 (how $\Delta$ moves).**

1. In Proposition 7.11.94, $D_{\log}$ is the derivation $f \mapsto (df \wedge dc'_1 \wedge \dots \wedge dc'_m)/(\eta_0 \wedge \dots \wedge \eta_m)$, where $\eta = (dt, dx_1/x_1, \dots, dx_m/x_m)$.
2. Let $S \subseteq S'$ be good rings of $K$ that contain the $c'_i$, with log frames $\eta$ and $\eta'$. Let $P$ be the matrix over $K$ with $\eta = P\eta'$. Then $D_{\log, S'} = \det(P)\,D_{\log, S}$ and $N' = NP$. If $P$ has its entries in $S'$, then $\Delta_{S'} \subseteq \Delta_SS'$. The matrix $P$ has its entries in $S'$ if $t$ and the $x_j$ are monomials in the parameters $x'$ of $S'$ times units of $S'$.
3. (The uniform law for the $T$-blowup and the translation.) Let $\zeta$ be a positive system with ring $A$, let $D \in \ell$ be log-adapted with $f_0 = D(T)$ and $u_i = D(X_i)/X_i$, and let $a \in \mathbb{N}^m$. Let $T = X^aT_1$ as in Proposition 7.11.12, part 2, or $T = X^a(T_1 + \lambda)$ with $\lambda \in k^\times$ as in Proposition 7.11.12, part 3, with $\nu(T_1) > 0$ in both cases. Let $A_1$ be the ring of the new positive system $\zeta_1 = (T_1, X)$. Then $A \subseteq A_1$ and
$$J_{A_1}(D) = X^{-a}\,(f_0,\ X^au_1, \dots, X^au_m)A_1 .$$
So the new log-primitive ideal is $(f_0, X^au_1, \dots, X^au_m)A_1$ divided by a greatest common divisor of its generators: the $T$-coefficient stays, and the $X$-coefficients are multiplied by $X^a$.

*Proof.* (1) The space $\Lambda^{m+1}\Omega_K$ has the basis $\eta_0 \wedge \dots \wedge \eta_m$. In the basis $\eta$, the coordinates of $df$ are $\vartheta_l(f)$, and the coordinates of $dc'_i$ are row $i$ of $N$. So the quotient is the determinant of the $(m + 1) \times (m + 1)$ matrix with the first row $(\vartheta_l(f))_l$ and the other rows from $N$. Its Laplace expansion along the first row is $\sum_l(-1)^l\det(N^{(l)})\vartheta_l(f) = D_{\log}(f)$.

(2) Since $\eta = P\eta'$, we have $\eta_0 \wedge \dots \wedge \eta_m = \det(P)\,\eta'_0 \wedge \dots \wedge \eta'_m$. By part 1 for $S$ and for $S'$, $D_{\log, S'} = \det(P)\,D_{\log, S}$. Row $i$ of $N$ gives $dc'_i$ in the frame $\eta$, so $dc'_i = \sum_l N_{il}\eta_l = \sum_r(NP)_{ir}\eta'_r$, and $N' = NP$. By the Cauchy-Binet formula, each maximal minor of $NP$ is a sum of products of a maximal minor of $N$ and an $m \times m$ minor of $P$. If $P$ has its entries in $S'$, these minors of $P$ lie in $S'$, and $\Delta_{S'} \subseteq \Delta_SS'$. Now let $t = x'^bw$ and $x_j = x'^{a_j}w_j$ with $b, a_j \in \mathbb{Z}^m$ and $w, w_j \in S'^\times$. Since $t \in S'$, also $x'^b = t/w \in S'$. We have $dx_j/x_j = \sum_ra_{jr}\eta'_r + dw_j/w_j$ with $dw_j/w_j = \sum_r(\vartheta'_r(w_j)/w_j)\eta'_r$, and $dt = x'^bw\sum_rb_r\eta'_r + x'^b\sum_r\vartheta'_r(w)\eta'_r$, with the convention $b_0 = 0$ and $a_{j0} = 0$. By Lemma 7.11.93, part 3, for $S'$, the elements $\vartheta'_r(w)$ and $\vartheta'_r(w_j)$ lie in $S'$. So all entries of $P$ lie in $S'$.

(3) For the $T$-blowup, Proposition 7.11.12, part 2, gives $J_{A_1}(D) = \langle u_1, \dots, u_m, X^{-a}f_0\rangle A_1$, and $\langle u_i, X^{-a}f_0\rangle = X^{-a}\langle X^au_i, f_0\rangle$. For the translation, Proposition 7.11.12, part 3, gives $J_{A_1}(D) = L_A(D) \cdot A_1$, with the generators $D(T)/T$ and $u_1, \dots, u_m$. Here $D(T)/T = X^{-a}f_0(T_1 + \lambda)^{-1}$, and $T_1 + \lambda \in A_1^\times$. So we get the same module. For the inclusion: in the $T$-blowup, $T = \zeta_1^{(1, a)}$ and $X_i = \zeta_1^{e_i}$, with exponents in $\mathbb{N}^{m+1} \setminus 0$, so $A \subseteq A_1$ by Proposition 7.11.12, part 5. In the translation, $\nu(T_1 + \lambda) = 0$ and $\nu(T) > 0$, so $\nu(X^a) > 0$ and $a \ne 0$. Let $\varepsilon_1$ be the embedding of Lemma 6.12.3 for $\zeta_1$, and let $\varphi$ be the continuous $k$-algebra map of $k[[Y_0, \dots, Y_m]]$ into itself with $\varphi(Y_0) = Y_1^{a_1} \cdots Y_m^{a_m}(Y_0 + \lambda)$ and $\varphi(Y_i) = Y_i$ for $i \ge 1$. It exists since $\varphi(Y_0) \in (Y)$. Put $h = \varepsilon_1 \circ \varphi$. Then $h(Y_0) = T$, $h(Y_i) = X_i$, and $h$ maps $(Y)^n$ into $\varepsilon_1((Y)^n)$, whose elements have values of at least $n\mu_1$, where $\mu_1$ is the least value of $\zeta_1$. So for each $f$, $h(f) = \lim_nh(f_{\le n}) = \lim_nf_{\le n}(\zeta)$, which is the element $\varepsilon(f)$ of Lemma 6.12.3, part 1, for $\zeta$. So $A = \varepsilon(k[[Y]]) = h(k[[Y]]) \subseteq A_1$. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.4. Part 3 rests on Proposition 7.11.12, parts 2, 3 and 5. No outside expert has read it.

This statement is not in Lean.

Part 3 shows why principalization of ideals does not apply directly. The pair $(f_0, u)$ goes to $(f_0, X^au)$. This is not the total transform, not the weak transform and not the strict transform of the ideal $(f_0, u)$.

**Proposition 7.11.96 (the monomial $p$-basis criterion).** Let $R$ be one of these rings: a good ring $S$ of $K$ with parameters $(x, t)$, with the subfield $E_0 = K^p(c)$ of $K$; or the ring $A_\omega$ of a positive system $\omega = (t, x)$ of $\mathbb{G}$, with the subfield $\mathbb{E} = \mathbb{G}^p(c)$ of $\mathbb{G}$. Here $c = (c_1, \dots, c_m)$ is $p$-independent, and $c_i = x^{b_i}v_i$ with $b_i \in \mathbb{Z}^m$ and $v_i \in R^\times$. For $R = A_\omega$, put $\vartheta_0 = \partial^\omega_0$ and $\vartheta_j = x_j\partial^\omega_j$, and define $N = (\vartheta_lc_i)$, $\Delta_R$ and $D_{\log}$ as in Proposition 7.11.94. Let $w_i \in k$ be the residue of $\vartheta_0(v_i)/v_i$, let $b$ be the $m \times m$ integer matrix with the rows $b_i$, and let $\bar b$ be its image in $k$. If the $m \times (m + 1)$ matrix $[w \mid \bar b]$ has rank $m$ over $k$, then $\Delta_R = c_1 \cdots c_mR$, and $J_R(D)$ is principal for each nonzero $D$ in the line. In particular this holds if $\det b \not\equiv 0 \pmod p$, that is, if $\nu(c_1), \dots, \nu(c_m)$ are linearly independent in $\Gamma_x/p\Gamma_x$, where $\Gamma_x = \sum_j\mathbb{Z}\nu(x_j)$.

*Proof.* The derivations $\vartheta_l$ map $R$ into $R$, by Lemma 7.11.93, part 3, for $R = S$, and by Lemma 7.10.30, part 3, for $R = A_\omega$. We have $\vartheta_0(c_i)/c_i = \vartheta_0(v_i)/v_i$, and $\vartheta_j(c_i)/c_i = b_{ij} + x_j\partial_{x_j}(v_i)/v_i$ with $x_j\partial_{x_j}(v_i) \in x_jR \subseteq \mathfrak{m}_R$. So $N = \operatorname{diag}(c_1, \dots, c_m)\,N_1$ with $N_1$ over $R$ and $N_1 \equiv [w \mid \bar b] \pmod{\mathfrak{m}_R}$. Some maximal minor of $[w \mid \bar b]$ is not $0$, so the same minor of $N_1$ is a unit of $R$. Each maximal minor of $N$ is $c_1 \cdots c_m$ times the same minor of $N_1$. So $\Delta_R = c_1 \cdots c_mR$, which is principal and not $0$. In particular $D_{\log} \ne 0$. As in Proposition 7.11.94, parts 1 and 2, $D_{\log}$ kills $c$ and the $p$-th powers, so it lies in the line, and $J_R(D_{\log}) = \Delta_R$. Each nonzero $D$ in the line is $fD_{\log}$, and $J_R(fD_{\log}) = fJ_R(D_{\log})$. If $\det b \not\equiv 0 \pmod p$, then $\bar b$ is invertible, and $[w \mid \bar b]$ has rank $m$. Finally, $\Gamma_x$ is free on the $\nu(x_j)$, since these values are linearly independent over $\mathbb{Q}$. So $\Gamma_x/p\Gamma_x \cong \mathbb{F}_p^m$, and $\nu(c_i) = \sum_jb_{ij}\nu(x_j)$ maps to the row $b_i \bmod p$. These rows are independent if and only if $\det b \not\equiv 0 \pmod p$. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.5. No outside expert has read it.

This statement is not in Lean.

The criterion is only sufficient, while Proposition 7.11.94 is exact. For example, let $E_0 = K^p(t, x_2, \dots, x_m)$ for a good ring $S$. The rows of $N$ are $(1, 0, \dots, 0)$ for $t$ and $x_i$ times the unit vector of column $i$ for $x_i$. So the only nonzero maximal minor is the one without column $1$, and $\Delta_S = (x_2 \cdots x_m)S$ is principal, although $t$ is not a monomial times a unit. The criterion can also fail for a reason of values. Assume that the $\nu(x_j)$ generate $\Gamma_K$ and that $\nu(E_0^\times) \ne \Gamma_K$. Then $\nu(E_0^\times)$ is a proper subgroup of $\Gamma_K$ that contains $p\Gamma_K = \nu(K^{p\times})$. Each $\nu(c)$ with $c \in E_0^\times$ lies in it, so the rows of $\bar b$ lie in a proper subspace of $\Gamma_K/p\Gamma_K \cong \mathbb{F}_p^m$, and $\bar b$ has rank at most $m - 1$. Then the column $w$ must contribute.

**Lemma 7.11.97 (the two-generator lemma).** Let $S$ be a good ring of $K$ with parameters $(x, t)$, let $D$ be a derivation of $K$, for example an element of $\ell_K$, and let $\rho_1, \dots, \rho_N \in K^\times$ with these properties: (i) each $x_j$ is a Laurent monomial in $\rho$; (ii) $\rho_k = x^{a_k}v_k$ with $a_k \in \mathbb{Z}^m$ and $v_k \in S^\times$. Put $\Lambda_D = \sum_kS\,D(\rho_k)/\rho_k$. Then
$$J_S(D) = D(t)S + \Lambda_D .$$
If $\Lambda_D = x^\delta S$ with $\delta \in \mathbb{Z}^m$, then $J_S(D) = (D(t), x^\delta)S$. This module is principal if and only if $D(t) = 0$ or one of $D(t), x^\delta$ divides the other in $S$.

*Proof.* Let $U = \sum_jS\,D(x_j)/x_j$, so that $J_S(D) = D(t)S + U$. By (i), each $D(x_j)/x_j$ is a combination of the $D(\rho_k)/\rho_k$ with integer coefficients. So $U \subseteq \Lambda_D$. By (ii), $D(\rho_k)/\rho_k = \sum_ja_{kj}D(x_j)/x_j + D(v_k)/v_k$, and we compute $D(v_k)$ with Lemma 6.7.3, part 1. That lemma applies with $F' = K$ and the good ring $S$, since $K$ is in the Setting (the subsection "Conventions"). The derivation $D$ kills $k$, since $k$ is perfect, so $k = k^p$ and $D(c^p) = pc^{p-1}D(c) = 0$ for $c \in k$. Write $dv_k = \sum_jb_{kj}\,dx_j + b_k\,dt$ in $\Omega_{S/k}$ with $b_{kj}, b_k \in S$. Then $D(v_k) = b_kD(t) + \sum_j(b_{kj}x_j)D(x_j)/x_j$, with $b_k$ and $b_{kj}x_j$ in $S$. This is the argument of Lemma 6.7.3, part 2. It needs no ring of power series. Since $v_k$ is a unit, $D(\rho_k)/\rho_k \in D(t)S + U$. So $\Lambda_D \subseteq D(t)S + U$, and $J_S(D) = D(t)S + U \subseteq D(t)S + \Lambda_D \subseteq J_S(D)$. For the last claim, a finitely generated submodule of $K$ over the local domain $S$ is principal if and only if one of its given generators generates it (Definition 7.10.34, whose argument uses only that the ring is a local domain). $\square$

Status: a claim with a written proof, checked by one referee. A later referee check replaced the citation of Lemma 7.11.93, part 3, which rests on Lemma 6.12.3, by Lemma 6.7.3, part 1, and noted that the proof holds for each derivation of $K$. From A9, Lemma A9.6. No outside expert has read it.

This statement is not in Lean.

#### Log-nilpotent points

In this subsection $\zeta$ is a positive system with ring $A = k[[\zeta]]$ and maximal ideal $\mathfrak{m}$, and $(\mathbb{G}, \mathbb{E})$ is a step of index $p$ with line $\ell$. By Lemma 7.11.6, part 2, each $D \in \ell \setminus 0$ has $D^p = \kappa D$ with $\kappa \in \mathbb{E}$.

**Proposition 7.11.98 ($\kappa$ vanishes at log-nilpotent points).** Let $D \in \ell$ be log-adapted and log-primitive with $I(D) \ne A$, and write $D^p = \kappa D$. Then $\kappa \in \mathfrak{m}$. Equivalently: if a log-adapted, log-primitive $D$ has $\kappa(0) \ne 0$, then $J_A(D) = A$.

*Proof.* Step 1 of the proof of Theorem 7.11.16 uses only that $D$ is log-adapted and log-primitive, and it gives $\kappa \in A$. Since $I(D) \ne A$, we have $D(T) \in \mathfrak{m}$ and $D(X_i) = X_iu_i \in \mathfrak{m}$, so $D(\mathfrak{m}) \subseteq \mathfrak{m}$ and $D(\mathfrak{m}^2) \subseteq \mathfrak{m}^2$. Let $L_D$ be the map that $D$ induces on $\mathfrak{m}/\mathfrak{m}^2$. For $f \in \mathfrak{m}$ we have $D^p(f) = \kappa(0)D(f) + (\kappa - \kappa(0))D(f)$, and the last term lies in $\mathfrak{m}^2$. So $L_D^p = \kappa(0)L_D$.

First let $L_D \ne 0$. Theorem 7.11.16, part 2, gives $L_D^2 = 0$. So $L_D^p = 0$, hence $\kappa(0)L_D = 0$ and $\kappa(0) = 0$.

Now let $L_D = 0$, that is, $D(\mathfrak{m}) \subseteq \mathfrak{m}^2$. By the Leibniz rule, $D(\mathfrak{m}^j) \subseteq \mathfrak{m}^{j+1}$ for each $j \ge 1$. Since $D \ne 0$, some member $f = \zeta_l$ has $D(f) \ne 0$ (Lemma 7.10.30, part 1). Let $r \ge 1$ be the $\mathfrak{m}$-adic order of $D(f)$. Then $D^p(f) = D^{p-1}(D(f)) \in \mathfrak{m}^{r+p-1} \subseteq \mathfrak{m}^{r+1}$. Assume $\kappa(0) \ne 0$. Then $\kappa$ is a unit, and $\kappa D(f)$ has the order $r$, since the order is additive in the ring $A \cong k[[Y]]$. This contradicts $D^p(f) = \kappa D(f)$. So $\kappa(0) = 0$.

The second form of the claim is the contrapositive, since $J_A(D) = I(D)$ for a log-adapted $D$. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.8. It uses Theorem 7.11.16. No outside expert has read it.

This statement is not in Lean.

So eigencoordinates of $D$ itself, which need $\kappa(0) \ne 0$, never occur at a log-nilpotent point. The problem of making $J$ principal there is not a problem of the eigen-decomposition of the log-primitive generator.

**Proposition 7.11.99 (canonical generators).** Let $s \in \mathbb{G} \setminus \mathbb{E}$ and $D \in \ell \setminus 0$. The derivations $D_s = D/D(s)$ and $E_s = (s/D(s))D$ do not depend on $D$, and $D_s^p = 0$ and $E_s^p = E_s$. These two statements are equivalent:

1. $J_A(D)$ is principal;
2. $T \notin \mathbb{E}$ and $D_T$ is log-adapted, or some $X_j \notin \mathbb{E}$ has $E_{X_j}$ log-adapted.

In case 2, the log-adapted canonical generator has $I = A$. The two alternatives are cases 1 and 2 of Theorem 7.10.35.

*Proof.* Since $\ker D = \mathbb{E}$ (Lemma 7.11.6, part 1), $D(s) \ne 0$. Each element of $\ell \setminus 0$ is $fD$ with $f \in \mathbb{G}^\times$, and $fD/(fD)(s) = D/D(s)$. So $D_s$ and $E_s = sD_s$ do not depend on $D$. By Lemma 7.11.6, part 2, $D_s^p = \kappa_sD_s$. Apply both sides to $s$. Since $D_s(s) = 1$ and $D_s(1) = 0$, we get $\kappa_s = D_s^p(s) = D_s^{p-1}(1) = 0$. In the same way $E_s^p = \kappa'E_s$, and $E_s(s) = s$ gives $E_s^n(s) = s$ for each $n$, so $\kappa' = 1$.

(2) gives (1). If $D_T$ is log-adapted, then its log-coefficient $D_T(T) = 1$ lies in $J_A(D_T)$, and all the generators lie in $A$, so $J_A(D_T) = A$. Then $J_A(D) = D(T)J_A(D_T) = D(T)A$ by Lemma 7.11.6, part 3. If $E_{X_j}$ is log-adapted, the same argument works with the generator $E_{X_j}(X_j)/X_j = 1$.

(1) gives (2). Since $D \ne 0$, $J_A(D) \ne 0$. If $J_A(D)$ is principal, one of its generators generates it (Definition 7.10.34). If $D(T)$ generates, then $D(T) \ne 0$, so $T \notin \mathbb{E}$, and $J_A(D_T) = J_A(D)/D(T) = A$. So $D_T(T)$ and the $D_T(X_i)/X_i$ lie in $A$, and $D_T$ is log-adapted. If $D(X_j)/X_j$ generates, then $X_j \notin \mathbb{E}$, and $J_A(E_{X_j}) = (X_j/D(X_j))J_A(D) = A$, so $E_{X_j}$ is log-adapted. In both cases $I = J_A = A$ for the canonical generator. These are the cases of Theorem 7.10.35 in which $D(T)$, or $D(X_j)/X_j$, generates. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.9, with the referee's fix: a remark of the note after this proposition, that the multiplicative generators are always formally diagonalizable, is false and is withdrawn (see below). The proposition itself is not affected. No outside expert has read it.

This statement is not in Lean.

So making $J$ principal in a chart means finding a chart in which one canonical generator has no poles. Each canonical generator is $p$-closed, with the constant $\kappa$ equal to $0$ or $1$. The conditions $E^p = E$ and $E(A) \subseteq A$ do not give eigen-parameters for $E$. One also needs $E(\mathfrak{m}) \subseteq \mathfrak{m}$, as in Proposition 7.11.100. The referee gave this example. Let $E = (1 + T)\partial_T$ on $k[[T]]$. With $U = 1 + T$ it is $U\partial_U$, so $E^p = E$, and $E(k[[T]]) \subseteq k[[T]]$. Let $y$ be a regular parameter with $E(y) = ay$ and $a \in \mathbb{F}_p$. Then $E(y) \in (T)$. But $E(y) = (1 + T)y'$, and $y'(0) \ne 0$, so $E(y)$ is a unit. So $E$ has no eigen-parameter.

**Proposition 7.11.100 (semisimple formal points).** Let $D \in \ell \setminus 0$ with $D(A) \subseteq A$ and $D(\mathfrak{m}) \subseteq \mathfrak{m}$, and with $D^p = \kappa D$ for some $\kappa \in A^\times$. Then there are $\gamma \in A^\times$ and a regular system of parameters $y_0, \dots, y_m$ of $A$ such that $E_1 = \gamma D$ satisfies $E_1^p = E_1$ and $E_1(y_l) = a_ly_l$ with $a_l \in \mathbb{F}_p$ for each $l$. If $m$ of the values $\nu(y_l)$ are linearly independent over $\mathbb{Q}$, then $J$ is principal for the positive system $y$ with those $m$ members in the $X$-slots.

*Proof.* Let $h(Z) = \kappa Z^{p-1} - 1 \in A[Z]$. Its image $\kappa(0)Z^{p-1} - 1$ in $k[Z]$ has a root $z_0 \in k$, since $k$ is algebraically closed and $\kappa(0) \ne 0$. The root is simple, since $(p - 1)\kappa(0)z_0^{p-2} \ne 0$. By Hensel's lemma in the complete local ring $A$, there is $\gamma \in A$ with $\gamma(0) = z_0$ and $\kappa\gamma^{p-1} = 1$. So $\gamma \in A^\times$. By Lemma 7.11.6, part 2, $D(\kappa) = 0$. Apply $D$ to $\kappa\gamma^{p-1} = 1$. This gives $(p - 1)\kappa\gamma^{p-2}D(\gamma) = 0$, so $D(\gamma) = 0$. Hence $\gamma$ commutes with $D$ as an operator, and $(\gamma D)^p = \gamma^pD^p = \gamma^{p-1}\kappa\,\gamma D = \gamma D$. Put $E_1 = \gamma D$. Then $E_1(A) \subseteq A$ and $E_1(\mathfrak{m}) \subseteq \mathfrak{m}$, so $E_1(\mathfrak{m}^2) \subseteq \mathfrak{m}^2$, and $E_1$ induces a $k$-linear map $L$ of $\mathfrak{m}/\mathfrak{m}^2$ with $L^p = L$. The polynomial $Z^p - Z = \prod_{a \in \mathbb{F}_p}(Z - a)$ has distinct roots. So $L$ is diagonalizable, with eigenvalues in $\mathbb{F}_p$. Choose a basis of eigenvectors $\bar f_0, \dots, \bar f_m$ with eigenvalues $a_l$, and lift them to $f_l \in \mathfrak{m}$. For $a \in \mathbb{F}_p$ put $P_a(Z) = 1 - (Z - a)^{p-1}$. Then $(Z - a)P_a(Z) = (Z - a) - (Z - a)^p = Z - Z^p$, since $a^p = a$. Put $y_l = P_{a_l}(E_1)(f_l)$. Then $(E_1 - a_l)(y_l) = (E_1 - E_1^p)(f_l) = 0$, that is, $E_1(y_l) = a_ly_l$. Also $(E_1 - a_l)(f_l) \in \mathfrak{m}^2$, since its class is $(L - a_l)\bar f_l = 0$, and $E_1 - a_l$ maps $\mathfrak{m}^2$ into $\mathfrak{m}^2$. Since $p - 1 \ge 1$, we get $y_l = f_l - (E_1 - a_l)^{p-1}(f_l) \equiv f_l \pmod{\mathfrak{m}^2}$. So $y_0, \dots, y_m$ is a regular system of parameters of $A$.

Now assume that $m$ of the values are linearly independent over $\mathbb{Q}$, and put those members in the $X$-slots and the remaining member $y_{l_0}$ in the $T$-slot. By Proposition 6.12.4, $y$ is a positive system with $k[[y]] = A$. The module $J_A(E_1)$ is generated by $E_1(y_{l_0}) = a_{l_0}y_{l_0}$ and by $E_1(y_l)/y_l = a_l$ for the $X$-slots $l$. Since $E_1 \ne 0$, some $a_l \ne 0$ (Lemma 7.10.30, part 1). If $a_l \ne 0$ for some $X$-slot $l$, then $J_A(E_1) = A$. Otherwise $a_{l_0} \ne 0$ and $J_A(E_1) = y_{l_0}A$. In both cases $J_A(E_1)$ is principal, and so is $J_A(D) = \gamma^{-1}J_A(E_1)$. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.10. No outside expert has read it.

This statement is not in Lean.

By Proposition 7.11.98, Proposition 7.11.100 never applies to a log-adapted, log-primitive $D$ with $I(D) \ne A$. Its condition on the values is a real restriction: formal eigencoordinates need not have independent values.

#### Plain minors and the property M

**Proposition 7.11.101 (plain minors become monomial).** In case (a) the claim holds without conditions. In case (b) it is conditional on Theorem 3.47.2, part 3, which is quoted and was not checked by the author of the note or by the referee. Let $\Sigma \subset K^\times$ be finite. Then there is a good ring $S$ of $K$ with parameters $(x, t)$ such that $k[\zeta]_{(\zeta)} \subseteq S$, each $s \in \Sigma$ is $x^{a(s)}v_s$ with $a(s) \in \mathbb{Z}^m$ and $v_s \in S^\times$, and $\Sigma$ is totally ordered by divisibility in $S$. Apply this to the set $\Sigma$ of the nonzero plain minors $\det\mathrm{Jac}^{(l)}$. The zero minors are left out, and they can occur. Then $D' = x^\alpha uD''$, where $x^\alpha u$ with $u \in S^\times$ is an element of $\Sigma$ of least value, and $D'' = \sum_lv_l\partial^\zeta_l$ with all $v_l \in S$, with $v_l = 0$ when $\det\mathrm{Jac}^{(l)} = 0$, and with some $v_l \in S^\times$.

*Proof.* First, M($K$) holds. In case (a) this is Theorem 7.5.30. In case (b), $\Gamma_K$ is finitely generated of rational rank $m$ and torsion free, so it is free of rank $m$. Then M($K$) is Theorem 3.47.2, part 3, quoted as in the proof of Theorem 7.5.36. This case is conditional.

Let $A_0 = k[\zeta]_{(\zeta)}$. It is a local ring, essentially of finite type over $k$, and contained in $K$. It is dominated by $\nu$, since all $\nu(\zeta_l) > 0$. Let $Z = \Sigma \cup \{s/s' : s, s' \in \Sigma\}$, a finite subset of $K^\times$. Lemma 7.5.35 gives a good ring $S$ with parameters $(x, t)$ such that $A_0 \subseteq S$ and each $z \in Z$ is $x^{a(z)}u_z$ with $u_z \in S^\times$ and $a(z) \ge 0$ if $\nu(z) \ge 0$. Let $s, s' \in \Sigma$ with $\nu(s) \ge \nu(s')$. Then $s/s' = x^{a}u'$ with $a \ge 0$ and $u' \in S^\times$, so $s/s' \in S$ and $s'$ divides $s$ in $S$. So $\Sigma$ is totally ordered by divisibility.

Now let $\Sigma$ be the set of nonzero plain minors. It is not empty, since $\mathrm{Jac}$ has rank $m$. The nonzero coefficients of $D'$ are the elements of $\Sigma$ up to sign. Let $x^\alpha u$ be an element of $\Sigma$ of least value. Put $v_l = (-1)^l\det\mathrm{Jac}^{(l)}/(x^\alpha u)$. Then $v_l \in S$ for each $l$, $v_l = 0$ for the zero minors, and $v_l = \pm 1$ for the index of $x^\alpha u$. So $D' = x^\alpha uD''$ as claimed. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.1, with the referee's fixes: the element of least value is $x^\alpha$ times a unit, not $x^\alpha$; the zero minors are left out of $\Sigma$; and case (b) is stated as conditional on Theorem 3.47.2, part 3. In case (a) it uses Theorem 7.5.30, which is Theorem 3.47.2, parts 2 to 4, in case (a). In case (b) it uses Theorem 3.47.2, part 3, which is quoted and not checked. No outside expert has read it.

This statement is not in Lean.

The good ring comes from the toric charts of Proposition 7.5.27 and the moves of Lemma 7.5.35. These are birational maps of regular local rings, not a sequence of blowups with regular centers. The note found no theorem that gives a sequence of blowups with regular centers for $\nu$ on $K$. Here $\nu$ has rank one and rational rank $m$, $K$ has transcendence degree $m + 1$ and residue field $k$, $\nu$ is not an Abhyankar valuation, and the characteristic is $p$. The status line of Theorem 7.5.30 says that the project knows no literature source for its charts in case (a).

Proposition 7.11.101 does not help with (J$_m$). In Example 7.11.18, part 2, the line has $c' = (T, X_2 - TX_1)$, and $D' = -\partial_{X_1} - T\partial_{X_2}$. Its plain coefficients $0, -1, -T$ generate the unit ideal of $A_\zeta$. But $J$ is not principal there. The derivation $D''$ is primitive in the frame $\partial^\zeta$, but this frame has poles in the logarithmic frame $\vartheta$ of $S$. The object that we must make principal is the log-minor ideal $\Delta_S$ of Proposition 7.11.94, and it depends on $S$ (Proposition 7.11.95). Proposition 7.11.101 with $\Sigma = \{c'_1, \dots, c'_m\}$ makes the $c'_i$ monomials times units in some good ring. What remains then is the rank condition of Proposition 7.11.96.

**Proposition 7.11.102 (rationality of the step as a property M).** The field $E_0 = k(\zeta^p, c')$ with the restriction of $\nu$ is in the Setting, with $d(E_0) = m + 1$, and its completion is $\mathbb{E}'$. These statements are equivalent: $\mathbb{E}'$ is a rational complete field; HR($E_0$) holds. If M($E_0$) holds, then $E_0$ has a good ring, and if $E_0$ has a good ring, then HR($E_0$) holds. If HR($E_0$) holds, then M($E_0$) holds: in case (a) without conditions, and in case (b) conditionally on the quoted, unchecked Theorem 3.47.2, part 3. So in case (a), $\mathbb{E}'$ is rational if and only if M($E_0$) holds, if and only if $E_0$ has a good ring. In case (b) the same equivalences hold if Theorem 3.47.2, part 3, holds.

*Proof.* Since $k$ is perfect, $K^p = k(\zeta^p)$, so $E_0 = K^p(c') = k(\zeta^p, c')$. This field is finitely generated over $k$. It contains $k(\zeta^p)$ and lies in $K$, so its transcendence degree is $m + 1$. The restriction of $\nu$ has rank one and residue field $k$. Since $p\Gamma_K = \nu(K^{p\times}) \subseteq \Gamma_{E_0} \subseteq \Gamma_K$, the group $\Gamma_{E_0}$ has the rational rank $m$, and it is finitely generated if and only if $\Gamma_K$ is. So $E_0$ is in the Setting, and cases (a) and (b) for $E_0$ are the same as for $K$.

The closure of $E_0$ in $\mathbb{G}$ is $\mathbb{E}'$ by Theorem 7.11.5. We also give the short argument. The field $K$ is dense in $\mathbb{G}$, so $K^p$ is dense in $\mathbb{G}^p$. The field $\mathbb{E}' = \mathbb{G}^p(c')$ is finite over the complete field $\mathbb{G}^p$, so it is closed (F1), and each of its elements is a sum $\sum_ag_ac'^a$ with $g_a \in \mathbb{G}^p$ and $0 \le a_i < p$. Approximating each $g_a$ by elements of $K^p$ shows that $E_0$ is dense in $\mathbb{E}'$. So $\mathbb{E}'$ is the completion of $E_0$. The $c'_i$ are $p$-independent over $\mathbb{G}^p$, so $[\mathbb{E}' : \mathbb{G}^p] = p^m$. The Frobenius map is an isomorphism of $\mathbb{G}$ onto $\mathbb{G}^p$ that maps $\mathbb{E}'$ onto $\mathbb{E}'^p$, so $[\mathbb{G}^p : \mathbb{E}'^p] = [\mathbb{G} : \mathbb{E}'] = p$. Hence $[\mathbb{E}' : \mathbb{E}'^p] = p^m \cdot p = p^{m+1}$, and $d(E_0) = m + 1$.

Theorem 7.4.9, part 1, gives: HR($E_0$) holds if and only if $\mathbb{E}'$ is a rational complete field of rational rank $m$. In the proof of Theorem 7.5.36, the step from M to a good ring is Lemma 7.5.35, and the step from a good ring to HR is Proposition 7.5.34. Neither uses Theorem 3.47.2. The step from HR to M uses Theorem 7.5.30 if $\Gamma_{E_0}$ is not finitely generated, and the quoted Theorem 3.47.2, part 3, if $\Gamma_{E_0}$ is finitely generated. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Proposition A9.11, with the referee's fix: the dependence on Theorem 3.47.2, part 3, in case (b) is put in the statement. The note and the referee mark only the equivalence of M($E_0$) with a good ring as conditional. Here we also mark the step from the rationality of $\mathbb{E}'$ to M($E_0$) as conditional in case (b), since it goes through the same step of Theorem 7.5.36. No outside expert has read it.

This statement is not in Lean.

The Frobenius map $f \mapsto f^{1/p}$ identifies $E_0$ with $K(c'^{1/p}_1, \dots, c'^{1/p}_m)$, with the valuation divided by $p$. This is a purely inseparable extension of degree $p^m$ of the rational function field $K$. So the rationality of $\mathbb{E}'$ is the property M for one such extension, in case (b) under the same condition. This is only a reformulation. Proposition 7.11.94 gives a sufficient condition for it in terms of good rings of $K$, where M is known.

#### The level criterion in case (A)

In this subsection we use the notation of Section 7.5 for Setting RF, with $u = X$, $y = T$, $L_0 = k[X^{\pm 1}]$, the admissible sequences and box monomials of Definition 7.5.15, the data (D1), the map $\operatorname{ev}$, the expansions $\operatorname{Exp}$, $a_0$ and $\operatorname{Dif}$, the set $S_{\mathrm{rel}}$, and the vectors $b(a)$ of Lemma 7.5.26. To avoid a clash with the slots $X_j$, we write $\mathcal{X} = (u_1, \dots, u_m, T_1, \dots, T_i)$ for the variables of (D1), so that $\operatorname{ev}(\mathcal{X}^{\varepsilon_j}) = X_j$ and $\operatorname{ev}(\mathcal{X}^{\varepsilon_{m+k}}) = Q_k$. For a key polynomial $Q_k$ we write $d_k = \deg_yQ_k$.

**Theorem 7.11.103 (case (A): the level criterion).** Assume that $\Gamma_K$ is not finitely generated. By Proposition 7.5.22, $K$ is in case (A), with an infinite admissible sequence $Q_1, Q_2, \dots$ in $L_0[y]$, and $d_l \to \infty$. Let $C$ be the largest $y$-degree of the coefficients of $D'$ in $k[X][y]$, and let $i$ be a level with $d_i > C$. Divide $g = D'(Q_{i+1})$ by the monic polynomial $Q_{i+1}$: $g = g_0 + g_1Q_{i+1}$ with $\deg_yg_0, \deg_yg_1 < d_{i+1}$. Then there is a toric chart $R = R_i$, given by Proposition 7.5.27 with $n = i$ and $\psi = Q_{i+1}$, with these properties.

1. $R$ is a good ring of $K$ with parameters $(x, t)$, where $t = Q_{i+1}/M_i$, and $k[\zeta]_{(\zeta)} \subseteq R$.
2. With $\rho = (X_1, \dots, X_m, Q_1, \dots, Q_i)$, the module $\Lambda = \Lambda_{D'}$ of Lemma 7.11.97 is $0$ or $x^\delta R$ for some $\delta \in \mathbb{Z}^m$. Each of $g_0/M_i$, $g_1$ and $x^\delta$ is $0$ or a monomial in $x$ times a unit of $R$, and any two of them that are not $0$ are comparable by divisibility in $R$.
3. $J_R(D') = (g_0/M_i + g_1t,\ x^\delta)R$, with $x^\delta$ replaced by $0$ if $\Lambda = 0$.
4. Put $\alpha = \nu(g_0/M_i)$, $\beta = \nu(g_1)$ and $\chi = \nu(x^\delta)$, with the value $\infty$ for $0$. If $\Lambda = 0$, then $J_R(D')$ is principal. Otherwise $J_R(D')$ is principal if and only if $\beta \ge \min(\alpha, \chi)$. If $\beta < \min(\alpha, \chi)$, then $J_R(D') = g_1(\tilde t, x^e)R$ with $e = \delta - b(a(g_1)) \ge 0$ and $e \ne 0$, where $\tilde t = D'(Q_{i+1})/(M_ig_1)$, and $(x, \tilde t)$ is a regular system of parameters of $R$.

In particular, if $\beta_i \ge \min(\alpha_i, \chi_i)$ at one level $i$ with $d_i > C$, where $\alpha_i, \beta_i, \chi_i$ are the numbers $\alpha, \beta, \chi$ at the level $i$, then $\mathbb{E}'$ is rational, and so is the original step (Lemma 7.11.93, part 5).

*Proof.* Degrees. Write $D' = \sum_la_l\partial^\zeta_l$ with $a_l \in k[X][y]$ of $y$-degree at most $C$. The derivations $\partial^\zeta_l$ for $l \ge 1$ preserve $L_0[y]$ and do not raise the $y$-degree, and $\partial^\zeta_0 = \partial_y$ lowers it. So $D'(X_j) = a_j$ has degree at most $C$, and $D'(Q_k)$ has degree at most $d_k + C$. For $k \le i$ this is at most $d_i + C < 2d_i \le d_{i+1}$. Here $d_{i+1} = e_id_i$ with $e_i \ge 2$, since $\gamma_i = \max S(d_i) \notin \Gamma_{i-1}$ by Lemma 7.5.17, part 1. Also $\deg g \le d_{i+1} + C$, so the division gives $\deg g_1 \le C < d_{i+1}$ and $\deg g_0 < d_{i+1}$. All these elements lie in $L_0[y]$, since $Q_{i+1}$ is monic.

The chart. Let $Z$ consist of $X_1, \dots, X_m$, $y$, $Q_1, \dots, Q_i$, and the nonzero elements among $D'(X_j)$, $D'(Q_k)$ for $k \le i$, $g_0$ and $g_1$. Each element of $Z$ has degree less than $d_{i+1}$, so it has an expansion with the sets $\operatorname{Exp}$ and $\operatorname{Dif}$ and the least exponent $a_0$ (Section 7.5, after Proposition 7.5.27). Consider the nonzero quantities $q$ in the list $\mu_j = D'(X_j)/X_j$, $\lambda_k = D'(Q_k)/Q_k$ for $k \le i$, $g_0/M_i$ and $g_1$. For each one let $a(q) \in \mathbb{Z}^{m+i}$ be $a_0$ of the numerator minus the exponent of the denominator. Here $X_j$ has the exponent $\varepsilon_j$, $Q_k$ has $\varepsilon_{m+k}$, $M_i$ has $\exp(M_i)$, and $1$ has $0$. Then $w(a(q)) = \nu(q)$. Let $W$ be the union of $S_{\mathrm{rel}}$, the sets $\operatorname{Dif}(f)$ for $f \in Z$, the vectors $a_0(X_j)$ and $a_0(y)$, and the vectors $a(q) - a(q')$ with $w(a(q) - a(q')) \ge 0$. This set is finite, and $w \ge 0$ on $W$. By Lemma 7.5.17, part 3, $e_i\gamma_i \in S(d_{i+1})$ is not the largest element, so $\nu(Q_{i+1}) = \gamma_{i+1} > e_i\gamma_i$. So $Q_1, \dots, Q_i$ and $\psi = Q_{i+1}$ are data (D1) with $n = i$, and Proposition 7.5.27 gives $R$ with the parameters $(x, t)$, $t = Q_{i+1}/M_i$.

(1) By Proposition 7.5.27, part 2, $R$ is a regular local ring of dimension $m + 1$, essentially of finite type over $k$, with fraction field $K$, dominated by $\nu$, with the regular system of parameters $(x, t)$ and with $\nu(x_1), \dots, \nu(x_m)$ linearly independent over $\mathbb{Q}$. So $R$ is a good ring. By Lemma 7.5.28, each $f \in Z$ is $c\,x^{b(a_0(f))}v$ with $c \in k^\times$ and $v \in R^\times$. For $f = X_j$ and $f = y$, the vector $a_0(f)$ lies in $W$ and has $w(a_0(f)) = \nu(f) > 0$, since $\zeta$ is a positive system (the definition at the start of Section 6.12), so $b(a_0(f)) \ge 0$ by Lemma 7.5.26, part 3, and $f \in R$. So $k[\zeta] \subseteq R$. An element of $k[\zeta]$ outside $(\zeta)$ has the value $0$, so it is not in $\mathfrak{m}_R$, since $R$ is dominated by $\nu$. So it is a unit of $R$, and $k[\zeta]_{(\zeta)} \subseteq R$.

(2) By Proposition 7.5.27, part 3, each $X_j = \operatorname{ev}(\mathcal{X}^{\varepsilon_j})$ and each $Q_k = \operatorname{ev}(\mathcal{X}^{\varepsilon_{m+k}})$ is $x^{b(\varepsilon)}z^{\theta(\varepsilon)}$ with $z^{\theta(\varepsilon)} \in R^\times$. This is condition (ii) of Lemma 7.11.97. Each $x_j = \operatorname{ev}(\mathcal{X}^{\beta_j})$ is a Laurent monomial in $\rho$, which is condition (i). Also $M_i = \operatorname{ev}(\mathcal{X}^{\exp(M_i)})$ is a monomial times a unit. Since $b$ is linear, each $q$ is $c_q\,x^{b(a(q))}$ times a unit of $R$, with $c_q \in k^\times$. Let $q, q'$ be two of these quantities with $\nu(q) \ge \nu(q')$. Then $a(q) - a(q') \in W$, so $b(a(q)) - b(a(q')) \ge 0$ by Lemma 7.5.26, part 3, and $q'$ divides $q$ in $R$. So the nonzero $\mu_j$ and $\lambda_k$ are totally ordered by divisibility. The module $\Lambda$ is generated by the $\mu_j$ and $\lambda_k$, so it is $0$ or generated by one of least value. We write it as $x^\delta R$. Comparability of $g_0/M_i$, $g_1$ and $x^\delta$ also follows.

(3) By Lemma 7.11.97, $J_R(D') = D'(t)R + \Lambda$. Now $D'(t) = D'(Q_{i+1})/M_i - t\,D'(M_i)/M_i$. The box monomial $M_i$ has level $i$, so it is a Laurent monomial in $\rho$, and $D'(M_i)/M_i$ is an integer combination of the $\mu_j$ and $\lambda_k$. So $D'(M_i)/M_i \in \Lambda$. Since $t \in R$, we get $D'(t) \equiv g/M_i \pmod{\Lambda}$, and $g/M_i = g_0/M_i + g_1t$.

(4) Put $P = g_0/M_i$ and $G = g_1$. If $\Lambda = 0$, then $J_R(D') = (P + Gt)R$ is principal. Now let $\Lambda \ne 0$. If $\beta \ge \chi$, then $G \in x^\delta R$ by part 2, so $J_R(D') = (P, x^\delta)R$. This is principal, since $P = 0$ or $P$ and $x^\delta$ are comparable. If $\beta < \chi$ and $\beta \ge \alpha$, then $\alpha < \chi$, so $P \ne 0$, $P$ divides $G$ and $x^\delta$, and $P + Gt = P(1 + (G/P)t) \in PR^\times$, since $t \in \mathfrak{m}_R$. So $J_R(D') = PR$. This covers the case $\beta \ge \min(\alpha, \chi)$.

Let $\beta < \min(\alpha, \chi)$. Then $G \ne 0$. Since $\nu(P) > \nu(G)$ if $P \ne 0$, part 2 and Lemma 7.5.26, part 3, give $P/G = c\,x^{e'}v$ with $e' \ge 0$, $e' \ne 0$, and $v \in R^\times$. So $P/G \in (x)R$. Put $\tilde t = t + P/G$. Then $P + Gt = G\tilde t$, and $\tilde t = g/(M_ig_1) = D'(Q_{i+1})/(M_ig_1)$. Since $\tilde t \equiv t \pmod{(x)R}$, the family $(x, \tilde t)$ is a regular system of parameters of $R$. In the same way $x^\delta/G$ is $x^e$ times a unit, with $e = \delta - b(a(g_1)) \ge 0$ and $e \ne 0$. After we absorb the unit, $J_R(D') = G(\tilde t, x^e)R$. This is principal if and only if $(\tilde t, x^e)R$ is principal, that is, if and only if one of $\tilde t$ and $x^e$ divides the other. The ring $R/\tilde tR$ is regular of dimension $m$ with the regular system of parameters given by the images of $x$. So it is a domain, $x^e \ne 0$ in it, and $\tilde t$ does not divide $x^e$. Since $e \ne 0$, $x^e \in x_jR$ for some $j$. If $x^e$ divided $\tilde t$, then $\tilde t \in x_jR$, and $\mathfrak{m}_R = (x, \tilde t)$ would be generated by the $m$ elements $x_1, \dots, x_m$. This contradicts $\dim R = m + 1$. So $J_R(D')$ is not principal.

The last claim follows from part 4 and Lemma 7.11.93, part 5, applied to $D' \in \ell_K \setminus 0$. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Theorem A9.7, with the referee's fix: the value $\nu(x^\delta)$, first called $d$, has its own name $\chi$, so that it does not clash with the degrees $d_i$. It uses Proposition 7.5.22, which had no check by a second person, and the toric charts of Proposition 7.5.27 and Lemma 7.5.28, which are the charts of Theorem 3.47.2 in case (a). No outside expert has read it.

Lean: in parts, with no named hypothesis. The claim of part 1 that $R$ is a good ring is `Singularity.T3ChartGoodRing.isGoodRing` (tamnd/singularity-lean#986). The claim of part 2 that the nonzero $\mu_j$ and $\lambda_k$ generate a module $0$ or $x^\delta R$ is `Singularity.T3AdaptedChart.span_eq_bot_or_eq_span_monomial` (tamnd/singularity-lean#970). In the chart adapted to $D'$ at a level with $d_i > C$, `Singularity.T3AdaptedChart.exists_adapted_chart_principal` gives $J_R(D') = x^\delta R$ (Section 7.12). The criterion of parts 3 and 4 and the last claim are not in Lean.

Theorem 7.11.103 says that in case (A) the question of principality is a comparison of one element with one monomial. At level $i$ everything except $D'(Q_{i+1})$ becomes monomial. What is left is the two monomials $g_0/M_i$ and $g_1$ against $x^\delta$. A higher level changes $t$ and brings in $Q_{i+2}$, so the criterion is a new condition at each level. The note could not show that it holds at some level. Case (b) is not treated here. Its charts are those of Theorem 3.47.2, part 3, which the author of the note did not read.

**Example 7.11.104 (a non-degenerate test of the level criterion for $m = 2$).** Let $p = 3$ and $m = 2$. Take the valuation $\nu$ on $K = k(X_1, X_2, T)$ that comes from the embedding into a field of generalized power series with $X_1 = s$, $X_2 = s^{\sqrt 2}$ and $T = y = \sum_{i \ge 1}s^{1 - 2^{-i}}$. So $\nu(X_1) = 1$ and $\nu(X_2) = \sqrt 2$. We assume that the completion $\mathbb{G}$ of $K$ is of the analytic regime. Then $\zeta = (T, X_1, X_2)$ is a positive system of $\mathbb{G}$. Let $c'_1 = X_2$ and $c'_2 = X_1^2T + X_2T$. Then Theorem 7.11.103 applies at the level $i = 2$, with $\beta = 1$ and $\alpha = \chi = \sqrt 2 - 5/4$. So $J_{R_2}(D')$ is principal. In the good ring $k[\zeta]_{(\zeta)}$ the log-minor ideal is $X_2(X_1^2T, X_1^2 + X_2)$, which is not principal.

*Proof.* The value group. We have $\nu(T - \sum_{i < n}X_1^{1 - 2^{-i}}) = 1 - 2^{-n}$ for each $n$. So $\Gamma_K$ contains $2^{-n}$ for each $n$, and it is not finitely generated. Since $\nu(X_1)$ and $\nu(X_2)$ are linearly independent over $\mathbb{Q}$, the elements $X_1, X_2$ are algebraically independent. If $T$ were algebraic over $k(X_1, X_2)$, then $\Gamma_K$ would contain $\mathbb{Z} + \mathbb{Z}\sqrt 2$ with finite index, and it would be finitely generated. So $T$ is transcendental, $K$ is a rational function field, and we are in case (a), that is, case (A).

The line. The plain Jacobian has the rows $(0, 0, 1)$ and $(X_1^2 + X_2, 2X_1T, T)$ in the columns $(T, X_1, X_2)$. So $D' = -2X_1T\partial_T + (X_1^2 + X_2)\partial_{X_1}$, which is $X_1T\partial_T + (X_1^2 + X_2)\partial_{X_1}$ in characteristic $3$. It kills $c'_1$, and $D'(c'_2) = 3X_1T(X_1^2 + X_2) = 0$. The largest $y$-degree of a coefficient is $C = 1$.

The key polynomials. Put $Q_1 = y$, with $\nu(Q_1) = 1/2$. Then $M_1 = X_1$, and $Q_2 = y^2 - X_1 = 2X_1^{5/4} + \dots$ has the value $5/4$. Put $M_2 = X_1^2y$, of value $5/2 = e_2\gamma_2$, and $Q_3 = Q_2^2 - M_2$. In $Q_2^2$ the term at $s^{5/2}$ has the coefficient $4$, and $4 - 1 \equiv 0$, so $Q_3$ has the value $21/8$, with the coefficient $8 \equiv 2$. Since $1/2 \notin \Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt 2$, $5/4 \notin \Gamma_1$ and $21/8 \notin \Gamma_2$, Lemma 7.5.17, part 2, shows that each value is the largest element of $S(d_l)$. So $Q_1, Q_2, Q_3$ are admissible, with $d_1 = 1$, $d_2 = 2$, $d_3 = 4$ and $e_1 = e_2 = 2$. The proof of Theorem 7.11.103 at the level $i$ uses only $Q_1, \dots, Q_i$ and $\psi = Q_{i+1}$ as data (D1). Here $i = 2$, $d_2 = 2 > C$, and $\nu(Q_3) = 21/8 > 5/2$.

The division. In characteristic $3$ we have $D'(y) = X_1y$ and $D'(Q_2) = 2X_1Q_2 + X_1^2 + 2X_2$. Then $g = D'(Q_3) = X_1Q_3 + g_0$ with $g_1 = X_1$ and $g_0 = X_2Q_2 + 2X_1^2Q_2 + X_1X_2y + X_1^3y$. So $\beta = 1$. The least term of $g_0$ is $2X_2X_1^{5/4}$, so $\nu(g_0) = \sqrt 2 + 5/4$, and $\alpha = \nu(g_0/M_2) = \sqrt 2 - 5/4$.

The module $\Lambda$. Its generators are $D'(X_1)/X_1 = (X_1^2 + X_2)/X_1$, of value $\sqrt 2 - 1$; $D'(X_2)/X_2 = 0$; $D'(Q_1)/Q_1 = X_1$, of value $1$; and $D'(Q_2)/Q_2$, of value $\nu(X_2) - \nu(Q_2) = \sqrt 2 - 5/4$. So $\chi = \sqrt 2 - 5/4 = \alpha$. Since $\beta = 1 \ge \min(\alpha, \chi)$, part 4 of Theorem 7.11.103 shows that $J_{R_2}(D')$ is principal.

The $\zeta$ frame. The log Jacobian $N = (\vartheta_lc'_i)$ with $\vartheta = (\partial_T, X_1\partial_{X_1}, X_2\partial_{X_2})$ has the rows $(0, 0, X_2)$ and $(X_1^2 + X_2, 2X_1^2T, X_2T)$. Its maximal minors are $-2X_1^2X_2T = X_1^2X_2T$, $-X_2(X_1^2 + X_2)$ and $0$. So $\Delta = X_2(X_1^2T, X_1^2 + X_2)$. The element $X_1^2 + X_2$ is a regular parameter, so it is prime, and it divides neither $X_1$ nor $T$. So it does not divide $X_1^2T$. Also $X_1^2T$ does not divide $X_1^2 + X_2$, since $X_1^2 + X_2 \notin (X_1)$. So $\Delta$ is not principal, by Proposition 7.11.94, part 2, and the chart $R_2$ does real work. $\square$

Status: a claim with a written proof, checked by one referee. From A9, Test 5. The example and the computation modulo $3$ with exact arithmetic are from the referee report VA9. The author of A9 checked by hand the minors, $D'$, $C$, $D'(Q_2)$, the division and the values, and took $\nu(Q_3) = 21/8$ from VA9. We checked these values again on truncations of the series. Nobody checked that the completion of $K$ is of the analytic regime; the example assumes it. No outside expert has read it.

This statement is not in Lean.

In this example $\alpha \ge \chi$. The referee suggests that this is the general case, so that a failure of the criterion needs a small $\beta$. This is a heuristic, not a result.

#### A sufficient condition for (J$_m$)

The first version of note A9 called the conjecture below "the one remaining statement". The referee rejected this, and the note withdrew it. The conjecture is a sufficient condition for (J$_m$). It is stronger in form than (J$_m$), its converse is not proved, and it is unverified even for $m = 1$ and $m = 2$. It may be false while (J$_m$) holds.

**Conjecture 7.11.105 (algebraic log-principalization of polynomial lines).** Let $\mathbb{G}$ be a rational complete field of rational rank $m$ of the analytic regime, let $\zeta$ be a positive system, let $K = k(\zeta)$, and let $c'_1, \dots, c'_m \in k[\zeta]$ be $p$-independent in $\mathbb{G}$. Then there is a good ring $S \supseteq k[\zeta]$ of $K$ whose log-minor ideal $\Delta_S$ (Proposition 7.11.94) is principal. Equivalently, by the argument of the proof of Proposition 7.11.99 read in $S$: for $D \in \ell_K \setminus 0$, either $t \notin E_0$ and $D/D(t)$ is log-adapted in $S$, or some $x_j \notin E_0$ has $(x_j/D(x_j))D$ log-adapted in $S$.

Status: an open conjecture. From A9, Conjecture A9.C$_m$.

The conjecture for all such data implies (J$_m$), and so (UP$_m$). Let $(\mathbb{G}, \mathbb{E}')$ be a step as in Theorem 7.11.5, part 2. The conjecture gives $S$. Proposition 7.11.94 shows that $J_S(D)$ is principal for $D \in \ell_K \setminus 0$, and Lemma 7.11.93, part 5, shows that $J$ is principal for $(\ell', \omega)$. This is part 2 of Theorem 7.11.5, so part 1 holds, and this is (J$_m$) (Conjecture 7.10.37). Then Theorem 7.10.35 makes each smaller field of a step of index $p$ rational, which is (D$_m$), and Proposition 7.10.33 gives (UP$_m$). The referee checked this chain. The converse is not proved. (J$_m$) gives a positive system of $\mathbb{G}$, that is, a formal chart, while the conjecture asks for a good ring of $K = k(\zeta)$. So the conjecture is stronger in form than (J$_m$).

There is no evidence for the conjecture yet, even where (UP$_m$) is known. For $m = 1$, Proposition 7.11.15 gives (J$_1$) under (G1) to (G4) and the quoted statements of Giraud, and only with a formal chart. Nobody has checked whether the rings $R_n$ of Lemma 7.7.6 used there are good rings of $K$. So the case $m = 1$ of the conjecture is not established, even under (G1) to (G4). For $m = 2$, Corollary 7.7.21 gives (UP$_2$), with the status given there. Then $\mathbb{E}'$ is rational, and Proposition 7.11.102 gives a good ring of $E_0$, in case (b) under Theorem 3.47.2, part 3. This is a good ring of $E_0$, not of $K$, and it does not give the case $m = 2$ of the conjecture. That case stays open, and so does (J$_2$): by Corollary 7.11.2, part 4, (J$_2$) is equivalent to a positive answer to Problem 7.10.63. So the conjecture may be false.

In case (b) there is no partial result. Case (b) cannot occur for $m = 1$: there $\Gamma$ would be isomorphic to $\mathbb{Z}$, and a complete discretely valued field of characteristic $p$ with the residue field $k$ is a field $k((\pi))$, whose $p$-degree is $p$ and not $p^2$. The referee thinks that case (b) can occur for $m \ge 2$, but did not prove it. In case (A) the conjecture holds for given data if $\beta_i \ge \min(\alpha_i, \chi_i)$ at one level $i$ with $d_i > C$ (Theorem 7.11.103, with $R_i \supseteq k[\zeta]$). Otherwise Theorem 7.11.103 leaves the residual form $J = g_1(\tilde t, x^e)$, and the conjecture would need further charts of $R_i$ that resolve it. Nothing in the note shows that such charts exist.

### What remains

The section does not prove (UP$_m$) for any $m \ge 3$. Each route of the section ends at an open statement. We list them, with the result that links each one to (UP$_m$).

- *Straightening for polynomial lines.* Conjecture 7.11.19 for the lines given by polynomials in one chart gives (J$_m$) by Theorem 7.11.5, and then (UP$_m$) by Theorem 7.10.35 and Proposition 7.10.33. Conjecture 7.11.105 is a sufficient condition of the same kind, stronger in form than (J$_m$). The open case is the log-nilpotent one of Remark 7.11.20.
- *Rank raising.* Conjecture 7.11.41 gives $c \in \mathcal{G}(\mathbb{F})$ for each element $g^p + h^pz^au$, by Theorem 7.11.35. Proposition 7.11.39, part 5, names the two ways an adapted chain can fail to end. Conjecture 7.11.40 is the case of order one, and Conjecture 7.11.26 is the form that a resolution theorem would have to give.
- *Ties.* By Corollary 7.11.72, with (UP$_{m-1}$), (UP$_m$) is the conjunction of (T$_m$) and (UP) for the cases (β) and (b). The statement (T$_m$) is Conjecture 7.11.65. Conjecture 7.11.88 says that, in one test field of rational rank $2$, one element has a tie in every one-spectator splitting. So in that field a change of splitting does not remove all ties.
- *Case (β).* Conjecture 7.11.56 says that case (β) is empty, by Proposition 7.11.68.
- *Case (b).* Conjecture 7.11.71, the statement (B$_m$), gives (UP) in case (b) by Theorem 7.11.70.

Questions 7.11.79 and 7.11.89 are smaller open questions on the fields of Section 6.31 and on the test field of Proposition 7.11.84. The status line of each conjecture says what evidence there is.

### Exercises

1. In Lemma 7.11.24, case 2, take $a_0 = 1$ and $\lambda = 1$. Show that $\Psi = 1$ and that $c = (g + h\bar w^{\bar b})^p + h^pw'_0\bar w^{p\bar b}$. Hint: here $\Phi(Y) = 1 + Y$ and $\mu = 1$.
2. Let $m = 1$. Show that each regular local ring of dimension $2$ of $L$, essentially of finite type over $k$, with fraction field $L$ and dominated by $\nu$, is a good ring. Hint: Definition 7.5.32 asks for one parameter with a nonzero value, and the values of the parameters are positive.
3. In Example 7.7.28 with the matrix $C$ of Proposition 7.11.25, compute $a'' = C^{\mathsf T}a$ for $a = (0, 1, 1)$ and for $a = (0, 1, p - 1)$. Decide which case of Proposition 7.11.25 applies in each. Hint: $C^{\mathsf T}a = (a_1, a_0, a_1 + a_2)$.
4. Let $w$ be a positive dense system and let $b = e_0$. Show that Lemma 7.11.30, part 2, with $e = 1$ gives $\tilde w_0 = w_0U$ and $\tilde w^b = w^bU$.
5. Show that each index of a positive system is free when $m = 1$, and that for $\zeta = (T, X)$ the index $T$ is always free. Hint: the $X$-values of a system are independent.
6. In Proposition 7.11.39, part 4, let $\sigma_0 = 1$, $C_c = 3$ and $\delta = 1/2$. Give the bound on the number of restarts. Hint: $(C_c - \sigma_0)/\delta = 4$.

### What this section does not prove

- It does not prove (UP$_m$) for any $m \ge 3$. It does not prove (UP) for any field of the open class that Chapter 6 did not already settle. It does not prove Target T3 in the case $d = m + 1$ for $m \ge 3$.
- It does not prove any of the Conjectures 7.11.19, 7.11.26, 7.11.40, 7.11.41, 7.11.56, 7.11.65, 7.11.71, 7.11.88 and 7.11.105, and it does not answer Questions 7.11.79 and 7.11.89. It does not prove any of the conjectures of Section 7.10, and it does not solve any of the Problems 7.10.60 to 7.10.70.
- It does not prove the first form of the conjecture of A3. Proposition 7.11.58 shows that this form is false.
- It does not settle (UP) for the fields $\mathbb{F}\langle Y\rangle$ of Section 6.31 (Problem 6.31.17). Proposition 7.11.75 shows only that the mixed tie $t + Y$ is a member of a system.
- It does not prove any tie good that was not good before. Theorem 7.11.90 is a common frame for known criteria.
- It does not prove Proposition 7.11.25 in the configuration left open after Corollary 7.11.37. The first proof of that case had a gap.
- It does not check the quoted results of [HP19b], [HP19a], [CP09], [CP19] and [CJS20] line by line. No proof of a new result of this section depends on [HP19b], [HP19a], [CP09] or [Cut15].

### Status

- Definitions 7.11.9, 7.11.28, 7.11.42, 7.11.59, 7.11.69 and 7.11.80 are definitions.
- Conjectures 7.11.19, 7.11.26, 7.11.40, 7.11.41, 7.11.56, 7.11.65, 7.11.71, 7.11.88 and 7.11.105 are open. Questions 7.11.79 and 7.11.89 are open.
- Remark 7.11.20 is heuristic. It records a gap.
- Examples 7.11.18, 7.11.78 and 7.11.104 are computations with written proofs, checked by one referee.
- Theorem 7.11.27 was checked by two referees. Each other statement with a proof is a claim with a written proof, checked by one referee. Where the referee asked for a fix, the fix is applied, and the status line says so.
- The written proof of Lemma 7.11.44 completes the outline of the referee, and it had no second check.
- The status line of a statement names its dependence on the readings (G1) to (G4), on Theorem 3.47.2, on Theorem 3.48.7 or on Section 3.50, when there is one. Example 7.11.104 assumes that a completion is of the analytic regime, and its status line says that nobody has checked this.
- No outside expert has read this section. Later Lean work, box D9 of tamnd/singularity-lean#673, proves Propositions 7.11.3 and 7.11.4, Theorem 7.11.5 without statement 1 itself, and parts of Lemmas 7.11.6 and 7.11.8 (tamnd/singularity-lean#855, tamnd/singularity-lean#883, tamnd/singularity-lean#894, tamnd/singularity-lean#904, tamnd/singularity-lean#909). No named hypothesis is used. Statement 1 of Theorem 7.11.5 is (J$_m$), and it is not in Lean. Box D7 of tamnd/singularity-lean#673 (tamnd/singularity-lean#970) and gap G1 (tamnd/singularity-lean#986) prove parts 1 and 2 of Theorem 7.11.103 in the forms that its Lean line gives. No other statement of this section is in Lean.

### Notes and references

The research notes A1 to A9 and their referee reports VA1 to VA9 are the sources of this section. The note A10 has no referee report, and the section does not use it. The note A6 checked Proposition A2.8 again, and its review confirmed only some cases of Result A2.5. The setting is that of Sections 6.11, 6.12, 6.16, 7.6 and 7.10. The descent route continues Section 7.10, Part 4. The hypersurface route uses the language of [HP19a] and [HP19b] and the normal forms of Section 7.7. The norm route continues Sections 6.22, 6.23 and 7.10, Part 5. The split by value group and the tie elements continue Sections 6.16, 6.20, 6.26 and 6.29 to 6.32. Proposition 7.11.75 corrects a remark after Corollary 6.31.13, with the argument of Proposition 6.20.17, part 3. Local monomialization can fail in positive characteristic [Cut15]. We cite this for context only.

- [HP19b] H. Hauser and S. Perlega, Characterizing the increase of the residual order under blowup in positive characteristic, Publ. RIMS 55 (2019), 835-857, arXiv 1906.09593. Used: for the comparison after Propositions 7.11.22 and 7.11.23. No proof here depends on it.
- [HP19a] H. Hauser and S. Perlega, Cycles of singularities appearing in the resolution problem in positive characteristic, J. Algebraic Geom. 28 (2019), 391-403, arXiv 1802.05010. Used: Section 2, for the comparison after Proposition 7.11.23. No proof here depends on it.
- [Cut15] S. D. Cutkosky, Counterexamples to local monomialization in positive characteristic, Math. Ann. 362 (2015), 321-334, arXiv 1404.7459. Used: for context in these notes. No proof here depends on it.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Cited after Conjecture 7.11.26 as a possible source for $m = 2$. We did not read it for this section.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Theorem 1.1, through Theorem 3.48.7, after Conjecture 7.11.40.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: Corollary 0.4, through Theorem 3.48.7, after Conjecture 7.11.40.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and the defect, through (F1), in Lemma 7.11.29.
