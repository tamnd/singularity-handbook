---
title: "Separability in the henselization and the termination of the algebraic type"
nodes: []
sources: [ER2, Kap42, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Separability in the henselization and the termination of the algebraic type

Section 9.24 states two open statements at the second level: (PURE), on the purely inseparable steps of $N_2 = F^h$, and (TERM), on the algebraic type (Definition 9.24.17). This section proves facts that bear on both. It does not prove either statement.

The first fact is old in substance, but its consequences are new. Let $B$ be any field and let $z$ be transcendental over $B$. Then every element of the henselization of $B(z)$ that is algebraic over $B$ is separable over $B$ (Proposition 9.48.1). Proposition 9.41.11 proved this for the generalized Hahn data, and its proof works for every $B$. Two consequences follow for the data of Target T5. First, the algebraic parts $A(E)$ and $A(U)$ of Section 9.19 are separable, so FIN is a question about separable extensions. Second, the $p$-th root of an element of a first level $h(k(x, s_1))$ never lies in $N_2$ unless it lies in the first level.

The second fact concerns the purely inseparable steps of $N_2$ of degree $p$. There are three kinds. A descended step needs a first level with a proper immediate purely inseparable extension (Proposition 9.48.2). In Case B of Section 9.41 the first level $N_1$ has no such extension, so no step is descended (Corollary 9.48.3). A step that is not dense forces an immediate Artin-Schreier step of $N_2$, by Theorem 9.44.2 (Proposition 9.48.4). A dense step forces the completion of $N_2$ to be inseparable over $N_2$, and a derivation of a $p$-basis to be discontinuous (Proposition 9.48.6).

The third fact concerns (TERM). If a first level $N' = h(k(x, s_1))$ is algebraically maximal, then every second coordinate is good over it, so $N_2$ has a henselian good pair (Proposition 9.48.8). The same holds, relative to a lemma of Kuhlmann, if $N'$ is only separable-algebraically maximal. This reduces (TERM) to a relative henselian rationality question over such a first level (Proposition 9.48.9 and Question 9.48.12). When $\tau = 2$, a positive answer for all data of cell 4 also proves that (O2) is empty, because no field of (O2) has a henselian good pair (Corollary 9.60.7). The Hahn criteria of Section 9.41 give such first levels (Corollary 9.48.10), but on the known data they give nothing new (Example 9.48.11). Section 9.63 shows that on (O2) no first level of a pair of generators is algebraically maximal (Corollary 9.63.10).

The section has four parts. Part A proves the separability. Part B treats the purely inseparable steps. Part C treats the termination. Part D records where (PURE) is used in the proof tree, and it flags a clash of names. The section refers to earlier sections only by number.

### Setting

We use the Setting of Section 9.24. So $k$ is algebraically closed of characteristic $p > 0$, $(F, \nu, x, t_1, t_2)$ are data of Target T5 with $x = (x_1, \dots, x_m)$, $K_0 = k(x)$, $E = K_0(t_1)$, $U = K_0(t_2)$, $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$. The value group of $K_0$ is $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and $m \ge 1$ (Lemma 9.1.3). The field $\tilde\Omega$ is an algebraic closure of $\hat F$, and $h(A)$ is the henselization of a subfield $A$ inside $\tilde\Omega$. We put $N_1 = h(E)$ and $N_2 = h(F) = F^h$. If $A \subseteq A'$, then $h(A) \subseteq h(A')$, since $h(A')$ is henselian and contains $A$; the Setting of Section 9.24 uses this in the proof of the fact (HA). Each subfield of a finite immediate extension of $N_2$ that contains $K_0$ has the value group $\Gamma$ and the residue field $k$ (the Setting of Section 9.24). We use this *squeeze* often: such a subfield is immediate over each of its subfields that contain $K_0$.

Pairs of generators and first levels. A *pair of generators* of $N_2$ is a pair $(s_1, s_2)$ of elements of $N_2$ with $N_2 = h(k(x, s_1, s_2))$, as in Part C of Section 9.24. Then $(x, s_1, s_2)$ are data of Target T5 for $k(x, s_1, s_2)$ (Lemma 9.6.5, part 1). In particular $x, s_1, s_2$ are algebraically independent over $k$. We call $N' = h(k(x, s_1))$ the *first level* of the pair. The pair $(t_1, t_2)$ has the first level $N_1$.

Steps. An *immediate purely inseparable step* of $N_2$ is a field $N_2(\eta) \subseteq \tilde\Omega$ with $\eta^p \in N_2$, $\eta \notin N_2$ and $N_2(\eta)/N_2$ immediate. It has degree $p$. It is *dense* if $\operatorname{dist}(\eta, N_2) = \infty$. It is *descended for $(s_1, s_2)$* if it equals $N_2(b^{1/p})$ with $b$ in the first level $h(k(x, s_1))$, as in Part C of Section 9.24. This agrees with Definition 3.60.1, part 3, in Setting H.

Maximality. A valued field $N$ is *algebraically maximal* if it has no proper immediate algebraic extension, and *separable-algebraically maximal* if it has no proper immediate separable algebraic extension (Definition 2.6.1). We call $N$ *p.i.-maximal* if it has no proper immediate purely inseparable algebraic extension. The valuation of $N$ extends in exactly one way to each purely inseparable extension, by $\nu(a) = \nu(a^{p^e})/p^e$ for $a^{p^e} \in N$. So p.i.-maximality is a property of the valued field $N$ alone, and a valued isomorphism carries it over (Exercise 1). An algebraically maximal field is p.i.-maximal and separable-algebraically maximal.

The statements of Section 9.24. A *henselian good pair* for $N_2$, and the statements (TERM), (PURE), (HR-R), (SEP) and (SLE$_w$), are as in Definition 9.24.17. In Part B the word (SEP) means part 5 of that definition, and Remark 9.48.14 explains the second use of the name in Section 9.33. The class 1(b) of Proposition 9.24.34 consists of the fields $N_2L'$ with $L'$ finite over $N_1$ and $N_2L'/N_2$ immediate.

We use these results of other sections by number.

- Definition 2.6.1, Theorem 2.6.6, Lemma 2.6.11 ([ER2, Lemma 4.6]) and Example 2.6.14.
- Volume 3, Definition 3.4.9, Theorem 3.4.11 and Proposition 3.4.14.
- Lemma 3.57.1, Definitions 3.58.1 and 3.58.2, Lemma 3.58.4, Setting H and Definition 3.60.1 of Section 3.60, Lemmas 3.60.2, 3.60.3 and 3.60.5, Example 3.60.14, Remark 3.60.18, and Propositions 3.60.19 and 3.60.20.
- Lemmas 9.1.2 and 9.1.3, Lemma 9.2.2, Definition 9.5.51 and Remark 9.5.60, Lemmas 9.6.5 and 9.6.6, and Proposition 9.23.12.
- Lemmas 9.24.15 and 9.24.16, Definition 9.24.17, Propositions 9.24.18 and 9.24.23, Corollary 9.24.22, Proposition 9.24.28, Proposition 9.24.34 and Remark 9.24.35.
- Definition 9.32.1 and Theorem 9.32.19.
- The Setting of Section 9.33, Theorem 9.33.18, Lemma 9.33.20 and Example 9.33.38.
- The Setting of Section 9.37 with the facts (K4) and (H), Definition 9.37.1, Theorems 9.37.2, 9.37.5 and 9.37.7, and Exercise 3 of Section 9.37.
- Corollary 9.41.5 and Proposition 9.41.11.
- Theorem 9.44.2, Corollary 9.44.3, Theorem 9.44.6 and Theorem 9.44.16.

### Part A. Separability in the henselization

The henselization of a field is a separable algebraic extension. A field $B(z)$ with $z$ transcendental over $B$ keeps $B$ algebraically closed inside it. Together these two facts say that the henselization of $B(z)$ can only add separable elements over $B$. The completion can add inseparable ones, and the remark after the proposition shows this.

**Proposition 9.48.1 (algebraic elements of the henselization of $B(z)$).** Let $B$ be a field of characteristic $p$, let $z$ be transcendental over $B$, and let $F_B = B(z)$ carry a valuation. Let $\Omega$ be an algebraically closed field with a valuation that extends the valuation of $F_B$. Let $F_B^h$ and $h(B)$ be the henselizations of $F_B$ and $B$ inside $\Omega$, so $h(B) \subseteq F_B^h$.

1. Every element of $F_B^h$ that is algebraic over $B$ is separable over $B$.
2. Let $\eta \in F_B^h$ with $\eta^{p^e} \in h(B)$ for some $e \ge 0$. Then $\eta \in h(B)$.
3. For data of Target T5, the fields $A(E) = E^{ac} \cap N_2$ and $A(U) = U^{ac} \cap N_2$ are separable algebraic over $E$ and over $U$.
4. For data of Target T5, let $(s_1, s_2)$ be a pair of generators of $N_2$ with the first level $N'$, and let $b \in N' \setminus N'^p$. Then $b^{1/p} \notin N_2$, and $N_2(b^{1/p})/N_2$ is purely inseparable of degree $p$. In particular this holds for $b \in N_1 \setminus N_1^p$.

Status: a result of this project from the H8 research notes, checked by the referee report on them, after a repair of one step in the proof of part 1, which we apply. It is standard. It is the general form of Proposition 9.41.11, parts 1 and 4, with the same proof.

This statement is not in Lean.

*Proof.* (1) Let $b \in F_B^h$ be algebraic over $B$, and let $P$ be its minimal polynomial over $B$. Let $Q$ be a monic factor of $P$ in $F_B[X]$. Its coefficients are polynomials in some roots of $P$, so they are algebraic over $B$. The field $B$ is algebraically closed in the rational function field $B(z)$ (Exercise 5). So $Q \in B[X]$. Hence $P$ stays irreducible over $F_B$, and it is the minimal polynomial of $b$ over $F_B$. The henselization $F_B^h$ is a decomposition field inside a separable closure of $F_B$ (Volume 3, Definition 3.4.9). So $b$ is separable over $F_B$, and $P$ is separable. So $b$ is separable over $B$.

(2) The field $h(B)$ is algebraic over $B$, so $\eta$ is algebraic over $B$. By part 1, $\eta$ is separable over $B$, so it is separable over $h(B)$. Its minimal polynomial over $h(B)$ is separable, and it divides $X^{p^e} - \eta^{p^e} = (X - \eta)^{p^e}$. So it is $X - \eta$, and $\eta \in h(B)$.

(3) The field $F = k(x, t_1, t_2)$ has the transcendence degree $m + 2$ over $k$ (Lemma 9.1.2, part 3), so $x, t_1, t_2$ are algebraically independent over $k$. Take $B = E$ and $z = t_2$. Then $B(z) = F$, and its henselization in $\tilde\Omega$ is $N_2$. Part 1 gives the claim for $A(E)$. Take $B = U$ and $z = t_1$ for $A(U)$.

(4) The elements $x, s_1, s_2$ are algebraically independent. Take $B = k(x, s_1)$ and $z = s_2$. Then $B(z) = k(x, s_1, s_2)$, its henselization in $\tilde\Omega$ is $N_2$, and $h(B) = N'$. Put $\eta = b^{1/p}$. Then $\eta^p = b \in N'$, and $\eta \notin N'$, because $b \notin N'^p$. By part 2, $\eta \notin N_2$. So $b \notin N_2^p$, since $p$-th roots in $\tilde\Omega$ are unique. Hence $X^p - b = (X - \eta)^p$ has no factor of degree between $1$ and $p - 1$ over $N_2$: such a factor would be $(X - \eta)^j$, whose coefficient of $X^{j - 1}$ is $-j\eta$, and this lies in $N_2$ only if $\eta \in N_2$. So the degree is $p$. $\square$

The statement fails for the completion. In Example 3.60.14 the data are data of T5-R: inside $H$ every extension of a field that contains $K_0$ is immediate, and both distances are finite. Part 8 of that example gives $\varepsilon \in \hat N_2 \setminus N_2$ with $\varepsilon^2 \in N_2$. So the completion of $N_2$ contains a purely inseparable element over $N_2$ that is not in $N_2$. Hensel's lemma produces only simple roots, and $X^p - c$ has no simple root. This is why part 2 holds for the henselization.

Part 3 says that FIN at $E$ and at $U$ (Section 9.19) is a question about separable immediate extensions of $h(E)$ and $h(U)$. Such extensions do meet $F^h$. Over the one-class bases $B = K_0(Y)$ of Section 9.44, Theorem 9.44.6, part 3, gives $\theta \in A(B) \setminus h(B)$, where $A(B) = B^{ac} \cap F^h$. The element $\theta$ is built from the purely inseparable element $Z$ of Corollary 9.44.3, with $Z^p \in h(B)$ and $Z \notin h(B)$. By part 2, $Z$ itself does not lie in $F^h$. Proposition 9.41.11, part 4, proves this for the generalized Hahn data.

### Part B. Purely inseparable steps of $N_2$

Section 3.60 sorts the immediate purely inseparable steps of $N_2$ into dense steps, descended steps and the rest. Section 9.24 shows that a step with a coordinate in $N_2$ is the same as a descended step for a suitable pair of generators (Proposition 9.24.28). We now show what each kind of step says about the fields below it.

**Proposition 9.48.2 (a descended step needs a first level that is not p.i.-maximal).** Let the data be data of Target T5, let $(s_1, s_2)$ be a pair of generators of $N_2$, and let $N'$ be its first level.

1. Let $c \in N' \setminus N'^p$, and let $N_2(c^{1/p})/N_2$ be immediate. Then $N_2(c^{1/p})/N_2$ has degree $p$, and $N'(c^{1/p})/N'$ is a proper immediate purely inseparable extension of degree $p$. So $N'$ is not p.i.-maximal.
2. Let $F'$ be an immediate purely inseparable extension of $N_2$ of degree $p$ in the form (b) of Proposition 9.24.28, with $F' = N_2(b^{1/p})$ and $N_2 = h(k(x, b, s_2))$. Then $b \notin h(k(x, b))^p$, and $h(k(x, b))$ is not p.i.-maximal.
3. Let $N'$ be p.i.-maximal. Then no immediate purely inseparable step of $N_2$ is descended for $(s_1, s_2)$. More generally, for $c \in N' \setminus N'^p$ and each power $q \ge p$ of $p$, the extension $N_2(c^{1/q})/N_2$ is not immediate. In particular, if $N_1$ is p.i.-maximal, the class 1(b) of Proposition 9.24.34 contains no field $N_2(c^{1/q})$ with $c \in N_1 \setminus N_1^p$.
4. Let $N_1$ be p.i.-maximal, and let $N_1^{sep} \cap N_2 = N_1$, where $N_1^{sep}$ is the separable closure of $N_1$ in $\tilde\Omega$. This holds, for example, if $N_1$ is separable-algebraically maximal. Then the class 1(b) of Proposition 9.24.34 contains no proper purely inseparable extension of $N_2$.

Status: a result of this project from the H8 research notes, checked by the referee report on them, after a repair, which we apply. The notes claimed that for a p.i.-maximal $N_1$ the class 1(b) contains no purely inseparable step of $N_2$ at all. The report finds a gap in this claim. Parts 3 and 4 state what is proved: the steps with a generator in $N_1$ are excluded (part 3), and all purely inseparable steps are excluded under the extra hypothesis $N_1^{sep} \cap N_2 = N_1$ (part 4).

This statement is not in Lean.

*Proof.* (1) By Proposition 9.48.1, part 4, $N_2(c^{1/p})/N_2$ has degree $p$. Also $c^{1/p} \notin N'$, because $c \notin N'^p$, so $N'(c^{1/p})/N'$ is purely inseparable of degree $p$. The fields $N'$ and $N'(c^{1/p})$ contain $K_0$ and lie in the finite immediate extension $N_2(c^{1/p})$ of $N_2$. By the squeeze, $N'(c^{1/p})/N'$ is immediate.

(2) The pair $(b, s_2)$ is a pair of generators of $N_2$ with the first level $N_b = h(k(x, b))$, and $b \in N_b \subseteq N_2$. The extension $F'/N_2$ has degree $p$, so $b^{1/p} \notin N_2$, and hence $b^{1/p} \notin N_b$, that is $b \notin N_b^p$. Part 1 with $c = b$ gives the claim.

(3) Let $N_2(b^{1/p})$ be an immediate purely inseparable step that is descended for $(s_1, s_2)$, with $b \in N'$. Then $b \notin N'^p$, since otherwise $b^{1/p} \in N' \subseteq N_2$. Part 1 makes $N'$ not p.i.-maximal, which is false. For the second claim, $c^{1/p} = (c^{1/q})^{q/p}$ lies in $N_2(c^{1/q})$. If $N_2(c^{1/q})/N_2$ were immediate, then $N_2(c^{1/p})/N_2$ would be immediate by the squeeze, and part 1 would apply again. The last claim is the case $(s_1, s_2) = (t_1, t_2)$, $N' = N_1$, since the fields of class 1(b) are immediate over $N_2$.

(4) First let $N_1$ be separable-algebraically maximal. Each finite subextension of $(N_1^{sep} \cap N_2)/N_1$ is separable, and it is immediate by the squeeze. So it is $N_1$, and $N_1^{sep} \cap N_2 = N_1$. Now let $L'$ be finite over $N_1$ with $N_2L'/N_2$ immediate and purely inseparable. Let $L'_s$ be the separable closure of $N_1$ in $L'$. Each element of $L'_s$ is separable over $N_2$ and lies in the purely inseparable extension $N_2L'$ of $N_2$. So it lies in $N_2$. Hence $L'_s \subseteq N_1^{sep} \cap N_2 = N_1$, and $L'/N_1$ is purely inseparable. By the squeeze, $L'/N_1$ is immediate. Since $N_1$ is p.i.-maximal, $L' = N_1$, and $N_2L' = N_2$. $\square$

Part 4 needs its extra hypothesis. A field $L'$ of class 1(b) can be mixed over $N_1$: its separable part $L'_s$ can be a proper extension of $N_1$ inside $N_2$, and then $L'/L'_s$ can be purely inseparable. The p.i.-maximality of $N_1$ says nothing about $L'_s$. Such separable parts occur: Theorem 9.44.6 gives an element $\theta \in A(B) \setminus h(B)$ over a first level $h(B)$. Theorem 9.63.2 is such an example: there $N_1$ is p.i.-maximal, $N_1^{sep} \cap N_2 \ne N_1$, and class 1(b) contains a proper immediate purely inseparable extension of $N_2$. So the extra hypothesis of part 4 cannot be dropped.

The next corollary gives first levels that are p.i.-maximal. It uses Case B of Section 9.41, carried to $N_1$ by the canonical series of Section 9.37.

**Corollary 9.48.3 (Case B at the first level).** Let the data be data of Target T5 with $\lambda_1 < \infty$ and $\lambda_1 \in \Gamma$. Then $m \ge 2$. Let $m_1$ be a monomial of $K_0$ with $\nu(m_1) = \lambda_1$. Let $Y = y(t_1/m_1)$ be the canonical series of $t_1/m_1$ (Theorem 9.37.2, part 2), and write it as $Y = \sum_nc_nu^{-\delta_n}$. Then $Y$ is a series of the Setting of Section 9.33 with $\Gamma_0 = \Gamma$. Assume that $(\delta_n)$, after the normalization of Section 9.33, satisfies (H0) and (H2).

1. $N_1$ is p.i.-maximal.
2. No immediate purely inseparable step of $N_2$ is descended for $(t_1, t_2)$, and the class 1(b) of Proposition 9.24.34 contains no field $N_2(c^{1/q})$ with $c \in N_1 \setminus N_1^p$.
3. Assume also that the data come from Setting H of Section 3.60, so that $N_1 \subseteq H$. Then condition (S) of Definition 3.60.1, part 5, fails: $N_1 \cap H^p = N_1^p$.

Status: a result of this project from the H8 research notes, checked by the referee report on them, after a repair, which we apply: the conditions $\lambda_1 \in \Gamma$ and, in part 3, Setting H are hypotheses of the statement.

This statement is not in Lean.

*Proof.* Since $\lambda_1 < \infty$, $m \ge 2$ (the Setting of Section 9.24). The value $\lambda_1$ lies in $\Gamma$, so a monomial $m_1$ with $\nu(m_1) = \lambda_1$ exists. Since $m_1 \in K_0$, $\operatorname{dist}(t_1/m_1, K_0) = \lambda_1 - \nu(m_1) = 0$, and $t_1/m_1 \in N_2$ is transcendental over $K_0$. Theorem 9.37.2, part 2, gives $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to $0$, and a valued isomorphism $\sigma : K_0(t_1/m_1) \to K_0(Y)$ over $K_0$. Put $\delta_n = -e_n$. Then $\delta_n \in \Gamma$ decreases strictly to $0$. The group $\Gamma$ is free of rank $m \ge 2$ with the basis $|\nu(x_1)|, \dots, |\nu(x_m)|$ of positive elements, and the monomial embedding maps $K_0$ onto $k(u^{|\nu(x_1)|}, \dots, u^{|\nu(x_m)|})$. So $Y$ is a series of the Setting of Section 9.33 with $\Gamma_0 = \Gamma$. The normalization of Section 9.33 changes $Y$ by an element of $K_0$, so it does not change $B = K_0(Y)$ or $L = h(B)$.

(1) We have $K_0(t_1/m_1) = E$. The field $\mathbb{M}_\Gamma$ is henselian, so by the fact (H) of the Setting of Section 9.37, $\sigma$ extends to a valued embedding $\sigma$ of $N_1 = h(E)$ into $\mathbb{M}_\Gamma$. The image $\sigma(N_1)$ is henselian and contains $B$, so it contains $L$. The field $\sigma^{-1}(L) \subseteq N_1$ is henselian and contains $E$, so it contains $N_1$. Hence $\sigma(N_1) = L$, and $\sigma$ is a valued isomorphism from $N_1$ onto $L$. The group $\Delta = \Gamma_0$ is admissible, and $L_{\Gamma_0} = L$. By Corollary 9.41.5, part 1, $L$ has no proper immediate purely inseparable algebraic extension. By Exercise 1 the same holds for $N_1$.

(2) This is Proposition 9.48.2, part 3, for the pair $(t_1, t_2)$.

(3) Let $y \in (N_1 \cap H^p) \setminus N_1^p$. By Lemma 3.60.5, part 3, with $N = N_1$, the field $N_1(y^{1/p})$ is an immediate step. It is a proper purely inseparable extension of degree $p$, since $y \notin N_1^p$. This contradicts part 1. $\square$

The corollary needs both $\lambda_1 \in \Gamma$ and the hypotheses (H0) and (H2) on the exponents of the canonical series. For $\lambda_1 \notin \Gamma$ the series $y(t_1)$ has exponents that increase to a value outside $\Gamma$, and Section 9.33 does not apply in this form.

Now let the step not be dense. Then Theorem 9.44.2 turns it into a separable defect of $N_2$. That theorem is stated inside $\mathbb{M}$, and we need it inside $\tilde\Omega$. Its proof uses only computations of values in an algebraically closed valued field that contains $L$ and $\eta$, together with Lemma 9.33.20 and Exercise 3 of Section 9.37. Both hold for every valued field. So Theorem 9.44.2 holds verbatim with $\tilde\Omega$ in place of $\mathbb{M}$, for every henselian $L \subseteq \tilde\Omega$.

**Proposition 9.48.4 (a step that is not dense forces a separable defect).** Let the data be data of Target T5, and let $N_2(\eta)$ be an immediate purely inseparable step of $N_2$ that is not dense. Put $D = \operatorname{dist}(\eta, N_2) < \infty$.

1. $D$ is not attained.
2. Let $t \in N_2^\times$ satisfy $(p - 1)\nu(t) \le \nu(\eta) - pD$, the condition (44.2), and let $\theta = t\eta + \theta_1$ with $\theta_1 \in \tilde\Omega$ a root of $X^p - X - t\eta$. Then $N_2(\theta)/N_2$ is an immediate Artin-Schreier extension of degree $p$, with $\varphi(\theta) = t^p\eta^p \in N_2$, and $\operatorname{dist}(\theta, N_2) = \nu(t) + D$ is finite and not attained. Monomials $t$ of $K_0$ with (44.2) exist.
3. There is a monomial $t$ of $K_0$ with (44.2) and $\nu(t) \notin -\nu(\eta) + p\Gamma$. For such a $t$, the extension $N_2(\eta, \theta)/N_2(\eta)$ is ramified of degree $p$, and no immediate extension of $N_2$ contains both $\eta$ and $\theta$.
4. $N_2$ is not separable-algebraically maximal. Equivalently: if $N_2$ is separable-algebraically maximal, then every immediate purely inseparable step of $N_2$ is dense.

Status: a result of this project from the H8 research notes, checked by the referee report on them, after a repair, which we apply: the statement cites Theorem 9.44.2, the sentence before it explains why that theorem holds in $\tilde\Omega$, and the last claim of part 3 is made for $t$ as in part 3.

This statement is not in Lean.

*Proof.* (1) The extension $N_2(\eta)/N_2$ has prime degree $p$ and is immediate. By Lemma 9.33.20, $\nu(\eta - N_2)$ has no largest element. So $D$ is not attained.

(2) The field $N_2$ is henselian, $\eta^p \in N_2$, and $D$ is finite and not attained. Theorem 9.44.2, parts 2 to 4, in $\tilde\Omega$, with $L = N_2$, gives the claims. The value group $\nu(N_2^\times) = \Gamma$ is the value group of the monomials of $K_0$, and it is not bounded below. So a monomial $t$ with (44.2) exists.

(3) The step is immediate, so $\nu(\eta) \in \Gamma$. The group $\Gamma/p\Gamma$ has $p^m \ge p$ elements, so there is a class $C$ of $p\Gamma$ in $\Gamma$ other than $-\nu(\eta) + p\Gamma$. Let $g \in C$. The elements $g - np|\nu(x_1)|$ with $n \ge 0$ lie in $C$ and are not bounded below. So some monomial $t$ has $\nu(t) \in C$ and (44.2). Then $w = \nu(t) + \nu(\eta) \notin p\Gamma = p\nu(N_2^\times)$. Theorem 9.44.2, part 5, shows that $N_2(\eta, \theta)/N_2(\eta)$ is ramified of degree $p$: the element $\theta_1 = \theta - t\eta \in N_2(\eta, \theta)$ has the value $w/p \notin \Gamma$. Let $M$ be an immediate extension of $N_2$ that contains $\eta$ and $\theta$. Then $\theta_1 \in M$, so $w/p$ lies in the value group of $M$, which is $\Gamma$. This is false.

(4) Part 2 gives a proper immediate separable algebraic extension $N_2(\theta)$ of $N_2$. $\square$

The proposition is the form of Corollary 9.44.3 at the second level. It does not say that the step $N_2(\eta)$ is henselian rational. It says that a step of this kind never comes alone: $N_2$ then also has a defect that (SEP) of Definition 9.24.17 must treat.

**Remark 9.48.5 (the inseparable obstruction of Theorem 9.32.19 needs a first level that is not p.i.-maximal).** Theorem 9.32.19 assumes a frame $(B, L, W)$, an element $u \in B$, and $\vartheta = u^{1/p}$ with $\delta = \operatorname{dist}(\vartheta, B)$ finite and not attained. Then $\vartheta \notin B$, because the distance is finite. So $B(\vartheta)/B$ is purely inseparable of degree $p$, and it is immediate by Lemma 9.33.20. So $B$ is not p.i.-maximal. Hence, if $B$ is p.i.-maximal, the hypothesis of Theorem 9.32.19 never holds. This applies when $B$ is algebraically maximal. It applies also to the frames with $B = N_1$ (the field $B_{t_1}$ of Definition 9.32.1, part 4) under the hypotheses of Corollary 9.48.3.

Status: a result of this project from the H8 research notes, checked by the referee report on them, which asks that it be stated with this proof.

This statement is not in Lean.

The dense steps behave in the opposite way. They live in the completion of $N_2$, and Proposition 9.48.1 shows that they never come from the henselization. The next proposition gives two necessary conditions for them. Part 1 is the general form of Lemma 3.60.3, part 5. Definition 3.60.1, part 2, defines the separability of $\hat N/N$ only for $N \subseteq H$, so we state the notion for any valued field.

Let $N$ be a valued field of characteristic $p$ with completion $\hat N$, and let $\Omega$ be an algebraically closed field that contains $\hat N$. We say that $\hat N/N$ is *separable* if $\hat N$ and $N^{1/p}$ are linearly disjoint over $N$ inside $\Omega$: each family of elements of $N^{1/p}$ that is linearly independent over $N$ stays linearly independent over $\hat N$. For $N \subseteq H$ this is Definition 3.60.1, part 2. Let $b = (b_1, \dots, b_n)$ be a $p$-basis of $N$ (Definition 3.60.1, part 1). For each $i$ there is a derivation $\partial_{b_i}$ of $N$ with $\partial_{b_i}(b_j) = 1$ for $j = i$ and $0$ for $j \ne i$, and $\partial_{b_i}(N^p) = 0$ (Exercise 2, and [Mat, Section 26]). We call these derivations the *derivations of the $p$-basis*.

**Proposition 9.48.6 (dense purely inseparable steps).** Let $N$ be a valued field of characteristic $p$ with a finite $p$-basis $b = (b_1, \dots, b_n)$, and let $\eta \in \hat N \setminus N$ with $\eta^p \in N$.

1. $\hat N/N$ is not separable.
2. Some derivation $\partial_{b_i}$ of the $p$-basis is not continuous on $N$.
3. Let the data be data of Target T5. Then $\hat N_2 = \hat F$. The dense immediate purely inseparable steps of $N_2$ are the fields $N_2(\eta)$ with $\eta \in \hat N_2 \setminus N_2$ and $\eta^p \in N_2$. We have $\operatorname{pdeg}(\hat N_2) \le m + 2$, with equality if and only if $\hat N_2/N_2$ is separable. So if $N_2$ has a dense immediate purely inseparable step, then $\operatorname{pdeg}(\hat N_2) \le m + 1$, and one of the derivations $\partial_{x_1}, \dots, \partial_{x_m}, \partial_{t_1}, \partial_{t_2}$ of the $p$-basis $(x, t_1, t_2)$ of $N_2$ is not continuous.

In Setting H, part 3 is Propositions 3.60.19 and 3.60.20, part 4, with Lemma 3.60.3, parts 4 and 5.

Status: a result of this project from the H8 research notes, checked by the referee report on them, after two repairs, which we apply: the separability of $\hat N/N$ is defined for every valued field, and part 3 is proved for the data of Target T5 by the argument for rank one that the report gives. The proof of part 2 is the shorter one that the report gives.

This statement is not in Lean.

*Proof.* (1) The elements $1$ and $\eta$ lie in $N^{1/p}$, and they are linearly independent over $N$, since $\eta \notin N$. Over $\hat N$ they are dependent: $\eta \cdot 1 + (-1) \cdot \eta = 0$ with $\eta, -1 \in \hat N$. So $\hat N$ and $N^{1/p}$ are not linearly disjoint over $N$.

(2) Assume that every $\partial_{b_i}$ is continuous. Put $c = \eta^p \in N$, and take $y_r \in N$ with $y_r \to \eta$. Then $\nu(y_r^p - c) = p\nu(y_r - \eta)$, so $y_r^p \to c$ inside $N$. Each $\partial_{b_i}$ vanishes on $N^p$, so $\partial_{b_i}(y_r^p) = 0$, and continuity gives $\partial_{b_i}(c) = 0$ for all $i$. Write $A_p = \{0, \dots, p - 1\}^n$, and write $c = \sum_{e \in A_p}a_e^pb^e$ with $a_e \in N$. This is possible because $b$ is a $p$-basis. Then
$$\partial_{b_i}(c) = \sum_{e \in A_p, \, e_i \ge 1}e_ia_e^pb^{e - \epsilon_i},$$
where $\epsilon_i$ is the $i$-th unit vector. The monomials $b^{e - \epsilon_i}$ with $e_i \ge 1$ are distinct monomials with exponents in $A_p$, so they are linearly independent over $N^p$. For $1 \le e_i \le p - 1$ the integer $e_i$ is not $0$ in $\mathbb{F}_p$. So $a_e = 0$ whenever $e_i \ge 1$. This holds for each $i$, so $c = a_0^p$. Then $\eta^p = a_0^p$, and $\eta = a_0 \in N$, because the Frobenius map of $\tilde\Omega$ is injective. This is false.

(3) The field $N_2$ lies in $\hat F$, since a henselization of rank one lies in the completion (Lemma 3.57.1, part 1, as the Setting of Section 9.37 recalls). So $\hat N_2 = \hat F \subseteq \tilde\Omega$. Let $N_2(\eta)$ be an immediate purely inseparable step. If it is dense, then a sequence in $N_2$ converges to $\eta$, and it is a Cauchy sequence. Its limit in the complete field $\hat F$ is $\eta$, since limits in $\tilde\Omega$ are unique. So $\eta \in \hat N_2 \setminus N_2$. Conversely, an element $\eta \in \hat N_2 \setminus N_2$ with $\eta^p \in N_2$ has distance $\infty$ to $N_2$, and $N_2(\eta)$ lies in the immediate extension $\hat N_2$ of $N_2$, so $N_2(\eta)$ is a dense immediate step.

The triple $(x, t_1, t_2)$ is a $p$-basis of $N_2$ (Lemma 9.6.6, part 3). Let $\mathcal B$ be the set of the $p^{m + 2}$ monomials $x^at_1^{a'}t_2^{a''}$ with exponents between $0$ and $p - 1$. The value group $\Gamma$ lies in $\mathbb{R}$, so $\hat N_2$ is a complete field of rank one. The field $\hat N_2^p$ is complete too: if $(a_r^p)$ is a Cauchy sequence, then $\nu(a_r - a_s) = \nu(a_r^p - a_s^p)/p$, so $(a_r)$ is a Cauchy sequence with a limit $a$, and $a_r^p \to a^p$. Let $V$ be the $\hat N_2^p$-span of $\mathcal B$. On a finite dimensional vector space over a complete field of rank one all norms are equivalent [Kuh-book], so $V$ is complete, and hence closed in $\hat N_2$. This is the argument of the proof of Lemma 3.60.2, part 3. The space $V$ contains $N_2 = N_2^p[x, t_1, t_2]$, which is dense in $\hat N_2$. So $V = \hat N_2$, and $[\hat N_2 : \hat N_2^p] \le p^{m + 2}$.

Equality holds if and only if $\mathcal B$ is linearly independent over $\hat N_2^p$. The Frobenius map is an injective ring homomorphism of $\tilde\Omega$, so this holds if and only if the set $\mathcal B^{1/p}$ of the $p$-th roots of the elements of $\mathcal B$ is linearly independent over $\hat N_2$. The set $\mathcal B^{1/p}$ is a basis of $N_2^{1/p}$ over $N_2$, since $\mathcal B$ is a basis of $N_2$ over $N_2^p$. Linear disjointness may be tested on one basis. So equality holds if and only if $\hat N_2/N_2$ is separable. The last claim now follows from parts 1 and 2 with $N = N_2$. $\square$

Part 3 is a case of Proposition 9.72.2, part 1, applied to the top $N_2(\eta)$, whose $p$-degree is $p^{m+2}$ by Lemma 9.8.18. That proof needs no henselization and no $p$-basis of a fixed form.

**Example 9.48.7 (a dense step and a discontinuous derivation).** Take the data of Example 3.60.14, with $p = 2$ and $m = 2$. They are data of T5-R, as we saw after Proposition 9.48.1. Part 8 of that example gives $\varepsilon \in \hat N_2 \setminus N_2$ with
$$\varepsilon^2 = t_2^2 + t_1 + x_1 \in N_2.$$
So $N_2(\varepsilon)$ is a dense immediate purely inseparable step, and Proposition 9.48.6 applies. The derivation $\partial_{t_1}$ of the $p$-basis $(x_1, x_2, t_1, t_2)$ has $\partial_{t_1}(\varepsilon^2) = 1$. But $\varepsilon^2$ is a limit of squares of elements of $N_2$, on which $\partial_{t_1}$ vanishes. So $\partial_{t_1}$ is not continuous. Also $\operatorname{pdeg}(\hat N_2) = 3 = m + 1$ (Remark 3.60.18), as part 3 requires.

Status: a result of this project from the H8 research notes, checked by the referee report on them. It is a test of Proposition 9.48.6 on an example of Section 3.60.

This statement is not in Lean.

### Part C. The termination of the algebraic type

(TERM) asks for a henselian good pair: a pair of generators $(t'_1, t'_2)$ of $N_2$ whose second coordinate is good over the first level. A second coordinate fails to be good only through an algebraic approximation type. Kaplansky's theory turns such a type into a proper immediate algebraic extension of the first level. So a first level without such extensions makes every second coordinate good.

**Proposition 9.48.8 (a maximal first level gives a henselian good pair).** Let the data be data of Target T5, and let $(s_1, s_2)$ be a pair of generators of $N_2$ with the first level $N'$. Let $s \in N_2$ be transcendental over $N'$.

- (a) If $N'$ is algebraically maximal, then $s$ is good over $N'$ and over $k(x, s_1)$.
- (b) Relative to Lemma 2.6.11: if $N'$ is separable-algebraically maximal, then $s$ is good over $N'$ and over $k(x, s_1)$.

In both cases $s_2$ is transcendental over $N'$, and $(s_1, s_2)$ is a henselian good pair for $N_2$.

Status: a result of this project from the H8 research notes, checked by the referee report on them. Part (a) uses no outside input. Part (b) is relative to Lemma 2.6.11, that is [ER2, Lemma 4.6].

This statement is not in Lean.

*Proof.* The field $N_2$ has transcendence degree $m + 2$ over $k$ (Lemma 9.1.2, part 3), and $N'$ is algebraic over $k(x, s_1)$, of transcendence degree $m + 1$. The field $N'(s)$ lies in $N_2$ and contains $K_0$, so by the squeeze $N'(s)/N'$ is immediate. If $\operatorname{dist}(s, N') = \infty$, then $s$ is dense over $N'$, and so good. Let $D = \operatorname{dist}(s, N') < \infty$.

(a) By Lemma 9.2.2, part 1, $\nu(s - N')$ has no largest element. So there are $c_r \in N'$ with $\nu(s - c_r)$ increasing strictly to $D$. The sequence $(c_r)$ is a pCs in $N'$ with the limit $s$ (Definition 3.58.1). It has no limit in $N'$: a limit $c \in N'$ would have $\nu(s - c) \ge \min(\nu(s - c_r), \nu(c_r - c)) = \nu(s - c_r)$ for large $r$, so $\nu(s - c) \ge D$, but no element of $\nu(s - N')$ reaches $D$. If $(c_r)$ were of algebraic type, the fact (K4) of the Setting of Section 9.37 [Kap42, Theorem 3] would give a proper immediate algebraic extension of $N'$. So $(c_r)$ is of transcendental type, and by Lemma 3.58.4, part 1, $s$ has the transcendental approximation type over $N'$. So $s$ is good over $N'$.

(b) The extension $N'(s)/N'$ is immediate and transcendental, and $N'$ is separable-algebraically maximal. Lemma 2.6.11 says that the approximation type of $s$ over $N'$ is transcendental. So $s$ is good over $N'$.

In both cases Lemma 9.24.15, with $B = k(x, s_1)$ and $h(B) = N'$, shows that $s$ is good over $k(x, s_1)$ too. The element $s_2$ is transcendental over $k(x, s_1)$, so it is transcendental over the algebraic extension $N'$ of $k(x, s_1)$. With $s = s_2$, the pair $(s_1, s_2)$ satisfies Definition 9.24.17, part 1. $\square$

The proposition says nothing about the elements $s \in N_2$ that are algebraic over $N'$. They give immediate algebraic extensions of $N'$, and a separable-algebraically maximal $N'$ can still have purely inseparable ones. We use the proposition only for transcendental $s$.

The proposition applies to the pair $(t_1, t_2)$ too. If $\lambda_1 < \infty$ and $F$ lies in cell 3 or in cell 4, then $t_2$ has the algebraic type over $N_1$ (Proposition 9.24.18, part 1), so it is not good over $N_1$. So $N_1$ is not algebraically maximal, and, relative to Lemma 2.6.11, not separable-algebraically maximal. On cell 4 the first claim is also part 3 of Proposition 9.23.12 with $(B, z) = (E, t_2)$. So a first level as in Proposition 9.48.8 on cells 3 and 4 must come from a pair of generators other than $(t_1, t_2)$. Section 9.82 applies part (a) to the pair $(V, t_2)$ with the first level $A(E)$ (Remark 9.82.8). In Setting NB of Section 9.81, Theorem 9.82.1 gives the exact form of (TERM).

**Proposition 9.48.9 (a reduction of the termination).** Let the data be data of T5-R, and let $(s_1, s_2)$ be a pair of generators of $N_2$ whose first level $N'$ is algebraically maximal, or, relative to Lemma 2.6.11, separable-algebraically maximal.

1. One of $t_1, t_2$, call it $t$, is transcendental over $N'$. Put $N'' = h(k(x, s_1, t))$. Then $N_2 = N''F(s_1)$, and $N_2/N''$ is finite and immediate. The element $t$ is good over $N'$.
2. Assume also that $N_2 = h(N'(s))$ for some $s \in N_2$. Then $(s_1, s)$ is a henselian good pair for $N_2$, and (TERM) holds for $F$.

Status: a result of this project from the H8 research notes, checked by the referee report on them. It is relative to Lemma 2.6.11 when $N'$ is only separable-algebraically maximal.

This statement is not in Lean.

*Proof.* (1) The field $N_2$ has transcendence degree $1$ over $N'$. If $t_1$ and $t_2$ were both algebraic over $N'$, then $F$, and hence $N_2$, would be algebraic over $N'$. So some $t \in \{t_1, t_2\}$ is transcendental over $N'$, and $x, s_1, t$ are algebraically independent. The field $F(s_1) = k(x, s_1, t_1, t_2)$ is finitely generated over $k$, of transcendence degree $m + 2$, and it contains $k(x, s_1, t)$. So it is finite over $k(x, s_1, t)$. The element $s_1 \in N_2$ is algebraic over $F$, so the fact (HA) gives $h(F(s_1)) = N_2(s_1) = N_2$. By Volume 3, Proposition 3.4.14, part 1, the henselization of the finite extension $F(s_1)$ of $k(x, s_1, t)$ is $N''F(s_1)$. So $N_2 = N''F(s_1)$, and $N_2/N''$ is finite. It is immediate by the squeeze. Proposition 9.48.8 shows that $t$ is good over $N'$.

(2) The field $N_2$ has transcendence degree $1$ over $N'$ and is algebraic over $N'(s)$, so $s$ is transcendental over $N'$, hence over $k(x, s_1)$. The field $h(k(x, s_1, s))$ is henselian and contains $N' = h(k(x, s_1))$ and $s$. So it contains $h(N'(s)) = N_2$, and it lies in $N_2$. So $N_2 = h(k(x, s_1, s))$. By Proposition 9.48.8, $s$ is good over $k(x, s_1)$. So $(s_1, s)$ is a henselian good pair, and the conclusion of (TERM) holds for $F$. $\square$

The next corollary finds algebraically maximal first levels through Case B of Section 9.41. Here (SEP) means the condition of Section 9.33 on the sequence $(\delta_n)$, not the statement of Definition 9.24.17 (Remark 9.48.14).

**Corollary 9.48.10 (a Hahn criterion for the termination).** Let the data be data of T5-R, and let $(s_1, s_2)$ be a pair of generators of $N_2$ with $\lambda = \operatorname{dist}(s_1, K_0) < \infty$ and $\lambda \in \Gamma$. Let $m'$ be a monomial of $K_0$ with $\nu(m') = \lambda$, and let $Y = y(s_1/m') = \sum_nc_nu^{-\delta_n}$ be the canonical series of $s_1/m'$. Assume that $(\delta_n)$, normalized as in Section 9.33, satisfies (H1'), (H2) and the condition (SEP) of Section 9.33. Then the first level $N' = h(k(x, s_1))$ is algebraically maximal, and $(s_1, s_2)$ is a henselian good pair for $N_2$. In particular (TERM) holds for $F$.

Status: a result of this project from the H8 research notes, checked by the referee report on them, after a wording repair, which we apply: the series lies in the Setting of Section 9.33 because $\lambda \in \Gamma$, and only its normalization is assumed. The corollary uses no outside input. On the known data it gives nothing new, by Corollary 9.41.5, part 5.

This statement is not in Lean.

*Proof.* As in the proof of Corollary 9.48.3, with $s_1$ in place of $t_1$ and $m'$ in place of $m_1$, Theorem 9.37.2, part 2, gives a series of the Setting of Section 9.33 with $\Gamma_0 = \Gamma$, and a valued isomorphism from $N'$ onto $L = h(K_0(Y))$ over $K_0$. By Corollary 9.41.5, part 3, $L$ is algebraically maximal. A valued isomorphism of henselian fields extends to a valued isomorphism of their algebraic closures, because the valuation of a henselian field extends uniquely to its algebraic closure. So $N'$ is algebraically maximal. Proposition 9.48.8, part (a), gives the rest. $\square$

**Example 9.48.11 (E5, and the fields of (O2)).**

1. Let $Y$ be the series E5 of Example 9.33.38: $p = 3$ and $\delta_n = (7 - 4\sqrt3)^n$. By Corollary 9.41.5, part 3, $(\delta_n)$ satisfies (H1'), (H2) and (SEP) of Section 9.33, and $L = h(K_0(Y))$ is algebraically maximal. Let $(Y, z)$ be any generalized Hahn datum with this $Y$ (Definition 9.37.1), and take $\tilde\Omega$ inside $\mathbb{M}_\Gamma$. By Theorem 9.37.5, parts 1, 2 and 4, the flat field $F^\flat$ is a field of data of T5-R, and $(F^\flat)^h = F^h$. So $(Y, z)$ is a pair of generators of $(F^\flat)^h$. By Theorem 9.37.2, part 3, $\operatorname{dist}(Y, K_0) = 0 \in \Gamma$, and the canonical series of $Y$ is $Y$ itself. Corollary 9.48.10 with $m' = 1$ shows that $(Y, z)$ is a henselian good pair for $(F^\flat)^h$. This agrees with Corollary 9.41.5, part 5, which puts $F^\flat$ in cell 3.
2. The one-class bases of Section 9.44 give no first level of this kind: $h(B)$ is not separable-algebraically maximal there (Corollary 9.44.3).
3. Let $F$ lie in (O2) with $\lambda_1 \in \Gamma$. Then $F$ lies in cell 4, so $N_1$ is not algebraically maximal, by the remark after Proposition 9.48.8. By Corollary 9.48.10 with $(s_1, s_2) = (t_1, t_2)$, the canonical series of $t_1/m_1$ with $\nu(m_1) = \lambda_1$ fails one of (H1'), (H2) and (SEP) of Section 9.33. More generally, a pair of generators as in Corollary 9.48.10 would be a henselian good pair, and no field of (O2) has a henselian good pair (Corollary 9.60.7, part 3). In fact, on (O2) no pair of generators has an algebraically maximal first level, or, relative to Lemma 2.6.11, a separable-algebraically maximal one: such a pair would be a henselian good pair by Proposition 9.48.8, and Corollary 9.60.7, part 3, excludes it. So on (O2) no pair of generators satisfies the hypotheses of Proposition 9.48.8, of Proposition 9.48.9, or of Corollary 9.48.10. Corollary 9.63.10 shows more: such a first coordinate lies in no pair of generators at all. Every field of (O2) is of generalized Hahn type up to a valued isomorphism (Theorem 9.37.7, part 1), and Corollary 9.41.5, part 5, excludes from (O2) the generalized Hahn data whose series satisfies these three conditions. The two arguments agree.

Status: a result of this project from the H8 research notes, checked by the referee report on them, with the citation of Corollary 9.44.3 in part 2 that the report asks for. Example 9.76.5 treats the finite, separable, immediate extensions of $N_2$ for the data of part 1.

This statement is not in Lean.

Proposition 9.48.9 and Proposition 9.24.18, part 3, lead to the following question. A positive answer would prove (TERM).

**Question 9.48.12 (a sufficient target for the termination).** Let the data be data of T5-R in cell 4. Is there a pair of generators $(s_1, s_2)$ of $N_2$ with the first level $N'$ such that

- (i) $N'$ is separable-algebraically maximal, and
- (ii) $N_2 = h(N'(s))$ for some $s \in N_2$?

Status: open. It is a target from the H8 research notes, and the referee report on them accepts it as a sufficient target. A positive answer for all data of T5-R in cell 4 gives (TERM), relative to Lemma 2.6.11, by Proposition 9.48.9, part 2, and Proposition 9.24.18, part 3. The report rates part (ii) at least as hard as the cell 2 case of (SEP) of Definition 9.24.17 for the data $(x, s_1, \cdot)$. Relative to Lemma 2.6.11, the answer is negative for each field of (O2), and a positive answer for all data of cell 4 forces (O2) to be empty (Corollary 9.60.7). Relative to Lemma 2.6.11, the answer is also negative at the field $F_{ex}$ of Section 9.71, which lies in cell 4 and has no henselian good pair (Proposition 9.79.13, part 6). So the question is no route to (TERM) on all data with $\tau = 1$, and (TERM) is false there (Corollary 9.79.5). Theorem 9.81.13, part 3, removes Lemma 2.6.11 from the negative answer at $F_{ex}$: no first coordinate of $F_{ex}$ satisfies (i), because FIN fails at $E$.

This statement is not in Lean.

Section 9.59 removes Lemma 2.6.11 from Proposition 9.48.8, part (b), Proposition 9.48.9 and the sufficiency in this question for first levels with a finite distance, in particular when $\tau = 2$, so the negative answer on (O2) holds without Lemma 2.6.11 (Corollary 9.59.5 and Remark 9.59.7).

Three points limit the question.

- It is not known to be necessary. Definition 9.24.17 asks only that the second coordinate be good over the first level, not that the first level be separable-algebraically maximal. First levels that are not separable-algebraically maximal occur naturally (Corollary 9.44.3). So (TERM) could hold for a datum for which no $s_1$ satisfies (i). No such datum is known, and none is excluded.
- Part (i) needs a new first coordinate. On cells 3 and 4 the pair $(t_1, t_2)$ fails (i), relative to Lemma 2.6.11, by the remark after Proposition 9.48.8. On (O2), a pair with (i) and (ii) would be a henselian good pair, and no such pair exists (Corollary 9.60.7, part 3). So, relative to Lemma 2.6.11, the question has a negative answer for each field of (O2), and a positive answer for all data of cell 4 forces (O2) to be empty. In fact, on (O2), part (i) alone already fails for every pair of generators, relative to Lemma 2.6.11, by Proposition 9.48.8 and Corollary 9.60.7, part 3 (Corollary 9.63.10). So a positive answer is at least as strong as T5-R on the part of cell 4 with $\tau = 2$. Corollary 9.48.10 gives a sufficient condition for (i), but no datum of cell 4 is known, so (i) cannot be tested.
- Part (ii) asks whether the immediate function field $N_2 \cap N'(s)^{ac}$ is henselian rational over $N'$ in a strong form. The field $N'$ is henselian with the value group $\Gamma \ne p\Gamma$, and it is not perfect. The argument of Example 2.6.14, part 2, with $N'$ in place of $K$ shows that $N'$ is not separably tame: a root of $X^p - X - x_1^{-1}$, or of $X^p - X - x_1$ if $\nu(x_1) < 0$, has a value outside $\Gamma$. So Theorem 2.6.6 does not apply. No theorem of the handbook gives (ii).

### Part D. Where (PURE) is used, and two statements named (SEP)

**Remark 9.48.13 ((PURE) is used only for $\tau = 1$).** Proposition 9.24.34, part 3, shows: if $\tau(F) = 2$, and (TERM) and (SEP) of Definition 9.24.17 hold for all data of T5-R with $\tau = 2$, then (HR-R) holds for $F$, and (PURE) is not used. Remark 9.24.35 explains why the argument does not cover $\tau = 1$: its changes of data can reach data with an infinite distance. So (PURE) is *used only for $\tau = 1$* in the proof tree of Target T5-HR. Nothing proves that (PURE) is *needed* for $\tau = 1$. Proposition 9.48.4 even points the other way: a step of (PURE) that is not dense comes with a separable immediate step of $N_2$, which (SEP) must treat anyway.

For Lean this has one consequence. A variant of `Singularity.T5Assembly.HenselianSkeleton` for $\tau = 2$ that drops (PURE) must assume (TERM) and (SEP) for the whole class of data of T5-R with $\tau = 2$, not only for $F$. The proof of Proposition 9.24.34, part 3, applies (TERM) and (SEP) to the new data of Propositions 9.24.31 and 9.24.23, and Lemma 9.24.16 keeps these data in the class. The Lean data do not record $\tau$ (Remark 9.24.35), so such a variant needs a Lean form of $\tau$ or of the hypothesis of Lemma 9.24.16.

Status: a remark of this project from the H8 research notes, checked by the referee report on them, after a wording repair, which we apply: the notes said "needed only for $\tau = 1$", and the report replaces this by "used only for $\tau = 1$". The mathematics is Proposition 9.24.34, part 3, and Remark 9.24.35.

This statement is not in Lean.

**Remark 9.48.14 (two statements named (SEP)).** The name (SEP) has two meanings in this chapter.

- (SEP) of Definition 9.24.17, part 5, is the separable statement on cell 2 of Target T5-HR. It is open. Proposition 9.24.34, part 3, and Remark 9.48.13 use it. Section 9.76 reduces it to Question 9.59.26 and the statement (S1) of that section.
- (SEP) of the Setting of Section 9.33 is a condition on the additive relations of the exponent sequence $(\delta_n)$. Lemma 9.33.5 proves it for the Pisot and Salem units. Theorem 9.33.18, Corollary 9.41.5, part 3, Theorem 9.44.16 and Corollary 9.48.10 use it.

The two meet in this section: Corollary 9.48.10 uses the second to approach (TERM), which Proposition 9.24.34, part 3, pairs with the first. We do not rename either, since many sections use both names. Where the meaning is not clear from the context, we write "(SEP) of Definition 9.24.17" or "(SEP) of Section 9.33". The name (TERM) has the same problem: Definition 9.5.51, part 5, has a statement (TERM) on the exchanges of Section 9.5, which Remark 9.5.60, part 3, discusses, and it is not the (TERM) of Definition 9.24.17.

Status: a remark of this project. The H8 research notes found the clash, and the referee report on them confirms it.

This statement is not in Lean.

### What stays open

1. (TERM) on cell 4. Question 9.48.12 is a sufficient target, and its part (ii) is open.
2. (PURE) for the immediate purely inseparable steps of $N_2$ that are neither dense nor descended for any pair of generators. By Proposition 9.48.4 such a step comes with a separable defect of $N_2$, but this does not make the step henselian rational.
3. (PURE) for the dense steps with $\lambda_2 < \infty$, as in Example 9.48.7.
4. Whether the class 1(b) of Proposition 9.24.34 can contain a proper purely inseparable extension of $N_2$ when $N_1$ is p.i.-maximal (Proposition 9.48.2, part 4, and the text after it). Theorem 9.63.2 answers this: it can, when $N_1^{sep} \cap N_2 \ne N_1$.
5. (SEP) of Definition 9.24.17, and the cells with an infinite distance that the case $\tau = 1$ needs (Remark 9.24.35).
6. A proof of the separable case of Proposition 9.48.8 inside the handbook, without Lemma 2.6.11.

### Exercises

1. Let $\sigma : N \to N^*$ be a valued isomorphism of valued fields of characteristic $p$. Show that $\sigma$ extends to an isomorphism of the perfect hulls that is valued, and that $N$ is p.i.-maximal if and only if $N^*$ is. *Hint:* put $\sigma(a) = \sigma(a^{p^e})^{1/p^e}$ for $a^{p^e} \in N$, and use $\nu(a) = \nu(a^{p^e})/p^e$ on both sides.
2. Let $N$ be a field of characteristic $p$ with a finite $p$-basis $b_1, \dots, b_n$. Construct the derivations $\partial_{b_i}$ of the text. *Hint:* $N \cong N^p[X_1, \dots, X_n]/(X_1^p - b_1^p, \dots, X_n^p - b_n^p)$, and $\partial/\partial X_i$ is an $N^p$-linear derivation of the polynomial ring that maps each $X_j^p - b_j^p$ to $0$.
3. In Example 9.48.7, check that $\partial_{t_1}(\varepsilon^2) = 1$, and find elements $y_r \in N_2$ with $y_r^2 \to \varepsilon^2$. *Hint:* take $y_r \in N_2$ with $y_r \to \varepsilon$, which exist since $\varepsilon \in \hat N_2$.
4. In Proposition 9.48.4, part 3, let $m = 1$ and $p = 2$. Show that a monomial $t$ with (44.2) and $\nu(t) \notin -\nu(\eta) + 2\Gamma$ exists. *Hint:* $\Gamma/2\Gamma$ has two classes, and $\nu(x_1)$ lies in the odd one.
5. Let $B$ be a field and $z$ transcendental over $B$. Show that every element of $B(z) \setminus B$ is transcendental over $B$. *Hint:* write $r = f/g$ with $f, g \in B[z]$ coprime and not both constant. If $P(r) = 0$ with $P \in B[X]$ monic of degree $d$, then $g$ divides $f^d$.
6. In Proposition 9.48.1, let $u \in B \setminus B^p$. Show that $u^{1/p}$ does not lie in $F_B^h$, even when it lies in the completion of $F_B$. *Hint:* $h(B)/B$ is separable, so $u^{1/p} \notin h(B)$. Then use part 2.

### What this section does not prove

1. It does not prove (TERM) or (PURE), and it does not prove Target T5-HR or Target T5-R.
2. It does not show that the separable-algebraic maximality of a first level is needed for (TERM).
3. It does not decide part (ii) of Question 9.48.12 for any datum.
4. It does not show that a step of (PURE) that is not dense is henselian rational. It only shows that such a step comes with a separable defect.
5. It does not prove the exclusion of all purely inseparable steps from the class 1(b) of Proposition 9.24.34 under the p.i.-maximality of $N_1$ alone. Theorem 9.63.2 shows that this exclusion is false in general.
6. It does not find a datum of cell 4 or of (O2).

### The next step

The section moves the weight of (TERM) to the first level. When $\tau = 2$, each such reduction also decides whether (O2) is empty (Section 9.60). Two steps are in order. First, decide part (ii) of Question 9.48.12 in the simplest case where part (i) holds, for example over the algebraically maximal first levels of Corollary 9.48.10. There the field $N'$ is not tame, so Kuhlmann's theorem does not apply, and a direct argument in the style of Section 9.24 is needed. Second, for (PURE), treat the steps that are neither dense nor descended. Proposition 9.48.4 attaches to each of them an Artin-Schreier defect of $N_2$ with an explicit generator $\theta = t\eta + \theta_1$, and the dependence of the two steps may give a coordinate.

### Status

- Propositions 9.48.1, 9.48.2, 9.48.4, 9.48.6, 9.48.8 and 9.48.9, Corollaries 9.48.3 and 9.48.10, Examples 9.48.7 and 9.48.11 and Remark 9.48.5 are results of this project from the H8 research notes. The referee report on those notes checked them and found no wrong result.
- The section applies every repair of the report: the step of the proof of Proposition 9.48.1, part 1, that gave its conclusion as its reason; the clause of Proposition 9.48.2 on the class 1(b), replaced by parts 3 and 4; the hypotheses $\lambda_1 \in \Gamma$ and Setting H in Corollary 9.48.3; the citation of Theorem 9.44.2, the sentence on $\tilde\Omega$, and the phrase "for $t$ as in part 3" in Proposition 9.48.4; the citations of Section 9.44 in place of statements of the notes that predate it; the definition of separability for any valued field in Proposition 9.48.6; the argument for rank one in its part 3; the wording of Corollary 9.48.10; the proof in Remark 9.48.5; and the wording "used only" in Remark 9.48.13.
- Proposition 9.48.1 is standard. Proposition 9.48.8, part (b), Proposition 9.48.9 in the separable case, the remark after Proposition 9.48.8 in the separable case, and the sufficiency in Question 9.48.12 are relative to Lemma 2.6.11 ([ER2, Lemma 4.6]). The rest uses no outside input beyond the results cited by number and [Kap42].
- Remark 9.48.13 is the content of Proposition 9.24.34, part 3, and Remark 9.24.35, with the wording of the report. Remark 9.48.14 is a remark on names. Question 9.48.12 is open.
- Left out: a clause of the notes on the class 1(b) that the report found unproved; the heuristic sections of the notes; a sketch in the report of a proof of Proposition 9.48.8, part (b), in rank one without Lemma 2.6.11, which the report gives only as a sketch; and a table of the notes that the report checked only in part. The examples of this section replace the table.
- Lean: (TERM) is `Singularity.T5Assembly.AlgebraicTypeTermination` and (PURE) is `Singularity.T5Assembly.PurelyInseparableSecondLevel` (Definition 9.24.17). (PURE) is open. (TERM) is false on paper (Remark 9.79.7). In Lean it is refuted under one named hypothesis, `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, which is Theorem 9.4.10, part A4 (`Singularity.T5Unconditional.ExchangeFailure.not_algebraicTypeTermination`). The new results of this section are not in Lean.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea for each of the two statements. For (PURE): the henselization of $B(z)$ adds only separable elements over $B$, so a purely inseparable step of $N_2$ either is visible in a first level or lives in the completion; in the first case it costs the first level its p.i.-maximality, and in the second it costs $\hat N_2$ its separability. For (TERM): Kaplansky's theorem turns a bad approximation type into an immediate algebraic extension, so a maximal first level makes every second coordinate good.

- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Lemma 4.6, through Lemma 2.6.11, in Propositions 9.48.8 and 9.48.9 and Question 9.48.12, and Theorems 1.2 and 1.3, through Theorem 2.6.6, in the discussion of Question 9.48.12.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through the fact (K4) of Section 9.37, in Proposition 9.48.8, part (a).
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: on a finite dimensional vector space over a complete field of rank one all norms are equivalent, in Proposition 9.48.6, part 3.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used as background: $p$-bases and derivations (Section 26), in Proposition 9.48.6.
