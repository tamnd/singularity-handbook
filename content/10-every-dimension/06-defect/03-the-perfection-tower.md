---
title: "The perfection tower"
nodes: [SG00000010]
sources: [Kuh10b, KR23]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The perfection tower

Section 6.2 showed that a base change of degree prime to $p$ keeps the letter of a step. This section studies the purely inseparable base change: we replace the base $E$ of a step by $E_j = E^{1/p^j}$ and the field $F$ by $F_j = FE_j$. Each level $(E_j, t)$ is again a step, of a pair in the same cell (Lemma 6.3.1). The sequence of the letters of the levels is the *perfection word* of the step. The main result is Theorem 6.3.2. A level of letter $\mathrm{D}$ is exactly a level after which the distance grows; the letters $\mathrm{I}$, $\mathrm{X}$ and $\mathrm{C}$ are absorbing; and at the top of the tower each pCs of degree $p$ is independent. So the dependent letter disappears at a finite level if and only if the perfection word reaches $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$ (Corollary 6.3.3). Part (c) of target G6.1 asked that this happens for each step. It is false: Example 6.5.3 gives a step whose perfection word is $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$. Corollary 6.3.4 reads the distances of the levels in $E$ itself, with no henselization. Corollary 6.3.5 gives the same picture for an Artin-Schreier defect extension, and Example 6.3.6 shows that outside steps a defect can appear only at the top of the tower.

### Setting

We keep the Setting of Section 6.1. Fix $m \ge 2$, a pair $(F, \nu) \in \mathcal{C}(m, k)$ and a step $(E, t)$ of $(F, \nu)$ with distance $\lambda$. For $j \ge 0$ put

$$E_j = E^{1/p^j} = \{x \in \Omega_F : x^{p^j} \in E\}, \quad F_j = FE_j, \quad K_j = h(E_j), \quad \lambda_j = \sup\nu(t - E_j),$$

and $E_\infty = \bigcup_jE_j$, $K_\infty = \bigcup_jK_j$. So $E_0 = E$, $F_0 = F$ and $\lambda_0 = \lambda$. Since $E_j \subseteq E_{j+1}$, the sequence $(\lambda_j)$ is nondecreasing. We write $\varphi(x) = x^p$ for the Frobenius map.

### The levels are steps

**Lemma 6.3.1 (the levels).** For each $j \ge 0$:

1. $[F : F^p] = p^m$, $[E_j : E] = [F_j : F] = p^{j(m - 1)}$, and $F^{1/p^j} = F_j(t^{1/p^j})$ with $[F^{1/p^j} : F_j] = p^j$.
2. $(F_j, \nu) \in \mathcal{C}(m, k)$, in the same cell as $(F, \nu)$, and $\Gamma_{F_j} = \Gamma_{E_j} = p^{-j}\Gamma$.
3. $K_j = (E^h)^{1/p^j} = E_jE^h$.
4. $(E_j, t)$ is a step of $(F_j, \nu)$, with distance $\lambda_j$.

Status: proved here, given Volume 1, Proposition 6.2.5, Lemma 5.1.4 and Volume 9, Theorem 4.2.11. It is Lemma 4.1 of the plan of target G6, with a proof of part 1 that uses $p$-bases.

Lean: the levels are `Singularity.General.G6Defect.IsPerfectionLevel` and the top is `IsPerfectHull`. The lemma is not in Lean.

