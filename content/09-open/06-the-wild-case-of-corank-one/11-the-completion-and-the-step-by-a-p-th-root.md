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

- (P1) Let $L$ be a complete field of characteristic $p$. The Frobenius map is an isomorphism of $L$ onto $L^p$ that multiplies the values by $p$. So $L^p$ is complete, and it is closed in $L$ (proof of Lemma 6.1.3).
- (P2) Let $L$ be a field of characteristic $p$, let $u \in L$ with $u \notin L^p$, and let $u^{1/p}$ be the $p$-th root of $u$ in an algebraic closure of $L$. Then $[L(u^{1/p}) : L] = p$, and a valuation of $L$ has exactly one extension to $L(u^{1/p})$. Indeed, put $\theta = u^{1/p}$. The minimal polynomial of $\theta$ over $L$ divides $X^p - u = (X - \theta)^p$, so it is $(X - \theta)^e$ with $1 \le e \le p$. Its coefficient of $X^{e-1}$ is $-e\theta$, and it lies in $L$. If $e < p$, then $e$ is a unit, so $\theta \in L$ and $u \in L^p$, which is false. So $e = p$. The $p$-th power of each element of $L(\theta)$ lies in $L$, so each extension $\nu'$ of $\nu$ satisfies $\nu'(v) = \nu(v^p)/p$.
- (P3) Let $L$ be a field of characteristic $p$ with a finite $p$-basis $b = (b_1, \dots, b_e)$. Each $u \in L$ has exactly one expansion $u = \sum_\beta a_\beta^pb^\beta$, with the sum over $\beta \in \{0, \dots, p - 1\}^e$ and $a_\beta \in L$, because the Frobenius map is injective. Let $N \supseteq L$ be a field in which $b$ is $p$-independent. Then $u \in N^p$ if and only if $u \in L^p$. Indeed, if $u = c^p$ with $c \in N$, then $u = c^pb^0$ is an expansion over $N^p$. The expansion over $L^p$ is also an expansion over $N^p$, so by uniqueness $a_\beta = 0$ for $\beta \ne 0$, and $u = a_0^p$.

### Dense rational subfields

**Lemma 6.11.1 (finite extensions and the completion).** Let $(L, \nu)$ be a valued field of rank one.

1. Let $M$ be a finite extension of $\hat L$, with the extension of $\nu$ of (F1), and let $L' \subseteq M$ be a subfield with $L \subseteq L'$, such that $\hat L$ and $L'$ generate $M$. Then $L'$ is dense in $M$, so $M$ is a completion of $L'$. If $L$ is in the Setting and $L'$ is finite over $L$, then $L'$ is in the Setting, with the same $m$, and $d(L') = d(L)$.
2. Let $L$ be in the Setting with $d(L) = m + 1$, and let $z$ be a $p$-basis of $L$. Then $z$ is a $p$-basis of $\hat L$. For each $u \in L$ we have $u \in \hat L^p$ if and only if $u \in L^p$.

