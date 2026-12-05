---
title: The norm of the differentials and the distances
nodes: []
sources: [Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The norm of the differentials and the distances

The distance $d(s) = \operatorname{dist}(s, \mathbb{F}^p) = \sup_{b \in \mathbb{F}}\nu(s - b^p)$ of an element to the $p$-th powers is the main number of Sections 6.15 and 6.16. This section shows that $d$ is the pull back of a norm on the differentials. Let $\mathbb{F}$ be a complete field of rank one with $[\mathbb{F} : \mathbb{F}^p] = p^N$. Then there is an ultrametric norm $|\cdot|$ on the $\mathbb{F}$-space $\Omega_{\mathbb{F}}$ of the differentials with $|ds| = d(s)$ for each $s \in \mathbb{F}$ (Proposition 6.19.3).

We use the norm three times. First, for the cosets: the distances lie in at most $N$ cosets of the value group, and elements whose distances lie in different cosets are $p$-independent (Theorem 6.19.5). Second, for a chain rule: if $dg' = f\,dg$, then $d(g') = \nu(f) + d(g)$ (Proposition 6.19.8). It gives the distance to $\mathbb{F}$ of each element of $\mathbb{F}(g^{1/p})$ (Corollary 6.19.9). Third, for the structure of the ties of Section 6.16: a tie has at most $m_0 + 2$ terms, and a mixed tie reduces to a mixed tie with the exponent one (Propositions 6.19.14 and 6.19.15).

Then the section computes all distances of the base field $\mathbb{F}_0$ of Example 6.16.13. Each distance is $d_0(g) = \min(\nu(\partial_tg), \nu(\partial_xg) + 2)$ (Theorem 6.19.19), so each distance lies in the value group. So no element of $\mathbb{F}_0\langle y\rangle$ has a tie, for each finite $J$ and for all admissible weights (Corollary 6.19.24). The last part is on irrational distances over a base field of rational rank one. It gives a family of base fields with an element $u$ with $d_0(u) = \alpha$ for each real number $\alpha$ (Proposition 6.19.29 and Corollary 6.19.30). So an irrational distance exists, and a tie exists. These base fields are not in the open class. Whether a base field of the open class has an irrational distance is Problem 6.19.26. Section 6.20 gives such base fields of rational rank one, so Problem 6.19.26 has a positive answer (Theorem 6.20.15, with its status).

The section does not prove (UP) for any $m \ge 3$. The fields with spectator coordinates are special fields, and they are a thin part of the open class. Section 6.20 gives base fields of the open class over which a mixed tie exists, and the element with this tie lies in $\mathcal{S}$ (Proposition 6.20.17). Whether such a base field gives an element with a tie that is not in $\mathcal{S}$ is open.

### The setting and standard facts

In this section $\mathbb{F}$ is a complete field of characteristic $p > 0$ with a valuation $\nu$ of rank one and the value group $\Gamma$, and $[\mathbb{F} : \mathbb{F}^p] = p^N$ with $1 \le N < \infty$, unless we say otherwise. Let $\zeta = (\zeta_0, \dots, \zeta_n)$ be a $p$-basis of $\mathbb{F}$, so $N = n + 1$. Elements $s_1, \dots, s_r$ are $p$-independent if $[\mathbb{F}^p(s_1, \dots, s_r) : \mathbb{F}^p] = p^r$. We write $d(s) = \operatorname{dist}(s, \mathbb{F}^p)$. For an additive map $D \colon \mathbb{F} \to \mathbb{F}$ we put $|D| = \inf_{h \ne 0}(\nu(D(h)) - \nu(h))$, as in Section 6.15, so $|0| = \infty$. A derivation of $\mathbb{F}$ is an additive map $D$ with $D(gh) = gD(h) + hD(g)$. Each derivation is $0$ on $\mathbb{F}^p$, because $D(b^p) = pb^{p-1}D(b) = 0$, and so it is $\mathbb{F}^p$-linear. The derivations form an $\mathbb{F}$-space $\operatorname{Der}(\mathbb{F})$.

We use these facts of the chapter.

- (F1) and (F4) of Section 6.1: a finite extension of a complete field of rank one is complete, and the valuation has exactly one extension to it; the fundamental inequality $[L : K] \ge e(L | K)f(L | K)$; a dense subfield has the same value group and the same residue field.
- (P1) and (P2) of Section 6.11: $\mathbb{F}^p$ is complete and closed in $\mathbb{F}$; if $u \notin \mathbb{F}^p$, then $[\mathbb{F}(u^{1/p}) : \mathbb{F}] = p$, and $\nu$ has exactly one extension to $\mathbb{F}(u^{1/p})$.
- (D1) of Section 6.15: $d(s)$ is a real number for $s \notin \mathbb{F}^p$. Its proof uses only (P1), so it holds for each complete field of rank one and characteristic $p$.
- (E1) and (E2) of Section 6.16, and Lemma 6.16.17, parts 1 and 2, for a valued field $L$ of characteristic $p$ with real values: an attained distance $d_L(s)$ with $s \notin L^p$ lies in $\Gamma_L$; if $\nu(s - b^p) \notin p\Gamma_L$, then $d_L(s)$ is attained at $b$; $d_L(h + h') \ge \min(d_L(h), d_L(h'))$; $d_L(c^ph) = d_L(h) + p\nu(c)$ for $c \ne 0$.
- Lemma 6.11.3 and Lemma 6.11.4, part 2. These lemmas assume a perfect field $k \subseteq \mathbb{F}$ on which $\nu$ is trivial. We take $k = \mathbb{F}_p$, as in the proof of Proposition 6.15.10. Each valuation is trivial on $\mathbb{F}_p$.
- Proposition 6.15.10, parts 1 and 2.

Let $\Omega$ be an algebraic closure of $\mathbb{F}$. By (F1), $\nu$ has exactly one extension to each finite extension of $\mathbb{F}$ in $\Omega$, so it has exactly one extension to $\Omega$, which we call $\nu$ again. For each automorphism $\sigma$ of $\Omega$ over $\mathbb{F}$ the map $\nu \circ \sigma$ is also an extension, so $\nu \circ \sigma = \nu$. This is the argument of Section 6.18.

We add five facts with short proofs.

- (K1) Let $\partial_i = \partial^{[e_i]}$ be the Hasse derivative of Lemma 6.11.3 along $\zeta$ that belongs to $\zeta_i$. Then $\partial_i$ is a derivation with $\partial_i(\zeta_j) = 1$ for $j = i$ and $\partial_i(\zeta_j) = 0$ for $j \ne i$. Each derivation $D$ is $D = \sum_iD(\zeta_i)\partial_i$, and $\partial_0, \dots, \partial_n$ is a basis of $\operatorname{Der}(\mathbb{F})$.
- (K2) Put $\Omega_{\mathbb{F}} = \operatorname{Hom}_{\mathbb{F}}(\operatorname{Der}(\mathbb{F}), \mathbb{F})$, and for $\omega \in \Omega_{\mathbb{F}}$ and $D \in \operatorname{Der}(\mathbb{F})$ write $D(\omega)$ for the value of $\omega$ at $D$. For $s \in \mathbb{F}$ let $ds \in \Omega_{\mathbb{F}}$ be the map $D \mapsto D(s)$, so $D(ds) = D(s)$. Then $d$ is additive, $d(gh) = g\,dh + h\,dg$, $d = 0$ on $\mathbb{F}^p$, the forms $d\zeta_0, \dots, d\zeta_n$ are the basis dual to $\partial_0, \dots, \partial_n$, and $ds = \sum_i\partial_i(s)\,d\zeta_i$.
- (K3) $ds = 0$ if and only if $s \in \mathbb{F}^p$.
- (K4) If $ds_1, \dots, ds_r$ are linearly independent over $\mathbb{F}$, then $s_1, \dots, s_r$ are $p$-independent.
- (E4) Let $L$ be a valued field of characteristic $p$ with real values and a perfect residue field. Let $s, b \in L$ with $s \ne b^p$ and $\nu(s - b^p) \in p\Gamma_L$. Then there is $b' \in L$ with $\nu(s - b'^p) > \nu(s - b^p)$. So if $\Gamma_L = p\Gamma_L$ and $s \notin L^p$, then $d_L(s)$ is not attained.

The space $\Omega_{\mathbb{F}}$ is the module $\Omega_{\mathbb{F}/\mathbb{F}^p}$ of the Kähler differentials, but we use only the description of (K2).

Status: (F1), (F4), (P1), (P2), (D1), (E1), (E2), Lemma 6.16.17, Lemmas 6.11.3 and 6.11.4 and Proposition 6.15.10 are facts of the chapter with their own status. (K1) to (K4) are elementary, and (E4) is an elementary form of Lemma 6.11.12, part 3, that does not use (UP). The proofs of (K1) to (K4) and (E4) below are new in this text and had no check by a second person.

*Proof of (K1).* By Lemma 6.11.3, part 4, $\partial_i$ is additive and linear over $\mathbb{F}^p$, because $e_i < p$. The product formula for $\alpha = e_i$ has only the terms $(\beta, \gamma) = (0, e_i)$ and $(e_i, 0)$, and $\partial^{[0]}$ is the identity. So $\partial_i(gh) = g\partial_i(h) + h\partial_i(g)$. Since $T(\zeta_j) = \zeta_j + Z_j$, the coefficient of $Z^{e_i}$ in $T(\zeta_j)$ is $1$ for $j = i$ and $0$ otherwise. Let $D$ be a derivation, and put $D' = D - \sum_iD(\zeta_i)\partial_i$. It is a derivation, it is $0$ on $\mathbb{F}^p$ and on each $\zeta_j$, so by the product rule it is $0$ on each monomial $\zeta^\beta$ and, being $\mathbb{F}^p$-linear, on $\mathbb{F}$, because the monomials $\zeta^\beta$ with $\beta < p$ span $\mathbb{F}$ over $\mathbb{F}^p$ (Lemma 6.11.3, part 1, with $r = 1$). If $\sum_if_i\partial_i = 0$, then its value at $\zeta_j$ is $f_j = 0$. $\square$

*Proof of (K2).* Each claim is checked by evaluation at a derivation $D$: $D(g + h) = D(g) + D(h)$, $D(gh) = gD(h) + hD(g)$, $D(b^p) = 0$, and $\partial_j(d\zeta_i) = \partial_j(\zeta_i)$. Both sides of $ds = \sum_i\partial_i(s)\,d\zeta_i$ take the value $\partial_j(s)$ at $\partial_j$, and the $\partial_j$ are a basis by (K1). $\square$

*Proof of (K3).* If $s = b^p$, then $ds = 0$ by (K2). Let $s \in \mathbb{F}$ with $ds = 0$. By Lemma 6.11.3, part 1, $s = \sum_\beta a_\beta^p\zeta^\beta$ with unique $a_\beta \in \mathbb{F}$, where $\beta$ runs over $\{0, \dots, p - 1\}^{n+1}$. By (K1), $\partial_i(s) = \sum_{\beta_i \ge 1}\beta_ia_\beta^p\zeta^{\beta - e_i}$. The monomials $\zeta^{\beta - e_i}$ with $\beta_i \ge 1$ are pairwise different monomials of the basis, and $\beta_i \ne 0$ in $\mathbb{F}_p$ for $1 \le \beta_i \le p - 1$. So $\partial_i(s) = 0$ gives $a_\beta = 0$ for each $\beta$ with $\beta_i \ge 1$. Since $\partial_i(s) = \partial_i(ds) = 0$ for each $i$, we get $a_\beta = 0$ for each $\beta \ne 0$, and $s = a_0^p$. $\square$

*Proof of (K4).* Each $s_j^p$ lies in $\mathbb{F}^p$, so in the tower $\mathbb{F}^p \subseteq \mathbb{F}^p(s_1) \subseteq \dots \subseteq \mathbb{F}^p(s_1, \dots, s_r)$ each step has the degree $1$ or $p$. If $s_1, \dots, s_r$ are not $p$-independent, then some step has the degree $1$, so $s_j \in \mathbb{F}^p(s_1, \dots, s_{j-1}) = \mathbb{F}^p[s_1, \dots, s_{j-1}]$. Write $s_j = P(s_1, \dots, s_{j-1})$ with a polynomial $P$ with coefficients in $\mathbb{F}^p$. By (K2), $ds_j = \sum_{i < j}(\partial P/\partial X_i)(s_1, \dots, s_{j-1})\,ds_i$, and the forms $ds_i$ are linearly dependent. $\square$

*Proof of (E4).* Let $\nu(s - b^p) = p\nu(a)$ with $a \in L^\times$. The element $(s - b^p)/a^p$ has the value $0$. Let $\lambda \ne 0$ be its residue. The residue field is perfect, so $\lambda = \mu^p$ for a residue $\mu \ne 0$. Let $m \in L$ be an element with the residue $\mu$. Then $(s - b^p)/a^p - m^p$ has a positive value, so $s - b^p - (ma)^p = s - (b + ma)^p$ has a value larger than $p\nu(a)$. Put $b' = b + ma$. For the last claim, let $s \notin L^p$. Then $s - b^p \ne 0$ for each $b$, and its value lies in $\Gamma_L = p\Gamma_L$, so no $b$ attains the supremum. $\square$

### The norm of a derivation and the norm of a differential

**Lemma 6.19.1 (the norm of a derivation).** Let $c$ and $C_i = \nu(\zeta_i) + cp/(p - 1)$ be the numbers of Lemma 6.11.4 for $\zeta$ and $k = \mathbb{F}_p$, and let $D$ be a derivation of $\mathbb{F}$.

1. $|D| \ge \min_i(\nu(D(\zeta_i)) - C_i) > -\infty$.
2. If $D \ne 0$, then $|D|$ is a real number.
3. $|fD| = \nu(f) + |D|$ for each $f \in \mathbb{F}$, and $|D + D'| \ge \min(|D|, |D'|)$ for each derivation $D'$. In particular $|-D| = |D|$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.11.4, which had one line by line check inside the project. Statements of this kind are probably known, and we do not claim them as new. The use of the prime field $\mathbb{F}_p$ in the place of $k$ in Lemma 6.11.4 is a repair from that check; this step of the proof is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) Let $h \ne 0$. Lemma 6.11.4, part 2, with $\alpha = e_i$ gives $\nu(\partial_i(h)) \ge \nu(h) - C_i$. By (K1), $D(h) = \sum_iD(\zeta_i)\partial_i(h)$, so $\nu(D(h)) \ge \min_i(\nu(D(\zeta_i)) + \nu(h) - C_i)$. So $\nu(D(h)) - \nu(h) \ge \min_i(\nu(D(\zeta_i)) - C_i)$, and this bound does not depend on $h$. It is larger than $-\infty$, because each term is a real number or $\infty$.

(2) If $D \ne 0$, there is $h$ with $D(h) \ne 0$. Then $h \ne 0$, and $|D| \le \nu(D(h)) - \nu(h) < \infty$. With part 1, $|D|$ is real.