*Proof.* (1) The field $E$ is finitely generated over the perfect field $k$, so it has a transcendence basis $B$ such that $E/k(B)$ is separable, with $|B| = m - 1$. The field $F$ is algebraic and separable over $E(t)$, because $F \subseteq h(E(t))$ and the henselization is a separable algebraic extension. So $F$ is separable over $k(B, t)$. By Volume 1, Proposition 6.2.5, $B$ is a $p$-basis of $E$ and $B \cup \{t\}$ is a $p$-basis of $F$, and $[F : F^p] = p^m$. From $E = E^p(B)$ we get $E = E^{p^j}(B)$ by induction, so $E_j = E(B^{1/p^j})$, and in the same way $F^{1/p^j} = F(B^{1/p^j}, t^{1/p^j})$ and $F_j = F(B^{1/p^j})$. The map $\varphi^j$ is an isomorphism from $F^{1/p^j}$ onto $F$ that maps $F$ onto $F^{p^j}$, so $[F^{1/p^j} : F] = [F : F^{p^j}] = p^{jm}$. The field $F^{1/p^j}$ arises from $F$ by $m$ adjunctions of $p^j$-th roots, each of degree at most $p^j$, and the product of the degrees is $p^{jm}$. So each adjunction has degree exactly $p^j$. This gives $[F_j : F] = p^{j(m - 1)}$ and $[F^{1/p^j} : F_j] = p^j$. The same count in $E$ gives $[E_j : E] = [E : E^{p^j}] = p^{j(m - 1)}$.

(2) The extension $F_j/F$ is finite and purely inseparable, so $(F_j, \nu) \in \mathcal{C}(m, k)$ by Lemma 5.1.4, part 2, and it lies in the cell of $(F, \nu)$ because the cells are stable classes (Lemma 5.1.4, part 3). The map $\varphi^j$ is an isomorphism from $E_j$ onto $E$ with $\nu(\varphi^j(z)) = p^j\nu(z)$, so $\Gamma_{E_j} = p^{-j}\Gamma_E = p^{-j}\Gamma$. Each $z \in F_j$ has $z^{p^j} \in F$, so $\Gamma_{F_j} \subseteq p^{-j}\Gamma$. So $p^{-j}\Gamma = \Gamma_{E_j} \subseteq \Gamma_{F_j} \subseteq p^{-j}\Gamma$.

(3) The extension $E^h/E$ is separable algebraic, so $E^h = E(E^h)^{p^j}$: the extension $E^h/E(E^h)^{p^j}$ is separable and purely inseparable. Taking $p^j$-th roots gives $(E^h)^{1/p^j} = E_jE^h$. This field is algebraic over $E^h$, so it is henselian (Volume 9, Theorem 4.2.11, part 4). It contains $E_j$, so it contains $h(E_j)$ (Volume 9, Theorem 4.2.11, part 1). Conversely $h(E_j)$ is henselian and contains $E$, so it contains $E^h$, and it contains $E_j$. So $h(E_j) = E_jE^h$.

(4) We have $k \subseteq E_j \subseteq F_j$, and $\operatorname{trdeg}_kE_j = m - 1$. The element $t$ is transcendental over $E_j$, because $E_j$ is algebraic over $E$. The field $h(E_j(t))$ contains $E(t)$, so it contains $h(E(t)) \supseteq F$, and it contains $E_j$; so $F_j \subseteq h(E_j(t))$. By part 2, $\Gamma_{E_j} = \Gamma_{F_j}$. $\square$

So at each finite level the extension $F_j/E_j$ is immediate: a purely inseparable base change never makes a step ramified or residually transcendental. This is special to steps. Example 6.3.6 shows that an Artin-Schreier extension of a henselian field can be ramified at each finite level and become a defect extension only at the top.

The *perfection word* of the step $(E, t)$ is the sequence $(\ell_0, \ell_1, \ell_2, \dots)$, where $\ell_j \in \{\mathrm{C}, \mathrm{X}, \mathrm{H}, \mathrm{D}, \mathrm{I}\}$ is the letter (Definition 6.1.3) of the step $(E_j, t)$ of $(F_j, \nu)$.

### Theorem B

**Theorem 6.3.2 (the perfection tower).** Let $j \ge 0$.

