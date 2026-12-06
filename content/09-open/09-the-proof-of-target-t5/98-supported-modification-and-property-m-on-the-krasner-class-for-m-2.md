---
title: "Supported modification and Property M on the Krasner class for m = 2"
nodes: []
sources: [CP19, CJS20, Har, EGA2, EGA4, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Supported modification and Property M on the Krasner class for $m = 2$

Section 9.95 gives a criterion for the descent of the chart of a captured root (Theorem 9.95.18 and Corollary 9.95.20). The criterion needs a regular local ring $R$ of the field $E' = E(a)$ with hypothesis (R), and the support condition $V(h) \subseteq V(\ell)$. Section 9.95 does not construct such a ring (Remark 9.95.23). This section constructs it for $m = 2$, relative to two theorems from the literature on excellent schemes. The first is the principalization of ideals on regular excellent schemes of dimension three by Cossart and Piltant [CP19, Proposition 4.4]. We call it Theorem CP. The second is the embedded resolution of reduced closed subschemes of dimension at most two by Cossart, Jannsen and Saito [CJS20, Corollary 0.4]. We call it Theorem CJS. With these two theorems we prove M on the Krasner class $\mathcal K_i$ of Section 9.69, and on its mirror class, for $m = 2$.

We prove these things.

- Cofinal Krasner approximation of $t_i$ over the field $E_j = K_0(t_j)$ is the same as Krasner approximability of $t_i$ over the closure $L_{t_j}$ (Lemma 9.98.4). The proof is direct, and it does not use the transcendence of $t_i$ over $L_{t_j}$.
- The captured root (Lemma 9.98.5). For each finite set $\Sigma \subseteq F^\times$, cofinal Krasner approximation gives an element $a$, separable algebraic over $E_j$ of some degree $n$, that $t_i$ captures in the sense of (Cap) of Section 9.95. The field $E' = E_j(a)$ lies in $F^h$, and it has property M by Theorem 4.8.24 (Target T1). Each element of $\Sigma$ is an element of $E'$ times a unit of the chart.
- The supported modification. For $m = 2$, Theorems CP and CJS give a projective modification of $\operatorname{Spec}R$ that is an isomorphism over $D(H)$, such that $\ell^N/H$ lies in the new local ring and $H$ is a monomial there (Lemmas 9.98.6 and 9.98.7). Such a modification is one blowup (Lemma 9.98.8), so the element $h$ of Proposition 9.95.16, part 4, moves along with it (Lemma 9.98.9). This gives (R) with the support condition (Proposition 9.98.10).
- Theorem 9.98.11. Assume Theorems CP and CJS. Let $m = 2$. If $t_i$ has cofinal Krasner approximation over $E_j$, then M($F$) holds.
- Corollary 9.98.12. Assume Theorems CP and CJS. For $m = 2$, M holds on $\mathcal K_i$ and on its mirror class. So CP2', (N1-K) and (N2-K) hold for $m = 2$, and we get another proof of M($F_{ex}$) for $m = 2$.

The examples show the shape of a target (Example 9.98.13), why the bound $D$ must come before the root (Example 9.98.14), and the support condition after one blowup (Example 9.98.15). Remark 9.98.16 explains why we do not replace principalization by a resolution of singularities. Remark 9.98.17 explains why the method stops at $m = 2$.

The idea is short. A target $f \in \Sigma$ is a rational function of $t_i$ over $E_j$. If a root $a$ is closer to $t_i$ than each root of each target, then each target is an element $q_f$ of $E'$ times a unit of the chart $B_* = R[u]_{(\mathfrak{m}_R, u)}$. Target T1 makes the elements $q_f$ monomials of a state of $E'$, totally ordered by divisibility. The descent of Section 9.95 needs that every prime factor of $h$ divides $\ell$. We force this by a modification over $D(H)$ that puts $\ell^N/H$ into the local ring. The modification is a single blowup, so the new ring has a new element $\tilde h$, and $\tilde h$ divides a power of $H$.

The method stops at $m = 2$ for one reason. The ring $R$ has dimension $m + 1$, and Theorems CP and CJS are used in dimension three. For $m \ge 3$ we would need principalization with support and embedded resolution in dimension $m + 1 \ge 4$ in characteristic $p$. These are open. Every other step works for every $m \ge 2$ (Remark 9.98.17).

### Setting

We keep the data of Target T5 (Definition 9.1.1). So $k$ is algebraically closed of characteristic $p > 0$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, $E = K_0(t_1)$ and $F = E(t_2) = k(x, t_1, t_2)$. We fix a big field $\mathbb{M}$ with its valuation $\nu$, as in the text before Definition 9.8.1. So $\mathbb{M}$ is complete and algebraically closed, and it contains $\hat F$. All conjugates and distances below are taken in $\mathbb{M}$ with this one valuation $\nu$. For $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$ in $\mathbb{M}$ (Definition 9.8.1). For a subfield $B$ of $\mathbb{M}$, $B^{\mathrm{sep}}$ is the separable closure of $B$ in $\mathbb{M}$. We have $F \subseteq F^h \subseteq \hat F \subseteq \mathbb{M}$. Let $\tilde\Omega$ be the algebraic closure of $F^h$ in $\mathbb{M}$, and let $\bar\nu$ be the restriction of $\nu$ to $\tilde\Omega$. We use Part D of Section 9.95 with this choice of $\tilde\Omega$ and $\bar\nu$.

For $\{i, j\} = \{1, 2\}$ put $E_j = K_0(t_j)$. By Lemma 9.1.2, parts 3 and 4, $E_j$ is immediate over $K_0$, $F = E_j(t_i)$, and $t_i$ is transcendental over $E_j$. So $E_j \subseteq F$ and $t = t_i$ satisfy the Setting of Part D of Section 9.95 with $E_j$ in place of $E$. The residue field of $F$ is $k$ (Lemma 9.1.2, part 2), so the Setting of Section 9.95 applies to $F$. For $m \ge 2$ the group $\Gamma$ is dense in $\mathbb{R}$, because a subgroup of $\mathbb{R}$ that is not cyclic is dense (Exercise 1). Each element of $\Gamma$ is the value of a Laurent monomial in $x$, so it is the value of an element of $K_0^\times$.

We use states, monomials, later states and the rules (U), (C) and (D) of Definition 3.45.2, the property M of Definition 3.45.3, problems and the set $\operatorname{Ext}(F)$ of the Setting of Section 9.86, local rings, étale pairs and isolated rings as in the Setting of Section 9.95, and the charts $R[I/f]$ and the local rings $\mathcal{O}(R, I, \mu)$ of Lemma 14.13.5. A local ring of a field is always dominated by its valuation, and its residue field is $k$.

Schemes are Noetherian. We use these standard facts.

- (G1) A finitely generated algebra over a field is excellent, and so are its localizations and the schemes of finite type over it [EGA4, Scholie 7.8.3].
- (G2) Let $X$ be a Noetherian scheme and $\mathcal{I}$ a coherent ideal. The blowup of $X$ along $\mathcal{I}$ is an isomorphism over $X \setminus V(\mathcal{I})$ [Har, Chapter II, Proposition 7.13 (b)]. It is projective if $X$ has an ample invertible sheaf, for example if $X$ is projective over an affine scheme [Har, Chapter II, Proposition 7.10 (b)]. A composite of projective morphisms to an affine scheme is projective [EGA2, Proposition 5.5.5 (ii)], and a projective morphism is proper. A projective morphism $Y \to \operatorname{Spec}R$ is a closed immersion $Y \to \mathbb{P}^q_R$ followed by the projection [EGA2, Section 5.5].
- (G3) The blowup of a regular scheme along a regular closed subscheme is regular. This is the fact that (S1) of Section 3.48 uses. The blowup of an integral scheme along a closed subscheme that does not contain the generic point is integral, because the Rees algebra of a domain along a nonzero ideal is a domain.
- (G4) The valuative criterion of properness [Har, Chapter II, Theorem 4.7]. Let $\rho \colon Y \to \operatorname{Spec}R$ be proper with $Y$ integral and birational over the domain $R$, with fraction field $K$, and let $\mu$ be a valuation of $K$ with $R \subseteq \mathcal{O}_\mu$. Then $\mu$ has exactly one center $y$ on $Y$: $\mathcal{O}_{Y, y} \subseteq \mathcal{O}_\mu$, and $\mathcal{O}_{Y, y}$ is dominated by $\mu$. The point $\rho(y)$ is the center of $\mu$ on $\operatorname{Spec}R$.
- (G5) A regular local ring is a unique factorization domain [Mat, Theorem 20.3]. For a Noetherian integral separated locally factorial scheme, the Picard group is the divisor class group [Har, Chapter II, Corollary 6.16], and the divisor class group of the spectrum of a unique factorization domain is $0$ [Har, Chapter II, Proposition 6.2]. For Noetherian domains $A \subseteq B$ with $B$ finitely generated over $A$ and with the same fraction field, and a prime $\mathfrak{P}$ of $B$, $\operatorname{ht}\mathfrak{P} \le \operatorname{ht}(\mathfrak{P} \cap A)$ [Mat, Theorem 15.5].

### Part A. The two cited theorems

We use two theorems from the literature. We state them as cited results. We do not prove them.

**Theorem 9.98.1 (Theorem CP, principalization in dimension three).** Let $S$ be a regular, Noetherian, irreducible, excellent scheme of dimension three, and let $\mathcal{I} \subseteq \mathcal{O}_S$ be a nonzero ideal sheaf. Then there is a finite sequence $S = S(0) \leftarrow S(1) \leftarrow \dots \leftarrow S(r)$ with these properties.

1. For each $j < r$, $S(j+1) \to S(j)$ is the blowup along a regular integral closed subscheme $Y(j) \subseteq S(j)$, and $Y(j)$ lies in the set of the points $s \in S(j)$ where $\mathcal{I}\mathcal{O}_{S(j), s}$ is not principal.
2. $\mathcal{I}\mathcal{O}_{S(r)}$ is locally principal.

Status: a theorem from the literature, cited and not proved here. It is [CP19, Proposition 4.4]. It extends [CP08, Proposition 4.2] to regular excellent schemes of dimension three. Section 12.21 cites it as Theorem 12.21.2, in the same form.

This statement is not in Lean.

**Theorem 9.98.2 (Theorem CJS, embedded resolution in dimension two).** Let $Z$ be a regular, Noetherian, excellent scheme of any dimension, and let $X \subseteq Z$ be a reduced closed subscheme of dimension at most two. Then there is a projective surjective morphism $\pi \colon Z' \to Z$ that is an isomorphism over $Z \setminus X$, such that $\pi^{-1}(X)$ with its reduced structure is a simple normal crossings divisor on $Z'$.

Status: a theorem from the literature, cited and not proved here. It is [CJS20, Corollary 0.4], in the numbering of the arXiv version. Section 3.48 quotes it word for word, and it adds the facts (S1), that $Z'$ is regular, and (S2), that the components of $\pi^{-1}(X)_{\mathrm{red}}$ meet transversally. We use (S1) and (S2) as there.

This statement is not in Lean.

Both theorems need excellence. In this section they are applied to the spectrum of a local ring essentially of finite type over $k$ and to schemes of finite type over it, which are excellent by (G1). Neither theorem needs a perfect residue field. The handbook already depends on both theorems through Theorem 3.48.7.

### Part B. Cofinal Krasner approximation

The Krasner class asks for approximants over the complete field $L_{t_j}$. The chart of Section 9.95 needs a root of a polynomial over the smaller field $E_j$. We first show that the two forms are the same.

**Definition 9.98.3 (conjugate distance and cofinal Krasner approximation).** Let $B$ be a subfield of $\mathbb{M}$.

1. For $a \in B^{\mathrm{sep}}$ with minimal polynomial $Q_B$ over $B$, put $\kappa_B(a) = \max\{\nu(a - a') : a' \in \mathbb{M}, \ Q_B(a') = 0, \ a' \ne a\}$, and $\kappa_B(a) = -\infty$ if $a \in B$. The roots $a'$ are the $B$-conjugates of $a$.
2. Let $y \in \mathbb{M}$. We say that $y$ has *cofinal Krasner approximation* over $B$, and we write CKA($B, y$), if for each $D \in \mathbb{R}$ there is $a \in B^{\mathrm{sep}}$ with $\nu(y - a) > \max(D, \kappa_B(a))$.

Status: a definition of this project from the audit of an external note, checked by the referee report on it. For a henselian field $B$ the number $\kappa_B(a)$ is the $\kappa_B(a)$ of the Setting of Section 9.69. For a field $B$ that is not henselian it uses the fixed valuation $\nu$ of $\mathbb{M}$.

This statement is not in Lean.

**Lemma 9.98.4 (cofinal Krasner approximation and the Krasner class).** Let $U$ be a subfield of $\mathbb{M}$, let $L$ be its closure in $\mathbb{M}$, and let $y \in \mathbb{M}$. Then CKA($U, y$) holds if and only if $y$ is Krasner approximable over $L$ in the sense of the Setting of Section 9.69. In particular, for the data of Target T5, $t_1$ is Krasner approximable over $L_{t_2}$ if and only if CKA($E_2, t_1$) holds, and each field of $\mathcal K_i$ satisfies CKA($E_2, t_1$).

Status: a result of this project from the audit of an external note, checked by the referee report on it. The external note derives the statement from two of its own results. The referee report replaces them by this direct proof (repair R1). The proof does not use the transcendence of $y$ over $L$. It uses Theorem 4.2.9 (Krasner's lemma).

This statement is not in Lean.

*Proof.* The field $L$ is complete with a valuation of rank one, so it is henselian, and $U$ is dense in $L$.

($\Rightarrow$) Let $a \in U^{\mathrm{sep}}$. Its minimal polynomial over $L$ divides its minimal polynomial over $U$. So $a$ is separable over $L$, its $L$-conjugates are among its $U$-conjugates, and $\kappa_L(a) \le \kappa_U(a)$. By CKA($U, y$), for each $n \ge 1$ there is $a_n \in U^{\mathrm{sep}}$ with $\nu(y - a_n) > \max(n, \kappa_U(a_n)) \ge \max(n, \kappa_L(a_n))$. So the elements $a_n$ are Krasner approximants of $y$ over $L$.

($\Leftarrow$) Let $D \in \mathbb{R}$. Take a Krasner approximant $b$ of $y$ over $L$ with $\nu(y - b) > D$, and put $\gamma = \nu(y - b)$. So $b$ is separable over $L$ and $\gamma > \max(D, \kappa_L(b))$. Let $P = X^d + \sum_{i < d}p_iX^i \in L[X]$ be the minimal polynomial of $b$ over $L$. Put $\varepsilon = d(\gamma - \min(0, \nu(b)))$. Since $U$ is dense in $L$, there are $u_i \in U$ with $\nu(u_i - p_i) > \varepsilon$ for $i < d$. Put $P_0 = X^d + \sum_{i < d}u_iX^i \in U[X]$. Then $P_0(b) = \sum_{i < d}(u_i - p_i)b^i$, so
$$\nu(P_0(b)) > \varepsilon + d\min(0, \nu(b)) = d\gamma.$$
Write $P_0 = \prod_{q=1}^d(X - a_q)$ in $\mathbb{M}[X]$. Then $\sum_q\nu(b - a_q) = \nu(P_0(b)) > d\gamma$, so there is a root $a = a_q$ with $\nu(b - a) > \gamma$.

First, $L(a) = L(b)$. The field $L(a)$ is henselian, because it is a finite extension of the henselian field $L$. The conjugates of $b$ over $L(a)$ are among its $L$-conjugates, so $\nu(a - b) > \gamma > \kappa_L(b)$ is larger than $\nu(b' - b)$ for each conjugate $b' \ne b$ of $b$ over $L(a)$. Theorem 4.2.9 over $L(a)$ gives $b \in L(a)$. So $d = [L(b) : L] \le [L(a) : L] \le \deg P_0 = d$. Hence $L(a) = L(b)$, and $P_0$ is the minimal polynomial of $a$ over $L$. So $P_0$ is irreducible over $L$, hence over $U$, and $a$ is separable over $L$, because $L(a) = L(b)$ is separable over $L$. So $a \in U^{\mathrm{sep}}$, and the $U$-conjugates of $a$ are its $L$-conjugates. So $\kappa_U(a) = \kappa_L(a)$.

Second, $\kappa_L(a) = \kappa_L(b)$. If $d = 1$, both are $-\infty$. Let $d \ge 2$, and let $\sigma$ be an automorphism of the algebraic closure of $L$ in $\mathbb{M}$ over $L$. Since $L$ is henselian, $\nu \circ \sigma = \nu$ on this algebraic closure. Put $\delta = \nu(a - b)$, so $\nu(\sigma a - \sigma b) = \delta > \kappa_L(b)$. Since $L(a) = L(b)$, $\sigma a \ne a$ if and only if $\sigma b \ne b$. If $\sigma b \ne b$, then $\nu(\sigma b - b) \le \kappa_L(b) < \delta$, and
$$\sigma a - a = (\sigma a - \sigma b) + (\sigma b - b) + (b - a)$$
has the value $\nu(\sigma b - b)$, because the other two terms have the larger value $\delta$. The $L$-conjugates of $a$ and of $b$ are the elements $\sigma a$ and $\sigma b$. So $\kappa_L(a) = \kappa_L(b)$.

Finally, $\nu(y - a) \ge \min(\nu(y - b), \nu(b - a)) = \gamma$, and in fact $\nu(y - a) = \gamma$, because $\nu(b - a) > \gamma$. So $\nu(y - a) = \gamma > \max(D, \kappa_L(b)) = \max(D, \kappa_U(a))$. This is CKA($U, y$).

For the last claims take $U = E_2 = K_0(t_2)$, so $L = L_{t_2}$, and $y = t_1$. A field of $\mathcal K_i$ has $t_1$ Krasner approximable over $L_{t_2}$ (Definition 9.69.1, part 1). $\square$

### Part C. The captured root

The next lemma chooses the root and the scales for one finite set of targets. The order of the choices matters: the bound $D$ comes from the targets, and the root comes after it (Example 9.98.14).

**Lemma 9.98.5 (the captured root).** Assume the data of Target T5 with $m \ge 2$. Let $\{i, j\} = \{1, 2\}$, assume CKA($E_j, t_i$), and let $\Sigma \subseteq F^\times$ be finite. Then there are $a \in E_j^{\mathrm{sep}}$, with minimal polynomial $Q$ over $E_j$ of degree $n \ge 1$, and $d, d_1 \in K_0^\times$ with these properties.

1. $\kappa_{E_j}(a) < \nu(d) < \nu(d_1) < \nu(t_i - a)$. If $n \ge 2$, then (Cap) of Section 9.95 holds for $E_j$, $t = t_i$, $Q$, $\tilde\Omega$ and $\bar\nu$, with $e = 0$. Then $z_0 = t_i$, $c = a$, $u = (t_i - a)/d_1$ and $\ell = d_1/d \in K_0$.
2. $a \in F^h$. Put $E' = E_j(a)$ and $F' = F(a)$. Then $[F' : F] = n$, $F' = E'(t_i)$, $t_i$ and $u$ are transcendental over $E'$, $F' = E'(u)$, and $\nu(u) > 0$. The field $E'$ has the value group $\Gamma$, which is free of rank $m$, and the residue field $k$, and M($E'$) holds.
3. Put $u = (t_i - a)/d_1$. For each nonzero $P \in E_j[X]$ we have $P(a) \ne 0$, and $G_P(U) = P(a + d_1U)/P(a)$ is a polynomial in $E'[U]$ with constant term $1$ whose other coefficients have positive value. For $f = P_1(t_i)/P_2(t_i) \in \Sigma$ with $P_1, P_2 \in E_j[X]$, we have
$$f = q_f\,\frac{G_{P_1}(u)}{G_{P_2}(u)}, \qquad q_f = \frac{P_1(a)}{P_2(a)} \in E'^\times.$$

Status: a result of this project from the audit of an external note, checked by the referee report on it, with the repairs R2 to R7. The external note treats roots of degree $p$. Here the degree $n$ is arbitrary, and $\kappa_{E_j}(a)$ is taken over all $E_j$-conjugates. The form of part 3 is written for this section. It rests on Lemma 9.95.15 and on Theorem 4.8.24 (Target T1). It uses no outside resolution theorem.

This statement is not in Lean.

*Proof.* Write each $f \in \Sigma$ as $P_1(t_i)/P_2(t_i)$ with nonzero $P_1, P_2 \in E_j[X]$, and let $\mathcal{P}$ be the finite set of these polynomials. For $P \in \mathcal{P}$ let $\Delta(P)$ be the largest value $\nu(t_i - \theta)$ over the roots $\theta \in \mathbb{M}$ of $P$, with $\Delta(P) = -\infty$ if $P$ is constant. Since $t_i$ is transcendental over $E_j$, $t_i \ne \theta$, and $\Delta(P) < \infty$. Choose $D \in \mathbb{R}$ with $D > \Delta(P)$ for each $P \in \mathcal{P}$ (repair R7). By CKA($E_j, t_i$) there is $a \in E_j^{\mathrm{sep}}$ with $\nu(t_i - a) > \max(D, \kappa_{E_j}(a))$. Since $\Gamma$ is dense in $\mathbb{R}$, there are $d, d_1 \in K_0^\times$ with
$$\max(D, \kappa_{E_j}(a)) < \nu(d) < \nu(d_1) < \nu(t_i - a).$$

1. The first claim is the choice. Let $n \ge 2$. The roots of $Q$ lie in $\tilde\Omega$, and $\kappa = \max_{q \ge 2}\bar\nu(a - a_q)$ of Part D of Section 9.95 is $\kappa_{E_j}(a)$, because $\bar\nu$ is the restriction of $\nu$ (repair R4). With $e = 0$ this is (Cap). The formulas for $z_0$, $c$, $u$ and $\ell$ are those of Part D with $e = 0$. So no residue correction is needed (repair R6).

2. If $n = 1$, then $a \in E_j$, $E' = E_j$ and $F' = F$. If $n \ge 2$, Lemma 9.95.15, part 1, gives $a \in F^h$, $[F' : F] = n$, $F' = E'(t_i)$, and that $t_i$ is transcendental over $E'$ (repairs R2 and R5). In both cases $u = (t_i - a)/d_1$ is transcendental over $E'$, $E'(u) = E'(t_i) = F'$, and $\nu(u) = \nu(t_i - a) - \nu(d_1) > 0$. Now $K_0 \subseteq E' \subseteq F^h$. The extension $F^h/F$ is immediate (Section 3.45, fact (a)), and $F$ is immediate over $K_0$ (Lemma 9.1.2, part 2). So $\nu(E'^\times) = \Gamma$, which is free of rank $m$ by Definition 9.1.1, and the residue field of $E'$ is $k$. The field $E'$ is finitely generated over $k$, with $\operatorname{trdeg}_kE' = \operatorname{trdeg}_kE_j = m + 1$, and its valuation has rank one, so its valuation ring has Krull dimension $1$. These are the hypotheses of Theorem 4.8.1 with $r = m$. So M($E'$) holds by Theorem 4.8.24 (repair R3).

3. Let $P \in \mathcal{P}$ be nonconstant, and let $\theta$ be a root of $P$. Then $\nu(t_i - \theta) \le \Delta(P) < D < \nu(t_i - a)$, so
$$\nu(a - \theta) = \nu((a - t_i) + (t_i - \theta)) = \nu(t_i - \theta) < D < \nu(d_1).$$
In particular $a \ne \theta$, so $P(a) \ne 0$. Write $P = c_P\prod_\theta(X - \theta)$, with the roots counted with multiplicity. Then
$$G_P(U) = \frac{P(a + d_1U)}{P(a)} = \prod_\theta\Big(1 + \frac{d_1}{a - \theta}U\Big).$$
Each $d_1/(a - \theta)$ has positive value, so the coefficients of $G_P$ other than the constant term $1$ are elementary symmetric functions of elements of positive value, and they have positive value. They lie in $E'$, because $P(a + d_1U)/P(a) \in E'[U]$. For a constant $P$, $G_P = 1$. Since $t_i = a + d_1u$, $P(t_i) = P(a)G_P(u)$. Dividing the formulas for $P_1$ and $P_2$ gives the formula for $f$. $\square$

So, after the choices, a target is an element of $E'$ times a polynomial in $u$ with constant term $1$ and coefficients of positive value. On a chart $R[u]_{(\mathfrak{m}_R, u)}$ whose base $R$ contains these coefficients, such a polynomial is a unit. The whole difficulty is to choose $R$ so that the chart descends.

### Part D. The supported modification

In this part $R$ is a regular local ring of dimension three, essentially of finite type over $k$, with fraction field $K$, and $\mu$ is a valuation of $K$ of rank one that dominates $R$. We modify $\operatorname{Spec}R$ over the open set $D(H) = \operatorname{Spec}R[1/H]$ without change, so that a quotient $\ell^N/H$ of positive value becomes regular at the center of $\mu$.

**Lemma 9.98.6 (supported principalization).** Assume Theorem CP. Let $R$ and $\mu$ be as above, and let $H, \ell \in R$ be nonzero, with $N\mu(\ell) > \mu(H)$ for an integer $N \ge 1$. Then there is a projective morphism $\rho_0 \colon Y_0 \to \operatorname{Spec}R$ with these properties.

1. $Y_0$ is regular and integral, of dimension at most three, and $\rho_0$ is an isomorphism over $D(H)$.
2. Let $y_0$ be the center of $\mu$ on $Y_0$, and put $R'_0 = \mathcal{O}_{Y_0, y_0}$. Then $R \subseteq R'_0$ and $\ell^N/H \in R'_0$.

Status: a result of this project from the audit of an external note, checked by the referee report on it, with the repair R8. It depends on Theorem CP (Theorem 9.98.1). It is the original step of the external note. The referee report adds the induction for the support and the projectivity.

This statement is not in Lean.

*Proof.* Put $S = \operatorname{Spec}R$. It is regular, Noetherian and irreducible, of dimension three, and it is excellent by (G1). Let $\mathcal{I}$ be the ideal sheaf of $(H, \ell^N)$. It is not zero. Theorem CP gives $S = S(0) \leftarrow \dots \leftarrow S(r)$. Let $V_j$ be the preimage of $D(H)$ in $S(j)$. We show by induction on $j$ that $V_j \to D(H)$ is an isomorphism and that $\mathcal{I}\mathcal{O}_{S(j)}$ is the unit ideal on $V_j$. For $j = 0$ this holds, because $H \in \mathcal{I}$ is a unit on $D(H)$. Assume it for $j < r$. At each point $s \in V_j$ the ideal $\mathcal{I}\mathcal{O}_{S(j), s}$ is the unit ideal, so it is principal. By Theorem CP, part 1, $Y(j) \cap V_j = \emptyset$. By (G2), $S(j+1) \to S(j)$ is an isomorphism over $V_j$. So $V_{j+1} \to V_j \to D(H)$ is an isomorphism, and $\mathcal{I}\mathcal{O}_{S(j+1)}$ is the unit ideal on $V_{j+1}$.

Put $Y_0 = S(r)$ and let $\rho_0$ be the composite. By (G3) and induction, each $S(j)$ is regular, and it is integral, because $Y(j)$ misses the nonempty open set $V_j$, which contains the generic point. By (G2) and induction, each $S(j)$ is projective over $S$, so $\rho_0$ is projective. The map $\rho_0$ is an isomorphism over $D(H)$, which is not empty, so $\rho_0$ is birational. Each local ring of $Y_0$ is a localization of a finitely generated $R$-algebra with fraction field $K$, so it has dimension at most $\dim R = 3$ by (G5). This is part 1.

By (G4), $\mu$ has a center $y_0$ on $Y_0$, and $R \subseteq R'_0 \subseteq \mathcal{O}_\mu$, with $R'_0$ dominated by $\mu$. By Theorem CP, part 2, $(H, \ell^N)R'_0 = \varphi R'_0$ for some nonzero $\varphi$. Write $H = \varphi\alpha$, $\ell^N = \varphi\beta$ and $\varphi = \gamma H + \delta\ell^N$ with $\alpha, \beta, \gamma, \delta \in R'_0$. Then $1 = \gamma\alpha + \delta\beta$, so $\alpha$ or $\beta$ is a unit of the local ring $R'_0$. Now $\mu(\beta) - \mu(\alpha) = N\mu(\ell) - \mu(H) > 0$ and $\mu(\alpha) \ge 0$, so $\mu(\beta) > 0$, and $\beta$ is not a unit. So $\alpha$ is a unit, and $\ell^N/H = \beta/\alpha \in R'_0$. $\square$

**Lemma 9.98.7 (boundary resolution).** Assume Theorem CJS. Let $R$, $\mu$, $H$ and $\rho_0 \colon Y_0 \to \operatorname{Spec}R$ be as in Lemma 9.98.6, part 1, with the center $y_0$ and $R'_0 = \mathcal{O}_{Y_0, y_0}$. Then there is a projective morphism $\rho \colon Y \to \operatorname{Spec}R$ that factors through $\rho_0$, with these properties.

1. $Y$ is regular and integral, and $\rho$ is an isomorphism over $D(H)$.
2. Let $\tilde y$ be the center of $\mu$ on $Y$, and put $\tilde R = \mathcal{O}_{Y, \tilde y}$. Then $R'_0 \subseteq \tilde R$, and there are a subset $Z = \{z_1, \dots, z_t\}$ of a regular system of parameters of $\tilde R$, a unit $\eta \in \tilde R^\times$ and $e \in \mathbb{N}^t$ with $H = \eta z_1^{e_1} \cdots z_t^{e_t}$.

Status: a result of this project from the audit of an external note, checked by the referee report on it, with the repair R9. It depends on Theorem CJS (Theorem 9.98.2) and on the facts (S1) and (S2) of Section 3.48. The last step is Steps 4 and 5 of the proof of Lemma 3.48.4.

This statement is not in Lean.

*Proof.* Let $X$ be the closed subset $\rho_0^{-1}(V(H))$ of $Y_0$ with its reduced structure. If $X = \emptyset$, then $H$ is a unit at each point of $Y_0$. Put $Y = Y_0$ and $\rho = \rho_0$, so $t = 0$ and $\eta = H$. Let $X \ne \emptyset$. The open set $Y_0 \setminus X$ contains $\rho_0^{-1}(D(H))$, so it is not empty, and $X$ is a proper closed subset of the irreducible scheme $Y_0$. Each chain of irreducible closed subsets of $X$ extends by $Y_0$, so $\dim X \le \dim Y_0 - 1 \le 2$. The scheme $Y_0$ is regular and Noetherian, and it is excellent by (G1), since it is of finite type over $R$. Theorem CJS gives a projective surjective morphism $\pi \colon Z' \to Y_0$ that is an isomorphism over $Y_0 \setminus X$, such that $\pi^{-1}(X)_{\mathrm{red}}$ is a simple normal crossings divisor. By (S1), $Z'$ is regular.

The set $\pi^{-1}(Y_0 \setminus X)$ is isomorphic to the irreducible scheme $Y_0 \setminus X$. Let $Y$ be the connected component of $Z'$ that contains it. As in Step 2 of the proof of Lemma 3.48.4, $Y$ is open and closed in $Z'$, it is integral, and its function field is $K$. The inclusion $Y \to Z'$ is a closed immersion, so $Y \to Y_0$ is projective, and $\rho = \rho_0 \circ \pi|_Y$ is projective by (G2). The map $\pi$ is an isomorphism over $Y_0 \setminus X \supseteq \rho_0^{-1}(D(H))$, and $\pi^{-1}(Y_0 \setminus X) \subseteq Y$. So $\rho$ is an isomorphism over $D(H)$. This is part 1.

By (G4), $\mu$ has a center $\tilde y$ on $Y$, and $\pi(\tilde y)$ is the center $y_0$ of $\mu$ on $Y_0$. So $R'_0 = \mathcal{O}_{Y_0, y_0} \subseteq \tilde R$. Steps 4 and 5 of the proof of Lemma 3.48.4, with $Y$ in place of $Z'_0$, $X$ in place of $W$, $\tilde y$ in place of $\xi$ and $H$ in place of $g$, give the subset $Z$ of a regular system of parameters and the form $H = \eta z^e$. These steps use only that $Y$ is regular at $\tilde y$, (S2) for the components of $\pi^{-1}(X)_{\mathrm{red}}$ through $\tilde y$, and that a point of $Y$ lies over $X$ exactly when $H$ lies in its prime ideal. $\square$

The composite $\rho$ is a projective modification of $\operatorname{Spec}R$ that does not change $D(H)$. The next lemma shows that such a modification is one blowup, along an ideal that contains a power of $H$.

**Lemma 9.98.8 (a modification over $D(H)$ is one blowup).** Let $R$ be a regular local ring with fraction field $K$, let $\mu$ be a valuation of $K$ with $R \subseteq \mathcal{O}_\mu$, and let $H \in R$ be nonzero. Let $\rho \colon Y \to \operatorname{Spec}R$ be projective, with $Y$ integral, such that $\rho$ is an isomorphism over $D(H)$. Let $\tilde y$ be the center of $\mu$ on $Y$, and $\tilde R = \mathcal{O}_{Y, \tilde y}$. Then there are a nonzero ideal $I = (f_0, \dots, f_q)$ of $R$ and an integer $M \ge 0$ with $H^M \in I$, such that $Y$ is isomorphic over $R$ to the blowup of $\operatorname{Spec}R$ along $I$. Let $f$ be a generator $f_i$ of least value. Then $f$ is $\mu$-minimal in $I$, $\tilde R = \mathcal{O}(R, I, \mu)$ is the local ring of $R[I/f]$ at the center of $\mu$, and $H^M/f \in \tilde R$.

Status: a result of this project from the audit of an external note, checked by the referee report on it, which found it correct. It uses no outside resolution theorem.

This statement is not in Lean.

*Proof.* By (G2), $\rho$ is a closed immersion $Y \to \mathbb{P}^q_R$ followed by the projection. Let $\mathcal{L}$ be the pullback of $\mathcal{O}(1)$ to $Y$, and let $s_0, \dots, s_q$ be the pullbacks of the coordinates, which generate $\mathcal{L}$. Put $Y_H = \rho^{-1}(D(H)) \cong \operatorname{Spec}R_H$. The ring $R_H$ is a localization of a unique factorization domain, so it is one, and $\operatorname{Pic}(\operatorname{Spec}R_H) = 0$ by (G5). Choose an isomorphism $\tau \colon \mathcal{L}|_{Y_H} \to \mathcal{O}_{Y_H}$. Then $\tau(s_i) \in R_H$, and there are $f_i \in R$ and $M_0 \ge 0$ with $\tau(s_i) = f_i/H^{M_0}$ for all $i$. The sections $s_i$ generate $\mathcal{L}$, so the elements $f_i$ generate the unit ideal of $R_H$. Put $I = (f_0, \dots, f_q)$. Then $IR_H = R_H$, so $H^M \in I$ for some $M \ge 0$, and $I \ne 0$.

The morphism $Y_H \to \mathbb{P}^q_R$ is given by $\mathcal{L}$ and the sections $s_i$ [Har, Chapter II, Theorem 7.1]. Through $\tau$ it is given by $\mathcal{O}_{Y_H}$ and the sections $f_i/H^{M_0}$, so also by the sections $f_i$, since $H^{M_0}$ is a unit on $Y_H$. So $Y_H \to \mathbb{P}^q_R$ is the morphism $\operatorname{Spec}R_H \to \mathbb{P}^q_R$ given by $(f_0 : \dots : f_q)$. The blowup $\operatorname{Bl}_I = \operatorname{Proj}\bigoplus_nI^n$ is an integral closed subscheme of $\mathbb{P}^q_R$, through the surjection $R[X_0, \dots, X_q] \to \bigoplus_nI^n$ with $X_i \mapsto f_i$. Over $D(H)$ the ideal $I$ is the unit ideal, so $\operatorname{Bl}_I$ is isomorphic to $D(H)$ there, embedded in $\mathbb{P}^q_R$ by the same morphism $(f_0 : \dots : f_q)$. So $Y$ and $\operatorname{Bl}_I$ are integral closed subschemes of $\mathbb{P}^q_R$ that contain the same nonempty open subscheme, the image of $D(H)$. They have the same generic point, so they have the same underlying closed set. Both are reduced, so they are equal as closed subschemes of $\mathbb{P}^q_R$ over $R$.

Let $f = f_i$ be a generator of least value. Each element of $I$ is a combination of the $f_l$ with coefficients in $R \subseteq \mathcal{O}_\mu$, so $f$ is $\mu$-minimal in $I$, and $f \ne 0$. By Lemma 14.13.5, part 1, $R[I/f] \subseteq \mathcal{O}_\mu$. The chart $\operatorname{Spec}R[I/f]$ is an open subscheme of $\operatorname{Bl}_I = Y$, and $\mu$ has a center on it. By the uniqueness in (G4), this center is $\tilde y$. So $\tilde R$ is the local ring of $R[I/f]$ at the center of $\mu$, which is $\mathcal{O}(R, I, \mu)$ by Lemma 14.13.5, part 3. Finally $H^M \in I$ gives $H^M/f \in R[I/f] \subseteq \tilde R$. $\square$

Now we return to the chart of Section 9.95. The element $h$ of Proposition 9.95.16, part 4, depends on a presentation $R = k[g_1, \dots, g_M]_{\mathfrak{p}}$ and on an element $h_0$. After one blowup the presentation changes, and the next lemma shows how $h$ changes.

**Lemma 9.98.9 (the transfer of the denominator).** Assume the Setting of Part D of Section 9.95, (Cap), and (R) for a ring $R$ and the ring $C_E$ of Proposition 9.95.16, part 2. Let $R = k[g_1, \dots, g_M]_{\mathfrak{p}}$, $h_0$ and $h = h_0e_0d_1$ be as in Proposition 9.95.16, part 4. Let $H \in R$ with $h \mid H$ in $R$, let $I = (f_0, \dots, f_q)$ be a nonzero ideal of $R$ with $H^M \in I$ for some $M \ge 0$, and let $f$ be a generator $f_i$ of least value. Put $\tilde R = \mathcal{O}(R, I, \nu')$, and assume that $\tilde R$ is regular and that $\ell^N/H \in \tilde R$ for some $N \ge 0$. Then:

1. $\tilde R = k[g_1, \dots, g_M, f_0/f, \dots, f_q/f]_{\tilde{\mathfrak{p}}}$, where $\tilde{\mathfrak{p}}$ is the center of $\nu'$ on $k[g, f_0/f, \dots, f_q/f]$, and $\tilde R$ satisfies (R) with the same ring $C_E$.
2. There are $v \in k[g] \setminus \mathfrak{p}$ and $A \ge 0$ such that $\tilde h_0 = h_0^{A+1}vf$ lies in $C_E \setminus \{0\}$ and $\tilde h_0$ times each generator $g_l$ and $f_i/f$ of part 1 lies in $C_E$. So $\tilde h_0$ is an element $h_0$ of Proposition 9.95.16, part 4, for $\tilde R$ and the presentation of part 1.
3. Put $\tilde h = \tilde h_0e_0d_1 = h\,h_0^Avf$. Then $\tilde h$ divides $H^{1+A+M}$ in $\tilde R$, and $\ell^{N(1+A+M)}/\tilde h \in \tilde R$.

Status: a result of this project from the audit of an external note, checked by the referee report on it, which found it correct. The exponents are written for this section. It rests on Proposition 9.95.16, part 4, and on Lemma 14.13.5, parts 1 to 3. It uses no outside resolution theorem.

This statement is not in Lean.

*Proof.* 1. By Lemma 14.13.5, part 1, $R[I/f] = R[f_0/f, \dots, f_q/f] \subseteq \mathcal{O}_{\nu'}$, and $\tilde R$ is its local ring at the center of $\nu'$. Put $C_1 = k[g, f_0/f, \dots, f_q/f]$, so $C_1 \subseteq C_2 = R[I/f]$. An element of $R$ is $P/w$ with $P, w \in k[g]$ and $w \notin \mathfrak{p}$. Then $\nu'(w) = 0$, so $w \notin \tilde{\mathfrak{p}}$, and $C_2 \subseteq (C_1)_{\tilde{\mathfrak{p}}}$. Lemma 14.13.5, part 2, gives $\tilde R = (C_1)_{\tilde{\mathfrak{p}}}$. The ring $\tilde R$ is regular by assumption, essentially of finite type over $k$, with fraction field $E'$, and dominated by $\nu'$. It contains $R$, so it contains $C_E$, $\ell$ and $c_2, \dots, c_n$. So it satisfies (R).

2. Each $f_i$ lies in $R$, so $f_i = P_i/w_i$ with $P_i, w_i \in k[g]$ and $w_i \notin \mathfrak{p}$. Put $v = \prod_iw_i \notin \mathfrak{p}$. Then $vf_i \in k[g]$ for each $i$, and $vf \in k[g]$. Let $A$ be at least the total degree in $g$ of each $vf_i$. For a polynomial $P \in k[g]$ of total degree at most $A$, $h_0^AP(g) \in C_E$, because $h_0^Ag^\alpha = h_0^{A - |\alpha|}\prod_l(h_0g_l)^{\alpha_l}$ for $|\alpha| \le A$, and $h_0, h_0g_l \in C_E$. So $w_0 = h_0^A(vf) \in C_E$, and $w_0 \ne 0$. Then $\tilde h_0 = h_0w_0 \in C_E \setminus \{0\}$, $\tilde h_0g_l = (h_0g_l)w_0 \in C_E$, and $\tilde h_0(f_i/f) = h_0 \cdot h_0^A(vf_i) \in C_E$.

3. We have $\tilde h = h_0^{A+1}vf\,e_0d_1 = h \cdot h_0^A \cdot v \cdot f$. Here $h \mid H$ in $R$. Also $h_0 \mid h$ in $R$, because $e_0d_1 \in C_0 \subseteq R$, so $h_0^A \mid H^A$. The element $v$ is a unit of $R$, since $v \notin \mathfrak{p}$. By Lemma 9.98.8, or directly because $H^M \in I$, $H^M/f \in R[I/f] \subseteq \tilde R$, so $f \mid H^M$ in $\tilde R$. So $\tilde h \mid H^{1+A+M}$ in $\tilde R$. Finally $\ell^{N(1+A+M)}/\tilde h = (\ell^N/H)^{1+A+M} \cdot H^{1+A+M}/\tilde h \in \tilde R$. $\square$

**Proposition 9.98.10 (hypothesis (R) with the support condition).** Assume Theorems CP and CJS. Assume the data of Target T5 with $m = 2$, let $\{i, j\} = \{1, 2\}$, and let $a$, $Q$, $n \ge 2$, $d$ and $d_1$ be as in Lemma 9.98.5. So (Cap) holds for $E_j$, $t = t_i$ and $Q$ with $e = 0$. Let $\mathcal{T} \subseteq E'^\times$ and $\mathcal{Y} \subseteq E'$ be finite, with $\nu'(y) \ge 0$ for $y \in \mathcal{Y}$. Then there are $C_0$ and $e_0$ as in Proposition 9.95.16, part 2, a ring $\tilde R$ with (R) for the ring $C_E = C_0[e_0a]$, a presentation of $\tilde R$ and an element $\tilde h_0$ as in Proposition 9.95.16, part 4, with the element $\tilde h = \tilde h_0e_0d_1$, and a subset $Z$ of a regular system of parameters of $\tilde R$, such that:

1. $\ell^{\tilde N}/\tilde h \in \tilde R$ for some $\tilde N \ge 0$, that is, the support condition of Corollary 9.95.20 holds for $\tilde R$ and $\tilde h$;
2. $\mathcal{Y} \subseteq \tilde R$;
3. each element of $\mathcal{T}$ is a monomial of the state $(\tilde R, Z)$ of $E'$, and $\mathcal{T}$ is totally ordered by divisibility in $\tilde R$.

Status: a result of this project from the audit of an external note, checked by the referee report on it. It depends on Theorems CP and CJS (Theorems 9.98.1 and 9.98.2), through Lemmas 9.98.6 and 9.98.7. It also uses Theorem 4.8.24 (Target T1), which is in Lean, through Lemma 9.98.5, part 2. The choice of $H$ is the choice of the external note. The use of Lemma 3.48.2, part 4, for the parameters of $D_1$ is written for this section.

This statement is not in Lean.

*Proof.* Choose $C_0$ and $e_0$ as in Proposition 9.95.16, part 2, and put $C_E = C_0[e_0a]$. It is a finitely generated $k$-algebra inside $\mathcal{O}_{E'}$. Let $\mathcal{Y}'$ be the union of $\mathcal{Y}$, the set $\{\ell, c_2, \dots, c_n\}$ of Lemma 9.95.15, part 2, and a finite set of generators of $C_E$ as a $k$-algebra. Each element of $\mathcal{Y}'$ has a value $\ge 0$.

Step 1: a state of $E'$. By Lemma 9.98.5, part 2, M($E'$) holds, so $E'$ has a state $(A^*, D^*)$. Apply M($E'$) to this state and to $\Sigma' = \mathcal{T} \cup \{1\} \cup (\mathcal{Y}' \setminus \{0\})$. This gives a state $(R_1, D_1)$ in which each element of $\Sigma'$ is a monomial and $\Sigma'$ is totally ordered by divisibility. For $y \in \mathcal{Y}' \setminus \{0\}$, $y$ and $1$ are comparable and $\nu'(y) \ge 0$, so $y \in R_1$ by rule (C). So $R_1$ contains $C_E$, $\ell$ and $c_2, \dots, c_n$, and $R_1$ satisfies (R). Its residue field is $k$, so $\dim R_1 = \operatorname{trdeg}_kE' = 3$ by Lemma 3.43.2.

Step 2: the element $H$. Write $R_1 = k[g_1, \dots, g_M]_{\mathfrak{p}}$, choose $h_0$ as in Proposition 9.95.16, part 4, and put $h = h_0e_0d_1 \in R_1 \setminus \{0\}$. Put
$$H = h\prod_{\xi \in D_1}\xi \in R_1 \setminus \{0\}.$$
Since $\nu'(\ell) = \nu(d_1) - \nu(d) > 0$, there is an integer $N \ge 1$ with $N\nu'(\ell) > \nu'(H)$.

Step 3: the modification. Lemma 9.98.6, applied to $R_1$, $\nu'$, $H$, $\ell$ and $N$, gives $\rho_0 \colon Y_0 \to \operatorname{Spec}R_1$ and $R'_0 \ni \ell^N/H$. Lemma 9.98.7 gives $\rho \colon Y \to \operatorname{Spec}R_1$, the ring $\tilde R \supseteq R'_0$, the set $Z$ and $H = \eta z^e$. Lemma 9.98.8 gives $I$ and $M$ with $H^M \in I$ and $\tilde R = \mathcal{O}(R_1, I, \nu')$. The ring $\tilde R$ is regular, and $\ell^N/H \in R'_0 \subseteq \tilde R$. Lemma 9.98.9, applied to $R_1$, $H$ and $I$, gives the presentation, $\tilde h_0$, and $\ell^{N(1+A+M)}/\tilde h \in \tilde R$, and it shows that $\tilde R$ satisfies (R) with the ring $C_E$. This is part 1, with $\tilde N = N(1+A+M)$. Part 2 holds because $\mathcal{Y} \subseteq R_1 \subseteq \tilde R$.

Step 4: the monomials. Let $\xi \in D_1$. Then $\xi \in R_1 \subseteq \tilde R$, and $H/\xi \in R_1$, so $\xi$ divides $H = \eta z^e$ in $\tilde R$. By Lemma 3.48.2, part 4, $\xi = \eta_\xi z^{e_\xi}$ with $\eta_\xi \in \tilde R^\times$ and $e_\xi \in \mathbb{N}^t$. So each element of $D_1$ is a monomial of $(\tilde R, Z)$, and $(\tilde R, Z)$ is a state of $E'$ later than $(R_1, D_1)$. By rule (D), each element of $\mathcal{T}$ is a monomial of $(\tilde R, Z)$. If $\sigma, \tau \in \mathcal{T}$ and $\tau/\sigma \in R_1$, then $\tau/\sigma \in \tilde R$. So $\mathcal{T}$ is totally ordered by divisibility in $\tilde R$. This is part 3. $\square$

### Part E. Property M

**Theorem 9.98.11 (M from cofinal Krasner approximation for $m = 2$).** Assume Theorems CP and CJS. Let $F$ be a field of the data of Target T5 with $m = 2$, and let $\{i, j\} = \{1, 2\}$. If CKA($E_j, t_i$) holds, then M($F$) holds.

Status: a result of this project from the audit of an external note, checked by the referee report on it, with the repair R10. It depends on Theorems CP and CJS (Theorems 9.98.1 and 9.98.2), through Proposition 9.98.10. It uses Theorem 4.8.24 (Target T1). For a finite set $\Sigma$ whose root has degree $n = 1$, the proof uses no outside theorem. The descent through Section 9.95 replaces the descent of the external note, and the total order comes from Target T1, so the extra combinatorial step of the referee report is not needed.

This statement is not in Lean.

*Proof.* By Lemma 5.9.3 it is enough to find, for each finite set $\Sigma \subseteq F^\times$, a state of $F$ in which each element of $\Sigma$ is a monomial and $\Sigma$ is totally ordered by divisibility. Fix $\Sigma$, and let $a$, $Q$, $n$, $d$, $d_1$, $u$, $E'$, $F'$, the polynomials $G_P$ and the elements $q_f$ be as in Lemma 9.98.5. Let $\mathcal{Y}$ be the set of the coefficients of the polynomials $G_P$ for the polynomials $P$ that occur in $\Sigma$, and put $\mathcal{T} = \{q_f : f \in \Sigma\}$. Each element of $\mathcal{Y}$ has a value $\ge 0$.

Case $n = 1$. Then $E' = E_j$ and $F' = F = E_j(u)$. By Lemma 9.98.5, part 2, M($E_j$) holds. Let $(A^*, D^*)$ be a state of $E_j$, and apply M($E_j$) to it and to $\mathcal{T} \cup \{1\} \cup (\mathcal{Y} \setminus \{0\})$. This gives a state $(R_1, D_1)$ in which each $q_f$ is a monomial, $\mathcal{T}$ is totally ordered by divisibility, and $\mathcal{Y} \subseteq R_1$ by rule (C). Put $B = R_1[u]_{(\mathfrak{m}_{R_1}, u)}$. By Lemma 3.45.17 with $s = 1$, $(B, D_1)$ is a state of $E_j(u) = F$, and $R_1^\times \subseteq B^\times$. For each $P$ that occurs, $G_P(u) \in R_1[u]$ has constant term $1$, so $G_P(u) \notin (\mathfrak{m}_{R_1}, u)$, and it is a unit of $B$. So $f = q_f \cdot G_{P_1}(u)/G_{P_2}(u)$ is a monomial of $(B, D_1)$. For $f, g \in \Sigma$, $g/f$ is $q_g/q_f$ times a unit of $B$, and $q_g/q_f$ or $q_f/q_g$ lies in $R_1 \subseteq B$. So $\Sigma$ is totally ordered by divisibility in $B$.

Case $n \ge 2$. Proposition 9.98.10 with $\mathcal{T}$ and $\mathcal{Y}$ gives $C_0$, $e_0$, $\tilde R$, its presentation, $\tilde h$ with $\ell^{\tilde N}/\tilde h \in \tilde R$, and $Z$. Theorem 9.95.18, applied to the ring $\tilde R$ of (R) and the element $\tilde h$, gives a local ring $A_1$ of $F$ such that $(A_1, \tilde B_*)$ is an étale pair, where $\tilde B_* = \tilde R[u]_{(\mathfrak{m}_{\tilde R}, u)}$, and $A_1$ is regular. So $(A_1, \emptyset)$ is a state of $F$. By Proposition 9.95.16, part 1, $\tilde B_*$ is a regular local ring of $F'$, and by Lemma 3.45.17, $(\tilde B_*, Z)$ is a state of $F' = E'(u)$, with $\tilde R^\times \subseteq \tilde B_*^\times$. As in the case $n = 1$, each $G_P(u)$ is a unit of $\tilde B_*$, because $\mathcal{Y} \subseteq \tilde R$. So each $f \in \Sigma$ is a monomial of $(\tilde B_*, Z)$, and $\Sigma$ is totally ordered by divisibility in $\tilde B_*$, because $\mathcal{T}$ is so in $\tilde R$. Also $A_1 \subseteq \tilde B_*$. So the state $(\tilde B_*, Z)$ of $F' \in \operatorname{Ext}(F)$ solves the problem $(A_1, \emptyset, \Sigma)$ of $F$. By Corollary 9.95.11, with $T = \tilde B_*$ and the étale pair $(A_1, \tilde B_*)$, a state $(S', D')$ of $F$ solves the same problem. So each element of $\Sigma$ is a monomial of $(S', D')$, and $\Sigma$ is totally ordered by divisibility in $S'$.

In both cases we have the required state, and Lemma 5.9.3 gives M($F$). $\square$

**Corollary 9.98.12 (M on the Krasner class for $m = 2$).** Assume Theorems CP and CJS, and let $m = 2$.

1. Let $F$ be a field of the data of Target T5. If $t_1$ is Krasner approximable over $L_{t_2}$, or $t_2$ is Krasner approximable over $L_{t_1}$, then M($F$) holds. In particular M holds on each field of $\mathcal K_i$, and on each field of the mirror class, where the roles of $t_1$ and $t_2$ are exchanged. The transcendence clause of Definition 9.69.1, part 1, is not used.
2. CP2' holds (Definition 9.69.1, part 3).
3. (N1-K) and (N2-K) hold (Definition 9.69.1, parts 4 and 5).
4. M($F_{ex}$) holds for each admissible choice of Setting 9.71.6 with $m = 2$. So $F_{ex}$ is not in (O) and not in (O1-K).

Status: a result of this project from the audit of an external note, checked by the referee report on it. It depends on Theorems CP and CJS (Theorems 9.98.1 and 9.98.2), through Theorem 9.98.11. Part 4 is another proof of M($F_{ex}$) for $m = 2$, besides Theorem 9.92.5 and Corollary 9.96.22. It does not use chart states, the rational form of the tower, or Sections 9.87 and 9.90.

This statement is not in Lean.

*Proof.* 1. If $t_1$ is Krasner approximable over $L_{t_2}$, then CKA($E_2, t_1$) holds by Lemma 9.98.4, and Theorem 9.98.11 with $(i, j) = (1, 2)$ gives M($F$). If $t_2$ is Krasner approximable over $L_{t_1}$, Lemma 9.98.4 with $U = E_1$ gives CKA($E_1, t_2$), and Theorem 9.98.11 with $(i, j) = (2, 1)$ gives M($F$). Neither step uses that $t_i$ is transcendental over $L_{t_j}$.

2. By part 1, M holds on each field of $\mathcal K_i$. By Proposition 9.69.2, part 1, this is CP2'.

3. By Proposition 9.69.2, part 2, CP2' gives (N1-K) and (N2-K).

4. The field $F_{ex}$ is a field of the data of T5-R (Theorem 9.71.8). By Theorem 9.71.10, $t_1$ is Krasner approximable over $L_{t_2}$, and by Theorem 9.71.9, part 4, $t_1$ is transcendental over $L_{t_2}$. So $F_{ex} \in \mathcal K_i$, and part 1 gives M($F_{ex}$). By Corollary 9.71.11, part 3, $F_{ex}$ is then not in (O) and not in (O1-K). $\square$

### Part F. Examples and remarks

**Example 9.98.13 (a linear target).** Let $b \in E_j$ and $f = t_i - b$, so $P_1 = X - b$, $P_2 = 1$ and $\Delta(P_1) = \nu(t_i - b)$. After the choices of Lemma 9.98.5, $\nu(t_i - a) > D > \nu(t_i - b)$, so $\nu(a - b) = \nu(t_i - b)$, and
$$t_i - b = (a - b)\Big(1 + \frac{d_1}{a - b}u\Big), \qquad q_f = a - b, \qquad G_{P_1}(U) = 1 + \frac{d_1}{a - b}U.$$
The coefficient $d_1/(a - b)$ has the value $\nu(d_1) - \nu(t_i - b) > 0$. So $f$ is the element $a - b$ of $E'$ times a unit of each chart $R[u]_{(\mathfrak{m}_R, u)}$ with $d_1/(a - b) \in R$. M($E'$) makes $a - b$ a monomial.

Status: an example written for this section, not yet refereed separately.

This statement is not in Lean.

**Example 9.98.14 (a root of a target cannot be the captured root).** In Lemma 9.98.5 the bound $D$ comes from the targets, and the root $a$ comes after it. Suppose instead that $n \ge 2$ and that $f = Q(t_i)$ lies in $\Sigma$, where $Q$ is the minimal polynomial of the chosen root $a$. Then $\Delta(Q) \ge \nu(t_i - a)$, so no bound $D > \Delta(Q)$ was used for this choice. We show that $f$ is not a monomial of $(\tilde B_*, Z)$ for any ring $\tilde R$ with (R) and any subset $Z$ of a regular system of parameters of $\tilde R$, where $\tilde B_* = \tilde R[u]_{(\mathfrak{m}_{\tilde R}, u)}$. Write $Q = \prod_q(X - a_q)$ with $a_1 = a$. Then $t_i - a = d_1u$ and $t_i - a_q = (a - a_q)(1 + d_1u/(a - a_q))$ for $q \ge 2$, with $\nu(d_1/(a - a_q)) > \nu(d_1) - \nu(d) > 0$. So
$$Q(t_i) = d_1Q'(a)\,u\prod_{q \ge 2}\Big(1 + \frac{d_1}{a - a_q}u\Big).$$
Let $\operatorname{ord}_u$ be the $u$-adic valuation of $F' = E'(u)$, trivial on $E'$. Each factor $1 + d_1u/(a - a_q)$ has the constant term $1$, so $\operatorname{ord}_u(Q(t_i)) = 1$. Now let $w z^c$ be a monomial of $(\tilde B_*, Z)$, with $w \in \tilde B_*^\times$ and $c \in \mathbb{Z}^t$. Each $z_l$ lies in $E'^\times$, so $\operatorname{ord}_u(z^c) = 0$. An element $s \in \tilde R[u] \setminus (\mathfrak{m}_{\tilde R}, u)$ has a constant term in $\tilde R \setminus \mathfrak{m}_{\tilde R}$, which is not zero, so $\operatorname{ord}_u(s) = 0$. Hence $\operatorname{ord}_u \ge 0$ on $\tilde B_*$, and $\operatorname{ord}_u(w) = 0$ for a unit $w$. So $\operatorname{ord}_u(wz^c) = 0 \ne 1$, and $Q(t_i)$ is not a monomial of $(\tilde B_*, Z)$. In the proof of Theorem 9.98.11 this cannot happen, because the bound $D$ excludes the roots of the targets before $a$ is chosen (repair R7).

Status: an example written for this section, not yet refereed separately.

This statement is not in Lean.

**Example 9.98.15 (the support condition after one blowup).** Take $R = k[x, y]_{(x, y)}$ with the monomial valuation $\mu$, $\mu(x) = 1$ and $\mu(y) = \sqrt{2}$, and $H = x$, $\ell = y$, as in Example 9.95.21. There $\ell^N/H = y^N/x \notin R$ for every $N$, so the support condition fails at $R$. Here $N = 1$ already has $N\mu(\ell) = \sqrt{2} > 1 = \mu(H)$. The ideal $(H, \ell) = (x, y)$ is the maximal ideal. Blow up the origin. Since $\mu(y) > \mu(x)$, the center of $\mu$ is on the chart $R[y/x]$, at the ideal $(x, y')$ with $y' = y/x$ and $\mu(y') = \sqrt{2} - 1 > 0$. So $R'_0 = k[x, y']_{(x, y')}$ is regular, and $\ell/H = y' \in R'_0$. The blowup is an isomorphism outside the origin, so over $D(x)$. In the terms of Lemma 9.98.8, $I = (x, y)$, $M = 1$ and $f = x$. The element $H = x$ is a regular parameter of $R'_0$, so the step of Lemma 9.98.7 does nothing here. The example is in dimension two, and it shows only the ring, $H$ and $\ell$, not a full instance of (Cap) and (R).

Status: an example written for this section, not yet refereed separately.

This statement is not in Lean.

**Remark 9.98.16 (why not a resolution of singularities).** One can try to replace Lemma 9.98.6 by one blowup of $\operatorname{Spec}R$ along $(H, \ell^N)$, followed by a resolution of the singularities of the blown-up scheme by [CP19, Theorem 1.1], which is an isomorphism over the regular locus. The part 2 audit of the external note proposes this repair. As stated, it does not work. [CP19, Theorem 1.1] gives a proper birational morphism that is projective only over each member of a chosen finite affine cover, and [CP19, Remark 1.4] says that it is not built from blowups. So the resolved scheme need not be projective over $\operatorname{Spec}R$, and Lemma 9.98.8 does not apply. The referee report notes a rescue over one chart: take $\operatorname{Spec}R[\ell^N/H]$ in the cover, use that its preimage is projective over it and an isomorphism over $\operatorname{Spec}R[1/H]$, prove Lemma 9.98.8 over this chart with $\operatorname{Pic}(R[1/H]) = 0$, and carry the generator $\ell^N/H$ through Lemma 9.98.9. This variant is heavier and gains nothing. Section 12.35 now gives a projective form of the resolution: an excellent reduced scheme of dimension at most three that is quasi-projective over a Noetherian ring has a projective resolution that is an isomorphism over its regular locus (Theorem 12.35.1 and Corollary 12.35.8). The blowup of $\operatorname{Spec}R$ along $(H, \ell^N)$ is projective over $R$ and regular over $D(H)$, so with Corollary 12.35.8 the repair of the audit can be completed. But that route uses more outside input: [CP19, Theorem 1.1], whose clause 2 is only sketched in [CP19] (Theorem 12.35.5), the theorem of Raynaud and Gruson (Theorem 12.35.2), and [CJS20, Theorem 0.1]. Theorem CP is enough here. We use it, with its centers in the locus where the ideal is not principal, as the external note does.

Status: a remark written for this section from the referee report on the audit of an external note.

This statement is not in Lean.

**Remark 9.98.17 (the question SUPP($m$), and why the method stops at $m = 2$).** Let SUPP($m$) be this statement. For each regular local ring $R$ of dimension $m + 1$, essentially of finite type over $k$, each valuation $\mu$ of rank one of its fraction field that dominates $R$, and all nonzero $H, \ell \in R$ with $\mu(\ell) > 0$, there is a projective morphism $\rho \colon Y \to \operatorname{Spec}R$ with $Y$ regular and integral, an isomorphism over $D(H)$, such that at the center $\tilde R$ of $\mu$ on $Y$, $\ell^N/H \in \tilde R$ for some $N$ and $H$ is a unit times a monomial in a subset of a regular system of parameters of $\tilde R$. Lemmas 9.98.6 and 9.98.7 prove SUPP($2$) from Theorems CP and CJS. In the proofs of Proposition 9.98.10 and Theorem 9.98.11, the value $m = 2$ is used only there. Lemma 9.98.4 holds for each subfield $U$. Lemma 9.98.5 holds for each $m \ge 2$, because Target T1 holds for each rational rank $r$. Lemmas 9.98.8 and 9.98.9 do not depend on the dimension, and Section 9.95 works in every dimension. So the same proof shows: for $m \ge 2$, SUPP($m$) and CKA($E_j, t_i$) imply M($F$). For $m \ge 3$, SUPP($m$) asks for principalization with support and embedded resolution in dimension $m + 1 \ge 4$ in characteristic $p$, which are open. This is why the section stops at $m = 2$.

Status: a remark written for this section from the referee report on the audit of an external note. The implication for $m \ge 3$ is a remark on the proof, not a separate theorem.

This statement is not in Lean.

**Remark 9.98.18 (comparison with Target T*).** Target T* (Theorem 9.96.14) proves M($F$) for the fields of the data of T5-R with $m \ge 2$ whose first generator has a rational Krasner tower over $K_0(t_2)$, with input from the handbook only. Corollary 9.96.22 gives M($F_{ex}$) for every $m \ge 2$, and Theorem 9.97.2 gives M for the field of Theorem 9.58.7. The two results are complementary. Theorem 9.98.11 needs only cofinal Krasner approximation, with no rationality of the levels, and it gives M on all of $\mathcal K_i$ and on its mirror class. But it holds only for $m = 2$, and it is relative to Theorems CP and CJS. Target T* needs a rational tower, but it works for every $m \ge 2$ and has no outside input. Remark 9.96.25 reduces CP2' to the existence of rational towers, in a relative form, and it lists two open routes. For $m = 2$, Corollary 9.98.12, part 2, gives CP2' relative to Theorems CP and CJS, so these routes matter for $m = 2$ only for a proof without outside theorems.

Status: a remark written for this section.

This statement is not in Lean.

**Remark 9.98.19 (consistency with earlier sections).** The results agree with the earlier sections.

1. Proposition 9.69.4 says that no fixed finite extension of $N(U)$ controls $t_1$, and that the degrees of the approximants are not bounded. Theorem 9.98.11 uses a new field $E' = E_j(a)$ for each finite set $\Sigma$, and it never puts $t_i$ into the completion of one finite extension. The degrees are not bounded, and this is why Lemma 9.98.5 works for every degree $n$.
2. By Theorem 9.58.6, a field of $\mathcal K_i$ has $\tau = 1$, so it does not lie in (O2), where M fails (Remark 9.19.1).
3. Corollary 9.71.11 says that M($F_{ex}$) holds if and only if $F_{ex}$ is not in (O). Theorem 9.92.5 gives M($F_{ex}$) for $m = 2$, Corollary 9.96.22 gives it for every $m \ge 2$, and Corollary 9.98.12, part 4, gives it again for $m = 2$.
4. Item 1 of What stays open of Section 9.69 says that a proof of (N1-K) must prove M($F_{ex}$). Corollary 9.98.12 does so, through part 4.

Status: a remark written for this section from the referee report on the audit of an external note.

This statement is not in Lean.

**Remark 9.98.20 (the case $m \ge 3$ and a second proof for $m = 2$).** Section 9.100 proves M on $\mathcal K_i$ and on its mirror class for every $m \ge 2$, with input from the handbook only (Corollary 9.100.15). It also proves CP2', (N1-K) and (N2-K) for every $m \ge 2$, so parts 1 to 4 of Corollary 9.98.12 hold without Theorems CP and CJS (Corollary 9.100.17, part 5). The method is different. Section 9.100 takes a Krasner tower over $U$ (Theorem 9.100.12), a state of each level with a system of parameters in $U$ and with monomial parameters in $K_0$ (Lemma 9.100.5), and the descent of Section 9.96 (Theorem 9.100.10). It needs no captured root, no support condition and no resolution theorem. So for $m = 2$ the present section is now a second proof, relative to Theorems CP and CJS, and SUPP($m$) for $m \ge 3$ is no longer needed for M on $\mathcal K_i$.

Status: a pointer remark added with Section 9.100.

This statement is not in Lean.

### What stays open

1. SUPP($m$) for $m \ge 3$ (Remark 9.98.17), and with it M on $\mathcal K_i$ for $m \ge 3$ by this method. M on $\mathcal K_i$ itself is no longer open: Section 9.100 proves it for every $m \ge 2$ by another method (Remark 9.98.20).
2. A proof of Theorem 9.98.11 for $m = 2$ without Theorems CP and CJS. For example, a direct construction of a ring $R$ with (R) and the support condition, which is item 3 of What stays open of Section 9.95.
3. CP2 for $m = 2$, that is, whether (O1-K) is empty. Corollary 9.98.12 gives M on (O1-K), not its emptiness.
4. The other leaves of T5-R for $m = 2$: the emptiness of (O2), M on (O1-W, disc) (the statement CP3' of Remark 9.69.11, item 2), and M on (O1-W, cont). Section 9.101 reduces CP3', for every $m \ge 2$, to (N1) and M on a class R_bi of bi-closed fields (Corollary 9.101.27, part 4). Status note: M on (O1-W, cont) is not a separate leaf, because it follows from CP2' and CP3' (Corollary 9.93.10, parts 2 and 3). Section 9.105 proves (N1) (Corollary 9.105.51, part 4), so the open leaves of T5-R are the emptiness of (O2) and M on R_bi (Corollary 9.105.53, parts 1 and 2).
5. The Lean form of this section. The two cited theorems would enter as named hypotheses, not as axioms.

### Exercises

1. Let $\gamma_1, \gamma_2 \in \mathbb{R}$ be linearly independent over $\mathbb{Q}$. Show that $\mathbb{Z}\gamma_1 + \mathbb{Z}\gamma_2$ is dense in $\mathbb{R}$. *Hint:* a subgroup $G \ne 0$ of $\mathbb{R}$ with a least positive element $g$ is $\mathbb{Z}g$; otherwise it has positive elements as small as you like.
2. Let $U \subseteq \mathbb{M}$ be a subfield with closure $L$, and let $y \in L$. Show directly that CKA($U, y$) holds. *Hint:* take $a \in U$ close to $y$, and note $\kappa_U(a) = -\infty$.
3. Let $a$ be separable algebraic over a subfield $U$ of $\mathbb{M}$, and let $L$ be the closure of $U$. Show that $\kappa_L(a) \le \kappa_U(a)$, with equality when the minimal polynomial of $a$ over $U$ is irreducible over $L$. *Hint:* the minimal polynomial over $L$ divides the one over $U$.
4. Let $R = k[x, y, z]_{(x, y, z)}$ with the monomial valuation with $\nu(x) = 1$, $\nu(y) = \sqrt{2}$, $\nu(z) = \sqrt{3}$, and let $H = x^3$ and $\ell = y$. Find the least $N$ with $N\nu(\ell) > \nu(H)$, as in Lemma 9.98.6. *Hint:* compare $2\sqrt{2}$ and $3\sqrt{2}$ with $3$. The answer is $N = 3$.
5. In Lemma 9.98.9, show that $h_0^AP(g) \in C_E$ for each $P \in k[g_1, \dots, g_M]$ of total degree at most $A$. *Hint:* do it for a monomial $g^\alpha$ and write $h_0^A = h_0^{A - |\alpha|}h_0^{|\alpha|}$.
6. In Lemma 9.98.6, suppose instead that $N\mu(\ell) < \mu(H)$. Show that $\ell^N/H$ lies in no ring dominated by $\mu$, and that the proof gives $H/\ell^N \in R'_0$. *Hint:* $\mu(\ell^N/H) < 0$; in the proof exchange the roles of $\alpha$ and $\beta$.
7. In the proof of Lemma 9.98.7, show that $\rho$ is an isomorphism over $D(H)$. *Hint:* $\rho_0^{-1}(D(H))$ does not meet $\rho_0^{-1}(V(H)) = X$, and $\pi^{-1}(Y_0 \setminus X) \subseteq Y$.
8. Let $\tilde R$ be a regular local ring and $\tilde B_* = \tilde R[u]_{(\mathfrak{m}_{\tilde R}, u)}$ with $u$ an indeterminate. Show that $\tilde B_*/u\tilde B_* \cong \tilde R$, and deduce that $u\tilde B_* \cap \tilde R = 0$. *Hint:* the composite $\tilde R \to \tilde B_* \to \tilde B_*/u\tilde B_*$ is the identity of $\tilde R$ after the localization.

### What this section does not prove

1. It does not prove anything for $m \ge 3$. Remark 9.98.17 gives an implication from SUPP($m$), which is open.
2. It does not prove any statement of this section without Theorems CP and CJS, except Lemmas 9.98.4, 9.98.5, 9.98.8 and 9.98.9 and the case $n = 1$ of Theorem 9.98.11.
3. It does not prove CP2 for $m = 2$, the emptiness of (O2), or M on (O1-W). So it does not prove T5-R for $m = 2$.
4. It does not construct a ring $R$ with the support condition for a given captured root. Proposition 9.98.10 gives such a ring for each finite set of targets, through the cited theorems.
5. It does not formalize any statement in Lean.

### The next step

For $m = 2$ the Krasner class is now closed relative to Theorems CP and CJS, so the open leaves of T5-R for $m = 2$ are (O2) and (O1-W). For $m \ge 3$ there were two routes to M on $\mathcal K_i$: the question SUPP($m$) of Remark 9.98.17, and Target T* with rational Krasner towers (Section 9.96 and Remark 9.96.25). Section 9.100 now proves M on $\mathcal K_i$ for every $m \ge 2$ with input from the handbook only (Remark 9.98.20), so SUPP($m$) is of interest only for the method. In Lean, the first targets are Lemma 9.98.4, which needs Krasner's lemma and the continuity of roots over a complete field of rank one, and Lemma 9.98.9, which is pure commutative algebra.

### Status

- Definition 9.98.3, Lemmas 9.98.4 to 9.98.9, Proposition 9.98.10, Theorem 9.98.11 and Corollary 9.98.12 are a result of this project from the audit of an external note, checked by the referee report on it. The report found the route correct relative to Theorems CP and CJS, with its repairs R1 to R11.
- The repairs. R1: Lemma 9.98.4, a direct proof with one fixed valuation on $\mathbb{M}$. R2: $a \in F^h$ with $\kappa_{E_j}(a)$ over all $E_j$-conjugates (Lemma 9.98.5, part 2). R3: the hypotheses of Target T1 for $E'$ (Lemma 9.98.5, part 2). R4: $\nu(d) > \kappa_{E_j}(a)$ over all conjugates (Lemma 9.98.5, part 1). R5: any degree $n$ in place of $p$, through Lemma 9.95.15. R6: $c = a$, without a residue correction. R7: the bound $D$ before the root (Lemma 9.98.5 and Example 9.98.14). R8: Lemma 9.98.6, with the induction for the support and the projectivity. R9: Lemma 9.98.7, with $Z'$ regular by (S1) and the composite projective. R10: Lemma 5.9.3 for the assembly (Theorem 9.98.11). R11: the correct names of the authors of [CJS20].
- Changed from the referee report: the chart, the separator and the descent are those of Section 9.95, through Theorem 9.95.18 and Corollary 9.95.11, in place of the regular étale envelope and the strictification of the external note. The total order comes from M($E'$), so the combinatorial step of the report for the divisibility order is not needed. The targets are written as $q_fG_{P_1}(u)/G_{P_2}(u)$ (Lemma 9.98.5, part 3). The case $n = 1$ is treated without outside theorems. The deleted sentence of the external note on a residue correction is not used.
- Rejected as stated: the repair of the part 2 audit that replaces principalization by one blowup and a resolution of singularities. With Section 12.35 it can be completed, but it needs more outside input, and we do not use it (Remark 9.98.16).
- Written for this section, not yet refereed separately: Examples 9.98.13 to 9.98.15 and Remarks 9.98.16 to 9.98.19.
- Pointer added later: Remark 9.98.20, What stays open, item 1, and The next step point to Section 9.100, which proves M on $\mathcal K_i$ and CP2', (N1-K) and (N2-K) for every $m \ge 2$ without Theorems CP and CJS (Corollaries 9.100.15 and 9.100.17).
- Relativity: Lemmas 9.98.6 and 9.98.7, Proposition 9.98.10, Theorem 9.98.11 and Corollary 9.98.12 are relative to Theorems CP and CJS (Theorems 9.98.1 and 9.98.2). Lemmas 9.98.4, 9.98.5, 9.98.8 and 9.98.9 and the case $n = 1$ of Theorem 9.98.11 use no outside resolution theorem. All of them use Target T1 (Theorem 4.8.24) through Lemma 9.98.5, and Target T1 is proved in Lean.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A captured root makes each target an element of the smaller field $E'$ times a unit of the chart, and Target T1 handles $E'$. What is left is the descent of the chart, and Section 9.95 reduces it to one support condition on one regular local ring of $E'$. A modification of that ring that does not change $D(H)$ forces the support condition, and it is one blowup, so the denominator of the chart moves with it. In dimension three the modification comes from principalization and embedded resolution.

- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Proposition 4.4 (principalization on a regular excellent scheme of dimension three), as Theorem CP, in Lemma 9.98.6. Theorem 1.1 and Remark 1.4, in Remark 9.98.16 only, where Section 12.35 is also cited.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Named in the Status of Theorem 9.98.1 only.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, Lecture Notes in Math. 2270, Springer, 2020, arXiv 0905.2191. Used: Corollary 0.4, as Theorem CJS, with the facts (S1) and (S2) of Section 3.48, in Lemma 9.98.7. Theorem 0.1, in Remark 9.98.16 only. We use the numbering of the arXiv version 2. The referee did not check the numbering of the book version, LNM 2270.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter II, Theorem 4.7 (the valuative criterion of properness), Proposition 6.2 and Corollary 6.16 (divisor class groups and Picard groups), Theorem 7.1 (morphisms to projective space), Propositions 7.10 (b) and 7.13 (b) (blowups), in (G2), (G4), (G5) and Lemmas 9.98.6 to 9.98.8.
- [EGA2] A. Grothendieck, Éléments de géométrie algébrique II. Used: Section 5.5 and Proposition 5.5.5 (ii) (projective morphisms and their composites), in (G2) and Lemmas 9.98.6 to 9.98.8.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Scholie 7.8.3. Used: excellence of finitely generated algebras over a field, of their localizations and of schemes of finite type over them, in (G1).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 15.5 (the dimension inequality), in (G5) and Lemma 9.98.6. Theorem 20.3 (a regular local ring is a unique factorization domain), in (G5) and Lemma 9.98.8.
- The referee report cites the Stacks project for the composite of projective morphisms. We cite [EGA2] for the same fact.

Cross-references: Section 3.43 (Lemma 3.43.2), Section 3.45 (Definitions 3.45.2 and 3.45.3, fact (a), Lemma 3.45.17), Section 3.48 (Lemmas 3.48.2 and 3.48.4, (S1), (S2), Theorem 3.48.7), Section 4.2 (Theorem 4.2.9), Section 4.8 (Theorems 4.8.1 and 4.8.24), Section 5.9 (Lemma 5.9.3), Section 9.1 (Definition 9.1.1, Lemma 9.1.2), Section 9.8 (Definition 9.8.1), Section 9.19 (Remark 9.19.1), Section 9.58 (Theorem 9.58.6), Section 9.69 (Setting, Definition 9.69.1, Propositions 9.69.2 and 9.69.4, Remark 9.69.11), Section 9.71 (Setting 9.71.6, Theorems 9.71.8 to 9.71.10, Corollary 9.71.11), Section 9.86 (Setting), Section 9.92 (Theorem 9.92.5), Section 9.95 (Setting, Part D, Lemma 9.95.15, Proposition 9.95.16, Theorem 9.95.18, Corollaries 9.95.11 and 9.95.20, Example 9.95.21, Remark 9.95.23), Section 9.96 (Theorem 9.96.14, Corollary 9.96.22, Remark 9.96.25), Section 9.97 (Theorem 9.97.2), Section 9.100 (Theorems 9.100.10 and 9.100.12, Lemma 9.100.5, Corollaries 9.100.15 and 9.100.17), Section 12.21 (Theorem 12.21.2), Section 12.35 (Theorems 12.35.1, 12.35.2 and 12.35.5, Corollary 12.35.8), Section 14.13 (Lemma 14.13.5).