(3) For $f = 0$ both sides of the first rule are $\infty$. For $f \ne 0$ we have $\nu(fD(h)) - \nu(h) = \nu(f) + \nu(D(h)) - \nu(h)$ for each $h \ne 0$; take the infimum over $h$. For the second rule, $\nu(D(h) + D'(h)) - \nu(h) \ge \min(\nu(D(h)) - \nu(h), \nu(D'(h)) - \nu(h)) \ge \min(|D|, |D'|)$ for each $h \ne 0$. The last claim is the first rule with $f = -1$. $\square$

**Definition 6.19.2 (the norm of a differential).** For $\omega \in \Omega_{\mathbb{F}}$ put
$$|\omega| = \inf_{D \ne 0}\bigl(\nu(D(\omega)) - |D|\bigr),$$
where $D$ runs over the nonzero derivations of $\mathbb{F}$. By Lemma 6.19.1, part 2, each $|D|$ here is a real number.

This statement is not in Lean.

**Proposition 6.19.3 (the norm).**

1. $|f\omega| = \nu(f) + |\omega|$ and $|\omega + \omega'| \ge \min(|\omega|, |\omega'|)$ for $f \in \mathbb{F}$ and $\omega, \omega' \in \Omega_{\mathbb{F}}$. In particular $|-\omega| = |\omega|$.
2. $|\omega|$ is a real number for $\omega \ne 0$, and $|0| = \infty$.
3. $|ds| = d(s)$ for each $s \in \mathbb{F}$.
4. For each derivation $D \ne 0$
$$|D| = \inf_{\omega \ne 0}\bigl(\nu(D(\omega)) - |\omega|\bigr) = \inf_{h \notin \mathbb{F}^p}\bigl(\nu(D(h)) - d(h)\bigr).$$

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It depends on Proposition 6.15.10, which depends on Lemmas 6.15.2 and 6.11.3 and had one line by line check inside the project; the construction of $D$ there and the case $r = 0$ had no check by a second person. Statements of this kind are probably known, and we do not claim them as new. Part 3 is known for the $p$-degree one, by Brezner and Temkin (see Remark 6.19.7); for a general $p$-degree we did not find it in the literature. The detailed chain of inequalities in part 4 is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) For $f = 0$ both sides of the first rule are $\infty$. For $f \ne 0$ we have $\nu(D(f\omega)) - |D| = \nu(f) + \nu(D(\omega)) - |D|$ for each $D \ne 0$; take the infimum over $D$. For the second rule, $\nu(D(\omega + \omega')) - |D| \ge \min(\nu(D(\omega)) - |D|, \nu(D(\omega')) - |D|) \ge \min(|\omega|, |\omega'|)$ for each $D \ne 0$. The last claim is the first rule with $f = -1$.

(2) We have $D(0) = 0$ for each $D$, so $|0| = \infty$. Let $\omega = \sum_ia_i\,d\zeta_i \ne 0$. For each $D \ne 0$ and each $i$ we have $\nu(D(\zeta_i)) \ge \nu(\zeta_i) + |D|$, so $\nu(D(\omega)) = \nu(\sum_ia_iD(\zeta_i)) \ge \min_i(\nu(a_i) + \nu(\zeta_i)) + |D|$. So $|\omega| \ge \min_i(\nu(a_i) + \nu(\zeta_i))$, a real number that does not depend on $D$. Some $a_j$ is not $0$. Then $\partial_j(\omega) = a_j \ne 0$, $\partial_j \ne 0$, and $|\omega| \le \nu(a_j) - |\partial_j| < \infty$.

(3) If $s \in \mathbb{F}^p$, then $ds = 0$ and $d(s) = \infty$. Let $s \notin \mathbb{F}^p$. Then $d(s)$ is real by (D1). Let $D \ne 0$. By Proposition 6.15.10, part 1, $\nu(D(s)) \ge d(s) + |D|$, so $\nu(D(ds)) - |D| \ge d(s)$. The infimum over $D$ gives $|ds| \ge d(s)$. For the other inequality, take $r \in \mathbb{F}$ with $r \ne 0$ and $\nu(r) > d(s)$, for example a power of an element of positive value, and take a real number $\kappa < \nu(r) - d(s)$. By Proposition 6.15.10, part 2, there is a derivation $D$ with $D(s) = r$ and $|D| \ge \kappa$. Since $r \ne 0$, $D \ne 0$. So $|ds| \le \nu(r) - |D| \le \nu(r) - \kappa$. Let $\kappa$ tend to $\nu(r) - d(s)$. Then $|ds| \le d(s)$.

(4) Let $A_1$ be the first infimum and $A_2$ the second. By Definition 6.19.2, $|\omega| \le \nu(D(\omega)) - |D|$, so $\nu(D(\omega)) - |\omega| \ge |D|$ for each $\omega \ne 0$; this also holds when $\nu(D(\omega)) = \infty$. So $A_1 \ge |D|$. For $h \notin \mathbb{F}^p$ the form $dh$ is not $0$ by (K3), and $|dh| = d(h)$ by part 3. So $A_2$ is an infimum over a part of the forms of $A_1$, and $A_2 \ge A_1$. For $h \notin \mathbb{F}^p$ we have $d(h) \ge \nu(h - 0^p) = \nu(h)$, so $\nu(D(h)) - d(h) \le \nu(D(h)) - \nu(h)$. For $h \in \mathbb{F}^p$ with $h \ne 0$ we have $D(h) = 0$, so $\nu(D(h)) - \nu(h) = \infty$. Since $N \ge 1$, some $h$ is not in $\mathbb{F}^p$. So $|D| = \inf_{h \notin \mathbb{F}^p}(\nu(D(h)) - \nu(h)) \ge A_2$. Together, $|D| \ge A_2 \ge A_1 \ge |D|$. $\square$

So the function $d$ is the composition of the map $d \colon \mathbb{F} \to \Omega_{\mathbb{F}}$ with a norm on the $\mathbb{F}$-space $\Omega_{\mathbb{F}}$. The norm depends only on the valued field $\mathbb{F}$.

**Lemma 6.19.4 (cosets).** Let $V$ be an $\mathbb{F}$-space with a map $|\cdot| \colon V \to \mathbb{R} \cup \{\infty\}$ that has the properties of parts 1 and 2 of Proposition 6.19.3. Let $v_1, \dots, v_r \in V \setminus \{0\}$ be such that the numbers $|v_i|$ lie in pairwise different cosets of $\Gamma$ in $\mathbb{R}$. Then $|\sum_if_iv_i| = \min_i(\nu(f_i) + |v_i|)$ for all $f_i \in \mathbb{F}$, and $v_1, \dots, v_r$ are linearly independent.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It is a classical fact on ultrametric norms, and we do not claim it as new. The use of $|-v| = |v|$ and the induction in the proof are new in this text and had no check by a second person.

Lean: `Singularity.norm_sum_smul_eq_sup'` and `Singularity.linearIndependent_of_norm_cosets` in `Singularity/Valuation/NormCosets.lean`. They are this lemma for a map `N` from a vector space over a field with a valuation to the linearly ordered group with zero of the valuation, with the structure `Singularity.ValuedNorm`. The notation there is multiplicative, so the minimum of this lemma is a largest value there, and the norm $\infty$ of the vector $0$ is the value $0$ there.

*Proof.* First, if $|u| < |u'|$, then $|u + u'| = |u|$. Indeed, $|u + u'| \ge \min(|u|, |u'|) = |u|$. Also $u = (u + u') + (-u')$ and $|-u'| = |u'|$, so $|u| \ge \min(|u + u'|, |u'|)$. Since $|u| < |u'|$, this minimum is $|u + u'|$, so $|u| \ge |u + u'|$.

If all $f_i$ are $0$, both sides are $\infty$. Otherwise we use induction on the number of the nonzero $f_i$. The numbers $\nu(f_i) + |v_i| = |f_iv_i|$ with $f_i \ne 0$ are real, and they lie in pairwise different cosets of $\Gamma$, because $\nu(f_i) \in \Gamma$. So they are pairwise different. Let $i_0$ be the index of the smallest one, and let $u'$ be the sum of the other terms. By induction $|u'|$ is the minimum of the other numbers, or $\infty$, so $|u'| > |f_{i_0}v_{i_0}|$. The first step gives $|\sum_if_iv_i| = |f_{i_0}v_{i_0}|$. If $\sum_if_iv_i = 0$ with some $f_i \ne 0$, then the left side is $\infty$ and the right side is real, which is false. So the $v_i$ are linearly independent. $\square$

**Theorem 6.19.5 (the cosets of the distances).** Put $\Delta(\mathbb{F}) = \{d(s) : s \in \mathbb{F} \setminus \mathbb{F}^p\}$.

1. The set $\{|\omega| : \omega \in \Omega_{\mathbb{F}}, \omega \ne 0\}$ lies in at most $N$ cosets of $\Gamma$ in $\mathbb{R}$. So $\Delta(\mathbb{F})$ lies in at most $N$ cosets of $\Gamma$.
2. If $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, then $\Delta(\mathbb{F})$ lies in at most $m + 1$ cosets of $\Gamma$.
3. Let $s_1, \dots, s_r \in \mathbb{F} \setminus \mathbb{F}^p$ be such that the numbers $d(s_i)$ lie in pairwise different cosets of $\Gamma$. Then $s_1, \dots, s_r$ are $p$-independent, and each $g \in \mathbb{F}$ with $dg = \sum_if_i\,ds_i$ has $d(g) = \min_i(\nu(f_i) + d(s_i))$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It has the dependences of Proposition 6.19.3. Statements of this kind are probably known, and we do not claim them as new. Part 1 for the distances is close to a result of Blaszczok and Kuhlmann (see Remark 6.19.7), which bounds the number of the classes of the distances modulo the value group with a proof without differentials. We did not find part 3 in the literature.

Lean, in part: `Singularity.card_le_finrank_of_norm_cosets` in `Singularity/Valuation/NormCosets.lean` proves the linear algebra of part 1. A finite family of nonzero vectors of a space of finite dimension whose norms lie in pairwise different cosets of the value group has at most as many members as the dimension. The norm of the differentials, the distances and parts 2 and 3 are not in Lean.

*Proof.* (1) Assume that there are $N + 1$ nonzero forms whose norms lie in pairwise different cosets. By Lemma 6.19.4 with $V = \Omega_{\mathbb{F}}$ and Proposition 6.19.3, parts 1 and 2, they are linearly independent. This is false, because $\dim\Omega_{\mathbb{F}} = N$ by (K1) and (K2). For $s \notin \mathbb{F}^p$ we have $ds \ne 0$ by (K3) and $d(s) = |ds|$ by Proposition 6.19.3, part 3.

(2) Such a field is complete of rank one, and $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$ (Definition 6.11.7). So $N = m + 1$ in part 1.

(3) The forms $ds_i$ are not $0$, and $|ds_i| = d(s_i)$. By Lemma 6.19.4 they are linearly independent, so the $s_i$ are $p$-independent by (K4). For $g$ with $dg = \sum_if_i\,ds_i$, Proposition 6.19.3, part 3, and Lemma 6.19.4 give $d(g) = |dg| = \min_i(\nu(f_i) + d(s_i))$. $\square$

**Lemma 6.19.6 (a space of dimension two).** Let $V$ be as in Lemma 6.19.4 with $\dim V = 2$ and a basis $e_1, e_2$. Put $\delta = \sup_{f \in \mathbb{F}}|e_1 + fe_2|$, an element of $\mathbb{R} \cup \{\infty\}$.

1. If the supremum is not attained, then $|v| \in |e_2| + \Gamma$ for each $v \ne 0$.
2. If the supremum is attained at $f_0$, put $e_1' = e_1 + f_0e_2$. Then $|ae_1' + be_2| = \min(\nu(a) + \delta, \nu(b) + |e_2|)$ for all $a, b \in \mathbb{F}$, and the set of the norms of the nonzero elements of $V$ is $(\delta + \Gamma) \cup (|e_2| + \Gamma)$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It is an elementary fact on ultrametric norms, and we do not claim it as new.

Lean: the file `Singularity/Valuation/NormDimensionTwo.lean`, in multiplicative notation. For part 1, `Singularity.exists_norm_smul_add_smul_eq_of_forall_exists_lt` shows that the norm of each combination $ae_1 + be_2$ with $a \ne 0$ or $b \ne 0$ is in the coset of the norm of $e_2$. For part 2, `Singularity.norm_smul_add_smul_eq_max` is the formula for $|ae_1' + be_2|$, and `Singularity.exists_norm_smul_add_smul_eq_of_forall_le` shows that the norm of each such combination is in the coset of the norm of $e_1'$ or of $e_2$. The file does not use the dimension of $V$ and does not need that $e_1, e_2$ is a basis. The number $\delta$ as a supremum is not in Lean; the two cases are stated as hypotheses on the norms on the line $e_1 + \mathbb{F}e_2$.

*Proof.* As in the proof of Lemma 6.19.4, $|u| < |u'|$ gives $|u + u'| = |u|$ and $|u - u'| = |u|$.

