---
title: A principal logarithmic gradient gives a rational step
nodes: []
sources: [Gir83]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A principal logarithmic gradient gives a rational step

Section 6.12 found elements of the set $\mathcal{S}$ in the power series ring $k[[\zeta]]$ of a positive rational coordinate system $\zeta$: monomials times units (Proposition 6.12.7) and elements of order one (Proposition 6.12.9). This section gives a test of another kind. For $s \in \mathbb{F} \setminus \mathbb{F}^p$ we look at the gradient $(\partial_0s, \zeta_1\partial_1s, \dots, \zeta_m\partial_ms)$ and at the logarithmic gradient $(\zeta_0\partial_0s, \zeta_1\partial_1s, \dots, \zeta_m\partial_ms)$. If one entry of one of them divides the other entries in $k[[\zeta]]$, then a new coordinate system $\zeta'$ and a vector $v \notin p\mathbb{Z}^{m+1}$ give $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta'^v)$, and so $s \in \mathcal{S}$ (Theorem 6.14.6). The proof uses the derivations of $\mathbb{F}$ that are $0$ on $s$ (Lemma 6.14.3), the eigenvectors of commuting derivations $D$ with $D^p = D$ (Lemmas 6.14.2 and 6.14.4), and the formal coordinates of Proposition 6.12.4. The section shows that the test contains Proposition 6.12.9, part 1, and Proposition 6.12.7 (Remark 6.14.7), it shows how the test changes under two changes of coordinates (Remark 6.14.8), and it states the question whether coordinates for the test always exist as the open Problem 6.14.9.

This section does not solve Problem 6.11.13, Problem 6.12.17 or Problem 6.14.9. It does not prove HR($F$) for a field with $d = m + 1$ for which HR($F$) was open. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The setting of this section

We use the notation of Sections 6.11 and 6.12: the facts (P1) to (P4), rational complete fields and rational coordinate systems (Definition 6.11.7), positive rational coordinate systems, the set $\mathcal{S}$, the embedding $\varepsilon$ of Lemma 6.12.3, and the derivations $\partial_0, \dots, \partial_m$ of a rational coordinate system, which the text before Lemma 6.12.15 defines. Unless we say otherwise, $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, $\nu$ is its valuation, and $\Gamma$ is its value group. The field $k$ is algebraically closed of characteristic $p$, so $k = k^p$.

Let $\zeta = (\zeta_0, \zeta_1, \dots, \zeta_m) = (T, X_1, \dots, X_m)$ be a positive rational coordinate system. In this section $A$ is the ring $k[[\zeta]] = \varepsilon(k[[Y_0, \dots, Y_m]]) \subseteq \mathbb{F}$, and $\mathfrak{m}$ is its maximal ideal. Section 6.12 uses the letter $A$ for the ring of formal power series itself, and $\varepsilon$ is an isomorphism of that ring onto our $A$. For $f \in A$ let $f(0) \in k$ be the constant coefficient of $\varepsilon^{-1}(f)$. Then $f - f(0) \in \mathfrak{m}$, and $f$ is a unit of $A$ if and only if $f(0) \ne 0$. The elements of $A$ have values at least $0$, so $\nu(u) = 0$ for each unit $u$ of $A$.

By Lemma 6.11.9, part 1, $\zeta$ is a $p$-basis of $\mathbb{F}$. Each derivation $D$ of $\mathbb{F}$ is $0$ on $\mathbb{F}^p$, so it is $k$-linear, because $k = k^p \subseteq \mathbb{F}^p$, and $D = \sum_lD(\zeta_l)\partial_l$. So a derivation is known by its values on $\zeta$. We put $\delta_l = \zeta_l\partial_l$ for $0 \le l \le m$. For $\beta \in \mathbb{Z}^{m+1}$ we have $\delta_l(\zeta^\beta) = \beta_l\zeta^\beta$, also for negative entries of $\beta$. Let $e_0, \dots, e_m$ be the standard basis of $\mathbb{Z}^{m+1}$, and let $\mathcal{B} = \{0, \dots, p - 1\}^{m+1}$. By (P3) for the $p$-basis $\zeta$, each $f \in \mathbb{F}$ has exactly one expansion $f = \sum_{\beta \in \mathcal{B}}a_\beta^p\zeta^\beta$ with $a_\beta \in \mathbb{F}$.

For $s \in \mathbb{F}$ we put
$$h_0(s) = \partial_0s, \quad h_i(s) = \delta_is \ (1 \le i \le m), \qquad \eta_l(s) = \delta_ls \ (0 \le l \le m).$$
So $\eta_0(s) = Th_0(s)$ and $\eta_i(s) = h_i(s)$ for $i \ge 1$. We call $(\eta_0(s), \dots, \eta_m(s))$ the *logarithmic gradient* of $s$ in $\zeta$. We write $h_l$ and $\eta_l$ when $s$ is clear. We use two conditions on $s$ and $\zeta$.

- (A) There is an index $j \in \{0, \dots, m\}$ with $h_j \ne 0$ and $h_l \in h_jA$ for each $l$.
- (B) There is an index $j \in \{0, \dots, m\}$ with $\eta_j \ne 0$ and $\eta_l \in \eta_jA$ for each $l$.

The numbers $q_i$ keep the meaning of Section 6.12: $\nu(T) = \sum_iq_i\nu(X_i)$. So we write $g_l$, and not $q_l$, for the quotients of the entries of a gradient.

### The derivations on the power series ring

**Lemma 6.14.1 (the derivations on $A$).** Let $\zeta$ be a positive rational coordinate system, and let $\varepsilon$ be its embedding. For each $l$ and each $f \in k[[Y]]$ we have $\partial_l(\varepsilon(f)) = \varepsilon(\partial f/\partial Y_l)$, where $\partial f/\partial Y_l$ is the formal partial derivative. So $\partial_l(A) \subseteq A$, $\delta_l(A) \subseteq \zeta_lA \subseteq \mathfrak{m}$, and $\delta_l(\zeta_iA) \subseteq \zeta_iA$ for each $i$ and $l$.

