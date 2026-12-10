---
title: The class (FU) and the theorem for it
nodes: [SG0V10010G, SG0V10010P, SG0V102307, SG0V102308, SG0V102309, SG0V10230A, SG0V10230B, SG0V10230C, SG0V10230D, SG0V10230M]
sources: [Stacks, Mat, Mac39, Pop86]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The class (FU) and the theorem for it

Theorem 23.1.4 reduces resolution over a field $K$ to resolution over F-finite subfields over which $K$ is separable, provided every finite set of coefficients lies in such a subfield. These are the fields of class (FU) of Section 1.6. This section shows that resolution passes from F-finite fields to them (Theorem 23.2.2), turns the definition of the class into a computation (Corollary 23.2.5), and shows that the class contains the fields a reader is likely to meet (Proposition 23.2.7). It also shows that two natural alternatives give nothing more. Fields of definition that are finitely generated over $\mathbb F_p$ do not suffice (Proposition 23.2.9), and regular maps from F-finite rings lead back to class (FU) (Proposition 23.2.10).

### The theorem

**Definition 23.2.1 (class (FU)).** A field $K$ of characteristic $p$ is in *class (FU)* if every finite subset $S \subseteq K$ lies in an F-finite subfield $K_0 \subseteq K$ such that $K/K_0$ is separable.

Node: SG0V10010G · Lean: none

This is Definition 1.6.2. Every F-finite field is in class (FU), with $K_0 = K$; so is $\mathbb F_p(t_1, t_2, \dots)$ (Proposition 23.2.7). The field $\mathbb F_p(t_1, t_2, \dots)((s))$ is not (Theorem 23.3.3).

**Theorem 23.2.2 (resolution over fields of class (FU)).** Let $n \ge 0$ and let $K$ be a field of characteristic $p$ in class (FU).

(a) Assume $\mathrm{Res}_n(k)$ for every F-finite subfield $k \subseteq K$ such that $K/k$ is separable. Then $\mathrm{Res}_n(K)$ holds.

(b) Assume $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$, and a positive answer to Question 8.4.3 for $k$ and $n$, for every F-finite subfield $k \subseteq K$ such that $K/k$ is separable. Then every reduced separated scheme of finite type over $K$ of dimension at most $n$ has a strong resolution by one blowup.

Node: SG0V10010P · Lean: `Singularity.resolution_of_FU_charP`

Lean: part (b) is proved, `Singularity.resolution_of_FU_charP`, whose only hypotheses are, for every F-finite subfield $k \subseteq K$ with $K/k$ separable, the open $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$ and parts (a), (b) and (c) of Question 8.4.3 for $k$ and $n$, together `Singularity.MainInputsOver`. It is `Singularity.resolution_of_FU_of_statements` with the inputs of the proof of Theorem 12.3.1, `Singularity.OneBlowup.OneBlowupInputs`, filled by `Singularity.OneBlowup.OneBlowupInputs.of_charP`, which has no hypotheses, as for Theorem 22.1.1. Part (a) is `Singularity.resolution_of_FU`.

*Proof.* (a) Let $X$ be a reduced separated scheme of finite type over $K$ with $\dim X \le n$. Proposition 23.1.3 gives a finite set $S \subseteq K$. Since $K$ is in class (FU), $S$ lies in an F-finite subfield $K_0$ with $K/K_0$ separable, and by Proposition 23.1.3 there is a scheme $X_0$ of finite type over $K_0$ with $X_0 \times_{K_0}K \cong X$, which is reduced and separated, of dimension $\dim X \le n$. By the hypothesis $\mathrm{Res}_n(K_0)$, $X_0$ has a strong resolution $J_0$. By Theorem 23.1.4(2), $J_0\mathcal O_X$ is a strong resolution of $X$.

(b) For each F-finite $k$ as in the statement, Theorem 1.6.4(2), which is Theorem 22.1.1(2), gives $\mathrm{Res}_n(k)$ under Statements M, F, C and P and a positive answer to Question 8.4.3. Part (a) applies. $\square$