1. Let $\ell_j \in \{\mathrm{D}, \mathrm{I}\}$. Then $\ell_j = \mathrm{D}$ if and only if $\lambda_{j+1} > \lambda_j$.
2. If $\ell_j = \mathrm{I}$, then $\ell_i = \mathrm{I}$ and $\lambda_i = \lambda_j$ for each $i \ge j$. The same pCs serves at each level, and each separable first witness at level $j$ is a first witness at each level $i \ge j$.
3. If $\ell_j = \mathrm{X}$, then $\ell_i = \mathrm{X}$ and $\lambda_i = \lambda_j$ for each $i \ge j$.
4. If $\ell_j = \mathrm{C}$, then $\ell_i = \mathrm{C}$ for each $i \ge j$. The field $K_\infty$ is henselian and perfect, and each pCs of degree $p$ in $K_\infty$, in the sense of Volume 9, Definition 14.26.1, is independent.

Status: proved here, given Lemmas 6.1.2 and 6.3.1 and Volume 9, Theorems 4.2.11, 14.25.1 and 14.26.5 and Lemma 14.26.2. It is Theorem B of the plan of target G6. Part 4 and the forward direction of part 1 are parts (a) and (b) of target G6.1.

Lean: parts (a) and (b) of target G6.1 are the statements `Singularity.General.G6Defect.PerfIndepTop` and `PerfIndepDistance`. Two small facts are proved in Lean: `levelCut_mono` ($\sigma_j \le \sigma_{j+1}$ in the notation of Corollary 6.3.4) and `isIndependent_of_perfect` (the last claim of part 4, for a field closed under $p$-th roots). The theorem itself is not proved in Lean.

*Proof.* (1) If $\lambda_{j+1} > \lambda_j$, take $e \in E_{j+1}$ with $\nu(t - e) > \lambda_j$. By Lemma 6.1.2, part 3, at level $j$, $e$ is a limit of the pCs of the step $(E_j, t)$, and $e^p \in E_j \subseteq K_j$. So $\ell_j = \mathrm{D}$. Conversely, let $\ell_j = \mathrm{D}$, with a limit $\eta \in \Omega_F$ such that $\eta^p \in K_j$. Then $\nu(t - \eta) \ge \lambda_j$ by Lemma 6.1.2, part 3, and $\eta \in K_j^{1/p} = K_{j+1}$ by Lemma 6.3.1, part 3. By Lemma 6.3.1, part 4, and Lemma 6.1.2, part 1, at level $j + 1$, the set $\nu(t - E_{j+1}) = \nu(t - K_{j+1})$ has no largest element. So some $e \in E_{j+1}$ has $\nu(t - e) > \nu(t - \eta) \ge \lambda_j$, and $\lambda_{j+1} > \lambda_j$.

(2) It is enough to treat $i = j + 1$ and then to induct. By part 1, $\lambda_{j+1} = \lambda_j$. Let $(c_n)$ be a pCs of the step $(E_j, t)$ as in Lemma 6.1.2, part 2. It lies in $E_{j+1}$, and since $\lambda_{j+1} = \lambda_j$ it is cofinal in $\nu(t - E_{j+1})$. Let $P \in K_j[X]$ be a separable first witness (Volume 9, Lemma 14.26.2, part 7), with a root $y$. Then $\nu(t - y) \ge \lambda_j = \lambda_{j+1}$, and $y$ is algebraic over $E_{j+1}$, so the type of $t$ over $E_{j+1}$ is algebraic (Lemma 6.1.2, part 4). So Lemma 6.1.2, part 2, applies at level $j + 1$ with the pCs $(c_n)$. The polynomial $P$ lies in $K_{j+1}[X]$, and $\nu(P(c_n))$ is not eventually constant, so the degree $d_{j+1}$ at level $j + 1$ is at most $p$. It is a power $p^e$ with $e \ge 1$ (Volume 9, Theorem 14.25.1), so $d_{j+1} = p$, and $P$ is a first witness at level $j + 1$. The root distance $\mu(P)$ depends only on the roots of $P$. By Volume 9, Theorem 14.26.5, at level $j$, $\mu(P) = \lambda_j$. So $\mu(P) = \lambda_{j+1}$, and Volume 9, Theorem 14.26.5, at level $j + 1$, shows that $\ell_{j+1} = \mathrm{I}$.