Status: a claim with a written proof. The statement had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof in this text is new and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Write $f = \sum_\alpha c_\alpha Y^\alpha$. Each $\alpha \in \mathbb{N}^{m+1}$ is $\beta + p\gamma$ with exactly one $\beta \in \mathcal{B}$ and one $\gamma \in \mathbb{N}^{m+1}$. The field $k$ is perfect, so we can put $f_\beta = \sum_\gamma c_{\beta + p\gamma}^{1/p}Y^\gamma$ for $\beta \in \mathcal{B}$. The map $g \mapsto g^p$ of $k[[Y]]$ raises each coefficient to the power $p$ and each monomial $Y^\gamma$ to $Y^{p\gamma}$. Indeed, for $g = \sum_\gamma b_\gamma Y^\gamma$ and $n \ge 0$ we have $g = g_{\le n} + r$ with $r \in \mathfrak{m}^{n+1}$, so $g^p = g_{\le n}^p + r^p$ with $r^p \in \mathfrak{m}^{p(n+1)}$, and $g_{\le n}^p = \sum_{|\gamma| \le n}b_\gamma^pY^{p\gamma}$. So $f_\beta^p = \sum_\gamma c_{\beta + p\gamma}Y^{p\gamma}$, and $f = \sum_{\beta \in \mathcal{B}}Y^\beta f_\beta^p$, a finite sum. The map $\varepsilon$ is a homomorphism of rings, so $\varepsilon(f) = \sum_\beta\zeta^\beta\varepsilon(f_\beta)^p$. The derivation $\partial_l$ is $0$ on $\mathbb{F}^p$, so $\partial_l(\varepsilon(f)) = \sum_\beta\beta_l\zeta^{\beta - e_l}\varepsilon(f_\beta)^p$, where the terms with $\beta_l = 0$ are $0$. The formal partial derivative $\partial/\partial Y_l$ is a derivation of $k[[Y]]$, and it is $0$ on each $g^p$, because $\partial(g^p)/\partial Y_l = pg^{p-1}\partial g/\partial Y_l = 0$. So $\partial f/\partial Y_l = \sum_\beta\beta_lY^{\beta - e_l}f_\beta^p$, and $\varepsilon$ maps it to $\partial_l(\varepsilon(f))$. So $\partial_l(A) \subseteq A$, and $\delta_l(A) = \zeta_l\partial_l(A) \subseteq \zeta_lA \subseteq \mathfrak{m}$. For $f \in A$ we have $\delta_l(\zeta_if) = \delta_l(\zeta_i)f + \zeta_i\delta_l(f)$, with $\delta_l(\zeta_i) = \zeta_i$ if $l = i$ and $0$ else. So $\delta_l(\zeta_if) \in \zeta_iA$. $\square$

**Lemma 6.14.2 (logarithmic derivations and a lattice).** Let $\zeta$ be a rational coordinate system of $\mathbb{F}$, let $\chi_1, \dots, \chi_r \colon \mathbb{Z}^{m+1} \to \mathbb{F}_p$ be homomorphisms of groups, and put $\Lambda = \bigcap_i\ker\chi_i$ and $D_i = \sum_l\chi_i(e_l)\delta_l$, with $\mathbb{F}_p \subseteq \mathbb{F}$.

1. For $a \in \mathbb{F}$ and $\beta \in \mathbb{Z}^{m+1}$ we have $D_i(a^p\zeta^\beta) = \chi_i(\beta)a^p\zeta^\beta$. The common kernel $K$ of $D_1, \dots, D_r$ is $\bigoplus_{\beta \in \mathcal{B} \cap \Lambda}\mathbb{F}^p\zeta^\beta$. It is a subfield of $\mathbb{F}$, and it contains $\mathbb{F}^p$.
2. Assume that $\Lambda = p\mathbb{Z}^{m+1} + \mathbb{Z}v$ with $v \in \mathbb{Z}^{m+1}$ and $v \notin p\mathbb{Z}^{m+1}$. Then $K = \mathbb{F}^p(\zeta^v)$.

Status: a claim with a written proof. Part 1 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Part 2 is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The derivations are $0$ on $a^p$, and $\delta_l(\zeta^\beta) = \beta_l\zeta^\beta$. So $D_i(a^p\zeta^\beta) = \big(\sum_l\chi_i(e_l)\beta_l\big)a^p\zeta^\beta = \chi_i(\beta)a^p\zeta^\beta$. Let $f = \sum_{\beta \in \mathcal{B}}a_\beta^p\zeta^\beta$ be the expansion of (P3). Then $D_i(f) = \sum_\beta\chi_i(\beta)a_\beta^p\zeta^\beta$, and $\chi_i(\beta)a_\beta^p = (\chi_i(\beta)a_\beta)^p$, because $c^p = c$ for $c \in \mathbb{F}_p$. So this is again an expansion of the form (P3). By its uniqueness, $D_i(f) = 0$ if and only if $a_\beta = 0$ for each $\beta \in \mathcal{B}$ with $\chi_i(\beta) \ne 0$. So $f \in K$ if and only if $a_\beta = 0$ for each $\beta \in \mathcal{B}$ with $\beta \notin \Lambda$. This is the first claim. The kernel of a derivation $D$ is a subfield: $D(1) = 0$, and if $D(f) = D(g) = 0$, then $D(f - g) = 0$, $D(fg) = 0$, and $D(f^{-1}) = -f^{-2}D(f) = 0$ for $f \ne 0$. So $K$ is a subfield, and it contains $\mathbb{F}^p$.

(2) We have $v \in \Lambda$, so $D_i(\zeta^v) = 0$ for each $i$, by part 1 with $a = 1$. So $\zeta^v \in K$, and $\mathbb{F}^p(\zeta^v) \subseteq K$, because $K$ is a field that contains $\mathbb{F}^p$. Conversely, let $\beta \in \mathcal{B} \cap \Lambda$. Then $\beta = nv + pw$ with $n \in \mathbb{Z}$ and $w \in \mathbb{Z}^{m+1}$. So $\zeta^\beta = (\zeta^v)^n(\zeta^w)^p \in \mathbb{F}^p(\zeta^v)$, and $\mathbb{F}^p\zeta^\beta \subseteq \mathbb{F}^p(\zeta^v)$. By part 1, $K \subseteq \mathbb{F}^p(\zeta^v)$. $\square$

**Lemma 6.14.3 (the derivations that are $0$ on $s$).** Let $\zeta$ be a rational coordinate system of $\mathbb{F}$, let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$, and let $V_s$ be the set of the derivations $D$ of $\mathbb{F}$ with $D(s) = 0$.

1. The set $V_s$ is a vector space over $\mathbb{F}$ of dimension $m$.
2. If $D, E \in V_s$, then $[D, E] = DE - ED$ and $D^p$ lie in $V_s$.
3. The common kernel of the elements of $V_s$ is $\mathbb{F}^p(s)$. If $D_1, \dots, D_r \in V_s$ span $V_s$ over $\mathbb{F}$, then their common kernel is $\mathbb{F}^p(s)$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) By the text before Lemma 6.12.15, the derivations of $\mathbb{F}$ form a vector space over $\mathbb{F}$ with the basis $\partial_0, \dots, \partial_m$. The map $D \mapsto D(s)$ is linear. By Lemma 6.12.15, part 1, $ds \ne 0$, so $\partial_l(s) \ne 0$ for some $l$, and the map is not $0$. So its kernel $V_s$ has the dimension $m$.