This is Theorem 1.6.6. The hypothesis is needed only for F-finite subfields of $K$ over which $K$ is separable, and for a given $X$ only for one of them, the field $K_0$ of the proof; this is why it is stated subfield by subfield. [Part (b) rests on Statements M, F, C and P and on Question 8.4.3, and is proved only to the extent that they are.]{.unproved latex-cmd="hbwarn"} Separability of $K/K_0$ cannot be dropped from the definition of class (FU): Example 23.1.5 is a regular scheme over a subfield that acquires a singularity after an inseparable base change. The rest of the section studies the class.

### The closure of a $p$-independent set

Definition 23.2.1 is existential: it asks for some F-finite subfield. The next definition gives, for each finite $p$-independent set, one candidate that is as large as possible.

**Definition 23.2.3 (the closure $K_{B_0}$).** Let $K$ be a field and $B_0 \subseteq K$ a finite $p$-independent set. Put
$$K_{B_0} = \bigcap_{e \ge 1}K^{p^e}(B_0).$$

Node: SG0V102307 · Lean: `Singularity.pClosure`

The fields $K^{p^e}(B_0)$ decrease with $e$, so $K_{B_0}$ is a subfield containing $B_0$. If $K$ is F-finite with $p$-basis $B_0$, then $K = K^{p^e}(B_0)$ for every $e$ by Theorem 3.2.3(c), so $K_{B_0} = K$. At the other extreme, for $K = \mathbb F_p(t_1, t_2, \dots)((s))$ and $B_0 = \{s\}$, Worked example 23.2.8 gives $K_{B_0} = \mathbb F_p((s))$, much smaller than $K$. The set $B_0$ is required to be $p$-independent so that Proposition 23.2.4 holds: for a dependent set the closure need not have $B_0$ as a $p$-basis, and it plays no role below.

Two facts are used repeatedly. Since $B_0$ is $p$-independent and $b^p \in K^p$ for $b \in B_0$, the field $K^p(B_0)$ equals the ring $K^p[B_0]$, and the monomials $b^\alpha$ with $0 \le \alpha_b < p$ form a basis of it over $K^p$. Similarly, since $b^{p^e} \in K^{p^e}$, the field $K^{p^e}(B_0)$ is spanned over $K^{p^e}$ by the monomials $b^\beta$ with $0 \le \beta_b < p^e$.

**Proposition 23.2.4 (the closure is the largest F-finite separably placed subfield with $p$-basis $B_0$).** Let $K$ be a field and $B_0 \subseteq K$ a finite $p$-independent set.

(1) $K_{B_0} = K_{B_0}^p(B_0)$, and $B_0$ is a $p$-basis of $K_{B_0}$. In particular $K_{B_0}$ is F-finite with $[K_{B_0} : K_{B_0}^p] = p^{\lvert B_0\rvert}$.

(2) $K/K_{B_0}$ is separable.

(3) If $K_0 \subseteq K$ is an F-finite subfield with $K/K_0$ separable and $B_0$ is a $p$-basis of $K_0$, then $K_0 \subseteq K_{B_0}$.

Node: SG0V102308 · Lean: `Singularity.pClosure_spec`

Lean: the parts are also `Singularity.isSeparablyPlaced_pClosure` and `Singularity.le_pClosure`.

*Proof.* Write $F = K_{B_0}$.

(1) First, $F^p(B_0) \subseteq F$. Indeed $B_0 \subseteq F$, and for every $e \ge 1$ we have $F^p \subseteq (K^{p^e}(B_0))^p = K^{p^{e+1}}(B_0^p) \subseteq K^{p^{e+1}}(B_0)$; so $F^p$ lies in $K^{p^e}(B_0)$ for every $e \ge 2$, hence in $F$ because the fields decrease.

