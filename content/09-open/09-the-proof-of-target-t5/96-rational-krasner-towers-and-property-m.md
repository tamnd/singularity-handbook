---
title: "Rational Krasner towers and property M"
nodes: []
sources: [Mat, EP, Stacks, EGA4, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Rational Krasner towers and property M

Section 9.92 proves M($F_{ex}$) for $m = 2$. Its proof uses much of Sections 9.87 and 9.90: the residue map $\rho$, fine pairs, condition (H1b), and the additive form $b_n + P(w)$ of the conjugates of the approximants $b_n$. This section shows that much less is needed. The proof needs a sequence of algebraic approximants $b_n$ of $t_1$ over $U = K_0(t_2)$ with three properties. Each field $V_n = U(b_n)$ is a rational function field in one variable over $K_0$. The valuation of $U$ has only one extension to $V_n$. The approximant $b_n$ is closer to $t_1$ than to each of its own conjugates over $U$. We call such a sequence a rational Krasner tower (Definition 9.96.1).

The main result is Target T* (Theorem 9.96.14). Let $F$ be a field of the data of T5-R with $m \ge 2$, and assume that $t_1$ has a rational Krasner tower over $K_0(t_2)$. Then M($F$) holds. The proof does not go through Theorem 9.87.9 and Section 9.90. It goes directly to the isolation criterion, Theorem 9.87.5. It writes down $m + 2$ elements of $T \cap F$ that generate the maximal ideal of a special state $T$: the chart parameters $y_1, \dots, y_m \in K_0$, a lift $g$ of the chart coordinate $\xi$ by Lagrange interpolation, and the element $f = \Phi(t_1)/(\pi\varpi')$. Then $S = T \cap F$ is a regular local ring, and the problem descends to $S$, because the monomial parameters lie in $K_0 \subseteq F$.

We prove these things.

- A rational Krasner tower needs no distance condition on its generators (Lemma 9.96.8). Its uniqueness condition (R2) is the irreducibility of one polynomial over the henselization of $U$ (Lemma 9.96.4), and it bounds all distances between the conjugates of $b_n$ (Lemma 9.96.6).
- The chart states of the levels $V_n$ are quasi-finite over $U$, in the sense that $R_V$ is the localization of the integral closure in $V_n$ of a finitely generated algebra inside $U$ (Proposition 9.96.10). The proof uses Zariski's Main Theorem.
- The element $f$ is $\omega$ times a unit (Proposition 9.96.11), and each element of that integral closure has a lift to $T \cap F$ by Lagrange interpolation (Proposition 9.96.13).
- Target T* (Theorem 9.96.14), and two variants: one without (R2) (Theorem 9.96.18) and one with $V_n$ rational over a subfield $K_n$ of $U$ in place of $K_0$ (Theorem 9.96.19).
- The conjugate places of $G_n$ have a center on $T$ exactly when they dominate $T$ (Proposition 9.96.17).
- $F_{ex}$ has a rational Krasner tower for every $m \ge 2$ (Proposition 9.96.21). So M($F_{ex}$) holds for every $m \ge 2$, and $F_{ex}$ is not in (O) (Corollary 9.96.22).
- A field of the data of T5-R with a rational Krasner tower lies in the Krasner class $\mathcal K_i$, or it satisfies (C) (Proposition 9.96.24).

Section 9.97 shows that the field of Theorem 9.58.7 has a rational Krasner tower too. This section does not prove CP2'. It reduces CP2' to the existence of rational Krasner towers, in the relative form, on the fields of $\mathcal K_i$ (Remark 9.96.25).

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the valued function fields of Definition 3.45.1, the states of Definition 3.45.2 with the rules (U), (C) and (D), and property M of Definition 3.45.3. We use the problems of the Setting of Section 9.86, the phrase "a state solves a problem", and the set $\operatorname{Ext}(F)$. For a finite extension $K'$ of $K$ inside the henselization of $K$, SD($K'/K$) is the descent statement of Definition 14.17.13, as it is recalled in the text before Proposition 9.86.6. We use the local rings, centers and domination of the Setting of Section 9.87.

Setting (H). Let $m \ge 2$. Let $K_0 = k(x_1, \dots, x_m)$ with the monomial valuation, where the values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. So $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i) \cong \mathbb{Z}^m$, and $\Gamma$ is dense in $\mathbb{R}$, because $m \ge 2$. Let $F = K_0(t_1, t_2)$ have transcendence degree $m + 2$ over $k$, with a valuation $\nu$ of rank one and residue field $k$ that extends the valuation of $K_0$, such that $F/K_0$ is immediate. Put $U = K_0(t_2)$. We assume that $t_1$ is transcendental over $U$, so $F = U(t_1)$.

The data of T5-R give Setting (H), in either order of the generators $t_1, t_2$, when $m \ge 2$ (Lemma 9.1.2, parts 1 to 3). For $m = 1$ the class of T5-R is empty (Theorem 9.2.4, part 2), so the results below say nothing new for $m = 1$.

The fields. We fix an algebraically closed field $\Omega$ that contains the henselization $F^h$, with a valuation $\bar\nu$ that extends the valuation of $F^h$, as in the Setting of Section 9.87. This $\Omega$ is not the field $\hat F$ of Definition 9.1.1. For a subfield $E \subseteq \Omega$ we write $h(E) = h_\Omega(E)$ for the henselization of $E$ inside $\Omega$ (Section 3.52). We write $U^{ac}$ for the algebraic closure of $U$ in $\Omega$. Since $F/K_0$ and $F^h/F$ are immediate, each field between $K_0$ and $F^h$ has the value group $\Gamma$ and the residue field $k$.

Facts on henselizations. We use facts (a) and (b) of Section 3.45. Fact (a) gives the henselization by a universal property: a valued field embeds in exactly one way, respecting the valuations, into each henselian valued extension. Fact (b) says in particular that a henselian valuation has exactly one extension to an algebraic closure. An algebraically closed valued field, such as $\Omega$, is henselian.

Valuations. A valuation of an algebraic extension of $U$ that extends $\nu|_U$ has rank one. We normalize it so that it agrees with $\nu$ on $U$. Then it takes real values, and two such valuations are equivalent if and only if they are equal. We use this without comment.

### Part A. Rational Krasner towers

The definition collects what the proof of Section 9.92 uses about the approximants $b_n$ of $F_{ex}$, with the additive form removed.

**Definition 9.96.1 (rational Krasner tower).** Assume Setting (H). A *rational Krasner tower* (RKT) for $t_1$ over $U$ is a sequence $(z_n, b_n)_{n \ge 1}$ with the following properties.

- (R0) $z_n \in F^h$, and $z_n$ is transcendental over $K_0$.
- (R1) $U \subseteq V_n := K_0(z_n)$, $b_n \in V_n$, and $V_n = U(b_n)$.
- (R2) $\nu|_U$ has exactly one extension to $V_n$.
- (R3) $\nu(t_1 - b_n) > \kappa_n$, where $\kappa_n$ is the largest value $\bar\nu(b_n - \sigma(b_n))$ over the $U$-embeddings $\sigma \ne \mathrm{id}$ of $V_n$ into $\Omega$. We put $\kappa_n = -\infty$ if $V_n = U$.
- (R4) $\nu(t_1 - b_n) \to \infty$ as $n \to \infty$.

Status: a definition of this project, checked by the referee report on it. An earlier form of the definition also asked that the distance of $z_n$ to $K_0$ be finite. Lemma 9.96.8 shows that this is not needed, and we leave it out.

Lean: not yet formalized. A Lean plan exists: the data (R0) to (R4) are hypotheses of the assembly theorem for Theorem 9.96.14.

Both $U$ and $V_n$ have transcendence degree $m + 1$ over $k$, and $V_n$ is finitely generated over $U$. So $V_n/U$ is finite. Since $V_n = U(b_n)$, a $U$-embedding $\sigma$ of $V_n$ is the inclusion if and only if $\sigma(b_n) = b_n$.

