---
title: Reductions of the step by a p-th root
nodes: []
sources: [KK09, Tei14, CP19, CJS20, Tem13, KK05, KR23, CKR25, San17, CP04, Kuh10, Hir17, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Reductions of the step by a $p$-th root

Section 7.6 collected what is known on (UP$_m$), the step by a $p$-th root, for $m \ge 3$. This section gives the results of a second research round on the same question. When this section was written, the answer to the question was unknown. (UP$_m$) for $m \ge 3$ was open, and this section does not prove it, for any $m \ge 3$ and for any field of the open class that Chapter 6 did not already settle. What the section gives is reductions, partial results, conjectures and obstructions. Section 7.14 later proves (UP$_m$) for each $m$ (Theorem 7.14.1, part 2), as a result of this project that no outside expert has read.

The round had five research notes, which we call R1 to R5. Each note had one referee who did not write it, and who read each proof step and each citation. We use only the results that the referee marked as verified, or as verified with fixes. Each fix is applied in the text below. Where a result of a note restates or generalizes an item of this handbook, we say so and cite the item. A conjecture of a note appears here as a Conjecture, and a heuristic appears as a Remark. Each new statement with a proof has the status line "a claim with a written proof, checked by one referee". We do not repeat the results of Section 7.6. We cite them.

The section has six parts.

1. The literature (R1). We explain why each known theorem misses (UP$_m$). The main point is that local uniformization is not henselian rationality, and we name the exact missing step in dimension $4$ for each route.
2. The defect class (R2). We define a class of a purely inseparable immediate step, in the spirit of the independent and dependent defect of Kuhlmann and Rzepka [KR23], and we show that it does not separate the easy elements from the hard ones.
3. The normal form route (R3). We give the shape of an induction on the essential rank, a criterion that uses one system, the tame descent of the vector, and a solution of Problem 6.29.24 for two terms when $p$ does not divide $n$.
4. Descent (R4). We show that (UP$_m$) is equivalent to a descent statement (D$_m$), we give a criterion by a principal module of logarithmic derivations, and we state Conjecture (J$_m$).
5. The norm (R5). We give graded and flag criteria for orthogonal bases, the reduction to a family of elements $g_\lambda$, and a test by inversions.
6. A closing part. All routes meet at one problem in dimension $m + 1$. We list the conjectures that would imply (UP$_m$) and the open problems.

This section is the second research round on item C6 of the checklist of tamnd/singularity-handbook#715.

### Setting and notation

We use the Setting and notation of Section 7.6. So $k$ is an algebraically closed field of characteristic $p > 0$, and $\mathbb{F}$ is a rational complete field of rational rank $m \ge 1$ of the analytic regime, with value group $\Gamma$ and $s_{\mathbb{F}} = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$. We put $N = m + 1$. The set of good elements is $\mathcal{G}(\mathbb{F})$, written $\mathcal{S}$ in Chapter 6, and $\operatorname{dist}(c) = \sup_{b \in \mathbb{F}}\nu(c - b^p)$, written $d(c)$ in Chapter 6. A *system* is a rational coordinate system $\zeta = (\zeta_0, \dots, \zeta_m) = (T, X_1, \dots, X_m)$, with $\tau_l = \nu(\zeta_l)$, dual derivations $D_0, \dots, D_m$ and distances $\delta_l = \operatorname{dist}(\zeta_l)$. We put $\Lambda_\zeta = \sum_l\mathbb{Z}\tau_l \subseteq \Gamma$. Attained, immediate and ramified elements are those of Definition 7.6.1. The norm $|\omega|$ on $\Omega_{\mathbb{F}}$ is that of Theorem 7.6.4, directions $c' \parallel c$ are those of Definition 7.6.5, and the graded pieces $V_\gamma$ and $E_\gamma$ are those of Section 7.6 before Theorem 7.6.7.

For the hypersurface form we use Proposition 7.7.22. There $R = k(y_1, \dots, y_m, T)$ is as in Definition 7.4.26, part 2, $c \in k[y, T] \setminus k[y^p, T^p]$, and $L_c = R(c^{1/p})$ is the function field of the hypersurface $W^p = c$. HR, M and the good ring are those of Section 7.5, and LU means local uniformization of $\nu$, a regular center on some model.

### The literature, and why each known theorem misses

The handbook knows three facts on the relation of (UP$_m$) to the usual statements of resolution.

- By Proposition 7.7.22, part 1, (UP$_m$) holds if and only if HR($L_c$) holds for every $R$ and every $c$. By part 2, M($L_c$) for every $R$ and $c$ is enough.
- By Theorem 7.5.36, HR, M and the good ring are equivalent. LU is not on this list.
- By Proposition 7.7.22, part 3, (UP$_m$) implies LU on each $L_c$. The converse is not known. Section 7.5 does not show that LU implies M.

So a theorem that gives only LU on $L_c$ leaves one step open: from LU on $L_c$ for every $R$ and $c$ to HR($L_c$), or to M($L_c$), or to a good ring. We call this the *step from LU to HR*. In this part we show that each published theorem we know either does not apply to $L_c$ or gives at most LU. The proofs of (UP$_1$) and (UP$_2$) in this handbook do not go through LU. (UP$_1$) is Theorem 7.7.15, by Giraud's normal forms. (UP$_2$) is Corollary 7.7.21, through Theorem 7.7.18, which is M in transcendence degree at most $3$ and rests on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4]. Theorem 1.5 of [CP19] is not used there.

#### No dense subfield of small transcendence degree

For the next lemma we use the notation of Section 7.2: the field $\Omega$, the closure $C_z$ of $\widetilde{k(z)}$ in $\Omega$ for $z \in F^m$, and $d = d(F)$ with $[\hat F : \hat F^p] = p^d$.

**Lemma 7.10.1 (no dense subfield of small transcendence degree).** Let $(F, \nu)$ be in the Setting, with rational rank $m$ and $d(F) = m + 1$. Let $F_0 \subseteq F$ be a subfield with $k \subseteq F_0$.

1. If $\operatorname{trdeg}_kF_0 \le m$, then $F$ is not contained in the closure of $F_0$ in $\Omega$.
2. If $\nu$ is an Abhyankar valuation on $F_0$ over $k$, that is $\operatorname{trdeg}_kF_0 = \operatorname{rr}(\nu F_0) + \operatorname{trdeg}_k(F_0\nu) < \infty$, then $\operatorname{trdeg}_kF_0 \le m$.
3. Let $R$ and $c$ be as in Proposition 7.7.22. Then $d(L_c) = m + 1$, and $L_c$ is not contained in the completion of any subfield $F_0 \supseteq k$ of $L_c$ on which $\nu$ is an Abhyankar valuation over $k$.

Status: a claim with a written proof, checked by one referee. From R1. It depends on Corollary 7.2.13 and Proposition 7.7.22, with their status. No outside expert has read it.

This statement is not in Lean.

The idea. A subfield of transcendence degree at most $m$ has its closure inside some $C_z$, and Corollary 7.2.13 says that a field inside some $C_z$ has $d \le m$.

*Proof.* (1) Put $r = \operatorname{trdeg}_kF_0 \le m$. Choose a transcendence basis $z_1, \dots, z_r$ of $F_0$ over $k$, and put $z_i = 0$ for $r < i \le m$. Then $z \in F^m$ and $k(z) = k(z_1, \dots, z_r)$. The field $F_0$ is algebraic over $k(z)$, so $F_0 \subseteq \widetilde{k(z)}$. The field $C_z$ is closed and contains $\widetilde{k(z)}$, so it contains the closure of $F_0$. If $F$ were in the closure of $F_0$, then $F \subseteq C_z$, and Corollary 7.2.13 would give $d \le m$. This is false. Corollary 7.2.13 asks for no independence of $z$, so the zeros do no harm.

(2) The residue field $F_0\nu$ lies between $k$ and $F\nu = k$, so it is $k$. The group $\nu F_0$ lies in $\Gamma_F$, which has rational rank $m$. So $\operatorname{trdeg}_kF_0 = \operatorname{rr}(\nu F_0) \le m$.

(3) Put $\theta = c^{1/p}$. If $\theta \in \hat R$, then $R \subseteq L_c \subseteq \hat R$, so $\hat L_c = \hat R$. If $\theta \notin \hat R$, then $\hat R(\theta) = \bigoplus_{i<p}\hat R\theta^i$ is complete by (F1). Over the complete field $\hat R$ of rank one, the topology of this finite extension is the product topology. So $L_c = \bigoplus_{i<p}R\theta^i$ is dense in it, and $\hat L_c = \hat R(\theta)$. A finite extension $E'$ of a field $E$ of characteristic $p$ has $[E' : E'^p] = [E : E^p]$: compute $[E' : E^p]$ through $E$ and through $E'^p$, and use $[E'^p : E^p] = [E' : E]$. So in both cases $[\hat L_c : \hat L_c^p] = p^{m+1}$, that is $d(L_c) = m + 1$. By Proposition 7.7.22, $L_c$ is in the Setting. Now let $F_0 \subseteq L_c$ be a subfield with $k \subseteq F_0$ on which $\nu$ is Abhyankar over $k$. Part 2 gives $\operatorname{trdeg}_kF_0 \le m$, and part 1 for $F = L_c$ shows that $L_c$ is not in the closure of $F_0$. This closure is the completion of $(F_0, \nu)$ inside $\hat L_c$. $\square$

So [KK09, Theorem 1.5], which uniformizes a place that lies in the completion of an Abhyankar subfunction field, never applies to $L_c$ with the base field $k$. The paper [KK09] allows a valued base field $K$. For a base $K \subset L_c$ with $\operatorname{trdeg}_kK > \operatorname{rr}(\nu K)$ the field $L_c$ can be Abhyankar relative to $K$. An example is $K = k(T, y_1)$ when $\nu(T) \in \mathbb{Q}\nu(y_1)$: then $\operatorname{trdeg}_KL_c = m - 1 = \operatorname{rr}(\nu L_c/\nu K)$. But the conclusion is then a uniformization over the valuation ring of $K$. It is not LU over $k$. So [KK09, Theorem 1.5] never applies with the base $k$, and with a nontrivially valued base it gives no LU over $k$. We make no claim on a converse. When $d \le m$, Corollary 7.2.18 gives $F \subseteq C_x$, but $C_x$ is the closure of an infinite algebraic extension of $k(x)$, not of a subfield of $F$.

#### The implicit prime

**Lemma 7.10.2 (the implicit prime in the analytic regime).** Let $(F, \nu)$ be a function field over $k$ in the Setting with $\operatorname{trdeg}_kF = m + 1$ and $d(F) = m + 1$, for example $F = R$ or $F = L_c$ (Lemma 7.10.1, part 3). Let $A \subseteq F$ be a local domain, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$. Let $\varphi : \hat A \to \hat F$ be the continuous extension of the inclusion $A \subseteq F$, and let $H = \ker\varphi$.

1. The map $\varphi$ exists, and $H$ is the implicit prime ideal $\bigcap_\beta P_\beta\hat A$, where $P_\beta = \{a \in A : \nu(a) \ge \beta\}$.
2. $\dim\hat A/H = \dim A = m + 1$.
3. The valuation $\nu$ is not Abhyankar on $\hat A/H$: its rational rank is $m < m + 1$.
4. If $\hat A$ is a domain, then $H = 0$. This holds for $A = k[y, T]_{(y,T)}$, so $k[[y, T]] \subseteq \hat R$. It holds for $A = k[y, T, W]_{(y,T,W)}/(W^p - c)$ when $\nu(y_i) > 0$, $\nu(T) > 0$, $c(0) = 0$ and $c \notin \hat R^p$.

Status: a claim with a written proof, checked by one referee. From R1, where the referee asked for this argument and the note then added it. It uses the Cohen structure theorem and the dimension inequality [Mat], and the fact behind (F1). No outside expert has read it.

This statement is not in Lean.

The idea. The completion modulo $H$ is a complete local domain of dimension $r$ inside $\hat F$. Its fraction field has $p$-degree $p^r$, and it is dense in $\hat F$, which has $p$-degree $p^{m+1}$. Density cannot raise the $p$-degree, so $r = m + 1$.

*Proof.* (1) The field $A/\mathfrak{m}_A$ lies between $k$ and $F\nu = k$, so it is $k$. Let $\mu > 0$ be the least value of a finite set of generators of $\mathfrak{m}_A$. Then $\nu \ge n\mu$ on $\mathfrak{m}_A^n$. So $\mathfrak{m}_A$-adic Cauchy sequences are $\nu$-Cauchy, and $\varphi$ exists because $\hat F$ is complete. Since $\hat F$ is a field, $H$ is prime. If $x \in P_\beta\hat A$, then $x = \sum_ia_ix_i$ with $a_i \in P_\beta$ and $\nu(\varphi(x_i)) \ge 0$, so $\nu(\varphi(x)) \ge \beta$. So $\bigcap_\beta P_\beta\hat A \subseteq H$. Conversely let $x \in H$. Write $x = a_n + r_n$ with $a_n \in A$ and $r_n \in \mathfrak{m}_A^n\hat A$. Then $\nu(a_n) = \nu(-\varphi(r_n)) \ge n\mu$, so $x \in P_{n\mu}\hat A$ for each $n$.

(2) Put $B = \hat A/H$ and $r = \dim B$. Then $r \le \dim\hat A = \dim A \le \operatorname{trdeg}_kF = m + 1$. By the Cohen structure theorem, $B$ is finite over a power series ring $k[[z_1, \dots, z_r]]$, so $E = \operatorname{Frac}B$ is finite over $k((z))$. The ring $k[[z]]$ is free over $k[[z^p]] = k[[z]]^p$ on the monomials $z^\alpha$ with $0 \le \alpha_i < p$, since $k$ is perfect. So $[k((z)) : k((z))^p] = p^r$, and $[E : E^p] = p^r$ by the fact on finite extensions in the proof of Lemma 7.10.1, part 3. The map $A \to \hat A$ is injective, and $\varphi$ is the inclusion on $A$, so $A \cap H = 0$. Hence $F \subseteq E \subseteq \hat F$, and $E$ is dense in $\hat F$. Let $b_1, \dots, b_{p^r}$ span $E$ over $E^p$. Then $V = \sum_j\hat F^pb_j$ is a finite dimensional space over $\hat F^p$. The field $\hat F^p$ is complete, because the Frobenius map multiplies values by $p$. A finite dimensional normed space over a complete field of rank one is complete, which is the fact behind (F1). So $V$ is closed. It contains $\sum_jE^pb_j = E$, which is dense. So $V = \hat F$, and $p^{m+1} = [\hat F : \hat F^p] \le p^r$. So $r = m + 1$.

(3) On $B$ the valuation has residue field $k$ and a value group of rational rank $m$. So the rational rank plus the residue transcendence degree is $m < m + 1 = \dim B$.

(4) If $\hat A$ is a domain and $H \ne 0$, then $\dim\hat A/H \le \dim\hat A - 1 = m$, against part 2. The ring $k[[y, T]]$ is a domain, so $H = 0$ and $k[[y, T]] \to \hat R$ is injective. Put $K' = k((y, T)) \subseteq \hat R$. For the hypersurface, $c(0) = 0$ and the Weierstrass division theorem give $\hat A = k[[y, T]][W]/(W^p - c)$, which is free over $k[[y, T]]$ on $1, W, \dots, W^{p-1}$. Since $c \notin \hat R^p \supseteq K'^p$, the polynomial $W^p - c$ is irreducible over $K'$ by (R1). So $\hat A$ embeds in the field $K'[W]/(W^p - c)$, and it is a domain. $\square$

So the hypersurface ring of $L_c$ at the origin has the implicit prime $0$ and the embedding dimension $m + 2$ when $c \in (y, T)^2$. Its valuation is never Abhyankar. By [Tei14, Theorem 7.21], the semigroup of a rational valuation on a complete equicharacteristic local domain with algebraically closed residue field is quasi finitely generated only in the Abhyankar case. So the graded ring of $\nu$ on $\hat A/H$ is never finitely generated, and [Tei14, Theorem 5.3] never applies. We quote these two results of [Tei14] and did not check them again.

#### The natural projection has defect $p$

We use the multiplicative defect of Ostrowski: for a finite extension $L | K$ with a unique extension of $\nu$, the defect is $[L^h : K^h]/(ef)$, where $e$ and $f$ are the ramification index and the residue degree. This is the convention of Cutkosky, Mourtada and Teissier [CMT21, equation (1)]. The paper [CM19, Section 3] uses an exponent, defined only for separable extensions.

**Lemma 7.10.3 (the natural projection has defect $p$).** Let $R = k(y, T)$ with $\hat R = \mathbb{F}$ in the analytic regime. Let $c \in R$ with $c \notin \mathbb{F}^p$ and $c$ immediate as an element of $\mathbb{F}$, and put $\theta = c^{1/p}$.

1. The extension $L_c | R$ is immediate of degree $p$, and its defect is $p$.
2. Assume $\nu(y_i) > 0$ and $\nu(T) > 0$, and put $K' = k((y, T)) \subseteq \mathbb{F}$ (Lemma 7.10.2, part 4). Then $K'[W]/(W^p - c) \cong K'(\theta)$ is immediate of degree $p$ over $K'$, and its defect is $p$.

Status: a claim with a written proof, checked by one referee. From R1, with the referee's fix on the defect convention. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The field $\mathbb{F}$ is complete of rank one, so it is henselian and contains a henselization $R^h$ of $R$ (Lemma 3.52.1). Completion keeps the value group and the residue field (F4), so $\Gamma_R = \Gamma$ and $R\nu = k$. Since $c$ is immediate, $\Gamma_{\mathbb{F}(\theta)} = \Gamma$. From $R \subseteq L_c \subseteq \mathbb{F}(\theta)$ we get $\Gamma_{L_c} = \Gamma$, so $e = 1$. All residue fields are $k$, so $f = 1$. Since $\theta \notin \mathbb{F} \supseteq R^h$ and $\theta^p \in R^h$, we have $[R^h(\theta) : R^h] = p$ by (R1). The extension of $\nu$ to $L_c$ is unique, because $L_c | R$ is purely inseparable. So the defect is $p/(ef) = p$.

(2) The same argument works with $K'$ in place of $R$. We have $\Gamma = \Gamma_R \subseteq \nu K' \subseteq \Gamma$, and $K'(\theta) \subseteq \mathbb{F}(\theta)$ has value group $\Gamma$ and residue field $k$. The field $\mathbb{F}$ contains a henselization $K'^h$, so $\theta \notin K'^h$ and $[K'^h(\theta) : K'^h] = p$. $\square$

So the projection methods of [CM19] and [San17] fail on the natural projection of $L_c$ to $R$. [CM19, Section 6] assumes that the projection is separable, which fails first. Its Theorem 7.1 also needs defect exponent $0$, and here the exponent is $1$. [San17, Theorem 6.5] needs a defectless last projection $k((x_1, \dots, x_{l-1})) \subset k((x_1, \dots, x_{l-1}))[x_l]/H$. By Lemma 7.10.2, part 4, and Lemma 7.10.3, part 2, the coordinate $x_l = W$ gives defect $p$. We do not know the defect of the separable projections, for example to $k(y, W)$ when $\partial c/\partial T \ne 0$.

#### The immediate distances

The next lemma uses the work of Blaszczok and Kuhlmann [BK18] on the number of distinct distances. An element $b'$ of an extension of $\mathbb{F}$ is *weakly immediate* if the set $\nu(b' - \mathbb{F})$ has no maximum. The number $\operatorname{ndd}(\mathbb{F}^{1/p} | \mathbb{F})$ is the least number $n$ of weakly immediate elements $a_1, \dots, a_n$ such that the distance of each weakly immediate $b'$ differs from the distance of some $a_i$ by an element of $\Gamma$ [BK18, Section 3]. We quote [BK18, Proposition 20]: this number is at most the exponent of the defect of $\mathbb{F}^{1/p} | \mathbb{F}$.

**Lemma 7.10.4 (the immediate distances).** Let $\Delta_{\mathrm{imm}}$ be the set of the distances $\operatorname{dist}(c)$ of the immediate elements $c$ of $\mathbb{F}$. Then $\Delta_{\mathrm{imm}}$ meets at most $m + 1 - s_{\mathbb{F}}$ cosets of $p\Gamma$ in $\mathbb{R}$.

Status: a claim with a written proof, checked by one referee. From R1. It rests on the quoted [BK18, Proposition 20], whose proof uses Lemma 11 and Proposition 18 of [BK18]. Neither the note nor the referee checked those two line by line. No outside expert has read it.

This statement is not in Lean.