Conversely let $y \in F$. Since $y \in K^p(B_0)$, there are unique $c_\alpha \in K$ with $y = \sum_\alpha c_\alpha^pb^\alpha$, the sum over the exponents $0 \le \alpha_b < p$. We show that every $c_\alpha$ lies in $F$. Fix $e \ge 1$. Since $y \in K^{p^{e+1}}(B_0)$, there are $d_\beta \in K$ with $y = \sum_\beta d_\beta^{p^{e+1}}b^\beta$, the sum over $0 \le \beta_b < p^{e+1}$. Every such $\beta$ is uniquely $\alpha + p\gamma$ with $0 \le \alpha_b < p$ and $0 \le \gamma_b < p^e$, and $d_\beta^{p^{e+1}}b^{\alpha + p\gamma} = (d_\beta^{p^e}b^\gamma)^pb^\alpha$. So
$$y = \sum_\alpha\Big(\sum_\gamma d_{\alpha + p\gamma}^{p^e}b^\gamma\Big)^pb^\alpha.$$
By uniqueness of the $c_\alpha$, $c_\alpha^p = (\sum_\gamma d_{\alpha + p\gamma}^{p^e}b^\gamma)^p$, and since Frobenius is injective, $c_\alpha = \sum_\gamma d_{\alpha + p\gamma}^{p^e}b^\gamma \in K^{p^e}(B_0)$. This holds for every $e \ge 1$, so $c_\alpha \in F$ and $y \in F^p[B_0]$. Hence $F = F^p(B_0)$.

The monomials $b^\alpha$, $0 \le \alpha_b < p$, are linearly independent over $K^p$, hence over $F^p \subseteq K^p$; so $B_0$ is $p$-independent in $F$, and it is a $p$-basis of $F$. Theorem 3.2.3(c) gives $[F : F^p] = p^{\lvert B_0\rvert}$.

(2) The $p$-basis $B_0$ of $F$ is $p$-independent in $K$ by hypothesis, so $K/F$ is separable by Theorem 3.2.7(iii).

(3) By Theorem 3.2.7(iv) applied to $K/K_0$, the set $B_0$ is $p$-independent in $K$, so $K_{B_0}$ is defined. By Theorem 3.2.3(c), $K_0 = K_0^{p^e}(B_0) \subseteq K^{p^e}(B_0)$ for every $e \ge 1$. Hence $K_0 \subseteq K_{B_0}$. $\square$

**Corollary 23.2.5 (a test for (FU)).** Let $K$ be a field and $S \subseteq K$ finite. Then $S$ lies in an F-finite subfield $K_0$ with $K/K_0$ separable if and only if $S \subseteq K_{B_0}$ for some finite $p$-independent set $B_0 \subseteq K$. So $K$ is in class (FU) if and only if every finite subset of $K$ lies in $K_{B_0}$ for some finite $p$-independent $B_0 \subseteq K$.

Node: SG0V102309 · Lean: `Singularity.isFU_iff_exists_pClosure`

Lean: the test for a single finite set is `Singularity.exists_fFinite_iff_exists_pClosure`.

*Proof.* If $S \subseteq K_{B_0}$, then $K_0 = K_{B_0}$ is F-finite and $K/K_0$ is separable by Proposition 23.2.4(1) and (2). Conversely, if $S \subseteq K_0$ with $K_0$ F-finite and $K/K_0$ separable, let $B_0$ be a $p$-basis of $K_0$, which is finite; then $S \subseteq K_0 \subseteq K_{B_0}$ by Proposition 23.2.4(3). $\square$

The closure and the hull of Section 23.1 bound every F-finite separably placed field of definition from the two sides.

**Proposition 23.2.6 (the hull and the closure).** Let $K$ be a field and $S \subseteq K$.

(a) If $E \supseteq S$ is a subfield with $K/E$ separable, then $C_K(S) \subseteq E$ and $E/C_K(S)$ is separable.

(b) For every $E$ as in (a), $\operatorname{pdeg}C_K(S) \le \operatorname{pdeg}E$. In particular, if some such $E$ is F-finite, then $C_K(S)$ is F-finite.

(c) If $K$ is F-finite, then $C_K(S)$ is F-finite, with $\operatorname{pdeg}C_K(S) \le \operatorname{pdeg}K$.

(d) $K$ is in class (FU) if and only if $C_K(S)$ is F-finite for every finite $S \subseteq K$.

(e) If $C_K(S)$ is F-finite with $p$-basis $B_0$, then $B_0$ is $p$-independent in $K$ and $C_K(S) \subseteq K_{B_0}$. Every F-finite subfield $E \supseteq S$ with $K/E$ separable and with $p$-basis $B_0$ satisfies $C_K(S) \subseteq E \subseteq K_{B_0}$.

Node: SG0V10230A · Lean: `Singularity.isFU_iff_sepHull_fFinite`