(2) A short computation shows that $[D, E]$ is a derivation, and $[D, E](s) = D(0) - E(0) = 0$. For $f, g \in \mathbb{F}$ the Leibniz rule gives $D^p(fg) = \sum_{i=0}^p\binom{p}{i}D^i(f)D^{p-i}(g) = D^p(f)g + fD^p(g)$, because $p$ divides $\binom{p}{i}$ for $0 < i < p$. So $D^p$ is a derivation, and $D^p(s) = D^{p-1}(0) = 0$.

(3) Each $D \in V_s$ is $0$ on $\mathbb{F}^p$ and on $s$. Its kernel is a subfield, as in the proof of Lemma 6.14.2, so it contains $\mathbb{F}^p(s)$. Conversely, let $g \in \mathbb{F}$ with $D(g) = 0$ for each $D \in V_s$. By the text before Lemma 6.12.15, $dg \in \mathbb{F}\,ds$. By Lemma 6.12.15, part 1, $g \in \mathbb{F}^p(s)$. For the last claim, each $D \in V_s$ is a sum $\sum_ia_iD_i$ with $a_i \in \mathbb{F}$, so the common kernel of the $D_i$ lies in the kernel of $D$. $\square$

**Lemma 6.14.4 (eigenprojections).** Let $N$ be an abelian group with $pN = 0$, let $D \colon N \to N$ be an additive map with $D^p = D$, and let $c \in \mathbb{F}_p$. Put $\pi^c = 1 - (D - c)^{p-1}$. Here $1$ is the identity, $c$ is the multiplication by an integer in the class $c$, and powers are compositions.

1. $(D - c)\pi^c = 0$. So $D(\pi^c(f)) = c\,\pi^c(f)$ for each $f \in N$.
2. If $f \in N$ and $D(f) = cf$, then $\pi^c(f) = f$.
3. If $E \colon N \to N$ is additive and $ED = DE$, then $E\pi^c = \pi^cE$.
4. Let $N' \subseteq N''$ be subgroups of $N$ with $D(N') \subseteq N'$ and $D(N'') \subseteq N''$, and assume that $D(f) - cf \in N'$ for each $f \in N''$. Then $\pi^c(N') \subseteq N'$, $\pi^c(N'') \subseteq N''$, and $\pi^c(f) - f \in N'$ for each $f \in N''$.

Status: a claim with a written proof. Parts 1, 2 and 3 had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. Part 4 is new in this text as a separate statement and had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean, in part: the definition `Singularity.eigenproj` and the theorems `Singularity.sub_castHom_mul_eigenproj` and `Singularity.eigenproj_mul_self` in `Singularity/Valuation/ToralEigenprojections.lean` prove the identities $(x - c)\pi^c = 0$ and $\pi^c\pi^c = \pi^c$ for an element $x$ with $x^p = x$ of a commutative ring of characteristic $p$, with $\pi^c = 1 - (x - c)^{p-1}$. The application to additive maps and the statements on derivations of this section are not in Lean.

*Proof.* The maps $D$ and $c$ commute, so the binomial formula holds for $(D - c)^p$. The binomial coefficients $\binom{p}{i}$ with $0 < i < p$ are divisible by $p$, and $pN = 0$. So $(D - c)^p = D^p + (-c)^p = D - c$, because $(-c)^p = -c$ in $\mathbb{F}_p$.

(1) $(D - c)\pi^c = (D - c) - (D - c)^p = 0$.

(2) We have $(D - c)f = 0$ and $p - 1 \ge 1$, so $(D - c)^{p-1}f = 0$, and $\pi^c(f) = f$.

(3) The map $E$ commutes with $D$ and with $c$, so it commutes with $(D - c)^{p-1}$ and with $\pi^c$.

(4) The maps $D - c$ and $\pi^c$ are sums of compositions of $D$ and multiplications by integers, so they map $N'$ into $N'$ and $N''$ into $N''$. Let $f \in N''$. Then $(D - c)f \in N'$, so $(D - c)^{p-1}f \in N'$, because $p - 1 \ge 1$ and $D - c$ maps $N'$ into $N'$. So $\pi^c(f) - f = -(D - c)^{p-1}f \in N'$. $\square$

In this section a product of maps $\pi$ is the composition of the maps, and never a product of elements.

### The hypothesis depends on the line of ds

**Lemma 6.14.5 (the line of $ds$ and the two conditions).** Let $\zeta$ be a positive rational coordinate system of $\mathbb{F}$, and let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$.

1. Let $s' \in \mathbb{F}$ and $a \in \mathbb{F}^\times$ with $ds' = a\,ds$, that is, $\partial_l(s') = a\partial_l(s)$ for each $l$. Then $s' \notin \mathbb{F}^p$, $h_l(s') = ah_l(s)$ and $\eta_l(s') = a\eta_l(s)$ for each $l$, and (A) holds for $s'$ with the index $j$ if and only if (A) holds for $s$ with the index $j$. The same holds for (B).
2. Let $b, c \in \mathbb{F}$ with $c \ne 0$, and put $s' = b^p + c^ps$. Then $ds' = c^p\,ds$, so part 1 holds with $a = c^p$. More generally, if $s' \in \mathbb{F} \setminus \mathbb{F}^p$ and $\mathbb{F}^p(s') = \mathbb{F}^p(s)$, then $ds' = a\,ds$ with $a \in \mathbb{F}^\times$.
3. If (A) holds for $s$ with an index $j \ge 1$, then (B) holds for $s$ with the same index $j$. The element $s = T + X_1$ satisfies (A) with $j = 0$, and it satisfies (B) with no index.

So for a fixed coordinate system, (A) and (B) are properties of the line $\mathbb{F}\,ds$.

Status: a claim with a written proof. It is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) We have $ds' \ne 0$, so $s' \notin \mathbb{F}^p$, because $dy = 0$ for $y \in \mathbb{F}^p$. The entries $h_l$ and $\eta_l$ are $\partial_l$ times a factor that does not depend on $s$, so $h_l(s') = ah_l(s)$ and $\eta_l(s') = a\eta_l(s)$. For $a \ne 0$ we have $ah_j(s) \ne 0$ if and only if $h_j(s) \ne 0$, and $ah_l(s) \in ah_j(s)A$ if and only if $h_l(s) \in h_j(s)A$. The same holds for $\eta$.