*Proof.* Fix the unique extension of $\nu$ to $\mathbb{F}^{1/p}$. Let $b' \in \mathbb{F}^{1/p} \setminus \mathbb{F}$ and $c = b'^p$. For $b \in \mathbb{F}$ we have $\nu(c - b^p) = p\nu(b' - b)$. So $\nu(c - \mathbb{F}^p) = p\,\nu(b' - \mathbb{F})$, one set has a maximum if and only if the other has one, and $\operatorname{dist}(c) = p\delta_{b'}$ with $\delta_{b'} = \sup\nu(b' - \mathbb{F})$, as in Proposition 7.6.2, part 1. So $b'$ is weakly immediate if and only if $c$ is not attained, that is, by Proposition 7.6.2, part 2, if and only if $c$ is immediate. Each $c \in \mathbb{F} \setminus \mathbb{F}^p$ arises in this way from $b' = c^{1/p}$.

In rank one, the distance of [BK18], a cut in $\mathbb{Q} \otimes \Gamma$, is given by the real number $\delta_{b'}$. The number is finite, because $\mathbb{F}$ is complete, so closed in $\mathbb{F}^{1/p}$, and $b' \notin \mathbb{F}$.

Now $[\mathbb{F}^{1/p} : \mathbb{F}] = p^{m+1}$ is finite, which is the standing assumption of [BK18, Section 4]. The value group of $\mathbb{F}^{1/p}$ is $\frac1p\Gamma$, so $e = [\Gamma : p\Gamma] = p^{s_{\mathbb{F}}}$. The residue field is $k^{1/p} = k$, so $f = 1$. So the defect is $p^{m+1-s_{\mathbb{F}}}$, and [BK18, Proposition 20] gives weakly immediate $a_1, \dots, a_n$ with $n \le m + 1 - s_{\mathbb{F}}$ such that each weakly immediate $b'$ has $\delta_{b'} - \delta_{a_i} \in \Gamma$ for some $i$. Multiply by $p$. Each element of $\Delta_{\mathrm{imm}}$ lies in one of the $n$ cosets $p\delta_{a_i} + p\Gamma$. $\square$

Theorem 7.6.7, part 4, gives at most $(m + 1)p^{s_{\mathbb{F}}}$ cosets of $p\Gamma$ for all distances. Lemma 7.10.4 is sharper for the immediate part when $s_{\mathbb{F}} \ge 1$, and gives nothing new when $s_{\mathbb{F}} = 0$. For $m = 2$ and $s_{\mathbb{F}} = 2$ it gives one coset. This agrees with Remark 6.11.14, part 1, by which such a field has no open core. The lemma decides no element.

#### Defect $p$ where everything is known

**Example 7.10.5 (defect $p$ for $m = 1$; F. K. Schmidt, [CMT21, Example 8.3]).** Let $s \in tk[[t]]$ be transcendental over $k(t)$. On $R = k(x, y)$ put $\nu(g) = \operatorname{ord}_tg(t, s^p)$, and let $c = y$. The element $s^p$ is transcendental over $k(t)$, so $x \mapsto t$, $y \mapsto s^p$ embeds $R$ in $k((t))$, and $\nu$ is a valuation with value group $\mathbb{Z}$ and residue field $k$. The map $\theta = y^{1/p} \mapsto s$ embeds $L_c = R(\theta)$ in $k((t))$, so $L_c | R$ is immediate of degree $p$. The henselization $R^h$ is separable algebraic over $R$, so $R^h \cap R^{1/p} = R$ and $\theta \notin R^h$. So the defect is $p$. The closure of $R$ in $k((t))$ contains the closure of $k(t)$, which is $k((t))$. So $\hat R = k((t))$, $d(R) = 1 = m$, and $c = s^p \in \hat R^p$. The field is outside the analytic regime.

Status: an example with a written check, checked by one referee. The attribution to [CMT21, Example 8.3] was checked by the referee.

This statement is not in Lean.

Here LU is known, by Abhyankar's theorem on surfaces and by Theorem 7.3.12, and the natural projection still has defect $p$. In the same way, ElHitti and Ghezzi showed that a dependent Artin-Schreier defect extension occurs in the example of Cutkosky and Piltant [CP04, Theorem 7.38] on a surface, where LU is known. Inside the analytic regime with $m = 1$, Lemma 7.10.3 gives defect $p$ for each immediate $c$, and (UP$_1$) holds by Theorem 7.7.15.

**Remark 7.10.6 (heuristic: the defect of a projection is not the obstruction).** Example 7.10.5 and the case $m = 1$ suggest that the defect of a projection obstructs the projection algorithms, not LU or HR. This is a heuristic. We have not tested it inside the analytic regime beyond the consistency check for $m = 1$.

#### The ranked list and the missing step in dimension four

We now list the known theorems closest to (UP$_3$). For each we name what is missing in dimension $4$, the dimension of $L_c$ for $m = 3$. Each route that gives only LU has the extra missing step from LU to HR. We found no source that proves that step.

**Remark 7.10.7 (the known theorems and the missing steps).** We rank the routes from the closest.

1. *The route of this handbook for $m = 2$.* Theorem 7.7.18, which is Theorem 3.48.7, gives M in transcendence degree at most $3$ from [CP19, Theorem 1.1] and [CJS20, Corollary 0.4]. This is the only route known to give (UP$_m$) itself, through M and Proposition 7.7.22, part 2. Missing for $m = 3$: resolution of quasi-excellent schemes of dimension $4$ in characteristic $p$, or embedded resolution in dimension $4$, as the input from which M in transcendence degree $4$ could follow as in Theorem 3.48.7. Both are open. We do not claim which of the two inputs is enough.
2. *[CP19, Theorem 1.5], case (i).* For an excellent regular local ring $S$ of dimension $n = 3$ and $h = X^p - f$, it makes each valuation centered at the maximal ideal regular after finitely many Hironaka permissible blowing ups. With $n = m + 1$ this is LU on $L_c$ for $m = 2$. Missing for $m = 3$: the statement for $n = 4$, that is the Projection Theorem [CP19, Theorem 5.5] with an ambient space of dimension $5$, which the authors call far out of reach in higher dimensions, and the condition (E) of [CP19, Lemma 4.14 and Corollary 4.19] in dimension $4$. [CP19, Remark 1.8 and Example 3.18] show that one ingredient, making arcs permissible by quadratic transforms, fails for $n \ge 4$. Missing in addition: the step from LU to HR.
3. *[Tem13, Theorem 1.3.2].* Through Theorem 7.4.19 it gives HR after a finite purely inseparable extension of the base. Missing: the descent through one purely inseparable step of degree $p$. [Tem13, Remark 1.3.5] reduces LU for all valuations to the hypersurfaces $t^p = f$. Our case is the subclass of rank one, residue field $k$ and rational rank $m$, and it asks for HR, not LU. So that hypersurface problem contains the case needed for (UP$_m$). It is not (UP$_m$) itself.
4. *[CM19, Theorem 7.1] and [San17, Theorem 6.5], projection methods for LU.* Missing: LU for all local domains in dimension $m + 1 = 4$, which is open (Cutkosky [Cut22, Section 1.1]); a defectless projection, separable for [CM19], while the natural one has defect $p$ (Lemmas 7.10.2 and 7.10.3); and the step from LU to HR, since their conclusion is LU.
5. *Kuhlmann [ER2, Theorems 1.2, 1.3 and 1.6], HR in transcendence degree $1$.* Over the base $K = k(y_1, \dots, y_m)^h$ the field $K.L_c$ has transcendence degree $1$. But $K$ is imperfect and not separably tame: the separable equation $a^p - a = 1/y_1$ has ramification index $p$. Theorems 1.2 and 1.3 also need an immediate function field, and $K.L_c | K$ is not immediate when $\nu(T) \notin \bigoplus_i\mathbb{Z}\nu(y_i)$. Theorem 1.6 needs a finite extension of the base, and the descent back through a purely inseparable step is again the open step.
6. *[KK09, Theorem 1.5], [Tei14, Theorem 5.3] and [Cut22, Theorems 1.1 to 1.3], Abhyankar valuations.* They never apply: Lemma 7.10.1 for [KK09] with the base $k$, and Lemma 7.10.2 for [Tei14] and [Cut22]. Missing: a theory of LU for non-Abhyankar rational valuations, such as the program of Teissier with overweight deformations. It would also give LU only.
7. *Dutta and Ghosh [DG26, Theorem 1.6 and Corollary 9.1].* They assume a perfect base and $p$ odd. Missing: the whole theory over an imperfect base.
8. *[BK18, Proposition 20] and [KR23, Theorem 1.10 and Proposition 1.14].* They classify and count. Missing: any passage from distances to goodness. Lemma 7.10.4 is what they give here.

The ranking, and the claim that the step from LU to HR is at least as hard as the extended LU in dimension $4$ that [CM19] calls unknown, are heuristic. Three preprints claim resolution in characteristic $p$ in all dimensions: Hironaka [Hir17], Hu (arXiv 2203.03842) and Tian (arXiv 2608.20066). None is refereed, and we found no independent check of any of them. We do not cite them as proofs. If one were correct, it could give the input of item 1, but we did not check that M would follow.

Status: a remark. The facts on each cited theorem were checked by one referee against the sources. The ranking and the comparison of difficulty are heuristic.

### The defect class of a purely inseparable step

This part asks whether the type of the immediate extension $\mathbb{F}(c^{1/p}) | \mathbb{F}$ decides goodness, in the way the independent and dependent defect of [KR23] sorts Artin-Schreier extensions. The answer is no. On the way we remove Section 3.50 from the ramified case for many fields.

Recall the audit of Proposition 7.6.2: only part 3 of it uses Section 3.50, through Proposition 7.4.28, part 5. Parts 1, 2 and 6 are elementary, and parts 4 and 5 use Section 3.50 only through part 3. We say that a proof is *without Section 3.50* if it uses no result whose status line cites Proposition 7.4.28, part 5, Proposition 6.11.11, part 5, Section 3.50 or Theorem 3.47.2.

#### Ramified elements without Section 3.50

**Lemma 7.10.8 (distances of ramified elements).** If $c$ is ramified, then $\operatorname{dist}(c) \in \Gamma \setminus p\Gamma$. So if $\operatorname{dist}(c) \in p\Gamma$ or $\operatorname{dist}(c) \notin \Gamma$, then $c$ is immediate.

Status: a claim with a written proof, checked by one referee. From R2. It does not use Section 3.50.

This statement is not in Lean.

*Proof.* By Proposition 7.6.2, part 2, $c$ is attained, so $\operatorname{dist}(c) = \nu(c - b^p) \in \Gamma$ for some $b$, and by the step from (a) to (b) there this value is not in $p\Gamma$. $\square$

**Proposition 7.10.9 (the monomial class).** Let $\zeta$ be a system, and let $c, b \in \mathbb{F}$ with $\gamma = \nu(c - b^p) \in \Gamma \setminus p\Gamma$. Assume that $\gamma - \nu(\zeta^v) \in p\Gamma$ for some $v \in \mathbb{Z}^N$. Then $c$ is good. The proof is without Section 3.50.

Status: a claim with a written proof, checked by one referee. From R2. It generalizes Exercise 8 of Section 7.4, and it is the $p$-analogue of Remark 6.17.7. It depends on Lemma 6.12.6 and Corollary 6.15.6, with their status. Neither uses Section 3.50. No outside expert has read it.

This statement is not in Lean.

*Proof.* First, $c \notin \mathbb{F}^p$, since otherwise $\gamma \in p\Gamma \cup \{\infty\}$. And $v \notin p\mathbb{Z}^N$, since otherwise $\nu(\zeta^v) \in p\Gamma$ and then $\gamma \in p\Gamma$. Choose $e \in \mathbb{F}^\times$ with $p\nu(e) = \gamma - \nu(\zeta^v)$. Then $u = (c - b^p)/(e^p\zeta^v)$ has value $0$. Let $\lambda \in k^\times$ be its residue, and write $\lambda = \mu^p$ with $\mu \in k^\times$. Put $e' = \mu e$. Then
$$e'^{-p}(c - b^p) - \zeta^v = \zeta^v(u/\lambda - 1), \qquad \nu\bigl(e'^{-p}(c - b^p) - \zeta^v\bigr) > \nu(\zeta^v).$$
Since $\gamma \notin p\Gamma$, Lemma 7.4.29, part 2, gives $\operatorname{dist}(c) = \gamma$. So $\nu(\zeta^v) = \operatorname{dist}(c) - p\nu(e')$, and the display is the hypothesis of Corollary 6.15.6 with $G = \{\zeta^v\}$ and $c$ in the role of $s$. By Lemma 6.12.6, $\zeta^v$ is good, since $v \notin p\mathbb{Z}^N$. Corollary 6.15.6 shows that $c$ is good. $\square$

**Corollary 7.10.10 (fields with enough monomial values).** Assume that some system $\zeta$ has $\Gamma = \Lambda_\zeta + p\Gamma$. Then each ramified element of $\mathbb{F}$ is good, and each attained direction $A_C$ of Proposition 7.6.9, with $C \ne p\Gamma$, consists of good elements. In Corollary 7.6.13, part 2, the step from "not good" to "immediate" then holds. All of this is without Section 3.50.

Status: a claim with a written proof, checked by one referee. From R2, with the referee's fix: the transfer to the whole direction is stated with its source. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $c$ be ramified. Proposition 7.6.2, part 2, gives $b$ with $\gamma = \nu(c - b^p) \notin p\Gamma$. Write $\gamma = \sum_lv_l\tau_l + p\beta$ with $\beta \in \Gamma$. Then $\gamma - \nu(\zeta^v) \in p\Gamma$, and Proposition 7.10.9 applies. For $A_C$, the elementary part of Proposition 7.6.9, part 1, which uses only Lemma 7.4.29, part 2, and Theorem 7.6.7, part 1, shows that the elements with value in $C$ form one direction. Proposition 7.10.9 with $b = 0$ shows that one such element is good. Lemma 7.6.6, part 3, which uses Proposition 7.4.28, part 3, and Corollary 6.15.5 but not Section 3.50, passes goodness to the whole direction. The last claim is the contrapositive of the first. $\square$

**Proposition 7.10.11 (where Corollary 7.10.10 applies).**

1. The completions of the fields of Corollary 6.10.17, for $m \ge 2$. With the system $(t, x_1, \dots, x_m)$ the value group is $\Gamma = \mathbb{Z}[1/p] \oplus \bigoplus_{i\ge2}\mathbb{Z}\gamma_i$, and $p\Gamma = \mathbb{Z}[1/p] \oplus \bigoplus_{i\ge2}p\mathbb{Z}\gamma_i$. This includes the field of Example 7.8.13.
2. The spectator fields $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2 with $\Gamma_0 = p\Gamma_0$. By Proposition 6.16.4, parts 1 and 2, $\Gamma = \Gamma_0 \oplus \bigoplus_j\mathbb{Z}w_j$ with $w_j = \nu(y_j)$, and $p\Gamma = \Gamma_0 \oplus \bigoplus_jp\mathbb{Z}w_j$. Examples are the base of Section 6.20 with a spectator, the field of Corollary 6.31.13 and Example 7.6.16, the fields $\mathbb{F}_m\langle y\rangle$ of Section 6.32, and the field of Example 7.8.17.
3. The fields with $\Gamma = p\Gamma$, such as those of Sections 6.20, 6.22, 6.31 and 6.32. Here the statement is empty, since there are no ramified elements (Proposition 7.6.2, part 6).
4. The case $m = 1$ of Theorem 6.10.25. Here $1 \in \Gamma \subseteq \mathbb{Z}[1/\ell]$ and $s_{\mathbb{F}} = 1$, so $\Gamma = \mathbb{Z}\nu(x) + p\Gamma$.

Status: a claim with a written proof, checked by one referee. From R2. Part 2 is mostly a uniform restatement of Proposition 6.16.6, part 2, and Theorem 6.16.10, case 1. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The field satisfies Definition 6.11.7 by the proof of Corollary 6.10.17, and its value group is the one stated there. Since $p\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$ and $\gamma_i = \nu(x_i)$, we get $\Gamma = \Lambda_\zeta + p\Gamma$. (2) This is read off from Proposition 6.16.4, whose part 3 gives the analytic regime. Each listed base has $\Gamma_0 = p\Gamma_0$: $\Gamma_0 = \mathbb{Z}[1/p]$ in Theorem 6.20.15 and Example 7.8.17, $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2$ in Theorem 6.31.10, and $\Gamma = p\Gamma$ in Theorem 6.32.15, part 1. (4) We have $1/p \notin \mathbb{Z}[1/\ell]$, so $1 \notin p\Gamma$ and $\Gamma/p\Gamma = \mathbb{F}_p\cdot\bar 1$. $\square$

Example 7.8.13, part 1, agrees: $g_1 = x_2(1 + x_1)$ is ramified with $\nu(g_1) = \nu(x_2)$, and the handbook notes that its goodness does not use Proposition 7.4.28, part 5.

**Conjecture 7.10.12 (monomial classes).** For each $\mathbb{F}$ and each coset $C \ne p\Gamma$ of $p\Gamma$ in $\Gamma$ there are a system $\zeta$ and $v \in \mathbb{Z}^N$ with $\nu(\zeta^v) \in C$.

Status: a conjecture. It holds for the fields of Proposition 7.10.11. We have no proof and no heuristic beyond these examples.

This statement is not in Lean.

If Conjecture 7.10.12 holds, then Proposition 7.10.9, where the system may depend on the element, proves Proposition 7.6.2, part 3, and Proposition 7.6.9, part 1, without Section 3.50. The ramified half of (UP$_m$) would then rest on Lemma 6.12.6, Corollaries 6.15.5 and 6.15.6, Lemma 7.6.6, part 3, and Proposition 6.11.11, parts 1, 3 and 4. The moves we know do not reach new classes. A change $T \mapsto (\alpha T + \beta)/(\gamma T + \delta)$ over $k(X)$ gives systems by Lemma 7.6.10, but their values lie in $\Lambda_X + \mathbb{Z}\beta^*$, where $\beta^*$ is an attained best value of $\nu(T - b)$ with $b \in k(X)$, if one exists. Toric changes keep $\Lambda_\zeta$.

#### The defect class

Kuhlmann and Rzepka [KR23] define independent and dependent defect for Galois extensions of degree $p$. Cutkosky, Kuhlmann and Rzepka [CKR25] characterize the independent ones by Kähler differentials. Neither defines a type for a purely inseparable extension. In rank one the only proper convex subgroup is $\{0\}$, and a change $\theta \mapsto a\theta + b$ shifts the distance of $\theta$ by $\nu(a) \in \Gamma$. So only a class modulo $\Gamma$ can carry meaning. We use the following definition, which is new.

**Definition 7.10.13 (the defect class).** For $c \in \mathbb{F} \setminus \mathbb{F}^p$ put $\kappa(c) = \operatorname{dist}(c) + p\Gamma \in \mathbb{R}/p\Gamma$. By Proposition 7.6.2, part 1, this is $p$ times the class of $\operatorname{dist}(\theta, \mathbb{F})$ in $\mathbb{R}/\Gamma$. We call $c$, and for immediate $c$ also the extension $\mathbb{F}(c^{1/p}) | \mathbb{F}$:

1. *of class I*, or *independent*, if $\operatorname{dist}(c) \in p\Gamma$;
2. *of class II* if $\operatorname{dist}(c) \in \Gamma \setminus p\Gamma$;
3. *of class III* if $\operatorname{dist}(c) \in (\mathbb{Q} \otimes \Gamma) \setminus \Gamma$;
4. *of class IV* if $\operatorname{dist}(c) \notin \mathbb{Q} \otimes \Gamma$.

Classes II to IV are *dependent*. Here $\mathbb{Q} \otimes \Gamma$ is the $\mathbb{Q}$-span of $\Gamma$ in $\mathbb{R}$.

Status: a definition, new in this text, from R2.

This statement is not in Lean.

By Lemma 7.10.8, ramified elements are of class II. The class is meant for immediate elements.

**Lemma 7.10.14 (the class is an invariant of the extension).** Let $c \in \mathbb{F} \setminus \mathbb{F}^p$, $L = \mathbb{F}(c^{1/p})$, and $h \in \mathbb{F}^p(c) \setminus \mathbb{F}^p$. Write $h = Q(c)$ with $Q \in \mathbb{F}^p[Z]$ of degree less than $p$.

1. $Q'(c) \ne 0$, $\nu(Q'(c)) \in p\Gamma_L$, and $\operatorname{dist}(h) = \nu(Q'(c)) + \operatorname{dist}(c)$.
2. If $c$ is immediate, then $\kappa(h) = \kappa(c)$. So $\kappa$ is an invariant of $L | \mathbb{F}$.
3. If $c' \parallel c$, then $\kappa(c') = \kappa(c)$.
4. If $c$ is ramified, then $h$ is ramified and of class II.

Status: a claim with a written proof, checked by one referee. From R2. It depends on Theorem 7.6.4, with its status. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The polynomial $Q$ is not constant, since $h \notin \mathbb{F}^p$, and $c$ has degree $p$ over $\mathbb{F}^p$. So $Q'(c) \ne 0$. The differential kills $\mathbb{F}^p$, so $dh = Q'(c)\,dc$. By Theorem 7.6.4, part 1, $\operatorname{dist}(h) = |dh| = \nu(Q'(c)) + |dc|$. And $Q'(c) \in \mathbb{F}^p(c) = L^p$, whose value group is $p\Gamma_L$.

(2) Immediate means $\Gamma_L = \Gamma$. Each $\theta' \in L \setminus \mathbb{F}$ has $\theta'^p \in L^p = \mathbb{F}^p(c)$, so the class of each generator is the same.

(3) This is Theorem 7.6.7, part 1.

(4) We have $\mathbb{F}^p(h) = \mathbb{F}^p(c)$, so $\mathbb{F}(h^{1/p}) = L$, and $h$ is ramified. Lemma 7.10.8 applies. $\square$

**Lemma 7.10.15 (the form $0^-$).** Let $c$ be immediate and $L = \mathbb{F}(c^{1/p})$. Then $c$ is of class I if and only if some $\theta' \in L$ with $L = \mathbb{F}(\theta')$ and $\theta'^p \in \mathbb{F}$ has $\operatorname{dist}(\theta', \mathbb{F}) = 0$. The supremum is then not attained, so in the language of [KR23] the distance is the cut $0^-$.

Status: a claim with a written proof, checked by one referee. From R2. It is the rank one shape of [KR23, Proposition 3.7], moved to purely inseparable generators. No outside expert has read it.

This statement is not in Lean.

*Proof.* If $\operatorname{dist}(c) \in p\Gamma$, then $\operatorname{dist}(\theta, \mathbb{F}) = \operatorname{dist}(c)/p \in \Gamma$. Take $a$ with $\nu(a) = \operatorname{dist}(\theta, \mathbb{F})$ and put $\theta' = \theta/a$. Then $\nu(\theta' - b) = \nu(\theta - ab) - \nu(a)$, so the supremum is $0$. Conversely, $h = \theta'^p \in \mathbb{F}^p(c) \setminus \mathbb{F}^p$ has $\operatorname{dist}(h) = 0$, and Lemma 7.10.14, part 2, gives $\kappa(c) = \kappa(h) = 0$. The element $\theta'^p$ generates the immediate extension $L$, so it is immediate and not attained by Proposition 7.6.2, part 2. $\square$

In [KR23] the normalization is forced by $\vartheta^p - \vartheta \in K$. Here it is a choice, so only the class modulo $\Gamma$ survives.

**Proposition 7.10.16 (the class by Kähler differentials).** Let $c$ be immediate, $L = \mathbb{F}(\theta)$ with $\theta = c^{1/p}$, and $\delta_\theta = \operatorname{dist}(\theta, \mathbb{F})$. Let $\bar\Omega \subseteq \Omega_{L|\mathbb{F}} = L\,d\theta$ be the $\mathcal{O}_L$-submodule generated by the $dy$ with $y \in \mathcal{O}_L$, that is the image of $\Omega_{\mathcal{O}_L|\mathcal{O}_{\mathbb{F}}}$.

