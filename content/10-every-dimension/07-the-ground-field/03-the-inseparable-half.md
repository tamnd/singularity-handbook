---
title: "The inseparable half"
nodes: [SG00000038, SG0000000N]
sources: [KN82, Mat, Stacks, KK05, Cut20, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The inseparable half

This section studies the inseparable descent $\mathrm{D}^{\mathrm{ins}}_m(p)$ of Definition 7.1.5, part 2, in every dimension. The main result is Theorem 7.3.4. At each uniformizing model $A'$ over $k' = k(a^{1/p})$, the ring of constants $A' \cap F$ is a uniformizing model over $k$ if and only if the saturated derivation of $\partial/\partial\alpha$ does not vanish at the center. One direction is elementary. The other direction uses the theorem of Kimura-Niitsuma on $p$-bases [KN82]. So, model by model, the inseparable half is a statement about one foliation of rank one. The theorem is the same as Volume 9, Proposition 14.12.5, in its form after tamnd/singularity-handbook#1297; we give the proof here in the language of the saturated derivation, and we derive its consequences in every dimension. For valuations whose residue field is separable over $k$, every inseparable step is inert, regular is the same as smooth on every model, and the inseparable half is local uniformization that is equivariant for the infinitesimal group $\alpha_p$ (Lemma 7.3.7 and Theorem 7.3.8). A coordinate criterion follows (Proposition 7.3.10). Volume 9 proves the same results in Lemma 14.10.22, Theorem 14.12.14, Proposition 14.12.15 and Example 14.12.16. We did not run Lean for this section.

### Setting

In this section $k$ is a field of characteristic $p$, $a \in k \setminus k^p$, $k' = k(\alpha)$ with $\alpha^p = a$, $F/k$ is a function field of transcendence degree $m$, $F' = F[k']$, $\nu$ is a valuation of $F/k$, and $\nu'$ is the only extension of $\nu$ to $F'$. As in Section 7.1 we assume $a \notin F^p$, so $[F' : F] = p$. Let $D'$ be the $F$-derivation of $F'$ with $D'(\alpha) = 1$. Then $D'^p = 0$ and $\ker D' = F$ (Section 7.1). Each $F$-derivation of $F'$ is $gD'$ for a unique $g \in F'$, namely $g = \delta(\alpha)$, because $F' = F(\alpha)$. Since $F'^p = F^p(a) \subseteq F$, every $p$-th power of an element of $F'$ lies in $F$.

### The ring of constants

**Lemma 7.3.1 (the ring of constants of a model).** Let $A'$ be a uniformizing model over $k'$ for a finite set $Z \subseteq \mathcal{O}_\nu$. Put $A = A' \cap F$, $\mathfrak{q}' = \mathfrak{m}_{\nu'} \cap A'$, $\mathfrak{q} = \mathfrak{q}' \cap A$, $R' = A'_{\mathfrak{q}'}$ and $R_0 = A_{\mathfrak{q}}$.

1. $A$ is a finitely generated $k$-algebra with $\operatorname{Frac} A = F$ and $Z \subseteq A \subseteq \mathcal{O}_\nu$. Its center is $\mathfrak{q}$.
2. $\mathfrak{q}'$ is the only prime ideal of $A'$ over $\mathfrak{q}$, $R' = A' \otimes_A R_0$, and $R'$ is a finite $R_0$-module.
3. $R'^p \subseteq R_0$ and $R' \cap F = R_0$.
4. $R' \otimes_{R_0} F = F'$, so if $R'$ is a free $R_0$-module, then its rank is $p$.

So $A$ is a uniformizing model over $k$ for $Z$ if and only if $R_0$ is regular.

Status: proved here, elementary. Parts 1 to 3 are in Volume 9, Lemma 14.10.9, and part 4 is in the proof of Volume 9, Proposition 14.12.5.

Lean: not in Lean in this form.

*Proof.* 1. Write $A' = k'[b_1, \dots, b_t]$. Each $b_i^p$ lies in $F \cap A' = A$. Put $P = k[a, b_1^p, \dots, b_t^p]$. The ring $A'$ is generated over $P$ by $\alpha, b_1, \dots, b_t$, which are integral over $P$, so $A'$ is a finite $P$-module. Since $P \subseteq A \subseteq A'$ and $P$ is noetherian, $A$ is a finite $P$-module, so it is a finitely generated $k$-algebra. For $f \in F$ write $f = g/h$ with $g, h \in A'$. Then $f = gh^{p-1}/h^p$, with $h^p \in A$ and $gh^{p-1} = fh^p \in F \cap A' = A$. So $\operatorname{Frac} A = F$. Also $Z \subseteq F \cap A' = A$ and $A \subseteq \mathcal{O}_{\nu'} \cap F = \mathcal{O}_\nu$.