(1) Let $v \ne 0$. If $v = be_2$, then $|v| = \nu(b) + |e_2|$. Otherwise $v = a(e_1 + fe_2)$ with $a \ne 0$, and $|v| = \nu(a) + |e_1 + fe_2|$. The supremum is not attained, so there is $f'$ with $|e_1 + f'e_2| > |e_1 + fe_2|$; this holds also when $\delta = \infty$. Then $f' \ne f$, and $(e_1 + fe_2) - (e_1 + f'e_2) = (f - f')e_2$. By the first step, $|e_1 + fe_2| = |(f - f')e_2| = \nu(f - f') + |e_2|$. So $|v| \in |e_2| + \Gamma$.

(2) Here $\delta = |e_1'|$ is real. The ultrametric inequality gives $|ae_1' + be_2| \ge \min(\nu(a) + \delta, \nu(b) + |e_2|)$. Assume that the inequality is strict for some $a, b$. If $a = 0$ or $b = 0$, it is an equality, so $a, b \ne 0$. If the two numbers differ, the first step gives an equality, so $\nu(a) + \delta = \nu(b) + |e_2|$. Then $|e_1' + (b/a)e_2| = |ae_1' + be_2| - \nu(a) > \delta$. But $e_1' + (b/a)e_2 = e_1 + (f_0 + b/a)e_2$, and its norm is at most $\delta$. This is false. Each nonzero $v$ is $ae_1' + be_2$ with $(a, b) \ne (0, 0)$, so $|v|$ lies in $(\delta + \Gamma) \cup (|e_2| + \Gamma)$, and the elements $ae_1'$ and $be_2$ give all the numbers of this set. $\square$

**Remark 6.19.7 (the Kähler seminorm and the literature).** A norm of this kind on the differentials is in the literature. Temkin [arXiv:1410.3079, Section 4.1.1] (arXiv version) defines the Kähler seminorm. In the additive notation of this section it is
$$|\omega|_K = \sup\min_i\bigl(\nu(a_i) + \nu(h_i)\bigr),$$
where the supremum runs over all presentations $\omega = \sum_ia_i\,dh_i$ with $a_i, h_i \in \mathbb{F}$. By [arXiv:1410.3079, Lemma 4.1.3], $d$ is the universal non-expansive derivation for this seminorm.

1. $|\omega| \ge |\omega|_K$ for each $\omega \in \Omega_{\mathbb{F}}$.
2. For each derivation $D \ne 0$ we have $|D| = \inf_{\omega \ne 0}(\nu(D(\omega)) - |\omega|_K)$. So the norm of a derivation is the dual norm for $|\cdot|_K$, and $|\cdot|$ is the bidual of $|\cdot|_K$.

We do not say that the two norms are equal. We did not compare all of that paper with this section.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The proof of part 2 is new in this text and had no check by a second person. The literature below was compared with this section through the arXiv versions only.

This statement is not in Lean.

*Proof.* (1) Let $\omega = \sum_ia_i\,dh_i$ and $D \ne 0$. For each $i$ we have $\nu(D(h_i)) \ge \nu(h_i) + |D|$; this is clear for $h_i = 0$. So $\nu(D(\omega)) \ge \min_i(\nu(a_i) + \nu(h_i)) + |D|$, and $\nu(D(\omega)) - |D| \ge \min_i(\nu(a_i) + \nu(h_i))$. The infimum over $D$ gives $|\omega| \ge \min_i(\nu(a_i) + \nu(h_i))$. The supremum over the presentations gives the claim.

(2) Each $\omega$ has the presentation $\sum_i\partial_i(\omega)\,d\zeta_i$, so $|\omega|_K > -\infty$, and $|\omega|_K \le |\omega| < \infty$ for $\omega \ne 0$ by part 1. So $\nu(D(\omega)) - |\omega|_K \ge \nu(D(\omega)) - |\omega| \ge |D|$ by Proposition 6.19.3, part 4. For the other inequality let $h \notin \mathbb{F}^p$. The presentation $dh = 1 \cdot dh$ gives $|dh|_K \ge \nu(h)$. So $\nu(D(h)) - |dh|_K \le \nu(D(h)) - \nu(h)$. As in the proof of Proposition 6.19.3, part 4, the infimum of the right side over $h \notin \mathbb{F}^p$ is $|D|$. So the infimum over $\omega \ne 0$ is at most $|D|$. By Definition 6.19.2, $|\omega| = \inf_{D \ne 0}(\nu(D(\omega)) - |D|)$, and $|D|$ is the dual norm of $|\cdot|_K$; this is the bidual. $\square$

Other parts of this and the next subsection are also in the literature, for special cases. Proposition 6.19.3, part 3, is known for the $p$-degree one: Brezner and Temkin [arXiv:1709.10416, Theorem 3.1.4] prove $|dx| = \inf_c|x - c^p|$ in their multiplicative notation for a one-dimensional analytic field over an algebraically closed complete field, and [arXiv:1709.10416, Lemma 2.1.10] treats the field $k((t))$. For a general $p$-degree we did not find it. Blaszczok and Kuhlmann [arXiv:1705.09541, Proposition 20] show that the distances lie in at most $N$ classes modulo the value group, with a proof without differentials; this is close to Theorem 6.19.5, part 1. We did not find the $p$-independence of Theorem 6.19.5, part 3. Corollary 6.19.9, part 1, and Proposition 6.19.12, part 3, in the case where the distance is not attained follow from Kuhlmann and Rzepka [arXiv:1811.04396, Lemma 2.11, formula (9)] together with Blaszczok and Kuhlmann [arXiv:1705.09541, Corollary 17]. We did not find the attained case or the form with differentials. A separable analogue, in which the distance is multiplied by the different, is Cohen, Temkin and Trushin [arXiv:1408.2949, Theorem 2.4.4].

### The chain rule

**Proposition 6.19.8 (the chain rule).** Let $g, g', f \in \mathbb{F}$ with $dg' = f\,dg$. Then $d(g') = \nu(f) + d(g)$. In particular, let $g \notin \mathbb{F}^p$, and let $h = \sum_{i < p}q_ig^i$ with $q_i \in \mathbb{F}^p$. Then
$$d(h) = \nu\Bigl(\sum_{1 \le i < p}iq_ig^{i-1}\Bigr) + d(g).$$

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It has the dependences of Proposition 6.19.3. The form with differentials was not found in the literature; see Remark 6.19.7 for the known special cases of its consequences.

This statement is not in Lean.

*Proof.* By Proposition 6.19.3, parts 3 and 1, $d(g') = |dg'| = |f\,dg| = \nu(f) + |dg| = \nu(f) + d(g)$. For the second claim, (K2) gives $dq_i = 0$ and $dh = (\sum_iiq_ig^{i-1})\,dg$. $\square$

The proposition has no condition on the degree, and no condition that a distance is attained or not attained. Each element of $\mathbb{F}^p(g)$ has the form of $h$, so it gives the distance of each element that is $p$-dependent on $g$.

Now let $g \in \mathbb{F} \setminus \mathbb{F}^p$, let $\gamma = g^{1/p}$ in $\Omega$, and let $M_0 = \mathbb{F}(\gamma)$ with the unique extension of $\nu$ (P2). Put $\rho = \operatorname{dist}(\gamma, \mathbb{F}) = \sup_{b \in \mathbb{F}}\nu(\gamma - b)$. Since $g - b^p = (\gamma - b)^p$, we have $\rho = d(g)/p$, a real number by (D1). We have $M_0 \cong \mathbb{F}[Z]/(Z^p - g)$, and $1, \gamma, \dots, \gamma^{p-1}$ is a basis of $M_0$ over $\mathbb{F}$. Let $D_\gamma$ be the map $H(\gamma) \mapsto H'(\gamma)$ for $H \in \mathbb{F}[Z]$. It is well defined: if $H(\gamma) = H_2(\gamma)$, then $H - H_2 = (Z^p - g)Q$, and $(H - H_2)' = (Z^p - g)Q'$, because the derivative of $Z^p - g$ is $0$. So $D_\gamma$ is the $\mathbb{F}$-linear derivation of $M_0$ with $D_\gamma(\gamma) = 1$, and it is the only one.

**Corollary 6.19.9 (the distance to $\mathbb{F}$ in $\mathbb{F}(g^{1/p})$).**

1. For each $h \in M_0$ we have $\operatorname{dist}(h, \mathbb{F}) = \nu(D_\gamma(h)) + \rho$.
2. $\nu(D_\gamma(h)) \ge \nu(h) - \rho$ for each $h \in M_0$, and $|D_\gamma| = -\rho$, where $|D_\gamma| = \inf_{h \in M_0^\times}(\nu(D_\gamma(h)) - \nu(h))$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It has the dependences of Proposition 6.19.3. Part 1 in the case where $\rho$ is not attained follows from results of Kuhlmann and Rzepka and of Blaszczok and Kuhlmann (see Remark 6.19.7); we did not find the attained case.

This statement is not in Lean.

*Proof.* (1) Write $h = \sum_{i < p}c_i\gamma^i$ with $c_i \in \mathbb{F}$. Then $h^p = \sum_ic_i^pg^i \in \mathbb{F}$. For $b \in \mathbb{F}$ we have $\nu(h - b) = \nu(h^p - b^p)/p$, so $\operatorname{dist}(h, \mathbb{F}) = d(h^p)/p$. Proposition 6.19.8 with $q_i = c_i^p$ gives $d(h^p) = \nu(\sum_iic_i^pg^{i-1}) + d(g)$. Since $i^p = i$ in $\mathbb{F}_p$, we have $\sum_iic_i^pg^{i-1} = (\sum_iic_i\gamma^{i-1})^p = D_\gamma(h)^p$. So $d(h^p) = p\,\nu(D_\gamma(h)) + p\rho$. If $h \in \mathbb{F}$, both sides of part 1 are $\infty$.

(2) $\operatorname{dist}(h, \mathbb{F}) \ge \nu(h - 0) = \nu(h)$, and part 1 gives the inequality. So $|D_\gamma| \ge -\rho$. For $h = \gamma - b$ with $b \in \mathbb{F}$ we have $D_\gamma(h) = 1$ and $\nu(D_\gamma(h)) - \nu(h) = -\nu(\gamma - b)$. The infimum over $b$ is $-\rho$. So $|D_\gamma| \le -\rho$. $\square$

In the rest of this subsection we do not use that the $p$-degree of $\mathbb{F}$ is finite: $\mathbb{F}$ is a complete field of rank one and characteristic $p$, $g \notin \mathbb{F}^p$, and $\gamma$, $M_0$, $\rho$ and $D_\gamma$ are as above. We use this hypothesis.

- (I) The supremum $\rho = \operatorname{dist}(\gamma, \mathbb{F})$ is not attained: $\nu(\gamma - b) < \rho$ for each $b \in \mathbb{F}$. Equivalently, $d(g)$ is not attained.

**Remark 6.19.10 (when hypothesis (I) holds).**

1. If $\mathbb{F}$ is a rational complete field of the analytic regime and $g \notin \mathcal{S}(\mathbb{F})$, then (I) holds.
2. If $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ as in Section 6.16 and $g$ has a tie, then (I) holds.
3. If $\Gamma = p\Gamma$ and the residue field of $\mathbb{F}$ is perfect, then (I) holds.
4. In part 3 the perfect residue field is needed. Let $L = \mathbb{F}_p(u)((T^{\mathbb{Z}[1/p]}))$ be the field of the series in $T$ with coefficients in the rational function field $\mathbb{F}_p(u)$ and with well ordered support in $\mathbb{Z}[1/p]$, with the valuation by the least exponent. Then $\Gamma_L = \mathbb{Z}[1/p] = p\Gamma_L$, $u \notin L^p$, and $d_L(u) = 0$ is attained at $b = 0$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. Part 1 uses Lemma 6.11.12, part 4, and part 2 uses Proposition 6.16.18, part 4, with their status. Part 3 is a repair from that check: without a perfect residue field the claim is false, by part 4. The proofs of parts 3 and 4 are new in this text and had no check by a second person. Part 4 does not use that $L$ is complete.

This statement is not in Lean.

*Proof.* (1) Lemma 6.11.12, part 4. (2) Proposition 6.16.18, part 4. (3) (E4) with $L = \mathbb{F}$ and $s = g$.

(4) The value group of $L$ is $\mathbb{Z}[1/p]$, and $p\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. Let $b \in L$. If $\nu(b) \ge 0$, write $b = b_0 + b_+$, where $b_0 \in \mathbb{F}_p(u)$ is the coefficient of $T^0$ and $\nu(b_+) > 0$. Then $u - b^p = (u - b_0^p) - b_+^p$. The element $u$ is not a $p$-th power in $\mathbb{F}_p(u)$, so $u - b_0^p$ is a nonzero constant, with the value $0$, and $\nu(b_+^p) > 0$. So $\nu(u - b^p) = 0$. If $\nu(b) < 0$, then $\nu(b^p) = p\nu(b) < 0 = \nu(u)$, so $\nu(u - b^p) = p\nu(b) < 0$. So $u - b^p \ne 0$ for each $b$, $u \notin L^p$, and the supremum of the values is $0$, attained at $b = 0$. $\square$

**Lemma 6.19.11 (averaging over the conjugates).** Assume (I). Let $H \in \mathbb{F}[Z]$ with $1 \le \deg H < p$, and let $r \in \Omega$ be a root of $H$. Then $\nu(\gamma - r) < \rho$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It uses (F1) only.

This statement is not in Lean.

*Proof.* The minimal polynomial of $r$ over $\mathbb{F}$ divides $H$, so its degree $e$ satisfies $1 \le e < p$. Its derivative has the degree $e - 1$ with the coefficient $e \ne 0$ in the top degree, so it is not $0$, and the minimal polynomial is separable. Let $r_1, \dots, r_e$ be its roots. Each $r_i$ is $\sigma_i(r)$ for an automorphism $\sigma_i$ of $\Omega$ over $\mathbb{F}$. We have $\sigma_i(\gamma)^p = g$, and $\gamma$ is the only $p$-th root of $g$ in $\Omega$, so $\sigma_i(\gamma) = \gamma$. With $\nu \circ \sigma_i = \nu$ we get $\nu(\gamma - r_i) = \nu(\sigma_i(\gamma - r)) = \nu(\gamma - r)$. Put $b = (r_1 + \dots + r_e)/e$. It is $-1/e$ times the coefficient of $Z^{e-1}$ of the minimal polynomial, so $b \in \mathbb{F}$. Then $\gamma - b = e^{-1}\sum_i(\gamma - r_i)$, and $\nu(e^{-1}) = 0$, so $\nu(\gamma - b) \ge \nu(\gamma - r)$. By (I), $\nu(\gamma - b) < \rho$. $\square$

**Proposition 6.19.12 (the distance by the Hasse derivatives).** Assume (I). Let $H \in \mathbb{F}[Z]$ with $1 \le n = \deg H < p$, and put $h = H(\gamma)$.

1. $h \notin \mathbb{F}$, and $H'(\gamma) \ne 0$.
2. Let $\lambda$ be the largest of the numbers $\nu(\gamma - r)$ over the roots $r$ of $H$ in $\Omega$. Then $\lambda < \rho$ and $\nu(H'(\gamma)) \ge \nu(h) - \lambda$.
3. $\operatorname{dist}(h, \mathbb{F}) = \nu(H'(\gamma)) + \rho$, and the supremum is not attained.
4. $\nu(D_\gamma(h')) > \nu(h') - \rho$ for each $h' \in M_0^\times$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. Part 3 is known in the language of distances (see Remark 6.19.7). The proof of part 4 from part 2 is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) $h = H(\gamma)$ is a combination of $1, \gamma, \dots, \gamma^n$ with a nonzero coefficient at $\gamma^n$, and $1 \le n < p$, so $h \notin \mathbb{F}$ by the basis $1, \gamma, \dots, \gamma^{p-1}$. The polynomial $H'$ has the degree $n - 1 < p$ with the coefficient $n$ times the top coefficient of $H$, which is not $0$. So $H'(\gamma) \ne 0$ by the same basis.

(2) $\lambda < \rho$ by Lemma 6.19.11. Write $H = a\prod_j(Z - r_j)$. By part 1, $h \ne 0$, so $\gamma \ne r_j$ for each $j$, and $H'(\gamma)/H(\gamma) = \sum_j(\gamma - r_j)^{-1}$. Each term has the value $-\nu(\gamma - r_j) \ge -\lambda$. So $\nu(H'(\gamma)) - \nu(h) \ge -\lambda$.

(3) Define $H_j \in \mathbb{F}[Z]$ by $H(Z + Y) = \sum_{j = 0}^nH_j(Z)Y^j$ in $\mathbb{F}[Z, Y]$. Then $H_0 = H$, $H_1 = H'$, $H_j$ has the degree $n - j$ with the coefficient $\binom{n}{j}$ times the top coefficient of $H$, which is not $0$ because $n < p$. The derivative of $H(Z + Y)$ in $Z$ is its derivative in $Y$. Comparing the coefficients of $Y^{j-1}$ gives $H_{j-1}' = jH_j$ for $1 \le j \le n$. For $b \in \mathbb{F}$, put $Z = b$ and $Y = \gamma - b$:
$$H(\gamma) - H(b) = \sum_{j = 1}^nH_j(b)(\gamma - b)^j.$$
Let $\lambda^*$ be the largest of the numbers $\nu(\gamma - r)$ over the roots $r$ of all $H_j$ with $0 \le j < n$. There are finitely many such roots, so $\lambda^* < \rho$ by Lemma 6.19.11. Since $\rho$ is the supremum, there is $b \in \mathbb{F}$ with $\beta = \nu(\gamma - b) > \lambda^*$. For each such root $r$ we get $\nu(b - r) = \nu(\gamma - r)$, because $\nu(\gamma - b) > \nu(\gamma - r)$. So $\nu(H_j(b)) = \nu(H_j(\gamma))$ for $0 \le j < n$, by the product of the factors, and also for $j = n$, because $H_n$ is a nonzero constant. Put $h_j = \nu(H_j(\gamma))$; it is real by part 1 for $H_j$ when $j < n$. Part 2 for $H_{j-1}$, which has the degree $n - j + 1 \ge 1$, gives $\nu(H_{j-1}'(\gamma)) \ge h_{j-1} - \lambda^*$. Since $j < p$, $\nu(j) = 0$, so $h_j \ge h_{j-1} - \lambda^*$ for $1 \le j \le n$. So for $2 \le j \le n$
$$(h_j + j\beta) - (h_{j-1} + (j - 1)\beta) \ge \beta - \lambda^* > 0.$$
So the values $h_j + j\beta$ of the terms increase strictly with $j$, and $\nu(H(\gamma) - H(b)) = h_1 + \beta$. Since $H(b) \in \mathbb{F}$, $\operatorname{dist}(h, \mathbb{F}) \ge h_1 + \beta$. We can take $\beta$ as close to $\rho$ as we want, so $\operatorname{dist}(h, \mathbb{F}) \ge h_1 + \rho$. For the other inequality let $a \in \mathbb{F}$. The polynomial $H - a$ has the degree $n$ and the derivative $H'$. Part 2 for $H - a$ gives $h_1 \ge \nu(h - a) - \lambda_a$ with $\lambda_a < \rho$. So $\nu(h - a) \le h_1 + \lambda_a < h_1 + \rho$. So the distance is $h_1 + \rho$, and no $a$ attains it.

(4) If $h' \in \mathbb{F}^\times$, then $D_\gamma(h') = 0$, and the claim holds. Otherwise $h' = H(\gamma)$ with $1 \le \deg H < p$, and $D_\gamma(h') = H'(\gamma)$. Part 2 gives $\nu(H'(\gamma)) \ge \nu(h') - \lambda > \nu(h') - \rho$. $\square$

**Remark 6.19.13 (an immediate extension).** The hypothesis (I) holds if and only if the extension $M_0 | \mathbb{F}$ is immediate.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The proof below is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* First, an extension $L | K$ of valued fields is immediate if and only if each $h \in L^\times$ has some $a \in K$ with $\nu(h - a) > \nu(h)$. Indeed, if $L | K$ is immediate and $h \in L^\times$, take $c \in K$ with $\nu(c) = \nu(h)$, and $e \in K$ whose residue is the residue of $h/c$; then $a = ce$ works. Conversely, if such an $a$ exists for $h$, then $\nu(a) = \nu(h)$, so $\nu(h) \in \Gamma_K$, and for $\nu(h) = 0$ the residue of $h$ is the residue of $a$.

Assume (I), and let $h \in M_0^\times$. If $h \in \mathbb{F}$, take $a = h$. Otherwise $h = H(\gamma)$ with $1 \le \deg H < p$, and Proposition 6.19.12, parts 2 and 3, give $\operatorname{dist}(h, \mathbb{F}) = \nu(H'(\gamma)) + \rho \ge \nu(h) - \lambda + \rho > \nu(h)$. So some $a \in \mathbb{F}$ has $\nu(h - a) > \nu(h)$. Conversely, assume that $M_0 | \mathbb{F}$ is immediate and that $\nu(\gamma - b) = \rho$ for some $b \in \mathbb{F}$. Take $a \in \mathbb{F}$ with $\nu(\gamma - b - a) > \nu(\gamma - b) = \rho$. This contradicts the definition of $\rho$. $\square$

### The structure of a tie

In this subsection we use the setting of Section 6.16. $\mathbb{F}_0$ is a rational complete field of rational rank $m_0$ of the analytic regime with the value group $\Gamma_0$, $J$ is a finite set that is not empty, the weights $w$ are independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ (Definition 6.16.2). For $s = \sum_ag_ay^a$ the numbers $e_a(s)$, the set $A(s)$ and the ties are as in Section 6.16, $d_0$ is the distance in $\mathbb{F}_0$, and $D_0 = \{d_0(g) : g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p\}$.

**Proposition 6.19.14 (the structure of a tie).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and put $A_p = A(s) \cap p\mathbb{Z}^J$.

1. The numbers $d_0(g_a)$ with $a \in A_p$ are real, and they lie in pairwise different cosets of $\Gamma_0 \otimes \mathbb{Q}$ in $\mathbb{R}$.
2. The family $(g_a)_{a \in A_p}$ is $p$-independent in $\mathbb{F}_0$. So $|A_p| \le m_0 + 1$ and $|A(s)| \le m_0 + 2$.
3. Let $m_0 = 1$. A pure tie has exactly two terms $g_ay^a$ and $g_{a'}y^{a'}$, and $(g_a, g_{a'})$ is a $p$-basis of $\mathbb{F}_0$. A mixed tie has two or three terms.
4. $D_0$ lies in at most $m_0 + 1$ cosets of $\Gamma_0$. So the $\mathbb{Q}$-space spanned by $\Gamma_0$ and $D_0$ has a dimension at most $2m_0 + 1$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It has the dependences of Theorem 6.19.5, and it uses Remark 6.16.11, part 1, and Proposition 6.16.18, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) For $a \in A(s)$ we have $e_a(s) = d(s)$, a real number. For $a \in A_p$ this is $d_0(g_a) + a \cdot w$, so $d_0(g_a)$ is real. For $a \ne a'$ in $A_p$ we get $d_0(g_a) - d_0(g_{a'}) = (a' - a) \cdot w$, and this is not in $\Gamma_0 \otimes \mathbb{Q}$, because $a' - a \ne 0$ and $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$.

(2) By part 1 the $g_a$ with $a \in A_p$ are not in $\mathbb{F}_0^p$ (E1), and their distances lie in pairwise different cosets of $\Gamma_0$, because $\Gamma_0 \subseteq \Gamma_0 \otimes \mathbb{Q}$. Theorem 6.19.5, part 3, in $\mathbb{F}_0$ shows that they are $p$-independent. Since $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^{m_0+1}$, a $p$-independent family has at most $m_0 + 1$ members. By Remark 6.16.11, part 1, at most one index of $A(s)$ is outside $p\mathbb{Z}^J$. So $|A(s)| \le m_0 + 2$.

(3) For $m_0 = 1$ part 2 gives $|A_p| \le 2$ and $|A(s)| \le 3$. A pure tie has $A(s) = A_p$ with at least two elements, so exactly two, and $(g_a, g_{a'})$ is $p$-independent. Then $[\mathbb{F}_0^p(g_a, g_{a'}) : \mathbb{F}_0^p] = p^2 = [\mathbb{F}_0 : \mathbb{F}_0^p]$, so it is a $p$-basis. A mixed tie has one index outside $p\mathbb{Z}^J$ and at least one in $p\mathbb{Z}^J$ (Proposition 6.16.18, part 1), and at most two in $p\mathbb{Z}^J$.

(4) Theorem 6.19.5, part 2, in $\mathbb{F}_0$. Let $\delta_1, \dots, \delta_r$ with $r \le m_0 + 1$ be representatives of these cosets. Then the span is contained in $(\Gamma_0 \otimes \mathbb{Q}) + \sum_i\mathbb{Q}\delta_i$, and $\dim_{\mathbb{Q}}(\Gamma_0 \otimes \mathbb{Q}) = m_0$. $\square$

This bound has no hypothesis. Section 6.16 shows only that $A(s)$ is finite.

**Proposition 6.19.15 (the reduction of the exponent).** Let $J = \{1\}$.

1. Let $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$, $g' \in \mathbb{F}_0^\times$ and $n \in \mathbb{Z}$ with $p \nmid n$ and $d_0(g) = \nu(g') + nw$. Put $z = g'y^n$ and $w' = \nu(g') + nw$, and let $\mathbb{F}'$ be the closure of $\mathbb{F}_0(z)$ in $\mathbb{F}$. Then $w'$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, $\mathbb{F}'$ is the field $\mathbb{F}_0\langle z\rangle$ with the weight $w'$, $[\mathbb{F} : \mathbb{F}'] = |n|$, and $g + z \in \mathcal{S}(\mathbb{F}')$ implies $g + g'y^n \in \mathcal{S}(\mathbb{F})$.
2. In part 1 the element $g + z$ of $\mathbb{F}'$ has a mixed tie with the exponent one, and $g + z \notin \mathbb{F}'^p$. So Problem 6.16.16 for $(g, g', n)$ with the weight $w$ follows from Problem 6.16.16 for $(g, 1, 1)$ over the same base field $\mathbb{F}_0$ with the weight $w' = d_0(g)$.
3. Let $g, g' \in \mathbb{F}_0$, $e \ge 0$ and $n \in \mathbb{Z}$ with $p \nmid n$, and put $z = y^n$. If $g + g'z^{p^e} \in \mathcal{S}(\mathbb{F}_0\langle z\rangle)$ for the weight $nw$, then $g + g'y^{p^en} \in \mathcal{S}(\mathbb{F})$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It depends on Theorem 6.18.1, part 4, which depends on Proposition 6.17.8, Proposition 6.17.6 and Theorem 3.47.2, part 2. Here the value group is not finitely generated in general, and then this input is Theorem 3.47.2 in case (a), which has no literature support known to the project. It uses Proposition 6.16.4 and Lemma 6.16.7, with their status. The use of Theorem 6.18.1 and the check of its hypotheses below are new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) If $c \in \mathbb{Z}$ and $cw' \in \Gamma_0 \otimes \mathbb{Q}$, then $cnw \in \Gamma_0 \otimes \mathbb{Q}$, so $cn = 0$ and $c = 0$, since $n \ne 0$. For $c_i \in \mathbb{F}_0$, finitely many of them not $0$, we have $\sum_ic_iz^i = \sum_ic_ig'^iy^{ni}$. The exponents $ni$ are pairwise different, so by the definition of the valuation of $\mathbb{F}_0(y)$ (Lemma 6.16.1)
$$\nu\Bigl(\sum_ic_iz^i\Bigr) = \min_i\bigl(\nu(c_i) + i\nu(g') + inw\bigr) = \min_i\bigl(\nu(c_i) + iw'\bigr).$$
So $z$ is transcendental over $\mathbb{F}_0$, and the valuation of $\mathbb{F}$ on $\mathbb{F}_0(z)$ is the Gauss valuation of Lemma 6.16.1 with the weight $w'$. The closure $\mathbb{F}'$ of $\mathbb{F}_0(z)$ in the complete field $\mathbb{F}$ is complete, and $\mathbb{F}_0(z)$ is dense in it. So $\mathbb{F}'$ is the completion $\mathbb{F}_0\langle z\rangle$, and by Proposition 6.16.4, parts 1 to 3, it is a rational complete field of rational rank $m_0 + 1$ of the analytic regime, with the value group $\Gamma_0 \oplus \mathbb{Z}w'$. The same holds for $\mathbb{F}$, with the value group $\Gamma_0 \oplus \mathbb{Z}w$. If $n > 0$, then $y^n = z/g' \in \mathbb{F}'$. If $n < 0$, then $y^{|n|} = g'/z \in \mathbb{F}'$. So $y$ is a root of $Y^{|n|} - y^{|n|} \in \mathbb{F}'[Y]$, and $[\mathbb{F}'(y) : \mathbb{F}'] \le |n|$. By (F1) the field $\mathbb{F}'(y)$ is complete, so it is closed in $\mathbb{F}$. It contains $\mathbb{F}_0(y)$, which is dense in $\mathbb{F}$. So $\mathbb{F}'(y) = \mathbb{F}$ and $[\mathbb{F} : \mathbb{F}'] \le |n|$. We have $\Gamma_0 \oplus \mathbb{Z}w' = \Gamma_0 \oplus \mathbb{Z}nw$, and its index in $\Gamma_0 \oplus \mathbb{Z}w$ is $|n|$. By (F4), $[\mathbb{F} : \mathbb{F}'] \ge |n|$. So $[\mathbb{F} : \mathbb{F}'] = |n|$, and $p \nmid |n|$. So the hypotheses of Theorem 6.18.1 hold with $m = m_0 + 1$ and $d = |n|$, and $\mathbb{F}$ is of the analytic regime. Theorem 6.18.1, part 4, gives $\mathcal{S}(\mathbb{F}') \subseteq \mathcal{S}(\mathbb{F})$. The element $g + z$ of $\mathbb{F}'$ is the element $g + g'y^n$ of $\mathbb{F}$.

(2) In $\mathbb{F}' = \mathbb{F}_0\langle z\rangle$ the element $s' = g + z$ has the coefficients $g$ at $z^0$ and $1$ at $z^1$. So $e_0(s') = d_0(g)$, $e_1(s') = \nu(1) + w' = w'$, and $e_a(s') = \infty$ for the other $a$. Since $d_0(g) = w'$ and $1 \notin p\mathbb{Z}$, $s'$ has the mixed tie $A(s') = \{0, 1\}$. By Lemma 6.16.7, part 4, $s' \notin \mathbb{F}'^p$. The hypothesis $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$ of Problem 6.16.16 is on $\mathbb{F}_0$, which does not change. With part 1 this gives the claim.

(3) The proof of part 1 with $g' = 1$, so $z = y^n$ and the weight is $nw$, gives $[\mathbb{F} : \mathbb{F}_0\langle z\rangle] = |n|$ and $\mathcal{S}(\mathbb{F}_0\langle z\rangle) \subseteq \mathcal{S}(\mathbb{F})$. The element $g + g'z^{p^e}$ is $g + g'y^{p^en}$. $\square$

### The distances of the base field of Example 6.16.13

In this subsection $k$ is an algebraically closed field of characteristic $p$; in Example 6.16.13 it is the algebraic closure of $\mathbb{F}_p$, but everything below holds for each algebraically closed $k$. As in Section 6.10, $H = k((x^{\mathbb{Q}}))$, $M = k((x)) \subseteq H$, and $\omega(a) = \sum_{l \ge 1}a_lx^{-1/p^l}$ for a sequence $a$ in $k$. Let $c$ be a sequence in $k$ with (G) (Definition 6.10.9); one exists by Lemma 6.10.10, part 3. Let $t = \omega(c)$, $F = k(x, t) \subseteq H$, and let $\mathbb{F}_0$ be the closure of $F$ in $H$. We write $\Gamma_0$, $d_0$ and $D_0$ as in Section 6.16. We use these facts.

- By the first paragraph of the proof of Example 6.16.13, which uses only Theorem 6.10.15 and Lemma 3.45.5, part 2, and not the countability of $k$, the field $\mathbb{F}_0$ is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(t, x)$, the value group $\Gamma_0 = \mathbb{Z}[1/p]$ and the residue field $k$. By Lemma 6.10.2, part 1, $\Gamma_0 = p\Gamma_0$.
- By Theorem 6.10.15, part 3, and its proof, $x$ and $t$ are $p$-independent in $\mathbb{F}_0$ and $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2$, so $(t, x)$ is a $p$-basis of $\mathbb{F}_0$. The field $M(t)$ is dense in $\mathbb{F}_0$, and the derivations $D_t$ and $D_x$ of Lemma 6.10.14 extend to derivations $\bar D_t$ and $\bar D_x$ of $\mathbb{F}_0$ (Lemma 6.10.6).
- $\nu(x) = 1$, and $\nu(t) = -1/p$, because $c_1 \ne 0$ (Lemma 6.10.10, part 4) and $-1/p$ is the least exponent of $t$.
- By Theorem 6.10.15, part 4, $\operatorname{dist}(x^{1/p}, \mathbb{F}_0) = 2/p$ and $\operatorname{dist}(t^{1/p}, \mathbb{F}_0) = 0$: the suprema over $F$ have these values, and each $f \in \mathbb{F}_0$ satisfies the bounds. In the perfect field $H$ we have $\nu(s - b^p) = p\,\nu(s^{1/p} - b)$. So $d_0(x) = 2$ and $d_0(t) = 0$.

The derivations $\partial_t$ and $\partial_x$ of $\mathbb{F}_0$ are the derivations of (K1) for the $p$-basis $(t, x)$, and the norm on $\Omega_{\mathbb{F}_0}$ is the norm of Definition 6.19.2.

**Lemma 6.19.16 (the two derivations on the completion).**

1. $\nu(\bar D_th) \ge \nu(h)$ and $\nu(\bar D_xh) \ge \nu(h) - 2$ for each $h \in \mathbb{F}_0^\times$. So $|\bar D_t| \ge 0$ and $|\bar D_x| \ge -2$.
2. $\bar D_tt = 1$, $\bar D_tx = 0$, $\bar D_xt = 0$, $\bar D_xx = 1$, and $\bar D_t = 0$ on $M$.
3. Each derivation $D$ of $\mathbb{F}_0$ is $D = D(t)\bar D_t + D(x)\bar D_x$.
4. $\operatorname{Ker}\bar D_t = \mathbb{F}_0^p(x)$, $\operatorname{Ker}\bar D_x = \mathbb{F}_0^p(t)$, and $\operatorname{Ker}\bar D_t \cap \operatorname{Ker}\bar D_x = \mathbb{F}_0^p$.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.10.14, whose derivation $D_x$ rests on Lemma 6.10.4, part 4, which had no check by a second person, on Lemma 6.10.6 and on Theorem 6.10.15, with their status. The hypothesis (G) enters through Lemma 6.10.14 and Theorem 6.10.15.

This statement is not in Lean.

*Proof.* (1) Lemma 6.10.14 gives $\nu(D_th) > \nu(h)$ and $\nu(D_xh) > \nu(h) - 2$ on the dense subfield $M(t)^\times$. Lemma 6.10.6, part 1, with $N = \mathbb{F}_0$, $E = M(t)$ and $C = 0$, respectively $C = 2$, carries the bounds to $\mathbb{F}_0$.

(2) $\bar D_t$ and $\bar D_x$ extend $D_t$ and $D_x$. $D_t$ is $M$-linear with $D_tt = 1$, so $D_t(q) = qD_t(1) = 0$ for $q \in M$, and $D_tx = 0$. $D_x$ is the termwise derivative on $M$, so $D_xx = 1$, and $D_xt = 0$.

(3) Put $D' = D - D(t)\bar D_t - D(x)\bar D_x$. It is a derivation, and it is $0$ on $\mathbb{F}_0^p$, on $t$ and on $x$ by part 2. Since $(t, x)$ is a $p$-basis, $\mathbb{F}_0 = \mathbb{F}_0^p[t, x]$, and the product rule gives $D' = 0$.

(4) Each $g \in \mathbb{F}_0$ is $g = \sum_\beta a_\beta^pt^{\beta_0}x^{\beta_1}$ with unique $a_\beta \in \mathbb{F}_0$, where $0 \le \beta_0, \beta_1 < p$. The derivation $\bar D_t$ is $\mathbb{F}_0^p$-linear, so $\bar D_tg = \sum_{\beta_0 \ge 1}\beta_0a_\beta^pt^{\beta_0 - 1}x^{\beta_1}$. The monomials $t^{\beta_0 - 1}x^{\beta_1}$ with $\beta_0 \ge 1$ are pairwise different monomials of the basis, and $\beta_0 \ne 0$ in $\mathbb{F}_p$. So $\bar D_tg = 0$ if and only if $a_\beta = 0$ for each $\beta$ with $\beta_0 \ge 1$, that is, $g \in \mathbb{F}_0^p[x] = \mathbb{F}_0^p(x)$. In the same way $\operatorname{Ker}\bar D_x = \mathbb{F}_0^p(t)$. If both are $0$, then $a_\beta = 0$ for each $\beta \ne 0$, and $g = a_0^p$. $\square$

**Lemma 6.19.17 (the dual derivations).** $\partial_t = \bar D_t$ and $\partial_x = \bar D_x$. On $k(x, t)$ they are the partial derivatives $\partial/\partial t$ and $\partial/\partial x$.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the dependences of Lemma 6.19.16.

This statement is not in Lean.

*Proof.* $\partial_t$ is the derivation with $\partial_tt = 1$ and $\partial_tx = 0$. By Lemma 6.19.16, part 3, it is $1 \cdot \bar D_t + 0 \cdot \bar D_x = \bar D_t$. In the same way $\partial_x = \bar D_x$. On $k(x, t)$ both $\bar D_t$ and $\partial/\partial t$ are derivations that are $0$ on $k$ (by part 2 of Lemma 6.19.16, since $k \subseteq M$) and have the values $1$ at $t$ and $0$ at $x$. By the product rule they agree on $k[x, t]$, and by the rule $D(a/b) = (bD(a) - aD(b))/b^2$ they agree on $k(x, t)$. The same argument holds for $\bar D_x$, which is $0$ on $k$ because the termwise derivative of a constant is $0$. $\square$

**Theorem 6.19.18 (the distance of $t - c'/x$).**

1. For each $q \in \mathbb{F}_0^p(x)$, in particular for each $q \in M$, and for each $b \in \mathbb{F}_0$, we have $t + q - b^p \ne 0$ and $\nu(t + q - b^p) \le 0$. So $d_0(t + q) \le 0$.
2. For each $c' \in k$ we have $d_0(t - c'/x) = 0$, and the supremum is not attained in $\mathbb{F}_0$.
3. For each $\mu \in k$ and each $f \in \mathbb{F}_0$ we have $\nu(f - t^{1/p} + \mu x^{-1/p}) < 0$ in $H$.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the dependences of Lemma 6.19.16, and it uses Lemma 6.10.11, part 2, and Theorem 6.10.15, part 4. The hypothesis (G) enters through these statements. Theorem 6.10.15, part 4, states that the suprema are not attained in $F$. The proof that they are not attained in $\mathbb{F}_0$ uses (E4) in the place of Lemma 6.11.12, part 3, so it does not use (UP); this step is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) Put $h = t + q - b^p$. By Lemma 6.19.16, parts 2 and 4, and Lemma 6.10.6, part 2, $\bar D_th = 1 + 0 - 0 = 1$. So $h \ne 0$, and Lemma 6.19.16, part 1, gives $0 = \nu(\bar D_th) \ge \nu(h)$.

(2) The upper bound is part 1 with $q = -c'/x \in M$. For the lower bound, first $d_0(x^{-1}) \ge 0$. Lemma 6.10.11, part 2, with the sequence $b = (1, 0, 0, \dots)$, for which $\omega(b) = x^{-1/p}$, gives for each $n \ge 1$ an element $f_n \in k[x^{-1}, t] \subseteq F$ with $\nu(f_n - x^{-1/p}) \ge -1/p^{n+1}$. Then $\nu(x^{-1} - f_n^p) = p\,\nu(x^{-1/p} - f_n) \ge -1/p^n$, and $-1/p^n$ tends to $0$. Let $c' \ne 0$. Since $k$ is perfect, $-c' = \gamma^p$ with $\gamma \in k^\times$, and Lemma 6.16.17, part 2, gives $d_0(-c'/x) = d_0(x^{-1}) + p\nu(\gamma) = d_0(x^{-1}) \ge 0$. Since $d_0(t) = 0$, Lemma 6.16.17, part 1, gives $d_0(t - c'/x) \ge \min(d_0(t), d_0(-c'/x)) \ge 0$. For $c' = 0$ the claim is $d_0(t) = 0$. So $d_0(t - c'/x) = 0$. This is finite, so $t - c'/x \notin \mathbb{F}_0^p$ by (E1). The residue field $k$ is perfect and $\Gamma_0 = p\Gamma_0$, so by (E4) the supremum is not attained.