(3) Again let $i = j + 1$. Since $\ell_j = \mathrm{X}$, we have $\lambda_j < \infty$ and the type at level $j$ is transcendental. If $\lambda_{j+1} > \lambda_j$, some $e \in E_{j+1}$ has $\nu(t - e) \ge \lambda_j$, and $e$ is algebraic over $E_j$; by Lemma 6.1.2, part 4, at level $j$, the type at level $j$ would be algebraic. So $\lambda_{j+1} = \lambda_j < \infty$, and $\ell_{j+1} \ne \mathrm{C}$. If the type at level $j + 1$ were algebraic, Lemma 6.1.2, part 4, at level $j + 1$ would give $y$ algebraic over $E_{j+1}$, so over $E_j$, with $\nu(t - y) \ge \lambda_{j+1} = \lambda_j$, and the same lemma at level $j$ would make the type at level $j$ algebraic. So $\ell_{j+1} = \mathrm{X}$.

(4) The sequence $(\lambda_i)$ is nondecreasing, so $\lambda_j = \infty$ gives $\lambda_i = \infty$ for $i \ge j$. The field $K_\infty$ is algebraic over $E^h$, so it is henselian (Volume 9, Theorem 4.2.11, part 4). By Lemma 6.3.1, part 3, $K_\infty = \bigcup_j(E^h)^{1/p^j}$, which is perfect. Let $(c_n)$ be a pCs of degree $p$ in $K_\infty$, and let $\eta$ be a limit with $\eta^p \in K_\infty$. Then $\eta \in K_\infty$, but $(c_n)$ has no limit in $K_\infty$. So $(c_n)$ is independent. $\square$

The proof of part 1 shows a little more: at a level of letter $\mathrm{D}$, each limit $\eta$ with $\eta^p \in K_j$ lies in $K_{j+1}$, so the step $(E_{j+1}, t)$ has a distance above $\nu(t - \eta)$. Theorem 6.3.2 says nothing on a level of letter $\mathrm{H}$. Lemma 6.8.1 and Corollary 6.8.2 fill part of this gap: after $\mathrm{H}$ comes $\mathrm{H}$, $\mathrm{D}$ or $\mathrm{I}$, and Theorem 6.8.7 gives steps whose words begin with $\mathrm{H}^{J-1}\mathrm{D}$. Whether a level of letter $\mathrm{H}$ can follow a level of letter $\mathrm{D}$ is Gap 4 of the plan of target G6 (Problem 6.8.16). Section 6.9 answers it at finite levels: it can (Theorem 6.9.14). Example 6.9.13 gives a step of degree $p$ whose word begins with $\mathrm{D}\,\mathrm{H}\,\mathrm{D}$, and Example 6.9.11 gives a step whose word begins with $\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}$. Proposition 6.7.11 treats the related case of a word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ with the letter $\mathrm{H}$ at the top of the tower.

### Consequences

**Corollary 6.3.3 (the perfection word).** The letters $\mathrm{I}$, $\mathrm{X}$ and $\mathrm{C}$ are absorbing in the perfection word, and at each letter $\mathrm{D}$ the distance grows strictly. The condition of part (c) of target G6.1 holds for $(E, t)$, that is, some level $(E_j, t)$ has the letter $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$, if and only if the perfection word contains one of these letters. It fails if and only if each letter is $\mathrm{D}$ or $\mathrm{H}$. If each letter is $\mathrm{D}$, then $\lambda_0 < \lambda_1 < \lambda_2 < \cdots$.

Status: proved here, given Theorem 6.3.2. It is Corollary B.1 of the plan of target G6.

Lean: part (c) of target G6.1 is the statement `Singularity.General.G6Defect.PerfIndepTerminates`. It is false in general, by Example 6.5.3, and Lean does not use it.

