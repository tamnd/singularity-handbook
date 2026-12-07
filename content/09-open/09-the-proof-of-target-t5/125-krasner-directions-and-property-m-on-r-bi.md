---
title: "Krasner directions and property M on R_bi"
nodes: []
sources: [EP, Kap42, Kuh10, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Krasner directions and property M on R_bi

By Theorems 9.113.4 and 9.113.5, Target T5 holds if and only if M2 and the leaf R-CP3 hold. R-CP3 asks for property M on every field of R_bi. Section 9.114 looked for a Krasner pair: a generating pair $(a, b)$ of $F$ with $b$ Krasner approximable over $L_a$. By Corollary 9.100.15 such a pair gives M($F$). This section widens the search. We allow the pair to generate only a subfield $E$ of $F$, provided that $E$ is dense in $F$ and $F/E$ is finite and separable. The completion principle (Theorem 3.45.12 with $s = 0$) then carries M from $E$ up to $F$. We call the first entry of such a pair a *Krasner direction*.

The main result is a sufficient condition. If every field of R_bi has a Krasner direction, then R-CP3 holds, relative to Lemma 9.100.5 (Theorem 9.125.11). We call this condition (KD). We do not know whether M($F$) gives a Krasner direction, so (KD) is sufficient for R-CP3 and is not known to be necessary. The rest of the section studies where directions can be and where they cannot be. The tool behind most of the proofs is a transfer lemma: if $g(v)$ is Krasner approximable over a field $B$ and $g' \ne 0$, then $v$ is Krasner approximable over $B$.

We prove these things.

- The status of Lemma 9.100.5 (Remark 9.125.1). It is proved in this handbook. We list its inputs and its reading status.
- The separable rational transfer (Lemma 9.125.2) and its use along separable steps of a pencil (Lemma 9.125.3).
- Finite-index subfields (Lemma 9.125.4, Proposition 9.125.5 and Corollary 9.125.6). A subfield of finite index keeps the $p$-degree and $\tau$. If it is rational, it has data of T5-R in both orders. Relative to Lemma 9.100.5, it has M or lies in R_bi.
- The exceptional set (Theorem 9.125.7 and Corollary 9.125.8). For $g \in K_0[X]$ with $g' \ne 0$, the field $E_g = K_0(t_2, g(t_1))$ is dense in $F$ if and only if no $\sigma \in G_L$ moves $t_1$ inside the fibre of $g$. This holds in every kind, with no design.
- Failures of M descend to dense separable subfields (Theorem 9.125.9).
- Krasner directions (Definition 9.125.10, Theorem 9.125.11, Lemmas 9.125.12 to 9.125.14, Theorems 9.125.15 and 9.125.16, Corollary 9.125.17). (KD) is sufficient for R-CP3. A direction needs a dense separable part over its pencil. Directions move up to the maximal pencil, and in a rational pencil a direction is a Krasner pair. On R_bi no element of $K_0(t_1) \cup K_0(t_2)$ is a direction.
- Artin-Schreier pencils (Proposition 9.125.18, Theorem 9.125.19, Proposition 9.125.20, Question 9.125.21 and Example 9.125.22). The pencil of $s = t_1^p - at_1 + \beta(t_2)$ is algebraically closed in $F$, and $F$ has geometric genus $(p - 1)(q - 1)/2 \ge 1$ over it. So $s$ lies in no rational pencil of $F$. A direction of this form with witness $t_2$ is a negative instance of Question 9.114.24 for $E_g$.
- Exceptional polynomials are rare (Proposition 9.125.23 and Corollary 9.125.24).
- The descending chain (Propositions 9.125.25 to 9.125.28 and Remark 9.125.29). Its invariants are constant or monotone, its intersection is $K_0(t_2)$, and in the doubly inseparable case each level keeps both orders of kind N.
- Kind N and the quadratic move at $p = 2$ (Propositions 9.125.30 and 9.125.31 and Corollary 9.125.32). In kind N, $F$ meets the perfect hull of $L'_2$ only in $U$. For $u = ct_2 + eX^2 + fX$ evaluated at $t_1$, $u$ is a direction if and only if $t_1$ is Krasner approximable over $L_u$, at every ratio. At a ratio outside $\varphi(G_L)$ this holds if and only if $t_2$ is Krasner approximable over $L_u$.

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No statement of this section decides whether R_bi is empty or whether M holds on R_bi.

### Setting

We keep the setting of Sections 9.105, 9.107 and 9.114. So $k$ is algebraically closed of characteristic $p > 0$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$ and $m \ge 2$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and $\mathbb{M}$ is the big field of Section 9.8. All closures and distances are taken in $\mathbb{M}$, and $\operatorname{dist}(b, E) = \sup\{\nu(b - e) : e \in E\}$. For data $(x, t_1, t_2)$ of T5-R we put $F = K_0(t_1, t_2)$, $U = K_0(t_2)$, and $L = L_{t_2}$. For $a \in \mathbb{M}$, $L_a$ is the closure of $K_0(a)$.

Separable parts. For $a \in F$ we put $S_{L_a} = \hat F \cap L_a^{sep}$. We write $L'_2$ for the closure of $S_L$, which is also the closure of $A(U)$ (Proposition 9.107.8, part 1). Section 9.103 writes $L'$ for this field. $L'_1$ is the same field for the swapped data. We use $\operatorname{cl}(\cdot)$ of Definition 9.8.1, $\tau$ of the same definition, the closed perfect hull $P(\cdot)$ of Definition 9.80.1, and the deficit $\delta(F)$. By Lemma 9.107.1, $\delta(F) = 2$ means $[\hat F : \hat F^p] = p^m$. For a subfield $B$ of $\mathbb{M}$ we write $B^{1/p^\infty} = \bigcup_jB^{1/p^j}$ for the perfect hull of $B$. It is not closed in general.

Krasner approximability. For $\alpha$ separable algebraic over a subfield $B$ of $\mathbb{M}$, $\kappa_B(\alpha)$ is the largest value $\nu(\alpha - \alpha')$ over the $B$-conjugates $\alpha' \ne \alpha$, and $\kappa_B(\alpha) = -\infty$ if $\alpha \in B$. An element $y \in \mathbb{M}$ is *Krasner approximable* over $B$ if for every real $D$ some $\alpha$, separable algebraic over $B$, has $\nu(y - \alpha) > \max(D, \kappa_B(\alpha))$. Otherwise $y$ is *weak* over $B$, and a real $D$ for which no such $\alpha$ exists is a *weak constant* of $y$ over $B$.

Pairs and pencils. A *generating pair* of $F$ is a pair $(a, b) \in F^2$ with $F = K_0(a, b)$. We call $K_0(a)$ its *pencil*. As in Section 9.114, the *order* $(b, a)$ means $b$ over $L_a$. Its kind K, WD or N is that of Definition 9.107.7 for the data $(x, b, a)$. A *Krasner pair* is a generating pair $(a, b)$ such that $(x, b, a)$ are data of T5-R and $b$ is Krasner approximable over $L_a$. De Jonquières moves, the orbit $\mathcal J$ and bi-weak pairs are as in Definition 9.114.21. For $u \in F$ transcendental over $K_0$, $A_F(u)$ is the relative algebraic closure of $K_0(u)$ in $F$. By Lemma 9.113.26 it is $K_0(c)$ for some $c \in F$.

The Galois setting. Let $\delta(F) = 2$. Then $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ (Proposition 9.107.2), so $C_L = \operatorname{cl}(t_2)$ contains $t_1$ (Proposition 9.105.6, part 1). We use the Galois setting of Part A of Section 9.105 with $B = L$ and $t = t_1$. So $G_L = \operatorname{Aut}(L^{ac}/L)$, which we identify with $\operatorname{Gal}(L^{sep}/L)$, and each $\sigma \in G_L$ has one isometric extension $\hat\sigma$ to $C_L$ that fixes $L$. We put $\varphi(\sigma) = \hat\sigma t_1 - t_1$. The extension is unique, so $\widehat{\sigma\eta} = \hat\sigma\hat\eta$, and this gives the cocycle rule $\varphi(\sigma\eta) = \varphi(\sigma) + \hat\sigma\varphi(\eta)$, as in Lemma 9.114.29.

Relativity. When we say that a statement is *relative to Lemma 9.100.5*, we mean what the status note of Section 9.100 means: a reading status, not an open step. Remark 9.125.1 gives the details.

### Part A. The status of Lemma 9.100.5

Several results below conclude M through Corollary 9.100.15. We first record what that corollary rests on.

**Remark 9.125.1 (the inputs of Lemma 9.100.5).** Lemma 9.100.5 is proved in Section 9.100 as a result of this project.

1. Direct inputs of its proof: Theorem 4.6.15, part 1 (the second route of Chapter 4, which gives the element $V_0$), Lemma 4.6.14, Proposition 4.6.13, Lemmas 9.100.3 and 9.100.4, Theorem 4.1.2 (its hypotheses and the text after it), Lemma 4.5.1, Lemma 3.52.1, part 1, fact (a) of Section 3.45, and [Mat, Theorem 14.2].
2. Inputs of the second route, as the status line of Theorem 4.6.15 lists them: Theorem 4.4.4 through Propositions 4.5.14 and 4.6.2; Lemma 4.5.9 with Lemma 3.52.12 and Theorem 3.52.6, or Lemma 4.5.18; Volume 5, Lemma 2.1.4; Volume 5, Corollary 4.5.6, which uses [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]; and [Mat, Theorem 20.3]. The route does not use Theorem 3.47.2. Remark 4.6.17 gives a longer list of the same route.
3. Outside inputs: [Kuh10, Theorem 1.1], [Kap42, Theorem 3], [Mat, Theorem 20.3] and [Mat, Theorem 14.2].
4. Reading status: line by line checks inside the project, and no outside expert reading. Lemma 4.6.10 and Proposition 4.6.16 have had one reader besides their author.
5. Lean: the lemma is the named hypothesis `LemmaQFChoices`, inside `CorollaryInputsQF`. So every statement of this section that is relative to Lemma 9.100.5 is not proved in Lean.

Corollary 9.100.15 says: for data of Target T5 with $m \ge 2$, if $t_1$ is Krasner approximable over $L_{t_2}$, or $t_2$ is Krasner approximable over $L_{t_1}$, then M($F$) holds. Its only relative input is Lemma 9.100.5, through Theorems 9.100.10 and 9.100.12. Its ordinary inputs are proved or textbook results: Theorem 4.1.1, Theorems 9.85.14 and 9.87.5, Section 9.96, [Mat, Theorems 7.2 and 7.5], Propositions 9.3.2 and 3.45.10, Proposition 9.2.1, part 4, and Lemma 9.1.2. It needs no hypothesis on cell 4, and it does not use Theorem 9.7.2 or Theorem 9.10.16.

Status: a reading of the handbook from the cp3z research notes, checked by the referee report on them, with its repair, which we apply: the direct inputs of item 1, the outside input [Mat, Theorem 14.2], the source of the list of item 2, and the sentence on the ordinary inputs of Corollary 9.100.15.

### Part B. The separable rational transfer

**Lemma 9.125.2 (separable rational transfer).** Let $B$ be a subfield of $\mathbb{M}$, and let $v \in \mathbb{M}$ be transcendental over $B$. Let $g = P/Q \in B(X)$ with $P$ and $Q$ coprime in $B[X]$ and $g' \ne 0$, that is, $g \notin B(X^p)$. Put $w = g(v)$. If $w$ is Krasner approximable over $B$, then $v$ is Krasner approximable over $B$. So if $v$ is weak over $B$, then $g(v)$ is weak over $B$.

Status: a result of this project from the cp3y research notes, checked by the referee report on them, which found it correct, with one simplification, which we apply: $w \ne 0$ holds automatically. The lemma needs no henselian hypothesis on $B$. It contains Lemma 9.119.19, part 1, and one direction of Lemma 9.101.12 for each Möbius map.

This statement is not in Lean.

*Proof.* Step 0. Since $v$ is transcendental over $B$ and $g'$ and $Q$ are nonzero, $Q(v) \ne 0$ and $g'(v) \ne 0$. Also $P(v) \ne 0$, so $w \ne 0$.

Step 1 (local injectivity). Put $N(X, Y) = P(X)Q(Y) - P(Y)Q(X)$. It vanishes on the diagonal, so $N = (X - Y)D(X, Y)$ with $D \in B[X, Y]$. The value of $D$ on the diagonal is $D(X, X) = P'(X)Q(X) - P(X)Q'(X) = g'(X)Q(X)^2$. For $z, z' \in \mathbb{M}$ with $Q(z)Q(z') \ne 0$ we get
$$g(z) - g(z') = \frac{(z - z')D(z, z')}{Q(z)Q(z')}.$$
Now $D(v, v) = g'(v)Q(v)^2 \ne 0$, and polynomial maps are continuous. So there is a real $\gamma_0$ such that $\nu(Q(z)) = \nu(Q(v))$ and $\nu(D(z, z')) = \nu(D(v, v))$ whenever $\nu(z - v) > \gamma_0$ and $\nu(z' - v) > \gamma_0$. For such $z, z'$,
$$\nu(g(z) - g(z')) = \nu(g'(v)) + \nu(z - z'). \tag{$*$}$$
In particular $g$ is injective on this disc around $v$.

Step 2 (an approximant). Let $\beta$ be separable algebraic over $B$ with $\nu(w - \beta) > \nu(w)$. Then $\nu(\beta) = \nu(w)$. Put $G(X) = P(X) - \beta Q(X)$. It is a nonzero polynomial over $B(\beta)$, because $g$ is not constant. Write $G(v + Z) = \sum_ia_iZ^i$. Then
$$a_0 = (w - \beta)Q(v), \qquad a_1 = g'(v)Q(v) + (w - \beta)Q'(v),$$
because $P'(v) - wQ'(v) = g'(v)Q(v)$. For $i \ge 1$, $a_i = P^{[i]}(v) - \beta Q^{[i]}(v)$ with Hasse derivatives. Since $\nu(\beta) = \nu(w)$, there is a real $C$, independent of $\beta$, with $\nu(a_i) \ge C$ for all $i \ge 1$. Put $c_1 = \nu(g'(v)Q(v))$. Then $\nu(a_1) = c_1$ as soon as $\nu(w - \beta) + \nu(Q'(v)) > c_1$. The value $\nu(a_0) = \nu(w - \beta) + \nu(Q(v))$ tends to infinity with $\nu(w - \beta)$. So for $\nu(w - \beta)$ large,
$$c_1 - \nu(a_0) < \frac{C - \nu(a_0)}{i} \quad \text{for } 2 \le i \le \deg G.$$
Then the Newton polygon of $G(v + Z)$ has a first segment of horizontal length $1$ and slope $c_1 - \nu(a_0)$. So $G$ has exactly one root $\alpha$, counted with multiplicity, with
$$\nu(v - \alpha) = \nu(a_0) - c_1 = \nu(w - \beta) - \nu(g'(v)) =: \gamma,$$
and every other root of $G$ is farther from $v$. The root $\alpha$ is simple. $P$ and $Q$ have no common root, so $Q(\alpha) \ne 0$ and $g(\alpha) = \beta$. The minimal polynomial of $\alpha$ over $B(\beta)$ divides $G$ and has $\alpha$ as a simple root. So $\alpha$ is separable over $B(\beta)$, and hence over $B$.

Step 3 (the conjugate distance). Let $D$ be real. Since $w$ is Krasner approximable over $B$, we can choose $\beta$ separable over $B$ with $\nu(w - \beta) > \kappa_B(\beta)$ and with $\nu(w - \beta)$ so large that Step 2 applies and $\gamma > \max(\gamma_0, D)$. Let $\alpha$ be the root of Step 2, and let $\alpha' \ne \alpha$ be a $B$-conjugate of $\alpha$. Choose a $B$-embedding $s$ of $B(\alpha)$ into $\mathbb{M}$ with $s(\alpha) = \alpha'$. Since $g$ has coefficients in $B$, $\beta' = s(\beta) = g(\alpha')$ is a $B$-conjugate of $\beta$. Suppose that $\nu(\alpha' - \alpha) \ge \gamma$. Then $\nu(\alpha' - v) \ge \gamma > \gamma_0$, so $(*)$ applies to $\alpha$ and $\alpha'$ and gives
$$\nu(\beta' - \beta) = \nu(g'(v)) + \nu(\alpha' - \alpha) \ge \nu(g'(v)) + \gamma = \nu(w - \beta).$$
If $\beta' \ne \beta$, this contradicts $\nu(\beta' - \beta) \le \kappa_B(\beta) < \nu(w - \beta)$. If $\beta' = \beta$, then $g(\alpha') = g(\alpha)$ with both points in the disc of Step 1, so $\alpha' = \alpha$, again a contradiction. So $\kappa_B(\alpha) < \gamma = \nu(v - \alpha)$, and $\gamma > D$. Since $D$ is arbitrary, $v$ is Krasner approximable over $B$. $\square$

The converse, "$v$ Krasner approximable implies $g(v)$ Krasner approximable", is open in general. Step 3 shows the difficulty: a conjugate of $g(\alpha)$ may be $g(\alpha')$ with $\alpha'$ close to another root of $g(X) = w$. The converse holds for Möbius maps (Lemma 9.101.12). Corollary 9.125.32 gives one more case.

**Lemma 9.125.3 (Krasner pencils go up along separable steps).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. Let $a, b, b' \in F$, put $V = K_0(a)$, and assume that $F = V(b)$, that $E = V(b') \subseteq F$, and that $F/E$ is finite and separable. If $b'$ is Krasner approximable over $L_a$, then $b$ is Krasner approximable over $L_a$.

Status: a result of this project from the cp3y research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The pair $(a, b)$ generates $F$. So $(x, b, a)$ are data of T5-R (Lemma 9.114.19), and $b$ is transcendental over $L_a$ (Lemma 9.107.6 for these data). Write $b' = r(b)$ with $r \in V(X) \subseteq L_a(X)$. Suppose that $r \in V(X^p)$. Then $E \subseteq V(b^p)$. The extension $F/V(b^p)$ is purely inseparable of degree $p$, because $b$ is transcendental over $V$. But $F/V(b^p)$ is an upper part of the separable extension $F/E$, so it is separable. This is a contradiction. So $r' \ne 0$. Lemma 9.125.2 with $B = L_a$, $v = b$ and $g = r$ gives the claim. $\square$

### Part C. Finite-index subfields and the exceptional set

**Lemma 9.125.4 (finite-index subfields).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$, and let $E$ be a field with $K_0 \subseteq E \subseteq F$ and $[F : E] < \infty$.

1. $[\hat E : \hat E^p] = p^m$.
2. $\tau(E) = \tau(F) = 1$.
3. Let $E = K_0(c, d)$. Then $d \notin L_c$ and $c \notin L_d$, so $\operatorname{dist}(d, K_0(c))$ and $\operatorname{dist}(c, K_0(d))$ are finite. The triples $(x, c, d)$ and $(x, d, c)$ are data of T5-R, and $\delta(E) = 2$ for both.

Status: a result of this project from the cp3y research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) The field $\hat EF$ is a finite extension of the complete field $\hat E$, so it is complete [EP]. It contains $F$, so $\hat F = \hat EF$, and $\hat F$ is finite over $\hat E$. A finite extension keeps the $p$-degree. So $[\hat E : \hat E^p] = [\hat F : \hat F^p] = p^m$.