(2) The derivation $\partial_l$ is $0$ on $b^p$ and on $c^p$, so $\partial_l(s') = c^p\partial_l(s)$. For the second claim, $s' \in \mathbb{F}^p(s)$, so $ds' \in \mathbb{F}\,ds$ by Lemma 6.12.15, part 1. By the same part, $ds' \ne 0$, because $s' \notin \mathbb{F}^p$. So $ds' = a\,ds$ with $a \ne 0$.

(3) Let $j \ge 1$ be as in (A). Then $\eta_j = h_j \ne 0$, $\eta_i = h_i \in h_jA$ for $i \ge 1$, and $\eta_0 = Th_0 \in Th_jA \subseteq h_jA$, because $T \in A$. This is (B) with the index $j$. Now let $s = T + X_1$. Then $\partial_0(s) = 1$, so $s \notin \mathbb{F}^p$. We have $h_0 = 1$, $h_1 = X_1$ and $h_l = 0$ for $l \ge 2$, so (A) holds with $j = 0$. The logarithmic gradient is $(T, X_1, 0, \dots, 0)$. The element $Y_1$ does not lie in $Y_0k[[Y]]$, and $Y_0$ does not lie in $Y_1k[[Y]]$. Through the isomorphism $\varepsilon$, $X_1 \notin TA$ and $T \notin X_1A$. The other entries are $0$. So (B) holds with no index. $\square$

### The theorem

**Theorem 6.14.6 (a principal logarithmic gradient gives a rational step).** Let $\zeta = (T, X)$ be a positive rational coordinate system of $\mathbb{F}$, let $A = k[[\zeta]]$, and let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$. Assume that (A) or (B) holds for $s$ and $\zeta$. Then there are a positive rational coordinate system $\zeta'$ of $\mathbb{F}$ and a vector $v \in \mathbb{Z}^{m+1}$ with $v \notin p\mathbb{Z}^{m+1}$ such that the following hold.

1. $k[[\zeta']] = A$, and there is an index $l_0$ with $\zeta'_l = \zeta_l$ for each $l \ne l_0$. If (B) holds with the index $j$, then we can take $l_0 = j$ and $\zeta'_j = \zeta_ju$ with $u \in 1 + \mathfrak{m}$.
2. Put $\Lambda = p\mathbb{Z}^{m+1} + \mathbb{Z}v$. The common kernel of the elements of $V_s$ (Lemma 6.14.3) is $\bigoplus_{\beta \in \mathcal{B} \cap \Lambda}\mathbb{F}^p\zeta'^\beta = \mathbb{F}^p(\zeta'^v)$. So $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta'^v)$.
3. $\mathbb{F}(s^{1/p}) = \mathbb{F}((\zeta'^v)^{1/p})$ in an algebraic closure of $\mathbb{F}$, and $s \in \mathcal{S}$.

Status: a claim with a written proof. In a form for $s \in A$, with the conclusion in another form, it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. These parts are new in this text and had no check by a second person: the form for $s \in \mathbb{F}$, the vector $v$ and the equality $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta'^v)$ through Lemma 6.14.2, part 2, the end of the proof through Lemma 6.12.6, and the reduction of (A) with $j \ge 1$ to (B) through Lemma 6.14.5, part 3. No outside expert has read it, and it is not in a journal.

Lean, in part: the theorems `Singularity.pow_eq_self_of_sum` and `Singularity.commute_of_sum` in `Singularity/Algebra/DerivationCoefficients.lean` prove step (c) of the proof under (B) in this form. Let $D_i$ be derivations of a field with $D_i(y_l) = y_l$ if $i = l$ and $D_i(y_l) = 0$ if not, with $y_l \ne 0$. If $D_i^p$ is a linear combination of the $D_l$, then $D_i^p = D_i$. If $D_iD_{i'} - D_{i'}D_i$ is a linear combination of the $D_l$, then $D_i$ and $D_{i'}$ commute. The other steps of the proof and the theorem are not in Lean.

*Proof.* The proof does not use that $s \in A$. It uses only that $s \notin \mathbb{F}^p$ and that the quotients of the entries that we form lie in $A$. Not all $h_l$ are $0$, and not all $\eta_l$ are $0$, because $ds \ne 0$ (Lemma 6.12.15, part 1).

The end of the proof. Assume that we have a positive rational coordinate system $\zeta'$ with $k[[\zeta']] = A$, derivations $D_1, \dots, D_r$ that span $V_s$, and homomorphisms $\chi_i \colon \mathbb{Z}^{m+1} \to \mathbb{F}_p$ with $D_i = \sum_l\chi_i(e_l)\delta'_l$, where $\delta'_l = \zeta'_l\partial'_l$ and $\partial'_l$ are the derivations of the $p$-basis $\zeta'$. Assume that $\bigcap_i\ker\chi_i = \Lambda$ with $\Lambda$ as in part 2. By Lemma 6.14.3, part 3, the common kernel of $V_s$ is the common kernel of the $D_i$, and it is $\mathbb{F}^p(s)$. By Lemma 6.14.2 for $\zeta'$, it is $\bigoplus_{\beta \in \mathcal{B} \cap \Lambda}\mathbb{F}^p\zeta'^\beta = \mathbb{F}^p(\zeta'^v)$. This is part 2. Now $\mathbb{F}^p(\zeta'^v) = \mathbb{F}^p(s) \ne \mathbb{F}^p$, so $\zeta'^v \notin \mathbb{F}^p$. By Proposition 6.11.11, part 3, $\mathbb{F}(s^{1/p}) = \mathbb{F}((\zeta'^v)^{1/p})$, and $s \in \mathcal{S}$ if and only if $\zeta'^v \in \mathcal{S}$. By Lemma 6.12.6 for $\zeta'$, $\zeta'^v \in \mathcal{S}$. This is part 3. So in each case below it is enough to find $\zeta'$, the $D_i$ and the $\chi_i$ with these properties, and with part 1.

*Proof under (B).* Let $j$ be an index as in (B). Put $g_l = \eta_l/\eta_j \in A$ for each $l$, so $g_j = 1$, and put $I = \{0, \dots, m\} \setminus \{j\}$. For $i \in I$ put $D_i = \delta_i - g_i\delta_j$.

(a) We have $D_i(s) = \eta_i - g_i\eta_j = 0$, so $D_i \in V_s$. By Lemma 6.14.1, $\delta_l(A) \subseteq \mathfrak{m}$ for each $l$, and $g_i \in A$, so $D_i(A) \subseteq \mathfrak{m}$. For $l \in I$ we have $D_i(\zeta_l) = \zeta_l$ if $l = i$ and $D_i(\zeta_l) = 0$ if $l \ne i$. We have $D_i(\zeta_j) = -g_i\zeta_j$. So $D_i(\zeta_jf) = \zeta_j(D_i(f) - g_if)$ for $f \in A$, and $D_i$ maps $\zeta_jA$ into $\zeta_jA$ and $\zeta_j\mathfrak{m}$ into $\zeta_j\mathfrak{m}$.

(b) Let $E \in V_s$ with $E(\zeta_l) = 0$ for each $l \in I$. Then $E = E(\zeta_j)\partial_j$, and $0 = E(s) = E(\zeta_j)\partial_j(s)$. Here $\partial_j(s) = \zeta_j^{-1}\eta_j \ne 0$, so $E = 0$. Let $D \in V_s$. The derivation $D - \sum_{i \in I}\zeta_i^{-1}D(\zeta_i)D_i$ lies in $V_s$, and it is $0$ on each $\zeta_l$ with $l \in I$. So it is $0$, and the $D_i$ span $V_s$.

(c) By Lemma 6.14.3, part 2, $D_i^p - D_i$ and $[D_i, D_{i'}]$ lie in $V_s$. For $l \in I$ we have $D_i^p(\zeta_l) = D_i(\zeta_l)$, because $D_i(\zeta_l)$ is $\zeta_l$ or $0$. We have $[D_i, D_{i'}](\zeta_l) = 0$, because $D_i(D_{i'}(\zeta_l))$ is $\zeta_l$ if $l = i = i'$ and $0$ else, and this is symmetric in $i$ and $i'$. By (b), $D_i^p = D_i$, and the $D_i$ commute.

(d) Put $\kappa_i = -g_i(0) \in k$. For $f \in A$ we have $D_i(\zeta_jf) - \kappa_i\zeta_jf = \zeta_j(D_i(f) - (g_i - g_i(0))f) \in \zeta_j\mathfrak{m}$, because $D_i(f) \in \mathfrak{m}$ and $g_i - g_i(0) \in \mathfrak{m}$. So $D_i$ is the multiplication by $\kappa_i$ on $\zeta_jA/\zeta_j\mathfrak{m}$, and by induction $D_i^n(\zeta_j) - \kappa_i^n\zeta_j \in \zeta_j\mathfrak{m}$ for each $n \ge 1$, because $D_i$ is $k$-linear. With $D_i^p = D_i$ we get $(\kappa_i^p - \kappa_i)\zeta_j \in \zeta_j\mathfrak{m}$, so $\kappa_i^p - \kappa_i \in k \cap \mathfrak{m} = \{0\}$. So $\kappa_i \in \mathbb{F}_p$.

(e) For $i \in I$ let $\pi_i = 1 - (D_i - \kappa_i)^{p-1}$, and put $\zeta'_j = \big(\prod_{i \in I}\pi_i\big)(\zeta_j)$. Lemma 6.14.4, part 4, with $N = \mathbb{F}$, $N'' = \zeta_jA$ and $N' = \zeta_j\mathfrak{m}$, applies to each $D_i$ by (a) and (d). So each $\pi_i$ maps $\zeta_jA$ into itself and changes each element of $\zeta_jA$ by an element of $\zeta_j\mathfrak{m}$. So $\zeta'_j - \zeta_j \in \zeta_j\mathfrak{m}$, that is, $\zeta'_j = \zeta_ju$ with $u \in 1 + \mathfrak{m}$. The $D_i$ commute by (c), so each $\pi_{i'}$ commutes with each $D_i$ by Lemma 6.14.4, part 3, and the maps $\pi_{i'}$ commute with each other. So for each $i \in I$ we can write $\zeta'_j = \pi_i(f)$ with $f \in \mathbb{F}$, and Lemma 6.14.4, part 1, gives $D_i(\zeta'_j) = \kappa_i\zeta'_j$.

(f) Put $\zeta'_l = \zeta_l$ for $l \in I$. The element $u$ is a unit of $A$, so the family $\zeta'$ generates $\mathfrak{m}$, and it is a regular system of parameters of $A$. We have $\nu(u) = 0$, so $\nu(\zeta'_l) = \nu(\zeta_l)$ for each $l$. So the last $m$ values of $\zeta'$ are $\nu(X_1), \dots, \nu(X_m)$, also when $j = 0$, and they are linearly independent over $\mathbb{Q}$. By Proposition 6.12.4, $\zeta'$ is a positive rational coordinate system with $k[[\zeta']] = A$. This is part 1 with $l_0 = j$. For $i \in I$ the derivation $D_i$ has the values $D_i(\zeta'_i) = \zeta'_i$, $D_i(\zeta'_l) = 0$ for $l \in I \setminus \{i\}$, and $D_i(\zeta'_j) = \kappa_i\zeta'_j$. A derivation is known by its values on the $p$-basis $\zeta'$. So $D_i = \delta'_i + \kappa_i\delta'_j = \sum_l\chi_i(e_l)\delta'_l$ with the homomorphism $\chi_i(a) = a_i + \kappa_ia_j$ modulo $p$.

(g) Read each $\kappa_i$ as an integer in $\{0, \dots, p - 1\}$, and put $v = e_j - \sum_{i \in I}\kappa_ie_i$. Then $v_j = 1$, so $v \notin p\mathbb{Z}^{m+1}$. We show that $\bigcap_{i \in I}\ker\chi_i = p\mathbb{Z}^{m+1} + \mathbb{Z}v$. Each $\chi_i$ is $0$ on $p\mathbb{Z}^{m+1}$, and $\chi_i(v) = -\kappa_i + \kappa_i = 0$. Conversely, let $\chi_i(a) = 0$ for each $i \in I$. The vector $a - a_jv$ has the entry $0$ at $j$ and the entry $a_i + \kappa_ia_j$ at $i \in I$, and these entries are divisible by $p$. So $a - a_jv \in p\mathbb{Z}^{m+1}$. The end of the proof above now gives parts 2 and 3.

*Proof under (A).* Let $j$ be an index as in (A). If $j \ge 1$, then (B) holds with the index $j$ by Lemma 6.14.5, part 3, and the proof under (B) applies. Let $j = 0$, and put $r_i = h_i/h_0 \in A$ for $1 \le i \le m$. If some $r_i$ is a unit of $A$, then $h_0 = r_i^{-1}h_i$, so $h_l \in h_0A = h_iA$ for each $l$. Then (A) holds with the index $i \ge 1$, and we are in the first case. There remains the case where $r_i$ is not a unit for each $i$. The ring $A$ is local, so $r_i \in \mathfrak{m}$ for each $i$. For $1 \le i \le m$ put $D_i = \delta_i - r_i\partial_0$.

(a') We have $D_i(s) = h_i - r_ih_0 = 0$, so $D_i \in V_s$. By Lemma 6.14.1, $\delta_i(A) \subseteq \mathfrak{m}$ and $\partial_0(A) \subseteq A$, and $r_i \in \mathfrak{m}$, so $D_i(A) \subseteq \mathfrak{m}$. We have $D_i(X_l) = X_l$ if $l = i$, $D_i(X_l) = 0$ if $l \ne i$, and $D_i(T) = -r_i$. For $f, g \in \mathfrak{m}$ we have $D_i(fg) = fD_i(g) + gD_i(f) \in \mathfrak{m}^2$, so $D_i(\mathfrak{m}^2) \subseteq \mathfrak{m}^2$.

(b') Let $E \in V_s$ with $E(X_l) = 0$ for each $l \ge 1$. Then $E = E(T)\partial_0$, and $0 = E(s) = E(T)h_0$ with $h_0 \ne 0$, so $E = 0$. As in (b), with $D - \sum_iX_i^{-1}D(X_i)D_i$, the $D_i$ span $V_s$. As in (c), with the values on the $X_l$, $D_i^p = D_i$ and the $D_i$ commute.

(c') As in the proof of Proposition 6.12.9, the classes of $T, X_1, \dots, X_m$ form a basis of $\mathfrak{m}/\mathfrak{m}^2$ over $k$. Let $\lambda_i \in k$ be the coefficient of $T$ in $r_i$, so $r_i - \lambda_iT \in N'$, where $N' = \mathfrak{m}^2 + kX_1 + \dots + kX_m$. Put $c_i = -\lambda_i$ and $N'' = \mathfrak{m}$. By (a'), $D_i$ maps $N''$ into $N''$ and $N'$ into $N'$, because $D_i$ is $k$-linear. We have $D_i(T) - c_iT = -(r_i - \lambda_iT) \in N'$ and $D_i(X_l) - c_iX_l \in kX_l \subseteq N'$. Each $f \in \mathfrak{m}$ is $aT + \sum_lb_lX_l + f_2$ with $a, b_l \in k$ and $f_2 \in \mathfrak{m}^2$, so $D_i(f) - c_if \in N'$ for each $f \in N''$. By induction, $D_i^n(T) - c_i^nT \in N'$ for each $n \ge 1$. With $D_i^p = D_i$ we get $(c_i^p - c_i)T \in N'$. The class of $T$ in $\mathfrak{m}/\mathfrak{m}^2$ is not in the span of the classes of the $X_l$, so $c_i^p = c_i$, and $c_i \in \mathbb{F}_p$.

(d') Put $\pi_i = 1 - (D_i - c_i)^{p-1}$ and $T' = \big(\prod_{i=1}^m\pi_i\big)(T)$. As in (e), Lemma 6.14.4 gives $T' \in \mathfrak{m}$, $T' - T \in N'$ and $D_i(T') = c_iT'$ for each $i$. So the classes of $T', X_1, \dots, X_m$ form a basis of $\mathfrak{m}/\mathfrak{m}^2$, and by the lemma of Nakayama the family $\zeta' = (T', X_1, \dots, X_m)$ generates $\mathfrak{m}$. Its last $m$ elements are $X_1, \dots, X_m$. By Proposition 6.12.4, $\zeta'$ is a positive rational coordinate system with $k[[\zeta']] = A$. This is part 1 with $l_0 = 0$. The derivation $D_i$ has the values $D_i(T') = c_iT'$ and $D_i(X_l) = X_l$ if $l = i$ and $0$ else. So $D_i = c_i\delta'_0 + \delta'_i$, and $D_i = \sum_l\chi_i(e_l)\delta'_l$ with $\chi_i(a) = a_i + c_ia_0$ modulo $p$. This is (g) with $j = 0$ and $\kappa_i = c_i$. So $\bigcap_i\ker\chi_i = p\mathbb{Z}^{m+1} + \mathbb{Z}v$ with $v = e_0 - \sum_ic_ie_i$, and the end of the proof gives parts 2 and 3. $\square$

The proof of Theorem 6.14.6 under (A) with $j \ge 1$ goes through (B). So it needs no other operator than the maps $\pi_i$.

### What the theorem contains

**Remark 6.14.7 (what the theorem contains).** Let $\zeta = (T, X)$ be a positive rational coordinate system, and let $A = k[[\zeta]]$.

1. Proposition 6.12.9, part 1, is a case of (A) with $j = 0$. Let $s \in A$, and assume that the coefficient of $T$ in $s$ is not $0$. By Lemma 6.14.1, $h_0 = \varepsilon(\partial f/\partial Y_0)$ with $s = \varepsilon(f)$, and its constant coefficient is the coefficient of $T$ in $s$. So $h_0$ is a unit of $A$, and $s \notin \mathbb{F}^p$. The other entries $h_l$ lie in $A = h_0A$ by Lemma 6.14.1. So (A) holds with $j = 0$.
2. Proposition 6.12.7 is contained in (B). Let $s = b^p + c^p\zeta^vu$ be as there, with $v \notin p\mathbb{Z}^{m+1}$ and $u$ a unit of $A$, and put $g = \zeta^vu$. Then $\eta_l(g) = \zeta^v(v_lu + \delta_lu)$. Choose $j$ with $p \nmid v_j$. The element $v_ju + \delta_ju$ has the constant coefficient $v_ju(0) \ne 0$, because $\delta_ju \in \mathfrak{m}$. So $\eta_j(g) = \zeta^vw$ with a unit $w$ of $A$, and $\eta_l(g) \in \zeta^vA = \eta_j(g)A$ for each $l$. Also $g \notin \mathbb{F}^p$, because $\partial_j(g) \ne 0$. So (B) holds for $g$. By Lemma 6.14.5, part 2, $ds = c^p\,dg$, so $s \notin \mathbb{F}^p$, and by part 1 of that lemma (B) holds for $s$. The vector $v$ can have negative entries, and $g$ need not lie in $A$. Theorem 6.14.6 allows this, because it does not ask that $s \in A$.
3. Each element that Theorem 6.14.6 puts into $\mathcal{S}$ is also in $\mathcal{S}$ by results of Section 6.12, once the new coordinate is known. Under (B), the proof gives $\zeta'_j = \zeta_ju$ and $v_j = 1$, so $\zeta'^v = \zeta^vu$ with a unit $u$ of $A$. Then Proposition 6.12.7 with $b = 0$ and $c = 1$ gives $\zeta^vu \in \mathcal{S}$, and Proposition 6.11.11, part 3, gives $s \in \mathcal{S}$. In the last case of the proof under (A), the new coordinate $T'$ is not a unit times $T$ in general. There Lemma 6.12.6 for the system $(T', X)$ gives the same result, once $T'$ is known.
4. So Theorem 6.14.6 is a test on $s$ in the given coordinates, and its proof finds the unit $u$ or the coordinate $T'$. The test has no condition on the values $\nu(\zeta_l)$.
5. The theorem does not remove the condition $q_i \ne 0$ of Proposition 6.12.9, part 2, in the given coordinates. For example, let $p$ be odd, let $m \ge 1$, and let $s = X_1 + T^2$. Then $\partial_1(s) = 1$, so $s \notin \mathbb{F}^p$. We have $h_0 = 2T$, $h_1 = X_1$, $\eta_0 = 2T^2$, $\eta_1 = X_1$, and the other entries are $0$. Here $2$ is a unit of $k$. In $k[[Y]]$ the element $Y_1$ is not a multiple of $Y_0$ or of $Y_0^2$, and $Y_0$ and $Y_0^2$ are not multiples of $Y_1$. So none of $X_1/T$, $T/X_1$, $X_1/T^2$ and $T^2/X_1$ lies in $A$, and (A) and (B) do not hold for $s$ and $\zeta$. The coefficient of $T$ in $s$ is $0$, so Proposition 6.12.9, part 1, does not apply. If $q_1 \ne 0$, then Proposition 6.12.9, part 2, gives $s \in \mathcal{S}$. If $q_1 = 0$, then neither of them applies in the coordinates $\zeta$, and this section does not decide whether $s \in \mathcal{S}$.

Status: a remark. Points 1, 3 and 4 had one line by line check inside the project by a reader of the project who did not write them, and no false step was found, in a form for $s \in A$. Point 2 in this form, through Lemma 6.14.5, and the example in point 5 are new in this text and had no check by a second person.

This statement is not in Lean.

### How the logarithmic gradient changes

For a positive rational coordinate system $\zeta$ and $s \in \mathbb{F} \setminus \mathbb{F}^p$ let $J(s)$ be the $A$-submodule of $\mathbb{F}$ generated by $h_0, \dots, h_m$, and let $J_{\log}(s)$ be the $A$-submodule of $\mathbb{F}$ generated by $\eta_0, \dots, \eta_m$. These are fractional ideals of $A$. We have $J_{\log}(s) \subseteq J(s)$, because $\eta_0 = Th_0$ and $T \in A$. For a ring $A' \subseteq \mathbb{F}$ we write $J(s)A'$ for the $A'$-submodule of $\mathbb{F}$ generated by $J(s)$.

We use one fact. Let $R \subseteq \mathbb{F}$ be a local ring, and let $M$ be the $R$-submodule of $\mathbb{F}$ generated by $x_1, \dots, x_n$. If $M = Rh$ with $h \ne 0$, then $M = Rx_l$ for some $l$. Indeed, write $x_l = a_lh$ and $h = \sum_lb_lx_l$ with $a_l, b_l \in R$. Then $h = (\sum_lb_la_l)h$, so $\sum_lb_la_l = 1$, and not all $b_la_l$ lie in the maximal ideal. So some $a_l$ is a unit, and $M = Rh = Rx_l$. So (A) holds if and only if $J(s)$ is principal, and (B) holds if and only if $J_{\log}(s)$ is principal. Here $J(s) \ne 0$ and $J_{\log}(s) \ne 0$, because $ds \ne 0$.

**Remark 6.14.8 (how the logarithmic gradient changes).** Let $\zeta = (T, X)$ be a positive rational coordinate system, let $A = k[[\zeta]]$, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$.

1. Let $M \in GL_m(\mathbb{Z})$, put $X'_i = \prod_lX_l^{M_{il}}$, and assume that $\nu(X'_i) > 0$ for each $i$. Then $\zeta' = (T, X')$ is a positive rational coordinate system by Remark 6.12.5, part 2. Let $A' = k[[\zeta']]$, and let $J'$ and $J'_{\log}$ be the modules for $\zeta'$. Then $J(s)A' = J'(s)$ and $J_{\log}(s)A' = J'_{\log}(s)$. We do not need $A \subseteq A'$.
2. Let $a \in \mathbb{N}^m$ and $\lambda \in k^\times$, and let $T_1 \in \mathbb{F}$ with $T = X^a(T_1 + \lambda)$ and $\nu(T_1) > 0$. Then $\zeta'' = (T_1, X)$ is a positive rational coordinate system. Let $A'' = k[[\zeta'']]$, and let $J''$ be the module for $\zeta''$. Then $J''(s) = J_{\log}(s)A''$.
3. So along a sequence of such changes the modules are $J \supseteq J_{\log}$, then $J'' = J_{\log}A'' \supseteq J''_{\log}$, and so on, and the changes of part 1 keep both modules. By the fact above, Theorem 6.14.6 applies as soon as one of these modules is principal. We do not know a sequence of changes that makes one of them principal for each $s$.