2. Since $A'^p \subseteq A$, a prime $P'$ of $A'$ is determined by $P' \cap A$: $P' = \{b \in A' : b^p \in P' \cap A\}$. So $\operatorname{Spec} A' \to \operatorname{Spec} A$ is injective, and it is surjective because $A'$ is integral over $A$. Let $T = A \setminus \mathfrak{q}$. The primes of $T^{-1}A'$ are the primes $P'$ with $P' \cap A \subseteq \mathfrak{q}$, that is, $P' \subseteq \mathfrak{q}'$. For $s \in A' \setminus \mathfrak{q}'$ we have $s^p \in T$, so $s$ is a unit in $T^{-1}A'$. So $T^{-1}A' = A'_{\mathfrak{q}'} = R'$, and $T^{-1}A' = A' \otimes_A R_0$ is finite over $R_0$.

3. For $y \in R'$, $y^p \in F$, and $y^p = b^p/s^p$ with $b \in A'$, $s \in A' \setminus \mathfrak{q}'$, $b^p \in A$, $s^p \in T$. So $y^p \in R_0$. If $y = b/s \in F$, then $y = bs^{p-1}/s^p$ with $bs^{p-1} = ys^p \in F \cap A' = A$, so $y \in R_0$.

4. Let $S = R_0 \setminus \{0\}$. Then $S^{-1}R' = R' \otimes_{R_0} F$ is a domain and a finite-dimensional $F$-vector space, so it is a field. It lies in $F'$ and contains $A'$, whose fraction field is $F'$. So it is $F'$, of dimension $p$ over $F$. $\square$

### The saturated derivation

**Lemma 7.3.2 (the saturated derivation).** In the situation of Lemma 7.3.1, let $\Theta = \{\delta \in F'D' : \delta(R') \subseteq R'\}$ and $G = \{g \in F' : gD'(R') \subseteq R'\}$, so that $\Theta = GD'$.

1. $G$ is a nonzero ideal of $R'$.
2. $G = g_0R'$ is principal, so $\Theta = R'\delta_0$ with $\delta_0 = g_0D'$.
3. The ideal $J = \delta_0(R')R'$ is either $R'$ or of height at least 2. It does not depend on the choice of $g_0$.
4. Let $M = R' + D'(R')R' \subseteq F'$ be the foliation module of Volume 9, Lemma 14.12.4. Then $M = g_0^{-1}J$.

Status: proved here, elementary, given that a regular local ring is factorial [Mat, Theorem 20.3]. It is the content of Volume 9, Lemma 14.12.4, part 3, in another form.

Lean: the principal case of part 2 is `Singularity.T0InseparableDescent.exists_iff_isPrincipal` (Volume 9, Lemma 14.12.4, part 2).

*Proof.* 1. $G$ is an $R'$-submodule of $F'$. If $g \in G$, then $g = gD'(\alpha) \in R'$, because $\alpha \in k' \subseteq R'$. So $G \subseteq R'$. Write $A' = k'[b_1, \dots, b_t]$. Put $N = R' + \sum_i R'D'(b_i)$. Since $D'(k') \subseteq k'$, the Leibniz rule gives $D'(A') \subseteq N$. For $b \in A'$ and $s \in A' \setminus \mathfrak{q}'$, $D'(b/s) = D'(b)/s - bD'(s)/s^2$ lies in $N$, because $1/s \in R'$. So $D'(R') \subseteq N$. Let $d \in A' \setminus \{0\}$ be a common denominator of $D'(b_1), \dots, D'(b_t)$. Then $dN \subseteq R'$, so $d \in G$, and $G \ne 0$.

2. The module $M$ of part 4 equals $N$, by part 1 and because $D'(b_i) \in D'(R')$, so $M$ is a finitely generated $R'$-submodule of $F'$ that contains $R'$. By definition $G = (R' :_{F'} M) = \{g \in F' : gM \subseteq R'\}$. The ring $R'$ is regular, hence factorial. Let $d$ be as in part 1, so $dM \subseteq R'$ is a finitely generated ideal. Let $e$ be a greatest common divisor of a finite set of generators of $dM$, and write $dM = eJ_0$. Then $J_0$ is an ideal of $R'$ that lies in no principal prime ideal: if $J_0 \subseteq \pi R'$ for a prime element $\pi$, then $\pi e$ divides all generators of $dM$. Put $h = e/d$, so $M = hJ_0$. We claim $(R' :_{F'} J_0) = R'$. Let $g = u/v$ with $u, v \in R'$ coprime, and assume $gJ_0 \subseteq R'$. If a prime element $\pi$ divides $v$, then $\pi$ divides $uj$ for every $j \in J_0$, so $\pi$ divides every $j \in J_0$, which is false. So $v$ is a unit, and $g \in R'$. Hence $G = h^{-1}(R' :_{F'} J_0) = h^{-1}R'$. Since $1 \in M = hJ_0$, $h^{-1} \in J_0 \subseteq R'$. Put $g_0 = h^{-1}$.

3. and 4. We have $\delta_0(R')R' = g_0 D'(R')R'$, and $g_0 = \delta_0(\alpha)$ lies in it, so $\delta_0(R')R' = g_0(R' + D'(R')R') = g_0M = J_0$. So $J = J_0$ lies in no principal prime. In a factorial ring every prime ideal of height 1 is principal, so if $J \ne R'$, every prime that contains $J$ has height at least 2. Another generator of $G$ is $ug_0$ with $u$ a unit, and it gives the same ideal. $\square$