(3) Put $c' = \mu^p$. In $H$ we have $(f - t^{1/p} + \mu x^{-1/p})^p = f^p - t + c'/x = -(t - c'/x - f^p)$. By part 2 its value is less than $0$. $\square$

The method is the method of Theorem 6.10.15, part 4: there $h = f^p - t$ has $D_th = -1$, and here $h = f^p - t + c'/x$ has $\bar D_th = -1$. The term $c'/x$ lies in $M$, and $\bar D_t$ is $0$ on $M$.

**Theorem 6.19.19 (all distances of the base field).** For each $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$
$$d_0(g) = \min\bigl(\nu(\bar D_tg), \nu(\bar D_xg) + 2\bigr).$$
In particular, for $g \in k(x, t) \setminus \mathbb{F}_0^p$ we have $d_0(g) = \min(\nu(\partial g/\partial t), \nu(\partial g/\partial x) + 2)$.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the dependences of Lemma 6.19.16. The lower bound depends on Proposition 6.15.10, part 2, whose construction had no check by a second person; the derivation there is $r$ times the Hasse derivative along the almost orthogonal $p$-basis of Lemma 6.15.2 that belongs to its first member.

This statement is not in Lean.

*Proof.* Put $a = \bar D_tg$, $b = \bar D_xg$ and $\delta = \min(\nu(a), \nu(b) + 2)$. By Lemma 6.19.16, part 4, $(a, b) \ne (0, 0)$, so $\delta < \infty$.

The upper bound. Let $\beta \in \mathbb{F}_0$ and $h = g - \beta^p$. Then $h \ne 0$, $\bar D_th = a$ and $\bar D_xh = b$. Lemma 6.19.16, part 1, gives $\nu(a) \ge \nu(h)$ and $\nu(b) \ge \nu(h) - 2$, so $\nu(h) \le \delta$. The supremum over $\beta$ gives $d_0(g) \le \delta$.

The lower bound. By the facts above, $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2$, so Proposition 6.15.10 applies with $N = 2$. Take an integer $n > d_0(g)$ and $r = x^n$, so $\nu(r) = n > d_0(g)$. Let $\kappa$ be a real number with $\kappa < n - d_0(g)$. Proposition 6.15.10, part 2, gives a derivation $D$ of $\mathbb{F}_0$ with $D(g) = x^n$ and $|D| \ge \kappa$. Since $D(g) \ne 0$, $D \ne 0$, and $|D|$ is real (Lemma 6.19.1). By Lemma 6.19.16, part 3, $x^n = D(g) = D(t)a + D(x)b$. Proposition 6.15.10, part 1, for $s = t$ and for $s = x$ gives $\nu(D(t)) \ge d_0(t) + |D| = |D|$ and $\nu(D(x)) \ge d_0(x) + |D| = 2 + |D|$. So
$$n = \nu(x^n) \ge \min\bigl(|D| + \nu(a), |D| + 2 + \nu(b)\bigr) = |D| + \delta \ge \kappa + \delta.$$
This holds for each $\kappa < n - d_0(g)$, so $n \ge n - d_0(g) + \delta$, that is, $d_0(g) \ge \delta$.

The last claim follows from Lemma 6.19.17. $\square$

**Example 6.19.20 (some distances).**

1. $d_0(x) = \min(\infty, 0 + 2) = 2$, $d_0(t) = \min(0, \infty) = 0$, $d_0(x^{-1}) = \min(\infty, -2 + 2) = 0$, and $d_0(t - c'/x) = \min(0, \nu(c'x^{-2}) + 2) = 0$ for $c' \in k$.
2. Let $w_i = t^{p^i} - Q_i \in k[x^{-1}, t]$ be the elements of Lemma 6.10.11, part 1, and let $g = \sum_i\lambda_iw_i$ be a finite sum with $\lambda_i \in k$. Then $\bar D_tg = \lambda_0$ and $\bar D_xg = (\sum_{i \ge 1}\lambda_ic_i^{p^i})x^{-2}$. So $d_0(g) = \infty$ exactly when $g \in \mathbb{F}_0^p$, and $d_0(g) = 0$ otherwise.
3. For the key polynomials $\psi_j$ of Lemma 6.10.12 we have $d_0(\psi_j(t)) \in \{0, \infty\}$, while $\nu(\psi_j(t)) = -1/p^j$.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the dependences of Theorem 6.19.19. The formulas of part 2 are a repair from that check.