Lean: part (d) is `Singularity.isFU_iff_sepHull_fFinite`, and the other parts are `Singularity.sepHull_le`, `Singularity.pDegree_sepHull_le`, `Singularity.pDegree_sepHull_le_pDegree` and `Singularity.sepHull_le_pClosure`.

*Proof.* (a) The first assertion is the minimality of $C_K(S)$ (Proposition 23.1.7(a)). Since $K/C_K(S)$ is separable, so is the subextension $E/C_K(S)$, by Lemma 23.1.2(a).

(b) Let $B$ be a $p$-basis of $C_K(S)$. By (a) and Theorem 3.2.7, $B$ is $p$-independent in $E$ and extends to a $p$-basis of $E$. By Theorem 3.2.3(b), $\lvert B\rvert \le \operatorname{pdeg}E$.

(c) Take $E = K$ in (b).

(d) If $K$ is in class (FU) and $S$ is finite, there is an F-finite $E \supseteq S$ with $K/E$ separable, and $C_K(S)$ is F-finite by (b). Conversely, if $C_K(S)$ is F-finite, it is an F-finite subfield containing $S$ over which $K$ is separable.

(e) By Theorem 3.2.7(iv) applied to $K/C_K(S)$, $B_0$ is $p$-independent in $K$, and Proposition 23.2.4(3) gives $C_K(S) \subseteq K_{B_0}$. For $E$ as stated, $C_K(S) \subseteq E$ by (a) and $E \subseteq K_{B_0}$ by Proposition 23.2.4(3). $\square$

So among the F-finite separably placed subfields with $p$-basis $B_0$ that contain $S$, the hull is the smallest and the closure the largest. The hull depends only on $S$; the closure depends on the choice of $B_0$, but it is computed by a formula, which makes it the practical tool.

### Fields of class (FU)

**Proposition 23.2.7 (fields of class (FU)).** The following fields are in class (FU):

(1) every F-finite field;

(2) every algebraic extension of an F-finite field;

(3) every field $K$ that is separably generated over an F-finite field $F$, that is, contains a set $T$, of any cardinality, algebraically independent over $F$, with $K/F(T)$ separable algebraic.

In particular $\mathbb F_p(t_1, t_2, \dots)$ is in class (FU), and so is every finitely generated separable extension of it.

Node: SG0V10230B · Lean: in parts, below

Lean: parts (1) to (3) are `Singularity.isFU_of_fFinite`, `Singularity.isFU_of_algebraic` and `Singularity.isFU_of_separablyGenerated`. The last assertion is `Singularity.isFU_mvPolynomial`, with $\mathbb F_p(t_1, t_2, \dots)$ the field of fractions of a polynomial ring over $\mathbb F_p$ in countably many variables, and `Singularity.isFU_of_essFiniteType_mvPolynomial`.

*Proof.* (1) Take $K_0 = K$ in Definition 23.2.1.

(2) If $K$ is algebraic over an F-finite field $F$, then $\operatorname{pdeg}K \le \operatorname{pdeg}F$ by Theorem 3.2.4(e), so $K$ is F-finite, and (1) applies.

(3) Let $S \subseteq K$ be finite. Each $s \in S$ is separable algebraic over $F(T)$, and the coefficients of its minimal polynomial lie in $F(T_s)$ for a finite $T_s \subseteq T$. Let $T_0 = \bigcup_sT_s$, a finite set, and $K_0 = F(T_0)(S)$. Then $K_0$ is a finite extension of $F(T_0)$, hence finitely generated over $F$, and it is F-finite by Theorem 3.2.4(c). The set $T_1 = T \setminus T_0$ is algebraically independent over $F(T_0)$, hence over its algebraic extension $K_0$. Every element of $K$ is separable algebraic over $F(T) = F(T_0)(T_1) \subseteq K_0(T_1)$, hence over $K_0(T_1)$. By Corollary 3.2.10, applied with $k = K_0$ and $X = T_1$, the extension $K/K_0$ is separable. So $S \subseteq K_0$ is as required.

For the last assertion, $\mathbb F_p(t_1, t_2, \dots)$ is purely transcendental over the perfect, hence F-finite, field $\mathbb F_p$, so (3) applies with $T = \{t_1, t_2, \dots\}$. A finitely generated separable extension $K$ of $L = \mathbb F_p(t_1, t_2, \dots)$ has a separating transcendence basis $x_1, \dots, x_d$ by Mac Lane's theorem [Mac39], [Mat, Section 26]; then $\{t_1, t_2, \dots, x_1, \dots, x_d\}$ is algebraically independent over $\mathbb F_p$ and $K$ is separable algebraic over the field it generates, so (3) applies again. $\square$

