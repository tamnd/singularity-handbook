---
title: Bounded depth for surface systems
nodes: []
sources: [Abh56, Mat, Kuh-book, CP08, CP09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Bounded depth for surface systems

Section 11.25 reduced the statement of Definition 11.6.1 for the fields $F^p(x + x^pz)$ with $N \ge 2$ and $F^p(x + x^py + x^{2p}z)$ to a hypothesis (BD) on the field $M_0 = k(h, Y, Z)$ (Corollary 11.25.11, Problem 11.25.12). This section proves (BD) for each field with a surface system (Definition 11.23.1), for the set of the surface charts of Lemma 11.21.7. So it solves part 1 of Problem 11.25.12. With Theorem 11.25.5 it proves the statement of Definition 11.6.1 for each finite separable extension $M \subseteq F$ of such a field that lies in its henselization. In particular it proves the statement for $F^p(x + x^pz)$ for each $N$, for $F^p(x + x^py + x^{2p}z)$, and more generally for $F^p(x + G)$ with $G \in k[X, y, z]_{(X, y, z)}$ and $\nu(G) \ge 6$, for each odd $p$.

The idea is this. For an element $f$ of a surface chart $A_0$ with the local ring $T$, the proof of Theorem 11.23.3 gives a datum on a chart $R''$ at a good stage $m$ of the quadratic sequence of the surface ring $S$. The depth of the datum measures how deep the maximal ideal of $T$ goes into the divisor on $R''$. We must control two things. First, the surface parameters $u, v$ and the transversal parameter $t_{d'}$ must go into the divisor. Second, the exponent $\mu$ of the datum must be bounded in terms of the number $\lambda_T(f)$ of Section 11.25. For the first we choose the stage at a ring $P_{j,0}$ of the sequence. On these rings only one exceptional curve $\sigma_j$ passes through the center, and both $u$ and $v$ are powers of $\sigma_j$ times units (Lemma 11.26.2). The transversal parameter becomes $w^\gamma y'$ by the construction of Theorem 11.19.7. The proof of Theorem 11.21.9 changes the transversal parameter $t_{d'}$ with $f$, but this does not change the ring $T$ or its maximal ideal (Lemma 11.26.1), so we measure the depth on a fixed ring. For the second we use the value bound of Lemma 11.21.6 and the choice of $\gamma$ in Corollary 11.19.9. Together they give $\nu(w^\mu) \le 2\lambda_T(f) + C_{q_1}$.

The results are these. Lemma 11.26.1 shows that the surface charts of Lemma 11.21.7 form a set of regular models with the property (LU). Lemma 11.26.2 describes the rings $P_{j,0}$ as stages of the sequence of Definition 11.11.2. Theorem 11.26.3 proves (BD) with the explicit bound $\sigma_{A_0}(\lambda) = 1 + \lfloor(2\lambda + C_{q_1})/\nu(\mathfrak{m}_S)\rfloor$. Corollary 11.26.4 is the transfer for fields with a surface system, and Corollary 11.26.5 gives the fields $F^p(x + G)$. Example 11.26.6 computes the bound and a datum for $p = 3$ and $h = x + x^3z$. Problem 11.26.7 lists what stays open.

We are honest about the value of the result. Local uniformization for these pairs is already known (Corollary 11.20.7, part 1, [CP08], [CP09]). So the section gives no new case of local uniformization or of Target T7. Its value is a test of the method: the surface systems of Section 11.23 together with the transfer of Section 11.25 reach fields for which this handbook knows no surface system. The section does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$, not even at the level $q = p$, for any pair, because other fields of Problem 11.24.6, for example $F^p(y + x^pz)$ and, for most pairs, $F^p(x + x^py, z)$, stay open. It treats only odd $p$, because surface systems need an odd $q_1$.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $(F, \nu)$ is the pair of Proposition 11.19.11 for $N$ and $\psi$, with $X = x^p$, $Y = y^p$ and $Z = z^p$. We fix a field $M_0$ with $k \subseteq M_0 \subseteq F$ and a surface system for $M_0$ (Definition 11.23.1), with the data $q_1$, $j_0$, $\sigma$, $\tau$, $\zeta$, $r$, $\varepsilon$, $s = \sigma^r\varepsilon$ and $\phi$. We put $L = k(\sigma, \tau)$ and $e_1 = (q_1 - 1)/2$, and we use the elements $\sigma_j, \tau_j$, the rings $P_{j,i}$ and $P'_j$ for $j \ge j_0$, and the elements $\zeta_d = \zeta - \phi_{\le d}(s)$ of Definition 11.23.1 and Lemma 11.23.2. By Lemma 11.23.2, part 1, $\nu(\sigma_j) = 2^{1-j}$ and $\nu(\tau_j) = q_12^{-j}$, and $\nu(s) = r2^{1-j_0}$. Lemma 11.23.2 and Theorem 11.23.3 hold for $M_0$, with $M_0$ in place of $M$.

We use the notions of Section 11.25: a regular model and a regular chart, the numbers $\lambda_R(f)$ and $\nu(\mathfrak{m}_R)$, the depth $\rho(R_0, R'', D, \alpha)$ of Definition 11.25.3, an MJ datum, and the properties (LU) and (BD). In Definition 11.19.1 the letter $M_0$ denotes the surface field $k(u, v)$ of a chart. In this section the surface field is $L$, and $M_0$ is the field of Section 11.25. We write $C_{q_1} = \max(2q_1, q_1 + 4) + 2q_1 + 2$ for the constant of Lemma 11.21.6. So $C_1 = 9$, $C_3 = 15$ and $C_{q_1} = 4q_1 + 2$ for $q_1 \ge 5$.

### The surface charts as regular models

**Lemma 11.26.1 (the surface charts as regular models).** Let $J \ge j_0$ and $e, d \ge 0$ be integers with $e\nu(\sigma_J) < (d + 1)\nu(s)$. Put $u = \sigma_J$, $v = \tau_J$, $S = P_{J,0} = k[u, v]_{(u, v)}$, and $t_{d'} = \zeta_{d'}/u^e$ for $d' \ge d$.

1. $\nu(t_{d'}) \ge (d' + 1)\nu(s) - e\nu(u) > 0$ for each $d' \ge d$.
2. For each $d' \ge d$ the elements $u, v, t_{d'}$ are algebraically independent over $k$, and the ring $T = k[u, v, t_{d'}]_{(u, v, t_{d'})}$ does not depend on $d'$. It is a regular local ring of dimension 3 with residue field $k$, fraction field $M_0$ and the regular system of parameters $u, v, t_{d'}$, and $\nu$ dominates it. Its maximal ideal is $\mathfrak{m}_T = (u, v, t_{d'})T$ for each $d' \ge d$.
3. Let $A_0 \subseteq \mathcal{O}_\nu$ be an affine model of $M_0/k$ whose local ring at the center of $\nu$ is $T$, and let $d' \ge d$. Then $A_0$, with $u, v$ and $y_1 = t_{d'}$, is a surface chart for $(M_0, \nu|_{M_0})$ in the sense of Definition 11.19.1. Its surface field is $L$, its surface ring is $S$, each element of $T$ is adapted to it, and $\eta = \nu(t_{d'})$.
4. Let $\mathcal{A}$ be the set of the affine models $A_0$ of part 3, for all the triples $(J, e, d)$ as above. Then $\mathcal{A}$ is a set of regular models of $M_0$, and it has the property (LU).

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1 to 3 repeat the proof of Lemma 11.21.7, parts 1, 2 and 4, for a triple that satisfies only the stated inequality.

*Proof.* Part 1. In $\hat K$ we have $\zeta = \phi(s)$, so $\zeta_{d'} = \sum_{i > d'}\phi_is^i = s^{d'+1}h_{d'}(s)$ with $h_{d'} \in k[[S]]$. So $\nu(\zeta_{d'}) \ge (d' + 1)\nu(s)$, and $\nu(t_{d'}) \ge (d' + 1)\nu(s) - e\nu(u) \ge (d + 1)\nu(s) - e\nu(u) > 0$.

Part 2. By Lemma 11.23.2, part 1, $k(u, v) = L$. The element $\zeta$ is transcendental over $L$ (Definition 11.23.1, part 2), and $\zeta = u^et_{d'} + \phi_{\le d'}(s)$ with $u^e, s \in L$. So $t_{d'}$ is transcendental over $L$, the elements $u, v, t_{d'}$ are algebraically independent, and $k(u, v, t_{d'}) = L(\zeta) = M_0$. So $T$ is the localization of a polynomial ring in three variables at the origin. It is regular of dimension 3 with residue field $k$, and $\nu$ dominates it by part 1, because $\nu(u)$ and $\nu(v)$ are positive. Now let $d' \ge d$. Then
$$t_d - t_{d'} = \frac{\phi_{\le d'}(s) - \phi_{\le d}(s)}{u^e} = \frac{s^{d+1}g(s)}{u^e}, \qquad g \in k[S].$$
By Lemma 11.23.2, part 2, and Proposition 11.21.5, part 5, $\sigma = \sigma_{j_0} = u^{2^{J - j_0}}\eta_0$ with $\eta_0 \in S^\times$. The element $\varepsilon$ is a unit of $P_{j_0, 0}$, and $P_{j_0, 0} \subseteq S$ is a local inclusion, so $\varepsilon \in S^\times$. So $s = u^c\eta_1$ with $c = r2^{J - j_0}$ and $\eta_1 \in S^\times$, and $c\nu(u) = \nu(s)$. Hence $t_d - t_{d'} = u^{c(d+1) - e}\eta_1^{d+1}g(s)$, where the integer $c(d + 1) - e = ((d + 1)\nu(s) - e\nu(u))/\nu(u)$ is positive, and $g(s) \in S$. So $t_d - t_{d'} \in uS$. Hence $S[t_d] = S[t_{d'}]$, and the ideals $(\mathfrak{m}_S, t_d)$ and $(\mathfrak{m}_S, t_{d'})$ of this ring are equal. The localization of $S[t_d]$ at this ideal is $T$, so $T$ does not depend on $d'$, and $\mathfrak{m}_T = (u, v, t_d)T = (u, v, t_{d'})T$.

Part 3. By part 2 the local ring $T$ of $A_0$ is regular with the regular system of parameters $u, v, t_{d'}$. So $A_0$ with $u, v, y_1 = t_{d'}$ is a surface chart. Its surface field is $k(u, v) = L$, its surface ring is $k[u, v]_{(u, v)} = S$, and $\eta = \nu(t_{d'})$. The ring $T$ is the localization of the polynomial ring $k[u, v, t_{d'}]$ at the origin, so each element of $T$ is adapted (the remark after Definition 11.19.1, Exercise 11.19.1). Such models exist, for example $k[u, v, t_d]$.

Part 4. Each $A_0 \in \mathcal{A}$ is an affine model of $M_0/k$ in $\mathcal{O}_\nu$ with the regular local ring $T$, so it is a regular model. Let $G_0 \subseteq \mathcal{O}_\nu \cap M_0$ be finite, and put $G = G_0 \cup \{\sigma, \tau, \zeta\}$. The elements $\sigma$ and $\tau$ have positive values, and $\nu(\zeta) \ge 0$, because $\zeta = \phi(s)$ with $\nu(s) > 0$. They generate $M_0$. So $A = k[G]$ is an affine model of $M_0/k$ in $\mathcal{O}_\nu$, generated by $G$. By Lemma 11.23.2, part 4, Lemma 11.21.7 holds for $M_0$. It gives $J \ge j_0$, $e$ and $d$ with $\nu(t_{d'}) \ge (d' + 1)\nu(s) - e\nu(u) > 0$ for $d' \ge d$, so $e\nu(u) < (d + 1)\nu(s)$, with $G \subseteq T$, and an affine model $A_1$ with $A \subseteq A_1 \subseteq T$ whose local ring at the center is $T$. So $A_1 \in \mathcal{A}$, and $G_0 \subseteq T$. $\square$

For each $A_0 \in \mathcal{A}$ we fix one triple $(J, e, d)$ such that the local ring of $A_0$ is the ring $T$ of this triple, and we use $u = \sigma_J$, $v = \tau_J$, $S = P_{J,0}$ and $t_{d'}$ for this triple. The number $\nu(\mathfrak{m}_S) = \min(\nu(u), \nu(v)) = \min(2^{1-J}, q_12^{-J})$ then depends only on $A_0$.

### One exceptional curve through the center

**Lemma 11.26.2 (one exceptional curve on $P_{j,0}$).** Let $J \ge j_0$, $u = \sigma_J$, $v = \tau_J$ and $S = P_{J,0}$. Let $(Q_i, D_i)$ be the sequence of Definition 11.11.2 for $(L, \nu|_L)$ with $Q_0 = S$, $D_0 = \{u\}$ and the start parameters $(x_0, y_0) = (u, v)$ if $q_1 \ge 3$ and $(x_0, y_0) = (v, u)$ if $q_1 = 1$. Let $j \ge J + 1$ and $m = (j - J)(e_1 + 2)$.

1. $Q_m = P_{j,0}$ and $D_m = \{\sigma_j\}$.
2. There are $\eta, \eta' \in P_{j,0}^\times$ with $u = \sigma_j^{2^{j-J}}\eta$ and $v = \sigma_j^{2^{j-J-1}q_1}\eta'$.
3. Put $b = 2^{j-J}$ if $q_1 \ge 3$ and $b = 2^{j-J-1}$ if $q_1 = 1$. Then $b \ge 1$, $\mathfrak{m}_SP_{j,0} = \sigma_j^bP_{j,0}$, and $b\nu(\sigma_j) = \nu(\mathfrak{m}_S) = \min(\nu(u), \nu(v))$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary from Lemma 11.23.2 and Proposition 11.21.5.

*Proof.* Part 1. By Lemma 11.23.2, part 2, and Proposition 11.21.5, part 2, the quadratic sequence of $P_{J,0}$ is $P_{J,0}, P_{J,1}, \dots, P_{J,e_1}, P'_J, P_{J+1,0}, \dots$. Each level $j' \ge J$ gives the $e_1 + 2$ rings $P_{j',0}, \dots, P_{j',e_1}, P'_{j'}$. The rings $Q_i$ of Definition 11.11.2 are the quadratic sequence of $Q_0$ (Lemma 11.11.1). So $Q_m = P_{j,0}$. The start parameters are allowed by Definition 11.11.2, part 1. If $q_1 \ge 3$, then $\nu(u) = 2^{1-J} < q_12^{-J} = \nu(v)$, so $u$ has the least value on $\mathfrak{m}_S$, and $x_0 = u$. If $q_1 = 1$, then $\nu(v) = 2^{-J} < \nu(u)$, and the pair $(v, u)$ is ordered by the values and contains $D_0$. In both cases these are the parameters and the divisor that the proof of Proposition 11.21.5, part 4, lists for $P_{J,0}$, where $P_{J,0} = P_{J,e_1}$ if $q_1 = 1$. Each step of Definition 11.11.2 depends only on the ring, the parameters, the divisor and $\nu$. So from $P_{J,0}$ on the rule gives the parameters and the divisors of that list, as in the proof of Lemma 11.23.2, part 2, with $J$ in place of $j_0$. The divisor on $P_{j,0}$ is $\{\sigma_j\}$.

Part 2. For $J \le i < j$ the definition of $\tau_{i+1}$ gives $\sigma_i = \sigma_{i+1}^2(1 + \tau_{i+1})$. The element $\tau_{i+1}$ lies in the maximal ideal of $P_{i+1,0}$, and $P_{i+1,0} \subseteq P_{j,0}$ is a local inclusion, so $1 + \tau_{i+1} \in P_{j,0}^\times$. By descending induction on $i$, $\sigma_i = \sigma_j^{2^{j-i}}\eta_i$ with $\eta_i \in P_{j,0}^\times$. This is Proposition 11.21.5, part 5, and for $i = J$ it gives the claim for $u$. The definition $\sigma_{J+1} = \tau_J\sigma_J^{-e_1}$ gives
$$v = \tau_J = \sigma_{J+1}\sigma_J^{e_1} = \sigma_j^{2^{j-J-1} + e_12^{j-J}}\eta_{J+1}\eta_J^{e_1},$$
and $2^{j-J-1} + e_12^{j-J} = 2^{j-J-1}(1 + 2e_1) = 2^{j-J-1}q_1$.

Part 3. The number $b$ is the smaller of the exponents $2^{j-J}$ and $2^{j-J-1}q_1$ of part 2, and $b \ge 1$ because $j \ge J + 1$. So $\mathfrak{m}_SP_{j,0} = (u, v)P_{j,0} = \sigma_j^bP_{j,0}$. With $\nu(\sigma_j) = 2^{1-j}$ we get $b\nu(\sigma_j) = 2^{1-J} = \nu(u)$ if $q_1 \ge 3$, and $b\nu(\sigma_j) = 2^{-J} = \nu(v)$ if $q_1 = 1$. In both cases this is $\min(\nu(u), \nu(v))$, the least value on $\mathfrak{m}_S$. $\square$

The rings $P'_j$ of the sequence carry a divisor with two elements. There the maximal ideal of $S$ goes into both components, but the transversal parameter can miss one of them, and then the depth is infinite (Exercise 5). This is why we take the stages at the rings $P_{j,0}$. The remark after Corollary 11.25.6 asks for stages where only one exceptional curve passes through the center. Lemma 11.26.2 gives such stages for the surface ring, at each level $j$, and Step 2 of the proof of Theorem 11.26.3 treats the transversal parameter. That remark also says that for a valuation of rational rank $2$ two exceptional curves pass through the center at all late stages. This case does not occur here: the value group of $L$ is $\mathbb{Z}[1/2]$, of rational rank one (Lemma 11.23.2, part 1), and Lemma 11.23.2, part 2, gives the quadratic sequence of $S$ explicitly, with one ring $P_{j,0}$ at each level. So the stages $P_{j,0}$ are cofinal in the sequence for each field with a surface system. For a surface ring with a value group of rational rank $2$ the lemma has no analogue, and the proof of Theorem 11.26.3 does not apply.

### Bounded depth

**Theorem 11.26.3 (bounded depth for surface systems).** Let $M_0 \subseteq F$ be a field with a surface system, and let $\mathcal{A}$ be the set of Lemma 11.26.1, part 4, with the fixed triple $(J, e, d)$, $u$, $v$, $S$ and the local ring $T$ for each $A_0 \in \mathcal{A}$. Then $\mathcal{A}$ has the properties (LU) and (BD) of Definition 11.25.3, with
$$\sigma_{A_0}(\lambda) = 1 + \left\lfloor\frac{2\lambda + C_{q_1}}{\nu(\mathfrak{m}_S)}\right\rfloor.$$
More exactly, let $A_0 \in \mathcal{A}$ and $f \in A_0 \setminus M_0^p$. The proof of Theorem 11.23.3, with the good stage taken at a ring $P_{j,0}$ as in Lemma 11.26.2, gives an MJ datum $(A'', \{w\}, \mu)$ for $f$ over $A_0$ with $w = \sigma_j$, the local ring $R''$ of $A''$ and
$$\nu(w^\mu) \le 2\lambda_T(f) + C_{q_1}, \qquad \rho(T, R'', \{w\}, \mu) \le \sigma_{A_0}(\lambda_T(f)).$$

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.23.3 and through it on Theorem 11.21.9, Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6 and Theorem 11.11.9, on Lemma 11.21.6 through Lemma 11.23.2, part 3, and on Lemma 11.25.4. These are results of this project.

*Proof.* The property (LU) is Lemma 11.26.1, part 4. Let $A_0 \in \mathcal{A}$ and $f \in A_0 \setminus M_0^p$, and put $\lambda_T = \lambda_T(f)$ and $C = C_{q_1}$. By Lemma 11.23.2, part 4, Lemma 11.21.8 holds for $M_0$. Let $D_u, D_v, D_\zeta$ be the derivations of $M_0 = k(u, v, \zeta)$ dual to the basis $du, dv, d\zeta$, and for $d' \ge d$ let $\partial_u, \partial_v, \partial_t$ be the derivations of $T$ for the regular system of parameters $u, v, t = t_{d'}$. Then $\partial_tf = u^eD_\zeta f$. By Lemma 11.26.1, part 3, $f$ is adapted to the chart $A_0$ with $u, v, t$: $f - f_0 - f_1t \in t^2T$ with $f_0, f_1 \in S$. As in the proof of Theorem 11.21.9,
$$\partial_tf \equiv f_1, \qquad \partial_uf \equiv \partial_uf_0, \qquad \partial_vf \equiv \partial_vf_0 \pmod{tT}, \qquad (1)$$
where $\partial_u$ and $\partial_v$ act on $S$ as the derivations of $S$ for $u, v$, and each element of $tT$ has a value at least $\eta = \nu(t)$. The number $\lambda_T = \min(\nu(\partial_uf), \nu(\partial_vf), \nu(\partial_tf))$ does not depend on $d'$, because it does not depend on the regular system of parameters (Section 11.25). We use $D_0 = \{u\}$ and the sequence $(Q_i, D_i) = (S_i, D_i)$ of Lemma 11.26.2.

*Step 1: a stage and a datum.* In each of the two cases below we first choose $d' \ge d$. Then let $m_0$ be the index of Lemma 11.19.6, part 1, for $f$ and the chart with $u, v, t_{d'}$, so that each $m \ge m_0$ is a good stage for $f$. Choose $j \ge J + 1$ with $m = (j - J)(e_1 + 2) \ge m_0$. By Lemma 11.26.2, part 1, $D_m = \{\sigma_j\}$ has one element. Put $w = \sigma_j$.

*Case $D_\zeta f \ne 0$.* Put $\lambda_1 = \nu(u^eD_\zeta f) < \infty$. It does not depend on $d'$, and $\lambda_T \le \nu(\partial_tf) = \lambda_1$. By Lemma 11.26.1, part 1, choose $d' \ge d$ with $\nu(t_{d'}) > \lambda_1$. Then (1) gives $f_1 \ne 0$ and $\nu(f_1) = \lambda_1 < \eta$. The value group of $L$ has the rational rank one (Lemma 11.23.2, part 1). So Corollary 11.19.9 applies to the stage $m$: with the exponents $a$ and $b_1$ that Corollary 11.19.8 calls $a$ and $b$, we have $b_1\nu(w) = \lambda_1$, the integer $\gamma = b_1$ has $\nu(w^\gamma) < \eta$, and Theorem 11.19.7 gives $J_{\{w\}}(f) = w^\mu R''$ with $\mu = \min(a, 2b_1)$. If $\lambda_T = \lambda_1$, then $\nu(w^\mu) \le 2b_1\nu(w) = 2\lambda_T$. If $\lambda_T < \lambda_1$, then $\lambda_T = \min(\nu(\partial_uf), \nu(\partial_vf)) < \eta$. By (1) the differences $\partial_uf - \partial_uf_0$ and $\partial_vf - \partial_vf_0$ have values at least $\eta > \lambda_T$. So $\lambda_0 = \min(\nu(\partial_uf_0), \nu(\partial_vf_0)) = \lambda_T$. In particular $f_0 \notin L^p$, because the derivations kill $L^p$. So $J_{\{w\}}(f_0) = w^aQ_m$ at the good stage, and Lemma 11.21.6, which holds on $S = P_{J,0}$ by Lemma 11.23.2, part 3, gives $\nu(w^a) \le \lambda_0 + C = \lambda_T + C$. Since $\mu \le a$, $\nu(w^\mu) \le \lambda_T + C$.

*Case $D_\zeta f = 0$.* By Lemma 11.21.8, $\partial_tf = 0$, and $\partial_uf = D_uf$ and $\partial_vf = D_vf$ do not depend on $d'$. So $\lambda_T = \lambda = \min(\nu(D_uf), \nu(D_vf))$, and $\lambda < \infty$ because $f \notin M_0^p$ (Lemma 11.4.3, part 4). Choose $d' \ge d$ with $\nu(t_{d'}) > \lambda + C$. As in the proof of Theorem 11.21.9, $f_1 = 0$ and $\min(\nu(\partial_uf_0), \nu(\partial_vf_0)) = \lambda$. Lemma 11.21.6 gives $J_{\{w\}}(f_0) = w^\alpha Q_m$ with $\nu(w^\alpha) \le \lambda + C < \eta$. Theorem 11.19.7, part 2, with $\gamma = \alpha$ gives $J_{\{w\}}(f) = w^\mu R''$ with $\mu = \gamma = \alpha$. So $\nu(w^\mu) \le \lambda_T + C$.

In both cases $\nu(w^\mu) \le \max(2\lambda_T, \lambda_T + C) \le 2\lambda_T + C$ and $\mu \le 2\gamma$. By Theorem 11.19.7, part 1, $A'' = A_0^{(m)}[t_{d'}/w^\gamma]$ is a regular model of $M_0$ with $A_0 \subseteq A''$, its local ring $R''$ contains $T$ and $Q_m = P_{j,0}$, and $R''$ has the regular system of parameters $w, w_2, y'$ with $y' = t_{d'}/w^\gamma$. So $(A'', \{w\}, \mu)$ is an MJ datum for $f$ over $A_0$.

*Step 2: the depth.* Put $\rho = \rho(T, R'', \{w\}, \mu)$. By Lemma 11.26.1, part 2, $\mathfrak{m}_T = (u, v, t_{d'})T$. By Lemma 11.26.2, parts 2 and 3, $u, v \in w^bP_{j,0} \subseteq w^bR''$, and $t_{d'} = w^\gamma y' \in w^\gamma R''$. So $\mathfrak{m}_TR'' \subseteq w^{\min(b, \gamma)}R''$.

- If $\gamma = 0$, then $\mu \le 2\gamma = 0$, so $\mu = 0$ and $\rho = 1$ by Lemma 11.25.4, part 5.
- If $1 \le \gamma < b$, then Lemma 11.25.4, part 4, with $\beta = \gamma$ gives $\rho \le 1 + \lfloor\mu/\gamma\rfloor \le 3$.
- If $\gamma \ge b$, then Lemma 11.25.4, part 4, with $\beta = b$ gives $\rho \le 1 + \lfloor\mu/b\rfloor$. By Lemma 11.26.2, part 3, $\mu/b = \nu(w^\mu)/\nu(w^b) = \nu(w^\mu)/\nu(\mathfrak{m}_S)$. So $\rho \le 1 + \lfloor(2\lambda_T + C)/\nu(\mathfrak{m}_S)\rfloor = \sigma_{A_0}(\lambda_T)$.

Finally $\nu(\mathfrak{m}_S) \le \nu(u) = 2^{1-J} \le 2$ and $C \ge 9$, so $(2\lambda + C)/\nu(\mathfrak{m}_S) \ge 9/2$ and $\sigma_{A_0}(\lambda) \ge 5$ for each $\lambda \ge 0$. So $\rho \le \sigma_{A_0}(\lambda_T)$ in each case. The map $\sigma_{A_0}$ depends only on $A_0$, through $J$ and $q_1$. This is (BD). $\square$

The bound grows linearly in $\lambda$. In general a bound of (BD) cannot be constant: in Example 11.25.7 each datum has the depth $2 + \lambda/\nu(t)$. We do not know whether a bound that grows more slowly in $\lambda$ holds for the surface charts. In the case $1 \le \gamma < b$ the depth is in fact at most $2$ (Exercise 2), but we do not need this. The proof uses the oddness of $q_1$ through Definition 11.23.1, that is, through Lemma 11.23.2, Theorem 11.23.3 and Lemma 11.21.6. It uses the rational rank one of $\Gamma_L$ in Corollary 11.19.9, and the explicit quadratic sequence of Lemma 11.23.2, part 2, in Lemma 11.26.2.

### The transfer for surface systems

**Corollary 11.26.4 (the transfer for surface systems).** Let $M_0 \subseteq F$ be a field with a surface system, and let $M$ be a field with $M_0 \subseteq M \subseteq F$ such that $M/M_0$ is finite and separable and $M$ lies in the henselization of $(M_0, \nu|_{M_0})$, that is, condition (a) of Lemma 11.25.1 holds. Then the statement of Definition 11.6.1 holds for $M$, each affine model $A$ of $M/k$ and each $f \in A \setminus M^p$.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.25.5 and Theorem 11.26.3.

*Proof.* By Lemma 11.23.2, part 4, $[F : M_0] < \infty$, so $[F : M] < \infty$, and $(F, \nu) \in \mathcal{C}(3, k)$ by Proposition 11.19.11. Theorem 11.26.3 gives a set $\mathcal{A}$ of regular models of $M_0$ with (LU) and (BD). Theorem 11.25.5 with $n = 3$ gives the statement for $M$. $\square$

**Corollary 11.26.5 (the fields $F^p(x + G)$).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N \ge 1$ and $\psi$, and let $p$ be odd. Let $G \in k[X, y, z]_{(X, y, z)}$ with $\nu(G) \ge 6$, and put $h = x + G$ and $M = F^p(h)$. Then the statement of Definition 11.6.1 holds for $M$, each affine model $A$ of $M/k$ and each $f \in A \setminus M^p$. This holds in particular for

1. $h = x + x^pz$, for each $N$;
2. $h = x + x^py + x^{2p}z$;
3. $h = x + A(X)R$ with $A \in Xk[X]_{(X)}$ and $R \in k[y, z]_{(y, z)}$.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Corollary 11.25.11 and Corollary 11.26.4.

*Proof.* Write $G = P/Q$ with $P, Q \in k[X, y, z]$ and $Q(0, 0, 0) \ne 0$. The elements $X, y, z$ have positive values, so $Q$ is the sum of $Q(0, 0, 0)$ and of terms of positive value, and $\nu(Q) = 0$. Put $\Theta = 1 + G/x$, so $h = x\Theta$ and $\nu(\Theta - 1) = \nu(G) - 5 \ge 1$. Put $M_0 = k(h, Y, Z)$. For $E = \sum c_{ijl}X^iy^jz^l \in k[X, y, z]$ put $E^{(p)}(T, Y, Z) = \sum c_{ijl}^pT^{pi}Y^jZ^l$. By the Frobenius map $E^p = E^{(p)}(X, Y, Z)$. Put
$$g(T) = Q^{(p)}(T, Y, Z)(T - h^p) + P^{(p)}(T, Y, Z).$$
Its coefficients are polynomials in $h^p, Y, Z$ over $k$, so they lie in $M_0$ and have values at least $0$. By the Frobenius map $h^p = X + G^p = X + P^p/Q^p$, so $g(X) = Q^p(X - h^p) + P^p = 0$. The variable $T$ occurs in $Q^{(p)}$ and $P^{(p)}$ only through $T^p$, so $g'(T) = Q^{(p)}(T, Y, Z)$, and $g'(X) = Q^p$ has the value $0$. Also $\nu(X) = 5p > 0$. Since $k$ is perfect, $F^p = k(X, Y, Z)$, so $M = k(X, Y, Z, h) = M_0(X)$. The polynomial $g$ is not $0$, because $g' \ne 0$. So $M$ is algebraic over $M_0$, and $\operatorname{trdeg}_kM_0 = \operatorname{trdeg}_kM = 3$. So the hypotheses of Corollary 11.25.11 hold with $\tau = X$ and $g$. Part 1 of that corollary shows that $M/M_0$ is finite and separable and that $M$ lies in the henselization of $M_0$. Its proof of part 2 gives a surface system for $M_0$ (Lemma 11.23.4). Corollary 11.26.4 gives the statement for $M$.

The examples. In part 1, $G = Xz$ has the value $5p + 2N \ge 6$, and $g = ZT^p + T - h^p$. In part 2, $G = Xy + X^2z$ has the value $5p + 2$, and $g = ZT^{2p} + YT^p + T - h^p$. In part 3, $A(X) \in Xk[X]_{(X)}$ has a value at least $5p$, and $R$ has a value at least $0$, so $G = A(X)R \in k[X, y, z]_{(X, y, z)}$ has a value at least $5p \ge 15$. $\square$

So for odd $p$ the corollary proves these fields of Problem 11.24.6: in part 1, $F^p(x + x^pz)$ with $N \ge 2$ and the fields $F^p(x + A(X)R)$ with $R \in k[y, z]_{(y, z)}$, and in part 2, $F^p(x + x^py + x^{2p}z)$ and the other fields $F^p(x + G)$ of the corollary. Parts 1 and 2 of the problem are not solved in full. The corollary does not apply as stated to $R \notin k[y, z]_{(y, z)}$, for example $R = z/y$ (Exercise 4), to the generators $xG_1 + G_0$ with $G_1 \notin F^p$, to $F^p(y + x^pz)$, or to the fields of index $p$ of part 3. For some $G$ the field $M$ equals $M_0$, for example for $G = y^3$, and then the corollary is Theorem 11.23.3 again.

### An example

**Example 11.26.6 (the field $F^3(x + x^3z)$).** Let $p = 3$, let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$, let $h = x + x^3z$ and $M_0 = k(h, Y, Z)$. Lemma 11.23.4, level 1, with $q = 3$, $m = 0$, $n = 5$, $a' = -1$ and $b' = 1$, gives the surface system
$$\sigma = \frac{Y}{h}, \qquad \tau = \frac{Y^5}{h^6} - 1, \qquad h = \frac{\sigma^5}{1 + \tau}, \qquad s = Y = \frac{\sigma^6}{1 + \tau},$$
with $q_1 = 3$, $e_1 = 1$, $j_0 = 1$, $r = 6$, $\varepsilon = (1 + \tau)^{-1}$, $\zeta = Z/Y^N$ and $C_3 = 15$. So $\nu(\sigma) = 1$, $\nu(\tau) = 3/2$ and $\nu(s) = 6$.

1. Take $J = 1$, $e = 0$ and $d = 0$. The inequality $0 < 6$ of Lemma 11.26.1 holds. Let $A_0 = k[\sigma, \tau, (1 + \tau)^{-1}, \zeta_0]$. Its local ring at the center is $T$, because $1 + \tau$ is a unit of $T$. It contains $h$, $Y$ and $Z = Y^N(\zeta_0 + \phi_0)$. Here $u = \sigma$, $v = \tau$, $\nu(\mathfrak{m}_S) = 1$ and $\sigma_{A_0}(\lambda) = 1 + \lfloor 2\lambda + 15\rfloor = 16 + \lfloor 2\lambda\rfloor$.
2. On $P_{2,0}$ we have $\sigma_1 = \sigma_2^2(1 + \tau_2)$ and $\tau_1 = \sigma_2\sigma_1 = \sigma_2^3(1 + \tau_2)$. So $b = 2$, $\nu(\sigma_2) = 1/2$ and $b\nu(\sigma_2) = 1 = \nu(\mathfrak{m}_S)$, as Lemma 11.26.2 says.
3. Let $f = h$. Then $D_\zeta h = 0$, $D_\sigma h = 5\sigma^4(1 + \tau)^{-1} = 2\sigma^4(1 + \tau)^{-1}$ of the value $4$, and $D_\tau h = -\sigma^5(1 + \tau)^{-2}$ of the value $5$. So $\lambda_T(h) = 4$, and Theorem 11.26.3 bounds the depth by $\sigma_{A_0}(4) = 24$. The proof takes $d'$ with $\nu(t_{d'}) > 19$, for example $d' = 3$. At the stage $P_{2,0}$, with $m = 3$ and $w = \sigma_2$, we have $h = w^{10}\varepsilon'$ with $\varepsilon' = (1 + \tau_2)^5(1 + \sigma_2^3(1 + \tau_2))^{-1} \in P_{2,0}^\times$. The ideal $J_{\{w\}}(h)$ is generated by $w\partial_wh = w^{10}(10\varepsilon' + w\partial_w\varepsilon')$ and by $\partial_{\tau_2}h = w^{10}\partial_{\tau_2}\varepsilon'$. Since $10 = 1$ in $k$, $J_{\{w\}}(h) = w^{10}P_{2,0}$, so the stage is good, and $\nu(w^{10}) = 5 \le 19$. With $\gamma = \mu = 10$ we get $\mathfrak{m}_TR'' = w^2R''$, and Lemma 11.25.4, part 4, gives the depth $1 + \lfloor 5/1\rfloor = 6 \le 24$.

This statement is not in Lean.

The identities of the example were checked by a computer (Status). The bound $24$ is far from the depth $6$. The map $\sigma_{A_0}$ uses the bound $2\lambda_T(h) + C_3 = 23$, with the factor $2$ that the case $D_\zeta f \ne 0$ needs. In the case $D_\zeta h = 0$ the proof gives $\nu(w^\mu) \le \lambda_T(h) + C_3 = 19$, and the constant $C_3 = 15$ of Lemma 11.21.6 is a uniform bound for all $f$. Here $\nu(w^\mu) = 5 = \lambda_T(h) + 1$, because the datum is the log Jacobian ideal and $w\partial_wh$ has the value $\nu(h) = 5$.

### The open questions

**Problem 11.26.7 (what stays open after bounded depth).** Let $(F, \nu)$ be a pair of Proposition 11.19.11.

1. Let $p = 2$. Prove the statement of Definition 11.6.1 for the fields of Sections 11.23 to 11.26, for example $F^2(x + x^2y)$ and $F^2(x + x^2z)$. Definition 11.23.1 needs an odd $q_1$, so Theorems 11.23.3 and 11.26.3 do not apply.
2. Let $p$ be odd. Prove the statement for the fields of Problem 11.24.6 that Corollary 11.26.5 does not reach, for example $F^p(y + x^pz)$, $F^p(x + A(X)R)$ with $R \notin k[y, z]_{(y, z)}$, and $F^p(x + x^py, z)$ when $y^N\psi \notin k[[y^p]]$. One route is to find a subfield $M_0$ with a surface system such that the field lies in the henselization of $M_0$, and to apply Corollary 11.26.4.
3. For the pairs of Definition 11.22.1 in the cell 5, find a set of regular models with (LU) and (BD). We have not checked whether the proof of Theorem 11.26.3 carries over to the charts of Section 11.22.

This statement is not in Lean.

Status: open in this handbook. Part 3 is solved by Theorem 11.30.3 for the fields of these pairs with a surface system in dimension four. Parts 2 and 3 of Problem 11.25.12 also stay open. A solution of part 2 for all the fields of index $p$ would prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ at the level $q = p$ for these pairs. By Lemma 11.20.2 the full statement would give local uniformization of $\nu$ [Tem13], but this is already known (Corollary 11.20.7, part 1, [CP08], [CP09]).

### Exercises

1. Let $q_1 = 5$, $J = 0$ and $j = 2$. Write $u = \sigma_0$ and $v = \tau_0$ as powers of $\sigma_2$ times units of $P_{2,0}$, compute $b$, and check that $b\nu(\sigma_2) = \nu(\mathfrak{m}_S)$. Compute $C_5$ and the map $\sigma_{A_0}$ of Theorem 11.26.3 for $J = 0$.
2. Let $R''$ be a regular local ring with residue field $k$, the maximal ideal $\mathfrak{m}''$ and a regular system of parameters $w, w_2, y'$. Let $1 \le \gamma < b \le b'$ and $0 \le \mu \le 2\gamma$ be integers, and let $I = (w^b\varepsilon, w^{b'}\varepsilon', w^\gamma y')R''$ with units $\varepsilon, \varepsilon'$. Show that $I^2 \subseteq w^\mu\mathfrak{m}''$. Conclude that in the proof of Theorem 11.26.3 the depth is at most $2$ when $1 \le \gamma < b$. For $b = 2$, $\gamma = 1$ and $\mu = 2$, show that $I \not\subseteq w^\mu\mathfrak{m}''$, and compare with the bound of Lemma 11.25.4, part 4.
3. In Example 11.26.6, take the stage $P_{3,0}$. Show that $u = \sigma_1$ and $v = \tau_1$ are $\sigma_3^4$ and $\sigma_3^6$ times units of $P_{3,0}$, so $b = 4$. Show that $J_{\{\sigma_3\}}(h) = \sigma_3^{20}P_{3,0}$, and that the depth of the datum is again $6$.
4. Let $p$ be odd and $h = x + x^pz/(1 - x^py)$. Show that $h$ satisfies the hypotheses of Corollary 11.26.5, and compute $g$ and $g'$. Now let $h = x + x^pz/y$. Show that $G = Xz/y$ has $\nu(G) \ge 6$ but does not lie in $k[X, y, z]_{(X, y, z)}$, and that the polynomial $g$ built from $P = Xz$ and $Q = y$ has $\nu(g'(X)) > 0$.
5. Let $q_1 = 3$ and $J = 0$. On the ring $P'_0$ with the divisor $\{w_1, w_2\} = \{\sigma_1, \sigma_0/\sigma_1\}$, show that $u = w_1w_2$ and $v = w_1^2w_2$. Let $R''$ be a regular local ring with $T \subseteq R''$ and a regular system of parameters $w_1, w_2, y'$, let $t = w_1^{\gamma_1}y'$ be an element of $\mathfrak{m}_T$, and let $\alpha \in \mathbb{N}^2$ with $\alpha_2 \ge 1$. Show that $\rho(T, R'', \{w_1, w_2\}, \alpha) = \infty$.

### What this section does not prove

- It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ or $\mathrm{MJ}(F, \nu)$ for any pair with $s \ge 1$ and a value group that is not finitely generated, not even $\mathrm{MJ}_{\mathrm{ins}}$ at the level $q = p$. The fields of Problem 11.24.6 that Corollary 11.26.5 does not reach stay open (Problem 11.26.7). So Lemma 11.20.2 and Proposition 11.6.2 give nothing new, and the section gives no new case of local uniformization or of Target T7. Local uniformization for the pairs of Proposition 11.19.11 is elementary (Corollary 11.20.7, part 1), and for $n = 3$ it is known [CP08], [CP09].
- It treats only odd $p$. For $p = 2$ no surface system is known for the fields of Corollary 11.26.5.
- It proves (BD) only for the surface charts of Lemma 11.26.1, not for the set of all regular models of $M_0$, and not for fields without a surface system.
- It does not solve parts 2 and 3 of Problem 11.25.12. It does not show that the transfer fails without (BD).
- It gives nothing in the cells 4 and 5. (BD) is still not known for any pair there, and for the pairs of Definition 11.22.1 we have not checked it.
- It does not prove Theorem 11.23.3, Lemma 11.23.2, Lemma 11.21.6, Theorem 11.19.7, Corollary 11.19.9, Lemma 11.25.4, Theorem 11.25.5 or Corollary 11.25.11. It uses them.

### Status

- Lemmas 11.26.1 and 11.26.2, Theorem 11.26.3, Corollaries 11.26.4 and 11.26.5 and Example 11.26.6 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof.
- Theorem 11.26.3 rests on Theorem 11.23.3 and through it on Theorem 11.21.9, Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6 and Theorem 11.11.9, on Lemma 11.21.6 through Lemma 11.23.2, part 3, and on Lemma 11.25.4. Corollaries 11.26.4 and 11.26.5 also rest on Theorem 11.25.5 and Corollary 11.25.11. These are results of this project that no outside referee has read.
- Problem 11.25.12, part 1, is solved by Theorem 11.26.3. Its parts 2 and 3 stay open. Problem 11.26.7 is open in this handbook.
- The exponents of Lemma 11.26.2 for $q_1 \in \{1, 3, 5, 7\}$ and four levels, the constants $C_{q_1}$, the depth bounds of the proof of Theorem 11.26.3 and of Exercise 2 in a monomial model of $R''$ (1260 cases), the case analysis of the value bound, the identities of Example 11.26.6, and the Hensel identities of Corollary 11.26.5 for random $P, Q$ over $\mathbb{F}_p$ with $p \in \{3, 5, 7\}$ and for the fields of its parts 1 and 2 were checked by a computer with sympy. This check is part of this project. It is not an outside referee.
- A referee check of this section made these corrections. The remark after Theorem 11.26.3 said that a linear growth of the bound is needed and that the proof uses the rational rank one of $\Gamma_L$ only through Corollary 11.19.9. Example 11.25.7 shows only that a bound cannot be constant in general, and Lemma 11.26.2 also uses the explicit quadratic sequence of Lemma 11.23.2, part 2. The remark after Lemma 11.26.2 now says why the rational rank $2$ case of the remark after Corollary 11.25.6 does not occur. The remark after Example 11.26.6 now explains the gap between the bound $24$ and the depth $6$ correctly. The remark after Corollary 11.26.5 said that parts 1 and 2 of Problem 11.24.6 are solved for some fields, and it now says that the corollary proves these fields and that the parts are not solved in full. The solution to Exercise 11.26.3 used $\nu(\mathfrak{m}_S)$ in place of $\nu(\mathfrak{m}_T)$ of Lemma 11.25.4, part 4. No statement needed a weaker form, and Theorem 11.26.3 and Corollary 11.26.5 hold as stated.
- Nothing in this section is in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

### Notes and references

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through the quadratic sequence of Lemma 11.11.1 and Lemma 11.11.5, in Lemma 11.26.2 and, through Lemma 11.19.6, in Theorem 11.26.3.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, in Lemma 11.26.1 and, through Lemma 11.25.4, in Theorem 11.26.3 and Exercise 5.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through Proposition 11.19.11, the completion of $(K, \nu)$, and through Section 3.45, the henselization in Corollary 11.26.4.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, in the introduction, Problem 11.26.7 and the list of what the section does not prove.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned: as for [CP08].
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Mentioned: through Lemma 11.20.2, in Problem 11.26.7.
- The choice of a stage of a quadratic sequence where one exceptional curve passes through the center, so that the maximal ideal of the first ring becomes a power of this curve, is standard for surfaces. We do not cite a source for the form used here, and we do not claim that the idea is new.
