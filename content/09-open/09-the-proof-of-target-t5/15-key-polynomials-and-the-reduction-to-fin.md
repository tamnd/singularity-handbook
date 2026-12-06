---
title: "Key polynomials and the reduction of the discontinuous part to FIN"
nodes: []
sources: [Kap42, Kuh-book, Mac36, Vaq07]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Key polynomials and the reduction of the discontinuous part to FIN

Section 9.14 ends with a plan in four steps (the strategy after Question 9.14.19). Step 2 asks for a description of the discontinuity of $\partial_1$ through key polynomials. Step 3 asks for a local construction with an Artin-Schreier equality tower. Step 4 asks for a reduction of the discontinuous part of (O) to the finiteness FIN of Question 9.7.4. This section treats the three steps. We prove step 2: the derivation $D = d/dt$ is bounded with the constant $C$ if and only if $\nu(Q(t)) - \nu(Q'(t)) \le C$ for each key polynomial $Q$ (Proposition 9.15.12). We show that step 3 cannot work when $L(t)/L$ is immediate. A key polynomial $Q$ with $1 \in I(Q)$ gives a Krasner approximant of the same degree at a larger depth (Corollary 9.15.9). So on (O1-W) all deep key polynomials have $1 \notin I(Q)$ (Corollary 9.15.10). Then we reach the aim of step 4 by another route, at deficit one. If the separable algebraic elements are dense in the completion of $L(t)$, then the derivation $D$ is not bounded (Theorem 9.15.17). This direction is elementary. The section also stated the converse, from a lemma of Kedlaya and Temkin [KT18]. Section 9.104 shows that the converse is false in general, and that the direction of [KT18, Lemma 2.4(b)] that it uses fails in characteristic $p$. At $\delta(F) = 1$ the density holds in the T5 setting with no outside input (Corollary 9.103.11). So each field of (O) with $\delta(F) = 1$ and a discontinuous derivation lies in the class where FIN fails (Corollary 9.15.18). At $\delta(F) = 2$ this is open.

The section does not decide whether (O1-W, disc) is empty, and it does not prove FIN. It ends with a map of cell 4 and with FIN at $k(x, t_2)$ as the next target (Question 9.15.21).

The tools come from the theory of key polynomials of MacLane [Mac36] and Vaquié [Vaq07], in the form of Novacoski and Spivakovsky [NS18]: the Gauss valuation of a disc, the expansion in powers of a key polynomial, and the reduction of a polynomial to the residue field. We need them only for the valuation $f \mapsto \nu(f(t))$ on $L[X]$ with $t \in \mathbb{M}$, where all roots of all polynomials lie in $\mathbb{M}$. In this case the proofs are short, and we give them in full. Most results are local. After them we state what they give for the data of T5-R.

### Setting

We keep the data of Target T5 with $\lambda_2 < \infty$ and the notation of Section 9.14: the big field $\mathbb{M}$, its algebraically closed residue field $k_{\mathbb{M}}$, the residue $\bar y$ of an element $y$ with $\nu(y) \ge 0$, the Hasse derivatives $P^{[i]}$, the number $\kappa_L(a)$, and the classes (O1), (O1-K), (O1-W) and (O1-W, disc). All fields have the characteristic $p$.

*The local setting.* As in Section 9.14, $L \subseteq \mathbb{M}$ is a complete subfield with a nontrivial valuation, $t \in \mathbb{M}$ is transcendental over $L$, $\Gamma_t = \nu(L(t)^\times)$, $\lambda_L = \operatorname{dist}(t, L)$, and $D$ is the derivation of $L(t)$ over $L$ with $Dt = 1$. We keep the words *bounded with the constant $K$*, *Krasner approximable* and *not Krasner approximable with the bound $B$* of Section 9.14. We keep the numbers $\delta_f$ and $N_f$, the set $I(f)$ (Lemma 9.14.14) and the key polynomials of $t$ over $L$ (Definition 9.14.15). A *closest root* of $f$ is a root $\alpha$ with $\nu(t - \alpha) = \delta_f$. A root $\beta$ of $f$ lies *beyond* a real number $\varepsilon$ if $\nu(t - \beta) > \varepsilon$.

*New notation.* For $f \in L[X]$ put $\nu_t(f) = \nu(f(t))$. Since $t$ is transcendental, $\nu_t(f) < \infty$ for $f \ne 0$. For $f$ of degree at least $1$ put
$$\sigma(f) = \nu_t(f) - \nu_t(f'),$$
with $\sigma(f) = -\infty$ if $f' = 0$. Since $f'(t) = D(f(t))$, the number $\sigma(f)$ measures how much $D$ lowers the value of $f(t)$. In this section the letter $\sigma$ denotes only this number, and we write a conjugate of $\beta$ as $\beta'$. For $d \ge 1$ put
$$\Delta_L(d) = \sup\{\nu(t - a) : a \in L^{ac},\ [L(a) : L] \le d\}.$$
By Lemma 9.14.9, $\Delta_L(d) < \infty$. Also $\Delta_L(1) = \lambda_L$, and $\Delta_L(d) \le \Delta_L(d + 1)$.

*Hasse derivatives.* For $f \in L[X]$ and $u, v \ge 0$ we have $(f^{[u]})^{[v]} = \binom{u + v}{u}f^{[u + v]}$ (Exercise 3). Lemma 9.14.14 gives $\delta_f = \max_{e \ge 1}(\nu_t(f) - \nu_t(f^{[e]}))/e$, where a term with $f^{[e]} = 0$ is $-\infty$. So for each $e \ge 1$
$$\nu_t(f^{[e]}) \ge \nu_t(f) - e\delta_f, \quad \text{with equality if and only if } e \in I(f). \tag{$*$}$$

*The condition IMM.* We say that IMM holds if $L(t)/L$ is immediate, that is, $\Gamma_t = \nu(L^\times)$ and the residue field of $L(t)$ is the residue field of $L$. Some results below need IMM. We say so in each statement.

*The T5 setting.* When we apply a local result to Target T5, we take a field $F$ of the data of T5-R such that $t_1$ is transcendental over $L_{t_2}$, and we put $L = L_{t_2}$ and $t = t_1$. Each field of (O) has this property. Indeed, Theorem 9.10.16, part 3, gives $\lambda_1 < \infty$, (C) fails by condition 2 of Definition 9.10.15, and Corollary 9.11.6, part 1, then shows that $t_1$ is transcendental over $L_{t_2}$ and $t_2$ is transcendental over $L_{t_1}$. In the T5 setting IMM holds: since $F \subseteq L(t_1) \subseteq \hat F$, the fields $L$, $L(t_1)$ and $\hat F$ all have the value group $\Gamma$ and the residue field $k$ (T5 setting of Section 9.14). By Proposition 9.13.7, $\partial_1$ is bounded with the constant $C$ if and only if $D$ is. On (O1-W) we take for $B$ the number $c$ of Theorem 9.11.17. Then $t_1$ is not Krasner approximable with the bound $B$.

We use these results of other sections by number.

- Definition 9.10.15 (the class (O)) and Theorem 9.10.16 (the reduction of cell 4), part 3.
- Lemma 9.11.2 (continuous derivations), Corollary 9.11.6 (the types of Dutta), part 1, Theorem 9.11.10 (the swap symmetry of cell 4), parts 1 and 3, Lemma 9.11.11 (continuity and the $p$-degree), Lemma 9.11.13 (separable elements of $\hat F$ over $L_{t_2}$), Proposition 9.11.14 (Krasner absorption and the relative degree), Theorem 9.11.17 (what stays open in cell 4) and Question 9.11.20.
- Corollary 9.12.3 (the $p$-degree sorting of (O)) and Corollary 9.12.4 (the defect of $\hat F^{1/p}/\hat F$), part 1.
- Proposition 9.13.7 (the logarithmic derivative test) and Corollary 9.13.11 (closest roots on (O1)).
- Example 9.14.7, Lemma 9.14.9, Corollary 9.14.10, Lemma 9.14.14, Definition 9.14.15, Theorem 9.14.16, Remark 9.14.17, Question 9.14.19 and the strategy after it.
- Krasner's lemma in the form of the Setting of Section 9.14, the theorem of Ostrowski (Theorem 3.1.4), and the fact that a finite dimensional vector space over a complete field of rank one is complete for each norm [Kuh-book].

### Basic tools

A key polynomial of degree $d$ records how close $t$ comes to the roots of polynomials of degree at most $d$. To compare key polynomials we need four tools. The first lemma collects elementary facts. The second describes the Gauss valuation of a disc, which turns questions on roots into questions on polynomials over $k_{\mathbb{M}}$. The third shows that immediacy rules out a best approximant. The fourth computes $\nu(f(t))$ from the expansion of $f$ in powers of a key polynomial.

**Lemma 9.15.1 (first facts).** Keep the local setting.

1. Let $f \in L[X]$ have degree at least $1$. Then $\sigma(f) \le \delta_f$, with equality if and only if $1 \in I(f)$. If $f' = 0$, then $\sigma(f) = -\infty$ and $1 \notin I(f)$.
2. For each $a \in L$ the polynomial $X - a$ is a key polynomial, with $\delta_{X - a} = \sigma(X - a) = \nu(t - a)$ and $I(X - a) = \{1\}$.
3. Let $\gamma$ be real, and let some $f \in L[X]$ of degree at least $1$ have $\delta_f \ge \gamma$. Let $Q$ be a monic polynomial of least degree with $\delta_Q \ge \gamma$. Then $Q$ is a key polynomial, and $\deg Q \le \deg f$.
4. Each $f \in L[X]$ of degree at least $1$ has $\delta_f \le \Delta_L(\deg f)$. Each key polynomial $Q$ of degree $d \ge 2$ has $\Delta_L(d - 1) \le \delta_Q$.

Status: standard. Parts 3 and 4 are steps of the proof of Theorem 9.14.16, part 2, stated apart. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The number $\delta_f$ is finite, because it is the largest of the finitely many finite values $\nu(t - \beta)$ over the roots $\beta$ of $f$. The term with $e = 1$ in Lemma 9.14.14 is $\nu_t(f) - \nu_t(f') = \sigma(f)$. So $\sigma(f) \le \delta_f$, and equality is the definition of $1 \in I(f)$. If $f' = 0$, this term is $-\infty$. It is not $\delta_f$, so $1 \notin I(f)$.

(2) No $f$ has $1 \le \deg f < 1$, so $X - a$ is a key polynomial. Its only root is $a$, so $\delta_{X - a} = \nu(t - a)$. Its derivative is $1$, so $\sigma(X - a) = \nu(t - a)$. The only $e \ge 1$ with $(X - a)^{[e]} \ne 0$ is $e = 1$. The set $I(X - a)$ is not empty, because its largest element is $N_{X - a}$ (Lemma 9.14.14). So $I(X - a) = \{1\}$.

(3) For $c \in L^\times$ the polynomials $f$ and $cf$ have the same roots, so $\delta_{cf} = \delta_f$. The monic polynomial $f/c$, with $c$ the leading coefficient of $f$, has $\delta \ge \gamma$, so $\deg Q \le \deg f$. Let $g$ have $1 \le \deg g < \deg Q$. The monic polynomial $g/c'$, with $c'$ the leading coefficient of $g$, has a smaller degree than $Q$, so $\delta_g < \gamma \le \delta_Q$. So $Q$ is a key polynomial.

(4) Let $\alpha$ be a closest root of $f$. Then $\alpha \in L^{ac}$ and $[L(\alpha) : L] \le \deg f$, so $\delta_f = \nu(t - \alpha) \le \Delta_L(\deg f)$. Let $a \in L^{ac}$ with $[L(a) : L] \le d - 1$, and let $h$ be its minimal polynomial over $L$. Then $1 \le \deg h < d$, so $\nu(t - a) \le \delta_h < \delta_Q$. The supremum over $a$ gives $\Delta_L(d - 1) \le \delta_Q$. $\square$

The Gauss valuation of a disc is the main tool of the theory of key polynomials. It assigns to a polynomial the smallest value of its coefficients on a disc. Its reduction is a polynomial over $k_{\mathbb{M}}$ whose roots are the residues of the roots in the disc.

**Lemma 9.15.2 (the Gauss valuation of a disc).** Let $a \in \mathbb{M}$, let $\varepsilon \in \nu(\mathbb{M}^\times)$, and choose $\omega \in \mathbb{M}$ with $\nu(\omega) = \varepsilon$. For $g \in \mathbb{M}[X]$ write $g = \sum_ig_i(X - a)^i$ and put
$$\mu_{a,\varepsilon}(g) = \min_i\big(\nu(g_i) + i\varepsilon\big),$$
with $\mu_{a,\varepsilon}(0) = \infty$. Let $g \ne 0$, and let $c \in \mathbb{M}$ with $\nu(c) = \mu_{a,\varepsilon}(g)$. Then $g(a + \omega Z)/c$ lies in $\mathcal{O}_{\mathbb{M}}[Z]$, and its residue in $k_{\mathbb{M}}[w]$ is not $0$. We call this residue a *reduction* of $g$ at $(a, \varepsilon)$ and write it $\tilde g$. It is unique up to a factor in $k_{\mathbb{M}}^\times$.

1. $\mu_{a,\varepsilon}(gh) = \mu_{a,\varepsilon}(g) + \mu_{a,\varepsilon}(h)$, $\mu_{a,\varepsilon}(g + h) \ge \min(\mu_{a,\varepsilon}(g), \mu_{a,\varepsilon}(h))$, and $\widetilde{gh} = \tilde g\tilde h$ up to a factor in $k_{\mathbb{M}}^\times$.
2. Let $g = c_0\prod_j(X - \beta_j)$ with $c_0 \ne 0$ and $\beta_j \in \mathbb{M}$. Then
$$\mu_{a,\varepsilon}(g) = \nu(c_0) + \sum_j\min(\varepsilon, \nu(a - \beta_j)), \qquad \tilde g = u\prod_{j : \nu(a - \beta_j) \ge \varepsilon}(w - \rho_j),$$
with $u \in k_{\mathbb{M}}^\times$ and $\rho_j$ the residue of $(\beta_j - a)/\omega$. So $\deg\tilde g$ is the number of $j$ with $\nu(a - \beta_j) \ge \varepsilon$, and $0$ is a root of $\tilde g$ of the multiplicity $\#\{j : \nu(a - \beta_j) > \varepsilon\}$.
3. Let $\nu(t - a) = \varepsilon$. Then each $\beta \in \mathbb{M}$ has $\nu(t - \beta) \ge \min(\varepsilon, \nu(a - \beta))$, with equality if and only if $\nu(t - \beta) \le \varepsilon$. Also $\nu(a - \beta) \ge \varepsilon$ if and only if $\nu(t - \beta) \ge \varepsilon$. So each $g \ne 0$ in $\mathbb{M}[X]$ has $\mu_{a,\varepsilon}(g) \le \nu(g(t))$, with equality if and only if no root of $g$ lies beyond $\varepsilon$.

Status: standard. It is the theory of the Gauss valuation [Kuh-book]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $g(a + \omega Z) = \sum_ig_i\omega^iZ^i$. So $\mu_{a,\varepsilon}(g)$ is the least value of a coefficient of $g(a + \omega Z)$ as a polynomial in $Z$. This shows the claims on $g(a + \omega Z)/c$ and the inequality for a sum. Let $c, c'$ have the values $\mu_{a,\varepsilon}(g)$ and $\mu_{a,\varepsilon}(h)$. The product $(gh)(a + \omega Z)/(cc')$ lies in $\mathcal{O}_{\mathbb{M}}[Z]$, and its residue is $\tilde g\tilde h$. This is not $0$, because $k_{\mathbb{M}}[w]$ is a domain. So some coefficient of the product has the value $0$, and $\mu_{a,\varepsilon}(gh) = \nu(cc')$.

(2) By part 1 it suffices to treat $g = X - \beta$. Then $g(a + \omega Z) = \omega Z + (a - \beta)$. If $\nu(a - \beta) \ge \varepsilon$, this is $\omega\big(Z - (\beta - a)/\omega\big)$ with $(\beta - a)/\omega \in \mathcal{O}_{\mathbb{M}}$. So $\mu_{a,\varepsilon}(g) = \varepsilon$ and $\tilde g = w - \rho$. If $\nu(a - \beta) < \varepsilon$, this is $(a - \beta)\big(1 + \omega Z/(a - \beta)\big)$, and $\nu(\omega/(a - \beta)) > 0$. So $\mu_{a,\varepsilon}(g) = \nu(a - \beta)$ and $\tilde g = 1$. Finally $\rho = 0$ if and only if $\nu(\beta - a) > \varepsilon$.

(3) We have $t - \beta = (t - a) + (a - \beta)$ and $a - \beta = (a - t) + (t - \beta)$. The ultrametric inequality gives $\nu(t - \beta) \ge \min(\varepsilon, \nu(a - \beta))$ and $\nu(a - \beta) \ge \min(\varepsilon, \nu(t - \beta))$. The second inequality gives the equivalence of $\nu(a - \beta) \ge \varepsilon$ and $\nu(t - \beta) \ge \varepsilon$. If $\nu(t - \beta) > \varepsilon$, then $\min(\varepsilon, \nu(a - \beta)) \le \varepsilon < \nu(t - \beta)$. If $\nu(t - \beta) < \varepsilon$, then $\nu(a - \beta) = \nu(t - \beta)$, and the two sides are equal. If $\nu(t - \beta) = \varepsilon$, then $\nu(a - \beta) \ge \varepsilon$, and both sides are $\varepsilon$. For $g = c_0\prod_j(X - \beta_j)$ we get $\nu(g(t)) = \nu(c_0) + \sum_j\nu(t - \beta_j)$, and part 2 gives $\mu_{a,\varepsilon}(g)$. Compare the sums term by term. $\square$

If $L(t)/L$ is immediate, the value and the residue of $Q(t)$ come from $L$. Then we can subtract a constant from $Q$ and push one root closer to $t$. This is the mechanism of Kaplansky [Kap42].

**Lemma 9.15.3 (no best approximant).** Keep the local setting, and let IMM hold. For each $a \in L^{ac}$ there is $b \in L^{ac}$ with $[L(b) : L] \le [L(a) : L]$ and $\nu(t - b) > \nu(t - a)$. In particular, for each $d \ge 1$ the supremum $\Delta_L(d)$ is not attained, and $\lambda_L$ is not attained by an element of $L$.

Status: standard. It is a form of the argument of Kaplansky [Kap42] on immediate extensions, written for this section. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $h$ be the minimal polynomial of $a$ over $L$. Then $\delta_h \ge \nu(t - a)$. By Lemma 9.15.1, part 3, there is a key polynomial $Q$ with $\delta_Q \ge \nu(t - a)$ and $\deg Q \le \deg h = [L(a) : L]$. Put $\varepsilon = \delta_Q$, let $\alpha$ be a closest root of $Q$, and write $Q = \sum_iq_i(X - \alpha)^i$. Then $q_0 = Q(\alpha) = 0$. No root of $Q$ lies beyond $\varepsilon$, so Lemma 9.15.2, part 3, gives $\mu_{\alpha,\varepsilon}(Q) = \nu_t(Q)$. Call this number $\gamma$. By IMM, $\gamma \in \nu(L^\times)$, so there is $c \in L$ with $\nu(c) = \gamma$. By IMM again, the residue of $Q(t)/c$ is the residue of some $b' \in L$, and $\nu(b') = 0$. Put $Q_1 = Q - cb'$. It lies in $L[X]$, it is monic, and $\deg Q_1 = \deg Q$. Its expansion around $\alpha$ has the coefficients $q_i$ for $i \ge 1$ and the constant coefficient $-cb'$ of the value $\gamma$. So $\mu_{\alpha,\varepsilon}(Q_1) = \min(\gamma, \mu_{\alpha,\varepsilon}(Q)) = \gamma$. But $\nu_t(Q_1) = \nu(Q(t) - cb') > \gamma$, because $Q(t)/c$ and $b'$ have the same residue. By Lemma 9.15.2, part 3, $Q_1$ has a root $b$ beyond $\varepsilon$. Then $[L(b) : L] \le \deg Q \le [L(a) : L]$ and $\nu(t - b) > \varepsilon \ge \nu(t - a)$. For the last claim apply this to an $a$ that attains the supremum. For $d = 1$ the element $b$ lies in $L$. $\square$

The next lemma is the main computational tool. Expand $f$ in powers of a key polynomial $Q$. Then the value of $f(t)$ is the least value of a term, as long as $f$ has no root closer to $t$ than $Q$ has. The terms cannot cancel, because their reductions have different degrees.

**Lemma 9.15.4 (truncation).** Keep the local setting. Let $Q$ be a key polynomial of degree $d$, put $\varepsilon = \delta_Q$, and let $\alpha$ be a closest root of $Q$. Write $\mu = \mu_{\alpha,\varepsilon}$. Each $f \in L[X]$ has a unique expansion $f = \sum_jf_jQ^j$ with $f_j \in L[X]$ of degree less than $d$.

1. Each $g \ne 0$ in $L[X]$ of degree less than $d$ has $\mu(g) = \nu_t(g)$, and its reduction at $(\alpha, \varepsilon)$ is a constant. Also $\mu(Q) = \nu_t(Q)$, and the reduction of $Q$ has the degree $N_Q \ge 1$.
2. Each $f \ne 0$ has $\mu(f) = \min_j\nu_t(f_jQ^j)$.
3. If $f$ is a nonzero constant or $\delta_f \le \varepsilon$, then $\nu_t(f) = \min_j\nu_t(f_jQ^j)$.

Status: standard in the theory of key polynomials; compare [HOS07], [NS18] and [Nov19]. We give the proof in our setting. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We have $\nu(t - \alpha) = \varepsilon$, so Lemma 9.15.2, part 3, applies with $a = \alpha$.

(1) If $\deg g \ge 1$, each root $\beta$ of $g$ has $\nu(t - \beta) \le \delta_g < \varepsilon$, because $Q$ is a key polynomial. So no root of $g$ lies beyond $\varepsilon$, and $\mu(g) = \nu_t(g)$. No root has $\nu(t - \beta) \ge \varepsilon$, so no root has $\nu(\alpha - \beta) \ge \varepsilon$, and the reduction of $g$ is a constant by Lemma 9.15.2, part 2. For a constant $g$ both claims are clear. No root of $Q$ lies beyond $\delta_Q = \varepsilon$, so $\mu(Q) = \nu_t(Q)$. The roots $\beta$ of $Q$ with $\nu(\alpha - \beta) \ge \varepsilon$ are those with $\nu(t - \beta) \ge \varepsilon$, that is, the $N_Q$ closest roots. So the reduction of $Q$ has the degree $N_Q$.

(2) By part 1 and Lemma 9.15.2, part 1, $\mu(f_jQ^j) = \nu_t(f_j) + j\nu_t(Q) = \nu_t(f_jQ^j)$ for each $j$ with $f_j \ne 0$. Let $m$ be the least of these numbers, and fix $c \in \mathbb{M}$ with $\nu(c) = m$. For each $j$ with $f_j \ne 0$ the polynomial $(f_jQ^j)(\alpha + \omega Z)/c$ lies in $\mathcal{O}_{\mathbb{M}}[Z]$. Its residue is $0$ if $\mu(f_jQ^j) > m$. If $\mu(f_jQ^j) = m$, its residue is a reduction of $f_jQ^j$, and by part 1 it has the degree $jN_Q$. The residue of $f(\alpha + \omega Z)/c$ is the sum of these residues. The nonzero summands have the different degrees $jN_Q$, so the sum is not $0$. Its degree is $jN_Q$ for the largest $j$ with $\mu(f_jQ^j) = m$. So $\mu(f) = m$.

(3) For a constant $f$ the claim is clear. If $\delta_f \le \varepsilon$, no root of $f$ lies beyond $\varepsilon$. Lemma 9.15.2, part 3, gives $\nu_t(f) = \mu(f)$, and part 2 applies. $\square$

### Key polynomials of one degree

Remark 9.14.17, part 2, cites from [NS18] the statement that $I(Q)$ consists of powers of $p$ for a key polynomial $Q$. We prove it. The proof uses only the composition of Hasse derivatives and the theorem of Lucas on binomial coefficients modulo $p$.

**Lemma 9.15.5 ($I(Q)$ consists of powers of $p$).** Keep the local setting, and let $Q$ be a key polynomial. Then each element of $I(Q)$ is a power of $p$. In particular $N_Q = \max I(Q)$ is a power of $p$.

Status: standard. It is the argument of [NS18] that Nart [Nart] cites as Proposition 2.4. We have not checked the numbering in [NS18]. We give the proof. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $\varepsilon = \delta_Q$, and let $b \in I(Q)$. Write $b = p^es$ with $p \nmid s$, and suppose that $s > 1$. Put $h = Q^{[p^e]}$. The composition of Hasse derivatives gives
$$h^{[b - p^e]} = \binom{b}{p^e}Q^{[b]}.$$
The base $p$ digits of $b$ at the places $e, e + 1, \dots$ are those of $s$, and the digit of $b$ at the place $e$ is the residue of $s$ modulo $p$. By the theorem of Lucas, $\binom{b}{p^e} \equiv s \not\equiv 0 \pmod p$. Since $b \in I(Q)$, the value $\nu_t(Q^{[b]})$ is finite, so $Q^{[b]} \ne 0$ and $h^{[b - p^e]} \ne 0$. So $\deg h \ge b - p^e = p^e(s - 1) \ge 1$. Also $\deg h \le \deg Q - p^e < \deg Q$. Since $Q$ is a key polynomial, $\delta_h < \varepsilon$. Now ($*$) for $Q$ gives $\nu_t(h) \ge \nu_t(Q) - p^e\varepsilon$ and $\nu_t(Q^{[b]}) = \nu_t(Q) - b\varepsilon$. The binomial coefficient is a nonzero element of $\mathbb{F}_p$, so it has the value $0$, and $\nu_t(h^{[b - p^e]}) = \nu_t(Q) - b\varepsilon$. Lemma 9.14.14 for $h$ gives
$$\delta_h \ge \frac{\nu_t(h) - \nu_t(h^{[b - p^e]})}{b - p^e} \ge \frac{(\nu_t(Q) - p^e\varepsilon) - (\nu_t(Q) - b\varepsilon)}{b - p^e} = \varepsilon.$$
This is false. So $s = 1$, and $b = p^e$. The last claim follows from Lemma 9.14.14. $\square$

Now we compare two key polynomials of one degree $d$. Let $Q$ be a key polynomial, and let $\tilde Q$ be monic of the same degree with a closer root. The difference $h = \tilde Q - Q$ has a smaller degree, so its roots are far from $t$, and its Hasse derivatives at $t$ are small. So the reduction of $\tilde Q$ at $(t, \delta_Q)$ is the reduction of $Q$ shifted by a constant. The constant must kill the constant term, and the result is a precise count of the roots of $\tilde Q$ beyond $\delta_Q$.

**Lemma 9.15.6 (the plateau lemma).** Keep the local setting. Let $Q$ be a key polynomial of degree $d$, put $\varepsilon = \delta_Q$, and let $\tilde Q \in L[X]$ be monic of degree $d$ with $\delta_{\tilde Q} > \varepsilon$. We do not assume that $\tilde Q$ is a key polynomial, irreducible or separable, and we do not assume IMM.

1. $\tilde Q$ has exactly $\min I(Q)$ roots beyond $\varepsilon$, counted with multiplicity.
2. $\nu_t(\tilde Q - Q) = \nu_t(Q)$, the residue of $(\tilde Q - Q)(t)/Q(t)$ is $-1$, and $\nu_t(\tilde Q) > \nu_t(Q)$.
3. $N_{\tilde Q} \le \min I(Q) \le N_Q$.

Status: a result of this project. It was stated and proved in the round 10 research notes and checked by the referee report on them. It is the residual polynomial argument of the theory of key polynomials, and we expect that it is known, but we give no reference. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $h = \tilde Q - Q$. Since $\delta_{\tilde Q} \ne \delta_Q$, $h \ne 0$, and $\deg h < d$ because both polynomials are monic of degree $d$. Choose $\omega \in \mathbb{M}$ with $\nu(\omega) = \varepsilon$. For $P \in L[X]$ we have $P(t + \omega Z) = \sum_eP^{[e]}(t)\omega^eZ^e$. Put
$$F = \frac{Q(t + \omega Z)}{Q(t)}, \qquad H = \frac{h(t + \omega Z)}{Q(t)}, \qquad G = F + H = \frac{\tilde Q(t + \omega Z)}{Q(t)},$$
and $\gamma = \nu_t(h) - \nu_t(Q)$.

By ($*$), the coefficient of $Z^e$ in $F$ has the value $\nu_t(Q^{[e]}) + e\varepsilon - \nu_t(Q) \ge 0$, with equality if and only if $e = 0$ or $e \in I(Q)$. So $F \in \mathcal{O}_{\mathbb{M}}[Z]$, and its residue is
$$\bar F = 1 + \sum_{e \in I(Q)}c_ew^e, \qquad c_e \in k_{\mathbb{M}}^\times.$$
The constant coefficient of $H$ has the value $\gamma$. Let $e \ge 1$ with $h^{[e]} \ne 0$. Then $\deg h \ge 1$, and $\delta_h < \varepsilon$ because $Q$ is a key polynomial. By ($*$) for $h$, $\nu_t(h^{[e]}) \ge \nu_t(h) - e\delta_h > \nu_t(h) - e\varepsilon$. So the coefficient of $Z^e$ in $H$ has a value larger than $\gamma$.

We use Lemma 9.15.2 at the center $t$ with the radius $\varepsilon$. If $cG$ lies in $\mathcal{O}_{\mathbb{M}}[Z]$ with a nonzero residue for some $c \in \mathbb{M}^\times$, this residue is a reduction of $\tilde Q$ at $(t, \varepsilon)$. With $a = t$, part 2 of that lemma says: the multiplicity of $0$ as a root of the reduction is the number of roots of $\tilde Q$ beyond $\varepsilon$. Since $\delta_{\tilde Q} > \varepsilon$, this number is at least $1$.

Let $\gamma < 0$. Multiply $G$ by $Q(t)/h(t)$. The coefficients of $FQ(t)/h(t)$ have values at least $-\gamma > 0$. The polynomial $HQ(t)/h(t)$ has the constant coefficient $1$ and other coefficients of positive value. So the residue of $GQ(t)/h(t)$ is $1$, and $0$ is not a root. This is false.

Let $\gamma > 0$. Then all coefficients of $H$ have positive value, so $G \in \mathcal{O}_{\mathbb{M}}[Z]$ with the residue $\bar F$. Its constant term is $1$, and $0$ is not a root. This is false.

So $\gamma = 0$. Then $G \in \mathcal{O}_{\mathbb{M}}[Z]$, and $\bar G = \bar F + r$, where $r \ne 0$ is the residue of $h(t)/Q(t)$. The constant term of $\bar G$ is $1 + r$, and the other terms are those of $\bar F$. If $1 + r \ne 0$, then $\bar G$ is a reduction of $\tilde Q$ and $0$ is not a root. This is false. So $r = -1$, and
$$\bar G = \sum_{e \in I(Q)}c_ew^e \ne 0.$$
This is a reduction of $\tilde Q$, and $0$ is a root of the multiplicity $\min I(Q)$. This proves part 1. We have shown $\nu_t(h) = \nu_t(Q)$ and $r = -1$. The quotient $\tilde Q(t)/Q(t) = 1 + h(t)/Q(t)$ has the residue $0$, so $\nu_t(\tilde Q) > \nu_t(Q)$. This proves part 2. The closest roots of $\tilde Q$ lie beyond $\varepsilon$, so $N_{\tilde Q} \le \min I(Q) \le \max I(Q) = N_Q$ by part 1 and Lemma 9.14.14. $\square$

**Corollary 9.15.7 (plateaus).** Keep the local setting, and let IMM hold. Let $Q$ be a key polynomial of degree $d$.

1. There is a key polynomial $\tilde Q$ of degree $d$ with $\delta_{\tilde Q} > \delta_Q$. So the numbers $\delta_P$, over the key polynomials $P$ of degree $d$, have no largest element. They are at most $\Delta_L(d)$.
2. Let $Q_1, Q_2, \dots$ be key polynomials of degree $d$ with $\delta_{Q_1} < \delta_{Q_2} < \cdots$. Then the sequence $N_{Q_n}$ does not increase, and there are $r \ge 1$ and $n_0$ with $N_{Q_n} = r$ for all $n \ge n_0$. For $n \ge n_0$ we have $I(Q_n) = \{r\}$, $r$ is a power of $p$, and any two distinct closest roots $\beta, \beta'$ of $Q_n$ have $\nu(\beta - \beta') > \delta_{Q_n}$.

Status: a result of this project, from the round 10 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.14.16, part 1, $Q$ is irreducible. Let $\alpha$ be a closest root of $Q$. Then $[L(\alpha) : L] = d$. Lemma 9.15.3 gives $b \in L^{ac}$ with $[L(b) : L] \le d$ and $\nu(t - b) > \delta_Q$. Let $\tilde Q$ be the minimal polynomial of $b$ over $L$. Then $\delta_{\tilde Q} \ge \nu(t - b) > \delta_Q$. Each $f$ with $1 \le \deg f < d$ has $\delta_f < \delta_Q$, so $\deg\tilde Q \ge d$, and $\deg\tilde Q = d$. Each such $f$ has $\delta_f < \delta_Q < \delta_{\tilde Q}$, so $\tilde Q$ is a key polynomial. The bound is Lemma 9.15.1, part 4.

(2) Lemma 9.15.6, part 3, applied to $Q_n$ and $Q_{n+1}$, gives $N_{Q_{n+1}} \le \min I(Q_n) \le N_{Q_n}$. A nonincreasing sequence of positive integers is constant from some $n_0$ on. For $n \ge n_0$ we get $\min I(Q_n) = N_{Q_n} = \max I(Q_n) = r$, so $I(Q_n) = \{r\}$. By Lemma 9.15.5, $r = p^j$ for some $j \ge 0$. Fix $n \ge n_0$, put $\varepsilon = \delta_{Q_n}$, and let $F$ be as in the proof of Lemma 9.15.6. Then $\bar F = 1 + cw^r$ with $c \in k_{\mathbb{M}}^\times$. Since $k_{\mathbb{M}}$ is algebraically closed, it has an $r$-th root $c^{1/r}$ of $c$, and $\bar F = (1 + c^{1/r}w)^r$ because $r$ is a power of the characteristic. The polynomial $\bar F$ is a reduction of $Q_n$ at $(t, \varepsilon)$. By Lemma 9.15.2, part 2, the residue of $(\beta - t)/\omega$ is $-c^{-1/r}$ for each closest root $\beta$. For two closest roots $\beta, \beta'$ the residue of $(\beta - \beta')/\omega$ is $0$, so $\nu(\beta - \beta') > \varepsilon$. $\square$

So the closest roots of the key polynomials of one degree settle into one class of radius larger than the depth. The next example shows the first step of this process for the model case of Section 9.14.

**Example 9.15.8 (case 2 of Example 9.14.7, continued).** Keep the local setting. Take case 2 of Example 9.14.7: $a, b \in L$, $g = X - a - bX^p$, $\varepsilon = t - a - bt^p$, $\mu = \nu(\varepsilon)$ and $\nu(b) = -(p - 1)\mu$. Put $Q = -b^{-1}g$.

1. $Q$ is monic of degree $p$, $\delta_Q = \sigma(Q) = \mu$ and $I(Q) = \{1, p\}$. If $\mu > \Delta_L(p - 1)$, then $Q$ is a key polynomial.
2. Let $\mu > \Delta_L(p - 1)$, and let IMM hold. By Corollary 9.15.7, part 1, there is a key polynomial $\tilde Q$ of degree $p$ with $\delta_{\tilde Q} > \mu$. Then $w - vw^p$ is a reduction of $\tilde Q$ at $(t, \mu)$, with $v = \overline{b\varepsilon^{p-1}} \ne 0$. The polynomial $\tilde Q$ has exactly one root $\beta$ beyond $\mu$. Its other $p - 1$ roots $\beta'$ have $\nu(t - \beta') = \mu$ and $\nu(\beta - \beta') = \mu$. So $I(\tilde Q) = \{1\}$, $\beta$ is separable over $L$, and $\nu(t - \beta) > \kappa_L(\beta)$.

Status: a direct computation, with the cited input of Lemma 9.15.6 and Corollary 9.15.7.

This statement is not in Lean.

*Proof.* (1) The polynomial $g$ has the leading coefficient $-b$, so $Q$ is monic of degree $p$. It has the same roots as $g$, so $\delta_Q = \delta_g = \mu$, and $I(Q) = I(g) = \{1, p\}$ by Example 9.14.7, part 2. Then $\sigma(Q) = \delta_Q = \mu$ by Lemma 9.15.1, part 1. Each $f$ with $1 \le \deg f < p$ has $\delta_f \le \Delta_L(p - 1) < \mu$ (Lemma 9.15.1, part 4). So $Q$ is a key polynomial.

(2) Take $\omega = \varepsilon$ in the proof of Lemma 9.15.6. Then $F = g(t + \varepsilon Z)/g(t) = 1 + Z - b\varepsilon^{p-1}Z^p$, as in Example 9.14.7, so $\bar F = 1 + w - vw^p$. Lemma 9.15.6 gives the reduction $\bar G = w - vw^p$ of $\tilde Q$ at $(t, \mu)$. Its degree is $p$, so all $p$ roots of $\tilde Q$ have $\nu(t - \beta) \ge \mu$ (Lemma 9.15.2, parts 2 and 3). The root $0$ of $\bar G$ is simple, so exactly one root $\beta$ lies beyond $\mu$. The other roots of $\bar G$ are the solutions of $w^{p-1} = 1/v$. They are $p - 1$ distinct nonzero elements of $k_{\mathbb{M}}$. So the other roots $\beta'$ of $\tilde Q$ have $\nu(t - \beta') = \mu$, with pairwise distinct residues of $(\beta' - t)/\varepsilon$, all different from the residue $0$ of $(\beta - t)/\varepsilon$. So $\nu(\beta - \beta') = \mu$. Then $\delta_{\tilde Q} = \nu(t - \beta)$ and $N_{\tilde Q} = 1$, so $I(\tilde Q) = \{1\}$. Theorem 9.14.16, part 1, gives the rest. $\square$

So the closest cluster of $g$ is not stable. One step deeper in the same degree, it splits, and a Krasner approximant appears. The example is the general case. A key polynomial with $1 \in I(Q)$ always gives a Krasner approximant one step deeper.

**Corollary 9.15.9 (Krasner approximants from $1 \in I(Q)$).** Keep the local setting, and let IMM hold.

1. Let $Q$ be a key polynomial with $1 \in I(Q)$. Then there is a key polynomial $\tilde Q$ with $\deg\tilde Q = \deg Q$, $\delta_{\tilde Q} > \delta_Q$ and $I(\tilde Q) = \{1\}$. Its unique closest root $\beta$ is separable over $L$, and $\nu(t - \beta) > \kappa_L(\beta)$ and $\nu(t - \beta) > \delta_Q$.
2. The following are equivalent: (a) $t$ is Krasner approximable over $L$; (b) for each real $B$ there is a key polynomial $Q$ with $\delta_Q > B$ and $I(Q) = \{1\}$; (c) for each real $B$ there is a key polynomial $Q$ with $\delta_Q > B$ and $1 \in I(Q)$.

Status: a result of this project, from the round 10 research notes, checked by the referee report on them. The equivalence of (a) and (b) is Theorem 9.14.16, part 2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Corollary 9.15.7, part 1, gives a key polynomial $\tilde Q$ of the same degree with $\delta_{\tilde Q} > \delta_Q$. By Lemma 9.15.6, part 1, $\tilde Q$ has exactly $\min I(Q) = 1$ root beyond $\delta_Q$. Its closest roots lie beyond $\delta_Q$, so $N_{\tilde Q} = 1$. The set $I(\tilde Q)$ is not empty and lies in $\{1, \dots, N_{\tilde Q}\}$ (Lemma 9.14.14), so $I(\tilde Q) = \{1\}$. Theorem 9.14.16, part 1, gives the claims on $\beta$.

(2) Theorem 9.14.16, part 2, gives the equivalence of (a) and (b). Clearly (b) implies (c). Part 1 shows that (c) implies (b). $\square$

**Corollary 9.15.10 (no Artin-Schreier equality tower).** Keep the local setting, and let $t$ be not Krasner approximable with the bound $B$.

1. Each key polynomial $Q$ with $\delta_Q > B$ has $N_Q = \max I(Q) = p^j$ with $j \ge 1$.
2. Let IMM hold. Then each key polynomial $Q$ with $\delta_Q > B$ has $1 \notin I(Q)$, $\min I(Q) \ge p$ and $\sigma(Q) < \delta_Q$. In Corollary 9.15.7, part 2, with $\delta_{Q_1} > B$, the number $r$ is $p^j$ with $j \ge 1$.
3. Let IMM hold. Then there is no sequence of key polynomials $Q_n$ with $\delta_{Q_n} \to \infty$ and $1 \in I(Q_n)$ for each $n$. In particular there is none with $I(Q_n) = \{1, p\}$ for each $n$.

Status: a result of this project. Part 1 is the sharpening of Theorem 9.14.16, part 3, that Remark 9.14.17, part 3, states under a condition. The condition is Lemma 9.15.5. Parts 2 and 3 are from the round 10 research notes, checked by the referee report on them. The referee report notes that part 3 refutes step 3 of the strategy after Question 9.14.19. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Theorem 9.14.16, part 3, gives $p \mid \max I(Q)$, and Lemma 9.15.5 shows that $\max I(Q)$ is a power of $p$.

(2) Let $1 \in I(Q)$. Corollary 9.15.9, part 1, gives a separable $\beta$ with $\nu(t - \beta) > \delta_Q > B$ and $\kappa_L(\beta) < \nu(t - \beta)$. This contradicts the bound. So $1 \notin I(Q)$. By Lemma 9.15.5 the elements of $I(Q)$ are powers of $p$, so $\min I(Q) \ge p$. Lemma 9.15.1, part 1, gives $\sigma(Q) < \delta_Q$. The number $r$ is $N_{Q_n}$ for large $n$, and part 1 applies to $Q_n$.

(3) This follows from part 2. $\square$

**Remark 9.15.11 (Section 9.14 revisited).** We compare these results with Section 9.14. No statement of Section 9.14 is false, and we do not change that section.

1. Theorem 9.14.16 and Remark 9.14.17, part 1, stay true. In case 2 of Example 9.14.7 no root of $g$ is a Krasner approximant when $\mu > \lambda_L$. Example 9.15.8 shows that, under IMM, a deeper key polynomial of the same degree has a Krasner approximant as a root.
2. The result that Remark 9.14.17, part 2, cites from [NS18] is Lemma 9.15.5. So the sharpening in Remark 9.14.17, part 3, holds with no condition. It is Corollary 9.15.10, part 1.
3. We still do not know whether the $g_R$ of Lemma 9.14.1, or their irreducible factors, are key polynomials.
4. Step 2 of the strategy after Question 9.14.19 is Proposition 9.15.12 below. The step also states an expected result, with $\max I(Q) \ge p$ and the model case $I = \{1, p\}$. We replace it by Corollary 9.15.13, part 4, which is proved. Under IMM the model case $I = \{1, p\}$ cannot occur at large depth on (O1-W), by Corollary 9.15.10, part 2.
5. Step 3 asks for key polynomials $Q_n$ with $I(Q_n) = \{1, p\}$ and $\delta_{Q_n} \to \infty$, with $L(t)/L$ immediate and $t$ not Krasner approximable. Corollary 9.15.10, part 3, shows that no such sequence exists. So step 3 fails as stated.
6. Step 4 aims at the reduction of the discontinuous part of (O) to FIN at $k(x, t_2)$. Corollary 9.15.18 gives this reduction at $\delta(F) = 1$, with no answer to Question 9.14.19. At $\delta(F) = 2$ the reduction is open (Section 9.104). Question 9.14.19 stays open.

Status: a remark.

This statement is not in Lean.

### Discontinuity through key polynomials

By Proposition 9.13.7, $\partial_1$ is bounded with the constant $C$ if and only if $\nu(f(t_1)) - \nu(f'(t_1)) \le C$ for each monic, separable and irreducible $f$ over $L_{t_2}$. There are many such $f$. The next proposition shows that the key polynomials suffice. The proof expands $f$ in powers of a key polynomial and uses Lemma 9.15.4.

**Proposition 9.15.12 (discontinuity through key polynomials).** Keep the local setting, and put
$$s_L = \sup\{\sigma(Q) : Q \text{ is a key polynomial of } t \text{ over } L\}.$$
Then $\lambda_L \le s_L \le \infty$. For each real number $C$, $D$ is bounded with the constant $C$ if and only if $s_L \le C$. So $D$ is bounded if and only if $s_L < \infty$, and then $s_L$ is the least constant. We do not assume IMM.

Status: a result of this project. It is step 2 of the strategy after Question 9.14.19. It was proved in the round 10 research notes, and the referee report on them checked the proof. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.15.1, part 2, $\sigma(X - a) = \nu(t - a)$ for each $a \in L$, so $s_L \ge \lambda_L$. Let $D$ be bounded with the constant $C$. For $f \in L[X]$ we have $f'(t) = D(f(t))$, so $\nu_t(f') \ge \nu_t(f) - C$ and $\sigma(f) \le C$. So $s_L \le C$. For the converse we prove a claim.

*Claim.* Let $n \ge 0$, and let $C$ be a real number with $\sigma(Q) \le C$ for each key polynomial $Q$ of degree at most $n$. Then each $f \ne 0$ in $L[X]$ of degree at most $n$ has $\nu_t(f') \ge \nu_t(f) - C$.

We use induction on $\deg f$. If $\deg f = 0$, then $f' = 0$. Let $\deg f \ge 1$. By Lemma 9.15.1, part 3, with $\gamma = \delta_f$, there is a key polynomial $Q$ with $\delta_Q \ge \delta_f$ and $\deg Q \le \deg f \le n$. Expand $f = \sum_jf_jQ^j$ with $\deg f_j < \deg Q$. Lemma 9.15.4, part 3, gives $\nu_t(f) = \min_j\nu_t(f_jQ^j)$. Now
$$f' = \sum_jf_j'Q^j + \sum_{j \ge 1}jf_jQ^{j-1}Q'.$$
Each $f_j \ne 0$ has a degree less than $\deg f$, so the induction hypothesis gives $\nu_t(f_j') \ge \nu_t(f_j) - C$. So $\nu_t(f_j'Q^j) \ge \nu_t(f_jQ^j) - C \ge \nu_t(f) - C$. If $Q' \ne 0$, then $\nu_t(Q') = \nu_t(Q) - \sigma(Q) \ge \nu_t(Q) - C$, so $\nu_t(jf_jQ^{j-1}Q') \ge \nu_t(f_jQ^j) - C \ge \nu_t(f) - C$. If $Q' = 0$, these terms are $0$. So $\nu_t(f') \ge \nu_t(f) - C$. This proves the claim.

Now let $s_L \le C$. Then the claim holds for each $n$. Let $y \in L(t)^\times$, and write $y = f(t)/g(t)$ with $f, g \in L[X]$ not $0$. Then
$$\frac{Dy}{y} = \frac{f'(t)}{f(t)} - \frac{g'(t)}{g(t)},$$
and both terms have values at least $-C$. So $\nu(Dy) \ge \nu(y) - C$. If $s_L < \infty$, then $D$ is bounded with the constant $s_L$. It is not bounded with a constant $C < s_L$, by the first part of the proof. $\square$

**Corollary 9.15.13 (discontinuity and the shape of key polynomials).** Keep the local setting.

1. $D$ is not bounded if and only if $\sigma(Q)$ is not bounded above over the key polynomials $Q$ of $t$ over $L$.
2. If $t$ is Krasner approximable over $L$, then $D$ is not bounded.
3. In the T5 setting, $\partial_1$ is bounded with the constant $C$ if and only if $\sigma(Q) \le C$ for each key polynomial $Q$ of $t_1$ over $L_{t_2}$.
4. Let $F$ lie in (O1). Then $F$ lies in (O1-W, disc) if and only if two conditions hold: there is a real number $B$ such that each key polynomial $Q$ of $t_1$ over $L_{t_2}$ with $\delta_Q > B$ has $1 \notin I(Q)$; and $\sigma(Q)$ is not bounded above over these key polynomials.

Status: a result of this project. Part 2 is a local form of Proposition 9.11.14, part 1. Part 4 replaces the expected result in step 2 of the strategy after Question 9.14.19. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.15.12.

(2) By Theorem 9.14.16, part 2, for each $B$ there is a key polynomial $Q$ with $\delta_Q > B$ and $I(Q) = \{1\}$. Lemma 9.15.1, part 1, gives $\sigma(Q) = \delta_Q > B$. So $s_L = \infty$.

(3) This is Proposition 9.13.7 together with Proposition 9.15.12.

(4) By Corollary 9.13.11, part 2, $t_1$ is transcendental over $L = L_{t_2}$, so we are in the T5 setting, and IMM holds. Let $F$ lie in (O1-W, disc). Then $t_1$ is not Krasner approximable with the bound $B$ of the T5 setting, and Corollary 9.15.10, part 2, gives $1 \notin I(Q)$ for each key polynomial $Q$ with $\delta_Q > B$. The derivation $\partial_1$ is not continuous, so it is not bounded (Lemma 9.11.2, part 1), and part 3 shows that $\sigma(Q)$ is not bounded above. Conversely, let the two conditions hold. By part 3, $\partial_1$ is not bounded, so it is not continuous. If $t_1$ were Krasner approximable over $L$, Corollary 9.15.9, part 2, would give a key polynomial $Q$ with $\delta_Q > B$ and $1 \in I(Q)$. So $t_1$ is not Krasner approximable, $F$ lies in (O1-W), and $F$ lies in (O1-W, disc). $\square$

Proposition 9.15.12 says that discontinuity is the growth of $\sigma(Q)$. The next proposition shows how $\sigma$ can grow. Inside one degree, a key polynomial whose $\sigma$ beats all smaller degrees keeps the value of its derivative at $t$, and its $\sigma$ grows with the depth. Across degrees, $\sigma$ is bounded by $\Delta_L(d)$. So unbounded $\sigma$ needs key polynomials of unbounded degree.

**Proposition 9.15.14 ($\sigma$ along one degree).** Keep the local setting, let $d \ge 2$, and put
$$s_{<d} = \sup\{\sigma(Q) : Q \text{ is a key polynomial with } \deg Q < d\}.$$

1. $\lambda_L \le s_{<d} \le \Delta_L(d - 1)$. Each $g \ne 0$ in $L[X]$ of degree less than $d$ has $\nu_t(g') \ge \nu_t(g) - s_{<d}$.
2. Let $Q$ be a key polynomial of degree $d$ with $\sigma(Q) > s_{<d}$, and let $\tilde Q \in L[X]$ be monic of degree $d$ with $\delta_{\tilde Q} > \delta_Q$. Then $\nu_t(\tilde Q') = \nu_t(Q')$ and $\sigma(\tilde Q) > \sigma(Q)$.
3. Let IMM hold. Then all key polynomials $Q$ of degree $d$ with $\sigma(Q) > s_{<d}$ have the same value $\nu_t(Q')$.
4. Each key polynomial $Q$ of degree $d$ has $\sigma(Q) \le \delta_Q \le \Delta_L(d)$. So if $\sigma(Q)$ is not bounded above over the key polynomials $Q$, then their degrees are not bounded.

Status: a result of this project. Parts 1, 2 and 4 are from the round 10 research notes, and the referee report on them checked them. The proof of part 4 here is shorter than the proof in the notes. Part 3 is new in this section. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Since $d \ge 2$, the key polynomials $X - a$ with $a \in L$ count, and Lemma 9.15.1, part 2, gives $s_{<d} \ge \lambda_L$. A key polynomial $Q$ of degree $e < d$ has $\sigma(Q) \le \delta_Q \le \Delta_L(e) \le \Delta_L(d - 1)$ by Lemma 9.15.1, parts 1 and 4. So $s_{<d}$ is a real number. The last claim is the claim in the proof of Proposition 9.15.12 with $n = d - 1$ and $C = s_{<d}$.

(2) Put $h = \tilde Q - Q$. Then $\deg h < d$. Lemma 9.15.6, part 2, gives $\nu_t(h) = \nu_t(Q)$ and $\nu_t(\tilde Q) > \nu_t(Q)$. Since $\sigma(Q) > s_{<d} > -\infty$, we have $Q' \ne 0$. By part 1,
$$\nu_t(h') \ge \nu_t(h) - s_{<d} = \nu_t(Q) - s_{<d} > \nu_t(Q) - \sigma(Q) = \nu_t(Q').$$
So $\tilde Q' = Q' + h'$ has $\nu_t(\tilde Q') = \nu_t(Q')$. Then $\sigma(\tilde Q) = \nu_t(\tilde Q) - \nu_t(Q') > \nu_t(Q) - \nu_t(Q') = \sigma(Q)$.

(3) Let $Q_1, Q_2$ be two such key polynomials. Corollary 9.15.7, part 1, applied to the one with the larger $\delta$, gives a key polynomial $Q_3$ of degree $d$ with $\delta_{Q_3} > \max(\delta_{Q_1}, \delta_{Q_2})$. Part 2, applied to $Q_1$ and $Q_3$ and to $Q_2$ and $Q_3$, gives $\nu_t(Q_1') = \nu_t(Q_3') = \nu_t(Q_2')$.

(4) The first claim is Lemma 9.15.1, parts 1 and 4. If all key polynomials have degree at most $e$, then all have $\sigma(Q) \le \Delta_L(e) < \infty$. $\square$

**Remark 9.15.15 (record degrees).** For $d \ge 1$ let $s(d)$ be the supremum of $\sigma(Q)$ over the key polynomials $Q$ of degree $d$, with $s(d) = -\infty$ if there are none. Then $s(d) \le \Delta_L(d) < \infty$ by Proposition 9.15.14, part 4, and $s(1) = \lambda_L$. Put $s_{<1} = -\infty$. Then $s_{<d} = \max_{e < d}s(e)$. Call $d$ a *record degree* if $s(d) > s_{<d}$. The degree $1$ is a record degree. If $d$ is not a record degree, then $s_{<d+1} = s_{<d}$. So $s_{<d} = s(d')$ for the largest record degree $d' < d$.

1. Let $D$ be not bounded. Then $s_L = \sup_ds(d) = \infty$ by Proposition 9.15.12. Since each $s(d)$ is finite, there are infinitely many record degrees $d_1 < d_2 < \cdots$. Along them $s(d_1) < s(d_2) < \cdots$, and $s(d_i) \to \infty$.
2. We make no claim on $s(d)$ for a degree $d$ that is not a record degree. In particular we do not claim that $s(d) \to \infty$ over all degrees.
3. At a record degree $d$, the key polynomials with $\sigma(Q) > s_{<d}$ gain $\sigma$ with the depth (Proposition 9.15.14, part 2). On (O1-W, disc) this happens with $1 \notin I(Q)$ beyond the bound, so with $\sigma(Q) < \delta_Q$ (Corollary 9.15.10, part 2).

Status: a remark. Part 2 corrects a reading in the round 10 research notes, as the referee report on them asks.

This statement is not in Lean.

On (O1-W, disc) the growth of $\sigma$ must happen with $1 \notin I(Q)$. The next example shows one stage of this kind in degree $p$. Here $\sigma(Q)$ is positive and smaller than $\delta_Q$, and no root of $Q$ is a Krasner approximant.

**Example 9.15.16 (a stage of degree $p$).** Keep the local setting. Let $b, c \in L$ with $b \ne 0$, put $Q = X^p - bX - c$, and put $\varepsilon = \nu_t(Q)/p$. Assume that $(p - 1)\varepsilon < \nu(b) < p\varepsilon$.

1. $\varepsilon > 0$, $Q' = -b$, and $Q$ is separable.
2. $\delta_Q = \varepsilon$, $I(Q) = \{p\}$, $N_Q = p$, and $\sigma(Q) = p\varepsilon - \nu(b)$. So $0 < \sigma(Q) < \delta_Q$.
3. Any two distinct roots $\beta, \beta'$ of $Q$ have $\nu(\beta - \beta') > \varepsilon$. Each root $\beta \notin L$ has $\kappa_L(\beta) > \varepsilon = \nu(t - \beta)$. If $\varepsilon > \lambda_L$, then no root of $Q$ lies in $L$, and no root of $Q$ is a Krasner approximant of $t$.

We do not claim that $Q$ is a key polynomial. We do not claim that such $b$ and $c$ exist for a given $t$.

Status: a direct computation.

This statement is not in Lean.

*Proof.* (1) From $(p - 1)\varepsilon < p\varepsilon$ we get $\varepsilon > 0$. In characteristic $p$, $Q' = pX^{p-1} - b = -b$. This is a nonzero constant, so $Q$ and $Q'$ have no common root, and $Q$ is separable.

(2) We have $(t + Z)^p = t^p + Z^p$, so $Q(t + Z) = Q(t) - bZ + Z^p$. So $Q^{[1]} = -b$, $Q^{[p]} = 1$, and $Q^{[e]} = 0$ for the other $e \ge 1$. Lemma 9.14.14 gives $\delta_Q = \max(p\varepsilon - \nu(b), p\varepsilon/p)$. Since $\nu(b) > (p - 1)\varepsilon$, we have $p\varepsilon - \nu(b) < \varepsilon$. So $\delta_Q = \varepsilon$, $I(Q) = \{p\}$ and $N_Q = p$. Also $\sigma(Q) = \nu_t(Q) - \nu(b) = p\varepsilon - \nu(b)$, which lies strictly between $0$ and $\varepsilon$.

(3) Choose $\omega \in \mathbb{M}$ with $\nu(\omega) = \varepsilon$. Then
$$\frac{Q(t + \omega Z)}{Q(t)} = 1 - \frac{b\omega}{Q(t)}Z + \frac{\omega^p}{Q(t)}Z^p.$$
The coefficient of $Z$ has the value $\nu(b) + \varepsilon - p\varepsilon > 0$, and the coefficient of $Z^p$ has the value $0$. So the residue is $1 + uw^p = (1 + u^{1/p}w)^p$ with $u \ne 0$. It is a reduction of $Q$ at $(t, \varepsilon)$ of degree $p$. By Lemma 9.15.2, parts 2 and 3, all $p$ roots $\beta$ of $Q$ have $\nu(t - \beta) \ge \varepsilon$, so $\nu(t - \beta) = \varepsilon$, and the residues of the $(\beta - t)/\omega$ are all $-u^{-1/p}$. So $\nu(\beta - \beta') > \varepsilon$ for two distinct roots. Let $\beta \notin L$ be a root. It is separable over $L$, so it has a conjugate $\beta' \ne \beta$ over $L$, and $\beta'$ is a root of $Q$. So $\kappa_L(\beta) \ge \nu(\beta - \beta') > \varepsilon = \nu(t - \beta)$. If $\varepsilon > \lambda_L$, a root $\beta \in L$ would have $\nu(t - \beta) = \varepsilon > \lambda_L$, which is false. A Krasner approximant $\beta$ needs $\nu(t - \beta) > \kappa_L(\beta)$. $\square$

The example has $I(Q) = \{p\}$, so it is the shape of Corollary 9.15.7, part 2, with $r = p$. All roots form one class of a radius larger than the depth. This is the shape that Theorem 9.14.16, part 3, and Corollary 9.15.10 allow on (O1-W).

### Separable density and the reduction to FIN

Proposition 9.11.14 shows that Krasner approximability makes the separable algebraic elements dense in $\hat F$, and that this density together with FIN gives M($F$). The class (O1-W, disc) has no Krasner approximants, so that argument does not apply there. We now compare discontinuity with the density. The bridge is the Kähler seminorm of the module of differentials. Discontinuity of $D$ means that $dt$ has the seminorm $0$. A lemma of Kedlaya and Temkin would then give the density. Section 9.104 shows that this step fails in general (see the Correction after Theorem 9.15.17).

*The Kähler seminorm.* Let $N/L$ be an extension of complete subfields of $\mathbb{M}$, and write $|y| = e^{-\nu(y)}$. A *seminorm of $N$-modules* on an $N$-module $\Omega$ is a map $\|\cdot\| : \Omega \to [0, \infty)$ with $\|c\omega\| = |c|\,\|\omega\|$ and $\|\omega + \omega'\| \le \max(\|\omega\|, \|\omega'\|)$. The *Kähler seminorm* of the module $\Omega_{N/L}$ of Kähler differentials [KT18, Definition 2.3] is the largest seminorm of $N$-modules on $\Omega_{N/L}$ with $\|dy\| \le |y|$ for each $y \in N$. It has an explicit form:
$$\|\omega\| = \inf\Big\{\max_i|a_i|\,|y_i| : \omega = \sum_ia_i\,dy_i,\ a_i, y_i \in N\Big\}.$$
Indeed, the right side is a seminorm of $N$-modules, and it has $\|dy\| \le |y|$ by the representation $dy = 1\cdot dy$. Each seminorm $q$ of $N$-modules with $q(dy) \le |y|$ has $q(\sum_ia_i\,dy_i) \le \max_i|a_i|q(dy_i) \le \max_i|a_i|\,|y_i|$, so $q \le \|\cdot\|$. Let $\hat\Omega_{N/L}$ be the completion of the quotient of $\Omega_{N/L}$ by the elements of seminorm $0$, and let $\hat dy$ be the image of $dy$. So $\hat dy = 0$ if and only if $\|dy\| = 0$.

Kedlaya and Temkin prove the following [KT18, Lemma 2.4]. Let $N/L$ be primitive, that is, let $L(t)$ be dense in $N$ for some $t \in N$. (a) The module $\hat\Omega_{N/L}$ is generated over $N$ by $\hat dt$. (b) $\hat\Omega_{N/L} = 0$ if and only if the separable closure of $L$ in $N$ is dense in $N$. We have read the statement in the arXiv text of [KT18], and the quote is correct. We have not checked its proof. Section 9.104 refutes the forward direction of (b) in characteristic $p$. Take $N = \hat F_\pi$, the field of Setting 9.80.11 with $q_n = p$, the base $L' = L_{t_1}$ and $t = t_2$. Then $L'(t_2)$ is dense in $N$ and $\hat\Omega_{N/L'} = 0$, but the separable closure of $L'$ in $N$ is $L'$, which is not dense in $N$. The reverse direction of (b) is elementary and stays true. We still use part (a).

**Theorem 9.15.17 (separable density).** Keep the local setting. Let $N$ be the closure of $L(t)$ in $\mathbb{M}$, and let $S$ be the set of elements of $N$ that are separable algebraic over $L$. Let $\|\cdot\|$ be the Kähler seminorm of $\Omega_{N/L}$.

1. If $S$ is dense in $N$, then $D$ is not bounded.
2. For each real number $C$, $D$ is bounded with the constant $C$ if and only if $\|dt\| \ge e^{-C}$. So $\|dt\| = e^{-s_L}$, with $s_L$ as in Proposition 9.15.12 and $e^{-\infty} = 0$.
3. If $D$ is not bounded, then $S$ is dense in $N$.
4. $D$ is not bounded if and only if $S$ is dense in $N$. If $S$ is dense in $N$, then $[S : L] = \infty$.
5. In the T5 setting, $N = \hat F$ and $S = S_L$. So $\partial_1$ is not continuous if and only if $S_L$ is dense in $\hat F$. If $S_L$ is dense in $\hat F$, then $[S_L : L] = \infty$.

Status: parts 1 and 2 and the second claims of parts 4 and 5 are results of this project with elementary proofs. Part 3, the first claim of part 4 and the first claim of part 5 are false (see the Correction below). They were stated relative to [KT18, Lemma 2.4], in the direction "not bounded implies dense", and Section 9.104 refutes that direction. The round 10 research notes used [KT18, Lemma 2.4] only through the summary in [Te, 4.1.5]. The referee report on them read [KT18] and proposed the link of part 2. Here part 2 is proved directly from the explicit form of the seminorm, and only parts (a) and (b) of [KT18, Lemma 2.4] are cited. The proof in this section has not had an outside reading.

*Correction.* Part 3, the first claim of part 4 and the first claim of part 5 are false. The counterexample is the field $F_\pi$ of Setting 9.80.11 with $q_n = p$, in the order $(t_2, t_1)$ (Section 9.104). Take the base $L' = L_{t_1}$, the closure of $K_0(t_1)$, and $t = t_2$. Then $L'(t_2)$ is dense in $N = \hat F_\pi$, and $d/dt_2$ is not bounded. But $S_{L'} = L'$, so the separable closure of $L'$ in $N$ is not dense in $N$. The step that fails is the last step of the proof of part 3. It uses the forward direction of [KT18, Lemma 2.4(b)], and Section 9.104 refutes that direction in characteristic $p$. The other steps of that proof are elementary and correct. Parts 1 and 2 and the second claims of parts 4 and 5 stay true. The correct form of part 4 is: if $S$ is dense in $N$, then $D$ is not bounded and $[S : L] = \infty$. The correct form of part 5 is: if $S_L$ is dense in $\hat F$, then $\partial_1$ is not continuous and $[S_L : L] = \infty$. The converse of part 5 holds when $\delta(F) = 1$: if $\partial_1$ is not continuous, then $S_L$ is dense in $\hat F$ (Corollary 9.103.11). It can fail when $\delta(F) = 2$, since $\delta(F_\pi) = 2$.

This statement is not in Lean.

*Proof.* The separable algebraic elements of $\mathbb{M}$ over $L$ form a field, so $S$ is a subfield of $N$, and $L \subseteq S$.

(1) Let $D$ be bounded with the constant $C$. The proof of Lemma 9.11.2, part 2, uses only that the derivation is bounded, and it applies to $L(t)$. So $D$ extends to a continuous derivation $\hat D$ of $N$, bounded with the constant $C$, with $\hat D(t) = 1$ and $\hat D(L) = 0$. Let $a \in S$, and let $h$ be its minimal polynomial over $L$. Since $\hat D$ vanishes on the coefficients of $h$, we get $0 = \hat D(h(a)) = h'(a)\hat D(a)$. Since $a$ is separable, $h'(a) \ne 0$, so $\hat D(a) = 0$. So $\hat D$ vanishes on $S$. It is continuous and $S$ is dense, so $\hat D = 0$ on $N$. This contradicts $\hat D(t) = 1$.

(2) Let $D$ be bounded with the constant $C$, and let $\hat D$ be as in the proof of part 1. It is an $L$-derivation of $N$, so there is an $N$-linear map $\varphi : \Omega_{N/L} \to N$ with $\varphi(dy) = \hat D(y)$ for each $y \in N$. Put $q(\omega) = e^{-C}|\varphi(\omega)|$. This is a seminorm of $N$-modules, and $q(dy) = e^{-C}|\hat D(y)| \le |y|$, because $\nu(\hat D(y)) \ge \nu(y) - C$. So $q \le \|\cdot\|$, and $\|dt\| \ge q(dt) = e^{-C}$.

Conversely, let $\|dt\| \ge e^{-C}$. For $y \in L(t)$ we have $dy = D(y)\,dt$ in $\Omega_{N/L}$, because this holds in $\Omega_{L(t)/L} = L(t)\,dt$. So $|D(y)|\,\|dt\| = \|dy\| \le |y|$, and $|D(y)| \le e^C|y|$. That is, $\nu(Dy) \ge \nu(y) - C$.

By Proposition 9.15.12, $D$ is bounded with the constant $C$ if and only if $s_L \le C$. So for each real $C$ we have $\|dt\| \ge e^{-C}$ if and only if $C \ge s_L$. If $s_L < \infty$, this gives $\|dt\| = e^{-s_L}$. If $s_L = \infty$, it gives $\|dt\| < e^{-C}$ for each $C$, so $\|dt\| = 0$.

(3) Let $D$ be not bounded. By part 2, $\|dt\| = 0$, so $\hat dt = 0$. The field $L(t)$ is dense in $N$, so $N/L$ is primitive. By [KT18, Lemma 2.4(a)], $\hat\Omega_{N/L}$ is generated by $\hat dt = 0$, so $\hat\Omega_{N/L} = 0$. By [KT18, Lemma 2.4(b)], the separable closure $S$ of $L$ in $N$ is dense in $N$. This last step uses the forward direction of [KT18, Lemma 2.4(b)], and it is not valid: Section 9.104 refutes that direction in characteristic $p$ (see the Correction above). So this proof of part 3 fails, and part 3 is false.

(4) Parts 1 and 3 would give the equivalence, but part 3 is false. Let $S$ be dense in $N$, and suppose that $[S : L] < \infty$. A finite dimensional vector space over the complete field $L$ is complete [Kuh-book], so $S$ is complete and closed in $N$. Since $S$ is dense, $S = N$. Then $t \in S$ is algebraic over $L$. This is false.

(5) In the T5 setting, $L = L_{t_2} \subseteq \hat F$ and $F \subseteq L(t_1) \subseteq \hat F$, so the closure of $L(t_1)$ is $\hat F$. So $N = \hat F$, and $S$ is the field $S_L$ of the text before Lemma 9.11.13. By Proposition 9.13.7 and Lemma 9.11.2, part 1, $\partial_1$ is continuous if and only if $D$ is bounded. Parts 1, 3 and 4 give the claims. The first claim uses part 3, so only its direction from density to discontinuity stands. $\square$

On the discontinuous part of (O) we have $F \subseteq \operatorname{cl}(t_2)$ (Corollary 9.13.11, part 1), so $\hat F$ lies in the closure of the algebraic closure of $L$. In the language of [KT18] the extension $\hat F/L$ is then of type 1. This case, in characteristic $p$, is the one that $F_\pi$ refutes. In the order $(t_2, t_1)$ we have $t_2 \in P(L')$, the closure of $L'^{1/p^\infty}$, so $\hat F_\pi$ lies in the closure of the algebraic closure of $L'$, and $\hat F_\pi/L'$ is of type 1. There $\hat\Omega_{\hat F_\pi/L'} = 0$, but the separable closure of $L'$ in $\hat F_\pi$ is not dense (Section 9.104). So the case of type 1 in characteristic $p$ is not covered by [KT18, Lemma 2.4(b)].

**Corollary 9.15.18 (the discontinuous part lies where FIN fails).** Let $F$ lie in (O). Put $U = k(x, t_2)$ and $U' = k(x, t_1)$, and let $A(\cdot)$ and $N(\cdot)$ be as before Lemma 9.11.13. Let $\delta(F) = 1$. At $\delta(F) = 2$ the statement is open (Section 9.104).

1. If $\partial_1$ is not continuous, then $[A(U) : N(U)] = \infty$. So FIN fails at $U$.
2. If $\partial_2$ is not continuous, then $[A(U') : N(U')] = \infty$. So FIN fails at $U'$.
3. Let FIN hold at $U$ and at $U'$, that is, $[A(U) : N(U)] < \infty$ and $[A(U') : N(U')] < \infty$. Then $\partial_1$ and $\partial_2$ are continuous, $[\hat F : \hat F^p] = p^{m+2}$, the defect $d$ of Corollary 9.12.4 is $p^2$, and $F$ lies in (O2) or, after the swap of $t_1$ and $t_2$, in (O1-W) with both derivations continuous. In particular $F$ lies neither in (O1-K) nor in (O1-W, disc), and neither in their mirror images under the swap.
4. So each field of (O) with $\partial_1$ or $\partial_2$ not continuous has $[A(U) : N(U)] = \infty$ or $[A(U') : N(U')] = \infty$.

Status: at $\delta(F) = 1$, a result of this project with no outside input. The density step is Corollary 9.103.11, and Corollary 9.16.4, part 2, removes the dependence on [Du, Proposition 1.5]. At $\delta(F) = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof used. The old form was stated relative to [KT18, Lemma 2.4] at every $\delta$. At $\delta(F) = 1$ it is stronger than Proposition 9.11.14, part 5, which needs Krasner approximability. It comes from the round 10 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

*Correction.* The old form had no hypothesis on $\delta(F)$, and its proof used Theorem 9.15.17, part 5, which is false (see the Correction after Theorem 9.15.17). Parts 1 to 4 hold at $\delta(F) = 1$, by the proof below. Part 1 then also follows from Corollary 9.103.11 and Corollary 9.101.7, part 1, since $t_1$ is transcendental over $L$. At $\delta(F) = 1$, Lemma 9.11.11, part 2, shows that $\partial_1$ or $\partial_2$ is not continuous, so part 3 says that FIN fails at $U$ or at $U'$. At $\delta(F) = 2$ parts 1 to 4 are open. Without the hypothesis that $F$ lies in (O), the implication of part 1 is false. Take the field $F_\pi$ of Setting 9.80.11 with $q_n = p$, in the order $(t_2, t_1)$ (Section 9.104). The derivation $d/dt_2$ is not continuous. But $S_{L'} = L'$, so Theorem 9.16.2, part 3, gives $[A(K_0(t_1)) : N(K_0(t_1))] = [S_{L'} : L'] = 1$, and FIN holds at $K_0(t_1)$. Whether $F_\pi$ lies in (O) is open. If it does, then $F_\pi$ refutes the old form of parts 1 and 2.

This statement is not in Lean.

*Proof.* (1) By the T5 setting, $t_1$ is transcendental over $L = L_{t_2}$. Since $\delta(F) = 1$, Corollary 9.103.11 shows that $S_L$ is dense in $\hat F$. The old proof took this density from the first claim of Theorem 9.15.17, part 5, which is false (Section 9.104). By the second claim of Theorem 9.15.17, part 5, $[S_L : L] = \infty$. Suppose that $[A(U) : N(U)] < \infty$. Then Proposition 9.11.14, part 4, gives $[S_L : L] \le [A(U) : N(U)] < \infty$. This is false.

(2) By Theorem 9.11.10, parts 1 and 3, the data $(x, t_2, t_1)$ are data of T5-R for the same field, and $F$ lies in (O) for them. The derivation $\partial_2$ is the derivation $\partial_1$ of the swapped data, and $U'$ is the field $U$ of the swapped data. The swap does not change $\hat F$, so it does not change $\delta(F)$ (Remark 9.103.21, part 1). Part 1 applies.

(3) By parts 1 and 2, $\partial_1$ and $\partial_2$ are continuous. Lemma 9.11.11, part 2, gives $[\hat F : \hat F^p] = p^{m+2}$, and Corollary 9.12.4, part 1, gives $d = p^2$. Corollary 9.12.3, part 4, gives the classes. On (O1-K) and on (O1-W, disc) the derivation $\partial_1$ is not continuous (Proposition 9.11.14, part 1, and the definition), and on their mirror images $\partial_2$ is not continuous.

(4) This restates parts 1 and 2. $\square$

**Remark 9.15.19 (separable approximants on the discontinuous part).** Let $F$ lie in (O), and keep the T5 setting.

1. Let $\partial_1$ be not continuous, and let $\delta(F) = 1$. Then $S_L$ is dense in $\hat F$ (Corollary 9.103.11), so there are $a_n \in S_L$ with $\nu(t_1 - a_n) \to \infty$. At $\delta(F) = 2$ the density is open (Section 9.104). Each degree $[L(a_n) : L]$ is a power of $p$, and $[L(a_n) : L] \to \infty$. Indeed $L(a_n) \subseteq \hat F$, and $L$ and $\hat F$ have the value group $\Gamma$ and the residue field $k$. So $L(a_n)/L$ is immediate, and the theorem of Ostrowski (Theorem 3.1.4) over the henselian field $L$ shows that its degree is a power of $p$. Corollary 9.14.10, part 1, shows that the degrees tend to $\infty$.
2. Let $F$ lie in (O1-W, disc) with the bound $B$. Then each $a_n$ with $\nu(t_1 - a_n) > \max(B, \lambda_L)$ has an $L$-conjugate $a' \ne a_n$ with $\nu(t_1 - a') \ge \nu(t_1 - a_n)$. Indeed $a_n \notin L$, because $\nu(t_1 - a_n) > \lambda_L$. The bound $B$ gives $\kappa_L(a_n) \ge \nu(t_1 - a_n)$, so there is a conjugate $a' \ne a_n$ with $\nu(a_n - a') \ge \nu(t_1 - a_n)$, and then $\nu(t_1 - a') \ge \min(\nu(t_1 - a_n), \nu(a_n - a')) = \nu(t_1 - a_n)$.
3. Let $\partial_2$ be continuous, for example on (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$ (Corollary 9.12.3, part 3). Then the elements of $\hat F$ that are separable algebraic over $L_{t_1}$ are not dense in $\hat F$. This follows from Theorem 9.15.17, part 1, for the swapped data, and it needs no citation. So on the part of (O1-W, disc) with $F \not\subseteq \operatorname{cl}(t_1)$, which is Q3 (Definition 9.101.1, part 1), separable density holds on side 1 with no outside input (Corollary 9.103.16, part 1), and fails on side 2. This is the asymmetry of the examples of Temkin [Te] that Section 9.11 notes after Question 9.11.21. By Corollary 9.93.9, part 6, the whole part of (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$ lies in (O1-W, disc).

Status: a remark. Part 1 holds at $\delta(F) = 1$ with no outside input (Corollary 9.103.11). At $\delta(F) = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old form used.

This statement is not in Lean.

**Remark 9.15.20 (an example of Temkin).** In the proof of [Te, Theorem 5.2.2], Temkin builds complete fields that we rename to avoid a clash with our notation: $l = \widehat{k(u)}$, $K' = \widehat{k(v)}$ and $L' = \widehat{l(v)} = \widehat{K'(u)}$, with $\hat d_{L'/K'}(u) = 0$. The element $u$ is transcendental over $K'$. This was shown in the referee report on the round 10 research notes. The $k$-isomorphism $l \to K'$ is a perturbation in the sense of [Te, Lemma 3.1.6], and perturbations keep degrees [Te, Remark 3.1.4(i)]. So $[L' : K'] = [L' : l]$, and this degree is infinite in his construction. If $u$ were algebraic over $K'$, then $L' = K'(u)$ would be finite over $K'$. So Theorem 9.15.17 applies with $L = K'$ and $t = u$. The equality $\hat d_{L'/K'}(u) = 0$ means $\|du\| = 0$, so by part 2 the derivation $d/du$ is not bounded on $K'(u)$. The forward direction of [KT18, Lemma 2.4(b)] would give that the separable closure of $K'$ is dense in $L'$. Section 9.104 refutes that direction in characteristic $p$, so we do not know whether this density holds. We do not know whether $u$ is Krasner approximable over $K'$. We make no claim on the value group of $K'$, on its $p$-degree, or on the immediacy of $L'/K'$. So this example does not answer Question 9.14.19.

Status: a remark. It uses [Te] as a cited result. It uses [KT18] only for the definition of the Kähler seminorm, and it makes no claim that rests on [KT18, Lemma 2.4(b)].

This statement is not in Lean.

### The map of cell 4 and the next target

We collect what is known on the classes of (O). The first column names the class up to the swap of $t_1$ and $t_2$. The second column says which of $\partial_1$ and $\partial_2$ is continuous. The third column gives the $p$-degree of $\hat F$ where we know it, and the base where FIN fails where we know that it fails.

| Class | Derivations | What is known |
|---|---|---|
| (O2) | $\partial_1$ and $\partial_2$ continuous | $[\hat F : \hat F^p] = p^{m+2}$ (Corollary 9.12.3, part 1). M($F$) is open. |
| (O1-K) | $\partial_1$ not continuous | FIN fails at $k(x, t_2)$ (Proposition 9.11.14, part 5, relative to [Du]). |
| (O1-W, disc) | $\partial_1$ not continuous | FIN fails at $k(x, t_2)$ when $\delta(F) = 1$, with no outside input (Corollary 9.15.18, part 1, and Corollary 9.103.16, part 1). This holds on Q3. On the bi-closed part with $\delta(F) = 2$ it is open (Section 9.104). If $F \not\subseteq \operatorname{cl}(t_1)$, then $[\hat F : \hat F^p] = p^{m+1}$ (Corollary 9.12.3, part 3). |
| (O1-W, cont) | $\partial_1$ continuous | If $\partial_2$ is continuous, then $[\hat F : \hat F^p] = p^{m+2}$ (Lemma 9.11.11, part 2). If not, FIN fails at $k(x, t_1)$ when $\delta(F) = 1$ (Corollary 9.15.18, part 2), and this is open when $\delta(F) = 2$. M($F$) is Question 9.11.20. |

So FIN at both $k(x, t_1)$ and $k(x, t_2)$ for each field of cell 4 would leave only the fields of (O) with $[\hat F : \hat F^p] = p^{m+2}$ and both derivations continuous, and the fields of (O) with $\delta(F) = 2$ (Corollary 9.15.18, part 3). The case $\delta(F) = 2$ is open (Section 9.104). The next target is FIN at $k(x, t_2)$ on (O1).

**Question 9.15.21 (FIN on (O1)).** Let $F$ lie in (O1), and put $U = k(x, t_2)$ and $L = L_{t_2}$.

1. Is $[A(U) : N(U)] < \infty$?
2. Is $[S_L : L] < \infty$?
3. Is there a field of cell 4 with $[A(U) : N(U)] = \infty$?

Status: part 3 has the answer yes: the field $F_{ex}$ of Section 9.71 lies in cell 4 and has $[A(U) : N(U)] = \infty$ (Theorem 9.71.9, part 3, and Proposition 9.79.13, part 3). Parts 1 and 2 are open in general.

This statement is not in Lean.

A yes to part 1 for each field of (O1) gives that (O1-K) is empty (Corollary 9.16.4, part 1), and that (O1-W, disc) has no field with $\delta(F) = 1$ (Corollary 9.103.16, part 1). Whether (O1-W, disc) then has a field with $\delta(F) = 2$ is open (Section 9.104). A yes to part 1 gives a yes to part 2 by Theorem 9.16.2, part 3. On (O1-K) FIN fails at $U$ (Proposition 9.58.5, part 1). By Corollary 9.16.4, part 3, parts 1 and 2 are equivalent with no outside input. A yes to part 2 alone already gives that $\partial_1$ is continuous when $\delta(F) = 1$, by Corollary 9.103.11 and the second claim of Theorem 9.15.17, part 5. At $\delta(F) = 2$ this is open. A yes to part 3 answers the finiteness FIN of Question 9.7.4 in the negative.

*A strategy for Question 9.15.21.* We state a plan, and we prove none of its steps. It comes from the referee report on the round 10 research notes. Question 9.14.19 is no longer needed for the reduction to FIN, so the plan works over $U$ and not over $L$.

1. Key polynomials over $U$. Dutta [Du, Theorem 4.2, Case I] treats a valuation algebraic extension $K(X)/K$ given by a pseudo-Cauchy sequence of transcendental type in $\hat K$. In that case a complete sequence of key polynomials over $K$ is also one over $\hat K$, and $\hat K(X)/K(X)$ is immediate. We would apply it with $K = U$, $\hat K = L$ and $X = t_1$. We have not checked its hypotheses on the data of T5-R. Proposition 9.16.14, part 1, checks them on (O). The referee report cites [Du, Theorem 3.1] for this step. That theorem treats the valuation transcendental case, and the case we need is Theorem 4.2, Case I.
2. Degrees. If $\partial_1$ is not continuous and $\delta(F) = 1$, then FIN fails at $U$, and Remark 9.15.19, part 1, gives $a_n \in S_L$ of degree $p^{k_n}$ over $L$ with $k_n \to \infty$ and $\nu(t_1 - a_n) \to \infty$. Can the key polynomials of step 1 be chosen over the henselization of $U$, and does the plateau shape of Corollary 9.15.7 then bound $[A(U) : N(U)]$?
3. Finite generation. The field $F$ is finitely generated over $k$. Dutta and Kuhlmann [DK23] study the implicit constant field through key polynomials, and Dutta [Du22] does the same for valuation algebraic extensions. A recent preprint of Dutta and Ghosh [DG] states, by its abstract, a finiteness result for implicit constant fields over a perfect base of rank one. The field $U$ is not perfect, so [DG] does not apply as stated. We have read only the abstract of [DG].
4. A fallback. If FIN stays out of reach, attack Question 9.11.20 on (O1-W, cont) with the $p$-basis $(x, t_1, t_2)$ of $\hat F$.

### Exercises

1. Let $c \in L$, and assume that $Q = X^p - c$ is a key polynomial of $t$. Show that $\sigma(Q) = -\infty$, $I(Q) = \{p\}$ and $\delta_Q = \nu_t(Q)/p$. Let $\tilde Q \in L[X]$ be monic of degree $p$ with $\delta_{\tilde Q} > \delta_Q$. Show that all $p$ roots of $\tilde Q$ lie beyond $\delta_Q$. Hint: $Q(t + Z) = Q(t) + Z^p$, and Lemma 9.15.6, part 1.
2. Let $p = 3$, and let $Q$ be a key polynomial. Show without Lemma 9.15.5 that $6 \notin I(Q)$. Hint: put $h = Q^{[3]}$. Then $h^{[3]} = \binom{6}{3}Q^{[6]}$ and $\binom{6}{3} = 20 \equiv 2 \bmod 3$. If $6 \in I(Q)$, compare $(*)$ for $h$, with $\delta_h < \delta_Q$, and $(*)$ for $Q$ with $e = 3$ and $e = 6$.
3. Prove that $(f^{[u]})^{[v]} = \binom{u + v}{u}f^{[u + v]}$ for $f \in L[X]$ and $u, v \ge 0$. Hint: expand $f(Y + W + Z)$ first in powers of $W + Z$, and then in powers of $W$ and of $Z$.
4. Let $\pi \in \mathbb{M}$ with $\nu(\pi) > 0$, and let $g = (X - 1)(X - \pi)(X - \pi^{-1})$. Take $a = 0$, $\varepsilon = 0$ and $\omega = 1$ in Lemma 9.15.2. Show that $\mu_{0,0}(g) = -\nu(\pi)$ and that $\tilde g = -w(w - 1)$ for $c = \pi^{-1}$. Check the result against part 2 of the lemma. Hint: the coefficients of $g$ are $1$, $-(1 + \pi + \pi^{-1})$, $1 + \pi + \pi^{-1}$ and $-1$. In part 2 of the lemma, $u = -1$, and the root $\pi^{-1}$ does not count.
5. Show that $s_{<2} = \lambda_L$. Show that under IMM no key polynomial of degree $1$ has $\sigma(Q) = s_{<2}$. Hint: Lemma 9.15.1, part 2, and Lemma 9.15.3 with $d = 1$.
6. Let $\|\cdot\|$ be the Kähler seminorm of Theorem 9.15.17. Show that $\|dy\| = |Dy|\,\|dt\|$ for each $y \in L(t)$, and that $\|dt\| \le e^{-\lambda_L}$. Compare with Proposition 9.15.12. Hint: $dy = D(y)\,dt$, and $dt = d(t - a)$ for $a \in L$.
7. Let $p = 2$ in Example 9.15.16. Show directly that the two roots $\beta, \beta'$ of $Q$ have $\nu(\beta - \beta') = \nu(b) > \varepsilon$. Hint: $\beta + \beta' = b$, and $\beta - \beta' = \beta + \beta'$ in characteristic $2$.
8. Let $p = 2$ in Example 9.15.8, part 2. Find the roots of $w - vw^2$, and show that $\tilde Q$ has one root beyond $\mu$ and one root $\beta'$ with $\nu(t - \beta') = \mu$. Hint: the roots are $0$ and $1/v$. Use Lemma 9.15.2, part 2, with $a = t$.

### What this section does not prove

- It does not decide whether (O1-W, disc) or (O1-K) is empty, and it gives no field in (O).
- It does not answer Question 9.14.19.
- It does not prove FIN of Question 9.7.4 at any base.
- It does not prove M on any class of cell 4.
- It does not prove that the $g_R$ of Lemma 9.14.1, or their factors, are key polynomials.
- It does not check the numbering of the result of [NS18] that Nart cites as Proposition 2.4. Lemma 9.15.5 has its own proof.
- It does not check the proof of [KT18, Lemma 2.4]. Section 9.104 refutes the forward direction of its part (b) in characteristic $p$. Each statement that used this direction says so.
- It does not prove Corollary 9.15.18 or Remark 9.15.19, part 1, at $\delta(F) = 2$.
- It does not prove $\mathrm{Res}(p, 4)$, or local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemmas 9.15.1 to 9.15.5 are standard facts of the theory of key polynomials and of the Gauss valuation. We give full proofs in our setting.
- Lemma 9.15.6, Corollaries 9.15.7, 9.15.9, 9.15.10 and 9.15.13, Propositions 9.15.12 and 9.15.14, and parts 1 and 2 of Theorem 9.15.17 are results of this project with complete proofs. They rest on the statements of Sections 9.10 to 9.14 that they cite.
- Theorem 9.15.17, part 3, and the first claims of parts 4 and 5 are false (Section 9.104). They were relative to [KT18, Lemma 2.4]. The second claims of parts 4 and 5 have elementary proofs.
- Corollary 9.15.18 and Remark 9.15.19, part 1, hold at $\delta(F) = 1$ with no outside input (Corollary 9.103.11, and Corollary 9.16.4 for [Du, Proposition 1.5]). At $\delta(F) = 2$ they are open. The implication of Corollary 9.15.18, part 1, is false for fields outside (O) (Section 9.104).
- Examples 9.15.8 and 9.15.16 are computations. Remarks 9.15.11, 9.15.15, 9.15.19 and 9.15.20 are remarks. Question 9.15.21 is open, and the strategy after it is a plan.
- A reading inside the project (research notes, round 10, with a referee report on them) checked the proofs of these statements in an earlier form. This section makes these repairs. The non-cancellation in Lemma 9.15.4 comes from the degrees $jN_Q$ of the reductions. In Corollary 9.15.7, part 2, the $r$-th root is taken in $k_{\mathbb{M}}$. In Proposition 9.15.14, part 2, $\tilde Q$ need only be monic of degree $d$. Part 3 of that proposition is new, and part 4 has a one-line proof. Remark 9.15.15 claims growth of $\sigma$ only along the record degrees. Inseparable key polynomials have $\sigma = -\infty$ (Lemma 9.15.1, part 1). The citation of Dutta in the strategy after Question 9.15.21 is [Du, Theorem 4.2, Case I], and not Theorem 3.1. Theorem 9.15.17, part 2, is proved from the explicit form of the Kähler seminorm and does not need a further cited lemma. The mirror case of Corollary 9.15.18 needs no extra hypothesis on (O), by Theorem 9.11.10. Corollary 9.15.18 needs neither $\tau(F) = 1$ nor $F \subseteq \operatorname{cl}(t_2)$. Remark 9.15.20 makes no claim on Krasner approximability, on the value group or on the $p$-degree.
- The notes contain two more statements that we omit. Proposition 5.5 of the notes says that, at the next plateau, the number of roots of a polynomial at the limit distance is divisible by the eventual $r$ of Corollary 9.15.7, part 2. The referee report finds it correct, but it has no use yet. Conjecture 8.7 of the notes says that the local form of (O1-W, disc) is empty for the value group $\mathbb{Z}^m$. It is a refinement of Question 9.13.13, part 2, and Corollary 9.15.18 no longer needs it. The referee report asks that it stay out of the main line.
- Section 9.14 is not changed. Remark 9.15.11 records what this section adds to it.
- No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The statements of this section come from the tenth round of research notes on Target T5 and from the referee report on it. Lemma 9.15.6, Corollaries 9.15.7, 9.15.9 and 9.15.10, Propositions 9.15.12 and 9.15.14, parts 1, 2 and 4, Example 9.15.16, Theorem 9.15.17 and Corollary 9.15.18 are from the notes. The link of Theorem 9.15.17, part 2, with [KT18, Lemma 2.4], the proof that $u$ is transcendental in Remark 9.15.20 and the strategy after Question 9.15.21 are from the referee report. The proofs here were written for this section. Proposition 9.15.14, part 3, Remark 9.15.15, the explicit proof of Theorem 9.15.17, part 2, the correction of the citation of [Du] in the strategy, and the exercises are new.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the idea of the proof of Lemma 9.15.3.
- [Mac36] S. MacLane, A construction for absolute values in polynomial rings, Trans. Amer. Math. Soc. 40 (1936), 363-395. Used: as the origin of key polynomials. No result of [Mac36] is used in a proof.
- [Vaq07] M. Vaquié, Extension d'une valuation, Trans. Amer. Math. Soc. 359 (2007), 3439-3481. Used: as the origin of key polynomials for general valuations. No result of [Vaq07] is used in a proof.
- [NS18] J. Novacoski and M. Spivakovsky, Key polynomials and pseudo-convergent sequences, J. Algebra 495 (2018), 199-219, arXiv 1611.05679. Used: the definition of key polynomials through Definition 9.14.15, and the form of the theory that we follow. Lemma 9.15.5 has its own proof.
- [HOS07] F. J. Herrera Govantes, M. A. Olalla Acosta and M. Spivakovsky, Valuations in algebraic field extensions, J. Algebra 312 (2007), 1033-1074. Used: as a comparison for Lemma 9.15.4. No result of [HOS07] is used in a proof.
- [Nov19] J. Novacoski, Key polynomials and minimal pairs, J. Algebra 523 (2019), 1-14. Used: as a comparison for Lemma 9.15.4. No result of [Nov19] is used in a proof.
- [Nart] E. Nart, Minimal limit key polynomials, J. London Math. Soc. (2025). Used: as the place that cites the result of [NS18] proved in Lemma 9.15.5.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used: Definition 2.3 (the Kähler seminorm) and Lemma 2.4, parts (a) and (b), in Theorem 9.15.17, part 3, and in all statements that depend on it. We have not checked the proof of Lemma 2.4. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Te] M. Temkin, Topological transcendence degree, J. Algebra 568 (2021), arXiv 1610.09162. Used: Theorem 5.2.2, Lemma 3.1.6 and Remark 3.1.4(i) in Remark 9.15.20, and the summary 4.1.5 of [KT18] as context. No result of [Te] is used in a proof of a numbered result other than Remark 9.15.20.
- [Du] A. Dutta, Extensions of valuations to rational function fields over completions, arXiv 2203.04801. Used: Proposition 1.5, through Proposition 9.11.14, part 4, in Corollary 9.15.18; Theorem 4.2, Case I, in step 1 of the strategy after Question 9.15.21 only.
- [DK23] A. Dutta and F.-V. Kuhlmann, Tame key polynomials, J. Algebra 629 (2023). Used: in step 3 of the strategy after Question 9.15.21 only.
- [Du22] A. Dutta, On the implicit constant fields and key polynomials for valuation algebraic extensions, J. Commut. Algebra 14 (2022). Used: in step 3 of the strategy after Question 9.15.21 only.
- [DG] A. Dutta and R. Ghosh, preprint, arXiv 2609.03451. Used: in step 3 of the strategy after Question 9.15.21 only. We have read only its abstract.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the Gauss valuation in Lemma 9.15.2, and the completeness of finite dimensional spaces over a complete field in Theorem 9.15.17, part 4.
