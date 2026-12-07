---
title: Punctual uniformization for rational rank one valuations with a dense coordinate subspace
nodes: [SG000000BV, SG0000001J, SG0000001H]
sources: [Abh56, Mat, CLS, Kap42, CM17, KK05, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Punctual uniformization for rational rank one valuations with a dense coordinate subspace

Sections 12.48 and 12.49 prove punctual local uniformization for product valuations. A product coordinate adds $1$ to the rational rank, so these methods say nothing about a valuation of rank one and rational rank $1$ whose value group is not discrete. Problem 12.48.11, item 5, and Problem 12.49.9, item 1, ask for such a valuation at the origin of $\mathbb{A}^4_k$. This section proves $\mathrm{PLU}(A, v)$ and the pointwise step for a large class of them: those for which $F = k(x_1, \dots, x_4)$ is generated over a subfield $E$ of transcendence degree $2$ by two elements that lie in the closure of $E$, with the coordinates polynomial in these two elements over a finitely generated subring of $\mathcal{O}_{v_E}$ (Corollary 12.51.5). The class contains every valuation for which some coordinate plane is dense (Corollary 12.51.6), and every valuation whose restriction to some coordinate $3$-space is discrete, with no condition on the fourth coordinate (Corollary 12.51.8).

The idea is simple. Let $z$ lie in the closure of $E$, and let $\eta \in E$ approximate $z$ well. Then each polynomial $f$ in $z$ with coefficients in a model of $E$ is $f(\eta)$ times a unit, and $f(\eta)$ lies in $E$. In transcendence degree $2$, the theorem of Abhyankar (Volume 5, Theorem 1.2.6) makes $f(\eta)$ a unit times a monomial in the parameters of a regular model of $E$ (Lemma 12.48.4). The punctual toric charts of Proposition 14.41.4 then give a regular local ring, and Theorem 14.39.6, part 1, makes it punctual for the original model. This is Theorem 12.51.3. As in Section 12.48, the proof never uses the quadratic sequence of $A$.

The second part of the section shows that this is necessary. Construction 12.51.9 gives an explicit valuation of $k(x, y)$ of rank one with value group $\mathbb{Z}[1/p]$ and residue field $k$, whose quadratic sequence has the finite sum $\sum_i\delta_i = p/(p - 1)$ (Lemma 12.51.10). If further coordinates have values larger than this sum, they never become the least parameter, and the quadratic sequence of the origin does not reach the valuation ring (Proposition 12.51.11). Corollary 12.51.12 gives a valuation of $k(x_1, \dots, x_4)$ in characteristic $p$, with value group $\mathbb{Z}[1/p]$ and residue field $k$, for which $\mathrm{PLU}(A, v)$ and the pointwise step hold but the quadratic sequence of $A$ does not reach $\mathcal{O}_v$. So the hypothesis of Corollary 14.42.6 is sufficient for its conclusion and not necessary.

Lemma 12.51.14 sorts one more element over a field $E$ into three types, by the behaviour of the values $v(z - e)$ with $e \in E$. The density of Theorem 12.51.3 is the first type. The valuations of rank one of $k(x_1, \dots, x_4)$ with residue field $k$ to which Corollary 12.51.5 does not apply stay open, and Problem 12.51.15 states them with the two remaining types.

All proofs are by hand. The external inputs are the theorem of Abhyankar in dimension $2$ (Volume 5, Theorem 1.2.6, from [Abh56]), local uniformization in transcendence degree $2$ (Volume 5, Proposition 3.1.2), the theorem of Chevalley (Volume 3, Theorem 1.3.2), the Abhyankar inequality (Volume 3, Theorem 2.1.5) with Volume 3, Corollary 2.2.4, and standard facts from [Mat]. Through Proposition 14.41.4 the proof also uses [CLS, Theorem 11.1.9]. The results come from a research note of this project and a referee report on it, and the handbook contains only what the referee accepts. No item depends on a computer.

### Conventions

We keep the Conventions of Section 12.48. In particular, affine models, their centers, punctual ideals, punctual local rings, the rings $\mathcal{O}(C, J, \mu)$, $\mu$-minimal elements, fact (A) and the intermediate ring lemma (Lemma 14.13.5, part 2) are as in Section 14.39. $\mathrm{PLU}(C)$ is Definition 14.39.4, part 2, $\mathrm{PMon}(C)$ is Definition 14.41.5, and $\mathrm{PLU}(A, v)$ is Definition 14.42.2. The quadratic sequence of a local ring $R$ along a valuation $\mu$ of rank one, the numbers $\delta_i$ (the least value of $\mu$ on the maximal ideal of the $i$-th ring) and the phrase "reaches $\mathcal{O}_\mu$" are as in the setting of Section 14.40. The natural parameters $x_{j,i}$, the rings $D_j$ and $R_j$, the ratios $e_{j,i}$ and the chart denominators $H_j$ are as in Lemma 12.48.3. A valuation of rank one has its value group embedded in $(\mathbb{R}, +)$.

Let $v$ be a valuation of rank one of a field $F$, and let $E \subseteq F$ be a subfield. An element $a \in F$ is *dense over $E$* if for each real number $K$ there is $e \in E$ with $v(a - e) > K$. If $v$ is nontrivial on $E$, this means that $a$ lies in the closure of $E$ in the completion of $(F, v)$, and $E$ is dense in $F$ in the sense of Definition 3.45.4 if and only if each element of $F$ is dense over $E$ (Lemma 3.45.5, part 4).

In the applications, $k$ is a field, $F = k(x_1, \dots, x_4)$ is a rational function field, $A_0 = k[x_1, \dots, x_4]$, and $A$ is the local ring of $\mathbb{A}^4_k$ at the origin. For a valuation $v$ of $F$ of rank one centered at the origin, the *pointwise step at $v$* means the five statements of Theorem 14.42.4, part 3, for $X = \mathbb{A}^4_k$ and $s$ the origin.

### Dense extensions

**Lemma 12.51.1 (dense elements).** Let $v$ be a valuation of rank one of a field $F$, let $E \subseteq F$ be a subfield, and let $\bar E$ be the set of the elements of $F$ that are dense over $E$.

1. $\bar E$ is a subfield of $F$ that contains $E$.
2. If $F = E(z_1, \dots, z_r)$ with each $z_i$ dense over $E$, then $\bar E = F$. If also $v$ is nontrivial on $E$, then $vF = vE$, and the residue field of $v$ is the residue field of $v|_E$.

Status: proved here, given Lemma 3.45.5.

Lean: none.

*Proof.* 1. Clearly $E \subseteq \bar E$. Let $a, b \in \bar E$ and let $K$ be real. If $v(a - e) > K$ and $v(b - e') > K$, then $v((a \pm b) - (e \pm e')) > K$. For the product we may assume $a, b \ne 0$. Put $c = \min(v(a), v(b), 0)$, and choose $e, e' \in E$ with $v(a - e) > \max(K - c, v(a))$ and $v(b - e') > \max(K - c, v(b))$. Then $v(e') = v(b) \ge c$, and
$$ab - ee' = a(b - e') + e'(a - e)$$
has value greater than $\min(v(a) + K - c, c + K - c) \ge K$. For the inverse, let $a \ne 0$ and choose $e \in E$ with $v(a - e) > \max(v(a), K + 2v(a))$. Then $v(e) = v(a)$, so $e \ne 0$, and $1/a - 1/e = (e - a)/(ae)$ has value greater than $K$.

2. By part 1, $\bar E$ is a field that contains $E$ and each $z_i$, so $\bar E = F$. If $v$ is nontrivial on $E$, then $E$ is dense in $F$ in the sense of Definition 3.45.4, and Lemma 3.45.5, part 2, gives the claims. $\square$

**Lemma 12.51.2 (discrete restrictions).** Let $E_3$ be a field that contains a field $k$, and let $v_3$ be a discrete valuation of $E_3$ of rank one, trivial on $k$, with residue field $k$. Let $\tau \in E_3$ have the least positive value. Then each element of $E_3$ is dense over $k(\tau)$. More precisely, for each $a \in E_3$ and each real $K$ there is $e \in k[\tau, \tau^{-1}]$ with $v_3(a - e) > K$.

Status: proved here.

Lean: none.

*Proof.* The value group is $\mathbb{Z}v_3(\tau)$. Put $a_0 = a$. Given $a_j \ne 0$, write $v_3(a_j) = m_jv_3(\tau)$ with $m_j \in \mathbb{Z}$. The element $a_j/\tau^{m_j}$ has value $0$, so its residue is an element $c_j \in k^\times$, and $a_{j+1} = a_j - c_j\tau^{m_j}$ has a value larger than $v_3(a_j)$, or is $0$. If some $a_j$ is $0$, then $a \in k[\tau, \tau^{-1}]$. Otherwise the integers $m_j$ increase strictly, so $v_3(a_j) \to \infty$, and $a - a_j \in k[\tau, \tau^{-1}]$ for each $j$. $\square$

### The theorem for dense extensions

In this subsection we fix the following setting. Let $k$ be a field, let $E/k$ be a function field of transcendence degree $m \ge 1$, and let $v_E$ be a nontrivial valuation of $E/k$ of rank one with residue field $k$. Let $D_0$ be an affine model of $v_E$ whose local ring $R_0$ at its center $\mathfrak{d}_0$ is regular, and use the notation of Lemma 12.48.3 for its quadratic sequence. Assume that this quadratic sequence reaches $\mathcal{O}_{v_E}$. Let $F = E(z_1, \dots, z_r)$ with $r \ge 1$ and $z_1, \dots, z_r$ algebraically independent over $E$, and let $v$ be a valuation of $F$ of rank one that extends $v_E$, with $v(z_i) > 0$ and $z_i$ dense over $E$ for each $i$. Put $\tilde C = D_0[z_1, \dots, z_r]$.