1. $\bar\Omega = \{x\,d\theta : x \in L, \nu(x) > -\delta_\theta\}$. More precisely, each $y \in L \setminus \mathbb{F}$ has $dy = \partial_\theta y\,d\theta$ with $\nu(\partial_\theta y) = \operatorname{dist}(y, \mathbb{F}) - \delta_\theta$.
2. Assume that $\Gamma$ is dense in $\mathbb{R}$, which holds whenever $\Gamma$ is not cyclic. For $\delta \in \mathbb{R}$ put $I_\delta = \{x \in L : \nu(x) > \delta\}$. Then $I_\delta \cong I_{\delta'}$ as $\mathcal{O}_L$-modules if and only if $\delta - \delta' \in \Gamma$, and no $I_\delta$ is free. So the isomorphism class of $\bar\Omega$ is exactly $\kappa(c)$, and $\bar\Omega \cong \mathfrak{m}_L$ if and only if $c$ is of class I.

Status: a claim with a written proof, checked by one referee. From R2. It mirrors the equivalence of a) and b) in [CKR25, Theorem 1.4] for Galois extensions. It concerns the image $\bar\Omega$ only, and makes no claim that $\Omega_{\mathcal{O}_L|\mathcal{O}_{\mathbb{F}}} \to \Omega_{L|\mathbb{F}}$ is injective. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) We have $L = \mathbb{F}[Z]/(Z^p - c)$ and $\partial_Z(Z^p - c) = 0$, so $\Omega_{L|\mathbb{F}} = L\,d\theta$. Let $y = P(\theta) \in L \setminus \mathbb{F}$ with $P = \sum_ia_iZ^i \in \mathbb{F}[Z]$ of degree less than $p$. Then $dy = P'(\theta)\,d\theta$. Put $Q = \sum_ia_i^pZ^i$. Then $y^p = Q(c)$ and $Q'(c) = \sum_iia_i^pc^{i-1} = P'(\theta)^p$. Lemma 7.10.14, part 1, and Proposition 7.6.2, part 1, applied to $y^p$ and to $c$, give $p\operatorname{dist}(y, \mathbb{F}) = \operatorname{dist}(y^p) = p\nu(P'(\theta)) + p\delta_\theta$. This is the formula. If $y \in \mathcal{O}_L \setminus \mathbb{F}$, then $\operatorname{dist}(y, \mathbb{F}) \ge \nu(y - 0) \ge 0$, and the supremum is not attained, since $y^p$ generates $L$ and is immediate. So $\operatorname{dist}(y, \mathbb{F}) > 0$ and $\nu(\partial_\theta y) > -\delta_\theta$. If $y \in \mathbb{F}$, then $dy = 0$. This gives the inclusion $\subseteq$. Conversely let $\nu(x) > -\delta_\theta$. Choose $b \in \mathbb{F}$ with $\nu(\theta - b) > -\nu(x)$, and $t \in \mathbb{F}$ with $\nu(t) = -\nu(\theta - b)$, which exists since $\Gamma_L = \Gamma$. Then $y = t(\theta - b) \in \mathcal{O}_L$, $dy = t\,d\theta$, and $x\,d\theta = (x/t)\,dy$ with $\nu(x/t) = \nu(x) + \nu(\theta - b) > 0$.

(2) An $\mathcal{O}_L$-linear map $\varphi : I \to J$ between nonzero submodules of $L$ is a multiplication by a constant: for $x, y \in I$, one of $x/y$ and $y/x$ lies in $\mathcal{O}_L$, say $y = rx$, and then $\varphi(y)/y = \varphi(x)/x$. Also $aI_\delta = I_{\delta+\nu(a)}$. If $\delta < \delta'$, then $\Gamma$ meets $(\delta, \delta']$ by density, so $I_\delta \ne I_{\delta'}$. A free module of rank one is $\{x : \nu(x) \ge \gamma\}$ with $\gamma \in \Gamma$, and that would need a least element of $\Gamma \cap (\delta, \infty)$, which density forbids. Apply this with $\delta = -\delta_\theta$: $\bar\Omega = I_{-\delta_\theta}\,d\theta \cong I_0 = \mathfrak{m}_L$ if and only if $\delta_\theta \in \Gamma$, that is $\operatorname{dist}(c) \in p\Gamma$. $\square$

For a Galois extension of degree $p$ in rank one, [CKR25, Theorem 1.4] gives: independent if and only if the ramification ideal is $\mathfrak{m}_L$, if and only if $\Omega_{\mathcal{O}_L|\mathcal{O}_K} = 0$. In the purely inseparable case $\bar\Omega$ is never $0$ and never free. So Proposition 7.10.16 is the analogue of condition b) there, not of the vanishing condition.

#### The class does not see the obstruction

**Proposition 7.10.17 (the class does not separate easy and hard elements).**

1. In the fields $\mathbb{F}_m$ of Theorem 6.32.15, for each $m \ge 2$, each element of $\mathbb{F}_m \setminus \mathbb{F}_m^p$ is immediate and dependent, of class III or IV, and each element is good.
2. In the fields of Theorem 6.22.18, for $m \ge 2$, each element is immediate and of class I, and each element is good.
3. In the field of Theorem 6.20.15 ($m = 1$) and in the field of Theorem 6.31.10 ($m = 2$), the element $t$ is immediate, of class IV, and good.
4. In Example 7.4.33 ($m = 1$, $\Gamma = \mathbb{Z}[1/p]$), the elements $x$ and $t$ are immediate, of class I, and good.
5. In Example 7.8.13, for each $m \ge 2$, $g_1$ is ramified of class II, while $g_2 = t$ and $g_3$ are immediate of class I. All three are good.

Status: a claim with a written proof, checked by one referee. From R2, with the referee's fixes of two citations. It depends on the cited results of Chapter 6 and Section 7.8, with their status. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) By Theorem 6.32.15, part 1, $\Gamma = p\Gamma$, so each element is immediate (Proposition 7.6.2, part 6). By Theorem 6.32.15, part 3, each distance lies in $\operatorname{dist}(\zeta_i) + \Gamma$ for some $i$. By Theorem 6.32.14, part 1, $\operatorname{dist}(x_a) \in (\mathbb{Q} \otimes \Gamma) \setminus \Gamma$, and by Theorem 6.32.15, part 2, $\operatorname{dist}(t) \notin \mathbb{Q} \otimes \Gamma$. Goodness is Theorem 6.32.15, part 5.

(2) By Proposition 6.22.16, part 2, $\Gamma = p\Gamma$. By Theorem 6.22.18, part 2, each distance is a minimum of values in $\Gamma = p\Gamma$. Goodness is Theorem 6.22.18, part 3.

(3) For Section 6.20, $\Gamma_0 = \mathbb{Z}[1/p] = p\Gamma_0$, and the distance of $t$ is the irrational number $\alpha$ of Theorem 6.20.15 and Example 7.6.3. For Section 6.31, $\Gamma = p\Gamma$, and $\operatorname{dist}(t) = A + Bw_2 \notin \mathbb{Q} \otimes \Gamma$ by Theorem 6.31.10. In both cases $t$ is a member of a system, so it is good by Proposition 7.4.28, part 4.

(4) Theorem 6.10.15, part 4, gives $\operatorname{dist}(x) = 2$ and $\operatorname{dist}(t) = 0$, and $\Gamma = p\Gamma$.

(5) This is read off from Example 7.8.13, parts 1 to 3: $\operatorname{dist}(g_1) = \tau \in \Gamma \setminus p\Gamma$, $\operatorname{dist}(g_2) = 0$ and $\operatorname{dist}(g_3) = 2$, with $p\Gamma \supseteq \mathbb{Z}[1/p]$. $\square$

So for each $m \ge 3$ there are fields in which each element is dependent and (UP$_m$) holds, there are fields in which each element is independent and (UP$_m$) holds, and inside one field good elements of class I and of class II occur together. Dependence is not a property of the hard elements. Independence is not known to make an element easier either. By Corollary 7.6.14 with $\delta_i, \delta_j \in p\Gamma$, the element $g = \zeta_i + \lambda a^p\zeta_j$ has $\operatorname{dist}(g) = \delta_i \in p\Gamma$, so it is of class I, and outside the cases (B1) and (B2) it is the open Problem 6.22.24. This sharpens the remark after Proposition 7.6.29. The elements of class I are one family in the sense of Corollary 7.6.8, with $C = p\Gamma$. Among the cosets of $p\Gamma$ contained in $\Gamma$, the coset $p\Gamma$ is the only one with no attained direction (Proposition 7.6.9, part 3). The cosets of $p\Gamma$ outside $\Gamma$, of classes III and IV, have no attained direction either (Lemma 7.10.8).

#### A relative class

Let $\zeta$ be an orthogonal system (Theorem 7.6.4, part 4) with $\delta_i = \delta_j$ whenever $\delta_i - \delta_j \in \Gamma$, as in Theorem 7.6.12. For $c \notin \mathbb{F}^p$ let $I(c)$, $\delta_{I(c)}$ and $\nu_c = \operatorname{dist}(c) - \delta_{I(c)} = \nu(D_ic)$ for $i \in I(c)$ be as there. Put $\rho_\zeta(c) = \nu_c + p\Gamma \in \Gamma/p\Gamma$.

**Proposition 7.10.18 (the relative class is an invariant).** Let $\zeta$ be as above, let $c$ be immediate, and let $h \in \mathbb{F}^p(c) \setminus \mathbb{F}^p$. Then $I(h) = I(c)$ and $\rho_\zeta(h) = \rho_\zeta(c)$, and $h$ is good if and only if $c$ is good. The proof is without Section 3.50.

Status: a claim with a written proof, checked by one referee. From R2. It is Corollary 7.6.13, part 2, with the hypothesis "not good" replaced by "immediate", and the handbook proof of Corollary 7.6.13, part 2, needs Section 3.50 only to pass from "not good" to "immediate". No outside expert has read it.

This statement is not in Lean.

*Proof.* Write $h = Q(c)$ as in Lemma 7.10.14. The $D_i$ kill $\mathbb{F}^p$, so $D_ih = Q'(c)D_ic$ for each $i$, and $\nu(Q'(c)) \in p\Gamma_L = p\Gamma$, since $c$ is immediate. Theorem 7.6.4, part 4(b), gives $\operatorname{dist}(h) = \nu(Q'(c)) + \operatorname{dist}(c)$, with the minimum attained at the same indices, and $\nu_h = \nu(Q'(c)) + \nu_c$. For goodness, $\mathbb{F}(h^{1/p}) = \mathbb{F}(c^{1/p})$, and Proposition 6.11.11, part 3, applies. $\square$

With $\zeta$ as above, assume also that $\delta_i \in p\Gamma$ for each $i$ with $\delta_i \in \Gamma$. Then each element of class I is good. Indeed, if $\operatorname{dist}(c) \in p\Gamma$, then $\delta_{I(c)} = \operatorname{dist}(c) - \nu_c \in \Gamma$, so $\delta_{I(c)} \in p\Gamma$, so $\nu_c \in p\Gamma$, and Corollary 7.6.13, part 1, applies. This is only a restatement of Corollary 7.6.13, part 1, in the language of the class. What remains for such a $\zeta$ is the set of $c$ with $\rho_\zeta(c) \ne 0$ for which no $b$ and $e$ satisfy the conditions (C1) to (C3) of Theorem 7.6.12. They are of class I when $\delta_{I(c)} \in \Gamma \setminus p\Gamma$, and dependent otherwise. If $\Gamma = p\Gamma$, then $\rho_\zeta = 0$, and the core is the fields with no such orthogonal system (Problem 6.22.23). In both regimes the obstruction is a class in $\Gamma/p\Gamma$, or a coset pattern of distances, that no available monomial reaches. It is the same gap as in Conjecture 7.10.12. The absolute class $\kappa$ is not where it sits.


### The normal form route

Chapter 6 attacks (UP) through the normal form condition (NF) of Definition 6.26.15: $\mathbb{F}^p(s)$ contains a member of a system. By Proposition 6.26.17, (NF) at $s$ gives $s \in \mathcal{S}$. So an induction that proves (NF) for all fields of rational rank $m$ proves (UP$_m$). The natural induction passes from a base $\mathbb{F}_0$ to $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ (Definition 6.16.2). In this part $\mathbb{F}_0$ is a rational complete field of rational rank $m_0$ of the analytic regime, with value group $\Gamma_0$ and distance $d_0$, and $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ with $J$ finite and weights $w$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$. We use $\parallel$ (Definition 6.22.1), ties, $e_a(s)$, $A(s)$ and $g_a$ (Section 6.16 and Definition 6.16.9), pure and mixed ties (Section 6.29), the condition (Q) of the text before Theorem 6.30.12, Setting C (before Proposition 6.30.19), and $\Lambda(T, X) = \bigoplus_i\mathbb{Z}\nu(X_i)$ (Lemma 6.29.2). For a system $(T, X)$ of $\mathbb{F}_0$ let $M_X$ be the closure of $k(X)$ in $\mathbb{F}_0$.

#### What the handbook proves about the passage

**Remark 7.10.19 (the status of the passage).** Let $\mathbb{F}_0$ satisfy (NF). The handbook proves (NF) at $s \in \mathbb{F} \setminus \mathbb{F}^p$ in these cases.

1. No tie: Corollary 6.29.6. Theorem 6.29.4 needs no hypothesis on the base when the index is outside $p\mathbb{Z}^J$.
2. A mixed tie with two terms, for any vector: Theorem 6.29.7.
3. A pure tie whose vectors $b_i - b_0$ are part of a basis, with $g_{pb_i} \parallel \xi_i$ for distinct members $\xi_i$ of one system: Theorem 6.29.13. The pure tie $g + g'y^p$ with (Q) is the case $r = 1$, Theorem 6.30.12.
4. Pure ties over a base with $\Gamma_0 = p\Gamma_0$ and a system whose distances lie in pairwise different cosets of $\Gamma_0$: Theorem 6.30.13 for basis vectors, and Theorem 6.32.20 for two terms and any vector.
5. A pure tie $g + g'y^p$ with $d_0(g')$ attained, under one of the conditions of Theorems 6.30.16 to 6.30.18.

The open cases are these: pure ties with two terms, both distances not attained and (Q) unknown (Problems 6.16.15, 6.27.14, part 2, 6.29.18, 6.29.23, 6.30.26); one distance attained outside Theorems 6.30.16 to 6.30.18 (Problem 6.30.31); a vector that is not part of a basis, outside case 4 (Problem 6.29.24); ties with three or more terms (Problems 6.29.19, 6.30.30), of which none is known; and (NF) for the base itself, known for $m = 1$ only under (G) (Proposition 6.26.21, Problem 6.27.12). A referee checked this list against the statements of the handbook. Lemma 5 of R3, that elements with no tie need only (NF) in $\mathbb{F}$ at the coefficient, is not new. The statement of Problem 6.29.20 already says it.

#### The shape of the induction

**Proposition 7.10.20 (the shape of fields that the passage reaches).** Let $\mathbb{F}$ be a rational complete field of rational rank $m \ge 2$ of the analytic regime, and let $e = \operatorname{er}(\mathbb{F}) < m$ (Definition 6.26.5). Then there are a rational complete field $\mathbb{F}_e$ of rational rank $e$ of the analytic regime with $\operatorname{er}(\mathbb{F}_e) = e$, a set $J$ with $|J| = m - e$ and weights independent modulo $\Gamma_{\mathbb{F}_e} \otimes \mathbb{Q}$, such that $\mathbb{F} \cong \mathbb{F}_e\langle z\rangle$ as valued fields over $k$. Also, $\operatorname{er}(\mathbb{F}) = m$ if and only if $\mathbb{F}$ is not of the form $\mathbb{F}_0\langle y\rangle$. This is the case when $\Gamma = p\Gamma$, and for each field with $m = 1$.

Status: a claim with a written proof, checked by one referee. From R3. It is a direct consequence of Propositions 6.26.7 and 6.26.8. No outside expert has read it.

This statement is not in Lean.

*Proof.* By Definition 6.26.5, $1 \le \operatorname{er} \le \operatorname{rank}$ for each field. Since $1 \le e \le m - 1$, Proposition 6.26.7, from part 1 to part 2 with $r = e$, gives $\mathbb{F}_e$ of rational rank $e$, the set $J$ with $|J| = m - e$, the weights and the isomorphism $\mathbb{F}_e\langle z\rangle \to \mathbb{F}$ over $k$. By Proposition 6.26.7, parts 5 and 6, $e = \operatorname{er}(\mathbb{F}_e\langle z\rangle) \le \operatorname{er}(\mathbb{F}_e) \le e$. So $\operatorname{er}(\mathbb{F}_e) = e$. The second claim is Proposition 6.26.7, part 4. For $\Gamma = p\Gamma$ use Proposition 6.26.8, part 2. For $m = 1$, $\operatorname{er} = 1 = m$, and a field $\mathbb{F}_0\langle y\rangle$ has rank at least $2$, because $m_0 \ge 1$ and $J \ne \emptyset$. $\square$

**Corollary 7.10.21 (what the induction has to prove).** Let $m \ge 1$. These are equivalent.

1. Each rational complete field of rational rank at most $m$ of the analytic regime satisfies (NF).
2. Both of these hold. (a) Each such field of rank $r \le m$ with $\operatorname{er} = r$ satisfies (NF). (b) For each such field $\mathbb{F}_0$ of rank $r \le m - 1$ with $\operatorname{er}(\mathbb{F}_0) = r$ that satisfies (NF), and each $J$ with $|J| = m' - r$ for some $m'$ with $r < m' \le m$, the field $\mathbb{F}_0\langle y\rangle$ satisfies (NF).

Status: a claim with a written proof, checked by one referee. From R3, with the referee's fix of the citations for rank $3$. No outside expert has read it.

This statement is not in Lean.

*Proof.* Part 1 gives part 2, because (a) and the conclusion of (b) are cases of part 1. Conversely, let $\mathbb{F}$ have rank $m' \le m$, and put $e = \operatorname{er}(\mathbb{F})$. If $e = m'$, use (a). If $e < m'$, then $m' \ge 2$, and Proposition 7.10.20 gives $\mathbb{F} \cong \mathbb{F}_e\langle z\rangle$ with $\operatorname{er}(\mathbb{F}_e) = e = \operatorname{rank}(\mathbb{F}_e) \le m - 1$ and $|J| = m' - e$. By (a), $\mathbb{F}_e$ satisfies (NF), and by (b), $\mathbb{F}_e\langle z\rangle$ satisfies (NF). An isomorphism of valued fields over $k$ maps systems to systems (Lemma 6.26.1, part 1) and $p$-th powers to $p$-th powers, so (NF) passes to $\mathbb{F}$. $\square$

So the induction needs (NF) only for bases with $\operatorname{er} = \operatorname{rank}$, and the fields with $\operatorname{er} = m$ are a second base case that the passage never reaches. This includes each field with $\Gamma = p\Gamma$, the fields of Theorem 6.22.18 and Section 6.31, and the fields $\mathbb{F}_m$ of Section 6.32. For $m = 3$ the induction needs: (NF) for rank $1$ (Problem 6.27.12, known under (G) by Proposition 6.26.21); (NF) for rank $2$ with $\operatorname{er} = 2$ (a part of Problem 6.26.28); the passage from these bases with $2$ and with $1$ spectators; and (NF) for rank $3$ with $\operatorname{er} = 3$ (Remark 6.26.14 and Problem 6.26.27). For the target (UP$_3$) alone, (UP) for the fields of rank $3$ with $\operatorname{er} = 3$ is enough in the last item.

#### Pure ties and pairs of elements

**Proposition 7.10.22 (pure ties are a condition on pairs).**

1. Let $g, g' \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $\delta = d_0(g) - d_0(g') \notin \Gamma_0 \otimes \mathbb{Q}$. Put $J = \{1\}$ and $w = \delta/p$. Then $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and $s = g + g'y^p$ is a pure tie in $\mathbb{F}_0\langle y\rangle$ with the basis vector $1$.
2. Conversely, if $s \in \mathbb{F}$ has a pure tie $A(s) = \{pb_0, pb_1\}$, then $d_0(g_{pb_0}) - d_0(g_{pb_1}) = p(b_1 - b_0) \cdot w \notin \Gamma_0 \otimes \mathbb{Q}$.
3. So (NF) at each pure tie with two terms and a basis vector, over each $\mathbb{F}_0\langle y\rangle$, is the same as (NF) at $g + g'y^p$ in $\mathbb{F}_0\langle y\rangle$ with $w = (d_0(g) - d_0(g'))/p$, for each pair $g, g'$ of $\mathbb{F}_0$ with $d_0(g) - d_0(g') \notin \Gamma_0 \otimes \mathbb{Q}$.
4. If all distances of $\mathbb{F}_0$ lie in one coset of $\Gamma_0 \otimes \mathbb{Q}$, then no field $\mathbb{F}_0\langle y\rangle$ has a pure tie with two terms.

Status: a claim with a written proof, checked by one referee. From R3. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Since $\delta \notin \Gamma_0 \otimes \mathbb{Q}$, also $w \notin \Gamma_0 \otimes \mathbb{Q}$. The coefficients of $s$ are $g$ at $0$ and $g'$ at $p$. So $e_0(s) = d_0(g)$, $e_p(s) = d_0(g') + pw = d_0(g)$, and $e_a(s) = \infty$ for the other $a$. Lemma 6.16.7, part 3, gives $d(s) = d_0(g) < \infty$. So $s \notin \mathbb{F}^p$ and $A(s) = \{0, p\} \subseteq p\mathbb{Z}$.

(2) The tie gives $d_0(g_{pb_0}) + pb_0 \cdot w = d_0(g_{pb_1}) + pb_1 \cdot w$. Here $p(b_1 - b_0) \ne 0$, and $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$.

(3) This follows from parts 1 and 2, with Theorem 6.30.10, which reduces (NF) at a tie with a basis vector to $J = \{1\}$. Part 4 follows from part 2. $\square$