(2) For each $u \in \mathbb{M}$, $\operatorname{cl}(u)$ is algebraically closed, and so is $\operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 1). The field $F$ is algebraic over $E$. So $E \subseteq \operatorname{cl}(u)$ if and only if $F \subseteq \operatorname{cl}(u)$, and the same holds for $\operatorname{cl}(\emptyset)$. By Definition 9.8.1, $\tau(E) = \tau(F)$, and $\tau(F) = 1$ by Proposition 9.107.2.

(3) The field $E$ is immediate over $K_0$ (Lemma 9.1.2, part 4). Since $\operatorname{trdeg}E/K_0 = 2$, $c$ is transcendental over $K_0$, and $d$ is transcendental over $K_0(c)$. Suppose that $d \in L_c$. Then $E \subseteq L_c \subseteq \hat E$, so $\hat E = L_c$. If $c \in \operatorname{cl}(\emptyset)$, then $L_c \subseteq \operatorname{cl}(\emptyset)$, so $E \subseteq \operatorname{cl}(\emptyset)$, against part 2. So $c \notin \operatorname{cl}(\emptyset)$. The proof of Lemma 9.101.3 uses only this property of the generator, as the text after Definition 9.105.30 says. It gives $[L_c : L_c^p] = p^{m+1}$, against part 1. So $d \notin L_c$, and the distance is finite. By symmetry $c \notin L_d$. The other conditions of Definition 9.1.1 hold as in the proof of Lemma 9.114.19. By part 1, $\delta(E) = 2$. $\square$

The next proposition is the step that turns a failure of M into membership of R_bi in every pair.

**Proposition 9.125.5 (a failure of M is seen in every generating pair).** Let $F$ lie in R_bi for the data $(x, t_1, t_2)$, and let $(a, b)$ be a generating pair of $F$.

1. With no further input: $(x, a, b)$ and $(x, b, a)$ are data of T5-R, $F \subseteq \operatorname{cl}(a) \cap \operatorname{cl}(b)$, and $\operatorname{cl}(a) = \operatorname{cl}(b) = \operatorname{cl}(t_1)$.
2. Assume that M($F$) fails. Then $F$ lies in R_bi for $(x, a, b)$ and for $(x, b, a)$, and $(a, b)$ is bi-weak.

Status: a result of this project from the cp3x research notes, checked by the referee report on them, with its repairs, which we apply. Part 1 needs no relative input. Part 2 is relative to Lemma 9.100.5, through Lemma 9.113.2, and to the inputs of Theorem 9.10.16, part 1, through Corollary 9.46.4, part 1.

This statement is not in Lean.

*Proof.* (1) We have $\delta(F) = 2$ (Proposition 9.107.9, part 1). Lemma 9.114.19 gives the data of T5-R in both orders. Proposition 9.107.2 for $(x, a, b)$ gives $F \subseteq \operatorname{cl}(a) \cap \operatorname{cl}(b)$, and it gives $F \subseteq \operatorname{cl}(t_1)$ for the data $(x, t_1, t_2)$. These closures are algebraically closed and closed (Lemma 9.8.2, part 1). So $\operatorname{cl}(a) = \operatorname{cl}(F) = \operatorname{cl}(t_1)$, and the same holds for $b$.