**Definition 7.3.3 (the saturated derivation and the singular ideal).** In the situation of Lemma 7.3.2, $\delta_0 = g_0D'$ is the *saturated derivation* of $A'$ at the center, defined up to a unit of $R'$, and $J = \delta_0(R')R'$ is its *singular ideal*. The saturated derivation *does not vanish at the center* if $J = R'$.

Status: a definition. In the language of foliations, $F'D'$ is a foliation of rank one on $\operatorname{Spec} A'$, $\delta_0$ is a local generator of the saturated foliation at the center, and $J$ is the ideal of its singular locus.

So $J = R'$ means that some element $y \in R'$ has $\delta_0(y) \in R'^\times$, because $R'$ is local. It is the condition that the foliation is regular at the center.

### Descent at one model

**Theorem 7.3.4 (descent at one model).** In the situation of Lemma 7.3.1, the following are equivalent.

1. $A = A' \cap F$ is a uniformizing model over $k$ for $Z$; that is, $R_0$ is regular.
2. There is $x \in R'$ such that $R'$ is a free $R_0$-module with basis $1, x, \dots, x^{p-1}$.
3. $J = R'$: the saturated derivation $\delta_0$ does not vanish at the center.
4. There are $g \in F'$ and $y \in R'$ with $gD'(R') \subseteq R'$ and $gD'(y) \in R'^\times$.

Status: the implication from 1 to 2 is cited, [KN82, Theorem], the theorem of Kimura-Niitsuma. The other implications are proved here, elementary, given Lemma 7.3.2 and [Mat, Theorem 23.7(i)]. The theorem is Volume 9, Proposition 14.12.5, with the same four conditions. There, condition 3 reads "$M$ is principal", and condition 4 asks $gD'(A') \subseteq R'$; these forms are equivalent to ours by Lemma 7.3.2 and the quotient rule.

Lean: not in Lean. Planned in tamnd/singularity-lean#1289: the theorem of Kimura-Niitsuma as a named hypothesis, and the implication from 4 to 1, which is elementary.

We use the theorem of Kimura-Niitsuma in this form. Let $S$ be a ring of characteristic $p$ and $S_1 \subseteq S$ a subring. A subset $\Gamma \subseteq S$ is a *$p$-basis* of $S$ over $S_1$ if the monomials $b_1^{e_1} \cdots b_r^{e_r}$, with distinct $b_i \in \Gamma$ and $0 \le e_i \le p - 1$, are linearly independent over $S^p[S_1]$ and generate $S$ as an $S^p[S_1]$-module. The theorem [KN82, Theorem] says: if $R$ is a regular local ring of characteristic $p$, and $R_1 \subseteq R$ is a regular subring with $R^p \subseteq R_1$ and $R$ finite over $R_1$, then $R$ has a $p$-basis over $R_1$. Kunz conjectured this statement.

