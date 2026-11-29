---
title: "The step of degree $p$ over a henselian rational field"
nodes: []
sources: [Kap42, KK05, KK09, Kuh10, Kuh-book, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The step of degree $p$ over a henselian rational field

Section 4.8 treats one purely inseparable step $z^p = f$ over the rational function field $K_0(x)$. The proofs use the Taylor expansion of a polynomial, so they need $f \in K_0(x)$. After one step the field is henselian rational, $F \subseteq K_0(y)^h$, and the right side of a second step is in general an element of $K_0(y)^h$ that is not a rational function of $y$. In this section we treat one purely inseparable step of degree $p$ over a field $F_0$ with $K_0 \subseteq F_0 \subseteq K_0(y)^h$. We replace the polynomials by convergent series on small discs around $y$, and we prove that the normalization of Section 4.8 again makes the linear term dominant (Theorem 4.10.18). This gives $F \subseteq K_0(z')^h$ for an element $z'$ of the henselization $F^h$ (Theorem 4.10.20).

This section proves one case of one step. It does not prove local uniformization in transcendence degree 4 or more. The last part of the section says what it does not prove.

### The idea

Let $M = K_0(y)^h$, and let $\Lambda$ be the distance of $y$ from $K$. We take a sequence of centers $c_\sigma$ with $\nu(y - c_\sigma) \to \Lambda$, and on the disc around $c_\sigma$ we use the series $\sum_kb_k(y - c_\sigma)^k$ that converge on the disc. The union of these rings is a field $A$. It is henselian, so it contains $M$ (Proposition 4.10.9). On $A$ the Hasse derivatives of $\mathbb{F}_p[y]$ extend, and $u^e(y - c)^j$ with $e \in E$ and $0 \le j < p$ is a $p$-basis of $M$. So each element of $M$ has a part of the class $0$ at a center $c$, and we define the normalization $N_cf$ as in Section 4.8.

The proofs of Section 4.5 use three facts about a polynomial near $x$: its value does not change (Lemma 4.5.9), the dominant index is a power of $p$ (Lemma 4.5.10), and the cone theorem (Theorem 4.5.14). We prove these facts for the elements of $A$. The new point is that an element of $A$ has infinitely many nonzero Hasse derivatives. The Gauss norm bounds their values, so only a finite number of them can matter near $y$. Then the proof of Theorem 4.8.3 gives a dominant linear term, and a Hensel argument in $A$ gives $y \in K_0(z'^p)^h$.

### The setting

We use the setting of Section 4.5 with no change. So $p$ is a prime number, $k$ is an algebraically closed field of characteristic $p$, $m \ge 1$, $K_0 = k(u_1, \dots, u_m)$, $\nu$ is the monomial valuation of Section 4.5 with values $\nu(u_1), \dots, \nu(u_m)$ that are linearly independent over $\mathbb{Q}$, $s(n) = \sum_i n_i\nu(u_i)$, $\Gamma = s(\mathbb{Z}^m)$, and $K = K_0^h$. As in Section 4.5, the proofs use about $k$ only that it is perfect and that it is the residue field, and we do not state the results for other fields $k$. Let $E = \{0, \dots, p - 1\}^m$. We use two parts of Lemma 4.5.2 so often that we give them names, as in Section 4.8.

- (V) Let $(F, \nu)$ be a valued field extension of $K_0$ with value group $\Gamma$, and let $\phi_e \in F$ for $e \in E$. Then $\nu(\sum_e u^e\phi_e^p) = \min_e(s(e) + p\nu(\phi_e))$. So such a sum is zero only if each $\phi_e$ is zero. If $\phi_e = 0$ for $e = 0$ and the sum is not zero, then its value lies in $s(e) + p\Gamma$ for some $e \ne 0$, and the exponent of its leading term (Lemma 4.5.7) is not in $p\mathbb{Z}^m$. (Lemma 4.5.2, part 1.)
- (P) Each $\beta \in K$ is $\beta = \sum_{e \in E} u^e\beta_e^p$ with one family $\beta_e \in K$, and $\beta_e \in K_0$ for each $e$ if $\beta \in K_0$. We call $\beta_0^p$ the *part of the class $0$* of $\beta$. (Lemma 4.5.2, part 2.)

For the last claim of (V): the exponent $n$ of the leading term has $s(n) = s(e) + ps(n')$ with $n' \in \mathbb{Z}^m$, so $n = e + pn'$ because $s$ is injective, and $n \notin p\mathbb{Z}^m$ because $e \ne 0$ lies in $E$. In particular $s(e) \notin p\Gamma$ for $e \in E$ with $e \ne 0$, because the values $\nu(u_i)$ are a basis of $\Gamma$.

The fields. Let $F$ be a valued field extension of $K_0$ that is immediate, so $F$ has the value group $\Gamma$ and the residue field $k$. Let $\hat F$ be the completion of $F$. It has rank one, it is immediate over $F$, and it is henselian, because a complete field of rank one is henselian [Kuh-book]. Let $\Omega$ be an algebraic closure of $\hat F$. Since $\hat F$ is henselian, $\nu$ has one extension to $\Omega$, and we call it $\nu$. All the fields below are subfields of $\Omega$ with the restriction of $\nu$. For a subfield $L$ of $\Omega$ we write $L^h$ for the henselization of $L$ in $\Omega$. It is contained in each henselian subfield of $\Omega$ that contains $L$, and it is an immediate separable algebraic extension of $L$ [Kuh-book]. So $K = K_0^h$ and $F^h$ lie in $\hat F$, and $\hat F$ is an immediate extension of $K$. Let $\hat K$ be the closure of $K$ in $\hat F$. We also use these facts from [Kuh-book]: a finite extension of a henselian field is henselian; the extension of the valuation of a henselian field $H$ to the algebraic closure of $H$ in $\Omega$ is unique; and a valued field $H$ is henselian if and only if it has the Hensel property of Section 4.5: for each $Q \in \mathcal{O}_H[V]$ and $a \in \mathcal{O}_H$ with $\nu(Q(a)) > 0$ and $\nu(Q'(a)) = 0$ there is a root $V^*$ of $Q$ in $\mathcal{O}_H$ with $\nu(V^* - a) > 0$.

The element $x$. In Lemmas 4.10.2 to 4.10.9 and 4.10.12 to 4.10.16 and in Proposition 4.10.19, $x$ is an element of $\hat F \setminus K$ with $\Lambda = \Lambda(x) = \sup\{\nu(x - c) : c \in K\} < \infty$. We use the notation of Section 4.5 for $x$: the leading terms (Lemma 4.5.7), the set $X$, the coefficients $x_n$ and the truncations $c_n \in K_0$ (Lemma 4.5.8). Lemmas 4.5.7 and 4.5.8 apply to $x$, because $\hat F$ is an immediate extension of $K$. For $h \in \hat K[X]$ we write $h^{[j]}$ for the Hasse derivatives, so that $h(X + T) = \sum_jh^{[j]}(X)T^j$.

The step. Let $F_0$ be a subfield of $F$ that contains $K_0$, and let $y \in F_0$ be transcendental over $K_0$ with $F_0 \subseteq K_0(y)^h$. Let $z \in F$ with $z \notin F_0$ and $f = z^p \in F_0$, and assume that $F = F_0(z)$. So $[F : F_0] = p$. Let $M = K_0(y)^h$. The field $K_0(y)^h$ is henselian and contains $K_0$, so it contains $K$, and so $M = K(y)^h$. Also $M = F_0^h$, because $K_0(y) \subseteq F_0 \subseteq M$. The field $M(z)$ is a finite extension of $M$, so it is henselian, and it contains $F$. So $F^h \subseteq M(z)$, and $F^h = M(z)$ because $F^h$ contains $F_0^h = M$ and $z$. The element $y$ is transcendental over $K$, so $y \notin K$. Let $\Lambda = \Lambda(y)$. We assume that $\Lambda < \infty$. The case $\Lambda = \infty$ is not treated in this section. From Definition 4.10.10 on we apply the results for $x = y$.

### Krasner's lemma and the field $\hat K$

**Lemma 4.10.1 (Krasner).** Let $H \subseteq \Omega$ be a henselian field. Let $\alpha \in \Omega$ be separable algebraic over $H$, and let $\beta \in \Omega$ be algebraic over $H$. Assume that $\nu(\beta - \alpha) > \nu(\alpha - \alpha')$ for each conjugate $\alpha' \ne \alpha$ of $\alpha$ over $H$. Then $H(\alpha) \subseteq H(\beta)$.

This statement is not in Lean.

*Proof.* The field $H' = H(\beta)$ is a finite extension of $H$, so it is henselian. Let $\Omega'$ be the algebraic closure of $H'$ in $\Omega$. Assume that $\alpha \notin H'$. The minimal polynomial of $\alpha$ over $H'$ is separable of degree at least $2$, so it has a root $\alpha' \ne \alpha$. It divides the minimal polynomial of $\alpha$ over $H$, so $\alpha'$ is a conjugate of $\alpha$ over $H$. There is an automorphism $\tau$ of $\Omega'$ over $H'$ with $\tau(\alpha) = \alpha'$. The valuation $\nu \circ \tau$ of $\Omega'$ extends the valuation of $H'$, so $\nu \circ \tau = \nu$ on $\Omega'$, by the uniqueness of the extension. So $\nu(\beta - \alpha') = \nu(\tau(\beta - \alpha)) = \nu(\beta - \alpha)$. Then $\nu(\alpha - \alpha') \ge \min(\nu(\alpha - \beta), \nu(\beta - \alpha')) = \nu(\beta - \alpha) > \nu(\alpha - \alpha')$. This is a contradiction. $\square$

**Lemma 4.10.2 (the field $\hat K$).**

1. There is one isomorphism of valued fields from $\hat K$ to the field $S$ of the admissible series that extends the embedding of $K$ in $S$ of Lemma 4.5.1. So $K_0$ is dense in $\hat K$, and $\hat K$ has the value group $\Gamma$ and the residue field $k$.
2. (P) holds in $\hat K$: each $\beta \in \hat K$ is $\beta = \sum_{e \in E}u^e\beta_e^p$ with one family $\beta_e \in \hat K$, and the terms of the series $u^e\beta_e^p$ are the terms of $\beta$ of the class $e$.
3. The field $\hat K$ is henselian and algebraically maximal.
4. $x \notin \hat K$, $\nu(x - c) < \Lambda$ for each $c \in \hat K$, and $\sup\{\nu(x - c) : c \in \hat K\} = \Lambda$. The element $x$ is transcendental over $\hat K$.
5. Lemma 4.5.9 holds for $x$ with $\hat K$ and $\hat K[X]$ in place of $K$ and $K[X]$.

This statement is not in Lean.

*Proof.* 1. The field $\hat K$ is closed in the complete field $\hat F$, so it is complete. Let $\iota : K \to S$ be the embedding of Lemma 4.5.1. It preserves the values. Let $b \in \hat K$ be the limit of a sequence $(b_i)$ in $K$. Then $(\iota(b_i))$ is a Cauchy sequence in $S$, and $S$ is complete, so it has a limit. This limit does not depend on the sequence, and we map $b$ to it. The map is a homomorphism of fields that preserves the values. It is onto, because each $a \in S$ is the limit of its truncations, which are Laurent polynomials, and the same Laurent polynomials converge in $\hat K$. It is the only continuous extension of $\iota$, and each homomorphism of valued fields is continuous. The truncations show that $K_0$ is dense in $\hat K$. The value group and the residue field are those of $S$.

2. Write $\beta = \sum_nb_nu^n$ as a series. For $e \in E$ let $\beta_e = \sum_{n'}b_{e + pn'}^{1/p}u^{n'}$. The field $k$ is perfect, so $b_{e + pn'}^{1/p} \in k$. The series $\beta_e$ is admissible, because $s(e + pn') = s(e) + ps(n')$, so the support of $\beta_e$ below a bound $\lambda$ comes from the support of $\beta$ below $s(e) + p\lambda$. By Lemma 4.5.1, $u^e\beta_e^p = \sum_{n'}b_{e + pn'}u^{e + pn'}$, and these are the terms of $\beta$ of the class $e$. So $\sum_eu^e\beta_e^p = \beta$. The uniqueness follows from (V) in $\hat K$.

3. The field $\hat K$ is complete of rank one, so it is henselian. Let $L \subseteq \Omega$ be an immediate algebraic extension of $\hat K$, and assume that $L \ne \hat K$. If the separable closure of $\hat K$ in $L$ is not $\hat K$, take $b \in L \setminus \hat K$ separable over $\hat K$. In the other case $L$ is purely inseparable over $\hat K$. Then take $b' \in L \setminus \hat K$ and the largest $j \ge 0$ with $b'^{p^j} \notin \hat K$, and let $b = b'^{p^j}$. Then $b \notin \hat K$ and $b^p \in \hat K$.

The case $b^p \in \hat K$. By part 2, $b^p = \sum_eu^e\beta_e^p$ with $\beta_e \in \hat K$. Then $(b - \beta_0)^p + \sum_{e \ne 0}u^e(-\beta_e)^p = 0$ in $L$, which has the value group $\Gamma$. By (V), $b = \beta_0 \in \hat K$. This is a contradiction.

The separable case. Let $n = [\hat K(b) : \hat K] \ge 2$, let $g = \sum_ja_jX^j$ be the minimal polynomial of $b$ over $\hat K$, with $a_n = 1$, and let $b = \alpha_1, \alpha_2, \dots, \alpha_n$ be its roots in $\Omega$. Let $\kappa' = \max_{i \ge 2}\nu(b - \alpha_i)$. The field $K$ is dense in $\hat K$, so there is a monic polynomial $g_0 = \sum_ja'_jX^j \in K[X]$ of degree $n$ with $\nu(a'_j - a_j) + j\nu(b) > n\kappa'$ for each $j < n$. Then $g_0(b) = g_0(b) - g(b) = \sum_{j < n}(a'_j - a_j)b^j$ has a value $> n\kappa'$. Write $g_0 = \prod_{i = 1}^n(X - \beta_i)$ in $\Omega[X]$. Then $\sum_i\nu(b - \beta_i) > n\kappa'$, so there is a root $\beta$ of $g_0$ with $\nu(b - \beta) > \kappa'$. Lemma 4.10.1 for $H = \hat K$ gives $\hat K(b) \subseteq \hat K(\beta)$. Since $[\hat K(\beta) : \hat K] \le n$, we get $\hat K(\beta) = \hat K(b) \subseteq L$, and $\beta \notin K$. The field $K(\beta)$ lies in $L$, so it is an immediate algebraic extension of $K$, and it is not $K$. This contradicts Corollary 4.5.6.

4. Let $c \in \hat K$, and assume that $\nu(x - c) \ge \Lambda$. Take $c' \in K$ with $\nu(c - c') > \Lambda$. Then $\nu(x - c') \ge \Lambda$, and this contradicts Lemma 4.5.7, which says that the supremum $\Lambda$ is not a maximum. So $\nu(x - c) < \Lambda$ for each $c \in \hat K$, and $x \notin \hat K$. The supremum over $\hat K$ is at least the supremum over $K$, so it is $\Lambda$. If $x$ were algebraic over $\hat K$, the field $\hat K(x) \subseteq \hat F$ would be a proper immediate algebraic extension of $\hat K$, which contradicts part 3.

5. The proof of Lemma 4.5.9 uses these facts about $K$ and $x$: $x$ is transcendental over $K$; the supremum of the values $\nu(x - c)$, $c \in K$, is $\Lambda$ and is not a maximum; each pseudo Cauchy sequence in $K$ with no limit in $K$ is of transcendental type; and the leading terms of Lemma 4.5.7 in $F$. By part 4 the first two facts hold for $\hat K$. By part 3 and Theorem 4.5.3, part 2, the third fact holds for $\hat K$. The leading terms are those of $\hat F$. So the proof applies with no change. $\square$

### Disc systems and the field $A$

A *disc system* of $x$ is a sequence $(c_\sigma, d_\sigma)_{\sigma \ge 0}$ with $c_\sigma \in \hat K$ and $d_\sigma \in \hat K^\times$ such that $\rho_\sigma = \nu(x - c_\sigma)$ is equal to $\nu(d_\sigma)$, is strictly increasing in $\sigma$, and has the limit $\Lambda$. For $\sigma < \tau$ we have $\nu(c_\tau - c_\sigma) = \nu((x - c_\sigma) - (x - c_\tau)) = \rho_\sigma$. A disc system exists. List the set $X$ of Lemma 4.5.8 as $n_0, n_1, \dots$ with $s(n_0) < s(n_1) < \dots$. This is possible because $X$ is infinite, $s$ is injective, and $X \cap \{s \le \lambda\}$ is finite for each $\lambda < \Lambda$. The values $s(n_\sigma) < \Lambda$ have the limit $\Lambda$, because $X \cap \{s \le \lambda\}$ is finite for each $\lambda < \Lambda$. Then $c_\sigma = c_{n_\sigma} \in K_0$ and $d_\sigma = u^{n_\sigma}$ form a disc system, because the leading term of $x - c_{n_\sigma}$ is $x_{n_\sigma}u^{n_\sigma}$.

Let $\hat K\langle T\rangle$ be the ring of the series $h = \sum_{k \ge 0}b_kT^k$ with $b_k \in \hat K$ and $\nu(b_k) \to \infty$, and let $\|h\| = \min_k\nu(b_k)$, with $\|0\| = \infty$. Let $\mathcal{O}\langle T\rangle$ be the set of the $h$ with $\|h\| \ge 0$. For $\|W\| \ge 0$ let $\varphi_W(h) = h(W) = \sum_kb_kW^k$. For $t \in \hat F$ with $\nu(t) \ge 0$ let $h(t) = \sum_kb_kt^k$. Fix a disc system. For each $\sigma$ let $t_\sigma = (x - c_\sigma)/d_\sigma$, so $\nu(t_\sigma) = 0$, and let $\iota_\sigma(h) = h(t_\sigma)$. For $\sigma < \tau$ let $\alpha_{\sigma\tau} = d_\tau/d_\sigma$ and $\beta_{\sigma\tau} = (c_\tau - c_\sigma)/d_\sigma$, and let $r_{\sigma\tau} = \varphi_{\alpha_{\sigma\tau}T + \beta_{\sigma\tau}}$, with $r_{\sigma\sigma}$ the identity. Let $A_\sigma = \iota_\sigma(\hat K\langle T\rangle)$, and let $A = \bigcup_\sigma A_\sigma$.

**Lemma 4.10.3 (disc rings).**

1. $\hat K\langle T\rangle$ is a ring, $\|gh\| = \|g\| + \|h\|$, $\|g + h\| \ge \min(\|g\|, \|h\|)$, the ring is complete for $\|\cdot\|$, and $\hat K[T]$ is dense in it.
2. For $\|W\| \ge 0$ the map $\varphi_W$ is a continuous ring homomorphism over $\hat K$ with $\|\varphi_W(h)\| \ge \|h\|$, and $\varphi_W \circ \varphi_V = \varphi_{V(W)}$ for $\|V\|, \|W\| \ge 0$. For $t \in \hat F$ with $\nu(t) \ge 0$ the map $h \mapsto h(t)$ is a continuous ring homomorphism with $\nu(h(t)) \ge \|h\|$, and $(\varphi_Wh)(t) = h(W(t))$.
3. For $\sigma < \tau$ we have $\nu(\alpha_{\sigma\tau}) > 0$, $\nu(\beta_{\sigma\tau}) = 0$, $\iota_\tau \circ r_{\sigma\tau} = \iota_\sigma$, and $r_{\tau\tau'} \circ r_{\sigma\tau} = r_{\sigma\tau'}$ for $\sigma < \tau < \tau'$.
4. $A_\sigma \subseteq A_\tau$ for $\sigma \le \tau$, $A$ is a subring of $\hat F$, and $\hat K[x] \subseteq A_0$.

This statement is not in Lean.

*Proof.* 1. The coefficient of $T^k$ in $gh$ is a finite sum, and its value is at least $\min_{i + j = k}(\nu(b_i) + \nu(b'_j))$, which tends to $\infty$. So $gh \in \hat K\langle T\rangle$ and $\|gh\| \ge \|g\| + \|h\|$. For the equality, let $g, h \ne 0$. The values $\|g\|$ and $\|h\|$ are values of coefficients, so they lie in $\Gamma$, and there are $a, b \in \hat K$ with $\nu(a) = \|g\|$ and $\nu(b) = \|h\|$. Then $g/a$ and $h/b$ have the norm $0$. The reduction of the coefficients modulo the elements of positive value is a ring homomorphism from $\mathcal{O}\langle T\rangle$ to $k[T]$, because only finitely many coefficients have the value $0$. The reductions of $g/a$ and $h/b$ are not zero, and $k[T]$ is a domain, so the reduction of $gh/(ab)$ is not zero, and $\|gh\| = \|g\| + \|h\|$. The inequality for sums is clear. A Cauchy sequence for $\|\cdot\|$ is a Cauchy sequence in each coefficient, uniformly in the index. The limits of the coefficients give a series with coefficients that tend to $\infty$, and this series is the limit. Each $h$ is the limit of its truncations.

2. The series $h(W)$ converges, because $\|b_kW^k\| \ge \nu(b_k)$, and $\|h(W)\| \ge \|h\|$. The map is additive and $\hat K$-linear, so it is continuous. It is multiplicative on $\hat K[T]$, so it is multiplicative on $\hat K\langle T\rangle$, by density and continuity. The maps $\varphi_W \circ \varphi_V$ and $\varphi_{V(W)}$ are continuous homomorphisms over $\hat K$ with the same value $V(W)$ at $T$, so they agree on $\hat K[T]$, and so everywhere. Here $\|V(W)\| \ge \|V\| \ge 0$. The same argument works for $h \mapsto h(t)$ in the complete field $\hat F$, and for the rule $(\varphi_Wh)(t) = h(W(t))$, where $\nu(W(t)) \ge \|W\| \ge 0$.

3. The values are $\nu(\alpha_{\sigma\tau}) = \rho_\tau - \rho_\sigma > 0$ and $\nu(\beta_{\sigma\tau}) = \rho_\sigma - \rho_\sigma = 0$. We have $\alpha_{\sigma\tau}t_\tau + \beta_{\sigma\tau} = (x - c_\tau + c_\tau - c_\sigma)/d_\sigma = t_\sigma$, so part 2 gives $\iota_\tau(r_{\sigma\tau}h) = h(t_\sigma) = \iota_\sigma(h)$. By part 2, $r_{\tau\tau'} \circ r_{\sigma\tau} = \varphi_V$ with $V = \alpha_{\sigma\tau}(\alpha_{\tau\tau'}T + \beta_{\tau\tau'}) + \beta_{\sigma\tau}$, and a direct computation gives $V = (d_{\tau'}T + c_{\tau'} - c_\sigma)/d_\sigma = \alpha_{\sigma\tau'}T + \beta_{\sigma\tau'}$.

4. The inclusion follows from part 3. Each $A_\sigma$ is a subring, because $\iota_\sigma$ is a homomorphism, and the union of an increasing family of subrings is a subring. Finally $x = c_0 + d_0t_0 = \iota_0(c_0 + d_0T)$. $\square$

**Lemma 4.10.4 (a change of variable).** Let $W = \sum_kw_kT^k \in \hat K\langle T\rangle$ with $\nu(w_0) \ge 0$, $\nu(w_1) = 0$ and $\nu(w_k) > 0$ for $k \ge 2$. Then $\varphi_W$ is bijective, and $\|\varphi_W(h)\| = \|h\|$ for each $h$.

This statement is not in Lean.

*Proof.* The norm. Let $h \ne 0$. After a multiplication by a constant we can assume that $\|h\| = 0$. Write $h = h_N + h'$, where $h_N$ is a truncation of $h$ and $\|h'\| > 0$. Then $\|\varphi_W(h')\| > 0$, and the reduction of $\varphi_W(h_N) = h_N(W)$ is $\bar h(\bar w_0 + \bar w_1T)$, where the bar is the reduction. This polynomial is not zero, because $\bar h \ne 0$ and $\bar w_1 \ne 0$. So $\|\varphi_W(h)\| = 0$. In particular $\varphi_W$ is injective.

The map is onto. Let $V = (T - w_0)/w_1$. Then $\|V\| \ge 0$ and $P = V(W) = T + \sum_{k \ge 2}(w_k/w_1)T^k$. Let $\epsilon = \min_{k \ge 2}\nu(w_k) > 0$, with $\epsilon = \infty$ if $w_k = 0$ for each $k \ge 2$. The minimum exists because $\nu(w_k) \to \infty$. For each $k \ge 1$, $P^k - T^k = (P - T)\sum_{i < k}P^iT^{k - 1 - i}$ has the norm $\ge \epsilon$. So $\|\varphi_P(g) - g\| \ge \|g\| + \epsilon$ for each $g$. Let $g$ be given. Let $g_0 = g$ and $g_{i + 1} = g_i - \varphi_P(g_i)$. Then $\|g_i\| \ge \|g\| + i\epsilon$, so the sum $h = \sum_i\varphi_V(g_i)$ converges. By Lemma 4.10.3, part 2, $\varphi_W(\varphi_V(g_i)) = \varphi_P(g_i) = g_i - g_{i + 1}$, and so $\varphi_W(h) = \sum_i(g_i - g_{i + 1}) = g$. $\square$

**Lemma 4.10.5 (the value on small discs).** Let $h \in \hat K\langle T\rangle$, $h \ne 0$, and let $\sigma \ge 0$. Then there are $\tau \ge \sigma$ and $C \in \hat K^\times$ such that for each $\tau' \ge \tau$ we have $r_{\sigma\tau'}(h) = C(1 + \epsilon_{\tau'})$ with $\|\epsilon_{\tau'}\| > 0$. As a consequence:

1. $\iota_\sigma$ is injective, and $\nu(\iota_\sigma(h)) = \nu(C) = \|r_{\sigma\tau'}(h)\|$ for each $\tau' \ge \tau$.
2. $A$ is a field. It contains $\hat K(x)$, and it has the value group $\Gamma$.
3. For $a \in A_\sigma$ let $\|a\|_\sigma = \|h\|$, where $a = \iota_\sigma(h)$. Then $\nu(a) \ge \|a\|_\sigma$, the number $\|a\|_\tau$ is increasing in $\tau \ge \sigma$, and $\|a\|_\tau = \nu(a)$ for each large $\tau$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The case of a polynomial. Let $h = P \in \hat K[T]$, $P \ne 0$, and let $Q(Y) = P((Y - c_\sigma)/d_\sigma) \in \hat K[Y]$. For $\tau \ge \sigma$ we have $\alpha_{\sigma\tau}T + \beta_{\sigma\tau} = (c_\tau + d_\tau T - c_\sigma)/d_\sigma$, so
$$r_{\sigma\tau}(P) = Q(c_\tau + d_\tau T) = \sum_jQ^{[j]}(c_\tau)d_\tau^jT^j.$$
If $Q$ is constant, the claim holds with $C = Q$ and $\epsilon = 0$. Let $Q$ be not constant. By Lemma 4.10.2, part 4, each $Q^{[j]}(x)$ with $Q^{[j]} \ne 0$ is not zero; let $\psi_j$ be its value. By Lemma 4.10.2, part 5, and Lemma 4.5.9, part 1, for the finitely many $Q^{[j]} \ne 0$, there is $\tau_1$ with $\nu(Q^{[j]}(c_\tau)) = \psi_j$ for each $\tau \ge \tau_1$ and each such $j$. By Lemma 4.5.9, part 2, for $Q$, there are $\rho < \Lambda$ with $\rho \ge \lambda_Q$, $\rho \notin E_Q$, and $c' \in K$ with $\nu(x - c') = \rho$, because the values $\nu(x - c')$, $c' \in K$, are infinitely many in $[\lambda_Q, \Lambda)$. Then $\psi_j + j\rho \ge m_Q(\rho) = \nu(Q(c') - Q(x)) > \psi_0$ for each $j \ge 1$ with $Q^{[j]} \ne 0$. Choose $\tau \ge \tau_1$ with $\rho_\tau \ge \rho$. For $\tau' \ge \tau$ and $j \ge 1$ the coefficient $Q^{[j]}(c_{\tau'})d_{\tau'}^j$ has the value $\psi_j + j\rho_{\tau'} > \psi_0 = \nu(Q(c_{\tau'}))$, or it is zero. So $r_{\sigma\tau'}(P) = Q(c_{\tau'})(1 + \epsilon'_{\tau'})$ with $\|\epsilon'_{\tau'}\| > 0$. Let $C = Q(c_\tau)$. Both $Q(c_\tau)$ and $Q(c_{\tau'})$ differ from $Q(x)$ by an element of value $> \psi_0$, so $Q(c_{\tau'}) = C(1 + \delta)$ with $\nu(\delta) > 0$, and $r_{\sigma\tau'}(P) = C(1 + \delta)(1 + \epsilon'_{\tau'}) = C(1 + \epsilon_{\tau'})$ with $\|\epsilon_{\tau'}\| > 0$.

The general case. Take $a \in \hat K$ with $\nu(a) = \|h\|$, and let $h_1 = h/a = \sum_jb_jT^j$. Then $\|h_1\| = 0$. Let $s$ be the largest $j$ with $\nu(b_j) = 0$. Then $h_1$ is distinguished of degree $s$ in the sense of S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984, Section 5.2.1: $\nu(b_s) = \|h_1\|$ and $\nu(b_j) > \nu(b_s)$ for $j > s$. By the Weierstrass preparation theorem [ibid., Section 5.2.2, Theorem 1], $h_1 = U\omega$, where $\omega \in \hat K[T]$ is monic of degree $s$ with $\|\omega\| = 0$ and $U$ is a unit of $\hat K\langle T\rangle$. Then $\|U\| = 0$ and $\|U^{-1}\| = -\|U\| = 0$. The reductions of $U$ and $U^{-1}$ have the product $1$ in $k[T]$, so the reduction of $U$ is a nonzero constant. So $U = U_0(1 + \epsilon')$, where $U_0$ is the constant coefficient of $U$, $\nu(U_0) = 0$ and $\|\epsilon'\| > 0$. For each $\tau'$ we have $r_{\sigma\tau'}(U) = U_0(1 + r_{\sigma\tau'}(\epsilon'))$ with $\|r_{\sigma\tau'}(\epsilon')\| \ge \|\epsilon'\| > 0$. The case of a polynomial for $\omega$ gives $\tau$ and $C_\omega$. So $r_{\sigma\tau'}(h) = aU_0C_\omega(1 + \epsilon_{\tau'})$ with $\|\epsilon_{\tau'}\| > 0$ for $\tau' \ge \tau$.

1. By Lemma 4.10.3, $\iota_\sigma(h) = \iota_{\tau'}(r_{\sigma\tau'}(h)) = C(1 + \iota_{\tau'}(\epsilon_{\tau'}))$, and $\nu(\iota_{\tau'}(\epsilon_{\tau'})) \ge \|\epsilon_{\tau'}\| > 0$. So $\nu(\iota_\sigma(h)) = \nu(C) = \|r_{\sigma\tau'}(h)\|$. In particular $\iota_\sigma(h) \ne 0$.

2. Let $a = \iota_\sigma(h) \ne 0$. The element $1 + \epsilon_\tau$ is a unit of $\hat K\langle T\rangle$, with the inverse $\sum_i(-\epsilon_\tau)^i$. So $r_{\sigma\tau}(h)$ has an inverse $g$ in $\hat K\langle T\rangle$, and $\iota_\tau(g)a = \iota_\tau(g \cdot r_{\sigma\tau}(h)) = 1$. So $a^{-1} \in A$. By Lemma 4.10.3, part 4, $A$ contains $\hat K[x]$, so it contains $\hat K(x)$. The value group of $A \subseteq \hat F$ is $\Gamma$.

3. We have $\nu(a) \ge \|a\|_\sigma$ by Lemma 4.10.3, part 2, and $\|a\|_\tau = \|r_{\sigma\tau}(h)\| \ge \|h\|$, by part 3 of that lemma. The last claim is part 1. $\square$

**Lemma 4.10.6 ($A$ is henselian).** The field $A$ is henselian. So $L^h \subseteq A$ for each subfield $L$ of $A$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* We prove the Hensel property. Let $Q = \sum_iq_iV^i \in \mathcal{O}_A[V]$ and $a \in \mathcal{O}_A$ with $\nu(Q(a)) > 0$ and $\nu(Q'(a)) = 0$. If $Q(a) = 0$, take $V^* = a$. Let $Q(a) \ne 0$. By Lemma 4.10.5, part 3, there is $\tau$ such that the finitely many elements $q_i$, $a$ and $Q(a)$ lie in $A_\tau$ and have $\|\cdot\|_\tau = \nu(\cdot)$. Let $\tilde q_i$ and $\tilde a$ be their preimages under $\iota_\tau$, and let $\tilde Q = \sum_i\tilde q_iV^i$. Then $\tilde Q \in \mathcal{O}\langle T\rangle[V]$, $\tilde a \in \mathcal{O}\langle T\rangle$, $\iota_\tau(\tilde Q(\tilde a)) = Q(a)$, and $\|\tilde Q(\tilde a)\| = \nu(Q(a)) > 0$. Lemma 4.10.5 for $\tilde Q'(\tilde a)$, which is the preimage of $Q'(a) \ne 0$, gives $\tau'' \ge \tau$ and $C$ with $r_{\tau\tau''}(\tilde Q'(\tilde a)) = C(1 + \epsilon)$, $\|\epsilon\| > 0$ and $\nu(C) = \nu(Q'(a)) = 0$. The map $r_{\tau\tau''}$ is a ring homomorphism that does not decrease the norm. So we can replace $\tau$, $\tilde q_i$ and $\tilde a$ by $\tau''$, $r_{\tau\tau''}(\tilde q_i)$ and $r_{\tau\tau''}(\tilde a)$. Then $\tilde Q'(\tilde a) = C(1 + \epsilon)$ is a unit of $R = \mathcal{O}\langle T\rangle$: its inverse $C^{-1}\sum_i(-\epsilon)^i$ lies in $R$.

Newton's method in $R$. There is $G \in R[V, \Delta]$ with $\tilde Q(V + \Delta) = \tilde Q(V) + \tilde Q'(V)\Delta + \Delta^2G(V, \Delta)$, and there is $G_1 \in R[V, \Delta]$ with $\tilde Q'(V + \Delta) = \tilde Q'(V) + \Delta G_1(V, \Delta)$. Let $w_0 = \|\tilde Q(\tilde a)\| > 0$ and $a_0 = \tilde a$. Assume that $a_n \in R$, that $\tilde Q'(a_n)$ is a unit of $R$, and that $\|\tilde Q(a_n)\| \ge 2^nw_0$. Let $\Delta_n = -\tilde Q(a_n)\tilde Q'(a_n)^{-1}$ and $a_{n + 1} = a_n + \Delta_n$. Then $\|\Delta_n\| \ge 2^nw_0$, $\tilde Q(a_{n + 1}) = \Delta_n^2G(a_n, \Delta_n)$ has the norm $\ge 2^{n + 1}w_0$, and $\tilde Q'(a_{n + 1}) = \tilde Q'(a_n)(1 + \eta)$ with $\|\eta\| > 0$, so it is a unit of $R$. The sequence $(a_n)$ is a Cauchy sequence, and its limit $\tilde\alpha \in R$ has $\tilde Q(\tilde\alpha) = 0$ and $\|\tilde\alpha - \tilde a\| \ge w_0 > 0$. Let $V^* = \iota_\tau(\tilde\alpha)$. Then $Q(V^*) = 0$, $\nu(V^*) \ge 0$ and $\nu(V^* - a) \ge w_0 > 0$.

So $A$ has the Hensel property, and it is henselian [Kuh-book]. It is a subfield of $\Omega$ with the restriction of $\nu$, so it contains $L^h$ for each subfield $L$ of $A$. $\square$

### Hasse derivatives and a $p$-basis

On $\hat K\langle T\rangle$ let $D^{(k)}(\sum_jb_jT^j) = \sum_j\binom{j}{k}b_jT^{j - k}$. On $\hat K[T]$ these are the Hasse derivatives. For $a = \iota_\sigma(h) \in A_\sigma$ let $D^{(k)}a = d_\sigma^{-k}\iota_\sigma(D^{(k)}h)$, and let $\partial = D^{(1)}$.

**Lemma 4.10.7 (Hasse derivatives on $A$).**

1. $D^{(k)}$ is $\hat K$-linear and continuous on $\hat K\langle T\rangle$, with $\|D^{(k)}h\| \ge \|h\|$, and these rules hold: (H1) $D^{(i)}D^{(j)} = \binom{i + j}{i}D^{(i + j)}$; (H2) $D^{(k)}(gh) = \sum_{i + j = k}D^{(i)}g\,D^{(j)}h$; (H3) $D^{(k)}(g^p) = 0$ if $p \nmid k$, and $D^{(pk)}(g^p) = (D^{(k)}g)^p$; (H4) $D^{(k)}(h(\alpha T + \beta)) = \alpha^k(D^{(k)}h)(\alpha T + \beta)$ for $\alpha, \beta \in \hat K$ with $\nu(\alpha), \nu(\beta) \ge 0$.
2. $D^{(k)}a$ does not depend on $\sigma$, so $D^{(k)}$ is a map from $A$ to $A$ that maps $A_\sigma$ to $A_\sigma$. The rules (H1), (H2) and (H3) hold on $A$, $D^{(k)}$ is zero on $\hat K$ for $k \ge 1$, and $D^{(k)}((x - c)^n) = \binom{n}{k}(x - c)^{n - k}$ for $c \in \hat K$. On $\hat K(x)$ the maps $D^{(k)}$ are the Hasse derivatives with respect to $x$. In particular $\partial$ is a derivation of $A$ with $\partial x = 1$ and $\partial(A^p) = 0$.
3. $\nu(D^{(k)}a) \ge \|a\|_\sigma - k\rho_\sigma$ for $a \in A_\sigma$.
4. ($p$-independence.) Let $c \in \hat K$, and let $g_{e,j} \in A$ for $e \in E$ and $0 \le j < p$, with $\sum_{e,j}u^e(x - c)^jg_{e,j}^p = 0$. Then $g_{e,j} = 0$ for each $e$ and $j$.

This statement is not in Lean.

*Proof.* 1. The binomial coefficients lie in the prime field, so $\|D^{(k)}h\| \ge \|h\|$, and $D^{(k)}$ is continuous. The rules hold on $\hat K[T]$, by the identities $h(T + S) = \sum_k(D^{(k)}h)(T)S^k$, $(gh)(T + S) = g(T + S)h(T + S)$, $g^p(T + S) = \sum_j((D^{(j)}g)(T))^pS^{pj}$ and $h(\alpha(T + S) + \beta) = \sum_k(D^{(k)}h)(\alpha T + \beta)\alpha^kS^k$. Both sides of each rule are continuous in $g$ and $h$, by Lemma 4.10.3, part 2, and because $g \mapsto g^p$ is additive with $\|g^p\| = p\|g\|$. So the rules hold on $\hat K\langle T\rangle$, by density.

2. Let $\sigma < \tau$ and $a = \iota_\sigma(h)$. Then $a = \iota_\tau(r_{\sigma\tau}h)$, and by (H4) with $\alpha = \alpha_{\sigma\tau} = d_\tau/d_\sigma$,
$$d_\tau^{-k}\iota_\tau(D^{(k)}r_{\sigma\tau}h) = d_\tau^{-k}\alpha^k\iota_\tau(r_{\sigma\tau}D^{(k)}h) = d_\sigma^{-k}\iota_\sigma(D^{(k)}h).$$
Since $\iota_\sigma$ is injective (Lemma 4.10.5), the preimage $h$ is unique, and $D^{(k)}a$ is well defined. The rules (H1) to (H3) on $A$ follow from part 1, because $\iota_\sigma$ is a ring homomorphism and the factors $d_\sigma^{-k}$ match: for example $D^{(i)}D^{(j)}a = d_\sigma^{-i - j}\iota_\sigma(D^{(i)}D^{(j)}h)$. A constant $b \in \hat K$ is $\iota_\sigma(b)$, so $D^{(k)}b = 0$ for $k \ge 1$. We have $(x - c)^n = \iota_\sigma(P^n)$ with $P = d_\sigma T + c_\sigma - c$, and $D^{(k)}(P^n) = \binom{n}{k}d_\sigma^kP^{n - k}$, so $D^{(k)}((x - c)^n) = \binom{n}{k}(x - c)^{n - k}$. So the $D^{(k)}$ are the Hasse derivatives on $\hat K[x]$. Let $g \in \hat K(x)$, $g = P_1/Q_1$ with $P_1, Q_1 \in \hat K[x]$ and $Q_1 \ne 0$. By (H2), $\sum_{i + j = k}D^{(i)}g\,D^{(j)}Q_1 = D^{(k)}P_1$. This determines $D^{(k)}g$ by induction on $k$, and the Hasse derivatives of rational functions satisfy the same equations. So they agree on $\hat K(x)$. The last claims are (H2) and (H3) for $k = 1$.

3. $\nu(D^{(k)}a) \ge \|d_\sigma^{-k}D^{(k)}h\| \ge -k\rho_\sigma + \|h\|$.

4. Assume that some $g_{e,j}$ is not zero, and let $J$ be the largest $j$ with $g_{e,J} \ne 0$ for some $e$. By part 2, $\partial(bw^p) = \partial(b)w^p$ for $b, w \in A$, and $\partial u^e = 0$. So
$$0 = \partial^J\Big(\sum_{e,j}u^e(x - c)^jg_{e,j}^p\Big) = \sum_{e,j}u^eg_{e,j}^p\,\partial^J(x - c)^j = J!\sum_eu^eg_{e,J}^p,$$
because $\partial^J(x - c)^j = 0$ for $j < J$ and $\partial^J(x - c)^J = J!$. Since $J < p$, $J! \ne 0$ in $k$. The field $A$ has the value group $\Gamma$, so (V) gives $g_{e,J} = 0$ for each $e$. This contradicts the choice of $J$. $\square$

**Lemma 4.10.8 (a $p$-basis).** Let $N \subseteq \Omega$ be a field that is separable algebraic over $K(x)$, and let $c \in K$. Then the $p^{m + 1}$ elements $u^e(x - c)^j$, $e \in E$, $0 \le j < p$, are a basis of $N$ over $N^p$.

This statement is not in Lean.

*Proof.* Let $t = x - c$. Then $K(x) = K(t)$, and $t$ is transcendental over $K$ by Lemma 4.10.2, part 4. By Lemma 4.5.2, parts 1 and 2, $[K : K^p] = p^m$ with the basis $u^e$, $e \in E$. We have $K(t)^p = K^p(t^p)$. The element $t$ is not in $K(t^p)$: if $tB(t^p) = A_1(t^p)$ with polynomials $A_1, B$ and $B \ne 0$, the degree in $t$ of the left side is $1$ modulo $p$ and the degree of the right side is $0$ modulo $p$. So $[K(t) : K(t^p)] = p$. The $u^e$ span $K(t^p)$ over $K^p(t^p)$, and they are linearly independent over it: a relation $\sum_eu^eA_e(t^p) = 0$ with $A_e \in K^p[Y]$ gives a relation over $K^p$ for each coefficient, because $t^p$ is transcendental over $K$. So $[K(t^p) : K^p(t^p)] = p^m$ and $[K(t) : K(t)^p] = p^{m + 1}$. The monomials $u^et^j$ span $K(t)$ over $K^p(t^p)$, because $K(t) = K^p(t^p)[u_1, \dots, u_m, t]$ and each of these generators has its $p$-th power in $K^p(t^p)$. So they are a basis.

Let $N' \subseteq N$ be a finite extension of $K(t)$, of degree $d$. The field $N'$ is separable over $N'^pK(t)$ and purely inseparable over it, so $N' = N'^pK(t)$, and the monomials span $N'$ over $N'^p$. The Frobenius map is an isomorphism from $N'$ to $N'^p$ that maps $K(t)$ to $K(t)^p$, so $[N'^p : K(t)^p] = d$. So $[N' : N'^p] \cdot d = [N' : K(t)^p] = d \cdot p^{m + 1}$, and $[N' : N'^p] = p^{m + 1}$. So the monomials are a basis of $N'$ over $N'^p$. The field $N$ is the union of such fields $N'$, and each relation and each element involves only finitely many elements. So the monomials are a basis of $N$ over $N^p$. $\square$

**Proposition 4.10.9 (the henselization in $A$).** Let $L = K_0(x)$.

1. $L^h = K(x)^h$, and $L^h \subseteq A$.
2. Each element of $A$ that is algebraic over $L$ lies in $L^h$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* 1. The field $L^h$ is henselian and contains $K_0$, so it contains $K$ and $K(x)$, and so $K(x)^h \subseteq L^h$. Conversely $K(x)^h$ contains $L$, so it contains $L^h$. Lemma 4.10.6 gives $L^h \subseteq A$.

2. First, $K_0[x]$ is dense in $A$. Let $a = \iota_\sigma(h) \in A_\sigma$ and a bound $N_1$ be given. Take a truncation $h_N$ of $h$ with $\|h - h_N\| > N_1$. Then $\nu(a - \iota_\sigma(h_N)) > N_1$, and $\iota_\sigma(h_N) = P(x)$ with $P(Y) = h_N((Y - c_\sigma)/d_\sigma) = \sum_ip_iY^i \in \hat K[Y]$. Since $K_0$ is dense in $\hat K$, there are $p'_i \in K_0$ with $\nu(p_i - p'_i) + i\nu(x) > N_1$. Then $P'(Y) = \sum_ip'_iY^i$ has $\nu(P(x) - P'(x)) > N_1$.

Let $H = L^h$, and let $b \in A$ be algebraic over $L$ with $b \notin H$. As in the proof of Lemma 4.10.2, part 3, there is $b' \in H(b) \setminus H$ that is separable over $H$ or has $b'^p \in H$. Here $H(b) \subseteq A$.

The separable case. Let $\kappa'$ be the largest value $\nu(b' - \alpha')$ over the conjugates $\alpha' \ne b'$ of $b'$ over $H$. Take $\beta \in K_0[x] \subseteq H$ with $\nu(b' - \beta) > \kappa'$. Lemma 4.10.1 gives $H(b') \subseteq H(\beta) = H$. This is a contradiction.

The case $b'^p \in H$. The field $H$ is separable algebraic over $K(x)$. By Lemma 4.10.8 for $N = H$ and $c = 0$, $b'^p = \sum_{e,j}u^ex^jh_{e,j}^p$ with $h_{e,j} \in H$. Then $(b' - h_{0,0})^p + \sum_{(e,j) \ne (0,0)}u^ex^j(-h_{e,j})^p = 0$ in $A$. Lemma 4.10.7, part 4, gives $b' = h_{0,0} \in H$. This is a contradiction. $\square$

For $x = y$ we get $M = K_0(y)^h = K(y)^h \subseteq A$, and the elements of $A$ that are algebraic over $K_0(y)$ are the elements of $M$.

### The normalization

From now on until Lemma 4.10.11 we take $x = y$. The field $M$ is separable algebraic over $K(y)$. So for $c \in K$ and $g \in M$, Lemma 4.10.8 gives one family $g_{e,j} \in M$ with
$$g = \sum_{e \in E,\ 0 \le j < p}u^e(y - c)^jg_{e,j}^p.$$

**Definition 4.10.10 (the normalization in $M$).** For $c \in K$ and $g \in M$ let $\pi_c(g) = g_{0,0}$ and $N_cg = g - \pi_c(g)^p$. We call $N_cg$ the *normalization of $g$ at the center $c$*.

**Lemma 4.10.11 (the normalized step).** Let $c \in K$.

1. Let $z' = z - \pi_c(f)$. Then $z' \in F^h$, $z'^p = N_cf \in M$, $F^h = M(z')$, and $z' \notin M$.
2. $\partial f \ne 0$. So $f \notin \hat K$.
3. If $f = P(y)$ with $P \in K[Y]$, then $\pi_c(f) = r_0 + R_c(y)$, where $R_c$ is the polynomial of Definition 4.8.1 for $P$ and $r_0^p$ is the part of the class $0$ of $P(c)$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* 1. We have $\pi_c(f) \in M \subseteq F^h$, so $z' \in F^h$ and $M(z') = M(z) = F^h$. The Frobenius map is additive, so $z'^p = f - \pi_c(f)^p = N_cf$. The field $M = F_0^h$ is separable algebraic over $F_0$, and $z$ is purely inseparable over $F_0$. An element of $M$ that is purely inseparable over $F_0$ lies in $F_0$. Since $z \notin F_0$, we get $z \notin M$, and so $z' \notin M$.

2. Write $f = \sum_{e,j}u^e(y - c)^jf_{e,j}^p$ as above. By Lemma 4.10.7, part 2, $\partial f = \sum_e\sum_{j' = 0}^{p - 2}u^e(y - c)^{j'}((j' + 1)f_{e,j' + 1})^p$, because $j' + 1$ lies in the prime field. If $\partial f = 0$, then Lemma 4.10.7, part 4, gives $f_{e,j} = 0$ for $j \ge 1$. Then $(z - f_{0,0})^p + \sum_{e \ne 0}u^e(-f_{e,0})^p = 0$ in $F^h$, which has the value group $\Gamma$, and (V) gives $z = f_{0,0} \in M$. This contradicts part 1. Since $\partial$ is zero on $\hat K$, $f \notin \hat K$.

3. The Taylor formula gives $P(y) = \sum_kP^{[k]}(c)(y - c)^k$, a finite sum. Write $P^{[k]}(c) = \sum_eu^e\theta_{k,e}^p$ by (P), and write $k = pi + j$ with $0 \le j < p$. Then $P(y) = \sum_{e,j}u^e(y - c)^j(\sum_i\theta_{pi + j,e}(y - c)^i)^p$, and the elements $\sum_i\theta_{pi + j,e}(y - c)^i$ lie in $K[y] \subseteq M$. By the uniqueness in Lemma 4.10.8, $\pi_c(f) = \sum_i\theta_{pi,0}(y - c)^i$. Here $\theta_{0,0} = r_0$, and $\theta_{pi,0} = r_{pi}$ for $i \ge 1$ in the notation of Definition 4.8.1. $\square$

In part 3 the element $z'$ differs from the element $z - R_c(y)$ of Theorem 4.8.3 by the constant $r_0 \in K$. A constant does not change the Hasse derivatives of an order $k \ge 1$.

### Expansions, stability and the cone theorem in $A$

In this part $x$ is again an element of $\hat F \setminus K$ with $\Lambda(x) < \infty$, as in the setting, with a fixed disc system.

**Lemma 4.10.12 (expansions).** Let $\sigma \ge 0$ and $c \in \hat K$ with $\nu(x - c) \ge \rho_\sigma$.

1. Let $(b_k)_{k \ge 0}$ be a family in $\hat K$ with $\nu(b_k) + k\rho_\sigma \to \infty$. Then $\sum_kb_k(x - c)^k$ converges in $\hat F$, its sum $a$ lies in $A_\sigma$, and $\|a\|_\sigma = \min_k(\nu(b_k) + k\rho_\sigma)$.
2. Each $a \in A_\sigma$ is the sum $\sum_ka_k(c)(x - c)^k$ of such a family. Two families $(b_k)$ and $(b'_k)$ with $\nu(b_k) + k\rho_\tau \to \infty$ and $\nu(b'_k) + k\rho_{\tau'} \to \infty$, where $\rho_\tau, \rho_{\tau'} \le \nu(x - c)$, that have the same sum are equal. So the coefficients $a_k(c)$ do not depend on $\sigma$. We write $a(c) = a_0(c)$.
3. $D^{(k)}a = \sum_{j \ge k}\binom{j}{k}a_j(c)(x - c)^{j - k}$, and $(D^{(k)}a)(c) = a_k(c)$. If $D^{(k)}a = 0$, then $a_k(c) = 0$.
4. Let $c' \in \hat K$ with $\nu(x - c') \ge \rho_\sigma$. Then $a_k(c') = \sum_{j \ge k}\binom{j}{k}a_j(c)(c' - c)^{j - k}$, and the series converges in $\hat K$.
5. The maps $a \mapsto a_k(c)$ are $\hat K$-linear, $b(c) = b$ for $b \in \hat K$, and $a_k(c) = P^{[k]}(c)$ if $a = P(x)$ with $P \in \hat K[X]$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $\beta = (c - c_\sigma)/d_\sigma$. Then $\nu(c - c_\sigma) \ge \min(\nu(c - x), \nu(x - c_\sigma)) \ge \rho_\sigma$, so $\nu(\beta) \ge 0$, and $(x - c)/d_\sigma = t_\sigma - \beta$ has the value $\ge 0$.

1. Each term $b_k(x - c)^k$ has the value $\ge \nu(b_k) + k\rho_\sigma$, which tends to $\infty$. So the series converges, also when $\nu(x - c) = \rho_\sigma$. Let $H = \sum_kb_kd_\sigma^kT^k$. Then $H \in \hat K\langle T\rangle$ and $\|H\| = \min_k(\nu(b_k) + k\rho_\sigma)$. Let $h = \varphi_{T - \beta}(H)$. By Lemma 4.10.3, part 2, $\iota_\sigma(h) = H(t_\sigma - \beta) = \sum_kb_k(x - c)^k = a$, and by Lemma 4.10.4, $\|h\| = \|H\|$.

2. Let $a = \iota_\sigma(h)$, and let $H = \varphi_{T + \beta}(h) = \sum_kB_kT^k$. By Lemma 4.10.3, part 2, $\varphi_{T - \beta} \circ \varphi_{T + \beta} = \varphi_V$ with $V = (T - \beta) + \beta = T$, so $\varphi_{T - \beta}(H) = h$. Let $a_k(c) = B_kd_\sigma^{-k}$. Then $\nu(a_k(c)) + k\rho_\sigma = \nu(B_k) \to \infty$, and part 1 gives $\sum_ka_k(c)(x - c)^k = \iota_\sigma(h) = a$. For the uniqueness, let $e_k = b_k - b'_k$, and let $\tau''$ be the larger of $\tau$ and $\tau'$. Then $\nu(e_k) + k\rho_{\tau''} \to \infty$, $\rho_{\tau''} \le \nu(x - c)$, and $\sum_ke_k(x - c)^k = 0$. By part 1 for $\tau''$, the element $0$ of $A_{\tau''}$ has $\|0\|_{\tau''} = \min_k(\nu(e_k) + k\rho_{\tau''})$. Since $\iota_{\tau''}$ is injective, $\|0\|_{\tau''} = \infty$, and $e_k = 0$ for each $k$.

3. With $H$ and $h$ as in part 2, $h = H(T - \beta)$, so (H4) with $\alpha = 1$ gives $D^{(k)}h = (D^{(k)}H)(T - \beta)$. So $\iota_\sigma(D^{(k)}h) = (D^{(k)}H)((x - c)/d_\sigma) = \sum_j\binom{j}{k}B_jd_\sigma^{-(j - k)}(x - c)^{j - k}$, and after the multiplication by $d_\sigma^{-k}$ we get the formula. The family $a'_i = \binom{i + k}{k}a_{i + k}(c)$ has $\nu(a'_i) + i\rho_\sigma \ge \nu(a_{i + k}(c)) + (i + k)\rho_\sigma - k\rho_\sigma \to \infty$. By part 2 it is the expansion of $D^{(k)}a$ at $c$, so $(D^{(k)}a)(c) = a'_0 = a_k(c)$. If $D^{(k)}a = 0$, its expansion is zero.

4. We have $(x - c)^j = \sum_{i \le j}\binom{j}{i}(c' - c)^{j - i}(x - c')^i$, and $\nu(c' - c) \ge \rho_\sigma$. So the family $a_j(c)\binom{j}{i}(c' - c)^{j - i}(x - c')^i$, $i \le j$, has values $\ge \nu(a_j(c)) + j\rho_\sigma$, which tend to $\infty$ with $j$, uniformly in $i$. In the complete field $\hat F$ such a family is summable, and we can sum it in each order. Let $A_i = \sum_{j \ge i}\binom{j}{i}a_j(c)(c' - c)^{j - i} \in \hat K$. Then $a = \sum_iA_i(x - c')^i$, and $\nu(A_i) + i\rho_\sigma \ge \min_{j \ge i}(\nu(a_j(c)) + j\rho_\sigma) \to \infty$. By part 2, $A_i = a_i(c')$.

5. This follows from the uniqueness in part 2 and from the Taylor formula for $P$. $\square$

By part 3, $a_k(c) = (D^{(k)}a)(c)$. From now on we write $g_k = D^{(k)}g$ for $g \in A$, and the expansion of $g$ at $c$ is $g = \sum_kg_k(c)(x - c)^k$. For $g \in A$ let $L(g) = \{k \ge 1 : g_k \ne 0\}$, and for $k \in L(g)$ let $\varphi_k = \nu(g_k)$ and let $\gamma_ku^{\mu_k}$ be the leading term of $g_k$ (Lemma 4.5.7). If $g = P(x)$ with $P \in \hat K[X]$, then $g_k = P^{[k]}(x)$, and these are the data of Section 4.5.

**Lemma 4.10.13 (stability).** Let $g \in A$, $g \ne 0$. There is $\sigma$ with $g \in A_\sigma$ such that, with $\lambda_g = \rho_\sigma$, each $c \in \hat K$ with $\nu(x - c) \ge \lambda_g$ has $\nu(g(c) - g) > \nu(g)$. Then $\nu(g(c)) = \nu(g)$, and $g(c)$ and $g$ have the same leading term.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $g = \iota_{\sigma'}(h)$. Lemma 4.10.5 gives $\sigma \ge \sigma'$ and $C$ with $r_{\sigma'\sigma}(h) = C(1 + \epsilon)$ and $\|\epsilon\| > 0$. So $g = C(1 + e)$ with $e = \iota_\sigma(\epsilon) \in A_\sigma$, $\|e\|_\sigma > 0$, and $\nu(g) = \nu(C)$. Let $c \in \hat K$ with $\nu(x - c) \ge \rho_\sigma$. By Lemma 4.10.12, parts 1 and 2, the expansion of $e$ at $c$ has $\min_k(\nu(e_k(c)) + k\rho_\sigma) = \|e\|_\sigma > 0$. So $\nu(e(c)) > 0$ and $\nu(e - e(c)) \ge \|e\|_\sigma > 0$. By part 5 of that lemma, $g(c) = C(1 + e(c))$, and $g - g(c) = C(e - e(c))$ has the value $\ge \nu(C) + \|e\|_\sigma > \nu(g)$. The leading terms are those of Lemma 4.5.7 in $\hat F$. $\square$

**Lemma 4.10.14 (the Taylor formula).** Let $g \in A_{\sigma_0}$ and $\ell = \|g\|_{\sigma_0}$.

1. For $c \in \hat K$ with $\nu(x - c) \ge \rho_{\sigma_0}$, $g(c) - g = \sum_{k \ge 1}g_k(c - x)^k$, and the series converges.
2. $\varphi_k \ge \ell - k\rho_{\sigma_0}$ for $k \in L(g)$, and $\nu(g_k(c)) \ge \ell - k\rho_{\sigma_0}$ for $c$ as in part 1.
3. $L(g)$ is empty if and only if $g \in \hat K$.
4. Let $g \notin \hat K$, and let $\rho_{\sigma_0} < \rho' < \Lambda$. For $\rho \in [\rho', \Lambda)$ let $m_g(\rho) = \inf_{k \in L(g)}(\varphi_k + k\rho)$. Then the infimum is a minimum over a finite set $J \subseteq L(g)$ that does not depend on $\rho$, the function $m_g$ is strictly increasing on $[\rho', \Lambda)$, and there is a finite set $Z \subseteq [\rho', \Lambda)$ such that $\nu(g(c) - g) \ge m_g(\nu(x - c))$ for each $c \in \hat K$ with $\nu(x - c) \in [\rho', \Lambda)$, with equality when $\nu(x - c) \notin Z$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* 1. By Lemma 4.10.12, part 3, $g_k = \sum_{j \ge k}\binom{j}{k}g_j(c)(x - c)^{j - k}$. The family $\binom{j}{k}g_j(c)(x - c)^{j - k}(c - x)^k$, $1 \le k \le j$, has values $\ge \nu(g_j(c)) + j\rho_{\sigma_0}$, which tend to $\infty$ with $j$. So it is summable, and
$$\sum_{k \ge 1}g_k(c - x)^k = \sum_{j \ge 1}g_j(c)(x - c)^j\sum_{k = 1}^j\binom{j}{k}(-1)^k = -\sum_{j \ge 1}g_j(c)(x - c)^j = g(c) - g,$$
because $\sum_{k = 0}^j\binom{j}{k}(-1)^k = 0$ for $j \ge 1$.

2. The first claim is Lemma 4.10.7, part 3. The second claim follows from Lemma 4.10.12, part 1, for the expansion at $c$, which has $\min_k(\nu(g_k(c)) + k\rho_{\sigma_0}) = \ell$.

3. If $g \in \hat K$, then $g_k = 0$ for $k \ge 1$ by Lemma 4.10.7, part 2. If $g_k = 0$ for each $k \ge 1$, part 1 with $c = c_{\sigma_0}$ gives $g = g(c) \in \hat K$.

4. Fix $j_0 \in L(g)$. For $k \in L(g)$ and $\rho \ge \rho'$, part 2 gives $\varphi_k + k\rho \ge \ell + k(\rho' - \rho_{\sigma_0})$. Let $J$ be the set of the $k \in L(g)$ with $\ell + k(\rho' - \rho_{\sigma_0}) \le \varphi_{j_0} + j_0\Lambda$. It is finite, because $\rho' > \rho_{\sigma_0}$, and it contains $j_0$, because $\ell + j_0(\rho' - \rho_{\sigma_0}) \le \varphi_{j_0} + j_0\rho' < \varphi_{j_0} + j_0\Lambda$. For $\rho \in [\rho', \Lambda)$ we have
$$\min_{k \in J}(\varphi_k + k\rho) \le \varphi_{j_0} + j_0\rho < \varphi_{j_0} + j_0\Lambda < \varphi_k + k\rho \quad \text{for each } k \in L(g) \setminus J.$$
So $m_g(\rho)$ is the minimum over $J$. The functions $\rho \mapsto \varphi_k + k\rho$, $k \in J$, are lines with distinct slopes. Let $Z$ be the finite set of the points of $[\rho', \Lambda)$ where two of them meet. The function $m_g$ is a minimum of finitely many strictly increasing functions, so it is strictly increasing. Let $c \in \hat K$ with $\rho = \nu(x - c) \in [\rho', \Lambda)$. The term of index $k$ in part 1 has the value $\varphi_k + k\rho$. So the value of the sum is $\ge m_g(\rho)$. Let $\rho \notin Z$. Then one index of $J$ has the least value $m_g(\rho)$, and the other indices of $J$ have larger values. The terms with $k \notin J$ have values $\ge \ell + k(\rho - \rho_{\sigma_0})$, which tend to $\infty$, and each of them is $> \varphi_{j_0} + j_0\Lambda > m_g(\rho)$. So their sum has a value $> m_g(\rho)$, and $\nu(g(c) - g) = m_g(\rho)$. $\square$

**Lemma 4.10.15 (the dominant index).** Let $g \in A_{\sigma_0} \setminus \hat K$, $\ell = \|g\|_{\sigma_0}$ and $\delta = (\Lambda - \rho_{\sigma_0})/2$.

1. Let $k \in L(g)$, and let $0 < i < k$ with $\binom{k}{i} \not\equiv 0 \bmod p$. Then $i \in L(g)$ and $\varphi_i + i\Lambda < \varphi_k + k\Lambda$.
2. The function $k \mapsto \varphi_k + k\Lambda$ on $L(g)$ has a minimum $m_*$, and it has this minimum only at finitely many indices. Let $k_*$ be the largest of them. Then $k_*$ is a power of $p$, and $p^0 = 1$ is allowed.
3. There is $\kappa_0$ with $0 < \kappa_0 \le \delta$ such that $\varphi_{k_*} + k_*\lambda < \varphi_k + k\lambda$ for each $\lambda$ with $\Lambda - \kappa_0 < \lambda < \Lambda$ and each $k \in L(g)$ with $k \ne k_*$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

We call $k_*$ the *dominant index* of $g$, and we say that *the linear term is dominant* if $k_* = 1$. We write $\gamma_*$, $\mu_*$ and $\varphi_*$ for $\gamma_{k_*}$, $\mu_{k_*}$ and $\varphi_{k_*}$, so $m_* = \varphi_* + k_*\Lambda$.

*Proof.* 1. By (H1), $D^{(k - i)}g_i = \binom{k}{i}g_k \ne 0$. So $g_i \ne 0$, and $g_i \notin \hat K$ by Lemma 4.10.14, part 3. Let $h = g_i \in A_{\sigma_0}$. The index $k - i$ lies in $L(h)$, and $\nu(h_{k - i}) = \varphi_k$, because $\binom{k}{i}$ is a nonzero element of the prime field. Let $\lambda_h$ be as in Lemma 4.10.13, take $\rho'$ with $\max(\lambda_h, \rho_{\sigma_0}) < \rho' < \Lambda$, and let $Z$ be the finite set of Lemma 4.10.14, part 4, for $h$ and $\rho'$. The values $\nu(x - c)$, $c \in K$, are infinitely many in $[\rho', \Lambda)$, so there is $c \in K$ with $\rho = \nu(x - c) \in [\rho', \Lambda) \setminus Z$. Then
$$\varphi_k + (k - i)\rho \ge m_h(\rho) = \nu(h(c) - h) > \nu(h) = \varphi_i,$$
by Lemmas 4.10.14 and 4.10.13. Since $\rho < \Lambda$, we get $\varphi_k + (k - i)\Lambda > \varphi_i$.

2. By Lemma 4.10.14, part 2, $\varphi_k + k\Lambda \ge \ell + k(\Lambda - \rho_{\sigma_0})$, and this tends to $\infty$. The set $L(g)$ is not empty. So for one $k_1 \in L(g)$ only finitely many $k \in L(g)$ have $\varphi_k + k\Lambda \le \varphi_{k_1} + k_1\Lambda$, and the minimum exists and is attained at finitely many indices. Let $k \in L(g)$ be not a power of $p$. As in the proof of Lemma 4.5.10, the theorem of Lucas gives $i = p^j < k$ with $\binom{k}{i} \not\equiv 0 \bmod p$, and part 1 shows that $k$ is not a minimum.

3. Let $L_1$ be the set of the $k \in L(g)$ with $\varphi_k + k(\Lambda - \delta) \le m_*$. By Lemma 4.10.14, part 2, $\varphi_k + k(\Lambda - \delta) \ge \ell + k\delta$, so $L_1$ is finite. For $k \in L(g) \setminus L_1$ and $\Lambda - \delta < \lambda < \Lambda$ we have $\varphi_k + k\lambda > \varphi_k + k(\Lambda - \delta) > m_* > \varphi_* + k_*\lambda$. Let $k \in L_1$ with $k \ne k_*$. If $\varphi_k + k\Lambda = m_*$, then $k < k_*$, and $(\varphi_k + k\lambda) - (\varphi_* + k_*\lambda) = (k_* - k)(\Lambda - \lambda) > 0$ for each $\lambda < \Lambda$. If $\varphi_k + k\Lambda > m_*$, there is $\kappa_k > 0$ such that the strict inequality holds for $\Lambda - \kappa_k < \lambda < \Lambda$, by continuity. Let $\kappa_0$ be the least of $\delta$ and the numbers $\kappa_k$. $\square$

**Theorem 4.10.16 (the cone theorem in $A$).** Let $g \in A \setminus \hat K$ and $w \in \hat F$ with $w^p = g$. Assume that the linear term of $g$ is not dominant, so that $k_* = p^a$ with $a \ge 1$. Then the leading term $\gamma_*u^{\mu_*}$ of $g_{k_*}$ is a $p$-th power: $\mu_* \in p\mathbb{Z}^m$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* We follow the proof of Theorem 4.5.14, and we say what changes. Let $g \in A_{\sigma_0}$, $\ell = \|g\|_{\sigma_0}$, and let $\delta$ and $\kappa_0$ be as in Lemma 4.10.15. Assume that $\mu_* \notin p\mathbb{Z}^m$. We derive a contradiction.

Step 0 (a finite set of indices). Let $L_0$ be the set of the $k \in L(g)$ with $\ell + k\delta \le m_*$. It is finite. It contains $k_*$, because $m_* = \varphi_* + k_*\Lambda \ge \ell + k_*(\Lambda - \rho_{\sigma_0}) = \ell + 2k_*\delta$. Let $c \in \hat K$ with $\nu(x - c) \ge \rho_{\sigma_0}$, and let $\lambda \ge \Lambda - \delta$. By Lemma 4.10.14, part 2, each $k \ge 1$ with $k \notin L_0$ has
$$\nu(g_k(c)) + k\lambda \ge \ell + k(\lambda - \rho_{\sigma_0}) \ge \ell + k\delta > m_*, \qquad (*)$$
where $g_k(c) = 0$ if $k \notin L(g)$, by Lemma 4.10.12, part 3. The lower bounds $\ell + k\delta$ tend to $\infty$.

The constants. For $k \in L_0$ let $\Delta_k = \varphi_k + k\Lambda - m_* \ge 0$. Let $\varphi'_k = \nu(g_k - \gamma_ku^{\mu_k})$ when $g_k \ne \gamma_ku^{\mu_k}$, so $\varphi'_k > \varphi_k$. Let $\omega_0 > 0$ be smaller than each difference $\varphi'_k - \varphi_k$, $k \in L_0$, and let $\omega_0 = 1$ if no $\varphi'_k$ is defined. Let $\kappa > 0$ with these properties: (a) $\kappa < \kappa_0$; (b) $\Lambda - \kappa \ge \lambda_h$ for the elements $h = g_k \ne 0$ and $h = g_k - \gamma_ku^{\mu_k} \ne 0$, $k \in L_0$, with $\lambda_h$ as in Lemma 4.10.13; (c) $k\kappa < \Delta_k$ for each $k \in L_0$ with $\Delta_k > 0$; (d) $k\kappa < \omega_0$ for each $k \in L_0$. These are finitely many conditions. Since $\kappa < \kappa_0 \le \delta$, we have $\Lambda - \kappa > \Lambda - \delta > \rho_{\sigma_0}$.

Step 1 (a center near $x$). By Lemma 4.5.8 there is $n_0 \in X$ with $s(n_0) > \Lambda - \kappa$. Let $c_0 = c_{n_0} \in K_0$ and $\tau_k = g_k(c_0)$ for $k \ge 0$, with $g_0 = g$. For $k \in L_0$, Lemma 4.10.13 and condition (b) show that $\tau_k$ has the leading term $\gamma_ku^{\mu_k}$, and that $\tau_k - \gamma_ku^{\mu_k} = (g_k - \gamma_ku^{\mu_k})(c_0)$ has the value $\varphi'_k > \varphi_k + \omega_0$ or is zero. So each term of the series $\tau_k \in \hat K$ other than the leading term has a value $> \varphi_k + \omega_0$. Let $X_1 = \{n \in X : s(n) \ge s(n_0)\}$. It is infinite. For $n \in X_1$ let $\eta_n = c_n - c_0$, the sum of the terms $x_{n'}u^{n'}$ with $n' \in X_1$ and $s(n') < s(n)$. Lemma 4.10.12, part 4, gives
$$g(c_n) = \sum_{k \ge 0}\tau_k\eta_n^k,$$
a series that converges in $\hat K$.

Step 2 (one coefficient). Let $n \in X_1$, $v_n = \mu_* + k_*n$ and $\xi_n = x - c_n$. We have $s(v_n) = \varphi_* + k_*s(n) < m_*$. By Lemma 4.10.12, part 2, $w^p - g(c_n) = \sum_{k \ge 1}g_k(c_n)\xi_n^k$. Let $k \in L_0$. Since $s(n) > \Lambda - \kappa$, condition (b) and Lemma 4.10.13 show that $g_k(c_n)$ has the leading term $\gamma_ku^{\mu_k}$. The leading term of $\xi_n$ is $x_nu^n$. So the term of index $k$ has the value $\varphi_k + ks(n)$, and by condition (a) and Lemma 4.10.15, part 3, the term of index $k_*$ has the least value among the indices of $L_0$. The terms with $k \notin L_0$ have values $> m_* > s(v_n)$ by $(*)$ with $\lambda = s(n)$, and their values tend to $\infty$, so their sum has a value $> s(v_n)$. Thus
$$\nu(w^p - \theta) > s(v_n), \qquad \theta = g(c_n) + \gamma_*x_n^{k_*}u^{v_n} \in \hat K.$$
Write $\theta = \sum_eu^e\theta_e^p$ by Lemma 4.10.2, part 2. Then $w^p - \theta = (w - \theta_0)^p + \sum_{e \ne 0}u^e(-\theta_e)^p$ with $w - \theta_0 \in \hat F$. The field $\hat F$ has the value group $\Gamma$, so by (V) each summand has a value $> s(v_n)$. So for $e \ne 0$ each term of $\theta$ of the class $e$ has a value $> s(v_n)$. The class of $v_n$ is the class of $\mu_*$, because $p \mid k_*$, and it is not $0$. So the coefficient of $u^{v_n}$ in $\theta$ is zero, and the coefficient of $u^{v_n}$ in the series $g(c_n)$ is $-\gamma_*x_n^{k_*} \ne 0$.

Step 3 (the relation). In $\hat K = S$ the coefficient of $u^v$ in the sum of a convergent series $\sum_kb_k$ is the sum of the coefficients of $u^v$ in the finitely many $b_k$ with $\nu(b_k) \le s(v)$, because the coefficients below a bound are constant along a convergent sequence (proof of Lemma 4.5.1). Let $k \ge 1$ with $k \notin L_0$. Then $\nu(\eta_n) \ge s(n_0)$, and $(*)$ with $c = c_0$ and $\lambda = s(n_0)$ gives $\nu(\tau_k\eta_n^k) > m_* > s(v_n)$. So by Step 2 the coefficient of $u^{v_n}$ is not zero in $\tau_0$ or in some $\tau_k\eta_n^k$ with $k \in L_0$. Let $P$ be the set of the $n \in X_1$ such that $u^{v_n}$ is in the support of $\tau_0$. The series $\tau_0$ has only finitely many terms below $m_*$, and $n \mapsto v_n$ is injective, so $P$ is finite. Let $n \in X_1 \setminus P$. As in Theorem 4.5.14, there are $k \in L_0$, an exponent $g'$ of a term of $\tau_k$ and $n'_1, \dots, n'_k \in X_1$ with $s(n'_i) < s(n)$ such that $g' + n'_1 + \dots + n'_k = v_n$. Write $s(g') = \varphi_k + \omega$ with $\omega \ge 0$, and $d(n') = \Lambda - s(n')$. Then $0 < d(n) < d(n'_i) < \kappa$, and
$$\Delta_k + \omega + k_*d(n) = \sum_{i = 1}^kd(n'_i) < k\kappa.$$
So $\Delta_k = 0$ by (c), $\omega < \omega_0$ by (d), and so $\omega = 0$ and $g' = \mu_k$ by Step 1. Also $k_*d(n) > kd(n)$, so $k < k_*$. Let $n^* = (\mu_k - \mu_*)/(k_* - k) \in \mathbb{Q}^m$. From $\Delta_k = 0$ we get $s(n^*) = \Lambda$, so $n^*$ does not depend on $n$ and $k$, because $s$ is injective on $\mathbb{Q}^m$. The equation of the exponents gives
$$n - n^* = \frac{1}{k_*}\sum_{i = 1}^k(n'_i - n^*).$$

Step 4 (the cone). If $X_1 \ne P$, the point $n^*$ exists, and each $n \in X_1 \setminus P$ has a relation as in Lemma 4.5.13 with $r = 1/k_*$. The set $X_1$ has $s < \Lambda$ on it, and $X_1 \cap \{s \le \lambda\}$ is finite for $\lambda < \Lambda$. Lemma 4.5.13 shows that $X_1$ is finite. If $X_1 = P$, then $X_1$ is finite too. This contradicts Step 1. $\square$

What changes from Theorem 4.5.14. The numbers $\tau_k$ lie in $\hat K$, not in $K$, and Lemma 4.10.2 gives the admissible series and the classes for them. An element of $A$ has infinitely many indices $k$ with $g_k \ne 0$. The Gauss norm $\ell$ and the bound $(*)$ reduce them to the finite sets $L_0$ and $L_1$. Lemma 4.10.13 replaces Lemma 4.5.9. The element $w$ lies in $\hat F$, not in $F$, and (V) holds in $\hat F$. The identity of Step 1 is a convergent series, and Step 3 uses it one coefficient at a time.

Where the proof uses the hypotheses on the base. It uses rank one: $\Lambda$, $\kappa$ and the numbers $d(n)$ are real numbers, and the window $(\Lambda - \kappa, \Lambda)$ is an interval of $\mathbb{R}$. It uses the admissible series: each element of $\hat K$ is a series with finitely many terms below each bound (Lemma 4.10.2, part 1), and the truncations of Lemma 4.5.8 have this property. It uses that $\Gamma$ is free on the values of the $p$-basis $u_1, \dots, u_m$, with $s$ injective: for the classes in Step 2, for the uniqueness of $n^*$ in Step 3, and for the finiteness of the bounded sets of lattice points in Lemma 4.5.13. Remark 4.10.23 shows two fields where some of these hypotheses fail.

### The full normalization

From now on $x = y$. Let $c \in K$ and $g \in M$, and let $\sigma_0$ be such that $g \in A_{\sigma_0}$ and $\nu(y - c) \ge \rho_{\sigma_0}$. For $k \ge 0$ write $g_k(c) = \sum_{e \in E}u^e\theta_{k,e}^p$ by Lemma 4.10.2, part 2, and let $r_k = \theta_{k,0}$ and $D_k = \sum_{e \ne 0}u^e\theta_{k,e}^p$.

**Lemma 4.10.17 (the normalization of an expansion).**

1. $\nu(\theta_{k,e}) \ge (\nu(g_k(c)) - s(e))/p$, and $\nu(D_k) \ge \nu(g_k(c))$.
2. $\pi_c(g) = \sum_{i \ge 0}r_{pi}(y - c)^i$, and this series converges in $A_{\sigma_0}$.
3. Let $\tilde g = N_cg$. Then $\tilde g \in A_{\sigma_0}$, $\|\tilde g\|_{\sigma_0} \ge \|g\|_{\sigma_0}$, $\tilde g_k(c) = g_k(c)$ for $p \nmid k$, and $\tilde g_k(c) = D_k$ for $p \mid k$, $k = 0$ included.
4. $\tilde g_k = g_k$ for each $k$ with $p \nmid k$. In particular $\partial\tilde g = \partial g$.
5. Let $q \ge p$ with $p \mid q$. Then $\tilde g_q = A_q + B_q$, where
$$A_q = \sum_{j \ge 0,\ p \mid j}\binom{q + j}{q}D_{q + j}(y - c)^j, \qquad B_q = \sum_{j \ge 1,\ p \nmid j}\binom{q + j}{q}g_{q + j}(c)(y - c)^j,$$
and both series converge.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* 1. By (V) in $\hat K$, $\nu(g_k(c)) = \min_e(s(e) + p\nu(\theta_{k,e}))$, and $\nu(D_k) = \min_{e \ne 0}(s(e) + p\nu(\theta_{k,e}))$.

2. Let $\ell = \|g\|_{\sigma_0}$. By Lemma 4.10.14, part 2, $\nu(g_k(c)) + k\rho_{\sigma_0} \ge \ell$, and it tends to $\infty$. For $e \in E$ and $0 \le j < p$ let $G_{e,j} = \sum_i\theta_{pi + j,e}(y - c)^i$. By part 1, $\nu(\theta_{pi + j,e}) + i\rho_{\sigma_0} \ge (\nu(g_{pi + j}(c)) + (pi + j)\rho_{\sigma_0} - j\rho_{\sigma_0} - s(e))/p$, which tends to $\infty$. By Lemma 4.10.12, part 1, $G_{e,j} \in A_{\sigma_0}$. The family $u^e(y - c)^{pi + j}\theta_{pi + j,e}^p$ has values $\ge \nu(g_{pi + j}(c)) + (pi + j)\rho_{\sigma_0}$, by part 1, so it is summable. The Frobenius map is additive and continuous, so
$$g = \sum_kg_k(c)(y - c)^k = \sum_{e,j}u^e(y - c)^jG_{e,j}^p.$$
The decomposition $g = \sum_{e,j}u^e(y - c)^jg_{e,j}^p$ of Definition 4.10.10 has $g_{e,j} \in M \subseteq A$. Lemma 4.10.7, part 4, applied to the differences, gives $g_{e,j} = G_{e,j}$. So $\pi_c(g) = G_{0,0} = \sum_ir_{pi}(y - c)^i$.

3. We get $\tilde g = g - G_{0,0}^p = \sum_k\tilde a_k(y - c)^k$ with $\tilde a_k = g_k(c)$ for $p \nmid k$ and $\tilde a_{pi} = g_{pi}(c) - r_{pi}^p = D_{pi}$. By part 1, $\nu(\tilde a_k) \ge \nu(g_k(c))$. Lemma 4.10.12, parts 1 and 2, gives $\tilde g \in A_{\sigma_0}$, $\|\tilde g\|_{\sigma_0} \ge \ell$, and $\tilde g_k(c) = \tilde a_k$.

4. By (H3), $D^{(k)}(\pi_c(g)^p) = 0$ for $p \nmid k$.

5. By Lemma 4.10.12, part 3, for $\tilde g$, $\tilde g_q = \sum_{j \ge 0}\binom{q + j}{q}\tilde g_{q + j}(c)(y - c)^j$. Since $p \mid q$, $p$ divides $q + j$ if and only if $p \mid j$. Part 3 gives the two sums, and they converge because they are parts of a convergent series with values that tend to $\infty$. $\square$

**Theorem 4.10.18 (the full normalization).** There is $\lambda_1 < \Lambda$, which depends only on $f$, $y$ and the disc system, with this property. Let $c \in K$ with $\nu(y - c) \ge \lambda_1$, let $\tilde f = N_cf$ and $z' = z - \pi_c(f)$. Then $z' \in F^h$, $z'^p = \tilde f \in M$, $F^h = M(z')$, $\tilde f \notin \hat K$, and the linear term of $\tilde f$ is dominant.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The first claims are Lemma 4.10.11, part 1. Let $f \in A_{\sigma_0}$, $\ell = \|f\|_{\sigma_0}$ and $\rho = \rho_{\sigma_0}$. By Lemma 4.10.11, part 2, $f_1 \ne 0$, so $f \notin \hat K$ and $1 \in L(f)$.

The choice of $\lambda_1$. Let $\lambda' = (\rho + \Lambda)/2$. Choose an integer $K_1 \ge 2$ with $\ell + K_1(\lambda' - \rho) > \varphi_1 + \Lambda$. Let $L''$ be the set of the $k \in L(f)$ with $2 \le k \le K_1$ and $p \nmid k$. For $k \in L''$, Lemma 4.10.15, part 1, with $i = 1$ gives
$$\epsilon_k = (\varphi_k + k\Lambda) - (\varphi_1 + \Lambda) > 0.$$
Choose $\lambda_1 < \Lambda$ with $\lambda_1 \ge \lambda'$, $\lambda_1 \ge \lambda_{f_k}$ for $k \in L''$ (Lemma 4.10.13), and $k(\Lambda - \lambda_1) < \epsilon_k$ for $k \in L''$. These are finitely many conditions.

Let $c \in K$ with $\lambda = \nu(y - c) \ge \lambda_1$. Then $\rho < \lambda' \le \lambda < \Lambda$, by Lemma 4.10.2, part 4. Let $\tilde f = N_cf$. By Lemma 4.10.17, part 4, $\tilde f_1 = f_1 \ne 0$. So $\tilde f \notin \hat K$, $1 \in L(\tilde f)$ and $\tilde\varphi_1 = \varphi_1$, where we write $\tilde L$, $\tilde\varphi_k$ and $\tilde k_*$ for the data of $\tilde f$.

Step 1 (the terms with $p \nmid j$). Let $q \ge p$ with $p \mid q$. We show that $\nu(B_q) > \varphi_1 - (q - 1)\Lambda$. Consider the term of $B_q$ with index $j$, and let $k = q + j$. Then $p \nmid k$ and $k > q \ge 2$. The binomial coefficient has the value $0$, or the term is zero. If $k \le K_1$ and $f_k(c) \ne 0$, then $f_k \ne 0$ by Lemma 4.10.12, part 3, so $k \in L''$, and Lemma 4.10.13 gives $\nu(f_k(c)) = \varphi_k$. The term has the value
$$\varphi_k + (k - q)\lambda = \varphi_1 - (q - 1)\Lambda + \epsilon_k - (k - q)(\Lambda - \lambda) > \varphi_1 - (q - 1)\Lambda,$$
because $(k - q)(\Lambda - \lambda) < k(\Lambda - \lambda_1) < \epsilon_k$. If $k > K_1$, Lemma 4.10.14, part 2, gives $\nu(f_k(c)) \ge \ell - k\rho$, so the term has a value
$$\ge \ell + k(\lambda - \rho) - q\lambda > \varphi_1 + \Lambda - q\Lambda,$$
because $\ell + k(\lambda - \rho) \ge \ell + K_1(\lambda' - \rho) > \varphi_1 + \Lambda$ and $q\lambda < q\Lambda$. These lower bounds tend to $\infty$. So the terms with $k > K_1$ have a sum of value $> \varphi_1 - (q - 1)\Lambda$, and there are finitely many other terms. This proves the claim.

Step 2 (the terms with $p \mid j$). Let $b_j = \binom{q + j}{q}$ for $p \mid j$. It lies in the prime field, so $b_j = b_j^p$. With $D_{q + j} = \sum_{e \ne 0}u^e\theta_{q + j,e}^p$ we get
$$A_q = \sum_{e \ne 0}u^e\alpha_e^p, \qquad \alpha_e = \sum_{j \ge 0,\ p \mid j}b_j\theta_{q + j,e}(y - c)^{j/p}.$$
The series $\alpha_e$ converges in $\hat F$, because by Lemma 4.10.17, part 1, its terms have values $\ge (\nu(f_{q + j}(c)) + (q + j)\rho - q\rho - s(e))/p$, which tend to $\infty$. The rearrangement is allowed, because the family has values that tend to $\infty$, and the Frobenius map is continuous. The field $\hat F$ has the value group $\Gamma$. By (V), $A_q = 0$, or the value of $A_q$ lies in $s(e) + p\Gamma$ for some $e \ne 0$. The values $\nu(u_i)$ are a basis of $\Gamma$, so $s(e) \notin p\Gamma$ for $e \ne 0$, and the exponent of the leading term of $A_q$ is not in $p\mathbb{Z}^m$.

Step 3 (the dominant index). Assume that $\tilde k_* \ne 1$. By Lemma 4.10.15, part 2, for $\tilde f$, $\tilde k_* = q = p^a$ with $a \ge 1$. Since $1 \in \tilde L$ and the minimum of $k \mapsto \tilde\varphi_k + k\Lambda$ is at $q$,
$$\tilde\varphi_q \le \varphi_1 - (q - 1)\Lambda < \nu(B_q),$$
by Step 1. By Lemma 4.10.17, part 5, $\tilde f_q = A_q + B_q$. So $A_q \ne 0$, and $\tilde f_q$ and $A_q$ have the same leading term. By Step 2 its exponent is not in $p\mathbb{Z}^m$. Theorem 4.10.16 for $g = \tilde f$ and $w = z' \in F^h \subseteq \hat F$ says that this exponent lies in $p\mathbb{Z}^m$. This is a contradiction. So $\tilde k_* = 1$. $\square$

**Proposition 4.10.19 (a henselian generator).** Let $x$ be as in the setting, and let $g \in A \setminus \hat K$ be such that the linear term of $g$ is dominant.

1. $\nu(g - e) < \varphi_1 + \Lambda$ for each $e \in \hat K$, the element $g$ is transcendental over $\hat K$, and $\Lambda(g) = \sup\{\nu(g - e) : e \in K\} = \varphi_1 + \Lambda$.
2. There is $\sigma_1$ such that $(g(c_\sigma), g_1(c_\sigma)d_\sigma)_{\sigma \ge \sigma_1}$ is a disc system of $g$, and the field that this disc system gives for $g$ is the field $A$.
3. If $x$ is algebraic over $K_0(g)$, then $x \in K_0(g)^h$. If also $g \in K_0(x)^h$, then $K_0(g)^h = K_0(x)^h$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $g \in A_{\sigma_0}$, $\ell = \|g\|_{\sigma_0}$, and let $\delta$ and $\kappa_0$ be as in Lemma 4.10.15, with $k_* = 1$. Let $L_1$ be the finite set of the $k \in L(g)$ with $\ell + k\delta \le \varphi_1 + \Lambda$. Choose $\sigma_1 \ge \sigma_0$ with $\rho_{\sigma_1} > \Lambda - \kappa_0$ and $\rho_{\sigma_1} \ge \lambda_{g_k}$ for $k \in L_1 \cup \{1\}$ (Lemma 4.10.13).

The key bound. Let $c \in \hat K$ with $\lambda = \nu(x - c) \in [\rho_{\sigma_1}, \Lambda)$. Then $\nu(g_1(c)) = \varphi_1$, and for each $k \ge 2$
$$\nu(g_k(c)) + k\lambda > \varphi_1 + \lambda, \qquad (\dagger)$$
with lower bounds $\ell + k\delta$ for $k \notin L_1$, which tend to $\infty$. Indeed, for $k \in L_1$, Lemma 4.10.13 gives $\nu(g_k(c)) = \varphi_k$, and $\varphi_k + k\lambda > \varphi_1 + \lambda$ by Lemma 4.10.15, part 3. For $k \notin L_1$, Lemma 4.10.14, part 2, gives $\nu(g_k(c)) + k\lambda \ge \ell + k(\lambda - \rho_{\sigma_0}) \ge \ell + k\delta > \varphi_1 + \Lambda$, because $\lambda > \Lambda - \kappa_0 \ge \Lambda - \delta$. So by Lemma 4.10.12, part 2, $g - g(c) = \sum_{k \ge 1}g_k(c)(x - c)^k$ has the value $\varphi_1 + \lambda$.

1. Let $e \in \hat K$ with $\nu(g - e) \ge \varphi_1 + \rho_{\sigma_1}$, and let $c = c_{\sigma_1}$. Then $\nu(g(c) - e) \ge \varphi_1 + \rho_{\sigma_1}$. Take $\eta \in \hat K$ with $\nu(\eta) = \rho_{\sigma_1}$, and let $q_0 = (g(c) - e)/(g_1(c)\eta)$ and $q_k = g_k(c)\eta^{k - 1}/g_1(c)$ for $k \ge 2$. Then $\nu(q_0) \ge 0$, and by $(\dagger)$ the numbers $\nu(q_k)$, $k \ge 2$, are positive and tend to $\infty$. Let $\epsilon > 0$ be their minimum. The map $\Phi(V) = -q_0 - \sum_{k \ge 2}q_kV^k$ maps $\mathcal{O}_{\hat K}$ to itself, and $\nu(\Phi(V) - \Phi(V')) \ge \nu(V - V') + \epsilon$. The field $\hat K$ is complete, so $\Phi$ has a fixed point $V^*$, the limit of the iterates of $0$. Let $c' = c + \eta V^*$. Then $\nu(x - c') \ge \rho_{\sigma_1}$, and by Lemma 4.10.12, part 4,
$$g(c') = \sum_kg_k(c)(\eta V^*)^k = e + g_1(c)\eta\Big(q_0 + V^* + \sum_{k \ge 2}q_kV^{*k}\Big) = e.$$
By the key bound at $c'$, $\nu(g - e) = \varphi_1 + \nu(x - c')$, and $\nu(x - c') < \Lambda$ by Lemma 4.10.2, part 4. So $\nu(g - e) < \varphi_1 + \Lambda$. If $\nu(g - e) < \varphi_1 + \rho_{\sigma_1}$, this is clear. Next, for $\sigma \ge \sigma_1$ take $e \in K$ with $\nu(e - g(c_\sigma)) > \varphi_1 + \rho_\sigma$. Then $\nu(g - e) = \varphi_1 + \rho_\sigma$, and this tends to $\varphi_1 + \Lambda$. So $\Lambda(g) = \varphi_1 + \Lambda < \infty$, and $g \notin K$. By Lemma 4.10.2, part 4, for $g$, the element $g$ is transcendental over $\hat K$.

2. For $\sigma \ge \sigma_1$ let $c'_\sigma = g(c_\sigma)$ and $d'_\sigma = g_1(c_\sigma)d_\sigma$. By the key bound, $\nu(g - c'_\sigma) = \varphi_1 + \rho_\sigma = \nu(d'_\sigma)$, and this is strictly increasing with the limit $\Lambda(g)$. So this is a disc system of $g$. Let $t'_\sigma = (g - c'_\sigma)/d'_\sigma$. By Lemma 4.10.12, part 2, $t'_\sigma = \sum_{k \ge 1}\beta_kt_\sigma^k$ with $\beta_k = g_k(c_\sigma)d_\sigma^{k - 1}/g_1(c_\sigma)$. So $\beta_1 = 1$, and $\nu(\beta_k) > 0$ for $k \ge 2$ by $(\dagger)$, with $\nu(\beta_k) \to \infty$. Let $W_\sigma = T + \sum_{k \ge 2}\beta_kT^k$. Then $t'_\sigma = W_\sigma(t_\sigma)$, and for $H \in \hat K\langle T\rangle$ Lemma 4.10.3, part 2, gives $H(t'_\sigma) = \iota_\sigma(\varphi_{W_\sigma}(H))$. By Lemma 4.10.4, $\varphi_{W_\sigma}$ is bijective. So the disc ring $\{H(t'_\sigma)\}$ of $g$ at the level $\sigma$ is $A_\sigma$, and the union over $\sigma \ge \sigma_1$ is $A$.

3. By part 1, $g \in \hat F \setminus K$ and $\Lambda(g) < \infty$, so the results of this section apply to $g$ and the disc system of part 2, with the field $A$. The element $x$ lies in $A$. If $x$ is algebraic over $K_0(g)$, Proposition 4.10.9, part 2, for $g$ gives $x \in K_0(g)^h$. Then $K_0(g)^h$ is henselian and contains $K_0(x)$, so it contains $K_0(x)^h$. If also $g \in K_0(x)^h$, then $K_0(g)^h \subseteq K_0(x)^h$ in the same way. $\square$

### The step

**Theorem 4.10.20 (the step over a henselian rational field).** Let $\lambda_1$ be as in Theorem 4.10.18, and let $c \in K$ with $\nu(y - c) \ge \lambda_1$. Such elements exist in $K_0$: take $c = c_n$ with $n \in X$ and $s(n) \ge \lambda_1$ (Lemma 4.5.8). Let $z' = z - \pi_c(f)$. Then $z' \in F^h$, $z'$ is transcendental over $K_0$, and
$$F \subseteq F^h = K(y, z)^h = K_0(z')^h, \qquad M = K_0(z'^p)^h.$$

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The field $F^h$ is henselian and contains $K(y, z)$, so $K(y, z)^h \subseteq F^h$. Conversely $K(y, z)^h$ contains $K(y)^h = M$ and $z$, so it contains $M(z) = F^h$. Let $w = z'^p = N_cf \in M$. By Theorem 4.10.18, $w \in A \setminus \hat K$ and the linear term of $w$ is dominant. By Proposition 4.10.19, part 1, $w$ is transcendental over $\hat K$, so $w$ and $z'$ are transcendental over $K_0$. The field $M$ is algebraic over $K_0(y)$, so $K_0(y, w)$ has the transcendence degree $1$ over $K_0$, and $y$ is algebraic over $K_0(w)$. Since $w \in M = K_0(y)^h$, Proposition 4.10.19, part 3, for $x = y$ and $g = w$, gives $K_0(w)^h = K_0(y)^h = M$. The field $K_0(z')^h$ is henselian and contains $K_0(w)$ and $z'$, so it contains $M(z') = F^h$ (Lemma 4.10.11, part 1). Conversely $F^h$ contains $K_0(z')$, so it contains $K_0(z')^h$. $\square$

The element $z'$ lies in $F^h$. In general it does not lie in $F$, because $\pi_c(f)$ is an element of $M$ that need not lie in $F$. So the theorem does not say that $(F/K_0, \nu)$ is henselian rational in the sense of Kuhlmann, which asks for a transcendence basis of $F$ itself. If $\pi_c(f) \in F$, for example if $f$ is a polynomial in $y$ over $K_0$ and $c \in K_0$, then $z' \in F$ and $(F/K_0, \nu)$ is henselian rational with the transcendence basis $\{z'\}$.

### Examples

In the two examples $p = 2$, $m = 2$, $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt 2$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$. Let $H = k((t^\Gamma))$ be the field of the formal series $\sum_\gamma a_\gamma t^\gamma$ with $a_\gamma \in k$ and a well ordered support in $\Gamma$, with the valuation $\nu$ given by the least exponent. We embed $K_0$ in $H$ by $u_1 = t$ and $u_2 = t^{\sqrt 2}$, so $u^n = t^{s(n)}$, and the restriction of $\nu$ to $K_0$ is the monomial valuation, because distinct monomials have distinct values. The field $H$ is henselian [Kuh-book] and complete, with the value group $\Gamma$ and the residue field $k$. The closure of $K_0$ in $H$ is the set of the series with finitely many terms below each bound, and $K \subseteq H$. For a subfield $F$ of $H$ we take $\hat F$ to be the closure of $F$ in $H$, and $\Omega$ to be an algebraic closure of $\hat F$. Then the henselizations in $\Omega$ of the subfields of $\hat F$ lie in $\hat F \subseteq H$, because $\hat F$ is henselian.

We use one more element of $H$. Let $n_0 = 0$, and let $n_1, n_2, \dots \in \mathbb{Z}^2$ be such that $s(n_i)$ is strictly increasing with a limit $\Lambda_\zeta \in (0, \infty)$. Such points exist, because $\Gamma$ is dense in $\mathbb{R}$. Let $\zeta = \sum_iu^{n_i} \in H$ and $\zeta_k = \sum_{i < k}u^{n_i} \in K_0$. Then $\nu(\zeta) = 0$ and $\nu(\zeta - \zeta_k) = s(n_k)$. For each $c \in K$ we have $\nu(\zeta - c) < \Lambda_\zeta$: otherwise $c$ and $\zeta$ have the same coefficients at all the exponents below $\Lambda_\zeta$, but $\zeta$ has infinitely many terms below $\Lambda_\zeta$ and $c$ has finitely many. So $\Lambda(\zeta) = \Lambda_\zeta$, $\zeta \notin K$, and $\zeta$ is transcendental over $K$: otherwise $K(\zeta) \subseteq H$ would be a proper immediate algebraic extension of $K$, which contradicts Corollary 4.5.6.

**Example 4.10.21 (a polynomial).** Let $0 < \Lambda_\zeta \le 1/2$. Let $H' = k((t^{\Gamma'}))$ with $\Gamma' = \frac{1}{2}\mathbb{Z} + \mathbb{Z}\sqrt 2$, so $H \subseteq H'$. Let $y = \zeta^2$, $b = u_2^{-2} + u_1$, $f = y + by^2$, $F_0 = K_0(y)$, and
$$z = \zeta + u_2^{-1}\zeta^2 + t^{1/2}\zeta^2 \in H'.$$
Then $z^2 = \zeta^2 + u_2^{-2}\zeta^4 + t\zeta^4 = y + by^2 = f$. Let $F = F_0(z) = K_0(y, z) \subseteq H'$. We check the objects of this section.

1. $\Lambda = \Lambda(y) = 2\Lambda_\zeta$. We have $\nu(y - \zeta_k^2) = 2s(n_k) \to 2\Lambda_\zeta$. For $c \in K$ write $c = \sum_eu^ec_e^2$ by (P). Then $y - c = (\zeta - c_0)^2 + \sum_{e \ne 0}u^ec_e^2$ in $H$, which has the value group $\Gamma$, and (V) gives $\nu(y - c) \le 2\nu(\zeta - c_0) < 2\Lambda_\zeta$. So $\Lambda \le 1$ and $\Lambda < \infty$.
2. The data of $f$. We have $\partial f = 1$ and $D^{(2)}f = b$, and $D^{(k)}f = 0$ for $k \ge 3$. So $\varphi_1 = 0$ and $\varphi_2 = \nu(b) = -2\sqrt 2$. Since $-2\sqrt 2 + 2\Lambda < \Lambda$, the dominant index is $k_* = 2$, and the leading term $u_2^{-2}$ of $f_2$ is a square, as Theorem 4.10.16 says.
3. The normalization at $c = \zeta_k^2 \in K_0$. We have $f = (y - c) \cdot 1^2 + (\zeta_k + u_2^{-1}y)^2 + u_1y^2$, and the three elements $1$, $\zeta_k + u_2^{-1}y$ and $y$ lie in $M$. So $\pi_c(f) = \zeta_k + u_2^{-1}y$. In the notation of Lemma 4.10.11, part 3, $r_0 = \zeta_k + u_2^{-1}\zeta_k^2$ and $R_c = u_2^{-1}(Y - c)$, and $r_0 + R_c(y) = \zeta_k + u_2^{-1}y$. Then $z' = z - \pi_c(f) = (\zeta - \zeta_k) + t^{1/2}\zeta^2$ and $w = z'^2 = (y - c) + u_1y^2$.
4. The data of $w$. We have $\partial w = 1$ and $D^{(2)}w = u_1$, so $\tilde\varphi_1 + \Lambda = \Lambda < 1 + 2\Lambda = \tilde\varphi_2 + 2\Lambda$, and the linear term of $w$ is dominant, for each $k$.
5. A henselian generator. The element $y$ is a root of $P(V) = u_1V^2 + V - (w + c) \in K_0(w)[V]$. Let $V_0 = w + c = y + u_1y^2$. Then $\nu(V_0) = 0$, $\nu(P(V_0)) = \nu(u_1V_0^2) = 1 > 0$, and $P' = 1$. Hensel's lemma in $K_0(w)^h$ gives a root $V^*$ with $\nu(V^* - V_0) > 0$, and $\nu(y - V_0) = \nu(u_1y^2) = 1$. Two roots $V_1, V_2$ of $P$ of value $\ge 0$ have $(V_1 - V_2)(u_1(V_1 + V_2) + 1) = 0$, and the second factor has the value $0$. So $y = V^* \in K_0(w)^h$, and $z = z' + \zeta_k + u_2^{-1}y \in K_0(z')^h$. So $F \subseteq K_0(z')^h$ with $z' \in F$.
6. The hypotheses. The sequence $d_j = \zeta_j - \zeta_k$, $j > k$, in $K_0$ has $\nu(d_l - d_j) = s(n_j)$ for $l > j$, so it is pseudo Cauchy. We have $\nu(z' - d_j) = \nu((\zeta - \zeta_j) + t^{1/2}\zeta^2) = s(n_j)$, because $s(n_j) < \Lambda_\zeta \le 1/2 = \nu(t^{1/2}\zeta^2)$. So $z'$ is a limit of it. It has no limit $c' \in K$: such a limit has $\nu(z' - c') \ge \Lambda_\zeta$, and then $\nu(\zeta - \zeta_k - c') \ge \Lambda_\zeta$, which contradicts $\Lambda(\zeta) = \Lambda_\zeta$. By Corollary 4.5.6 the sequence is of transcendental type. As in the proof of Lemma 4.5.9, part 1, this gives two facts. First, $z'$ is transcendental over $K$: if $h \in K[X]$ is a nonzero polynomial of least degree with $h(z') = 0$, then $h(d_j) = \sum_{i \ge 1}h^{[i]}(z')(d_j - z')^i$ has the value $\min_i(\nu(h^{[i]}(z')) + is(n_j))$ for all $j$ except a finite number, and this is strictly increasing in $j$; this contradicts the transcendental type. Second, for $h \ne 0$ the value $\nu(h(z'))$ is the constant value of $\nu(h(d_j))$ for large $j$, so it lies in $\Gamma$. So $K(z')$ has the value group $\Gamma$, and its residue field is $k$, because it lies in $H'$. So $K_0(z')$ and $K_0(z')^h$ are immediate over $K_0$, and so is $F \subseteq K_0(z')^h$. Also $y$ is transcendental over $K_0$, because $y$ is algebraic over $K_0(z')$ and $z'$ is algebraic over $K_0(y)$. Finally $z \notin F_0$: if $z \in K_0(y)$, then $f = z^2$ is a square in $K_0(y)$ and its derivative with respect to $y$ is $0$, but $\partial f = 1$.

If $\Lambda_\zeta > 1/2$, take $j$ with $s(n_j) > 1/2$. Then $z' - (\zeta_j - \zeta_k) \in F$ has the value $1/2 \notin \Gamma$, and $F$ is not immediate. So the hypothesis $\Lambda_\zeta \le 1/2$ is needed. Here $f$ is a polynomial in $y$, so Theorem 4.8.6 already treats this field. The example only shows the objects $\pi_c$, $N_c$ and $z'$ of this section.

This statement is not in Lean.

**Example 4.10.22 (an element of $K_0(y)^h$ that is not a rational function).** Let $\Lambda_\zeta$ be any positive real number. Let $y = u_1\zeta^2$. Let $f \in H$ be the cube root of $1 + u_1y$ with the residue $1$, and let $g_0 = f^{-1}$. Let $z \in H$ be the cube root of $1 + u_1\zeta$ with the residue $1$. The polynomial $X^3 - a$ for $a$ of residue $1$ has the simple root $1$ modulo the maximal ideal, because $3 \ne 0$ in $k$, so these roots exist in the henselian field $H$ and they are unique. Since $(1 + u_1\zeta)^2 = 1 + u_1^2\zeta^2 = 1 + u_1y$, the element $z^2$ is a cube root of $1 + u_1y$ with the residue $1$, so $z^2 = f$. Let $F_0 = K_0(y, f)$ and $F = F_0(z) \subseteq H$.

1. The hypotheses. The field $F$ lies in $H$, so it has the value group $\Gamma$ and the residue field $k$, and it is immediate over $K_0$. The element $\zeta$ is transcendental over $K$, so $y$ is transcendental over $K_0$. Hensel's lemma for $X^3 - (1 + u_1y)$ at $X = 1$ gives a cube root of residue $1$ in $K_0(y)^h \subseteq H$, and by uniqueness it is $f$. So $F_0 \subseteq K_0(y)^h = M$. The element $f$ is not in $K(y)$: the polynomial $1 + u_1y$ is prime in $K[y]$, so it is not a cube in $K(y)$. In the same way $g_0 \notin K(y)$. So Theorem 4.8.6 with the generator $y$ does not apply.
2. $\Lambda = 1 + 2\Lambda_\zeta$. We have $\nu(y - u_1\zeta_k^2) = 1 + 2s(n_k) \to 1 + 2\Lambda_\zeta$. For $c = \sum_eu^ec_e^2 \in K$ let $c_{10} = c_{(1,0)}$. Then $y - c = u_1(\zeta - c_{10})^2 + \sum_{e \ne (1,0)}u^ec_e^2$, and (V) in $H$ gives $\nu(y - c) \le 1 + 2\nu(\zeta - c_{10}) < 1 + 2\Lambda_\zeta$. In particular $\Lambda > 1$.
3. $z \notin M$. From $f^3 = 1 + u_1y$ we get $3f^2\partial f = u_1$, so $\partial f = u_1g_0^2 \ne 0$. If $z \in M \subseteq A$, then $\partial f = \partial(z^2) = 0$. So $z \notin M$, $z \notin F_0$ and $[F : F_0] = 2$.
4. The normalization. We have $f = f^3g_0^2 = g_0^2 + u_1yg_0^2$. Let $c \in K$ as in part 2. Then $u_1yg_0^2 = u_1(y - c)g_0^2 + u_1cg_0^2$, and
$$u_1cg_0^2 = (u_1c_{10}g_0)^2 + u_1(c_{00}g_0)^2 + u_1u_2(c_{01}g_0)^2 + u_2(u_1c_{11}g_0)^2.$$
So $\pi_c(f) = g_0(1 + u_1c_{10})$, and $N_cf = u_1g_0^2(y - c'')$ with $c'' = u_1c_{10}^2 \in K$. By part 2, $\nu(y - c'') = 1 + 2\nu(\zeta - c_{10}) \ge \nu(y - c)$. For $c = 0$ we get $\pi_0(f) = g_0 \notin K(y)$, $z' = z - g_0 \in F$ and $w = N_0f = u_1yg_0^2$.
5. The derivatives of $g_0$. Let $(s_n)$ be the coefficients of the power series $\sum_ns_nV^n \in \mathbb{F}_2[[V]]$ with $s_0 = 1$ and $(\sum_ns_nV^n)^3(1 + V) = 1$. They exist and are unique, because the coefficient of $V^n$ in the product is $s_n$ plus an expression in $s_0, \dots, s_{n - 1}$. The element $\sum_ns_n(u_1y)^n$ of $\hat F$ has the residue $1$ and its cube is $(1 + u_1y)^{-1}$, so it is $g_0$. For a large $\sigma$ we have $\nu(c_\sigma) = \nu(y) = 1$ and $\rho_\sigma > 1$, so $u_1y = \iota_\sigma(V_\sigma)$ with $V_\sigma = u_1c_\sigma + u_1d_\sigma T$ and $\|V_\sigma\| = 2$. So $g_0 = \iota_\sigma(\sum_ns_nV_\sigma^n)$, the series converges in $\hat K\langle T\rangle$, and $D^{(i)}$ is continuous there. So
$$D^{(i)}g_0 = u_1^i\sum_ns_n\binom{n}{i}(u_1y)^{n - i}, \qquad \nu(D^{(i)}g_0) \ge i.$$
6. The linear term of $N_cf$ is dominant for each $c \in K$ with $\nu(y - c) \ge 0$. Let $w = u_1g_0^2(y - c'')$. By (H2) and (H3), $w_1 = u_1g_0^2$, $w_{2i + 1} = u_1(D^{(i)}g_0)^2$ and $w_{2i} = u_1(D^{(i)}g_0)^2(y - c'')$ for $i \ge 1$. So $\varphi_1 = 1$, $\varphi_{2i + 1} + (2i + 1)\Lambda \ge 1 + 2i + (2i + 1)\Lambda > 1 + \Lambda$, and $\varphi_{2i} + 2i\Lambda \ge 1 + 2i + \nu(y - c) + 2i\Lambda > 1 + \Lambda$. So in this example the conclusion of Theorem 4.10.18 holds for each center $c \in K$ with $\nu(y - c) \ge 0$, and the center need not be near $y$.
7. A henselian generator by hand, at $c = 0$. Let $w = u_1yg_0^2$ and $V = f^2 = g_0^{-2}$, so $u_1y = wV$. From $f^3 = 1 + u_1y$ we get $V^3 = (1 + u_1y)^2 = 1 + w^2V^2$. So $V$ is a root of $Q(V) = V^3 + w^2V^2 + 1 \in K_0(w)[V]$. We have $\nu(w) = 2$, $Q(1) = w^2$ has the value $4$, and $Q'(V) = V^2$, so $Q'(1) = 1$. Hensel's lemma gives a root in $K_0(w)^h$ near $1$. For two roots $V_1, V_2$ near $1$, $Q(V_1) - Q(V_2) = (V_1 - V_2)(V_1^2 + V_1V_2 + V_2^2 + w^2(V_1 + V_2))$, and the second factor has the residue $3 = 1$. The element $V = f^2$ has the residue $1$. So $V \in K_0(w)^h$, and $y = wV/u_1 \in K_0(w)^h$. This agrees with Proposition 4.10.19, part 3, and part 1 of that proposition gives $\Lambda(w) = 1 + \Lambda$. So $M = K_0(w)^h$, and $F^h = M(z') = K_0(z')^h$ as in Theorem 4.10.20. Here $z' = z - g_0$ lies in $F$, so $(F/K_0, \nu)$ is henselian rational with the transcendence basis $\{z'\}$.

This statement is not in Lean.

**Remark 4.10.23 (why the hypotheses on the base are needed).** Kuhlmann constructs an immediate function field of transcendence degree one over a henselian defectless field that is not henselian rational, in F.-V. Kuhlmann, Elementary properties of power series fields over finite fields, J. Symbolic Logic 66 (2001), 771-791. We give the data of the construction from our reading of the paper, in our notation. We did not compare each symbol with the source, so the reader must compare the data with the paper before a use of this remark. There is a henselian defectless field $(L, w)$ of rank one with the value group $\mathbb{Q}$ and an imperfect residue field, with an element $t$ of value $0$ such that $1, t, \dots, t^{p - 1}$ is a basis of $L$ over $L^p$, an element $x = s^{-1} \in L$, and an immediate extension $F = L(x_0, x_1)$ with $x_0^p - x_0 = x - tx_1^p$. Let $Y = x_0 + x$. Then $tx_1^p = x + x_0 - x_0^p = Y - Y^p + x^p$, so
$$x_1^p = f(Y), \qquad f(X) = t^{-1}(x^p + X - X^p) \in L[X],$$
and $F = L(Y)(x_1)$ is one purely inseparable step of degree $p$ over the rational field $L(Y)$. The Hasse derivatives are $f_1 = t^{-1}$ and $f_p = -t^{-1}$, both of value $0$, and $f_k = 0$ for the other $k \ge 1$. If some $c \in L$ had $\lambda = w(Y - c) > 0$, then $w(f_p(c)) + p\lambda > w(f_1(c)) + \lambda$, and Proposition 4.5.12 for $K_1 = L$, $F_1 = F$, $x = Y$ and $z = x_1$ would give $Y \in L(x_1)^h$. Then $x_0 = Y - x \in L(x_1)^h$ and $F \subseteq L(x_1)^h$, so $F$ is henselian rational, and this contradicts the theorem of Kuhlmann. So the distance $\Lambda = \sup\{w(Y - c) : c \in L\}$ is at most $0$. Since $\varphi_1 = \varphi_p = 0$, we get $\varphi_p + p\Lambda \le \varphi_1 + \Lambda$, and the dominant index is $k_* = p$.

At a center $c = \sum_et^ec_e^p$ the part of the class $0$ of $f$ for the $p$-basis $(t, Y - c)$ comes only from $t^{-1}c$, so $\pi_c(f) = c_1$ is a constant, and $N_cf$ has the same Hasse derivatives of an order $\ge 1$ as $f$. The proof of Theorem 4.10.18 stops at Step 2: $A_p = -t^{-1} = t^{p - 1}(-t^{-1})^p$ is of the class $p - 1 \ne 0$, but its value $0$ lies in $p\mathbb{Q} = \mathbb{Q}$. The $p$-basis of $L$ is residual: its value does not detect the class. In the setting of this section the values of the $p$-basis $u_1, \dots, u_m$ are a basis of $\Gamma$, and Step 2 holds.

Consider also the valuation $v = w \circ v_t$ of rank $2$ on the same fields, where $v_t$ is the $t$-adic valuation of the residue field. We make no claim on henselian rationality for $v$. Here the class of $t^e$ with $0 < e < p$ is detected by the value, and Step 2 holds. The proof of Theorem 4.10.16 does not apply: the distance is a cut and not a real number, an element of $L$ such as $s^{-1}(1 - t)^{-1} = \sum_js^{-1}t^j$ has infinitely many terms below a bound, and there is no lattice of exponents for Lemma 4.5.13. So the proofs of this section use rank one, the admissible series and the free value group on the values of the $p$-basis. We do not claim more about these fields than the theorem of Kuhlmann.

### What this section does not prove

The results above are one case of one step. We list what stays open.

- The case $\Lambda = \infty$. The section assumes that $\Lambda(y) < \infty$. For $\Lambda = \infty$ the element $y$ lies in $\hat K$, there is no disc system, and the field $A$ is not defined. For a polynomial $f$ Corollary 4.8.4 treats this case. For $f \in K_0(y)^h \setminus K(y)$ the section does not treat it.
- The Artin-Schreier step over $K$. The section treats only the purely inseparable step. Section 4.9 treats the separable step over the larger field $K_A$, and the descent from $K_A$ to $K$ in Section 4.9 is a purely inseparable extension $K(y)^h(x)$ of the henselization $K(y)^h$ of degree at most $q$, with $x^q \in K(y)^h$. This is a tower of steps of degree $p$. This section treats only the first of these steps, and only when the field is immediate over $K_0$ and $\Lambda(y) < \infty$. Question 4.7.25 stays open until the descent of Section 4.9 is treated.
- A tower of steps. Theorem 4.10.20 treats one step over $F_0 \subseteq K_0(y)^h$, and the new generator $z'$ lies in $F^h$. For a second step over $F$ the right side is an element of $F^h = K_0(z')^h$, but the field $F$ is not of the form $F_0(z)$ with $F_0 \subseteq K_0(z')^h$ and $z' \in F_0$, unless $z' \in F$. The section does not treat a tower, and it does not treat a mixed tower with purely inseparable and Artin-Schreier steps.
- Value groups that are not finitely generated. The base is $K_0 = k(u_1, \dots, u_m)$ with the monomial valuation, so $\Gamma = \mathbb{Z}^m$. The classes of Step 2 of Theorem 4.10.18 and the lattice of Lemma 4.5.13 use this. The section does not treat a base whose value group is not finitely generated.
- Rank more than one. The proofs use values in $\mathbb{R}$, the supremum $\Lambda$, the disc systems and the Gauss norm. They do not apply to a valuation of rank 2 or more (Remark 4.10.23).
- Defect number 2 or more. Let $d(\nu) = \operatorname{trdeg}_kF - \text{(rational rank)} - \text{(residue transcendence degree)}$. The fields of this section have $d(\nu) = 1$. For $d(\nu) \ge 2$ the base of the last step is not a field of admissible series, and the section does not apply.
- The global problem. The section works along one valuation, for one step. It does not give a regular center of a step of degree $p$ over a general regular model.
- A generator in $F$. Theorem 4.10.20 gives $F \subseteq K_0(z')^h$ with $z' \in F^h$, and in general $z' \notin F$. So it does not show that $(F/K_0, \nu)$ is henselian rational in the sense of Kuhlmann, and it does not give local uniformization of $\nu$ on $F$. Examples 4.10.21 and 4.10.22 are cases with $z' \in F$.
- The open statement. Local uniformization in characteristic $p$ in transcendence degree 4 or more stays open.

Local uniformization in characteristic $p$ in transcendence degree 4 or more is open (Volume 9, Conjecture 2.3.1, for transcendence degree 4). Resolution of singularities in characteristic $p$ in dimension 4 or more is open. This section does not prove either of them. It proves one case of one step.

We state the status of the parts of this section in plain words.

- Lemma 4.10.1 is Krasner's lemma, and it is known. Lemmas 4.10.2, 4.10.3, 4.10.4, 4.10.7 and 4.10.8, Definition 4.10.10 and the examples are elementary. We prove them here in full.
- Lemmas 4.10.5 and 4.10.6, Proposition 4.10.9, Lemmas 4.10.11 to 4.10.15, Theorem 4.10.16, Lemma 4.10.17, Theorem 4.10.18, Proposition 4.10.19 and Theorem 4.10.20 are a result of this project. The proofs are new, and they are not yet in a journal. The proofs were read inside the project only. An outside expert has not yet read them.
- The proofs use from Section 4.5 Lemmas 4.5.1, 4.5.2 and 4.5.7 to 4.5.9, Theorem 4.5.3, Corollary 4.5.6, Proposition 4.5.12 (in Remark 4.10.23 only), Lemma 4.5.13 and the proof of Theorem 4.5.14; from Section 4.8 Definition 4.8.1, Theorem 4.8.3 (as a model for the proof of Theorem 4.10.18) and Corollary 4.8.4; and they refer to Section 4.9 and Question 4.7.25.
- No statement of this section is in Lean.

### References and remarks

Hensel's lemma, the henselization, the uniqueness of the extension of a valuation of a henselian field, the fact that a complete field of rank one is henselian, the characterization of henselian fields by the Hensel property and the fact that a field of formal series is henselian are in [Kuh-book]. Krasner's lemma is a standard part of the theory of henselian fields; we give the proof. The pseudo Cauchy sequences and Theorem 4.5.3 are from [Kap42, Theorems 2 and 3], and Corollary 4.5.6 uses the generalized stability theorem [Kuh10, Theorem 1.1]. The Weierstrass preparation theorem in the Tate algebra is in S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984, Section 5.2.2, Theorem 1, with the definition of a distinguished series in Section 5.2.1. Henselian rationality is from F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508; its theorems need a tame or separably tame base, and the base of this section is not of this kind. The problem (HR) of henselian rationality over a base that is not tame is in F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135; Theorem 4.10.20 is a case of a weaker form, with a generator in $F^h$. The fields that are not henselian rational in Remark 4.10.23 are from F.-V. Kuhlmann, Elementary properties of power series fields over finite fields, J. Symbolic Logic 66 (2001), 771-791. The use of henselian rationality for local uniformization is in [KK09], and local uniformization of Abhyankar valuations is [KK05]. The reduction of local uniformization to steps of degree $p$ is from [Tem13]; see Sections 4.1 to 4.3. Temkin names the descent from a purely inseparable extension as a problem in [Tem13, Remark 1.3.5].