The proposition does not say that every finitely generated extension of a field of class (FU) is of class (FU). Only separably generated extensions of F-finite fields are treated, and the book does not use more. Exercise 23.5.11 shows that a finitely generated separable extension of a field of class (FU) is of class (FU).

**Worked example 23.2.8 (computing $K_{B_0}$).** Let $L = \mathbb F_p(t_1, t_2, \dots)$, $K = L((s))$, $N \ge 0$ and $B_0 = \{s, t_1, \dots, t_N\}$. We show that
$$K_{B_0} = \mathbb F_p(t_1, \dots, t_N)((s)).$$

Node: SG0V10230M · Lean: `Singularity.InfLaurent.pClosure_closureBasis`

Lean: part (i) is `Singularity.InfLaurent.isPIndependent_closureBasis`, parts (ii) and (iii) are `Singularity.InfLaurent.closure_pow_eq` and `Singularity.InfRatFun.iInf_closure_pow_eq`, and the equality $K_{B_0} = \mathbb F_p(t_1, \dots, t_N)((s))$ is `Singularity.InfLaurent.pClosure_closureBasis`.

*(i) $B_0$ is $p$-independent in $K$.* We have $K^p = L^p((s^p))$. Consider a relation $\sum_{j,\beta}g_{j\beta}^ps^jt^\beta = 0$ with $g_{j\beta} \in K$, where $0 \le j < p$ and $\beta$ runs over the exponents in $t_1, \dots, t_N$ with entries less than $p$. Write $g_{j\beta}^p = \sum_mc_{j\beta m}^ps^{pm}$ with $c_{j\beta m} \in L$. The coefficient of $s^{pm+j}$ in the relation is $\sum_\beta c_{j\beta m}^pt^\beta = 0$, an identity in $L$. By Theorem 3.2.4(a), $t_1, \dots, t_N$ are $p$-independent in $L$, so all $c_{j\beta m}$ vanish, and all $g_{j\beta} = 0$.

*(ii) The fields $K^{p^e}(B_0)$.* Fix $e \ge 1$ and let $L_e = \mathbb F_p(t_1, \dots, t_N, t_{N+1}^{p^e}, t_{N+2}^{p^e}, \dots) = L^{p^e}(t_1, \dots, t_N)$. We claim $K^{p^e}(B_0) = L_e((s))$. The field $L_e((s))$ contains $B_0$ and $K^{p^e} = L^{p^e}((s^{p^e}))$, so it contains $K^{p^e}(B_0)$. Conversely let $f = \sum_nf_ns^n \in L_e((s))$. Writing $n = p^em + j$ with $0 \le j < p^e$, we get $f = \sum_js^jf_j'$ with $f_j' = \sum_mf_{p^em+j}s^{p^em}$. Since $t_i^{p^e} \in L^{p^e}$, the field $L_e$ is spanned over $L^{p^e}$ by the finitely many monomials $t^\beta$ with $0 \le \beta_i < p^e$; so for each $m$ we can write $f_{p^em+j} = \sum_\beta d_{m\beta}^{p^e}t^\beta$ with $d_{m\beta} \in L$, and $d_{m\beta} = 0$ when $f_{p^em+j} = 0$. Then
$$f_j' = \sum_\beta t^\beta\Big(\sum_md_{m\beta}s^m\Big)^{p^e} \in K^{p^e}[t_1, \dots, t_N],$$
since the inner sums are Laurent series. So $f \in K^{p^e}(B_0)$.

*(iii) The intersection.* An element of $K$ lies in every $L_e((s))$ if and only if all its coefficients lie in $\bigcap_eL_e$. So it remains to show $\bigcap_eL_e = G$, where $G = \mathbb F_p(t_1, \dots, t_N)$. Certainly $G \subseteq L_e$ for all $e$. We use two elementary facts about rational functions.