*Proof.* Theorem 6.3.2, parts 2 to 4, and part 1. $\square$

**Corollary 6.3.4 (the distances read in $E$).** For each $j \ge 0$,

$$\lambda_j = p^{-j}\sup_{c \in E}\nu(t^{p^j} - c).$$

Put $\sigma_j = p^{-j}\sup_{c \in E}\nu(t^{p^j} - c)$. Then:

1. A step of degree $p$ is dependent if and only if $\sup_{c \in E}\nu(t^p - c) > p\lambda$. So in Proposition 6.1.6 the value $p\lambda$ is never the supremum of $\nu(t^p - E)$.
2. If no letter of the perfection word is $\mathrm{H}$, then the condition of part (c) of target G6.1 holds for $(E, t)$ if and only if the nondecreasing sequence $(\sigma_j)$ in $\mathbb{R} \cup \{\infty\}$ is eventually constant. As long as the letters are $\mathrm{D}$ and $\mathrm{I}$, the first $j$ with $\sigma_{j+1} = \sigma_j$ is the first letter $\mathrm{I}$.

Status: proved here, given Theorem 6.3.2 and Proposition 6.1.6. It is Corollaries B.2 and 6.1 of the plan of target G6.

Lean: the sets $\nu(t - E_j)$ are `Singularity.General.G6Defect.levelCut`, read in $E$ through $t^{p^j}$, and the statement that they are eventually constant for each step is `PerfectionTowerTerminates`. It is false in general, by Example 6.5.3.

*Proof.* We have $E_j = \{c^{1/p^j} : c \in E\}$ and $\nu(t - c^{1/p^j}) = p^{-j}\nu(t^{p^j} - c)$. This gives the formula. Part 1 is Theorem 6.3.2, part 1, with $j = 0$; with Proposition 6.1.6 it shows that, if some $c \in E$ has $\nu(t^p - c) \ge p\lambda$, then $\sup\nu(t^p - E) = p\lambda_1 > p\lambda$. For part 2, if some level $j$ has the letter $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$, then $(\sigma_i)$ is constant from $j$ on, by Theorem 6.3.2, parts 2 to 4. Conversely, let $\sigma_i = \sigma_N$ for each $i \ge N$. If $\sigma_N = \infty$, the letter $\ell_N$ is $\mathrm{C}$. Otherwise $\ell_N$ is not $\mathrm{D}$ by Theorem 6.3.2, part 1, and not $\mathrm{H}$ by hypothesis, so it is $\mathrm{I}$ or $\mathrm{X}$. The last claim is Theorem 6.3.2, parts 1 and 2. $\square$

Corollary 6.3.4 is a statement about the single element $t$ and the field $E$, with no henselization and no witness. It is the form of part (c) of target G6.1 that is easiest to compute. In Examples 6.5.1 and 6.5.2 one finds $\sigma_0 = \lambda$ and $\sigma_1 = \infty$. In Example 6.5.3 one finds $\sigma_j = (1 - p^{-j})/(p - 1)$ for each $j$, so the sequence $(\sigma_j)$ is strictly increasing and part (c) of target G6.1 fails for that step.

### The Artin-Schreier form

**Corollary 6.3.5 (the Artin-Schreier form).** Let $(K, v)$ be a henselian valued field of rank one and of characteristic $p$ with an algebraically closed residue field, inside an algebraically closed valued field $(\Omega, v)$ of rank one. Let $\vartheta \in \Omega$ with $a = \vartheta^p - \vartheta \in K$ and $[K(\vartheta) : K] = p$. Put $K_j = K^{1/p^j}$ and $d_j = \sup v(\vartheta - K_j)$. Then:

