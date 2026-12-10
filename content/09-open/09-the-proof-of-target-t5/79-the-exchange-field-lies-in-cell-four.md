---
title: "The field of Theorem 9.71.8 lies in cell 4: (TERM) and (SLE_w) fail"
nodes: []
sources: [Kap42, Te, BGR, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The field of Theorem 9.71.8 lies in cell 4: (TERM) and (SLE$_w$) fail

Section 9.71 builds the field $F_{ex} = K_0(t_1, t_2)$. It is a field of the data of T5-R with $\tau = 1$. On it exchange fails, (C) fails, and FIN fails at both bases. Section 9.71 leaves two questions open: does $F_{ex}$ lie in cell 3 or in cell 4, and does M($F_{ex}$) hold? This section answers the first question. The field $F_{ex}$ lies in cell 4. The second question stays open in this section. Section 9.92 answers it for $m = 2$: M($F_{ex}$) holds (Theorem 9.92.5).

The main tool is a dichotomy of closures (Theorem 9.79.1). Let $u$ be algebraic over $F_{ex}$. Either $u$ is algebraic over $E = k(x, t_1)$, or the closure $\operatorname{cl}(u)$ is all of $\operatorname{cl}(t_2)$. The proof is the theorem "two against one" of Section 9.8 (Theorem 9.8.4), applied to $t_1$ and $u$ with the witness $t_2$. With this dichotomy, a henselian good pair of $F_{ex}^h$ has nowhere to go (Theorem 9.79.2). If its first entry is algebraic over $E$, the infinite algebraic gap of $E$ in $F^h$ (Theorem 9.71.8, part 5) gives a contradiction. If not, the closure of the first entry contains everything, a good element in a closure is dense (Lemma 9.66.3), and then (C) holds, which is false.

This has strong consequences. The statement (TERM) of Definition 9.24.17, part 2, asks for a henselian good pair at each datum of T5-R in cell 3 or cell 4 with $\lambda_1 < \infty$. The field $F_{ex}$ is such a datum, and it has no henselian good pair. So (TERM) is false, for every prime $p$ (Corollary 9.79.5). For the same reason $F_{ex}$ has no exchange pair, and (SLE$_w$) of Definition 9.24.17, part 6, is false (Corollary 9.79.6). The Lean propositions `AlgebraicTypeTermination p`, `AlgebraicTypeTerminationCellFour p` and `SecondLevelExchange p` are false too, and the Lean bundles of open hypotheses of Target T5 that contain them cannot be filled (Remark 9.79.7). The parts of these statements on $\tau = 2$, and the parts restricted to the class (O), are not refuted. Definition 9.79.8 names them, and Proposition 9.79.9 states what they give.

The rest of the section studies M($F_{ex}$). Part D shows that the tower $F(r_n)$ of Section 9.71 gives nothing new: M($F(r_n)$) holds if and only if M($F$) holds (Corollary 9.79.15). Part E treats the oblique route of Remark 9.71.17. The field $E' = k(x_2, \dots, x_m, t_1, t_2)$ always has M (Proposition 9.79.17). But under an explicit condition, a certain derivative $\mathfrak d$ is not zero, and then $x_1$ lies in the closure of the algebraic closure of $E'$ (Theorem 9.79.20). So $x_1$ is not good over $E'$, and no datum of Theorem 9.4.6 exists over $E'$. The same holds for all monomial changes of $x$ under a generic condition (Corollary 9.79.24). Part F lists what is left of M($F_{ex}$).

### Setting

We use Setting 9.71.6 and the notation of Theorem 9.71.8 and of Step 8 of its proof. So $m \ge 2$, $k$ is algebraically closed of characteristic $p$, $\Gamma = \bigoplus_i \mathbb Z\gamma_i$ with $\mathbb Q$-independent real $\gamma_i$, $x_i = t^{\gamma_i}$, $K_0 = k(x)$, and the big field is $\mathbb{M} = k((t^{\mathbb Q\Gamma}))$. All closures, henselizations and algebraic closures are taken in $\mathbb{M}$. We write $F = F_{ex} = K_0(t_1, t_2)$, $E = K_0(t_1)$, $U = K_0(t_2)$, $h(\cdot)$ for the henselization, $N(E) = h(E)$, and $A(E)$ for the relative algebraic closure of $E$ in $F^h$. The closures $\operatorname{cl}(S)$ and the fields $L_u$ are those of Definition 9.8.1. An element $v$ is *good* over a field $B$ if it is dense over $B$ or of transcendental type over $B$ (Section 9.4). A *henselian good pair* is a pair as in Definition 9.24.17, part 1.

We write $z = x_1^{\varsigma}$ with $\varsigma = \pm 1$, so $\zeta = \nu(z) > 0$ and $\nu(x_1) = \gamma_1 = \varsigma\zeta$. Let $\operatorname{pr}_1 : \Gamma \to \mathbb Z$ be the $\gamma_1$-coordinate.

We use these facts from Section 9.71.

- (F1) $t_2 \notin \operatorname{cl}(t_1)$ (Theorem 9.71.8, part 3).
- (F2) $F \subseteq \operatorname{cl}(t_2)$, $t_1 \notin \operatorname{cl}(\emptyset)$ and $\tau(F) = 1$ (Theorem 9.71.8, part 6).
- (F3) $K^{(n)} \subseteq F^h$ for each $n$, and $[A(E) : h(E)] = \infty$ (Theorem 9.71.8, part 5).
- (F4) Condition (C) fails for $F$ (Theorem 9.71.9, part 4). Also $t_1$ is transcendental over $L_{t_2}$.
- (F5) $x, t_1, t_2$ are data of T5-R with $\lambda_1 = \zeta < \infty$ (Theorem 9.71.8, part 4).
- (F6) The type of $t_2$ over $E$ is algebraic (Corollary 9.71.11, part 1).

From Step 8 of the proof of Theorem 9.71.8 we use the polynomials $A^{(j,n)} = A_{j+1} \circ \dots \circ A_n$, $S_{n,j}$ and $R_n = \sum_{j=1}^n m_{j-1}S_{n,j}$, the additive polynomial $D_n = \sum_{j=1}^n m_{j-1}A^{(j,n)}$, its linear coefficient $e_n = \sum_{j=1}^n m_{j-1}(-z)^{n-j}$, and the elements $v_n$, $r_n = s_n + v_n \in A(U)$ and $b_n = S_{n,0}(r_n) \in A(U)$. The polynomials $S_{n,j}$ and $R_n$ are monic, with coefficients in $K_0$ that are polynomials over $\mathbb Z$ in $z$, the $c_j$ and the $m_j$. We have $S_{n,n} = X$, $S_{n,j-1} = A_j(S_{n,j}) + c_j$, $R_n(r_n) = t_2$, $R_n(r_n + X) = t_2 + D_n(X)$ and $S_{n,0}(r_n + X) = b_n + A^{(0,n)}(X)$. Also $\nu(e_n) = \nu(m_{n-1}) < \rho < \zeta/4$, $\nu(v_n) = \theta_n + \sigma_{n+1} > \kappa_n$, and
$$\beta_n := \nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}.$$
If $\nu(v) > \kappa_i$, then $\nu(A_i(v)) = \zeta + \nu(v)$. Finally $\nu(t_2) = \sigma_1$, because $\nu(t_2 - s_1) = \rho_1 = \theta_1 + \sigma_2 > \kappa_1 > \sigma_1 = \nu(s_1)$.

### Part A. Closures and cell 4

**Theorem 9.79.1 (the dichotomy of closures).** Let the data be data of Target T5 in a big field $\mathbb{M}$, with $F \subseteq \operatorname{cl}(t_2)$ and $t_2 \notin \operatorname{cl}(t_1)$. For example, let $F = F_{ex}$. Let $u \in \mathbb{M}$ be algebraic over $F$.

1. If $u \in E^{ac}$, then $\operatorname{cl}(u) \subseteq \operatorname{cl}(t_1)$.
2. If $u \notin E^{ac}$, then $\operatorname{cl}(u) = \operatorname{cl}(t_2)$, and $F^h \subseteq F^{ac} \subseteq \operatorname{cl}(u)$.

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found it correct.