**Remark 9.96.2 (Lüroth's theorem gives (R0) and (R1)).** Let $r \in F^h$ be transcendental over $K_0$ with $U \subseteq K_0(r)$, and let $b \in K_0(r)$. Then $U(b)$ is a field with $K_0 \subsetneq U(b) \subseteq K_0(r)$. By Lüroth's theorem, which holds over any base field, $U(b) = K_0(z')$ for some $z' \in U(b) \subseteq F^h$, and $z'$ is transcendental over $K_0$. So (R0) and (R1) hold for $(z', b)$. Also, if $\nu|_U$ has exactly one extension to $K_0(r)$, then it has exactly one extension to $U(b)$, because each extension to $U(b)$ extends further to $K_0(r)$ (Chevalley's extension theorem, [EP, Section 3.1]). So (R2) passes from $K_0(r)$ to $U(b)$.

Status: a result of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: the assembly takes (R0) to (R4) as hypotheses, so this remark is not part of it.

For the rest of this part fix $n$, and write $z = z_n$, $b = b_n$, $V = V_n$, $\kappa = \kappa_n$ and $N = [V : U]$. Let $\Phi \in U[X]$ be the minimal polynomial of $b$ over $U$. It has degree $N$. Put $G = V(t_1)$.

**Lemma 9.96.3 (separability and the embeddings).** Assume Setting (H), and (R0) and (R1) for the index $n$.

1. $\Phi$ is irreducible over $F$. So $[G : F] = N$ and $G = F(b)$.
2. $\Phi$ is separable, so it has $N$ distinct roots $\beta$ in $\Omega$.
3. $G \subseteq F^h$, so $G \in \operatorname{Ext}(F)$.
4. For each root $\beta$ of $\Phi$ there is exactly one $U$-embedding $\sigma_\beta \colon V \to \Omega$ with $\sigma_\beta(b) = \beta$, and exactly one $F$-embedding $\tau_\beta \colon G \to \Omega$ with $\tau_\beta(b) = \beta$. We have $\tau_\beta|_V = \sigma_\beta$. These are all the $U$-embeddings of $V$ and all the $F$-embeddings of $G$ into $\Omega$.

Status: a result of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: standard field theory, used in the assembly through the RKT hypotheses.

*Proof.* 1. The field $U$ is algebraically closed in the purely transcendental extension $U(t_1) = F$. The coefficients of a monic factor of $\Phi$ over $F$ are polynomials in roots of $\Phi$. So they are algebraic over $U$, and they lie in $F$, hence in $U$. Since $\Phi$ is irreducible over $U$, it is irreducible over $F$. So $[F(b) : F] = N$. Also $F(b) = U(t_1, b) = V(t_1) = G$.

2. We have $b \in V \subseteq F^h$, and $F^h/F$ is separable algebraic (fact (a)). So $b$ is separable over $F$, and its minimal polynomial over $F$ is separable. By part 1 this polynomial is $\Phi$.

3. $V \subseteq F^h$ and $t_1 \in F$.

4. Since $V = U(b)$ and $G = F(b)$, an embedding over $U$ or over $F$ is fixed by the image of $b$, which is a root of $\Phi$. The minimal polynomials over $U$ and over $F$ are both $\Phi$ (part 1), so each root occurs. The restriction of $\tau_\beta$ to $V$ is a $U$-embedding that sends $b$ to $\beta$, so it is $\sigma_\beta$. $\square$

**Lemma 9.96.4 (condition (R2) as irreducibility).** Assume Setting (H), and (R0) and (R1) for the index $n$. Then (R2) holds if and only if $\Phi$ is irreducible over $h(U)$.

Status: a result of this project, written for this section from the short proof that the referee report on it suggests. It rests on facts (a) and (b) of Section 3.45, Lemma 3.52.1, part 1, and [EP, Theorem 3.2.15].

Lean: not yet formalized. A Lean plan exists: it is not used in the assembly, which uses (R2) only through Lemma 9.96.6.

*Proof.* Assume (R2). Let $\beta$ be a root of $\Phi$. The valuation $\bar\nu \circ \sigma_\beta$ of $V$ extends $\nu|_U$, since $\sigma_\beta$ fixes $U$. By (R2) it is $\nu|_V$. So $\sigma_\beta \colon V \to \Omega$ respects the valuations. The field $\Omega$ is henselian, and $h(V)$ is a henselization of $V$. By fact (a) there is an embedding $T \colon h(V) \to \Omega$ that extends $\sigma_\beta$ and respects the valuations. The field $h(V)$ is henselian and contains $U$, so $h(U) \subseteq h(V)$ by Lemma 3.52.1, part 1. The restriction of $T$ to $h(U)$ and the inclusion are two embeddings of $h(U)$ into $\Omega$ over $U$ that respect the valuations. By the uniqueness in fact (a) they are equal. So $T$ fixes $h(U)$, and $T(b) = \beta$ is a root of the minimal polynomial of $b$ over $h(U)$. This holds for each of the $N$ distinct roots $\beta$ (Lemma 9.96.3, part 2). So the minimal polynomial of $b$ over $h(U)$ has degree $N$, and it is $\Phi$.

Conversely, let $\Phi$ be irreducible over $h(U)$, and let $\mu$ be a valuation of $V$ that extends $\nu|_U$. Extend $\mu$ to a valuation $\tilde\mu$ of $U^{ac}$, which is an algebraic closure of $V$ and is normal over $U$. The extensions of $\nu|_U$ to $U^{ac}$ are conjugate [EP, Theorem 3.2.15]. So $\tilde\mu = \bar\nu \circ g$ for some $g \in \operatorname{Aut}(U^{ac}/U)$. The element $g(b)$ is a root of $\Phi$. Since $h(U) \subseteq U^{ac}$ and $\Phi$ is irreducible over $h(U)$, there is $\theta \in \operatorname{Aut}(U^{ac}/h(U))$ with $\theta(b) = g(b)$. The field $h(U)$ is henselian, so by fact (b) the valuation $\bar\nu|_{h(U)}$ has exactly one extension to $U^{ac}$, and $\bar\nu \circ \theta = \bar\nu$. For $H \in U[X]$ we get
$$\mu(H(b)) = \bar\nu(g(H(b))) = \bar\nu(H(g(b))) = \bar\nu(H(\theta(b))) = \bar\nu(\theta(H(b))) = \nu(H(b)).$$
Since $V = U[b]$, this gives $\mu = \nu|_V$. $\square$

**Example 9.96.5 (towers of degree one).** Let $z_n = t_2$ and $b_n \in U$ with $\nu(t_1 - b_n) \to \infty$. Then $V_n = U$, $N = 1$, $\kappa_n = -\infty$, and (R0) to (R4) hold. Such a tower exists if and only if $U$ is dense in $F$. In this case M($F$) is already known: M($U$) holds by Theorem 4.1.1, and Proposition 3.45.10 gives the dense step. Theorem 9.96.14 contains this case, and its proof then reduces to Lemma 9.85.12 with $V = U$.

Status: an example written for this section.

Lean: not yet formalized. A Lean plan exists: it is the case $N = 1$ of the assembly.

### Part B. Conjugates and the chart

Fix $n$, and keep the notation $z, b, V, \kappa, N, \Phi, G$ of Part A. By Lemma 9.96.3, $\Phi$ has $N$ distinct roots $\beta \in \Omega$, with the embeddings $\sigma_\beta$ and $\tau_\beta$. This part builds a state $R_V$ of $V$ from a chart of Section 3.58, and it shows that $R_V$ is quasi-finite over $U$.

**Lemma 9.96.6 (consequences of (R2)).** Assume Setting (H), and (R0) to (R2) for the index $n$.

1. $\bar\nu \circ \sigma_\beta = \nu$ on $V$ for each root $\beta$.
2. $\bar\nu(\beta - \beta') \le \kappa$ for any two distinct roots $\beta \ne \beta'$.
3. $\bar\nu(\Phi'(\beta)) = \nu(\Phi'(b))$ for each root $\beta$.

Status: a result of this project, checked by the referee report on it. The proof of part 2 is the short proof that the report suggests. The longer proof of the report is Remark 9.96.7.

Lean: not yet formalized. A Lean plan exists: the assembly uses parts 2 and 3 as inputs for the bounds on the coefficients of $\Psi$, $\chi_v$ and $\chi_{1/v}$ in Construction 9.96.9.

*Proof.* 1. The valuation $\bar\nu \circ \sigma_\beta$ of $V$ extends $\nu|_U$, because $\sigma_\beta$ fixes $U$. By (R2) it is $\nu|_V$.

2. By Lemma 9.96.4, $\Phi$ is irreducible over $h(U)$. So there is $\theta \in \operatorname{Aut}(U^{ac}/h(U))$ with $\theta(\beta) = b$. By fact (b), $\bar\nu \circ \theta = \bar\nu$ on $U^{ac}$. The element $\theta(\beta')$ is a root of $\Phi$ other than $b$. So
$$\bar\nu(\beta - \beta') = \bar\nu(\theta(\beta) - \theta(\beta')) = \bar\nu(b - \theta(\beta')) = \bar\nu(b - \sigma_{\theta(\beta')}(b)) \le \kappa.$$

3. $\Phi' \in U[X]$, so $\Phi'(\beta) = \sigma_\beta(\Phi'(b))$. Part 1 gives the claim. $\square$

**Remark 9.96.7 (a second proof of part 2).** The extension $U^{ac}/V$ is normal. Extend $\sigma_\beta$ to $\tilde\sigma \in \operatorname{Aut}(U^{ac}/U)$, and put $\beta'' = \tilde\sigma^{-1}(\beta')$. It is a root of $\Phi$ other than $b$, because $\beta' \ne \beta = \tilde\sigma(b)$. The valuations $\bar\nu \circ \tilde\sigma$ and $\bar\nu$ of $U^{ac}$ both restrict to $\nu$ on $V$, by part 1. So they are conjugate over $V$ [EP, Theorem 3.2.15]: $\bar\nu \circ \tilde\sigma = \bar\nu \circ h$ with $h \in \operatorname{Aut}(U^{ac}/V)$. Then $\bar\nu(\beta - \beta') = \bar\nu(\tilde\sigma(b - \beta'')) = \bar\nu(h(b - \beta'')) = \bar\nu(b - h(\beta''))$. Here $h(\beta'')$ is a root of $\Phi$, and $h(\beta'') \ne b$ because $h(b) = b$. So the value is at most $\kappa$.

Status: a result of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: not needed, since the assembly uses Lemma 9.96.6.

**Lemma 9.96.8 (no distance condition).** Assume Setting (H) and (R0), (R1) for the index $n$. Then $V = K_0(z)$ is in Setting RF (Definition 3.46.1), with $u_i = x_i$ and $y = z$, and $V/K_0$ is immediate. The element $z$ is the limit of a pCs in $K_0$ of transcendental type.

Status: a result of this project, checked by the referee report on it. It rests on Remarks 3.58.8 and 3.58.10, Lemma 3.58.5, part 1, and Volume 5, Corollary 4.5.6.

Lean: not yet formalized. A Lean plan exists: it enters the assembly through the named hypothesis `Cor_3_58_15`.

*Proof.* The field $K_0 = k(x)$ is a rational function field, $z$ is transcendental over $K_0$, and $\nu$ is trivial on $k$, of rank one, with residue field $k$ on $V$ and with $\mathbb{Q}$-independent values $\nu(x_i)$. So $V$ is in Setting RF. Since $K_0 \subseteq V \subseteq F^h$, the extension $V/K_0$ is immediate. The argument of Remark 3.58.10, "(i) gives (ii)", shows that the set $\nu(z - K_0)$ has no largest element.

Case A: $\nu(z - K_0)$ is bounded above. Then the proof of Remark 3.58.10, "(i) gives (iii)", applies word for word. Choose $c_\iota \in K_0$ with $\nu(z - c_\iota)$ strictly increasing and cofinal in $\nu(z - K_0)$. This is a pCs with the limit $z$. It has no limit in $h(K_0)$, by Lemma 3.58.5, part 1. By Volume 5, Corollary 4.5.6, it is of transcendental type over $h(K_0)$, so also over $K_0$.

Case B: $\nu(z - K_0)$ is unbounded. Choose $c_\iota \in K_0$ with $\nu(z - c_\iota)$ strictly increasing and unbounded. As in Remark 3.58.8, this is a pCs with the limit $z$, and for each nonzero $f \in K_0[X]$ the Taylor formula at $z$ gives $\nu(f(c_\iota)) = \nu(f(z))$ for all large $\iota$. So the pCs is of transcendental type. $\square$

Now we fix the order of the choices for one problem. Each choice depends only on the earlier ones. This order is required by Corollary 3.58.15.

**Construction 9.96.9 (the chart state of a level).** Assume Setting (H) and an RKT for $t_1$ over $U$. Let $(A_0, D_0, \Sigma)$ be a problem of $F$. Make these choices.

1. Run Steps 1 and 2 of the proof of Theorem 9.85.14 with $B = U$ and $t = t_1$. They give the set $\Sigma'$, which contains $\Sigma$, $D_0$, the nonzero generators $g_i$ of $A_0$ and $1$, the finite set $\mathcal{P} \subseteq U[X]$, the number $\lambda$, and a number $\gamma_0$. These steps use only that $t_1$ is transcendental over $U$ with $F = U(t_1)$ and that $\Gamma_U \ne 0$.
2. Choose $n$ with $\nu(t_1 - b_n) > \max(\lambda, \gamma_0)$, by (R4). Then $\nu(t_1 - b_n) > \kappa_n$ too, by (R3). Write $z, b, V, \kappa, N, \Phi, G$ for this $n$.
3. Choose a monomial $\pi \in K_0$ with $\max(\lambda, \kappa) \le \nu(\pi) < \nu(t_1 - b)$. This is possible because $\Gamma$ is dense. If $\kappa = -\infty$, read $\max(\lambda, \kappa) = \lambda$. By the computation at the end of Step 2 of the proof of Theorem 9.85.14, the hypotheses of Lemma 9.85.12 hold for $V$, $G$, $\mathcal{P}$, $b$ and $\pi$. In particular the elements $c_{P,i}$ of Lemma 9.85.12 have $\nu(c_{P,i}) \ge 0$.
4. Choose $\varpi' \in K_0$ with $\nu(\varpi') = \nu(\Phi'(b))$. This is possible since $\Phi'(b) \ne 0$ and $\Gamma_V = \Gamma = \Gamma_{K_0}$. Put $v = \Phi'(b)/\varpi' \in V$. So $\nu(v) = 0$.
5. Let $\Xi$ be the set of the coefficients of the three polynomials
$$\Psi(X) = \prod_{(\beta, \beta')}\Big(X - \frac{\pi}{\beta - \beta'}\Big), \qquad \chi_v(X) = \prod_\beta(X - \sigma_\beta(v)), \qquad \chi_{1/v}(X) = \prod_\beta(X - \sigma_\beta(v)^{-1}),$$
where the first product runs over the ordered pairs of distinct roots of $\Phi$.
6. Put $\Sigma_V = \{s_V : s \in \Sigma'\} \cup \{c_{P,i}\} \cup (\Xi \setminus \{0\}) \cup \{1\} \subseteq V^\times$, with $s_V = P_s(b)/Q_s(b)$ as in Step 3 of the proof of Theorem 9.85.14.
7. Take any state $(A_V, D_A)$ of $V$. It exists by Theorem 4.1.1: $V$ has transcendence degree $m + 1$, rank one, residue field $k$ and value group $\Gamma \cong \mathbb{Z}^m$.
8. By (R1), $t_2 \in V = K_0(z)$, and $t_2 \notin K_0$. So $t_2 = P_L(z)/Q_L(z)$ with coprime $P_L, Q_L \in K_0[X]$, and $\max(\deg P_L, \deg Q_L) = [K_0(z) : K_0(t_2)] = N$, by the degree formula for a simple transcendental extension. Let $Z$ be the set of the polynomials that Step 5 of the proof of Theorem 3.58.7 builds from $(A_V, D_A)$ and $\Sigma_V$, together with $P_L$ and $Q_L$.
9. Take the pCs $(c_\iota)$ of Lemma 9.96.8 and the index $\iota_0$ of Lemma 3.58.6 for $Z$. Choose $\iota_0 \le \iota < \iota'$, and put $c = c_{\iota'}$, $\mu = c_{\iota'} - c_\iota$ and $\xi = (z - c)/\mu$. These are the elements $c$, $\mu$ and $t'$ of Corollary 3.58.15 with $\rho = \iota$ and $\sigma = \iota'$.
10. Put $H(X) = P_L(X)Q_L(c) - P_L(c)Q_L(X) \in K_0[X]$ and $h_d = H^{[d]}(c)$. Choose a monomial $\varpi \in K_0$ with $\nu(\varpi) = \min\{\nu(h_d\mu^d) : d \ge 1, h_d \ne 0\}$.
11. Put $\Sigma^* = \{1\} \cup \{h_d\mu^d/\varpi : d \ge 1, h_d \ne 0\}$.
12. Apply Corollary 3.58.15 with $(F, \nu) := (V, \nu)$, $E = K_0$, $t = z$, the pCs $(c_\iota)$, the set $Z$, the elements $c$ and $\mu$, the set $\Sigma^*$, and any state $(A_1, D_1)$ of $K_0$. Its hypothesis M($K_0$) holds by Theorem 3.47.2, part 3, in case V, with the base $k(x_1, \dots, x_{m-1})$ and $y = x_m$, as in Remark 3.58.10. It gives a state $(R_K, D_K)$ of $K_0$ and the state $(R_V, D_K)$ of $V$ with $R_V = R_K[\xi]_{(\mathfrak{m}_K, \xi)}$.

Status: a result of this project, checked by the referee report on it, which checked that each choice depends only on the earlier ones.

Lean: not yet formalized. A Lean plan exists: the output of Steps 1 to 4 of Theorem 9.85.14 and of Corollary 3.58.15 enter the assembly as the named hypotheses `Lemma_9_85_12` and `Cor_3_58_15`, and M($K_0$) as `M_K0`.

*Proof of the claims in the construction.* Step 2: by (R4) there is $n$ with $\nu(t_1 - b_n) > \max(\lambda, \gamma_0)$. Step 5: the splitting field of $\Phi$ over $U$ is Galois over $U$, since $\Phi$ is separable (Lemma 9.96.3, part 2). An element $g$ of its Galois group permutes the roots of $\Phi$ and the ordered pairs of distinct roots, and $g \circ \sigma_\beta = \sigma_{g(\beta)}$, because both are $U$-embeddings of $V$ that send $b$ to $g(\beta)$. So $g$ permutes the factors of $\Psi$, $\chi_v$ and $\chi_{1/v}$, and their coefficients lie in $U$. Each element $\pi/(\beta - \beta')$ has $\bar\nu \ge \nu(\pi) - \kappa \ge 0$, by Lemma 9.96.6, part 2. Each element $\sigma_\beta(v)^{\pm 1}$ has $\bar\nu = \pm(\bar\nu(\Phi'(\beta)) - \nu(\varpi')) = 0$, by Lemma 9.96.6, part 3. So each element of $\Xi$, an elementary symmetric function of such elements up to sign, has $\nu \ge 0$. Step 10: $Q_L(c) \ne 0$ by Lemma 3.58.6, part 3, since $Q_L \in Z$. If $H = 0$, then $P_L/Q_L$ is the constant $P_L(c)/Q_L(c)$, and $t_2 \in K_0$, which is false. So $H \ne 0$. Also $h_0 = H(c) = 0$ and $\deg H \le N$. So some $h_d$ with $d \ge 1$ is nonzero, and the minimum lies in $\Gamma$. $\square$

**Proposition 9.96.10 (the chart state is quasi-finite over $U$).** Keep the choices of Construction 9.96.9.

1. $\dim R_K = m$, and $R_K$ has a regular system of parameters $y = (y_1, \dots, y_m)$ that contains $D_K$. $\dim R_V = m + 1$, with the regular system of parameters $(y_1, \dots, y_m, \xi)$ and the residue field $k$. The state $(R_V, D_K)$ is later than $(A_V, D_A)$. Each element of $\Sigma_V$ is a monomial of $(R_V, D_K)$, and $\Sigma_V$ is totally ordered by divisibility in $R_V$. Also $\Xi \cup \{c_{P,i}\} \subseteq R_V$.
2. Put $\alpha = P_L(c)/Q_L(c) \in K_0$ and $\eta = (t_2 - \alpha)Q_L(c)^2/\varpi \in U$. Then
$$\eta = v_Q^{-1}\sum_{d \ge 1}\frac{h_d\mu^d}{\varpi}\,\xi^d$$
with $v_Q \in 1 + \xi R_V$. Each $h_d\mu^d/\varpi$ lies in $R_K$, and at least one of them is a unit.
3. $R_V/(y_1, \dots, y_m, \eta)R_V \cong k[\xi]/(\xi^e)$ for some $e$ with $1 \le e \le N$. So $(y_1, \dots, y_m, \eta)$ is a system of parameters of $R_V$.
4. Write $R_K = B_{\mathfrak q}$ with $B$ a finitely generated $k$-algebra and $\mathfrak q = \mathfrak{m}_{R_K} \cap B$. Put $C_1 = B[\eta, \Xi]$. Then $C_1$ is a finitely generated $k$-algebra with $C_1 \subseteq U \cap R_V$. Let $\bar C_1$ be the integral closure of $C_1$ in $V$, and let $\mathfrak n = \mathfrak{m}_{R_V} \cap \bar C_1$. Then $\bar C_1 \subseteq R_V$, and $R_V = (\bar C_1)_{\mathfrak n}$.

Status: a result of this project, checked by the referee report on it, with its repair R1 in part 4. Part 4 is a form of the condition (QF). It is not literally Definition 9.90.8, which asks for the elements $E_i$ in a local ring of $U$. It rests on Corollary 3.58.15, parts 1 to 4, [Mat, Theorem 15.6], [Stacks, Tag 00PK], [Stacks, Tag 00Q9] and [EGA4, 18.12.13].

Lean: not yet formalized. A Lean plan exists: part 3 is the core `newton_fibre`, which reuses `T5ChartState.map_eq_X_pow` and `exists_chartRelation` (tamnd/singularity-lean#1200). Part 4 uses Zariski's Main Theorem as the named hypothesis `ZMT_hyp`.

*Proof.* 1. This is Corollary 3.58.15, parts 1, 2 and 4. The ring $R_K$ is essentially of finite type over $k$, with fraction field $K_0$ and residue field $k$, so $\dim R_K = m$ by the dimension formula [Mat, Theorem 15.6]. The residue field of $R_V$ is the residue field $k$ of $R_K$. The elements of $\Xi \setminus \{0\}$ and the $c_{P,i}$ lie in $\Sigma_V$, have $\nu \ge 0$ (Construction 9.96.9, Steps 3 and 5), and are comparable with $1 \in \Sigma_V$. So they lie in $R_V$ by rule (C).

2. We have
$$t_2 - \alpha = \frac{P_L(z)}{Q_L(z)} - \frac{P_L(c)}{Q_L(c)} = \frac{H(z)}{Q_L(z)Q_L(c)}.$$
By Corollary 3.58.15, part 3, applied to $Q_L \in Z$, we have $Q_L(z) = Q_L(c)v_Q$ with $v_Q \in 1 + \xi R_V$. So $\eta = H(z)/(\varpi v_Q)$. The Taylor formula $H(z) = H(c + \mu\xi) = \sum_{d \ge 1}h_d\mu^d\xi^d$ gives the formula. The elements $h_d\mu^d/\varpi$ lie in $\Sigma^*$. By Corollary 3.58.15, part 1, they are monomials of $(R_K, D_K)$ and comparable with $1$. They have $\nu \ge 0$ by the choice of $\varpi$. So they lie in $R_K$ by rule (C). The one of value $0$ is a unit, by rule (U). Since $t_2$, $\alpha$, $Q_L(c)$ and $\varpi$ lie in $U$, so does $\eta$.

3. Since $\mathfrak{m}_K = (y)R_K$, we have $R_V/(y)R_V \cong k[\xi]_{(\xi)}$. By part 2 the image of $\eta$ is a unit times $\sum_d\bar e_d\xi^d$, where $\bar e_d \in k$ is the residue of $h_d\mu^d/\varpi$. Not all $\bar e_d$ are $0$. Let $e$ be the least $d$ with $\bar e_d \ne 0$. Then $1 \le e \le \deg H \le N$, and the image of $\eta$ is $\xi^e$ times a unit. So $R_V/(y, \eta)R_V \cong k[\xi]/(\xi^e)$. This ring is Artinian. So the $m + 1 = \dim R_V$ elements $y_1, \dots, y_m, \eta$ generate an $\mathfrak{m}_{R_V}$-primary ideal.

4. We have $B \subseteq R_K \subseteq R_V$. Also $\eta \in R_V$ by part 2, and $\Xi \subseteq R_V$ by part 1. All of them lie in $U$. So $C_1 \subseteq U \cap R_V$. The ring $R_V$ is regular, so it is normal, and its fraction field is $V$. So $\bar C_1 \subseteq R_V$.

Put $S_0 = C_1[\xi] \subseteq R_V$ and $P = \mathfrak{m}_{R_V} \cap S_0$. We show $(S_0)_P = R_V$. Each element of $S_0 \setminus P$ is a unit of $R_V$, so $(S_0)_P \subseteq R_V$, and $P(S_0)_P \subseteq \mathfrak{m}_{R_V}$. So $(S_0)_P$ is a local subring of $R_V$ that $R_V$ dominates. Conversely, $B \setminus \mathfrak q \subseteq S_0 \setminus P$, so $R_K = B_{\mathfrak q} \subseteq (S_0)_P$, and $R_K[\xi] \subseteq (S_0)_P$. Let $h \in R_K[\xi]$ lie outside $(\mathfrak{m}_K, \xi) = \mathfrak{m}_{R_V} \cap R_K[\xi]$. Write $h = h'/s$ with $h' \in B[\xi] \subseteq S_0$ and $s \in B \setminus \mathfrak q$. Then $h' \notin \mathfrak{m}_{R_V}$, so $h' \in S_0 \setminus P$, and $h$ is a unit of $(S_0)_P$. So $R_V = R_K[\xi]_{(\mathfrak{m}_K, \xi)} \subseteq (S_0)_P$.

Let $\mathfrak p = P \cap C_1$. It contains $\mathfrak q$ and $\eta$, and $\mathfrak qR_V = \mathfrak{m}_KR_V = (y)R_V$. So $\mathfrak pR_V \supseteq (y, \eta)R_V$, and $R_V/\mathfrak pR_V$ is a quotient of $k[\xi]/(\xi^e)$, by part 3. This ring is the local ring at $P$ of the fibre of $C_1 \to S_0$ over $\mathfrak p$, and it is Artinian. So $P$ is isolated in its fibre, and the finitely generated $C_1$-algebra $S_0$ is quasi-finite over $C_1$ at $P$ [Stacks, Tag 00PK]. Let $S'_0$ be the integral closure of $C_1$ in $S_0$. By Zariski's Main Theorem in its algebraic form [Stacks, Tag 00Q9], [EGA4, 18.12.13], there is $g \in S'_0 \setminus P$ with $(S'_0)_g = (S_0)_g$. So $R_V = (S_0)_P = (S'_0)_{P \cap S'_0}$.

Now we compare the two integral closures. The elements of $S'_0$ lie in $V$ and are integral over $C_1$, so $S'_0 \subseteq \bar C_1$. Also $\bar C_1 \subseteq R_V$, and $S'_0 \setminus P \subseteq \bar C_1 \setminus \mathfrak n$. So
$$R_V = (S'_0)_{P \cap S'_0} \subseteq (\bar C_1)_{\mathfrak n} \subseteq R_V. \qquad \square$$

The scaling $\eta = (t_2 - \alpha)Q_L(c)^2/\varpi$ is a Newton scaling with a denominator. It plays the part of the element $\eta$ of Lemma 9.92.2, with a rational function $t_2 = P_L(z)/Q_L(z)$ in place of the additive polynomial $D_n$. The polynomial $Q_L$ must be in $Z$, so that $v_Q$ is a unit. The fraction field of $C_1$ is $U$, because it contains $K_0$ and $\eta$, and $K_0(\eta) = K_0(t_2)$.

### Part C. The element f and the Lagrange lift

Keep the choices of Construction 9.96.9 and the ring $R_V$. Put
$$\omega = \frac{t_1 - b}{\pi}, \qquad T = R_V[\omega]_{(\mathfrak{m}_{R_V}, \omega)}.$$
The element $t_1$ is transcendental over $V$, because $V$ is algebraic over $U$. By Lemma 9.85.12, whose hypotheses hold by Step 3 of Construction 9.96.9 and part 1 of Proposition 9.96.10, $(T, D_K)$ is a state of $G$ (compare Lemma 3.45.17). The ring $T$ is regular of dimension $m + 2$, with the regular system of parameters $(y_1, \dots, y_m, \xi, \omega)$ and the residue field $k$, and it is dominated by the valuation $\nu'$ of $G$. For each root $\beta \ne b$ of $\Phi$ put $z_\beta = (\beta - b)/\pi$. Then $\bar\nu(z_\beta^{-1}) = \nu(\pi) - \bar\nu(\beta - b) \ge 0$, by Lemma 9.96.6, part 2.

**Proposition 9.96.11 (the element f).** Keep the notation above.

1. In $\Omega[Y]$ we have $\Phi(b + \pi Y) = \pi\Phi'(b)\,Y\,u(Y)$ with
$$u(Y) = \prod_{\beta \ne b}\Big(1 - \frac{Y}{z_\beta}\Big) = 1 + \sum_{i \ge 1}E_iY^i, \qquad E_i = \frac{\Phi^{[i+1]}(b)\pi^i}{\Phi'(b)} = (-1)^ie_i\Big(\frac{\pi}{\beta - b} : \beta \ne b\Big),$$
where $e_i$ is the $i$th elementary symmetric function.
2. Each $E_i$ lies in $\bar C_1 \subseteq R_V$. Also $v, 1/v \in \bar C_1$, so $v \in R_V^\times$.
3. The element $f = \Phi(t_1)/(\pi\varpi')$ lies in $F \cap T$, and $f = v\,\omega\,u(\omega)$ with $v\,u(\omega) \in T^\times$. So $fT = \omega T$.

Status: a result of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: part 1 is the core `prod_shift_eq`, and part 2 is a case of `integral_coeffs_of_lagrange`.

*Proof.* 1. We have $\Phi(X) = \prod_\beta(X - \beta)$, and $\Phi'(b) = \prod_{\beta \ne b}(b - \beta)$. So
$$\Phi(b + \pi Y) = \pi Y\prod_{\beta \ne b}(b - \beta + \pi Y) = \pi\Phi'(b)\,Y\prod_{\beta \ne b}\Big(1 + \frac{\pi Y}{b - \beta}\Big) = \pi\Phi'(b)\,Y\prod_{\beta \ne b}\Big(1 - \frac{Y}{z_\beta}\Big).$$
The coefficient of $Y^i$ in $u(Y)$ is $(-1)^ie_i(z_\beta^{-1})$. The Taylor formula $\Phi(b + \pi Y) = \sum_{i \ge 1}\Phi^{[i]}(b)\pi^iY^i$ gives the other expression for $E_i$.

2. Each $z_\beta^{-1} = \pi/(\beta - b)$ is a root of $\Psi$, which is monic with coefficients in $\Xi \subseteq C_1$. So it is integral over $C_1$. Hence $E_i$, a polynomial in these elements with integer coefficients, is integral over $C_1$. By its first expression, $E_i \in V$. So $E_i \in \bar C_1$. Next, $v \in V$ is a root of $\chi_v$, and $1/v$ is a root of $\chi_{1/v}$, since the inclusion is one of the $\sigma_\beta$. Both polynomials are monic with coefficients in $C_1$. So $v, 1/v \in \bar C_1 \subseteq R_V$.

3. We have $\Phi \in U[X]$, $t_1 \in F$ and $\pi, \varpi' \in K_0$, so $f \in F$. With $t_1 = b + \pi\omega$, part 1 gives $\Phi(t_1) = \pi\Phi'(b)\,\omega\,u(\omega)$, so $f = v\,\omega\,u(\omega)$. By part 2, $u(\omega) \in 1 + \omega R_V[\omega] \subseteq T^\times$ and $v \in R_V^\times \subseteq T^\times$. $\square$

The element $f$ is the norm of $t_1 - b$ from $G$ to $F$, divided by $\pi\varpi'$. An earlier sketch put $\Phi'(b)$ and the $E_i$ into $\Sigma_V$ and asked M($V$) to make them monomials. This is not needed. Integrality over $C_1$, through $\Psi$, $\chi_v$ and $\chi_{1/v}$, puts the $E_i$ and $v^{\pm 1}$ into $R_V$.

Now we lift elements of $V$ to $F$. Since $V = U[b]$ has the $U$-basis $1, b, \dots, b^{N-1}$, each $y \in V$ is $y = H_y(b)$ for exactly one $H_y \in U[X]$ of degree less than $N$. The map $y \mapsto H_y$ is $U$-linear. Put
$$L(y) = H_y(t_1) \in F, \qquad h_i(y) = H_y^{[i]}(b)\pi^i \in V.$$

**Lemma 9.96.12 (the interpolation identity).** For $y \in V$ and each root $\beta$ we have $\sigma_\beta(y) = H_y(\beta)$. In $\Omega[Y]$,
$$H_y(b + \pi Y) = y\,u(Y) - Y\sum_{\beta \ne b}\sigma_\beta(y)\,\frac{v}{\sigma_\beta(v)}\,z_\beta^{-1}\prod_{\beta' \ne b, \beta}\Big(1 - \frac{Y}{z_{\beta'}}\Big).$$

Status: a result of this project, checked by the referee report on it, which recomputed the terms and the sign.

Lean: not yet formalized. A Lean plan exists: this is the core `lagrange_shift_identity`, stated with `Lagrange.basis` and with $\Phi'(b)/\Phi'(\beta)$ in place of $v/\sigma_\beta(v)$, so that no embeddings are needed.

*Proof.* Since $H_y \in U[X]$, we have $\sigma_\beta(y) = \sigma_\beta(H_y(b)) = H_y(\beta)$. The polynomial $H_y$ has degree less than $N$, and the $N$ points $\beta$ are distinct. So $H_y$ is the Lagrange interpolation polynomial
$$H_y(X) = \sum_\beta\sigma_\beta(y)\prod_{\beta' \ne \beta}\frac{X - \beta'}{\beta - \beta'}.$$
Substitute $X = b + \pi Y$. The term $\beta = b$ is $y\prod_{\beta' \ne b}(b + \pi Y - \beta')/(b - \beta') = y\,u(Y)$. Let $\beta \ne b$. The numerator is
$$\prod_{\beta' \ne \beta}(b + \pi Y - \beta') = \pi Y\prod_{\beta' \ne b, \beta}(b - \beta')\Big(1 - \frac{Y}{z_{\beta'}}\Big), \qquad \prod_{\beta' \ne b, \beta}(b - \beta') = \frac{\Phi'(b)}{b - \beta}.$$
The denominator is $\prod_{\beta' \ne \beta}(\beta - \beta') = \Phi'(\beta)$. Also $\pi/(b - \beta) = -z_\beta^{-1}$, and $\Phi'(b)/\Phi'(\beta) = v/\sigma_\beta(v)$, because $\sigma_\beta(v) = \sigma_\beta(\Phi'(b))/\varpi' = \Phi'(\beta)/\varpi'$. The product of these factors is the summand of $\beta$. $\square$

**Proposition 9.96.13 (the Lagrange lift).** Keep the notation above.

1. Let $y \in \bar C_1$. Then each $h_i(y)$ lies in $\bar C_1 \subseteq R_V$, and $h_0(y) = y$. So $L(y) = \sum_ih_i(y)\omega^i$ lies in $T \cap F$, and $L(y) - y \in \omega T$.
2. Write $\xi = a/s$ with $a, s \in \bar C_1$ and $s \notin \mathfrak n$. This is possible by Proposition 9.96.10, part 4. Then $L(s) \in T^\times$, and $g = L(a)/L(s)$ lies in $T \cap F$, with $g - \xi \in \omega T$.

Status: a result of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: part 1 is the core `integral_coeffs_of_lagrange`. If $H(\beta)$, $\Phi'(b)/\Phi'(\beta)$ and $\pi/(\beta - \beta')$ are integral over a subring $C$, then the coefficients of $H(b + \pi Y)$ are integral over $C$.

*Proof.* 1. Let $y \in \bar C_1$. Then $y$ is a root of a monic polynomial over $C_1 \subseteq U$, and $\sigma_\beta$ fixes $U$. So each $\sigma_\beta(y)$ is integral over $C_1$. The elements $v$ and $\sigma_\beta(v)^{-1} = \sigma_\beta(1/v)$ are integral over $C_1$, and so are the $z_\beta^{-1}$ (Proposition 9.96.11, part 2, and its proof). By Lemma 9.96.12, the coefficients of $H_y(b + \pi Y)$ are polynomials with integer coefficients in these elements, so they are integral over $C_1$. By the Taylor formula these coefficients are the elements $h_i(y)$, and they lie in $V$. So $h_i(y) \in \bar C_1$. The constant term is $H_y(b) = y$. Then $L(y) = H_y(b + \pi\omega) = \sum_ih_i(y)\omega^i \in R_V[\omega] \subseteq T$. Also $L(y) \in F$, because $H_y \in U[X]$ and $t_1 \in F$.

2. We have $L(s) \equiv s$ modulo $\omega T$, and $s \in R_V^\times$. So $L(s)$ is a unit of the local ring $T$. Then $g \in T$, and $g \in F$. Finally
$$g - \xi = \frac{L(a) - a - \xi(L(s) - s)}{L(s)} \in \omega T. \qquad \square$$

An earlier sketch of this lift wrote the term of $\beta$ as a product of factors $(z_{\beta'} + \omega)/(z_{\beta'} - z_\beta)$. The denominators are harmless, but the numerators $z_{\beta'}$ have $\bar\nu \le 0$, and in general they are not integral over $C_1$. So the claim of that sketch fails as stated. The regrouping of Lemma 9.96.12 repairs it: the large factors combine into $\Phi'(b)/\Phi'(\beta) = v/\sigma_\beta(v)$. This factor is integral because $\Phi'(b)$ and $\Phi'(\beta)$ have the same value (Lemma 9.96.6, part 3). This is why $\chi_v$ and $\chi_{1/v}$ are in $\Xi$.

### Part D. The main theorem

**Theorem 9.96.14 (Target T*).** Assume Setting (H), for example a field of the data of T5-R with $m \ge 2$ in either order of the generators. Assume that $t_1$ has a rational Krasner tower over $U = K_0(t_2)$. Then M($F$) holds. Hence SD($G/F$) holds for every $G \in \operatorname{Ext}(F)$, in particular for $G = F(z_n)$ for each $n$.

Status: a result of this project, checked by the referee report on it, which found it correct after its repairs R1 and R2. It rests on Theorem 4.1.1, the claim after Setting 9.85.11, Lemma 9.85.12, Steps 1 to 4 of the proof of Theorem 9.85.14, Theorem 9.87.5 and its proof, Propositions 9.96.10, 9.96.11 and 9.96.13, and [Mat, Theorems 7.2 and 7.5].

Lean: not yet formalized. A Lean plan exists: the assembly states T* with the named hypotheses `ZMT_hyp`, `Iso_9_87_5`, `M_K0`, `Cor_3_58_15` and `Lemma_9_85_12` and the RKT data. Its proof uses the cores of Parts B and C, `max_ideal_of_ff` (with `Module.FaithfullyFlat`) for Step 4 and `monomial_descent` for Step 5.

*Proof.* First, $F$ has a state. The field $U$ has transcendence degree $m + 1$, rank one, value group $\Gamma \cong \mathbb{Z}^m$ and residue field $k$. So M($U$) holds by Theorem 4.1.1. The proof of the claim after Setting 9.85.11 uses only that $B$ has a state, that $\Gamma_B \ne 0$, and that $t$ is transcendental over $B$ with $F = B(t)$. With $B = U$, $t = t_1$ and Lemma 3.45.17 it gives a state of $F$.

Fix a problem $(A_0, D_0, \Sigma)$ of $F$. Make the choices of Construction 9.96.9, and let $\omega$, $T$, $f$ and $g$ be as in Part C.

Step 1: $T$ solves the problem. By Step 4 of the proof of Theorem 9.85.14, which applies by Lemma 9.85.12 and Proposition 9.96.10, part 1, each $s \in \Sigma'$ is $s = s_V\,u_{P_s}/u_{Q_s}$ with $u_{P_s}, u_{Q_s} \in T^\times$. Here $s_V = w_s\prod_{d \in D_K}d^{a_{s,d}}$ with $w_s \in R_V^\times$ and $a_{s,d} \in \mathbb{Z}$. Also $\Sigma'$ is totally ordered by divisibility in $T$, and $A_0 \subseteq T$. In particular $T \cap F$ contains a finitely generated $k$-algebra with fraction field $F$.

Step 2: generators of $\mathfrak{m}_T$ in $F$. We have $\mathfrak{m}_T = (y_1, \dots, y_m, \xi, \omega)T$. By Proposition 9.96.11, part 3, $\omega \in fT$. By Proposition 9.96.13, part 2, $\xi = g - (g - \xi) \in (g, \omega)T$. So
$$\mathfrak{m}_T = (y_1, \dots, y_m, g, f)T,$$
with $y_i \in K_0 \cap T$ and $g, f \in F \cap T$.

Step 3: isolation. $T$ is a regular local ring of $G \in \operatorname{Ext}(F)$, dominated by $\nu'$, with residue field $k$, and $T \cap F$ has the fraction field $F$. Its dimension is $m + 2$: $\dim R_K = m$ and $\dim R_V = m + 1$ (Proposition 9.96.10, part 1), and $T$ adds the parameter $\omega$ (Lemma 9.85.12). By Step 2, $\mathfrak{m}_T$ is generated by elements of $T \cap F$. Part A of Section 9.87 is stated for any valued function field over $k$. So Theorem 9.87.5 applies: $T$ is isolated, $S := T \cap F$ is a regular local ring, and $T$ is essentially étale over $S$.

Step 4: the regular system of parameters of $S$. By the proof of Theorem 9.87.5, $S$ is a localization of a finitely generated $k$-algebra, and $\dim S = \dim T = m + 2$. The statement of Theorem 9.87.5 alone does not say this. The ring $S$ is dominated by $\nu$, and its residue field is $k$, since $k \subseteq S/\mathfrak{m}_S \subseteq T/\mathfrak{m}_T = k$. The map $S \to T$ is flat and local, so it is faithfully flat [Mat, Theorem 7.2]. Hence $IT \cap S = I$ for each ideal $I$ of $S$ [Mat, Theorem 7.5]. Take $I = (y_1, \dots, y_m, g, f)S$. Since $IT = \mathfrak{m}_T$, we get $I = \mathfrak{m}_T \cap S = \mathfrak{m}_S$. So $\mathfrak{m}_S$ has $m + 2 = \dim S$ generators, and $(y_1, \dots, y_m, g, f)$ is a regular system of parameters of $S$. It contains $D_K$. So $(S, D_K)$ is a state of $F$.

Step 5: descent. Let $s \in \Sigma'$. Then
$$s\prod_{d \in D_K}d^{-a_{s,d}} = w_s\,\frac{u_{P_s}}{u_{Q_s}} \in T^\times \cap F = S^\times,$$
since a unit of $T$ that lies in $F$ has its inverse in $T \cap F$. Since $D_K \subseteq K_0 \subseteq F$, the element $s$ is a monomial of $(S, D_K)$. If $s'/s \in T$ for $s, s' \in \Sigma'$, then $s'/s \in T \cap F = S$. So $\Sigma'$ is totally ordered by divisibility in $S$. Also $A_0 \subseteq T \cap F = S$, and $D_0 \subseteq \Sigma'$. So $(S, D_K)$ is later than $(A_0, D_0)$, and it solves the problem. This proves M($F$).

SD follows from M($F$) directly. A problem of $F$ that is solved by a state of $G$ is a problem of $F$, and M($F$) gives a state of $F$ that solves it. $\square$

**Remark 9.96.15 (what the proof does not use).**

1. It does not use (H1c), because $D_K \subseteq K_0 \subseteq F$. Compare Corollary 9.95.12, which removes (H1c) at $F_{ex}$ by étale strictification.
2. It does not use (H1b) in the sense of Theorem 9.90.7, fine pairs, the residue map $\rho$, Lemma 9.87.12, Theorem 9.87.18, Proposition 9.87.21 or Corollary 9.87.23.
3. It does not use the degree reduction of Remark 9.86.16. The level $n$ depends on the problem, as in Theorem 9.92.5. So Theorem 9.89.2 is not contradicted.
4. Condition (R2) is used only through Lemma 9.96.6, and only to show that the elements of $\Xi$ have $\nu \ge 0$.
5. The results that it uses are general: Theorem 4.1.1, Theorem 3.47.2, part 3, Corollary 3.58.15 with Lemmas 3.58.5 and 3.58.6, Lemma 9.85.12, Steps 1 to 4 of the proof of Theorem 9.85.14, the claim after Setting 9.85.11, and Theorem 9.87.5 with its proof. None of them uses the additive structure of $F_{ex}$.

Status: a remark of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: the list of item 5 is the list of the named hypotheses of the assembly.

**Remark 9.96.16 (the descended state in closed form).** The state of Theorem 9.96.14 is $(S, D_K)$ with $S = T \cap F$, $D_K \subseteq K_0$, and the regular system of parameters
$$\Big(y_1, \dots, y_m,\ \frac{L(a)}{L(s)},\ \frac{\Phi(t_1)}{\pi\varpi'}\Big).$$
For the tower of $F_{ex}$ of Proposition 9.96.21 with $m = 2$ and the chart of Section 9.92, this is the state of Corollary 9.92.6, up to the choice of the lift of $\xi$.

Status: a remark of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: it is the output of the assembly.

### Part E. Conjugate places

The window $\nu(\pi) \ge \kappa$ of Construction 9.96.9 has a meaning in terms of the places of $G$ over $\nu|_F$. This part makes it precise. It is not used in the proof of Theorem 9.96.14.

**Proposition 9.96.17 (conjugate places on $T$).** Assume Setting (H), and (R0) to (R2) for one index $n$, with $\nu(t_1 - b) > \kappa$. Let $\pi \in K_0$ be any monomial with $\nu(\pi) < \nu(t_1 - b)$, let $R_V$ be any state of $V$, and let $T = R_V[\omega]_{(\mathfrak{m}_{R_V}, \omega)}$ with $\omega = (t_1 - b)/\pi$. For a root $\beta$ of $\Phi$ put $\mu_\beta = \bar\nu \circ \tau_\beta$, a valuation of $G$ that extends $\nu|_F$. These are all the extensions of $\nu|_F$ to $G$.

1. $\mu_\beta|_V = \nu|_V$, and $\mu_\beta(\omega) = \bar\nu(b - \beta) - \nu(\pi)$ for $\beta \ne b$.
2. For $\beta \ne b$ the following are equivalent: (i) $\mu_\beta$ has a center on $T$; (ii) $\mu_\beta$ dominates $T$; (iii) $\nu(\pi) < \bar\nu(b - \beta)$.
3. If $\nu(\pi) < \kappa$ and $T \cap F$ has the fraction field $F$, then $T$ is not isolated.

Status: a result of this project, checked by the referee report on it, with its repair R3. The first form of part 2 said that $\mu_\beta$ has a center on $T$ if and only if $\nu(\pi) \le \bar\nu(b - \beta)$. That was false, and it is replaced here. It rests on Lemma 9.96.6, part 1, Theorem 9.87.5, Lemmas 9.87.1 and 9.87.3, and [EP, Theorem 3.2.15].

Lean: not yet formalized. A Lean plan exists: part 2 is the core `center_iff_dominates`.

*Proof.* The $\tau_\beta$ are all the $F$-embeddings of $G$ into $\Omega$ (Lemma 9.96.3, part 4). Each extension of $\nu|_F$ to $G$ extends to the algebraic closure of $F$ in $\Omega$, and the extensions there are conjugate over $F$ [EP, Theorem 3.2.15]. So each extension is some $\mu_\beta$.

1. $\tau_\beta|_V = \sigma_\beta$, so $\mu_\beta|_V = \nu|_V$ by Lemma 9.96.6, part 1. Next, $\tau_\beta(\omega) = (t_1 - \beta)/\pi = (t_1 - b + b - \beta)/\pi$. Since $\nu(t_1 - b) > \kappa \ge \bar\nu(b - \beta)$, we get $\bar\nu(t_1 - \beta) = \bar\nu(b - \beta)$.

2. By part 1, $\mu_\beta \ge 0$ on $R_V$ and $\mu_\beta > 0$ on $\mathfrak{m}_{R_V}$, because $\nu$ dominates $R_V$. Assume (iii). Then $\mu_\beta(\omega) > 0$ by part 1. An element of $R_V[\omega]$ outside $(\mathfrak{m}_{R_V}, \omega)$ is $h_0 + \omega h'$ with $h_0 \in R_V^\times$, so it has the value $0$. So $T \subseteq \mathcal{O}_{\mu_\beta}$, and $\mathfrak{m}_T$ lies in the maximal ideal of $\mu_\beta$. This is (ii). Clearly (ii) gives (i). Assume (i). Then $\mu_\beta(\omega) \ge 0$, since $\omega \in T$. Suppose $\mu_\beta(\omega) = 0$. The residue field of $\mu_\beta$ is algebraic over the residue field $k$ of $\nu|_F$, because $G/F$ is finite, so it is $k$. So $\omega$ has a residue $\bar c \in k^\times$ for $\mu_\beta$. Let $c \in k^\times$ be this element. Then $\omega - c \notin (\mathfrak{m}_{R_V}, \omega)$, so $\omega - c \in T^\times$. But $\mu_\beta(\omega - c) > 0$, so $1/(\omega - c) \in T$ has a negative value. This contradicts $T \subseteq \mathcal{O}_{\mu_\beta}$. So $\mu_\beta(\omega) > 0$, which is (iii) by part 1. This is the argument of Lemma 9.87.7, part 3.

3. Choose $\beta \ne b$ with $\bar\nu(b - \beta) = \kappa$. Then $\nu(\pi) < \kappa$, and by part 2, $\mu_\beta$ dominates $T$. Suppose that $T$ is isolated. By Theorem 9.87.5, $S = T \cap F$ is a regular local ring, so it is normal, and $T$ is essentially étale over $S$ with the trivial residue field extension. By Lemma 9.87.3, $G \subseteq \operatorname{Frac}(S^h)$ and $T = R'_G$. By Lemma 9.87.1, an $F$-embedding $\tau$ of $G$ such that $\bar\nu \circ \tau$ dominates $R'_G$ is the inclusion. But $\tau_\beta(b) = \beta \ne b$, so $\tau_\beta$ is not the inclusion. This is a contradiction. $\square$

An earlier sketch says that for $\nu(\pi) \ge \kappa$ no conjugate place is centered on $T$. This is correct, by part 2. The converse implication, that no conjugate place dominating $T$ makes $T$ isolated for a general state $R_V$, is open. Theorem 9.96.14 does not need it, because isolation there comes from Theorem 9.87.5 and the explicit generators of Step 2.

### Part F. Variants

The proof of Theorem 9.96.14 uses the hypotheses in a few places only. Each variant below changes one of them.

**Theorem 9.96.18 (Target T* without (R2)).** Theorem 9.96.14 holds if (R2) and (R3) are replaced by these two conditions.

- (R3*) $\nu(t_1 - b_n) > \kappa^*_n$, where $\kappa^*_n$ is the largest value $\bar\nu(\beta - \beta')$ over the ordered pairs of distinct roots $\beta \ne \beta'$ of $\Phi_n$.
- (B) $\bar\nu(\Phi_n'(\beta)) = \nu(\Phi_n'(b_n))$ for each root $\beta$ of $\Phi_n$.

Status: a result of this project, checked by the referee report on it.

Lean: not yet formalized. A Lean plan exists: the assembly with (R3*) and (B) in place of the inputs from Lemma 9.96.6.

*Proof.* Condition (R2) enters the proof of Theorem 9.96.14 only through Lemma 9.96.6, in Step 5 of Construction 9.96.9. Part 2 of that lemma gives $\bar\nu(\pi/(\beta - \beta')) \ge 0$. Choose $n$ in Step 2 with $\nu(t_1 - b_n) > \max(\lambda, \gamma_0, \kappa^*_n)$, by (R3*) and (R4), and choose $\pi$ in Step 3 with $\max(\lambda, \kappa^*_n) \le \nu(\pi) < \nu(t_1 - b_n)$. Then the bound holds by the choice of $\pi$. Part 3 of that lemma gives $\bar\nu(\sigma_\beta(v)) = 0$, and this is (B). Part 1 is used only in Proposition 9.96.17, which the proof does not use. The rest of the proof is unchanged. $\square$

**Theorem 9.96.19 (relative rational Krasner towers).** Assume Setting (H). For each $n \ge 1$ let $K_n \subseteq F$ be a subfield with $k \subseteq K_n$, and let $z_n \in F^h$ and $b_n$ satisfy the following.

1. $\operatorname{trdeg}_kK_n = m$, $\Gamma_{K_n} = \Gamma$, and M($K_n$) holds.
2. $U \subseteq V_n := K_n(z_n)$, $b_n \in V_n$ and $V_n = U(b_n)$.
3. $z_n$ is the limit of a pCs in $K_n$ of transcendental type.
4. (R2), (R3) and (R4) hold.

Then M($F$) holds, and SD($G/F$) holds for every $G \in \operatorname{Ext}(F)$.

Status: a result of this project, checked by the referee report on it, with its repair R4. Changed from the report: in the proof, $t_2$ is replaced by an element $u$ that is transcendental over $K_n$, because $t_2$ may lie in $K_n$. This change is written for this section. The handbook gives M($K_n$) when $K_n = k(u_1, \dots, u_m)$ with $\nu(u_1), \dots, \nu(u_m)$ linearly independent over $\mathbb{Q}$, by Theorem 3.47.2, part 3, in case V, with the base $k(u_1, \dots, u_{m-1})$ and $y = u_m$, as in Remark 3.58.10. For other $K_n$, M($K_n$) is an extra input.

Lean: not yet formalized. A Lean plan exists: the assembly with $K_n$ in place of $K_0$ and M($K_n$) as a hypothesis in place of `M_K0`.

*Proof.* First, $K_n \subseteq U$. Indeed $K_n \subseteq F \cap V_n$, and $F \cap V_n = U$, because $V_n$ is algebraic over $U$ and $U$ is algebraically closed in $F$. Now run Parts B to D with $K_n$ in place of $K_0$. The changes are these.

- The elements $\pi$, $\varpi'$ and $\varpi$ are chosen in $K_n$ with the required values. This is possible since $\Gamma_{K_n} = \Gamma$ is dense and $\Gamma_V = \Gamma$.
- Lemma 9.96.8 is replaced by hypothesis 3.
- Corollary 3.58.15 is applied with $E = K_n$. Its hypothesis on $E$ is only $k \subseteq E \subseteq V$, with $V$ of rank one, and M($K_n$) is hypothesis 1. Then $\dim R_K = m$ by [Mat, Theorem 15.6], and the residue field of $R_K$ is $k$, since $R_K$ is dominated by $\nu$.
- In Step 8 of Construction 9.96.9 the element $t_2$ may lie in $K_n$, and then $H = 0$. So we replace $t_2$ by an element $u \in \{x_1, \dots, x_m, t_2\}$ that is transcendental over $K_n$. It exists, because otherwise $U = K_0(t_2)$ is algebraic over $K_n$, which has transcendence degree $m$. Then $u \in U \subseteq V_n$, so $u = P_L(z_n)/Q_L(z_n)$ with coprime $P_L, Q_L \in K_n[X]$, and $\max(\deg P_L, \deg Q_L) = [V_n : K_n(u)]$, which is finite. Also $H \ne 0$, since $u \notin K_n$. Proposition 9.96.10, parts 2 and 3, hold with $\eta = (u - \alpha)Q_L(c)^2/\varpi \in K_n(u) \subseteq U$, and with $1 \le e \le [V_n : K_n(u)]$.
- $C_1 = B[\eta, \Xi] \subseteq U \cap R_V$. The proof of Proposition 9.96.10, part 4, does not use the fraction field of $C_1$.
- $D_K \subseteq K_n \subseteq U \subseteq F$, so Step 5 of the proof of Theorem 9.96.14 is unchanged.

The field M($K_n$) is used only through Corollary 3.58.15. $\square$

So "rational over $K_0$" can be weakened to "a simple extension of transcendental type of a subfield of $U$ of transcendence degree $m$ with property M". In particular a field $V_n$ of positive genus over $K_0$ does not exclude a relative tower, with $V_n$ rational over another subfield $K_n \subseteq U$.

**Proposition 9.96.20 (quasi-finiteness for an arbitrary state).** Assume Setting (H). Let $V \subseteq F^h$ be a finite extension of $U$, let $R_V$ be a state of $V$, and let $C_1 \subseteq U \cap R_V$ be a finitely generated $k$-algebra.

1. If $R_V$ has a system of parameters $u_1, \dots, u_{m+1}$ with $u_i \in C_1$, then $R_V = (\bar C_1)_{\mathfrak n}$, where $\bar C_1$ is the integral closure of $C_1$ in $V$ and $\mathfrak n = \mathfrak{m}_{R_V} \cap \bar C_1$.
2. Conversely, let $C \subseteq U \cap R_V$ be a subring, essentially of finite type over $k$, and assume that $R_V = (\bar C)_{\mathfrak n}$ for the integral closure $\bar C$ of $C$ in $V$ and a prime $\mathfrak n$ of $\bar C$. Then $\mathfrak{m}_{R_V} \cap C$ generates an $\mathfrak{m}_{R_V}$-primary ideal of $R_V$.

Status: a result of this project, checked by the referee report on it, with its repair R1 in part 1.

Lean: not yet formalized. A Lean plan exists: part 1 uses `ZMT_hyp`. Part 2 is lying over and incomparability for integral extensions, which are in Mathlib.

*Proof.* 1. Write $R_V = k[a_1, \dots, a_r]_Q$ with $a_j \in R_V$ and $Q$ a prime. Put $S_0 = C_1[a_1, \dots, a_r] \subseteq R_V$ and $P = \mathfrak{m}_{R_V} \cap S_0$. As in the proof of Proposition 9.96.10, part 4, $(S_0)_P \subseteq R_V$ is a local subring dominated by $R_V$, and $k[a_1, \dots, a_r] \setminus Q \subseteq S_0 \setminus P$ gives $R_V \subseteq (S_0)_P$. The prime $\mathfrak p = P \cap C_1$ contains the $u_i$, so $R_V/\mathfrak pR_V$ is Artinian, and $S_0$ is quasi-finite over $C_1$ at $P$. Zariski's Main Theorem and the comparison of the two integral closures, as in the proof of Proposition 9.96.10, part 4, give $R_V = (\bar C_1)_{\mathfrak n}$.

2. Put $A = C_{\mathfrak{m}_{R_V} \cap C}$. It is a Noetherian local ring with $A \subseteq R_V$, and its integral closure $\bar A$ in $V$ is a localization of $\bar C$. So $R_V = \bar A_{\mathfrak n\bar A}$. The extension $A \subseteq \bar A$ is integral. A prime of $\bar A$ that contains $\mathfrak{m}_A\bar A$ lies over $\mathfrak{m}_A$, so it is maximal [Mat, Theorem 9.3]. So no prime of $\bar A$ lies strictly between $\mathfrak{m}_A\bar A$ and $\mathfrak n\bar A$, and the only prime of $R_V$ that contains $\mathfrak{m}_AR_V$ is $\mathfrak{m}_{R_V}$. Since $R_V$ is Noetherian, $\mathfrak{m}_AR_V$ is $\mathfrak{m}_{R_V}$-primary. The ideal $\mathfrak{m}_A$ is generated by finitely many elements of $\mathfrak{m}_{R_V} \cap C$. $\square$

### Part G. M($F_{ex}$) for every m

We now apply Theorem 9.96.14 to $F_{ex}$. We use Setting 9.71.6 and the notation of the Setting of Section 9.86. In this part the number $\kappa_n$ of Definition 9.96.1 is not the number $\kappa_j = \zeta/(q_j - 1)$ of the Setting of Section 9.86. As in the Setting of Section 9.87, we take $\Omega = \mathbb{M}$ and $\bar\nu = \nu$.

**Proposition 9.96.21 ($F_{ex}$ has a rational Krasner tower).** Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6, with any $m \ge 2$. Then $F$ satisfies Setting (H) with $U = K_0(t_2)$, and the sequence $(z_n, b_n) = (r_n, b_n)$, $n \ge 2$, with $b_n = S_{n,0}(r_n)$, is an RKT for $t_1$ over $U$. Its number $\kappa_n$ is $\chi_{n-1}$, in the notation of Theorem 9.87.9.

Status: a result of this project, checked by the referee report on it. It rests on Setting 9.71.6, (T1), (T4) and (T5) of the Setting of Section 9.86, Proposition 9.86.9, parts 1, 2 and 5, Theorem 9.87.9, parts 3 and 4, and Theorem 9.71.8, part 6.

Lean: not yet formalized. A Lean plan exists: it is an instance of the RKT hypotheses of the assembly, with the inputs from Sections 9.71, 9.86 and 9.87 as named hypotheses.

*Proof.* Setting (H). Setting 9.71.6 has $m \ge 2$ and $K_0 = k(x)$ with $x_i = t^{\gamma_i}$, so $\nu$ is the monomial valuation with $\mathbb{Q}$-independent values. The data are data of T5-R, so $F/K_0$ is immediate with residue field $k$. By (T1), $t_1$ is transcendental over $U$ and $F = U(t_1)$ (see also the paragraph "At $F_{ex}$" after Setting 9.85.11).

(R0). By (T5), $r_n \in A(U) \subseteq F^h$ and $t_2 = R_n(r_n)$. So $V_n = K_0(r_n)$ contains $U$, it has transcendence degree $m + 1$, and $r_n$ is transcendental over $K_0$.

(R1). The polynomial $S_{n,0}$ lies in $K_0[X]$, so $b_n \in V_n$. By Proposition 9.86.9, part 2, $U(b_n) = V_n$.

(R2). This is Proposition 9.86.9, part 5.

(R3). By Proposition 9.86.9, parts 1 and 2, the $U$-embeddings of $V_n$ into $\mathbb{M}$ are the restrictions of the $\tau_w$, $w \in W_n$, and they send $b_n$ to $b_n + P(w)$. By (T4), $P(w) \ne 0$ for $w \ne 0$. So $\kappa_n = \max_{w \ne 0}\nu(P(w)) = \chi_{n-1}$ by Theorem 9.87.9, part 4. By Theorem 9.87.9, part 3, $\chi_{n-1} < \nu(t_1 - b_n) - \zeta/2 < \nu(t_1 - b_n)$.

(R4). By (T4) or Theorem 9.71.8, part 6, $\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1} \to \infty$. $\square$

**Corollary 9.96.22 (M($F_{ex}$) for every m).** Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6, with any $m \ge 2$.

1. M($F_{ex}$) holds, and SD($G/F_{ex}$) holds for every $G \in \operatorname{Ext}(F_{ex})$.
2. $F_{ex}$ does not lie in (O), and it does not lie in (O1-K).
3. Parts 1 to 4, 6 and 7 of Corollary 9.92.7 hold for every $m \ge 2$.
4. Relative to Sections 9.87 and 9.90 at a general $m$ (Remark 9.96.23): Question 9.90.20 has a positive answer for every $m \ge 2$, and part 5 of Corollary 9.92.7 holds. So condition (H1b) at $F_{ex}$ is no longer open. This updates item 5 of What stays open of Section 9.95.

Status: a result of this project, checked by the referee report on it. Parts 1 to 3 rest on Proposition 9.96.21, Theorem 9.96.14 and Corollary 9.71.11, part 3. Part 4 rests also on Route 1 of Remark 9.96.23.

Lean: not yet formalized. A Lean plan exists: part 1 is the assembly applied to Proposition 9.96.21. The other parts are not planned.

*Proof.* 1. Proposition 9.96.21 and Theorem 9.96.14.

2. By Corollary 9.71.11, part 3, $F_{ex}$ lies in (O) if and only if it lies in (O1-K), if and only if M($F_{ex}$) fails. M($F_{ex}$) holds by part 1.

3. The proofs of these parts of Corollary 9.92.7 use only M($F_{ex}$) and results that are stated for every $m \ge 2$: Remark 9.85.26, item 2, Corollary 9.71.11, parts 2 and 3, Corollary 9.77.6, part 5, Corollary 9.79.15, Corollary 9.79.5, part 3, and Proposition 9.86.20. With M($F_{ex}$) from part 1 they hold for every $m \ge 2$.

4. Route 1 of Remark 9.96.23 is the proof of Theorem 9.92.5 for every $m \ge 2$. It produces, for every problem, a level, a fine $\pi \in K_0$ and a state of $V_n$ with conditions (i) and (ii) of Theorem 9.90.19. This is a positive answer to Question 9.90.20, and part 5 of Corollary 9.92.7 follows as in its proof. $\square$

**Remark 9.96.23 (Route 1: Section 9.92 for a general m).** Remark 9.92.12 says that the proof of Theorem 9.92.5 should work for every $m \ge 2$. It does. Section 9.92 uses $m = 2$ in exactly five places, and each has a replacement for every $m \ge 2$.

| Place in Section 9.92 | Use of $m = 2$ | Replacement for $m \ge 2$ |
|---|---|---|
| Lemma 9.92.1, proof | M($K_0$) by Theorem 3.48.7 | M($K_0$) by Theorem 3.47.2, part 3, in case V, with the base $k(x_1, \dots, x_{m-1})$ and $y = x_m$ (Remark 3.58.10). This removes the dependence on [CP19] and [CJS20] |
| Lemma 9.92.1, part 2 | $\dim R_K = 2$, $\dim R_V = 3$ | $\dim R_K = m$ by [Mat, Theorem 15.6], and $\dim R_V = m + 1$ with the regular system of parameters $(y_1, \dots, y_m, \xi)$ (Corollary 3.58.15, part 2) |
| Proposition 9.92.3, parts 3 and 4 | $\mathfrak{m}_K = (y_1, y_2)$ | $\mathfrak{m}_K = (y_1, \dots, y_m)$, and $R_V/(y_1, \dots, y_m, \eta) \cong k[\xi]/(\xi^N)$ as in the proof of part 3. So $(y_1, \dots, y_m, \eta)$ is a system of parameters |
| Theorem 9.92.5, proof | (T6): M($V_n$) for $m = 2$ | (T6) for every $m \ge 2$ by Theorem 4.1.1. The window of Proposition 9.87.14 needs $\Gamma$ dense, which holds for $m \ge 2$ |
| Corollary 9.92.6 | $\dim S = 4$ | $\dim S = \dim R_V + 1 = m + 2$, by the last clause of Theorem 9.87.18. The images of $y_1, \dots, y_m, L(\xi)$ in $S/f_\omega S \cong R_V$ form a regular system of parameters, so $(y_1, \dots, y_m, L(\xi), f_\omega)$ is one of $S$ |

The other results that Section 9.92 cites are stated in Sections 9.87 and 9.90 for the Setting of Section 9.86, which has $m \ge 2$. Part F of Section 9.90 is written for $m = 2$ and is not used. So Theorem 9.92.5 and Corollaries 9.92.6 and 9.92.7 hold for every $m \ge 2$. This is proved relative to Sections 9.87 and 9.90 at a general $m$. Route 2, which is Proposition 9.96.21 with Theorem 9.96.14, needs less: it uses Theorem 9.87.9 only for the inequality (R3), and it does not use Theorem 9.87.18, Corollary 9.87.23, Section 9.90, Lemma 9.92.2 or Proposition 9.92.3.

Status: a result of this project, checked by the referee report on it, with its repair R6. The referee spot-checked the proofs of Parts A to E of Section 9.90 at a general $m$ and did not re-prove them.

Lean: not yet formalized. A Lean plan exists: Route 1 is not planned for Lean. The plan formalizes Route 2.

### Part H. Rational Krasner towers and the Krasner class

We place the fields with an RKT in the classes of Sections 9.58 and 9.69. In this part we take for $\Omega$ the big field $\mathbb{M}$ of Definition 9.8.1, which is complete and algebraically closed and contains $F^h$. We use $L_{t_2}$, $\kappa_K(a)$ and "Krasner approximable" as in the Setting of Section 9.58.

**Proposition 9.96.24 (an RKT field lies in $\mathcal K_i$ or satisfies (C)).** Let $F$ be a field of the data of T5-R with $m \ge 2$, and assume that $t_1$ has an RKT over $U = K_0(t_2)$. Then $t_1$ is Krasner approximable over $L = L_{t_2}$. If $t_1$ is transcendental over $L$, then $F \in \mathcal K_i$. Otherwise (C) holds, and $F$ does not lie in (O). In both cases M($F$) holds.

Status: a result of this project, checked by the referee report on it. The case where $t_1$ is algebraic over $L$ is written for this section. It rests on fact (b) of Section 3.45, Lemma 9.96.3, Definition 9.69.1, part 1, Theorem 9.58.2, part 2, Definition 9.10.15 and Theorem 9.96.14.

Lean: not yet formalized. A Lean plan exists: not planned.

*Proof.* The field $L$ is the closure of $U$ in $\mathbb{M}$. It is complete of rank one, so it is henselian by fact (b). The element $b_n$ is separable over $U$ (Lemma 9.96.3, part 2), so over $L$. The $L$-conjugates of $b_n$ are roots of $\Phi_n$, so they are among the $U$-conjugates $\sigma(b_n)$. Hence $\kappa_L(b_n) \le \kappa_n < \nu(t_1 - b_n)$, by (R3), and $\nu(t_1 - b_n) \to \infty$, by (R4). So $t_1$ is Krasner approximable over $L$. If $t_1$ is transcendental over $L$, then $F$ satisfies condition (i) of Theorem 9.58.6, so $F \in \mathcal K_i$ by Definition 9.69.1, part 1. If $t_1$ is algebraic over $L$, then Theorem 9.58.2, part 2, with $i = 1$, gives (C). Its hypothesis $t_2 \notin \operatorname{cl}(\emptyset)$ always holds for $i = 1$. By Definition 9.10.15, condition 2, $F$ does not lie in (O). M($F$) holds by Theorem 9.96.14. $\square$

So Theorem 9.96.14 is a statement on a subclass of $\mathcal K_i$, together with fields that satisfy (C). The uniqueness condition (R2) also makes the Krasner constant of $b_n$ over $U$ and over $h(U)$ the same (Lemma 9.96.6, part 2).

**Remark 9.96.25 (the status of CP2').** CP2' is M on (O1-K) (Definition 9.69.1, part 3). By Proposition 9.69.2, part 1, it is equivalent to M on all of $\mathcal K_i$. By Proposition 9.96.24 and Theorem 9.96.14, M holds on each field of $\mathcal K_i$ with an RKT, and by Theorem 9.96.19 on each field of $\mathcal K_i$ with a relative RKT whose fields $K_n$ satisfy M($K_n$). This holds for every $m \ge 2$, with input from the handbook only. Two routes to CP2' remain, and both are open. For $m = 2$, Section 9.98 proves CP2' by another method, relative to two theorems from the literature (Corollary 9.98.12, part 2).

- (A) Every field of $\mathcal K_i$, or of (O1-K) with bi-closed data, has a relative RKT in the sense of Theorem 9.96.19, with M($K_n$) known.
- (B) A non-rational form. Let the approximants $b_n$ be separable algebraic over $U$ with (R2), (R3) and (R4), but with no rationality of $V_n = U(b_n)$. CONDITIONAL: assume that each state of $V_n$ has a later state in which a given finite set is monomial and totally ordered and which has a system of parameters in $U$, and assume a strictification theorem for the chart parameters that is not in the handbook. Then the proof of Theorem 9.96.14, with Proposition 9.96.20, part 1, in place of Proposition 9.96.10, gives M($F$). We do not state this as a theorem. Its first assumption is open, and its second is an outside result that has not been refereed for the handbook.

For $m = 2$ there is a different route. A route through captured roots covers all of $\mathcal K_i$ for $m = 2$, relative to two outside resolution theorems. It uses the descent criterion of Section 9.95 (Theorem 9.95.18 and Remark 9.95.23), and it is refereed separately. On the fields with an RKT, Theorem 9.96.14 gives its conclusion with no outside input, for roots $b_n$ of any degree.

Status: a remark of this project, checked by the referee report on it. Item (B) is CONDITIONAL, as the report labels it.

Lean: not yet formalized. A Lean plan exists: not planned.

Route (B) is now proved, in a stronger form. Section 9.100 drops (R0) and (R1) altogether. Lemma 9.100.5 gives, for every finite separable immediate extension $V$ of $U$, a state of $V$ with a system of parameters in $U$ and with monomial parameters in $K_0$, so no strictification is needed. Theorem 9.100.10 then gives M($F$) for every Krasner tower, and Theorem 9.100.12 gives a Krasner tower on every field of $\mathcal K_i$. So CP2' holds for every $m \ge 2$ with input from the handbook only (Corollary 9.100.17).

### What stays open

1. Whether every field of $\mathcal K_i$ has a relative RKT with M($K_n$) known (route (A) of Remark 9.96.25). CP2' itself is no longer open: Section 9.100 proves it for every $m \ge 2$ by route (B) (Corollary 9.100.17), so route (A) is now a question about presentations.
2. The non-rational form of route (B) is proved in Section 9.100. Lemma 9.100.5 gives a state of $V_n$ with a system of parameters in $U$ and with monomial parameters in $K_0$, so no strictification theorem is needed. What stays open here is an outside reading of the second route of Chapter 4 on which Lemma 9.100.5 rests (Remark 4.6.17).
3. Property M($K_n$) for a subfield $K_n$ of $U$ of transcendence degree $m$ that is not of the form of Theorem 3.47.2 in case V.
4. The converse of Proposition 9.96.17: whether, for a general state $R_V$, the absence of conjugate places that dominate $T$ makes $T$ isolated.
5. Which fields built from towers of the steps of Lemma 9.5.45 have an RKT (Theorem 9.92.9 and Remark 9.97.3).
6. For $m = 2$, the route through captured roots of Remark 9.96.25 covers all of $\mathcal K_i$, relative to two outside resolution theorems and the descent criterion of Section 9.95 (Theorem 9.95.18, Remark 9.95.23). It is refereed separately. Since Section 9.100 proves CP2' for every $m \ge 2$ with input from the handbook only, this route is now a second proof for $m = 2$.
7. The Lean form of this section.

### Exercises

1. Check Lemma 9.96.12 directly for $N = 2$. Let $\beta_1 = b$ and $\beta_2 = \beta$, and let $H_y(X) = y + (X - b)(\sigma_\beta(y) - y)/(\beta - b)$. *Hint:* here $u(Y) = 1 - Y/z_\beta$ and $v/\sigma_\beta(v) = \Phi'(b)/\Phi'(\beta) = -1$. Compare the coefficients of $Y$.
2. Show that $U$ is algebraically closed in $U(t_1)$ when $t_1$ is transcendental over $U$. *Hint:* if $a = P(t_1)/Q(t_1)$ with coprime $P, Q \in U[X]$ is algebraic over $U$, apply the degree formula to $U(a) \subseteq U(t_1)$.
3. In Proposition 9.96.17, let $\nu(\pi) = \bar\nu(b - \beta)$ for some $\beta \ne b$. Show that $\mu_\beta(\omega) = 0$, and find an element of $T$ of negative $\mu_\beta$ value. *Hint:* follow the proof of part 2. The element is $1/(\omega - c)$.
4. In Proposition 9.96.10, part 3, let $N = 2$ and $H(X) = (X - c)^2 + x_1(X - c)$, with $\mu$ and $\varpi$ chosen as in Construction 9.96.9. Compute $e$ when $\nu(x_1) < \nu(\mu)$ and when $\nu(x_1) > \nu(\mu)$. *Hint:* $h_1 = x_1$ and $h_2 = 1$. Compare $\nu(x_1\mu)$ with $\nu(\mu^2)$. The answers are $e = 1$ and $e = 2$.
5. Let $S \to T$ be a flat local homomorphism of Noetherian local rings. Show that $IT \cap S = I$ for each ideal $I$ of $S$. *Hint:* $S/I \to T/IT$ is flat and local, so it is faithfully flat, and a faithfully flat map is injective. See [Mat, Theorems 7.2 and 7.5].
6. Show that $\kappa^*_n \ge \kappa_n$ always, and that $\kappa^*_n = \kappa_n$ under (R2). So Theorem 9.96.18 contains Theorem 9.96.14. *Hint:* the first claim is the definition. For the second use Lemma 9.96.6, parts 2 and 3.
7. In Example 9.96.5 show that a tower of degree one exists if and only if $U$ is dense in $F$. *Hint:* $F = U(t_1)$, and the closure of $U$ is a field.

### What this section does not prove

1. It does not prove CP2' for any $m$. Section 9.100 proves it for every $m \ge 2$.
2. It does not decide whether the field of Theorem 9.58.7 lies in (O). Section 9.97 proves only that the field has an RKT, so it has M.
3. It does not prove the non-rational form of route (B) of Remark 9.96.25. That form is a CONDITIONAL remark here, not a theorem. Section 9.100 proves it with no condition (Theorem 9.100.10).
4. It does not prove M($K_n$) for general subfields $K_n$.
5. It does not formalize any statement in Lean.

### The next step

The next step is the existence question of route (A): show that the Krasner approximants of the general shape of (O1-K) in Part C of Section 9.58 can be chosen so that $U(b_n)$ lies in a field $K_n(z)$ with M($K_n$). Section 9.97 does this for the field of Theorem 9.58.7, and its proof is the model. If this fails at a definite field, the next test is the system of parameters in $U$ of route (B) at that field. Route (B) is now proved (Section 9.100), so CP2' no longer needs route (A), and route (A) is a question about presentations. In Lean, the first targets are the algebraic cores `prod_shift_eq`, `lagrange_shift_identity` and `integral_coeffs_of_lagrange`, then `monomial_descent` and `max_ideal_of_ff`.

### Status

- Definition 9.96.1, Remark 9.96.2, Lemmas 9.96.3, 9.96.6, 9.96.8 and 9.96.12, Remark 9.96.7, Construction 9.96.9, Propositions 9.96.10, 9.96.11, 9.96.13, 9.96.17, 9.96.20, 9.96.21 and 9.96.24, Theorems 9.96.14, 9.96.18 and 9.96.19, Corollary 9.96.22 and Remarks 9.96.15, 9.96.16, 9.96.23 and 9.96.25 are results of this project, checked by the referee report on them.
- Changed from the report: its repairs R1 (the two integral closures in Zariski's Main Theorem), R2 (the dimension of $T$, the source of the finite type of $S$, and the faithful flatness step), R3 (the center criterion of Proposition 9.96.17), R4 (the source of M($K_n$)) and R6 (the Route 1 table) are applied here. Its repairs R5 and R7 are applied in Section 9.97. Part 4 of Proposition 9.96.10 is called a form of (QF), because it is not literally Definition 9.90.8. In Theorem 9.96.19 the element $t_2$ is replaced by an element $u$ transcendental over $K_n$. The false first form of Proposition 9.96.17, part 2, is replaced, and the claim that it refuted an earlier sketch is withdrawn.
- Added for this section: Lemma 9.96.4, written from the short proof that the report suggests, Example 9.96.5, and the case of Proposition 9.96.24 where $t_1$ is algebraic over $L_{t_2}$. They have not had an outside reading.
- Relativity: the section rests on Sections 3.47, 3.58, 4.1, 9.85, 9.86 and Part A of Section 9.87, which have internal referee reports. Part 4 of Corollary 9.96.22 and Remark 9.96.23 rest also on Sections 9.87 and 9.90 at a general $m$. No outside resolution theorem is used. Route (B) of Remark 9.96.25 is CONDITIONAL.
- Pointer added later: Remark 9.96.25 points to Section 9.98, which proves CP2' for $m = 2$ relative to the theorems CP and CJS of Section 9.98.
- Pointer added later: Remark 9.96.25 and What stays open, items 1, 2 and 6, point to Section 9.100, which proves route (B) without (R0) and (R1), and so CP2' for every $m \ge 2$ (Corollary 9.100.17).
- Lean: not yet formalized. A Lean plan exists. The algebraic cores are `prod_shift_eq`, `lagrange_shift_identity`, `integral_coeffs_of_lagrange`, `newton_fibre` (reusing `T5ChartState.map_eq_X_pow` and `exists_chartRelation` of tamnd/singularity-lean#1200), `center_iff_dominates`, `monomial_descent` and `max_ideal_of_ff`. The named hypotheses are `ZMT_hyp`, `Iso_9_87_5`, `M_K0`, `Cor_3_58_15` and `Lemma_9_85_12`. The plan states Target T* with these hypotheses and the RKT data, and it does not formalize Route 1 or the false forms. The cores `additive_coeff_bound` and `root_value_bound` serve Section 9.97.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. If an approximant $b$ of $t_1$ lies in a field $V$ that is rational over $K_0$, then the chart of Section 3.58 gives a state of $V$ that is quasi-finite over $U$, and every element of the integral closure has a lift to $F$ by Lagrange interpolation at the conjugates of $b$. The only analytic input is that the conjugates of $b$ are far from each other relative to $\pi$ and that $\Phi'$ has the same value at all of them. Both follow from the uniqueness of the extension of the valuation. Then the maximal ideal of the special state is generated by elements of $F$, and the isolation criterion of Theorem 9.87.5 does the rest.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorems 7.2 and 7.5 (a flat local homomorphism is faithfully flat, and then $IT \cap S = I$), in Theorem 9.96.14 and Exercise 5. Theorem 9.3 (lying over and incomparability for integral extensions), in Proposition 9.96.20. Theorem 15.6 (the dimension formula), in Proposition 9.96.10, Theorem 9.96.19 and Remark 9.96.23.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Section 3.1 (Chevalley's extension theorem), in Remark 9.96.2. Theorem 3.2.15 (the extensions of a valuation to a normal extension are conjugate), in Lemma 9.96.4, Remark 9.96.7 and Proposition 9.96.17.
- [Stacks] The Stacks project, the chapter on commutative algebra. Used: Tag 00PK (quasi-finite at a prime) and Tag 00Q9 (Zariski's Main Theorem in its algebraic form), in Propositions 9.96.10 and 9.96.20.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: 18.12.13 (Zariski's Main Theorem), in Proposition 9.96.10.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the pseudo Cauchy sequences of transcendental type, through Section 3.58, in Lemma 9.96.8.

Cross-references: Section 3.45 (Definitions 3.45.1 to 3.45.3, facts (a) and (b), Proposition 3.45.10, Lemma 3.45.17), Section 3.46 (Definition 3.46.1), Section 3.47 (Theorem 3.47.2), Section 3.48 (Theorem 3.48.7), Section 3.52 (Lemma 3.52.1), Section 3.58 (Lemmas 3.58.5 and 3.58.6, Theorem 3.58.7, Remarks 3.58.8 and 3.58.10, Corollary 3.58.15), Section 4.1 (Theorem 4.1.1), Section 9.1 (Definition 9.1.1, Lemma 9.1.2), Section 9.2 (Theorem 9.2.4), Section 9.8 (Definition 9.8.1), Section 9.10 (Definition 9.10.15), Section 9.58 (Setting, Theorems 9.58.2 and 9.58.6), Section 9.69 (Definition 9.69.1, Proposition 9.69.2), Section 9.71 (Setting 9.71.6, Theorem 9.71.8, Corollary 9.71.11), Section 9.85 (Setting 9.85.11 and the claim after it, Lemma 9.85.12, Theorem 9.85.14), Section 9.86 (Setting, Proposition 9.86.9, Remark 9.86.16), Section 9.87 (Setting, Lemmas 9.87.1, 9.87.3 and 9.87.7, Theorems 9.87.5, 9.87.9 and 9.87.18, Proposition 9.87.14), Section 9.89 (Theorem 9.89.2), Section 9.90 (Theorem 9.90.7, Definition 9.90.8, Theorem 9.90.19, Question 9.90.20), Section 9.92 (Lemma 9.92.1, Proposition 9.92.3, Theorems 9.92.5 and 9.92.9, Corollaries 9.92.6 and 9.92.7, Remark 9.92.12), Section 9.95 (Corollary 9.95.12, Theorem 9.95.18, Remark 9.95.23), Section 9.97 (Theorem 9.97.2, Remark 9.97.3), Section 9.100 (Lemma 9.100.5, Theorems 9.100.10 and 9.100.12, Corollary 9.100.17), Section 14.17 (Definition 14.17.13).