1. $v(\vartheta - c) < 0$ for each $c \in K_j$. So $d_j \le 0$, and $d_0 \le d_1 \le d_2 \le \cdots$.
2. If $K_j(\vartheta)/K_j$ is immediate, then it is an Artin-Schreier defect extension, and it is independent if and only if $d_j = 0$.
3. If $d_j = 0$, then for each $i \ge j$ the extension $K_i(\vartheta)/K_i$ is immediate of degree $p$ and independent.

Status: proved here, given [Kuh10b, Proposition 4.2], [KR23, Proposition 3.7] and Volume 9, Theorems 4.2.11 and 14.25.1 and Lemma 14.26.2. It is Corollary B.3 of the plan of target G6.

Lean: not in Lean.

*Proof.* Each $K_j$ is algebraic over $K$, so it is henselian (Volume 9, Theorem 4.2.11, part 4), and its residue field is purely inseparable over the residue field of $K$, so it is the same algebraically closed field. The element $\vartheta$ is separable of degree $p$ over $K$, and $K_j/K$ is purely inseparable, so $\vartheta \notin K_j$ and $[K_j(\vartheta) : K_j] = p$.

(1) Let $c \in K_j$ and $b = a - (c^p - c)$, so that $\vartheta - c$ is a root of $X^p - X - b$, whose roots are $\vartheta - c + i$, $i \in \mathbb{F}_p$. If $v(\vartheta - c) > 0$, then $v(b) > 0$, and $X^p - X - b$ has a root in $K_j$ by Hensel's lemma, since $0$ is a simple root of $X^p - X$ modulo the maximal ideal. Then $\vartheta \in K_j$, which is false. If $v(\vartheta - c) = 0$, let $r$ be the residue of $\vartheta - c$, and take $\tilde r \in K_j$ with the residue $r$, which exists since the residue field of $K_j(\vartheta)$ is algebraic over the residue field of $K_j$, which is algebraically closed. Then $v(\vartheta - (c + \tilde r)) > 0$ with $c + \tilde r \in K_j$, which is false by the first case. So $v(\vartheta - c) < 0$. The sets $K_j$ increase with $j$, so $d_j$ is nondecreasing.

(2) If $K_j(\vartheta)/K_j$ is immediate, then it is an Artin-Schreier extension of degree $p$ of a henselian field with nontrivial defect, so an Artin-Schreier defect extension. The value group of $K_j$ is a subgroup of $\mathbb{R}$, so it is archimedean, and [KR23, Proposition 3.7, parts 2 and 3] says that the extension is independent if and only if $\operatorname{dist}(\vartheta, K_j) = 0^-$. By part 1 the set $v(\vartheta - K_j)$ consists of negative values, and it is an initial segment of the value group [Kuh10b, Lemma 2.16]. So $\operatorname{dist}(\vartheta, K_j) = 0^-$ if and only if $d_j = 0$.

(3) If $d_j = 0$, then $d_i = 0$ for $i \ge j$ by part 1, and by part 1 the supremum $0$ of $v(\vartheta - K_i)$ is not attained. So there is a sequence $(c_n)$ in $K_i$ with $v(\vartheta - c_n)$ strictly increasing to $0$. It is a pCs with the limit $\vartheta$ and with $\lambda = 0$. It has no limit in $K_i$, since a limit $b$ would have $v(\vartheta - b) \ge 0$. For $v(\vartheta - c) < 0$ we have $v(a - (c^p - c)) = v((\vartheta - c)^p - (\vartheta - c)) = pv(\vartheta - c)$, so the values $v(Q(c_n))$ for $Q = X^p - X - a$ strictly increase, and $(c_n)$ is of algebraic type. Volume 9, Theorem 14.25.1, gives the least degree $d = p^e \ge p$ of a witness, and $Q$ is a witness of degree $p$; so $d = p$, and $Q$ is a first witness. By Volume 9, Lemma 14.26.2, part 4, $K_i(\vartheta)/K_i$ is immediate of degree $p$. By part 2 it is independent. $\square$