Lean: part 1 is `Singularity.T5ExchangeCellFour.memClosure_of_isAlgebraic_base` (tamnd/singularity-lean#1159). Part 2 is `Singularity.T5ExchangeCellFour.memClosure_of_transcendental`, with Theorem 9.8.4 as the hypothesis `Singularity.T5HenselDescent.TwoAgainstOne` (tamnd/singularity-lean#1159). The Lean form of part 2 takes $u \in F^h$, and it proves $F^h \subseteq \operatorname{cl}(u)$. Part 2 for $u$ outside $F^h$ and the equality $\operatorname{cl}(u) = \operatorname{cl}(t_2)$ are not in Lean.

*Proof.* (1) $K_0(u)^{ac} \subseteq E^{ac}$, so $\operatorname{cl}(u) \subseteq \operatorname{cl}(t_1)$ by Definition 9.8.1.

(2) The field $\operatorname{cl}(t_2)$ is algebraically closed and contains $F$ (Lemma 9.8.2, part 1). So it contains $u$, and $\operatorname{cl}(u) \subseteq \operatorname{cl}(\{t_2, u\}) = \operatorname{cl}(t_2)$ by Lemma 9.8.2, part 1. Next, $u$ is transcendental over $E$, and $\operatorname{trdeg}_kF^{ac} = m + 2$. So $\operatorname{trdeg}_kK_0(t_1, u) = m + 2$, and $t_2$ is algebraic over $K_0(t_1, u)$. Both $t_1$ and $u$ lie in $\operatorname{cl}(t_2)$. By Theorem 9.8.4, with $s_1 = t_1$ and $s_2 = u$, we have $t_1 \in \operatorname{cl}(u)$ or $u \in \operatorname{cl}(t_1)$. If $u \in \operatorname{cl}(t_1)$, then $K_0(t_1, u) \subseteq \operatorname{cl}(t_1)$. This field is algebraically closed, so $t_2 \in \operatorname{cl}(t_1)$, against the hypothesis. So $t_1 \in \operatorname{cl}(u)$. Then $K_0(t_1, u) \subseteq \operatorname{cl}(u)$, so $t_2 \in \operatorname{cl}(u)$, and $\operatorname{cl}(t_2) \subseteq \operatorname{cl}(u)$ by Lemma 9.8.2, part 1. Hence $\operatorname{cl}(u) = \operatorname{cl}(t_2)$. It is algebraically closed and contains $F$, so it contains $F^{ac}$ and $F^h$. $\square$

Proposition 9.71.13, part 4, gives $\operatorname{cl}(v) = \operatorname{cl}(t_2)$ for an element $v$ that is good over a base. Theorem 9.79.1 needs no goodness.

**Theorem 9.79.2 (no henselian good pair).** Let the data be data of T5-R in a big field $\mathbb{M}$, and assume:

- (i) $F \subseteq \operatorname{cl}(t_2)$;
- (ii) $t_2 \notin \operatorname{cl}(t_1)$;
- (iii) condition (C) fails for $F$;
- (iv) $[A(E) : h(E)] = \infty$.

Then $F^h$ has no henselian good pair. All four hypotheses hold for $F_{ex}$, by (F1) to (F4).

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found it correct. Corollary 9.94.10 shows that the theorem holds with the hypotheses (i) and (iii) only.

Lean: `Singularity.T5ExchangeFailure.not_isHenselianGoodPair` and `Singularity.T5ExchangeFailure.not_exists_isHenselianGoodPair` (tamnd/singularity-lean#1154). The Lean form takes (i) to (iv), with $\lambda_1 < \infty$, as the predicate `Singularity.T5ExchangeFailure.IsExchangeFailureField`. It states (iii) with the Lean form of (C) at each $t \in \Omega$ (`Singularity.T4ClosureForm.IsCompleteOverFirstLevelIn`), and (iv) as `Singularity.T5ExchangeFailure.IsAlgebraicPartInfinite`. It uses two hypotheses: Theorem 9.8.4 as `Singularity.T5HenselDescent.TwoAgainstOne`, and Theorem 9.4.10, part A4, as `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`. The named statement `Singularity.T5ExchangeFailure.ExchangeFailureFieldExists` states that a field with (F1) to (F4) exists. The construction of $F_{ex}$ is in Lean in part, in a field of Hahn series (Section 9.71): `Singularity.T5ExchangeFailureHahn.exchangeFailureFieldExists_of_leaves` proves `ExchangeFailureFieldExists` from four named statements, `CriterionPartThree` (Theorem 9.11.3, part 3), `AlgebraicPartSeparable` (Theorem 9.16.2, part 1), `AlgebraicPartLinearDisjoint` (Theorem 9.16.2, part 3, the first claim) and `SecondLevelTowerDegree` (Theorem 9.71.9, part 2), which are not proved (tamnd/singularity-lean#1203). The Lean line of Theorem 9.71.8 gives the steps.

*Proof.* Let $(t'_1, t'_2)$ be a henselian good pair of $F^h$. So $t'_1, t'_2 \in F^h$, $t'_2$ is transcendental over $B = K_0(t'_1)$, $F^h = h(B(t'_2))$, and $t'_2$ is good over $B$ (Lemma 9.24.15). First, $t'_1$ is transcendental over $K_0$. Otherwise $F^h$ is algebraic over $K_0(t'_2)$, and $\operatorname{trdeg}_kF^h \le m + 1 < m + 2$.

Case 1: $t'_1 \in E^{ac}$. Then $B \subseteq E^{ac}$, and both $B$ and $E$ have the transcendence degree $m + 1$ over $k$. So $B^{ac} = E^{ac}$ and $\operatorname{cl}(t'_1) = \operatorname{cl}(t_1)$.

- (1a) Let $t'_2$ be dense over $B$. Then $\operatorname{dist}(t'_2, B^{ac}) = \infty$, so $t'_2 \in \operatorname{cl}(t_1)$ (Lemma 9.8.2, part 3). So $K_0(t'_1, t'_2) \subseteq \operatorname{cl}(t_1)$. The field $F^h$ is algebraic over $K_0(t'_1, t'_2)$, and $\operatorname{cl}(t_1)$ is algebraically closed. So $t_2 \in F^h \subseteq \operatorname{cl}(t_1)$, against (ii).
- (1b) Let $t'_2$ be of transcendental type over $B$ and not dense. Apply Theorem 9.4.10 with $H = F^h$, the base $B$ and $\eta = t'_2$. The field $L = h_H(B(t'_2))$ of that theorem is $F^h$. So part A, item 4, says that $h(B)$ is relatively algebraically closed in $F^h$. Each element of $A(E)$ lies in $F^h$ and is algebraic over $E$, so over $B$. So $h(E) \subseteq A(E) \subseteq h(B)$. Also $B \subseteq E(t'_1)$, and the field $h(E)(t'_1)$ is finite over the henselian field $h(E)$, so it is henselian. It contains $E(t'_1)$, so $h(B) \subseteq h(E)(t'_1)$. Hence
$$[A(E) : h(E)] \le [h(E)(t'_1) : h(E)] \le [E(t'_1) : E] < \infty,$$
against (iv).

Case 2: $t'_1 \notin E^{ac}$. Theorem 9.79.1, part 2, gives $\operatorname{cl}(t'_1) = \operatorname{cl}(t_2) \supseteq F^h$, so $t'_2 \in \operatorname{cl}(t'_1)$. Since $t'_2$ is good over $K_0(t'_1)$, Lemma 9.66.3 gives $t'_2 \in L_{t'_1}$. The field $L_{t'_1}$ is complete of rank one, so it is henselian. It contains $K_0(t'_1, t'_2)$, so it contains $F^h \supseteq F$. Also $t'_1 \notin \operatorname{cl}(\emptyset)$: otherwise $\operatorname{cl}(t'_1) = \operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(t_1)$, and then $t_2 \in \operatorname{cl}(t_1)$. And $t'_1 \in F^h \subseteq \hat F$. So $F$ is algebraic over $L_u$ with $u = t'_1 \in \hat F \setminus \operatorname{cl}(\emptyset)$, and (C) holds by Corollary 9.10.10, part 1. This contradicts (iii).

So no henselian good pair exists. $\square$

Case 2 covers both kinds of goodness at once. Without Lemma 9.66.3 one argues as follows. If $t'_2$ is of transcendental type with $\lambda = \operatorname{dist}(t'_2, B) < \infty$, then Lemma 9.6.1, part 1, in $\mathbb{M}$ gives $\operatorname{dist}(t'_2, B^{ac}) \le \lambda$, against $t'_2 \in \operatorname{cl}(t'_1)$. If $t'_2$ is dense, then $t'_2 \in L_{t'_1}$ directly. Case 1 is where the algebraic gap (iv) enters.

**Corollary 9.79.3 (the field lies in cell 4).** The field $F_{ex}$ lies in cell 4. More exactly, no good pair generates $F_{ex}$, and $F_{ex}^h$ has no henselian good pair.

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found it correct and gave the second proof of Remark 9.79.4.

Lean: for a field with (F1) to (F4) (`Singularity.T5ExchangeFailure.IsExchangeFailureField`), `Singularity.T5ExchangeFailure.not_isGeneratingGoodPair` proves that no good pair generates the field, and `Singularity.T5ExchangeFailure.isCellFour` proves that the field lies in cell 4 (tamnd/singularity-lean#1154). Both use the hypotheses `Singularity.T5HenselDescent.TwoAgainstOne` and `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, as in Theorem 9.79.2. The construction of $F_{ex}$ is not in Lean.

*Proof.* Let $(u, v)$ be a good pair that generates $F$. So $u, v \in F$, $F = k(x, u, v)$, and $v$ is transcendental and good over $k(x, u)$. Then $h(k(x, u, v)) = F^h$, and $v$ is good over $h(k(x, u))$ by Lemma 9.24.15. So $(u, v)$ is a henselian good pair of $F^h$. This contradicts Theorem 9.79.2. So no good pair generates $F$, and $F$ lies in cell 4 by Proposition 9.20.6. $\square$

This decides the alternative "cell 3 or cell 4" of Corollary 9.71.11, part 1. It also answers the sentence after Proposition 9.71.13: no element $u$ with the properties of that proposition exists. Cell 4 does not decide M. Cell 3 gives M (Corollary 3.59.11), but cell 4 is compatible with both answers.

**Remark 9.79.4 (a second proof).** The results of Section 9.71 with Theorem 9.79.1 give a second proof, and a slightly stronger statement. There is no field $B$ with $K_0 \subseteq B \subseteq F_{ex}$ and $\operatorname{trdeg}_kB = m + 1$, together with an element $v \in F^h$ that is transcendental over $B$, dense or of transcendental type over $B$, and with $F \subseteq h(B(v))$. Indeed, let $(B, v)$ be such a pair. By Proposition 9.71.13, part 3, $B$ is not algebraic over $E$. So some $u \in B$ lies outside $E^{ac}$. By Theorem 9.79.1, part 2, $t_2 \in \operatorname{cl}(u) \subseteq \operatorname{cl}(B)$. This contradicts Proposition 9.71.13, part 4. For $B = K_0(u)$ with a good pair $(u, v)$ that generates $F$, this is Corollary 9.79.3 again.

Status: a remark of this project. The case $B = K_0(u)$ is the second proof in the referee report on the core part of the mfex research notes. The extension to every $B$ of Proposition 9.71.13 uses the same two steps.

This statement is not in Lean.

### Part B. (TERM) and (SLE$_w$) fail

**Corollary 9.79.5 ((TERM) fails).**

1. The data of $F_{ex}$ satisfy the hypothesis of (TERM) (Definition 9.24.17, part 2), and its conclusion fails. So (TERM) is false. It is false for every prime $p$, because Setting 9.71.6 works for every $p$. So (TERM)$_{\tau=1}$ of Definition 9.74.1, part 1, is false too.
2. The field $F_{ex}$ has $\tau = 1$. So it says nothing about (TERM) on the data of T5-R with $\tau = 2$.
3. The instance of (TERM)$_{(\mathrm O),\tau=1}$ (Definition 9.74.1, part 2) at $F_{ex}$ is equivalent to M($F_{ex}$).

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found it correct. For $m = 2$ the instance of part 3 holds, since M($F_{ex}$) holds (Theorem 9.92.5 and Corollary 9.92.7, part 6). It holds for every $m \ge 2$ by Corollary 9.96.22, part 3. We use its repair R1: part 2 states that the part of (TERM) on $\tau = 2$ is not refuted.

Lean: part 1 is `Singularity.T5ExchangeFailure.not_algebraicTypeTermination` and `Singularity.T5ExchangeFailure.not_algebraicTypeTerminationCellFour` (tamnd/singularity-lean#1154). They use three hypotheses: the construction of $F_{ex}$ as `Singularity.T5ExchangeFailure.ExchangeFailureFieldExists`, `Singularity.T5HenselDescent.TwoAgainstOne` and `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`. The first two are proved in Lean (`Singularity.T5ExchangeFailureHahn.exchangeFailureFieldExists_holds` and `Singularity.T5TwoAgainstOne.twoAgainstOne_holds`), and `Singularity.T5Unconditional.ExchangeFailure.not_algebraicTypeTermination` and `Singularity.T5Unconditional.ExchangeFailure.not_algebraicTypeTerminationCellFour` state part 1 with them removed (tamnd/singularity-lean#1280). These still take `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, which is Theorem 9.4.10, part A4, as a hypothesis. So (TERM) is refuted on paper, and in Lean only under this one named hypothesis (see the Lean line of Remark 9.79.7). The claim of part 1 on (TERM)$_{\tau=1}$ is not stated separately in Lean. The claim $\tau(F_{ex}) = 1$ of part 2 is `Singularity.T5ExchangeFailure.hasTauOne` (tamnd/singularity-lean#1154). Part 3 is `Singularity.T5ExchangeCellFour.terminationInstance_iff_hasPropertyM`, with `Singularity.T5HenselDescent.TwoAgainstOne` and `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, and `Singularity.T5ExchangeCellFour.hasPropertyM_of_terminationClassOTauOne` gives M($F_{ex}$) from `Singularity.T5ClassO.AlgebraicTypeTerminationClassOTauOne` (tamnd/singularity-lean#1159). The Lean forms of parts 2 and 3 are for a field with (F1) to (F4) (`Singularity.T5ExchangeFailure.IsExchangeFailureField`).

*Proof.* (1) By (F5), the data are data of T5-R with $\lambda_1 = \zeta < \infty$. By (F6), the type of $t_2$ over $E$ is algebraic, so it is algebraic over $N_1$ (Proposition 9.24.18, part 1). So the hypothesis of (TERM) holds. Its conclusion asks for a henselian good pair of $N_2 = F^h$, and there is none (Theorem 9.79.2). In Setting 9.71.6, (b) asks only that $q_1 \ge 16$ is a power of $p$. Since $\tau(F_{ex}) = 1$, the same field refutes (TERM)$_{\tau=1}$.

(2) This is clear.

(3) The instance says: if $F_{ex}$ lies in (O), then (TERM) holds at $F_{ex}$. By part 1, (TERM) fails at $F_{ex}$. So the instance says that $F_{ex}$ is not in (O). By Corollary 9.71.11, part 3, this is M($F_{ex}$). $\square$

**Corollary 9.79.6 ((SLE$_w$) fails).** The field $F_{ex}$ has no exchange pair (Definition 9.4.19). The hypothesis of (SLE$_w$) (Definition 9.24.17, part 6) holds at $F_{ex}$. So (SLE$_w$) is false, for every prime $p$. Each statement that asks for an exchange pair at $F_{ex}$ is false, whatever the answer to M($F_{ex}$) is. Corollary 9.4.23, which derives M from an exchange pair, is not affected.

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found it correct.

Lean: `Singularity.T5ExchangeCellFour.not_isExchangePair` (tamnd/singularity-lean#1159), for a field with (F1) to (F4) (`Singularity.T5ExchangeFailure.IsExchangeFailureField`), with the hypotheses `Singularity.T5HenselDescent.TwoAgainstOne` and `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`. The claim that (SLE$_w$) is false is `Singularity.T5ExchangeFailure.not_secondLevelExchange` (tamnd/singularity-lean#1154), with these two hypotheses and `Singularity.T5ExchangeFailure.ExchangeFailureFieldExists`. With the proved statements removed, these are `Singularity.T5Unconditional.ExchangeCellFour.not_isExchangePair` and `Singularity.T5Unconditional.ExchangeFailure.not_secondLevelExchange` (tamnd/singularity-lean#1280). Each still takes `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, which is Theorem 9.4.10, part A4. So (SLE$_w$) is refuted on paper, and in Lean only under this one named hypothesis.

*Proof.* Let $(u, v)$ be an exchange pair, with $u \in F$ and $v \in F^h$. Put $K = k(x, u, v)$. By condition 2 of Definition 9.4.19, $F \subseteq h(K) \subseteq F^h$. The field $h(K)$ is henselian and contains $F$, so $h(K) = F^h$ by the minimality of the henselization [EP]. In case (a) of condition 3, $v$ is transcendental and good over $k(x, u)$, so $(u, v)$ is a henselian good pair. In case (b), $u - v$ is transcendental and good over $k(x, v)$. Since $k(x, v, u - v) = K$, the pair $(v, u - v)$ is a henselian good pair. Both cases contradict Theorem 9.79.2. The hypothesis of (SLE$_w$) holds by (F5) and (F6). $\square$

**Remark 9.79.7 (the Lean statements).** The Lean library states (TERM) as `Singularity.T5Assembly.AlgebraicTypeTermination p` (T5Assembly.lean) and (SLE$_w$) as `Singularity.T5Assembly.SecondLevelExchange p`. Its theorem `algebraicTypeTermination_of_secondLevelExchange` (T5Termination.lean) proves the second from the first direction, and `algebraicTypeTermination_iff_cellFour` proves that `AlgebraicTypeTermination p` is equivalent to `AlgebraicTypeTerminationCellFour p`.

1. The vocabulary matches. `IsAlgebraicApproximationType` (TranscendenceDefectTwo.lean) asks that there is no best approximant and that some polynomial takes two values of different valuation on every ball around the element. The algebraic type of Definition 3.58.2 implies this: along a pseudo Cauchy sequence the values of such a polynomial are eventually strictly increasing, and each such ball contains a tail of the sequence. `IsGoodOver` says that the distance is infinite, or that there is no best approximant and the type is not algebraic. On $N_2$ no element has a best approximant, because $N_2$ is immediate, and then this agrees with "good" by Kaplansky's lemma (Lemma 3.58.4). The universe does no harm: build $F_{ex}$ over an algebraically closed $k$ in the given universe.
2. So the field $F_{ex}$ makes `AlgebraicTypeTermination p`, `AlgebraicTypeTerminationCellFour p` and `SecondLevelExchange p` false for every prime $p$. This is proved on paper, through Theorem 9.4.10. The Lean proof takes one named statement as a hypothesis, Theorem 9.4.10, part A4 (see the Lean line of this remark).
3. The structure `T5Assembly.T5Hypotheses p` and the two structures `T5OpenHypotheses` (in T5AssemblyDischarged.lean and T5FrobeniusGrading.lean) have fields of the types `SecondLevelExchange p` and `AlgebraicTypeTermination p`. So they have no element, and the theorems that take them as hypotheses, such as `propertyMSecondLevel_of_hypotheses`, `henselianRationalSecondLevel_of_hypotheses` and `propertyMSecondLevelTranscendental_of_t5Hypotheses`, are true but give nothing.
4. `HenselianSkeleton p` is an implication whose second premise is `AlgebraicTypeTermination p`. That premise is false, so the implication is true for a trivial reason, and it carries no content toward T5-HR. The paper route behind it, Theorem 9.51.5, parts 2 and 3, applies (TERM) to new data, so a restriction of (TERM) to (O) does not save it. (HR-R) itself is not refuted at $F_{ex}$: Definition 9.24.17, part 4, asks for no goodness.
5. `AlgebraicTypeTerminationTauTwo` (T5HenselDescent.lean) is the form on $\tau = 2$, and it is not refuted.

Status: a remark of this project from the referee report on the core part of the mfex research notes, its repairs R2, R3 and R4. The declarations were read on the Lean main branch. Item 2 was formalized later, in tamnd/singularity-lean#1154.

Lean: item 2 is `Singularity.T5ExchangeFailure.not_algebraicTypeTermination`, `Singularity.T5ExchangeFailure.not_algebraicTypeTerminationCellFour` and `Singularity.T5ExchangeFailure.not_secondLevelExchange` (tamnd/singularity-lean#1154). They use three hypotheses: `Singularity.T5ExchangeFailure.ExchangeFailureFieldExists` (the construction of $F_{ex}$), `Singularity.T5HenselDescent.TwoAgainstOne` (Theorem 9.8.4) and `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed` (Theorem 9.4.10, part A4). The first two are proved in Lean (`Singularity.T5ExchangeFailureHahn.exchangeFailureFieldExists_holds` and `Singularity.T5TwoAgainstOne.twoAgainstOne_holds`). `Singularity.T5Unconditional.ExchangeFailure.not_algebraicTypeTermination`, `Singularity.T5Unconditional.ExchangeFailure.not_algebraicTypeTerminationCellFour` and `Singularity.T5Unconditional.ExchangeFailure.not_secondLevelExchange` state item 2 with them removed (tamnd/singularity-lean#1280). Each still takes `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed` as a hypothesis. So in Lean (TERM), that is HR4 of the plan, and (SLE$_w$), that is SLE of the plan, are refuted only under this one named hypothesis. Part A4 of Theorem 9.4.10 is not a known result of the literature. It is a result of this project, the proof of Theorem 9.4.10 has had no outside reading, and only part A3, for $w$ transcendental over $B$, is taken from the literature, from a paper of Kuhlmann and Vlahu (see the status of Theorem 9.4.10). The Lean docstring of `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed` calls it a result of the literature (Kuhlmann). Read it as a result of the handbook, Theorem 9.4.10, part A4, which is not in Lean. The other items are not in Lean.

**Definition 9.79.8 (the forms that stay open).**

1. (TERM)$_{\tau=2}$ is the statement: (TERM) holds for all data of T5-R with $\tau = 2$.
2. (TERM)$'$ is the statement: (TERM)$_{\tau=2}$ and (TERM)$_{(\mathrm O),\tau=1}$ both hold. The statement (TERM)$_{(\mathrm O),\tau=1}$ is that of Definition 9.74.1, part 2.
3. (SLE$_w$)$_{\tau=2}$ is the statement: (SLE$_w$) holds for all data of T5-R with $\tau = 2$.

Status: a definition of this project from the referee report on the core part of the mfex research notes, its Section 6.

This statement is not in Lean.

**Proposition 9.79.9 (what the open forms give).**

1. $F_{ex}$ refutes none of (TERM)$_{\tau=2}$, (TERM)$_{(\mathrm O),\tau=1}$, (SLE$_w$)$_{\tau=2}$ and (WSLE).
2. (TERM)$_{\tau=2}$ implies that (O2) is empty. At each datum with $\tau = 2$, (TERM) and (SLE$_w$) are equivalent. So (SLE$_w$)$_{\tau=2}$ is equivalent to (TERM)$_{\tau=2}$.
3. (EX-O) and (TERM)$'$ together imply that (O) is empty, and then T5-R holds.
4. (WSLE) holds if and only if (O) is empty.

Status: a result of this project from the referee report on the core part of the mfex research notes, its repairs R1 and R9 and its Section 6. By Corollary 9.94.9, part 4, part 3 holds without (EX-O).

This statement is not in Lean.

*Proof.* (1) $F_{ex}$ has $\tau = 1$. The instance of (TERM)$_{(\mathrm O),\tau=1}$ at $F_{ex}$ is M($F_{ex}$) (Corollary 9.79.5, part 3), which is open here and holds for $m = 2$ by Theorem 9.92.5. (WSLE) at $F_{ex}$ asks for (C) or a datum of Theorem 9.4.6, and a datum exists if and only if M($F_{ex}$) holds (Corollary 9.71.11, part 2).

(2) This is Corollary 9.60.7, parts 2 and 3.

(3) By Corollary 9.66.14, part 2, first sentence, (EX-O) and (TERM)$_{(\mathrm O),\tau=1}$ give that (O) has no field with $\tau = 1$. By part 2, (TERM)$_{\tau=2}$ gives that (O2) is empty. So (O) is empty, and T5-R holds by Theorem 9.46.5, parts 1 and 3.

(4) This is Corollary 9.46.2, part 2. $\square$

**Remark 9.79.10 (results with a false hypothesis).** The following results take (TERM), (TERM)$_{\tau=1}$ or (SLE$_w$) on all data, or on all data with $\tau = 1$, as a hypothesis. They stay true, but their hypothesis is false, so they give nothing.

- Corollary 9.5.26 and Corollary 9.46.2, parts 1 and 4, as routes from (SLE$_w$) for every field.
- Proposition 9.24.18, part 3, read as a route, and Corollary 9.24.22, part 1. The $\tau = 2$ content of the latter is Corollary 9.60.7, part 3.
- Theorem 9.51.5, parts 2 and 3. So (HR-R) on the fields of pure Type I with $\tau = 1$, such as $F_{ex}$, has no reduction to a statement that is still open.
- Corollary 9.66.14, part 2, second sentence. Its proof uses only (TERM)$'$, and Proposition 9.79.9, part 3, restates it in this form.
- Theorem 9.74.8, part 4, first item, and Theorem 9.74.10, part 5, second and third items. In Theorem 9.74.10, part 2, the disjunction "(TERM)$_{\tau=1}$ or (SEP)$_{\tau=1}$ fails" is now true for a trivial reason.
- Question 9.48.12 as a route to (TERM) on $\tau = 1$. See Proposition 9.79.13, part 6.

These results restrict the hypothesis to (O), or to $\tau = 2$, and are not affected: Proposition 9.71.2, parts 2 and 4; Corollary 9.71.12, part 3; Corollary 9.66.14, part 2, first sentence; Theorem 9.74.8, part 4, second item; Theorem 9.74.10, part 4; Corollary 9.60.7; Proposition 9.24.21; Corollary 9.24.22, part 2; Corollary 9.4.23.

Status: a remark of this project from the referee report on the core part of the mfex research notes, its repairs R1 and R9 and its table of required changes.

This statement is not in Lean.

### Part C. The ladder, the candidates for cell 3, and the questions

**Proposition 9.79.11 (the Frobenius ladder stays in cell 4).** For $j \ge 1$ let $P^{(j)} = K_0(t_1^{p^j}, t_2)$, as in Theorem 9.69.8, and put $E_j = K_0(t_1^{p^j})$.

1. $(x, t_1^{p^j}, t_2)$ are data of T5-R for $P^{(j)}$, and the four hypotheses of Theorem 9.79.2 hold for them.
2. $(P^{(j)})^h$ has no henselian good pair, and $P^{(j)}$ lies in cell 4.
3. The type of $t_2$ over $E_j$ is algebraic.

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found it correct. We use its repair R5 for part 3.

This statement is not in Lean.

*Proof.* (1) The data are data of T5-R by Theorem 9.69.8, part 1, since $F_{ex}$ lies in $\mathcal K_i$ (Theorem 9.71.10 and (F4)). We check hypotheses (i) to (iv) of Theorem 9.79.2.

- (i) $P^{(j)} \subseteq F \subseteq \operatorname{cl}(t_2)$.
- (ii) $E_j^{ac} = E^{ac}$, because $t_1$ is algebraic over $E_j$. So $\operatorname{cl}(t_1^{p^j}) = \operatorname{cl}(t_1)$, and $t_2 \notin \operatorname{cl}(t_1^{p^j})$.
- (iii) The completion of $P^{(j)}$ is $\hat F$ (Theorem 9.69.8, part 2). If $P^{(j)}$ were algebraic over $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, then so would be $F$, which is algebraic over $P^{(j)}$. Then (C) would hold for $F$ (Corollary 9.10.10, part 1), against (F4).
- (iv) Let $A(E_j)$ be the relative algebraic closure of $E_j$ in $(P^{(j)})^h$. The map $y \mapsto y^{p^j}$ is an isomorphism of valued fields from $F^h$ onto $(F^h)^{p^j}$, so $(F^h)^{p^j} = h(F^{p^j})$. Also $F^{p^j} \subseteq P^{(j)}$, so $(K^{(n)})^{p^j} \subseteq h(F^{p^j}) \subseteq (P^{(j)})^h$ by (F3). The field $K^{(n)}$ is separable of degree $Q_n$ over $K^{(0)} = h(E)$ (Theorem 9.71.8, part 1). So $(K^{(n)})^{p^j}$ is separable of degree $Q_n$ over $h(E^{p^j})$. The field $E_j$ is purely inseparable and finite over $E^{p^j} = K_0^{p^j}(t_1^{p^j})$. So $h(E_j) = h(E^{p^j})E_j$ is purely inseparable over $h(E^{p^j})$. Separable and purely inseparable extensions are linearly disjoint. So the compositum $h(E_j)(K^{(n)})^{p^j}$ has degree $Q_n$ over $h(E_j)$. It is algebraic over $E_j$ and lies in $(P^{(j)})^h$, so it lies in $A(E_j)$. Hence $[A(E_j) : h(E_j)] \ge Q_n$ for each $n$.

(2) This is Theorem 9.79.2 and the proof of Corollary 9.79.3.

(3) The element $t_2$ is not dense over $E_j$, because $\lambda_2 < \infty$ for the data of part 1. The extension $P^{(j)}/E_j$ is immediate and $t_2 \notin E_j$, so $\nu(t_2 - E_j)$ has no largest element (Lemma 9.2.2, part 1). A transcendental type would make $(t_1^{p^j}, t_2)$ a good pair that generates $P^{(j)}$, against part 2. So the type is algebraic (Definition 3.58.2). $\square$

So the first route of Remark 9.71.17, item 3, the Frobenius ladder, never leaves cell 4. M($P^{(1)}$) is as open as M($F$).

**Proposition 9.79.12 (the candidates for cell 3).** Let $u \in F_{ex} \setminus E$. Examples are $u = t_1 + t_2$, $u = t_1 + ct_2^j$ with $c \in K_0^\times$ and $j \ge 1$, $u = t_1t_2$, and $u = t_2 + ct_1^p$.

1. $u \notin E^{ac}$, and $\operatorname{cl}(u) = \operatorname{cl}(t_2) \supseteq F^h$.
2. For each $v \in F^h$, $\operatorname{dist}(v, K_0(u)^{ac}) = \infty$. So $(K_0(u), v)$ is never a datum of Theorem 9.4.6. For $v \in F^h \setminus F$, the pair $(u, v)$ fails condition 4 of Definition 9.4.19. For every $v \in F^h$, the pair $(u, v)$ is not an exchange pair (Corollary 9.79.6).
3. No $v \in F^h$ is good over $K_0(u)$ with $F \subseteq h(K_0(u, v))$.

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found parts 1 and 3 correct. We use its repair R7 for part 2: condition 4 of Definition 9.4.19 is empty for $v \in F$, so for $v \in F$ we use Corollary 9.79.6.

Lean: the first claim of part 2 is `Singularity.T5ExchangeCellFour.memClosure_baseIn_of_transcendental`, with the hypothesis `Singularity.T5HenselDescent.TwoAgainstOne` (tamnd/singularity-lean#1159). It asks only for (F1) and (F2), and it takes part 1, that $u$ is transcendental over $E$, as a hypothesis. It proves that each $v \in F^h$ lies in $\operatorname{cl}(u)$, that is, $\operatorname{dist}(v, K_0(u)^{ac}) = \infty$. The claim on exchange pairs is `Singularity.T5ExchangeCellFour.not_isExchangePair` of Corollary 9.79.6. Part 1, the claim on condition 4 of Definition 9.4.19, and part 3 are not in Lean.

*Proof.* (1) The element $t_2$ is transcendental over $E$, so $E$ is relatively algebraically closed in $F = E(t_2)$. So $u \notin E^{ac}$. Theorem 9.79.1, part 2, gives the rest.

(2) This follows from part 1 and Lemma 9.8.2, part 3.

(3) Let $v$ be such an element. By part 1, $v \in \operatorname{cl}(u)$. By Lemma 9.66.3, $v \in L_u$. The field $L_u$ is complete, so henselian, and it contains $K_0(u, v)$. So $F \subseteq h(K_0(u, v)) \subseteq L_u$. Also $u \notin \operatorname{cl}(\emptyset)$, because $\operatorname{cl}(u)$ contains $t_1 \notin \operatorname{cl}(\emptyset)$. So (C) holds by Corollary 9.10.10, part 1, against (F4). $\square$

So all natural candidates for a good pair are blocked for one reason. The closure of $u$ is everything, and a good element inside a closure is dense, which would give (C).

**Proposition 9.79.13 (answers to questions of the handbook).**

1. Question 9.11.21, first part: cell 4 is not empty, since it contains $F_{ex}$. Its fourth part has the answer yes, by $F_{ex}$ (Theorems 9.71.9, part 4, and 9.71.10). Its second and third parts stay open. Section 9.93 later answers the third part: no (Theorem 9.93.2).
2. Question 9.11.19: the sufficient condition for (O1-K) to be empty fails, since $F_{ex}$ is a field of cell 4 with $t_1$ Krasner approximable and transcendental over $L_{t_2}$. So (O1-K) is empty only if M($F_{ex}$) holds.
3. Question 9.15.21, part 3: yes, $F_{ex}$ is a field of cell 4 with $[A(U) : N(U)] = \infty$.
4. Question 9.10.17, part 3, first question: yes, $F_{ex}$ is of pure Type I, and it lies in cell 4.
5. Question 9.13.13, part 1, the question "Is there one in cell 4?": yes, $F_{ex}$ with $\varepsilon_0 \in \Gamma \setminus p\Gamma$. The question "Is there one in (O)?" stays open. For $F_{ex}$ it is the failure of M($F_{ex}$).
6. Question 9.48.12: relative to Lemma 2.6.11, the answer at $F_{ex}$ is no. Theorem 9.81.13, part 3, gives the same answer without Lemma 2.6.11.
7. Remark 9.74.9: this section does not decide whether its case (b) occurs.

Status: a result of this project from the mfex research notes, checked by the referee report on their core part, which found it correct. We use its repair R6 for parts 2 and 6.

This statement is not in Lean.

*Proof.* (1) Corollary 9.79.3.

(2) $F_{ex}$ lies in cell 4, and $t_1$ is Krasner approximable and transcendental over $L_{t_2}$ (Theorem 9.71.10 and (F4)). By Corollary 9.71.11, part 3, $F_{ex}$ lies in (O1-K) if and only if M($F_{ex}$) fails.

(3) FIN fails at $U$ (Theorem 9.71.9, part 3), and Corollary 9.79.3.

(4) Pure Type I means $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_i)$ for some $i$, and $F$ algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$ (Section 9.10). The first two hold by (F2). The third holds by (F4) and Corollary 9.10.10, part 1.

(5) Let $\varepsilon_0 \in \Gamma \setminus p\Gamma$. Then $\lambda_1 = \zeta < \infty$, (C) fails, and $t_1 \in \hat F^p(x) \setminus \hat F^p$ (Theorem 9.71.9, parts 7 and 8, and Remark 9.71.16). By Corollary 9.79.3 the field lies in cell 4. Membership in (O) is the failure of M (Corollary 9.71.11, part 3).

(6) A positive answer at $F_{ex}$ gives a henselian good pair of $F^h$, by Proposition 9.48.9, part 2, relative to Lemma 2.6.11 when the first level is only separable-algebraically maximal. This contradicts Theorem 9.79.2.

(7) We know no pair of $(\mathrm O)_G$ whose field $K'$ of Theorem 9.74.8 is $F_{ex}$. $\square$

### Part D. The tower and the data of Theorem 9.4.6

**Theorem 9.79.14 (descent from a field $E(\eta)$).** Let $\eta \in F^h$ with $F \subseteq E(\eta)$. Then $\eta$ is transcendental over $E$, $\operatorname{dist}(\eta, E^{ac}) < \infty$, and $(E, \eta)$ is a datum of Theorem 9.4.6 if and only if M($E(\eta)$) holds. So M($E(\eta)$) implies M($F$).

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct.

Lean: `Singularity.T5ExchangeCellFour.transcendental_of_le_sup` ($\eta$ is transcendental over $E$), `Singularity.T5ExchangeCellFour.hasFiniteAlgebraicDistance_of_le_sup` ($\operatorname{dist}(\eta, E^{ac}) < \infty$), `Singularity.T5ExchangeCellFour.isDescentDatum_of_hasPropertyM_sup` (if M($E(\eta)$) holds, then $(E, \eta)$ is a datum) and `Singularity.T5ExchangeCellFour.hasPropertyM_of_hasPropertyM_sup` (M($E(\eta)$) implies M($F$)) (tamnd/singularity-lean#1159). They use (F1), and no named hypothesis. The other direction, from the datum $(E, \eta)$ to M($E(\eta)$), is not stated as a theorem, because M($E(\eta)$) is one of the conditions of a datum.

*Proof.* If $\operatorname{dist}(\eta, E^{ac}) = \infty$, then $\eta \in \operatorname{cl}(t_1)$ by Lemma 9.8.2, part 3. Then $E(\eta) \subseteq \operatorname{cl}(t_1)$, and $t_2 \in \operatorname{cl}(t_1)$, against (F1). This also covers $\eta$ algebraic over $E$. Now $k \subseteq E \subseteq F$, $\eta \in F^h$, and $F \subseteq E(\eta) \subseteq h(E(\eta))$. So the remaining hypothesis of Theorem 9.4.6 for $(E, \eta)$ is M($E(\eta)$), and Theorem 9.4.6 gives M($F$). $\square$

**Corollary 9.79.15 (the tower $F(r_n)$).** Let $n \ge 1$. Then $F(r_n) = E(r_n) = K_0(t_1, r_n)$. This field lies in $F^h$, it is finite over $F$, and M($F(r_n)$) holds if and only if M($F$) holds.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct. We use its repair R1: the bullet "The tower $F(r_n)$" of Remark 9.71.17 gives a true sufficient condition, and this corollary removes Question 3.59.15 from it.

This statement is not in Lean.

*Proof.* The polynomial $R_n$ has coefficients in $K_0$, and $R_n(r_n) = t_2$. So $t_2 \in E(r_n)$, and $F(r_n) = E(r_n)$. Also $r_n \in A(U) \subseteq F^h$, and $r_n$ is algebraic over $U \subseteq F$. If M($F$) holds, then M($F(r_n)$) holds by Lemma 3.45.8. If M($F(r_n)$) holds, then M($F$) holds by Theorem 9.79.14 with $\eta = r_n$. $\square$

So the tower $F(r_n)$ is not a route to M($F$). It is a reformulation of M($F$). The pairs of the tower behave as follows.

- The pair $(E, s_n)$ is not a datum of Theorem 9.4.6. The element $s_n$ is algebraic over $E$, so $\operatorname{dist}(s_n, E^{ac}) = \infty$. Also $h(E(s_n)) = K^{(n)}$ is algebraic over $E$, so it does not contain $t_2$.
- The pair $(E, r_n)$ has $r_n$ transcendental over $E$ and $\operatorname{dist}(r_n, E^{ac}) < \infty$ (Theorem 9.79.14). It is a datum if and only if M($F$) holds.
- The field $E(r_n)$ has the same henselization $F^h$. So it has no henselian good pair either.

**Proposition 9.79.16 (data with $x$ algebraic over the base).** Let $(B, \eta)$ be a datum of Theorem 9.4.6 for $F_{ex}$. So $k \subseteq B \subseteq F$, $\eta \in F^h$, $F \subseteq h(B(\eta))$, M($B(\eta)$) holds, and $\operatorname{dist}(\eta, B^{ac}) < \infty$. Assume that $x$ is algebraic over $B$. Then $B \subseteq E$, and $(E, \eta)$ is also a datum.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct.

Lean: the first step of the proof, that each element of $B$ is algebraic over $E$, is `Singularity.T5ExchangeCellFour.isAlgebraic_of_isDescentDatum`, with the hypothesis `Singularity.T5HenselDescent.TwoAgainstOne` (tamnd/singularity-lean#1159). The claims $B \subseteq E$ and that $(E, \eta)$ is a datum are not in Lean.

*Proof.* Since $F^h$ is algebraic over $B(\eta)$ and $\eta \notin B^{ac}$, we have $\operatorname{trdeg}_kB = m + 1$. Suppose some $b \in B$ lies outside $E^{ac}$. Then $F^h \subseteq \operatorname{cl}(b)$ by Theorem 9.79.1, part 2. Since $x$ is algebraic over $B$, $K_0(b)^{ac} \subseteq B^{ac}$, so $\operatorname{dist}(\eta, B^{ac}) \ge \operatorname{dist}(\eta, K_0(b)^{ac}) = \infty$. This is a contradiction. So $B \subseteq E^{ac} \cap F = E$, since $E$ is relatively algebraically closed in $F$. The field $E$ is finitely generated and algebraic over $B$, so it is finite over $B$. So $E(\eta)$ is finite over $B(\eta)$, and it lies in $F^h = h(B(\eta))$. Lemma 3.45.8 gives M($E(\eta)$). Also $\operatorname{dist}(\eta, E^{ac}) = \operatorname{dist}(\eta, B^{ac}) < \infty$, since $E^{ac} = B^{ac}$. $\square$

So a datum of Theorem 9.4.6 for $F_{ex}$ has its base inside $E$, and then it is M($F$) itself (Corollary 9.71.11, part 2), or it is *transverse*: $x$ is not algebraic over the base. The oblique bases of Part E are the simplest transverse bases.

### Part E. The oblique route

Put $x' = (x_2, \dots, x_m)$ and $E' = k(x', t_1, t_2)$. Then $\operatorname{trdeg}_kE' = m + 1$, $K_0 \not\subseteq E'$, and $F = E'(x_1)$. A datum of Theorem 9.4.6 with $\eta = x_1$ over $E'$ would need M($E'$) and $\operatorname{dist}(x_1, E'^{ac}) < \infty$. Theorem 3.58.7 would need M($E'$) and $x_1$ of transcendental type over $E'$, and Theorem 9.62.10 would need $E'$ dense in $F$.

**Proposition 9.79.17 (M($E'$)).** The value group $\nu(E'^\times)$ has rational rank $m$, and M($E'$) holds. If $\operatorname{pr}_1(\varepsilon_0) \in \{0, 1, -1\}$, then $\nu(E'^\times) = \Gamma$.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct. We use its repair R3: the case $\nu(E'^\times) = \Gamma$, and the residue field argument.

This statement is not in Lean.

*Proof.* The group $\nu(E'^\times) \subseteq \Gamma$ contains $\gamma_2, \dots, \gamma_m$. We need one value with nonzero $\gamma_1$-coordinate. If $\operatorname{pr}_1(\varepsilon_0) \ne 0$, then $\nu(t_1) = \varepsilon_0$ is such a value. Let $\operatorname{pr}_1(\varepsilon_0) = 0$. Then $c_1 = t^{\varepsilon_0}$ is a monomial in $x'$, so $c_1 \in E'$. Put
$$w = t_2^{q_1} - t_1 + c_1 = (a^* - t_1) + zt_2 \in E',$$
with $a^* = t_2^{q_1} - zt_2 + c_1$ as in Theorem 9.71.8, part 8. There $\nu(t_1 - a^*) = \zeta + \rho_1$. Also $\nu(zt_2) = \zeta + \sigma_1$, and $\rho_1 > \sigma_1$. So $\nu(w) = \zeta + \sigma_1$, and $\nu(w) - \nu(t_2) = \zeta = \pm\gamma_1 \in \nu(E'^\times)$. So $\nu(E'^\times) = \Gamma$. If $\operatorname{pr}_1(\varepsilon_0) = \pm 1$, then $\varepsilon_0 \mp \gamma_1 \in \langle \gamma_2, \dots, \gamma_m \rangle$, so $\gamma_1 \in \nu(E'^\times)$ and again $\nu(E'^\times) = \Gamma$.

So $\nu(E'^\times)$ is a subgroup of $\Gamma \cong \mathbb Z^m$ of rational rank $m$, and it is finitely generated. The valuation has rank one, and the residue field of $E'$ is $k$, since $k \subseteq E' \subseteq \mathbb{M}$. The field $E'$ is finitely generated over $k$ with $\operatorname{trdeg}_kE' = m + 1$. Theorem 4.1.3 gives M($E'$). $\square$

So the condition "$\nu(x_1) \in \nu(E'^\times)$" of Remark 9.71.17 is not needed for M($E'$). It matters for the type of $x_1$ over $E'$ (Theorem 9.79.20, part 2).

**The derivative.** Let $\mathcal D = \partial/\partial x_1$ act on $K_0$. On a monomial, $\mathcal D(t^\gamma) = \operatorname{pr}_1(\gamma)t^\gamma/x_1$. So $\mathcal D(z) = \varsigma z/x_1$. Put $\alpha_j = \operatorname{pr}_1(\varepsilon_{j-1}/Q_{j-1})$, so $\mathcal D(c_j) = \alpha_jc_j/x_1$. For a polynomial $f$ over $K_0$, let $f^{\mathcal D}$ be $f$ with $\mathcal D$ applied to its coefficients. Define
$$\mathfrak d = \sum_{j \ge 1}(-z)^{j-1}\big(\mathcal D(c_j) - \mathcal D(z)s_j\big) = \frac{1}{x_1}\sum_{j \ge 1}(-z)^{j-1}\big(\alpha_jc_j - \varsigma zs_j\big).$$
Since $\nu(1/x_1) \ge -\zeta$, the $j$-th term has value at least $(j - 2)\zeta$, so the series converges in $\mathbb{M}$. As a heuristic, $\mathfrak d$ is the derivative of $t_1$ in the direction of $x_1$ with $t_2$ and $x'$ fixed. Put
$$T_n = S^{\mathcal D}_{n,0}(r_n) - \frac{(-z)^n}{e_n}R^{\mathcal D}_n(r_n).$$

**Lemma 9.79.18 ($T_n$ tends to $\mathfrak d$).** For each $n \ge 1$, $\nu(T_n - \mathfrak d) > (n - 5/4)\zeta$. So $T_n \to \mathfrak d$.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct.

This statement is not in Lean.

*Proof.* The derivation $\mathcal D$ lowers values by at most $\zeta$. In characteristic $p$, $\mathcal D$ kills $q_j$-th powers, and $A_j^{\mathcal D} = -\mathcal D(z)X$. So $S_{n,j-1} = A_j(S_{n,j}) + c_j$ gives
$$S^{\mathcal D}_{n,j-1} = -\mathcal D(z)S_{n,j} - zS^{\mathcal D}_{n,j} + \mathcal D(c_j),$$
with $S^{\mathcal D}_{n,n} = 0$. By induction, $S^{\mathcal D}_{n,0} = \sum_{j=1}^n(-z)^{j-1}(\mathcal D(c_j) - \mathcal D(z)S_{n,j})$. Also $S_{n,j}(r_n) = S_{n,j}(s_n) + A^{(j,n)}(v_n) = s_j + A^{(j,n)}(v_n)$. Since $\nu(v_n) > \kappa_n$, induction gives $\nu(A^{(j,n)}(v_n)) = (n - j)\zeta + \nu(v_n)$. So $S^{\mathcal D}_{n,0}(r_n) - \mathfrak d$ is the sum of two pieces:

- $-\mathcal D(z)\sum_{j \le n}(-z)^{j-1}A^{(j,n)}(v_n)$, of value at least $(n - 1)\zeta + \nu(v_n)$, since $\nu(\mathcal D(z)) \ge 0$;
- $-\sum_{j > n}(-z)^{j-1}(\mathcal D(c_j) - \mathcal D(z)s_j)$, of value at least $(n - 1)\zeta$.

Next, $R^{\mathcal D}_n = \sum_j(\mathcal D(m_{j-1})S_{n,j} + m_{j-1}S^{\mathcal D}_{n,j})$. At $r_n$ all of $S_{n,j}(r_n)$, $m_j$, $c_j$ and $z$ have value at least $0$, so $\nu(R^{\mathcal D}_n(r_n)) \ge -\zeta$. Also $\nu(e_n) = \nu(m_{n-1}) < \zeta/4$. So the second term of $T_n$ has value greater than $n\zeta - \zeta - \zeta/4$. $\square$

**Lemma 9.79.19 (Newton in two variables).** Let $O$ be the valuation ring of $\mathbb{M}$. Let $\psi = (\psi_1, \psi_2)$ with $\psi_i \in O[X, Y]$, and let $J$ be its Jacobian matrix. Assume that $\nu(\psi_i(0)) \ge \beta$ for $i = 1, 2$, that $\nu(\det J(0)) = \delta$, and that $\beta > 2\delta$. Then $\psi$ has a common zero $a^* \in O^2$ with both coordinates of value at least $\beta - \delta$.

Status: a standard lemma, written out in the mfex research notes and checked by the referee report on their oblique part.

This statement is not in Lean.

*Proof.* Put $a_0 = 0$ and $\beta_0 = \beta$. Let $a_k$ have $\nu(\psi(a_k)) \ge \beta_k$, $\nu(\det J(a_k)) = \delta$ and $\beta_k > 2\delta$. Put $a_{k+1} = a_k - h$ with $h = \operatorname{adj}(J(a_k))\psi(a_k)/\det J(a_k)$. The adjugate has entries in $O$, so $\nu(h) \ge \beta_k - \delta > \delta \ge 0$. By Taylor expansion, $\psi(a_k - h) = \psi(a_k) - J(a_k)h + Q(h)$, where $Q$ has coefficients in $O$ and only terms of degree at least $2$ in $h$. The first two terms cancel, so $\nu(\psi(a_{k+1})) \ge 2(\beta_k - \delta) =: \beta_{k+1}$. Also $\det J(a_{k+1}) - \det J(a_k)$ has value at least $\nu(h) > \delta$, so $\nu(\det J(a_{k+1})) = \delta$. Now $\beta_{k+1} - 2\delta = 2(\beta_k - 2\delta)$, so $\beta_k \to \infty$, and the steps have values at least $\beta_k - \delta$, which increase to $\infty$. The sequence $(a_k)$ is Cauchy. Its limit $a^*$ lies in $O^2$, and $\psi(a^*) = 0$ by continuity. Each step has value at least $\beta_0 - \delta$, so $a^*$ does too. $\square$

**Theorem 9.79.20 ($x_1$ lies in the closure of $E'^{ac}$).** Assume $\mathfrak d \ne 0$.

1. $\operatorname{dist}(x_1, E'^{ac}) = \infty$. So the closure of $E'^{ac}$ in $\mathbb{M}$ contains $F$, $F^{ac}$ and $F^h$.
2. $x_1$ is not of transcendental type over $E'$, and it is not dense over $E'$. So $x_1$ is not good over $E'$. If $\nu(x_1) \in \nu(E'^\times)$, which holds if and only if $\nu(E'^\times) = \Gamma$, for example when $\operatorname{pr}_1(\varepsilon_0) \in \{0, \pm 1\}$, then the type of $x_1$ over $E'$ is algebraic. Otherwise $\nu(x_1 - E')$ has the largest element $\nu(x_1)$, attained at $0$, and $x_1$ has neither type of Definition 3.58.2.
3. Let $B$ be a field with $B^{ac} = E'^{ac}$, for example $B = E'$. Then no $\eta \in F^h$ gives a datum $(B, \eta)$ of Theorem 9.4.6. Theorem 3.58.7 and Theorem 9.62.10 do not apply to $x_1$ over $E'$.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part. The report found parts 1 and 3 correct. We use its repair R4 for part 2: the type is algebraic only when $\nu(x_1) \in \nu(E'^\times)$, and "not dense" now rests on Corollary 9.65.7, part 1.

This statement is not in Lean.

*Proof.* (1) Fix $n$. The coefficients of $R_n$ and of $S_{n,0}$ are polynomials over $\mathbb Z$ in Laurent monomials $x^a$ of positive value. Choose $N \ge 0$ with $N + a_1 \ge 0$ for each of these monomials. For a polynomial $f$ over $K_0$ write $f(X; \xi)$ for $f$ with $x_1$ replaced by $\xi$ in its coefficients. Put
$$\psi_1 = (1+Y)^N\big(R_n(r_n + X; x_1(1+Y)) - t_2\big), \quad \psi_2 = (1+Y)^N\big(S_{n,0}(r_n + X; x_1(1+Y)) - t_1\big).$$
A monomial $x^a$ becomes $x^a(1+Y)^{a_1}$, and $(1+Y)^{N+a_1}$ is a polynomial over $\mathbb Z$. Also $r_n$, $t_1$ and $t_2$ have positive value. So $\psi_1, \psi_2 \in O[X, Y]$. At $0$ we have $\psi_1(0) = R_n(r_n) - t_2 = 0$ and $\psi_2(0) = b_n - t_1$, of value $\beta_n$. The Jacobian matrix at $0$ has the entries
$$\partial_X\psi_1 = e_n, \quad \partial_X\psi_2 = (-z)^n, \quad \partial_Y\psi_1 = x_1R^{\mathcal D}_n(r_n), \quad \partial_Y\psi_2 = x_1S^{\mathcal D}_{n,0}(r_n) + N(b_n - t_1).$$
The first two are the linear coefficients of $D_n$ and of $A^{(0,n)}$. So
$$\det J(0) = x_1e_nT_n + Ne_n(b_n - t_1).$$
For large $n$, Lemma 9.79.18 gives $\nu(T_n) = \nu(\mathfrak d)$, and $\beta_n > \nu(x_1\mathfrak d)$. So $\delta_n := \nu(\det J(0)) = \nu(x_1\mathfrak d) + \nu(m_{n-1})$. This is at most $\nu(x_1\mathfrak d) + \zeta/4$, so it is bounded, while $\beta_n \ge n\zeta$. So $\beta_n > 2\delta_n$ for large $n$. Lemma 9.79.19 gives a common zero $(X^*, Y^*)$ with $\nu(Y^*) \ge \beta_n - \delta_n > 0$. Put $\xi^* = x_1(1 + Y^*)$. Then $\xi^* \ne 0$ and $\nu(\xi^* - x_1) \ge \nu(x_1) + \beta_n - \delta_n$.

Next, $\xi^* \in E'^{ac}$. Put $f = \xi^N(R_n(X; \xi) - t_2)$ and $g = \xi^N(S_{n,0}(X; \xi) - t_1)$. They are polynomials in $X$ over $E'[\xi]$, because their coefficients involve only $x'$, $\xi$, $t_1$ and $t_2$. Their leading coefficients in $X$ are $\xi^N$, since $R_n$ and $S_{n,0}$ are monic. Let $G(\xi) \in E'[\xi]$ be the resultant of $f$ and $g$ in $X$. If $G(x_1) = 0$, then $R_n(X) - t_2$ and $S_{n,0}(X) - t_1$ have a common root $X_0$. Then $X_0$ is algebraic over $U$, and $t_1 = S_{n,0}(X_0)$ is algebraic over $U$, which is false. So $G \ne 0$. The pair $(r_n + X^*, \xi^*)$ is a common zero of $f$ and $g$, and $\xi^{*N} \ne 0$, so $G(\xi^*) = 0$. So $\xi^* \in E'^{ac}$.

As $n \to \infty$, we get $\operatorname{dist}(x_1, E'^{ac}) = \infty$. The closure of $E'^{ac}$ in $\mathbb{M}$ is complete, and it is algebraically closed [BGR, Proposition 3.4.1/3]. It contains $E'$ and $x_1$, so it contains $F$, $F^{ac}$ and $F^h$.

(2) If $x_1$ were of transcendental type over $E'$ with $\lambda = \operatorname{dist}(x_1, E') < \infty$, then Lemma 9.6.1, part 1, in $\mathbb{M}$ would give $\operatorname{dist}(x_1, E'^{ac}) \le \lambda$, against part 1. If $x_1$ were dense over $E'$, then $E'$ would be a dense subfield of $F$ with $\operatorname{trdeg}_kE' = m + 1$. This contradicts Corollary 9.65.7, part 1, since (C) fails for $F$. When $\nu(E'^\times) \ne \Gamma$, the field $E'$ is not dense for an elementary reason, by Lemma 3.45.5, part 2. So $x_1$ is not good over $E'$.

The group $\nu(E'^\times)$ contains $\gamma_2, \dots, \gamma_m$, and $\nu(x_1) = \gamma_1$. So $\nu(x_1) \in \nu(E'^\times)$ if and only if $\nu(E'^\times) = \Gamma$. The field $F$ has the value group $\Gamma$ and the residue field $k$. So this holds if and only if $F/E'$ is immediate. In that case $\nu(x_1 - E')$ has no largest element (Lemma 9.2.2, part 1), and the distance is finite. So $x_1$ is a limit of a pseudo Cauchy sequence in $E'$ without a limit in $E'$, and its type is transcendental or algebraic. It is not transcendental, so it is algebraic. Proposition 9.79.17 gives the case $\operatorname{pr}_1(\varepsilon_0) \in \{0, \pm 1\}$. Now let $\nu(x_1) \notin \nu(E'^\times)$. For $c \in E'$ we have $\nu(c) \ne \nu(x_1)$, so $\nu(x_1 - c) = \min(\nu(x_1), \nu(c)) \le \nu(x_1)$, with equality at $c = 0$. Definition 3.58.2 asks that $\nu(x_1 - E')$ has no largest element, so neither type applies.

(3) For every $\eta \in F^h$, part 1 gives $\operatorname{dist}(\eta, B^{ac}) = \operatorname{dist}(\eta, E'^{ac}) = \infty$. This violates the last hypothesis of Theorem 9.4.6. Theorem 3.58.7 needs $x_1$ of transcendental type over $E'$, and Theorem 9.62.10 needs $E'$ dense in $F$. Part 2 excludes both. $\square$

**Proposition 9.79.21 (two conditions for $\mathfrak d \ne 0$).** Write $x_1\mathfrak d = \mathfrak A - \varsigma z\mathfrak B$ with $\mathfrak A = \sum_{j \ge 1}(-z)^{j-1}\alpha_jc_j$ and $\mathfrak B = \sum_{j \ge 1}(-z)^{j-1}s_j$. Then $\mathfrak d \ne 0$ in each of these cases.

1. $p \nmid \alpha_1$, that is, $p$ does not divide $\operatorname{pr}_1(\varepsilon_0)$. Then $\nu(x_1\mathfrak d) = \varepsilon_0$.
2. $\zeta + \sigma_1 \notin q_1\Gamma$. Then the coefficient of $t^{\zeta + \pi}$ in $x_1\mathfrak d$ is $-\varsigma$, where $\pi = (\zeta + \sigma_1)/q_1$.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct. Theorem 9.83.10 shows that $\mathfrak d \ne 0$ for every choice, with the witness $t^{\zeta + \varepsilon_2/Q_1}$. So the two conditions are no longer needed.

This statement is not in Lean.

*Proof.* The monomials $(-z)^{j-1}c_j$ have the exponents $(j - 1)\zeta + \varepsilon_{j-1}/Q_{j-1}$. These increase strictly with $j$, because the step is $\zeta + \varepsilon_j/Q_j - \varepsilon_{j-1}/Q_{j-1} > \zeta - \varepsilon_{j-1}/Q_{j-1} > 0$.

(1) The term $\alpha_1c_1 = \alpha_1t^{\varepsilon_0}$ has the value $\varepsilon_0$ and the nonzero coefficient $\alpha_1$ in $k$. The other terms of $\mathfrak A$ have value greater than $\zeta > \varepsilon_0$. The terms of $\varsigma z\mathfrak B$ have value at least $\zeta + \sigma_1 > \varepsilon_0$. So $\nu(x_1\mathfrak d) = \varepsilon_0$.

(2) Write $s_1 = g_1 + \Delta_1$. The series $g_1 = \sum_{j \ge 1}t^{\varepsilon_j/Q_1}$ has support in $\Gamma$, because $\varepsilon_j \in Q_j\Gamma$. In characteristic $p$, $A_1(g_1) = \sum_{j \ge 1}t^{\varepsilon_j} - zg_1$, and $A_1(s_1) = t_1 - c_1 = \sum_{j \ge 1}t^{\varepsilon_j}$. So $A_1(\Delta_1) = zg_1$, whose leading term is $t^{\zeta + \sigma_1}$. The Newton polygon of $Y^{q_1} - zY - zg_1$ has the points $(0, \zeta + \sigma_1)$, $(1, \zeta)$ and $(q_1, 0)$. The middle point lies strictly above the line through the other two, because $\sigma_1(q_1 - 1) < \zeta$, that is, $\sigma_1 < \kappa_1$. So every root has the value $\pi$, and $\sigma_1 < \pi < \kappa_1 < \zeta$. At the value $\zeta + \sigma_1$ only $Y^{q_1}$ and $zg_1$ contribute, since $\zeta + \pi > \zeta + \sigma_1$. So the leading coefficient $u$ of a root satisfies $u^{q_1} = 1$, and $u = 1$ in characteristic $p$. So $\Delta_1$ has the leading term $t^\pi$.

Let $\zeta + \sigma_1 \notin q_1\Gamma$. Then $\pi \notin \Gamma$, so $\zeta + \pi \notin \Gamma$. The series $\mathfrak A$ and $zg_1$ have support in $\Gamma$. The terms $(-z)^{j-1}zs_j$ with $j \ge 2$ have value at least $2\zeta > \zeta + \pi$. The term $-\varsigma z\Delta_1$ contributes $-\varsigma$ at $t^{\zeta + \pi}$, and its other exponents are larger. So the coefficient of $t^{\zeta + \pi}$ in $x_1\mathfrak d$ is $-\varsigma \ne 0$. $\square$

**Example 9.79.22 (the standard example).** Let $p = 2$, $q_1 = 16$, $m = 2$, $\gamma = (1, \sqrt 2)$, $z = x_1$ and $\zeta = 1$, as in Section 9.71. Take $\varepsilon_0 = \sqrt 2 - 1 = -\gamma_1 + \gamma_2 \in (0, 1)$. Then $\alpha_1 = -1$ is odd, so $\mathfrak d \ne 0$ by Proposition 9.79.21, part 1, and $\nu(x_1\mathfrak d) = \varepsilon_0$. Also $\operatorname{pr}_1(\varepsilon_0) = -1$, so $\nu(E'^\times) = \Gamma$ (Proposition 9.79.17). By Theorem 9.79.20, $x_1$ has the algebraic type over $E'$, $\operatorname{dist}(x_1, E'^{ac}) = \infty$, and no datum of Theorem 9.4.6 exists over $E'$. For $\varepsilon_0 = 3 - 2\sqrt 2 \in (0, 1)$ we have $\alpha_1 = 3$, again odd, so $\mathfrak d \ne 0$. There we know only that $3\gamma_1 \in \nu(E'^\times)$, so the theorem gives "not good", but not the label of the type.

Status: an example of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct and found that the type is algebraic for $\varepsilon_0 = \sqrt 2 - 1$.

This statement is not in Lean.

**Proposition 9.79.23 (monomial oblique bases).** Let $y = x^A$ with $A \in \operatorname{GL}_m(\mathbb Z)$. So $\nu(y_1), \dots, \nu(y_m)$ is a basis of $\Gamma$, and $k(y) = K_0$. Fix $i$, put $E'_i = k(y_j\ (j \ne i), t_1, t_2)$, let $\lambda_i : \Gamma \to \mathbb Z$ be the $i$-th coordinate in the basis $\nu(y)$, and let $\mathcal D_i = \partial/\partial y_i$, so $\mathcal D_i(t^\gamma) = \lambda_i(\gamma)t^\gamma/y_i$. Let $\mathfrak d_i$ be $\mathfrak d$ with $\mathcal D_i$ in place of $\mathcal D$, so that
$$y_i\mathfrak d_i = \sum_{j \ge 1}(-z)^{j-1}\big(\lambda_i(\varepsilon_{j-1}/Q_{j-1})c_j - \lambda_i(\zeta)zs_j\big).$$

1. If $\mathfrak d_i \ne 0$, then $\nu(E_i'^\times)$ has rational rank $m$, and M($E'_i$) holds. For $m = 2$ this holds for every $i$ and every $y$.
2. If $\mathfrak d_i \ne 0$, then Theorem 9.79.20 holds with $(E'_i, y_i)$ in place of $(E', x_1)$.
3. If $p \mid \lambda_i(\zeta)$, then $\mathfrak d_i \ne 0$ if and only if $p \nmid \lambda_i(\varepsilon_{j-1}/Q_{j-1})$ for some $j \ge 1$.
4. If $p \nmid \lambda_i(\zeta)$, then $\mathfrak d_i \ne 0$ when $p \nmid \lambda_i(\varepsilon_0)$, and when $\zeta + \sigma_1 \notin q_1\Gamma$.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it correct. We use its repair R5: the note left the rational rank open in one case, and the report proves part 1. Corollary 9.83.11 gives the exact condition: $\mathfrak d_i \ne 0$ if and only if $\lambda_i$ modulo $p$ does not vanish on the span of the classes of $\zeta$ and of the $\varepsilon_{j-1}/Q_{j-1}$.

Lean: the last step of the proof of part 1 for $m = 2$, that a cyclic subgroup of $\mathbb R$ does not contain infinitely many distinct values in $(0, \zeta)$, is `Singularity.T5MAscent.not_strictMono_mem_zmultiples` (tamnd/singularity-lean#1159). The rest of this statement is not in Lean.

*Proof.* (1) The group $\nu(E_i'^\times)$ contains $\ker\lambda_i = \langle \nu(y_j) : j \ne i \rangle$, of rank $m - 1$. So the rational rank is $m$ as soon as some value of $E'_i$ has $\lambda_i \ne 0$. Suppose that every value of $E'_i$ has $\lambda_i = 0$. Then $\lambda_i(\varepsilon_0) = \lambda_i(\nu(t_1)) = 0$. Suppose $\lambda_i(\varepsilon_l) = 0$ for $l < j$. Then each $t^{\varepsilon_l}$ with $l < j$ is a monomial in the $y_{j'}$ with $j' \ne i$, so it lies in $E'_i$. So $t_1 - \sum_{l<j}t^{\varepsilon_l} \in E'_i$, and its value $\varepsilon_j$ has $\lambda_i(\varepsilon_j) = 0$. So $\lambda_i(\varepsilon_j) = 0$ for all $j$, and so $\lambda_i(\varepsilon_{j-1}/Q_{j-1}) = 0$. Also $\lambda_i(\sigma_1) = \lambda_i(\nu(t_2)) = 0$. Now $c_1 \in E'_i$, so the element $w$ of the proof of Proposition 9.79.17 lies in $E'_i$, with $\nu(w) = \zeta + \sigma_1$. So $\lambda_i(\zeta) = 0$. Then every coefficient in the formula for $y_i\mathfrak d_i$ is $0$, and $\mathfrak d_i = 0$. Theorem 4.1.3 then gives M($E'_i$) as in Proposition 9.79.17. For $m = 2$, $\ker\lambda_i$ is a cyclic subgroup of $\mathbb R$, so it meets $(0, \zeta)$ in finitely many points. It cannot contain the infinitely many distinct $\varepsilon_j \in (0, \zeta)$.

(2) The proofs of Lemma 9.79.18 and Theorem 9.79.20 go through word for word. The derivation $\mathcal D_i$ lowers values by at most $\ell_i = \max(\nu(y_i), 0)$, so Lemma 9.79.18 becomes $\nu(T^{(i)}_n - \mathfrak d_i) > n\zeta - \zeta/4 - \ell_i$, which still tends to $\infty$. In Theorem 9.79.20 one replaces $y_i$ by $y_i(1+Y)$, $N$ clears the negative powers of $y_i$, the coefficients are Laurent monomials in $y$ of positive value, and the resultant lies in $E'_i[\xi]$. The determinant is $y_ie_nT^{(i)}_n + Ne_n(b_n - t_1)$, of bounded value. Corollary 9.65.7, part 1, applies to $E'_i$, which has the transcendence degree $m + 1$.

(3) If $p \mid \lambda_i(\zeta)$, the second terms vanish in $k$, and $y_i\mathfrak d_i$ is a series in the monomials $(-z)^{j-1}c_j$, with strictly increasing exponents (proof of Proposition 9.79.21). So it is nonzero if and only if some coefficient $\lambda_i(\varepsilon_{j-1}/Q_{j-1})$ is nonzero in $k$.

(4) This is the proof of Proposition 9.79.21 with $\lambda_i$ in place of $\operatorname{pr}_1$. In the second case the coefficient of $t^{\zeta + \pi}$ is $-\lambda_i(\zeta) \ne 0$ in $k$. $\square$

**Corollary 9.79.24 (a generic condition).** Assume:

- (G1) $\zeta + \sigma_1 \notin q_1\Gamma$;
- (G2) the classes of $\zeta$ and of the $\varepsilon_{j-1}/Q_{j-1}$ with $j \ge 1$ span $\Gamma/p\Gamma$.

Then $\mathfrak d_i \ne 0$ for every monomial basis $y$ of $K_0$ and every $i$. So Proposition 9.79.23, parts 1 and 2, apply to every monomial oblique base. Example: $p = 2$, $\gamma = (1, \sqrt 2)$, $z = x_1$, $\varepsilon_0 = \sqrt 2 - 1$, and $\varepsilon_1 = 16(a + b\sqrt 2)$ with $b$ odd and $\varepsilon_1 \in (\sqrt 2 - 1, 1)$, for example $(a, b) = (-24, 17)$, with $\varepsilon_1 \approx 0.666$.

Status: a result of this project from the mfex research notes, checked by the referee report on their oblique part, which found it and the example correct. We use its repairs R5 and R7: the rational rank needs no extra case, and the scope is the one of Remark 9.79.25. Corollary 9.83.11, part 2, shows that (G2) alone is enough.

This statement is not in Lean.

*Proof.* Since $\lambda_i(\nu(y_i)) = 1$, the map $\lambda_i$ modulo $p$ is a nonzero linear form on $\Gamma/p\Gamma$. If $p \nmid \lambda_i(\zeta)$, then (G1) gives $\mathfrak d_i \ne 0$ by Proposition 9.79.23, part 4. If $p \mid \lambda_i(\zeta)$, then by (G2) the form does not vanish on some class $\varepsilon_{j-1}/Q_{j-1}$, and Proposition 9.79.23, part 3, gives $\mathfrak d_i \ne 0$.

For the example, the set $\{16(a + b\sqrt 2) : b \text{ odd}\}$ is a coset of a dense subgroup of $\mathbb R$, so it meets $(\sqrt 2 - 1, 1)$, and such $\varepsilon_1 \in 16\Gamma$ are allowed by Setting 9.71.6 (d). We have $16(-24 + 17\sqrt 2) \approx 0.666$. Then $\zeta + \sigma_1 = (1 + a) + b\sqrt 2$ lies in $16\Gamma$ only if $16 \mid b$, so (G1) holds. The classes of $\zeta = (1, 0)$ and $\varepsilon_0 = (-1, 1)$ already span $(\mathbb Z/2)^2$, so (G2) holds. $\square$

**Remark 9.79.25 (what the oblique route closes).** When $\mathfrak d \ne 0$, Theorem 9.79.20 closes three tools over $E'$, and over every base $B$ with $B^{ac} = E'^{ac}$: Theorem 3.58.7, Theorem 9.62.10 with Proposition 3.45.10, and Theorem 9.4.6. The same holds over $E'_i$ when $\mathfrak d_i \ne 0$. It does not close the tools of the algebraic type of Section 3.59. When $\nu(E'^\times) = \Gamma$, the type of $x_1$ over $E'$ is algebraic, and these tools are the relevant ones.

- Theorem 3.59.14 (H2) gives a field $F' = F(\eta)$ with $F \subseteq F' \subseteq F^h$ finite over $F$. It then needs M($F'$) and a descent from $F'$ to $F$: a positive answer to Question 3.59.15, or Theorem 9.4.6, which fails over the bases $B$ with $B^{ac} = E'^{ac}$.
- Theorem 3.59.13 (H1) needs a splitting $E' = E_0(b)$ with M($E_0(x_1)$) and $b$ dense or of transcendental type over $E_0(x_1)$. For $E_0 = k(x', t_2)$ and $b = t_1$ we get $E_0(x_1) = U$. But $t_1 \notin L_{t_2}$ (F4), and $t_1 \in \operatorname{cl}(t_2)$ excludes the transcendental type with finite distance (Lemma 9.6.1, part 1). For $E_0 = k(x', t_1)$ and $b = t_2$ we get $E_0(x_1) = E$, and $(t_1, t_2)$ would be a good pair that generates $F$, against Corollary 9.79.3. For $E_0 \supseteq k(x')$ in general, the field $B = E_0(x_1)$ contains $K_0$, and $F = B(b)$. If $b$ is transcendental over $B$, Remark 9.79.4 excludes this. The splittings with $E_0 \not\supseteq k(x')$ are not treated.

So the oblique route is closed for Theorems 3.58.7, 9.62.10 and 9.4.6 over the bases $B$ with $B^{ac} = E'^{ac}$ or $B^{ac} = E_i'^{ac}$. The tools of the algebraic type reduce to Question 3.59.15 or to splittings with $E_0 \not\supseteq k(x')$.

Status: a remark of this project from the referee report on the oblique part of the mfex research notes, its repair R7. The case $E_0 \supseteq k(x')$ with $b$ transcendental over $E_0(x_1)$ uses Remark 9.79.4. Propositions 9.83.21 and 9.83.22 treat all splittings, including those with $E_0 \not\supseteq k(x')$. On $F_{ex}$, H1 and H2 need a base that is not closed, relative to Corollary 9.65.7.

This statement is not in Lean.

### Part F. Changes of generators, two models, and what is left

**Remark 9.79.26 (changes of generators and the tools of other sections).**

1. The conclusion of Theorem 9.79.2 is a property of $(k, K_0, F^h)$: there is no pair in $F^h$ that is a henselian good pair over $k(x, \cdot)$. So no change of generators that keeps $K_0$ and $F^h$ gives a henselian good pair. This covers Artin-Schreier changes $t_i \mapsto t_i + a^p - a$, additive and Möbius changes, and the passage to $F(r_n)$ or $F(s_n)$, which lie in $F^h$. We need not check that the hypotheses of Theorem 9.79.2 survive the change. Changes of $x$ that do not keep $K_0$ are outside this principle. The monomial changes $y = x^A$ keep $K_0$, and Part E treats them.
2. Theorems 4.1.2 and 4.1.3 need the transcendence degree $m + 1$. The field $F$ has $m + 2$, so they do not apply to $F$. Theorem 4.1.3 applies to $E'$ and to the $E'_i$ (Propositions 9.79.17 and 9.79.23).
3. Proposition 9.50.13 needs $h(k(x, c))$ separable-algebraically maximal. This fails at $c = t_1$, since the $K^{(n)}$ are proper separable immediate extensions of $h(E)$ (Theorem 9.71.8, part 1), and at $c = t_2$, since the $N(U)(r_n)$ are proper separable immediate extensions of $N(U)$ (Theorem 9.71.9, part 2).
4. Theorem 9.51.2 needs (HF), that is, $\hat F = L_u$ for some $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. This gives (C), which fails.
5. The fields $h(E)$ and $h(U)$ are not algebraically maximal, by the same extensions as in item 3. The results of Section 9.57 work in the setting of Section 9.33, not over $h(E)$, and we do not claim that they fail here. We only note that their hypotheses of algebraic maximality fail at $h(E)$ and $h(U)$.
6. The hypothesis of Theorem 9.64.1 fails for every valued embedding $\iota$. Its part 2 would make the type of $t_2$ over $E$ transcendental, against (F6).
7. Condition (C) fails by (F4). Corollary 9.58.3 gives it too, after the swap of $t_1$ and $t_2$. The swapped data are data of T5-R, because $t_1 \notin L_{t_2}$ gives a finite second distance.

Status: a remark of this project from the mfex research notes, checked by the referee report on their oblique part. We use its repairs R8 and R9: item 1 is stated for the conclusion of Theorem 9.79.2 and for changes that keep $K_0$, item 6 is proved, item 5 is only a stated fact, and the swap in item 7 is explicit.

This statement is not in Lean.

**Remark 9.79.27 (two truncated models).** Fix $N \ge 1$. These models show that each finite part of the tower is harmless.

1. Model A. Let $\theta \in \hat K_0$ be transcendental over $K_0(s_N)$ with $\nu(\theta) \ge \sigma_{N+1}$. Such $\theta$ exist, because $\hat K_0$ has infinite transcendence degree over $K_0$ and a monomial factor fixes the value. Put $v = a_N + m_N\theta$ and $F_N = K_0(t_1, v)$. For $n \le N$, $v - a_n = \sum_{n<j\le N}m_{j-1}s_j + m_N\theta$, and each term has value at least $\rho_n$, because $(\rho_j)$ increases. So the Krasner test of Step 4 of the proof of Theorem 9.71.8 works at the levels $1$ to $N$, and $s_N \in F_N^h$. Since $a_N \in K_0(s_N)$, we get $\theta \in F_N^h$ and $F_N \subseteq K_0(s_N, \theta) \subseteq F_N^h$. Also $\theta \in \hat K_0 \subseteq L_{s_N}$, so $F_N \subseteq L_{s_N}$. And $s_N \notin \operatorname{cl}(\emptyset)$, because $t_1 = S_{N,0}(s_N) \notin \operatorname{cl}(\emptyset)$. So (C) holds for $F_N$, and M($F_N$) holds by Theorem 9.10.9. The data $(x, t_1, v)$ are data of T5-R: $v$ is transcendental over $K_0(s_N) \supseteq E$, $F_N$ lies in the completion of $K_0(s_N)$, which is immediate over $K_0$, and $\lambda_2 \le \kappa_1 < \infty$.
2. Model B. Let instead $\theta \in \mathbb{M}$ be of transcendental type over $K_0(s_N)$, with a finite distance, and with $\nu(\theta) \ge \sigma_{N+1}$. M($K_0(s_N)$) holds by Theorem 4.1.3, and Theorem 3.58.7 gives M($K_0(s_N, \theta)$). If $t_1 \notin \operatorname{cl}(v)$, then M($F_N$) holds, by Theorem 9.4.6 with $B = K_0(v)$ and $\eta = s_N$. Indeed $F_N \subseteq K_0(v, s_N) = K_0(s_N, \theta)$, $s_N \in F_N^h$ as in Model A, and $\operatorname{dist}(s_N, K_0(v)^{ac}) < \infty$, since otherwise $t_1 = S_{N,0}(s_N) \in \operatorname{cl}(v)$. Whether $t_1 \in \operatorname{cl}(v)$ is open.

So the obstruction on $F_{ex}$ is the infinite tower, that is, the failure of FIN at $E$ (F3).

Status: a remark of this project from the mfex research notes, checked by the referee report on their oblique part. We use its repair R10: the hypothesis $\nu(\theta) \ge \sigma_{N+1}$, without which the Krasner test fails at level $N$, the check of the data of T5-R, and Theorem 9.10.9 for the step from (C) to M.

This statement is not in Lean.

**Remark 9.79.28 (what is left of M($F_{ex}$)).** M($F_{ex}$) is open in this section. For $m = 2$ it holds by Theorem 9.92.5, so all the forms below hold, and the routes below are not needed. Each of the following is equivalent to it:

- M($F(r_n)$) for one $n \ge 1$ (Corollary 9.79.15);
- M($E(\eta)$) for one $\eta \in F^h$ with $F \subseteq E(\eta)$ (Theorem 9.79.14 and Lemma 3.45.8);
- the existence of a datum of Theorem 9.4.6 (Corollary 9.71.11, part 2);
- $F_{ex} \notin$ (O), and $F_{ex} \notin$ (O1-K) (Corollary 9.71.11, part 3);
- the instance of (TERM)$_{(\mathrm O),\tau=1}$ at $F_{ex}$ (Corollary 9.79.5, part 3);
- a positive answer to Question 9.85.25 at $F_{ex}$, or equivalently the étale form of M$^h$($F_{ex}$) (Corollary 9.85.24 and Remark 9.85.26); the non-uniform form M$^h$($F_{ex}$) holds (Corollary 9.85.15);
- SD($F(r_n)/F_{ex}$) for each $n \ge 2$ (Proposition 9.86.6); equivalently, every state of the special form of Theorem 9.85.14 on every $F(r_n)$ is $F_{ex}$-descendable (Corollary 9.86.4).

These routes are closed:

- generating good pairs and henselian good pairs (Corollary 9.79.3), and exchange pairs (Corollary 9.79.6);
- data of Theorem 9.4.6 with $x$ algebraic over the base, which reduce to the base $E$ and so to M($F$) itself (Proposition 9.79.16);
- the oblique bases $E'$ and $E'_i$ with $\mathfrak d \ne 0$ or $\mathfrak d_i \ne 0$, for Theorems 3.58.7, 9.62.10 and 9.4.6 (Theorem 9.79.20 and Proposition 9.79.23);
- dense subfields of transcendence degree at most $m + 1$ (Corollary 9.65.7, part 1);
- the Frobenius ladder as a source of good pairs (Proposition 9.79.11);
- the route of Section 9.59 through a first coordinate: no first coordinate of $F_{ex}$ satisfies condition (i) of Section 9.59, because FIN fails at $E$ (Theorem 9.81.13);
- flags at $m = 2$, and every base with a cyclic value group, for flags and for data of Theorem 9.4.6 (Theorem 9.85.4 and Corollary 9.85.6);
- the uniform forms of the tower over $U$: one level that resolves all Taylor jumps, and a bounded henselian degree (Theorem 9.85.21);
- the closed bases of Section 9.83, for data, for steps of transcendental type, and for H1 and H2, where the last three are relative to Corollary 9.65.7 (Theorem 9.83.19 and Propositions 9.83.21 and 9.83.22). They include $E'$ for every choice (Theorem 9.83.10) and every transverse base $B$ with $F/\tilde B$ separable and $d_{\tilde B} \ne 0$ (Proposition 9.83.17).

These are left:

1. The monomial bases with $\mathfrak d_i = 0$, and the base $x_1$ itself when $p \mid \alpha_1$ and $\zeta + \sigma_1 \in q_1\Gamma$. There $\mathfrak d$ may still be nonzero through later terms. Theorem 9.83.10 shows that $\mathfrak d \ne 0$ for every choice, and Corollary 9.83.11 decides when $\mathfrak d_i \ne 0$. Part E of Section 9.83 treats the monomial bases with $\mathfrak d_i = 0$: sub-case (a) is closed, the kernel case gives bases that are not closed, and sub-case (b) is open.
2. Transverse bases that are not monomial, with $x$ not algebraic over the base. These include changes of $x$ that are not monomial. At $m = 2$ the bases of data among them have rational rank 2 (Corollary 9.85.6), and no flag of Section 9.84 exists at $m = 2$ (Theorem 9.85.4); for $m \ge 3$ the base of a flag has the shape of Corollary 9.85.7. Section 9.83 closes those with $d_{\tilde B} \ne 0$ (Proposition 9.83.17). The classes (α) and (β) and the inseparable class of that section are left.
3. The tools of the algebraic type over the bases of Part E: Theorem 3.59.14 with Question 3.59.15, and Theorem 3.59.13 with splittings $E_0 \not\supseteq k(x')$. These now reduce to bases that are not closed (Propositions 9.83.21 and 9.83.22). A positive answer to Question 9.85.25 gives a positive answer to Question 3.59.15 for the fields with a state (Remark 9.85.26).
4. Whether $\nu(x_1) \in \nu(E'^\times)$ when $\operatorname{pr}_1(\varepsilon_0) \notin \{0, \pm 1\}$. This affects only the label of the type of $x_1$, not the negative result.
5. The Frobenius ladder with Question 3.45.16 (Remark 9.71.17, item 3). The ladder gives no closed bases beyond Theorem 9.83.5 (Proposition 9.83.20). The instance of Question 3.45.16 needs M($P^{(1)}$) (Remark 9.83.23).

For a field $F_{ex}$ whose choices lie in a direct summand of $\Gamma$ that contains $\gamma_1$, M reduces to the field $F_{ex}$ of the summand (Proposition 9.84.6); the kernel case of item 1 is such a padding when $\theta_n$ and $t_2$ are chosen in the kernel (Corollary 9.84.7). There is no field $F_{ex}$ with $m = 1$ (Proposition 9.84.8). The flag route is closed at $m = 2$ (Theorem 9.85.4), and the tower over $U$ is treated in Section 9.85 (Corollary 9.85.15, Theorem 9.85.21 and Question 9.85.25).

Status: a remark of this project from the referee report on the oblique part of the mfex research notes, its Section 8. The pointers to Section 9.83 come from the jac research notes and the referee report on them.

This statement is not in Lean.

### What stays open

1. M($F_{ex}$). Remark 9.79.28 lists its equivalent forms and the routes that are left. Theorem 9.81.13, part 6, lists four more statements that imply it. Section 9.84 reduces it for padded fields to a smaller $m$, and shows that a flag gives it. Section 9.85 proves the non-uniform form M$^h$($F_{ex}$) and shows that the uniform forms of the tower over $U$ fail; what is left of the tower route is Question 9.85.25 at $F_{ex}$, which is equivalent to M($F_{ex}$). It also closes the flag route at $m = 2$. Section 9.86 writes the step that is left as SD($F(r_n)/F_{ex}$) and makes the level of M$^h$($F_{ex}$) uniform in the degree of the problem (Theorem 9.86.15).
2. (TERM)$_{\tau=2}$, (TERM)$_{(\mathrm O),\tau=1}$, (SLE$_w$)$_{\tau=2}$ and (WSLE) (Definition 9.79.8 and Proposition 9.79.9).
3. (HR-R) on the fields of pure Type I with $\tau = 1$. Its reduction through Theorem 9.51.5 has a false hypothesis.
4. Whether the derivative argument of Part E works for every separating transcendence basis, not only for monomial ones, and what happens when $\mathfrak d = 0$. Section 9.83 answers the first part for bases $B$ with $F/B$ separable (Theorem 9.83.5), and it shows that $\mathfrak d \ne 0$ for every choice (Theorem 9.83.10). It studies the bases with $d_B = 0$.

### Exercises

1. Let $p = 2$, $q_1 = 16$ and $q_2 = 256$. Show that $R_2 = X^{256} + zX + c_2 + m_1X$, $D_2 = X^{256} + (z + m_1)X$, $e_2 = z + m_1$, and
$$S_{2,0} = X^{4096} + zX^{256} + z^{16}X^{16} + z^2X + zc_2 + c_1 + c_2^{16}.$$
*Hint:* $S_{2,1} = A_2(X) + c_2$ and $S_{2,0} = A_1(S_{2,1}) + c_1$. In characteristic $2$ the $16$-th power is additive, and signs disappear.
2. Show that each $u \in F_{ex} \setminus E$ is transcendental over $E$. *Hint:* $t_2$ is transcendental over $E$, so $E$ is relatively algebraically closed in $E(t_2)$.
3. Let $(t'_1, t'_2)$ be a henselian good pair of a field $F$ of the data of Target T5. Show that $t'_1$ is transcendental over $K_0$. *Hint:* count transcendence degrees in $F^h$.
4. Prove the recursion $S^{\mathcal D}_{n,j-1} = -\mathcal D(z)S_{n,j} - zS^{\mathcal D}_{n,j} + \mathcal D(c_j)$ and deduce the closed formula for $S^{\mathcal D}_{n,0}$. *Hint:* $\mathcal D$ is a derivation of $K_0[X]$ that kills $X$, and $\mathcal D(f^{q}) = qf^{q-1}\mathcal D(f) = 0$ when $q$ is a power of $p$.
5. In Example 9.79.22 with $\varepsilon_0 = 3 - 2\sqrt 2$, show that $3\gamma_1 \in \nu(E'^\times)$. Explain why the values $\nu(t_1)$, $\nu(t_2)$ and $\gamma_2$ alone do not show that $\gamma_1 \in \nu(E'^\times)$. *Hint:* $\varepsilon_0 = 3\gamma_1 - 2\gamma_2$, and $\nu(t_2) = \sigma_1 = \varepsilon_1/16$ where $\varepsilon_1 \in 16\Gamma$ can have an odd multiple of $\gamma_1$ or not.
6. Let $\nu(x_1) \notin \nu(E'^\times)$. Show that $\nu(x_1 - c) = \min(\nu(x_1), \nu(c))$ for every $c \in E'$, and that $x_1$ is a limit of no pseudo Cauchy sequence in $E'$ without a limit in $E'$. *Hint:* two elements of different value.

### What this section does not prove

1. It does not decide M($F_{ex}$). So it does not decide whether $F_{ex}$ lies in (O) or in (O1-K), and it does not refute T5-R. Section 9.92 decides it for $m = 2$ (Theorem 9.92.5): $F_{ex}$ is in neither class.
2. It does not refute (TERM)$_{\tau=2}$, (TERM)$_{(\mathrm O),\tau=1}$, (SLE$_w$)$_{\tau=2}$ or (WSLE).
3. It does not prove $\mathfrak d \ne 0$ for every choice of Setting 9.71.6, and it does not treat transverse bases that are not monomial. Section 9.83 proves the first (Theorem 9.83.10) and treats the second in part (Proposition 9.83.17).
4. It does not formalize Theorem 9.4.10, part A4. The construction of $F_{ex}$ and Theorem 9.8.4 are proved in Lean (`Singularity.T5ExchangeFailureHahn.exchangeFailureFieldExists_holds` and `Singularity.T5TwoAgainstOne.twoAgainstOne_holds`). So the Lean proofs that the Lean propositions of Remark 9.79.7 are false take part A4 as their one named hypothesis, `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`.

### The next step

The proof of Theorem 9.79.20 is a Jacobian criterion. The next step is to make it general. Let $B \subseteq F$ with $\operatorname{trdeg}_kB = m + 1$, and let $y \in F$ with $F$ finite over $B(y)$. Let $\mathcal D_B$ be the derivation in the direction of $y$ with $B$ fixed. If the limit $\mathfrak d_B$ of the derivatives of the system $R_n(X) = t_2$, $S_{n,0}(X) = t_1$ is not zero, and if $\mathcal D_B$ lowers values by a bounded amount on the coefficients, then $\operatorname{dist}(y, B^{ac}) = \infty$, and no datum of Theorem 9.4.6 exists over $B$. A proof of this for every separating transcendence basis would close all transverse bases with $\mathfrak d_B \ne 0$ at once. The remaining set $\mathfrak d_B = 0$ needs higher Hasse derivatives. Its first test case is the base $x_1$ with $p \mid \alpha_1$ and $\zeta + \sigma_1 \in q_1\Gamma$. Question 3.59.15 for the pair $F \subseteq F(r_n)$ is no longer needed (Corollary 9.79.15). The descent question that remains is the one of Theorem 3.59.14 over the oblique bases. Section 9.83 carries out this step (Theorem 9.83.5). The boundedness condition is not needed, and the base $x_1$ needs no higher Hasse derivatives (Theorem 9.83.10).

### Status

- Theorems 9.79.1 and 9.79.2, Corollaries 9.79.3, 9.79.5 and 9.79.6, and Propositions 9.79.11, 9.79.12 and 9.79.13 are results of this project from the mfex research notes. The referee report on the core part of these notes checked them, found them correct, and we apply its repairs R1 to R10. Remark 9.79.4, Remark 9.79.7, Definition 9.79.8, Proposition 9.79.9 and Remark 9.79.10 come from that report.
- Theorem 9.79.14, Corollary 9.79.15, Propositions 9.79.16, 9.79.17, 9.79.21 and 9.79.23, Lemmas 9.79.18 and 9.79.19, Theorem 9.79.20, Example 9.79.22, Corollary 9.79.24, and Remarks 9.79.26 and 9.79.27 are results of this project from the mfex research notes. The referee report on the oblique part of these notes checked them and we apply its repairs R1 to R10. Remarks 9.79.25 and 9.79.28 come from that report.
- Left out: the illustration of Proposition 9.79.12 for $u = t_1 + t_2$ by an explicit Newton polygon, which the notes mark as a heuristic; the heuristics of the notes on Section 9.50, on Section 9.57, on bases that are not monomial, on the tower data and on $t_1 \notin \operatorname{cl}(v)$ in Model B; the note's remark that Corollary 9.65.7 was outside the handbook, which is out of date; and the lists of errors and the ledgers of the notes, which this section turns into Remark 9.79.10 and the status notes of other sections. The note calls the tower bullet of Remark 9.71.17 an error. The oblique report calls it a true but weaker sufficient condition, and we follow the report.
- In Lean (tamnd/singularity-lean#1154, #1159 and #1280): Theorem 9.79.1, in part; Theorem 9.79.2; Corollary 9.79.3; Corollary 9.79.5, parts 1 and 3, and the claim $\tau(F_{ex}) = 1$ of part 2; Corollary 9.79.6; Remark 9.79.7, item 2; Theorem 9.79.14, in part; the first claim of Proposition 9.79.12, part 2; and one step each of the proofs of Propositions 9.79.16 and 9.79.23. The Lean line of each statement gives the details and the named hypotheses. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. In a field of the data of T5-R with $\tau = 1$ and $t_2 \notin \operatorname{cl}(t_1)$, every element outside $E^{ac}$ has the full closure $\operatorname{cl}(t_2)$. Theorem 9.8.4 gives this at once. Then a good element over such an element is dense, which gives (C), and a good element over an element of $E^{ac}$ meets the infinite algebraic gap of $E$. So the field of Section 9.71 has no henselian good pair, and it refutes every statement that asks for one at all data of T5-R with $\tau = 1$. The oblique route uses a second idea: a two-variable Hensel lemma at the explicit tower moves $x_1$ to an algebraic point over $E'$ with an error that tends to $0$, as long as a certain derivative does not vanish.

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: Proposition 3.4.1/3, the completion of an algebraically closed valued field is algebraically closed, in Theorem 9.79.20.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the minimality of the henselization, in Corollary 9.79.6.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the field $\mathbb{M}$ is maximally complete and algebraically closed, and approximation types, through Definition 3.58.2 and Lemma 3.58.4, in Remark 9.79.7 and Theorem 9.79.20.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the language of topological closures, through Lemma 9.8.2 and Theorem 9.8.4, in Theorem 9.79.1.