The base of Example 7.8.17 is the base field of Section 6.19. All its distances lie in $\Gamma_0$ (Corollary 6.19.21). So part 4 applies, and indeed no element of any $\mathbb{F}_0\langle y\rangle$ over it has a tie (Corollary 6.19.24, part 1).

#### The one-system criterion

**Theorem 7.10.23 (the one-system criterion, for any vector).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a pure tie $A(s) = \{pb_0, pb_1\}$. Put $g_i = g_{pb_i}$ and $D_i = d_0(g_i)$. Write $u = b_1 - b_0 = nv$ with $v \in \mathbb{Z}^J$ primitive and $n = p^qn'$, $q \ge 0$, $p \nmid n'$. Assume that there are:

- a system $(T, X)$ of $\mathbb{F}_0$ and $c_0 \in \mathbb{F}_0^\times$ with $d_0(g_0 - c_0^pT) > D_0$;
- an element $h' \in M_X \setminus \mathbb{F}_0^p$ and $c_1 \in \mathbb{F}_0^\times$ with $d_0(g_1 - c_1^ph') > D_1$.

Put $\Lambda'(X) = \{\lambda \in \Gamma_0 : D\lambda \in \Lambda(T, X)$ for some integer $D \ge 1$ with $p \nmid D\}$, and assume the lattice condition

(L) $\gamma = \nu(c_1/c_0) \in \Lambda'(X) + p^q\Gamma_0$.

Then (NF) holds at $s$, and $s \in \mathcal{S}(\mathbb{F})$. The condition (L) holds when $q = 0$ or $\Gamma_0 = p\Gamma_0$. The roles of $g_0$ and $g_1$ may be exchanged, which replaces $u$ by $-u$.

Status: a claim with a written proof, checked by one referee. From R3. The proof is that of Theorem 6.32.20, with the member $X_l$ replaced by $h'$, Step 0 replaced by the hypothesis, the use of (B1) in Step 3 replaced by (L), and the end of Step 6 replaced by Proposition 6.30.4, part 5. No outside expert has read it.

This statement is not in Lean.

The idea. Rescale the spectator coordinates so that the coefficient of $y^{pu}$ becomes a $p$-th power times a monomial in a finer system of $\mathbb{F}_0$. Then the leading part of $s$ is $T + b$ with $b$ in the closure of $k(\eta, Z)$, and such an element is a first member of a system.

*Proof.* Since $e_{pb_i}(s) = d(s) < \infty$, $g_i \notin \mathbb{F}_0^p$ and $D_i < \infty$. So $g_0 \parallel T$ and $g_1 \parallel h'$, and Lemma 6.22.2, part 1, gives $D_0 = p\nu(c_0) + d_0(T)$ and $D_1 = p\nu(c_1) + d_0(h')$. Put $h_0 = g_0 - c_0^pT$ and $h_1 = g_1 - c_1^ph'$, so $d_0(h_i) > D_i$. Put $\Lambda = \Lambda(T, X)$. The set $\Lambda'(X)$ is a subgroup of $\Gamma_0$: if $D\lambda, D'\lambda' \in \Lambda$, then $DD'(\lambda - \lambda') \in \Lambda$.

Step 1. Step 1 of the proof of Theorem 6.32.20 uses only Proposition 6.16.18, part 2, Proposition 6.27.1, parts 1 and 2, and Lemma 6.16.7, part 3. It holds for any $u$. It shows that (NF) at $s$ is equivalent to (NF) at $s_1 = g_0 + g_1y^{pu}$, that $d(s_1) = \Delta = D_0$, and that $D_0 = D_1 + pu \cdot w$.

Step 2. Put $\kappa = c_1/c_0$, $M_1 = T + \kappa^ph'y^{pu}$, $r_0 = c_0^{-p}(h_0 + h_1y^{pu})$ and $\Delta' = \Delta - p\nu(c_0)$. Then $c_0^{-p}s_1 = M_1 + r_0$, and $d(c_0^{-p}s_1) = \Delta'$ by Lemma 6.16.17, part 2. Also $e_0(r_0) = d_0(h_0) - p\nu(c_0) > \Delta'$, and $e_{pu}(r_0) = d_0(h_1) - p\nu(c_0) + pu \cdot w > \Delta'$. By Lemma 6.16.7, parts 3 and 4, $\operatorname{dist}(r_0) > \Delta'$. By Proposition 6.27.1, parts 1 and 2, $M_1 \notin \mathbb{F}^p$, $d(M_1) = \Delta'$, and (NF) at $s_1$ is equivalent to (NF) at $M_1$.

Step 3. By (L), $\gamma = \lambda + p^q\delta$ with $\lambda \in \Lambda'(X)$ and $\delta \in \Gamma_0$. Lemma 6.29.3, with $L = \mathbb{F}_0$ and the integer $n'$, gives $\delta = n'\beta + \alpha_0$ with $\beta, \alpha_0 \in \Gamma_0$ and $D\alpha_0 \in \Lambda$ for some $D$ with $p \nmid D$. Put $\alpha = \lambda + p^q\alpha_0$. Then $\gamma = n\beta + \alpha$ and $\alpha \in \Lambda'(X)$, say $D'\alpha \in \Lambda$ with $p \nmid D'$. The index $[\Lambda + \mathbb{Z}\alpha : \Lambda]$ divides $D'$, so it is finite and prime to $p$. Lemma 6.29.2 gives $\eta$ with $(T, \eta)$ a system of $\mathbb{F}_0$, $\Lambda(T, \eta) = \Lambda + \mathbb{Z}\alpha$ and $X_l \in k(\eta)$ for each $l$. So $M_X$ lies in the closure $M_\eta$ of $k(\eta)$, and there is a Laurent monomial $\theta$ in $\eta$ with $\nu(\theta) = \alpha$.

Step 4. Since $v$ is primitive, there is $f \in \mathbb{Z}^J$ with $v \cdot f = 1$. Put $\chi = \beta f$, choose $\psi_j \in \mathbb{F}_0$ with $\nu(\psi_j) = \chi_j$, and put $Z_j = \psi_jy_j$. By Proposition 6.16.19, part 3, $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$ with the weights $w + \chi$ and the same numbers $e_a$. Then $\kappa^py^{pu} = \kappa'^pZ^{pu}$ with $\kappa' = \kappa\psi^{-u}$, and $\nu(\kappa') = \gamma - n\beta = \alpha$. The residue field is $k$, so $\kappa'/\theta = \rho(1 + \omega)$ with $\rho \in k^\times$ and $\omega = 0$ or $\nu(\omega) > 0$. Then $M_1 = \mu + r_1$ with $\mu = T + \rho^p\theta^ph'Z^{pu}$ and $r_1 = (\rho\theta\omega)^ph'Z^{pu}$.

Step 5. If $\omega \ne 0$, the only coefficient of $r_1$ is $(\rho\theta\omega)^ph'$, at $pu$. By Lemma 6.16.17, part 2, $e_{pu}(r_1) = p\alpha + p\nu(\omega) + d_0(h') + pu \cdot (w + \chi) = p\gamma + d_0(h') + pu \cdot w + p\nu(\omega)$. Since $p\gamma + d_0(h') = D_1 - p\nu(c_0)$, this is $\Delta' + p\nu(\omega) > \Delta'$. So in both cases $\operatorname{dist}(r_1) > \Delta' = d(M_1)$ (Lemma 6.16.7, parts 3 and 4). Proposition 6.27.1, part 1, gives $\mu \notin \mathbb{F}^p$, and (NF) at $M_1$ is equivalent to (NF) at $\mu$.

Step 6. By Proposition 6.16.4, part 1, with $E = k(T, \eta)$, the tuple $(T, \eta, Z)$ is a system of $\mathbb{F}$. Let $M$ be the closure of $k(\eta, Z)$ in $\mathbb{F}$. Then $b = \rho^p\theta^ph'Z^{pu} \in M$, because $h' \in M_X \subseteq M_\eta \subseteq M$, $\theta \in k(\eta)$ and $\rho \in k$. Proposition 6.30.4, part 5, with $L = \mathbb{F}$, the system $(T, (\eta, Z))$ and $(a, b, c, d) = (1, b, 0, 1)$, shows that $(\mu, \eta, Z)$ is a system of $\mathbb{F}$. So $\mathbb{F}^p(\mu)$ contains the member $\mu$, and (NF) holds at $\mu$.

By Steps 5, 2 and 1, (NF) holds at $s$, and Proposition 6.26.17 gives $s \in \mathcal{S}(\mathbb{F})$. For the exchange of roles, $y^{-pu}s_1 = g_1 + g_0y^{-pu}$ has (NF) if and only if $s_1$ has, by Proposition 6.27.1, part 2. It is a pure tie with the vector $-u = n(-v)$, and the proof applies to it with the labels exchanged. If $q = 0$, then $p^q\Gamma_0 = \Gamma_0$, and (L) holds. If $\Gamma_0 = p\Gamma_0$, then $p^q\Gamma_0 = \Gamma_0$ again. $\square$

The proof needs exactly $\gamma = n\beta + \alpha$ with $\beta \in \Gamma_0$ and $\alpha$ in a lattice that contains $\Lambda$ with finite index prime to $p$. Such an $\alpha$ lies in $\Lambda'(X)$, and $n\beta \in p^q\Gamma_0$. So (L) is necessary for this method. In Theorem 6.32.20, (B1) is used only to get (L).

**Corollary 7.10.24 (what Theorem 7.10.23 contains).**

1. If (Q) holds at $(g_0, g_1)$, that is, $g_0 \parallel \xi$ and $g_1 \parallel \xi'$ for distinct members of one system, then after a possible exchange of $g_0$ and $g_1$ there is a system $(T, X)$ with $T = \xi$ and $\xi' = X_l$ for some $l$. So Theorem 7.10.23 applies with $h' = X_l$ when $q = 0$ or (L) holds. For $q = 0$ this contains Theorem 6.30.12 and the case $r = 1$ of Theorem 6.29.13, and it extends them to each vector with $p \nmid n$, with neither (B1) nor (C).
2. If $g_0 \parallel T$ and $g_1 \parallel X^e$ for a system $(T, X)$ and $e \in \mathbb{Z}^{m_0} \setminus p\mathbb{Z}^{m_0}$, then Theorem 7.10.23 applies, with (L) when $q \ge 1$.
3. Theorem 6.30.16 is the case of part 2 with $q = 0$. Corollary 6.30.17 reduces to Theorem 6.30.16 in the handbook, so it is covered too.
4. Theorem 6.32.20, and so Theorem 6.30.13 for two terms, is the case $h' = X_l$ of part 1, with (L) given by (B1).

Status: a claim with a written proof, checked by one referee. From R3, with the referee's fix in part 4. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) This is Step 0 of the proof of Theorem 6.32.20, which uses only Lemma 6.26.4. If $\xi$ is the first member of the given system, keep it. If $\xi'$ is the first member, exchange the labels. Otherwise $\xi = \zeta_\alpha$ and $\xi' = \zeta_l$ with $l \ne \alpha$, and Lemma 6.26.4 gives the system $(\zeta_\alpha, X')$ with $X'_\alpha = T\zeta_\alpha^{N_0}$ and $X'_j = \zeta_j$ for $j \ne \alpha$, so $\xi' = X'_l$. A member is not in $\mathbb{F}_0^p$, because a system is a $p$-basis (Lemma 6.11.9, part 1), and $X_l \in k(X) \subseteq M_X$.

(2) Lemma 6.26.19, for $\zeta = (T, X)$ and the vector $(0, e) \notin p\mathbb{Z}^{m_0 + 1}$, gives $X^e \notin \mathbb{F}_0^p$. Also $X^e \in k(X) \subseteq M_X$.

(3) In Theorem 6.30.15, part 3, (NF) at $s$ is (NF) at $T + xu^p$, with $T \parallel g$, $(T, X)$ a system and $\nu(x) = d_0(x) \notin p\Gamma_0$. Assume $\nu(x) = \nu(X^e) + p\delta$ with $\delta \in \Gamma_0$. Then $e \notin p\mathbb{Z}^{m_0}$, since otherwise $\nu(x) \in p\Gamma_0$. Choose $c \in \mathbb{F}_0$ with $\nu(c) = \delta$. Then $x/(c^pX^e) = \rho(1 + \omega)$ with $\rho \in k^\times$ and $\omega = 0$ or $\nu(\omega) > 0$. Since $k$ is perfect, $\rho = \rho_1^p$, so $\nu(x - (\rho_1c)^pX^e) > \nu(x)$. Since $\operatorname{dist}(z) \ge \nu(z)$ for each $z$, $d_0(x - (\rho_1c)^pX^e) > \nu(x) = d_0(x)$, that is, $x \parallel X^e$. Part 2 with $g_0 = T$, $c_0 = 1$, $g_1 = x$ and the vector $1$ gives (NF).

(4) Under (B1) and (C), Lemma 6.32.18, part 2, gives $g_i = c_i^p\xi_i + h_i$ with $d_0(h_i) > D_i$ and $\xi_i = \zeta_{\tau(g_i)}$ members of one system. Also $\xi_0 \ne \xi_1$. Indeed $D_0$ and $D_1$ lie in different cosets of $\Gamma_0 \otimes \mathbb{Q}$ by Proposition 6.19.14, part 1, while $D_i \in \delta_{\tau(g_i)} + \Gamma_0$ by Lemma 6.32.18, part 1. So $\tau(g_0) \ne \tau(g_1)$, and part 1 applies. Under (B1), $p^q\Gamma_0 = \Gamma_0$, so (L) holds. $\square$

#### Tame descent of the vector

**Theorem 7.10.25 (tame descent of the vector).** Let $s$, $g_0$, $g_1$, $u = nv$ and $n = p^qn'$ be as in Theorem 7.10.23, without the hypotheses on $(T, X)$. Choose a basis $v_1 = v, v_2, \dots$ of $\mathbb{Z}^J$, put $y'_i = y^{v_i}$ and $Y = y_1'^{n'}$, and let $\mathbb{F}_2$ be the closure of $\mathbb{F}_0(Y)$ in $\mathbb{F}$. Then $\mathbb{F}_2 = \mathbb{F}_0\langle Y\rangle$ with the weight $n'(v \cdot w)$, the element $s_* = g_0 + g_1Y^{p \cdot p^q}$ is a pure tie in $\mathbb{F}_2$ with the vector $p^q$, and if (NF) holds at $s_*$ in $\mathbb{F}_2$, then (NF) holds at $s$ in $\mathbb{F}$.

Status: a claim with a written proof, checked by one referee. From R3, with the referee's fixes in Steps 3 and 4. No outside expert has read it.

This statement is not in Lean.

The idea. The part $n'$ of the vector prime to $p$ is a tame extension of degree $n'$, and the tame ascent of Theorem 6.30.20 lifts a member through it.