The link with Theorem 6.3.2 is the identity $v(a - (c^p - c)) = pv(\vartheta - c)$ for $v(\vartheta - c) < 0$, together with Proposition 6.1.4, which identifies the two notions of kind.

**Example 6.3.6 (a defect only at the top).** Let $K = k(x)^h$ for the $x$-adic valuation with $v(x) = 1$, inside the algebraic closure of the Hahn field $k((x^{\mathbb{Q}}))$. Let $\vartheta = \sum_{i \ge 1}x^{-1/p^i} \in k((x^{\mathbb{Q}}))$. Then $\vartheta^p = x^{-1} + \vartheta$, so $\vartheta^p - \vartheta = x^{-1} \in K$. Put $K_j = K^{1/p^j}$, which is $k(x^{1/p^j})^h$ by the argument of Lemma 6.3.1, part 3, with the value group $p^{-j}\mathbb{Z}$, and $s_j = \sum_{i = 1}^jx^{-1/p^i} \in K_j$. Then:

1. $\vartheta - s_j = \sum_{i > j}x^{-1/p^i}$ has the value $-1/p^{j+1} \notin p^{-j}\mathbb{Z}$, and $(\vartheta - s_j)^p - (\vartheta - s_j) = x^{-1/p^j}$.
2. For each finite $j$, $K_j(\vartheta)/K_j$ is totally ramified of degree $p$, and $d_j = -1/p^{j+1}$ is attained.
3. Over $K_\infty = \bigcup_jK_j$, with the value group $\mathbb{Z}[1/p]$, the extension $K_\infty(\vartheta)/K_\infty$ is immediate of degree $p$ and independent, with $\sup v(\vartheta - K_\infty) = 0$ not attained.

Status: proved here, elementary. It is Example 4.5 of the plan of target G6.

*Proof.* (1) The value is that of the leading term. We have $s_j^p = x^{-1} + \sum_{i = 1}^{j - 1}x^{-1/p^i}$, so $s_j^p - s_j = x^{-1} - x^{-1/p^j}$, and $(\vartheta - s_j)^p - (\vartheta - s_j) = x^{-1} - (x^{-1} - x^{-1/p^j}) = x^{-1/p^j}$.

(2) The value $v(\vartheta - s_j)$ is not in the value group of $K_j$, so the ramification index of $K_j(\vartheta)/K_j$ is at least $p$, and since the degree is at most $p$, the extension is totally ramified of degree $p$. If $c \in K_j$ had $v(\vartheta - c) > -1/p^{j+1}$, then $v(c - s_j) = -1/p^{j+1}$, with $c - s_j \in K_j$, which is false. So $d_j = -1/p^{j+1}$, attained at $s_j$.

(3) The field $K_\infty$ is algebraic over $K$, so it is henselian, and its residue field is $k$. The element $\vartheta$ is separable of degree $p$ over $K$, so $\vartheta \notin K_\infty$. The proof of Corollary 6.3.5, part 1, uses only these facts, and it gives $v(\vartheta - c) < 0$ for each $c \in K_\infty$. Since $v(\vartheta - s_j) = -1/p^{j+1} \to 0$, the supremum is $0$, not attained. The proof of Corollary 6.3.5, part 3, then shows that $K_\infty(\vartheta)/K_\infty$ is immediate of degree $p$. The field $K_\infty$ is perfect, so it has no proper purely inseparable extension, and by [Kuh10b, Corollary 4.3] the extension is independent. $\square$

In Example 6.3.6 the base $K$ has transcendence degree $0$ over $k$, so it is not the base of a step. For a step, Lemma 6.3.1 shows that each finite level is again a step, so the extension $F_j/E_j$ stays immediate. Example 6.3.6 shows that this needs the step structure.

### Exercises