First, let $R$ be a field and $x$ transcendental over $R$; then $\bigcap_eR(x^{p^e}) = R$. For $c \in R(x) \setminus R$ write $c = f/g$ with $f, g \in R[x]$ coprime, and put $\deg c = \max(\deg f, \deg g) \ge 1$, which does not depend on the choice of $f, g$. If $c \in R(x^q)$ with $q = p^e$, write $c = F(x^q)/H(x^q)$ with $F, H \in R[x]$ coprime. A Bezout relation $AF + BH = 1$ gives $A(x^q)F(x^q) + B(x^q)H(x^q) = 1$, so $F(x^q)$ and $H(x^q)$ are coprime and $\deg c = q\max(\deg F, \deg H) \ge q$. So no $c \in R(x) \setminus R$ lies in $R(x^{p^e})$ for all $e$.

Second, let $A$ be a subfield of a field $\Omega$ and $U_1, U_2$ disjoint finite subsets of $\Omega$ such that $U_1 \cup U_2$ is algebraically independent over $A$; then $A(U_1) \cap A(U_2) = A$. Indeed let $c \in A(U_1) \cap A(U_2)$ and write $c = f/g$ with $f, g \in A[U_1]$, $g \ne 0$. Then $f = cg$ in the polynomial ring $A(U_2)[U_1]$, and comparing the coefficients of a monomial at which $g$ has a nonzero coefficient $g_\beta \in A$ gives $c = f_\beta/g_\beta \in A$.

Now let $c \in \bigcap_eL_e$, and choose $M \ge N$ with $c \in \mathbb F_p(t_1, \dots, t_M)$. Fix $i > N$ and let $R_i = \mathbb F_p(t_j : j \ne i)$. Then $L = R_i(t_i)$ and $L_e \subseteq R_i(t_i^{p^e})$ for every $e$, so $c \in R_i$ by the first fact. Applying the second fact with $A = \mathbb F_p(t_j : j \le M, j \ne i)$, $U_1 = \{t_i\}$ and $U_2$ a finite set of the $t_j$ with $j > M$ such that $c \in A(U_2)$, we get $c \in \mathbb F_p(t_j : j \le M, j \ne i)$. Repeating this for $i = M, M-1, \dots, N+1$, with $M$ decreasing by one each time, gives $c \in G$.

So $K_{B_0} = \mathbb F_p(t_1, \dots, t_N)((s))$. An element of $K$ whose coefficients involve infinitely many of the $t_i$, such as $\sum_{n \ge 1}t_ns^n$, lies in no closure $K_{B_0}$ with $B_0$ of this shape. Theorem 23.3.3 shows that some elements of $K$ lie in no $K_{B_0}$ at all.

### Two alternatives that give nothing more

The classical way to pass from a field to a smaller one is to spread out over a finitely generated field of definition. In infinite $p$-degree this fails, even for very simple coefficients.

**Proposition 23.2.9 (finitely generated fields of definition do not suffice).** Let $L = \mathbb F_p(t_1, t_2, \dots)$, $K = L((s))$, and let $y \in \mathbb F_p[[s]]$ be transcendental over $\mathbb F_p(s)$. There is no subfield $K_1 \subseteq K$, finitely generated over $\mathbb F_p$, with $s, y \in K_1$ and $K/K_1$ separable. But $\{s, y\} \subseteq K_{\{s\}}$, so Theorem 23.2.2(a) covers every scheme over $K$ defined by equations with coefficients in $\mathbb F_p(s, y)$.

Node: SG0V10230C · Lean: `Singularity.not_exists_finiteType_separablyPlaced`

Lean: the first claim. The second claim is `Singularity.InfLaurent.subset_pClosure`, with $K_{\{s\}}$ F-finite and $K/K_{\{s\}}$ separable by Proposition 23.2.4 and `Singularity.InfLaurent.isPIndependent_s`, and $K_{\{s\}} = \mathbb F_p((s))$ is Worked example 23.2.8 with $N = 0$, `Singularity.InfLaurent.pClosure_closureBasis`.

*Proof.* Suppose $K_1$ is such a field. By Worked example 23.2.8(i), with $N = 0$, the set $\{s\}$ is $p$-independent in $K$. For $z \in K$ let $z = \sum_{i<p}C_i(z)^ps^i$ be its expansion with $C_i(z) \in K$; for $z \in \mathbb F_p((s))$ the $C_i(z)$ lie in $\mathbb F_p((s))$ and are given by the formula of Worked example 23.1.8.