(2) The field $F$ lies in cell 4, and cell 4 depends only on $(k, x, F)$ (Proposition 9.20.6). So $F$ lies in cell 4 for $(x, a, b)$. Since M($F$) fails, $F$ lies in (O) for $(x, a, b)$ (Corollary 9.46.4, part 1). By Proposition 9.107.2, $\tau(F) = 1$, so $F$ is not in (O2). Lemma 9.113.2 for $(x, a, b)$ then leaves one case: $F$ lies in R_bi for $(x, a, b)$ or for $(x, b, a)$. By Corollary 9.105.53, part 3, a field of R_bi lies in (O1-W, disc) for the swapped data. With the bi-closed data, this is Definition 9.101.1, part 2, for the swapped order. So $F$ lies in R_bi for both orders. Proposition 9.107.9, part 2, says that neither order is of kind K. So $(a, b)$ is bi-weak. $\square$

**Corollary 9.125.6 (M or R_bi for a rational subfield of finite index).** In Lemma 9.125.4, let $E = K_0(c, d)$. Then M($E$) holds, or $E$ lies in R_bi for $(x, c, d)$ or for $(x, d, c)$. If M($E$) fails, then $E$ lies in R_bi for every generating pair of $E$, in both orders, and every generating pair of $E$ is bi-weak.

Status: a result of this project from the cp3y research notes, checked by the referee report on them, which found it correct. It is relative to Lemma 9.100.5 and to the inputs of Theorem 9.7.2, Theorem 9.10.16, part 1, Lemma 9.113.2 and Proposition 9.125.5, part 2.

This statement is not in Lean.

*Proof.* By Lemma 9.125.4, part 3, $(x, c, d)$ are data of T5-R for $E$, with $\delta(E) = 2$. If $E$ is not in cell 4, M($E$) holds by Theorem 9.7.2. If $E$ lies in cell 4 and not in (O), M($E$) holds by Theorem 9.10.16, part 1. If $E$ lies in (O), Lemma 9.113.2 gives one of: $E$ in (O2), M($E$), or $E$ in R_bi for one of the two orders. The class (O2) needs $\tau = 2$, and $\tau(E) = 1$ by Lemma 9.125.4, part 2. For the last claim, apply Proposition 9.125.5, part 2, to $E$ with the data for which $E$ lies in R_bi. $\square$

Now we find when the subfield $E_g = K_0(t_2, g(t_1))$ is dense. This is the subfield that the moves of Section 9.114 and the additive step of Section 9.119 use.

**Theorem 9.125.7 (the exceptional set).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. Let $g \in K_0[X]$ with $g' \ne 0$. Put $E_g = K_0(t_2, g(t_1))$, and let $M_g$ be the closure of $L(g(t_1))$.

1. $\hat E_g = M_g$ and $\hat F = M_g(t_1)$. The extensions $F/E_g$ and $\hat F/M_g$ are finite and separable.
2. $E_g$ is dense in $F$ if and only if no $\sigma \in G_L$ has $\hat\sigma t_1 \ne t_1$ and $g(\hat\sigma t_1) = g(t_1)$.
3. If $E_g$ is dense in $F$, then $F$ embeds in $E_g^h$ over $E_g$, respecting the valuations, and M($E_g$) implies M($F$).

For every $c \in K_0^\times$, $K_0(t_2, ct_2 + g(t_1)) = E_g$. So the theorem also holds for $E = K_0(t_2, u)$ with $u = ct_2 + g(t_1)$.

Status: a result of this project from the cp3y research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: in kind N the proof names the two hypotheses of Theorem 9.103.19. Theorem 9.119.22, part 4, Proposition 9.119.24 and Remark 9.119.25 contain the case $p = 2$, $g = eX^2 + fX$ in the setting of Section 9.119. This theorem allows any $g$ with $g' \ne 0$ and every kind.

This statement is not in Lean.

*Proof.* (1) $E_g$ contains $t_2$ and $g(t_1)$, so $\hat E_g$ contains $L$ and $g(t_1)$, and hence $M_g$. Conversely $E_g \subseteq L(g(t_1))$, so $\hat E_g \subseteq M_g$. The element $t_1$ is a root of $G(X) = g(X) - g(t_1)$, and $G'(t_1) = g'(t_1) \ne 0$, since $t_1$ is transcendental over $K_0$. So $t_1$ is separable algebraic over $M_g$. The field $M_g(t_1)$ is finite over the complete field $M_g$, so it is complete [EP]. It contains $F$, so it contains $\hat F$. Conversely $\hat F$ contains $M_g$ and $t_1$. So $\hat F = M_g(t_1)$. The same polynomial over $E_g$ shows that $F = E_g(t_1)$ is finite and separable over $E_g$.

(2) Suppose first that such a $\sigma$ exists. Then $\hat\sigma$ fixes $L$, and $\hat\sigma(g(t_1)) = g(\hat\sigma t_1) = g(t_1)$. By continuity $\hat\sigma$ fixes $M_g$. But it moves $t_1$, so $t_1 \notin M_g$. Then $\hat F = M_g(t_1) \ne M_g = \hat E_g$, and $E_g$ is not dense.

Conversely, suppose that $E_g$ is not dense, so $t_1 \notin M_g$. Since $t_1$ is separable over $M_g$, there is an $M_g$-embedding $\psi$ of $\hat F = M_g(t_1)$ into $\mathbb{M}$ with $t'_1 = \psi(t_1) \ne t_1$, and $t'_1$ is a root of $G$. The field $M_g$ is complete, so the valuation $\nu \circ \psi$ of $\hat F$, which extends $\nu$ on $M_g$, equals $\nu$ [EP]. So $\psi$ is isometric, and hence continuous. The map $\psi$ fixes $L$ and maps $S_L$ into $L^{sep}$. Extend $\psi$ on $S_L$ to some $\sigma \in G_L$. Then $\psi$ and $\hat\sigma$ agree on $S_L$, and by continuity on $L'_2$. We show that they agree on $\hat F$. There are two cases.

- Kind K or WD. Then $S_L$ is dense in $\hat F$, so $L'_2 = \hat F$.
- Kind N. Then $S_L$ is not dense, so $A(U)$ is not dense in $\hat F$ (Proposition 9.107.8, part 1). Also $\partial_1$ is not continuous (Proposition 9.107.2). These are the hypotheses of Theorem 9.103.19, with $L' = L'_2$ and $N = \hat F$. Its part 4 says that $\hat F$ is the closure of $F_\infty = \bigcup_jF_j$, with $F_j = \hat F \cap L_2'^{1/p^j}$. Let $y \in F_j$. Then $y \in \hat F \subseteq C_L$, so $\hat\sigma(y)$ is defined, and $\psi(y)^{p^j} = \psi(y^{p^j}) = \hat\sigma(y^{p^j}) = \hat\sigma(y)^{p^j}$. Roots of order $p^j$ are unique in characteristic $p$, so $\psi(y) = \hat\sigma(y)$. By continuity $\psi = \hat\sigma$ on $\hat F$.

So $\hat\sigma t_1 = t'_1 \ne t_1$, and $g(\hat\sigma t_1) = g(t'_1) = g(t_1)$.

(3) $F/E_g$ is finite and separable, and $E_g$ is dense in $F$. Lemma 3.45.11 embeds $F$ in $E_g^h$ over $E_g$, respecting the valuations. Lemma 3.45.8 then shows that M($E_g$) implies M($F$). This is Theorem 3.45.12 with $s = 0$. $\square$

**Corollary 9.125.8 (additive and quadratic polynomials).** Keep the hypotheses of Theorem 9.125.7.

1. Let $g = \sum_{i=0}^na_iX^{p^i}$ be additive with $a_0 \ne 0$. Then $g(\hat\sigma t_1) - g(t_1) = g(\varphi(\sigma))$. So $E_g$ is dense in $F$ if and only if $\varphi(G_L)$ contains no nonzero root of $g$. The roots of $g$ form a finite $\mathbb{F}_p$-subspace of $K_0^{ac}$.
2. Let $p = 2$ and $g = eX^2 + fX$ with $e, f \in K_0^\times$. Then $g(t_1 + r) - g(t_1) = r(er + f)$. So $E_g$ is dense in $F$ if and only if $\rho = f/e$ does not lie in $\varphi(G_L)$.
3. If $\sigma \in G_L$ fixes $S_L$ and the order $(t_1, t_2)$ is of kind N, then $\varphi(\sigma) = 0$. If $\varphi(\sigma) = 0$, then $\sigma$ fixes $S_L$. For doubly inseparable data, $S_L = L$ (Proposition 9.107.11, part 4), so $\varphi = 0$ on $G_L$, and every $E_g$ with $g' \ne 0$ is dense in $F$.

Status: a result of this project from the cp3y research notes, checked by the referee report on them, which found it correct. Part 2 is the dichotomy of exceptional ratios of Section 9.119 (Theorem 9.119.22, part 4, and Remark 9.119.25), here in every kind and with no design.

This statement is not in Lean.

*Proof.* (1) $\hat\sigma t_1 = t_1 + \varphi(\sigma)$, and $g$ is additive. Also $g' = a_0 \ne 0$, so $g$ is separable and its roots form a finite group. (2) In characteristic $2$, $(t_1 + r)^2 = t_1^2 + r^2$. The roots of $g$ are $0$ and $\rho$. (3) Let the order be of kind N, and let $\sigma$ fix $S_L$. Then $\hat\sigma$ fixes $L'_2$ by continuity. As in the proof of Theorem 9.125.7, it fixes each $F_j$, and so it fixes $\hat F$ and $t_1$. Conversely, if $\hat\sigma t_1 = t_1$, then $\hat\sigma$ fixes $L(t_1)$, so it fixes its closure $\hat F$ (Lemma 9.107.6), and $S_L \subseteq \hat F$. For doubly inseparable data, $\delta(F) = 2$ (Proposition 9.107.11, part 1), and $S_L = L$ is closed and differs from $\hat F$, since $t_1$ is transcendental over $L$. So the order is of kind N, and every $\sigma \in G_L$ fixes $S_L = L$. Part 1 of the theorem then gives density for every $g$. $\square$

**Theorem 9.125.9 (failures descend to dense separable subfields).**

1. Let $F$ be a valued function field over $k$ of rank one, and let $E$ be a field with $k \subseteq E \subseteq F$, dense in $F$, with $F/E$ finite and separable. If M($F$) fails, then M($E$) fails.
2. Let $F$ lie in R_bi, let M($F$) fail, and let $E = K_0(c, d)$ be dense in $F$ with $F/E$ finite and separable. Then $E$ lies in R_bi for every generating pair of $E$, in both orders, and every generating pair of $E$ is bi-weak.
3. Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$, and let M($F$) fail. Then M($E_g$) fails for every $g \in K_0[X]$ with $g' \ne 0$ that is not exceptional, that is, for which no $\sigma \in G_L$ has $\hat\sigma t_1 \ne t_1$ and $g(\hat\sigma t_1) = g(t_1)$. For doubly inseparable data it fails for every such $g$.