*Proof.* Step 1. By Step 1 of the proof of Theorem 6.32.20, (NF) at $s$ is equivalent to (NF) at $s_1 = g_0 + g_1y^{pu}$. By Step 2 of the proof of Corollary 6.27.5, $\mathbb{F} = \mathbb{F}_0\langle y'\rangle$, and $s_1 = g_0 + g_1y_1'^{pn}$. Let $\mathbb{F}_1$ be the closure of $\mathbb{F}_0(y'_1)$. The proof of Theorem 6.30.10 shows that $\mathbb{F}_1 = \mathbb{F}_0\langle y'_1\rangle$ with the weight $w'_1 = v \cdot w$, that $\mathbb{F} = \mathbb{F}_1\langle y'_2, \dots\rangle$, and that (NF) at an element of $\mathbb{F}_1$ in $\mathbb{F}_1$ gives (NF) at it in $\mathbb{F}$, through Proposition 6.16.4, part 1, and Lemma 6.26.1, part 1. That part of the proof does not use that the exponent is $p$. So it is enough to prove (NF) at $s_1$ in $\mathbb{F}_1$.

Step 2. For $\sum_bh_bY^b = \sum_bh_by_1'^{n'b}$, the formula of Lemma 6.16.1 in $\mathbb{F}_0(y'_1)$ gives the value $\min_b(\nu(h_b) + n'bw'_1)$. So the valuation of $\mathbb{F}_1$ restricted to $\mathbb{F}_0(Y)$ is the one of Lemma 6.16.1 for the weight $n'w'_1$, which is not in $\Gamma_0 \otimes \mathbb{Q}$. The closure $\mathbb{F}_2$ is complete, so by the uniqueness of the completion it is $\mathbb{F}_0\langle Y\rangle$, as in Step 3 of the proof of Corollary 6.27.5. By Proposition 6.16.4, $\mathbb{F}_2$ is rational complete of rank $m_0 + 1$ of the analytic regime, with $\Gamma_{\mathbb{F}_2} = \Gamma_0 \oplus \mathbb{Z}n'w'_1$, while $\Gamma_{\mathbb{F}_1} = \Gamma_0 \oplus \mathbb{Z}w'_1$. In $\mathbb{F}_2$ the element $s_1 = s_*$ has the coefficients $g_0$ at $0$ and $g_1$ at $p^{q+1}$, and $e_{p^{q+1}} = D_1 + p^{q+1}n'w'_1 = D_1 + pu \cdot w = D_0 = e_0$. So $s_*$ is a pure tie with the vector $p^q$ (Lemma 6.16.7, part 3).

Step 3. The field $\mathbb{F}_2(y'_1)$ is finite over the complete field $\mathbb{F}_2$, so it is complete and closed in $\mathbb{F}_1$ (facts (F1) and (F4) of Section 6.1). It contains $k(T, X, y'_1)$, which is dense in $\mathbb{F}_1$ (Proposition 6.16.4, part 1). So $\mathbb{F}_1 = \mathbb{F}_2(y'_1)$, and $[\mathbb{F}_1 : \mathbb{F}_2] \le n'$, since $y_1'^{n'} = Y$. By the fundamental inequality, $[\mathbb{F}_1 : \mathbb{F}_2] \ge e(\mathbb{F}_1 | \mathbb{F}_2) = (\Gamma_0 \oplus \mathbb{Z}w'_1 : \Gamma_0 \oplus \mathbb{Z}n'w'_1) = n'$. So the degree is $n'$, which is prime to $p$.

Step 4. By (NF) at $s_*$ in $\mathbb{F}_2$, the field $\mathbb{F}_2^p(s_*)$ contains a member $\xi$ of a system of $\mathbb{F}_2$. By Lemma 6.26.4 there is a system $(\xi, \Xi)$ of $\mathbb{F}_2$ with the first member $\xi$. It is a $p$-basis of $\mathbb{F}_2$ (Lemma 6.11.9, part 1). Choose integers $a, b$ with $an' + bp = 1$. Then $y'_1 = Y^a(y_1'^b)^p \in \mathbb{F}_1^p\mathbb{F}_2$, so $\mathbb{F}_1 = \mathbb{F}_1^p\mathbb{F}_2 = \mathbb{F}_1^p(\xi, \Xi)$. These are $m_0 + 2$ elements and $[\mathbb{F}_1 : \mathbb{F}_1^p] = p^{m_0 + 2}$, so $(\xi, \Xi)$ is a $p$-basis of $\mathbb{F}_1$. The values of $\Xi$ are linearly independent over $\mathbb{Q}$. The closure of $k(\xi, \Xi)$ in $\mathbb{F}_1$ is $\mathbb{F}_2$, since $\mathbb{F}_2$ is closed in $\mathbb{F}_1$ and $k(\xi, \Xi)$ is dense in it. So Setting C holds with $g = \xi$ and $\mathbb{F}' = \mathbb{F}_2$, and $[\mathbb{F}_1 : \mathbb{F}'] = n'$ is prime to $p$. Theorem 6.30.20 gives a system $(\xi, \eta)$ of $\mathbb{F}_1$, and $\xi \in \mathbb{F}_2^p(s_*) \subseteq \mathbb{F}_1^p(s_*)$. So (NF) holds at $s_* = s_1$ in $\mathbb{F}_1$. $\square$

**Corollary 7.10.26 (Problem 6.29.24 for two terms and $p \nmid n$).** Let $s$ have a pure tie with two terms and the vector $u = nv$, with $v$ primitive and $p \nmid n$. Assume (Q) at $(g_0, g_1)$, or the hypotheses of Theorem 6.30.16, Corollary 6.30.17 or Theorem 6.30.18 with the attained coefficient in the place of $g'$, each read in $\mathbb{F}_0$ for the pair $(g_0, g_1)$. Then (NF) holds at $s$. In particular Problem 6.29.24 is solved for two terms and $p \nmid n$, and with two terms it remains open only for $q \ge 1$, where Theorem 7.10.23 settles it under (L).

Status: a claim with a written proof, checked by one referee. From R3, with the referee's fix: the problem is solved in this case, and the case of (B1) and (C) is left out, since Theorem 6.32.20 covers each vector there. No outside expert has read it.

This statement is not in Lean.

*Proof.* Theorem 7.10.25 with $q = 0$ gives $s_* = g_0 + g_1Y^p$ in $\mathbb{F}_0\langle Y\rangle$, with the basis vector $1$. The cited theorems are stated for each $\mathbb{F}_0\langle y\rangle$ with $J = \{1\}$ and any weight, and their hypotheses concern only $\mathbb{F}_0$ and the pair $(g_0, g_1)$. So they give (NF) at $s_*$ in $\mathbb{F}_2$, and Theorem 7.10.25 lifts it to $s$. If the attained coefficient is $g_0$, replace $s_*$ by $Y^{-p}s_* = g_1 + g_0(Y^{-1})^p$, as in the proof of Theorem 6.30.9, part 2. Problem 6.29.24 assumes condition (b) of Theorem 6.29.13, which for two terms is (Q). Under (Q), Theorem 7.10.23 with $q = 0$ also gives the claim directly. $\square$

**Corollary 7.10.27 (a sufficient condition in the attained case).** Let $m_0 = 1$, and let $s = g + g'y^p$ be a pure tie with $d_0(g')$ attained and (NF) at $g$. Let $x$ and $(T, X)$ be as in Theorem 6.30.15, part 3. If $x \parallel h'$ for some $h' \in M_X \setminus \mathbb{F}_0^p$, then (NF) holds at $s$.

Status: a claim with a written proof, checked by one referee. From R3, with the referee's fix: no claim on Problem 6.30.31. No outside expert has read it.

This statement is not in Lean.

*Proof.* By Theorem 6.30.15, part 3, (NF) at $s$ is (NF) at $T + xu^p$. Apply Theorem 7.10.23 with $g_0 = T$, $c_0 = 1$, $g_1 = x$ and $q = 0$. $\square$

This makes no progress on Problem 6.30.31. There $\nu(X) \in p\Gamma_0$, so all values of $M_X$ lie in $p\Gamma_0$, while $d_0(h') = d_0(x) - p\nu(c_1) \notin p\Gamma_0$. So the needed $h'$ would have $d_0(h') > \nu(h')$, and we do not know whether such an $h'$ exists.

#### The two-point conjecture

**Conjecture 7.10.28 (two-point normal form).** Let $\mathbb{F}_0$ satisfy (NF), and let $g, g' \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) - d_0(g') \notin \Gamma_0 \otimes \mathbb{Q}$. Then there is a system $(T, X)$ of $\mathbb{F}_0$ such that $g \parallel T$ and $g' \parallel h'$ for some $h' \in M_X \setminus \mathbb{F}_0^p$, or the same holds with $g$ and $g'$ exchanged.

Status: an open conjecture. From R3. The evidence and the consequences are in the next paragraph.

This statement is not in Lean.

By Theorems 7.10.23 and 7.10.25 and Proposition 7.10.22, Conjecture 7.10.28 gives (NF) at each pure tie with two terms over $\mathbb{F}_0$ whose vector has $p \nmid n$, and also for $q \ge 1$ when (L) holds. With Remark 7.10.19, parts 1 and 2, it gives (NF) at each element of $\mathbb{F}_0\langle y\rangle$ with at most two terms in its tie, outside the failures of (L). The conjecture holds under (B1) and (C) by Lemma 6.32.18: two coefficients of a tie have distances in different cosets, so they have different types and are parallel to different members. It holds in the cases of Remark 7.10.19, parts 3 and 4, and of Theorem 6.30.16. It is most in doubt in the situation of Problem 6.30.31. For $m_0 = 1$ the referee noted a sharper form. Then $M_X = k((X))$, and each $h' \in k((X)) \setminus \mathbb{F}_0^p$ is parallel to $X'^j$ with $p \nmid j$, for a uniformizer $X'$ of $k((X))$ such that $(T, X')$ is a system. So for $m_0 = 1$ the conjecture asks for a system $(T, X')$ with $g \parallel T$ and $g' \parallel X'^j$, $p \nmid j$, or the same with $g$ and $g'$ exchanged, and Theorem 7.10.23 is then the monomial case of Corollary 7.10.24, part 2. This sharper form is a remark of the referee, and we do not give a proof of it.

**Remark 7.10.29 (where the normal form route breaks).** These attempts failed, and we record the exact break.

1. Both distances not attained, by the coordinate Lemma 6.21.1. By Theorem 6.30.9, part 3, the target is $T + R(T, X)u^p$ for an approximation $R$ of $T' - b^p$. Lemma 6.21.1 needs $\nu(h) > c_H$, where $c_H$ depends on the zeros and poles of $R$, and so on $b$. There is no bound on them that is uniform in $b$, and the argument is circular.
2. The vector $p^qn'v$ with $q \ge 1$, by iterating Theorem 7.10.25. With $Y' = Y^{p^q}$, the field $\mathbb{F}_2$ is purely inseparable of degree $p^q$ over the closure of $\mathbb{F}_0(Y')$. A system of the smaller field is not a $p$-basis of $\mathbb{F}_2$, so Setting C fails. Rescaling, as in Step 3 of Theorem 7.10.23, needs exactly (L). A base with $\Gamma_0 \ne p\Gamma_0$ and a tie $g_0 + g_1y^{p^{q+1}}$ for which (L) fails for each admissible $(T, X, c_0, c_1)$ is the natural candidate for a failure of (NF).
3. Both distances not attained for $m_0 = 1$, by the norm of Lemma 6.21.12. The step from the type $X$ to a parallel monomial in $X$ is Lemma 6.21.12, part 2, and it takes a $p$-th root of a leading residue with $\Gamma = p\Gamma$. Without (B1) the residue of $X\partial_Xg'$ need not be a $p$-th power times $X^j$.
4. The case $m = 1$ without (G). (G) enters Proposition 6.26.21 only through Corollary 6.13.10, which is the normal form of Giraud in dimension $2$. By Proposition 6.30.23, (NF) for rank $1$ is a monomial normal form in a regular local ring of dimension $2$. We found no proof and no counterexample.

### Descent through one step of index $p$

This part follows Problem 6.8.16 and the base change of Theorem 7.4.19. We call a field *rational* if it is a rational complete field of rational rank $m$ (Definition 7.1.2, part 2), and a system is a rational coordinate system (Definition 7.4.8), with the slot $0$ for $T$ and the slots $1$ to $m$ for $X$. A system $\omega$ is *positive* if $\nu(\omega_i) > 0$ for each $i$, and then $A = k[[\omega]] \subseteq \mathbb{G}$ by Lemma 6.12.3. We use (F1) of Section 6.1: a finite extension of a complete field inside a valued field is complete, so it is closed. We also use this standard fact. (P5) If $[L : L^p] < \infty$ and $s \in L \setminus L^p$, then $[L^p(s) : L^p] = p$, so $L^p(s') = L^p(s)$ for each $s' \in L^p(s) \setminus L^p$.

#### The descent lemma

**Lemma 7.10.30 (derivations of a system).** Let $\mathbb{G}$ be rational of the analytic regime, with a system $\omega$.

1. There are unique derivations $\partial_i$ of $\mathbb{G}$ with $\partial_i(\omega_l) = \delta_{il}$, and each derivation $D$ of $\mathbb{G}$ is $\sum_iD(\omega_i)\partial_i$.
2. Each $\partial_i$ is continuous: $\nu(\partial_ig) \ge \nu(g) - \kappa - \nu(\omega_i)$, with $\kappa$ as in Lemma 7.4.4, part 1.
3. If $\omega$ is positive, then $\partial_i(A) \subseteq A$, and on $A$ the map $\partial_i$ is the formal partial derivative. If $D(\omega_i) \in A$ for each $i$, then $D(A) \subseteq A$.

Status: a claim with a written proof, checked by one referee. From R4. It is standard. No outside expert has read it.

This statement is not in Lean.

*Proof.* By Lemma 7.4.10, part 1, $\omega$ is a $p$-basis, so $\mathbb{G} \cong \mathbb{G}^p[Y]/(Y_l^p - \omega_l^p)_l$. The derivation $\partial/\partial Y_i$ kills the generators of the ideal, so it gives $\partial_i$. Each derivation kills $\mathbb{G}^p$, so $D - \sum_iD(\omega_i)\partial_i$ kills $\mathbb{G}^p$ and $\omega$, so it is $0$. This gives part 1 and the uniqueness. For part 2 write $g = \sum_{\beta < p}a_\beta^p\omega^\beta$. Then $\partial_ig = \sum_\beta\beta_ia_\beta^p\omega^{\beta - e_i}$, and Lemma 7.4.4, part 1, gives $\nu(a_\beta^p\omega^\beta) \ge \nu(g) - \kappa$. For part 3, $\partial_i(\omega^\alpha) = \alpha_i\omega^{\alpha - e_i}$, and an element of $A$ is a limit of polynomials in $\omega$ (Lemma 6.12.3, part 1). By part 2, $\partial_i$ commutes with this limit. The last claim follows from part 1. $\square$

**Lemma 7.10.31 (the descent lemma).** Let $\mathbb{G}$ be rational of the analytic regime, let $\mathbb{E}$ be a field with $\mathbb{G}^p \subseteq \mathbb{E} \subseteq \mathbb{G}$ and $[\mathbb{G} : \mathbb{E}] = p$, with the restricted valuation, and fix a slot $j \in \{0, \dots, m\}$. These are equivalent.

1. $\mathbb{G}$ has a system $\omega$ with $\omega_i \in \mathbb{E}$ for each $i \ne j$.
2. $\mathbb{E}$ is rational, and it has a system $\zeta$ with $\zeta_j \in \mathbb{G}^p$.

The systems are related by $\zeta_j = \omega_j^p$ and $\zeta_i = \omega_i$ for $i \ne j$, and $\mathbb{E}$ is of the analytic regime. The direction from part 2 to part 1 uses about $\mathbb{G}$ only that it is complete, that $\nu$ has rank one and is trivial on $k$, that the residue field is $k$, and that $\Gamma_{\mathbb{G}}$ has rational rank $m$. Its conclusion includes that $\mathbb{G}$ is rational.

Status: a claim with a written proof, checked by one referee. From R4, with the referee's fix: the weaker hypothesis for the direction from part 2 to part 1 is stated. The handbook has the case $\mathbb{E} = \mathbb{F}$, $\mathbb{G} = \mathbb{F}^{1/p}$ in the proof of Proposition 6.12.16, and the case of a member in Proposition 7.4.28, part 4. No outside expert has read it.

This statement is not in Lean.

*Proof.* From 1 to 2. Put $\zeta_j = \omega_j^p$ and $\zeta_i = \omega_i$ for $i \ne j$. Then $k(\zeta) \subseteq \mathbb{E}$, and $\zeta$ is algebraically independent, because $k(\omega)$ is algebraic over $k(\zeta)$. The $X$-values of $\zeta$ are those of $\omega$, with at most one of them multiplied by $p$, so they stay independent over $\mathbb{Q}$. The field $\mathbb{G}^p$ is complete (Lemma 7.2.2, part 1), and $\mathbb{E}$ is finite over it, so $\mathbb{E}$ is closed by (F1). Let $\mathbb{A}$ be the closure of $k(\zeta)$ in $\mathbb{G}$. Then $\mathbb{A} \subseteq \mathbb{E}$, and $\mathbb{A}(\omega_j)$ has degree at most $p$ over $\mathbb{A}$, so it is closed by (F1). It contains $k(\omega)$, which is dense, so $\mathbb{A}(\omega_j) = \mathbb{G}$ and $[\mathbb{G} : \mathbb{A}] \le p$. With $\mathbb{A} \subseteq \mathbb{E}$ and $[\mathbb{G} : \mathbb{E}] = p$, this gives $\mathbb{A} = \mathbb{E}$. So $k(\zeta)$ is dense in $\mathbb{E}$. The field $\mathbb{E}$ is complete, the residue field is $k$, and the value group lies between $p\Gamma_{\mathbb{G}}$ and $\Gamma_{\mathbb{G}}$, so it has rational rank $m$. So $\mathbb{E}$ is rational with the system $\zeta$. It is of the analytic regime because it is finite over $\mathbb{G}^p$ (Lemma 6.2.1).

From 2 to 1. Write $\zeta_j = w^p$ with $w \in \mathbb{G}$. Since $\zeta$ is a $p$-basis of $\mathbb{E}$ (Lemma 7.4.10, part 1), $\zeta_j \notin \mathbb{E}^p$, so $w \notin \mathbb{E}$ and $\mathbb{G} = \mathbb{E}(w)$. Let $\omega$ be $\zeta$ with $\zeta_j$ replaced by $w$. The closure of $k(\omega)$ in $\mathbb{G}$ contains the closure $\mathbb{E}$ of $k(\zeta)$ and $w$, so it is $\mathbb{G}$. The family $\omega$ is algebraically independent, since it has $m + 1$ elements and $k(\omega)$ is algebraic over $k(\zeta)$. Its $X$-values are those of $\zeta$, with at most one divided by $p$. This is the argument of Proposition 7.4.28, part 4. $\square$

**Corollary 7.10.32 (the form of (UP)).** Let $\mathbb{F}$ be rational of the analytic regime, let $c \in \mathbb{F} \setminus \mathbb{F}^p$, and put $\mathbb{G} = \mathbb{F}(c^{1/p})$. These are equivalent.

1. $\mathbb{G}$ has a system with $m$ entries in $\mathbb{F}$.
2. $\mathbb{F}$ has a system $\zeta$ and an index $j$ with $\mathbb{F}^p(c) = \mathbb{F}^p(\zeta_j)$.

Let $\mathcal{A}(\mathbb{F})$ be the set of $c$ with these properties. By Lemma 6.26.4 we may take $j = 0$, so $c \in \mathcal{A}$ if and only if (NF) holds for $c$ (Definition 6.26.15), if and only if $dc \in \mathbb{F}\,dT$ for some system $(T, X)$ (Lemma 6.12.15, part 1).

Status: a claim with a written proof, checked by one referee. From R4, with the referee's fix on the hypothesis of Lemma 7.10.31. No outside expert has read it.

This statement is not in Lean.

*Proof.* Apply Lemma 7.10.31 with $\mathbb{E} = \mathbb{F}$. Here $\mathbb{G}^p = \mathbb{F}^p(c) \subseteq \mathbb{F}$ and $[\mathbb{G} : \mathbb{F}] = p$. From 1 to 2, $\mathbb{G}$ is rational by part 1, and the lemma applies. From 2 to 1, $\mathbb{G}$ is complete, of rank one, with residue field $k$ and rational rank $m$, by the remark after Definition 7.4.26. So the weak form of the lemma applies, and it shows that $\mathbb{G}$ is rational. Condition 2 of the lemma says $\zeta_j \in \mathbb{F}^p(c)$. Since $\zeta_j \notin \mathbb{F}^p$, (P5) makes this equivalent to $\mathbb{F}^p(\zeta_j) = \mathbb{F}^p(c)$. $\square$

So $\mathcal{A}$ is the set of elements with (NF), seen from the side of descent. By Proposition 6.26.17, $\mathcal{A} \subseteq \mathcal{G}$. The referee checked these further facts against the proofs of the handbook. $\mathcal{A}$ is invariant under the automorphisms of the valued field over $k$, it depends only on $\mathbb{F}^p(c)$, and it is open and closed in $\mathbb{F} \setminus \mathbb{F}^p$ by Proposition 7.4.28, part 2. By the proof of Proposition 6.12.11, part 2, $\mathcal{A} = \mathbb{F} \setminus \mathbb{F}^p$ as soon as $\mathcal{A}$ contains $k[\zeta] \setminus k[\zeta^p]$ for one system $\zeta$. $\mathcal{A}$ contains each element that Lemma 6.12.6 and Propositions 6.12.7, 6.12.9 and 6.12.10 make good, since each of these proofs produces an explicit member. The equality $\mathcal{A} = \mathcal{G}$ is the converse question after Lemma 6.12.15. Under (G1) to (G4), Theorem 7.7.15 gives $\mathcal{A} = \mathbb{F} \setminus \mathbb{F}^p$ for $m = 1$: in its first case $\mathbb{F}^p(c) = \mathbb{F}^p(y)$ for a member $y$, and in its second case $\mathbb{F}^p(c) = \mathbb{F}^p(y_1^{n_1}y_2^{n_2})$ with $1 \le n_i \le p - 1$, which is in $\mathcal{A}$ by Lemma 6.12.6.

#### The codimension one form

**Proposition 7.10.33 ((UP$_m$) is descent by steps of index $p$).** Let (D$_m$) be this statement: for each rational $\mathbb{G}$ of the analytic regime and each field $\mathbb{E}$ with $\mathbb{G}^p \subseteq \mathbb{E} \subseteq \mathbb{G}$ and $[\mathbb{G} : \mathbb{E}] = p$, the field $\mathbb{E}$ is rational. Then (UP$_m$) holds if and only if (D$_m$) holds.

Status: a claim with a written proof, checked by one referee. From R4. It makes exact, on the complete level, the remark of Remark 6.9.17 that the descent needs $m$ steps of degree $p$. No outside expert has read it.

This statement is not in Lean.

*Proof.* If (UP$_m$) holds, then (D$_m$) is a special case of Proposition 6.12.16. Conversely, we check the condition of Proposition 6.12.16. Let $\mathbb{F}^p \subseteq E \subseteq \mathbb{F}$. Choose a $p$-basis $a_1, \dots, a_r$ of $\mathbb{F}$ over $E$, so $[\mathbb{F} : E] = p^r$, and put $\mathbb{E}_s = E(a_{s+1}, \dots, a_r)$. Then $\mathbb{E}_0 = \mathbb{F}$, $\mathbb{E}_r = E$, and $[\mathbb{E}_{s-1} : \mathbb{E}_s] = p$ by $p$-independence. Also $\mathbb{E}_{s-1}^p \subseteq \mathbb{F}^p \subseteq \mathbb{E}_s$, and each $\mathbb{E}_s$ is of the analytic regime, since it is finite over $\mathbb{F}^p$ (Lemma 6.2.1). By induction on $s$ and (D$_m$) for $\mathbb{G} = \mathbb{E}_{s-1}$, each $\mathbb{E}_s$ is rational. $\square$

The point of this form is that one derivation governs each step. Fix a step and a nonzero $D$ in the line $\ell = \operatorname{Der}_{\mathbb{E}}(\mathbb{G})$. Then $\ell = \mathbb{G}D$, $\ker D = \mathbb{E}$, and $D^p = \kappa D$ with $\kappa \in \mathbb{E}$ (Lemma 6.7.1). One derivation replaces the module $\mathfrak{D}_c$ of rank $m$ of Remark 7.7.23, part 2.

#### The principal log module criterion

**Definition 7.10.34 (the log module of a derivation).** Let $\omega = (T, X)$ be a positive system of $\mathbb{G}$ with $A = k[[\omega]]$, and let $D \in \ell \setminus 0$. Let $J_A(D)$ be the $A$-submodule of $\mathbb{G}$ generated by $D(X_1)/X_1, \dots, D(X_m)/X_m$ and $D(T)$. This is the analogue of Definition 6.7.2. As in Lemma 6.7.3, parts 4 and 5, $J_A(\lambda D) = \lambda J_A(D)$, and if $J_A(D)$ is principal, then one of the $m + 1$ generators generates it. The proof of Lemma 6.7.3, part 5, uses only that $A$ is a local domain.

**Theorem 7.10.35 (the principal log module criterion).** Let $\mathbb{G}$, $\mathbb{E}$ and $D$ be as above. Assume that some positive system $\omega = (T, X)$ of $\mathbb{G}$ makes $J_A(D)$ principal. Then $\mathbb{E}$ is rational of the analytic regime. More precisely:

1. If $D(T)$ generates, put $E = D/D(T)$ and $y_i = \sum_{l < p}\frac{(-T)^l}{l!}E^l(X_i)$. Then $y_i \in X_i(1 + TA)$, and $(T^p, y)$ is a system of $\mathbb{E}$.
2. Otherwise, say $D(X_1)/X_1$ generates. Then there are a positive system $(t', X')$ of $\mathbb{G}$ with $X'_i \in X_iA^\times$, Laurent monomials $x_1, \dots, x_m$ in $X'$, and $t^* = t'X'^\gamma$ for some $\gamma \in \mathbb{Z}^m$, such that $(t^*, x)$ is a system of $\mathbb{E}$.

Status: a claim with a written proof, checked by one referee. From R4. It is the form of Theorem 6.7.4 for complete fields, with the henselian Step 7 of that proof replaced by an argument of density and degree. The referee checked that replacement. No outside expert has read it.

This statement is not in Lean.

The idea. On the power series ring $A$ the derivation behaves as on the good ring of Theorem 6.7.4, so Steps 1 to 6 of that proof apply unchanged. The last step of that proof used henselization, and here completeness and the degree count of Lemma 7.10.31 do the same work.

*Proof.* (1) We have $E(T) = 1$ and $E(X_i) = X_iu_i$ with $u_i \in A$, so $E(A) \subseteq A$ by Lemma 7.10.30, part 3. By Lemma 6.7.1, part 4, $E^p = \kappa E$, and $\kappa = E^p(T) = E^{p-1}(1) = 0$. The telescoping computation of Step 2 of the proof of Theorem 6.7.4, Case 1, gives $E(y_i) = \frac{(-T)^{p-1}}{(p-1)!}E^p(X_i) = 0$. So $y_i \in \ker E = \mathbb{E}$, and $y_i \in A$. Since $E(X_iw) = X_i(E(w) + u_iw)$, we get $E^l(X_i) \in X_iA$, so $y_i = X_i(1 + Tw_i)$ with $w_i \in A$. Then $1 + Tw_i \in A^\times$, $\nu(y_i) = \nu(X_i)$, and $(T, y)$ generates the maximal ideal of $A$, so it is a regular system of parameters. By Proposition 6.12.4, $(T, y)$ is a positive system of $\mathbb{G}$ with $y_i \in \mathbb{E}$. Lemma 7.10.31 with $j = 0$ gives the claim.

(2) Follow Steps 1 to 6 of the proof of Theorem 6.7.4, Case 2, with the good ring replaced by $A$. These steps use only that $A$ is a regular local ring with residue field $k$ and maximal ideal $(T, X)$, that $E(A) \subseteq A$ (Lemma 7.10.30, part 3), that $E^p = cE$ with $c \in \mathbb{E}$ (Lemma 6.7.1, part 4), and the lemma of Nakayama. With $E = (X_1/D(X_1))D$ they give: $E^p = E$ and $E(A) \subseteq \mathfrak{m}_A$; weights $a_i \in \mathbb{F}_p$ with $a_1 = 1$; eigenvectors $X'_i = w_iX_i$ with $w_i \in A^\times$, and an eigenvector $t'$ of weight $a_0$, such that $(t', X')$ is a regular system of parameters of $A$; and the elements $x_j = X'^{\beta^{(j)}}$ for a basis $\beta^{(j)}$ of $\Lambda_0 = \{\beta \in \mathbb{Z}^m : \sum_i\beta_ia_i \equiv 0 \bmod p\}$ and $t^* = t'X'^{-a_0e_1}$, all in $\ker E = \mathbb{E}$. Units of $A$ have value $0$, so $\nu(X'_i) = \nu(X_i)$, and $(t', X')$ is a positive system of $\mathbb{G}$ by Proposition 6.12.4. The $x_j$ have values independent over $\mathbb{Q}$ (Step 6 there).

The rest replaces Step 7 there. Since $\mathbb{Z}^m = \Lambda_0 + \mathbb{Z}e_1$ and $pe_1 \in \Lambda_0$, we have $k(X', t') = k(x, t^*)(X'_1)$ and $X_1'^p \in k(x)$. So $k(x, t^*)$ has transcendence degree $m + 1$. Its closure $\mathbb{A}$ lies in $\mathbb{E}$, since $\mathbb{E}$ is closed, and $\mathbb{A}(X'_1) = \mathbb{G}$ by (F1) and density. The degree argument of Lemma 7.10.31 gives $\mathbb{A} = \mathbb{E}$, and the other conditions are checked as there. $\square$

If $\mathbb{G}$ has a positive system $\omega$ with $\omega_1, \dots, \omega_m \in \mathbb{E}$, then $\mathbb{E} = \mathbb{G}^p(\omega_1, \dots, \omega_m)$, both being of index $p$. So $\partial_0 \in \ell$ and $J_A(\partial_0) = A$, which is case 1. A full converse, from "$\mathbb{E}$ is rational" to "some $J_A(D)$ is principal", needs control of positivity, and we do not have it. The referee also checked a variant, which allows the unit coefficient at an $X$-slot $j$ when for each other $X$-slot $i$ either $\nu(\omega_j) > \nu(\omega_i)$ or $E(\omega_i) \in \omega_iA$. The proof is that of case 1, with a unipotent change of the linear parts and the lemma of Nakayama.

**Example 7.10.36 (Example 7.7.28 through the chain).** Let $m = 2$, $p$ odd, and let $\zeta = (T, x_1, x_2)$ have the values $(1/p, 1, \sqrt{2})$, with $c = x_1^2 + x_2^2$. Use the chain $\mathbb{F} \supset \mathbb{E}_1 = \mathbb{F}^p(x_1, x_2) \supset \mathbb{E}_2 = \mathbb{F}^p(c)$. Each step has index $p$, since $c \in \mathbb{E}_1 \setminus \mathbb{F}^p$. In the first step $x_1, x_2 \in \mathbb{E}_1$, so Lemma 7.10.31 with $j = 0$ gives the system $(T^p, x_1, x_2)$ of $\mathbb{E}_1$. In the second step take $\omega = (T^p, x_1, x'_2)$ with $x'_2 = x_2/x_1$. It is positive with the values $(1, 1, \sqrt{2} - 1)$ (Remark 6.12.5, part 2), and $c = x_1^2(1 + x_2'^2)$. The line of the derivations of $\mathbb{E}_1$ that kill $T^p$ and $c$ is spanned by $D = x_1x'_2\partial_{x_1} - (1 + x_2'^2)\partial_{x'_2}$, since $D(c) = 2x_1^2x'_2(1 + x_2'^2) - 2x_1^2x'_2(1 + x_2'^2) = 0$. The generators of $J_A(D)$ are $0$, $x'_2$ and $-(1 + x_2'^2)/x'_2$, and the last one generates. So Theorem 7.10.35, case 2, applies, with the weights $1$ at $x'_2$, $0$ at $x_1$ and $0$ at $T^p$. The eigenvector of weight $0$ above $x_1$ is a unit multiple of $y = x_1(1 + x_2'^2)^{1/2}$, and $D(y) = 0$. So $\mathbb{E}_2$ has the system $(T^p, y, x_2'^p)$, with the $X$-values $1$ and $p(\sqrt{2} - 1)$. Directly: $y^2 = c$, and $y \in \mathbb{F}^p(c)$, because $y^{p+1} = c^{(p+1)/2}$ and $y^p \in \mathbb{F}^p$. In $\mathbb{F}$ the tuple $(T, y, x'_2)$ is a system (Proposition 6.12.4), so $c \in \mathcal{A}$.

The eigencoordinates $x_1 \pm ix_2$ of Example 7.7.28 diagonalize the whole module $\mathfrak{D}_c$, but they have equal values. The chain and the blowup $x'_2 = x_2/x_1$ make $J_A$ principal and keep independent values. The referee notes that the blowup was chosen by hand. So this example does not test whether a good chart exists in general.

**Conjecture 7.10.37 ((J$_m$)).** For each rational $\mathbb{G}$ of rational rank $m$ of the analytic regime, each $\mathbb{E}$ with $\mathbb{G}^p \subseteq \mathbb{E}$ and $[\mathbb{G} : \mathbb{E}] = p$, and each $D \in \ell \setminus 0$, there is a positive system $\omega$ of $\mathbb{G}$ such that $J_{k[[\omega]]}(D)$ is principal.

Status: an open conjecture. From R4. Beyond $m = 1$ the only evidence is one chart chosen by hand.

This statement is not in Lean.

By Theorem 7.10.35 and Proposition 7.10.33, (J$_m$) implies (UP$_m$). The referee checked this implication. (J$_m$) asks for a valuative principalization of the logarithmic module of one $p$-closed derivation in dimension $m + 1$. It is the analogue of Question 6.7.11 for complete fields. Formal changes of coordinates (Proposition 6.12.4) and monomial blowups (Remark 6.12.5, part 2) are both allowed here, so (J$_m$) is a priori weaker than Question 6.7.11. Theorem 7.10.35 moves all the difficulty of (D$_m$) into the existence of such a chart. Beyond $m = 1$ the only evidence is Example 7.10.36, with one chart chosen by hand. An induction on the chain of Proposition 7.10.33 fails: after one step the next line need not have a principal $J$ in the new coordinates, and we found no invariant that decreases (compare Remark 6.12.14).

**Conjecture 7.10.38 ($\mathcal{A} = \mathcal{G}$).** For each rational $\mathbb{F}$ of the analytic regime, $\mathcal{A}(\mathbb{F}) = \mathcal{G}(\mathbb{F})$. Equivalently, each good step descends and keeps $m$ entries of a system (Corollary 7.10.32).

Status: an open conjecture. From R4. It is the converse question stated after Lemma 6.12.15.

This statement is not in Lean.

The evidence is conditional or partial: $m = 1$ under (G1) to (G4), the special classes listed after Corollary 7.10.32, and Example 7.10.36. There is no unconditional evidence for $m \ge 2$. Together with (UP$_m$), the conjecture says that each field of rational rank $m$ satisfies (NF).

#### The base change of the instances is free

**Proposition 7.10.39 (the base change gives nothing for the instances).** Let $R = k(T, X)$ be a rational function field in the Setting with $\nu(X)$ independent over $\mathbb{Q}$, let $g_0 \in R$ with $g_0 \notin R^p(X)$, and put $F' = R(g_0^{1/p})$. This is the instance field of Proposition 7.4.30, part 3, after Step 1 of its proof.

1. $F'(X^{1/p^n}) = k(T^{1/p}, X^{1/p^n})$ for $n \ge 1$, and $E_n = F'^{p^n}(X) = k(T^{p^{n-1}}, X)$. So HR holds for these fields, and Theorem 7.4.19 holds for $(F', X)$ with $n_0 = 1$ but has no content, since $E_1 = R$.
2. If $g_0 \in k[T, X]$ and $\nu \ge 0$ on $T$ and $X$, then the conclusion of [Tem13, Theorem 1.3.2] for $K = F'$ and the model $\operatorname{Spec}k[T, X, W]/(W^p - g_0)$ holds with $l = k$, $L = R^{1/p}$ and the same model.
3. Proposition 7.4.15 holds for $(F', X)$ with $n = 1$, $l = \hat K_1$ and $T_1 = T^{1/p}$. This choice witnesses (G$_1$)($X$) of Proposition 7.4.25 if and only if $g_0 \in \mathbb{F}^p(T)$, with $\mathbb{F} = \hat R$.
4. HR($F'$) is the descent from $R^{1/p}$ to $F'$, of degree $p^m$.

Status: a claim with a written proof, checked by one referee. From R4, with the referee's fixes in parts 1 to 3. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) As in Step 3 of the proof of Proposition 7.4.30, part 3, $R = R^p(X, g_0)$. So $R^{1/p} = R(X^{1/p}, g_0^{1/p}) = F'(X^{1/p}) = k(T^{1/p}, X^{1/p})$, and adjoining $X^{1/p^n}$ gives $k(T^{1/p}, X^{1/p^n})$. With $F' = R(g_0^{1/p})$ we get $F'^{p^n} = R^{p^n}(g_0^{p^{n-1}})$. This is not $R^{p^{n-1}}$, since $F'$ is a proper subfield of $R^{1/p}$ of index $p^m$. Raising $R = R^p(X, g_0)$ to the power $p^{n-1}$ gives $R^{p^{n-1}} = R^{p^n}(X^{p^{n-1}}, g_0^{p^{n-1}})$. So $E_n = R^{p^n}(g_0^{p^{n-1}}, X^{p^{n-1}}, X) = R^{p^{n-1}}(X) = k(T^{p^{n-1}}, X)$. In each of these fields the $X$-entries have independent values, so HR holds with the obvious generators (Definition 7.1.1).

(2) The integral closure of $k[T, X]$ in $R^{1/p}$ is the polynomial ring $k[T^{1/p}, X^{1/p}]$. It contains $g_0^{1/p}$, so it is the normalization of the model in $L$. The valuation ring contains it, and its center is a $k$-point of affine space, since the residue field is $k$. This is a smooth point. The identity of the generic points is a morphism, so the model refines itself in the sense of [Tem13, Section 1.3], and $R^{1/p} | F'$ is purely inseparable, since $(R^{1/p})^p = R \subseteq F'$.

(3) $\hat F'_1$ is the closure of $k(T^{1/p}, X^{1/p})$, which is $\mathbb{F}^{1/p}$, and it is the closure of $\hat K_1(T^{1/p})$. Also $\hat F' = \mathbb{F}(g_0^{1/p})$. So $T^{1/p} \in \hat F'$ if and only if $T \in \mathbb{F}^p(g_0)$. By (P5), since $T, g_0 \notin \mathbb{F}^p$, this holds if and only if $\mathbb{F}^p(T) = \mathbb{F}^p(g_0)$, that is, $g_0 \in \mathbb{F}^p(T)$.

(4) This follows from part 1. $\square$

So for the instances that are equivalent to (UP$_m$), the theorems of Temkin and of Knaf and Kuhlmann give nothing beyond the field $R^{1/p}$, where everything is trivial. The whole content is the descent. This makes item 3 of Remark 7.10.7 exact.

**Proposition 7.10.40 (descent with a fixed $X$).** Let $\mathbb{F}$ be rational with a system $(T, X)$, let $c \in \mathbb{F} \setminus \mathbb{F}^p$, put $\mathbb{G} = \mathbb{F}(c^{1/p})$, and let $\hat K$ be the closure of $k(X)$. These are equivalent.

1. $\mathbb{G}$ is the closure of $\hat K(W)$ for some $W \in \mathbb{G}$.
2. $(W, X)$ is a system of $\mathbb{G}$ for some $W$.
3. $\mathbb{F}$ has a system $(Z, X)$ with $\mathbb{F}^p(Z) = \mathbb{F}^p(c)$.

A necessary condition is $c \notin \mathbb{F}^p(X)$. It is also necessary for the weaker condition that $\mathbb{G}$ is the closure of $l(W)$ for some $W$ and some field $l$ with $\hat K \subseteq l \subseteq \mathbb{G}$, finite and separable over $\hat K$. For the instance $F' = R(g_0^{1/p})$ with $c = g_0$, this weaker condition is (G$_0$)($X$) of Proposition 7.4.25, and condition 1 is (G$_0$)($X$) with $l = \hat K_0$.

Status: a claim with a written proof, checked by one referee. From R4, with the referee's fixes: the link to (G$_0$)($X$) holds only for $l = \hat K_0$, and the test on Example 7.4.32 is corrected below. No outside expert has read it.

This statement is not in Lean.

*Proof.* From 1 to 2. The closure of $k(X, W)$ contains $\hat K(W)$, so it is $\mathbb{G}$. If $W$ were algebraic over $k(X)$, then $\hat K(W)$ would be finite over the complete field $\hat K$, so closed, so equal to $\mathbb{G}$. But $[\hat K : \hat K^p] \le p^m$, because $\hat K^p(X)$ is closed and dense in $\hat K$, and Lemma 6.2.1 would give $[\mathbb{G} : \mathbb{G}^p] \le p^m$, which is false. So $W$ is transcendental over $k(X)$, and the other conditions hold as in Lemma 7.10.31. From 2 to 1 is clear, since $k(W, X) \subseteq \hat K(W)$. Parts 2 and 3 are equivalent by Lemma 7.10.31 with $\mathbb{E} = \mathbb{F}$ and $j = 0$, in its weak form for the direction from 3 to 2, and (P5).

For the necessary condition, assume the weaker condition. Since $l$ is finite and separable over $\hat K$, $l = \hat Kl^p$. Also $\hat K = \hat K^p(X)$, since $\hat K^p(X)$ is closed by (F1) and dense. So $l \subseteq \mathbb{G}^p(X)$. The field $\mathbb{G}^p(X, W)$ is finite over the complete field $\mathbb{G}^p$, so it is closed, and it contains $l(W)$, so it is $\mathbb{G}$. By Lemma 6.2.1, $[\mathbb{G} : \mathbb{G}^p] = p^{m+1}$, so $X_1, \dots, X_m, W$ is a $p$-basis of $\mathbb{G}$, and $[\mathbb{G}^p(X) : \mathbb{G}^p] = p^m$. If $c \in \mathbb{F}^p(X)$, then $\mathbb{G}^p(X) = \mathbb{F}^p(c, X) = \mathbb{F}^p(X)$, whose degree over $\mathbb{G}^p = \mathbb{F}^p(c)$ is at most $p^m/p = p^{m-1}$. This is a contradiction. Condition 3 gives condition 1, which gives the weaker condition, so the necessary condition holds for all of them. $\square$

For $c = X_1$ condition 3 fails for this $X$, although $c \in \mathcal{A}$. So descent with a fixed $X$ is strictly stronger than descent. Example 7.4.32 is a handbook instance: there $(u, g)$ is a system and $c = g$, so with $X = g$ condition 3 fails, while it holds with $X = x$ and $Z = g$, and with $X = u$ and $Z = g$. In Example 7.4.24, condition 3 holds with $X = x$ at each level. The route through (G$_0$)($X$) must allow $X$ to move.

**Lemma 7.10.41 (the tame theory of Kuhlmann does not reach these fields).**

1. A henselian valued field $K$ of characteristic $p$ with a nontrivial valuation and $\Gamma_K \ne p\Gamma_K$ is not separably tame in the sense of [ER2, Section 1.1].
2. If $K$ is henselian with a perfect residue field and $K' | K$ is purely inseparable of degree $p$, then $K' | K$ is not tame.

Status: a claim with a written proof, checked by one referee. From R4. It proves the claim of Remark 7.10.7, item 5. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Take $\gamma > 0$ in $\Gamma_K \setminus p\Gamma_K$ and $a$ with $\nu(a) = \gamma$. Let $\vartheta$ be a root of the separable polynomial $Z^p - Z - a^{-1}$. If $\nu(\vartheta) \ge 0$, then $\nu(\vartheta^p - \vartheta) \ge 0 > -\gamma$, which is false. So $\nu(\vartheta) < 0$ and $p\nu(\vartheta) = -\gamma$. The class of $\nu(\vartheta)$ has order $p$ in $\Gamma_{K(\vartheta)}/\Gamma_K$, and the fundamental inequality gives the ramification index $p$. So (TE1) of [ER2] fails for $K(\vartheta) | K$. (2) The residue extension is purely inseparable over a perfect field, so it is trivial. So either $e = p$ and (TE1) fails, or $e = f = 1$ and (TE3) fails. $\square$

So each henselian field that is algebraic over $k(x)$ with a finitely generated nonzero value group, such as $k(x^{1/p^n})^h$, is not separably tame, and [ER2, Theorems 1.2 and 1.3] do not apply over it. After henselization each link of the tower of Lemma 7.4.21 is a purely inseparable step of degree $p$, so it is not tame, and [ER2, Theorem 1.4], which descends along tame extensions, gives nothing. [ER2, Theorem 1.6] does apply: for $F$ in the Setting and $x \in F^m$ with independent values, there is a finite extension $L$ of $K = k(x)$ with $F.L$ in the Setting and HR($F.L$). The hypotheses hold: $F | K$ has transcendence degree $1$, $\Gamma_F/\Gamma_K$ is torsion, and the residue extension is algebraic, and the proof of Lemma 7.4.17 gives $L \subseteq k(y)^h$. This answers the comparison that Remark 6.9.16 left open. But $L | K$ may have a separable part, and the descent along it is a different open problem (Remark 6.8.17). Theorem 7.4.19 gives the special form $L = K(x^{1/p^n})$.

**Remark 7.10.42 (heuristic: a fixed base can need the base change).** For a fixed base $\hat K_n$, the failure of (G$_0$)($X$) resembles a disc that is not split over $\hat K_0$ but becomes split over $\hat K_n$ [Tem13, Example 3.1.5]. Over a deeply ramified base, [Tem13, Lemma 3.1.6 and Proposition 3.1.7] give splitting. In characteristic $p$ a deeply ramified field must have a value group that is not discrete, and only the completed perfect hull $\hat K_\infty$ is perfect. No finite $\hat K_n$ is. So the analogy points at $\hat K_\infty$, and we did not check whether $\hat K_\infty$ is deeply ramified in the sense of Temkin. This suggests that a fixed $X$ can need the base change. It does not obstruct HR, which may change $X$. This is not a proof.

### The norm and orthogonal bases

This part uses the norm $|\omega|$ on $\Omega_{\mathbb{F}}$ (Definition 6.19.2, Theorem 7.6.4), the graded pieces $V_\gamma$ and the classes of exact forms $E_\gamma$ (Proposition 6.22.6, Theorem 7.6.7), orthogonal families (Definition 6.22.4), and the condition (A) of Section 6.22: $\Gamma = p\Gamma$, and the residue field is perfect with a lift. Here the residue field is $k$, and $k$ is algebraically closed wherever $\mathcal{G}$ appears. We write OB for an orthogonal basis of $\Omega_{\mathbb{F}}$, and ORCS for a system with orthogonal differentials. In the analytic regime a system is a $p$-basis, so an ORCS gives an OB.

#### Criteria for an orthogonal basis

**Lemma 7.10.43 (the graded test).** Let $\omega_1, \dots, \omega_r \in \Omega_{\mathbb{F}} \setminus \{0\}$. Group the indices into blocks $P$ by the coset $|\omega_l| + \Gamma$. For each block fix $\gamma_P$ in that coset, and for $l \in P$ fix $b_l \in \mathbb{F}^\times$ with $\nu(b_l) = \gamma_P - |\omega_l|$. Then $(\omega_l)$ is orthogonal if and only if, for each block $P$, the classes $[b_l\omega_l]$ with $l \in P$ are linearly independent over $k$ in $V_{\gamma_P}$. There is no condition on $\Gamma$.

Status: a claim with a written proof, checked by one referee. From R5. No outside expert has read it.

This statement is not in Lean.

*Proof.* Each $|b_l\omega_l| = \gamma_P$, so each class is not zero. Assume orthogonality, and let $\sum_{l \in P}\lambda_l[b_l\omega_l] = 0$ with $\lambda \in k^P \setminus 0$. Then $|\sum\lambda_lb_l\omega_l| > \gamma_P$, while orthogonality gives $\min_{\lambda_l \ne 0}(\nu(\lambda_lb_l) + |\omega_l|) = \gamma_P$. This is a contradiction.

Conversely, let $f_l \in \mathbb{F}$, not all $0$, put $\mu = \min_l(\nu(f_l) + |\omega_l|)$, and let $J$ be the set of indices where the minimum is reached. Since $\nu(f_l) \in \Gamma$, $J$ lies in one block $P$. The terms with $l \notin J$ have a sum of norm greater than $\mu$. For $l \in J$, $\nu(f_l/b_l) = \mu - \gamma_P$. Fix $l_0 \in J$ and put $a = f_{l_0}/b_{l_0}$. Then $f_l/b_l = au_l$ with $\nu(u_l) = 0$, and $u_l = \lambda_l + \epsilon_l$ with $\lambda_l \in k^\times$ and $\nu(\epsilon_l) > 0$, since the residue field is $k \subseteq \mathbb{F}$. So $\sum_{l \in J}f_l\omega_l = a(\sum_J\lambda_lb_l\omega_l + \sum_J\epsilon_lb_l\omega_l)$. The second inner sum has norm greater than $\gamma_P$, and the first has norm $\gamma_P$ by the independence of the classes. By Proposition 6.19.3, part 1, the bracket has norm $\gamma_P$, so $|\sum_Jf_l\omega_l| = \mu$, and adding the other terms keeps the norm $\mu$. $\square$

**Proposition 7.10.44 (the criterion for an orthogonal basis).** The norms of the nonzero forms meet finitely many cosets $P_1, \dots, P_q$ of $\Gamma$, with $q \le N$ (Theorem 6.19.5). Pick $\gamma_a \in P_a$. Then $\sum_a\dim_kV_{\gamma_a} \le N$, and $\Omega_{\mathbb{F}}$ has an OB if and only if $\sum_a\dim_kV_{\gamma_a} = N$. If $(\omega_l)$ is an OB, then exactly $\dim_kV_{\gamma_a}$ of its members have their norm in $P_a$.

Status: a claim with a written proof, checked by one referee. From R5. The bound is also Theorem 7.6.7, part 3. No outside expert has read it.

This statement is not in Lean.

*Proof.* For each $a$ take forms of norm $\gamma_a$ whose classes are independent over $k$ in $V_{\gamma_a}$. By Lemma 7.10.43 with $b = 1$, the union of these families is orthogonal, so it is linearly independent over $\mathbb{F}$ and has at most $N$ members. This gives the bound, and if the sum is $N$ it gives an OB. Conversely, for an OB $(\omega_l)_{l \le N}$, Lemma 7.10.43 shows that the rescaled members with norm in $P_a$ have independent classes in $V_{\gamma_a}$. So the sum is at least $N$, and equality forces the count in each block. $\square$

For the fields of kind (NA) of Section 6.23, Proposition 6.23.14, part 1, gives $\dim_kV_0 \ge m$, and Theorem 6.23.18, part 1, puts all norms in $\Gamma_0$ and gives no OB. So Proposition 7.10.44 gives $\dim_kV_0 = m$ exactly.

**Proposition 7.10.45 (the flag criterion).** Let $W \subseteq \Omega_{\mathbb{F}}$ have an orthogonal basis $w_1, \dots, w_r$, let $\omega \notin W$, and put $\delta = \sup_{v \in W}|\omega - v|$.

1. $\delta < \infty$.
2. If $\delta$ is attained at $v_0$, then $(\omega - v_0, w_1, \dots, w_r)$ is orthogonal, and $|\omega - v_0| = \delta$.
3. If $\delta$ is not attained, then $|\omega - v| \in \bigcup_i(|w_i| + \Gamma)$ for each $v \in W$, and $W + \mathbb{F}\omega$ has the same set of norms as $W$.
4. $\Omega_{\mathbb{F}}$ has an OB if and only if there is a basis $\omega_1, \dots, \omega_N$ such that for each $j$ the supremum of $|\omega_j - v|$ over $v$ in the span of $\omega_1, \dots, \omega_{j-1}$ is attained.

Status: a claim with a written proof, checked by one referee. From R5. It extends Lemma 6.19.6 to each dimension. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Assume $|\omega - v_n| \to \infty$ with $v_n = \sum_ia_{n,i}w_i$. Then $|v_n - v_{n'}| \ge \min(|\omega - v_n|, |\omega - v_{n'}|)$, and by orthogonality each sequence $(a_{n,i})_n$ is Cauchy, with a limit $a_i$ in the complete field $\mathbb{F}$. For $v = \sum_ia_iw_i$ we get $|\omega - v| = \infty$, so $\omega = v \in W$. This is false.

(2) Put $\omega' = \omega - v_0$. For $a \ne 0$ and $v = \sum_i(b_i/a)w_i$, $|a\omega' + \sum_ib_iw_i| = \nu(a) + |\omega' + v|$, and $|\omega' + v| = |\omega - (v_0 - v)| \le \delta$. If $|v| < \delta$, then $|\omega' + v| = |v|$. If $|v| > \delta$, it is $\delta$. If $|v| = \delta$, then $\delta \ge |\omega' + v| \ge \delta$. So $|\omega' + v| = \min(\delta, |v|)$, with $|v| = \min_i(\nu(b_i) - \nu(a) + |w_i|)$. The case $a = 0$ is the orthogonality of the $w_i$.

(3) Given $v$, pick $v' \in W$ with $|\omega - v'| > |\omega - v|$. Then $v' - v$ has the norm $|\omega - v|$, and since $v' - v \in W \setminus 0$, this norm is $\min_i(\nu(c_i) + |w_i|)$, which lies in $\bigcup_i(|w_i| + \Gamma)$. For $a \ne 0$, $|a\omega + u| = \nu(a) + |\omega + u/a|$ lies in the same union.

(4) If such a basis exists, apply part 2 $N$ times. The span does not change. Conversely, for an OB take $v = 0$: $|\omega_j + \sum_{i < j}f_i\omega_i| \le |\omega_j|$. $\square$

So an OB fails exactly when, along each flag, the distance from some form to a subspace is not attained. This is the mechanism of the kind (NA) (Proposition 6.23.16, part 2).

**Proposition 7.10.46 (the case $N = 2$).** Let $m = 1$.

1. These are equivalent: there is an OB; for each basis $(e_1, e_2)$ the supremum $\sup_f|e_1 + fe_2|$ is attained; the same holds for some basis.
2. If there is no OB, then all nonzero norms lie in one coset $P$ of $\Gamma$, and $\dim_kV_\gamma = 1$ for $\gamma \in P$.
3. Assume (A). Then $\mathbb{F}$ has a $p$-basis with orthogonal differentials if and only if $\mathbb{F}$ has at least two directions. Without such a basis, each $s \in \mathbb{F} \setminus \mathbb{F}^p$ satisfies $s \parallel T$.

Status: a claim with a written proof, checked by one referee. From R5. Part 3 uses that $\mathbb{F}$ is rational complete, so that $T$ is a member of a system. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The third condition gives an OB by Lemma 6.19.6, part 2. For the converse let $(u_1, u_2)$ be an OB, $e_2 = au_1 + bu_2$ and $e_1 = \alpha u_1 + \beta u_2$. If $a = 0$, then $|e_1 + fe_2| \le \nu(\alpha) + |u_1|$ with equality at $f = -\beta/b$, and the case $b = 0$ is symmetric. If $ab \ne 0$, put $x = \alpha + fa$, $y = \beta + fb$, $\kappa = \alpha/a - \beta/b \ne 0$, $A = \nu(a) + |u_1|$ and $B = \nu(b) + |u_2|$. Then $x/a - y/b = \kappa$, and $|e_1 + fe_2| = \min(\nu(x/a) + A, \nu(y/b) + B)$. If $\nu(x/a) \le \nu(\kappa)$ this is at most $\nu(\kappa) + A$, and otherwise $\nu(y/b) = \nu(\kappa)$ and it is at most $\nu(\kappa) + B$. So the supremum is at most $\nu(\kappa) + \max(A, B)$, and it is attained at $f = -\beta/b$ if $A \ge B$ and at $f = -\alpha/a$ otherwise.

(2) By part 1 the supremum for $(dT, dX)$ is not attained, and Lemma 6.19.6, part 1, puts all norms in one coset. Proposition 7.10.44 gives $1 \le \dim V_\gamma < 2$.

(3) By Remark 6.22.9, part 2, such a $p$-basis exists if and only if $r = 2$, and by Corollary 6.22.8 the directions are $\bigsqcup_C\mathbb{P}(k^C)$ with $\sum|C| = r$. If $r = 1$ there is exactly one direction, and $T$ lies in it. If $r = 2$ there are two classes, so two directions, or one class of size $2$, with the infinite set $\mathbb{P}^1(k)$ of directions. $\square$

**Remark 7.10.47 (Section 6.23, restated).** This remark adds nothing to Section 6.23. For each $m \ge 2$ and each algebraically closed $k$, the fields of kind (NA) (Corollary 6.23.25, Proposition 6.23.13, part 4) are rational complete of the analytic regime, have $\mathcal{G} = \mathbb{F} \setminus \mathbb{F}^p$ (Theorem 6.23.18, part 3, Remark 6.23.27), and have no OB (Theorem 6.23.18, part 1). Their value group is free of rank $m$, so $s_{\mathbb{F}} = m$ and $\Gamma \ne p\Gamma$. They are not in the open class, and (UP) for them was known before through Proposition 6.12.1, part 2, which rests on Theorem 5.1.1, or through Lemma 6.11.12, part 2, which rests on Proposition 6.11.11, part 5. Section 6.23 itself says that this gives no new case of (UP). So the known (UP$_2$) does not imply an OB when $\Gamma \ne p\Gamma$ and $s_{\mathbb{F}} = m$, and an extension of Theorem 6.22.5 to $\Gamma \ne p\Gamma$ (Problem 6.22.25) cannot always give $N$ orthogonal differentials. This is not an answer to Problem 6.22.23, which assumes $\Gamma = p\Gamma$. Whether orthogonality is needed for (UP) inside the open class is unknown. For $m = 1$ no field is known to lack an OB. The construction of Section 6.23 needs $m \ge 2$, because for $m = 1$ the group $\Gamma_0$ is discrete and $\tau$ cannot be immediate.

#### The reduction to the elements $g_\lambda$

**Lemma 7.10.48 (constant combinations are good).** Let $\zeta = (T, X)$ be any system and $\lambda \in k^{m+1} \setminus 0$. Then $g = \sum_i\lambda_i\zeta_i \in \mathcal{G}$. No orthogonality and no condition on $\Gamma$ are needed.

Status: not new. It is the argument in the proof of Theorem 6.22.11, part 2, written out on its own. A referee checked it.

This statement is not in Lean.

*Proof.* If $\lambda_0 \ne 0$, then $k(g, X) = k(T, X)$, so $(g, X)$ is a system (Remark 6.12.5, part 2), and $g \in \mathcal{G}$ by Proposition 6.11.11, part 4. If $\lambda_0 = 0$, the values $\nu(X_i)$ are pairwise different, so $\nu(g) = \nu(X_{i_1})$ for the index $i_1$ in the support of $\lambda$ with the least value. Replace $X_{i_1}$ by $g$. The field $k(T, X)$ and the values do not change, so this is a system, and $g \in \mathcal{G}$. $\square$

**Lemma 7.10.49 (only the leading coefficients matter).** Let $\zeta$ have orthogonal differentials, let $S$ be a set of indices, $\lambda_i \in k^\times$, and $c_i, c'_i \in \mathbb{F}^\times$ with $p\nu(c_i) + \delta_i = D$ and $\nu(c_i - c'_i) > \nu(c_i)$ for $i \in S$. Put $g = \sum_S\lambda_ic_i^p\zeta_i$ and $g' = \sum_S\lambda_ic_i'^p\zeta_i$. Then $\operatorname{dist}(g) = \operatorname{dist}(g') = D$ and $g \parallel g'$.

Status: a claim with a written proof, checked by one referee. From R5. No outside expert has read it.

This statement is not in Lean.

*Proof.* By orthogonality and $|a^pd\zeta_i| = p\nu(a) + \delta_i$ (Proposition 6.19.3), $\operatorname{dist}(g) = |\sum_S\lambda_ic_i^pd\zeta_i| = D$, and the same holds for $g'$. Also $\operatorname{dist}(g - g') = |\sum_S\lambda_i(c_i - c'_i)^pd\zeta_i| \ge \min_i(p\nu(c_i - c'_i) + \delta_i) > D$. This is Definition 6.22.1 with the constant $1$. $\square$

**Theorem 7.10.50 (the exact reduction for a field with an ORCS).** This applies only to fields that have an ORCS. Whether each field with $\Gamma = p\Gamma$ has one is the open first question of Problem 6.22.23. Let $\Gamma = p\Gamma$, and let $\zeta$ be an ORCS with distances $\delta_i$ and values $\tau_i$. Call $i$ and $j$ equivalent if $\delta_i - \delta_j \in \Gamma$. For each class $C$ fix $i_C \in C$, and for $i \in C$ fix $M_i$ with $p\nu(M_i) = \delta_{i_C} - \delta_i$.

1. $(M_i^p\zeta_i)_i$ is a distance basis with the same classes. So $\mathcal{G} = \mathbb{F} \setminus \mathbb{F}^p$ if and only if $g_\lambda = \sum_{i \in C}\lambda_iM_i^p\zeta_i \in \mathcal{G}$ for each class $C$ and each $\lambda \in k^C \setminus 0$.
2. If $\delta_i$ is constant on the support $S$ of $\lambda$, then $g_\lambda \in \mathcal{G}$.

So for such a field, (UP) is equivalent to $g_\lambda \in \mathcal{G}$ for the $\lambda$ whose support contains two indices of one class with different distances. This is the form of Problem 6.22.24 with many terms. Theorem 6.22.11 is the case where no such $\lambda$ exists.

Status: a claim with a written proof, checked by one referee. From R5. It depends on Theorem 6.22.5 and Corollary 6.22.7. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Scaling keeps orthogonality. The distances are $\operatorname{dist}(M_i^p\zeta_i) = p\nu(M_i) + \delta_i = \delta_{i_C}$, so they are constant on classes and lie in different cosets of $\Gamma$ across classes. A family of $N$ such elements has property 2 of Definition 6.22.4. Theorem 6.22.5, part 2, and Lemma 6.22.2, part 3, give the claim. This is Corollary 6.22.7 for this basis.

(2) On $S$ all $\nu(M_i)$ are equal to some $\nu(c)$. Write $M_i = c\mu_i(1 + \epsilon_i)$ with $\mu_i \in k^\times$ and $\nu(\epsilon_i) > 0$. By Lemma 7.10.49, $g_\lambda \parallel c^p\sum_S\lambda_i\mu_i^p\zeta_i$, which is good by Lemma 7.10.48 and Proposition 6.11.11, part 3. Lemma 6.22.2, part 3, gives $g_\lambda \in \mathcal{G}$. $\square$

**Proposition 7.10.51 (the known case of Problem 6.22.24 with many terms).** In Theorem 7.10.50 let $0 \in C$ and $i_C = 0$. Let $\lambda \in k^C$ with $\lambda_0 \ne 0$, and assume $(\delta_0 - \delta_i)/p \in \Gamma_X = \bigoplus_l\mathbb{Z}\nu(X_l)$ for each $i$ in the support of $\lambda$. Then $g_\lambda \in \mathcal{G}$. The group $\Gamma_X$ is the value group of the closure of $k(X)$, so no choice of the $M_i$ in that closure goes beyond this condition.

Status: a claim with a written proof, checked by one referee. From R5. The case of two terms is the remark in Problem 6.22.24 and Corollary 7.6.14 under (B1). No outside expert has read it.

This statement is not in Lean.

*Proof.* On $k[X]$, $\nu$ is the minimum over the monomials, since distinct monomials have distinct values. So $\nu(k(X)^\times) = \Gamma_X$, and a dense subfield has the same value group. Take $M_0 = 1$ and $M_i = X^{b_i}$ with $\langle b_i, \nu(X)\rangle = (\delta_0 - \delta_i)/p$. Then $g_\lambda = \lambda_0T + \sum_{i \ne 0}\lambda_iX^{pb_i}X_i$. Since $\lambda_0 \ne 0$, $k(g_\lambda, X) = k(T, X)$, so $(g_\lambda, X)$ is a system (Remark 6.12.5, part 2), and $g_\lambda \in \mathcal{G}$ by Proposition 6.11.11, part 4. $\square$

The case $\lambda_0 = 0$, with only $X$-slots, is not covered. The method breaks when $(\delta_i - \delta_j)/p \notin \Gamma_X$, and this is the generic case in the open class, since there $\Gamma$ is not finitely generated (Corollary 6.12.2, part 2), while $\Gamma_X$ is.

**Proposition 7.10.52 (inversions).** Let $\zeta$ be an ORCS and $J \subseteq \{0, \dots, m\}$, and let $\zeta^J$ be $\zeta$ with $\zeta_i$ replaced by $\zeta_i^{-1}$ for $i \in J$. Then $\zeta^J$ is an ORCS with the distances $\delta_i - 2\tau_i$ for $i \in J$ and $\delta_i$ otherwise, and the classes do not change. If $\Gamma = p\Gamma$, then Theorem 6.22.11 applies to some $\zeta^J$ if and only if some $\epsilon \in \{0, 1\}^{m+1}$ makes $\delta_i - 2\epsilon_i\tau_i$ constant on each class.

Status: a claim with a written proof, checked by one referee. From R5, with the referee's fixes: the hypothesis $\Gamma = p\Gamma$ of the last claim is stated, and the test below is for odd $p$ only. No outside expert has read it.

This statement is not in Lean.

*Proof.* Remark 6.22.12, part 3, applied for each $i \in J$, gives a system. By Proposition 6.19.3, parts 1 and 3, $\operatorname{dist}(\zeta_i^{-1}) = |{-\zeta_i^{-2}}d\zeta_i| = \delta_i - 2\tau_i$. Scaling keeps orthogonality, and $2\tau_i \in \Gamma$ keeps the classes. The last claim is Theorem 6.22.11 applied to the systems $\zeta^J$. $\square$

In the base field of Section 6.19, $\delta = (0, 2)$ and $\tau_x = 1$, and $J = \{x\}$ gives the distances $(0, 0)$ (Remark 6.22.12, part 3). For odd $p$, Proposition 7.10.51 does not apply to $(t, x)$, since $-2/p \notin \mathbb{Z}$, so the two tools reach different cases. For $p = 2$, $-2/p = -1$, Proposition 7.10.51 gives $\lambda_0t + \lambda_1x^{-1}$, and the two tools reach the same case. In the field of Theorem 6.22.18, $(T, x_i)$ has $\operatorname{dist}(x_i) = 2w_i$ (Proposition 6.22.17), and $J = \{1, \dots, m\}$ gives all distances $0$. With $\nu(T) = -w_m/p$ (Example 7.8.16), inverting $T$ in $(T, x_i^{-1})$ gives the distances $2w_m/p, 0, \dots, 0$, which are unequal inside the one class, so Theorem 6.22.11 no longer applies to that system. For a class with three indices and generic distances no $J$ works, so inversions cannot settle Problem 6.22.24 in general. Other monomial changes $\zeta^B$ do not keep orthogonality in general: with $|\eta_1| < |\eta_2|$, the pair $(\eta_1, \eta_1 + \eta_2)$ is not orthogonal.

**Lemma 7.10.53 (exact forms under (A)).** Assume (A), let $g_1, \dots, g_r \notin \mathbb{F}^p$, and put $\theta_i = g_i^{1/p}$. These are equivalent.

1. $(dg_i)$ is orthogonal.
2. $\operatorname{dist}(\sum_ic_i^pg_i) = \min_i(p\nu(c_i) + \operatorname{dist}(g_i))$ for all $c_i \in \mathbb{F}$.
3. $\operatorname{dist}(\sum_ic_i\theta_i, \mathbb{F}) = \min_i(\nu(c_i) + \operatorname{dist}(\theta_i, \mathbb{F}))$ for all $c_i \in \mathbb{F}$.

So under (A), Problem 6.22.22 asks whether $\mathbb{F}^{1/p}$ contains $N$ elements that are orthogonal modulo $\mathbb{F}$.

Status: a claim with a written proof, checked by one referee. From R5. It needs (A) through Lemma 6.22.3. No outside expert has read it.

This statement is not in Lean.

*Proof.* Part 1 gives part 2 with $f_i = c_i^p$. Conversely, by Lemma 6.22.3, $f_i = c_i^p(1 + u_i)$ with $\nu(u_i) > 0$, or $c_i = 0$ when $f_i = 0$. Then $\sum_if_idg_i = d(\sum_ic_i^pg_i) + \sum_ic_i^pu_idg_i$. By part 2 the first term has the norm $\mu = \min_i(\nu(f_i) + \operatorname{dist}(g_i))$, and the second has norm greater than $\mu$. Parts 2 and 3 are equivalent by Proposition 7.6.2, part 1, which gives $\operatorname{dist}(h) = p\operatorname{dist}(h^{1/p}, \mathbb{F})$. $\square$

**Remark 7.10.54 (what orthogonality gives for the step).** Inside the open class it is unknown whether orthogonality is needed for (UP). Outside it, Remark 7.10.47 shows that it is not needed, but there (UP) was known. An ORCS alone is not known to be enough. With $\Gamma = p\Gamma$ the gap is exactly the set of $g_\lambda$ of Theorem 7.10.50 whose support meets two different distances in one class. With $\Gamma \ne p\Gamma$ there is a second gap, the elements with $\nu_c \in \Gamma \setminus p\Gamma$ (Corollary 7.6.13, part 2). An attained distance gives goodness (Proposition 7.6.2, part 3), but with $\Gamma = p\Gamma$ no distance is attained ((E4) of Section 6.19), and with $\Gamma \ne p\Gamma$ all attained directions are known (Proposition 7.6.9). Differences of the distances across classes do no harm (Lemma 6.19.4). Only equal cosets with unequal values matter. Finally, a $p$-basis with orthogonal differentials is not enough for these arguments: Lemma 7.10.48 and Proposition 7.10.51 need a system, since Proposition 6.11.11, part 4, is the only source of good elements that they use.

**Conjecture 7.10.55 (orthogonality is enough when $\Gamma = p\Gamma$).** Let $\Gamma = p\Gamma$. For each ORCS $\zeta$, each class $C$ and each $\lambda \in k^C \setminus 0$, the element $g_\lambda$ of Theorem 7.10.50 is good.

Status: proved by Theorem 7.14.1, part 2, with Theorem 7.10.50, part 1. Theorem 7.14.1, part 2, proves (UP$_m$), so $\mathcal{G} = \mathbb{F} \setminus \mathbb{F}^p$, and by Theorem 7.10.50, part 1, this gives $g_\lambda \in \mathcal{G}$ for each class $C$ and each $\lambda \in k^C \setminus 0$. Theorem 7.10.50 is a claim with a written proof, checked by one referee. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The conjecture was open when this section was written, and we keep its statement as it was. It comes from R5. Lean proves (UP$_m$) for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035).

This statement is not in Lean.

By Theorem 7.10.50 this is equivalent to: each field with $\Gamma = p\Gamma$ that has an ORCS satisfies (UP). It would give (UP) for the open class with $\Gamma = p\Gamma$ only together with a positive answer to the first question of Problem 6.22.23 for each such field. The evidence is weak. For $m \le 2$ the conjecture holds, but only because (UP$_1$) and (UP$_2$) are known (Remark 6.11.14, part 2). It holds for $\lambda_0 \ne 0$ with values in $\Gamma_X$ (Proposition 7.10.51), and under (B1) or (B2) (Corollary 7.6.14). It holds in the fields of Sections 6.19, 6.20, 6.22 and 6.32, but only because (UP) is proved for those fields, and Example 7.8.16 is the field of Theorem 6.22.18, not a separate example. For the fields of Section 6.32, with one index in each class (Remark 6.32.16, part 3), and for the systems $(t, x^{-1})$ and $(T, x_i^{-1})$, with equal distances, the conjecture has no content. These examples test it only through other systems of the same fields, such as $(T, x_1, \dots, x_m)$ in Theorem 6.22.18. So the examples give no support beyond the known (UP).

#### The toric skeleton

**Proposition 7.10.56 (the toric skeleton).** Let $(T, X)$ be a system, and let $K_X$ be the closure of $k(X)$ in $\mathbb{F}$. Then $K_X$ is isomorphic over $k$, as a valued field, to the toric base $K$ of Section 6.23 with $w = \nu(X)$. Also $\Gamma_{K_X} = \Gamma_X$, $K_X = K_X^p(X_1, \dots, X_m)$, and $\mathbb{F}$ is the closure of $K_X(T)$. If $\mathbb{F}$ is in the open class, then $\mathbb{F} | K_X$ is not immediate.

Status: a claim with a written proof, checked by one referee. From R5. No outside expert has read it.

This statement is not in Lean.

*Proof.* The valuation on $k(X)$ is the monomial valuation (proof of Proposition 7.10.51), and the toric base is its completion (Lemma 6.23.1, part 1). Completions are unique up to isomorphism, and a dense subfield has the same value group. The field $K_X^p(X)$ is finite over the complete field $K_X^p$, so it is closed. It contains $k(X) = k(X)^p(X)$, since $k$ is perfect, so it is $K_X$. The closure of $K_X(T)$ contains the dense field $k(T, X)$. In the open class $\Gamma$ is not finitely generated (Corollary 6.12.2, part 2), while $\Gamma_X$ is free of rank $m$. $\square$

**Remark 7.10.57 (heuristic: why Section 6.23 does not reach the open class).** The kind (NA) arises when $\mathbb{F} | K_X$ is immediate. Then $d\tau$ has a distance to $V = \langle\operatorname{dlog}x_i\rangle$ that is not attained, while the norms on $V$ are exactly $\min_i\nu(g_i)$ (Proposition 6.23.14, part 1). In the open class, $T$ enlarges the value group from $\Gamma_X$ to $\Gamma$. The proof of Theorem 6.23.15 uses a term whose support lies off $p\mathbb{Z}^m$, and that term vanishes when $\Gamma = p\Gamma$. Also the base of Section 6.23 is the closure of a finitely generated field of transcendence degree $m$ and rational rank $m$, which is Abhyankar, so its value group is finitely generated and cannot be $p$-divisible. So a base with $\Gamma = p\Gamma$ must come from a different construction. The mechanism of Proposition 7.10.45, part 3, is still available in the open class. We see no evidence either way for Problem 6.22.22, and we state no conjecture on it.

### Where the routes meet

**Remark 7.10.58 (one problem in dimension $m + 1$).** This remark is heuristic. Its single steps are the proved statements that it cites, but the claim that the routes meet at one problem is a reading of them, not a theorem. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$. By Proposition 7.7.22 we may take $c \in k[y, T] \setminus k[y^p, T^p]$, so the step $\mathbb{F}(c^{1/p})$ is the hypersurface $W^p = c$ over a regular local ring of dimension $m + 1$. The derivations of $\mathbb{F}$ that kill $\mathbb{F}^p(c)$ form one line $\ell$, spanned by a $p$-closed derivation $D$ (Proposition 7.10.33 and the paragraph after it). Each route of this section asks for the same kind of chart.

1. The descent route asks for a positive system in which the module $J_A(D)$ is principal (Theorem 7.10.35, Conjecture 7.10.37). We call this *straightening* $D$: after formal changes of coordinates and monomial blowups along $\nu$, one of the coefficients $D(T)$ and $D(X_i)/X_i$ divides all the others in $A = k[[\omega]]$.
2. The normal form route asks for a system with $\mathbb{F}^p(c) = \mathbb{F}^p(T)$, that is $c \in \mathcal{A}$ (Corollary 7.10.32), or with $c \parallel T$ or $c$ parallel to a monomial in $X$ (Theorem 7.10.23, Conjecture 7.10.28). This puts $c$ in monomial form up to $p$-th powers and terms of higher distance.
3. The norm route reduces (UP) for a field with an ORCS to the elements $g_\lambda$ (Theorem 7.10.50). In each known case, Lemma 7.10.48 and Proposition 7.10.51, the proof makes $g_\lambda$ a member of a new system, so again it puts $g_\lambda$ in monomial form.
4. The defect route removes Section 3.50 from the ramified half when a monomial of some system has its value in the coset of $\nu_c$ (Proposition 7.10.9, Conjecture 7.10.12). The tool is again a monomial in a system.
5. The literature route needs LU for $W^p = c$ in dimension $m + 1 = 4$ and then the step from LU to HR (Remark 7.10.7). By [Tem13, Remark 1.3.5], LU for all valuations reduces to the hypersurfaces $t^p = f$, which is our form. This is again a problem of charts for $W^p = c$ in dimension $m + 1$.

So the open step is the same in each route: in dimension $m + 1$, find coordinates along $\nu$ in which $c$ is in monomial form, or, in the language of descent, in which the $p$-closed derivation $D$ is straightened. For $m \le 2$ resolution in dimension $3$ supplies this (Remark 6.11.14, part 2, and Theorem 7.7.18). For $m \ge 3$ no route supplies it. We do not claim that the five forms are equivalent. Corollary 7.10.32 and Theorem 7.10.35 give the implications from the monomial form and from a principal module to goodness. The converse implications are Problems 7.10.65 and 7.10.66 below.

**Remark 7.10.59 (statements that imply (UP$_m$)).** We list the open statements of this section, and of the handbook, that would give (UP$_m$) or a part of it. Each implication in the first list is proved in this section or in the cited item.

The first list gives all of (UP$_m$), or all of it on a named class.

1. Conjecture 7.10.37, (J$_m$). It implies (UP$_m$) by Theorem 7.10.35 and Proposition 7.10.33.
2. The statement $\mathcal{A}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each $\mathbb{F}$ of rational rank $m$, that is (NF) at each element. It implies (UP$_m$) by Proposition 6.26.17. It is the conjunction of Conjecture 7.10.38 and (UP$_m$). So Conjecture 7.10.38 alone does not imply (UP$_m$), since it compares $\mathcal{A}$ with $\mathcal{G}$.
3. Conditions (a) and (b) of Corollary 7.10.21. Together they imply (NF), and so (UP), for all fields of rational rank at most $m$.
4. Conjecture 7.10.55, together with a positive answer to the first question of Problem 6.22.23 for each field with $\Gamma = p\Gamma$. This gives (UP$_m$) only for the fields of the open class with $\Gamma = p\Gamma$ (Theorem 7.10.50). A positive answer to the second question of Problem 6.22.23 gives the same by Theorem 6.22.11.

The second list gives a part of (UP$_m$).

5. Conjecture 7.10.28. It gives (NF) at each element of $\mathbb{F}_0\langle y\rangle$ with at most two terms in its tie, outside the failures of the lattice condition (L). It does not reach ties with three or more terms, and it does not reach the bases with $\operatorname{er} = \operatorname{rank}$ of Corollary 7.10.21, part 2(a).
6. Conjecture 7.10.12. It gives the ramified half of (UP$_m$) without Section 3.50. That half is already known with Section 3.50 (Proposition 7.6.2, part 3), so it gives no new field.

The third list is outside input, and the implications are heuristic.

7. Resolution of quasi-excellent schemes of dimension $4$, or embedded resolution in dimension $4$, as the input from which M in transcendence degree $4$ could follow as in Theorem 3.48.7. With Proposition 7.7.22, part 2, this would give (UP$_3$). We did not check that the proof of Theorem 3.48.7 extends (Remark 7.10.7, item 1).
8. LU on each $L_c$ in dimension $m + 1$, together with the step from LU to HR. With Proposition 7.7.22, part 1, this gives (UP$_m$). Both parts are open for $m \ge 3$ (Remark 7.10.7, items 2 to 4).

### Open problems

The problems below come from the notes R3 to R5 and from the gaps that the referees found. Each one is open.

**Problem 7.10.60 (separate Theorem 7.10.23 from (Q)).** Find a base $\mathbb{F}_0$ with (NF), a pair $(g_0, g_1)$ as in Theorem 7.10.23, and $h' \in M_X$, such that the condition (Q) of Theorem 6.30.12 fails at $(g_0, g_1)$. Such a pair would show that Theorem 7.10.23 is stronger than Theorem 6.30.12 for basis vectors. For $m_0 = 1$ the sharper form after Conjecture 7.10.28 suggests that the example needs $m_0 \ge 2$.

Status: open. From R3.

This statement is not in Lean.

**Problem 7.10.61 (the lattice condition for $q \ge 1$).** Find a base with $\Gamma_0 \ne p\Gamma_0$ and a tie $g_0 + g_1y^{p^{q+1}}$ with $q \ge 1$ for which (L) fails for each admissible $(T, X, c_0, c_1)$, and decide (NF) at it. Remark 7.10.29, part 2, explains why this is the natural candidate for a failure of (NF).

Status: open. From R3.

This statement is not in Lean.

**Problem 7.10.62 (Conjecture 7.10.28 for $m_0 = 1$).** Prove Conjecture 7.10.28 for $m_0 = 1$ in its sharper form: find a system $(T, X')$ with $g \parallel T$ and $g' \parallel X'^j$, $p \nmid j$, or the same with $g$ and $g'$ exchanged. Remark 7.10.29, part 3, shows where the norm of Lemma 6.21.12 stops without (B1).

Status: open. From R3.

This statement is not in Lean.

**Problem 7.10.63 ($\mathcal{A}$ for $m = 2$).** For $m = 2$, where $\mathcal{G} = \mathbb{F} \setminus \mathbb{F}^p$ by Corollary 7.7.21, is $\mathcal{A} = \mathbb{F} \setminus \mathbb{F}^p$? A positive answer is Conjecture 7.10.38 for $m = 2$. For $m = 1$ the answer is yes under (G1) to (G4).

Status: open. From R4.

This statement is not in Lean.

**Problem 7.10.64 (ramified elements and $\mathcal{A}$).** Are the ramified elements of Proposition 7.4.28, part 5, in $\mathcal{A}$? They are good, but the proofs of goodness, with or without Section 3.50 (Proposition 7.10.9), go through parallel elements and do not give $\mathbb{F}^p(c) = \mathbb{F}^p(\zeta_j)$ for a system $\zeta$.

Status: open. From R4.

This statement is not in Lean.

**Problem 7.10.65 ((UP$_m$) and (J$_m$)).** Does (UP$_m$) imply (J$_m$)? A positive answer would make the principal log module criterion of Theorem 7.10.35 a necessary condition, so that (J$_m$) would be a reformulation of (UP$_m$) and not only a sufficient condition.

Status: open. From R4.

This statement is not in Lean.

**Problem 7.10.66 (the monomial form and goodness).** Is each good element in monomial form for some system, in the sense of Remark 7.10.58, part 2? This is Conjecture 7.10.38. For $m = 1$ it holds under (G1) to (G4).

Status: open. From R4 and the comparison in Remark 7.10.58.

This statement is not in Lean.

**Problem 7.10.67 (two directions for $m = 1$).** Let $m = 1$ and assume (A). Does each such $\mathbb{F}$ have at least two directions? By Proposition 7.10.46, part 3, this is Problem 6.22.22 for $m = 1$. (UP$_1$) does not decide it, because one direction is compatible with (UP): the member $T$ of a system is good.

Status: open. From R5.

This statement is not in Lean.

**Problem 7.10.68 (exact forms fill the graded pieces).** Assume (A). Is $E_\gamma = V_\gamma$ for each $\gamma$? If so, then by Proposition 7.10.44 and Remark 6.22.9, part 2, an OB, a $p$-basis with orthogonal differentials, and a distance basis of length $N$ exist together or not at all. The direct proof stops at cancellation: write $\omega = \sum_if_id\zeta_i = d(\sum_ic_i^p\zeta_i) + \sum_ic_i^pu_id\zeta_i$ with $f_i = c_i^p(1 + u_i)$. The remainder has a norm greater than $\min_i(\nu(f_i) + \delta_i)$, but this minimum can be less than $|\omega|$, and the iteration gives lower bounds that need not reach $|\omega|$.

Status: open. From R5.

This statement is not in Lean.

**Problem 7.10.69 (Problems 6.22.22 to 6.22.25 for $m \ge 3$).** Each of these problems is still open for $m \ge 3$. For Problem 6.22.22, Lemma 7.10.53 restates it under (A) as the existence of $N$ elements of $\mathbb{F}^{1/p}$ that are orthogonal modulo $\mathbb{F}$. For Problem 6.22.23 the second question breaks at Theorem 7.10.50: an ORCS must also have no class whose support meets two different distances, and Proposition 7.10.52 decides when inversions give this. For Problem 6.22.24, Proposition 7.10.51 solves the case $\lambda_0 \ne 0$ with values in $\Gamma_X$, and the method breaks when $(\delta_i - \delta_j)/p \notin \Gamma_X$. For Problem 6.22.25, Remark 7.10.47 shows that $N$ orthogonal differentials cannot exist in general, and what remains is $\nu_c \in \Gamma \setminus p\Gamma$ for immediate $c$ (Proposition 7.6.2, part 5).

Status: open. From R5.

This statement is not in Lean.

**Problem 7.10.70 (the step from LU to HR).** Let $R$ and $c$ be as in Proposition 7.7.22, and assume LU on $L_c$. Prove HR($L_c$), or M($L_c$), or find a good ring of $L_c$. A solution, together with LU on each $L_c$, gives (UP$_m$) by Proposition 7.7.22, part 1, and Theorem 7.5.36. No published method gives this step for a non-Abhyankar valuation, and $\nu$ on $L_c$ is never Abhyankar (Lemma 7.10.1, part 2).

Status: solved by Theorem 7.14.1, part 2, with Proposition 7.7.22. Theorem 7.14.1, part 2, proves (UP$_m$). So HR($L_c$) holds for each $R$ and $c$ by Proposition 7.7.22, part 1, and M($L_c$) and local uniformization on $L_c$ hold by part 3 of that proposition. The hypothesis of local uniformization on $L_c$ is not needed. Proposition 7.7.22 is a claim with a written proof. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The problem was open when this section was written, and we keep its statement as it was. It comes from R1.

This statement is not in Lean.

### Exercises

1. Let $(u_1, u_2)$ be an OB with $|u_1| < |u_2|$. Show that $(u_1, u_1 + u_2)$ is not orthogonal. Hint: $|u_1 + u_2| = |u_1|$, and $|{-u_1} + (u_1 + u_2)| = |u_2|$ is greater than $\min(|u_1|, |u_1 + u_2|)$.
2. In Proposition 7.10.46, part 1, let $(u_1, u_2)$ be an OB, $e_1 = u_1 + u_2$ and $e_2 = u_1$. Find $f$ at which $\sup_f|e_1 + fe_2|$ is attained, and give the supremum. Hint: this is the case $b = 0$ of the proof. Take $f = -1$, and the supremum is $|u_2|$.
3. In the base field of Section 6.19 the system $(t, x)$ has the distances $0$ and $2$, and $\nu(x) = 1$. Show that $J = \{x\}$ gives equal distances. Show that $J = \{t\}$ gives equal distances only if $\nu(t) = -1$, and $J = \{t, x\}$ only if $\nu(t) = 0$. Hint: Proposition 7.10.52 gives the distance $\delta_i - 2\tau_i$ for $i \in J$ and $\delta_i$ otherwise.
4. Let a class contain three indices with distances $\delta_1, \delta_2, \delta_3$ and values $\tau_1, \tau_2, \tau_3$. Show that for each $\epsilon \in \{0, 1\}^3$, the condition that $\delta_i - 2\epsilon_i\tau_i$ is constant on the class is a pair of linear equations. Conclude that no $J$ works when the six numbers are linearly independent over $\mathbb{Q}$. Hint: each of the eight choices of $\epsilon$ gives two equations with integer coefficients that are not all zero.
5. Prove the step $[\mathbb{E}_{s-1} : \mathbb{E}_s] = p$ in the proof of Proposition 7.10.33. Hint: $a_1, \dots, a_r$ is $p$-independent over $E$, so $a_s \notin E(a_{s+1}, \dots, a_r)$, and $a_s^p \in \mathbb{F}^p \subseteq E$.
6. Show that the statement $\mathcal{A}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ implies $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. Hint: by Corollary 7.10.32, $c \in \mathcal{A}$ means (NF) at $c$, and Proposition 6.26.17 gives $c \in \mathcal{S}$.
7. For a field of kind (NA) of Section 6.23 with $m = 2$, show that $\dim_kV_0 = 2$. Hint: Proposition 6.23.14, part 1, gives $\dim_kV_0 \ge 2$. If $\dim_kV_0 = 3$, then Proposition 7.10.44 gives an OB, against Theorem 6.23.18, part 1.

### What this section does not prove

- It does not prove (UP$_m$) for any $m \ge 3$. It does not prove (UP) for any field of the open class that Chapter 6 did not already settle. It does not prove Target T3 in the case $d = m + 1$ for $m \ge 3$.
- It does not prove any of the Conjectures 7.10.12, 7.10.28, 7.10.37, 7.10.38 and 7.10.55, and it does not solve any of the Problems 7.10.60 to 7.10.70.
- It does not show that any field of the open class has an ORCS, and it does not show that orthogonality is needed for (UP) inside the open class.
- It does not show that the defect class of Definition 7.10.13 decides goodness. Proposition 7.10.17 shows that it does not.
- It does not give a new proof of (UP$_1$) or (UP$_2$).
- It does not check the quoted results of [CP19], [CJS20], [Tem13], [KK09], [KK05], [Tei14], [CM19], [CMT21], [San17], [Cut22], [ER2], [DG26], [BK18], [KR23] and [CKR25] line by line. Remark 7.10.7 and Part 2 say which facts a referee checked against the sources. No proof of a new result of this section depends on [Tem13], [Tei14], [CM19], [San17] or [DG26].
- It does not rely on the preprints [Hir17], Hu (arXiv 2203.03842) or Tian (arXiv 2608.20066).

### Status

- Definitions 7.10.13 and 7.10.34 are definitions.
- Conjectures 7.10.12, 7.10.28, 7.10.37, 7.10.38 and 7.10.55 are open. Problems 7.10.60 to 7.10.70 are open.
- Remarks 7.10.6, 7.10.7, 7.10.42, 7.10.57 and 7.10.58 are heuristic, except for the facts on cited theorems in Remark 7.10.7. Remarks 7.10.19, 7.10.29, 7.10.47, 7.10.54 and 7.10.59 restate known results or record failed attempts.
- Lemma 7.10.48 is not new. Several other statements restate or generalize items of the handbook, and their status lines say so.
- Each other statement is a claim with a written proof, checked by one referee. Where the referee asked for a fix, the fix is applied, and the status line says so.
- The status line of a statement names its dependence on Section 3.50, when there is one. Proposition 7.10.9 and the statements of Part 2 marked as without Section 3.50 do not depend on it.
- No outside expert has read this section. No statement of this section is in Lean.

### Notes and references

The five research notes R1 to R5 and their referee reports V1 to V5 are the sources of this section. The setting, the distances and the directions are those of Sections 6.19, 6.22 and 7.6. The norm route continues Section 6.22 and Section 6.23. The descent route is the form of Section 6.7 and Section 6.12 for complete fields. The normal form route continues Sections 6.26 to 6.30. The facts (F1) and (F4) of Section 6.1 on completions and the defect are standard; see [Kuh-book]. Section 3.50 and Theorem 3.47.2 rest on [Kuh10], and Part 2 says which results avoid them.

- [BK18] A. Blaszczok and F.-V. Kuhlmann, Counting the number of distinct distances of elements in valued field extensions, J. Algebra 509 (2018), 192-211, arXiv 1705.09541. Used: Proposition 20, in Lemma 7.10.4 and Remark 7.10.7. We read the arXiv version and did not check the numbering of the journal version.
- [CM19] S. D. Cutkosky and H. Mourtada, Defect and local uniformization, RACSAM 113 (2019), 4211-4226, arXiv 1711.02726. Used: Section 6 and Theorem 7.1, for the comparison in Remark 7.10.7. No proof here depends on it.
- [CMT21] S. D. Cutkosky, H. Mourtada and B. Teissier, On the construction of valuations and generating sequences on hypersurface singularities, Algebraic Geometry (2021), 705-748, arXiv 1904.10702. Used: Example 8.3, in Example 7.10.5.
- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), 927-958, arXiv 1701.05508. Used: Theorems 1.2, 1.3 and 1.6, in Remark 7.10.7 and Lemma 7.10.41.
- [DG26] A. Dutta and R. Ghosh, Relative approximation degrees and the henselian rationality problem over perfect fields, arXiv 2609.03451, not refereed. Used: Theorem 1.6 and Corollary 9.1, for the comparison in Remark 7.10.7. No proof here depends on it.
- [Cut22] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859-891, arXiv 2003.06374. Used: Section 1.1 and Theorems 1.1 to 1.3, for the comparison in Remark 7.10.7.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.5, after Lemma 7.10.1, to show that it never applies with the base $k$.
- [Tei14] B. Teissier, Overweight deformations of affine toric varieties and local uniformization, arXiv 1401.5204, 2014. Used: Theorems 5.3 and 7.21, after Lemma 7.10.2. We quote them and did not check them again.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Theorem 1.1, through Theorem 3.48.7, and Theorem 1.5, Theorem 5.5, Lemma 4.14, Corollary 4.19, Remark 1.8 and Example 3.18, for the comparison in Remark 7.10.7.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: Corollary 0.4, through Theorem 3.48.7.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Theorem 1.3.2, through Theorem 7.4.19, and Remark 1.3.5, in Remarks 7.10.7 and 7.10.58. No proof here depends on it.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846, arXiv math/0304159. Used: for comparison only. By Lemma 7.10.1, part 2, $\nu$ is never Abhyankar on $L_c$, so it does not apply.
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: Theorem 1.10, Proposition 1.14 and the definition of independent defect, in Part 2 and Remark 7.10.7.
- [CKR25] S. D. Cutkosky, F.-V. Kuhlmann and A. Rzepka, On the computation of Kähler differentials and characterizations of Galois extensions with independent defect, arXiv 2305.10022. Used: Lemmas 2.3 and 3.1 and Theorem 1.4, for the comparison in Proposition 7.10.16 and after it.
- [San17] J.-C. San Saturnino, Defect of an extension, key polynomials and local uniformization, J. Algebra 481 (2017), 91-119, arXiv 1412.7697. Used: Theorem 6.5, for the comparison in Remark 7.10.7. No proof here depends on it.
- [CP04] S. D. Cutkosky and O. Piltant, Ramification of valuations, Adv. Math. 183 (2004), 1-79. Used: Theorem 7.38, after Example 7.10.5.
- [EG15] S. ElHitti and L. Ghezzi, Dependent Artin-Schreier defect extensions and strong monomialization, arXiv 1508.06983. Used: Theorem 4.6, the dependence of the first extension of [CP04, Theorem 7.38], after Example 7.10.5.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 3.47.2 and Section 3.50, which Part 2 avoids where it can.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and the defect, through (F1) and (F4).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: the dimension inequality, in Lemma 7.10.2.
- [Hir17] H. Hironaka, Resolution of singularities in positive characteristics, manuscript dated 23 March 2017. Cited as an announcement in Remark 7.10.7, not used. The same holds for the preprints of Hu (arXiv 2203.03842) and Tian (arXiv 2608.20066).