Let $M_1 = K_1 \cap \mathbb F_p((s))$. If $z \in M_1$, then $C_i(z) \in K_1$ by Lemma 23.1.2(c), applied with $E = K_1$ and $B_0 = \{s\}$, and $C_i(z) \in \mathbb F_p((s))$; so $C_i(z) \in M_1$. Hence $M_1 = M_1^p(s)$, so $[M_1 : M_1^p] \le p$ and $\operatorname{pdeg}M_1 \le 1$.

On the other hand $M_1$ contains $s$ and $y$, which are algebraically independent over $\mathbb F_p$, and it is a subfield of the finitely generated extension $K_1$ of $\mathbb F_p$. Such a subfield is finitely generated over $\mathbb F_p$: if $x_1, \dots, x_a$ is a transcendence basis of $M_1$ over $\mathbb F_p$, extended by $x_{a+1}, \dots, x_b$ to a transcendence basis of $K_1$, then $M_1(x_{a+1}, \dots, x_b)$ lies in $K_1$, which is finite over $\mathbb F_p(x_1, \dots, x_b)$; and a basis of $M_1$ over $\mathbb F_p(x_1, \dots, x_a)$ stays linearly independent over $\mathbb F_p(x_1, \dots, x_b)$, because $x_{a+1}, \dots, x_b$ are algebraically independent over $\mathbb F_p(x_1, \dots, x_a)$, hence over its algebraic extension $M_1$, and a relation $\sum_jm_jf_j = 0$ with $m_j$ in the basis and $f_j \in \mathbb F_p(x_1, \dots, x_b)$ can be cleared of denominators and compared monomial by monomial in $x_{a+1}, \dots, x_b$; so $[M_1 : \mathbb F_p(x_1, \dots, x_a)]$ is finite. By Theorem 3.2.4(c), $\operatorname{pdeg}M_1 = \operatorname{trdeg}_{\mathbb F_p}M_1 \ge 2$. This contradicts $\operatorname{pdeg}M_1 \le 1$.

Finally, $\{s\}$ is a $p$-basis of $\mathbb F_p((s))$, so $\mathbb F_p((s)) = \mathbb F_p((s))^{p^e}(s) \subseteq K^{p^e}(s)$ for every $e$ by Theorem 3.2.3(c). Hence $y, s \in \mathbb F_p((s)) \subseteq K_{\{s\}}$, and $K_{\{s\}}$ is F-finite with $K/K_{\{s\}}$ separable by Proposition 23.2.4. In the proof of Theorem 23.2.2 one may take $K_0 = K_{\{s\}}$. $\square$

This is why the chapter works with F-finite subfields, not with finitely generated ones. The field $K_{\{s\}} = \mathbb F_p((s))$ (Worked example 23.2.8 with $N = 0$) is F-finite but not finitely generated, and the hull $C_K(\{s, y\})$ is the field $E$ of Worked example 23.1.8, which is F-finite and countable but also not finitely generated. That example computes the hull inside $\mathbb F_p((s))$, but its argument applies verbatim inside $K$: the set $\{s\}$ is $p$-independent in $K$, the expansion of an element of $\mathbb F_p((s))$ there is also its expansion in $K$, and $E$, having the $p$-basis $\{s\}$, is separably placed in $K$ by Theorem 3.2.7(iii).

A second way to reach a general field is through a regular ring map from an F-finite ring, in the spirit of Popescu's theorem. Recall that a ring map $A \to B$ of Noetherian rings is *regular* if it is flat and every fibre $B \otimes_A\kappa(\mathfrak p)$ is geometrically regular over $\kappa(\mathfrak p)$ [Stacks, Tag 07BZ].

**Proposition 23.2.10 (regular maps from F-finite rings give nothing new).** Let $A$ be a Noetherian F-finite ring, $K$ a field, and $\varphi \colon A \to K$ a regular ring map. Then $\mathfrak q = \ker\varphi$ is a minimal prime of $A$, $\varphi$ factors through the F-finite field $\kappa(\mathfrak q)$, and $K$ is separable over the image $k_0$ of $\kappa(\mathfrak q)$. In particular, every scheme of the form $X_A \times_AK$, with $X_A$ of finite type over $A$, is the base change of the scheme $X_A \times_A\kappa(\mathfrak q)$ along $\kappa(\mathfrak q) \cong k_0 \subseteq K$, from an F-finite subfield over which $K$ is separable.