Status: a result of this project from the cp3y research notes, checked by the referee report on them, which found it correct. Parts 1 and 3 use only Lemmas 3.45.8 and 3.45.11. Part 2 has the status of Corollary 9.125.6.

This statement is not in Lean.

*Proof.* (1) This is the contrapositive of Theorem 3.45.12 with $s = 0$. (2) Density gives $\hat E = \hat F$. So $E$ is a subfield of finite index as in Lemma 9.125.4, M($E$) fails by part 1, and Corollary 9.125.6 applies. (3) Combine Theorem 9.125.7 with part 1, and with Corollary 9.125.8, part 3. $\square$

So a field of R_bi without M has an infinite family of fields of R_bi without M below it. For doubly inseparable data one can iterate $t_1 \mapsto t_1^p + et_1$ with $e \in K_0^\times$. Part G studies this chain.

### Part D. Krasner directions

**Definition 9.125.10 (Krasner direction).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. An element $a \in F$ is a *Krasner direction* of $F$ if there is $b \in F$ with these properties:

1. $E = K_0(a, b)$ is dense in $F$;
2. $F/E$ is finite and separable;
3. $b$ is Krasner approximable over $L_a$.

We call $b$ a *witness* for $a$. A Krasner pair $(a, b)$ of $F$ is the case $E = F$. We write (KD) for the statement: every field of R_bi has a Krasner direction.

Status: a definition of this project from the cp3y research notes, checked by the referee report on them.

**Theorem 9.125.11 ((KD) is sufficient for R-CP3).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. If $F$ has a Krasner direction, then M($F$) holds. So, if (KD) holds, then R-CP3 holds.

Status: a result of this project from the cp3y and cp3z research notes, checked by the referee reports on them, with their repair, which we apply: the proof cites Corollary 9.100.15. It is relative to Lemma 9.100.5 only, through Corollary 9.100.15. The other inputs are Theorem 3.45.12 and Lemma 9.125.4. The converse is open: we do not know whether M($F$) gives a Krasner direction.

This statement is not in Lean.

*Proof.* Let $a$ have the witness $b$, and put $E = K_0(a, b)$.

1. $E$ is dense in $F$, so $\hat E = \hat F$, and $[F : E]$ is finite.
2. By Lemma 9.125.4, part 3, $(x, b, a)$ are data of T5-R for $E$, with $\delta(E) = 2$.
3. $b$ is Krasner approximable over $L_a$. Corollary 9.100.15 for the data $(x, b, a)$ of $E$ gives M($E$).
4. $E$ is dense in $F$, and $F/E$ is finite and separable. Theorem 3.45.12 with $s = 0$ gives M($F$).

Every field of R_bi has data of T5-R with $\delta(F) = 2$ (Proposition 9.107.9, part 1). So (KD) gives M on R_bi, which is R-CP3. $\square$

A direction is a Krasner pair of a subfield. So (KD) asks the Krasner pair question of Section 9.114 for every rational subfield $E$ that is dense in $F$ with $F/E$ finite and separable. If M($F$) fails, each such $E$ has no M, and it lies in R_bi in every pair (Theorem 9.125.9, parts 1 and 2).

**Lemma 9.125.12 (a direction needs a dense separable part).** Let $a$ be a Krasner direction with witness $b$. Then $S_{L_a}$ is dense in $\hat F$. More precisely, each $\alpha$ separable algebraic over $L_a$ with $\nu(b - \alpha) > \kappa_{L_a}(\alpha)$ lies in $S_{L_a}$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: the argument is that of Proposition 9.105.7 together with Lemma 9.11.1.

This statement is not in Lean.

*Proof.* Let $\alpha$ be separable algebraic over $L_a$ with $\nu(b - \alpha) > \kappa_{L_a}(\alpha)$. Lemma 9.11.1 with $N = \hat F$, the subfield $L_a \subseteq \hat F$ and $t = b$ gives $\alpha \in \hat F$. So $\alpha \in \hat F \cap L_a^{sep} = S_{L_a}$. Since $b$ is Krasner approximable over $L_a$, such $\alpha$ exist with $\nu(b - \alpha)$ arbitrarily large. So $b$ lies in the closure of $S_{L_a}$. This closure is a closed field, and it contains $L_a$. So it contains $E = K_0(a, b)$, and hence the closure of $E$, which is $\hat F$. $\square$

**Lemma 9.125.13 (transitivity).** Let $K_0 \subseteq E' \subseteq F$ with $E'$ dense in $F$ and $F/E'$ finite and separable. If $a \in E'$ is a Krasner direction of $E'$ with witness $b$, that is, the three conditions of Definition 9.125.10 hold inside $E'$, then $a$ is a Krasner direction of $F$ with witness $b$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* $K_0(a, b)$ is dense in $E'$, and $E'$ is dense in $F$, so $K_0(a, b)$ is dense in $F$. The extension $F/K_0(a, b)$ is a tower of two finite separable extensions. The field $L_a$ does not depend on the ambient field. $\square$

**Lemma 9.125.14 (domination).** Let $c \in F$, and let $a \in K_0(c) \setminus K_0$. If $a$ is a Krasner direction with witness $b$, then $c$ is a Krasner direction with witness $b$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The field $E' = K_0(c, b)$ contains the dense subfield $K_0(a, b)$, so it is dense in $F$. The extension $F/E'$ is an upper part of the finite separable extension $F/K_0(a, b)$, so it is finite and separable. Also $K_0(a) \subseteq K_0(c)$ gives $L_a \subseteq L_c$, so $b$ is Krasner approximable over $L_c$ by Lemma 9.101.11. $\square$

**Theorem 9.125.15 (directions move to the maximal pencil).** Let $a$ be a Krasner direction of $F$. Then $a$ is transcendental over $K_0$, and $A_F(a) = K_0(c)$ for some $c \in F$ (Lemma 9.113.26).

1. $c$ is a Krasner direction, and $K_0(c)$ is algebraically closed in $F$.
2. If $F = K_0(c, d)$ for some $d \in F$, then $d$ is Krasner approximable over $L_c$. So $(c, d)$ is a Krasner pair of $F$. By Lemma 9.114.17 this does not depend on the choice of $d$.
3. Conversely, if $(c, d)$ is a Krasner pair of $F$, then $c$ is a Krasner direction.

So $F$ has a Krasner direction if and only if $F$ has a Krasner pair, or $F$ has a Krasner direction $c$ such that $K_0(c)$ is algebraically closed in $F$ and $F$ is not rational over $K_0(c)$. In the first case M($F$) holds by Corollary 9.100.15, relative to Lemma 9.100.5.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct. Lemma 9.113.26 uses [Ig51] and [Sa53]. The last sentence is relative to Lemma 9.100.5.

This statement is not in Lean.

*Proof.* Let $b$ be a witness for $a$. The field $K_0(a, b)$ has transcendence degree $2$ over $K_0$, so $a$ is transcendental over $K_0$. (1) By Lemma 9.113.26, $A_F(a) = K_0(c)$, and $a \in K_0(c) \setminus K_0$. Lemma 9.125.14 makes $c$ a direction with witness $b$. (2) Let $b$ be a witness for $c$. Put $V = K_0(c)$ and $E = V(b)$, so $F = V(d)$, and $F/E$ is finite and separable. Lemma 9.125.3 with $a = c$, $b' = b$ and $b = d$ makes $d$ Krasner approximable over $L_c$. (3) Take $E = F$ in Definition 9.125.10. For M($F$) in the first case, $(x, d, c)$ are data of T5-R (Lemma 9.114.19), and Corollary 9.100.15 applies to them. $\square$

The case "not rational" includes curves of positive genus over $K_0(c)$, and also curves of genus $0$ with no rational point over $K_0(c)$. Part E gives an explicit family of pencils of positive genus.

**Theorem 9.125.16 (the pencil obstruction).** Let $(c, d)$ be a generating pair of $F$ such that $d$ is weak over $L_c$. Then no element of $K_0(c)$ is a Krasner direction.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: the proof notes that $A_F(c) = K_0(c)$.

This statement is not in Lean.

*Proof.* An element of $K_0$ is not a direction, since then $K_0(a, b)$ would have transcendence degree at most $1$ over $K_0$. Let $a \in K_0(c) \setminus K_0$ be a direction with witness $b$. By Lemma 9.125.14, $c$ is a direction with witness $b$. The elements $c$ and $d$ are algebraically independent over $K_0$, so $K_0(c)$ is algebraically closed in $F = K_0(c)(d)$, and $A_F(c) = K_0(c)$. Theorem 9.125.15, part 2, for the direction $c$ then makes $d$ Krasner approximable over $L_c$. This is a contradiction. $\square$

**Corollary 9.125.17 (no direction in the coordinate pencils on R_bi).** Let $F$ lie in R_bi. Then no element of $K_0(t_1) \cup K_0(t_2)$ is a Krasner direction. For every bi-weak generating pair $(a, b)$ of $F$, for example in the orbit $\mathcal J$, no element of $K_0(a) \cup K_0(b)$ is a Krasner direction.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct. It uses no relative input.

This statement is not in Lean.

*Proof.* We have $\delta(F) = 2$, and neither order of $(t_1, t_2)$ is of kind K (Proposition 9.107.9, parts 1 and 2). So $t_1$ is weak over $L_{t_2}$ and $t_2$ is weak over $L_{t_1}$. Theorem 9.125.16 for the pairs $(t_2, t_1)$ and $(t_1, t_2)$ gives the first claim. For a bi-weak pair the same argument applies, by Definition 9.114.21, part 3. $\square$

If M($F$) fails, every generating pair of $F$ is bi-weak (Proposition 9.125.5). Then no element of any rational pencil of $F$ is a direction. This conditional form says nothing new, since a direction gives M($F$) anyway. The useful statements are Corollary 9.125.17, which is unconditional, and the dichotomy of Theorem 9.125.15. A new direction must lie in a maximal pencil over which $F$ is not rational.

### Part E. Artin-Schreier pencils

We now look for pencils over which $F$ is not rational. The subfields $E_g$ of Part C produce them.

**Proposition 9.125.18 (moves that stay in rational pencils).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$.

1. Let $H \in K_0[X]$ and $c \in K_0^\times$, and put $u = ct_2 + H(t_1)$. Then $u$ is a Krasner direction of $F$ if and only if $t_1$ is Krasner approximable over $L_u$. This holds whether or not $K_0(u, t_2)$ is dense in $F$.
2. Let $g$ be additive, let $\gamma \in K_0[Y]$ and $\kappa \in K_0$, and put $s = g(t_1) + g(\gamma(t_2)) + \kappa$. Put $t'_1 = t_1 + \gamma(t_2)$. Then $s \in K_0(t'_1)$ and $F = K_0(t'_1, t_2)$. So $s$ is a Krasner direction only if $t_2$ is Krasner approximable over $L_{t'_1}$, that is, only if $(t'_1, t_2)$ is a Krasner pair in the orbit $\mathcal J$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) Since $t_2 = (u - H(t_1))/c$, $F = K_0(u, t_1)$. If $t_1$ is weak over $L_u$, Theorem 9.125.16 for the pair $(u, t_1)$ shows that $u$ is not a direction. If $t_1$ is Krasner approximable over $L_u$, then $(x, t_1, u)$ are data of T5-R (Lemma 9.114.19), $(u, t_1)$ is a Krasner pair, and $u$ is a direction by Theorem 9.125.15, part 3. (2) By additivity $s = g(t'_1) + \kappa \in K_0(t'_1)$, and $F = K_0(t'_1, t_2)$. If $t_2$ is weak over $L_{t'_1}$, Theorem 9.125.16 for the pair $(t'_1, t_2)$ shows that $s$ is not a direction. The pair $(t_2, t'_1)$ is a de Jonquières move of $(t_2, t_1)$, so $(t'_1, t_2)$ is in the orbit. $\square$

