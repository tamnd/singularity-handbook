---
title: The completion decides henselian rationality, and the step by a p-th root
nodes: []
sources: [Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The completion decides henselian rationality, and the step by a p-th root

This section works in the open case of Section 6.8: the fields $F$ of the Setting with $d = m + 1$, where $[\hat F : \hat F^p] = p^d$. It shows that for these fields HR($F$) depends only on the completion $\hat F$ as a valued field over $k$ (Theorem 6.11.8). The tool is a family of automorphisms of a complete field with a finite $p$-basis (Theorem 6.11.5). Then the section reduces HR($F$) for all fields of the Setting to one statement on complete fields, the step by a $p$-th root (UP) (Theorem 6.11.10). One part of this reduction uses Theorem 6.9.9. The section ends with what is known about (UP) (Proposition 6.11.11, Lemma 6.11.12 and Remark 6.11.14), and it states (UP) as an open problem (Problem 6.11.13).

All statements of this section are claims with a written proof, apart from the definition, the open problem and the remark. This section does not solve Problem 6.1.2 or Problem 6.8.16. It does not prove HR($F$) for a field with $d = m + 1$ for which HR($F$) was open. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The idea

Let $d = m + 1$. If HR($F$) holds with $x$ and $t$, then $k(x, t)$ is dense in $F$, because the henselization of a field of rank one lies in its completion. Conversely, if $k(x, t)$ is dense in $F$, then $(x, t)$ is a $p$-basis of $\hat F$, and so of $F$, and the Krasner step gives HR($F$) (Theorem 6.11.2). So HR($F$) asks for a dense subfield $k(x, t)$ of $F$.

A dense subfield of $\hat F$ is not enough at first sight, because its generators need not lie in $F$. Here automorphisms help. Let $\zeta$ be a finite $p$-basis of a complete field $\mathbb{F}$. The Taylor map along $\zeta$ gives the Hasse derivatives $\partial^{[\alpha]}$ of $\mathbb{F}$ (Lemma 6.11.3). The equivalence of norms over $\mathbb{F}^p$ gives a linear bound for them (Lemma 6.11.4). So the series $\sum_\alpha\partial^{[\alpha]}(g)\delta^\alpha$ converges for each small $\delta$, and it gives an automorphism of $\mathbb{F}$ that maps $\zeta$ to $\zeta + \delta$ (Theorem 6.11.5). An automorphism maps a dense subfield to a dense subfield. So we can move the generators of a dense subfield $k(\zeta)$ of $\hat F$ into $F$ (Corollary 6.11.6).

Then we fix the complete field and change the function field. A complete field is *rational* if it has a dense subfield $k(T, X)$ of a given form (Definition 6.11.7). For $d = m + 1$, HR($F$) holds if and only if $\hat F$ is rational (Theorem 6.11.8). Each element $g \notin \mathbb{F}^p$ of a rational complete field $\mathbb{F}$ is the image under an automorphism of an element $g_0$ of the dense rational subfield (Lemma 6.11.9). So the question whether $\mathbb{F}(g^{1/p})$ is rational is a question on the function field $k(T, X)(g_0^{1/p})$. With Theorem 6.9.9 this turns HR($F$) for all fields of the Setting into the statement (UP) on one step by a $p$-th root (Theorem 6.11.10).

### The setting of this section

We use the notation of Section 6.1, the facts (F1) to (F5), and the setting of Section 6.8. So $\Omega$ is the completion of an algebraic closure of $\hat F$, and $F^h = h_\Omega(F)$ is the henselization of $F$ in $\Omega$. It lies in $\hat F$, and $F$ is dense in $F^h$. For a field $L$ in the Setting we write $d(L)$ for the number with $[\hat L : \hat L^p] = p^{d(L)}$, and $d = d(F)$, as in Lemma 6.1.3. By Theorem 6.8.3, HR($F$) holds when $d \le m$. By Corollary 6.8.14, $d = m + 1$ holds exactly when $\hat F$ is separable over $F$. We call this case the *analytic regime*. It is the open case.

All valuations in this section have rank one and real values, and they are trivial on $k$. A subfield $E$ of a valued field $L$ is dense in $L$ if for each $z \in L$ and each $\gamma \in \Gamma_L$ there is $c \in E$ with $\nu(z - c) > \gamma$. By Lemma 3.45.5, part 4, we can then take each real number in place of $\gamma$. So density is transitive: if $E \subseteq E' \subseteq L$, $E$ is dense in $E'$ and $E'$ is dense in $L$, then $E$ is dense in $L$. The closure of a subfield is a subfield. A complete subfield of a valued field is closed in it, because a sequence in the subfield that converges in the big field is a Cauchy sequence in the subfield. If $L$ is complete and $E$ is dense in $L$, then $L$ is a completion of $E$, and we write $\hat E = L$.

An *isomorphism of valued fields over $k$* from $(L, \nu)$ to $(L', \nu')$ is an isomorphism of fields $\sigma \colon L \to L'$ over $k$ with $\nu' \circ \sigma = \nu$. An *automorphism of the valued field $L$ over $k$* is such an isomorphism from $L$ to $L$.

For a family $\zeta = (\zeta_0, \dots, \zeta_n)$ and $\alpha \in \mathbb{N}^{n+1}$ we write $\zeta^\alpha = \prod_i\zeta_i^{\alpha_i}$ and $|\alpha| = \sum_i\alpha_i$. For a real family $C = (C_0, \dots, C_n)$ we put $C \cdot \alpha = \sum_iC_i\alpha_i$, and $\nu(\zeta) \cdot \alpha = \sum_i\alpha_i\nu(\zeta_i)$. We write $\alpha < p^r$ if $\alpha_i < p^r$ for each $i$, and $\beta \le \alpha$ if $\beta_i \le \alpha_i$ for each $i$. We put $\binom{\alpha}{\beta} = \prod_i\binom{\alpha_i}{\beta_i}$, with $\binom{\alpha_i}{\beta_i} = 0$ if $\beta_i > \alpha_i$. We write $e_j$ for the vector with the entry $1$ at the index $j$ and $0$ elsewhere.

Three facts on $p$-th powers are used often.

- (P1) Let $L$ be a complete field of characteristic $p$. The Frobenius map is an isomorphism of $L$ onto $L^p$ that multiplies the values by $p$. So $L^p$ is complete, and it is closed in $L$ (Lemma 7.2.2, part 1).
- (P2) Let $L$ be a field of characteristic $p$, let $u \in L$ with $u \notin L^p$, and let $u^{1/p}$ be the $p$-th root of $u$ in an algebraic closure of $L$. Then $[L(u^{1/p}) : L] = p$, and a valuation of $L$ has exactly one extension to $L(u^{1/p})$. Indeed, put $\theta = u^{1/p}$. The minimal polynomial of $\theta$ over $L$ divides $X^p - u = (X - \theta)^p$, so it is $(X - \theta)^e$ with $1 \le e \le p$. Its coefficient of $X^{e-1}$ is $-e\theta$, and it lies in $L$. If $e < p$, then $e$ is a unit, so $\theta \in L$ and $u \in L^p$, which is false. So $e = p$. The $p$-th power of each element of $L(\theta)$ lies in $L$, so each extension $\nu'$ of $\nu$ satisfies $\nu'(v) = \nu(v^p)/p$.
- (P3) Let $L$ be a field of characteristic $p$ with a finite $p$-basis $b = (b_1, \dots, b_e)$. Each $u \in L$ has exactly one expansion $u = \sum_\beta a_\beta^pb^\beta$, with the sum over $\beta \in \{0, \dots, p - 1\}^e$ and $a_\beta \in L$, because the Frobenius map is injective. Let $N \supseteq L$ be a field in which $b$ is $p$-independent. Then $u \in N^p$ if and only if $u \in L^p$. Indeed, if $u = c^p$ with $c \in N$, then $u = c^pb^0$ is an expansion over $N^p$. The expansion over $L^p$ is also an expansion over $N^p$, so by uniqueness $a_\beta = 0$ for $\beta \ne 0$, and $u = a_0^p$.

### Dense rational subfields

**Lemma 6.11.1 (finite extensions and the completion).** Let $(L, \nu)$ be a valued field of rank one.

1. Let $M$ be a finite extension of $\hat L$, with the extension of $\nu$ of (F1), and let $L' \subseteq M$ be a subfield with $L \subseteq L'$, such that $\hat L$ and $L'$ generate $M$. Then $L'$ is dense in $M$, so $M$ is a completion of $L'$. If $L$ is in the Setting and $L'$ is finite over $L$, then $L'$ is in the Setting, with the same $m$, and $d(L') = d(L)$.
2. Let $L$ be in the Setting with $d(L) = m + 1$, and let $z$ be a $p$-basis of $L$. Then $z$ is a $p$-basis of $\hat L$. For each $u \in L$ we have $u \in \hat L^p$ if and only if $u \in L^p$.