*Proof.* 1 implies 2. By Lemma 7.3.1, part 3, $R'^p \subseteq R_0$, and $R'$ is finite over $R_0$ by part 2. The ring $R'$ is regular because $A'$ is a uniformizing model. So the theorem of Kimura-Niitsuma, with $R = R'$ and $R_1 = R_0$, gives a $p$-basis $\Gamma$ of $R'$ over $R_0$. Here $R'^p[R_0] = R_0$, so the monomials in $\Gamma$ with exponents at most $p - 1$ form a basis of the $R_0$-module $R'$. By Lemma 7.3.1, part 4, there are exactly $p$ of them. If $\Gamma$ has $s$ elements, there are $p^s$ monomials, so $s = 1$. Put $\Gamma = \{x\}$.

2 implies 3. The surjection $R_0[X] \to R'$, $X \mapsto x$, kills $X^p - x^p$, since $x^p \in R_0$. The ring $R_0[X]/(X^p - x^p)$ is free over $R_0$ with basis $1, X, \dots, X^{p-1}$, and this basis maps to a basis of $R'$. So $R' \cong R_0[X]/(X^p - x^p)$. The derivation $d/dX$ of $R_0[X]$ maps the ideal $(X^p - x^p)$ into itself, because $d/dX$ kills $X^p - x^p$. So it induces an $R_0$-derivation $\partial$ of $R'$ with $\partial(x) = 1$. It extends to $F' = \operatorname{Frac} R'$, and it kills $\operatorname{Frac} R_0 = F$. So $\partial = \partial(\alpha)D'$ is an element of $\Theta$, and Lemma 7.3.2, part 2, gives $\partial = c\,\delta_0$ with $c \in R'$. Then $1 = \partial(x) = c\,\delta_0(x)$, so $\delta_0(x)$ is a unit, and $J = R'$.

3 implies 4. If $J = R'$, some $\delta_0(y)$ is a unit, because $R'$ is local. Take $g = g_0$.