So the moves of $E_g$ that lie in rational pencils of $F$ give only Krasner pairs of $F$. The next theorem gives pencils that are not rational.

**Theorem 9.125.19 (Artin-Schreier pencils).** Let $F = K_0(t_1, t_2)$ with $t_1$ and $t_2$ algebraically independent over $K_0$. Let $a \in K_0^\times$, and let $\beta \in K_0[Y]$ have degree $q \ge 2$ prime to $p$. For $p = 2$ this means that $q$ is odd, so $q \ge 3$. Put $g = X^p - aX$ and
$$s = g(t_1) + \beta(t_2) = t_1^p - at_1 + \beta(t_2).$$

1. Put $K = K_0(s)$, and let $\bar K$ be an algebraic closure of $K$. Then $F$ is the function field over $K$ of the curve $f(X, Y) = X^p - aX + \beta(Y) - s = 0$, and $f$ is irreducible in $\bar K[X, Y]$. The field $K$ is algebraically closed in $F$, and the function field $F\bar K$ has genus $(p - 1)(q - 1)/2 \ge 1$. In particular $F$ is not rational over $K$, and not rational over any $K_0(c)$ with $s \in K_0(c)$.
2. $s$ lies in no pencil $K_0(u)$ of a generating pair $(u, v)$ of $F$. So $s$ lies outside every orbit $\mathcal J$.
3. Put $E = K_0(s, t_2)$. Then $E = E_g$, $[F : E] = p$, and $F/E$ is separable. Put $E' = K_0(s, t_1)$. Then $E' = K_0(t_1, \beta(t_2))$, $[F : E'] = q$, and $F/E'$ is separable.
4. Let $F$ lie in R_bi for the data $(x, t_1, t_2)$. Then $E$ is dense in $F$ if and only if $\varphi(G_L)$ contains no $r \ne 0$ with $r^{p-1} = a$. $E'$ is dense in $F$ if and only if no $\tau \in G_{L_{t_1}}$ has $\hat\tau t_2 \ne t_2$ and $\beta(\hat\tau t_2) = \beta(t_2)$. The element $s$ is weak over $L$ and weak over $L_{t_1}$.
5. Let $F$ lie in R_bi. Then $s$ is a Krasner direction if $E$ is dense and $t_2$ is Krasner approximable over $L_s$, or if $E'$ is dense and $t_1$ is Krasner approximable over $L_s$. If $\beta(t_2)$ is Krasner approximable over $L_s$, then so are $t_1$ and $t_2$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct, with its cosmetic repairs, which we apply: $q \ge 3$ is automatic for $p = 2$, and $f$ is irreducible in $\bar K[X, Y]$ by Gauss's lemma. The genus formula is [Sti, Proposition 3.7.8] (see Notes and references). The research notes and the referee report also check the genus on specializations over finite fields, the report by full zeta functions for $22$ curves, among them $(p, q) = (2, 3)$. No proof depends on these computations.

This statement is not in Lean.

*Proof.* (1) The element $s$ is transcendental over $K_0$, since $f$ is not constant in $t_1$ and $t_2$. The field $F = K(t_1, t_2)$ has transcendence degree $1$ over $K$, and $(t_1, t_2)$ is a zero of $f$.

Absolute irreducibility. Choose $\lambda \in \bar K$ with $\lambda^{p-1} = a$, so $\lambda^p = a\lambda$. Put $X = \lambda X'$. Then $X^p - aX = a\lambda(X'^p - X')$, so $f = 0$ becomes $X'^p - X' = R(Y)$ with $R(Y) = (s - \beta(Y))/(a\lambda)$. $R$ is a polynomial of degree $q$ in $\bar K[Y]$, and $p \nmid q$. Over the rational function field $\bar K(Y)$, $R$ has one pole, at infinity, of order $q$. By [Sti, Proposition 3.7.8], $\bar K(Y, X')$ is an Artin-Schreier extension of $\bar K(Y)$ of degree $p$, with constant field $\bar K$ and genus $\frac{p-1}{2}(-2 + (q + 1)) = (p - 1)(q - 1)/2$. So $X'^p - X' - R(Y)$ is irreducible over $\bar K(Y)$. It is monic in $X'$, so by Gauss's lemma it is irreducible in $\bar K[X', Y]$, and so is $f$ in $\bar K[X, Y]$.

The function field. The kernel of $K[X, Y] \to F$, $(X, Y) \mapsto (t_1, t_2)$, is a prime ideal of height $1$ in a unique factorization domain, so it is principal. It contains the irreducible $f$, so it equals $(f)$, and $F$ is the fraction field of $K[X, Y]/(f)$.

$K$ is algebraically closed in $F$. The ring $F \otimes_K \bar K$ is a localization of the domain $\bar K[X, Y]/(f)$, so it is a domain. If $\theta \in F$ were algebraic over $K$ of degree $d \ge 2$, then $K(\theta) \otimes_K \bar K$ would have zero divisors, and it embeds in $F \otimes_K \bar K$. This is a contradiction.

Not rational. If $F = K(z)$, then $F\bar K = \bar K(z)$ has genus $0$. But $F\bar K$ is the Artin-Schreier field above, of genus $(p - 1)(q - 1)/2$. This number is at least $1$, since $q \ge 2$ for $p \ge 3$ and $q \ge 3$ for $p = 2$. If $s \in K_0(c)$ with $c \in F$, then $c$ is algebraic over $K$, so $c \in K$ and $K_0(c) = K$.

(2) Let $F = K_0(u, v)$ with $s \in K_0(u)$. By part 1, $K_0(u) = K$, and $F = K(v)$ is rational over $K$. This contradicts part 1.

(3) $E$ contains $s$ and $t_2$, so it contains $g(t_1) = s - \beta(t_2)$. Conversely $E_g$ contains $\beta(t_2)$ and $g(t_1)$, so it contains $s$. So $E = E_g$. Since $t_1$ is transcendental over $K_0(t_2)$, $[K_0(t_2)(t_1) : K_0(t_2)(g(t_1))] = \deg g = p$. The element $t_1$ is a root of $g(X) - g(t_1)$, whose derivative is $-a \ne 0$, so $F/E$ is separable. In the same way $E' = K_0(t_1, \beta(t_2))$, and $t_2$ is a root of $\beta(Y) - \beta(t_2)$, of degree $q$. Since $p \nmid q$, $\beta'$ is a nonzero polynomial, and $\beta'(t_2) \ne 0$. So $F/E'$ is separable.

(4) The roots of the additive polynomial $g$ are $0$ and the $r$ with $r^{p-1} = a$. Corollary 9.125.8, part 1, gives the criterion for $E$. The swapped data $(x, t_2, t_1)$ are data of T5-R with $\delta(F) = 2$ (Proposition 9.107.9, part 1), and Theorem 9.125.7 for them gives the criterion for $E'$. Weakness over $L$: $s = G(t_1)$ with $G = X^p - aX + \beta(t_2) \in L[X]$ and $G' = -a \ne 0$. The element $t_1$ is weak over $L$ (Proposition 9.107.9, part 2) and transcendental over $L$ (Lemma 9.107.6). Lemma 9.125.2 makes $s$ weak over $L$. Weakness over $L_{t_1}$: $s = G_2(t_2)$ with $G_2 = g(t_1) + \beta(Y)$, and $G_2' = \beta' \ne 0$. The same argument applies.

(5) The first claim is Definition 9.125.10, with the witness $t_2$ or $t_1$. Next, $E$ is rational over $K_0$ of finite index in $F$, so $(x, t_2, s)$ are data of T5-R with $\delta(E) = 2$ (Lemma 9.125.4, part 3), and $t_2$ is transcendental over $L_s$ (Lemma 9.107.6). If $t_1$ were algebraic over $L_s$, then $t_2$ would be algebraic over $L_s(t_1)$, since $\beta(t_2) = s - g(t_1)$, and so over $L_s$. So $t_1$ is transcendental over $L_s$ too. Now $w = \beta(t_2)$ with $\beta' \ne 0$, and $w = s - g(t_1)$ is a polynomial in $t_1$ over $L_s$ with derivative $a \ne 0$. Lemma 9.125.2, applied twice with $B = L_s$, gives the last claim. $\square$

**Proposition 9.125.20 (an Artin-Schreier direction and Question 9.114.24).** Let $F$ lie in R_bi, keep the notation of Theorem 9.125.19, and assume that $E = E_g$ is dense in $F$.

1. $(t_2, s)$ is a de Jonquières move of the generating pair $(t_2, g(t_1))$ of $E$, since $s = g(t_1) + \beta(t_2)$ with $\beta(t_2) \in K_0(t_2)$.
2. Either M($F$) holds, or the following hold: $E$ lies in R_bi for the pair $(t_2, g(t_1))$ in both orders, $E$ lies in (O), and $(t_2, g(t_1))$ is a bi-weak pair of $E$. In the second case, "$t_2$ is Krasner approximable over $L_s$" is exactly a negative answer to Question 9.114.24 (EI-J) for the field $E$, at the bi-weak pair $(t_2, g(t_1))$ and the move $(t_2, s)$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, with its repair, which we apply: the citation of Theorem 9.107.4 for "$E$ lies in (O)". Part 1 is elementary. Part 2 has the status of Corollary 9.125.6.

This statement is not in Lean.

*Proof.* (1) This is Definition 9.114.21, part 1, with $\alpha = \epsilon = 1$, $\beta = \beta(t_2)$ and $\gamma = 0$. (2) Let M($F$) fail. Then M($E$) fails (Theorem 9.125.9, part 1), and $E$ lies in R_bi for every generating pair, in both orders (Theorem 9.125.9, part 2). We have $\delta(E) = 2$ (Lemma 9.125.4), so Theorem 9.107.4 puts $E$ in (O). Neither order is of kind K (Proposition 9.107.9, part 2), so $(t_2, g(t_1))$ is bi-weak in $E$. Question 9.114.24 asks, for a field of (O) with $\delta = 2$, a bi-weak pair $(a', b)$ and a move $(a', b')$, whether $a'$ is weak over $L_{b'}$. With $a' = t_2$, $b = g(t_1)$ and $b' = s$, the claim follows. $\square$

So this route does not escape Question 9.114.24. It moves the question from $F$ to the subfields $E_g$, whose orbits reach pencils that no rational pencil of $F$ contains (Theorem 9.125.19, part 2). A positive answer to Question 9.114.24 on all of (O) would exclude every such direction with the witness $t_2$.

**Question 9.125.21 ((KD-AS)).** Let $F$ lie in R_bi. Are there $a \in K_0^\times$ and $\beta$ as in Theorem 9.125.19 such that, for $s = t_1^p - at_1 + \beta(t_2)$, one of the following holds?

1. $E_g$ is dense in $F$, and $t_2$ is Krasner approximable over $L_s$.
2. $K_0(t_1, \beta(t_2))$ is dense in $F$, and $t_1$ is Krasner approximable over $L_s$.

A positive answer for every field of R_bi proves R-CP3, relative to Lemma 9.100.5 (Theorem 9.125.11). The converse transfer for non-Möbius polynomials is open, so the question cannot be moved onto $w = \beta(t_2)$.

Status: an open question of this project from the cp3z research notes, checked by the referee report on them.

**Example 9.125.22 (an Artin-Schreier pencil at $p = 2$, $q = 3$).** Let $p = 2$, let $a \in K_0^\times$, and take $\beta(Y) = Y^3$. In characteristic $2$, $-a = a$, so
$$s = t_1^2 + at_1 + t_2^3, \qquad g = X^2 + aX.$$
This is the smallest case of Theorem 9.125.19, since $q$ must be odd.

The curve. Put $K = K_0(s)$. Here $\lambda^{p-1} = a$ gives $\lambda = a$, and $X = aX'$ gives $X^2 + aX = a^2(X'^2 + X')$. So $f = 0$ becomes
$$X'^2 + X' = R(Y), \qquad R(Y) = \frac{s + Y^3}{a^2}.$$
$R$ has degree $3$, which is odd, so it has one pole, at infinity, of order $3$. The genus of $F\bar K$ is $(2 - 1)(3 - 1)/2 = 1$. So $F\bar K$ is the function field of a curve of genus $1$ over $\bar K$. The field $K$ is algebraically closed in $F$, $F$ is not rational over $K$, and $s$ lies in no rational pencil of $F$.

The two subfields. $E = K_0(s, t_2) = K_0(t_2, t_1^2 + at_1)$ has index $2$ in $F$, and $F/E$ is separable, because the derivative of $X^2 + aX$ is $a \ne 0$. The roots of $X^2 + aX$ are $0$ and $a$. On R_bi, Corollary 9.125.8, part 2, with $e = 1$ and $f = a$ says: $E$ is dense in $F$ if and only if $a \notin \varphi(G_L)$. By Corollary 9.125.24, part 2, below, $ca \notin \varphi(G_L)$ for all but finitely many $c \in k^\times$. So after a scaling of $a$ by a constant, $E$ is dense. The field $E' = K_0(t_1, t_2^3)$ has index $3$ in $F$, and $F/E'$ is separable, because the derivative of $Y^3$ is $3Y^2 = Y^2$, which is nonzero at $t_2$. Let $\zeta \in k$ be a primitive cube root of unity. The roots of $Y^3 - t_2^3$ are $t_2$, $\zeta t_2$ and $\zeta^2t_2$. So $E'$ is dense in $F$ if and only if no $\tau \in G_{L_{t_1}}$ has $\hat\tau t_2 \in \{\zeta t_2, \zeta^2t_2\}$.

The direction question. On R_bi, $s$ is weak over $L$ and over $L_{t_1}$ (Theorem 9.125.19, part 4). The pair $(t_2, s)$ is a de Jonquières move of $(t_2, t_1^2 + at_1)$ in $E$. The element $s$ is a Krasner direction if $E$ is dense and $t_2$ is Krasner approximable over $L_s$, or if $E'$ is dense and $t_1$ is Krasner approximable over $L_s$. By Theorem 9.125.11, either gives M($F$). If M($F$) fails, the first is a negative answer to Question 9.114.24 for $E$ (Proposition 9.125.20). We know no field of R_bi on which to test this. Section 9.123 shows that the self-similar family of Section 9.110 has no seed, so the seed route gives no explicit field of R_bi.

### Part F. Exceptional polynomials are rare

**Proposition 9.125.23 (the image of $\varphi$ meets each line in a finite set).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. This holds on R_bi. For every $z \in \mathbb{M}^\times$, the set $\{c \in k : cz \in \varphi(G_L)\}$ is finite.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct. The notes state it on R_bi. The proof uses only $t_1 \in C_L$, which holds whenever $\delta(F) = 2$.

This statement is not in Lean.

*Proof.* Put $\gamma = \nu(z)$. Since $t_1 \in C_L$, the closure of $L^{ac}$, there is $\beta \in L^{ac}$ with $\nu(t_1 - \beta) > \gamma$. Let $\beta_1, \dots, \beta_n$ be the $L$-conjugates of $\beta$. For $\sigma \in G_L$, $\sigma\beta$ is one of the $\beta_i$. Since $\hat\sigma$ is isometric,
$$\nu\big(\varphi(\sigma) - (\sigma\beta - \beta)\big) = \nu\big(\hat\sigma(t_1 - \beta) - (t_1 - \beta)\big) > \gamma.$$
So $\varphi(G_L)$ lies in the union of the $n$ sets $B_i = \{w : \nu(w - (\beta_i - \beta)) > \gamma\}$. The valuation is trivial on $k^\times$. So for distinct $c, c' \in k$, $\nu(cz - c'z) = \gamma$, and $cz$ and $c'z$ do not lie in the same $B_i$. Hence at most $n$ values $c \in k$ have $cz \in \varphi(G_L)$. $\square$

**Corollary 9.125.24 (scaling avoids the exceptional set).** Keep the hypotheses of Proposition 9.125.23.

1. Let $g_0 = \sum_ia_iX^{p^i} \in K_0[X]$ with $a_0 \ne 0$, and for $c \in k^\times$ put $g_c(X) = g_0(X/c)$. Then $E_{g_c} = K_0(t_2, g_c(t_1))$ is dense in $F$ for all but finitely many $c \in k^\times$.
2. Let $p = 2$ and $e, f \in K_0^\times$. Then $cf/e \in \varphi(G_L)$ for only finitely many $c \in k^\times$.
3. $V = \varphi(G_L) \cap K_0$ is an additive subgroup of $K_0$, so it has exponent $p$. For every $\rho_0 \in K_0^\times$, $V \cap k\rho_0$ is finite.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct. Part 3 holds for every $p$.

This statement is not in Lean.

*Proof.* (1) $g_c$ is additive, its roots are $cR$, where $R$ is the finite set of the roots of $g_0$, and its linear coefficient is $a_0/c \ne 0$. By Corollary 9.125.8, part 1, $E_{g_c}$ is dense if and only if $\varphi(G_L) \cap cR = \{0\}$. Apply Proposition 9.125.23 with $z = r$ for each of the finitely many $r \in R \setminus \{0\}$. (2) This is Proposition 9.125.23 with $z = f/e$. (3) Let $\varphi(\sigma), \varphi(\eta) \in K_0$. The cocycle rule gives $\varphi(\sigma\eta) = \varphi(\sigma) + \hat\sigma\varphi(\eta) = \varphi(\sigma) + \varphi(\eta)$, since $\hat\sigma$ fixes $K_0$. Also $0 = \varphi(\sigma\sigma^{-1}) = \varphi(\sigma) + \hat\sigma\varphi(\sigma^{-1})$, so $\varphi(\sigma^{-1}) = -\hat\sigma^{-1}\varphi(\sigma) = -\varphi(\sigma)$, and $\varphi(\mathrm{id}) = 0$. Finiteness is Proposition 9.125.23 with $z = \rho_0$. $\square$

So every additive move, and every quadratic move at $p = 2$, can be moved off the exceptional set by a constant $c \in k^\times$, with only finitely many exceptions.

### Part G. The descending chain

Let $E \subseteq F$ be dense, with $K_0 \subseteq E$ and $F/E$ finite and separable.

**Proposition 9.125.25 (what stays fixed).**

1. $\hat E = \hat F$. So $E$ has the value group $\Gamma$, the residue field $k$, $[\hat E : \hat E^p] = p^m$ and $\tau(E) = \tau(F)$.
2. If $t_2 \in E$, then $S_L$ computed in $E$, that is, $\hat E \cap L^{sep}$, equals $S_L$.
3. Take henselizations inside $\hat F$. Then $F \subseteq E^h$ (Lemma 3.45.11), so $F^h = E^h$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) Density gives $\hat E = \hat F$. Lemma 9.1.2, part 4, gives the value group and the residue field, and Lemma 9.125.4, parts 1 and 2, gives the rest when $\delta(F) = 2$. In general $\tau$ depends only on the closure (Definition 9.8.1), since $F$ is algebraic over $E$ and each $\operatorname{cl}(u)$ is algebraically closed. (2) $\hat E \cap L^{sep} = \hat F \cap L^{sep}$. (3) $E \subseteq F \subseteq E^h$ gives $F^h \subseteq E^h$, and $E \subseteq F^h$ gives $E^h \subseteq F^h$. $\square$

Now fix $e \in K_0^\times$, put $\ell(X) = X^p + eX$, let $\ell^{(n)}$ be the $n$-fold composite of $\ell$, and put
$$y_n = \ell^{(n)}(t_1), \qquad E_n = K_0(t_2, y_n), \qquad n \ge 0.$$
So $y_0 = t_1$ and $E_0 = F$. The polynomial $\ell^{(n)}$ is additive of degree $p^n$, with linear coefficient $e^n \ne 0$. So $[E_{n-1} : E_n] = p$, and $F/E_n$ is separable, since $t_1$ is a simple root of $\ell^{(n)}(X) - y_n$. By Corollary 9.125.8, part 1, $E_n$ is dense in $F$ if and only if $\varphi(G_L)$ contains no nonzero root of $\ell^{(n)}$. For doubly inseparable data every $E_n$ is dense (Corollary 9.125.8, part 3).

**Proposition 9.125.26 (the intersection of the chain).** The intersection of all the $E_n$ is $U = K_0(t_2)$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct. It needs no density.

This statement is not in Lean.

*Proof.* Put $K = U$. The element $t_1$ is transcendental over $K$, $E_n = K(y_n)$, and $[K(t_1) : E_n] = \deg\ell^{(n)} = p^n$. Let $y$ lie in every $E_n$ with $y \notin K$. Then $y \in K(t_1)$ is transcendental over $K$, so $d = [K(t_1) : K(y)]$ is finite. But $K(y) \subseteq E_n$ gives $d = [K(t_1) : E_n][E_n : K(y)] \ge p^n$ for every $n$. This is impossible. $\square$

So the chain has no limit field of the class: its intersection has transcendence degree $1$ over $K_0$.

**Proposition 9.125.27 (monotone invariants).** Let $\delta(F) = 2$.

1. $\lambda_n = \operatorname{dist}(t_2, K_0(y_n))$ is finite and nonincreasing in $n$, and $\lambda_n \ge \operatorname{dist}(t_2, K_0)$, which is finite (Lemma 9.114.28).
2. Let $W_n$ be the set of the weak constants of $t_2$ over $L_{y_n}$. Then $W_n \subseteq W_{n+1}$, and every element of $W_n$ is at least $\lambda_n$.

So $\lambda_n$ converges, and so does $\inf W_n$ once $W_n$ is not empty.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) $y_{n+1} \in K_0(y_n)$, so $K_0(y_{n+1}) \subseteq K_0(y_n)$, and the distance can only decrease. $K_0 \subseteq K_0(y_n)$ gives the lower bound. $E_n$ is rational of finite index in $F$, so Lemma 9.125.4, part 3, gives $t_2 \notin L_{y_n}$ and $\lambda_n < \infty$. (2) $L_{y_{n+1}} \subseteq L_{y_n}$, so Lemma 9.101.11 gives $W_n \subseteq W_{n+1}$. Let $D \in W_n$. Each $\alpha \in K_0(y_n)$ has $\kappa_{L_{y_n}}(\alpha) = -\infty$, so $\nu(t_2 - \alpha) \le D$. Hence $D \ge \lambda_n$. Each $W_n$ is an up-set of real numbers, so $\inf W_n$ is nonincreasing and bounded below by $\operatorname{dist}(t_2, K_0)$. $\square$