Status: a remark. Parts 1 and 2, in a form with the condition $A \subseteq A'$ in part 1, and part 3 had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. The proof of the fact above and part 1 without the condition $A \subseteq A'$ are new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) We have $k(T, X') = k(T, X)$, because $M$ is invertible over $\mathbb{Z}$, and the values $\nu(X'_i) = \sum_lM_{il}\nu(X_l)$ are linearly independent over $\mathbb{Q}$. So Remark 6.12.5, part 2, applies, and $\zeta'$ is positive by the assumption. Let $\partial'_l$ be the derivations of the $p$-basis $\zeta'$, and $\delta'_l = \zeta'_l\partial'_l$. We compare the values on $\zeta'$. We have $\partial_0(T) = 1$ and $\partial_0(X'_i) = 0$, so $\partial_0 = \partial'_0$. We have $\delta_l(T) = 0$ and $\delta_l(X'_i) = M_{il}X'_i$, so $\delta_l = \sum_iM_{il}\delta'_i$. So $h_0 = h'_0$, and $h_l = \sum_iM_{il}h'_i$ for $l \ge 1$. The matrix $M$ is invertible over $\mathbb{Z}$, so each $h'_i$ is a sum of the $h_l$ with integer coefficients. So the entries $h_l$ and the entries $h'_l$ generate the same $A'$-submodule of $\mathbb{F}$, and $J(s)A' = J'(s)$. The same proof with $\eta_0 = \eta'_0$ gives $J_{\log}(s)A' = J'_{\log}(s)$.