By Lemma 12.48.4, the assumption on the quadratic sequence holds if $m = 2$, and it holds if $v_E$ is discrete.

**Theorem 12.51.3 (punctual uniformization over a dense extension).** In this setting:

1. $vF = vE$, and the residue field of $v$ is $k$. The ring $\tilde C$ is an affine model of $v$. Its center is $\tilde{\mathfrak{c}} = \mathfrak{d}_0\tilde C + (z_1, \dots, z_r)$, and $\tilde C/\tilde{\mathfrak{c}} = k$.
2. $\mathrm{PLU}(C)$ holds for each affine model $C$ of $v$ with $C \subseteq \tilde C$.
3. $\mathrm{PMon}(C)$ holds for each affine model $C$ of $v$ with $C \subseteq \tilde C$.

Status: proved here, given Lemmas 12.48.3, 12.48.4 and 12.51.1, Proposition 14.41.4, Theorem 14.39.6, part 1, fact (A), Lemma 14.13.5, Lemma 3.43.2 (D1) and [Mat, Theorems 14.2, 14.3 and 20.3].

Lean: none.

*Proof.* 1. The first sentence is Lemma 12.51.1, part 2. The ring $\tilde C$ is a finitely generated $k$-algebra with fraction field $F$. It lies in $\mathcal{O}_v$, because $D_0 \subseteq \mathcal{O}_{v_E}$ and $v(z_i) > 0$. Let $f = \sum_\alpha c_\alpha z^\alpha \in \tilde C$ with $c_\alpha \in D_0$. The terms with $\alpha \ne 0$ have positive value, so $v(f) > 0$ if and only if $v(c_0) > 0$, that is, $c_0 \in \mathfrak{d}_0$. So $\tilde{\mathfrak{c}} = \mathfrak{d}_0\tilde C + (z)$, and $\tilde C/\tilde{\mathfrak{c}} = D_0/\mathfrak{d}_0$, which lies between $k$ and the residue field $k$ of $v_E$.

2. Let $C \subseteq \tilde C$ be an affine model of $v$, with center $\mathfrak{c}$, and let $Z \subseteq \mathcal{O}_v$ be finite.

*Step 0 (bookkeeping).* Let $\beta_1, \dots, \beta_s$ be generators of the $k$-algebra $D_0$ together with $z_1, \dots, z_r$. Then $\tilde C = C[\beta_1, \dots, \beta_s]$. Since $C$ has fraction field $F$, there is $h_0 \in C \setminus \{0\}$ with $h_0\beta_l \in C$ for each $l$. The ideal $\mathfrak{c}$ is not $0$, because $v$ is nontrivial and $C$ has fraction field $F$. Choose nonzero generators $c_1, \dots, c_q$ of $\mathfrak{c}$. Write each $\zeta \in Z$ as $\zeta = f_\zeta/g_\zeta$ with $f_\zeta, g_\zeta \in C \setminus \{0\}$. Let $\Phi \subseteq \tilde C \setminus \{0\}$ be the finite set of the elements $f_\zeta$, $g_\zeta$, $h_0$ and $c_1, \dots, c_q$.

*Step 1 (approximation).* Put $x = x_{0,1}$, so $v(x) > 0$. Choose an integer $K \ge 1$ with $Kv(x) > v(f)$ for each $f \in \Phi$ and $Kv(x) > v(z_i)$ for each $i$. Since $z_i$ is dense over $E$, there is $\eta_i \in E$ with $v(z_i - \eta_i) > Kv(x)$. Then $v(\eta_i) = v(z_i) > 0$. Write $\eta_i = a_i/b_i$ with $a_i, b_i \in D_0 \setminus \{0\}$, and put
$$w_i = \frac{z_i - \eta_i}{x^K},\qquad v(w_i) > 0.$$

*Step 2 (expansion).* Let $f \in \Phi$. In the polynomial ring $D_0[Z_1, \dots, Z_r, W_1, \dots, W_r]$ write $f(Z + W) = \sum_\alpha f_\alpha(Z)W^\alpha$ with $f_\alpha \in D_0[Z]$ and $f_0 = f$. This identity holds in every characteristic. Put $f(\eta) = f(\eta_1, \dots, \eta_r) \in E$. Substituting $Z = \eta$ and $W = x^Kw$ gives
$$f = f(\eta) + x^KG_f,\qquad G_f = \sum_{\alpha \ne 0} f_\alpha(\eta)\,x^{K(|\alpha| - 1)}w^\alpha \in D_0[\eta][w] \subseteq \mathcal{O}_v.$$
So $v(f - f(\eta)) \ge Kv(x) > v(f)$. Hence $v(f(\eta)) = v(f) \ge 0$, in particular $f(\eta) \ne 0$, and
$$f = f(\eta)(1 + u_f),\qquad u_f = \frac{x^K}{f(\eta)}G_f,\qquad v(u_f) > 0.$$

*Step 3 (the level).* Put $b = b_1 \cdots b_r$. For $f \in \Phi$ let $d_f$ be the total degree of $f$ in $z$. Then $n_f = b^{d_f}f(\eta)$ is a nonzero element of $D_0$. By Lemma 12.48.4 there is a level $\ell$ such that, for each $n \ge \ell$, the elements $a_i$, $b_i$, $x$ and $n_f$ ($f \in \Phi$) and the element $H_n$ are units of $R_n$ times monomials, with exponents in $\mathbb{N}$, in the natural parameters $t = (t_1, \dots, t_m) = (x_{n,1}, \dots, x_{n,m})$. The following elements of $E$ have values at least $0$, so they lie in $\mathcal{O}_{v_E}$: the $\eta_i$; for $f \in \Phi$, the elements $f(\eta)$ and $x^K/f(\eta)$; for $\zeta \in Z$, the elements $f_\zeta(\eta)/g_\zeta(\eta)$, whose value is $v(\zeta)$. The sequence reaches $\mathcal{O}_{v_E}$ and the rings $R_j$ increase, so we can choose $n \ge \ell$ such that all these finitely many elements lie in $R_n$. Put $H = H_n$.

Each $\eta_i$ and each $f(\eta)$ with $f \in \Phi$ is a unit of $R_n$ times $t^\gamma$ with $\gamma \in \mathbb{N}^m$. Indeed, $f(\eta) = n_f/b^{d_f}$ is a unit times $t^\gamma$ with $\gamma \in \mathbb{Z}^m$. Write $\gamma = \gamma^+ - \gamma^-$ with $\gamma^\pm \in \mathbb{N}^m$ of disjoint supports. Then $f(\eta)t^{\gamma^-}$ is a unit times $t^{\gamma^+}$. The ring $R_n$ is a unique factorization domain, the $t_j$ are prime elements (proof of Lemma 12.48.4), and they are pairwise not associate, because their images in $\mathfrak{m}_n/\mathfrak{m}_n^2$ are linearly independent. Since $f(\eta) \in R_n$, a $t_j$ with $\gamma^-_j > 0$ would divide $t^{\gamma^+}$, which is impossible. So $\gamma^- = 0$. The same argument applies to $\eta_i = a_i/b_i$.