Status: elementary. We give the proof, and we do not claim it as a result of the project.

Lean: as for Lemma 7.4.1, only part 1 in the cases that Lemma 6.11.9 uses, in the module `T3RationalSetting` (tamnd/singularity-lean#845): `Singularity.T3RationalSetting.isT2Data_of_dense`, `isAnalyticCompletion_of_dense` and `setting_rootField`. No named hypothesis. Part 1 for a general finite extension, and part 2, are not in Lean.

*Proof.* See Lemma 7.4.1, which gives the full proof. $\square$

**Theorem 6.11.2 (dense rational subfields).** Let $(F, \nu)$ be in the Setting. Let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, let $t \in F$, and put $E = k(x, t)$.

1. If $k(x, t) \subseteq F \subseteq k(x, t)^h$ as in statement 3 of Proposition 3.50.7, that is, if there is an embedding of $F$ in $E^h$ over $E$ that respects the valuations, then $E$ is dense in $F$ and in $\hat F$.
2. Let $d = m + 1$, and assume that $E$ is dense in $F$. Then $(x, t)$ is a $p$-basis of $F$ and of $\hat F$, it is a separating transcendence basis of $F$, and there is an embedding of $F$ in $E^h$ over $E$ that respects the valuations. So HR($F$) holds with $x$ and $t$. Also $h_{F^h}(E) = F^h$.
3. HR($F$) holds if and only if there are $x$ and $t$ as above such that $k(x, t)$ is dense in $F$.
4. Let $d = m + 1$, let $x \in (F^h)^m$ have values that are linearly independent over $\mathbb{Q}$, let $t \in F^h$, and assume that $k(x, t)$ is dense in $\hat F$. Then HR($F$) holds.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof of part 2 given here is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.4.2. Parts 1 and 2 and part 3 for $d = m + 1$ are in the module `T3RationalDense` (tamnd/singularity-lean#799), with `Singularity.T3RationalDense.hasRationalHenselianSubfield_iff_exists_dense` for part 3. Part 4 is `Singularity.T3RationalHenselian.hasRationalHenselianSubfield_of_dense_henselization` (tamnd/singularity-lean#847). No named hypothesis. Part 3 for each $d$ is `Singularity.T3DenseRationalAll.hasRationalHenselianSubfield_iff_exists_dense` (tamnd/singularity-lean#973), with the named hypothesis `Singularity.T3HRSmall.CompletionIsAlgClosed` for $d \le m$.

*Proof.* See Theorem 7.4.2, which gives the full proof. Remark 7.4.34, item 4, says on which results parts 3 and 4 there depend. $\square$

The proof of part 2 uses $d = m + 1$ at one place: it gives that the $m + 1$ elements $x, t$ are $p$-independent in $\hat F$. When $d \le m$ a dense subfield $k(x, t)$ does not give this, and part 3 uses Theorem 6.8.3 in that case.

### Automorphisms of a complete field with a finite p-basis

In this part $\mathbb{F}$ is a field of characteristic $p$ that contains $k$, and $\zeta = (\zeta_0, \dots, \zeta_n)$ is a finite $p$-basis of $\mathbb{F}$. From Lemma 6.11.4 on, $\mathbb{F}$ is also complete with a valuation $\nu$ of rank one that is trivial on $k$.

**Lemma 6.11.3 (the Taylor map along a $p$-basis).** Let $\mathbb{F}$ and $\zeta$ be as above, and let $Z = (Z_0, \dots, Z_n)$ be variables.

1. For each $r \ge 1$ the monomials $\zeta^\beta$ with $\beta < p^r$ are a basis of $\mathbb{F}$ over $\mathbb{F}^{p^r}$.
2. For each $r \ge 1$ there is exactly one ring homomorphism $T_r \colon \mathbb{F} \to A_r = \mathbb{F}[Z]/(Z_0^{p^r}, \dots, Z_n^{p^r})$ that is the identity on $\mathbb{F}^{p^r}$ and maps $\zeta_i$ to $\zeta_i + Z_i$ for each $i$.
3. For $g \in \mathbb{F}$ and $\alpha \in \mathbb{N}^{n+1}$ let $\partial^{[\alpha]}(g)$ be the coefficient of $Z^\alpha$ in $T_r(g)$, for some $r$ with $\alpha < p^r$. This does not depend on $r$. The map $T(g) = \sum_\alpha\partial^{[\alpha]}(g)Z^\alpha$ is a ring homomorphism $T \colon \mathbb{F} \to \mathbb{F}[[Z]]$.
4. We have $\partial^{[0]}(g) = g$ and $T(\zeta_i) = \zeta_i + Z_i$. Each $\partial^{[\alpha]}$ is additive. If $\alpha < p^r$, then $\partial^{[\alpha]}$ is linear over $\mathbb{F}^{p^r}$. Each $\partial^{[\alpha]}$ is linear over $k$, and $\partial^{[\alpha]}(\lambda) = 0$ for $\lambda \in k$ and $\alpha \ne 0$. For $g, h \in \mathbb{F}$
$$\partial^{[\alpha]}(gh) = \sum_{\beta + \gamma = \alpha}\partial^{[\beta]}(g)\partial^{[\gamma]}(h).$$
5. For $a \in \mathbb{F}$ we have $T(a^p) = \sum_\gamma(\partial^{[\gamma]}a)^pZ^{p\gamma}$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

Lean: as for Lemma 7.4.3, in the modules `T3RationalTaylor` (tamnd/singularity-lean#821) and `T3RationalTaylorBasis` (tamnd/singularity-lean#848), for a finite $p$-basis over a perfect field $k$. The map $T$ is `Singularity.T3RationalTaylor.taylor`, and the uniqueness `eq_taylor` replaces the maps $T_r$ of part 2. No named hypothesis.

*Proof.* See Lemma 7.4.3, which gives the full proof. $\square$

**Lemma 6.11.4 (a linear bound).** Let $\mathbb{F}$ be complete, with a valuation $\nu$ of rank one that is trivial on $k$, and let $\zeta = (\zeta_0, \dots, \zeta_n)$ be a finite $p$-basis of $\mathbb{F}$.

1. There is a real number $c \ge 0$ such that for all $a_\beta \in \mathbb{F}$, with $\beta < p$,
$$\min_\beta\nu(a_\beta^p\zeta^\beta) \ge \nu\Bigl(\sum_{\beta < p}a_\beta^p\zeta^\beta\Bigr) - c.$$
2. Put $C_i = \nu(\zeta_i) + cp/(p - 1)$ for $0 \le i \le n$. Then for each $g \in \mathbb{F}$ and each $\alpha \in \mathbb{N}^{n+1}$
$$\nu(\partial^{[\alpha]}g) \ge \nu(g) - C \cdot \alpha.$$

Here $\nu(\zeta_i)$ is the value with its sign, and no condition on the signs is needed.

Status: a claim with a written proof. The equivalence of norms is quoted. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text: the statement has no condition on the signs of the values $\nu(\zeta_i)$. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.4.4. Part 1 is `Singularity.T3RationalComplete.exists_coeff_bound` (tamnd/singularity-lean#775), in multiplicative form. Part 2 is `Singularity.T3RationalTaylor.exists_valuation_hasse_le` (tamnd/singularity-lean#821). No named hypothesis.

*Proof.* See Lemma 7.4.4, which gives the full proof. There the constant $c$ is called $\kappa$. $\square$

**Theorem 6.11.5 (automorphisms of the complete field).** Let $\mathbb{F}$, $\zeta$ and $C$ be as in Lemma 6.11.4. Let $\delta \in \mathbb{F}^{n+1}$, $\delta \ne 0$, with $\varepsilon = \min_i(\nu(\delta_i) - C_i) > 0$. For $g \in \mathbb{F}$ put
$$\varphi_\delta(g) = \sum_{\alpha}\partial^{[\alpha]}(g)\delta^\alpha = \lim_{N \to \infty}S_N(g), \quad S_N(g) = \sum_{|\alpha| \le N}\partial^{[\alpha]}(g)\delta^\alpha.$$
Then the limit exists, and $\varphi_\delta$ is an automorphism of the valued field $\mathbb{F}$ over $k$ with $\varphi_\delta(\zeta_i) = \zeta_i + \delta_i$ for each $i$ and $\nu(\varphi_\delta(g) - g) \ge \nu(g) + \varepsilon$ for each $g$. It is a homeomorphism of $\mathbb{F}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.4.5, `Singularity.T3RationalComplete.TaylorData.exists_ringEquiv` and `Singularity.T3RationalComplete.exists_algEquiv` (tamnd/singularity-lean#775), over a perfect field $k$, in multiplicative form. The Lean line of Theorem 7.4.5 gives the condition that replaces $\nu(\delta_i) > C_i$. No named hypothesis.

*Proof.* See Theorem 7.4.5, which gives the full proof. $\square$

If $\delta = 0$ we put $\varphi_\delta = \mathrm{id}$, and the claims of Theorem 6.11.5 hold as well.

**Corollary 6.11.6 (moving a dense subfield into $F$).** Let $(F, \nu)$ be in the Setting with $d = m + 1$. Let $\zeta = (\zeta_0, \dots, \zeta_m) \in \hat F^{m+1}$ be such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$ and $k(\zeta)$ is dense in $\hat F$. Then $\zeta$ is a $p$-basis of $\hat F$, and there is $\zeta' \in F^{m+1}$ with $\nu(\zeta'_i) = \nu(\zeta_i)$ for each $i$ such that $k(\zeta')$ is dense in $F$. So HR($F$) holds, with $x = (\zeta'_1, \dots, \zeta'_m)$ and $t = \zeta'_0$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text: no normalization of the signs of the values is used. No outside expert has read it, and it is not in a journal.

Lean: as for Corollary 7.4.7, `Singularity.T3RationalComplete.isPBasisFamily_of_dense` and `exists_dense_algEquiv` (tamnd/singularity-lean#778), with the last step HR($F$) as `Singularity.T3RationalDense.hasRationalHenselianSubfield_of_dense_completion` (tamnd/singularity-lean#799). No named hypothesis.

*Proof.* See Corollary 7.4.7, which gives the full proof. $\square$

### The completion decides HR

**Definition 6.11.7 (rational complete field).** Let $m \ge 1$. A *rational complete field of rational rank $m$* is a valued field $(\mathbb{F}, \nu)$ with $k \subseteq \mathbb{F}$ such that $\mathbb{F}$ is complete, $\nu$ has rank one and is trivial on $k$, the residue field is $k$, the value group has the rational rank $m$, and there are $T, X_1, \dots, X_m \in \mathbb{F}$, algebraically independent over $k$, such that $\nu(X_1), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$ and $k(T, X)$ is dense in $\mathbb{F}$. We call $(T, X)$ a *rational coordinate system* of $\mathbb{F}$. We say that $\mathbb{F}$ is *of the analytic regime* if $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$.

This statement is not in Lean.

**Theorem 6.11.8 (the completion decides HR).** Let $(F, \nu)$ be in the Setting with $d = m + 1$.

1. HR($F$) holds if and only if $\hat F$ is a rational complete field of rational rank $m$.
2. Let $(F', \nu')$ be in the Setting, with the same $m$ and with $d(F') = m + 1$. Assume that there are an isomorphism of fields $\sigma \colon \hat F \to \hat F'$ over $k$ and a real number $c > 0$ with $\nu' \circ \sigma = c\nu$. Then HR($F$) holds if and only if HR($F'$) holds.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.4.9. Part 1 is `Singularity.T3RationalDense.hasRationalHenselianSubfield_iff_isRationalCompleteField`, and part 2 is `hasRationalHenselianSubfield_iff_of_algEquiv` (tamnd/singularity-lean#799). No named hypothesis.

*Proof.* See Theorem 7.4.9, which gives the full proof. $\square$

So in the analytic regime HR($F$) is a property of the valued field $\hat F$ over $k$. Two fields of the analytic regime with isomorphic completions both have HR, or both do not have it.

### The step by a p-th root

**Lemma 6.11.9 (the exchange and the ball).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, let $\zeta = (\zeta_0, \dots, \zeta_m) = (T, X_1, \dots, X_m)$ be a rational coordinate system, and put $R = k(\zeta)$.

1. The family $\zeta$ is a $p$-basis of $\mathbb{F}$. The field $R$ is in the Setting, $\hat R = \mathbb{F}$, and $d(R) = m + 1$.
2. Let $g \in \mathbb{F}$ with $g \notin \mathbb{F}^p$. Then there is $j \in \{0, \dots, m\}$ such that the family $\zeta^{(j)}$ that we get from $\zeta$ when we replace $\zeta_j$ by $g$ is a $p$-basis of $\mathbb{F}$.
3. Let $g$ and $j$ be as in part 2, and let $C_g$ be the constant with the index $j$ of Lemma 6.11.4 for the $p$-basis $\zeta^{(j)}$. Let $g' \in \mathbb{F}$ with $\nu(g' - g) > C_g$. Then there is an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ with $\varphi(g) = g'$, and $g' \notin \mathbb{F}^p$. The map $\varphi$ extends to an isomorphism of valued fields $\mathbb{F}(g^{1/p}) \to \mathbb{F}(g'^{1/p})$ over $k$.
4. In part 3 we can take $g' = g_0 \in R$ with $\nu(g_0) = \nu(g)$. Then $g_0 \in R$ and $g_0 \notin R^p$. The field $R(g_0^{1/p})$ is in the Setting, its completion is $\mathbb{F}(g_0^{1/p})$, and $d(R(g_0^{1/p})) = m + 1$. So $\mathbb{F}(g^{1/p})$ is isomorphic, as a valued field over $k$, to the completion of the field $R(g_0^{1/p})$ of the Setting.

Here $\mathbb{F}(g^{1/p})$ lies in an algebraic closure of $\mathbb{F}$, and it has the extension of $\nu$ of (P2).

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text: part 2 is the exchange of one element of the $p$-basis. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.4.10, in the modules `T3RationalComplete` (tamnd/singularity-lean#778), `T3RationalRoot` (tamnd/singularity-lean#807) and `T3RationalSetting` (tamnd/singularity-lean#845). Part 3 is `Singularity.T3RationalComplete.exists_algEquiv_apply_eq`, with the extension to $\mathbb{F}(g^{1/p})$ as `Singularity.T3RationalRoot.exists_algEquiv_root`. With the claims on the Setting, part 4 is `Singularity.T3RationalSetting.exists_mem_setting_algEquiv_root`. The Lean line of Lemma 7.4.10 gives the other names. No named hypothesis.

*Proof.* See Lemma 7.4.10, which gives the full proof. $\square$

We now state the two forms of the step by a $p$-th root. Fix $m \ge 1$.

- (UP) For each rational complete field $\mathbb{F}$ of rational rank $m$ of the analytic regime and each $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$, the field $\mathbb{F}(s^{1/p})$ is a rational complete field of rational rank $m$.
- (UP-rat) Let $R = k(y_1, \dots, y_m, T)$ be a rational function field over $k$ in $m + 1$ variables, with a valuation $\nu$ such that $(R, \nu)$ is in the Setting, $d(R) = m + 1$, and $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$. Then for each $s \in R$ with $s \notin R^p$, HR($R(s^{1/p})$) holds.

In (UP) the field $\mathbb{F}(s^{1/p})$ is complete by (F1). Its value group lies in $p^{-1}\Gamma_{\mathbb{F}}$, so it has the rational rank $m$, and its residue field is finite over $k$ by (F4), so it is $k$. So (UP) asks only for a rational coordinate system of $\mathbb{F}(s^{1/p})$.

**Theorem 6.11.10 (the step by a $p$-th root and HR).** Let $m \ge 1$.

1. (UP) holds if and only if (UP-rat) holds.
2. Assume (UP). Let $L$ be in the Setting with $d(L) = m + 1$, and assume HR($L$). Let $w$ be an element of an extension field of $L$ with $w \notin L$ and $w^p \in L$, and give $L(w)$ the extension of $\nu$, which is unique by (P2). Then HR($L(w)$) holds.
3. If HR($F$) holds for each $(F, \nu)$ in the Setting with this $m$, then (UP) holds.
4. Assume that Theorem 6.9.9 holds. If (UP) holds, then HR($F$) holds for each $(F, \nu)$ in the Setting with this $m$.

Status: a claim with a written proof. Part 4 depends on Theorem 6.9.9, and it uses only the statement of that theorem. Parts 1 to 3 do not depend on it. The theorem had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text: the proof of part 1 says why $s \notin \hat R^p$, and part 4 goes up from $K.F^{p^N}$ to $F$ by steps of degree $p$. The proof of $s \notin \hat R^p$ through $p$-bases and the choice of $x$ in the proof of part 4 are new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.4.27, whose Lean line gives the names. Part 3 is `Singularity.T3GoodElementRamified.stepByPthRootProblem_of_hasRationalHenselianSubfield` (tamnd/singularity-lean#1000), in the form `StepByPthRootProblem p m`, with no named hypothesis. It asks HR($F$) only for the fields of the Setting with $d(F) = m + 1$. Part 4, for the wild fields with $d = m + 1$, is the named hypothesis `Singularity.T3Assembly.HRLargeOfStep p r` (on `main`, tamnd/singularity-lean#720), and the Lean line of Theorem 7.4.27 gives its Lean proofs under named hypotheses. Part 2 is in Lean only in the Frobenius form of Theorem 7.4.27, part 2. Part 1 is not in Lean.

*Proof.* See Theorem 7.4.27, which gives the full proof. Its proof of part 4 takes another route through the tower of Section 6.9 (Remark 7.4.34, item 2). $\square$

Part 2 of Theorem 6.11.10 does not use Theorem 6.9.9. So (UP) alone gives: in the analytic regime, HR goes up along each purely inseparable extension of degree $p$.

### The good elements

Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, let $\zeta = (T, X_1, \dots, X_m)$ be a rational coordinate system, and put $R = k(\zeta)$. Let
$$\mathcal{S} = \{s \in \mathbb{F} \setminus \mathbb{F}^p : \mathbb{F}(s^{1/p}) \text{ is a rational complete field of rational rank } m\}.$$
For $s \in \mathbb{F} \setminus \mathbb{F}^p$ fix $j$ as in Lemma 6.11.9, part 2, for $g = s$, and let $C_s$ be the constant $C_g$ of Lemma 6.11.9, part 3. For a subset $A \subseteq \mathbb{F}$ put $\operatorname{dist}(s, A) = \sup_{a \in A}\nu(s - a)$, as in Section 6.8.

**Proposition 6.11.11 (the good elements).** Let $\mathbb{F}$, $\zeta$, $R$ and $\mathcal{S}$ be as above.

1. If $\varphi$ is an automorphism of the valued field $\mathbb{F}$ over $k$, then $\varphi(\mathcal{S}) = \mathcal{S}$.
2. The set $\mathbb{F}^p$ is closed in $\mathbb{F}$. For each $s \in \mathbb{F} \setminus \mathbb{F}^p$, each $s'$ with $\nu(s' - s) > C_s$ is $\varphi(s)$ for an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$. So the orbits of these automorphisms in $\mathbb{F} \setminus \mathbb{F}^p$ are open, and $\mathcal{S}$ is open and closed in $\mathbb{F} \setminus \mathbb{F}^p$.
3. Let $s, s' \in \mathbb{F} \setminus \mathbb{F}^p$ with $\mathbb{F}^p(s) = \mathbb{F}^p(s')$. Then $\mathbb{F}(s^{1/p}) = \mathbb{F}(s'^{1/p})$ in an algebraic closure of $\mathbb{F}$, and $s \in \mathcal{S}$ if and only if $s' \in \mathcal{S}$. In particular, for $b, c \in \mathbb{F}$ with $c \ne 0$, $s \in \mathcal{S}$ if and only if $c^ps + b^p \in \mathcal{S}$.
4. $T \in \mathcal{S}$, and $X_i \in \mathcal{S}$ for each $i$.
5. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and assume that $\nu(s - b^p) \notin p\Gamma_{\mathbb{F}}$ for some $b \in \mathbb{F}$. Then $s \in \mathcal{S}$.
6. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$. Then $\nu(s - b^p) \le C_s$ for each $b \in \mathbb{F}$. If $\nu(s' - s) > C_s$, then $\nu(s' - b^p) = \nu(s - b^p)$ for each $b \in \mathbb{F}$.

Status: a claim with a written proof. Part 5 depends on Proposition 3.50.7 and Lemma 3.50.10, and so on Theorem 3.47.2 with its cited input. When $\Gamma_{\mathbb{F}}$ is not finitely generated, the step from HR to a good ring in Proposition 3.50.7 uses Theorem 3.47.2 in case (a), and this case has no literature support known to the project. The proposition had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text: the input of part 5 is Lemma 3.50.10. No outside expert has read it, and it is not in a journal.

Lean: as for Proposition 7.4.28, in the form with $\mathbb{F}^p(c)$, in the modules `T3StepCriterion` (tamnd/singularity-lean#690, on `main`), `T3CompletionDegree` (tamnd/singularity-lean#709, on `main`) and `T3GoodElementBall` (tamnd/singularity-lean#863). The Lean line of Proposition 7.4.28 gives the names part by part. These parts have no named hypothesis. Part 5 is `Singularity.T3GoodElementRamified.isGoodElement_of_valuation_sub_pow_ne` (tamnd/singularity-lean#1000), with the named hypothesis `Singularity.T3Assembly.RationalM p m`. `Singularity.T3RankOneDefectless.rationalM_holds` (tamnd/singularity-lean#1013) proves `RationalM p m` with no named hypothesis, so part 5 holds in Lean with no named hypothesis. No theorem on `main` states part 5 with this hypothesis removed.

*Proof.* See Proposition 7.4.28, which gives the full proof. $\square$

**Lemma 6.11.12 (the distance to the $p$-th powers).** Let $\mathbb{F}$ and $\mathcal{S}$ be as above, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$.

1. $\operatorname{dist}(s, \mathbb{F}^p) \le C_s < \infty$.
2. If $\nu(s - b^p) \notin p\Gamma_{\mathbb{F}}$ for some $b \in \mathbb{F}$, then $\nu(s - b'^p) \le \nu(s - b^p)$ for each $b' \in \mathbb{F}$. So the supremum $\operatorname{dist}(s, \mathbb{F}^p)$ is attained at $b$, and $s \in \mathcal{S}$.
3. If $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ for some $b \in \mathbb{F}$, then there is $b' \in \mathbb{F}$ with $\nu(s - b'^p) > \nu(s - b^p)$.
4. So if $s \notin \mathcal{S}$, then $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ for each $b \in \mathbb{F}$, and the supremum $\operatorname{dist}(s, \mathbb{F}^p)$ is not attained.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.4.29. Part 2 without the claim $s \in \mathcal{S}$ is `Singularity.T3StepCriterion.valuation_sub_pow_le`, and part 3 is `Singularity.T3StepCriterion.exists_valuation_sub_pow_lt` (tamnd/singularity-lean#690, on `main`). Part 1, with some bound in place of $C_s$, is `Singularity.T3CompletionDegree.exists_pos_le_valuation_sub_pow` (tamnd/singularity-lean#709, on `main`). No named hypothesis. Part 4 and the claim $s \in \mathcal{S}$ of part 2 are not in Lean.

*Proof.* See Lemma 7.4.29, which gives the full proof. $\square$

So the elements $s$ that are not known to lie in $\mathcal{S}$ are those for which each $b$ with $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ has a better $b'$. Then $s$ is the limit of no sequence $(b_l^p)$, but the values $\nu(s - b_l^p)$ increase to a finite bound.

**Problem 6.11.13 (the step by a $p$-th root).** Let $m \ge 3$. Prove (UP): let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$. Show that $\mathbb{F}(s^{1/p})$ is a rational complete field. In the notation above, show that $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$.

Status: solved by Theorem 7.14.1, part 2, for each $m \ge 3$. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The problem was open when this section was written, and we keep its statement as it was. Lean proves its Lean form with no named hypothesis, as the Lean line says.

Lean: `Singularity.StepByPthRootProblem p m` (Section 7.9). It is (UP) for this $m$, for each prime $p$ and each algebraically closed field $k$ of characteristic $p$, in multiplicative form. The valuation takes values in $\mathbb{R}_{\ge 0}$, so it has rank one as in Definition 6.11.7, and the values $\nu(X_i)$ are independent in multiplicative notation, which is linear independence over $\mathbb{Q}$. The statement asks for a rational coordinate system of the subfield $\mathbb{F}^p(s)$ of $\mathbb{F}$ in place of $\mathbb{F}(s^{1/p})$ (Definition 7.4.26). `Singularity.T3StepCriterion.stepByPthRootStatement_iff` (tamnd/singularity-lean#690) proves that this is the same as a rational coordinate system of $\mathbb{F}(s^{1/p})$ with the extension of $\nu$, through the map $u \mapsto u^p$. The other conditions of Definition 6.11.7 for $\mathbb{F}(s^{1/p})$ hold by (F1) and (F4), as the text after (UP) shows. This last step is on paper and not in Lean. `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035) proves `StepByPthRootProblem p m` for each $p$ and each $m$, with no named hypothesis. It depends only on the axioms `propext`, `Classical.choice` and `Quot.sound`. It applies `Singularity.T3NonFGAssembly.stepByPthRootProblem_holds` (tamnd/singularity-lean#1025), which needs `Singularity.T3RationalMProof.LimitStepFactsRF m` for each $m$, the quoted input of Lemma 7.5.21 in Setting RF, to `Singularity.T3RankOneDefectless.limitStepFactsRF_holds` (tamnd/singularity-lean#1013), which proves this input. For a finitely generated value group, `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834) gives a second proof. Section 7.12 gives the Lean proof.

A sufficient condition. Assume that for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there are an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ and a rational coordinate system $(T', X')$ of $\mathbb{F}$ with $\mathbb{F}^p(\varphi(s)) = \mathbb{F}^p(T')$, for example $\varphi(s) = c^pT' + b^p$ with $b, c \in \mathbb{F}$ and $c \ne 0$. Then $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. Indeed, $T' \in \mathcal{S}$ by Proposition 6.11.11, part 4, for the system $(T', X')$, so $\varphi(s) \in \mathcal{S}$ by part 3, and $s \in \mathcal{S}$ by part 1. We do not know whether this condition is also necessary. If $\mathbb{F}(s^{1/p})$ is rational with a rational coordinate system $(T'', X'')$, we do not know how to find a rational coordinate system of $\mathbb{F}$ of the form above. The field $\mathbb{F}$ is complete and different from $\mathbb{F}(s^{1/p})$, so it is closed and not dense in $\mathbb{F}(s^{1/p})$. So the method of Corollary 6.11.6, which needs a dense subfield, does not move $(T'', X'')$ into $\mathbb{F}$.

By Lemma 6.11.12 the open part of the problem is the case where $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ for each $b$ and the distance $\operatorname{dist}(s, \mathbb{F}^p)$ is not attained. For these elements we know no invariant that becomes smaller when we change $s$ or the coordinates, and we do not know how to reduce them to the elements of Proposition 6.11.11, parts 4 and 5. This question is open as well. Section 6.12 gives more elements of $\mathcal{S}$ and other forms of Problem 6.11.13, and it does not solve the problem. Theorem 7.14.1, part 2, solves the problem by a different route, which does not go through these elements one by one.

### What is known

**Remark 6.11.14 (the known cases).** Let $(F, \nu)$ be in the Setting, and put $s_F = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$.

1. If $s_F = m$, then Theorem 5.1.1 gives M($F$), and Proposition 3.50.7 gives HR($F$). If $d \le m$, then Theorem 6.8.3 gives HR($F$). By Lemma 6.1.3, $s_F \le d$. So HR($F$) is open only for the fields with $s_F < m$ and $d = m + 1$.
2. For $m \le 2$ the field $F$ has the transcendence degree at most 3, Theorem 3.48.7 gives M($F$), and Proposition 3.50.7 gives HR($F$). So by Theorem 6.11.10, part 3, (UP) holds for $m = 1$ and $m = 2$. This is why Problem 6.11.13 starts at $m = 3$.
3. In (UP-rat), the field $R' = R(s^{1/p})$ is in the Setting with $d(R') = m + 1$ (proof of Theorem 7.4.27, part 1, which writes $c$ for $s$). If $\dim_{\mathbb{F}_p}\Gamma_{R'}/p\Gamma_{R'} = m$, then HR($R'$) holds by part 1. So (UP-rat) is open only for the fields $R'$ with $\dim_{\mathbb{F}_p}\Gamma_{R'}/p\Gamma_{R'} < m$, and, by Lemma 6.11.12, only for the elements $s$ for which $\operatorname{dist}(s, \hat R^p)$ is not attained.

Status: a consequence of Theorem 5.1.1, Theorem 3.48.7, Proposition 3.50.7, Lemma 6.1.3, Theorem 6.8.3 and the results of this section, with their status. Theorem 5.1.1 is a claim of the project with cited input, and when the value group is not finitely generated it uses Theorem 3.47.2 in case (a). The reader must treat it as a claim with a written proof and not as an accepted theorem. Theorem 3.48.7 depends on the results of Cossart and Piltant and of Cossart, Jannsen and Saito that Section 3.48 quotes. This remark is new in this text and had no check by a second person. The remark gives the cases that the results up to this section leave open. Theorem 7.14.1 proves HR($F$) and (UP) in all these cases, as a result of this project that is not yet in a journal.

This statement is not in Lean.

In part 3 the field $\hat R(s^{1/p})$ is rational exactly when $s \in \mathcal{S}$ for $\mathbb{F} = \hat R$, by Theorem 6.11.8 and the proof of Theorem 7.4.27, part 1, and $s \notin \hat R^p$ by Lemma 6.11.1, part 2. So Lemma 6.11.12 applies to $s$ in $\mathbb{F} = \hat R$.

### What this section does not prove

- It does not prove (UP) on paper for $m \ge 3$. Theorem 7.14.1, part 2, proves (UP) and (UP-rat) for each $m$ and so solves Problem 6.11.13, as a result of this project that is not yet in a journal. Lean proves the Lean form of (UP) for each $m$ with no named hypothesis (tamnd/singularity-lean#1035, Section 7.12).
- It does not prove HR($F$) for any field of the Setting with $d = m + 1$ for which HR($F$) was open. Theorem 6.11.10 only reduces HR($F$) for all fields of the Setting to (UP), and the direction from (UP) to HR($F$) depends on Theorem 6.9.9.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more. It does not solve Problem 6.1.2 or Problem 6.8.16, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not prove that the sufficient condition after Problem 6.11.13 is necessary, and it gives no method for the elements $s$ of Lemma 6.11.12, part 4.
- It gives no example of a field in the analytic regime with $s_F < m$. Section 6.10 gives such fields (Theorem 6.10.15 and Corollary 6.10.17), and HR holds for them because they are rational function fields. This section gives no example of a rational complete field of rational rank $m \ge 3$ of the analytic regime that is not the completion of a field with HR.

### Status

- Theorems 6.11.2, 6.11.5, 6.11.8 and 6.11.10, Lemmas 6.11.4, 6.11.9 and 6.11.12, Corollary 6.11.6 and Proposition 6.11.11 are claims with a written proof. Lemmas 6.11.1 and 6.11.3 are elementary. Apart from Lemma 6.11.1, these statements had one line by line check inside the project by a reader of the project who did not write them, and the repairs of that check are in the text. No outside expert has read them, and they are not in a journal.
- The repairs of that check are these. Lemma 6.11.4 has no condition on the signs of the values $\nu(\zeta_i)$, and Corollary 6.11.6 uses no normalization of them. Lemma 6.11.9, part 2, exchanges one element of the $p$-basis, because $g$ together with all of $\zeta$ need not be a $p$-basis. The proof of Theorem 7.4.27, part 1, says why $s \notin \hat R^p$. Part 4 of that theorem goes up from $K.F^{p^N}$ to $F$ by steps of degree $p$. The input of Proposition 6.11.11, part 5, is Lemma 3.50.10. The converse of the sufficient condition after Problem 6.11.13 is not claimed.
- These parts are new in this text and had no check by a second person: Lemma 6.11.1 and its uses, the proof of Theorem 6.11.2, part 2, the proof of $s \notin \hat R^p$ and of $s \notin \hat L^p$ through $p$-bases in Theorem 6.11.10, Step 1 of the proof of Theorem 6.11.10, part 4, the direct use of Theorem 6.9.9 there, and Remark 6.11.14.
- Section 7.4 now gives the full proofs of the numbered statements of this section, and the notes above on repairs and new parts refer to those proofs.
- After the text was written, the whole section had one more reading line by line by a reader of the project who did not write it, and no false step was found. The status lines of the statements do not count this reading.
- Theorem 6.11.10, part 4, depends on Theorem 6.9.9. Proposition 6.11.11, part 5, and so Lemma 6.11.12, part 2, depend on Proposition 3.50.7 and Lemma 3.50.10, and through them on Theorem 3.47.2, in case (a) when the value group is not finitely generated.
- The quoted facts are the equivalence of norms on a vector space of finite dimension over a complete field of rank one, and the facts (F1) to (F5).
- Theorem 7.14.1, part 2, solves Problem 6.11.13, as a result of this project with a complete written proof. The proof is new, it is not yet in a journal, and no outside expert has read it. Its Lean form is proved in Lean for each $m$ with no named hypothesis (tamnd/singularity-lean#1035). The Lean line of the problem says how the two statements relate.
- Most numbered statements of this section are in Lean in the form of the matching statements of Section 7.4 (the declarations named there). Lemma 6.11.1, Proposition 6.11.11 and Lemma 6.11.12 are in Lean only in parts. Theorem 6.11.2 is in Lean, with the named hypothesis `CompletionIsAlgClosed` for part 3 when $d \le m$ (tamnd/singularity-lean#973). Theorem 6.11.10, part 3, is proved in Lean with no named hypothesis (tamnd/singularity-lean#1000). Part 4 is in Lean as a named hypothesis, with Lean proofs under other named hypotheses (Theorem 7.4.27). Part 2 is in Lean only in the Frobenius form, and part 1 is not in Lean. Proposition 6.11.11, part 5, is proved in Lean with the named hypothesis `RationalM` (tamnd/singularity-lean#1000), which is proved in Lean (tamnd/singularity-lean#1013). Problem 6.11.13 is in Lean as `StepByPthRootProblem`, proved with no named hypothesis (tamnd/singularity-lean#1035). Remark 6.11.14 is not in Lean. The map has no nodes for these statements yet.

### Notes and references

The maps $\partial^{[\alpha]}$ of Lemma 6.11.3 are the Hasse derivatives along a $p$-basis. Lemmas 3.52.4 and 3.52.5 build a similar map from a dense rational subfield under an assumed bound, and they show that it is an injective homomorphism. Theorem 6.11.5 needs no dense rational subfield, it proves the bound by the equivalence of norms, and it proves that the map is surjective. We know no source for Theorems 6.11.5, 6.11.8 and 6.11.10 in this form. This was not checked against the literature in full, and it does not show that they are new.

- N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2. Used: the equivalence of norms in Lemma 6.11.4.
- S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984, Section 2.3.3. Used: the equivalence of norms in Lemma 6.11.4, as a second source.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and the fundamental inequality, through (F1), (F4) and (F5).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through (F3) and Lemma 3.55.5.