(2) We have $T_1 = TX^{-a} - \lambda$, so $k(T_1, X) = k(T, X)$, and the values of $X$ do not change. By Remark 6.12.5, part 2, $\zeta''$ is a rational coordinate system, and it is positive. Let $\partial''_l$ be its derivations, and $\delta''_i = X_i\partial''_i$. We have $\partial''_0(X_l) = 0$ and $\partial''_0(T) = X^a$, so $\partial''_0 = X^a\partial_0$. We have $\delta''_i(X_l) = X_l$ if $l = i$ and $0$ else, and $\delta''_i(T) = a_iX^a(T_1 + \lambda) = a_iT$. So $\delta''_i = \delta_i + a_iT\partial_0$. So $h''_0 = X^ah_0 = (T_1 + \lambda)^{-1}\eta_0$ and $h''_i = \eta_i + a_i\eta_0$ for $i \ge 1$. The element $T_1 + \lambda$ is a unit of $A''$, because $T_1$ lies in its maximal ideal and $\lambda \ne 0$. So $J''(s) = J_{\log}(s)A''$.

(3) This follows from parts 1 and 2 and from the fact before the remark. $\square$

### The open problem

**Problem 6.14.9 (coordinates for the test).** Let $m \ge 1$, let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$. Is there a positive rational coordinate system $\zeta$ of $\mathbb{F}$ such that (A) or (B) holds for $s$ and $\zeta$?