This statement is not in Lean.

*Proof.* (1) Theorem 6.19.19 with Lemma 6.19.16, part 2: $\bar D_x(x^{-1}) = -x^{-2}$ and $\bar D_t(x^{-1}) = 0$, and for $t - c'/x$ we get $\bar D_t = 1$ and $\bar D_x = c'x^{-2}$.

(2) We have $w_0 = t - Q_0 = t$. For $i \ge 1$ the element $t^{p^i}$ lies in $\mathbb{F}_0^p$, so both derivations are $0$ on it. The element $Q_i = \sum_{l = 1}^ic_l^{p^i}x^{-p^{i-l}}$ lies in $M$, so $\bar D_tQ_i = 0$. The termwise derivative of $x^{-p^{i-l}}$ is $-p^{i-l}x^{-p^{i-l}-1}$, which is $0$ for $l < i$ and $-x^{-2}$ for $l = i$. So $\bar D_xQ_i = -c_i^{p^i}x^{-2}$ and $\bar D_xw_i = c_i^{p^i}x^{-2}$ for $i \ge 1$, while $\bar D_tw_i = 0$ for $i \ge 1$, $\bar D_tw_0 = 1$ and $\bar D_xw_0 = 0$. This gives the two formulas. If both are $0$, then $g \in \mathbb{F}_0^p$ by Lemma 6.19.16, part 4, and $d_0(g) = \infty$. Otherwise Theorem 6.19.19 gives $d_0(g) = \min(\nu(\lambda_0), \nu(\sum_{i \ge 1}\lambda_ic_i^{p^i}) - 2 + 2)$, and each nonzero element of $k$ has the value $0$. So $d_0(g) = 0$.

(3) By Lemma 6.10.12, $\psi_j(t) = \sum_{i < j}\lambda^{(j)}_i(t^{p^i} - Q_i) = \sum_{i < j}\lambda^{(j)}_iw_i$, so part 2 applies. $\square$

**Corollary 6.19.21 (the set of the distances).**

1. $D_0 = \Gamma_0 = \mathbb{Z}[1/p]$. In particular $D_0 \subseteq \Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$.
2. No distance $d_0(g)$ with $g \notin \mathbb{F}_0^p$ is attained.
3. For each $f \in \mathbb{F}_0$ we have $\nu(f - x^{-1/p}) < 0$ in $H$.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the dependences of Theorem 6.19.19, so part 1 depends on Proposition 6.15.10, part 2. The proof of part 2 through (E4), and part 3 with its proof, are new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) By Theorem 6.19.19, $d_0(g)$ is $\nu(a)$ or $\nu(b) + 2$ for a nonzero $a$ or $b$ in $\mathbb{F}_0$, and $2 \in \Gamma_0$, so $d_0(g) \in \Gamma_0$. Conversely, let $\gamma \in \Gamma_0$. Since $\Gamma_0 = p\Gamma_0$, there is $e \in \mathbb{F}_0^\times$ with $p\nu(e) = \gamma$. Lemma 6.16.17, part 2, gives $d_0(e^pt) = d_0(t) + \gamma = \gamma$, and $e^pt \notin \mathbb{F}_0^p$ by (E1), because this distance is finite.

(2) (E4) in $\mathbb{F}_0$: the residue field $k$ is perfect and $\Gamma_0 = p\Gamma_0$.

(3) In $H$ we have $(f - x^{-1/p})^p = -(x^{-1} - f^p)$. By Example 6.19.20, part 1, $d_0(x^{-1}) = 0$, and by part 2 this supremum is not attained. So $\nu(x^{-1} - f^p) < 0$. $\square$

**Proposition 6.19.22 (orthogonality).**

1. $|\bar D_t| = 0$ and $|\bar D_x| = -2$.
2. $|a\,dt + b\,dx| = \min(\nu(a), \nu(b) + 2)$ for all $a, b \in \mathbb{F}_0$. So the basis $(dt, dx)$ of $\Omega_{\mathbb{F}_0}$ is orthogonal for the norm.
3. In the notation of Lemma 6.19.6 with $e_1 = dt$ and $e_2 = dx$, we have $\delta = \sup_{f \in \mathbb{F}_0}|dt + f\,dx| = 0$. It is attained at $f = 0$, and the set of the norms of the nonzero forms is $\Gamma_0$.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the dependences of Lemma 6.19.16 and of Proposition 6.19.3, so it depends on Proposition 6.15.10.

This statement is not in Lean.

*Proof.* (1) $|\bar D_t| \ge 0$ by Lemma 6.19.16, part 1. Since $d_0(t) = 0$, there are $\beta_n \in \mathbb{F}_0$ with $\nu(t - \beta_n^p) \to 0$. We have $\bar D_t(t - \beta_n^p) = 1$, so $\nu(\bar D_t(t - \beta_n^p)) - \nu(t - \beta_n^p) = -\nu(t - \beta_n^p) \to 0$, and $|\bar D_t| \le 0$. In the same way $|\bar D_x| \ge -2$, and elements $h_n = x - \beta_n^p$ with $\nu(h_n) \to d_0(x) = 2$ and $\bar D_xh_n = 1$ give $|\bar D_x| \le -2$.

(2) Let $\omega = a\,dt + b\,dx$. By Lemma 6.19.17, $\bar D_t(\omega) = a$ and $\bar D_x(\omega) = b$. By Definition 6.19.2 and part 1, $|\omega| \le \nu(a) - 0$ and $|\omega| \le \nu(b) + 2$. Conversely, $|dt| = d_0(t) = 0$ and $|dx| = d_0(x) = 2$ by Proposition 6.19.3, part 3, so Proposition 6.19.3, part 1, gives $|\omega| \ge \min(\nu(a), \nu(b) + 2)$.

(3) By part 2, $|dt + f\,dx| = \min(0, \nu(f) + 2) \le 0$, with equality for $f = 0$. Each nonzero norm is $\nu(a)$ or $\nu(b) + 2$ with $a \ne 0$ or $b \ne 0$, so it lies in $\Gamma_0$, and $\nu(a)$ runs over $\Gamma_0$. $\square$

**Example 6.19.23 (a check of the chain rule).**

1. For each integer $n$ with $p \nmid n$ we have $d_0(t^n) = -(n - 1)/p$. For $1 \le n < p$ this is the value of Remark 6.17.17, part 5.
2. $d_0(x^{-1}) = 0$.
3. Let $a, b$ be integers. If $p \nmid a$, then $d_0(t^ax^b) = b - (a - 1)/p$. If $p \mid a$ and $p \nmid b$, then $d_0(t^ax^b) = b + 1 - a/p$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It has the dependences of Proposition 6.19.22. The placement after Proposition 6.19.22 and the use of it for the monomials are new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) $d(t^n) = nt^{n-1}\,dt$, and Proposition 6.19.8 gives $d_0(t^n) = \nu(nt^{n-1}) + d_0(t) = -(n - 1)/p$, since $\nu(n) = 0$. Theorem 6.19.19 gives the same: $\bar D_t(t^n) = nt^{n-1}$ and $\bar D_x(t^n) = 0$.

(2) $d(x^{-1}) = -x^{-2}\,dx$, so $d_0(x^{-1}) = \nu(x^{-2}) + d_0(x) = -2 + 2 = 0$.

(3) $d(t^ax^b) = at^{a-1}x^b\,dt + bt^ax^{b-1}\,dx$. By Proposition 6.19.22, part 2, its norm is the minimum of $\nu(at^{a-1}x^b) = b - (a - 1)/p$, present when $p \nmid a$, and $\nu(bt^ax^{b-1}) + 2 = b + 1 - a/p$, present when $p \nmid b$. The second number minus the first is $1 - 1/p > 0$. So for $p \nmid a$ the norm is $b - (a - 1)/p$, and for $p \mid a$, $p \nmid b$ it is $b + 1 - a/p$. Proposition 6.19.3, part 3, gives the distance. $\square$