4 implies 1. Put $u = gD'(y)$ and $\delta = u^{-1}gD'$. Then $\delta(R') \subseteq R'$ and $\delta(y) = 1$. So $y \notin F = \ker D'$, and $F' = F(y)$ with basis $1, y, \dots, y^{p-1}$ over $F$. Let $b \in R'$, and write $b = \sum_{i < p} c_iy^i$ with $c_i \in F$. Since $\delta$ kills $F$ and $\delta(y) = 1$, we have $\delta^j(y^i) = \frac{i!}{(i - j)!}y^{i - j}$ for $j \le i$ and $\delta^j(y^i) = 0$ for $j > i$. So $\delta^{p-1}(b) = (p-1)!\,c_{p-1}$. This lies in $R'$, because $\delta(R') \subseteq R'$, and in $F$. By Lemma 7.3.1, part 3, it lies in $R_0$. Since $(p-1)!$ is a unit, $c_{p-1} \in R_0$. Then $b - c_{p-1}y^{p-1} \in R'$, and the same argument with $\delta^{p-2}$ gives $c_{p-2} \in R_0$. By downward induction all $c_i$ lie in $R_0$. So $R' = \bigoplus_{i < p} R_0 y^i$ is a free $R_0$-module. The map $R_0 \to R'$ is local, so $R'$ is faithfully flat over $R_0$. Since $R'$ is regular, $R_0$ is regular [Mat, Theorem 23.7(i)]. By Lemma 7.3.1, part 1, $A$ is a uniformizing model over $k$ for $Z$. $\square$

The proof of 4 implies 1 shows also that 4 implies 2 directly, with $x = y$, and without the theorem of Kimura-Niitsuma. The theorem is used only for 1 implies 2, that is, to show that a regular ring of constants forces a nonsingular saturated derivation.

**Corollary 7.3.5 (a sufficient condition for the inseparable descent).** The valuation $\nu$ has a uniformizing model over $k$ for $Z$ if there is a uniformizing model $A'$ over $k'$ for $Z$ whose saturated derivation does not vanish at the center. In particular this holds if there is a $D'$-stable uniformizing model over $k'$ for $Z$.

Status: proved here, given Theorem 7.3.4. The second claim is Volume 9, Proposition 14.10.8. Whether the converse of the first claim holds in general is open: if $\nu$ has a uniformizing model over $k$ for $Z$, must $\nu'$ have a uniformizing model over $k'$ for $Z$ with $J = R'$?

Lean: not in Lean.

*Proof.* Theorem 7.3.4, 3 implies 1. A $D'$-stable model has $g_0 = 1$ and $\delta_0(\alpha) = 1$, so $J = R'$. $\square$

The natural attempt at the converse fails. If $A$ is a uniformizing model over $k$, then $A[\alpha] = A \otimes_k k'$ is $D'$-stable, so its saturated derivation does not vanish at the center, but $A[\alpha]$ need not be regular (Example 7.1.10). So one must find another model upstairs. The converse holds when $\kappa_\nu$ is separable over $k$ (Theorem 7.3.8).

**Example 7.3.6 (an unstable uniformizing model).** Let $k = \mathbb{F}_p(t)$, $a = t$, $\alpha = t^{1/p}$, $F = k(X, Y)$, and $\nu$ the monomial valuation with $\nu(X) = 1$ and $\nu(Y) = \sqrt 2$. Put $f = XY/(X + \alpha Y) \in F'$. Then $A' = k'[X, f]$ is a uniformizing model over $k'$ for $\{X\}$, $D'(f) = -f^2/X$, and the singular ideal of $A'$ at the center is $J = (X, f^2)$, of height 2. So $A' \cap F$ is not a uniformizing model, although $A'$ is one. The model $k'[X, Y/X] = k[X, Y/X] \otimes_k k'$ is $D'$-stable and uniformizing.

Status: cited, Volume 9, Example 14.12.10, proved there, elementary. The computation of $J$ follows from Lemma 7.3.2: $M = R' + R'f^2/X = X^{-1}(X, f^2)$, so $g_0 = X$ and $J = (X, f^2)$.

Lean: not in Lean.

### Separable residue fields

**Lemma 7.3.7 (separable residue fields give inert steps).** Assume that $\kappa_\nu$ is separable over $k$. Then $k \cap \kappa_\nu^p = k^p$. So for every $a \in k \setminus k^p$: the residue $\bar a$ is not a $p$-th power in $\kappa_\nu$, so the step is inert in the sense of Volume 9, Proposition 14.10.11; $a \notin F^p$; $\kappa_{\nu'} = \kappa_\nu(\alpha) = \kappa_\nu \otimes_k k'$; and $\kappa_{\nu'}$ is separable over $k'$.

Status: proved here, elementary. It is Volume 9, Lemma 14.10.22, parts 2 to 4.

Lean: the claim that $\bar a$ is not a $p$-th power in $\kappa_\nu$ is `Singularity.T0InseparableDescent.inert_of_isSeparable`, with `Singularity.T0InseparableDescent.pow_ne_of_isSeparable` (tamnd/singularity-lean#1121). The other claims are planned in tamnd/singularity-lean#1291.

*Proof.* Separability means that $\kappa_\nu$ and $k^{1/p}$ are linearly disjoint over $k$; in particular $\kappa_\nu \cap k^{1/p} = k$. If $c = b^p \in k$ with $b \in \kappa_\nu$, then $b \in \kappa_\nu \cap k^{1/p} = k$, so $c \in k^p$. If $a = f^p$ with $f \in F$, then $\nu(f) = 0$ and $\bar f^p = \bar a$, so $\bar a \in k \cap \kappa_\nu^p = k^p$, which is false. The residue field of $\nu'$ contains $\kappa_\nu(\alpha)$, which has degree $p$ over $\kappa_\nu$ because $\bar a \notin \kappa_\nu^p$. By the fundamental inequality the residue degree is at most $[F' : F] = p$, so $\kappa_{\nu'} = \kappa_\nu(\alpha)$, and this is $\kappa_\nu \otimes_k k'$. Separability is stable under base change of the ground field, so $\kappa_\nu \otimes_k k'$ is separable over $k'$. $\square$

**Theorem 7.3.8 (the inseparable half for separable residue fields).** Let $\nu$ be a valuation of $F/k$ with $\kappa_\nu$ separable over $k$.

1. The class of such valuations is stable along every tower of $\mathrm{D}^{\mathrm{c}}$: after a step $k \subset k(a^{1/p})$ by Lemma 7.3.7, and after a finite separable extension $k_2/k$, because then $\kappa_{\nu_2}$ is finite separable over $\kappa_\nu$ (Lemma 7.2.1, part 2, which does not use that $k$ is perfect) and hence separable over $k$ and over $k_2$. Every inseparable step in such a tower is inert.
2. For every affine model $A \subseteq \mathcal{O}_\nu$ of $F/k$ with center $\mathfrak{q}$, the ring $A_{\mathfrak{q}}$ is regular if and only if $A$ is smooth over $k$ at $\mathfrak{q}$. So on this class local uniformization with regular centers and with smooth centers are the same statement.
3. For $a \in k \setminus k^p$ and finite $Z \subseteq \mathcal{O}_\nu$, the following are equivalent: $\nu$ has a uniformizing model over $k$ for $Z$; $\nu'$ has a $D'$-stable uniformizing model over $k'$ for $Z$; some uniformizing model over $k'$ for $Z$ has $J = R'$.

Status: proved here, given Theorem 7.3.4, Volume 9, Proposition 14.10.8, and the comparison of regular and smooth points when the residue field is separable [Stacks, Tag 00TV] [U for the tag]. For part 1 we also use that a field $L$ is separable over $k_2$ when it is separable over $k$ and $k_2/k$ is finite separable, because $k_2^{1/p} = k_2k^{1/p}$. Volume 9, Lemma 14.10.22, part 4, and Theorem 14.12.14 give the same results, with a model over $k$ that is smooth at its center in part 3.

Lean: not in Lean. Planned in part in tamnd/singularity-lean#1291.

*Proof.* 1. This is the text of the statement, with Lemma 7.3.7 for the inseparable steps. For the separable steps, $\kappa_{\nu_2} \otimes_{k_2} k_2^{1/p} = \kappa_{\nu_2} \otimes_k k^{1/p}$ is reduced, because $\kappa_{\nu_2}$ is separable over $k$.

2. The residue field $\kappa(\mathfrak{q}) \subseteq \kappa_\nu$ is separable over $k$, as a subfield of a separable extension. For a $k$-algebra of finite type and a prime with separable residue field, smooth at the prime is the same as regular at the prime [Stacks, Tag 00TV].

3. A $D'$-stable uniformizing model descends by Volume 9, Proposition 14.10.8, and a uniformizing model with $J = R'$ descends by Theorem 7.3.4. Conversely, let $A$ be a uniformizing model over $k$ for $Z$. By part 2, $A$ is smooth over $k$ at $\mathfrak{q}$, so $A[\alpha] = A \otimes_k k'$ is smooth over $k'$ at the center of $\nu'$, hence regular there. It is $D'$-stable, because $D'$ kills $A$ and $D'(\alpha) = 1 \in k'$. $\square$

So on this class the inseparable half is local uniformization that is equivariant for the group scheme $\alpha_p$ of Proposition 7.1.9. The class contains the rational places, with $\kappa_\nu = k$ (Section 7.4).

**Remark 7.3.9 (inseparable residue fields).** When $\kappa_\nu$ is not separable over $k$, the step may be residual, ramified or immediate (Volume 9, Section 14.12, with Example 14.12.11 for the ramified and immediate types). On an immediate step the extension $(F', \nu')/(F, \nu)$ has defect $p$, and the instance meets target G6. Volume 9, Theorem 14.12.13, splits the reduced inseparable descent in dimension 4 into a monogenic part and a singular part. By Theorem 7.3.4, the singular part is exactly the search for a model with $J = R'$.

Status: a remark. The cited statements are proved in Volume 9.

**Proposition 7.3.10 (a coordinate criterion).** Let $A'$ be a uniformizing model over $k'$ for $Z$ that is smooth over $k'$ at its center $\mathfrak{q}'$; this holds automatically when $\kappa_\nu$ is separable over $k$. Assume that there are $t_1, \dots, t_m \in A' \cap F$ such that $dt_1, \dots, dt_m$ is a basis of $\Omega_{A'/k'} \otimes \kappa(\mathfrak{q}')$. Then $D'(R') \subseteq R'$, and $A' \cap F$ is a uniformizing model over $k$ for $Z$. When $\kappa_\nu$ is separable over $k$, $\nu$ has a uniformizing model over $k$ for $Z$ if and only if such $A'$ and $t_1, \dots, t_m$ exist. At a center that is rational over $k'$, the hypothesis says that $R'$ has a regular system of parameters $t_1 - c_1, \dots, t_m - c_m$ with $t_i \in F$ and $c_i \in k'$.

Status: proved here, given Theorem 7.3.4 and Theorem 7.3.8. It is Volume 9, Proposition 14.12.15, and Volume 9, Example 14.12.16, works it out for Example 7.3.6.

Lean: not in Lean.

*Proof.* Let $P = k'[T_1, \dots, T_m] \to A'$ map $T_i$ to $t_i$. The map induces an isomorphism of the modules of differentials at $\mathfrak{q}'$, between smooth $k'$-algebras of the same dimension $m$, so $P \to R'$ is essentially étale, and $\Omega_{R'/k} = \Omega_{P/k} \otimes_P R'$. The $k$-derivation of $P$ with $\alpha \mapsto 1$ and $T_i \mapsto 0$ maps $P$ into $P$, so it extends to a derivation $\delta$ of $R'$. The field $F'$ is separable algebraic over $\operatorname{Frac} P$, so derivations extend uniquely, and $\delta = D'|_{R'}$, because both kill the $t_i \in F$ and send $\alpha$ to 1. So $D'(R') \subseteq R'$, and Theorem 7.3.4, with $g = 1$ and $y = \alpha$, gives the conclusion. At a rational center, $d$ identifies $\mathfrak{q}'R'/\mathfrak{q}'^2R'$ with $\Omega_{A'/k'} \otimes \kappa(\mathfrak{q}')$, and $d(t_i - c_i) = dt_i$. For the converse, let $A$ be a uniformizing model over $k$. By Theorem 7.3.8, part 2, it is smooth at $\mathfrak{q}$, so $\Omega_{A/k} \otimes \kappa(\mathfrak{q})$ has a basis $dt_1, \dots, dt_m$ with $t_i \in A$. Take $A' = A \otimes_k k'$, with $\Omega_{A'/k'} = \Omega_{A/k} \otimes_k k'$. $\square$

So, for separable residue fields, the inseparable half asks for a uniformizing model over $k'$ whose local coordinates at the center can be chosen over $k$, up to constants. This is a condition of transversality between the $k$-structure $F \subseteq F'$ and the center.

### Frobenius and the henselization

**Remark 7.3.11 (the Frobenius form).** We have $F'^p = F^p(a) \subseteq F \subseteq F'$. This has the shape of the Frobenius sandwich of Section 2.3, but there the ground field is fixed and the function field changes, while here the constants change. Applying Frobenius, local uniformization for $F'/k'$ is local uniformization for $F'^p/k^p(a)$, and the question becomes an ascent from $F^p(a)$ to $F$. If $k$ has finite $p$-degree $e$, then $[F : F^p] = p^{m+e}$ and $[F : F^p(a)] = p^{m+e-1}$, so the ascent goes through $m + e - 1$ steps of degree $p$, each of the form $s^p = f$. We do not know whether this form helps.

Status: proved here, elementary, for the degree count.

**Remark 7.3.12 (an inseparable step never lies in the henselization).** The henselization $F^h$ of $(F, \nu)$ is a separable algebraic extension of $F$, so $\alpha \notin F^h$. So, unlike the split Galois step (Proposition 7.2.5), an inseparable step is never inside the henselization, and HD does not apply to $\mathrm{D}^{\mathrm{ins}}$ directly.

Status: proved here, elementary.

### Relation to the literature

- [Tem13] proves that every valuation of a function field has a uniformizing model after a finite purely inseparable extension of the function field $F$, not only of $k$. Section 3.4 of this volume states this theorem. It does not give $\mathrm{D}^{\mathrm{ins}}$, because the extension of $F$ that it needs is not of the form $F[k']$.
- [KK05] proves local uniformization of Abhyankar places with residue field separable over $k$. These valuations lie in the class of Theorem 7.3.8, and for them $\mathrm{D}^{\mathrm{ins}}$ holds because local uniformization holds.
- [Cut20, Theorem 1.1] proves local uniformization (regular, not smooth) of Abhyankar valuations over every field, with no separability. So $\mathrm{GF}_m(p)$ holds for Abhyankar valuations in every dimension, unconditionally. The valuations of reduced type of Remark 7.1.8 have rank one, algebraic residue field and rational rank at most 3, so they are not Abhyankar in dimension 4, and the theorem does not reach them.
- In the plan, $\mathrm{D}^{\mathrm{ins}}_m(p)$ is a case of target G5.6. Theorem 7.3.4 makes the link exact at the level of one model: descent at $A'$ holds if and only if the foliation of rank one generated by $D'$ is nonsingular at the center of $A'$.

### Exercises

1. Let $k = \mathbb{F}_p(t)$, $F = k(x)$, and $\nu$ the $(x^p - t)$-adic valuation. Show that $\kappa_\nu = k(t^{1/p})$ is not separable over $k$, that $a = t$ gives a step that is not inert, and that $A' = k'[x]$ has saturated derivation $D'$ with $J = R'$. Compute $A' \cap F$ and check that it is regular at the center.
2. In Example 7.3.6, compute $\delta_0 = XD'$ on the generators $X$ and $f$, and check that $\delta_0(R')R' = (X, f^2)$.
3. Show that condition 4 of Theorem 7.3.4 does not depend on the choice of $y$: if it holds for one $y$, then $\delta_0(y)$ is a unit for that $y$.
4. Let $A'$ be a uniformizing model over $k'$ with $\dim R' = 1$. Show that $J = R'$, so $A' \cap F$ is a uniformizing model. Hint: Lemma 7.3.2, part 3.
5. Prove the formula $\delta^j(y^i) = \frac{i!}{(i-j)!}y^{i-j}$ used in the proof of Theorem 7.3.4, and explain where $i < p$ is used.
6. Let $\kappa_\nu = k$. Show that the center of every model $A'$ over $k'$ is rational over $k'$, and that a uniformizing model $A'$ over $k'$ is smooth over $k'$ at its center. Hint: Lemma 7.3.7.
7. Use Example 7.1.10 to give a model $A'$ over $k'$ that is stable under $D'$, such that $A' \cap F$ is regular at the center but $A'$ is not. Which implications of Theorem 7.3.4 still hold, with $\Theta \ni D'$ in place of condition 3, when $R'$ is not regular?

### What this section does not prove

- It does not prove $\mathrm{D}^{\mathrm{ins}}_m(p)$ for any $m \ge 4$, even for rational places.
- It does not prove the converse of Corollary 7.3.5 when $\kappa_\nu$ is not separable over $k$.
- It does not reprove the theorem of Kimura-Niitsuma. It cites it.

### Status

- Lemma 7.3.1 is proved here, elementary; it collects Volume 9, Lemma 14.10.9, and a step of the proof of Volume 9, Proposition 14.12.5.
- Lemma 7.3.2 is proved here, given [Mat, Theorem 20.3]. Definition 7.3.3 is a definition.
- Theorem 7.3.4 is proved here, given [KN82, Theorem] for the implication from 1 to 2. It is Volume 9, Proposition 14.12.5. It is a result of this project, built on the cited theorem.
- Corollary 7.3.5 is proved here. Its converse is open in general.
- Example 7.3.6 is cited from Volume 9, Example 14.12.10.
- Lemma 7.3.7, Theorem 7.3.8 and Proposition 7.3.10 are proved here, given [Stacks, Tag 00TV] [U for the tag] and Volume 9, Proposition 14.10.8.
- Remarks 7.3.9, 7.3.11 and 7.3.12 add no claim beyond their cited sources and elementary facts.
- Lemma 7.3.7 is in Lean for the claim that $\bar a$ is not a $p$-th power in $\kappa_\nu$ (tamnd/singularity-lean#1121). The rest of Lemma 7.3.7 and Theorem 7.3.4 are planned in tamnd/singularity-lean#1291 and #1289. The other statements are not in Lean.

### Notes and references

- [KN82] T. Kimura, H. Niitsuma, On Kunz's conjecture, J. Math. Soc. Japan 34 (1982), 371-378. Used: the Theorem, existence of a $p$-basis of a regular local ring over a regular subring that contains its $p$-th powers, in Theorem 7.3.4, 1 implies 2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 20.3 (a regular local ring is factorial) in Lemma 7.3.2, and Theorem 23.7(i) (descent of regularity along a flat local map) in Theorem 7.3.4.
- [Stacks] The Stacks project. Used: for a $k$-algebra of finite type and a prime with residue field separable over $k$, smooth at the prime is the same as regular at the prime, which we cite as Tag 00TV (Algebra, Lemma 10.140.5). We could not check the tag for this edition, so it is marked [U].
- [KK05] H. Knaf, F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: the main theorem, in the discussion of separable residue fields. The page numbers are not checked [U].
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859-891. Used: Theorem 1.1, local uniformization of Abhyankar valuations over every field.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv:0804.1554. Used: the main theorem, in the comparison with the literature.
- The other inputs are sections of this handbook: Volume 9, Lemmas 14.10.9, 14.10.22 and 14.12.4, Propositions 14.10.8, 14.10.11, 14.12.5 and 14.12.15, Theorems 14.12.13 and 14.12.14, Examples 14.12.10, 14.12.11 and 14.12.16; Sections 2.3, 3.4, 7.1 and 7.2 of this volume.