1. Let $B$ be a $p$-basis of $E$ as in the proof of Lemma 6.3.1. Show that the monomials $\prod_{b \in B}b^{e_b/p^j}$ with $0 \le e_b < p^j$ form a basis of $E_j$ over $E$.
2. In the proof of Lemma 6.3.1, part 3, show that a separable algebraic extension $L/E$ satisfies $L = EL^p$.
3. Show that $\lambda_j \ge \lambda$ for each $j$, and that $\lambda_j \le \lambda_\infty = \sup\nu(t - E_\infty)$. Show that $\lambda_\infty = \sup_j\lambda_j$.
4. Let $\ell_0 = \mathrm{D}$ and $\ell_1 = \mathrm{C}$. Show that $t$ lies in the completion of $E_1$, and that $t^p$ lies in the completion of $E$.
5. Show that Theorem 6.3.2, part 2, also holds with the condition "independent" replaced by "each separable first witness at level $j$ has the root distance $\lambda_j$".
6. In Example 6.3.6, put $y = \vartheta - s_j$. Use only $y^p - y = x^{-1/p^j}$ to show that $v(y) = -1/p^{j+1}$, and that the residue of $y^p x^{1/p^j}$ is $1$.
7. In Corollary 6.3.4, let $(E, t)$ have the word $\mathrm{D}\,\mathrm{C}$. Show that $\sigma_0 < \infty = \sigma_1$, and that there are $c_n \in E$ with $\nu(t^p - c_n) \to \infty$.

### What this section does not prove

- It does not decide which steps have a perfection word that reaches $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$. Part (c) of target G6.1 said that each step has this property. This was Gap 1 of the plan, and it is false (Example 6.5.3). The first repair, G6.1(c'), by a separable limit of the pCs, is also false, and the statement G6.1(c''), which lets the base $E$ change, is open (Remark 6.4.5 and Definition 6.7.4). Section 6.6 gives a pair of the cell $(2, 2)$ whose natural bases give the letter $\mathrm{D}$, and Section 6.7 proves the parts of the dichotomy at the perfect hull that this handbook can check.
- It does not treat the letter $\mathrm{H}$. Section 6.8 treats the letters after $\mathrm{H}$ (Corollary 6.8.2). Section 6.9 shows that $\mathrm{H}$ can follow $\mathrm{D}$ at finite levels (Theorem 6.9.14), which answers Gap 4 of the plan at finite levels. Whether $\mathrm{H}$ can occur at infinity after the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ is open (Problem 6.7.13).
- It proves no case of local uniformization. Section 6.4 relates the levels to local uniformization through the Frobenius map.

### Status

- Lemma 6.3.1 is proved here, given Volume 1, Proposition 6.2.5, Lemma 5.1.4 and Volume 9, Theorem 4.2.11.
- The perfection word is a definition.
- Theorem 6.3.2 is proved here. It is a result of this project. Part 4 and the forward direction of part 1 are parts (a) and (b) of target G6.1.
- Corollary 6.3.3 is proved here, given Theorem 6.3.2. Part (c) of target G6.1 is false, by Example 6.5.3.
- Corollary 6.3.4 is proved here, elementary given Theorem 6.3.2.
- Corollary 6.3.5 is proved here, given [Kuh10b, Lemma 2.16 and Proposition 4.2] and [KR23, Proposition 3.7].
- Example 6.3.6 is proved here, elementary, with [Kuh10b, Corollary 4.3] for the last claim.

### Notes and references

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: Lemma 2.16, in Corollary 6.3.5, part 2; Corollary 4.3, in Example 6.3.6.
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: Proposition 3.7, parts 2 and 3, in Corollary 6.3.5, part 2.
- The other inputs are sections of this handbook: Volume 1, Proposition 6.2.5; Volume 9, Theorems 4.2.11, 14.25.1 and 14.26.5 and Lemma 14.26.2; and Sections 5.1, 6.1 and 6.2 of this volume.
- Parts (a) and (b) of target G6.1 were known in the plan before this chapter, with other proofs. The form of part (c) in Corollary 6.3.4 is new in the plan of target G6, and Example 6.5.3 refutes it.