Node: SG0V10230D · Lean: `Singularity.regularMap_baseChange`

Lean: without the Noetherian assumption. The first assertion is `Singularity.regularMap_factors_fFinite`, and the whole proposition, with the base change $X \times_A K$ of a scheme $X$ over $A$ as the base change of $X \times_A \kappa(\mathfrak q)$ along $\kappa(\mathfrak q) \to K$, is `Singularity.regularMap_baseChange`.

*Proof.* The kernel $\mathfrak q$ of a ring map to a field is prime. Flat ring maps satisfy going down [Mat, Theorem 9.5]. If $\mathfrak q' \subseteq \mathfrak q$ is a prime of $A$, going down gives a prime of $K$ lying over $\mathfrak q'$; the only prime of $K$ is $0$, which lies over $\mathfrak q$, so $\mathfrak q' = \mathfrak q$. Hence $\mathfrak q$ is minimal. The elements of $A \setminus \mathfrak q$ map to nonzero elements of $K$, which are units, so $\varphi$ factors through $A_{\mathfrak q}$, and since $\mathfrak qA_{\mathfrak q}$ maps to $0$, through $\kappa(\mathfrak q) = A_{\mathfrak q}/\mathfrak qA_{\mathfrak q}$. The fibre of $\varphi$ over $\mathfrak q$ is $K \otimes_A\kappa(\mathfrak q) = K$, so by the definition of a regular map, $K$ is geometrically regular over $\kappa(\mathfrak q)$; that is, the field extension $\kappa(\mathfrak q) \to K$ is a regular ring map, and by [Stacks, Tag 07EQ] it is separable. Finally $\kappa(\mathfrak q)$ is F-finite, as a quotient of a localization of the F-finite ring $A$ (Proposition 3.4.2(a) and (b)). The last assertion follows from $X_A \times_AK = (X_A \times_A\kappa(\mathfrak q)) \times_{\kappa(\mathfrak q)}K$. $\square$

By Popescu's theorem a regular map of Noetherian rings is a filtered colimit of smooth maps [Pop86], [Stacks, Tag 07GC]. One might hope to use it to reach fields outside class (FU) from F-finite rings. Proposition 23.2.10 shows that the fields so reached, together with every scheme defined through them, are already covered by Theorem 23.2.2: the map factors through an F-finite field over which $K$ is separable.

The last example of the section isolates a mistake that is easy to make when looking for a separably placed field of definition.

**Example 23.2.11 (a false inference).** One might argue: "choose a finitely generated subfield $K_0$ that contains the coefficients of $X$ and a $p$-basis of $K$; then $K/K_0$ is separable". This is false. Let $K = \mathbb F_p(t^{1/p^\infty})(s)$, where $\mathbb F_p(t^{1/p^\infty})$ is the perfect closure of $\mathbb F_p(t)$ and $s$ is transcendental over it, and let $K_0 = \mathbb F_p(s, t)$. By Theorem 3.2.4(a), $\{s\}$ is a $p$-basis of $K$, and it lies in $K_0$. But $t = (t^{1/p})^p \in K^p$, so the elements $1, t$, which are linearly independent over $K_0^p = \mathbb F_p(s^p, t^p)$, are dependent over $K^p$, and $K/K_0$ is not separable. This is the example after Example 3.2.9 in Section 3.2. The field $K$ is in class (FU) anyway, being F-finite with $p$-basis $\{s\}$: the example concerns the argument, not the class. The correct candidate is the hull $C_K(\{s, t\})$, which contains $t^{1/p^e}$ for every $e$ by Lemma 23.1.2(c) and equals $K$.

Resolution passes from F-finite fields to every field of class (FU), and with it the main theorem, [under Statements M, F, C and P and a positive answer to Question 8.4.3]{.unproved latex-cmd="hbwarn"}. The class contains every F-finite field, every algebraic extension of one and every separably generated extension of one. Neither finitely generated fields of definition nor regular maps from F-finite rings enlarge it. The next section shows that the class is not all fields, and describes exactly what is left.