Status: elementary. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* (1) The field $M$ is complete by (F1). The field $\hat L$ is complete, so it is closed in $M$, and $L$ is dense in it. The closure of $L'$ in $M$ is a subfield. It contains the closure of $L$, which is $\hat L$, and it contains $L'$. So it is $M$, and $L'$ is dense in $M$. Now let $L$ be in the Setting and let $L'$ be finite over $L$. Then $L'$ is finitely generated over $k$, and $\operatorname{trdeg}_kL' = m + 1$. Its values are real, and $\Gamma_L \subseteq \Gamma_{L'}$, so its valuation has rank one. By (F4), $[\Gamma_{L'} : \Gamma_L] \le [L' : L]$, so $\Gamma_{L'}$ has the rational rank $m$. By (F4) the residue field of $L'$ is finite over $k$, so it is $k$, because $k$ is algebraically closed. So $L'$ is in the Setting. Its completion $M$ is finite over $\hat L$, so Lemma 6.2.1 gives $[M : M^p] = [\hat L : \hat L^p]$, that is, $d(L') = d(L)$.

(2) By (F3), $z$ has $m + 1$ elements, and $L = L^p(z)$. The field $\hat L^p$ is closed in $\hat L$ by (P1). The field $\hat L^p(z)$ is finite over $\hat L^p$, so it is closed in $\hat L$ by (F1). It contains $L^p$ and $z$, so it contains $L$, and so it is $\hat L$. A family of $m + 1$ elements that generates $\hat L$ over $\hat L^p$ is a $p$-basis, because $[\hat L : \hat L^p] = p^{m+1}$ (Section 6.8, the setting). So $z$ is a $p$-basis of $\hat L$. The last claim is (P3) with $N = \hat L$. $\square$

**Theorem 6.11.2 (dense rational subfields).** Let $(F, \nu)$ be in the Setting. Let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, let $t \in F$, and put $E = k(x, t)$.

1. If $k(x, t) \subseteq F \subseteq k(x, t)^h$ as in statement 3 of Proposition 3.50.7, that is, if there is an embedding of $F$ in $E^h$ over $E$ that respects the valuations, then $E$ is dense in $F$ and in $\hat F$.
2. Let $d = m + 1$, and assume that $E$ is dense in $F$. Then $(x, t)$ is a $p$-basis of $F$ and of $\hat F$, it is a separating transcendence basis of $F$, and there is an embedding of $F$ in $E^h$ over $E$ that respects the valuations. So HR($F$) holds with $x$ and $t$. Also $h_{F^h}(E) = F^h$.
3. HR($F$) holds if and only if there are $x$ and $t$ as above such that $k(x, t)$ is dense in $F$.
4. Let $d = m + 1$, let $x \in (F^h)^m$ have values that are linearly independent over $\mathbb{Q}$, let $t \in F^h$, and assume that $k(x, t)$ is dense in $\hat F$. Then HR($F$) holds.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof of part 2 given here is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The values $\nu(x_i)$ are not $0$, so $\nu$ is not trivial on $E$. Let $\bar E$ be the closure of $E$ in $\hat F$. It is complete, and its valuation has rank one, so it is henselian by fact (b) of Section 3.45. By fact (a) of Section 3.45 there is an embedding $j \colon E^h \to \bar E$ over $E$ that respects the valuations. Each element of $j(E^h)$ is a limit of elements of $E$, so $E$ is dense in $j(E^h)$, and so $E$ is dense in $E^h$, because $j$ respects the valuations. Let $\tau \colon F \to E^h$ be the embedding of the hypothesis. By Lemma 3.45.5, part 3, $E$ is dense in $\tau(F)$. The map $\tau$ is the identity on $E$ and respects the valuations, so $E$ is dense in $F$. The field $F$ is dense in $\hat F$, so $E$ is dense in $\hat F$ by transitivity.

(2) The field $E$ is dense in $F$, and $F$ is dense in $\hat F$, so $E$ is dense in $\hat F$. The field $\hat F^p$ is closed in $\hat F$ by (P1), and $\hat F^p(x, t)$ is finite over $\hat F^p$. So $\hat F^p(x, t)$ is closed in $\hat F$ by (F1). It contains $k$, because $k = k^p \subseteq \hat F^p$, and it contains $x$ and $t$. So it contains the dense subfield $E$, and so $\hat F^p(x, t) = \hat F$. The family $(x, t)$ has $m + 1$ elements, and $[\hat F : \hat F^p] = p^{m+1}$. So $(x, t)$ is a $p$-basis of $\hat F$. Its monomials $x^\alpha t^b$ with exponents less than $p$ are linearly independent over $\hat F^p$, so they are linearly independent over $F^p \subseteq \hat F^p$. There are $p^{m+1}$ of them, and $[F : F^p] = p^{m+1}$ by (F3). So they are a basis of $F$ over $F^p$, and $F = F^p(x, t)$. By (F3), $(x, t)$ is a $p$-basis and a separating transcendence basis of $F$, and $F | E$ is finite and separable. The valuation of $E$ has rank one, and $E$ is dense in $F$. So the Krasner step (F2) gives an embedding $\tau$ of $F$ in $E^h$ over $E$ that respects the valuations. This is statement 3 of Proposition 3.50.7 for $x$ and $t$, so HR($F$) holds. The field $F^h$ is henselian. Lemma 3.52.1, part 4, with $H = F^h$, $E_1 = E$, $E_2 = F$ and the embedding $\tau$, gives $h_{F^h}(F) = h_{F^h}(E)$. By Lemma 3.52.1, part 0, $h_{F^h}(F) = F^h$.

(3) If HR($F$) holds with $x$ and $t$, then $k(x, t)$ is dense in $F$ by part 1. Conversely, assume that such $x$ and $t$ exist. If $d \le m$, then HR($F$) holds by Theorem 6.8.3. If $d = m + 1$, then HR($F$) holds by part 2.

(4) The field $F^h$ is algebraic over $F$ (fact (a) of Section 3.45), so $F' = F(x, t)$ is finite over $F$, and $F \subseteq F' \subseteq F^h \subseteq \hat F$. Lemma 6.11.1, part 1, with $L = F$, $L' = F'$ and $M = \hat F$, shows that $F'$ is in the Setting, that $\hat F$ is its completion, and that $d(F') = d = m + 1$. The field $k(x, t)$ is dense in $\hat F$, so it is dense in $F'$ by Lemma 3.45.5, part 3. Part 2 for $F'$ gives HR($F'$). Corollary 6.8.13, part 2, gives HR($F$). $\square$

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

This statement is not in Lean.

*Proof.* (1) For $r = 1$ this is the definition of a $p$-basis. The Frobenius map $u \mapsto u^{p^j}$ is an isomorphism of $\mathbb{F}$ onto $\mathbb{F}^{p^j}$, and it maps $\mathbb{F}^p$ onto $\mathbb{F}^{p^{j+1}}$. So the monomials $\zeta^{p^j\beta}$ with $\beta < p$ are a basis of $\mathbb{F}^{p^j}$ over $\mathbb{F}^{p^{j+1}}$. By the tower of the fields $\mathbb{F} \supseteq \mathbb{F}^p \supseteq \dots \supseteq \mathbb{F}^{p^r}$, the products $\zeta^{\beta_0}\zeta^{p\beta_1}\cdots\zeta^{p^{r-1}\beta_{r-1}}$ with all $\beta_j < p$ are a basis of $\mathbb{F}$ over $\mathbb{F}^{p^r}$. Such a product is $\zeta^\beta$ with $\beta = \sum_jp^j\beta_j$. Each $\beta < p^r$ has exactly one such expansion in base $p$, in each coordinate. This gives part 1.

(2) Let $X = (X_0, \dots, X_n)$ be variables, and let $\psi \colon \mathbb{F}^{p^r}[X] \to A_r$ be the ring homomorphism that is the inclusion on $\mathbb{F}^{p^r}$ and maps $X_i$ to $\zeta_i + Z_i$. In $A_r$ we have $(\zeta_i + Z_i)^{p^r} = \zeta_i^{p^r} + Z_i^{p^r} = \zeta_i^{p^r}$. So $\psi$ maps each $X_i^{p^r} - \zeta_i^{p^r}$ to $0$, and it gives a ring homomorphism $\bar\psi \colon B \to A_r$, where $B = \mathbb{F}^{p^r}[X]/(X_i^{p^r} - \zeta_i^{p^r} : 0 \le i \le n)$. The evaluation $X \mapsto \zeta$ is a ring homomorphism $\epsilon \colon B \to \mathbb{F}$. It is surjective by part 1. The images of the monomials $X^\beta$ with $\beta < p^r$ span $B$ over $\mathbb{F}^{p^r}$, so $\dim B \le p^{r(n+1)}$, and $\dim\mathbb{F} = p^{r(n+1)}$ over $\mathbb{F}^{p^r}$ by part 1. So $\epsilon$ is an isomorphism. Put $T_r = \bar\psi \circ \epsilon^{-1}$. It is a ring homomorphism, it is the identity on $\mathbb{F}^{p^r}$, and it maps $\zeta_i$ to $\zeta_i + Z_i$. A ring homomorphism on $\mathbb{F}$ is fixed by its values on $\mathbb{F}^{p^r}$ and on $\zeta$, because $\mathbb{F} = \mathbb{F}^{p^r}[\zeta]$ by part 1. This gives the uniqueness.

(3) Let $r' > r$, and let $\pi \colon A_{r'} \to A_r$ be the quotient map. The maps $\pi \circ T_{r'}$ and $T_r$ are ring homomorphisms on $\mathbb{F}$. They are the identity on $\mathbb{F}^{p^{r'}} \subseteq \mathbb{F}^{p^r}$, and they map $\zeta_i$ to $\zeta_i + Z_i$. The field $\mathbb{F}$ is $\mathbb{F}^{p^{r'}}[\zeta]$ by part 1, so $\pi \circ T_{r'} = T_r$. The monomials $Z^\alpha$ with $\alpha < p^r$ are a basis of $A_r$ over $\mathbb{F}$, so the coefficient of $Z^\alpha$ is the same in $T_r(g)$ and in $T_{r'}(g)$. So $\partial^{[\alpha]}$ is well defined. Let $g, h \in \mathbb{F}$ and $\alpha \in \mathbb{N}^{n+1}$, and take $r$ with $\alpha < p^r$. The coefficient of $Z^\alpha$ in a product of two power series depends only on the coefficients of the $Z^\beta$ with $\beta \le \alpha$, and it is the same in $\mathbb{F}[[Z]]$ and in $A_r$. So the coefficient of $Z^\alpha$ in $T(g)T(h)$ is the coefficient of $Z^\alpha$ in $T_r(g)T_r(h) = T_r(gh)$, that is, $\partial^{[\alpha]}(gh)$. The same argument works for sums, and $T(1) = 1$. So $T$ is a ring homomorphism.

(4) Let $g = \sum_\beta a_\beta\zeta^\beta$ with $a_\beta \in \mathbb{F}^{p^r}$ and $\beta < p^r$. Then $T_r(g) = \sum_\beta a_\beta(\zeta + Z)^\beta$, and its constant term is $\sum_\beta a_\beta\zeta^\beta = g$. The map $T_r$ is linear over $\mathbb{F}^{p^r}$, so $\partial^{[\alpha]}$ is linear over $\mathbb{F}^{p^r}$ for $\alpha < p^r$. The field $k$ is perfect, so $k = k^{p^r} \subseteq \mathbb{F}^{p^r}$ for each $r$. So each $\partial^{[\alpha]}$ is linear over $k$, and $T(\lambda) = \lambda$ for $\lambda \in k$. The formula for $\partial^{[\alpha]}(gh)$ is the coefficient of $Z^\alpha$ in $T(gh) = T(g)T(h)$.

(5) The ring $\mathbb{F}[[Z]]$ has characteristic $p$, so its Frobenius map is a ring homomorphism. The coefficient of $Z^\alpha$ in $(\sum_\gamma c_\gamma Z^\gamma)^p$ depends only on the $c_\gamma$ with $\gamma \le \alpha$. So we can compute it for a polynomial, and we get $(\sum_\gamma c_\gamma Z^\gamma)^p = \sum_\gamma c_\gamma^pZ^{p\gamma}$. Apply this to $T(a^p) = T(a)^p$. $\square$

**Lemma 6.11.4 (a linear bound).** Let $\mathbb{F}$ be complete, with a valuation $\nu$ of rank one that is trivial on $k$, and let $\zeta = (\zeta_0, \dots, \zeta_n)$ be a finite $p$-basis of $\mathbb{F}$.

1. There is a real number $c \ge 0$ such that for all $a_\beta \in \mathbb{F}$, with $\beta < p$,
$$\min_\beta\nu(a_\beta^p\zeta^\beta) \ge \nu\Bigl(\sum_{\beta < p}a_\beta^p\zeta^\beta\Bigr) - c.$$
2. Put $C_i = \nu(\zeta_i) + cp/(p - 1)$ for $0 \le i \le n$. Then for each $g \in \mathbb{F}$ and each $\alpha \in \mathbb{N}^{n+1}$
$$\nu(\partial^{[\alpha]}g) \ge \nu(g) - C \cdot \alpha.$$

Here $\nu(\zeta_i)$ is the value with its sign, and no condition on the signs is needed.

Status: a claim with a written proof. The equivalence of norms is quoted. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text: the statement has no condition on the signs of the values $\nu(\zeta_i)$. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The field $\mathbb{F}^p$ is complete by (P1), and its valuation is not trivial. By the definition of a $p$-basis, the $p^{n+1}$ monomials $\zeta^\beta$ with $\beta < p$ are a basis of the $\mathbb{F}^p$-vector space $\mathbb{F}$. Fix a real number $\rho > 1$, and give $\mathbb{F}^p$ the absolute value $\rho^{-\nu}$. Then $v \mapsto \rho^{-\nu(v)}$ is a norm on $\mathbb{F}$, and so is $\sum_\beta n_\beta\zeta^\beta \mapsto \max_\beta\rho^{-\nu(n_\beta\zeta^\beta)}$, for $n_\beta \in \mathbb{F}^p$. Two norms on a vector space of finite dimension over a complete field with a nontrivial absolute value are equivalent (quoted, as in Lemma 6.8.4: N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2; S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Section 2.3.3). So there is a real number $K \ge 1$ with $\max_\beta\rho^{-\nu(n_\beta\zeta^\beta)} \le K\rho^{-\nu(v)}$ for each $v = \sum_\beta n_\beta\zeta^\beta$. Put $c = \log_\rho K \ge 0$. Each $n_\beta \in \mathbb{F}^p$ is $a_\beta^p$ for some $a_\beta \in \mathbb{F}$. This gives part 1.

(2) First a formula. Let $g = \sum_{\beta < p}a_\beta^p\zeta^\beta$, and write $\alpha = \alpha' + p\alpha''$ with $\alpha' < p$, by division with remainder in each coordinate. We claim
$$\partial^{[\alpha]}g = \sum_{\beta < p}\binom{\beta}{\alpha'}(\partial^{[\alpha'']}a_\beta)^p\zeta^{\beta - \alpha'},$$
where the terms with $\alpha' \not\le \beta$ are $0$. Indeed, by Lemma 6.11.3, parts 3 and 5,
$$T(g) = \sum_\beta T(a_\beta)^pT(\zeta)^\beta = \sum_\beta\Bigl(\sum_\gamma(\partial^{[\gamma]}a_\beta)^pZ^{p\gamma}\Bigr)\Bigl(\sum_{\kappa \le \beta}\binom{\beta}{\kappa}\zeta^{\beta - \kappa}Z^\kappa\Bigr).$$
The coefficient of $Z^\alpha$ comes from the pairs $(\gamma, \kappa)$ with $p\gamma + \kappa = \alpha$ and $\kappa \le \beta$. Then $\kappa < p$, so $\kappa = \alpha'$ and $\gamma = \alpha''$ by the uniqueness of division with remainder. This proves the formula.

For $r \ge 0$ put $D(r) = c(p^r - 1)/(p - 1)$. We show by induction on $r$: for each $g \in \mathbb{F}$ and each $\alpha < p^r$
$$\nu(\partial^{[\alpha]}g) \ge \nu(g) - \nu(\zeta) \cdot \alpha - D(r).$$
For $r = 0$ we have $\alpha = 0$, $\partial^{[0]}g = g$ and $D(0) = 0$. Let $r \ge 1$, let $\alpha < p^r$, and write $g$ and $\alpha$ as above. Then $\alpha'' < p^{r-1}$. A binomial coefficient is an integer, so its image in $\mathbb{F}$ has the value $0$ or $\infty$. By the formula, by the induction hypothesis for the elements $a_\beta$ and by part 1,
$$\nu(\partial^{[\alpha]}g) \ge \min_\beta\bigl(p\nu(a_\beta) - p\,\nu(\zeta) \cdot \alpha'' - pD(r - 1) + \nu(\zeta) \cdot \beta - \nu(\zeta) \cdot \alpha'\bigr) = \min_\beta\nu(a_\beta^p\zeta^\beta) - \nu(\zeta) \cdot \alpha - pD(r - 1) \ge \nu(g) - c - \nu(\zeta) \cdot \alpha - pD(r - 1).$$
Here $\nu(\zeta^{\beta - \alpha'}) = \nu(\zeta) \cdot \beta - \nu(\zeta) \cdot \alpha'$ is an equality for all signs of the $\nu(\zeta_i)$. Also $c + pD(r - 1) = c(p - 1 + p^r - p)/(p - 1) = D(r)$. This proves the claim.

Now let $\alpha \ne 0$, and let $r \ge 1$ be the least number with $\alpha < p^r$. Then $\alpha_i \ge p^{r-1}$ for some $i$, so $|\alpha| \ge p^{r-1}$, and $D(r) \le cp^r/(p - 1) \le (cp/(p - 1))|\alpha|$. So $\nu(\partial^{[\alpha]}g) \ge \nu(g) - \sum_i\alpha_i(\nu(\zeta_i) + cp/(p - 1)) = \nu(g) - C \cdot \alpha$. For $\alpha = 0$ the claim is clear. $\square$

**Theorem 6.11.5 (automorphisms of the complete field).** Let $\mathbb{F}$, $\zeta$ and $C$ be as in Lemma 6.11.4. Let $\delta \in \mathbb{F}^{n+1}$, $\delta \ne 0$, with $\varepsilon = \min_i(\nu(\delta_i) - C_i) > 0$. For $g \in \mathbb{F}$ put
$$\varphi_\delta(g) = \sum_{\alpha}\partial^{[\alpha]}(g)\delta^\alpha = \lim_{N \to \infty}S_N(g), \quad S_N(g) = \sum_{|\alpha| \le N}\partial^{[\alpha]}(g)\delta^\alpha.$$
Then the limit exists, and $\varphi_\delta$ is an automorphism of the valued field $\mathbb{F}$ over $k$ with $\varphi_\delta(\zeta_i) = \zeta_i + \delta_i$ for each $i$ and $\nu(\varphi_\delta(g) - g) \ge \nu(g) + \varepsilon$ for each $g$. It is a homeomorphism of $\mathbb{F}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $g \in \mathbb{F}$, $g \ne 0$. By Lemma 6.11.4 the term of index $\alpha$ has the value
$$\nu(\partial^{[\alpha]}(g)\delta^\alpha) \ge \nu(g) - C \cdot \alpha + \nu(\delta) \cdot \alpha = \nu(g) + \sum_i\alpha_i(\nu(\delta_i) - C_i) \ge \nu(g) + \varepsilon|\alpha|.$$
There are finitely many $\alpha$ with $|\alpha| = N + 1$. So $\nu(S_{N+1}(g) - S_N(g)) \ge \nu(g) + \varepsilon(N + 1)$, the sequence $(S_N(g))$ is a Cauchy sequence, and it has a limit in the complete field $\mathbb{F}$. Also $\nu(\varphi_\delta(g) - S_N(g)) \ge \nu(g) + \varepsilon(N + 1)$ for each $N$. With $N = 0$ and $S_0(g) = g$ we get $\nu(\varphi_\delta(g) - g) \ge \nu(g) + \varepsilon$, and so $\nu(\varphi_\delta(g)) = \nu(g)$. Each $S_N$ is additive and linear over $k$ by Lemma 6.11.3, part 4, so $\varphi_\delta$ is additive and linear over $k$. We have $\varphi_\delta(1) = 1$, and $\varphi_\delta(\zeta_i) = \zeta_i + \delta_i$ because $T(\zeta_i) = \zeta_i + Z_i$.

Products. Let $g, h \in \mathbb{F}^\times$ and $N \ge 0$. By the product formula of Lemma 6.11.3, part 4,
$$S_N(gh) = \sum_{|\beta| + |\gamma| \le N}\partial^{[\beta]}(g)\partial^{[\gamma]}(h)\delta^{\beta + \gamma}, \quad S_N(g)S_N(h) = \sum_{|\beta| \le N, |\gamma| \le N}\partial^{[\beta]}(g)\partial^{[\gamma]}(h)\delta^{\beta + \gamma}.$$
The difference is the sum of the terms with $|\beta|, |\gamma| \le N$ and $|\beta| + |\gamma| > N$. Each of them has the value at least $\nu(g) + \varepsilon|\beta| + \nu(h) + \varepsilon|\gamma| \ge \nu(gh) + \varepsilon(N + 1)$. Next, $\varphi_\delta(g)\varphi_\delta(h) - S_N(g)S_N(h) = (\varphi_\delta(g) - S_N(g))\varphi_\delta(h) + S_N(g)(\varphi_\delta(h) - S_N(h))$, and $\nu(S_N(g)) \ge \nu(g)$. So this difference has the value at least $\nu(gh) + \varepsilon(N + 1)$, and so has $\varphi_\delta(gh) - S_N(gh)$. Together, $\nu(\varphi_\delta(gh) - \varphi_\delta(g)\varphi_\delta(h)) \ge \nu(gh) + \varepsilon(N + 1)$ for each $N$. So $\varphi_\delta(gh) = \varphi_\delta(g)\varphi_\delta(h)$. So $\varphi_\delta$ is a ring homomorphism of the field $\mathbb{F}$ over $k$, and it is injective.

Surjectivity. Put $\mathcal{N} = \varphi_\delta - \mathrm{id}$. It is additive, and $\nu(\mathcal{N}(u)) \ge \nu(u) + \varepsilon$ for each $u$. So $\mathcal{N}$ is continuous. Let $y \in \mathbb{F}$, and put $u_j = (-\mathcal{N})^j(y)$ for $j \ge 0$. Then $\nu(u_j) \ge \nu(y) + j\varepsilon$, so the series $g = \sum_ju_j$ converges. By continuity $\mathcal{N}(g) = \sum_j\mathcal{N}(u_j) = -\sum_ju_{j+1} = y - g$. So $\varphi_\delta(g) = g + \mathcal{N}(g) = y$. So $\varphi_\delta$ is bijective. It keeps the values, so it is an automorphism of the valued field $\mathbb{F}$ over $k$, and it and its inverse are continuous. $\square$

If $\delta = 0$ we put $\varphi_\delta = \mathrm{id}$, and the claims of Theorem 6.11.5 hold as well.

**Corollary 6.11.6 (moving a dense subfield into $F$).** Let $(F, \nu)$ be in the Setting with $d = m + 1$. Let $\zeta = (\zeta_0, \dots, \zeta_m) \in \hat F^{m+1}$ be such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$ and $k(\zeta)$ is dense in $\hat F$. Then $\zeta$ is a $p$-basis of $\hat F$, and there is $\zeta' \in F^{m+1}$ with $\nu(\zeta'_i) = \nu(\zeta_i)$ for each $i$ such that $k(\zeta')$ is dense in $F$. So HR($F$) holds, with $x = (\zeta'_1, \dots, \zeta'_m)$ and $t = \zeta'_0$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text: no normalization of the signs of the values is used. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $\hat F^p(\zeta)$ is finite over $\hat F^p$, which is closed by (P1), so it is closed in $\hat F$ by (F1). It contains $k = k^p$ and $\zeta$, so it contains the dense subfield $k(\zeta)$, and so it is $\hat F$. It has $m + 1$ generators over $\hat F^p$, and $[\hat F : \hat F^p] = p^{m+1}$. So $\zeta$ is a $p$-basis of $\hat F$. In particular each $\zeta_i$ is not $0$. Let $C$ be as in Lemma 6.11.4 for $\mathbb{F} = \hat F$ and this $p$-basis. Then $C_i \ge \nu(\zeta_i)$, because $c \ge 0$. The field $F$ is dense in $\hat F$, so by Lemma 3.45.5, part 4, there is $\zeta' \in F^{m+1}$ with $\nu(\zeta'_i - \zeta_i) > C_i$ for each $i$. Then $\nu(\zeta'_i - \zeta_i) > \nu(\zeta_i)$, so $\nu(\zeta'_i) = \nu(\zeta_i)$. Put $\delta = \zeta' - \zeta$, and let $\varphi = \varphi_\delta$ be the automorphism of Theorem 6.11.5. It fixes $k$ and maps $\zeta$ to $\zeta'$, so it maps $k(\zeta)$ onto $k(\zeta')$. Let $z \in \hat F$ and $\gamma \in \mathbb{R}$. Write $z = \varphi(w)$, and take $e \in k(\zeta)$ with $\nu(w - e) > \gamma$. Then $\nu(z - \varphi(e)) = \nu(\varphi(w - e)) > \gamma$. So $k(\zeta')$ is dense in $\hat F$, and so it is dense in $F$ by Lemma 3.45.5, part 3. The values $\nu(\zeta'_1), \dots, \nu(\zeta'_m)$ are linearly independent over $\mathbb{Q}$. Theorem 6.11.2, part 2, gives HR($F$) with $x = (\zeta'_1, \dots, \zeta'_m)$ and $t = \zeta'_0$. $\square$

### The completion decides HR

**Definition 6.11.7 (rational complete field).** Let $m \ge 1$. A *rational complete field of rational rank $m$* is a valued field $(\mathbb{F}, \nu)$ with $k \subseteq \mathbb{F}$ such that $\mathbb{F}$ is complete, $\nu$ has rank one and is trivial on $k$, the residue field is $k$, the value group has the rational rank $m$, and there are $T, X_1, \dots, X_m \in \mathbb{F}$, algebraically independent over $k$, such that $\nu(X_1), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$ and $k(T, X)$ is dense in $\mathbb{F}$. We call $(T, X)$ a *rational coordinate system* of $\mathbb{F}$. We say that $\mathbb{F}$ is *of the analytic regime* if $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$.

This statement is not in Lean.

**Theorem 6.11.8 (the completion decides HR).** Let $(F, \nu)$ be in the Setting with $d = m + 1$.

1. HR($F$) holds if and only if $\hat F$ is a rational complete field of rational rank $m$.
2. Let $(F', \nu')$ be in the Setting, with the same $m$ and with $d(F') = m + 1$. Assume that there are an isomorphism of fields $\sigma \colon \hat F \to \hat F'$ over $k$ and a real number $c > 0$ with $\nu' \circ \sigma = c\nu$. Then HR($F$) holds if and only if HR($F'$) holds.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) Assume HR($F$), with $x$ and $t$. By Theorem 6.11.2, part 1, $k(x, t)$ is dense in $\hat F$. The field $F$ embeds in $k(x, t)^h$, which is algebraic over $k(x, t)$. So $F$ is algebraic over $k(x, t)$, and the $m + 1$ elements $x, t$ are algebraically independent over $k$, because $\operatorname{trdeg}_kF = m + 1$. The field $\hat F$ is complete, its valuation has rank one, and by Lemma 3.45.5, part 2, its value group is $\Gamma_F$ and its residue field is $k$. So $\hat F$ is a rational complete field of rational rank $m$, with the rational coordinate system $(t, x)$. Conversely, let $(T, X)$ be a rational coordinate system of $\hat F$. Corollary 6.11.6 with $\zeta = (T, X)$ gives HR($F$).

(2) Let $(T, X)$ be a rational coordinate system of $\hat F$. The elements $\sigma(T), \sigma(X_i)$ are algebraically independent over $k$, because $\sigma$ is an isomorphism over $k$. Their values $c\nu(X_i)$ are linearly independent over $\mathbb{Q}$. The field $\sigma(k(T, X)) = k(\sigma(T), \sigma(X))$ is dense in $\hat F'$, because $\nu'(\sigma(z) - \sigma(e)) = c\nu(z - e)$ for $z \in \hat F$ and $e \in k(T, X)$. The field $\hat F'$ is complete, its valuation has rank one, its residue field is $k$, and its value group $c\Gamma_F$ has the rational rank $m$. So $\hat F'$ is a rational complete field of rational rank $m$. The map $\sigma^{-1}$ satisfies $\nu \circ \sigma^{-1} = c^{-1}\nu'$, so the converse holds in the same way. Part 1 for $F$ and for $F'$ gives the claim. $\square$

So in the analytic regime HR($F$) is a property of the valued field $\hat F$ over $k$. Two fields of the analytic regime with isomorphic completions both have HR, or both do not have it.

### The step by a p-th root

**Lemma 6.11.9 (the exchange and the ball).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, let $\zeta = (\zeta_0, \dots, \zeta_m) = (T, X_1, \dots, X_m)$ be a rational coordinate system, and put $R = k(\zeta)$.

1. The family $\zeta$ is a $p$-basis of $\mathbb{F}$. The field $R$ is in the Setting, $\hat R = \mathbb{F}$, and $d(R) = m + 1$.
2. Let $g \in \mathbb{F}$ with $g \notin \mathbb{F}^p$. Then there is $j \in \{0, \dots, m\}$ such that the family $\zeta^{(j)}$ that we get from $\zeta$ when we replace $\zeta_j$ by $g$ is a $p$-basis of $\mathbb{F}$.
3. Let $g$ and $j$ be as in part 2, and let $C_g$ be the constant with the index $j$ of Lemma 6.11.4 for the $p$-basis $\zeta^{(j)}$. Let $g' \in \mathbb{F}$ with $\nu(g' - g) > C_g$. Then there is an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ with $\varphi(g) = g'$, and $g' \notin \mathbb{F}^p$. The map $\varphi$ extends to an isomorphism of valued fields $\mathbb{F}(g^{1/p}) \to \mathbb{F}(g'^{1/p})$ over $k$.
4. In part 3 we can take $g' = g_0 \in R$ with $\nu(g_0) = \nu(g)$. Then $g_0 \in R$ and $g_0 \notin R^p$. The field $R(g_0^{1/p})$ is in the Setting, its completion is $\mathbb{F}(g_0^{1/p})$, and $d(R(g_0^{1/p})) = m + 1$. So $\mathbb{F}(g^{1/p})$ is isomorphic, as a valued field over $k$, to the completion of the field $R(g_0^{1/p})$ of the Setting.

Here $\mathbb{F}(g^{1/p})$ lies in an algebraic closure of $\mathbb{F}$, and it has the extension of $\nu$ of (P2).

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text: part 2 is the exchange of one element of the $p$-basis. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The proof of Corollary 6.11.6 with $\hat F$ replaced by $\mathbb{F}$ shows that $\zeta$ is a $p$-basis of $\mathbb{F}$. The field $R$ is finitely generated over $k$, and $\operatorname{trdeg}_kR = m + 1$. It is dense in the complete field $\mathbb{F}$, so $\hat R = \mathbb{F}$, and by Lemma 3.45.5, part 2, $\Gamma_R = \Gamma_{\mathbb{F}}$ and the residue field of $R$ is $k$. So $R$ is in the Setting, and $d(R) = m + 1$.

(2) For each $j$ let $M_j = \mathbb{F}^p(\zeta_i : i \ne j)$. Expand $g = \sum_{\beta < p}a_\beta^p\zeta^\beta$ as in (P3). The monomials $\zeta^\beta$ with $\beta_j = 0$ are linearly independent over $\mathbb{F}^p$, and they span $M_j$, because $\zeta_i^p \in \mathbb{F}^p$. So $g \in M_j$ if and only if $a_\beta = 0$ for each $\beta$ with $\beta_j \ne 0$, by the uniqueness of the expansion. If $g \in M_j$ for each $j$, then $a_\beta = 0$ for each $\beta \ne 0$, and $g = a_0^p \in \mathbb{F}^p$, which is false. So there is $j$ with $g \notin M_j$. We have $g^p \in M_j$, so $[M_j(g) : M_j] = p$, by the argument of (P2) with $L = M_j$ and $u = g^p$. Also $[M_j : \mathbb{F}^p] = p^m$. So $[M_j(g) : \mathbb{F}^p] = p^{m+1} = [\mathbb{F} : \mathbb{F}^p]$, and $M_j(g) = \mathbb{F}$. So the $m + 1$ elements of $\zeta^{(j)}$ generate $\mathbb{F}$ over $\mathbb{F}^p$, and they are a $p$-basis.

(3) Let $\delta$ be the family with the entry $g' - g$ at the index $j$ and $0$ elsewhere. Then $\min_i(\nu(\delta_i) - C_i) = \nu(g' - g) - C_g > 0$ if $g' \ne g$. Theorem 6.11.5 for the $p$-basis $\zeta^{(j)}$ gives the automorphism $\varphi = \varphi_\delta$ with $\varphi(g) = g'$. An automorphism maps $\mathbb{F}^p$ onto $\mathbb{F}^p$, so $g' \notin \mathbb{F}^p$. Put $\theta = g^{1/p}$ and $\theta' = g'^{1/p}$. By (P2), $\mathbb{F}(\theta) \cong \mathbb{F}[Y]/(Y^p - g)$ and $\mathbb{F}(\theta') \cong \mathbb{F}[Y]/(Y^p - g')$. The map of $\mathbb{F}[Y]$ that applies $\varphi$ to the coefficients maps $Y^p - g$ to $Y^p - g'$. So it gives an isomorphism of fields $\tilde\varphi \colon \mathbb{F}(\theta) \to \mathbb{F}(\theta')$ that extends $\varphi$ and maps $\theta$ to $\theta'$. Let $\nu'$ be the valuation of $\mathbb{F}(\theta')$. Then $\nu' \circ \tilde\varphi$ is a valuation of $\mathbb{F}(\theta)$ that extends $\nu \circ \varphi = \nu$. By (P2) it is the valuation of $\mathbb{F}(\theta)$.

(4) The field $R$ is dense in $\mathbb{F}$. By Lemma 3.45.5, part 4, there is $g_0 \in R$ with $\nu(g_0 - g) > \max(C_g, \nu(g))$. Then $\nu(g_0) = \nu(g)$. By part 3, $g_0 \notin \mathbb{F}^p$, so $g_0 \notin R^p$. Put $\theta_0 = g_0^{1/p}$. Lemma 6.11.1, part 1, with $L = R$, $L' = R(\theta_0)$ and $M = \mathbb{F}(\theta_0)$, shows that $R(\theta_0)$ is in the Setting, that $\mathbb{F}(\theta_0)$ is its completion, and that $d(R(\theta_0)) = d(R) = m + 1$. The last claim follows with part 3. $\square$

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

This statement is not in Lean.

*Proof.* (1) Assume (UP), and let $R$, $\nu$ and $s$ be as in (UP-rat). The field $R$ is $k(y, T)$ and $k \subseteq R^p$, so $R = R^p(y, T)$, and $(y, T)$ is a $p$-basis of $R$ by (F3). By Lemma 6.11.1, part 2, $s \notin \hat R^p$. The field $R$ is dense in $\hat R$, so $\hat R$ is a rational complete field of rational rank $m$, with the rational coordinate system $(T, y)$, and it is of the analytic regime because $d(R) = m + 1$. By (UP), $\hat R(s^{1/p})$ is a rational complete field. Lemma 6.11.1, part 1, with $L = R$, $L' = R(s^{1/p})$ and $M = \hat R(s^{1/p})$, shows that $R(s^{1/p})$ is in the Setting, that $\hat R(s^{1/p})$ is its completion, and that $d(R(s^{1/p})) = m + 1$. Theorem 6.11.8, part 1, gives HR($R(s^{1/p})$).

Conversely, assume (UP-rat), and let $\mathbb{F}$ and $s$ be as in (UP). Let $(T, X)$ be a rational coordinate system of $\mathbb{F}$, and $R = k(T, X)$. By Lemma 6.11.9, parts 1 and 4, $R$ is a rational function field $k(y, T)$ with $y = X$ as in (UP-rat), and there is $g_0 \in R$ with $g_0 \notin R^p$ such that $\mathbb{F}(s^{1/p})$ is isomorphic as a valued field over $k$ to the completion $\mathbb{F}(g_0^{1/p})$ of $R(g_0^{1/p})$. Also $R(g_0^{1/p})$ is in the Setting with $d = m + 1$. By (UP-rat), HR($R(g_0^{1/p})$) holds. By Theorem 6.11.8, part 1, $\mathbb{F}(g_0^{1/p})$ is a rational complete field of rational rank $m$. An isomorphism of valued fields over $k$ maps a rational coordinate system to a rational coordinate system, as in the proof of Theorem 6.11.8, part 2. So $\mathbb{F}(s^{1/p})$ is a rational complete field.

(2) By Theorem 6.11.8, part 1, $\hat L$ is a rational complete field of rational rank $m$, and it is of the analytic regime. Put $s = w^p \in L$. Then $s \notin L^p$, because $w \notin L$ and the Frobenius map of the field $L(w)$ is injective. By Lemma 6.11.1, part 2, $s \notin \hat L^p$. By (P2), $L(w) \cong L[Y]/(Y^p - s)$ over $L$, so we can take $w = s^{1/p}$ in an algebraic closure of $\hat L$. By (UP), $\hat L(w)$ is a rational complete field of rational rank $m$. Lemma 6.11.1, part 1, with $L' = L(w)$ and $M = \hat L(w)$, shows that $L(w)$ is in the Setting, that $\hat L(w)$ is its completion, and that $d(L(w)) = m + 1$. The valuation of $L(w)$ is the restriction of the valuation of $\hat L(w)$, by the uniqueness in (P2). Theorem 6.11.8, part 1, gives HR($L(w)$).

(3) Let $R$ and $s$ be as in (UP-rat). The field $R(s^{1/p})$ is finite over $R$. By the second half of the proof of Lemma 6.11.1, part 1, it is in the Setting with the same $m$. So HR($R(s^{1/p})$) holds by the hypothesis. This is (UP-rat), and part 1 gives (UP).

(4) Let $(F, \nu)$ be in the Setting. If $d \le m$, then HR($F$) holds by Theorem 6.8.3. Let $d = m + 1$.

Step 1: a good $x$. Let $z = (z_1, \dots, z_{m+1})$ be a $p$-basis of $F$ (F3). We choose $w_1, \dots, w_m \in F^\times$ one after the other such that the values $v_i = \nu(z_i) + p\nu(w_i)$, for $i \le m$, are linearly independent over $\mathbb{Q}$. Let $i \le m$, assume that $v_1, \dots, v_{i-1}$ are chosen, and let $V \subseteq \mathbb{R}$ be the $\mathbb{Q}$-vector space that they span. It has the dimension $i - 1 < m$. If $\nu(z_i) + p\gamma \in V$ for each $\gamma \in \Gamma_F$, then $p\gamma = (\nu(z_i) + p\gamma) - (\nu(z_i) + p \cdot 0) \in V$ for each $\gamma \in \Gamma_F$. Then $\Gamma_F \subseteq V$, and $\Gamma_F$ has the rational rank at most $i - 1 < m$, which is false. So there is $w_i \in F^\times$ with $v_i \notin V$. Put $x_i = z_iw_i^p$ for $i \le m$, and $t = z_{m+1}$. Each $w_i^p$ is a nonzero element of $F^p$, so $F^p(x, t) = F^p(z) = F$. By (F3), $(x, t)$ is a $p$-basis and a separating transcendence basis of $F$. So with $K = k(x)$, the element $t$ is transcendental over $K$ and $F | K(t)$ is finite and separable. So $F | K$ is separable in the sense of Section 6.9.

Step 2: HR for a subfield. For $n \ge 0$ let $K.F^{p^n} = F^{p^n}(x)$ be the subfield of $F$ that $F^{p^n}$ and $x$ generate, as in Section 6.9. Theorem 6.9.9 gives $n_0 \ge 0$ such that HR($K.F^{p^n}$) holds for each $n \ge n_0$. Put $L_0 = K.F^{p^{n_0}}$.

Step 3: steps of degree $p$. Write $F = k(a_1, \dots, a_r)$. The field $k$ is perfect, so $F^{p^{n_0}} = k(a_1^{p^{n_0}}, \dots, a_r^{p^{n_0}})$, and $L_0 = k(x, a_1^{p^{n_0}}, \dots, a_r^{p^{n_0}})$. List the elements $a_i^{p^e}$ with $1 \le i \le r$ and $0 \le e < n_0$, first those with $e = n_0 - 1$, then those with $e = n_0 - 2$, and so on, up to those with $e = 0$. Call them $u_1, \dots, u_q$, and put $M_0 = L_0$ and $M_l = M_{l-1}(u_l)$. The $p$-th power of $u_l$ is $a_i^{p^{e+1}}$. It lies in $L_0$ if $e + 1 = n_0$, and else it is one of $u_1, \dots, u_{l-1}$. So $u_l^p \in M_{l-1}$. Also $M_q$ contains $a_1, \dots, a_r$, and $M_q \subseteq F$, so $M_q = F$. If $n_0 = 0$, then $L_0 = F$ and $q = 0$.

Each $M_l$ is in the Setting with $d(M_l) = m + 1$. Indeed, $M_l$ is finitely generated over $k$, and $F$ is finite over $M_l$, because $F = M_l(a_1, \dots, a_r)$ with each $a_i$ algebraic over $L_0$. So $\operatorname{trdeg}_kM_l = m + 1$, the valuation of $M_l$ has rank one, $\Gamma_{M_l}$ has a finite index in $\Gamma_F$ by (F4), so it has the rational rank $m$, and the residue field of $M_l$ is $k$. Let $\hat M_l$ be the closure of $M_l$ in $\hat F$. The field $\hat M_l(F)$ is finite over $\hat M_l$, so it is closed in $\hat F$ by (F1). It contains $F$, so it is $\hat F$. Lemma 6.11.1, part 1, with $L = M_l$, $L' = F$ and $M = \hat F$, gives $d(M_l) = d(F) = m + 1$.

Now HR($M_0$) holds by Step 2. Let $l \ge 1$ and assume HR($M_{l-1}$). If $u_l \in M_{l-1}$, then $M_l = M_{l-1}$. Otherwise part 2 with $L = M_{l-1}$ and $w = u_l$ gives HR($M_l$). By induction HR($M_q$) = HR($F$) holds. $\square$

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

This statement is not in Lean.

*Proof.* (1) The map $\varphi$ maps $\mathbb{F}^p$ onto $\mathbb{F}^p$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$. The proof of Lemma 6.11.9, part 3, uses only that $\varphi$ is an automorphism of the valued field $\mathbb{F}$ over $k$. So it gives an isomorphism of valued fields $\mathbb{F}(s^{1/p}) \to \mathbb{F}(\varphi(s)^{1/p})$ over $k$. Such an isomorphism maps a rational coordinate system to a rational coordinate system. So $s \in \mathcal{S}$ gives $\varphi(s) \in \mathcal{S}$. The same holds for $\varphi^{-1}$.

(2) The set $\mathbb{F}^p$ is closed by (P1). The second claim is Lemma 6.11.9, part 3. So each orbit in $\mathbb{F} \setminus \mathbb{F}^p$ is open. By part 1, $\mathcal{S}$ and its complement in $\mathbb{F} \setminus \mathbb{F}^p$ are unions of orbits, so both are open.

(3) Let $\bar{\mathbb{F}}$ be an algebraic closure of $\mathbb{F}$. It is perfect, so the map $u \mapsto u^{1/p}$ is an injective ring homomorphism of $\bar{\mathbb{F}}$. It maps the field that $\mathbb{F}^p$ and $s$ generate onto the field that $\mathbb{F}$ and $s^{1/p}$ generate. So $\mathbb{F}(s^{1/p})$ depends only on $\mathbb{F}^p(s)$. Both fields carry the unique extension of $\nu$ of (P2). For the last claim, $c^ps + b^p \notin \mathbb{F}^p$ and $\mathbb{F}^p(c^ps + b^p) = \mathbb{F}^p(s)$.

(4) The element $T$ lies in the $p$-basis $\zeta$ (Lemma 6.11.9, part 1), so $T \notin \mathbb{F}^p$. Put $\mathbb{F}' = \mathbb{F}(T^{1/p})$. The closure of $k(T^{1/p}, X)$ in $\mathbb{F}'$ is a subfield. It contains the closure of $R$, which is $\mathbb{F}$, and it contains $T^{1/p}$. So $k(T^{1/p}, X)$ is dense in $\mathbb{F}'$. The field $k(T^{1/p}, X)$ is algebraic over $k(T, X)$, so its $m + 1$ generators are algebraically independent over $k$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. With the remark after (UP-rat), $\mathbb{F}'$ is a rational complete field of rational rank $m$, and $T \in \mathcal{S}$. For $X_1$ use $k(T, X_1^{1/p}, X_2, \dots, X_m)$ in the same way. The values $\nu(X_1)/p, \nu(X_2), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$. The same works for each $X_i$.

(5) Put $s' = s - b^p$. Then $s' \notin \mathbb{F}^p$, and $s \in \mathcal{S}$ if and only if $s' \in \mathcal{S}$, by part 3 with $c = 1$. By Lemma 6.11.9, part 4, with $g = s'$, there is $g_0 \in R$ with $\nu(g_0) = \nu(s')$, such that $\mathbb{F}(s'^{1/p})$ is isomorphic as a valued field over $k$ to the completion $\mathbb{F}(g_0^{1/p})$ of $R' = R(g_0^{1/p})$, and $R'$ is in the Setting with $d(R') = m + 1$. We have $\Gamma_R = \Gamma_{\mathbb{F}}$, so $\nu(g_0) \notin p\Gamma_R$. The field $R$ is in the Setting (Lemma 6.11.9, part 1), and statement 3 of Proposition 3.50.7 holds for $R$ with $x = X$ and $t = T$, because $R = k(X, T)$. So $R$ has a good ring by Proposition 3.50.7. Lemma 3.50.10 with $E = R$, $\ell = p$ and $g = g_0$ shows that $R'$ has a good ring. By Proposition 3.50.7, HR($R'$) holds. By Theorem 6.11.8, part 1, $\mathbb{F}(g_0^{1/p})$ is a rational complete field of rational rank $m$. The isomorphism maps a rational coordinate system to a rational coordinate system, so $s' \in \mathcal{S}$ and $s \in \mathcal{S}$.

(6) Use the $p$-basis $\zeta^{(j)}$ of Lemma 6.11.9, part 2, with $s$ at the index $j$, and its Taylor map $T$. Then $T(s) = s + Z_j$, and $T(b^p)$ is a series in the $Z_i^p$ by Lemma 6.11.3, part 5. So $\partial^{[e_j]}(s - b^p) = 1$. Lemma 6.11.4, part 2, gives $0 = \nu(1) \ge \nu(s - b^p) - C_s$. If $\nu(s' - s) > C_s$, then $\nu(s' - s) > \nu(s - b^p)$, and so $\nu(s' - b^p) = \nu(s - b^p)$. $\square$

**Lemma 6.11.12 (the distance to the $p$-th powers).** Let $\mathbb{F}$ and $\mathcal{S}$ be as above, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$.

1. $\operatorname{dist}(s, \mathbb{F}^p) \le C_s < \infty$.
2. If $\nu(s - b^p) \notin p\Gamma_{\mathbb{F}}$ for some $b \in \mathbb{F}$, then $\nu(s - b'^p) \le \nu(s - b^p)$ for each $b' \in \mathbb{F}$. So the supremum $\operatorname{dist}(s, \mathbb{F}^p)$ is attained at $b$, and $s \in \mathcal{S}$.
3. If $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ for some $b \in \mathbb{F}$, then there is $b' \in \mathbb{F}$ with $\nu(s - b'^p) > \nu(s - b^p)$.
4. So if $s \notin \mathcal{S}$, then $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ for each $b \in \mathbb{F}$, and the supremum $\operatorname{dist}(s, \mathbb{F}^p)$ is not attained.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) This is Proposition 6.11.11, part 6.

(2) Let $b' \in \mathbb{F}$. Then $s - b'^p = (s - b^p) + (b - b')^p$. The value of $(b - b')^p$ lies in $p\Gamma_{\mathbb{F}} \cup \{\infty\}$, so it is not $\nu(s - b^p)$. So $\nu(s - b'^p) = \min(\nu(s - b^p), \nu((b - b')^p)) \le \nu(s - b^p)$. The last claim is Proposition 6.11.11, part 5.

(3) Let $\nu(s - b^p) = p\nu(a)$ with $a \in \mathbb{F}^\times$. The element $(s - b^p)/a^p$ has the value $0$. The residue field is $k$, so there is $\lambda \in k^\times$ with $\nu((s - b^p)/a^p - \lambda) > 0$. The field $k$ is perfect, so $\lambda = \mu^p$ with $\mu \in k$. Put $b' = b + \mu a$. Then $s - b'^p = (s - b^p) - \mu^pa^p = a^p((s - b^p)/a^p - \lambda)$, and its value is larger than $p\nu(a) = \nu(s - b^p)$.

(4) If some $\nu(s - b^p)$ is not in $p\Gamma_{\mathbb{F}}$, then $s \in \mathcal{S}$ by part 2. So for $s \notin \mathcal{S}$ each value $\nu(s - b^p)$ is in $p\Gamma_{\mathbb{F}}$, and part 3 shows that none of them is the supremum. $\square$

So the elements $s$ that are not known to lie in $\mathcal{S}$ are those for which each $b$ with $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ has a better $b'$. Then $s$ is the limit of no sequence $(b_l^p)$, but the values $\nu(s - b_l^p)$ increase to a finite bound.

**Problem 6.11.13 (the step by a $p$-th root).** Let $m \ge 3$. Prove (UP): let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$. Show that $\mathbb{F}(s^{1/p})$ is a rational complete field. In the notation above, show that $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$.

Status: open.

This statement is not in Lean.

A sufficient condition. Assume that for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there are an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ and a rational coordinate system $(T', X')$ of $\mathbb{F}$ with $\mathbb{F}^p(\varphi(s)) = \mathbb{F}^p(T')$, for example $\varphi(s) = c^pT' + b^p$ with $b, c \in \mathbb{F}$ and $c \ne 0$. Then $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. Indeed, $T' \in \mathcal{S}$ by Proposition 6.11.11, part 4, for the system $(T', X')$, so $\varphi(s) \in \mathcal{S}$ by part 3, and $s \in \mathcal{S}$ by part 1. We do not know whether this condition is also necessary. If $\mathbb{F}(s^{1/p})$ is rational with a rational coordinate system $(T'', X'')$, we do not know how to find a rational coordinate system of $\mathbb{F}$ of the form above. The field $\mathbb{F}$ is complete and different from $\mathbb{F}(s^{1/p})$, so it is closed and not dense in $\mathbb{F}(s^{1/p})$. So the method of Corollary 6.11.6, which needs a dense subfield, does not move $(T'', X'')$ into $\mathbb{F}$.

By Lemma 6.11.12 the open part of the problem is the case where $\nu(s - b^p) \in p\Gamma_{\mathbb{F}}$ for each $b$ and the distance $\operatorname{dist}(s, \mathbb{F}^p)$ is not attained. For these elements we know no invariant that becomes smaller when we change $s$ or the coordinates, and we do not know how to reduce them to the elements of Proposition 6.11.11, parts 4 and 5. This question is open as well. Section 6.12 gives more elements of $\mathcal{S}$ and other forms of Problem 6.11.13, and it does not solve the problem.

### What is known

**Remark 6.11.14 (the known cases).** Let $(F, \nu)$ be in the Setting, and put $s_F = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$.

1. If $s_F = m$, then Theorem 5.1.1 gives M($F$), and Proposition 3.50.7 gives HR($F$). If $d \le m$, then Theorem 6.8.3 gives HR($F$). By Lemma 6.1.3, $s_F \le d$. So HR($F$) is open only for the fields with $s_F < m$ and $d = m + 1$.
2. For $m \le 2$ the field $F$ has the transcendence degree at most 3, Theorem 3.48.7 gives M($F$), and Proposition 3.50.7 gives HR($F$). So by Theorem 6.11.10, part 3, (UP) holds for $m = 1$ and $m = 2$. This is why Problem 6.11.13 starts at $m = 3$.
3. In (UP-rat), the field $R' = R(s^{1/p})$ is in the Setting with $d(R') = m + 1$ (proof of Theorem 6.11.10, part 1). If $\dim_{\mathbb{F}_p}\Gamma_{R'}/p\Gamma_{R'} = m$, then HR($R'$) holds by part 1. So (UP-rat) is open only for the fields $R'$ with $\dim_{\mathbb{F}_p}\Gamma_{R'}/p\Gamma_{R'} < m$, and, by Lemma 6.11.12, only for the elements $s$ for which $\operatorname{dist}(s, \hat R^p)$ is not attained.

Status: a consequence of Theorem 5.1.1, Theorem 3.48.7, Proposition 3.50.7, Lemma 6.1.3, Theorem 6.8.3 and the results of this section, with their status. Theorem 5.1.1 is a claim of the project with cited input, and when the value group is not finitely generated it uses Theorem 3.47.2 in case (a). The reader must treat it as a claim with a written proof and not as an accepted theorem. Theorem 3.48.7 depends on the results of Cossart and Piltant and of Cossart, Jannsen and Saito that Section 3.48 quotes. This remark is new in this text and had no check by a second person.

This statement is not in Lean.

In part 3 the field $\hat R(s^{1/p})$ is rational exactly when $s \in \mathcal{S}$ for $\mathbb{F} = \hat R$, by Theorem 6.11.8 and the proof of Theorem 6.11.10, part 1, and $s \notin \hat R^p$ by Lemma 6.11.1, part 2. So Lemma 6.11.12 applies to $s$ in $\mathbb{F} = \hat R$.

### What this section does not prove

- It does not prove (UP). Problem 6.11.13 is open for each $m \ge 3$, and so is (UP-rat).
- It does not prove HR($F$) for any field of the Setting with $d = m + 1$ for which HR($F$) was open. Theorem 6.11.10 only reduces HR($F$) for all fields of the Setting to (UP), and the direction from (UP) to HR($F$) depends on Theorem 6.9.9.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more. It does not solve Problem 6.1.2 or Problem 6.8.16, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not prove that the sufficient condition after Problem 6.11.13 is necessary, and it gives no method for the elements $s$ of Lemma 6.11.12, part 4.
- It gives no example of a field in the analytic regime with $s_F < m$. Section 6.10 gives such fields (Theorem 6.10.15 and Corollary 6.10.17), and HR holds for them because they are rational function fields. This section gives no example of a rational complete field of rational rank $m \ge 3$ of the analytic regime that is not the completion of a field with HR.

### Status

- Theorems 6.11.2, 6.11.5, 6.11.8 and 6.11.10, Lemmas 6.11.4, 6.11.9 and 6.11.12, Corollary 6.11.6 and Proposition 6.11.11 are claims with a written proof. Lemmas 6.11.1 and 6.11.3 are elementary. Apart from Lemma 6.11.1, these statements had one line by line check inside the project by a reader of the project who did not write them, and the repairs of that check are in the text. No outside expert has read them, and they are not in a journal.
- The repairs of that check are these. Lemma 6.11.4 has no condition on the signs of the values $\nu(\zeta_i)$, and Corollary 6.11.6 uses no normalization of them. Lemma 6.11.9, part 2, exchanges one element of the $p$-basis, because $g$ together with all of $\zeta$ need not be a $p$-basis. The proof of Theorem 6.11.10, part 1, says why $s \notin \hat R^p$. Part 4 of that theorem goes up from $K.F^{p^N}$ to $F$ by steps of degree $p$. The input of Proposition 6.11.11, part 5, is Lemma 3.50.10. The converse of the sufficient condition after Problem 6.11.13 is not claimed.
- These parts are new in this text and had no check by a second person: Lemma 6.11.1 and its uses, the proof of Theorem 6.11.2, part 2, the proof of $s \notin \hat R^p$ and of $s \notin \hat L^p$ through $p$-bases in Theorem 6.11.10, Step 1 of the proof of Theorem 6.11.10, part 4, the direct use of Theorem 6.9.9 there, and Remark 6.11.14.
- After the text was written, the whole section had one more reading line by line by a reader of the project who did not write it, and no false step was found. The status lines of the statements do not count this reading.
- Theorem 6.11.10, part 4, depends on Theorem 6.9.9. Proposition 6.11.11, part 5, and so Lemma 6.11.12, part 2, depend on Proposition 3.50.7 and Lemma 3.50.10, and through them on Theorem 3.47.2, in case (a) when the value group is not finitely generated.
- The quoted facts are the equivalence of norms on a vector space of finite dimension over a complete field of rank one, and the facts (F1) to (F5).
- Problem 6.11.13 is open.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The maps $\partial^{[\alpha]}$ of Lemma 6.11.3 are the Hasse derivatives along a $p$-basis. Lemmas 3.52.4 and 3.52.5 build a similar map from a dense rational subfield under an assumed bound, and they show that it is an injective homomorphism. Theorem 6.11.5 needs no dense rational subfield, it proves the bound by the equivalence of norms, and it proves that the map is surjective. We know no source for Theorems 6.11.5, 6.11.8 and 6.11.10 in this form. This was not checked against the literature in full, and it does not show that they are new.

- N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2. Used: the equivalence of norms in Lemma 6.11.4.
- S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984, Section 2.3.3. Used: the equivalence of norms in Lemma 6.11.4, as a second source.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and the fundamental inequality, through (F1), (F4) and (F5).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through (F3) and Lemma 3.55.5.
