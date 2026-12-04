---
title: Rational complete fields and the step by a p-th root
nodes: []
sources: [Tem13, KK05, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Rational complete fields and the step by a p-th root

This section proves parts 2 and 4 of Theorem 7.1.3. Part 2 says that the step by a $p$-th root (UP$_m$) gives HR($F$) for each field of the Setting with the rational rank $m$. Part 4 is the converse: if HR holds for all these fields, then (UP$_m$) holds. Together with Theorem 7.3.12 this finishes the reduction of HR($F$) to (UP$_m$). The section does not prove (UP$_m$). It is open for each $m \ge 3$.

The statements restate Lemmas 6.9.1, 6.9.6, 6.9.7, 6.9.11, 6.11.1, 6.11.3, 6.11.4, 6.11.9 and 6.11.12, Propositions 6.9.5, 6.9.8, 6.9.12, 6.9.13, 6.9.14 and 6.11.11, Theorems 6.9.9, 6.11.2, 6.11.5, 6.11.8 and 6.11.10, Corollaries 6.9.10 and 6.11.6, and Definition 6.11.7. Each statement names the statement of Chapter 6 that it restates. The proofs here are complete, with more steps than in Chapter 6, and the examples are new. Two quoted theorems enter: a theorem of Temkin [Tem13, Theorem 3.2.6] and a theorem of Knaf and Kuhlmann [KK05, Theorem 3.4]. The section ends with a new result, Proposition 7.4.30, and its Corollary 7.4.31. They say that each step of degree $p$ of the tower is exactly one instance of (UP$_m$), and that each instance of (UP$_m$) is the top step of a tower whose next level $E_1$ is a rational function field.

### Why completions and p-th roots

Let $(F, \nu)$ be in the Setting with $d = m + 1$. This is the open case, because Theorem 7.3.12 settles $d \le m$. We want $x \in F^m$ with independent values and $t \in F$ such that $F$ lies in the henselization of $k(x, t)$. Two simple facts point the way.

First, the henselization of a field of rank one lies in its completion. So if HR($F$) holds with $x$ and $t$, then $k(x, t)$ is dense in $F$. Conversely, when $d = m + 1$, a dense subfield $k(x, t)$ forces $(x, t)$ to be a $p$-basis of $F$, and the Krasner step then gives HR($F$). So HR($F$) is a statement about dense rational subfields. Density only sees the completion. This suggests that HR($F$) depends only on $\hat F$, and Theorem 7.4.9 proves it. The tool is a family of automorphisms of $\hat F$, built from Taylor series along a $p$-basis (Theorem 7.4.5). These automorphisms move a dense subfield of $\hat F$ into $F$.

Second, we need a field for which HR is known. Section 6.9 finds one. Fix $x$ as above, and look at the subfields $E_n = k(x).F^{p^n}$ of $F$. A theorem of Temkin on curves over complete fields, together with a theorem of Knaf and Kuhlmann, gives HR($E_n$) for all large $n$ (Theorem 7.4.19). The field $F$ sits above $E_n$ through a tower $E_n \subseteq E_{n-1} \subseteq \dots \subseteq E_0 = F$ of purely inseparable steps of degree $p$. So it is enough to carry HR up one step of degree $p$. By the first fact, a step from $L$ to $L(g^{1/p})$ is a question about the complete field $\hat L(g^{1/p})$. This question is (UP$_m$).

The plan of the section follows these two facts. We first study dense rational subfields and the automorphisms of a complete field with a finite $p$-basis. Then we restate the base change of Section 6.9 and the tower. Then we prove that (UP$_m$) is equivalent to HR for all fields of the Setting (Theorem 7.4.27). We end with what is known about single elements (Proposition 7.4.28 and Lemma 7.4.29) and with the new Proposition 7.4.30.

### Setting and notation

We use the Setting of Definition 7.1.1, the notions of Definition 7.1.2, and the notation of Section 7.2: the field $\Omega$, the algebraic closure $\tilde L$ of a subfield $L$ inside $\Omega$, closures inside $\Omega$, the fields $C_z$, the henselization $h_H(E)$ of a subfield $E$ inside a henselian field $H$, $F^h = h_\Omega(F)$, the distance $\operatorname{dist}(c, A)$, the facts (F1) to (F6), and Lemma 7.2.2. For a field $L$ in the Setting, $d(L)$ is the integer with $[\hat L : \hat L^p] = p^{d(L)}$. A complete field of rank one with $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$ is *of the analytic regime*.

All valuations in this section have rank one, real values, and are trivial on $k$. A subfield $E$ of a valued field $L$ is *dense* in $L$ if for each $z \in L$ and each $\gamma \in \Gamma_L$ some $c \in E$ has $\nu(z - c) > \gamma$. By (F5) we may then use any real number in place of $\gamma$. Three consequences are used often. Density is transitive. The closure of a subfield is a subfield. A complete subfield is closed, because a sequence in it with a limit in the big field is a Cauchy sequence in the subfield. When $E$ is dense in a complete field $L$, the field $L$ is a completion of $E$, and we write $\hat E = L$.

An *isomorphism of valued fields over $k$* from $(L, \nu)$ to $(L', \nu')$ is an isomorphism of fields $\sigma$ over $k$ with $\nu' \circ \sigma = \nu$. An automorphism of the valued field $L$ over $k$ is such a map from $L$ to $L$.

For a family $\zeta = (\zeta_0, \dots, \zeta_n)$ and $\alpha \in \mathbb{N}^{n+1}$ we write $\zeta^\alpha = \prod_i\zeta_i^{\alpha_i}$ and $|\alpha| = \sum_i\alpha_i$. For real numbers $C_0, \dots, C_n$ we write $C \cdot \alpha = \sum_iC_i\alpha_i$, and $\nu(\zeta) \cdot \alpha = \sum_i\alpha_i\nu(\zeta_i)$. We write $\alpha < p^r$ if each $\alpha_i < p^r$, and $\beta \le \alpha$ if each $\beta_i \le \alpha_i$. We put $\binom{\alpha}{\beta} = \prod_i\binom{\alpha_i}{\beta_i}$, which is $0$ unless $\beta \le \alpha$. The vector $e_j$ has the entry $1$ at the index $j$ and $0$ elsewhere.

We need two facts on $p$-th roots and $p$-bases. Both are elementary, and we prove them.

- (R1) Let $L$ be a field of characteristic $p$, let $g \in L$ with $g \notin L^p$, and let $\theta$ be a $p$-th root of $g$ in some extension field. Then $[L(\theta) : L] = p$, and $L(\theta) \cong L[Y]/(Y^p - g)$ over $L$. Each valuation of $L$ has exactly one extension to $L(\theta)$, namely $v \mapsto \nu(v^p)/p$. Proof: over $L(\theta)$ we have $Y^p - g = (Y - \theta)^p$, so the minimal polynomial of $\theta$ over $L$ is $(Y - \theta)^e$ for some $1 \le e \le p$. Its coefficient of $Y^{e-1}$ is $-e\theta$, and it lies in $L$. If $e < p$, then $e$ is invertible in $L$, so $\theta \in L$ and $g = \theta^p \in L^p$, which is false. So $e = p$. Each $v \in L(\theta)$ is $\sum_ia_i\theta^i$ with $a_i \in L$, so $v^p = \sum_ia_i^pg^i \in L$. An extension $\nu'$ of $\nu$ must satisfy $p\nu'(v) = \nu'(v^p) = \nu(v^p)$, so it is unique, and the formula defines a valuation.
- (R2) Let $L$ be a field of characteristic $p$ with a finite $p$-basis $b = (b_1, \dots, b_e)$. Each $u \in L$ has exactly one expansion $u = \sum_{\beta < p}a_\beta^pb^\beta$ with $a_\beta \in L$: the coefficients $a_\beta^p \in L^p$ are unique, and the Frobenius map is injective. Let $N \supseteq L$ be a field in which $b$ is still $p$-independent. So $u$ is a $p$-th power in $N$ exactly when it is a $p$-th power in $L$. Proof: let $u = w^p$ with $w \in N$. Then $w^p \cdot b^0$ and $\sum_\beta a_\beta^pb^\beta$ are two expansions of $u$ over $N^p$. Since $b$ is $p$-independent in $N$, they agree, so $a_\beta = 0$ for $\beta \ne 0$, and $u = a_0^p \in L^p$.

### Dense rational subfields

The first lemma says that finite extensions do not change the completion picture. It is used each time we adjoin a $p$-th root.

**Lemma 7.4.1 (finite extensions and the completion; Lemma 6.11.1).** Let $(L, \nu)$ be a valued field of rank one.

1. Let $M$ be a finite extension of $\hat L$, with the unique extension of $\nu$ of (F1), and let $L'$ be a subfield of $M$ with $L \subseteq L'$ such that $\hat L$ and $L'$ generate $M$. Then $L'$ is dense in $M$, so $M$ is a completion of $L'$.
2. In part 1, let $L$ be in the Setting and let $L'$ be finite over $L$. Then $L'$ is in the Setting with the same $m$, and $d(L') = d(L)$.
3. Let $L$ be in the Setting with $d(L) = m + 1$, and let $z$ be a $p$-basis of $L$. Then $z$ is a $p$-basis of $\hat L$, and $L \cap \hat L^p = L^p$.

Status: elementary. This is Lemma 6.11.1. We give the proof, and we do not claim it as a result of the project. This text had no check by a second person.

Lean: only parts 1 and 2 in the cases that Lemma 7.4.10 uses, in the module `T3RationalSetting` (tamnd/singularity-lean#845). For a dense subfield of a complete field with the values of the Setting, they are `Singularity.T3RationalSetting.isT2Data_of_dense` and `isAnalyticCompletion_of_dense`. For $L = \mathbb{F}(g_0^{1/p})$ and its dense subfield $R(g_0^{1/p})$, they are `setting_rootField`. No named hypothesis. Parts 1 and 2 for a general finite extension, and part 3, are not in Lean.

The idea. The closure of $L'$ is a closed subfield of $M$ that contains $\hat L$ and $L'$, so it is all of $M$. The invariants of the Setting pass to finite extensions by the fundamental inequality, and the $p$-degree passes to finite extensions of the completion. Part 3 is Lemma 7.2.3 read in the case $d = m + 1$.

*Proof.* (1) The field $M$ is complete by (F1). Let $D$ be the closure of $L'$ in $M$. It is a subfield. Being complete, $\hat L$ is closed in $M$, and $L$ is dense in $\hat L$. So the closure of $L$ in $M$ is $\hat L$, and $\hat L \subseteq D$. Also $L' \subseteq D$. Since $\hat L$ and $L'$ generate $M$, we get $D = M$.

(2) The field $L'$ is finite over $L$, and $L$ is finitely generated over $k$ with the transcendence degree $m + 1$. So the same holds for $L'$. The valuation of $L'$ has real values and is not trivial, so it has rank one. By (F4) the index $[\Gamma_{L'} : \Gamma_L]$ and the degree of the residue field of $L'$ over $k$ are at most $[L' : L]$. So $\Gamma_{L'}$ has the rational rank $m$, and the residue field is a finite extension of the algebraically closed field $k$, so it is $k$. Thus $L'$ is in the Setting. By part 1, $M$ is the completion of $L'$. It is finite over $\hat L$, so Lemma 6.2.1 gives $[M : M^p] = [\hat L : \hat L^p]$, that is, $d(L') = d(L)$.

(3) By Lemma 7.2.3, $\hat L = \hat L^p(z)$, and $z$ is $p$-independent in $\hat L$ because $d(L) = m + 1$. So $z$ is a $p$-basis of $\hat L$. The last claim is (R2) with $N = \hat L$. $\square$

**Theorem 7.4.2 (dense rational subfields; Theorem 6.11.2).** Let $(F, \nu)$ be in the Setting. Let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, let $t \in F$, and put $E = k(x, t)$.

1. If HR($F$) holds with $x$ and $t$, that is, if $F$ embeds in $E^h$ over $E$ by a map that respects the valuations, then $E$ is dense in $F$ and in $\hat F$.
2. Let $d = m + 1$, and let $E$ be dense in $F$. Then $(x, t)$ is a $p$-basis of $F$ and of $\hat F$, and it is a separating transcendence basis of $F$. Also HR($F$) holds with $x$ and $t$, and $h_{F^h}(E) = F^h$.
3. HR($F$) holds if and only if there are $x$ and $t$ as above with $k(x, t)$ dense in $F$.
4. Let $d = m + 1$. Let $x \in (F^h)^m$ have values that are linearly independent over $\mathbb{Q}$, let $t \in F^h$, and let $k(x, t)$ be dense in $\hat F$. Then HR($F$) holds.

Status: a claim with a written proof. This is Theorem 6.11.2. The proof of Theorem 6.11.2 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Part 3 now uses Theorem 7.3.12, and part 4 now uses Corollary 7.2.16, part 2, so HR($F$) here does not depend on Theorem 3.47.2. This text had no check by a second person. No outside expert has read it.