*Step 4 (the model $B$).* Put $h = Hbx^K \in D_0$, and
$$B = D_n[\eta_1, \dots, \eta_r, w_1, \dots, w_r].$$
Since $z_i = \eta_i + x^Kw_i$, we have $\tilde C \subseteq B$, and $B = \tilde C[\gamma_1, \dots, \gamma_{q'}]$, where the $\gamma_j$ are the ratios $e_{l,i}$ with $l < n$ of Lemma 12.48.3, the $\eta_i$ and the $w_i$. Each $h\gamma_j$ lies in $\tilde C$:
$$he_{l,i} = (He_{l,i})\,bx^K,\qquad h\eta_i = H\Big(\prod_{l \ne i}b_l\Big)a_ix^K,\qquad hw_i = H\Big(\prod_{l \ne i}b_l\Big)(b_iz_i - a_i),$$
and $He_{l,i} \in D_0$ by Lemma 12.48.3, part 3. Since $\tilde C = C[\beta]$ and $h_0\beta_l \in C$, there is $d \ge 0$ with $h_0^dh \in C$ and $h_0^dh\gamma_j \in C$ for each $j$. Put $h' = h_0^{d+1}h \in C \setminus \{0\}$. Then $h'\beta_l = (h_0\beta_l)(h_0^dh) \in C$ and $h'\gamma_j = h_0(h_0^dh\gamma_j) \in C$. So $B = C[\beta, \gamma] = C[I/h']$ with $I = (h', h'\beta_l, h'\gamma_j)$, in the form of Lemma 14.13.5, part 5. The ring $B$ is a finitely generated $k$-algebra with fraction field $F$, and $B \subseteq \mathcal{O}_v$, because $D_n \subseteq \mathcal{O}_{v_E}$, $\eta_i \in R_n$ and $v(w_i) > 0$. So $B$ is an affine model of $v$.

We have $D_n \subseteq D_n[\eta] \subseteq R_n$, so by the intermediate ring lemma the local ring of $D_n[\eta]$ at its center is $R_n$. The elements $w_i$ arise from the $z_i$ by an affine change of variables over $E$, so they are algebraically independent over $E$, and $B = D_n[\eta][w]$ is a polynomial ring over $D_n[\eta]$. The argument of part 1, with $D_n[\eta]$ in place of $D_0$ and $w$ in place of $z$, shows that the center $\mathfrak{b}$ of $B$ is generated by the center of $D_n[\eta]$ and the $w_i$. So $B \subseteq R_n[w] \subseteq B_{\mathfrak{b}}$, and by the intermediate ring lemma $B_{\mathfrak{b}}$ is the localization of the polynomial ring $R_n[w]$ at the maximal ideal generated by $t_1, \dots, t_m, w_1, \dots, w_r$. This local ring is essentially of finite type over $k$, with fraction field $F$ and residue field $k$, so it has dimension $m + r$ by Lemma 3.43.2 (D1). Its maximal ideal has $m + r$ generators. So $B_{\mathfrak{b}}$ is regular, and $X = (t_1, \dots, t_m, w_1, \dots, w_r)$ is a regular system of parameters of $B_{\mathfrak{b}}$ that lies in $B$.

*Step 5 ($Z$ lies in $B_{\mathfrak{b}}$).* Let $f \in \Phi$. Then $u_f = (x^K/f(\eta))G_f$ with $x^K/f(\eta) \in R_n \subseteq B_{\mathfrak{b}}$ and $G_f \in B$. So $u_f \in B_{\mathfrak{b}}$, and $v(u_f) > 0$. Since $v$ dominates $B_{\mathfrak{b}}$, $u_f$ lies in the maximal ideal of $B_{\mathfrak{b}}$, and $1 + u_f$ is a unit of $B_{\mathfrak{b}}$. For $\zeta \in Z$,
$$\zeta = \frac{f_\zeta(\eta)}{g_\zeta(\eta)}\cdot\frac{1 + u_{f_\zeta}}{1 + u_{g_\zeta}} \in B_{\mathfrak{b}},$$
because the first factor lies in $R_n$.

*Step 6 (monomial form).* By Steps 2 and 3, each $f \in \Phi$ is a unit of $B_{\mathfrak{b}}$ times $t^{\gamma_f}$ with $\gamma_f \in \mathbb{N}^m$. This applies to $h_0$ and to $c_1, \dots, c_q$. The element $h = Hbx^K$ is a unit of $R_n$ times a monomial in $t$ by Step 3. So $h' = h_0^{d+1}h$ is a unit of $B_{\mathfrak{b}}$ times a monomial in $t$.

*Step 7 (the toric chart).* By fact (A) there is $N \ge 1$ with $v(g) \ge v(h')$ for each $g \in \mathfrak{c}^N$. Let $G_N$ be the set of the products of $N$ elements of $\{c_1, \dots, c_q\}$. It generates $\mathfrak{c}^N$. By Step 6, each $g/h'$ with $g \in G_N$ is a unit of $B_{\mathfrak{b}}$ times $X^a$ with $a \in \mathbb{Z}^{m+r}$, and its $w$-exponents are $0$. It lies in $\mathcal{O}_v$. The valuation $v$ is nontrivial of rank one, and its residue field $k$ is algebraic over $k$. So Proposition 14.41.4 applies to $B$, $X$ and the finite set $Z'' = \{g/h' : g \in G_N\}$. Let $L$ be the punctual ideal of $B$ that it gives (it is called $I$ there), and put $R' = \mathcal{O}(B, L, v)$. Then $R'$ is regular of dimension $m + r$, and $Z'' \subseteq R'$. The ring $R'$ is local, contains $B$ and is dominated by $v$, so $B_{\mathfrak{b}} \subseteq R'$, and $Z \subseteq R'$ by Step 5.

*Step 8 (punctual for $C$).* Put $P = I + \mathfrak{c}^N$, $C_P = C[P/h']$ and $S_P = \mathcal{O}(C, P, v)$ as in Theorem 14.39.6. Then $C_P = B[g/h' : g \in G_N] \subseteq R'$. The ring $R'$ is local and dominated by $v$, so it contains the local ring of $C_P$ at its center, which is $S_P$. By Theorem 14.39.6, part 1, applied to $C \subseteq B$ and $L$, the ring $R'$ is a punctual local ring of $C$. It is regular and contains $Z$. So $\mathrm{PLU}(C)$ holds.

3. Let $\mathcal{F} \subseteq C \setminus \{0\}$ be finite. Run Steps 0 to 8 with $Z = \emptyset$ and with the elements of $\mathcal{F}$ added to $\Phi$, and add to $Z''$ the monomials $t^{\gamma_f}$ with $f \in \mathcal{F}$. They lie in $\mathcal{O}_v$, because $\gamma_f \in \mathbb{N}^m$. Proposition 14.41.4, part 2, gives elements $y_1, \dots, y_s$ that are part of a regular system of parameters of $R'$. By its part 3, each $t^{\gamma_f}$ is a unit of $R'$ times $y_1^{c_1} \cdots y_s^{c_s}$ with $c_j \in \mathbb{N}$. So $f = (\text{unit})\,t^{\gamma_f}(1 + u_f)$ is a unit of $R'$ times a monomial, with exponents in $\mathbb{N}$, in this regular system of parameters. Since $R'$ is a punctual local ring of $C$, $\mathrm{PMon}(C)$ holds. $\square$

The proof needs reaching only for the quadratic sequence of $R_0$, in dimension $m$. It uses no quadratic sequence in dimension $m + r$. The numbers $\eta_i$ are chosen after $\Phi$, and $\Phi$ depends on $Z$, but nothing later feeds back into these choices. The exponent $d$ is chosen after the level $n$, and $h_0^d$ is a unit times a monomial for each $d$, so this order causes no problem either. If $vE$ has rational rank $1$, then the values of $t_1, \dots, t_m$ span a $\mathbb{Q}$-vector space of dimension $1$, and Proposition 14.41.4 is used with $s = 1$. Its proof covers this case: the regular cone is a ray, and its primitive vector extends to a basis of $\mathbb{Z}^{m+r}$.

**Remark 12.51.4 (comparison with Sections 12.48 and 13.8).** Theorem 12.48.6 treats additional coordinates that are monomial with values that are independent of $vE$. Theorem 12.51.3 treats additional coordinates that are dense over $E$, and then $vF = vE$. Definition 13.8.1 (the complete case) asks for $F$ to be dense over a subfield on which the valuation is an Abhyankar valuation. If $v$ has rational rank $1$ and residue field $k$, such a subfield has transcendence degree $1$ and value group isomorphic to $\mathbb{Z}$ (Volume 3, Corollary 2.2.4), so $vF \cong \mathbb{Z}$ by Lemma 3.45.5, part 2. So for the valuations of this section with a value group that is not discrete, the complete case does not apply, and Theorem 12.51.3 uses a dense subfield of transcendence degree $2$ instead, with the theorem of Abhyankar in place of [KK05].

Status: proved here, given Volume 3, Corollary 2.2.4 and Lemma 3.45.5.

Lean: none.

### Consequences in dimension 4

**Corollary 12.51.5 (dense subfields of transcendence degree 2).** Let $k$ be a field, and let $v$ be a valuation of $F = k(x_1, \dots, x_4)$ of rank one with residue field $k$, centered at the origin. Assume that there are a subfield $E \subseteq F$ that contains $k$ and has transcendence degree $2$ over $k$, elements $z_1, z_2 \in F$ with positive values, and a finitely generated $k$-subalgebra $D \subseteq \mathcal{O}_{v_E}$, where $v_E = v|_E$, with these properties:

- $F = E(z_1, z_2)$;
- $z_1$ and $z_2$ are dense over $E$;
- $x_1, \dots, x_4 \in D[z_1, z_2]$.

Then:

1. $\mathrm{PLU}(A_0)$ and $\mathrm{PMon}(A_0)$ hold for $v$.
2. $\mathrm{PLU}(A, v)$ holds. For each input $(X, I, s, f \colon Y \to X_s)$ over $k$ with $X = \mathbb{A}^4_k$ and $s$ the origin, $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form, and one $\mathfrak{m}$-primary ideal $J$ of $A$ works for finitely many inputs at the same time. The pointwise step at $v$ holds.
3. $vF = vE$.

Status: proved here, given Theorem 12.51.3, Volume 5, Proposition 3.1.2, Volume 5, Theorem 1.2.6, Lemma 12.48.4, Lemma 14.42.3, Theorem 14.42.4 and Lemma 12.38.15.

Lean: none.

*Proof.* Since $F$ has transcendence degree $4$ and $F = E(z_1, z_2)$, the elements $z_1, z_2$ are algebraically independent over $E$. A subfield of a finitely generated extension of $k$ that contains $k$ is finitely generated over $k$, so $E/k$ is a function field of transcendence degree $2$. The valuation $v_E$ has rank one. Its residue field lies between $k$ and the residue field $k$ of $v$, so it is $k$. It is nontrivial: if $v_E$ were trivial, then for $e \in E^\times$ we would have $v(z_1 - e) = 0$, because $v(e) = 0 < v(z_1)$, and $v(z_1 - 0) = v(z_1)$, so the values $v(z_1 - e)$ would be bounded by $v(z_1)$, against the density of $z_1$.

The generators of $D$ lie in $\mathcal{O}_{v_E}$. By Volume 5, Proposition 3.1.2, $v_E$ has local uniformization, so there is an affine model $D'$ of $v_E$ whose local ring at its center is regular and contains these generators. Put $D_0 = D'[D]$. Then $D' \subseteq D_0 \subseteq D'_{\mathfrak{d}'}$, so by the intermediate ring lemma the local ring $R_0$ of $D_0$ at its center is $D'_{\mathfrak{d}'}$, which is regular. By Lemma 12.48.4 with $m = 2$ (Volume 5, Theorem 1.2.6), the quadratic sequence of $R_0$ along $v_E$ reaches $\mathcal{O}_{v_E}$. So the setting of Theorem 12.51.3 holds with $r = 2$. The ring $A_0$ is an affine model of $v$, because $v$ is centered at the origin, and $A_0 \subseteq D[z] \subseteq D_0[z] = \tilde C$. Theorem 12.51.3 gives part 1 and part 3.

2. $\operatorname{Spec} A_0 = \mathbb{A}^4_k$ is an affine open neighbourhood of the origin in $X = \mathbb{A}^4_k$. By Lemma 14.42.3, $\mathrm{PLU}(A_0)$ gives $\mathrm{PLU}(A, v)$. Theorem 14.42.4, part 1, gives $\mathrm{LU}^{\rm rel}(v, Y)$ in blowup form for each input with this $X$ and this $s$, with one ideal $J$ for finitely many inputs. Since $v$ has rank one, it satisfies (C) by Lemma 12.38.15, and Theorem 14.42.4, part 3, gives the pointwise step. $\square$

The subfield $E$ need not be generated by coordinates, and $z_1, z_2$ need not be coordinates. Corollary 12.51.8 uses this freedom.

**Corollary 12.51.6 (a dense coordinate plane).** Let $k$ be a field, and let $v$ be a valuation of $F = k(x_1, \dots, x_4)$ of rank one with residue field $k$, centered at the origin. Assume that, after a renumbering of the coordinates, $x_3$ and $x_4$ are dense over $k(x_1, x_2)$. Then the conclusions of Corollary 12.51.5 hold.

Status: proved here, given Corollary 12.51.5.

Lean: none.

*Proof.* Take $E = k(x_1, x_2)$, $D = k[x_1, x_2]$ and $(z_1, z_2) = (x_3, x_4)$. Since $v$ is centered at the origin, each $x_i$ has positive value, so $D \subseteq \mathcal{O}_{v_E}$, and $F = E(x_3, x_4)$. Corollary 12.51.5 applies. $\square$

**Example 12.51.7 (power series in two variables).** Let $v_E$ be any valuation of rank one of $E = k(x_1, x_2)$ with residue field $k$ and with $v_E(x_1), v_E(x_2) > 0$, and let $\hat E$ be the completion of $(E, v_E)$. For $P \in k[[X, Y]]$ without constant term, the partial sums of $P(x_1, x_2)$ by total degree form a Cauchy sequence, because the terms of degree $j$ have value at least $j\min(v_E(x_1), v_E(x_2))$. So $P(x_1, x_2)$ is an element of $\hat E$ of positive value. Let $P, Q \in k[[X, Y]]$ be without constant term, put $x_3 = P(x_1, x_2)$ and $x_4 = Q(x_1, x_2)$, and assume that $x_1, \dots, x_4$ are algebraically independent over $k$. Let $v$ be the restriction of the valuation of $\hat E$ to $F = k(x_1, \dots, x_4)$. It has rank one and residue field $k$, it is centered at the origin, and $x_3, x_4$ are dense over $E$. So Corollary 12.51.6 applies to $v$. If the value group of $v_E$ is not discrete and has rational rank $1$, then so has the value group of $v$ (Lemma 12.51.1). Corollary 12.51.12 gives an explicit choice of $v_E$ and the existence of such series $P$ and $Q$, which there depend on $x_1$ only.

Status: proved here, given Corollary 12.51.6 and Lemma 12.51.1.

Lean: none.

**Corollary 12.51.8 (a discrete coordinate $3$-space).** Let $k$ be a field, and let $v$ be a valuation of $F = k(x_1, \dots, x_4)$ of rank one with residue field $k$, centered at the origin. Assume that the restriction of $v$ to $k(x_a, x_b, x_c)$ is discrete for three distinct indices $a, b, c$. Then the conclusions of Corollary 12.51.5 hold. There is no condition on the fourth coordinate.

Status: proved here, given Corollary 12.51.5, Lemmas 12.48.3, 12.48.4 and 12.51.2, and Lemma 14.40.1, part 3.

Lean: none.

*Proof.* Renumber so that $E_3 = k(x_1, x_2, x_3)$ carries the discrete valuation $v_3 = v|_{E_3}$. It has rank one, it is nontrivial because $v(x_1) > 0$, and its residue field is $k$. The ring $D^{(3)}_0 = k[x_1, x_2, x_3]$ is an affine model of $v_3$ with center $(x_1, x_2, x_3)$, because this ideal is maximal and lies in the center. Its local ring at the center is regular of dimension $3$. Let $D^{(3)}_j$, $R^{(3)}_j$ and the natural parameters $t_{j,1}, t_{j,2}, t_{j,3}$ be as in Lemma 12.48.3, starting from $x_1, x_2, x_3$. By Lemma 14.40.1, part 3, the quadratic sequence reaches $\mathcal{O}_{v_3}$.

Each $D^{(3)}_j$ is the polynomial ring $k[t_{j,1}, t_{j,2}, t_{j,3}]$. For $j = 0$ this is clear. If it holds for $j$, then $D^{(3)}_{j+1} = D^{(3)}_j[e_{j,2}, e_{j,3}] = k[t_{j,1}, e_{j,2}, e_{j,3}]$, because $t_{j,i} = t_{j,1}e_{j,i}$. These three elements generate the field $E_3$ of transcendence degree $3$, so they are algebraically independent. The natural parameters of level $j + 1$ are $t_{j,1}$ and the $e_{j,i} - c_{j,i}$ with $c_{j,i} \in k$, in some order, and they generate the same polynomial ring.

Let $\tau \in E_3$ have the least positive value $\gamma$. Since the sequence reaches $\mathcal{O}_{v_3}$, there is $n$ with $\tau \in R^{(3)}_n$. Then $\tau$ lies in the maximal ideal of $R^{(3)}_n$, which is generated by $t_{n,1}, t_{n,2}, t_{n,3}$, so $\gamma = v(\tau) \ge \min_j v(t_{n,j})$. Each $v(t_{n,j})$ is a positive value of $v_3$, so it is at least $\gamma$. Hence some natural parameter $s = t_{n,j_0}$ has $v(s) = \gamma$. Let $z_1, z_2$ be the two other natural parameters of level $n$.

Put $E = k(s, x_4)$ and $D = k[s, x_4]$. Since $k(s, z_1, z_2) = E_3$ and $F = E_3(x_4)$ has transcendence degree $4$, the elements $s, z_1, z_2, x_4$ are algebraically independent. So $E$ has transcendence degree $2$, and $F = E(z_1, z_2)$. The elements $s$ and $x_4$ have positive values, so $D \subseteq \mathcal{O}_{v_E}$, and $z_1, z_2$ have positive values. By Lemma 12.51.2 with $\tau = s$, the elements $z_1, z_2$ are dense over $k(s) \subseteq E$. Finally $x_1, x_2, x_3 \in D^{(3)}_0 \subseteq D^{(3)}_n = k[s, z_1, z_2]$, so $x_1, \dots, x_4 \in D[z_1, z_2]$. Corollary 12.51.5 applies. $\square$

For example, let $v(x_1) = 2$ and $v(x_2) = 3$, and let the restriction to $k(x_1, x_2, x_3)$ be discrete with least positive value $1$. Then one can take $s = x_2/x_1$ directly, with $D = k[x_2/x_1, x_4]$ and $(z_1, z_2) = (x_1, x_3)$ (Exercise 4).

### A valuation of the plane with value group $\mathbb{Z}[1/p]$

**Construction 12.51.9.** Let $k$ be a field and let $p \ge 2$ be an integer. Put $E = k(x, y)$, $D_0 = k[x, y]$, $X_0 = x$ and $Y_0 = y$. Given a polynomial ring $D_j = k[X_j, Y_j]$ with $X_j, Y_j \in E$, write $j = bp + i$ with $b \ge 0$ and $0 \le i \le p - 1$, and define:

- *move M*, if $i \le p - 2$: $X_{j+1} = X_j/Y_j$, $Y_{j+1} = Y_j$, and $D_{j+1} = D_j[X_j/Y_j]$;
- *move T*, if $i = p - 1$: $X_{j+1} = X_j$, $Y_{j+1} = Y_j/X_j - 1$, and $D_{j+1} = D_j[Y_j/X_j]$.

In both cases $D_{j+1} = k[X_{j+1}, Y_{j+1}]$, because $X_j = X_{j+1}Y_{j+1}$ after M and $Y_j = X_{j+1}(Y_{j+1} + 1)$ after T. The two generators generate $E$, so $D_{j+1}$ is a polynomial ring. Put $R_j = (D_j)_{(X_j, Y_j)}$, a regular local ring of dimension $2$ with residue field $k$. So each block of $p$ steps is $M^{p-1}T$.

Status: definition.

Lean: none.

**Lemma 12.51.10 (the valuation of Construction 12.51.9).** In Construction 12.51.9:

1. $S = \bigcup_j R_j$ is a valuation ring of $E$. Its valuation $v_2$ has rank one and residue field $k$. With the normalization $v_2(x) = 1$, its value group is $\mathbb{Z}[1/p]$. The sequence $(R_j)$ is the quadratic sequence of $R_0 = k[x, y]_{(x, y)}$ along $v_2$.
2. For $bp \le j \le bp + p - 1$ we have $v_2(X_j) = (p - i)p^{-b-1}$, $v_2(Y_j) = p^{-b-1}$ and $\delta_j = p^{-b-1}$. Hence $\sum_j\delta_j = \sum_{b \ge 0}p^{-b} = p/(p - 1)$.
3. Let $p$ be a prime with $\operatorname{char} k = p$, and put $E_0 = k(x, y^p)$. Then $E/E_0$ is purely inseparable of degree $p$, $v_2|_{E_0}$ has exactly one extension to $E$, and $E/E_0$ is immediate. The extension of henselizations has degree $p$ and defect $p$ (Volume 3, Definition 3.2.1).

Status: proved here, given Volume 3, Theorem 1.3.2, Theorem 2.1.5, Corollary 2.2.4, Proposition 1.2.5, Theorem 3.4.11 and Proposition 3.4.14, Volume 5, Definition 1.1.2 and Theorem 1.2.6, and [Mat, Theorems 14.2, 14.3 and 20.3].

Lean: none.

*Proof.* 1. In both moves $X_j$ and $Y_j$ lie in the maximal ideal $\mathfrak{m}_{j+1}$ of $R_{j+1}$, by the two identities of the construction. So $R_j \subseteq R_{j+1}$ and $\mathfrak{m}_{j+1} \cap R_j = \mathfrak{m}_j$. Hence $S$ is a local ring with maximal ideal $\bigcup_j\mathfrak{m}_j$. By the theorem of Chevalley (Volume 3, Theorem 1.3.2) there is a valuation ring $\mathcal{O}_w$ of $E$ that dominates $S$. It contains $k$, so $w$ is trivial on $k$.

Domination fixes each step. After a move M, $X_j/Y_j \in \mathfrak{m}_w$, so $w(X_j) > w(Y_j)$. Then $Y_j$ is $w$-minimal in $\mathfrak{m}_j = (X_j, Y_j)$, the ring $R_j[\mathfrak{m}_j/Y_j]$ is $R_j[X_j/Y_j]$, and its center contains the maximal ideal $(X_{j+1}, Y_{j+1})$. After a move T, $Y_j/X_j - 1 \in \mathfrak{m}_w$, so $w(Y_j) = w(X_j)$, the element $X_j$ is $w$-minimal in $\mathfrak{m}_j$, and the center of $R_j[Y_j/X_j]$ contains the maximal ideal $(X_{j+1}, Y_{j+1})$. In both cases $R_{j+1}$ is the local ring of $R_j[\mathfrak{m}_j/a]$ at the center of $w$, with $a$ a $w$-minimal element of $\mathfrak{m}_j$. So $R_{j+1}$ is the quadratic transform of $R_j$ along $w$ (Volume 5, Definition 1.1.2), and $(R_j)$ is the quadratic sequence of $R_0$ along $w$. By the theorem of Abhyankar (Volume 5, Theorem 1.2.6), $\mathcal{O}_w = S$. In particular $\mathfrak{m}_w = \bigcup_j\mathfrak{m}_j$, and the residue field of $w$ is the union of the residue fields $k$ of the $R_j$, which is $k$.

Put $\gamma_b = w(Y_{bp}) > 0$. In block $b$ the moves M do not change $Y$, and each of them subtracts $\gamma_b$ from the value of $X$. So $w(X_{bp+i}) = w(X_{bp}) - i\gamma_b$ for $i \le p - 1$, and $w(Y_{bp+i}) = \gamma_b$. The move T at $i = p - 1$ needs $w(X_{bp+p-1}) = w(Y_{bp+p-1})$, so $w(X_{bp}) = p\gamma_b$. After it, $X_{(b+1)p} = X_{bp+p-1}$ has value $\gamma_b$, and the same argument for block $b + 1$ gives $\gamma_b = p\gamma_{b+1}$. So the value group $\Gamma$ of $w$ contains the group $G = \bigcup_b\mathbb{Z}\gamma_b$, which is isomorphic to $\mathbb{Z}[1/p]$ by $\gamma_b \mapsto p^{-b-1}$, since $w(x) = w(X_0) = p\gamma_0$ goes to $1$. The group $\mathbb{Z}[1/p]$ is not finitely generated, because a finitely generated subgroup of $\mathbb{Q}$ is cyclic.

We do not yet know that $w$ has rank one, so we first bound the rational rank. By the Abhyankar inequality (Volume 3, Theorem 2.1.5), $\operatorname{rr}\Gamma + \operatorname{trdeg}(Ew/k) \le 2$, and $Ew = k$. If $\operatorname{rr}\Gamma = 2$, then $w$ is an Abhyankar valuation, and $\Gamma \cong \mathbb{Z}^2$ by Volume 3, Corollary 2.2.4. Then its subgroup $G$ would be finitely generated, which is false. Since $w$ is nontrivial, $\operatorname{rr}\Gamma = 1$, and the rank of $w$ is $1$ by Volume 3, Proposition 1.2.5. We embed $\Gamma$ in $\mathbb{R}$ with $w(x) = 1$, so $\gamma_b = p^{-b-1}$ and $G = \mathbb{Z}[1/p]$.

It remains to show $\Gamma \subseteq G$. By induction on $j$, $x$ is a unit of $R_j$ times a monomial in $X_j, Y_j$, because $X_j = X_{j+1}Y_{j+1}$ after M, and $X_j = X_{j+1}$ after T. Let $g \in k[x, y] \setminus \{0\}$. Choose $M \ge 1$ with $M \ge w(g)$. Then $x^M/g \in \mathcal{O}_w = S$, so $x^M/g \in R_\ell$ for some $\ell$, and $g$ divides $x^M$ in $R_\ell$. As in the proof of Lemma 12.48.4, $R_\ell$ is a unique factorization domain in which $X_\ell$ and $Y_\ell$ are prime. So $g$ is a unit of $R_\ell$ times a monomial in $X_\ell, Y_\ell$, and $w(g) \in G$, because $w(X_\ell), w(Y_\ell) \in G$. Each element of $E^\times$ is a quotient of two such $g$, so $\Gamma = G$. We write $v_2 = w$.

2. The values were computed in part 1. Since $\mathfrak{m}_j = (X_j, Y_j)$, the least value on $\mathfrak{m}_j$ is $\min(v_2(X_j), v_2(Y_j)) = p^{-b-1}$. Each block has $p$ steps, so it contributes $p \cdot p^{-b-1} = p^{-b}$, and $\sum_{b \ge 0}p^{-b} = p/(p - 1)$.

3. The first block gives $X_{p-1} = x/y^{p-1}$, $Y_{p-1} = y$, and $Y_p = y^p/x - 1$. So $E_0 = k(x, Y_p)$. Since $x, y$ are algebraically independent, $y \notin E_0$ and $y^p \in E_0$, so $E/E_0$ is purely inseparable of degree $p$. If $w'$ is a valuation of $E$ that extends $v_2|_{E_0}$, then $pw'(a) = v_2(a^p) = pv_2(a)$ for each $a \in E$, so $w' = v_2$. Each $a \in E$ has $a^p \in E_0$, so $p\Gamma_E \subseteq \Gamma_{E_0} \subseteq \Gamma_E$. Since $\Gamma_E = \mathbb{Z}[1/p] = p\Gamma_E$, the two groups are equal. Both residue fields are $k$. So $E/E_0$ is immediate, with ramification index $e = 1$ and residue degree $f = 1$.

Let $E_0^h$ be a henselization of $(E_0, v_2|_{E_0})$. By Volume 3, Proposition 3.4.14, part 1, $E^h = E_0^hE$. The extension $E_0^h/E_0$ is separable algebraic, and $y$ is purely inseparable over $E_0$ and not in $E_0$, so $y \notin E_0^h$. The minimal polynomial of $y$ over $E_0^h$ divides $T^p - y^p = (T - y)^p$, so it is $(T - y)^{p^a}$ with $p^a \le p$, and $a = 1$ since $y \notin E_0^h$. So $[E_0^hE : E_0^h] = p$. By Volume 3, Proposition 3.4.14, part 2, $p = efd$ with $e = f = 1$, so the defect is $d = p$. $\square$

For $p = 2$ and $\operatorname{char} k \ne 2$, $v_2$ is the restriction of a valuation of a generalized power series field in which $y = x^{1/2}(1 + \dots)$. The construction never takes roots, so it works in every characteristic. Exercise 1 computes the first steps for $p = 2$.

### Reaching is not necessary

**Proposition 12.51.11 (a criterion for non-reaching).** Let $k$ be a field, let $E = k(x, y)$, and let $v_E$ be a valuation of $E$ of rank one with residue field $k$ and with $v_E(x), v_E(y) > 0$. Let $(R^{(2)}_j)$ be the quadratic sequence of $R^{(2)}_0 = k[x, y]_{(x, y)}$ along $v_E$, with the numbers $\delta^{(2)}_j$, and assume that $\Sigma_2 = \sum_j\delta^{(2)}_j$ is finite. Let $F = E(z_1, \dots, z_r)$ with $r \ge 1$ and $z_1, \dots, z_r$ algebraically independent over $E$, and let $v$ be a valuation of $F$ of rank one that extends $v_E$, with $v(z_i) > \Sigma_2$ for each $i$. Let $(R_j)$ be the quadratic sequence of $A_r = k[x, y, z_1, \dots, z_r]_{(x, y, z)}$ along $v$. For each $j$ let $a_j$ be a $v_E$-minimal element of the maximal ideal $\mathfrak{m}^{(2)}_j$ of $R^{(2)}_j$, and put $M_j = a_0a_1 \cdots a_{j-1}$ and $Z_{j,i} = z_i/M_j$.

1. For each $j$, $\delta_j = \delta^{(2)}_j$, and $R_j$ is the localization of the polynomial ring $R^{(2)}_j[Z_{j,1}, \dots, Z_{j,r}]$ at the ideal generated by $\mathfrak{m}^{(2)}_j$ and the $Z_{j,i}$.
2. $\bigcup_jR_j \subseteq E[z]_{(z_1)}$, the local ring of the polynomial ring $E[z_1, \dots, z_r]$ at the prime ideal $(z_1)$.
3. Let $N$ be an integer with $Nv(x) \ge v(z_1)$. Then $x^N/z_1 \in \mathcal{O}_v$, and $x^N/z_1$ lies in no $R_j$. So the quadratic sequence of $A_r$ does not reach $\mathcal{O}_v$.

Status: proved here, given Lemma 14.13.5 and the setting of Section 14.40.

Lean: none.

*Proof.* 1. We show by induction on $j$ the claim of part 1 together with
$$v(Z_{j,i}) = v(z_i) - \sum_{l < j}\delta^{(2)}_l > \sum_{l \ge j}\delta^{(2)}_l \quad (1 \le i \le r).$$
For $j = 0$ this is the hypothesis, with $M_0 = 1$. Assume it for $j$. Let $\mathfrak{m}^{(2)}_j = (a_j, b_j)$. Then the maximal ideal $\mathfrak{m}_j$ of $R_j$ is generated by $a_j, b_j$ and the $Z_{j,i}$. The least value of $v$ on $\mathfrak{m}^{(2)}_j$ is $\delta^{(2)}_j = v(a_j)$, and $v(Z_{j,i}) > \sum_{l \ge j}\delta^{(2)}_l \ge \delta^{(2)}_j$. So $a_j$ is $v$-minimal in $\mathfrak{m}_j$, $\delta_j = \delta^{(2)}_j$, and
$$R_j[\mathfrak{m}_j/a_j] = R_j[b_j/a_j, Z_{j+1,1}, \dots, Z_{j+1,r}],\qquad Z_{j+1,i} = Z_{j,i}/a_j,$$
with $v(Z_{j+1,i}) = v(Z_{j,i}) - \delta^{(2)}_j > \sum_{l \ge j+1}\delta^{(2)}_l$. Put $U = R^{(2)}_j[b_j/a_j][Z_{j+1}]$, a polynomial ring over $R^{(2)}_j[b_j/a_j]$, because the $Z_{j+1,i}$ differ from the $z_i$ by factors in $E^\times$. Since $Z_{j,i} = a_jZ_{j+1,i}$, the ring $R_j[\mathfrak{m}_j/a_j]$ lies between $U$ and the local ring of $U$ at the center of $v$, and so does $R^{(2)}_{j+1}[Z_{j+1}]$, because the local ring of $R^{(2)}_j[b_j/a_j]$ at the center of $v_E$ is $R^{(2)}_{j+1}$. By the intermediate ring lemma, $R_{j+1}$ and the localization of $R^{(2)}_{j+1}[Z_{j+1}]$ at its center are both the local ring of $U$ at the center of $v$. The $Z_{j+1,i}$ have positive values, so a polynomial in them with coefficients in $R^{(2)}_{j+1}$ has positive value if and only if its constant term lies in $\mathfrak{m}^{(2)}_{j+1}$. So the center is generated by $\mathfrak{m}^{(2)}_{j+1}$ and the $Z_{j+1,i}$, and $M_{j+1} = M_ja_j$.

2. An element of $R_j$ has the form $G/Q$ with $G, Q \in R^{(2)}_j[Z_j]$ and $Q$ outside the ideal generated by $\mathfrak{m}^{(2)}_j$ and $Z_j$. Then the constant term $Q(0)$ of $Q$ as a polynomial in $Z_j$ is an element of $R^{(2)}_j \setminus \mathfrak{m}^{(2)}_j$, so it is a nonzero element of $E$. Since $Z_{j,i} = z_i/M_j$ with $M_j \in E^\times$, the element $Q$ is a polynomial in $z$ over $E$ with the nonzero constant term $Q(0)$. So $Q \notin z_1E[z]$, and $G/Q \in E[z]_{(z_1)}$.

3. $v(x^N/z_1) = Nv(x) - v(z_1) \ge 0$. The ring $E[z]_{(z_1)}$ is a discrete valuation ring, and $x^N/z_1$ has order $-1$ in it. So $x^N/z_1 \notin E[z]_{(z_1)}$, and part 2 gives the claim. $\square$

The height one prime $(z_1)E[z] \cap R_j$ of $R_j$ has a local ring that contains the union of the sequence. This agrees with the criterion of Shannon and Granja quoted after Corollary 14.39.7. For Construction 12.51.9 we have $\Sigma_2 = p/(p - 1) \le 2$, so each extra coordinate of value larger than $2$ prevents reaching. With $r = 1$ this gives valuations of rank one and rational rank $1$ with residue field $k$, in dimension $3$, whose quadratic sequence at the origin does not reach the valuation ring. The example of Corollary 14.39.7, part 4, is an Abhyankar valuation. The proposition says nothing about the quadratic sequences of other regular models.

**Corollary 12.51.12 (reaching is not necessary).** Let $p$ be a prime and let $k$ be a field of characteristic $p$. Let $E = k(x_1, x_4)$ carry the valuation $v_E = v_2$ of Lemma 12.51.10 with $x = x_1$ and $y = x_4$, so $v(x_1) = 1$ and $v(x_4) = 1/p$, and let $\hat E$ be the completion of $(E, v_E)$.

1. The closure of $k(x_1)$ in $\hat E$ is a copy of $k((x_1))$, and $x_4$ is transcendental over it.
2. There are $x_2, x_3 \in x_1^3k[[x_1]]$ that are algebraically independent over $k(x_1)$. For each such pair, $x_1, \dots, x_4$ are algebraically independent over $k$.

Fix such $x_2, x_3$, put $F = k(x_1, \dots, x_4) \subseteq \hat E$, and let $v$ be the restriction to $F$ of the valuation of $\hat E$. Then:

3. $v$ has rank one, value group $\mathbb{Z}[1/p]$ and residue field $k$, and it is centered at the origin.
4. The restriction of $v$ to $k(x_1, x_2, x_3)$ is the $x_1$-adic valuation, so it is discrete. $F$ is a simple transcendental extension of $k(x_1, x_2, x_3)$, and the value group grows from $\mathbb{Z}$ to $\mathbb{Z}[1/p]$ in this extension.
5. The quadratic sequence of $A$ along $v$ does not reach $\mathcal{O}_v$. With $N = \operatorname{ord}_{x_1}(x_2)$, the element $x_1^N/x_2$ is a unit of $\mathcal{O}_v$ that lies in no ring of this sequence. So Corollary 14.42.6 does not apply to $v$ at $A$.
6. The conclusions of Corollary 12.51.5 hold: $\mathrm{PLU}(A_0)$, $\mathrm{PMon}(A_0)$, $\mathrm{PLU}(A, v)$ and the pointwise step at $v$.

Status: proved here, given Lemma 12.51.10, Proposition 12.51.11, Corollaries 12.51.5 and 12.51.8, and Volume 3, Corollary 2.1.3.

Lean: none.

*Proof.* 1. The restriction of $v_E$ to $k(x_1)$ is trivial on $k$ and has $v(x_1) = 1$, so it is the $x_1$-adic valuation. The closure of $k(x_1)$ in $\hat E$ is complete, and it is the completion of $k(x_1)$ for this valuation, that is, $k((x_1))$. If $x_4$ were algebraic over $L = k((x_1))$, then $L(x_4)/L$ would be finite, and its value group would contain $\mathbb{Z}$ with finite index by Volume 3, Corollary 2.1.3. But it contains $vE = \mathbb{Z}[1/p]$, and $\mathbb{Z}[1/p]/\mathbb{Z}$ is infinite.

2. Let $\mathbb{F}_p$ be the prime field. The field $\mathbb{F}_p((x_1))$ is uncountable, and the algebraic closure of the countable field $\mathbb{F}_p(x_1)$ is countable. So $\mathbb{F}_p((x_1))$ has infinite transcendence degree over $\mathbb{F}_p(x_1)$, and there are $s_2, s_3 \in \mathbb{F}_p((x_1))$ that are algebraically independent over $\mathbb{F}_p(x_1)$. After multiplication by a power of $x_1$, we may assume $s_2, s_3 \in x_1^3\mathbb{F}_p[[x_1]]$. They stay independent over $k(x_1)$. Indeed, let $P \in k[x_1][S_2, S_3]$ be nonzero with $P(s_2, s_3) = 0$, and write $P = \sum_\lambda c_\lambda P_\lambda$ with $(c_\lambda)$ part of a basis of $k$ over $\mathbb{F}_p$ and $P_\lambda \in \mathbb{F}_p[x_1][S_2, S_3]$, some $P_\lambda \ne 0$. Then $\sum_\lambda c_\lambda P_\lambda(s_2, s_3) = 0$ in $k((x_1))$, with $P_\lambda(s_2, s_3) \in \mathbb{F}_p((x_1))$. Comparing the coefficients of each power of $x_1$ gives $P_\lambda(s_2, s_3) = 0$ for each $\lambda$, which is a contradiction. Take $x_2 = s_2$ and $x_3 = s_3$. For any such pair, $k(x_1, x_2, x_3)$ has transcendence degree $3$, and it lies in $k((x_1))$, so $x_4$ is transcendental over it by part 1. Hence $x_1, \dots, x_4$ are algebraically independent.

3. The valuation of $\hat E$ has rank one and residue field $k$, and $v$ extends $v_E$, which is nontrivial. Each element of $k((x_1))$ is dense over $k(x_1) \subseteq E$, so $x_2$ and $x_3$ are dense over $E$, and Lemma 12.51.1, part 2, gives $vF = vE = \mathbb{Z}[1/p]$ and the residue field $k$. The values $v(x_1) = 1$, $v(x_4) = 1/p$ and $v(x_2), v(x_3) \ge 3$ are positive, so $v$ is centered at the origin.

4. $k(x_1, x_2, x_3) \subseteq k((x_1))$, and the valuation of $\hat E$ restricts to the $x_1$-adic valuation on $k((x_1))$. The element $x_4$ is transcendental over $k(x_1, x_2, x_3)$ by part 2, and $F = k(x_1, x_2, x_3)(x_4)$.

5. Apply Proposition 12.51.11 with $(x, y) = (x_1, x_4)$ and $(z_1, z_2) = (x_2, x_3)$. By Lemma 12.51.10, part 2, $\Sigma_2 = p/(p - 1) \le 2 < 3 \le v(x_2), v(x_3)$. The ring $A_2$ of the proposition is $A$. With $N = \operatorname{ord}_{x_1}(x_2) = v(x_2)$, the element $x_1^N/x_2$ has value $0$, and part 3 of the proposition shows that it lies in no $R_j$.

6. By part 4 the restriction of $v$ to $k(x_1, x_2, x_3)$ is discrete, so Corollary 12.51.8 applies. One can also apply Corollary 12.51.6 directly: $x_2$ and $x_3$ are dense over $k(x_1, x_4)$ by the proof of part 3. $\square$

So the pointwise step at $v$ holds while the hypothesis of Corollary 14.42.6 fails at $A$. Whether some other regular model of $v$ has a reaching quadratic sequence is open. Order $3$ is needed only for $p = 2$: for $p \ge 3$ we have $\Sigma_2 \le 3/2$, and $x_2, x_3 \in x_1^2k[[x_1]]$ suffice. Only the existence of $x_2, x_3$ is proved. The proof uses four facts about them: they lie in $k[[x_1]]$, their orders exceed $\Sigma_2$, they are algebraically independent over $k(x_1)$, and $v$ is the restriction of the valuation of $\hat E$. We do not know a reference that certifies a specific pair of power series.

**Remark 12.51.13 (the defect of Corollary 12.51.12).** Put $F_0 = k(x_1, x_2, x_3, x_4^p)$. The argument of Lemma 12.51.10, part 3, with $\Gamma_F = \mathbb{Z}[1/p]$, shows that $F/F_0$ is purely inseparable of degree $p$ and immediate, and that the extension of henselizations has defect $p$. This says little about $v$. The same argument shows that, in characteristic $p$, every valuation of $k(x_1, \dots, x_4)$ with a $p$-divisible value group and residue field $k$ has defect $p$ in $F/k(x_1, x_2, x_3, x_4^p)$, and in each step of the tower $k(x_1, x_2, x_3, x_4^{p^j}) \supseteq k(x_1, x_2, x_3, x_4^{p^{j+1}})$. We did not decide whether this defect is dependent or independent in the classification of Kuhlmann (compare Definition 9.25.3 for Artin-Schreier extensions), and we did not decide whether $x_4$ lies in the completion of $F_0$. The known obstructions to local uniformization depend on such finer properties of a defect, so its existence alone tells us little about the difficulty of $v$.

Status: proved here, given Lemma 12.51.10, part 3, and its proof. The last two sentences are comparisons.

Lean: none.

### Where the open cases lie

**Lemma 12.51.14 (three types of an element over a subfield).** Let $v$ be a valuation of rank one and rational rank $1$ of a field $F$ with residue field $k$, let $E \subseteq F$ be a subfield that contains $k$, with $v|_E$ nontrivial, and let $z \in F \setminus E$. Put $S(z) = \{v(z - e) : e \in E\} \subseteq \mathbb{R}$. Then exactly one of these holds.

- (D) $S(z)$ is not bounded above. Then $z$ is dense over $E$.
- (V) $S(z)$ has a largest element $\gamma$. Then $\gamma \in \mathbb{Q}vE \setminus vE$.
- (I) $S(z)$ is bounded above and has no largest element.

In case (I), let $e_j \in E$ be such that $v(z - e_j)$ increases strictly with limit $\sup S(z)$. Then $(e_j)$ is a pseudo Cauchy sequence in $E$ in the sense of [Kap42], $z$ is a pseudo limit of it, and no element of $E$ is a pseudo limit of it.

Status: proved here.

Lean: none.

*Proof.* Since $z \notin E$, the set $S(z)$ consists of real numbers, and the three cases are exclusive and cover all possibilities. In case (V), let $\gamma = v(z - e_0)$. Assume $\gamma \in vE$, and choose $e_1 \in E$ with $v(e_1) = \gamma$. The element $(z - e_0)/e_1$ has value $0$, so its residue is some $c \in k^\times$, and $v(z - e_0 - ce_1) > \gamma$, with $e_0 + ce_1 \in E$. This contradicts the maximality of $\gamma$. So $\gamma \notin vE$. Since $vF$ has rational rank $1$ and $vE \ne 0$, we have $\mathbb{Q}vF = \mathbb{Q}vE$, so $\gamma \in \mathbb{Q}vE$.

In case (I), the sequence exists by the definition of a supremum. For $j < l$ we have $v(e_l - e_j) = v(z - e_j)$, because $v(z - e_l) > v(z - e_j)$. So the values $v(e_l - e_j)$ with $j < l$ depend only on $j$ and increase strictly, $(e_j)$ is pseudo Cauchy, and $z$ is a pseudo limit. If $e \in E$ were a pseudo limit, then $v(e - e_j) = v(z - e_j)$ for large $j$, so $v(z - e) \ge \min(v(z - e_j), v(e_j - e)) = v(z - e_j)$ for large $j$. Then $v(z - e) \ge \sup S(z)$, and $v(z - e)$ would be the largest element of $S(z)$, which is impossible in case (I). $\square$

Theorem 12.51.3 asks for type (D) for every generator $z_i$ over $E$. In case (I) the extension $E(z)/E$ can be immediate and transcendental, as for pseudo Cauchy sequences of transcendental type [Kap42], and it can carry a defect in a finite subextension. The lemma sorts one element over one subfield. It does not say which subfields $E$ to try.

### What stays open

**Problem 12.51.15 (rank one without a dense subfield of transcendence degree 2).** Let $k$ be a field of characteristic $p > 0$, and let $\mathcal{V}$ be the class of the valuations $v$ of $F = k(x_1, \dots, x_4)$ of rank one with residue field $k$, centered at the origin, for which there are no $E$, $z_1$, $z_2$ and $D$ as in Corollary 12.51.5. By Corollary 12.51.8, the restriction of each $v \in \mathcal{V}$ to each coordinate $3$-space is not discrete. For $v \in \mathcal{V}$ and each coordinate plane $E_{ij} = k(x_i, x_j)$, each of the two other coordinates has one of the types (D), (V) or (I) of Lemma 12.51.14 over $E_{ij}$, and by Corollary 12.51.6 at least one of them has type (V) or (I).

1. *Value-algebraic chains.* Decide $\mathrm{PLU}(A, v)$ for the valuations $v \in \mathcal{V}$ for which each coordinate has type (D) or (V) over each coordinate plane that does not contain it.
2. *Pseudo limits with bounded approximation.* Decide $\mathrm{PLU}(A, v)$ for the valuations $v \in \mathcal{V}$ for which some coordinate has type (I) over some coordinate plane that does not contain it.
3. *Reaching at another model.* For the valuation of Corollary 12.51.12, is there an affine model whose local ring at the center is regular and whose quadratic sequence reaches $\mathcal{O}_v$?
4. *Every affine model.* Does $\mathrm{PLU}(C)$ hold at every affine model $C$ of the valuations of Theorem 12.51.3, as Theorem 12.49.5 shows for product valuations?

Status: open.

Lean: none.

Items 1 and 2 are the open part of the rational rank $1$ case of Problem 12.48.11, item 5, and Problem 12.49.9, item 1. Items 1 and 2 together contain local uniformization for the valuations of rank one of the rational function field $k(x_1, \dots, x_4)$ with residue field $k$, by the argument of Corollary 12.48.7, part 4. They do not contain local uniformization for an arbitrary function field of transcendence degree $4$, which does not reduce to the rational one. Cutkosky and Mourtada show that, for hypersurfaces, defect is the only obstruction to local uniformization in characteristic $p$ [CM17]. Item 3 asks for a model on which Corollary 14.42.6 would apply. For item 4, the radical test of Lemma 12.49.2 is a natural tool, and we did not check whether the proof of Theorem 12.49.5 carries over.

### Exercises

1. In Construction 12.51.9 with $p = 2$, write $X_j$ and $Y_j$ for $j \le 4$ as elements of $k(x, y)$, and compute their values. Hint: $X_1 = x/y$, $Y_1 = y$, $X_2 = x/y$, $Y_2 = y^2/x - 1$, and the values of $Y_0, Y_2, Y_4$ are $1/2, 1/4, 1/8$.
2. Let $E = k(x)$ with the $x$-adic valuation, and let $v$ be the monomial valuation of $E(y)$ with $v(x) = 1$ and $v(y) = \sqrt 2$ (Lemma 12.48.2, part 4). Show that $y$ has type (V) over $E$ in the sense of Lemma 12.51.14 if one drops the hypothesis on the rational rank, and that $\gamma = \sqrt 2 \notin \mathbb{Q}vE$. Conclude that the hypothesis on the rational rank is needed for the last claim of case (V). Hint: $v(y - e) = \min(\sqrt 2, v(e))$ for $e \in E$.
3. In Corollary 12.51.12 let $p \ge 3$. Show that the proof of part 5 works for $x_2, x_3 \in x_1^2k[[x_1]]$. Hint: $p/(p - 1) \le 3/2$.
4. Let $v$ be a valuation of $k(x_1, \dots, x_4)$ of rank one with residue field $k$, centered at the origin, whose restriction to $k(x_1, x_2, x_3)$ is discrete with $v(x_1) = 2$, $v(x_2) = 3$ and least positive value $1$. Show directly that Corollary 12.51.5 applies with $E = k(x_2/x_1, x_4)$, $D = k[x_2/x_1, x_4]$ and $(z_1, z_2) = (x_1, x_3)$. Hint: $x_2 = x_1 \cdot (x_2/x_1)$, and use Lemma 12.51.2 with $\tau = x_2/x_1$.

### What this section does not prove

- It proves nothing for the valuations of the class $\mathcal{V}$ of Problem 12.51.15.
- It does not prove $\mathrm{PLU}(C)$ at the affine models $C$ that do not lie in a ring $D_0[z]$ as in Theorem 12.51.3, and so it does not prove $(\mathrm{Pt})(C)$ at every affine model for the valuations of Corollary 12.51.5 (Problem 12.51.15, item 4).
- It does not prove the pointwise step at regular closed points other than the origin of $\mathbb{A}^4_k$, and it does not treat residue fields larger than $k$.
- It does not decide whether some regular model of the valuation of Corollary 12.51.12 has a reaching quadratic sequence.
- It does not exhibit a specific pair of power series $x_2, x_3$ in Corollary 12.51.12. It proves that such pairs exist.
- It does not decide the type of the defect of Remark 12.51.13.
- It does not touch the patching step (Problem 12.38.30, part 3, and Remark 14.42.8), $\mathrm{RelPrinc}_{4, \rm closed}(k)$, kernel P or Target T8 beyond the pointwise statements of Corollaries 12.51.5 to 12.51.8 and 12.51.12.
- Nothing in this section is in Lean.

### Status

- Lemma 12.51.1: proved here, given Lemma 3.45.5.
- Lemma 12.51.2: proved here.
- Theorem 12.51.3: proved here, given Lemmas 12.48.3, 12.48.4 and 12.51.1, Proposition 14.41.4, Theorem 14.39.6, part 1, fact (A), Lemma 14.13.5, Lemma 3.43.2 (D1) and [Mat, Theorems 14.2, 14.3 and 20.3].
- Remark 12.51.4: proved here, given Volume 3, Corollary 2.2.4 and Lemma 3.45.5.
- Corollary 12.51.5: proved here, given Theorem 12.51.3, Volume 5, Proposition 3.1.2 and Theorem 1.2.6, Lemmas 12.38.15, 12.48.4 and 14.42.3, and Theorem 14.42.4.
- Corollary 12.51.6 and Example 12.51.7: proved here, given Corollary 12.51.5 and Lemma 12.51.1.
- Corollary 12.51.8: proved here, given Corollary 12.51.5, Lemmas 12.48.3, 12.48.4 and 12.51.2, and Lemma 14.40.1, part 3.
- Construction 12.51.9: definition.
- Lemma 12.51.10: proved here, given Volume 3, Theorem 1.3.2, Theorem 2.1.5, Corollary 2.2.4, Proposition 1.2.5, Theorem 3.4.11 and Proposition 3.4.14, Volume 5, Definition 1.1.2 and Theorem 1.2.6, and [Mat, Theorems 14.2, 14.3 and 20.3].
- Proposition 12.51.11: proved here, given Lemma 14.13.5.
- Corollary 12.51.12: proved here, given Lemma 12.51.10, Proposition 12.51.11, Corollaries 12.51.5 to 12.51.8 and Volume 3, Corollary 2.1.3. The pair $x_2, x_3$ is shown to exist, and no specific pair is certified.
- Remark 12.51.13: proved here, given Lemma 12.51.10. The type of the defect is not decided.
- Lemma 12.51.14: proved here.
- Problem 12.51.15: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections. (1) The note proved Theorem 12.51.3 only for $C = D_0[z]$. The referee extended it to each affine model $C \subseteq D_0[z]$, with the denominator $h' = h_0^{d+1}h$ of Step 4, and this extension gives Corollary 12.51.8 without a condition on the values of the coordinates. (2) In Step 3 the note did not put $f(\eta)$ among the elements of $R_n$, so the exponents of $f(\eta)$ were not shown to be in $\mathbb{N}^m$. We added $f(\eta)$ and $f_\zeta(\eta)/g_\zeta(\eta)$ to that list. (3) The note derived the rank of the valuation of Construction 12.51.9 from Lemma 12.48.4, which assumes rank one. We prove that the rational rank is $1$ by the Abhyankar inequality first. (4) The note described the valuation of Corollary 12.51.12 as an inseparable tower in $x_4$ over a discrete valuation. The extension $F/k(x_1, x_2, x_3)$ is purely transcendental of degree $1$, and part 4 states this. (5) The note gave $x_1^3/x_2$ as a unit that lies in no ring of the sequence. This needs $\operatorname{ord}_{x_1}x_2 = 3$, and we use $x_1^N/x_2$ with $N = \operatorname{ord}_{x_1}x_2$. (6) We reduced the independence of $x_2, x_3$ over $E$ to independence over $k(x_1)$ and proved the existence of such a pair. (7) The note presented the defect of Corollary 12.51.12 as a main feature. Remark 12.51.13 shows that it is automatic for each $p$-divisible value group. (8) The note described the open class as the valuations that are not dense over a coordinate plane. Corollary 12.51.5 does not need a coordinate plane, and Problem 12.51.15 uses its hypothesis. (9) The note quoted [CM17] without the restriction to hypersurfaces, and it said that the open case contains local uniformization in dimension $4$. We restore the restriction and narrow the claim to the rational function field $k(x_1, \dots, x_4)$. (10) The note called Corollary 12.51.12 the first example of its kind. The examples of Shannon and Granja, and those in [HLOST], were not compared with it, so we say only that it is not in the handbook before this section.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section answers Problem 12.48.11, item 5, for a large class of valuations, and it shows that the reaching hypothesis of Corollary 14.42.6 is not necessary for the pointwise step. The key point is that density over a field of transcendence degree $2$ reduces every polynomial in the dense elements to an element of that field, where the theorem of Abhyankar gives a reaching quadratic sequence in every characteristic. The non-punctual part of Theorem 12.51.3 may be the same mechanism as the theorem of Knaf and Kuhlmann on valuations that lie in the completion of an Abhyankar subfield [KK09, Theorem 1.5]. We did not compare the two in detail. The punctual form and the conclusion $\mathrm{PMon}$ are not in the handbook before this section. Construction 12.51.9 is an explicit quadratic sequence in dimension $2$ in the spirit of the examples of Shannon [Sha73] and Granja [Gra04], which we know through [HLOST] (see the Notes of Section 14.39). The results of this section are results of this project, not in a journal. A referee of this project checked them.

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956), 321-348. Used: the theorem on quadratic sequences in dimension $2$, through Volume 5, Theorem 1.2.6, in Lemma 12.48.4, Corollary 12.51.5 and Lemma 12.51.10.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Theorem 11.1.9, through Proposition 14.41.4, in Theorem 12.51.3.
- [CM17] S. D. Cutkosky and H. Mourtada, Defect and local uniformization, arXiv:1711.02726. Not used in any proof. Cited after Problem 12.51.15, for hypersurfaces only.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences, their pseudo limits and the transcendental type, in Lemma 12.51.14 and the remark after it.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453. Not used in a proof. Compared with Theorem 12.51.3 in these notes.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005), arXiv math/0304159. Not used in a proof. Mentioned in Remark 12.51.4.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press (1986). Used: Theorems 14.2, 14.3 and 20.3 (a regular local ring is a unique factorization domain, and its regular parameters are prime), in Theorem 12.51.3 and Lemma 12.51.10.
- [HLOST] W. Heinzer, K. A. Loper, B. Olberding, H. Schoutens and M. Toeniskoetter, Ideal theory of infinite directed unions of local quadratic transforms, J. Algebra 474 (2017), 213-239, arXiv 1505.06445. Not used in a proof. Cited for the criterion of Shannon and Granja, as in Section 14.39. It is not in the map of the project.
- [Sha73] D. Shannon, Monoidal transforms of regular local rings, Amer. J. Math. 95 (1973), 294-320. Cited through [HLOST]: the examples of quadratic sequences. It is not in the map of the project.
- [Gra04] A. Granja, Valuations determined by quadratic transforms of a regular ring, J. Algebra 280 (2004), 699-718. Cited through [HLOST], for the criterion of Shannon and Granja. It is not in the map of the project.