**Corollary 6.19.24 (no tie over this base).** Let $J$ be a finite set that is not empty, and let $w \in \mathbb{R}^J$ be independent modulo $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$: if $a \in \mathbb{Z}^J$ and $a \cdot w \in \mathbb{Q}$, then $a = 0$. Let $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ (Definition 6.16.2).

1. No element of $\mathbb{F} \setminus \mathbb{F}^p$ has a tie. This part does not use (UP).
2. Assume (UP) for $\mathbb{F}_0$. Then $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$.
3. $\mathbb{F}$ is a rational complete field of rational rank $1 + |J|$ of the analytic regime, and it is in the open class for each finite $J$, because $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = |J| < 1 + |J|$. Only $|J| \ge 2$ gives a rank $m \ge 3$ that the earlier results do not cover.
4. Assume (UP) for $\mathbb{F}_0$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $L$ be a field in the Setting with $d(L) = 2 + |J|$ whose completion is isomorphic as a valued field over $k$ to $\mathbb{F}(s^{1/p})$. Then HR($L$) holds.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Parts 2 and 4 are conditional on (UP) for $\mathbb{F}_0$. Part 1 depends on Corollary 6.19.21, so on Theorem 6.19.19 and Proposition 6.15.10, part 2, whose construction had no check by a second person, and on Remark 6.16.11, part 5. Part 2 depends on Theorem 6.16.10, which depends on Proposition 6.16.6, Corollary 6.15.5 and Proposition 6.11.11, part 3, with their status. (UP) for $\mathbb{F}_0$ is given by Remark 6.11.14, part 2, through Theorem 3.48.7, which depends on the results of Cossart and Piltant and of Cossart, Jannsen and Saito, through Proposition 3.50.7 and through Theorem 6.11.10, part 3. Remark 6.11.14 had no check by a second person, and whether its part 2 passes through Theorem 3.47.2 in case (a) for the value group $\mathbb{Z}[1/p]$ was not checked. The second route to (UP) for $\mathbb{F}_0$ is Corollary 6.13.10 under the readings (G1) to (G4), with the quoted theorem of Giraud. Part 3 uses Proposition 6.16.4, and part 4 uses Theorem 6.11.8, part 1.

This statement is not in Lean.

*Proof.* (1) By Corollary 6.19.21, part 1, $D_0 \subseteq \Gamma_0 \otimes \mathbb{Q}$. Remark 6.16.11, part 5, gives the claim.

(2) By part 1 each $s \in \mathbb{F} \setminus \mathbb{F}^p$ has no tie, and Theorem 6.16.10 gives $s \in \mathcal{S}(\mathbb{F})$.

(3) Proposition 6.16.4, parts 1, 3 and 5. Since $\Gamma_0 = p\Gamma_0$, $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 = 0$, so $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = |J| < 1 + |J|$. For $|J| = 1$ the rank is $2$.

(4) By part 2, $s \in \mathcal{S}(\mathbb{F})$, so $\mathbb{F}(s^{1/p})$ is a rational complete field of rational rank $m = 1 + |J|$, and $d(L) = m + 1$. As in the paragraph HR of the proof of Example 6.16.13, Theorem 6.11.8, part 1, gives HR($L$). $\square$

Consequence for the open problems. Over this base, Problem 6.16.15 asks for $g, g' \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) = d_0(g') + pw$. Both distances are rational by Corollary 6.19.21, and $w \notin \mathbb{Q}$, so there is no such pair. Problem 6.16.16 asks for $d_0(g) = \nu(g') + nw$ with $p \nmid n$, so $n \ne 0$, and there is no such triple for the same reason. So these two problems have no instance over this base. They stay open in general.

**Remark 6.19.25 (the questions of Sections 6.16 and 6.17 for this base).**

1. The text after Remark 6.16.11 names the question whether $D_0 \subseteq \Gamma_0 \otimes \mathbb{Q}$ holds for the base field of Example 6.16.13. It holds, for each algebraically closed $k$ and each $c$ with (G) (Corollary 6.19.21).
2. Remark 6.17.17, part 4, names the same question. So this base field gives no tie for any admissible weights (Corollary 6.19.24, part 1).
3. Under (UP) for $\mathbb{F}_0$, the conclusion of Example 6.16.13 holds for each family of weights independent modulo $\mathbb{Q}$, and not only outside the hyperplanes of Corollary 6.16.12. The countability of $k$, which Corollary 6.16.12 uses, is not needed for this base: the independence of $w$ modulo $\mathbb{Q}$ is a hypothesis of Corollary 6.19.24.

Status: a result of this project. It was derived two times inside the project, independently, and it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the dependences of Corollary 6.19.24, and part 3 is conditional on (UP) for $\mathbb{F}_0$.

This statement is not in Lean.

*Proof.* (1) is Corollary 6.19.21, part 1. (2) is Corollary 6.19.24, part 1. (3) Corollary 6.19.24, parts 2 to 4, with $|J| = m - 1$ for $m \ge 3$, give the claims of Example 6.16.13 for each $w$ independent modulo $\mathbb{Q}$, and the proof of Corollary 6.19.24 does not use the countability of $k$ or Corollary 6.16.12. $\square$

### An irrational distance in rational rank one

**Problem 6.19.26 (an irrational distance in the open class).** Is there a rational complete field $\mathbb{F}_0$ of rational rank one of the analytic regime with $\Gamma_0 = p\Gamma_0$ and an element $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) \notin \Gamma_0 \otimes \mathbb{Q}$?

Status: a positive answer is given in Section 6.20 (Theorem 6.20.15). That answer is a result of this project; it rests on one line by line check inside the project by a reader of the project who did not write it, and no outside expert has read it. Without the condition $\Gamma_0 = p\Gamma_0$ the answer is yes (Corollary 6.19.30).

The condition $\Gamma_0 = p\Gamma_0$ says that $\mathbb{F}_0$ is in the open class of Section 6.12, because $m_0 = 1$. By Proposition 6.16.4, part 5, the field $\mathbb{F}_0\langle y\rangle$ is in the open class if and only if $\mathbb{F}_0$ is in the open class. By Remark 6.16.11, part 5, and Proposition 6.16.19, part 2, there are a base field $\mathbb{F}_0$ of rational rank one of the open class, a finite set $J$, weights $w$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$ and an element of $\mathbb{F}_0\langle y\rangle$ with a tie if and only if Problem 6.19.26 has a positive answer. Indeed, if $D_0 \subseteq \Gamma_0 \otimes \mathbb{Q}$, then there is no tie, and if $d_0(g) \notin \Gamma_0 \otimes \mathbb{Q}$, then for $J = \{1\}$ and $w = d_0(g)$ the element $g + y$ has a mixed tie. The base field of Example 6.16.13 is in the open class, because its value group is $\mathbb{Z}[1/p]$, and it gives a negative answer for this one field (Corollary 6.19.21). After a multiplication of $\nu$ by a positive real number we can assume $\Gamma_0 \subseteq \mathbb{Q}$, and then $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$.

A tie over a base field that is not in the open class does not give an element that is not decided. If $\mathbb{F}_0$ is not in the open class, then $\mathcal{S}(\mathbb{F}_0\langle y\rangle) = \mathbb{F}_0\langle y\rangle \setminus \mathbb{F}_0\langle y\rangle^p$ by Proposition 6.12.1, part 2, with its status. Also, for $m_0 = 1$ and $|J| = 1$ we have $m = 2$, and Remark 6.11.14, part 2, gives (UP) for $m = 2$, with its status. So a tie over a base field of rational rank one gives an element that is not decided only when $\mathbb{F}_0$ is in the open class and $|J| \ge 2$.

**Lemma 6.19.27 (what an irrational distance needs).** Let $\mathbb{F}_0$ be a rational complete field of rational rank one of the analytic regime with $\Gamma_0 \subseteq \mathbb{Q}$, let $(T, X)$ be a $p$-basis of $\mathbb{F}_0$, and let $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) \notin \mathbb{Q}$.

1. $d_0(g)$ is not attained, and $\nu(g - b^p) \in p\Gamma_0$ for each $b \in \mathbb{F}_0$.
2. Put $\delta = \sup_{f \in \mathbb{F}_0}|dT + f\,dX|$. If $d_0(X) \in \mathbb{Q}$, then $\delta$ is attained and $\delta \notin \mathbb{Q}$, and $D_0 \subseteq (d_0(X) + \Gamma_0) \cup (\delta + \Gamma_0)$. This set is $\Gamma_0 \cup (\delta + \Gamma_0)$ when $d_0(X) \in \Gamma_0$, for example when $d_0(X)$ is attained.
3. If $D$ is a derivation of $\mathbb{F}_0$ with $D(X) = 0$ and $D(T) = 1$, then $\delta \le -|D|$ and $d_0(T) \le -|D|$.

Status: a result of this project; it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after one repair. No outside expert has read it, and it is not in a journal. Part 2 uses Proposition 6.19.3 and Lemma 6.19.6, and part 3 uses Proposition 6.15.10, part 1, with their status. The repair is in part 2: a rational number need not lie in $\Gamma_0$, so the set is $(d_0(X) + \Gamma_0) \cup (\delta + \Gamma_0)$ in general.

This statement is not in Lean.

*Proof.* (1) An attained distance lies in $\Gamma_0 \subseteq \mathbb{Q}$ by (E1). If $\nu(g - b^p) \notin p\Gamma_0$ for some $b$, then $d_0(g)$ is attained by (E2), which is false.

(2) The forms $dT, dX$ are a basis of $\Omega_{\mathbb{F}_0}$ by (K2), since $(T, X)$ is a $p$-basis. $X \notin \mathbb{F}_0^p$, so $|dX| = d_0(X)$ is real. By Proposition 6.19.3, part 3, $d_0(g) = |dg|$. If $\delta$ is not attained, then Lemma 6.19.6, part 1, with $e_1 = dT$ and $e_2 = dX$ gives $|dg| \in d_0(X) + \Gamma_0 \subseteq \mathbb{Q}$, which is false. So $\delta$ is attained, and by Lemma 6.19.6, part 2, the norms of the nonzero forms lie in $(\delta + \Gamma_0) \cup (d_0(X) + \Gamma_0)$. This gives the claim on $D_0$. Since $|dg| \notin \mathbb{Q}$, $|dg| \in \delta + \Gamma_0$, so $\delta \notin \mathbb{Q}$. If $d_0(X) \in \Gamma_0$, then $d_0(X) + \Gamma_0 = \Gamma_0$, and an attained $d_0(X)$ lies in $\Gamma_0$ by (E1).

(3) $D \ne 0$, so $|D|$ is real. For each $f$ we have $D(dT + f\,dX) = 1$, so $|dT + f\,dX| \le \nu(1) - |D| = -|D|$ by Definition 6.19.2. So $\delta \le -|D|$. Proposition 6.15.10, part 1, gives $0 = \nu(D(T)) \ge d_0(T) + |D|$. $\square$

Now let $\ell \ne p$ be a prime, let $R_\ell \subseteq H$ be the field of Example 6.6.12 and of Section 6.10 (the sums with exponents in $\mathbb{Z}[1/\ell]$ and with finitely many exponents below each bound), and let $\Omega_H$ be the algebraically closed field of Lemma 6.10.1, part 5, with $H \subseteq \Omega_H$. For a subfield $K$ of $\Omega_H$, $\tilde K$ is the algebraic closure of $K$ in $\Omega_H$. The field $R_\ell$ is complete with the value group $\mathbb{Z}[1/\ell]$ (Section 6.10).

**Proposition 6.19.28 (a family with exponents in $\mathbb{Z}[1/\ell]$).** Let $(r_i)_{i \ge 1}$ be a strictly increasing sequence in $\mathbb{Z}[1/\ell]$ with a real limit $\alpha$. Let $u = \sum_{i \ge 1}x^{r_i} \in H$, $F = k(x, u)$, and let $\mathbb{F}_0$ be the closure of $F$ in $H$, with $\Gamma_0 = \nu(\mathbb{F}_0^\times)$.

1. Each $\theta \in \Omega_H$ that is algebraic over $R_\ell$ has $\nu(u - \theta) < \alpha$. So $\operatorname{dist}(u, \widetilde{k(x)}) = \alpha$, and $u$ is transcendental over $k(x)$.
2. $F$ is in the Setting with $m = 1$, $1 \in \Gamma_F \subseteq \mathbb{Z}[1/\ell]$, $s = 1$ and $d = 2$. The field $\mathbb{F}_0$ is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(u, x)$, $\Gamma_0 = \Gamma_F$, and the residue field $k$.
3. Let $D_u$ be the $k(x)$-linear derivation of $F$ with $D_uu = 1$. It extends to a derivation $\bar D_u$ of $\mathbb{F}_0$ with $|\bar D_u| \ge -\alpha$ and $\bar D_ux = 0$. So $u \notin \mathbb{F}_0^p$ and $d_0(u) \le \alpha$.
4. $d_0(x) = 1$, attained at $b = 0$. If $r_1 \notin p\Gamma_0$, then $d_0(u) = r_1$, attained at $b = 0$. This holds for example when $r_1 = a/\ell^j$ with $p \nmid a$.
5. Put $\delta = \sup_{f \in \mathbb{F}_0}|du + f\,dx|$. Then $r_1 \le d_0(u) \le \delta \le \alpha$. If $\delta$ is not attained, then $D_0 \subseteq \Gamma_0$. If $\delta$ is attained, then $D_0 \subseteq \Gamma_0 \cup (\delta + \Gamma_0)$, so $D_0 \subseteq \mathbb{Q}$ when $\delta$ is rational.