**Proposition 9.125.28 (the doubly inseparable chain keeps kind N in both orders).** Let $(x, t_1, t_2)$ be doubly inseparable data of T5-R, so $S_L = L$ and $S_{L_{t_1}} = L_{t_1}$ (Proposition 9.107.11, part 4). Let $n \ge 1$. Then $E_n$ is dense in $F$, $(x, y_n, t_2)$ and $(x, t_2, y_n)$ are data of T5-R for $E_n$ with $\delta(E_n) = 2$, and:

1. $S_L$ computed in $E_n$ is $L$;
2. $S_{L_{y_n}} = \hat F \cap L_{y_n}^{sep}$ is $L_{t_1}$.

Neither field is dense in $\hat F$, so both orders of the pair $(t_2, y_n)$ of $E_n$ are of kind N. The order $t_2$ over $L_{y_n}$ has $S_{L_{y_n}} = L_{y_n}$ if and only if $t_1 \in L_{y_n}$, that is, if and only if $t_1 \in K_0(y_n)^h$. By Lemma 9.125.12, neither $y_n$ nor $t_2$ is a Krasner direction of $E_n$ or of $F$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: the last sentence cites Lemma 9.125.12 only.

This statement is not in Lean.

*Proof.* Density is Corollary 9.125.8, part 3, and the data come from Lemma 9.125.4, part 3. (1) This is Proposition 9.125.25, part 2. (2) $L_{y_n} \subseteq L_{t_1}$, so $L_{y_n}^{sep} \subseteq L_{t_1}^{sep}$, and $S_{L_{y_n}} \subseteq \hat F \cap L_{t_1}^{sep} = S_{L_{t_1}} = L_{t_1}$. Conversely, $t_1$ is a simple root of $\ell^{(n)}(X) - y_n \in L_{y_n}[X]$, so it is separable algebraic over $L_{y_n}$. The field $L_{y_n}(t_1)$ is finite over a complete field, so it is complete [EP]. It contains $K_0(t_1)$ and lies in $L_{t_1}$. So $L_{y_n}(t_1) = L_{t_1}$, and this field is separable algebraic over $L_{y_n}$ and lies in $\hat F$. So $L_{t_1} \subseteq S_{L_{y_n}}$. The field $L$ is closed and $t_1 \notin L$, and $L_{t_1}$ is closed and $t_2 \notin L_{t_1}$ (Lemma 9.107.6 in both orders). So neither field is dense in $\hat F$. The field $L_{y_n}(t_1)$ equals $L_{y_n}$ if and only if $t_1 \in L_{y_n}$. In rank one, $K_0(y_n)^h$ is the set of the elements of $L_{y_n}$ that are separable algebraic over $K_0(y_n)$ (Lemma 3.45.11 and the text before its proof), and $t_1$ is separable algebraic over $K_0(y_n)$. This gives the henselization claim. The last sentence is Lemma 9.125.12 for $E_n$ and for $F$, since $\hat E_n = \hat F$. $\square$