Lean: in the module `T3RationalDense` (tamnd/singularity-lean#799). Part 1 is `Singularity.T3RationalDense.denseSubfield_of_le_henselization`, part 2 is `hasRationalHenselianSubfield_of_dense`, and part 3 for $d = m + 1$ is `hasRationalHenselianSubfield_iff_exists_dense`. Part 4 is `Singularity.T3RationalHenselian.hasRationalHenselianSubfield_of_dense_henselization` (tamnd/singularity-lean#847). No named hypothesis. Part 3 for $d \le m$ is not in Lean.

The idea. For part 1, the henselization of $E$ sits inside the closure of $E$, which is complete and so henselian. For part 2, the field $\hat F^p(x, t)$ is closed and contains a dense subfield, so it is $\hat F$. Counting dimensions, $(x, t)$ is a $p$-basis of $\hat F$ and then of $F$, so $F$ is finite and separable over $E$, and the Krasner step applies. Part 4 adjoins the finitely many algebraic elements $x, t$ to $F$ and comes down again by Corollary 7.2.16.

*Proof.* (1) The value $\nu(x_1)$ is not $0$, so $\nu$ is not trivial on $E$. We write $\bar E$ for the closure of $E$ in $\hat F$. It is complete, as a closed subset of a complete field, and its valuation has rank one. So $\bar E$ is henselian by (F2). By the universal property of the henselization (F2) there is an embedding $j \colon E^h \to \bar E$ over $E$ that respects the valuations. Let $\tau \colon F \to E^h$ be the embedding of HR($F$), and put $\sigma = j \circ \tau$. Then $\sigma$ maps $F$ into $\bar E$, it is the identity on $E$, and it respects the valuations. The field $E$ is dense in $\bar E$, so it is dense in the intermediate field $\sigma(F)$ by Lemma 3.45.5, part 3. Let $a \in F$ and $\gamma \in \mathbb{R}$. Take $e \in E$ with $\nu(\sigma(a) - e) > \gamma$. Since $\sigma(e) = e$, we get $\nu(a - e) = \nu(\sigma(a - e)) > \gamma$. So $E$ is dense in $F$. Since $F$ is dense in $\hat F$, so is $E$.

(2) The field $E$ is dense in $\hat F$, by transitivity. Put $N = \hat F^p(x, t)$. The $p$-th power of each generator lies in $\hat F^p$, so $N$ is finite over $\hat F^p$. The field $\hat F^p$ is complete by Lemma 7.2.2, part 1. So $N$ is complete by (F1), and it is closed in $\hat F$. The field $k$ is perfect, so $k \subseteq \hat F^p \subseteq N$. So $E \subseteq N$. A closed subfield that contains a dense subfield is everything, so $N = \hat F$. Now $[N : \hat F^p] = p^{m+1}$, and $N$ has $m + 1$ generators over $\hat F^p$. By Lemma 7.2.2, part 3, the family $(x, t)$ is $p$-independent in $\hat F$, and so it is a $p$-basis of $\hat F$.

The monomials $x^\alpha t^b$ with all exponents less than $p$ are linearly independent over $\hat F^p$. So they are linearly independent over the smaller field $F^p$. There are $p^{m+1}$ of them, and $[F : F^p] = p^{m+1}$ by (F3). Hence they form a basis of $F$ over $F^p$, and $F^p(x, t) = F$. So $(x, t)$ is a $p$-basis of $F$, and by (F3) it is also a separating transcendence basis. So $F$ is finite and separable over $E$. The field $E$ is dense in $F$, and its valuation has rank one. So the Krasner step, Lemma 3.45.11, gives an embedding $\tau \colon F \to E^h$ over $E$ that respects the valuations. This is HR($F$) with $x$ and $t$. For the last claim apply Lemma 3.52.1, part 4, with $H = F^h$, $E_1 = E$, $E_2 = F$ and this $\tau$. It gives $h_{F^h}(E) = h_{F^h}(F)$. By Lemma 3.52.1, part 0, $h_{F^h}(F) = F^h$.

(3) Let HR($F$) hold with $x$ and $t$. Part 1 shows that $k(x, t)$ is dense in $F$. Conversely, let $x$ and $t$ be given with $k(x, t)$ dense in $F$. If $d \le m$, then HR($F$) holds by Theorem 7.3.12, without any use of $x$ and $t$. If $d = m + 1$, then part 2 gives HR($F$).

(4) The field $F^h$ is algebraic over $F$ (F2). So $F' = F(x, t)$ is finite over $F$, and $F \subseteq F' \subseteq F^h \subseteq \hat F$. Apply Lemma 7.4.1, parts 1 and 2, with $L = F$, $L' = F'$ and $M = \hat F$. Then $F'$ is in the Setting, $\hat F$ is its completion, and $d(F') = m + 1$. Since $k(x, t)$ is dense in $\hat F$, Lemma 3.45.5, part 3, shows that it is dense in $F'$. Part 2 for $F'$ gives HR($F'$). Corollary 7.2.16, part 2, gives HR($F$). $\square$

Part 2 is the only place where $d = m + 1$ is essential. When $d \le m$, a dense subfield $k(x, t)$ need not have $(x, t)$ $p$-independent in $\hat F$. Example 7.3.5 shows a dense subfield over which $F$ is not separable.

### The Taylor map along a p-basis

Let $\mathbb{F}$ be a field of characteristic $p$ that contains $k$, and let $\zeta = (\zeta_0, \dots, \zeta_n)$ be a finite $p$-basis of $\mathbb{F}$. Think of $\mathbb{F}$ as a ring of "polynomials" in $\zeta$ over the subfield $\mathbb{F}^{p^r}$, in which the $p^r$-th powers $\zeta_i^{p^r}$ are constants. In characteristic $p$ we have $(\zeta_i + Z_i)^{p^r} = \zeta_i^{p^r} + Z_i^{p^r}$. So if we kill $Z_i^{p^r}$, the substitution $\zeta_i \mapsto \zeta_i + Z_i$ respects all relations of $\mathbb{F}$ over $\mathbb{F}^{p^r}$. This gives a Taylor expansion of each element of $\mathbb{F}$, with coefficients in $\mathbb{F}$. The coefficients are the Hasse derivatives along $\zeta$.

**Lemma 7.4.3 (the Taylor map; Lemma 6.11.3).** Let $\mathbb{F}$ and $\zeta$ be as above, and let $Z = (Z_0, \dots, Z_n)$ be variables.

1. For each $r \ge 1$ the monomials $\zeta^\beta$ with $\beta < p^r$ are a basis of $\mathbb{F}$ over $\mathbb{F}^{p^r}$.
2. For each $r \ge 1$ there is exactly one ring homomorphism $T_r \colon \mathbb{F} \to A_r = \mathbb{F}[Z]/(Z_0^{p^r}, \dots, Z_n^{p^r})$ that is the identity on $\mathbb{F}^{p^r}$ and maps each $\zeta_i$ to $\zeta_i + Z_i$.
3. For $g \in \mathbb{F}$ and $\alpha \in \mathbb{N}^{n+1}$ let $\partial^{[\alpha]}(g)$ be the coefficient of $Z^\alpha$ in $T_r(g)$, for any $r$ with $\alpha < p^r$. This does not depend on $r$, and $T(g) = \sum_\alpha\partial^{[\alpha]}(g)Z^\alpha$ defines a ring homomorphism $T \colon \mathbb{F} \to \mathbb{F}[[Z]]$.
4. $\partial^{[0]}(g) = g$ and $T(\zeta_i) = \zeta_i + Z_i$. Each $\partial^{[\alpha]}$ is additive and linear over $k$, and it is linear over $\mathbb{F}^{p^r}$ when $\alpha < p^r$. For $\lambda \in k$ and $\alpha \ne 0$ we have $\partial^{[\alpha]}(\lambda) = 0$. For $g, h \in \mathbb{F}$
$$\partial^{[\alpha]}(gh) = \sum_{\beta + \gamma = \alpha}\partial^{[\beta]}(g)\partial^{[\gamma]}(h).$$
5. For $a \in \mathbb{F}$ we have $T(a^p) = \sum_\gamma(\partial^{[\gamma]}a)^pZ^{p\gamma}$.

Status: elementary. This is Lemma 6.11.3. We give the proof, and we do not claim it as a result of the project. The proof of Lemma 6.11.3 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person.

Lean: in the module `T3RationalTaylor` (tamnd/singularity-lean#821), for a finite $p$-basis over a perfect field $k$. The Hasse derivatives are `Singularity.T3RationalTaylor.hasse`, and $T$ is the ring homomorphism `taylor` (parts 3 and 4). Part 4 is `hasse_mul` with the other lemmas of the module, and part 5 is `taylor_pow`. The uniqueness `eq_taylor` replaces the maps $T_r$ of part 2. Part 1 is `basisPowMon` and `linearIndependent_powMon`, and the linearity over $\mathbb{F}^{p^r}$ in part 4 is `hasseLinearMap`, both in the module `T3RationalTaylorBasis` (tamnd/singularity-lean#848). No named hypothesis.

The idea. Part 1 is the base $p$ expansion of exponents. Part 2 defines $T_r$ on a presentation of $\mathbb{F}$ over $\mathbb{F}^{p^r}$ and checks the relations. The maps $T_r$ are compatible, so they glue to $T$. The other parts are bookkeeping with coefficients.

*Proof.* (1) We use induction on $r$. For $r = 1$ this is the definition of a $p$-basis. Assume the claim for $r$. The map $u \mapsto u^{p^r}$ is an isomorphism of $\mathbb{F}$ onto $\mathbb{F}^{p^r}$. It maps $\mathbb{F}^p$ onto $\mathbb{F}^{p^{r+1}}$, and it maps $\zeta^\gamma$ to $\zeta^{p^r\gamma}$. So the monomials $\zeta^{p^r\gamma}$ with $\gamma < p$ are a basis of $\mathbb{F}^{p^r}$ over $\mathbb{F}^{p^{r+1}}$. In the tower $\mathbb{F}^{p^{r+1}} \subseteq \mathbb{F}^{p^r} \subseteq \mathbb{F}$ the products of two bases form a basis. So the products $\zeta^\beta\zeta^{p^r\gamma} = \zeta^{\beta + p^r\gamma}$ with $\beta < p^r$ and $\gamma < p$ are a basis of $\mathbb{F}$ over $\mathbb{F}^{p^{r+1}}$. Division by $p^r$ with remainder, in each coordinate, shows that $\beta + p^r\gamma$ runs through each exponent less than $p^{r+1}$ exactly once.

(2) Let $S = \mathbb{F}^{p^r}[X_0, \dots, X_n]$ be a polynomial ring. Let $\psi \colon S \to A_r$ be the ring homomorphism that is the inclusion on $\mathbb{F}^{p^r}$ and maps $X_i$ to $\zeta_i + Z_i$. In $A_r$ we have $(\zeta_i + Z_i)^{p^r} = \zeta_i^{p^r} + Z_i^{p^r} = \zeta_i^{p^r}$. So $\psi$ vanishes on the ideal $I$ generated by the elements $X_i^{p^r} - \zeta_i^{p^r}$, and it induces a ring homomorphism $\bar\psi \colon B = S/I \to A_r$. The evaluation $X \mapsto \zeta$ also vanishes on $I$, and it induces a ring homomorphism $\epsilon \colon B \to \mathbb{F}$. Its image contains each $\zeta^\beta$, so $\epsilon$ is onto by part 1. In $B$ each $X_i^{p^r}$ equals a constant, so the classes of the $X^\beta$ with $\beta < p^r$ span $B$ over $\mathbb{F}^{p^r}$. So $\dim B \le p^{r(n+1)}$, while $\dim\mathbb{F} = p^{r(n+1)}$ over $\mathbb{F}^{p^r}$ by part 1. A linear map onto a space of the same finite dimension, from a space of at most that dimension, is bijective. So $\epsilon$ is an isomorphism. Put $T_r = \bar\psi \circ \epsilon^{-1}$. It has the required properties. It is unique, because $\mathbb{F} = \mathbb{F}^{p^r}[\zeta]$ by part 1, and a ring homomorphism is fixed by its values on a ring of constants and on generators.

(3) Let $r' > r$, and let $\pi \colon A_{r'} \to A_r$ be the quotient map. Then $\pi \circ T_{r'}$ and $T_r$ are ring homomorphisms on $\mathbb{F}$. Both are the identity on $\mathbb{F}^{p^{r'}}$, which lies in $\mathbb{F}^{p^r}$, and both map $\zeta_i$ to $\zeta_i + Z_i$. Since $\mathbb{F} = \mathbb{F}^{p^{r'}}[\zeta]$, they are equal. The map $\pi$ keeps the coefficient of each $Z^\alpha$ with $\alpha < p^r$. So $\partial^{[\alpha]}$ does not depend on $r$. Now let $g, h \in \mathbb{F}$, and fix $\alpha$ with $\alpha < p^r$. The coefficient of $Z^\alpha$ in a product of two power series depends only on the coefficients of the $Z^\beta$ with $\beta \le \alpha$, and $A_r$ computes it in the same way. So the coefficient of $Z^\alpha$ in $T(g)T(h)$ equals the coefficient of $Z^\alpha$ in $T_r(g)T_r(h) = T_r(gh)$, which is $\partial^{[\alpha]}(gh)$. Sums work in the same way, and $T(1) = 1$. So $T$ is a ring homomorphism.

(4) Setting $Z = 0$ is a ring homomorphism $A_r \to \mathbb{F}$. Its composite with $T_r$ is a ring homomorphism of $\mathbb{F}$ that is the identity on $\mathbb{F}^{p^r}$ and fixes each $\zeta_i$. By the uniqueness in part 2 (with $Z$ replaced by $0$) it is the identity. So $\partial^{[0]}(g) = g$. The formula for $T(\zeta_i)$ is the definition of $T_r$. The map $T_r$ is a ring homomorphism that is the identity on $\mathbb{F}^{p^r}$, so $T_r(ag) = aT_r(g)$ for $a \in \mathbb{F}^{p^r}$. This gives the linearity over $\mathbb{F}^{p^r}$. As $k$ is perfect, $k = k^{p^r}$ lies in $\mathbb{F}^{p^r}$ for every $r$. Hence $T(\lambda) = \lambda$ for $\lambda \in k$, and every $\partial^{[\alpha]}$ is $k$-linear. The product formula is the coefficient of $Z^\alpha$ in $T(gh) = T(g)T(h)$.

(5) The ring $\mathbb{F}[[Z]]$ has the characteristic $p$, so $f \mapsto f^p$ is a ring homomorphism. For a polynomial $f = \sum_\gamma c_\gamma Z^\gamma$ it gives $f^p = \sum_\gamma c_\gamma^pZ^{p\gamma}$. For a power series, the coefficient of $Z^\alpha$ in $f^p$ depends only on the $c_\gamma$ with $\gamma \le \alpha$, so the same formula holds. Apply it to $T(a^p) = T(a)^p$. $\square$

Lemma 7.4.3 needs no valuation. From now on $\mathbb{F}$ is also complete, with a valuation $\nu$ of rank one that is trivial on $k$. We want to plug a small $\delta$ into the Taylor series. For that we need a bound on the Hasse derivatives.

**Lemma 7.4.4 (a linear bound; Lemma 6.11.4).** Let $\mathbb{F}$ be complete, with a valuation $\nu$ of rank one that is trivial on $k$, and let $\zeta = (\zeta_0, \dots, \zeta_n)$ be a finite $p$-basis of $\mathbb{F}$.

1. There is a real number $\kappa \ge 0$ such that for all $a_\beta \in \mathbb{F}$, with $\beta < p$,
$$\min_\beta\nu(a_\beta^p\zeta^\beta) \ge \nu\Bigl(\sum_{\beta < p}a_\beta^p\zeta^\beta\Bigr) - \kappa.$$
2. Put $C_i = \nu(\zeta_i) + \kappa p/(p - 1)$ for $0 \le i \le n$. Then $\nu(\partial^{[\alpha]}g) \ge \nu(g) - C \cdot \alpha$ for each $g \in \mathbb{F}$ and each $\alpha \in \mathbb{N}^{n+1}$.

No condition on the signs of the values $\nu(\zeta_i)$ is needed.

Status: a claim with a written proof, with the quoted equivalence of norms. This is Lemma 6.11.4. The proof of Lemma 6.11.4 had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check, made in Chapter 6, is kept in the proof below: no condition on the signs of the $\nu(\zeta_i)$. This text had no check by a second person. No outside expert has read it.

Lean: part 1 is `Singularity.T3RationalComplete.exists_coeff_bound` (tamnd/singularity-lean#775), in multiplicative form. Part 2 is `Singularity.T3RationalTaylor.valuation_hasse_le` and `exists_valuation_hasse_le` (tamnd/singularity-lean#821). No named hypothesis.

The idea. Part 1 says that the expansion along the $p$-basis cannot cancel much. This is the equivalence of two norms on a vector space of finite dimension over the complete field $\mathbb{F}^p$. For part 2, a Hasse derivative of $g$ is a sum of $p$-th powers of Hasse derivatives of the coefficients $a_\beta$, of a smaller order. Induction on the number of base $p$ digits of $\alpha$ costs $\kappa$ at each level, multiplied by $p$ each time. A level is reached only when $|\alpha|$ is large, so the total cost is linear in $|\alpha|$.

*Proof.* (1) The field $\mathbb{F}^p$ is complete by Lemma 7.2.2, part 1, and its valuation is not trivial. Fix a real number $\rho > 1$, and give $\mathbb{F}^p$ the absolute value $|a| = \rho^{-\nu(a)}$. The field $\mathbb{F}$ is a vector space over $\mathbb{F}^p$ with the basis $(\zeta^\beta)_{\beta < p}$. Define two norms on it: $\|v\|_1 = \rho^{-\nu(v)}$, and $\|v\|_2 = \max_\beta\rho^{-\nu(n_\beta\zeta^\beta)}$ for $v = \sum_\beta n_\beta\zeta^\beta$ with $n_\beta \in \mathbb{F}^p$. Both satisfy $\|av\| = |a|\|v\|$ for $a \in \mathbb{F}^p$ and the ultrametric inequality, and both vanish only at $0$. Two norms on a vector space of finite dimension over a complete field with a nontrivial absolute value are equivalent. This is quoted: N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2, and S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Section 2.3.3. So there is $K \ge 1$ with $\|v\|_2 \le K\|v\|_1$ for each $v$. Put $\kappa = \log_\rho K \ge 0$ and take logarithms to the base $\rho$. We get $\min_\beta\nu(n_\beta\zeta^\beta) \ge \nu(v) - \kappa$. Each $n_\beta$ is $a_\beta^p$ for some $a_\beta \in \mathbb{F}$.

(2) First we compute a Hasse derivative of an expansion. Let $g = \sum_{\beta < p}a_\beta^p\zeta^\beta$, and write $\alpha = \alpha' + p\alpha''$ with $\alpha' < p$, by division with remainder in each coordinate. We claim
$$\partial^{[\alpha]}g = \sum_{\beta < p}\binom{\beta}{\alpha'}(\partial^{[\alpha'']}a_\beta)^p\zeta^{\beta - \alpha'}.$$
By Lemma 7.4.3, parts 3 and 5,
$$T(g) = \sum_\beta T(a_\beta)^pT(\zeta)^\beta = \sum_\beta\Bigl(\sum_\gamma(\partial^{[\gamma]}a_\beta)^pZ^{p\gamma}\Bigr)\Bigl(\sum_{\mu \le \beta}\binom{\beta}{\mu}\zeta^{\beta - \mu}Z^\mu\Bigr).$$
A product of a term of the first sum and a term of the second sum contributes to $Z^\alpha$ when $p\gamma + \mu = \alpha$. Here $\mu \le \beta < p$, so the uniqueness of division with remainder gives $\mu = \alpha'$ and $\gamma = \alpha''$. This proves the formula.

Next, put $D(r) = \kappa(p^r - 1)/(p - 1)$ for $r \ge 0$. We show by induction on $r$ that for each $g \in \mathbb{F}$ and each $\alpha < p^r$
$$\nu(\partial^{[\alpha]}g) \ge \nu(g) - \nu(\zeta) \cdot \alpha - D(r).$$
For $r = 0$ we have $\alpha = 0$ and $D(0) = 0$, and the claim is $\nu(g) \ge \nu(g)$. Let $r \ge 1$ and $\alpha < p^r$. Then $\alpha'' < p^{r-1}$. A binomial coefficient is an integer, so its image in $\mathbb{F}$ is $0$ or a unit of the prime field, with the value $\infty$ or $0$. In the formula, the term of index $\beta$ has the value at least
$$p\nu(\partial^{[\alpha'']}a_\beta) + \nu(\zeta) \cdot (\beta - \alpha') \ge p\bigl(\nu(a_\beta) - \nu(\zeta) \cdot \alpha'' - D(r - 1)\bigr) + \nu(\zeta) \cdot \beta - \nu(\zeta) \cdot \alpha',$$
by the induction hypothesis for $a_\beta$. The right side is $\nu(a_\beta^p\zeta^\beta) - \nu(\zeta) \cdot \alpha - pD(r - 1)$, because $p\alpha'' + \alpha' = \alpha$. By part 1, $\nu(a_\beta^p\zeta^\beta) \ge \nu(g) - \kappa$. So each term, and so the sum, has the value at least $\nu(g) - \nu(\zeta) \cdot \alpha - \kappa - pD(r - 1)$. Finally $\kappa + pD(r - 1) = \kappa(p - 1 + p^r - p)/(p - 1) = D(r)$. All the steps are equalities or inequalities of real numbers, so the signs of the $\nu(\zeta_i)$ play no role.

Now let $\alpha \ne 0$, and let $r \ge 1$ be the least integer with $\alpha < p^r$. Then some $\alpha_i \ge p^{r-1}$, so $|\alpha| \ge p^{r-1}$. So $D(r) \le \kappa p^r/(p - 1) \le (\kappa p/(p - 1))|\alpha|$. With the claim this gives $\nu(\partial^{[\alpha]}g) \ge \nu(g) - \sum_i\alpha_i(\nu(\zeta_i) + \kappa p/(p - 1)) = \nu(g) - C \cdot \alpha$. For $\alpha = 0$ the bound is trivial. $\square$

### Automorphisms of a complete field

Taylor's formula $g(\zeta + \delta) = \sum_\alpha\partial^{[\alpha]}(g)\delta^\alpha$ now makes sense for small $\delta$. It defines an automorphism that moves the $p$-basis by $\delta$ and moves each element only a little.

**Theorem 7.4.5 (automorphisms of a complete field; Theorem 6.11.5).** Let $\mathbb{F}$, $\zeta$ and $C$ be as in Lemma 7.4.4. Let $\delta \in \mathbb{F}^{n+1}$, $\delta \ne 0$, with $\varepsilon = \min_i(\nu(\delta_i) - C_i) > 0$. For $g \in \mathbb{F}$ and $N \ge 0$ put
$$S_N(g) = \sum_{|\alpha| \le N}\partial^{[\alpha]}(g)\delta^\alpha, \qquad \varphi_\delta(g) = \lim_{N \to \infty}S_N(g).$$
Then the limit exists, and $\varphi_\delta$ is an automorphism of the valued field $\mathbb{F}$ over $k$. It maps $\zeta_i$ to $\zeta_i + \delta_i$ for each $i$, and $\nu(\varphi_\delta(g) - g) \ge \nu(g) + \varepsilon$ for each $g$. It is a homeomorphism of $\mathbb{F}$.

Status: a claim with a written proof. This is Theorem 6.11.5. The proof of Theorem 6.11.5 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3RationalComplete.TaylorData.exists_ringEquiv` and `Singularity.T3RationalComplete.exists_algEquiv` (tamnd/singularity-lean#775), over a perfect field $k$. The map is the limit of iterates of a Taylor step. In multiplicative form, the condition $K_c^2(K_c\eta)^{p-1} < 1$ with $v(\delta_i) \le \eta v(\zeta_i)$ replaces the condition $\nu(\delta_i) > C_i$. No named hypothesis.

The idea. By Lemma 7.4.4 the term of index $\alpha$ is smaller than $g$ by at least $\varepsilon|\alpha|$, so the series converges. The product formula for Hasse derivatives makes the partial sums almost multiplicative, and the error goes to $0$. A map that differs from the identity by a contracting additive map is bijective on a complete field: invert it by a geometric series.

*Proof.* Convergence. Let $g \ne 0$. Lemma 7.4.4 gives
$$\nu(\partial^{[\alpha]}(g)\delta^\alpha) \ge \nu(g) - C \cdot \alpha + \nu(\delta) \cdot \alpha = \nu(g) + \sum_i\alpha_i(\nu(\delta_i) - C_i) \ge \nu(g) + \varepsilon|\alpha|.$$
The difference $S_{N+1}(g) - S_N(g)$ is a finite sum of terms with $|\alpha| = N + 1$, so its value is at least $\nu(g) + \varepsilon(N + 1)$. So $(S_N(g))$ is a Cauchy sequence, and it has a limit $\varphi_\delta(g)$ in the complete field $\mathbb{F}$. Also $\nu(\varphi_\delta(g) - S_N(g)) \ge \nu(g) + \varepsilon(N + 1)$ for each $N$. For $N = 0$ we have $S_0(g) = g$, so $\nu(\varphi_\delta(g) - g) \ge \nu(g) + \varepsilon$. In particular $\nu(\varphi_\delta(g)) = \nu(g)$, and also $\nu(S_N(g)) \ge \nu(g)$ for each $N$.

Additivity. Each $S_N$ is additive and linear over $k$ by Lemma 7.4.3, part 4. Limits keep these properties. Also $\varphi_\delta(1) = 1$, and $\varphi_\delta(\zeta_i) = \zeta_i + \delta_i$ because $T(\zeta_i) = \zeta_i + Z_i$.

Products. Let $g, h \in \mathbb{F}^\times$ and $N \ge 0$. The product formula of Lemma 7.4.3, part 4, gives
$$S_N(gh) = \sum_{|\beta| + |\gamma| \le N}\partial^{[\beta]}(g)\partial^{[\gamma]}(h)\delta^{\beta + \gamma}, \qquad S_N(g)S_N(h) = \sum_{|\beta| \le N, |\gamma| \le N}\partial^{[\beta]}(g)\partial^{[\gamma]}(h)\delta^{\beta + \gamma}.$$
The second sum contains all terms of the first one. The extra terms have $|\beta| + |\gamma| > N$, so each has the value at least $\nu(g) + \varepsilon|\beta| + \nu(h) + \varepsilon|\gamma| \ge \nu(gh) + \varepsilon(N + 1)$. Next,
$$\varphi_\delta(g)\varphi_\delta(h) - S_N(g)S_N(h) = (\varphi_\delta(g) - S_N(g))\varphi_\delta(h) + S_N(g)(\varphi_\delta(h) - S_N(h)),$$
and both terms on the right have the value at least $\nu(gh) + \varepsilon(N + 1)$. The same holds for $\varphi_\delta(gh) - S_N(gh)$. Together, $\nu(\varphi_\delta(gh) - \varphi_\delta(g)\varphi_\delta(h)) \ge \nu(gh) + \varepsilon(N + 1)$ for each $N$, so $\varphi_\delta(gh) = \varphi_\delta(g)\varphi_\delta(h)$. So $\varphi_\delta$ is a ring homomorphism of the field $\mathbb{F}$ over $k$, and so it is injective.

Surjectivity. Put $\mathcal{N} = \varphi_\delta - \mathrm{id}$. It is additive, and $\nu(\mathcal{N}(u)) \ge \nu(u) + \varepsilon$ for each $u$. So $\mathcal{N}$ is continuous. Let $y \in \mathbb{F}$, and put $u_j = (-\mathcal{N})^j(y)$ for $j \ge 0$. Then $\nu(u_j) \ge \nu(y) + j\varepsilon$, so the series $g = \sum_{j \ge 0}u_j$ converges. We have $\sum_{j < N}\mathcal{N}(u_j) = -\sum_{j = 1}^Nu_j = y - \sum_{j = 0}^Nu_j$. Let $N \to \infty$ and use continuity: $\mathcal{N}(g) = y - g$. So $\varphi_\delta(g) = g + \mathcal{N}(g) = y$.

So $\varphi_\delta$ is a bijective ring homomorphism over $k$ that keeps the values. Its inverse keeps the values as well. So both are continuous, and $\varphi_\delta$ is an automorphism of the valued field $\mathbb{F}$ over $k$ and a homeomorphism. $\square$

For $\delta = 0$ we put $\varphi_\delta = \mathrm{id}$. Then the claims of Theorem 7.4.5 hold as well.

**Example 7.4.6 (Laurent series and a sharp bound).** Let $\mathbb{F} = k((x))$ with $\nu(x) = 1$. Then $\zeta = (x)$ is a $p$-basis, with $n = 0$, and we can take $\kappa = 0$ and $C_0 = 1$. The Hasse derivatives are $\partial^{[\alpha]}(x^j) = \binom{j}{\alpha}x^{j - \alpha}$ for all $j \in \mathbb{Z}$, and they act term by term on Laurent series. For $\nu(\delta) > 1$ the automorphism $\varphi_\delta$ is the substitution $g(x) \mapsto g(x + \delta)$. For $g = x^{-1}$ and $\delta = \lambda x$ with $\lambda \in k^\times$, the series of Theorem 7.4.5 diverges, although the substitution $x \mapsto (1 + \lambda)x$ is an automorphism for $\lambda \ne -1$. So the bound $\nu(\delta) > C_0$ cannot be lowered to $\nu(\delta) \ge C_0$ in this example.

Status: elementary. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* The field $k$ is perfect, so $\mathbb{F}^p = k((x^p))$, and $1, x, \dots, x^{p-1}$ is a basis of $\mathbb{F}$ over $\mathbb{F}^p$. So $(x)$ is a $p$-basis. For $a_\beta \in \mathbb{F}$ with $a_\beta \ne 0$, the value $\nu(a_\beta^px^\beta) = p\nu(a_\beta) + \beta$ is congruent to $\beta$ modulo $p$. So the nonzero terms of $\sum_{\beta < p}a_\beta^px^\beta$ have different values, and the value of the sum is the least of them. So $\kappa = 0$ works in Lemma 7.4.4, part 1, and $C_0 = \nu(x) + 0 = 1$.

The Taylor map $T$ is a ring homomorphism with $T(x) = x + Z$. So $T(x^j) = (x + Z)^j$ for $j \ge 0$, and $T(x^{-1}) = (x + Z)^{-1} = \sum_\alpha(-1)^\alpha x^{-1-\alpha}Z^\alpha$ in $\mathbb{F}[[Z]]$. Powers of this give $T(x^j) = (x + Z)^j$ for $j < 0$, with the binomial series. Its coefficients are $\binom{j}{\alpha}x^{j - \alpha}$. By Lemma 7.4.4, $\nu(\partial^{[\alpha]}g) \ge \nu(g) - \alpha$, so each $\partial^{[\alpha]}$ is continuous. Since it is additive and linear over $k$, it acts term by term on a convergent Laurent series. So for $\nu(\delta) > 1$ and $g = \sum_ja_jx^j$,
$$\varphi_\delta(g) = \sum_\alpha\sum_ja_j\binom{j}{\alpha}x^{j - \alpha}\delta^\alpha = \sum_ja_j(x + \delta)^j = g(x + \delta),$$
where the exchange of the sums is allowed because all terms tend to $0$ uniformly. For $g = x^{-1}$ and $\delta = \lambda x$, the term of index $\alpha$ is $(-1)^\alpha\lambda^\alpha x^{-1}$. All terms have the value $-1$, so the series diverges. On the other hand, $x \mapsto (1 + \lambda)x$ extends to an automorphism of $k((x))$ that keeps the values when $1 + \lambda \in k^\times$. $\square$

**Corollary 7.4.7 (moving a dense subfield into $F$; Corollary 6.11.6).** Let $(F, \nu)$ be in the Setting with $d = m + 1$. Let $\zeta = (\zeta_0, \dots, \zeta_m) \in \hat F^{m+1}$ be such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$ and $k(\zeta)$ is dense in $\hat F$. Then $\zeta$ is a $p$-basis of $\hat F$. There is $\zeta' \in F^{m+1}$ with $\nu(\zeta'_i) = \nu(\zeta_i)$ for each $i$ such that $k(\zeta')$ is dense in $F$. So HR($F$) holds with $x = (\zeta'_1, \dots, \zeta'_m)$ and $t = \zeta'_0$.

Status: a claim with a written proof. This is Corollary 6.11.6. The proof of Corollary 6.11.6 had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check, made in Chapter 6, is kept in the proof below: no normalization of the signs of the values. This text had no check by a second person. No outside expert has read it.

Lean: the first claim is `Singularity.T3RationalComplete.isPBasisFamily_of_dense` (tamnd/singularity-lean#778). The family $\zeta'$ and the automorphism are `exists_dense_algEquiv`, for a complete field with a dense subfield. The last step HR($F$) is `Singularity.T3RationalDense.hasRationalHenselianSubfield_of_dense_completion` (tamnd/singularity-lean#799). No named hypothesis.

The idea. Choose $\zeta'$ in $F$ very close to $\zeta$. The automorphism $\varphi_{\zeta' - \zeta}$ maps $k(\zeta)$ onto $k(\zeta')$, and an automorphism maps a dense subfield to a dense subfield.

*Proof.* The field $N = \hat F^p(\zeta)$ is finite over the complete field $\hat F^p$, so it is closed in $\hat F$ by (F1). It contains $k$ and $\zeta$, so it contains the dense subfield $k(\zeta)$. So $N = \hat F$. It has $m + 1$ generators over $\hat F^p$, and $[\hat F : \hat F^p] = p^{m+1}$. By Lemma 7.2.2, part 3, $\zeta$ is a $p$-basis of $\hat F$. In particular no $\zeta_i$ is $0$.

Let $C$ be as in Lemma 7.4.4 for $\mathbb{F} = \hat F$ and this $p$-basis. Since $\kappa \ge 0$, we have $C_i \ge \nu(\zeta_i)$. The field $F$ is dense in $\hat F$, so by (F5) there is $\zeta' \in F^{m+1}$ with $\nu(\zeta'_i - \zeta_i) > C_i$ for each $i$. Then $\nu(\zeta'_i - \zeta_i) > \nu(\zeta_i)$, so $\nu(\zeta'_i) = \nu(\zeta_i)$. Put $\delta = \zeta' - \zeta$, and let $\varphi = \varphi_\delta$ be the automorphism of Theorem 7.4.5. Since it fixes $k$ and sends $\zeta$ to $\zeta'$, it sends $k(\zeta)$ onto $k(\zeta')$.

Let $z \in \hat F$ and $\gamma \in \mathbb{R}$. Write $z = \varphi(w)$, and take $e \in k(\zeta)$ with $\nu(w - e) > \gamma$. Then $\nu(z - \varphi(e)) = \nu(\varphi(w - e)) = \nu(w - e) > \gamma$, and $\varphi(e) \in k(\zeta')$. So $k(\zeta')$ is dense in $\hat F$. By Lemma 3.45.5, part 3, it is dense in $F$. The values $\nu(\zeta'_1), \dots, \nu(\zeta'_m)$ are linearly independent over $\mathbb{Q}$. Theorem 7.4.2, part 2, gives HR($F$) with $x = (\zeta'_1, \dots, \zeta'_m)$ and $t = \zeta'_0$. $\square$

### Rational complete fields

**Definition 7.4.8 (rational coordinate system; Definition 6.11.7).** Let $(\mathbb{F}, \nu)$ be a rational complete field of rational rank $m$ (Definition 7.1.2, part 2). A family $(T, X_1, \dots, X_m)$ of elements of $\mathbb{F}$, algebraically independent over $k$, with $\nu(X_1), \dots, \nu(X_m)$ linearly independent over $\mathbb{Q}$ and $k(T, X)$ dense in $\mathbb{F}$, is a *rational coordinate system* of $\mathbb{F}$. When we use the family as a $p$-basis, we write $\zeta = (\zeta_0, \zeta_1, \dots, \zeta_m) = (T, X_1, \dots, X_m)$.

Lean: `Singularity.IsRationalCoordinateSystem k v E ζ` (on `main`), for a subfield $E$, with $\zeta_0 = T$ and $\zeta_i = X_i$. The case of this definition is $E = \mathbb{F}$. Lean asks that the values of $X_1, \dots, X_m$ are multiplicatively independent over $\mathbb{Z}$, which is the linear independence over $\mathbb{Q}$ of the additive values. The transport in the next paragraph, for an integer $\lambda \ge 1$, is `Singularity.T3StepCriterion.isRationalCoordinateSystem_map_iff` (tamnd/singularity-lean#690, on `main`).

So a rational complete field is the completion of a rational function field $k(T, X)$ with a valuation of the Setting. An isomorphism of valued fields over $k$ maps a rational coordinate system to a rational coordinate system. More generally, if $\sigma \colon \mathbb{F} \to \mathbb{F}'$ is an isomorphism of fields over $k$ with $\nu' \circ \sigma = \lambda\nu$ for a real number $\lambda > 0$, then $\sigma$ maps a rational coordinate system of $\mathbb{F}$ to one of $\mathbb{F}'$: algebraic independence is a property of fields over $k$, the values are multiplied by $\lambda$, and $\nu'(\sigma(z) - \sigma(e)) = \lambda\nu(z - e)$ carries density over.

**Theorem 7.4.9 (the completion decides HR; Theorem 6.11.8).** Let $(F, \nu)$ be in the Setting with $d = m + 1$.

1. HR($F$) holds if and only if $\hat F$ is a rational complete field of rational rank $m$.
2. Let $(F', \nu')$ be in the Setting with the same $m$ and with $d(F') = m + 1$. Let $\sigma \colon \hat F \to \hat F'$ be an isomorphism of fields over $k$ with $\nu' \circ \sigma = \lambda\nu$ for a real number $\lambda > 0$. Then HR($F$) holds if and only if HR($F'$) holds.

Status: a claim with a written proof. This is Theorem 6.11.8. The proof of Theorem 6.11.8 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: part 1 is `Singularity.T3RationalDense.hasRationalHenselianSubfield_iff_isRationalCompleteField`, and part 2 is `hasRationalHenselianSubfield_iff_of_algEquiv` (tamnd/singularity-lean#799). No named hypothesis.

The idea. HR($F$) gives a dense rational subfield of $\hat F$ by Theorem 7.4.2. Conversely, Corollary 7.4.7 moves a dense rational subfield of $\hat F$ into $F$.

*Proof.* (1) Let HR($F$) hold with $x$ and $t$. By Theorem 7.4.2, part 1, $k(x, t)$ is dense in $\hat F$. The henselization $k(x, t)^h$ is algebraic over $k(x, t)$, and $F$ embeds in it. So $F$ is algebraic over $k(x, t)$. Since $\operatorname{trdeg}_kF = m + 1$, the $m + 1$ elements $x, t$ are algebraically independent over $k$. The field $\hat F$ is complete, its valuation has rank one, and by (F4) it has the value group $\Gamma_F$, of rational rank $m$, and the residue field $k$. Thus $(t, x)$ is a rational coordinate system, and $\hat F$ is a rational complete field of rational rank $m$. For the converse, take a rational coordinate system $(T, X)$ of $\hat F$. Corollary 7.4.7 with $\zeta = (T, X)$ gives HR($F$).

(2) By the remark after Definition 7.4.8, $\sigma$ maps a rational coordinate system of $\hat F$ to one of $\hat F'$, and $\sigma^{-1}$ does the same in the other direction, with the factor $\lambda^{-1}$. The field $\hat F'$ is complete of rank one, with the residue field $k$ and the value group $\Gamma_{F'}$, of rational rank $m$. So $\hat F$ is rational if and only if $\hat F'$ is rational. Part 1 for $F$ and for $F'$ gives the claim. $\square$

So when $d = m + 1$, HR($F$) is a property of the valued field $\hat F$ over $k$, and even of its valuation up to a positive factor.

The next lemma prepares the step by a $p$-th root. In a rational complete field each element outside $\mathbb{F}^p$ can replace one coordinate in the $p$-basis. Then the automorphisms of Theorem 7.4.5 move it to an element of the dense subfield $k(T, X)$.

**Lemma 7.4.10 (the exchange and the ball; Lemma 6.11.9).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, let $\zeta = (T, X_1, \dots, X_m)$ be a rational coordinate system, and put $R = k(\zeta)$.

1. The family $\zeta$ is a $p$-basis of $\mathbb{F}$. The field $R$ is in the Setting, $\hat R = \mathbb{F}$, and $d(R) = m + 1$.
2. Let $g \in \mathbb{F}$ with $g \notin \mathbb{F}^p$. For $0 \le j \le m$ put $M_j = \mathbb{F}^p(\zeta_i : i \ne j)$. Then $g \notin M_j$ for some $j$. For each such $j$, the family $\zeta^{(j)}$ that we get from $\zeta$ when we replace $\zeta_j$ by $g$ is a $p$-basis of $\mathbb{F}$.
3. Let $g$ and $j$ be as in part 2, and let $C_g$ be the constant $C_j$ of Lemma 7.4.4 for the $p$-basis $\zeta^{(j)}$. Let $g' \in \mathbb{F}$ with $\nu(g' - g) > C_g$. Then there is an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ with $\varphi(g) = g'$, and $g' \notin \mathbb{F}^p$. The map $\varphi$ extends to an isomorphism of valued fields $\mathbb{F}(g^{1/p}) \to \mathbb{F}(g'^{1/p})$ over $k$ that maps $g^{1/p}$ to $g'^{1/p}$.
4. There is $g_0 \in R$ with $\nu(g_0 - g) > \max(C_g, \nu(g))$. For each such $g_0$ we have $\nu(g_0) = \nu(g)$ and $g_0 \notin R^p$. The field $R(g_0^{1/p})$ is in the Setting, its completion is $\mathbb{F}(g_0^{1/p})$, and $d(R(g_0^{1/p})) = m + 1$. So $\mathbb{F}(g^{1/p})$ is isomorphic, as a valued field over $k$, to the completion of the field $R(g_0^{1/p})$ of the Setting.

Here $\mathbb{F}(g^{1/p})$ lies in an algebraic closure of $\mathbb{F}$, with the unique extension of $\nu$ of (R1).

Status: a claim with a written proof. This is Lemma 6.11.9. The proof of Lemma 6.11.9 had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check, made in Chapter 6, is kept in the proof below: part 2 exchanges one element of the $p$-basis. This text had no check by a second person. No outside expert has read it.

Lean: the first claim of part 1 is `Singularity.T3RationalComplete.isPBasisFamily_of_dense` (tamnd/singularity-lean#778), and the claims on the Setting are `Singularity.T3RationalSetting.isT2Data_adjoin_range` and `isAnalyticCompletion_adjoin_range` (tamnd/singularity-lean#845). Part 2 is `Singularity.T3RationalComplete.IsPBasisFamily.exists_not_mem_adjoin` and `IsPBasisFamily.update` (tamnd/singularity-lean#778). Part 3 is `Singularity.T3RationalComplete.exists_algEquiv_apply_eq` (tamnd/singularity-lean#778), and the extension to $\mathbb{F}(g^{1/p})$ is `Singularity.T3RationalRoot.exists_algEquiv_root` and `exists_algEquiv_apply_eq_root` (tamnd/singularity-lean#807). Part 4 is `Singularity.T3RationalComplete.exists_mem_algEquiv_apply_eq` (tamnd/singularity-lean#778) and `Singularity.T3RationalRoot.exists_mem_algEquiv_root` (tamnd/singularity-lean#807), and with the claims on the Setting it is `Singularity.T3RationalSetting.exists_mem_setting_algEquiv_root` (tamnd/singularity-lean#845). No named hypothesis.

The idea. Expand $g$ along $\zeta$. Some monomial with $\zeta_j$ in it has a nonzero coefficient, and then $g$ can take the place of $\zeta_j$. In the new $p$-basis, $g$ is a coordinate, and the automorphism of Theorem 7.4.5 that moves only this coordinate maps $g$ to any $g'$ close enough to $g$. The dense subfield $R$ has such elements $g'$.

*Proof.* (1) The field $\mathbb{F}^p(\zeta)$ is finite over the complete field $\mathbb{F}^p$, so it is closed. It contains the dense subfield $R$, so it is $\mathbb{F}$. Since $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$ and $\zeta$ has $m + 1$ elements, Lemma 7.2.2, part 3, shows that $\zeta$ is a $p$-basis. The field $R$ is finitely generated over $k$ with the transcendence degree $m + 1$. It is dense in the complete field $\mathbb{F}$, so $\hat R = \mathbb{F}$, and by (F4) it has the value group $\Gamma_{\mathbb{F}}$, of rational rank $m$, and the residue field $k$. So $R$ is in the Setting, and $d(R) = m + 1$ because $[\hat R : \hat R^p] = p^{m+1}$.

(2) Write $g = \sum_{\beta < p}a_\beta^p\zeta^\beta$ as in (R2). Since $\zeta_i^p \in \mathbb{F}^p$, the field $M_j$ is spanned over $\mathbb{F}^p$ by the monomials $\zeta^\beta$ with $\beta < p$ and $\beta_j = 0$. So, by the uniqueness of the expansion, $g \in M_j$ exactly when $a_\beta = 0$ for each $\beta$ with $\beta_j \ne 0$. If $g$ were in every $M_j$, then $a_\beta = 0$ for each $\beta \ne 0$, and $g = a_0^p \in \mathbb{F}^p$. This is false, so $g \notin M_j$ for some $j$. Fix such a $j$. The family $(\zeta_i)_{i \ne j}$ is $p$-independent, as part of a $p$-basis, and $g \notin \mathbb{F}^p(\zeta_i : i \ne j)$. By Lemma 7.2.2, part 3, the family $\zeta^{(j)}$ is $p$-independent. It has $m + 1$ elements, so it is a $p$-basis.

(3) If $g' = g$, take $\varphi = \mathrm{id}$. Otherwise let $\delta$ have the entry $g' - g$ at the index $j$ and $0$ elsewhere. Then $\min_i(\nu(\delta_i) - C_i) = \nu(g' - g) - C_g > 0$. Theorem 7.4.5 for the $p$-basis $\zeta^{(j)}$ gives the automorphism $\varphi = \varphi_\delta$, and it maps the coordinate $g$ to $g + (g' - g) = g'$. An automorphism maps $\mathbb{F}^p$ onto $\mathbb{F}^p$, so $g' \notin \mathbb{F}^p$. Put $\theta = g^{1/p}$ and $\theta' = g'^{1/p}$. By (R1), $\mathbb{F}(\theta) \cong \mathbb{F}[Y]/(Y^p - g)$ and $\mathbb{F}(\theta') \cong \mathbb{F}[Y]/(Y^p - g')$. Applying $\varphi$ to the coefficients is a ring automorphism of $\mathbb{F}[Y]$ that maps $Y^p - g$ to $Y^p - g'$. So it induces an isomorphism of fields $\tilde\varphi \colon \mathbb{F}(\theta) \to \mathbb{F}(\theta')$ that extends $\varphi$ and maps $\theta$ to $\theta'$. Let $\nu'$ be the valuation of $\mathbb{F}(\theta')$. Then $\nu' \circ \tilde\varphi$ is a valuation of $\mathbb{F}(\theta)$, and on $\mathbb{F}$ it is $\nu \circ \varphi = \nu$. By the uniqueness in (R1), it is the valuation of $\mathbb{F}(\theta)$. So $\tilde\varphi$ respects the valuations.

(4) The field $R$ is dense in $\mathbb{F}$, so (F5) gives $g_0$. Then $\nu(g_0 - g) > \nu(g)$, so $\nu(g_0) = \nu(g)$. By part 3, $g_0 \notin \mathbb{F}^p$, so $g_0 \notin R^p$. Put $\theta_0 = g_0^{1/p}$. The field $\mathbb{F}(\theta_0)$ is finite over $\hat R = \mathbb{F}$, and $\mathbb{F}$ and $R(\theta_0)$ generate it. Lemma 7.4.1, parts 1 and 2, with $L = R$ and $L' = R(\theta_0)$, shows that $R(\theta_0)$ is in the Setting, that $\mathbb{F}(\theta_0)$ is its completion, and that $d(R(\theta_0)) = d(R) = m + 1$. Part 3 with $g' = g_0$ gives the last claim. $\square$

**Example 7.4.11 (the exchange in a field with $d = 2$).** Let $F = k(x, u)$ be the field of Example 7.2.22, with $m = 1$ and $d = 2$, and let $\mathbb{F} = \hat F$. Then $\mathbb{F}$ is a rational complete field of rational rank $1$ of the analytic regime, with the rational coordinate system $\zeta = (\zeta_0, \zeta_1) = (u, x)$. Here $M_0 = \mathbb{F}^p(x)$ and $M_1 = \mathbb{F}^p(u)$.

1. For $g = u + x$ both indices $j = 0$ and $j = 1$ work in Lemma 7.4.10, part 2.
2. For $g = x^pu$ only $j = 0$ works.

Status: elementary, from Example 7.2.22. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* The field $F$ is a rational function field over $k$ in $u$ and $x$, and $\nu(x) = 1$ is not $0$. The field $F$ is dense in $\mathbb{F}$, and $[\mathbb{F} : \mathbb{F}^p] = p^2$ because $d = 2$. So $(u, x)$ is a rational coordinate system, and $\mathbb{F}$ is of the analytic regime. By Lemma 7.4.10, part 1, $(u, x)$ is a $p$-basis of $\mathbb{F}$, so the monomials $u^ax^b$ with $a, b < p$ are a basis over $\mathbb{F}^p$.

(1) The expansion of $u + x$ has the nonzero coefficients at $u^1x^0$ and at $u^0x^1$. The first monomial involves $\zeta_0 = u$, so $g \notin M_0$. The second involves $\zeta_1 = x$, so $g \notin M_1$.

(2) We have $x^p \in \mathbb{F}^p$, so $x^pu \in \mathbb{F}^p(u) = M_1$. The expansion of $x^pu$ has the single monomial $u^1x^0$ with the coefficient $x^p$, so $x^pu \notin M_0$. $\square$

In part 2, Proposition 7.4.28 below shows that $x^pu$ is a good element: $\mathbb{F}^p(x^pu) = \mathbb{F}^p(u)$, and $u$ is a coordinate.

### The base change by roots of x

We now restate the results of Section 6.9. They give a subfield of $F$ for which HR holds. Fix the data for the rest of this part.

Let $(F, \nu)$ be in the Setting, and let $\Omega$ be the completion of an algebraic closure of $\hat F$, as in Section 7.2. It is algebraically closed by (F6). It is complete of rank one, so it is henselian by (F2). An algebraically closed field is perfect, so each element of $\Omega$ has exactly one $p^n$-th root in $\Omega$ for each $n \ge 0$.

Let $x = (x_1, \dots, x_m) \in F^m$ have values that are linearly independent over $\mathbb{Q}$, and put $K = k(x)$. Two different monomials $x^\alpha$ and $x^{\alpha'}$, with $\alpha, \alpha' \in \mathbb{Z}^m$, have different values. So the value of a nonzero polynomial in $x$ over $k$ is the least value of its terms, and the polynomial is not $0$ in $F$. Thus $x$ is algebraically independent over $k$, and $\Gamma_K = \sum_i\mathbb{Z}\nu(x_i)$. If $f/g$ has the value $0$, with polynomials $f, g$, then the terms of least value of $f$ and $g$ are $\lambda x^\alpha$ and $\mu x^\alpha$ with the same $\alpha$, and $f/g - \lambda/\mu$ has a positive value. So the residue field of $K$ is $k$. The group $\Gamma_F$ has the rational rank $m$, so $\Gamma_F/\Gamma_K$ is a torsion group, and $\operatorname{trdeg}_KF = 1$. We say that $F | K$ is *separable* if there is $t \in F$, transcendental over $K$, such that $F$ is finite and separable over $K(t)$.

For $n \ge 0$ we put
$$u = x^{1/p^n}, \quad K_n = k(u), \quad F_n = F(u), \quad E_n = F^{p^n}(x), \quad \varphi_n(a) = a^{p^n} \text{ for } a \in \Omega.$$
When $n$ is fixed, $u$ always means $x^{1/p^n}$. The field $k$ is perfect, so $k \subseteq F^{p^n}$, and $E_n$ is the field $k(x).F^{p^n}$ that $k(x)$ and $F^{p^n}$ generate. We have $K_0 = K$ and $F_0 = E_0 = F$. Also $E_n \subseteq F$, and $E_n \subseteq E_r$, $K_r \subseteq K_n$ and $F_r \subseteq F_n$ for $r \le n$. So $F_n$ is a finite extension of $F$, and $E_n$ is a subfield of $F$ of finite index. The map $\varphi_n$ joins the two: it maps $F_n$ onto $E_n$.

For a field $L \subseteq \Omega$ in the Setting, $y \in L^m$ and $t \in L$, we say that *HR($L$) holds with $(y, t)$* if $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$ and there is an embedding of $L$ in $k(y, t)^h$ over $k(y, t)$ that respects the valuations.

**Lemma 7.4.12 (the Frobenius map; Lemma 6.9.1).** Let $n \ge 0$.

1. The map $\varphi_n$ is an automorphism of the field $\Omega$ with $\nu \circ \varphi_n = p^n\nu$, and it is a homeomorphism. It maps $K_n$ onto $K$ and $F_n$ onto $E_n$. If $L \subseteq \Omega$ is in the Setting, then so is $\varphi_n(L)$. The fields $F_n$ and $E_n$ are in the Setting. We have $\hat K_n = \hat K(u)$, $\hat F_n = \hat F(u)$, $\varphi_n(\hat K_n) = \hat K$, $\varphi_n(\hat F_n) = \hat E_n$ and $d(F_n) = d(E_n) = d$. The field $\Omega$ is the completion of an algebraic closure of $\hat F_n$, and also of $\hat E_n$.
2. Let $H \subseteq \Omega$ be a henselian subfield, and let $E \subseteq H$ be a subfield. Then $h_H(E) = h_\Omega(E)$. A subfield $A \subseteq \Omega$ is henselian if and only if $\varphi_n(A)$ is henselian. For each subfield $E \subseteq \Omega$ we have $\varphi_n(h_\Omega(E)) = h_\Omega(\varphi_n(E))$.
3. Let $L \subseteq \Omega$ be in the Setting, and let $y \in L^m$ and $t \in L$. Then HR($L$) holds with $(y, t)$ if and only if $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$ and $L \subseteq h_\Omega(k(y, t))$.
4. In part 3, HR($L$) holds with $(y, t)$ if and only if HR($\varphi_n(L)$) holds with $(\varphi_n(y), \varphi_n(t))$. In particular, HR($F_n$) holds if and only if HR($E_n$) holds.
5. Let $t \in F$ be such that $F | K(t)$ is finite and separable. Then $F_n | K_n(t)$ is finite and separable, and $E_n | K(t^{p^n})$ is finite and separable. So if $F | K$ is separable, then $F_n | K_n$ and $E_n | K$ are separable.

Status: a claim with a written proof. This is Lemma 6.9.1. Parts of the proof of Lemma 6.9.1 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Part 2 has a new proof here. It replaces a fact that the earlier proof in Chapter 6 used without proof (Remark 7.4.34). This text had no check by a second person. No outside expert has read it.

Lean: parts 1 to 4 are in the module `T3FrobeniusLink` (tamnd/singularity-lean#832). The key step of part 1 is `Singularity.T3FrobeniusLink.mem_adjoin_iff_pow_mem`: for a perfect $k$, $\varphi_n$ maps $k(S)$ onto $k(S^{p^n})$. Part 2 is `isHenselianIn_iff_pow` and `mem_henselization_iff_pow`. Part 3 is the definition `HRWith`. Part 4 is `hrWith_frobenius_iff` and `exists_hrWith_frobenius_iff`, and with part 1 it gives $\varphi_n(F_n) = E_n$ and the equivalence of HR($F_n$) and HR($E_n$), `map_closure_eq_towerField` and `hrWith_closure_iff_towerField`. Part 5 for $E_n$ is `Singularity.T3SeparableTower.IsSeparatingWith.towerField_isSeparable` (tamnd/singularity-lean#794). No named hypothesis. The other claims of part 1 are not in Lean.

The idea. The Frobenius map is an isomorphism of fields that multiplies all values by $p^n$. Each notion that we use is defined by fields and by inequalities between values, so it is carried along. The henselian property is the uniqueness of extensions of the valuation, and a positive factor does not change uniqueness.

*Proof.* (1) The map $\varphi_n$ is a ring homomorphism, because $\Omega$ has the characteristic $p$. It is injective, as each ring homomorphism of a field, and it is onto, because $\Omega$ is perfect. We have $\nu(\varphi_n(a) - \varphi_n(b)) = \nu((a - b)^{p^n}) = p^n\nu(a - b)$. So $\varphi_n$ and its inverse are continuous. The field $k$ is perfect, so $\varphi_n(k) = k$. Hence $\varphi_n(k(u)) = k(x) = K$ and $\varphi_n(F(u)) = F^{p^n}(x) = E_n$.

Let $L \subseteq \Omega$ be in the Setting, and put $L_1 = \varphi_n(L)$. The map $\varphi_n$ is an isomorphism of fields from $L$ onto $L_1$ that maps $k$ onto $k$. So $L_1$ is finitely generated over $k$ with the transcendence degree $m + 1$. Its valuation is trivial on $k$, and its value group is $p^n\Gamma_L$, which has the rational rank $m$. The map $\varphi_n$ maps the valuation ring of $L$ onto that of $L_1$, and the maximal ideal onto the maximal ideal. So it induces an isomorphism of the residue fields. The residue field of $L$ is the image of $k$, so the residue field of $L_1$ is the image of $\varphi_n(k) = k$. So $L_1$ is in the Setting.

The field $\hat F(u)$ is finite over $\hat F$, because $u_i^{p^n} = x_i \in F$, and it is generated by $\hat F$ and $F_n$. Lemma 7.4.1, parts 1 and 2, with $L = F$, $L' = F_n$ and $M = \hat F(u)$, shows that $F_n$ is in the Setting, that $\hat F_n = \hat F(u)$, and that $d(F_n) = d$. In the same way Lemma 7.4.1, part 1, with $L = K$, $L' = K_n$ and $M = \hat K(u)$ gives $\hat K_n = \hat K(u)$. The field $E_n = \varphi_n(F_n)$ is in the Setting by the previous paragraph. A homeomorphism maps the closure of a set onto the closure of the image. So $\varphi_n(\hat K_n) = \hat K$ and $\varphi_n(\hat F_n) = \hat E_n$. The map $\varphi_n$ is an isomorphism of fields from $\hat F_n$ onto $\hat E_n$, and such a map keeps the degree over the subfield of $p$-th powers. So $d(E_n) = d(F_n) = d$.

Let $\bar F$ be the set of the elements of $\Omega$ that are algebraic over $\hat F$. It is a field, and it is algebraically closed, because a root in $\Omega$ of a polynomial over $\bar F$ is algebraic over $\hat F$. By the choice of $\Omega$, it is the completion of $\bar F$. The field $\hat F_n = \hat F(u)$ is finite over $\hat F$, so $\hat F_n \subseteq \bar F$, and $\bar F$ is algebraic over $\hat F_n$. Next, $F$ is finitely generated over $k$, and the $p^n$-th power of each generator lies in $E_n$. So $F = E_n(a_1, \dots, a_r)$ with each $a_i$ algebraic over $E_n$. By (F1) the field $\hat E_n(a_1, \dots, a_r)$, which is finite over $\hat E_n$, is closed in $\Omega$. It lies in $\hat F$ and contains $F$, so it equals $\hat F$. Thus $\hat F$ is finite over $\hat E_n$, and $\bar F$ is algebraic over $\hat E_n$. Hence $\bar F$ is an algebraic closure both of $\hat F_n$ and of $\hat E_n$, and $\Omega$ is a completion of $\bar F$.

(2) We use Lemma 3.52.1, part 1: $h_H(E)$ is the least henselian subfield of $H$ that contains $E$. The field $h_\Omega(E)$ is henselian, it contains $E$, and it lies in $H$, because $H$ is a henselian subfield of $\Omega$ that contains $E$. So $h_H(E) \subseteq h_\Omega(E)$. The field $h_H(E)$ is a henselian subfield of $\Omega$ that contains $E$, so $h_\Omega(E) \subseteq h_H(E)$.

For the second claim we use the definition of a henselian field (Volume 3, Definition 3.1.3): the valuation has exactly one extension to each algebraic extension field. Let $A \subseteq \Omega$ be a subfield, put $A_1 = \varphi_n(A)$, and assume that $A_1$ is henselian. Let $A'$ be an algebraic extension field of $A$, and let $w$ and $w'$ be two extensions of $\nu|_A$ to $A'$. Transport the field structure along $\varphi_n$: there are a field $A''$ and an isomorphism of fields $\psi \colon A' \to A''$ that extends $\varphi_n|_A$. Then $A''$ is algebraic over $A_1$. The maps $p^nw \circ \psi^{-1}$ and $p^nw' \circ \psi^{-1}$ are valuations of $A''$. For $a \in A$ they give $p^nw(a) = p^n\nu(a) = \nu(\varphi_n(a))$. So both extend the valuation of $A_1$. Since $A_1$ is henselian, they are equal, and so $w = w'$. So $A$ is henselian. The converse is the same argument for $\varphi_n^{-1}$, with the factor $p^{-n}$ in place of $p^n$.

The map $A \mapsto \varphi_n(A)$ is a bijection on the set of the subfields of $\Omega$, it keeps inclusions, and it keeps the henselian subfields by the claim just proved. Let $E \subseteq \Omega$ be a subfield. Then $\varphi_n(h_\Omega(E))$ is a henselian subfield that contains $\varphi_n(E)$, so it contains $h_\Omega(\varphi_n(E))$. Also $\varphi_n^{-1}(h_\Omega(\varphi_n(E)))$ is a henselian subfield that contains $E$, so it contains $h_\Omega(E)$. Apply $\varphi_n$ to the second inclusion. We get $\varphi_n(h_\Omega(E)) = h_\Omega(\varphi_n(E))$.

(3) Let HR($L$) hold with $(y, t)$, with the embedding $\tau$. Lemma 3.52.1, part 4, for $H = \Omega$, $E_1 = k(y, t)$, $E_2 = L$ and $\tau$, gives $L \subseteq h_\Omega(k(y, t))$. Conversely, let the values of $y$ be linearly independent over $\mathbb{Q}$, and let $L \subseteq h_\Omega(k(y, t))$. By definition, $h_\Omega(k(y, t))$ is the image of an embedding $\iota$ of $k(y, t)^h$ in $\Omega$ over $k(y, t)$ that respects the valuations. The restriction of $\iota^{-1}$ to $L$ is the embedding that HR($L$) asks for.

(4) We have $\nu(\varphi_n(y_i)) = p^n\nu(y_i)$, so the values of $\varphi_n(y)$ are linearly independent over $\mathbb{Q}$ exactly when those of $y$ are. Since $\varphi_n(k) = k$, we have $\varphi_n(k(y, t)) = k(\varphi_n(y), \varphi_n(t))$. The map $\varphi_n$ is bijective, so part 2 gives: $L \subseteq h_\Omega(k(y, t))$ if and only if $\varphi_n(L) \subseteq h_\Omega(k(\varphi_n(y), \varphi_n(t)))$. Both $L$ and $\varphi_n(L)$ are in the Setting by part 1, so part 3 applies to both. For the last claim, HR($F_n$) with $(y, t)$ gives HR($E_n$) with $(\varphi_n(y), \varphi_n(t))$, and HR($E_n$) with $(y', t')$ gives HR($F_n$) with $(\varphi_n^{-1}(y'), \varphi_n^{-1}(t'))$, whose entries lie in $F_n$.

(5) The field $F$ is algebraic over $K(t)$ and has the transcendence degree $m + 1$ over $k$, so $t$ is transcendental over $K$. Since $K_n$ is algebraic over $K$, the element $t$ stays transcendental over $K_n$. Write $F = K(t)(a_1, \dots, a_r)$ with each $a_i$ separable over $K(t)$. Then $F_n = K_n(t)(a_1, \dots, a_r)$, and each $a_i$ is separable over the larger field $K_n(t)$. So $F_n | K_n(t)$ is finite and separable. The isomorphism $\varphi_n$ maps $F_n$ onto $E_n$ and $K_n(t)$ onto $K(t^{p^n})$, so $E_n | K(t^{p^n})$ is finite and separable. Here $t^{p^n} \in E_n$, and it is transcendental over $K$. $\square$

### Two quoted theorems

The proof of Theorem 7.4.19 rests on two theorems from the literature. We quote them word for word. [Tem13] is the paper of Temkin on inseparable local uniformization, and we give the page numbers of its arXiv version. The quotes keep the letters of the papers, which are not the letters of this section. For instance, in the quote of Temkin, $k$ is a complete field and $x$ is a point of a curve.

We first collect the notions of [Tem13] that the quote uses. An analytic field is a field that is complete for a real valuation, written as an absolute value $|\cdot|$ [Tem13, p. 9]. For our valued fields of rank one we take $|a| = e^{-\nu(a)}$. An extension $l/k$ of analytic fields is transcendentally immediate if the extension of the residue fields is algebraic and $|l^\times|/|k^\times|$ is a torsion group [Tem13, p. 9]. A point $x$ of an analytic curve has a completed residue field $\mathcal{H}(x)$. On p. 38 of [Tem13] we read: "$x \in C$ is a terminal point if it is either of type 4 or of type 1. Thus, $x$ is terminal if and only if $\mathcal{H}(x)/k$ is transcendentally immediate." By Definition 3.1.2 of [Tem13, p. 32], "the number $\min_{x \in X}[\mathcal{H}(x) : k]$" is the $k$-degree of $X$, and "$X$ is called split if its degree is 1, i.e. $X$ has a $k$-point". An $l$-split disc is a disc that is "(i.e. is defined over $l$ and split)" [Tem13, p. 33].

**Theorem 7.4.13 (Temkin [Tem13, Theorem 3.2.6], quoted; Theorem 6.9.2).** "Let $k$ be an equicharacteristic analytic field, $g : \overline C \to C$ be a morphism of rig-smooth $k$-analytic curves and $x \in C$ be a terminal point with a finite fiber $g^{-1}(x) = \{x_1, \dots, x_n\}$. Then there exists a finite purely inseparable extension $k'/k$, finite separable $k'$-fields $l_1, \dots, l_n$ and an affinoid neighborhood $C'$ of $x$ such that each $C'_i \otimes_k k'$ is isomorphic to an $l_i$-split disc, where $C'_i$ is the connected component of $g^{-1}(C')$ that contains $x_i$." [Tem13, p. 42]

Status: quoted. This is Theorem 6.9.2. A reader of the project who did not write Section 6.9 compared the quote with the paper. The proof in the paper was not checked line by line. This text had no check by a second person.

Lean: not proved. It enters Lean as the named hypothesis `Singularity.T3QuotedInputs.TemkinSplitDisc` (tamnd/singularity-lean#849), in the form for fields that Steps 1 and 3 of the proof of Proposition 7.4.15 use. This hypothesis also holds the facts (A1) to (A6). The fact (A1) alone is proved: `Singularity.T3CurveFacts.exists_smooth_model` (tamnd/singularity-lean#853), with a curve given by its transcendence degree $1$.

In [Tem13] the theorem has two more sentences: one on points that are not critical, and one on a choice of $k'$ inside a dense subfield. We do not use them. Step 2 of the proof of Proposition 7.4.15 finds a field of our form that contains $k'$ without them.

**Theorem 7.4.14 (Knaf and Kuhlmann [KK05, Theorem 3.4], quoted; Theorem 6.9.4).** "Assume that $(F|K, P)$ is a valued function field without transcendence defect such that $FP|KP$ is a separable extension, $(K, P)$ is a defectless field and $v_PF/v_PK$ is torsion-free. Then $(F|K, P)$ is inertially generated, by which we mean that there is a transcendence basis $T = \{x_1, \dots, x_\rho, y_1, \dots, y_\tau\}$ such that a) $v_PF = v_PK \oplus \mathbb{Z}v_Px_1 \oplus \dots \oplus \mathbb{Z}v_Px_\rho$, b) $y_1P, \dots, y_\tau P$ is a separating transcendence basis of $FP|KP$, c) $(F, P)$ lies in the absolute inertia field of $(K(T), P)$."

Status: quoted. This is Theorem 6.9.4, and it is Theorem 2.6.5 of this handbook. A reader of the project who did not write Section 6.9 compared the quote with the paper. The proof in the paper was not checked line by line. This text had no check by a second person.

Lean: not proved. It enters Lean as the named hypothesis `Singularity.T3QuotedInputs.KnafKuhlmannTrivialBase` (tamnd/singularity-lean#849), over a base that is trivially valued and algebraically closed. This is the form that the proof of Lemma 7.4.17 uses.

We also use one sentence from the text after Theorem 2.6.5: "If the residue field is algebraically closed, then the absolute inertia field of $K(T)$ is its henselization." The notions of a defectless field and of a valued function field without transcendence defect are those of Volume 5, Section 2.2. A field with the trivial valuation is defectless.

### Six standard facts on curves

The proof of Proposition 7.4.15 needs six facts from the theory of analytic curves over complete fields. They are standard. We state them in the form that we use, we do not prove them, and we did not check them against a textbook. In this list, $F | K$ is separable and $n \ge 0$.

- (A1) The field $F$ is the fraction field of a $K$-algebra $A \subseteq F$ of finite type such that $\operatorname{Spec}A$ is a smooth curve over $K$.
- (A2) For such an $A$, the analytic space $C$ attached to $\operatorname{Spec}(A \otimes_K\hat K)$ is a rig-smooth $\hat K$-analytic curve.
- (A3) The map $A \otimes_K\hat K \to \hat F$, $a \otimes b \mapsto ab$, and the absolute value $|y| = e^{-\nu(y)}$ of $\hat F$ define a point $x_\nu$ of $C$. Its completed residue field $\mathcal{H}(x_\nu)$ is $\hat F$, as a field over $\hat K$. Each affinoid domain of $C$ that contains $x_\nu$ gives the same field.
- (A4) Let $D$ be an affinoid domain of $C$ with $x_\nu \in D$. Over $x_\nu$ the base change $D \otimes_{\hat K}\hat K_n$ has exactly one point $x'$, and $\mathcal{H}(x')$ is $\hat F_n = \hat F(u)$, as a field over $\hat K_n$. For a field $k'$ with $\hat K \subseteq k' \subseteq \hat K_n$, the base change to $\hat K_n$ can be made in two steps: $D \otimes_{\hat K}\hat K_n = (D \otimes_{\hat K}k') \otimes_{k'}\hat K_n$.
- (A5) Let $\hat K \subseteq k' \subseteq \hat K_n$, and let $l'$ be a finite separable field extension of $k'$. Then the ring $l = l' \otimes_{k'}\hat K_n$ is a field, and it is finite and separable over $\hat K_n$. The base change to $\hat K_n$ of an $l'$-split disc is an $l$-split disc.
- (A6) Let $D$ be an $l$-split disc with the coordinate $T$, seen as an analytic space over $\hat K_n$, and let $x'$ be a point of $D$. Then $l$ embeds in $\mathcal{H}(x')$ over $\hat K_n$, and $\mathcal{H}(x')$ is the closure of $l(T(x'))$. Here $T(x')$ is the image of $T$ in $\mathcal{H}(x')$.

### The split disc and its coordinate

Temkin's theorem says: after a purely inseparable extension of the complete base field, a neighbourhood of our point is a disc. The completed residue field of a point of a disc is the closure of $l(T)$ for a field of constants $l$ and a coordinate $T$. The next proposition puts this into the language of fields. The base extension becomes the step from $\hat K$ to $\hat K_n$.

**Proposition 7.4.15 (the split disc; Proposition 6.9.5).** Let $F | K$ be separable, and assume that $F \not\subseteq C_x$. Then there is $n_0 \ge 0$ with this property. For each $n \ge n_0$ there are a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$, finite and separable over $\hat K_n$, and an element $T \in \hat F_n$, transcendental over $l$, such that $\hat F_n$ is the closure of $l(T)$ and $\operatorname{dist}(T, \tilde l) < \infty$.

Status: a claim with a written proof, with the quoted input of Theorem 7.4.13 and the standard facts (A1) to (A6). This is Proposition 6.9.5. The proof of Proposition 6.9.5 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3SplitDisc.exists_splitDisc` (tamnd/singularity-lean#873), with the named hypothesis `Singularity.T3QuotedInputs.TemkinSplitDisc`. This hypothesis states Theorem 7.4.13 with the facts (A1) to (A6), and it covers Steps 1 and 3 of the proof. Steps 2 and 4 are proved. Step 4 uses `isLimit_of_isIntegral`: an element that is algebraic over a field in the closure of an algebraically closed field $A$ lies in the closure of $A$.

The idea. Apply Temkin's theorem to the identity map of the curve $C$ and the point $x_\nu$. The point is terminal because the value group of $\hat F$ over $\hat K$ is torsion and the residue fields are equal. A finite purely inseparable extension of $\hat K$ lies in $\hat K_n$ for large $n$, since the Frobenius map moves it into $\hat K$. The two last claims hold because otherwise $F$ would lie in $C_x$.

*Proof.* Step 1: the hypotheses of Theorem 7.4.13. In the theorem we take $\hat K$ for $k$, the curve $C$ of (A2) for both $C$ and $\overline C$, the identity map for $g$, and the point $x_\nu$ of (A3) for $x$. The field $\hat K$ is complete for the valuation $\nu$ of rank one, so with $|a| = e^{-\nu(a)}$ it is an analytic field. It is equicharacteristic, because the field and its residue field $k$ have the same characteristic $p$. The curve $C$ is rig-smooth by (A1) and (A2). By (A3), $\mathcal{H}(x_\nu) = \hat F$. By (F4), $\hat F$ has the value group $\Gamma_F$ and the residue field $k$, and $\hat K$ has the value group $\Gamma_K$ and the residue field $k$. So the residue field extension is trivial, and $|\hat F^\times|/|\hat K^\times|$ is isomorphic to $\Gamma_F/\Gamma_K$, a torsion group. So $\hat F/\hat K$ is transcendentally immediate, and $x_\nu$ is terminal by the sentence of [Tem13, p. 38] quoted above. The fibre of the identity over $x_\nu$ is the one point $x_\nu$. So Theorem 7.4.13 applies, with one point in the fibre. It gives a finite purely inseparable extension $k'$ of $\hat K$, a finite separable extension $l'$ of $k'$, and an affinoid neighbourhood $C'$ of $x_\nu$, such that $C'_1 \otimes_{\hat K}k'$ is isomorphic to an $l'$-split disc, where $C'_1$ is the connected component of $C'$ that contains $x_\nu$.

Step 2: the field $k'$ lies in $\hat K_n$. The field $k'$ is algebraic over $\hat K$, and $\Omega$ is algebraically closed, so we may take $k' \subseteq \Omega$. Here $k'$ is a finite purely inseparable extension of $\hat K$. So $k'$ has finitely many generators over $\hat K$, and for each generator $a$ some power $a^{p^e}$ lies in $\hat K$. Take $n_0$ larger than all these $e$. Then $\varphi_{n_0}$ maps each generator into $\hat K$, so $\varphi_{n_0}(k') \subseteq \hat K = \varphi_{n_0}(\hat K_{n_0})$ by Lemma 7.4.12, part 1. Since $\varphi_{n_0}$ is injective, $k' \subseteq \hat K_{n_0}$. For $n \ge n_0$ we have $\hat K_{n_0} \subseteq \hat K_n$, so $k' \subseteq \hat K_n$.

Step 3: the disc over $\hat K_n$. Fix $n \ge n_0$. By (A4) and (A5), $C'_1 \otimes_{\hat K}\hat K_n = (C'_1 \otimes_{\hat K}k') \otimes_{k'}\hat K_n$ is isomorphic to an $l$-split disc $D$, with $l = l' \otimes_{k'}\hat K_n$ finite and separable over $\hat K_n$. Let $x'$ be the point over $x_\nu$. By (A3) and (A4), $\mathcal{H}(x')$ is $\hat F_n$ as a field over $\hat K_n$. By (A6), $l$ embeds in $\mathcal{H}(x')$ over $\hat K_n$, and $\mathcal{H}(x')$ is the closure of $l(T(x'))$ for the coordinate $T$ of $D$. We carry $l$ and $T(x')$ into $\hat F_n$. We get a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$, finite and separable over $\hat K_n$, and $T \in \hat F_n$ with $\hat F_n$ the closure of $l(T)$.

Step 4: $T$ is transcendental over $l$ and $\operatorname{dist}(T, \tilde l) < \infty$. The field $K_n$ is algebraic over $K$, so $\hat K_n$ lies in $C_x$, the closure of $\tilde K$. The field $C_x$ is algebraically closed (Section 7.2) and closed. The field $l$ is algebraic over $\hat K_n$, so $\tilde l \subseteq C_x$. If $T$ were algebraic over $l$, then $T \in \tilde l \subseteq C_x$. If $\operatorname{dist}(T, \tilde l) = \infty$, then $T$ is a limit of elements of $\tilde l$, so again $T \in C_x$. In both cases $l(T) \subseteq C_x$, so its closure $\hat F_n$ lies in $C_x$, and $F \subseteq C_x$. This contradicts the hypothesis. $\square$

The coordinate $T$ lies in $\hat F_n$, not in $F_n$. The next lemma says that a small change of $T$ does not matter.

**Lemma 7.4.16 (moving the coordinate; Lemma 6.9.6).** Let $l \subseteq \Omega$ be a subfield, let $T \in \Omega$ with $\rho = \operatorname{dist}(T, \tilde l) < \infty$, and let $L$ be the closure of $l(T)$. Let $T' \in L$ with $\nu(T' - T) > \rho$. Then $T$ and $T'$ are transcendental over $l$, the closure of $l(T')$ is $L$, and $\operatorname{dist}(T', \tilde l) = \rho$.

Status: a claim with a written proof. This is Lemma 6.9.6. The proof of Lemma 6.9.6 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3MoveCoordinate.closure_adjoin_eq` (tamnd/singularity-lean#896). No named hypothesis. The proof repeats the estimate of one step inside the closure, in place of the extension of $\sigma$ by continuity.

The idea. Each polynomial over $l$ splits into linear factors over $\tilde l$. Since $T'$ is closer to $T$ than $T$ is to any root, each factor keeps its value, and so does each rational function. So $T \mapsto T'$ gives an isometric embedding of $L$ into the closure of $l(T')$. It differs from the identity by a contracting map, and a geometric series shows that it is onto.

*Proof.* If $T$ were algebraic over $l$, then $T \in \tilde l$ and $\rho = \infty$. So $T$ is transcendental over $l$. If $T' = T$, we are done. Let $T' \ne T$, and put $h = T' - T$ and $\delta = \nu(h) - \rho > 0$. For each $c \in \tilde l$ we have $\nu(T - c) \le \rho < \nu(h)$, so $\nu(T' - c) = \nu(T - c)$. Taking the supremum over $c$ gives $\operatorname{dist}(T', \tilde l) = \rho$, and so $T'$ is transcendental over $l$ as well.

Let $f \in l[X]$, $f \ne 0$. Over the algebraically closed field $\tilde l$ we write $f = a\prod_{i=1}^r(X - c_i)$. Each quotient $(T' - c_i)/(T - c_i) = 1 + h/(T - c_i)$ has the form $1 + \epsilon_i$ with $\nu(\epsilon_i) \ge \nu(h) - \rho = \delta$. A product of such factors is again $1 + \epsilon$ with $\nu(\epsilon) \ge \delta$. So $f(T') = f(T)(1 + \epsilon)$ and
$$\nu(f(T') - f(T)) \ge \nu(f(T)) + \delta, \qquad \nu(f(T')) = \nu(f(T)).$$
Let $\sigma \colon l(T) \to l(T')$ be the isomorphism over $l$ with $\sigma(T) = T'$. For $w = f(T)/g(T)$ we have $\sigma(w) = w(1 + \epsilon_f)/(1 + \epsilon_g)$ with $\nu(\epsilon_f), \nu(\epsilon_g) \ge \delta$. So $\nu(\sigma(w) - w) \ge \nu(w) + \delta$ and $\nu(\sigma(w)) = \nu(w)$. In particular $\sigma$ keeps the distances: $\nu(\sigma(a) - \sigma(b)) = \nu(a - b)$. So it extends by continuity to an isometric embedding $\hat\sigma$ of $L$ into the closure $L'$ of $l(T')$. The bound $\nu(\hat\sigma(w) - w) \ge \nu(w) + \delta$ passes to limits: for $w \ne 0$ take a sequence in $l(T)$ with the limit $w$; from some index on its terms have the value $\nu(w)$. Also $L' \subseteq L$, because $L$ is closed and contains $l$ and $T'$.

Let $w \in L$. Put $w_0 = w$ and $w_{i+1} = w_i - \hat\sigma(w_i)$. Then $w_i \in L$ and $\nu(w_i) \ge \nu(w) + i\delta$. The sum $\sum_{i < N}\hat\sigma(w_i) = \sum_{i < N}(w_i - w_{i+1}) = w - w_N$ lies in $L'$, and it tends to $w$. The field $L'$ is closed, so $w \in L'$. Hence $L' = L$. $\square$

**Lemma 7.4.17 (Abhyankar subfields; Lemma 6.9.7).** Let $n \ge 0$, and let $l_0 \subseteq \Omega$ be a field that is finite over $K_n$. Then there is $y \in l_0^m$, algebraically independent over $k$, with $\nu(y_1), \dots, \nu(y_m)$ linearly independent over $\mathbb{Q}$ and $l_0 \subseteq h_\Omega(k(y))$.

Status: a claim with a written proof, with the quoted input of Theorem 7.4.14 and of the text after Theorem 2.6.5. This is Lemma 6.9.7. The proof of Lemma 6.9.7 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3AbhyankarSubfield.exists_free_basis_henselization` (tamnd/singularity-lean#871), with the named hypothesis `Singularity.T3QuotedInputs.KnafKuhlmannTrivialBase`, which states Theorem 7.4.14.

The idea. The field $l_0$ has the transcendence degree $m$ over $k$ and a value group of rational rank $m$. So it is an Abhyankar field, and the theorem of Knaf and Kuhlmann applies with the trivially valued base $k$.

*Proof.* Give $l_0$ the restriction of $\nu$. It is trivial on $k$. The field $l_0$ is finite over $K_n$, which is algebraic over $K$, so $l_0$ is finitely generated over $k$ with $\operatorname{trdeg}_kl_0 = m$. By (F4), $\Gamma_{l_0}$ contains $\Gamma_K$ with a finite index, so it has the rational rank $m$. The residue field of $l_0$ contains $k$ and lies in the residue field $k$ of $\Omega$, so it is $k$. We apply Theorem 7.4.14 to the valued function field $l_0 | k$, where $k$ has the trivial valuation. The rational rank of $\Gamma_{l_0}/0$ plus the transcendence degree of $k | k$ is $m = \operatorname{trdeg}_kl_0$, so there is no transcendence defect. The residue extension $k | k$ is separable. The trivially valued field $k$ is defectless. The group $\Gamma_{l_0}$ is a subgroup of $\mathbb{R}$, so it is torsion free. The theorem gives a transcendence basis $\{y_1, \dots, y_\rho, y'_1, \dots, y'_\tau\}$ of $l_0 | k$ with a), b) and c). By b), the residues of $y'_1, \dots, y'_\tau$ are a transcendence basis of $k | k$, which is empty, so $\tau = 0$ and $\rho = m$. By a), $\Gamma_{l_0} = \bigoplus_i\mathbb{Z}\nu(y_i)$. So the values $\nu(y_i)$ are linearly independent over $\mathbb{Z}$, and so over $\mathbb{Q}$. By c) and the sentence after Theorem 2.6.5, $l_0$ lies in the henselization of $k(y)$, because the residue field $k$ is algebraically closed. That is, there is an embedding of $l_0$ in $k(y)^h$ over $k(y)$ that respects the valuations. Lemma 3.52.1, part 4, with $H = \Omega$, $E_1 = k(y)$ and $E_2 = l_0$, gives $l_0 \subseteq h_\Omega(k(y))$. $\square$