Status: open. This section does not decide it for any $m$.

This statement is not in Lean.

By Lemma 6.14.5, the answer for $s$ depends only on the line $\mathbb{F}\,ds$. Assume that the answer is yes for each such $\mathbb{F}$ and $s$ with a given $m$. Then Theorem 6.14.6 gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ for each such $\mathbb{F}$, and this is (UP) for this $m$. For $m \ge 3$ such an answer would solve Problem 6.11.13 for this $m$. We do not know the converse: we do not know whether (UP) for $m$ gives a positive answer to Problem 6.14.9 for $m$. For $m = 1$ and $m = 2$, (UP) holds by Remark 6.11.14, part 2, and this does not answer Problem 6.14.9 for these $m$.

For $m = 1$, Section 6.13 gives more for polynomials. Let $(\xi, \eta)$ be a positive rational coordinate system, and let $s \in k[\xi, \eta]$ with $s \notin k[\xi^p, \eta^p]$. Assume the two quoted statements of Giraud and the readings (G1) to (G4) of Section 6.13. Then Corollary 6.13.10 gives one of two cases. In its first case there is a positive rational coordinate system $\zeta = (y, x)$ with $\mathbb{F}^p(s) = \mathbb{F}^p(y)$. The element $y$ satisfies (A) with the index $0$, because $h_0(y) = 1$ and $h_1(y) = 0$. So (A) holds for $s$ and $\zeta$ by Lemma 6.14.5, parts 1 and 2. In its second case there are a positive rational coordinate system $\zeta = (y_1, y_2)$ and $v = (n_1, n_2)$ with $p \nmid n_1$, $p \nmid n_2$ and $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta^v)$. The element $\zeta^v$ satisfies (B) with the index $0$, because $\eta_l(\zeta^v) = v_l\zeta^v$ for each $l$. So (B) holds for $s$ and $\zeta$ by Lemma 6.14.5, parts 1 and 2. So for $m = 1$ the answer to Problem 6.14.9 is yes for these polynomials, relative to the statements of Giraud. We did not write the step from these polynomials to each $s \in \mathbb{F}$, so we do not claim an answer to Problem 6.14.9 for $m = 1$.