**Remark 9.125.29 (why the chain gives no contradiction).** This is an analysis, not a theorem.

1. Along the chain M can only fail at every level: M($E_n$) implies M($F$) when $E_n$ is dense (Theorem 9.125.7, part 3). The converse, M($F$) implies M($E_n$), is an instance of Question 3.59.15, with the base $E_n$ and the field $F$, since $E_n \subseteq F \subseteq E_n^h$ (Proposition 9.125.25, part 3) and $F/E_n$ is finite. Question 3.59.15 is open.
2. The valued field invariants are constant along the chain (Proposition 9.125.25).
3. The intersection is a pencil, not a field of the class (Proposition 9.125.26).
4. The invariants of Proposition 9.125.27 are monotone and bounded, so they converge. We do not know whether they strictly decrease. A strictly decreasing sequence of real numbers gives no contradiction by itself.
5. A direction of $E_n$ is a direction of $F$ (Lemma 9.125.13), but not conversely. So the chain only shrinks the supply of directions.

Status: an analysis from the cp3z research notes, checked by the referee report on them.

### Part H. Kind N and the quadratic move at $p = 2$

**Proposition 9.125.30 ($F$ meets the perfect hull of $L'_2$ only in $U$).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$, and let the order $(t_1, t_2)$ be of kind N. Then
$$F \cap L_2'^{1/p^\infty} = U.$$
In particular $F \cap L'_2 = U$, and $F \cap F_\infty = U$ for the tower $F_\infty$ of Theorem 9.103.19.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct. The statement is about the perfect hull $L_2'^{1/p^\infty}$, which is not closed. Its closure, the closed perfect hull $P(L'_2)$, contains $\hat F$ (Theorem 9.103.19, part 4), and so it contains all of $F$. The proposition says nothing about $P(L'_2)$.

This statement is not in Lean.

*Proof.* Theorem 9.103.19 applies, since its hypotheses hold: $\partial_1$ is not continuous (Proposition 9.107.2), and $A(U)$ is not dense in $\hat F$ (Proposition 9.107.8, part 1, since $S_L$ is not dense in kind N). By its part 1, $t_1$ is transcendental over $L'_2$. We have $U \subseteq L \subseteq L'_2$, so $U$ lies in the left side. Let $y \in F \cap L_2'^{1/p^j}$ with $y \notin U$. The field $U$ is algebraically closed in $U(t_1) = F$, so $y$ is transcendental over $U$, and $t_1$ is algebraic over $U(y)$. Let $Q \in U(y)[X]$ be nonzero with $Q(t_1) = 0$. Raise the coefficients of $Q$ to the power $p^j$. This gives a nonzero polynomial over $U^{p^j}(y^{p^j}) \subseteq L'_2$ with the root $t_1^{p^j}$. So $t_1^{p^j}$ is algebraic over $L'_2$, and so is $t_1$. This is a contradiction. For the last claim, $F_\infty = \bigcup_jF_j$ with $F_j = \hat F \cap L_2'^{1/p^j}$, so $F_\infty \subseteq L_2'^{1/p^\infty}$, and $U \subseteq L'_2 = F_0 \subseteq F_\infty$. $\square$

So in kind N the purely inseparable structure of $\hat F$ over $L'_2$ does not show on $F$ itself. A direction must come from a pencil on which this structure does not act. By Lemma 9.125.12 the pencil must have a dense separable part.

**Proposition 9.125.31 (the quadratic move at every ratio).** Let $p = 2$, and let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. Let $e, f, c \in K_0^\times$, put $h = eX^2 + fX$, $u = ct_2 + h(t_1)$ and $\rho = f/e$.

1. $u$ is a Krasner direction of $F$ if and only if $t_1$ is Krasner approximable over $L_u$.
2. If $t_2$ is Krasner approximable over $L_u$, then $u$ is a Krasner direction.
3. If $\rho \in \varphi(G_L)$, then $E = K_0(t_2, u)$ is not dense in $F$. So $t_2$ is then never a witness for $u$, but $u$ can still be a direction with the witness $t_1$.
4. For all but finitely many $c' \in k^\times$, $c'\rho \notin \varphi(G_L)$.

Status: a result of this project from the cp3z research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.125.18, part 1, with $H = h$. (2) The data $(x, t_1, u)$ are data of T5-R (Corollary 9.114.20), so $t_1$ is transcendental over $L_u$ (Lemma 9.107.6). Now $t_2 = (u - h(t_1))/c$ is a polynomial in $t_1$ over $L_u$ with derivative $f/c \ne 0$, since $h' = f$ in characteristic $2$. Lemma 9.125.2 with $B = L_u$ and $v = t_1$ makes $t_1$ Krasner approximable over $L_u$. Lemma 9.119.19, part 1, gives the same, since $f \ne 0$. Part 1 then applies. (3) $E = E_h$, and Corollary 9.125.8, part 2, applies. (4) This is Corollary 9.125.24, part 2. $\square$

So the exceptional ratio is no obstruction to (KD). The direction property of $u$ is the Krasner pair question for $(u, t_1)$, at every ratio. Section 9.119 gives the converse of part 2 at the ratios outside $\varphi(G_L)$.

**Corollary 9.125.32 (a known case of the converse transfer).** Keep the hypotheses of Proposition 9.125.31, and assume that $\rho \notin \varphi(G_L)$. Then $t_2$ is Krasner approximable over $L_u$ if and only if $t_1$ is. So $u$ is a Krasner direction if and only if $t_2$ is Krasner approximable over $L_u$.

Status: a consequence of Theorem 9.119.22, from the referee report on the cp3z research notes. Theorem 9.119.22, parts 1 to 3 and 5, and the first sentence of part 4, hold in the Setting of Part E of Section 9.119, with no design. This is the converse of Lemma 9.125.2 for $B = L_u$, $v = t_1$ and $g(X) = (u - h(X))/c$.

This statement is not in Lean.

*Proof.* The hypotheses are those of the Setting of Part E of Section 9.119, with $K = L_u$. By Theorem 9.119.22, part 4, some $\tau \in G_K$ has $\varphi_1(\tau) = \rho$ if and only if some $\sigma \in G_L$ has $\varphi(\sigma) = \rho$. There is no such $\sigma$, so there is no such $\tau$, and part 2 gives $r(\rho) < \infty$. Part 3 then says that $t_2$ is Krasner approximable over $K$ if and only if $t_1$ is. Proposition 9.125.31, part 1, gives the last claim. $\square$

At a ratio in $\varphi(G_L)$, and for additive $h$ of degree $p^r$ with $r \ge 1$ in general, the converse transfer stays open (Section 9.119, "What stays open", item 4).

### What stays open

1. (KD). Does every field of R_bi have a Krasner direction? By Theorem 9.125.15 this splits in two. Part (a) is a Krasner pair of $F$, which is (R-CP3-J) and (R-CP3-gen) of Section 9.114. Part (b) is a direction $c$ such that $K_0(c)$ is algebraically closed in $F$ and $F$ is not rational over $K_0(c)$. Only part (b) is new. We know no $c$ with $S_{L_c}$ dense in $\hat F$ (Lemma 9.125.12) and $K_0(c)$ not a rational pencil of $F$.
2. (KD-AS), Question 9.125.21. For some $a$ and $\beta$, is $t_2$ Krasner approximable over $L_s$ with $E_g$ dense, or $t_1$ Krasner approximable over $L_s$ with $K_0(t_1, \beta(t_2))$ dense? If M($F$) fails, each instance with the witness $t_2$ is a negative answer to Question 9.114.24 for $E_g$ (Proposition 9.125.20).
3. The converse of Theorem 9.125.11 (item O2 of the research notes; this is not the class (O2)). Does M($F$) give a Krasner direction, or a Krasner pair? Until this is known, (KD) is only a sufficient condition for R-CP3. No certificate for a failure of M is known.
4. The converse transfer (item O5 of the research notes). For $g' \ne 0$ and $v$ Krasner approximable over $B$, is $g(v)$ Krasner approximable over $B$? It is known for Möbius maps (Lemma 9.101.12) and for $p = 2$, $h = eX^2 + fX$ at a ratio outside $\varphi(G_L)$ (Corollary 9.125.32). It is open at an exceptional ratio, for additive $h$ of degree $p^r$ with $r \ge 1$ in general, and for the non-additive $\beta$ of (KD-AS). A positive answer would let (KD-AS) be asked for $w = \beta(t_2)$.
5. The descending chain. Is there an invariant that strictly decreases along $E_n$ and gives a contradiction? Question 3.59.15 (descent of M inside the henselization) is open. Even a positive answer would only make M constant along the chain (Remark 9.125.29).
6. Test fields. No explicit field of R_bi is known. Section 9.123 shows that the self-similar family has no seed, so (KD) and (KD-AS) cannot yet be tested on an example.

### Exercises

1. Show that a Krasner pair $(a, b)$ of $F$ is a Krasner direction $a$ with witness $b$. *Hint:* take $E = F$ in Definition 9.125.10.
2. Check the identity $D(X, X) = g'(X)Q(X)^2$ of Lemma 9.125.2 for $g = (\alpha X + \beta)/(\gamma X + \epsilon)$. *Hint:* $D(X, X) = \alpha\epsilon - \beta\gamma$, and $g' = (\alpha\epsilon - \beta\gamma)/(\gamma X + \epsilon)^2$.
3. Let $p = 2$ and $h = eX^2 + fX$. Show that $h(z) = ez(z + \rho)$ with $\rho = f/e$, and that the roots of $h$ are $0$ and $\rho$. *Hint:* $-\rho = \rho$ in characteristic $2$.
4. In Example 9.125.22, specialize $s$ to $0$ and $a$ to $1$. Count the points of the curve $X'^2 + X' = Y^3$ over $\mathbb{F}_2$ and over $\mathbb{F}_4$, with one point at infinity. Show that the counts are $3$ and $9$, and deduce that this curve does not have genus $0$. *Hint:* a smooth projective curve of genus $0$ over $\mathbb{F}_q$ has $q + 1$ points.
5. Show that $[E_{n-1} : E_n] = p$ in Part G. *Hint:* $y_{n-1}$ is transcendental over $U$, and $y_n = \ell(y_{n-1})$ with $\deg\ell = p$.
6. Show that $\varphi(\sigma^{-1}) = -\hat\sigma^{-1}\varphi(\sigma)$ for every $\sigma \in G_L$. *Hint:* use the cocycle rule with $\eta = \sigma^{-1}$.
7. Let $(c, d)$ be a generating pair of $F$. Show that $K_0(c)$ is algebraically closed in $F$. *Hint:* $F = K_0(c)(d)$ with $d$ transcendental over $K_0(c)$.

### What this section does not prove

1. It does not prove R-CP3, Target T5 or $\mathrm{Res}(p, 4)$ (Conjecture 2.2.2). It does not decide whether R_bi is empty, or whether M holds on R_bi.
2. It does not show that R-CP3 implies (KD). (KD) is a sufficient condition only.
3. It does not prove the converse transfer beyond Lemma 9.101.12 and Corollary 9.125.32.
4. It does not decide Question 9.114.24, Question 9.125.21 or Question 3.59.15.
5. It does not produce a field of R_bi, with or without a Krasner direction.
6. It does not claim that the closed perfect hull $P(L'_2)$ meets $F$ in $U$. That is false, since $P(L'_2)$ contains $\hat F$ in kind N. Proposition 9.125.30 is about the perfect hull $L_2'^{1/p^\infty}$ only.
7. It does not edit Sections 9.100, 9.114 or 9.119.
8. It does not formalize any statement in Lean.

### The next step

The new territory of (KD) is the maximal pencils over which $F$ is not rational. The Artin-Schreier pencils of Part E are the first explicit family. The first task is to study the Galois action of $G_{L_s}$ on $\hat F$ for $s = t_1^p - at_1 + \beta(t_2)$, and to ask whether $S_{L_s}$ is dense in $\hat F$, which Lemma 9.125.12 requires. The second task is the converse transfer for $\beta$, which would let one test $\beta(t_2)$ in place of $t_2$. A test field of R_bi would make both questions concrete. By Section 9.123 such a field must come from a base with an infinite graded chain, or from outside the seed route.

### Status

- All the numbered results of this section are new in this handbook. They are results of this project from the cp3y and cp3z research notes, checked by the referee reports on them, and Proposition 9.125.5 is from the cp3x research notes, checked by the referee report on them. The reports found every claim used here correct. We state only the results that the reports list as safe for the handbook.
- The repairs of the referee reports, which we apply: (KD) is stated as a sufficient condition for R-CP3, never as equivalent to it, and the converse is open; Theorem 9.125.11 and Theorem 9.125.15 cite Corollary 9.100.15; the dependency list of Lemma 9.100.5 is completed (Remark 9.125.1); the clause on $w = 0$ in Lemma 9.125.2 is dropped; the hypotheses of Theorem 9.103.19 are named in Theorem 9.125.7 and Proposition 9.125.30; Lemma 9.125.12 credits Proposition 9.105.7 and Lemma 9.11.1; Proposition 9.125.20 cites Theorem 9.107.4; the sentence after Proposition 9.125.28 cites Lemma 9.125.12 only; Proposition 9.125.30 is stated for the perfect hull $L_2'^{1/p^\infty}$ and not for the closed perfect hull; Theorem 9.119.22 is cited as a statement of the general Setting of Part E, and its part 3 as a known case of the converse transfer; the inputs of Proposition 9.125.5 are listed.
- Relativity. Theorem 9.125.11, the last sentence of Theorem 9.125.15, and Question 9.125.21 as a route to R-CP3 are relative to Lemma 9.100.5, through Corollary 9.100.15. Proposition 9.125.5, part 2, Corollary 9.125.6, Theorem 9.125.9, part 2, and Proposition 9.125.20, part 2, are relative to Lemma 9.100.5 and to the inputs of Theorem 9.7.2 and Theorem 9.10.16, part 1. Theorem 9.125.15 uses Lemma 9.113.26, which uses [Ig51] and [Sa53]. Theorem 9.125.19 uses [Sti, Proposition 3.7.8].
- Results with no relative input: Lemmas 9.125.2 to 9.125.4, Proposition 9.125.5, part 1, Theorem 9.125.7, Corollary 9.125.8, Theorem 9.125.9, parts 1 and 3, Lemmas 9.125.12 to 9.125.14, Theorem 9.125.15, parts 1 to 3, Theorem 9.125.16, Corollary 9.125.17, Proposition 9.125.18, Theorem 9.125.19, Proposition 9.125.20, part 1, Proposition 9.125.23, Corollary 9.125.24, Propositions 9.125.25 to 9.125.28, Propositions 9.125.30 and 9.125.31, and Corollary 9.125.32.
- The research notes and the referee reports check some identities and the genus of Theorem 9.125.19 by exact computation over finite fields. No proof depends on these computations.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean. Lemma 9.100.5 is the named hypothesis `LemmaQFChoices` in Lean.
- No outside expert has read this section.

### Notes and references

Section 9.114 asked for a Krasner pair of $F$ and found that the moves of the orbit do not change the kind of the untouched order. This section allows the pair to generate a dense subfield over which $F$ is finite and separable. The completion principle carries M up along such a step, so the existence of a Krasner direction for every field of R_bi is a sufficient condition for R-CP3. The separable rational transfer is the main tool: a Newton polygon argument finds, for each good approximant of $g(v)$, a unique nearby root of $g(X) = \beta$, and local injectivity of $g$ controls its conjugates. The exceptional set of a polynomial is read off from the Galois action of $G_L$ on $t_1$, and the tower of Theorem 9.103.19 extends the argument to kind N. The new pencils come from Artin-Schreier curves: over $K_0(s)$ the field $F$ is the function field of a curve of positive genus, so $s$ lies in no rational pencil and outside every orbit. A direction of this form with the witness $t_2$ meets Question 9.114.24 again, now for a subfield.

The genus of an Artin-Schreier extension is a classical fact: H. Stichtenoth, Algebraic Function Fields and Codes, second edition, Springer, 2009, Proposition 3.7.8, in Theorem 9.125.19 and Example 9.125.22. We cite it as [Sti].

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a finite extension of a complete field of rank one is complete, and the valuation has one extension to it, in Lemma 9.125.4, Theorem 9.125.7 and Proposition 9.125.28.
- [Ig51] J. Igusa, On a theorem of Lueroth, Mem. Coll. Sci. Univ. Kyoto Ser. A Math. 26 (1951), 251-253. Used: only through Lemma 9.113.26, in Theorem 9.125.15.
- [Sa53] P. Samuel, Some remarks on Lüroth's theorem, Mem. Coll. Sci. Univ. Kyoto Ser. A Math. 27 (1953), 223-224. Used: only through Lemma 9.113.26, in Theorem 9.125.15.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: only through Lemma 9.100.5 (Theorem 3, through Volume 5, Corollary 4.5.6), in Remark 9.125.1 and the results relative to Lemma 9.100.5.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: only through Lemma 9.100.5 (Theorem 1.1, through Volume 5, Corollary 4.5.6), in Remark 9.125.1 and the results relative to Lemma 9.100.5.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: only through Lemma 9.100.5 (Theorems 14.2 and 20.3) and Corollary 9.100.15 (Theorems 7.2 and 7.5), in Remark 9.125.1.

Cross-references: Section 2.2 (Conjecture 2.2.2), Section 3.45 (Lemmas 3.45.8 and 3.45.11, Theorem 3.45.12), Section 3.59 (Question 3.59.15), Chapter 4 (Theorem 4.6.15, Remark 4.6.17), Section 9.1 (Definition 9.1.1, Lemma 9.1.2), Section 9.7 (Theorem 9.7.2), Section 9.8 (Definition 9.8.1, Lemma 9.8.2), Section 9.10 (Theorem 9.10.16), Section 9.11 (Lemma 9.11.1), Section 9.20 (Proposition 9.20.6), Section 9.46 (Corollary 9.46.4), Section 9.100 (Lemma 9.100.5, Corollary 9.100.15), Section 9.101 (Definition 9.101.1, Lemmas 9.101.3, 9.101.11 and 9.101.12), Section 9.103 (Theorem 9.103.19), Section 9.105 (Propositions 9.105.6 and 9.105.7, Definition 9.105.30, Corollary 9.105.53), Section 9.107 (Lemmas 9.107.1 and 9.107.6, Propositions 9.107.2, 9.107.8, 9.107.9 and 9.107.11, Theorem 9.107.4, Definition 9.107.7), Section 9.110, Section 9.113 (Lemma 9.113.2, Theorems 9.113.4 and 9.113.5, Lemma 9.113.26), Section 9.114 (Lemmas 9.114.17, 9.114.19, 9.114.28 and 9.114.29, Corollary 9.114.20, Definition 9.114.21, Question 9.114.24), Section 9.119 (Lemma 9.119.19, Theorem 9.119.22, Proposition 9.119.24, Remark 9.119.25), Section 9.123.