### HR for a finite extension of F_n

**Proposition 7.4.18 (HR for a finite extension of $F_n$; Proposition 6.9.8).** Let $F | K$ be separable, and let $n \ge 0$. Let $l$ be a field with $\hat K_n \subseteq l \subseteq \hat F_n$, finite and separable over $\hat K_n$, and let $T \in \hat F_n$ with $\rho = \operatorname{dist}(T, \tilde l) < \infty$, such that $\hat F_n$ is the closure of $l(T)$. Let $B$ be a field with $F \subseteq B \subseteq F_n$ such that $T$ lies in the closure of $B$, and put $H = h_\Omega(F_n)$. Then there are $T' \in B$ with $\nu(T' - T) > \rho$, a field $F'$ with $F_n \subseteq F' \subseteq H$ and $[F' : F_n] < \infty$, and $y \in F'^m$ with values that are linearly independent over $\mathbb{Q}$, such that
$$k(y, T') \subseteq F' \subseteq h_\Omega(k(y, T')) = H.$$
So HR($F'$) holds with $(y, T')$.

Status: a claim with a written proof, with the quoted input of Lemma 7.4.17. This is Proposition 6.9.8. The proof of Proposition 6.9.8 for $B = F_n$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The general field $B$, the Krasner step in Step 1 and the use of (F3) in Step 4 had no check by a second person in Chapter 6. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3FiniteExtensionHR.exists_finite_extension_hr` (tamnd/singularity-lean#916), the proposition in full, with the named hypothesis `Singularity.T3QuotedInputs.KnafKuhlmannTrivialBase` through Lemma 7.4.17. The field $F_n$ enters by its properties: it is finitely generated over $k$, it contains $u$ and $B$, and it is separable over $k(u, t)$. Step 1 is `Singularity.T3FiniteConstants.exists_finite_constants` (tamnd/singularity-lean#907). It uses Krasner's lemma over a henselian subfield, `Singularity.T3Krasner.mem_adjoin_of_isHenselianIn`, `adjoin_eq_adjoin_of_isHenselianIn` and `adjoin_eq_adjoin_of_isClosed` (tamnd/singularity-lean#893), and the fact (F2) of tamnd/singularity-lean#892. Steps 2 and 6 are in the module `T3KrasnerStep` (tamnd/singularity-lean#912). Step 2 is `Singularity.T3KrasnerStep.le_henselization_of_subset_closure`. The Krasner step, Lemma 3.45.11, is `mem_henselization_of_isApprox` and `mem_henselization_of_mem_closure`, and Lemma 3.52.1, part 4, for Step 6 is `henselization_eq_of_isApprox` and `henselization_eq_of_subset_closure`. Steps 3 and 4 are `Singularity.T3Hyperplane.exists_isSeparable_adjoin` (tamnd/singularity-lean#913), with `relfinrank_towerField_one` for $[M' : N] = p$ and `isSeparatingWith_of_not_mem` for Step 4. Step 3 takes $q = t$, and the number $e$ of Step 3 is `exists_pow_mul_lt`. Step 5 uses Lemma 7.4.16 (tamnd/singularity-lean#896), and Step 7 uses Lemma 7.4.17 (tamnd/singularity-lean#871).

The idea. First replace the complete field of constants $l$ by a finite extension $l_0$ of $K_n$, by Krasner's lemma. The field $l_0$ lies in the henselization of $F_n$. Then pick $T'$ in $B$ close to $T$, and so close that $T'$ completes $u$ to a $p$-basis. The field $M = l_0(T')$ is then dense in a finite separable extension $M'$ of $F_n$, so they have the same henselization. Last, $l_0$ lies in the henselization of some $k(y)$ by Lemma 7.4.17.

*Proof.* Step 1: a field $l_0$ that is finite over $K_n$. We find $l_0 \subseteq l$, finite and separable over $K_n$, such that $l$ is the closure of $l_0$. If $l = \hat K_n$, put $l_0 = K_n$. Otherwise let $r = [l : \hat K_n] \ge 2$. The extension is finite and separable, so it has a primitive element: $l = \hat K_n(b)$. Let $g = \sum_{j \le r}a_jX^j$, with $a_r = 1$, be the minimal polynomial of $b$ over $\hat K_n$. Its roots $b = \alpha_1, \alpha_2, \dots, \alpha_r$ in $\Omega$ are distinct. Put $\kappa' = \max_{i \ge 2}\nu(b - \alpha_i)$, a real number. The field $K_n$ is dense in $\hat K_n$. So by (F5) there are $a'_0, \dots, a'_{r-1} \in K_n$ with $\nu(a'_j - a_j) + j\nu(b) > r\kappa'$ for each $j < r$. Put $a'_r = 1$ and $g_0 = \sum_ja'_jX^j \in K_n[X]$. Since $g(b) = 0$,
$$g_0(b) = g_0(b) - g(b) = \sum_{j < r}(a'_j - a_j)b^j,$$
and each term has a value larger than $r\kappa'$. So $\nu(g_0(b)) > r\kappa'$. Write $g_0 = \prod_{i=1}^r(X - \beta_i)$ over $\Omega$. Then $\sum_i\nu(b - \beta_i) = \nu(g_0(b)) > r\kappa'$, so some root $\beta$ of $g_0$ has $\nu(b - \beta) > \kappa'$. That is, $\beta$ is closer to $b$ than each conjugate $\alpha_i \ne b$. The field $\hat K_n$ is complete of rank one, so it is henselian (F2). Krasner's lemma (Section 3.45, fact (c)), for $H = \hat K_n$, $\alpha = b$ and $\beta$, gives $\hat K_n(b) \subseteq \hat K_n(\beta)$. The degree of $\beta$ over $\hat K_n$ is at most $\deg g_0 = r = [\hat K_n(b) : \hat K_n]$. So $\hat K_n(\beta) = l$, and $g_0$ is the minimal polynomial of $\beta$ over $\hat K_n$. In particular $g_0$ is irreducible over $\hat K_n$, and so over $K_n$. The element $\beta$ lies in $l$, so it is separable over $\hat K_n$, and $g_0$ has distinct roots. So $\beta$ is separable over $K_n$. Put $l_0 = K_n(\beta)$. It is finite and separable over $K_n$, and $l_0 \subseteq l$. By (F1), $l$ is closed, since it is finite over $\hat K_n$. The closure of $l_0$ contains $\hat K_n$ and $\beta$, so it contains $\hat K_n(\beta) = l$. Hence $l$ is the closure of $l_0$.

Step 2: $l_0 \subseteq H$. The field $\hat F_n$ is complete of rank one, so it is henselian (F2), and it contains $F_n$. So $H \subseteq \hat F_n$ by Lemma 3.52.1, part 1. Thus $F_n \subseteq H \subseteq H(l_0) \subseteq \hat F_n$, and $H$ is dense in $H(l_0)$ by Lemma 3.45.5, part 3. The extension $H(l_0) | H$ is finite and separable, since $l_0$ is separable over $K_n \subseteq H$. The Krasner step, Lemma 3.45.11, gives an embedding of $H(l_0)$ in $H^h$ over $H$ that respects the valuations. Lemma 3.52.1, part 4, with $H = \Omega$, $E_1 = H$ and $E_2 = H(l_0)$, gives $H(l_0) \subseteq h_\Omega(H)$. The field $H$ is henselian by Lemma 3.52.1, part 1, so $h_\Omega(H) = H$ by the same part. So $l_0 \subseteq H$.

Step 3: a hyperplane $N$ and the choice of $T'$. Let $t \in F$ with $F | K(t)$ finite and separable. Put $M' = F_n(l_0)$. So $M'$ is finite over $F_n$, and $F_n \subseteq M' \subseteq H$. By Lemma 7.4.12, part 5, $F_n$ is finite and separable over $K_n(t)$, and so is $l_0(t)$. So $M' = F_n(l_0)$ is finite and separable over $K_n(t) = k(u, t)$. The family $(u, t)$ is algebraically independent over $k$, and $k(u, t) = k(u, t)^p(u, t)$ because $k$ is perfect. So $(u, t)$ is a $p$-basis of $k(u, t)$ by (F3), and of $M'$ by Lemma 6.2.2. Put $N = M'^p(u)$. Then $[N : M'^p] = p^m$ and $[M' : M'^p] = p^{m+1}$, so $[M' : N] = p$. In the same way $u$ is a $p$-basis of $K_n$ by (F3), and of $l_0$ by Lemma 6.2.2. So $l_0 = l_0^p(u) \subseteq N$. We claim $B \not\subseteq N$. Indeed, $N$ contains $u$. If $B \subseteq N$, then $F_n = F(u) \subseteq B(u) \subseteq N$, and $M' = F_n(l_0) \subseteq N$, which contradicts $[M' : N] = p$.

The element $T$ lies in the closure of $B$. Take $T'_0 \in B$ with $\nu(T'_0 - T) > \rho$. If $T'_0 \notin N$, put $T' = T'_0$. Otherwise take $q \in B$ with $q \notin N$. The value $\nu(x_1)$ is not $0$. Let $a = x_1$ if $\nu(x_1) > 0$, and $a = x_1^{-1}$ if $\nu(x_1) < 0$, so $\nu(a) > 0$ and $a \in F \subseteq B$. Take $e \ge 1$ with $pe\nu(a) + \nu(q) > \rho$, and put $T' = T'_0 + a^{pe}q \in B$. The element $a^{pe}$ is a nonzero element of $M'^p \subseteq N$, so $a^{pe}q \notin N$, and so $T' \notin N$. Also $\nu(T' - T) \ge \min(\nu(T'_0 - T), \nu(a^{pe}q)) > \rho$. In both cases $T' \in B$, $T' \notin N$, and $\nu(T' - T) > \rho$.

Step 4: $M'$ is separable over $M = l_0(T')$. Since $T' \notin N$ and $[M' : N] = p$, we get $M' = N(T') = M'^p(u, T')$. By (F3), $(u, T')$ is a separating transcendence basis of $M'$ over $k$. So $M'$ is finite and separable over $k(u, T')$. We have $k(u, T') \subseteq M \subseteq M'$, so $M' | M$ is finite and separable.

Step 5: $M$ is dense in $M'$. The closure of $M$ contains the closure $l$ of $l_0$ and the element $T'$, so it contains the closure of $l(T')$. Now $T' \in \hat F_n$, which is the closure of $l(T)$, and $\nu(T' - T) > \rho$. Lemma 7.4.16 says that the closure of $l(T')$ is $\hat F_n$. So $M$ is dense in $\hat F_n$, and by Lemma 3.45.5, part 3, it is dense in the intermediate field $M'$.

Step 6: $h_\Omega(M') = h_\Omega(M)$. By Steps 4 and 5 and the Krasner step, Lemma 3.45.11, there is an embedding of $M'$ in $M^h$ over $M$ that respects the valuations. Lemma 3.52.1, part 4, with $H = \Omega$, $E_1 = M$ and $E_2 = M'$, gives $h_\Omega(M') = h_\Omega(M)$.

Step 7: the generators $y$. Lemma 7.4.17 gives $y \in l_0^m$ with values that are linearly independent over $\mathbb{Q}$ and $l_0 \subseteq h_\Omega(k(y))$. The field $h_\Omega(k(y, T'))$ is henselian and contains $k(y)$, so it contains $h_\Omega(k(y))$ by Lemma 3.52.1, part 1, and so it contains $l_0$ and $T'$. Thus $k(y, T') \subseteq M \subseteq h_\Omega(k(y, T'))$, and Lemma 3.52.1, part 2, gives $h_\Omega(M) = h_\Omega(k(y, T'))$. Also $F_n \subseteq M' \subseteq H = h_\Omega(F_n)$, so $h_\Omega(M') = H$ by Lemma 3.52.1, part 2. Put $F' = M'$. Then $y \in F'^m$, $T' \in B \subseteq F'$, and
$$k(y, T') \subseteq F' \subseteq h_\Omega(F') = h_\Omega(M) = h_\Omega(k(y, T')) = H.$$
The field $F'$ is finite over $F_n$, so it is in the Setting (Lemma 7.4.1, part 2, with $M = \hat F_n$). Lemma 7.4.12, part 3, gives HR($F'$) with $(y, T')$. $\square$

### HR after the base change

**Theorem 7.4.19 (HR after a purely inseparable extension of the base; Theorem 6.9.9).** Let $(F, \nu)$ be in the Setting, let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, put $K = k(x)$, and assume that $F | K$ is separable. Then there is $n_0 \ge 0$ such that HR($F(x^{1/p^n})$) and HR($K.F^{p^n}$) hold for each $n \ge n_0$. If $d \le m$, we can take $n_0 = 0$.

Status: a claim with a written proof, with the quoted inputs of Theorems 7.4.13 and 7.4.14 and the standard facts (A1) to (A6). This is Theorem 6.9.9. The proof of Theorem 6.9.9 had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check, made in Chapter 6, is kept in the proof below. The case $d \le m$ now uses Theorem 7.3.12, and the case $d = m + 1$ uses Corollary 7.2.13 and Theorem 7.2.15. This text had no check by a second person. No outside expert has read it.

Lean: only parts. `Singularity.T3PerturbStep.hrWith_of_perturbation` and `hrWith_map_of_perturbation` (tamnd/singularity-lean#875) prove the case $d = m + 1$ after Proposition 7.4.18, and they give HR($E_n$). `exists_hrWith_of_exists_hrWith_map` proves the case $d \le m$ from HR($E_n$). The named hypothesis is `Singularity.T3QuotedInputs.PerturbationOfGenerators`, which states Theorem 3.52.6. The analytic bound is an explicit hypothesis, and `Singularity.T3DistanceBound.exists_isAnalyticBound` (tamnd/singularity-lean#889) now gives it from Theorem 7.2.15. The data $T'$ and $y$ are explicit hypotheses. They are the output of Proposition 7.4.18, which is now in Lean (tamnd/singularity-lean#916), but Lean does not join the two results. HR($E_n$) in the case $d \le m$ is an explicit hypothesis. So the theorem in full is not proved in Lean.

The idea. Proposition 7.4.18 gives HR for a finite extension $F'$ of $F_n$ inside its henselization, with generators $(y, T')$ where $y$ lies in $F'$ and not in $F_n$. When $d = m + 1$ the generators are analytically bounded, so the perturbation theorem lets us move $y$ into $F_n$ without changing the henselization. The Frobenius map then carries HR from $F_n$ to $E_n$.

*Proof.* We have $F(x^{1/p^n}) = F_n$ and $K.F^{p^n} = E_n$.

The case $d \le m$. Let $n \ge 0$. By Lemma 7.4.12, part 1, $E_n$ is in the Setting with $d(E_n) = d \le m$. Theorem 7.3.12 gives HR($E_n$), and Lemma 7.4.12, part 4, gives HR($F_n$). We do not need $F | K$ separable in this case.

The case $d = m + 1$. If $F \subseteq C_x$, then $d \le m$ by Corollary 7.2.13. So $F \not\subseteq C_x$. Let $n_0$ be as in Proposition 7.4.15, and let $n \ge n_0$. Proposition 7.4.15 gives $l$ and $T$. Proposition 7.4.18 with $B = F_n$ gives $T' \in F_n$, a field $F'$ and $y \in F'^m$ with $h_\Omega(k(y, T')) = H$, where $H = h_\Omega(F_n)$ is the henselization $F_n^h$ of $F_n$ in $\Omega$. Put $\zeta = (T', y_1, \dots, y_m) \in H^{m+1}$. The field $H$ is algebraic over $k(\zeta)$ and has the transcendence degree $m + 1$ over $k$, so $\zeta$ is algebraically independent over $k$. By Lemma 7.4.12, part 1, $F_n$ is in the Setting with $d(F_n) = m + 1$, and our $\Omega$ is the field $\Omega$ of $F_n$. Theorem 7.2.15 for $F_n$ shows that $(\zeta, \nu)$ is analytically bounded, with the finite bound $\Lambda = (\Lambda_0, \dots, \Lambda_m)$. Here $H = h_\Omega(k(\zeta))$ is a henselization of $k(\zeta)$, so we can take $L = H$ in Section 3.52. Because $H \subseteq \hat F_n$, the field $F_n$ is dense in $H$. By (F5) there are $y'_i \in F_n$ with $\nu(y'_i - y_i) > \max(\Lambda_i, \nu(y_i))$ for $1 \le i \le m$. So $\nu(y'_i) = \nu(y_i)$ for each $i$, and the values of $y'$ stay linearly independent over $\mathbb{Q}$. Put $\zeta' = (T', y'_1, \dots, y'_m) \in H^{m+1}$. Then $\nu(\zeta'_0 - \zeta_0) = \infty > \Lambda_0$. Theorem 3.52.6 gives $h_H(k(y', T')) = H$, and Lemma 7.4.12, part 2, gives $h_H(k(y', T')) = h_\Omega(k(y', T'))$. So $k(y', T') \subseteq F_n \subseteq h_\Omega(k(y', T'))$, and HR($F_n$) holds with $(y', T')$ by Lemma 7.4.12, part 3. Lemma 7.4.12, part 4, gives HR($E_n$) with $(\varphi_n(y'), \varphi_n(T'))$. $\square$

The proof gives a little more when $d = m + 1$. For each $n \ge n_0$, HR($F_n$) holds with $(y', T')$ for some $y' \in F_n^m$, and $T'$ can be taken in each field $B$ with $F \subseteq B \subseteq F_n$ whose closure contains the coordinate $T$ of Proposition 7.4.15. Proposition 7.4.25 uses this with $B = F$.

**Corollary 7.4.20 (the case $F | K$ not separable; Corollary 6.9.10).** Let $(F, \nu)$, $x$ and $K$ be as in Theorem 7.4.19, but do not assume that $F | K$ is separable. Then there is $r \ge 0$ such that $F_r | K_r$ is separable. For each such $r$ there is $n_1 \ge r$ such that HR($F_N$) and HR($E_N$) hold for each $N \ge n_1$.

Status: a claim with a written proof. This is Corollary 6.9.10. The argument of Corollary 6.9.10 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: the second claim is `Singularity.T3TowerShift.hrWith_of_hrWith_shift` (tamnd/singularity-lean#876), from the conclusion of Theorem 7.4.19 for $E_r$ as an explicit hypothesis. It uses `closure_map_iterateFrobenius_union_eq`, the identity $K.E_r^{p^n} = E_{r+n}$, and `exists_hrWith_closure_iff`, which is Lemma 7.4.12, parts 1 and 4. No named hypothesis. The first claim is tamnd/singularity-lean#859.

The idea. Over the perfect field $P = \bigcup_rK_r$ every function field of transcendence degree one is separable. A primitive element and its minimal polynomial involve finitely many elements of $P$, so they live over some $K_r$. Then apply Theorem 7.4.19 to $E_r$, which is $\varphi_r(F_r)$.

*Proof.* Put $P = \bigcup_rK_r \subseteq \Omega$. The union is increasing. Since $k = k^p$ and $(x^{1/p^{r+1}})^p = x^{1/p^r}$, we have $K_{r+1}^p = K_r$. Thus every element of $P$ has a $p$-th root in $P$, that is, $P$ is perfect. Since $F$ is finitely generated over $k$, the field $F.P = \bigcup_rF_r$ is finitely generated over $P$. It is algebraic over $F$, and $P$ is algebraic over $K$, so $\operatorname{trdeg}_P(F.P) = 1$. By (F3), applied over the perfect field $P$ (Lemma 3.55.5, part 1, holds for each perfect base field), $[F.P : (F.P)^p] = p$. Take $t \in F.P$ with $t \notin (F.P)^p$. Then $F.P = (F.P)^p(t)$, and by Lemma 3.55.5, part 2, $t$ is transcendental over $P$ and $F.P | P(t)$ is finite and separable. Let $\theta$ be a primitive element of $F.P$ over $P(t)$, with the minimal polynomial $g$ over $P(t)$. It has distinct roots. Let $f_1, \dots, f_q$ generate $F$ over $k$, and write each $f_j$ as a rational function of $t$ and $\theta$ with coefficients in $P$. Finitely many elements of $P$ and of $F.P$ occur here. So there is $r$ such that $t, \theta \in F_r$, $g$ has its coefficients in $K_r(t)$, and each $f_j$ lies in $K_r(t, \theta)$. Then $F_r = F.K_r \subseteq K_r(t, \theta) \subseteq F_r$, so $F_r = K_r(t, \theta)$. The element $\theta$ is a root of $g \in K_r(t)[X]$, and $g$ has distinct roots, so $\theta$ is separable over $K_r(t)$. Also $t$ is transcendental over $K_r \subseteq P$. So $F_r | K_r$ is separable.

Now fix such an $r$, and let $t \in F_r$ with $F_r | K_r(t)$ finite and separable. The isomorphism $\varphi_r$ maps $F_r$ onto $E_r$ and $K_r(t)$ onto $K(t^{p^r})$. So $E_r | K$ is separable. The field $E_r$ is in the Setting (Lemma 7.4.12, part 1), and $x \in E_r^m$. Theorem 7.4.19 for $E_r$ and the same $x$ gives $n_0$ such that HR($E_r(x^{1/p^n})$) and HR($K.E_r^{p^n}$) hold for each $n \ge n_0$. Put $n_1 = r + n_0$, and let $N = r + n$ with $n \ge n_0$. Since $E_r^{p^n} = F^{p^N}(x^{p^n})$, we get
$$K.E_r^{p^n} = F^{p^N}(x) = E_N, \qquad E_r(x^{1/p^n}) = F^{p^r}(x^{1/p^n}) = \varphi_r(F_N).$$
So HR($E_N$) holds, and HR($\varphi_r(F_N)$) holds. Lemma 7.4.12, part 4, for $\varphi_r$ and $L = F_N$, gives HR($F_N$). $\square$

### The tower

Theorem 7.4.19 gives HR for the subfield $E_n$ of $F$, and $F = E_0$. Between them lies the chain $E_n \subseteq E_{n-1} \subseteq \dots \subseteq E_0$. We now look at one link of this chain. We want to know its degree, and we want an explicit generator for it. For the generator we need a little more than the separability of $F | K$.

We call $x \in F^m$ *admissible* for $F$ if the values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ and there is $t \in F$ such that $(x, t)$ is a $p$-basis of $F$. We then also say that $x$ is admissible with $t$. If $x$ is admissible with $t$, then $(x, t)$ is a separating transcendence basis of $F$ by (F3), so $t$ is transcendental over $K = k(x)$ and $F$ is finite and separable over $K(t)$. So $F | K$ is separable.

**Lemma 7.4.21 (the links of the tower; Lemma 6.9.11).** Let $F | K$ be separable, and let $j \ge 1$.

1. The extension $E_{j-1} | K$ is separable, the family $x$ is $p$-independent in $E_{j-1}$, and
$$E_{j-1}^p(x) = E_j \subseteq E_{j-1}, \qquad [E_j : E_{j-1}^p] = p^m, \qquad [E_{j-1} : E_j] = p.$$
2. Let $x$ be admissible with $t$. Then $(x, t^{p^{j-1}})$ is a $p$-basis of $E_{j-1}$. Also $t^{p^{j-1}} \notin E_j$ and $E_{j-1} = E_j(t^{p^{j-1}})$.

Status: a claim with a written proof. Part 1 is Lemma 6.9.11. The proof of Lemma 6.9.11 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Part 2 is new in this text. It replaces the list of generators in the earlier proof of Theorem 6.11.10, part 4 (Remark 7.4.34). This text had no check by a second person. No outside expert has read it.

Lean: in the module `T3InseparableBase` (tamnd/singularity-lean#779). Part 1 for an admissible family is `Singularity.T3InseparableBase.closure_map_frobenius_union_eq` with the degrees `relfinrank_towerField`. Part 2 is `towerField_eq_closure_insert`, and `towerField_link` gives parts 1 and 2 together for $x$ admissible with $t$. Part 1 for each separable $F | K$ is `Singularity.T3SeparableTower.IsSeparatingWith.towerField_link` (tamnd/singularity-lean#794). No named hypothesis.

The idea. The Frobenius map carries $F$ onto $F^{p^{j-1}}$, and it carries a $p$-basis to a $p$-basis. Adjoining $x$ to $F^{p^j}$ adds $m$ independent directions, and one direction is left. In part 2 we can name the last direction: it is the image of $t$.

*Proof.* (1) By Lemma 7.4.12, part 5, applied with $n = j - 1$, there is $t' \in E_{j-1}$, transcendental over $K$, such that $E_{j-1}$ is finite and separable over $K(t') = k(x, t')$. So $E_{j-1} | K$ is separable. The field $k$ is perfect, so $k(x, t') = k(x, t')^p(x, t')$. The $m + 1$ elements $x, t'$ are algebraically independent over $k$. By (F3), $(x, t')$ is a $p$-basis of $k(x, t')$, and by Lemma 6.2.2 it is a $p$-basis of $E_{j-1}$. In particular $x$ is $p$-independent in $E_{j-1}$.

Next we compute $E_{j-1}^p$. We have $E_{j-1} = F^{p^{j-1}}(x)$. The Frobenius map is a ring homomorphism, so it maps this field onto $F^{p^j}(x^p)$. Adjoining $x$ gives $E_{j-1}^p(x) = F^{p^j}(x^p, x) = F^{p^j}(x) = E_j$. Since $F^{p^j} \subseteq F^{p^{j-1}}$, we have $E_j \subseteq E_{j-1}$. The family $x$ is $p$-independent in $E_{j-1}$ and has $m$ elements, so $[E_j : E_{j-1}^p] = p^m$ by Lemma 7.2.2, part 3. The field $E_{j-1}$ is in the Setting (Lemma 7.4.12, part 1), so $[E_{j-1} : E_{j-1}^p] = p^{m+1}$ by (F3). Divide the two degrees. We get $[E_{j-1} : E_j] = p$.

(2) Put $q = p^{j-1}$ and $t_q = t^q$. Since $(x, t)$ is a $p$-basis of $F$, we have $F = F^p(x, t)$. Apply the ring homomorphism $a \mapsto a^q$. It maps $F$ onto $F^q$, $F^p$ onto $F^{pq} = F^{p^j}$, and the generators $x_i, t$ to $x_i^q, t_q$. So $F^q = F^{p^j}(x^q, t_q)$. Now adjoin $x$. The elements $x_i^q$ lie in the field that $x$ generates over $k$, so
$$E_{j-1} = F^q(x) = F^{p^j}(x, t_q).$$
By part 1, $F^{p^j} \subseteq E_j = E_{j-1}^p(x)$, and $F^{p^j} = (F^{p^{j-1}})^p \subseteq E_{j-1}^p$. So $E_{j-1} = E_{j-1}^p(x, t_q)$. This field has $m + 1$ generators over $E_{j-1}^p$, and its degree over $E_{j-1}^p$ is $p^{m+1}$. By Lemma 7.2.2, part 3, the family $(x, t_q)$ is $p$-independent, so it is a $p$-basis of $E_{j-1}$. The same computation gives $E_{j-1} = E_j(t_q)$, because $E_j = E_{j-1}^p(x)$. If $t_q$ were in $E_j$, then $E_{j-1} = E_j$, which contradicts $[E_{j-1} : E_j] = p$. $\square$

So, for an admissible $x$, the tower is
$$E_n \subseteq E_{n-1} = E_n(t^{p^{n-1}}) \subseteq \dots \subseteq E_1 = E_2(t^p) \subseteq E_0 = E_1(t) = F,$$
and each link adjoins the $p$-th root of an element of the smaller field: $(t^{p^{j-1}})^p = t^{p^j} \in E_j$.

The next proposition goes down the tower in the easy direction. If HR is known for $E_j$ with a second generator that has a $p$-th root in $E_{j-1}$, then HR moves up one link for free. Part 3 is a converse. It shows that each field with HR has an admissible family $y$ whose tower has HR at every level.

**Proposition 7.4.22 (one link of the tower; Proposition 6.9.12).** Let $F | K$ be separable.

1. Let $j \ge 1$, let $y \in E_j^m$, and let $b \in E_{j-1}^p$. Assume that HR($E_j$) holds with $(y, b)$. Let $\sigma \in E_{j-1}$ with $\sigma^p = b$. Then $\sigma \notin E_j$, $E_{j-1} = E_j(\sigma)$, and HR($E_{j-1}$) holds with $(y, \sigma)$.
2. Let $n \ge 0$, let $y \in E_n^m$ and $b \in F^{p^n}$, and assume that HR($E_n$) holds with $(y, b)$. Then HR($F$) holds with $(y, b^{1/p^n})$.

The last part does not assume that $F | K$ is separable.

3. Assume that HR($F$) holds with $(y, t)$. Then $(y, t)$ is a $p$-basis of $F$, so $y$ is admissible for $F$, and $F | k(y)$ is separable. For each $n \ge 0$ the field $k(y).F^{p^n}$ is in the Setting, and HR($k(y).F^{p^n}$) holds with $(y, t^{p^n})$.

Status: a claim with a written proof. This is Proposition 6.9.12. The proof of Proposition 6.9.12 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The first claim of part 3, that $(y, t)$ is a $p$-basis, is new in this text. This text had no check by a second person. No outside expert has read it.

Lean: in the module `T3FrobeniusLink` (tamnd/singularity-lean#832). Part 1 is `Singularity.T3FrobeniusLink.hrWith_link`, and part 2 is `hrWith_of_hrWith_towerField`. Part 3 is `isSeparatingWith_of_hrWith`, `isPBasis_of_hrWith` and `hrWith_towerField_of_hrWith`. No named hypothesis.

The idea. In part 1, the element $\sigma$ is purely inseparable over $k(y, b)$, while the henselization of $k(y, b)$ is separable over it. So $\sigma$ is not in the henselization, and so not in $E_j$. This makes $E_j(\sigma)$ the whole link. The henselization of $k(y, \sigma)$ contains the henselization of $k(y, b)$ and $\sigma$, and that is all we need. Part 2 repeats part 1. Part 3 runs the Frobenius map the other way.

*Proof.* (1) By Lemma 7.4.12, part 3, $E_j \subseteq h_\Omega(k(y, b))$, and $h_\Omega(k(y, b))$ is algebraic over $k(y, b)$. The field $E_j$ has the transcendence degree $m + 1$ over $k$, so the $m + 1$ elements $y, b$ are algebraically independent over $k$. Put $A = k(y, b)$.

Assume that $\sigma \in E_j$. Then $\sigma \in h_\Omega(A)$, and this field is separable over $A$ (F2). So the minimal polynomial $f$ of $\sigma$ over $A$ has distinct roots. On the other hand $\sigma^p = b \in A$, so $f$ divides $Y^p - b = (Y - \sigma)^p$. So each root of $f$ is $\sigma$. A polynomial with distinct roots that all equal $\sigma$ is $Y - \sigma$. So $\sigma \in A$, and $b = \sigma^p \in A^p$. Then $A = A^p(y, b) = A^p(y)$, and Lemma 7.2.2, part 3, gives $[A : A^p] \le p^m$. But $A$ is finitely generated over $k$ with the transcendence degree $m + 1$, so $[A : A^p] = p^{m+1}$ by (F3). This is a contradiction. So $\sigma \notin E_j$.

By Lemma 7.4.21, part 1, $b \in E_{j-1}^p \subseteq E_j$. Since $\sigma \notin E_j$ and the Frobenius map is injective, $b \notin E_j^p$. By (R1), $[E_j(\sigma) : E_j] = p$. Also $E_j(\sigma) \subseteq E_{j-1}$, and $[E_{j-1} : E_j] = p$ by Lemma 7.4.21, part 1. So $E_{j-1} = E_j(\sigma)$.

Now put $H' = h_\Omega(k(y, \sigma))$. It is henselian, and it contains $\sigma^p = b$, so it contains $A$. By Lemma 3.52.1, part 1, it contains $h_\Omega(A)$, and so it contains $E_j$. It contains $\sigma$ as well, so it contains $E_j(\sigma) = E_{j-1}$. Also $k(y, \sigma) \subseteq E_{j-1}$, because $y \in E_j^m$. The values of $y$ are linearly independent over $\mathbb{Q}$. Lemma 7.4.12, part 3, gives HR($E_{j-1}$) with $(y, \sigma)$.

(2) The field $\Omega$ is perfect, so $b$ has exactly one $p^n$-th root in $\Omega$, and it lies in $F$ because $b \in F^{p^n}$. We use induction on $n$. For $n = 0$ there is nothing to prove, since $E_0 = F$. Let $n \ge 1$, and put $\sigma = b^{1/p}$. Then $\sigma \in F^{p^{n-1}} \subseteq E_{n-1}$, and $b = \sigma^p \in (F^{p^{n-1}})^p \subseteq E_{n-1}^p$. Part 1 with $j = n$ gives HR($E_{n-1}$) with $(y, \sigma)$. Here $y \in E_n^m \subseteq E_{n-1}^m$ and $\sigma \in F^{p^{n-1}}$. By the induction hypothesis for $n - 1$, HR($F$) holds with $(y, \sigma^{1/p^{n-1}}) = (y, b^{1/p^n})$.

(3) By Lemma 7.4.12, part 3, $F \subseteq h_\Omega(k(y, t))$. As in part 1, $(y, t)$ is algebraically independent over $k$, and $F$ is separable and algebraic over $k(y, t)$ (F2). The field $F$ is finitely generated over $k$, so $F | k(y, t)$ is finite. By (F3), $(y, t)$ is a $p$-basis of $k(y, t)$, and by Lemma 6.2.2 it is a $p$-basis of $F$. So $y$ is admissible with $t$, and $F | k(y)$ is separable.

Let $n \ge 0$, and put $A_n = k(y).F^{p^n} = F^{p^n}(y)$. If $a_1, \dots, a_r$ generate $F$ over $k$, then $A_n$ is generated over $k$ by $y$ and the $a_i^{p^n}$. Each element of $F$ has its $p^n$-th power in $A_n$, so $F$ is algebraic over $A_n$, and it is finite over $A_n$. So $A_n$ has the transcendence degree $m + 1$. Its value group lies between $p^n\Gamma_F$ and $\Gamma_F$, so it has the rational rank $m$. Its residue field lies between $k$ and $k$. So $A_n$ is in the Setting. By Lemma 7.4.12, part 4, with $L = F$, HR($F^{p^n}$) holds with $(y^{p^n}, t^{p^n})$, so $F^{p^n} \subseteq h_\Omega(k(y^{p^n}, t^{p^n}))$ by part 3 of that lemma. The field $h_\Omega(k(y, t^{p^n}))$ is henselian and contains $k(y^{p^n}, t^{p^n})$. By Lemma 3.52.1, part 1, it contains $h_\Omega(k(y^{p^n}, t^{p^n}))$, and so $F^{p^n}$. It also contains $y$. So
$$k(y, t^{p^n}) \subseteq A_n \subseteq h_\Omega(k(y, t^{p^n})),$$
and Lemma 7.4.12, part 3, gives HR($A_n$) with $(y, t^{p^n})$. $\square$

So if HR($F$) holds at all, then it holds with some $(y, t)$, and the tower of $F$ for $y$ has HR at every level. The hard question is the other direction for a given admissible $x$: from HR($E_j$) with some generators that do not fit part 1, get HR($E_{j-1}$).

The next proposition shows that the links of towers are not special. Every purely inseparable extension of degree $p$ in the Setting is the top link of a tower.

**Proposition 7.4.23 (every step of degree $p$ is a link; Proposition 6.9.13).** Let $(F', \nu)$ be in the Setting.

1. Let $F$ be a field with $F'^p \subseteq F \subseteq F'$ and $[F' : F] = p$. Then there is $z \in F^m$ such that $\nu(z_1), \dots, \nu(z_m)$ are linearly independent over $\mathbb{Q}$ and $F = F'^p(z) = k(z).F'^p$. For each $t \in F' \setminus F$ the family $(z, t)$ is a $p$-basis of $F'$. So $z$ is admissible for $F'$ with each such $t$, and $F$ and $F'$ are the fields $E_1$ and $E_0$ of the tower of $F'$ for $z$.
2. Each field in the Setting has an admissible family.

Status: a claim with a written proof. This is Proposition 6.9.13. The proof of Proposition 6.9.13 is new in Chapter 6 and had no check by a second person there. Here the choice of the values is written out in full, and part 2 is new. This text had no check by a second person. No outside expert has read it.

Lean: part 1 is `Singularity.T3InseparableBase.exists_admissible_of_finrank_eq` (tamnd/singularity-lean#774), with the equality $F'^p(z) = k(z).F'^p$ as `closure_algebraMap_union_eq`. Part 2 is `exists_isAdmissibleWith`. The facts $[F' : F'^p] = p^{m+1}$ and the rational rank $m$ enter as hypotheses. No named hypothesis.

The idea. The field $F$ is spanned over $F'^p$ by $m$ elements $c_1, \dots, c_m$, chosen one at a time. Each $c_i$ can be multiplied by any nonzero $p$-th power without changing the field $F'^p(c)$. The values of $p$-th powers fill the group $p\Gamma_{F'}$, of rational rank $m$, so we can push the values of the $c_i$ into general position.

*Proof.* (1) By (F3), $[F' : F'^p] = p^{m+1}$, so $[F : F'^p] = p^m$. Put $L_0 = F'^p$. We choose $c_1, \dots, c_m \in F$ one at a time, with $L_i = L_{i-1}(c_i)$ and $[L_i : L_{i-1}] = p$. Let $1 \le i \le m$, and assume that $c_1, \dots, c_{i-1}$ are chosen. Then $[L_{i-1} : F'^p] = p^{i-1} < p^m$, so $L_{i-1} \ne F$, and there is $c_i \in F$ with $c_i \notin L_{i-1}$. Its $p$-th power lies in $F'^p \subseteq L_{i-1}$. If $c_i^p = a^p$ with $a \in L_{i-1}$, then $c_i = a$ by the injectivity of the Frobenius map, which is false. So $c_i^p \notin L_{i-1}^p$, and (R1) gives $[L_i : L_{i-1}] = p$. At the end $[L_m : F'^p] = p^m$ and $L_m \subseteq F$, so $L_m = F$.

Now we change the values. Let $V_0 = 0$. Let $1 \le i \le m$, and assume that $w_1, \dots, w_{i-1} \in F'^\times$ are chosen such that the values $v_l = \nu(c_l) + p\nu(w_l)$ for $l < i$ are linearly independent over $\mathbb{Q}$. Let $V_{i-1} \subseteq \mathbb{R}$ be the $\mathbb{Q}$-vector space that they span. It has the dimension $i - 1$. We claim that $\nu(c_i) + p\gamma \notin V_{i-1}$ for some $\gamma \in \Gamma_{F'}$. If not, then for each $\gamma \in \Gamma_{F'}$ the difference
$$p\gamma = (\nu(c_i) + p\gamma) - (\nu(c_i) + p \cdot 0)$$
lies in $V_{i-1}$. Since $V_{i-1}$ is a $\mathbb{Q}$-vector space, $\gamma \in V_{i-1}$. So $\Gamma_{F'} \subseteq V_{i-1}$, and the rational rank of $\Gamma_{F'}$ is at most $i - 1 < m$. This is false. So we can take $w_i \in F'^\times$ with $\nu(w_i) = \gamma$, and then $v_i \notin V_{i-1}$. At the end $v_1, \dots, v_m$ are linearly independent over $\mathbb{Q}$.

Put $z_i = c_iw_i^p$. Then $z_i \in F$, because $w_i^p \in F'^p \subseteq F$. The element $w_i^p$ is a nonzero element of $F'^p$, so $F'^p(z) = F'^p(c) = F$. The field $k$ is perfect, so $k \subseteq F'^p$, and $k(z).F'^p = F'^p(z) = F$.

Let $t \in F' \setminus F$. Then $F \subsetneq F(t) \subseteq F'$. The degree $[F' : F] = p$ is a prime, so $F(t) = F'$. Thus $F' = F'^p(z, t)$. This field has $m + 1$ generators over $F'^p$ and the degree $p^{m+1}$, so $(z, t)$ is a $p$-basis of $F'$ by Lemma 7.2.2, part 3. So $z$ is admissible with $t$. With $z$ in place of $x$, the field $E_1$ of $F'$ is $k(z).F'^p = F$, and $E_0 = F'$.

(2) Let $F'$ be in the Setting, and let $\zeta = (\zeta_1, \dots, \zeta_{m+1})$ be a $p$-basis of $F'$ (F3). Put $F = F'^p(\zeta_1, \dots, \zeta_m)$. Then $F'^p \subseteq F \subseteq F'$, and $[F : F'^p] = p^m$ by Lemma 7.2.2, part 3, so $[F' : F] = p$. Part 1 gives an admissible family $z$. $\square$

The proof uses the valuation only to choose the values of $z$. The rest is linear algebra over $F'^p$.

**Example 7.4.24 (a tower of rational function fields).** Let $a = (a_i)_{i \ge 1}$ be a sequence in $k$ that satisfies hypothesis (G) of Definition 6.10.9, let $t = \omega(a)$, and let $F = k(x, t)$ be the field of Theorem 6.10.15. So $m = 1$, $\nu(x) = 1$, $\Gamma_F = \mathbb{Z}[1/p]$, $s = 0$ and $d = 2$. Here Section 6.10 writes $c$ for the sequence $a$. By Lemma 6.10.10, part 4, $a_1 \ne 0$, so $\nu(t) = -1/p$ by the estimate $(\ast)$ of Section 6.10.

1. The family $x = (x)$ is admissible for $F$ with $t$. For each $j \ge 0$ we have $E_j = k(x, t^{p^j})$. So each $E_j$ is a rational function field over $k$, and HR($E_j$) holds with $(x, t^{p^j})$.
2. Each link $E_j \subseteq E_{j-1}$ is immediate: $\Gamma_{E_j} = \mathbb{Z}[1/p]$ for each $j$.
3. Put $F' = F$ and $F_1 = k(x, t^p)$. Then $F'^p \subseteq F_1 \subseteq F'$ and $[F' : F_1] = p$. In the proof of Proposition 7.4.23 we may take $c_1 = 1 + x$. Its value is $0$, so it needs a new value: $w_1 = x$ gives $z_1 = (1 + x)x^p$ with $\nu(z_1) = p$, and $F'^p(z_1) = F_1$.

Status: elementary, from Theorem 6.10.15. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The field $F = k(x, t)$ has the transcendence degree $2$, so $x$ and $t$ are algebraically independent, and $F = F^p(x, t)$ because $k$ is perfect. By (F3), $(x, t)$ is a $p$-basis of $F$. The value $\nu(x) = 1$ is not $0$. So $x$ is admissible with $t$. For each $j$, $F^{p^j} = k(x^{p^j}, t^{p^j})$, so $E_j = F^{p^j}(x) = k(x, t^{p^j})$. A field in the Setting lies in its own henselization, so HR($E_j$) holds with $(x, t^{p^j})$ by Lemma 7.4.12, part 3.

(2) We have $E_j \subseteq F$, so $\Gamma_{E_j} \subseteq \mathbb{Z}[1/p]$. Also $F^{p^j} \subseteq E_j$, so $\Gamma_{E_j} \supseteq p^j\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$.

(3) We have $F'^p = k(x^p, t^p) \subseteq F_1$, and $F_1 = E_1$, so $[F' : F_1] = p$ by Lemma 7.4.21, part 1. The element $1 + x$ lies in $F_1$ and not in $F'^p$: otherwise $x = (1 + x) - 1 \in F'^p$, which is false because $(x, t)$ is a $p$-basis. So $c_1 = 1 + x$ is a valid first choice, and $F'^p(c_1) = F'^p(x) = F_1$. Its value is $\nu(1 + x) = 0$, because $\nu(x) > 0$. The value $0$ is not linearly independent over $\mathbb{Q}$, so the second step of the proof is needed. With $w_1 = x$ we get $\nu(z_1) = 0 + p = p \ne 0$, and $F'^p(z_1) = F'^p(c_1) = F_1$. $\square$

Part 3 shows why the values must be changed. Part 2 shows a case that the ramified radical step of Section 3.50 does not cover: no link adds a new value.

The last result of this part is a criterion for HR($F$) in terms of the split disc of Proposition 7.4.15. We fix the condition first. Let $(F, \nu)$ be in the Setting, let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$ with $F | k(x)$ separable, and let $n \ge 0$. Form $K_n$ and $F_n$ with this $x$.

- (G$_n$)($x$): there are a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$, finite and separable over $\hat K_n$, and an element $T \in \hat F$ such that $\hat F_n$ is the closure of $l(T)$.

The difference to Proposition 7.4.15 is that $T$ must lie in $\hat F$, not only in $\hat F_n$.

**Proposition 7.4.25 (a criterion for HR($F$); Proposition 6.9.14).** Let $(F, \nu)$ be in the Setting with $d = m + 1$. These statements are equivalent.

1. HR($F$) holds.
2. (G$_n$)($x$) holds for some $x$ and some $n \ge 0$.
3. (G$_0$)($x$) holds for some $x$.

Status: a claim with a written proof, with the quoted inputs of Theorems 7.4.13 and 7.4.14 through Proposition 7.4.18. This is Proposition 6.9.14. The equivalence had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check, made in Chapter 6, is kept in the proof below. The proof through Proposition 7.4.18 with $B = F$ had no check by a second person in Chapter 6. This text had no check by a second person. No outside expert has read it.

Lean: only the step from statement 2 to statement 1, `Singularity.T3HRCriterion.hrWith_of_hrWith_closure` and `hrWith_of_perturbation_tower` (tamnd/singularity-lean#877). The named hypothesis is `Singularity.T3QuotedInputs.PerturbationOfGenerators` (Theorem 3.52.6). The output of Proposition 7.4.18 with $B = F$ is taken as data, and the analytic bound is an explicit hypothesis. Proposition 7.4.18 is now in Lean (tamnd/singularity-lean#916), but Lean does not join it to this step. The step from statement 1 to statement 3 is not in Lean.

The idea. If HR($F$) holds with $(y, t)$, then $t$ is a coordinate of the disc over the trivial field of constants $\hat K$. Conversely, a coordinate $T$ in $\hat F$ can be replaced by a close element $T'$ of $F$ itself (Proposition 7.4.18 with $B = F$). Then HR comes down to $F_n$ as in Theorem 7.4.19, and the Frobenius map and the tower carry it to $F$. Because the second generator $T'$ lies in $F$, its $p^n$-th power lies in $F^{p^n}$, and Proposition 7.4.22, part 2, applies.

*Proof.* Statement 3 gives statement 2 with $n = 0$.

Statement 1 gives statement 3. Let HR($F$) hold with $(y, t)$. By Proposition 7.4.22, part 3, $F | k(y)$ is separable, so (G$_0$)($y$) makes sense. Put $K = k(y)$, $l = \hat K = \hat K_0$ and $T = t \in F \subseteq \hat F$. Let $D$ be the closure of $k(y, t)$ in $\Omega$. It is complete of rank one, so it is henselian by (F2). By Lemma 3.52.1, part 1, $D \supseteq h_\Omega(k(y, t))$, and so $D \supseteq F$ by Lemma 7.4.12, part 3. The field $D$ is closed, so $D \supseteq \hat F$. On the other hand $k(y, t) \subseteq l(T) \subseteq \hat F$, so $D$ lies in the closure of $l(T)$, which lies in $\hat F$. All these fields are equal, and $\hat F = \hat F_0$ is the closure of $l(T)$.

Statement 2 gives statement 1. Let (G$_n$)($x$) hold with $l$ and $T$, and put $K = k(x)$. Since $d = m + 1$, Corollary 7.2.13 gives $F \not\subseteq C_x$. Step 4 of the proof of Proposition 7.4.15 uses only that $l$ is algebraic over $\hat K_n$, that $\hat F_n$ is the closure of $l(T)$, and that $F \not\subseteq C_x$. So it applies here: $T$ is transcendental over $l$, and $\rho = \operatorname{dist}(T, \tilde l) < \infty$. The element $T$ lies in $\hat F$, which is the closure of $F$. So Proposition 7.4.18 with $B = F$ gives $T' \in F$, a field $F'$ and $y \in F'^m$ with $h_\Omega(k(y, T')) = H = h_\Omega(F_n)$. The proof of Theorem 7.4.19 in the case $d = m + 1$ uses only these data and $T' \in F_n$. It gives $y' \in F_n^m$ with values that are linearly independent over $\mathbb{Q}$ such that HR($F_n$) holds with $(y', T')$. If $n = 0$, this is HR($F$). Let $n \ge 1$. Lemma 7.4.12, part 4, gives HR($E_n$) with $(\varphi_n(y'), T'^{p^n})$. Here $\varphi_n(y') \in E_n^m$ and $T'^{p^n} \in F^{p^n}$. Proposition 7.4.22, part 2, with $b = T'^{p^n}$, gives HR($F$) with $(\varphi_n(y'), T')$. $\square$

For a fixed $x$ with $F | K$ separable, Proposition 7.4.15 gives the condition (G$_n$)($x$) for all large $n$, but with $T$ in $\hat F_n$. The criterion asks for $T$ in the smaller field $\hat F$. We do not know how to move $T$ from $\hat F_n$ into $\hat F$ in general. That would prove HR($F$) for all fields with $d = m + 1$.

### The step by a p-th root and HR

We now come to the reduction. We recall (UP$_m$) and give a second form of it, for rational function fields.

**Definition 7.4.26 (the two forms of the step; Section 6.11).** Let $m \ge 1$.

1. (UP$_m$) is the statement of Definition 7.1.2, part 3: for each rational complete field $\mathbb{F}$ of rational rank $m$ of the analytic regime and each $c \in \mathbb{F} \setminus \mathbb{F}^p$, the field $\mathbb{F}(c^{1/p})$ is a rational complete field of rational rank $m$.
2. (UP-rat$_m$) is this statement. Let $R = k(y_1, \dots, y_m, T)$ be a rational function field over $k$ in $m + 1$ variables, with a valuation $\nu$ such that $(R, \nu)$ is in the Setting, $d(R) = m + 1$, and $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$. Then HR($R(c^{1/p})$) holds for each $c \in R \setminus R^p$.

Here $c^{1/p}$ lies in an algebraic closure, with the unique extension of $\nu$ of (R1).

Lean: part 1 is `Singularity.StepByPthRootProblem p m` (on `main`), with the field $\mathbb{F}^p(c)$ in place of $\mathbb{F}(c^{1/p})$. `Singularity.T3StepCriterion.stepByPthRootStatement_iff` (tamnd/singularity-lean#690, on `main`) proves that it is (UP$_m$). For a finitely generated value group, part 1 is proved in Lean: `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834) proves `Singularity.StepByPthRootProblemFinite p m`, which is `StepByPthRootProblem p m` with this extra hypothesis (Section 7.12, Proposition 7.12.20). Part 2 is not in Lean.

In (UP$_m$) the field $\mathbb{F}(c^{1/p})$ is already complete, by (F1). By (R1), each value of $\mathbb{F}(c^{1/p})$ is $1/p$ times a value of $\mathbb{F}$, so the value group lies in $p^{-1}\Gamma_{\mathbb{F}}$ and has the rational rank $m$. The residue field is finite over $k$ by (F4), so it is $k$. So the only content of (UP$_m$) is the existence of a rational coordinate system of $\mathbb{F}(c^{1/p})$.

**Theorem 7.4.27 (the step by a $p$-th root and HR; Theorem 6.11.10).** Let $m \ge 1$.

1. (UP$_m$) holds if and only if (UP-rat$_m$) holds.
2. Assume (UP$_m$). Let $L$ be in the Setting with $d(L) = m + 1$, and assume HR($L$). Let $w$ be an element of an extension field of $L$ with $w \notin L$ and $w^p \in L$, and give $L(w)$ the unique extension of $\nu$ of (R1). Then HR($L(w)$) holds.
3. If HR($F$) holds for each $(F, \nu)$ in the Setting with this $m$, then (UP$_m$) holds.
4. If (UP$_m$) holds, then HR($F$) holds for each $(F, \nu)$ in the Setting with this $m$.

Status: a claim with a written proof. This is Theorem 6.11.10. Part 4 depends on Theorem 7.4.19, and so on the quoted Theorems 7.4.13 and 7.4.14 and on the facts (A1) to (A6). Parts 1 to 3 do not depend on it. The proof of Theorem 6.11.10 had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check, made in Chapter 6, are kept in the proof below. The proof of part 4 through Lemma 7.4.21, part 2, is new in this text (Remark 7.4.34). This text had no check by a second person. No outside expert has read it.

Lean: part 4, for the wild fields with $d = m + 1$, is the named hypothesis `Singularity.T3Assembly.HRLargeOfStep p r` (on `main`, tamnd/singularity-lean#720). With the named hypothesis `Singularity.T3Assembly.HRSmall p r` for $d \le m$, it gives HR for each wild field (`Singularity.T3Assembly.hrWild_of_hrSmall_of_hrLarge`). Parts 1 to 3 are not in Lean.

The idea. By Theorem 7.4.9, HR for a field with $d = m + 1$ is the same as the rationality of its completion. So a step $L \subseteq L(w)$ in the Setting is the step $\hat L \subseteq \hat L(w)$ of complete fields, and this is (UP$_m$). For part 1, Lemma 7.4.10 moves any instance of (UP$_m$) to a rational function field. For part 4, we climb the tower of Lemma 7.4.21 from the field $E_{n_0}$ of Theorem 7.4.19, one link at a time.

*Proof.* (1) Assume (UP$_m$), and let $R = k(y, T)$, $\nu$ and $c$ be as in (UP-rat$_m$). The field $k$ is perfect, so $R = R^p(y, T)$, and $(y, T)$ is a $p$-basis of $R$ by (F3). Since $d(R) = m + 1$, Lemma 7.4.1, part 3, gives $R \cap \hat R^p = R^p$, so $c \notin \hat R^p$. The field $R$ is dense in $\hat R$, which is complete of rank one with the residue field $k$ and the value group $\Gamma_R$ (F4). So $\hat R$ is a rational complete field of rational rank $m$, with the rational coordinate system $(T, y)$. It is of the analytic regime because $d(R) = m + 1$. By (UP$_m$), $\hat R(c^{1/p})$ is a rational complete field of rational rank $m$. Lemma 7.4.1, parts 1 and 2, with $L = R$, $L' = R(c^{1/p})$ and $M = \hat R(c^{1/p})$, shows that $R(c^{1/p})$ is in the Setting, that its completion is $\hat R(c^{1/p})$, and that $d(R(c^{1/p})) = m + 1$. Theorem 7.4.9, part 1, gives HR($R(c^{1/p})$).

Conversely, assume (UP-rat$_m$), and let $\mathbb{F}$ and $c$ be as in (UP$_m$). Take a rational coordinate system $(T, X)$ of $\mathbb{F}$, and put $R = k(T, X)$. By Lemma 7.4.10, part 1, $R$ is in the Setting with $\hat R = \mathbb{F}$ and $d(R) = m + 1$. So $R$ is a field as in (UP-rat$_m$), with $y = X$. By Lemma 7.4.10, part 4, with $g = c$, there is $g_0 \in R \setminus R^p$ such that $R(g_0^{1/p})$ is in the Setting with $d = m + 1$, its completion is $\mathbb{F}(g_0^{1/p})$, and $\mathbb{F}(c^{1/p})$ is isomorphic to $\mathbb{F}(g_0^{1/p})$ as a valued field over $k$. By (UP-rat$_m$), HR($R(g_0^{1/p})$) holds. By Theorem 7.4.9, part 1, $\mathbb{F}(g_0^{1/p})$ is a rational complete field of rational rank $m$. The isomorphism carries a rational coordinate system of $\mathbb{F}(g_0^{1/p})$ to one of $\mathbb{F}(c^{1/p})$ (the remark after Definition 7.4.8). So $\mathbb{F}(c^{1/p})$ is a rational complete field of rational rank $m$.

(2) Put $g = w^p \in L$. If $g = a^p$ with $a \in L$, then $w = a$ by the injectivity of the Frobenius map of $L(w)$, which is false. So $g \notin L^p$. Since $d(L) = m + 1$, Lemma 7.4.1, part 3, gives $g \notin \hat L^p$. By (R1), $L(w) \cong L[Y]/(Y^p - g)$ over $L$, so we may take $w = g^{1/p}$ in an algebraic closure of $\hat L$, and then the valuation of $L(w)$ is the restriction of the valuation of $\hat L(w)$. By Theorem 7.4.9, part 1, $\hat L$ is a rational complete field of rational rank $m$, and it is of the analytic regime because $d(L) = m + 1$. By (UP$_m$), $\hat L(w)$ is a rational complete field of rational rank $m$. Lemma 7.4.1, parts 1 and 2, with $L' = L(w)$ and $M = \hat L(w)$, shows that $L(w)$ is in the Setting with the completion $\hat L(w)$ and with $d(L(w)) = m + 1$. Theorem 7.4.9, part 1, gives HR($L(w)$).

(3) Let $R$ and $c$ be as in (UP-rat$_m$). Lemma 7.4.1, part 2, with $L = R$, $L' = R(c^{1/p})$ and $M = \hat R(c^{1/p})$, shows that $R(c^{1/p})$ is in the Setting with the same $m$. By the hypothesis, HR($R(c^{1/p})$) holds. So (UP-rat$_m$) holds, and part 1 gives (UP$_m$).

(4) Let $(F, \nu)$ be in the Setting. If $d \le m$, then HR($F$) holds by Theorem 7.3.12, without (UP$_m$). Let $d = m + 1$.

Step 1: an admissible family. By Proposition 7.4.23, part 2, $F$ has an admissible family $x$, with some $t$. So $F | K$ is separable for $K = k(x)$, and we can form the tower $E_j = F^{p^j}(x)$.

Step 2: HR at the bottom. Theorem 7.4.19 gives $n_0 \ge 0$ such that HR($E_{n_0}$) holds.

Step 3: up the tower. We show HR($E_j$) for $j = n_0, n_0 - 1, \dots, 0$ by descending induction on $j$. The case $j = n_0$ is Step 2. Let $1 \le j \le n_0$, and assume HR($E_j$). By Lemma 7.4.12, part 1, $E_j$ is in the Setting with $d(E_j) = d = m + 1$. Put $w = t^{p^{j-1}}$. By Lemma 7.4.21, part 2, $w \notin E_j$, $w^p = t^{p^j} \in E_j$, and $E_{j-1} = E_j(w)$. The valuation of $E_{j-1}$ is the restriction of $\nu$, and it is the unique extension of (R1). Part 2 with $L = E_j$ gives HR($E_{j-1}$). For $j = 1$ we get HR($E_0$) = HR($F$). $\square$

Part 2 does not use Theorem 7.4.19. It says that under (UP$_m$) the property HR goes up along each purely inseparable step of degree $p$ in the analytic regime. Theorem 7.4.19 is needed only to start the climb.

### The good elements

Fix a rational complete field $\mathbb{F}$ of rational rank $m$ of the analytic regime. (UP$_m$) asks about all elements $c \in \mathbb{F} \setminus \mathbb{F}^p$ at once. We now sort the elements by the answer. Put
$$\mathcal{G}(\mathbb{F}) = \{c \in \mathbb{F} \setminus \mathbb{F}^p : \mathbb{F}(c^{1/p}) \text{ is a rational complete field of rational rank } m\}.$$
We call the elements of $\mathcal{G}(\mathbb{F})$ *good*. The set does not depend on any choice of coordinates. Section 6.11 writes $\mathcal{S}$ for this set. So (UP$_m$) says: $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each such $\mathbb{F}$.

For the estimates we fix a rational coordinate system $\zeta = (T, X_1, \dots, X_m)$ of $\mathbb{F}$ and put $R = k(\zeta)$. For $c \in \mathbb{F} \setminus \mathbb{F}^p$ we fix an index $j$ as in Lemma 7.4.10, part 2, for $g = c$, and we write $C_c$ for the constant $C_g$ of Lemma 7.4.10, part 3. It depends on $\zeta$ and $j$. We write $\Gamma = \Gamma_{\mathbb{F}}$.

**Proposition 7.4.28 (the good elements; Proposition 6.11.11).** Let $\mathbb{F}$, $\zeta$ and $R$ be as above.

1. Let $\varphi$ be an automorphism of the valued field $\mathbb{F}$ over $k$. Then $\varphi(\mathcal{G}(\mathbb{F})) = \mathcal{G}(\mathbb{F})$.
2. The set $\mathbb{F}^p$ is closed in $\mathbb{F}$. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Each $c'$ with $\nu(c' - c) > C_c$ is $\varphi(c)$ for an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$. So $\mathcal{G}(\mathbb{F})$ is open and closed in $\mathbb{F} \setminus \mathbb{F}^p$.
3. Let $c, c' \in \mathbb{F} \setminus \mathbb{F}^p$ with $\mathbb{F}^p(c) = \mathbb{F}^p(c')$. Then $\mathbb{F}(c^{1/p}) = \mathbb{F}(c'^{1/p})$ in an algebraic closure of $\mathbb{F}$, and $c \in \mathcal{G}(\mathbb{F})$ if and only if $c' \in \mathcal{G}(\mathbb{F})$. In particular, for $a, b \in \mathbb{F}$ with $a \ne 0$, $c$ is good if and only if $a^pc + b^p$ is good.
4. The coordinates are good: $T \in \mathcal{G}(\mathbb{F})$, and $X_i \in \mathcal{G}(\mathbb{F})$ for each $i$.
5. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$, and assume that $\nu(c - b^p) \notin p\Gamma$ for some $b \in \mathbb{F}$. Then $c$ is good.
6. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Then $\nu(c - b^p) \le C_c$ for each $b \in \mathbb{F}$. If $\nu(c' - c) > C_c$, then $\nu(c' - b^p) = \nu(c - b^p)$ for each $b \in \mathbb{F}$.

Status: a claim with a written proof. This is Proposition 6.11.11. Part 5 depends on Proposition 3.50.7 and Lemma 3.50.10, and so on Theorem 3.47.2 with its cited input. When $\Gamma$ is not finitely generated, the step from HR to a good ring in Proposition 3.50.7 uses Theorem 3.47.2 in case (a), and this case has no support in the literature that the project knows. The other parts do not use Section 3.50. The proof of Proposition 6.11.11 had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check, made in Chapter 6, is kept in the proof below. This text had no check by a second person. No outside expert has read it.

Lean: in the form with $\mathbb{F}^p(c)$: `Singularity.IsGoodElement k v p m c` says that $c$ is good, by `Singularity.T3StepCriterion.isGoodElement_iff`. Part 1 is `Singularity.T3StepCriterion.isGoodElement_algEquiv_iff`. Part 3 is `Singularity.T3StepCriterion.adjoin_eq_adjoin_iff` (the equality of the fields), `Singularity.isGoodElement_iff_of_pthPowerAdjoin_eq` and `Singularity.isGoodElement_pow_mul_add_pow_iff`. Part 4 is `Singularity.T3StepCriterion.isGoodElement_coordinate`, with the hypothesis that the coordinate is not a $p$-th power. All are on `main` (tamnd/singularity-lean#690 for the module `T3StepCriterion`). The first claim of part 2, that $\mathbb{F}^p$ is closed, is `Singularity.T3CompletionDegree.isClosed_pthPowers`. Part 6 is `Singularity.T3CompletionDegree.exists_pos_le_valuation_sub_pow` and `Singularity.T3CompletionDegree.valuation_sub_pow_eq_of_lt`, with some bound in place of the constant $C_c$. These three are on `main` (tamnd/singularity-lean#709). The other claims of part 2 and part 6 with one radius are `Singularity.T3GoodElementBall.exists_ball_algEquiv` and `exists_ball_isGoodElement_iff` (tamnd/singularity-lean#863): each $c'$ near $c$ is $\varphi(c)$ for an automorphism $\varphi$, is not a $p$-th power, has the same values $\nu(c' - b^p)$, and is good if and only if $c$ is good. `isOpen_setOf_isGoodElement`, `isOpen_setOf_not_isGoodElement` and `isClopen_setOf_isGoodElement` say that $\mathcal{G}(\mathbb{F})$ is open and closed in $\mathbb{F} \setminus \mathbb{F}^p$. The variants with the suffix `_of_coordinate` give the same for a rational coordinate system of the analytic regime. No named hypothesis. Part 5 is not in Lean. It needs Proposition 3.50.7, Lemma 3.50.10 and Theorem 7.4.9.

The idea. Goodness is a property of the valued field $\mathbb{F}(c^{1/p})$ over $k$. So it is kept by automorphisms of $\mathbb{F}$ (part 1), and it depends only on the field $\mathbb{F}^p(c)$ (part 3). By Lemma 7.4.10 the automorphisms move $c$ to every point of a small ball, so goodness is locally constant (part 2). A coordinate is good because its $p$-th root gives a new coordinate (part 4). A value outside $p\Gamma$ makes the step ramified, and then Section 3.50 applies (part 5). Part 6 is the Taylor bound of Lemma 7.4.4 applied to the first derivative along $c$.

*Proof.* (1) The map $\varphi$ maps $\mathbb{F}^p$ onto $\mathbb{F}^p$. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Then $\varphi(c) \notin \mathbb{F}^p$. The proof of Lemma 7.4.10, part 3, after the construction of $\varphi$, uses only that $\varphi$ is an automorphism of the valued field $\mathbb{F}$ over $k$. So it gives an isomorphism of valued fields $\mathbb{F}(c^{1/p}) \to \mathbb{F}(\varphi(c)^{1/p})$ over $k$. By the remark after Definition 7.4.8 it carries a rational coordinate system to a rational coordinate system. So if $c$ is good, then $\varphi(c)$ is good. The same argument for $\varphi^{-1}$ gives the other inclusion.

(2) The field $\mathbb{F}^p$ is closed by Lemma 7.2.2, part 1. The second claim is Lemma 7.4.10, part 3. Call two elements of $\mathbb{F} \setminus \mathbb{F}^p$ equivalent if an automorphism of the valued field $\mathbb{F}$ over $k$ maps one to the other. The equivalence classes are open in $\mathbb{F} \setminus \mathbb{F}^p$, because each class contains a ball around each of its points. By part 1, the set $\mathcal{G}(\mathbb{F})$ and its complement in $\mathbb{F} \setminus \mathbb{F}^p$ are unions of classes. So both are open, and $\mathcal{G}(\mathbb{F})$ is open and closed in $\mathbb{F} \setminus \mathbb{F}^p$.

(3) Let $\bar{\mathbb{F}}$ be an algebraic closure of $\mathbb{F}$. It is perfect, so the Frobenius map is an automorphism of $\bar{\mathbb{F}}$. Let $\psi$ be its inverse, $\psi(u) = u^{1/p}$. It maps $\mathbb{F}^p$ onto $\mathbb{F}$ and $c$ onto $c^{1/p}$, so it maps the field $\mathbb{F}^p(c)$ onto the field $\mathbb{F}(c^{1/p})$. So $\mathbb{F}(c^{1/p}) = \psi(\mathbb{F}^p(c)) = \psi(\mathbb{F}^p(c')) = \mathbb{F}(c'^{1/p})$. The valuation on this field is the unique extension of $\nu$ of (R1) in both cases. So $c$ is good exactly when $c'$ is good. For the last claim, $a^pc + b^p \in \mathbb{F}^p(c)$, and $c = a^{-p}((a^pc + b^p) - b^p) \in \mathbb{F}^p(a^pc + b^p)$. So the two fields are equal, and $a^pc + b^p \notin \mathbb{F}^p$ because $c \notin \mathbb{F}^p$.

(4) By Lemma 7.4.10, part 1, $\zeta$ is a $p$-basis of $\mathbb{F}$, so $T \notin \mathbb{F}^p$. Put $\mathbb{F}' = \mathbb{F}(T^{1/p})$ and $R' = k(T^{1/p}, X)$. Then $R \subseteq R'$, since $T = (T^{1/p})^p$. The closure of $R'$ in the complete field $\mathbb{F}'$ is a subfield. It contains $T^{1/p}$ and the closure $\mathbb{F}$ of $R$. So it is $\mathbb{F}'$, and $R'$ is dense in $\mathbb{F}'$. The field $R'$ is algebraic over $R$, so it has the transcendence degree $m + 1$, and its $m + 1$ generators are algebraically independent over $k$. The values $\nu(X_1), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$. By the remark after Definition 7.4.26, $\mathbb{F}'$ is complete of rank one, with the residue field $k$ and a value group of rational rank $m$. So $(T^{1/p}, X)$ is a rational coordinate system of $\mathbb{F}'$, and $T$ is good. For $X_i$ use $k(T, X_1, \dots, X_i^{1/p}, \dots, X_m)$ in the same way. Its values $\nu(X_i)/p$ and $\nu(X_l)$ for $l \ne i$ are again linearly independent over $\mathbb{Q}$.

(5) Put $g = c - b^p$. By part 3 with $a = 1$, $g \notin \mathbb{F}^p$, and $g$ is good exactly when $c$ is good. By Lemma 7.4.10, part 4, there is $g_0 \in R$ with $\nu(g_0) = \nu(g)$ such that $R' = R(g_0^{1/p})$ is in the Setting with $d(R') = m + 1$, its completion is $\mathbb{F}(g_0^{1/p})$, and $\mathbb{F}(g^{1/p}) \cong \mathbb{F}(g_0^{1/p})$ as valued fields over $k$. By (F4), $\Gamma_R = \Gamma$, so $\nu(g_0) \notin p\Gamma_R$. The field $R$ is in the Setting, and $R = k(X, T)$, so statement 3 of Proposition 3.50.7 holds for $R$. So $R$ has a good ring. Lemma 3.50.10 with $E = R$, $\ell = p$ and $g_0$ shows that $R'$ has a good ring. Proposition 3.50.7 gives HR($R'$). Theorem 7.4.9, part 1, shows that $\mathbb{F}(g_0^{1/p})$ is a rational complete field of rational rank $m$. The isomorphism carries a rational coordinate system across. So $g$ is good, and so is $c$.

(6) Use the $p$-basis $\zeta^{(j)}$ of Lemma 7.4.10, part 2, in which $c$ is the coordinate with the index $j$. Let $\mathcal{T}$ be its Taylor map (Lemma 7.4.3 calls it $T$). Then $\mathcal{T}(c) = c + Z_j$. By Lemma 7.4.3, part 5, $\mathcal{T}(b^p)$ is a series in the monomials $Z^{p\gamma}$. The monomial $Z_j = Z^{e_j}$, where $e_j$ is the $j$-th unit vector, is not of this form, since $p \ge 2$. So the coefficient of $Z_j$ in $\mathcal{T}(c - b^p)$ is $1$, that is, $\partial^{[e_j]}(c - b^p) = 1$. Lemma 7.4.4, part 2, gives $0 = \nu(1) \ge \nu(c - b^p) - C_c$. For the last claim, let $\nu(c' - c) > C_c$. Then $\nu(c' - c) > \nu(c - b^p)$, so $\nu(c' - b^p) = \nu((c - b^p) + (c' - c)) = \nu(c - b^p)$. $\square$

The distance of $c$ to the closed set $\mathbb{F}^p$ is $\operatorname{dist}(c, \mathbb{F}^p) = \sup_{b \in \mathbb{F}}\nu(c - b^p)$. It is finite for $c \notin \mathbb{F}^p$, because $\mathbb{F}^p$ is closed. The next lemma says what part 5 means for this distance.

**Lemma 7.4.29 (the distance to the $p$-th powers; Lemma 6.11.12).** Let $\mathbb{F}$ be as above, and let $c \in \mathbb{F} \setminus \mathbb{F}^p$.

1. $\operatorname{dist}(c, \mathbb{F}^p) \le C_c$.
2. Let $\nu(c - b^p) \notin p\Gamma$ for some $b \in \mathbb{F}$. Then $\nu(c - b'^p) \le \nu(c - b^p)$ for each $b' \in \mathbb{F}$. So the supremum $\operatorname{dist}(c, \mathbb{F}^p)$ is attained at $b$, and $c$ is good.
3. Let $\nu(c - b^p) \in p\Gamma$ for some $b \in \mathbb{F}$. Then there is $b' \in \mathbb{F}$ with $\nu(c - b'^p) > \nu(c - b^p)$.
4. If $c$ is not good, then $\nu(c - b^p) \in p\Gamma$ for each $b \in \mathbb{F}$, and the supremum $\operatorname{dist}(c, \mathbb{F}^p)$ is not attained.

Status: a claim with a written proof. This is Lemma 6.11.12. Part 2 depends on Proposition 7.4.28, part 5, and has its status. The proof of Lemma 6.11.12 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3StepCriterion.valuation_sub_pow_le` (part 2 without the claim that $c$ is good), `Singularity.T3StepCriterion.exists_valuation_sub_pow_lt` (part 3) and `Singularity.T3StepCriterion.forall_valuation_sub_pow_le_iff` (the supremum is attained at $b$ if and only if $\nu(c - b^p) \notin p\Gamma$), tamnd/singularity-lean#690, on `main`. The Lean statements use a multiplicative valuation, so each inequality is reversed there. Part 1, with some bound in place of $C_c$, is `Singularity.T3CompletionDegree.exists_pos_le_valuation_sub_pow` (tamnd/singularity-lean#709, on `main`). Part 4 and the claim of part 2 that $c$ is good are not in Lean.

The idea. Two values, one in $p\Gamma$ and one outside it, are different, so the smaller one wins. This gives part 2. If the value is in $p\Gamma$, the leading term of $c - b^p$ is a $p$-th power times a constant, and the constant is a $p$-th power in $k$. Subtracting it improves $b$. This gives part 3.

*Proof.* (1) This is Proposition 7.4.28, part 6.

(2) Let $b' \in \mathbb{F}$. Then $c - b'^p = (c - b^p) + (b - b')^p$. The value of $(b - b')^p$ is $\infty$ or lies in $p\Gamma$, so it differs from $\nu(c - b^p)$. The value of a sum of two terms with different values is the smaller value. So $\nu(c - b'^p) \le \nu(c - b^p)$. The last claim is Proposition 7.4.28, part 5.

(3) Write $\nu(c - b^p) = p\nu(a)$ with $a \in \mathbb{F}^\times$. Then $(c - b^p)/a^p$ has the value $0$. The residue field of $\mathbb{F}$ is $k$, so there is $\lambda \in k^\times$ with $\nu((c - b^p)/a^p - \lambda) > 0$. The field $k$ is perfect, so $\lambda = \mu^p$ for some $\mu \in k$. Put $b' = b + \mu a$. Then
$$c - b'^p = (c - b^p) - \mu^pa^p = a^p\Bigl(\frac{c - b^p}{a^p} - \lambda\Bigr),$$
and its value is larger than $p\nu(a) = \nu(c - b^p)$.

(4) If some value $\nu(c - b^p)$ were outside $p\Gamma$, then $c$ would be good by part 2. So all values are in $p\Gamma$. By part 3, no value is the largest one. $\square$

So the elements that may fail (UP$_m$) are the elements $c$ for which every approximation $b^p$ can be improved, while the values $\nu(c - b^p)$ stay below the finite bound $C_c$. Example 7.4.33 below shows that such elements can still be good.

### One link is one instance of (UP)

Theorem 7.4.27 shows that (UP$_m$) for all fields gives HR for all fields, and conversely. We now show that the match also holds one step at a time. One link of a tower is exactly one question "is this element good?", and each such question arises as the top link of a tower whose next level is a rational function field. This is the new result of the section.

**Proposition 7.4.30 (one link is one instance of (UP$_m$)).** Let $m \ge 1$.

1. Let $L$ be in the Setting with $d(L) = m + 1$, and assume HR($L$). Let $w$ be an element of an extension field of $L$ with $w \notin L$ and $g = w^p \in L$, and put $L' = L(w)$, with the unique extension of $\nu$ of (R1). Then $g \notin \hat L^p$, the field $\hat L$ is a rational complete field of rational rank $m$ of the analytic regime, $L'$ is in the Setting with $d(L') = m + 1$, and $\hat L' = \hat L(w)$. Also
$$\text{HR}(L') \iff g \in \mathcal{G}(\hat L).$$
2. Let $(F, \nu)$ be in the Setting with $d = m + 1$, let $x$ be admissible for $F$ with $t$, and form the tower $E_j = F^{p^j}(x)$. Let $j \ge 1$, and assume HR($E_j$). Then HR($E_{j-1}$) holds if and only if $t^{p^j} \in \mathcal{G}(\hat E_j)$. In particular, let $n_0$ be as in Theorem 7.4.19. If $t^{p^j} \in \mathcal{G}(\hat E_j)$ for $j = n_0, n_0 - 1, \dots, 1$, then HR($F$) holds. Here the condition for $j$ makes sense once HR($E_j$) is known from the condition for $j + 1$.
3. Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Then there are a field $F'$ in the Setting with $d(F') = m + 1$ and a family $X$ admissible for $F'$ with these properties. The field $E_1 = F'^p(X)$ of the tower of $F'$ for $X$ is a rational function field $k(T, X)$ whose completion is $\mathbb{F}$, so HR($E_1$) holds. The completion of $F' = E_0$ is isomorphic to $\mathbb{F}(c^{1/p})$ as a valued field over $k$. And HR($F'$) holds if and only if $c \in \mathcal{G}(\mathbb{F})$.
4. In part 1, $[\Gamma_{L'} : \Gamma_L]$ is $1$ or $p$. If it is $p$, then $g \in \mathcal{G}(\hat L)$, and HR($L'$) holds. If it is $1$, then $\nu(g - b^p) \in p\Gamma_L$ for each $b \in \hat L$, and the supremum $\operatorname{dist}(g, \hat L^p)$ is finite and not attained.

Status: a claim with a written proof, no check by a second person. New in this text. Parts 1 and 2 sharpen the proof of Theorem 7.4.27, part 2, to an equivalence. Part 3 is new. The ramified case of part 4 depends on Proposition 3.50.7 and Lemma 3.50.10, and so on Theorem 3.47.2 with its cited input. Parts 1 to 3 and the immediate case of part 4 do not depend on Section 3.50. No outside expert has read it.

Lean: only the first claim of part 4, that $[\Gamma_{L'} : \Gamma_L]$ is $1$ or $p$, in the general form of Volume 5, Lemma 4.6.4, part 2: `Singularity.relIndex_valueGroup_eq_one_or_eq` (on `main`). The rest is not in Lean.

The idea. Part 1 is Theorem 7.4.9 applied to both $L$ and $L'$: HR is the rationality of the completion, and the completion of $L'$ is $\hat L(g^{1/p})$. Part 2 applies part 1 to the links of Lemma 7.4.21, part 2. For part 3 we build a field $F'$ from $c$ by Lemma 7.4.10, part 4. We choose the coordinates such that $c$ is not in $\mathbb{F}^p(X)$, and we choose the approximation $g_0$ of $c$ so close that $g_0$ is not in $\mathbb{F}^p(X)$ either. Then $X$ together with $g_0$ is a $p$-basis, and the first level of the tower of $F' = R(g_0^{1/p})$ is $R$ itself. Part 4 splits by the value group: a new value gives the ramified radical step of Section 3.50, and no new value gives the immediate case of Lemma 7.4.29.

*Proof.* (1) If $g = a^p$ with $a \in L$, then $w = a$ by the injectivity of the Frobenius map of $L'$, which is false. So $g \notin L^p$, and $g \notin \hat L^p$ by Lemma 7.4.1, part 3. By Theorem 7.4.9, part 1, $\hat L$ is a rational complete field of rational rank $m$, and it is of the analytic regime because $d(L) = m + 1$. By (R1) we may take $w = g^{1/p}$ in an algebraic closure of $\hat L$, with the valuation of $L'$ equal to the restriction of the valuation of $\hat L(w)$. Lemma 7.4.1, parts 1 and 2, with $M = \hat L(w)$, shows that $L'$ is in the Setting, that $\hat L' = \hat L(w)$, and that $d(L') = m + 1$. Theorem 7.4.9, part 1, for $L'$ says that HR($L'$) holds if and only if $\hat L(g^{1/p})$ is a rational complete field of rational rank $m$. By the definition of $\mathcal{G}(\hat L)$, this means $g \in \mathcal{G}(\hat L)$.

(2) By Lemma 7.4.12, part 1, $E_j$ is in the Setting with $d(E_j) = m + 1$. By Lemma 7.4.21, part 2, $E_{j-1} = E_j(w)$ with $w = t^{p^{j-1}} \notin E_j$ and $w^p = t^{p^j} \in E_j$. Part 1 with $L = E_j$ gives the equivalence. For the last claim, HR($E_{n_0}$) holds by Theorem 7.4.19. Apply the equivalence for $j = n_0, n_0 - 1, \dots, 1$ in turn. We end with HR($E_0$) = HR($F$).

(3) Step 1: coordinates with $c \notin \mathbb{F}^p(X)$. Let $(T, X)$ be a rational coordinate system of $\mathbb{F}$ with $\zeta = (T, X_1, \dots, X_m)$, and let $M_0, \dots, M_m$ be as in Lemma 7.4.10, part 2. Then $c \notin M_j$ for some $j$. If $j = 0$, then $c \notin M_0 = \mathbb{F}^p(X)$, and we keep $(T, X)$. Let $j \ge 1$. Let $W$ be the $\mathbb{Q}$-vector space spanned by the values $\nu(X_l)$ with $l \ne j$. Then $\nu(X_j) \notin W$. If $\nu(T) \in W$ and $\nu(T) + p\nu(X_j) \in W$, then $p\nu(X_j) \in W$, which is false. So there is $e \in \{0, 1\}$ with $\nu(T) + pe\nu(X_j) \notin W$. Put
$$T' = X_j, \qquad X'_j = TX_j^{pe}, \qquad X'_l = X_l \text{ for } l \ne j.$$
Then $k(T', X') = k(T, X) = R$, because $T = X'_jX_j^{-pe}$. So the $m + 1$ generators $T', X'$ of $R$ are algebraically independent over $k$, and $R$ is dense in $\mathbb{F}$. The values $\nu(X'_1), \dots, \nu(X'_m)$ are linearly independent over $\mathbb{Q}$ by the choice of $e$. So $(T', X')$ is a rational coordinate system of $\mathbb{F}$. The element $X_j^{pe}$ is a nonzero element of $\mathbb{F}^p$, so $\mathbb{F}^p(X') = \mathbb{F}^p(T, X_l : l \ne j) = M_j$, and $c \notin \mathbb{F}^p(X')$. We rename $(T', X')$ as $(T, X)$. Now $(T, X)$ is a rational coordinate system, $R = k(T, X)$, and $c \notin \mathbb{F}^p(X)$.

Step 2: the choice of $g_0$. The field $\mathbb{F}^p(X)$ is finite over the complete field $\mathbb{F}^p$ (Lemma 7.2.2, part 1), so it is closed in $\mathbb{F}$ by (F1). Since $c \notin \mathbb{F}^p(X)$, the number $\delta_0 = \operatorname{dist}(c, \mathbb{F}^p(X))$ is finite: otherwise $c$ would be a limit of elements of the closed set $\mathbb{F}^p(X)$. Let $C_c$ be the constant of Lemma 7.4.10, part 3, for $g = c$ and the coordinate system $(T, X)$. By (F5) there is $g_0 \in R$ with
$$\nu(g_0 - c) > \max(C_c, \nu(c), \delta_0).$$
By Lemma 7.4.10, part 4, $g_0 \notin R^p$, the field $F' = R(\theta_0)$ with $\theta_0 = g_0^{1/p}$ is in the Setting with $d(F') = m + 1$, its completion is $\mathbb{F}(\theta_0)$, and $\mathbb{F}(\theta_0) \cong \mathbb{F}(c^{1/p})$ as valued fields over $k$. If $g_0$ were in $\mathbb{F}^p(X)$, then $\nu(c - g_0) \le \delta_0$, which is false. So $g_0 \notin \mathbb{F}^p(X)$.

Step 3: the tower of $F'$. The family $X$ is $p$-independent in $\mathbb{F}$, as a part of the $p$-basis $\zeta$, and $g_0 \notin \mathbb{F}^p(X)$. By Lemma 7.2.2, part 3, $(X, g_0)$ is $p$-independent in $\mathbb{F}$. The monomials in $X$ and $g_0$ with exponents less than $p$ are then linearly independent over $\mathbb{F}^p$, and so over the smaller field $R^p$. So $(X, g_0)$ is $p$-independent in $R$. It has $m + 1$ elements, and $[R : R^p] = p^{m+1}$ by (F3). So $R = R^p(X, g_0)$. Next, $F' = R(\theta_0)$, so $F'^p = R^p(\theta_0^p) = R^p(g_0)$. Hence
$$E_1 = F'^p(X) = R^p(g_0, X) = R.$$
Also $F'^p(X, \theta_0) = R(\theta_0) = F'$. This field has $m + 1$ generators over $F'^p$, and $[F' : F'^p] = p^{m+1}$ by (F3). So $(X, \theta_0)$ is a $p$-basis of $F'$ by Lemma 7.2.2, part 3. The values of $X$ are linearly independent over $\mathbb{Q}$. So $X$ is admissible for $F'$ with $\theta_0$. The field $E_1 = R = k(T, X)$ lies in its own henselization, so HR($E_1$) holds with $(X, T)$, and $\hat E_1 = \mathbb{F}$ by Lemma 7.4.10, part 1.

Step 4: the equivalence. Part 1 with $L = R$ and $w = \theta_0$ gives: HR($F'$) holds if and only if $g_0 \in \mathcal{G}(\mathbb{F})$. Since $\nu(g_0 - c) > C_c$, Proposition 7.4.28, part 2, gives an automorphism of the valued field $\mathbb{F}$ over $k$ that maps $c$ to $g_0$. By Proposition 7.4.28, part 1, $g_0$ is good if and only if $c$ is good.

(4) Each element $v$ of $L'$ has $v^p \in L$ (proof of (R1)). So $p\Gamma_{L'} \subseteq \Gamma_L$, and the group $\Gamma_{L'}/\Gamma_L$ is killed by $p$. By (F4) it has at most $[L' : L] = p$ elements. So its order is $1$ or $p$.

The ramified case. Let $[\Gamma_{L'} : \Gamma_L] = p$. Take $v \in L'$ with $\nu(v) \notin \Gamma_L$, and put $u = v^p \in L$. Then $\nu(u) = p\nu(v) \notin p\Gamma_L$, and $v \notin L$. So $L \subsetneq L(v) \subseteq L'$, and $L(v) = L'$ because $[L' : L] = p$. The field $L$ satisfies statement 3 of Proposition 3.50.7, because HR($L$) holds and $L$ lies in a henselization of $k(x, t)$ for suitable $x$ and $t$. So $L$ has a good ring. Lemma 3.50.10 with $E = L$, $\ell = p$ and the element $u$ shows that $L' = L(v)$ has a good ring. Proposition 3.50.7 gives HR($L'$). By part 1, $g \in \mathcal{G}(\hat L)$.

The immediate case. Let $\Gamma_{L'} = \Gamma_L$. By (F4), $\hat L' = \hat L(w)$ has the value group $\Gamma_L$, and so does $\hat L$. Let $b \in \hat L$. Then $g - b^p = (w - b)^p$ in $\hat L(w)$, so $\nu(g - b^p) = p\nu(w - b) \in p\Gamma_L$. Taking the supremum over $b$ gives $\operatorname{dist}(g, \hat L^p) = p\operatorname{dist}(w, \hat L)$. The field $\hat L$ is complete, so it is closed in $\hat L(w)$, and $w \notin \hat L$ because $g \notin \hat L^p$. So $\operatorname{dist}(w, \hat L)$ is finite. Assume that it is attained at some $b \in \hat L$, and put $\delta = \nu(w - b)$. Since $\delta \in \Gamma_L$, there is $a \in \hat L$ with $\nu(a) = \delta$. The element $(w - b)/a$ of $\hat L(w)$ has the value $0$, and the residue field of $\hat L(w)$ is $k$ (F4). So there is $\lambda \in k^\times$ with $\nu((w - b)/a - \lambda) > 0$. Put $b' = b + \lambda a \in \hat L$. Then $\nu(w - b') = \nu(a) + \nu((w - b)/a - \lambda) > \delta$. This contradicts the choice of $b$. So the supremum is not attained, and so $\operatorname{dist}(g, \hat L^p)$ is not attained either. $\square$

We do not know whether, in part 2, HR($F$) gives HR($E_j$) for each $j$ for the given admissible $x$. Proposition 7.4.22, part 3, gives it for a special choice of $x$, namely the family $y$ of HR($F$).

Part 3 is a converse to part 2 at the top of the tower. It does not say that the lower levels $E_j$, $j \ge 2$, of the tower of $F'$ for $X$ are rational function fields, and we do not claim it.

**Corollary 7.4.31 (four forms of the step).** Let $m \ge 1$. These statements are equivalent.

1. (UP$_m$).
2. For each $L$ in the Setting with the rational rank $m$, $d(L) = m + 1$ and HR($L$), and for each $w$ with $w \notin L$ and $w^p \in L$, HR($L(w)$) holds.
3. For each $F'$ in the Setting with the rational rank $m$ and $d(F') = m + 1$, and for each family $x$ admissible for $F'$ such that HR($F'^p(x)$) holds, HR($F'$) holds.
4. HR($F$) holds for each $(F, \nu)$ in the Setting with the rational rank $m$.

Status: a claim with a written proof, no check by a second person. New in this text. The equivalence of statements 1 and 4 is Theorem 6.11.10, and the step from statement 1 to statement 4 depends on Theorem 7.4.19. The forms 2 and 3 are new. None of the four statements is known for any $m \ge 3$. No outside expert has read it.

This statement is not in Lean.

The idea. Statement 2 is the single step of Theorem 7.4.27, part 2. Statement 3 is the top link of a tower. Proposition 7.4.30, part 3, shows that the top links already contain every instance of (UP$_m$).

*Proof.* Statement 1 gives statement 2 by Theorem 7.4.27, part 2.

Statement 2 gives statement 3. Let $F'$ and $x$ be as in statement 3, with $x$ admissible with $t$, and put $E_1 = F'^p(x)$. By Lemma 7.4.12, part 1, $E_1$ is in the Setting with $d(E_1) = m + 1$. By Lemma 7.4.21, part 2, with $j = 1$, $F' = E_1(t)$, $t \notin E_1$ and $t^p \in E_1$. Statement 2 with $L = E_1$ and $w = t$ gives HR($F'$).

Statement 3 gives statement 1. Let $\mathbb{F}$ and $c$ be as in (UP$_m$). Proposition 7.4.30, part 3, gives $F'$ and an admissible $X$ with HR($F'^p(X)$). Statement 3 gives HR($F'$). By Proposition 7.4.30, part 3, $c \in \mathcal{G}(\mathbb{F})$, that is, $\mathbb{F}(c^{1/p})$ is a rational complete field of rational rank $m$.

Statements 1 and 4 are equivalent by Theorem 7.4.27, parts 3 and 4. $\square$

So, to prove (UP$_m$), it is enough to climb one link: from a rational function field $E_1 = k(T, X)$ with $d(E_1) = m + 1$ to a field $F'$ with $F'^p(X) = E_1$. This is the form (UP-rat$_m$) with the extra information that $X$ stays admissible.

**Example 7.4.32 (a ramified link).** Let $F = k(x, u)$ be the field of Example 7.2.22, with a prime $\ell \ne p$, $\nu(x) = 1$ and $\nu(u) = 1 - 1/\ell$. So $m = 1$, $s = 1$ and $d = 2$. Put $g = x(1 + u)$, let $\theta = g^{1/p}$, and let $L' = F(\theta)$.

1. HR($F$) holds, and $\nu(g) = 1 \notin p\Gamma_F$. So the link $F \subseteq L'$ is ramified, and $g \in \mathcal{G}(\hat F)$ by Proposition 7.4.30, part 4.
2. The pair $(u, g)$ is a rational coordinate system of $\hat F$, so $g \in \mathcal{G}(\hat F)$ also by Proposition 7.4.28, part 4, without Section 3.50.
3. $L' = k(u, \theta)$ is a rational function field, and HR($L'$) holds with $(\theta, u)$.
4. $\operatorname{dist}(g, \hat F^p) = 1$, and it is attained at $b = 0$.

Status: elementary, from Example 7.2.22. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The field $F$ is a rational function field $k(x, u)$, and $\nu(x) = 1 \ne 0$. It lies in its own henselization, so HR($F$) holds with $(x, u)$. We have $\nu(u) > 0$, so $\nu(1 + u) = 0$ and $\nu(g) = 1$. By Example 7.2.22, $\Gamma_F \subseteq \mathbb{Z}[1/\ell]$. If $1 = p\gamma$ with $\gamma \in \mathbb{Z}[1/\ell]$, then $1/p \in \mathbb{Z}[1/\ell]$, which is false because $p \ne \ell$. So $\nu(g) \notin p\Gamma_F$. Then $\nu(\theta) = 1/p \notin \Gamma_F$, so $[\Gamma_{L'} : \Gamma_F] = p$. Proposition 7.4.30, part 4, applies.

(2) We have $x = g/(1 + u)$, so $k(u, g) = k(u, x) = F$. So $u$ and $g$ are algebraically independent over $k$, $k(u, g)$ is dense in $\hat F$, and $\nu(g) = 1$ is not $0$. So $(T, X) = (u, g)$ is a rational coordinate system of $\hat F$, and $X = g$ is good by Proposition 7.4.28, part 4.

(3) We have $x = \theta^p/(1 + u)$, so $L' = k(x, u, \theta) = k(u, \theta)$. This field has the transcendence degree $2$, so $u$ and $\theta$ are algebraically independent. The value $\nu(\theta) = 1/p$ is not $0$. So HR($L'$) holds with $(\theta, u)$.

(4) Lemma 7.4.29, part 2, with $b = 0$: the value $\nu(g - 0) = 1$ is not in $p\Gamma_F = p\Gamma_{\hat F}$. So $\nu(g - b'^p) \le 1$ for each $b'$, with equality at $b' = 0$. $\square$

**Example 7.4.33 (an immediate link).** Let $F = k(x, t)$ be the field of Example 7.4.24, with $m = 1$, $\Gamma_F = \mathbb{Z}[1/p]$ and $d = 2$. Then $(T, X) = (t, x)$ is a rational coordinate system of $\mathbb{F} = \hat F$.

1. Both $x$ and $t$ are good. The links $F \subseteq F(x^{1/p})$ and $F \subseteq F(t^{1/p})$ are immediate, and HR holds for both bigger fields.
2. $\operatorname{dist}(x, \mathbb{F}^p) = 2$ and $\operatorname{dist}(t, \mathbb{F}^p) = 0$, and neither supremum is attained.
3. Each element $c \in \mathbb{F} \setminus \mathbb{F}^p$ has $\nu(c - b^p) \in p\Gamma$ for each $b \in \mathbb{F}$. So Proposition 7.4.28, part 5, never applies in $\mathbb{F}$.

Status: elementary, from Theorem 6.10.15. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The field $F$ is a rational function field in $x$ and $t$, it is dense in $\mathbb{F}$, and $\nu(x) = 1$. So $(t, x)$ is a rational coordinate system, and $\mathbb{F}$ is of the analytic regime because $d = 2$. By Proposition 7.4.28, part 4, $t$ and $x$ are good. The field $F(x^{1/p}) = k(x^{1/p}, t)$ is a rational function field with $\nu(x^{1/p}) = 1/p \ne 0$, so HR holds for it. The same holds for $F(t^{1/p}) = k(x, t^{1/p})$. By (R1) the value groups of these fields lie in $p^{-1}\Gamma_F = \mathbb{Z}[1/p] = \Gamma_F$. So both links are immediate.

(2) Let $b \in \mathbb{F}$. Then $x - b^p = (x^{1/p} - b)^p$, so $\nu(x - b^p) = p\nu(x^{1/p} - b)$. By Theorem 6.10.15, part 4, $\nu(f - x^{1/p}) \le 2/p$ for each $f \in \mathbb{F}$, and $\sup_{f \in F}\nu(f - x^{1/p}) = 2/p$. So $\operatorname{dist}(x^{1/p}, \mathbb{F}) = 2/p$. If the value $2/p$ were attained at some $f \in \mathbb{F}$, take $f' \in F$ with $\nu(f' - f) > 2/p$. Then $\nu(f' - x^{1/p}) = 2/p$, and the supremum over $F$ would be attained, which Theorem 6.10.15, part 4, excludes. So $\operatorname{dist}(x, \mathbb{F}^p) = p \cdot 2/p = 2$, and it is not attained. The same argument with the bound $0$ of Theorem 6.10.15, part 4, gives $\operatorname{dist}(t, \mathbb{F}^p) = 0$, not attained.

(3) We have $\Gamma = \mathbb{Z}[1/p] = p\Gamma$. $\square$

The two examples show the two cases of Proposition 7.4.30, part 4. The second one shows that the converse of Lemma 7.4.29, part 4, is false: $x$ is good, all values $\nu(x - b^p)$ lie in $p\Gamma$, and the distance is not attained. So these two properties do not detect bad elements. In Example 7.4.24 the tower of $F$ for $x$ consists of rational function fields. So HR($E_j$) holds for all $j$, and by Proposition 7.4.30, part 2, $t^{p^j} \in \mathcal{G}(\hat E_j)$ for each $j \ge 1$.

**Remark 7.4.34 (gaps found and repaired, and changes of route).** We list the places where this section adds to the earlier proofs in Sections 6.9 and 6.11.

1. A gap. The earlier proof of Lemma 6.9.1, part 2, used without proof that a valuation and a positive multiple of it give the same henselian subfields and the same henselizations. Section 6.9 says this. Lemma 7.4.12, part 2, proves the facts we need: a subfield is henselian if and only if its image under $\varphi_n$ is henselian, and $\varphi_n$ maps $h_\Omega(E)$ onto $h_\Omega(\varphi_n(E))$. The proof uses only the definition of a henselian field by the uniqueness of extensions and the description of $h_\Omega(E)$ as the least henselian subfield that contains $E$ (Lemma 3.52.1, part 1).
2. A change of route. The earlier proof of Theorem 6.11.10, part 4, climbed from $K.F^{p^{n_0}}$ to $F$ along a list of $p$-power roots of generators of $F$. That proof was correct. Here we climb the tower $E_{n_0} \subseteq \dots \subseteq E_0$ of Section 6.9 instead, with the explicit generators $t^{p^{j-1}}$ of Lemma 7.4.21, part 2. This needs an admissible $x$, which Proposition 7.4.23, part 2, provides. The explicit links are what Proposition 7.4.30, part 2, uses.
3. Added steps. Step 1 of the proof of Proposition 7.4.18 writes out the Krasner argument that gives $l_0$, with the bound $r\kappa'$. The proof of Proposition 7.4.23 writes out the choice of the values, which the earlier proof in Chapter 6 left to the earlier proof of Lemma 6.8.1 (now Lemma 7.3.9). The proof of Proposition 7.4.22, part 1, says why a polynomial with distinct roots that divides $(Y - \sigma)^p$ is $Y - \sigma$. Proposition 7.4.22, part 3, adds that $(y, t)$ is a $p$-basis of $F$. Proposition 7.4.25 says which parts of the proofs of Proposition 7.4.15 and Theorem 7.4.19 it reuses.
4. Separated dependences. Theorem 7.4.2, parts 3 and 4, and Theorem 7.4.19 in the case $d \le m$ now rest on Theorem 7.3.12 and Corollary 7.2.16. So HR($F$) in these statements does not depend on Theorem 3.47.2. Theorem 7.4.19 in the case $d = m + 1$ rests on Corollary 7.2.13 and Theorem 7.2.15. Only Proposition 7.4.28, part 5, Lemma 7.4.29, part 2, and the ramified case of Proposition 7.4.30, part 4, use Section 3.50, and so Theorem 3.47.2.

We found no false step in the earlier proofs in Sections 6.9 and 6.11 of the statements that this section restates.

Status: a remark on the text. New in this text, with no check by a second person.

This statement is not in Lean.

### Exercises

1. In Example 7.4.24, show that $[E_{j-1} : E_j] = p$ and $\Gamma_{E_j} = \Gamma_{E_{j-1}}$ for each $j \ge 1$, without Lemma 7.4.21. Hint: $E_j = k(x, t^{p^j})$, and $\Gamma_F = \mathbb{Z}[1/p]$ is divisible by $p$.
2. Let $L$ be a valued field of rank one and characteristic $p$, let $g \in L \setminus L^p$, and let $\theta = g^{1/p}$. Show that $p\Gamma_{L(\theta)} \subseteq \Gamma_L$, that $[\Gamma_{L(\theta)} : \Gamma_L] \in \{1, p\}$, and that the residue field of $L(\theta)$ is purely inseparable over the residue field of $L$. Hint: (R1) and (F4).
3. Let $\mathbb{F}$ be as in Proposition 7.4.28, and let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Show that $c$ is good if and only if $c^{-1}$ is good. Hint: $\mathbb{F}^p(c^{-1}) = \mathbb{F}^p(c)$, and Proposition 7.4.28, part 3.
4. In Example 7.4.11, show that $u + x$ is good, by a rational coordinate system that contains $u + x$. Hint: $k(u + x, x) = k(u, x)$.
5. Show that the condition $\nu(T' - T) > \rho$ in Lemma 7.4.16 cannot be weakened to $\nu(T' - T) \ge \rho$. Hint: take $l = k$ and $T = x$ in $k((x)) \subseteq \Omega$ with $\nu(x) = 1$. Then $\rho = 1$. Take $T' = x^p$, and show that the closure of $k(x^p)$ is $k((x^p))$, which does not contain $x$.
6. Let $z \in F^m$. Show that $\varphi_n(C_z) = C_{\varphi_n(z)}$, where $C_z$ is the closure in $\Omega$ of the algebraic closure of $k(z)$. Hint: $\varphi_n$ is an automorphism and a homeomorphism of $\Omega$ (Lemma 7.4.12, part 1), and it maps $k$ onto $k$.
7. In Example 7.4.24 put $F' = F$ and $F_1 = k(x^p, t)$. Show that $F'^p \subseteq F_1$, $[F' : F_1] = p$ and $F_1 = F'^p(t)$. Show that $z = t$ is admissible for $F'$ with $x$, and that $F_1$ is the field $E_1$ for $z$. Hint: $\nu(t) = -1/p \ne 0$, and $(t, x)$ is a $p$-basis.
8. Let $\mathbb{F}$ be as in Proposition 7.4.28, and let $c \in \mathbb{F}$ with $\nu(c) \notin p\Gamma$. Show that $\operatorname{dist}(c, \mathbb{F}^p) = \nu(c)$, attained at $b = 0$, and that $c$ is good. Show that $c$ is good also when $\nu(c - b^p) \notin p\Gamma$ for some $b$, without Section 3.50, in the special case $c = X_1(1 + T)$ with $\nu(T) > 0$. Hint: Lemma 7.4.29, part 2, and for the special case the rational coordinate system $(T, X_1(1 + T), X_2, \dots, X_m)$.
9. Show that (UP$_m$) holds if and only if it holds for the elements $c$ with $\nu(c - b^p) \in p\Gamma_{\mathbb{F}}$ for each $b \in \mathbb{F}$ and with $\operatorname{dist}(c, \mathbb{F}^p)$ not attained. Say which result of Section 3.50 this uses. Hint: Lemma 7.4.29, part 4.

### What this section does not prove

- It does not prove (UP$_m$) for any $m \ge 3$. Problem 6.11.13 is open, and so are the equivalent forms of Corollary 7.4.31.
- It does not prove Target T3 for any $m \ge 3$, local uniformization in characteristic $p$ in dimension 4 or more, or $\mathrm{Res}(p, 4)$.
- It does not prove HR($F$) for any field with $d = m + 1$ for which HR was not known. Theorem 7.4.27 only reduces HR for all fields of the Setting to (UP$_m$).
- For $m \le 2$, (UP$_m$) holds by Theorem 3.48.7 and Theorem 7.1.3, part 4 (Remark 7.1.4). This rests on cited work, and this section does not prove it again.
- It does not prove the facts (A1) to (A6) on analytic curves, and it does not check the quoted Theorems 7.4.13 and 7.4.14 or their proofs in [Tem13] and [KK05]. It does not use Theorem 6.9.3.
- It does not show that the sufficient condition after Problem 6.11.13 is also necessary.
- It does not decide whether HR($F$) gives HR($E_j$) for a given admissible $x$ (Proposition 7.4.30, part 2).
- It does not show that the lower levels of the tower in Proposition 7.4.30, part 3, are rational function fields.
- It gives no method for the good or bad status of the elements of Lemma 7.4.29, part 4. This immediate case with a distance that is not attained is the open core of (UP$_m$).

### Status

- Lemmas 7.4.1 and 7.4.3 and the examples are elementary, with proofs. Definitions 7.4.8 and 7.4.26 are definitions. Theorems 7.4.13 and 7.4.14 are quoted. The other restated statements are claims of this project with written proofs, taken from Sections 6.9 and 6.11.
- In their form in Chapter 6, these proofs had one line by line check inside the project by a reader who did not write them, except for Lemma 6.11.1, the proof of Proposition 6.9.13 and the parts named in the status lines above.
- Proposition 7.4.30 and Corollary 7.4.31 are new. They are claims with a written proof, with no check by a second person. Lemma 7.4.21, part 2, and the first claim of Proposition 7.4.22, part 3, are new as well.
- The text of this section, its proofs in this form, the examples, Remark 7.4.34 and the exercises had no check by a second person.
- Theorem 7.4.19, Proposition 7.4.25, Theorem 7.4.27, part 4, and Proposition 7.4.30, part 2, depend on the quoted Theorems 7.4.13 and 7.4.14 and on the facts (A1) to (A6). Proposition 7.4.28, part 5, Lemma 7.4.29, part 2, and the ramified case of Proposition 7.4.30, part 4, depend on Proposition 3.50.7 and Lemma 3.50.10, and so on Theorem 3.47.2 in case (a) when the value group is not finitely generated.
- (UP$_m$) is open for each $m \ge 3$. No outside expert has read this section. Lean has Definitions 7.4.8 and 7.4.26 and some parts of Proposition 7.4.28, Lemma 7.4.29 and Proposition 7.4.30 (on `main`), and the named hypothesis for Theorem 7.4.27, part 4 (tamnd/singularity-lean#720). Later Lean work proves Lemmas 7.4.3, 7.4.4 and 7.4.10, Theorems 7.4.5 and 7.4.9 and Corollary 7.4.7, Theorem 7.4.2 except part 3 for $d \le m$, and Lemma 7.4.1 in the cases that Lemma 7.4.10 uses, with no named hypothesis (tamnd/singularity-lean#775, tamnd/singularity-lean#778, tamnd/singularity-lean#799, tamnd/singularity-lean#807, tamnd/singularity-lean#821, tamnd/singularity-lean#845, tamnd/singularity-lean#847, tamnd/singularity-lean#848). It proves parts 2 to 5 of Lemma 7.4.12 and the key step of part 1, Lemma 7.4.21 and Propositions 7.4.22 and 7.4.23, with no named hypothesis (tamnd/singularity-lean#774, tamnd/singularity-lean#779, tamnd/singularity-lean#794, tamnd/singularity-lean#832), and the first claim of Corollary 7.4.20 (tamnd/singularity-lean#859). Theorems 7.4.13 and 7.4.14 enter Lean as the named hypotheses `TemkinSplitDisc` and `KnafKuhlmannTrivialBase` (tamnd/singularity-lean#849), and the fact (A1) is proved (tamnd/singularity-lean#853). Lean also proves Proposition 7.4.28, part 2, and part 6 with one radius (tamnd/singularity-lean#863), so parts 1 to 4 and 6 of it are in Lean. It proves Proposition 7.4.15 under the named hypothesis `TemkinSplitDisc` (tamnd/singularity-lean#873), Lemma 7.4.16 (tamnd/singularity-lean#896), Lemma 7.4.17 under the named hypothesis `KnafKuhlmannTrivialBase` (tamnd/singularity-lean#871), and the second claim of Corollary 7.4.20 (tamnd/singularity-lean#876). It also proves Proposition 7.4.18 in full under the named hypothesis `KnafKuhlmannTrivialBase` (tamnd/singularity-lean#907, tamnd/singularity-lean#912, tamnd/singularity-lean#913, tamnd/singularity-lean#916, with Krasner's lemma from tamnd/singularity-lean#893), the perturbation step of Theorem 7.4.19 (tamnd/singularity-lean#875), and the step from statement 2 to statement 1 of Proposition 7.4.25 (tamnd/singularity-lean#877), the last two under the named hypothesis `PerturbationOfGenerators`. The step from statement 1 to statement 3 of Proposition 7.4.25, Theorem 7.4.19 in full, part 5 of Proposition 7.4.28 and Theorem 7.4.27 are not in Lean. Lean proves (UP$_m$) when the value group is finitely generated (tamnd/singularity-lean#834, Proposition 7.12.20). Lean does not prove (UP$_m$) when the value group is not finitely generated, and it does not prove Theorem 7.4.27. Section 7.9 describes the Lean work.

### Notes and references

The base change of Section 6.9 follows the proof of Temkin for transcendence defect one [Tem13, Theorem 3.2.6 and Step 2 of the proof of Theorem 3.3.1]. Section 6.9 quotes that step as Theorem 6.9.3. This section does not use it. The theorem of Knaf and Kuhlmann gives the field of constants inside the henselization of a rational function field. The automorphisms of Theorem 7.4.5 are the classical Taylor substitution along a $p$-basis, with the Hasse derivatives; see [Mat, Section 26] for $p$-bases, and Bourbaki, Algebra, Chapter V, for derivations in characteristic $p$. The estimate of Lemma 7.4.4 is an elementary form of the bounds for a finite basis of a vector space over a complete field; see Bosch, Güntzer and Remmert, Non-Archimedean Analysis, Section 2.3. We know no source for Theorems 7.4.9 and 7.4.27 and Proposition 7.4.30 in this form. We did not search the literature in full, so this does not show that they are new.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Theorem 3.2.6, quoted in Theorem 7.4.13, and the definitions of a terminal point and of a split disc (pages 9, 32, 33, 38 and 42 of the arXiv version), in Proposition 7.4.15.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846, arXiv math/0304159. Used: Theorem 3.4, quoted in Theorem 7.4.14 and as Theorem 2.6.5, in Lemma 7.4.17.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and algebraic closures, through (F1), (F2), (F4) and (F6).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through (F3), (R2) and Lemma 7.4.3.
