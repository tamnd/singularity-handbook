---
title: "Examples of dependent steps"
nodes: [SG00000010]
sources: [Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Examples of dependent steps

This section gives the examples that Sections 6.1 to 6.4 use. All of them are built on the field of Kuhlmann inside a function field, Volume 9, Example 14.27.3, whose henselization has a purely inseparable defect $\eta = u^{-1/p}$ at the distance $0$. Example 6.5.1 is a dependent step in dimension 3 with the perfection word $\mathrm{D}\,\mathrm{C}$. Example 6.5.2 is a pair in dimension 4 with a step of letter $\mathrm{D}$ and a step of letter $\mathrm{C}$, so the letter is not an invariant of the pair. Example 6.5.3 is a step in dimension 3 with the perfection word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$. It refutes part (c) of target G6.1, and so the termination hypothesis of Theorem 6.4.3. Example 6.5.4 gives exactly $k$ dependent levels for each $k \ge 1$.

### Setting

We keep the Setting of Section 6.3, with $k = \bar{\mathbb{F}}_p$ in this section. We keep the notation of Volume 9, Example 14.27.3: $G = \mathbb{Z}[1/p]$, the Hahn field $H = k((u^G))$ with the valuation $\nu$ given by the least exponent, an algebraic closure $\Omega$ of $H$ with the extension of $\nu$, the elements $a_i$ and $w = \sum_{i \ge 1}u^ia_i$ of $H$, the field $E_0 = k(u, w)$, its closure $\bar K$ in $H$, and $\eta = u^{-1/p}$. We take $\Omega_F = \Omega$ for each field $F \subseteq H$ below. We use these facts from Volume 9, Example 14.27.3, parts 3 to 5:

- (K1) $\operatorname{trdeg}_kE_0 = 2$, $\Gamma_{E_0} = G$, the residue field of $E_0$ is $k$, and $E_0^h \subseteq \bar K$.
- (K2) $\nu(\eta - z) < 0$ for each $z \in \bar K$.
- (K3) $\eta \notin E_0^h$, $[E_0^h(\eta) : E_0^h] = p$, and the set $\nu(\eta - E_0^h)$ has the supremum $0$ and no largest element.

The field $k(u, w, \eta)$ and each finitely generated extension of it in $H$ are countable, so their algebraic closures in $H$ are countable, while $u^Nk[[u]]$ is uncountable for each $N$. So for each finitely generated subfield $L \subseteq H$ and each $N \ge 1$ there is $\psi \in u^Nk[[u]]$ transcendental over $L$. The field $k((u)) = k((u^{\mathbb{Z}}))$ lies in the completion of $k(u)$. Since $\Omega$ is perfect, the map $z \mapsto z^{1/p^j}$ is a field automorphism of $\Omega$ that multiplies values by $p^{-j}$; it maps $E_0$ onto $(E_0)_j = E_0^{1/p^j}$.

### A dependent step with the word D C

**Example 6.5.1 (the word $\mathrm{D}\,\mathrm{C}$ in dimension 3).** Choose $\psi \in uk[[u]]$ transcendental over $k(u, w, \eta)$, and put

$$E = E_0 = k(u, w), \qquad t = \eta + \psi = u^{-1/p} + \psi, \qquad F = E(t).$$

Then:

1. $(F, \nu) \in \mathcal{C}(3, k)$, in the cell $(1, 2)$, with $\Gamma = G$, which is not finitely generated.
2. $(E, t)$ is a step of $(F, \nu)$, with $\nu(t - c) = \nu(\eta - c) < 0$ for each $c \in E^h$, and with the distance $\lambda = 0$.
3. The step has the letter $\mathrm{D}$, and $X^p - u^{-1} = (X - \eta)^p$ is a first witness.
4. Its perfection word is $\mathrm{D}\,\mathrm{C}\,\mathrm{C}\cdots$: $\lambda_1 = \infty$. In the notation of Corollary 6.3.4, $\sigma_0 = \lambda = 0$ and $\sigma_1 = \infty$.

Status: proved here, given Volume 9, Example 14.27.3. It is Example 5.4 of the plan of target G6.

*Proof.* (1) If $t$ were algebraic over $E$, then $\psi = t - \eta$ would be algebraic over $k(u, w, \eta)$. So $t$ is transcendental over $E$ and $\operatorname{trdeg}_kF = 3$. We have $E \subseteq F \subseteq H$, so $G = \Gamma_E \subseteq \Gamma_F \subseteq G$ by (K1), and the residue field of $F$ lies between $k$ and the residue field $k$ of $H$. The rational rank of $G$ is $1$, so $\nu$ lies in the cell $(1, 2)$ (Definition 4.1.1).

(2) We have $\operatorname{trdeg}_kE = 2$, $F = E(t) \subseteq h(E(t))$ and $\Gamma_E = \Gamma$, so $(E, t)$ is a step. Let $c \in E^h$. Then $c \in \bar K$ by (K1), so $\nu(\eta - c) < 0$ by (K2), while $\nu(\psi) \ge 1$. So $\nu(t - c) = \nu(\eta - c)$. By Lemma 6.1.2, part 1, and (K3), $\lambda = \sup\nu(t - E^h) = \sup\nu(\eta - E^h) = 0$.

(3) The element $\eta$ is algebraic over $E$, and $\nu(t - \eta) = \nu(\psi) \ge 1 > \lambda$. So the approximation type of $t$ over $E$ is algebraic (Lemma 6.1.2, part 4), and by Lemma 6.1.2, part 3, the degree $d$ satisfies $d \le [E^h(\eta) : E^h] = p$, by (K3). Since $d = p^e$ with $e \ge 1$ (Lemma 6.1.2, part 2), $d = p$. The limit $\eta$ has $\eta^p = u^{-1} \in E$. So the letter is $\mathrm{D}$ (Definition 6.1.3), and $(X - \eta)^p$ is a first witness by Lemma 6.1.2, part 3.

(4) We have $\eta^p = u^{-1} \in E$, so $\eta \in E_1$. The element $\psi$ lies in $k((u))$, so in the completion of $k(u) \subseteq E_1$. So $t = \eta + \psi$ lies in the completion of $E_1$, and $\lambda_1 = \infty$. By Theorem 6.3.2, part 4, each later letter is $\mathrm{C}$. By Corollary 6.3.4, $\sigma_j = \lambda_j$. $\square$

The criterion of Proposition 6.1.6 is visible here: $\nu(t^p - u^{-1}) = \nu(\psi^p) \ge p > 0 = p\lambda$. The pair has dimension 3, so it has local uniformization (Section 3.1); the example is a test case. The limit $\eta$ does not lie in $F$: it is algebraic over $E$, and $F = E(t)$ is purely transcendental over $E$, so $\eta \in F$ would give $\eta \in E \subseteq E^h$, against (K3). By Theorem 6.4.1, local uniformization on $F$ follows from local uniformization on $M_1 = F^pE = E(u^{-1} + \psi^p)$, on which the step $(E, t^p)$ has the letter $\mathrm{C}$, and from one ascent of degree $p$.

### One pair with two letters

**Example 6.5.2 (a pair with a step of letter $\mathrm{D}$ and a step of letter $\mathrm{C}$).** Put $L_0 = k(u, w, \eta)$. Choose $\varphi \in k[[u]]$ transcendental over $L_0$, and $\psi \in uk[[u]]$ transcendental over $L_0(\varphi)$. Put

$$E = k(u, w, \varphi), \qquad t = \eta + \psi, \qquad F = E(t), \qquad E' = k(u, w, t).$$

Then:

1. $(F, \nu) \in \mathcal{C}(4, k)$, in the cell $(1, 3)$, with $\Gamma = G$.
2. $(E, t)$ is a step of $(F, \nu)$ of letter $\mathrm{D}$, with $\lambda = 0$ and the perfection word $\mathrm{D}\,\mathrm{C}\,\mathrm{C}\cdots$.
3. $(E', \varphi)$ is a step of $(F, \nu)$ of letter $\mathrm{C}$.

Status: proved here, given Volume 9, Theorem 14.27.4. It is Example 5.5 of the plan of target G6.

*Proof.* (1) and the first claims of (2) are Volume 9, Theorem 14.27.4, parts 1 to 4. The step is dependent in the sense of Volume 9, Definition 14.26.8, so it has the letter $\mathrm{D}$ (Definition 6.1.3, Status). As in Example 6.5.1, part 4, $\eta \in E_1$ and $\psi$ lies in the completion of $k(u) \subseteq E_1$, so $\lambda_1 = \infty$, and the later letters are $\mathrm{C}$ by Theorem 6.3.2, part 4.

(3) We have $F = k(u, w, \varphi, t) = E'(\varphi)$. The field $E'$ is generated over $k$ by three elements and $\operatorname{trdeg}_kF = 4$, so $\operatorname{trdeg}_kE' = 3$ and $\varphi$ is transcendental over $E'$. The field $E'$ contains $k(u, w)$, so $G \subseteq \Gamma_{E'} \subseteq \Gamma = G$. So $(E', \varphi)$ is a step. The element $\varphi$ lies in $k[[u]]$, so in the completion of $k(u) \subseteq E'$. So its distance is $\infty$, and its letter is $\mathrm{C}$. $\square$

By Volume 9, Theorem 14.27.4, part 6, the pair lies in the class $\mathcal{D}_3$ and has local uniformization (Volume 9, Lemma 14.9.4). So a dependent step does not by itself block local uniformization: the letter depends on the choice of the step. This is a warning for target G6.6, the defect type word.

### A step with infinitely many dependent levels

For $j \ge 0$ put

$$\gamma_j = \sum_{i = 1}^jp^{-i} = \frac{1 - p^{-j}}{p - 1}, \qquad \beta_j = \gamma_j - p^{-(j+1)}.$$

So $\gamma_0 = 0$, $\beta_0 = -1/p$, $\gamma_j \in p^{-j}\mathbb{Z}$ and $\beta_j \in p^{-(j+1)}\mathbb{Z}$. Since $\gamma_{j+1} = \gamma_j + p^{-(j+1)}$, we get $\beta_{j+1} = \gamma_j + p^{-(j+1)} - p^{-(j+2)}$, so

$$\gamma_j < \beta_{j+1} < \gamma_{j+1} < \frac{1}{p - 1},$$

and $(\beta_j)$ is strictly increasing with the limit $1/(p - 1)$. Also $p\beta_0 = -1$ and $p\beta_{j+1} = 1 + \beta_j$ for each $j \ge 0$. Indeed $p\gamma_{j+1} = \sum_{i=0}^{j}p^{-i} = 1 + \gamma_j$, so $p\beta_{j+1} = p\gamma_{j+1} - p^{-(j+1)} = 1 + \gamma_j - p^{-(j+1)} = 1 + \beta_j$.

**Example 6.5.3 (the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$).** Put

$$s = \sum_{j \ge 0}u^{\beta_j} \in H.$$

Choose $\psi \in u^2k[[u]]$ transcendental over $k(u, w, s)$, and put

$$E = E_0 = k(u, w), \qquad t = s + \psi, \qquad F = E(t).$$

Then:

1. $(F, \nu) \in \mathcal{C}(3, k)$, in the cell $(1, 2)$, with $\Gamma = G$, which is not finitely generated, and $(E, t)$ is a step of $(F, \nu)$.
2. For each $j \ge 0$ the level $(E_j, t)$ has the distance $\lambda_j = \gamma_j = (1 - p^{-j})/(p - 1)$ and the letter $\mathrm{D}$. So the perfection word is $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, the distances increase strictly to $1/(p - 1)$, and in the notation of Corollary 6.3.4, $\sigma_j = \gamma_j$ for each $j$.
3. $s^p = u^{-1} + us$. So $s$ is a root of the separable polynomial $P = X^p - uX - u^{-1} \in E[X]$, whose roots are $s + \zeta u^{1/(p - 1)}$ with $\zeta \in \mathbb{F}_p$, for a fixed root $u^{1/(p - 1)} \in \Omega$ of $X^{p-1} - u$. Any two of them are at the distance $1/(p - 1)$.
4. $s \in h(F)$, $[F(s) : F] = p$, and $(E(s), t)$ is a step of $(F(s), \nu)$ of letter $\mathrm{C}$.

Status: proved here, given Volume 9, Example 14.27.3 and Theorem 4.2.9. It is Theorem 2.1, Remark 2.2 and Proposition 5.2 of the second note on target G6 in the plan. Part (c) of target G6.1 fails for this step.

Lean: not in Lean. The termination statements `Singularity.General.G6Defect.PerfIndepTerminates` and `PerfectionTowerTerminates` are false by this example.

*Proof.* The exponents $\beta_j$ increase strictly to $1/(p - 1)$, so the support of $s$ is well ordered, and $s \in H$.

(1) If $t$ were algebraic over $E$, then $\psi = t - s$ would be algebraic over $k(u, w, s)$. As in Example 6.5.1, part 1, $\operatorname{trdeg}_kF = 3$, $\Gamma_F = G$, the residue field is $k$, the pair lies in the cell $(1, 2)$, and $(E, t)$ is a step.

(2) Fix $j \ge 0$. Put $\theta_j = \eta^{1/p^j} = u^{-1/p^{j+1}}$ and $\eta_j = u^{\beta_j}$. The automorphism $z \mapsto z^{1/p^j}$ of $\Omega$ maps $E$ onto $E_j$, $E^h$ onto $K_j$ (Lemma 6.3.1, part 3, and the proof of Theorem 6.4.1) and $\eta$ to $\theta_j$, and it multiplies values by $p^{-j}$. By (K3) the set $\nu(\theta_j - K_j)$ has the supremum $0$ and no largest element. Since $\gamma_j \in p^{-j}\mathbb{Z}$, the element $u^{\gamma_j}$ lies in $E_j$, and $\eta_j = u^{\gamma_j}\theta_j$. For $c \in K_j$ we have $\nu(\eta_j - c) = \gamma_j + \nu(\theta_j - u^{-\gamma_j}c)$, so $\nu(\eta_j - K_j)$ has the supremum $\gamma_j$ and no largest element. Since $\beta_j \in p^{-(j+1)}\mathbb{Z}$, the element $\eta_j$ lies in $E_{j+1}$.

Put $s_{j-1} = \sum_{i < j}\eta_i$, which lies in $E_j$ since $\eta_i \in E_{i+1} \subseteq E_j$, and put $R = \sum_{i > j}\eta_i + \psi \in H$. Then $t = s_{j-1} + \eta_j + R$, and $\nu(R) = \beta_{j+1}$, because $\nu(\psi) \ge 2 > 1/(p - 1) > \beta_{j+1}$. Let $c \in K_j$. Then $\nu(\eta_j - c) < \gamma_j < \beta_{j+1} = \nu(R)$, so $\nu(t - s_{j-1} - c) = \nu(\eta_j - c)$. As $c$ runs over $K_j$, so does $s_{j-1} + c$. So $\nu(t - K_j) = \nu(\eta_j - K_j)$, and by Lemma 6.1.2, part 1, at level $j$ (Lemma 6.3.1, part 4), $\lambda_j = \sup\nu(t - K_j) = \gamma_j$.

Now put $y = s_{j-1} + \eta_j \in E_{j+1}$. Then $y^p \in E_j$, and $\nu(t - y) = \nu(R) > \lambda_j$. So the approximation type of $t$ over $E_j$ is algebraic (Lemma 6.1.2, part 4), and the degree $d_j$ satisfies $d_j \le [K_j(y) : K_j] \le p$ (Lemma 6.1.2, part 3). Since $d_j$ is a power $p^e$ with $e \ge 1$, $d_j = p$. The limit $y$ has $y^p \in E_j \subseteq K_j$. So the level $j$ has the letter $\mathrm{D}$. The values of $\sigma_j$ follow from Corollary 6.3.4.

(3) The Frobenius map is additive on $H$ and fixes the coefficients $1$, so $s^p = \sum_{j \ge 0}u^{p\beta_j} = u^{-1} + \sum_{j \ge 0}u^{1 + \beta_j} = u^{-1} + us$. So $P(s) = 0$. The derivative of $P$ is $-u \ne 0$, so $P$ is separable. For $c \in \Omega$ we have $P(s + c) = c^p - uc$, which vanishes if and only if $c = 0$ or $c^{p-1} = u$. The roots of $X^{p-1} - u$ are $\zeta u^{1/(p - 1)}$ with $\zeta \in \mathbb{F}_p^\times$, and they have the value $1/(p - 1)$. So the roots of $P$ are as stated, and two distinct roots differ by an element of value $1/(p - 1)$.

(4) The field $h(F)$ is henselian, $P \in E[X] \subseteq h(F)[X]$ is separable, and $t \in h(F)$ has $\nu(t - s) = \nu(\psi) \ge 2 > 1/(p - 1)$, which is the distance from $s$ to each other root of $P$. By Krasner's lemma (Volume 9, Theorem 4.2.9), applied to the conjugates of $s$ over $h(F)$, which are roots of $P$, we get $s \in h(F)$. So $F(s) \subseteq h(F)$, and $F(s)/F$ is immediate. The element $s$ does not lie in $F$: it is algebraic over $E$, and $F = E(t)$ is purely transcendental over $E$, so $s \in F$ would give $s \in E$, against part 2, since $\nu(t - s) > \lambda_0$ and $\nu(t - E)$ has the supremum $\lambda_0$. The polynomial $P$ is irreducible over $E^h$: by part 2 the level $0$ has the degree $p$, and $s$ is a limit at level $0$, so $[E^h(s) : E^h] \ge p$ by Lemma 6.1.2, part 3. So $[E(s) : E] = p$. The element $t$ is transcendental over $E(s)$, since $\operatorname{trdeg}_kE(s) = 2$, so $[F(s) : F] = [E(s)(t) : E(t)] = [E(s) : E] = p$. The field $E(s)$ has $\operatorname{trdeg}_kE(s) = 2$ and $\Gamma_{E(s)} = G$, since $E \subseteq E(s) \subseteq H$. The element $t$ is transcendental over $E(s)$, and $F(s) = E(s)(t) \subseteq h(E(s)(t))$. So $(E(s), t)$ is a step of $(F(s), \nu)$. Finally $t - s = \psi$ lies in the completion of $k(u) \subseteq E(s)$, so the distance is $\infty$ and the letter is $\mathrm{C}$. $\square$

Example 6.5.3 does not refute local uniformization. The pair has dimension 3, so it has local uniformization (Section 3.1). And part 4 shows that a separable base change inside $h(F)$ gives a step of letter $\mathrm{C}$. To pass from $F(s)$ back to $F$ one needs the henselian descent along $F(s)/F$, which is target G6.4 and is open (Volume 9, Definition 14.15.8); in dimension 3 it is not needed. So the example refutes the route of Theorem 6.4.3, not local uniformization (Remarks 6.4.4 and 6.4.5).

The polynomial $P$ explains the infinite word. Its root distance is $\mu(P) = 1/(p - 1)$, and $\lambda_j = \gamma_j < 1/(p - 1)$ for each $j$. So $P$ is a separable first witness at each level, with $\mu(P) > \lambda_j$, which also certifies the letter $\mathrm{D}$ (Volume 9, Theorem 14.26.5). The perfection tower adjoins only $p$-th roots, and each level moves only the purely inseparable part of the expansion of $s$; the separable limit $s$ is never reached.

**Example 6.5.4 (exactly $k$ dependent levels).** Let $k_0 \ge 1$ be an integer, choose $\psi \in u^2k[[u]]$ transcendental over $k(u, w)$, and put $t' = \sum_{j < k_0}u^{\beta_j} + \psi$ and $F' = E(t')$, with $E = k(u, w)$. Then $(F', \nu) \in \mathcal{C}(3, k)$ lies in the cell $(1, 2)$, $(E, t')$ is a step of $(F', \nu)$, and its perfection word is $\mathrm{D}^{k_0}\,\mathrm{C}\,\mathrm{C}\cdots$, with $\lambda_j = \gamma_j$ for $j < k_0$ and $\lambda_{k_0} = \infty$.

Status: proved here, given Volume 9, Example 14.27.3. It is Corollary 2.5 of the second note on target G6 in the plan.

*Proof.* The finite sum $\sum_{j < k_0}u^{\beta_j}$ lies in $E_{k_0}$, so it is algebraic over $E$, and $t'$ is transcendental over $E$ since $\psi$ is. Part 1 is as in Example 6.5.3. For $j < k_0$ the proof of Example 6.5.3, part 2, works with $R = \sum_{j < i < k_0}u^{\beta_i} + \psi$, since $\nu(R) \ge \min(\beta_{j+1}, 2) = \beta_{j+1} > \gamma_j$. At level $k_0$, $t' - \sum_{j < k_0}u^{\beta_j} = \psi$ lies in the completion of $k(u) \subseteq E_{k_0}$, so $\lambda_{k_0} = \infty$, and the later letters are $\mathrm{C}$ by Theorem 6.3.2, part 4. $\square$

### Exercises

1. Check the identity $s^p = u^{-1} + us$ of Example 6.5.3 on the first four terms of $s$, for $p = 2$ and for $p = 3$.
2. In Example 6.5.3, let $\vartheta = s\,u^{-1/(p - 1)}$. Show that $\vartheta^p - \vartheta = u^{-(2p - 1)/(p - 1)}$. For $p = 2$, show that $\vartheta$ is a root of $X^2 - X - u^{-3}$ over $E$, and use Example 6.5.3, part 2, to show that $\sup\nu(\vartheta - E_j) = -2^{-j}$. So the distance of Corollary 6.3.5 is negative at each finite level, and it tends to $0$.
3. In Example 6.5.3, show that $\sup_j\lambda_j = 1/(p - 1) = \mu(P)$. Use Volume 9, Theorem 14.26.5, to show that $P$ would certify an independent step over a base whose distance is $1/(p - 1)$.
4. Replace $k = \bar{\mathbb{F}}_p$ by any algebraically closed field $k$ of characteristic $p$. Show that $k((u))$ has infinite transcendence degree over $k(u)$, and conclude that Examples 6.5.1, 6.5.3 and 6.5.4 hold over $k$.
5. In Example 6.5.1, compute $M_1 = F^pE$ and show that $t^p - u^{-1}$ lies in the completion of $k(u)$.
6. In Example 6.5.2, show that $(E', \varphi)$ is not of letter $\mathrm{D}$ for any choice of $\varphi$ in $k[[u]]$ transcendental over $L_0$.

### What this section does not prove

- It gives no step of letter $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{H}$. The plan of target G6 has steps of letter $\mathrm{I}$ (with an input of Cutkosky), a step with the word $\mathrm{D}\,\mathrm{I}$, and steps with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ in the parts $\mathrm{N}(1, 3)$, $\mathrm{N}(2, 2)$ and $\mathrm{Z}(2, 2)$ of $\mathcal{C}(4, k)$. This edition includes the step of the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$, in Proposition 6.6.6, and it does not include the others.
- It proves no new case of local uniformization. Examples 6.5.1, 6.5.3 and 6.5.4 have dimension 3, and Example 6.5.2 has local uniformization by Volume 9, Lemma 14.9.4.

### Status

- Example 6.5.1 is proved here, given Volume 9, Example 14.27.3.
- Example 6.5.2 is proved here, given Volume 9, Theorem 14.27.4.
- Example 6.5.3 is proved here, given Volume 9, Example 14.27.3 and Theorem 4.2.9. It refutes part (c) of target G6.1 and the hypothesis $(\mathrm{H}_{\mathrm{term}})$ of Theorem 6.4.3.
- Example 6.5.4 is proved here, given Volume 9, Example 14.27.3.

### Notes and references

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Example 4.20 there is the source of Volume 9, Example 14.27.3, which all the examples of this section use.
- The other inputs are sections of this handbook: Volume 9, Theorems 4.2.9, 14.26.5 and 14.27.4, Example 14.27.3, Definitions 14.15.8 and 14.26.8 and Lemma 14.9.4; Section 3.1 and Sections 6.1 to 6.4 of this volume.
- Examples 6.5.1 and 6.5.2 are Examples 5.4 and 5.5 of the plan of target G6. Examples 6.5.3 and 6.5.4 are from the second note on target G6 in the plan, which refutes part (c) of target G6.1.