In geometric words, Problem 6.14.9 asks for a local uniformization of the foliation given by $ds$ to a logarithmically smooth form along the valuation $\nu$. We do not define foliations in this chapter, and we use these words only as a description. For $m = 1$ the ring $k[[\zeta]]$ has dimension 2, and the normal form theorem of Giraud for functions on regular surfaces [Gir83, Theorem 2.4], which is Theorem 3.37.14 of this volume, is the source of a statement of this kind. Section 6.13 uses it for polynomials, as the paragraph above says. For $m \ge 3$, no such theorem is known to us.

### What this section does not prove

- It does not solve Problem 6.11.13, Problem 6.12.17 or Problem 6.14.9. It does not prove (UP) for any $m \ge 3$.
- It does not remove the condition $q_i \ne 0$ of Proposition 6.12.9, part 2. It does not decide whether the element $X_1 + T^2$ of Remark 6.14.7, part 5, lies in $\mathcal{S}$ when $q_1 = 0$.
- It gives no sequence of changes of coordinates that makes $J(s)$ or $J_{\log}(s)$ principal, and no invariant that becomes smaller along such a sequence.
- It does not decide whether (UP) for $m$ gives a positive answer to Problem 6.14.9 for $m$.
- It does not define the foliation given by $ds$, and it does not prove a statement of the kind of the theorem of Giraud for $m \ge 2$.
- It does not prove HR($F$) for any field of the Setting with $d = m + 1$ for which HR($F$) was open. It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Lemmas 6.14.1, 6.14.2, part 1, 6.14.3 and 6.14.4, parts 1 to 3, and Theorem 6.14.6 in a form for $s \in A$ are claims with a written proof. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. No outside expert has read them, and they are not in a journal.
- These parts are new in this text and had no check by a second person: the proof of Lemma 6.14.1, Lemma 6.14.2, part 2, Lemma 6.14.4, part 4, Lemma 6.14.5, the form of Theorem 6.14.6 for $s \in \mathbb{F}$ with the vector $v$ and the end of its proof through Lemma 6.12.6, the reduction of (A) with $j \ge 1$ to (B), point 2 of Remark 6.14.7 in its form here, the example in point 5 of Remark 6.14.7, the proof of the fact before Remark 6.14.8, part 1 of Remark 6.14.8 without the condition $A \subseteq A'$, and the paragraph on $m = 1$ after Problem 6.14.9.
- Theorem 6.14.6 uses Lemma 6.12.6 and Proposition 6.11.11, part 3, and not Proposition 6.11.11, part 5. By the status lines of Sections 6.11 and 6.12, the statements that it uses do not depend on Theorem 5.1.1 or on Theorem 3.47.2.
- The quoted fact is the theorem of Giraud [Gir83, Theorem 2.4], after Problem 6.14.9. No proof of a numbered statement of this section uses it. The paragraph on $m = 1$ after Problem 6.14.9 uses Corollary 6.13.10, and that corollary depends on this theorem, on a second quoted statement of Giraud, and on the readings (G1) to (G4) of Section 6.13.
- Problem 6.14.9 is open, and so are Problems 6.11.13 and 6.12.17.
- Lean has the ring identity behind Lemma 6.14.4, part 1, and the identity $\pi^c\pi^c = \pi^c$ for an element $x$ with $x^p = x$ of a commutative ring, in `Singularity/Valuation/ToralEigenprojections.lean`. Lean has step (c) of the proof of Theorem 6.14.6 under (B) in `Singularity/Algebra/DerivationCoefficients.lean`. Nothing else in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The derivations $\delta_l = \zeta_l\partial_l$ are the logarithmic derivations of the coordinate system $\zeta$, and the proof of Theorem 6.14.6 diagonalizes commuting derivations $D$ with $D^p = D$ by the maps $\pi^c$. Section 6.7 uses a module of the same shape for a derivation of a purely inseparable extension (Definition 6.7.2), and Theorem 6.7.4 uses that this module is principal. Here the module comes from the gradient of an element of the base field. We do not compare the two in this section. Section 6.13 is the place for the case $m = 1$, with the normal form of Giraud [Gir83] (Theorem 3.37.14 and Proposition 3.37.15 of this volume). We know no source for the statements of this section in this form. This was not checked against the literature in full, and it does not show that they are new.

- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983), 109-124. Used: Theorem 2.4, which is Theorem 3.37.14 of this volume, after Problem 6.14.9, as the source of a statement of the kind of Problem 6.14.9 for $m = 1$. No proof of this section uses it.