Status: a result of this project; it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after one repair. No outside expert has read it, and it is not in a journal. It uses Lemma 6.10.23 (from Krasner's lemma), the steps of the proofs of Lemma 6.10.24 and Theorem 6.10.25 named in the proof, Lemma 6.10.7, Corollary 6.10.8, Lemma 6.10.6, Lemma 6.10.2, part 2, and Lemma 6.1.3, with their status, and Proposition 6.19.3 and Lemma 6.19.6. The repair is in part 4: the hypothesis $r_1 \notin p\Gamma_0$ is enough. The full transfer of the proof of Lemma 6.10.24 in part 1, the direct check of Definition 6.11.7 in part 2, and the claim $D_0 \subseteq \Gamma_0$ in part 5 are new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) We follow the proof of Lemma 6.10.24 with the limit $1$ replaced by $\alpha$. For $r \ge 1$ put $T_r = \sum_{i < r}x^{r_i}$, so $T_1 = 0$. Then $T_r \in R_\ell$, and $\gamma_r = \nu(u - T_r) = r_r$, the least exponent of $u - T_r = \sum_{i \ge r}x^{r_i}$. The numbers $\gamma_r$ increase strictly to $\alpha$, so $\gamma_r < \alpha$ for each $r$.

Step 1 (the first paragraph of that proof). No $w \in R_\ell$ has $\nu(u - w) \ge \alpha$. Otherwise all exponents of $u - w$ are at least $\alpha$, so $w$ has each term $x^{r_i}$ of $u$, since $r_i < \alpha$. Then $w$ has infinitely many exponents below the bound $\alpha$, which is false for an element of $R_\ell$.

Step 2 (the second paragraph). Let $g \in R_\ell[X]$ be nonzero, write $g = e\prod_j(X - \theta_j)$ in $\Omega_H$, and let $k_g$ be the number of the roots $\theta_j$ with $\nu(u - \theta_j) \ge \alpha$. For such a root, $\nu(T_r - \theta_j) = \gamma_r$, because $\nu(T_r - u) = \gamma_r < \alpha \le \nu(u - \theta_j)$. For a root with $\nu(u - \theta_j) < \alpha$ we have $\nu(T_r - \theta_j) = \nu(u - \theta_j)$ as soon as $\gamma_r > \nu(u - \theta_j)$. There are finitely many roots, so for all large $r$
$$\nu(g(T_r)) = \nu(e) + \sum_{\nu(u - \theta_j) < \alpha}\nu(u - \theta_j) + k_g\gamma_r.$$
If $k_g = 0$, this number does not depend on $r$ for large $r$, and we call it the eventual value of $g$. It is the value of the nonzero element $g(T_r)$ of $R_\ell$, so it lies in $\mathbb{Z}[1/\ell]$.

Step 3 (the third paragraph). Assume that some nonzero $g$ has $k_g > 0$. Take such a $g$ of least degree, and a root $\theta$ of $g$ with $\nu(u - \theta) \ge \alpha$. Let $E = R_\ell(\theta)$, so $[E : R_\ell] \le \deg g$. Each nonzero element of $E$ is $f(\theta)$ for a nonzero $f \in R_\ell[X]$ with $\deg f < [E : R_\ell] \le \deg g$. By the choice of $g$, $k_f = 0$. So each root $\beta$ of $f$ has $\nu(u - \beta) < \alpha \le \nu(u - \theta)$, and so $\nu(\theta - \beta) = \nu(u - \beta)$. So $\nu(f(\theta))$ is the eventual value of $f$, and it lies in $\mathbb{Z}[1/\ell]$. So $\Gamma_E = \mathbb{Z}[1/\ell]$, and Lemma 6.10.23 gives $E = R_\ell$. Then $\theta \in R_\ell$ and $\nu(u - \theta) \ge \alpha$, which is false by Step 1. So $k_g = 0$ for each nonzero $g$. Each $\theta$ algebraic over $R_\ell$ is a root of such a $g$, so $\nu(u - \theta) < \alpha$.

Step 4 (the last paragraph and the sentence after the proof). The elements of $\widetilde{k(x)}$ are algebraic over $k(x) \subseteq R_\ell$, so the distance is at most $\alpha$. Each $T_r$ is a sum of elements $x^{a/\ell^j}$, which are roots of $X^{\ell^j} - x^a$, so $T_r \in \widetilde{k(x)}$, and the distance is at least $\sup_r\gamma_r = \alpha$. If $u$ were algebraic over $k(x)$, then $\theta = u$ would give $\nu(u - \theta) = \infty$. Lemma 6.10.23 is used as it is; its statement does not involve the limit.

(2) We follow the proof of Theorem 6.10.25 with Lemma 6.10.24 replaced by part 1. By part 1, $u$ is transcendental over $k(x)$, so $\operatorname{trdeg}_kF = 2$, and the other conditions of the Setting hold as in the proof of Theorem 6.10.15, part 1. The elements $x$ and $u$ lie in the field of the series with exponents in $\mathbb{Z}[1/\ell]$, so $1 = \nu(x) \in \Gamma_F \subseteq \mathbb{Z}[1/\ell]$, and $s = 1$ by Lemma 6.10.2, part 2. By (F4), $\Gamma_0 = \Gamma_F$. Since $1/p \notin \mathbb{Z}[1/\ell]$, the element $x$ is not a $p$-th power in $\mathbb{F}_0$. By part 1 and Corollary 6.10.8 with $\Omega = \Omega_H$, $u \notin \mathbb{F}_0^p(x)$. So $x$ and $u$ are $p$-independent in $\mathbb{F}_0$, $d \ge 2$, and $d = 2$ by Lemma 6.1.3. Now we check Definition 6.11.7 with $m = 1$, $T = u$ and $X_1 = x$. The field $\mathbb{F}_0$ is complete, as a closed subfield of $H$. The valuation has rank one and is trivial on $k$. By (F4) the residue field of $\mathbb{F}_0$ is the residue field of $F$, which is $k$, because $k \subseteq F$ and the residue field of $H$ is $k$. The value group $\Gamma_0 = \Gamma_F$ has the rational rank one, since $1 \in \Gamma_F \subseteq \mathbb{Q}$. The elements $u, x$ are algebraically independent over $k$, $\nu(x) = 1 \ne 0$, and $k(u, x) = F$ is dense in $\mathbb{F}_0$. Finally $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2 = p^{m+1}$, so $\mathbb{F}_0$ is of the analytic regime, and $(u, x)$ is a $p$-basis of $\mathbb{F}_0$.

(3) By part 1, $\operatorname{dist}(u, \widetilde{k(x)}) = \alpha$ is finite. Lemma 6.10.7 with $\Omega = \Omega_H$ and $K = k(x)$ gives $\nu(D_uh) \ge \nu(h) - \alpha$ for each $h \in F^\times$. Lemma 6.10.6 with $N = \mathbb{F}_0$, $E = F$ and $C = \alpha$ gives the extension $\bar D_u$ with the same bound, so $|\bar D_u| \ge -\alpha$, and $\bar D_u$ is $0$ on $\mathbb{F}_0^p$. Since $D_u$ is $k(x)$-linear, $\bar D_ux = 0$. For $b \in \mathbb{F}_0$ we have $\bar D_u(u - b^p) = 1$, so $u - b^p \ne 0$ and $0 \ge \nu(u - b^p) - \alpha$. So $u \notin \mathbb{F}_0^p$ and $d_0(u) \le \alpha$.

(4) We have $\Gamma_0 \subseteq \mathbb{Z}[1/\ell]$. If $1 = pa/\ell^j$ with integers $a, j$, then $p$ divides $\ell^j$, which is false. So $\nu(x - 0^p) = 1 \notin p\Gamma_0$, and (E2) shows that $d_0(x)$ is attained at $0$, so $d_0(x) = 1$. The least exponent of $u$ is $r_1$, so $\nu(u) = r_1$. If $r_1 \notin p\Gamma_0$, (E2) gives $d_0(u) = r_1$, attained at $0$. If $r_1 = a/\ell^j$ with $p \nmid a$, then $r_1 \notin p\mathbb{Z}[1/\ell] \supseteq p\Gamma_0$ by the same argument.

(5) $d_0(u) \ge \nu(u) = r_1$. By Proposition 6.19.3, part 3, $d_0(u) = |du|$, which is the norm for $f = 0$, so $d_0(u) \le \delta$. For each $f$ we have $\bar D_u(du + f\,dx) = 1$, so $|du + f\,dx| \le 0 - |\bar D_u| \le \alpha$ by Definition 6.19.2 and part 3. So $\delta \le \alpha$. The forms $du, dx$ are a basis of $\Omega_{\mathbb{F}_0}$ by part 2, and $|dx| = d_0(x) = 1 \in \Gamma_0$. If $\delta$ is not attained, Lemma 6.19.6, part 1, gives $|\omega| \in 1 + \Gamma_0 = \Gamma_0$ for each $\omega \ne 0$, so $D_0 \subseteq \Gamma_0$ by Proposition 6.19.3, part 3. If $\delta$ is attained, Lemma 6.19.6, part 2, gives $D_0 \subseteq (\delta + \Gamma_0) \cup \Gamma_0$, and this lies in $\mathbb{Q}$ when $\delta \in \mathbb{Q}$, since $\Gamma_0 \subseteq \mathbb{Q}$. $\square$

So in this family an irrational distance needs a sequence $(r_i)$ for which $\delta = \sup_f|du + f\,dx|$ is attained and irrational. By Lemma 6.19.27, part 1, and part 4 above, it also needs some $g$ with all values $\nu(g - b^p)$ in $p\Gamma_0$; for $g = u$ this needs $r_1 \in p\Gamma_0$. The next proposition shows that such sequences exist. They are the sequences with each $r_i$ in $p\mathbb{Z}[1/\ell]$. For $r \in \mathbb{Q}$ the element $x^r$ is the element of $H$ with the one term $x^r$.

**Proposition 6.19.29 (the value group and the distance of $u$).** Let $(r_i)$, $\alpha$, $u$, $F$, $\mathbb{F}_0$, $\Gamma_0$ and $\delta$ be as in Proposition 6.19.28.

1. $x^r \in \mathbb{F}_0$ for each $r \in \mathbb{Z}[1/\ell]$, and $\Gamma_0 = \mathbb{Z}[1/\ell]$.
2. The group $\Gamma_0/p\Gamma_0$ has $p$ elements. So $\mathbb{F}_0$ is not in the open class, and $\mathbb{F}_0\langle y\rangle$ is not in the open class for each $J$ and each $w$.
3. $\nu(u - b^p) < \alpha$ for each $b \in \mathbb{F}_0$.
4. $\delta = \alpha$.
5. Assume that $r_i \notin p\mathbb{Z}[1/\ell]$ for some $i$, and let $i_0$ be the least such $i$. Then $d_0(u) = r_{i_0}$, and $d_0(u)$ is attained.
6. Assume that $r_i \in p\mathbb{Z}[1/\ell]$ for each $i$. Then $d_0(u) = \alpha$, and $d_0(u)$ is not attained. The supremum $\delta$ is attained at $f = 0$, and $|a\,du + b\,dx| = \min(\nu(a) + \alpha, \nu(b) + 1)$ for all $a, b \in \mathbb{F}_0$. So $d_0(g) = \min(\nu(\partial_ug) + \alpha, \nu(\partial_xg) + 1)$ for each $g \in \mathbb{F}_0$, where $\partial_u$ and $\partial_x$ are the derivations of (K1) for the $p$-basis $(u, x)$, and $D_0 \subseteq \Gamma_0 \cup (\alpha + \Gamma_0)$.

Status: a result of this project. The inclusion $x^{r_i} \in \mathbb{F}_0$ of part 1 and part 6 without the words "not attained" had one line by line check inside the project by a reader of the project who did not write them, and no false step was found after one repair. The repair is in part 1: the root of unity lies in $k$. The equality $\Gamma_0 = \mathbb{Z}[1/\ell]$, parts 2 to 5 and the words "not attained" of part 6 came from that check. The writer of the first derivation read them line by line and found no false step, and they had no other check. No outside expert has read the proposition, and it is not in a journal. It depends on Proposition 6.19.28 with its status. It uses (F5) of Section 6.1, the proof of Lemma 6.10.7, (E2), (K2), Proposition 6.19.3, part 3, and Lemma 6.19.6, part 2.

Lean, in part: `Singularity.valuation_eval_derivative_mul_lt_of_splits` in `Singularity/Valuation/DerivativeValueBound.lean` is the strict bound for a polynomial that the proof of part 3 uses, in multiplicative notation. Let $L$ be a field with a valuation $v$, let $u \in L$, let $g \ne 0$ be a product of a constant and of linear factors over $L$, and let $r$ be a value with $r < v(u - \theta)$ for each root $\theta$ of $g$. Then $v(g'(u)) \cdot r < v(g(u))$. A larger value $\nu$ of this text is a smaller value $v$ there, so this is the inequality $\nu(g'(u)) > \nu(g(u)) - \alpha$ of the proof. The field $\mathbb{F}_0$, the derivation $D_u$, the value group, the distances and the norm are not in Lean.

*Proof.* (1) First we show by induction on $i$ this claim: if $r_i = a/\ell^n$ with integers $a$ and $n \ge 0$ such that $n = 0$ or $\ell \nmid a$, then $x^{1/\ell^n} \in \mathbb{F}_0$ and $x^{r_i} \in \mathbb{F}_0$. Assume that $x^{r_j} \in \mathbb{F}_0$ for each $j < i$. Put $u_i = u - \sum_{j < i}x^{r_j} \in \mathbb{F}_0$. In $H$ we have $u_i = x^{r_i}\varepsilon$ with $\varepsilon = 1 + \sum_{j > i}x^{r_j - r_i}$, so $\nu(\varepsilon - 1) > 0$ and $u_i \ne 0$. The integers $a$ and $\ell^n$ are coprime, so there are integers $c, d$ with $ca + d\ell^n = 1$. Put $y_0 = u_i^cx^d \in \mathbb{F}_0$. In $H$ we have $y_0 = x^{cr_i + d}\varepsilon^c = x^{1/\ell^n}\varepsilon^c$, because $cr_i + d = (ca + d\ell^n)/\ell^n$. Put $\eta = x/y_0^{\ell^n} \in \mathbb{F}_0$. In $H$ we have $\eta = \varepsilon^{-c\ell^n}$, so $\nu(\eta - 1) > 0$. The field $\mathbb{F}_0$ is complete of rank one, so it is henselian by (F5). The residue of the polynomial $Z^{\ell^n} - \eta$ is $Z^{\ell^n} - 1$, and $1$ is a simple root of it, because $\ell^n \ne 0$ in $k$. So there is $z \in \mathbb{F}_0$ with $z^{\ell^n} = \eta$. Then $(y_0z)^{\ell^n} = x$. So $y_0z/x^{1/\ell^n}$ is a root of $Z^{\ell^n} - 1$ in $H$. The field $k$ is algebraically closed, so this polynomial is a product of linear factors over $k$, and each of its roots in $H$ lies in $k$. So $y_0z = \zeta x^{1/\ell^n}$ with $\zeta \in k^\times$. Since $k \subseteq \mathbb{F}_0$, we get $x^{1/\ell^n} = \zeta^{-1}y_0z \in \mathbb{F}_0$, and $x^{r_i} = (x^{1/\ell^n})^a \in \mathbb{F}_0$. This proves the claim.

Now let $N \ge 0$. The set $\ell^{-N}\mathbb{Z}$ has finitely many elements between $r_1$ and $\alpha$, and the $r_i$ are infinitely many numbers between $r_1$ and $\alpha$. So some $r_i$ is not in $\ell^{-N}\mathbb{Z}$. Write it as $a/\ell^n$ as in the claim. Then $n > N$, and by the claim $x^{1/\ell^n} \in \mathbb{F}_0$. So $x^{1/\ell^N} = (x^{1/\ell^n})^{\ell^{n-N}} \in \mathbb{F}_0$. Each $r \in \mathbb{Z}[1/\ell]$ is $a/\ell^N$ with integers $a$ and $N \ge 0$, so $x^r = (x^{1/\ell^N})^a \in \mathbb{F}_0$. Since $\nu(x^r) = r$, we get $\mathbb{Z}[1/\ell] \subseteq \Gamma_0$, and $\Gamma_0 \subseteq \mathbb{Z}[1/\ell]$ by Proposition 6.19.28, part 2.

(2) Let $r = a/\ell^n \in \mathbb{Z}[1/\ell]$. Take an integer $c$ with $c\ell^n \equiv 1$ modulo $p$. Then $r - ca = a(1 - c\ell^n)/\ell^n \in p\mathbb{Z}[1/\ell]$. So each class of $\Gamma_0/p\Gamma_0$ has an integer, and so it has one of the integers $0, \dots, p - 1$. If an integer $j$ is $pa/\ell^n$, then $p$ divides $j\ell^n$, so $p$ divides $j$. So the classes of $0, \dots, p - 1$ are pairwise different. So $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 = 1 = m_0$, and $\mathbb{F}_0$ is not in the open class. The claim on $\mathbb{F}_0\langle y\rangle$ is Proposition 6.16.4, part 5.

(3) Let $K = k(x)$, so $F = K(u)$, and $u$ is transcendental over $K$ by Proposition 6.19.28, part 1. We repeat the proof of Lemma 6.10.7 with a strict inequality. Let $g \in K[X]$ be nonconstant, and write $g = e\prod_j(X - \theta_j)$ in $\Omega_H$ with $e \in K^\times$ and $\theta_j \in \tilde K$. Then $g(u) \ne 0$ and $g'(u) = g(u)\sum_j(u - \theta_j)^{-1}$. By Proposition 6.19.28, part 1, each term of the sum has the value $-\nu(u - \theta_j) > -\alpha$. The sum is finite, so $\nu(g'(u)) > \nu(g(u)) - \alpha$. For a constant $g$ we have $g' = 0$. For $h = g_1(u)/g_2(u) \in F^\times$ we have $D_uh = h\,(g_1'(u)/g_1(u) - g_2'(u)/g_2(u))$, so $\nu(D_uh) > \nu(h) - \alpha$. Now let $b \in \mathbb{F}_0$. The field $F$ is dense in $\mathbb{F}_0$, so there is $b_1 \in F$ with $p\nu(b - b_1) > \alpha$. Put $h = u - b_1^p \in F$. Then $h \ne 0$, because $u \notin \mathbb{F}_0^p$ by Proposition 6.19.28, part 3, and $D_uh = 1$. So $0 > \nu(h) - \alpha$, which means $\nu(u - b_1^p) < \alpha$. We have $u - b^p = (u - b_1^p) - (b - b_1)^p$ and $\nu((b - b_1)^p) > \alpha$. So $\nu(u - b^p) = \nu(u - b_1^p) < \alpha$.

(4) By the proof of part 2, each $r \in \mathbb{Z}[1/\ell]$ is $r = j + pq$ with $j \in \{0, \dots, p - 1\}$ and $q \in \mathbb{Z}[1/\ell]$. Then $x^r = x^j(x^q)^p$ with $x^q \in \mathbb{F}_0$ by part 1. By (K2), $d$ is a derivation that is $0$ on $\mathbb{F}_0^p$, so $d(x^r) = c_r\,dx$ with $c_r = jx^{j-1}(x^q)^p \in \mathbb{F}_0$. For $N \ge 1$ put $u_N = u - \sum_{i < N}x^{r_i} \in \mathbb{F}_0$ and $f_N = -\sum_{i < N}c_{r_i}$. Then $du + f_N\,dx = d(u_N)$. By Proposition 6.19.3, part 3, $|d(u_N)| = d_0(u_N) \ge \nu(u_N) = r_N$. So $\delta \ge \sup_Nr_N = \alpha$, and $\delta \le \alpha$ by Proposition 6.19.28, part 5.

(5) For $i < i_0$ we have $r_i/p \in \mathbb{Z}[1/\ell]$. Put $b = \sum_{i < i_0}x^{r_i/p}$. By part 1, $b \in \mathbb{F}_0$. Then $b^p = \sum_{i < i_0}x^{r_i}$, so $\nu(u - b^p) = r_{i_0}$. This number is not in $p\mathbb{Z}[1/\ell] = p\Gamma_0$. By (E2), $d_0(u)$ is attained at $b$, so $d_0(u) = r_{i_0}$.

(6) For $N \ge 1$ put $V_N = \sum_{i < N}x^{r_i/p}$. By part 1, $V_N \in \mathbb{F}_0$. Then $V_N^p = \sum_{i < N}x^{r_i}$ and $\nu(u - V_N^p) = r_N$. So $d_0(u) \ge \sup_Nr_N = \alpha$. By part 3, $d_0(u) \le \alpha$, and no $b$ has $\nu(u - b^p) = \alpha$. So $d_0(u) = \alpha$, and it is not attained. By Proposition 6.19.3, part 3, $|du| = d_0(u) = \alpha$, and $\delta = \alpha$ by part 4. So $\delta$ is attained at $f = 0$. By Proposition 6.19.28, part 4, $|dx| = d_0(x) = 1$. Lemma 6.19.6, part 2, with $e_1 = du$, $e_2 = dx$ and $f_0 = 0$ gives the formula for $|a\,du + b\,dx|$. By (K2), $dg = \partial_ug\,du + \partial_xg\,dx$, and $|dg| = d_0(g)$. This gives the formula for $d_0(g)$. For $g \notin \mathbb{F}_0^p$ the number $d_0(g)$ is real, so it lies in $(\alpha + \Gamma_0) \cup (1 + \Gamma_0)$, and $1 + \Gamma_0 = \Gamma_0$. $\square$

**Corollary 6.19.30 (an irrational distance and a tie outside the open class).** Let $\alpha$ be a real number.

1. There is a strictly increasing sequence $(r_i)$ in $p\mathbb{Z}[1/\ell]$ with the limit $\alpha$. For each such sequence the field $\mathbb{F}_0$ of Proposition 6.19.28 has $d_0(u) = \alpha$, and $d_0(u)$ is not attained.
2. If $\alpha \notin \mathbb{Q}$, then $d_0(u) \notin \Gamma_0 \otimes \mathbb{Q}$. So the question of Problem 6.19.26 without the condition $\Gamma_0 = p\Gamma_0$ has the answer yes.
3. Let $\alpha \notin \mathbb{Q}$, $J = \{1\}$ and $w = \alpha$, and put $\mathbb{F} = \mathbb{F}_0\langle y\rangle$. Then $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, the element $u + y$ has a mixed tie, and $u + y \in \mathcal{S}(\mathbb{F})$.
4. $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$, and $\mathcal{S}(\mathbb{F}_0\langle y\rangle) = \mathbb{F}_0\langle y\rangle \setminus \mathbb{F}_0\langle y\rangle^p$ for each $J$ and each $w$. So over this base field each element of the form of Problem 6.16.15 or of Problem 6.16.16 lies in $\mathcal{S}(\mathbb{F}_0\langle y\rangle)$, and the tie of part 3 gives no new element of $\mathcal{S}$.

Status: a consequence of Proposition 6.19.29 with its status. Parts 1 to 3 had one line by line check inside the project by a reader of the project who did not write them, and no false step was found after one repair: part 3 now uses Proposition 6.11.11, part 4, directly. Part 4 came from that check, with the same status as parts 2 to 5 of Proposition 6.19.29. Part 4 uses Proposition 6.12.1, part 2, which depends on Theorem 5.1.1. Here the value group is not finitely generated, so Theorem 5.1.1 uses Theorem 3.47.2 in case (a), and this case has no literature support known to the project. Part 3 does not use these theorems. No outside expert has read the corollary, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The set $\mathbb{Z}[1/\ell]$ is dense in $\mathbb{R}$. Take $s_1 \in \mathbb{Z}[1/\ell]$ with $s_1 < \alpha/p$, and for $i \ge 1$ take $s_{i+1} \in \mathbb{Z}[1/\ell]$ with $\max(s_i, \alpha/p - 1/i) < s_{i+1} < \alpha/p$. Then $(s_i)$ is strictly increasing with the limit $\alpha/p$, and $r_i = ps_i$ is a sequence as in the claim. The rest is Proposition 6.19.29, part 6.

(2) By Proposition 6.19.29, part 1, $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$.

(3) If $c \in \mathbb{Z}$ and $c\alpha \in \mathbb{Q}$, then $c = 0$. So $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$. By part 1, $d_0(u) = \alpha = w$, so Proposition 6.16.19, part 2, with $g = u$ shows that $u + y$ has a mixed tie. By Proposition 6.16.4, parts 1 and 3, $\mathbb{F}$ is a rational complete field of rational rank $2$ of the analytic regime with the rational coordinate system $(u, x, y)$. The elements $u + y, x, y$ are algebraically independent over $k$, the field $k(u + y, x, y) = k(u, x, y)$ is dense in $\mathbb{F}$, and $\nu(x) = 1$ and $\nu(y) = \alpha$ are linearly independent over $\mathbb{Q}$. The other conditions of Definition 6.11.7 are conditions on $\mathbb{F}$ only. So $(u + y, x, y)$ is a rational coordinate system of $\mathbb{F}$, and $u + y \in \mathcal{S}(\mathbb{F})$ by Proposition 6.11.11, part 4.

(4) By Proposition 6.19.29, part 2, $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 = 1 = m_0$. By Proposition 6.16.4, part 5, the value group $\Gamma$ of $\mathbb{F}_0\langle y\rangle$ has $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 1 + |J| = m$. Proposition 6.12.1, part 2, gives the two equalities. $\square$

What the family shows. A distance to the $p$-th powers can be each real number, and a tie exists. In the family the partial sums of $u$ are $p$-th powers in $\mathbb{F}_0$, because $\mathbb{F}_0$ has each root $x^{1/\ell^n}$, and $u$ is not a $p$-th power. The roots $x^{1/\ell^n}$ come from (F5), and they give a value group that is not $p$-divisible. A base field of the open class of rational rank one has $\Gamma_0 = p\Gamma_0$, and $x^{1/p}$ is not in it when $x$ is an element of a $p$-basis. So this construction does not give a base field of the open class. The base field of Example 6.16.13 is in the open class, and each of its distances lies in the value group (Corollary 6.19.21). Section 6.20 gives base fields for Problem 6.19.26 (Theorem 6.20.15). There the element with the irrational distance is approximated by $p$-th powers of elements of a tower of $p$-power relations (Lemma 6.20.1), and not by roots of $x$.

### What this section does not prove

- It does not prove (UP) for any $m \ge 3$. Theorem 7.14.1 proves (UP) by another route, and so solves Problem 6.11.13.
- Problems 6.16.15 and 6.16.16 are open in general. The section shows only that they have no instance over one base field, the base field of Example 6.16.13. Proposition 6.19.15 reduces Problem 6.16.16 to the exponent one; it does not solve it.
- This section gives no base field for Problem 6.19.26. Section 6.20 gives such base fields (Theorem 6.20.15, with its status), and over them a mixed tie of an element of $\mathcal{S}$ (Proposition 6.20.17). The ties of Corollary 6.19.30 are over base fields that are not in the open class. There $\mathcal{S}$ is known, so these ties decide no new element. For the family of Proposition 6.19.28 it is not known whether $\delta$ is attained when some $r_i$ is not in $p\mathbb{Z}[1/\ell]$.
- The section names no element of a general field that it newly decides. The fields with spectator coordinates are special fields, and they are a thin part of the open class; for example, a field of rational rank $3$ with a $p$-divisible value group has no spectator coordinate.
- Corollary 6.19.24, parts 2 and 4, are conditional on (UP) for $\mathbb{F}_0$, with the caveats of its status line.
- It does not show that the norm of Definition 6.19.2 is equal to the Kähler seminorm of Temkin. It shows only that it is at least that seminorm and that it is its bidual (Remark 6.19.7).
- It does not compute $d_0(g)$ for the elements of a general base field, and it does not give an orthogonal $p$-basis of a general base field.

### Status

- Lemma 6.19.1 is a result of this project with one line by line check inside the project and no false step after the repairs. It depends on Lemma 6.11.4. The step with the prime field is new in this text and had no check by a second person.
- Definition 6.19.2 is a definition.
- Proposition 6.19.3 has the same status. It depends on Proposition 6.15.10, which depends on Lemmas 6.15.2 and 6.11.3. Part 3 is known for the $p$-degree one (Brezner and Temkin). The chain of inequalities in part 4 is new in this text and had no check by a second person.
- Lemma 6.19.4 has the same status. It is classical. Its detailed proof is new in this text and had no check by a second person.
- Theorem 6.19.5 has the same status. Part 1 for the distances is close to Proposition 20 of Blaszczok and Kuhlmann. Part 3 was not found in the literature.
- Lemma 6.19.6 has the same status.
- Remark 6.19.7 has the same status. The proof of part 2 is new in this text and had no check by a second person. It does not claim the equality of the two norms.
- Proposition 6.19.8 and Corollary 6.19.9 have the same status. Corollary 6.19.9, part 1, is known in the case where the distance is not attained (Kuhlmann and Rzepka, with Blaszczok and Kuhlmann).
- Remark 6.19.10 has the same status. The proofs of parts 3 and 4 are new in this text and had no check by a second person.
- Lemma 6.19.11 has the same status.
- Proposition 6.19.12 has the same status. Part 3 is known in the case where the distance is not attained. The proof of part 4 is new in this text and had no check by a second person.
- Remark 6.19.13 has the same status. Its proof is new in this text and had no check by a second person.
- Proposition 6.19.14 has the same status, with the dependences of Theorem 6.19.5.
- Proposition 6.19.15 has the same status. It depends on Theorem 6.18.1, part 4, so on Proposition 6.17.8, Proposition 6.17.6 and Theorem 3.47.2, part 2; case (a) of that theorem has no literature support when the value group is not finitely generated. The use of Theorem 6.18.1 is new in this text and had no check by a second person.
- Lemmas 6.19.16 and 6.19.17, Theorems 6.19.18 and 6.19.19, Example 6.19.20, Corollary 6.19.21 and Proposition 6.19.22 are results of this project that were derived two times inside the project, independently, with one line by line check inside the project and no false step. They depend on Lemma 6.10.14 (and through it on Lemma 6.10.4, part 4, which had no check by a second person), Lemma 6.10.6 and Theorem 6.10.15. Theorem 6.19.19, Corollary 6.19.21 and Proposition 6.19.22 depend on Proposition 6.15.10, whose construction had no check by a second person. The step of Theorem 6.19.18, part 2, through (E4), and Corollary 6.19.21, parts 2 and 3, are new in this text and had no check by a second person.
- Example 6.19.23 is a result of this project with one line by line check inside the project and no false step after the repairs. Its placement after Proposition 6.19.22 and the proof of part 3 through it are new in this text and had no check by a second person.
- Corollary 6.19.24 and Remark 6.19.25 have the status of Lemma 6.19.16 with the dependences of Theorem 6.19.19. Parts 2 and 4 of Corollary 6.19.24 and part 3 of Remark 6.19.25 are conditional on (UP) for $\mathbb{F}_0$, through Remark 6.11.14, part 2, or Corollary 6.13.10, with the caveats of the status line of Corollary 6.19.24.
- Problem 6.19.26 has a positive answer by Theorem 6.20.15, a result of this project with one line by line check inside the project and no outside reader. The same question without the condition $\Gamma_0 = p\Gamma_0$ has the answer yes (Corollary 6.19.30).
- Lemma 6.19.27 and Proposition 6.19.28 are results of this project with one line by line check inside the project and no false step after one repair. The full transfer in Proposition 6.19.28, part 1, the direct check of Definition 6.11.7 in its part 2, and the claim $D_0 \subseteq \Gamma_0$ in its part 5 are new in this text and had no check by a second person.
- Proposition 6.19.29 and Corollary 6.19.30 are results of this project. The inclusion $x^{r_i} \in \mathbb{F}_0$, part 6 of the proposition without the words "not attained", and parts 1 to 3 of the corollary had one line by line check inside the project, and no false step was found after the repairs. The other parts came from that check; the writer of the first derivation read them line by line and found no false step, and they had no other check. They depend on Proposition 6.19.28. Corollary 6.19.30, part 4, depends on Proposition 6.12.1, part 2, so on Theorem 5.1.1 and on Theorem 3.47.2 in case (a).
- Facts (K1) to (K4) and (E4) of the setting are elementary. Their proofs are new in this text and had no check by a second person.
- This section does not solve Problem 6.11.13. Theorem 7.14.1 solves Problem 6.11.13 by another route.
- Lemma 6.19.4, the linear algebra of Theorem 6.19.5, part 1, and Lemma 6.19.6 are in Lean in an abstract form, for an ultrametric norm on a vector space over a field with a valuation, in `Singularity/Valuation/NormCosets.lean` and `Singularity/Valuation/NormDimensionTwo.lean` (the declarations named there). The norm of the differentials of a complete field, the equality $|ds| = d(s)$, the fields of the examples and each statement on distances are not in Lean. The strict bound for a polynomial in the proof of Proposition 6.19.29, part 3, is in Lean, in `Singularity/Valuation/DerivativeValueBound.lean` (the declaration named there). The map has no nodes for these statements yet.

### Notes and references

The idea of the section is that the distance to the $p$-th powers is a norm in disguise. Once $d(s) = |ds|$ is known, the ultrametric inequality on a space of dimension $N$ bounds the cosets of the distances, and the rule $|f\omega| = \nu(f) + |\omega|$ is a chain rule. For the base field of Example 6.16.13 the two derivations of Section 6.10 are the dual basis of $(dt, dx)$, and their bounds make this basis orthogonal. This computes all distances of that base field. The theorem and lemma numbers of the papers below are those of their arXiv versions, and we compared them only through these versions. We did not compare all of the paper of Temkin with this section, and we do not know whether the norm of Definition 6.19.2 is equal to his Kähler seminorm. We did not compare Remark 6.19.13 and Proposition 6.19.12 with the pseudo Cauchy sequences of Kaplansky; this comparison was not done. The completeness of the field of Remark 6.19.10, part 4, is not used.

- M. Temkin, arXiv:1410.3079. Used: Section 4.1.1 (the Kähler seminorm) and Lemma 4.1.3, in Remark 6.19.7.
- U. Brezner and M. Temkin, arXiv:1709.10416. Used: Theorem 3.1.4 and Lemma 2.1.10, for the case of the $p$-degree one of Proposition 6.19.3, part 3.
- A. Blaszczok and F.-V. Kuhlmann, arXiv:1705.09541. Used: Proposition 20, close to Theorem 6.19.5, part 1, and Corollary 17.
- F.-V. Kuhlmann and A. Rzepka, arXiv:1811.04396. Used: Lemma 2.11, formula (9), for Corollary 6.19.9, part 1, and Proposition 6.19.12, part 3, in the case where the distance is not attained.
- A. Cohen, M. Temkin and D. Trushin, arXiv:1408.2949. Used: Theorem 2.4.4, a separable analogue of Corollary 6.19.9.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the unique extension of the valuation and the fundamental inequality, through (F1) and (F4), and the fact that a complete field of rank one is henselian, through (F5).
