---
title: The purely inseparable step and a derivation
nodes: []
sources: [Har, Mat, Pos24]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The purely inseparable step and a derivation

This section studies one step down. Let $F'$ be a field of the Setting with a good ring, and let $F$ be a subfield with $F'^p \subseteq F \subseteq F'$ and $[F' : F] = p$. Proposition 3.50.7 and Lemma 3.50.10 move a good ring up from a field to an extension. Here we ask when HR passes down from $F'$ to $F$. The field $F$ is the kernel of a derivation $D$ of $F'$ (Lemma 6.7.1). For a good ring $R$ of $F'$ we define an $R$-module $J_R(D)$ (Definition 6.7.2). If this module is principal, then HR($F$) holds (Theorem 6.7.4). In one case the ring $R \cap F$ is a good ring of $F$. In the other case the proof gives explicit elements $x$ and $t^*$ of $F$ with $F \subseteq k(x, t^*)^h$. We do not know whether a good ring of $F'$ with a principal module $J_R(D)$ always exists (Question 6.7.11). The section does not show that Problem 6.1.2 reduces to steps of this kind, and it does not solve Problem 6.1.2.

### The setting of this section

We use the notation of Section 6.1 and the facts (F1) to (F5). In this section $(F', \nu)$ is in the Setting of Section 3.50: $k$ is algebraically closed of characteristic $p$, $\operatorname{trdeg}_kF' = m + 1$, the valuation $\nu$ has rank one, $\Gamma_{F'}$ has rational rank $m$, and the residue field is $k$. We assume that $F'$ has a good ring (Definition 3.50.1). Let $F$ be a subfield of $F'$ with $F'^p \subseteq F$ and $[F' : F] = p$, with the restriction of $\nu$. Since $k$ is perfect, $k = k^p \subseteq F'^p \subseteq F$.

The field $F$ is in the Setting. Indeed, let $F' = k(z_1, \dots, z_r)$. The Frobenius map is an isomorphism of $F'$ onto $F'^p$, and $k^p = k$, so $F'^p = k(z_1^p, \dots, z_r^p)$. By (F3), $[F' : F'^p] = p^{m+1}$. So $F$ is a finite extension of the finitely generated field $F'^p$. So $F$ is finitely generated over $k$, and $\operatorname{trdeg}_kF = m + 1$. Next, $p\Gamma_{F'} = \nu(F'^p) \subseteq \Gamma_F \subseteq \Gamma_{F'}$. So $\Gamma_F$ is a nonzero subgroup of $\mathbb{R}$ of rational rank $m$, and $\nu$ has rank one on $F$. The residue field of $F$ lies between $k$ and the residue field $k$ of $F'$, so it is $k$.

For a derivation $D$ of a field and an element $y \ne 0$ we call $D(y)/y$ the *logarithmic derivative* of $y$. For a family $y = (y_1, \dots, y_n)$ of nonzero elements and $a \in \mathbb{Z}^n$ the Leibniz rule gives $D(y^a)/y^a = \sum_ia_iD(y_i)/y_i$.

### The derivation

**Lemma 6.7.1 (the derivation of a step of degree $p$).** Let $L$ be a field of characteristic $p$, and let $K$ be a subfield with $L^p \subseteq K$ and $[L : K] = p$.

1. Let $\theta \in L \setminus K$. Then $L = K(\theta)$, and $X^p - \theta^p$ is the minimal polynomial of $\theta$ over $K$.
2. There is a derivation $D_\theta$ of $L$ with $D_\theta(K) = 0$ and $D_\theta(\theta) = 1$. Its kernel is $K$.
3. Each derivation $D$ of $L$ with $D(K) = 0$ is equal to $D(\theta)D_\theta$, and it is $K$-linear. If $D \ne 0$, then the kernel of $D$ is $K$.
4. Let $D \ne 0$ be a derivation of $L$ with $D(K) = 0$. Then $D^p$ is a derivation of $L$, and $D^p = cD$ for an element $c \in K$. For $D = D_\theta$ we have $D_\theta^p = 0$.

Status: standard. We give an elementary proof, and we do not claim it as a result of the project. This proof had no check by a second person.

Lean: in the module `T3StepDerivationAlgebra` (tamnd/singularity-lean#852). Part 1 is `Singularity.T3StepDerivationAlgebra.minpoly_eq` and `adjoin_eq_top`, part 2 is `stepDerivation`, `stepDerivation_self` and `stepDerivation_apply_eq_zero_iff`, part 3 is `eq_smul_stepDerivation` and `apply_eq_zero_iff`, and part 4 is `exists_pow_eq_smul` and `stepDerivation_pow_eq_zero`. No named hypothesis.

*Proof.* (1) Since $\theta \notin K$, the degree $[K(\theta) : K]$ is larger than $1$, and it divides $[L : K] = p$. So $[K(\theta) : K] = p$ and $L = K(\theta)$. The element $\theta^p$ lies in $L^p \subseteq K$, so $\theta$ is a root of the monic polynomial $X^p - \theta^p \in K[X]$ of degree $p$. So this polynomial is the minimal polynomial of $\theta$.

(2) Let $g = \theta^p$ and $P = X^p - g$. By part 1, $X \mapsto \theta$ gives an isomorphism $K[X]/(P) \to L$. Let $\delta = d/dX$ on $K[X]$. It is a derivation with $\delta(K) = 0$. For $h \in K[X]$ we have $\delta(Ph) = pX^{p-1}h + P\delta(h) = P\delta(h)$, so $\delta$ maps the ideal $(P)$ into itself. So $\delta$ induces a derivation $D_\theta$ of $L$ with $D_\theta(K) = 0$ and $D_\theta(\theta) = 1$. Each $f \in L$ is $f = \sum_{j=0}^{p-1}f_j\theta^j$ with $f_j \in K$, and $D_\theta(f) = \sum_{j=1}^{p-1}jf_j\theta^{j-1}$. The elements $1, \theta, \dots, \theta^{p-2}$ are linearly independent over $K$, and $j \ne 0$ in $K$ for $1 \le j \le p - 1$. So $D_\theta(f) = 0$ if and only if $f_j = 0$ for each $j \ge 1$, that is, if and only if $f \in K$.

(3) The map $D - D(\theta)D_\theta$ is a derivation of $L$ that is zero on $K$ and on $\theta$. So it is zero on $K[\theta] = L$. For $\lambda \in K$ and $f \in L$ we have $D(\lambda f) = \lambda D(f) + fD(\lambda) = \lambda D(f)$. If $D \ne 0$, then $D(\theta) \ne 0$, and $D$ has the kernel of $D_\theta$, which is $K$ by part 2.

(4) For $f, g \in L$ the Leibniz rule gives $D^p(fg) = \sum_{i=0}^p\binom{p}{i}D^i(f)D^{p-i}(g) = fD^p(g) + D^p(f)g$, because $p$ divides $\binom{p}{i}$ for $0 < i < p$. So $D^p$ is a derivation of $L$, and it is zero on $K$. By part 3, $D^p = D^p(\theta)D_\theta$ and $D = D(\theta)D_\theta$ with $D(\theta) \ne 0$. So $D^p = cD$ with $c = D^p(\theta)/D(\theta) \in L$. We show that $c \in K$. For $f \in L$ we have $D^{p+1}(f) = D(cD(f)) = D(c)D(f) + cD^2(f)$, and also $D^{p+1}(f) = D^p(D(f)) = cD^2(f)$. So $D(c)D(f) = 0$ for each $f \in L$. With $f = \theta$ we get $D(c) = 0$, and so $c \in K$ by part 3. For $D = D_\theta$ we have $D_\theta^p(\theta) = D_\theta^{p-1}(1) = 0$, so $c = 0$ and $D_\theta^p = 0$. $\square$

In the rest of the section $D$ is a nonzero derivation of $F'$ with $D(F) = 0$. By Lemma 6.7.1 with $L = F'$ and $K = F$, it is unique up to a factor in $F'^\times$, its kernel is $F$, and it is $k$-linear, because $k \subseteq F$. The constant $c$ of part 4 depends on the factor. The proof of Theorem 6.7.4 uses two normal forms: $D(t) = 1$, which gives $c = 0$, and $D(y) = y$ for an element $y$, which gives $c = 1$.

### The module of logarithmic derivatives

**Definition 6.7.2 (the module $J_R(D)$).** Let $R$ be a good ring of $F'$ with parameters $(\xi_1, \dots, \xi_m, t)$. Let $J_R(D)$ be the $R$-submodule of $F'$ generated by the $m + 1$ elements
$$D(\xi_1)/\xi_1, \dots, D(\xi_m)/\xi_m, D(t).$$
We call $J_R(D)$ *principal* if one element generates it.

The notation does not show the parameters. Lemma 6.7.3 shows that $J_R(D)$ depends only on $R$ and on the ideals $\xi_1R, \dots, \xi_mR$. For $m = 1$ the choice of the ideal $\xi_1R$ matters (Example 6.7.10).

**Lemma 6.7.3 (what $J_R(D)$ depends on).** Let $R$ be a good ring of $F'$ with parameters $(\xi, t)$.

1. The $R$-module $\Omega_{R/k}$ is free with the basis $d\xi_1, \dots, d\xi_m, dt$. Let $f \in R$ with $df = \sum_ia_id\xi_i + b\,dt$, where $a_i, b \in R$. Then $D'(f) = \sum_ia_iD'(\xi_i) + bD'(t)$ for each derivation $D'$ of $F'$ with $D'(k) = 0$.
2. $D(R) \subseteq J_R(D)$.
3. Let $(\tilde\xi, \tilde t)$ be a second regular system of parameters of $R$ with $\tilde\xi_iR = \xi_iR$ for each $i$. Then $R$ is a good ring with the parameters $(\tilde\xi, \tilde t)$, and these parameters give the same module $J_R(D)$.
4. For $\lambda \in F'^\times$ we have $J_R(\lambda D) = \lambda J_R(D)$.
5. $J_R(D) \ne 0$. If $J_R(D)$ is principal, then one of the $m + 1$ generators of Definition 6.7.2 generates it.

Status: a claim with a written proof. It had a line by line check by a reader of the project who did not write it, and the repair of that check (the module depends on the ideals $\xi_iR$, and not on the parameters) is in the text. No outside expert has read it.

Lean: parts 2, 4 and 5, for an abstract ring, are in the module `T3LogDerivationModule` (tamnd/singularity-lean#829). Parts 1 and 3 are not in Lean.

*Proof.* (1) The ring $R$ is local, it contains $k$, its residue field is $k$, and $k$ is perfect. It is a localization of a finitely generated $k$-algebra, and it is regular of dimension $m + 1$. By [Har, Chapter II, Theorem 8.8] the module $\Omega_{R/k}$ is free of rank $m + 1$. By [Har, Chapter II, Proposition 8.7] the map $\mathfrak{m}_R/\mathfrak{m}_R^2 \to \Omega_{R/k} \otimes_R k$, $f \mapsto df \otimes 1$, is an isomorphism. The classes of $\xi_1, \dots, \xi_m, t$ are a basis of $\mathfrak{m}_R/\mathfrak{m}_R^2$, so $d\xi_1, \dots, d\xi_m, dt$ map to a basis of $\Omega_{R/k} \otimes_R k$. By Nakayama's lemma they generate the finitely generated module $\Omega_{R/k}$. So they give a surjective $R$-linear map $R^{m+1} \to \Omega_{R/k} \cong R^{m+1}$. A surjective endomorphism of a finitely generated module is an isomorphism [Mat, Theorem 2.4]. So they are a basis. The restriction of $D'$ to $R$ is a derivation $R \to F'$ that is zero on $k$. By the universal property of $\Omega_{R/k}$ it is $f \mapsto \varphi(df)$ for an $R$-linear map $\varphi \colon \Omega_{R/k} \to F'$. This gives the formula.

(2) Let $f \in R$ with $df = \sum_ia_id\xi_i + b\,dt$. By part 1,
$$D(f) = \sum_i(a_i\xi_i)\frac{D(\xi_i)}{\xi_i} + bD(t),$$
and $a_i\xi_i, b \in R$. So $D(f) \in J_R(D)$.

(3) The ring $R$ is a domain, so $\tilde\xi_i = u_i\xi_i$ with $u_i \in R^\times$. The units of $R$ have the value $0$, because $\nu$ dominates $R$. So $\nu(\tilde\xi_i) = \nu(\xi_i)$, these values are linearly independent over $\mathbb{Q}$, and $R$ is a good ring with the parameters $(\tilde\xi, \tilde t)$. Next, $D(\tilde\xi_i)/\tilde\xi_i = D(u_i)/u_i + D(\xi_i)/\xi_i$. By part 2, $D(u_i) \in J_R(D)$, and $u_i^{-1} \in R$, so $D(\tilde\xi_i)/\tilde\xi_i \in J_R(D)$. Also $D(\tilde t) \in J_R(D)$ by part 2. So the module of the parameters $(\tilde\xi, \tilde t)$ lies in $J_R(D)$. Part 2 holds for each system of parameters of $R$ as a good ring, so the same argument with the two systems exchanged gives the other inclusion.

(4) Each generator is multiplied by $\lambda$.

(5) If $J_R(D) = 0$, then $D(R) = 0$ by part 2. Then $D(f/g) = (gD(f) - fD(g))/g^2 = 0$ for $f, g \in R$ with $g \ne 0$, so $D = 0$ on $\operatorname{Frac}R = F'$, which is false. Let $J_R(D) = Rh$, and let $g_0, \dots, g_m$ be the generators. Then $g_j = r_jh$ with $r_j \in R$, and $h = \sum_js_jg_j$ with $s_j \in R$. So $h = (\sum_js_jr_j)h$, and $h \ne 0$, so $\sum_js_jr_j = 1$. The ring $R$ is local, so some $r_j$ is a unit, and then $g_j$ generates $J_R(D)$. $\square$

### The criterion

**Theorem 6.7.4 (a principal module gives HR($F$)).** Let $R$ be a good ring of $F'$ with parameters $(\xi, t)$, and assume that $J_R(D)$ is principal. By Lemma 6.7.3, part 5, one of the generators generates it.

1. (Case 1.) Assume that $D(t)$ generates $J_R(D)$. Then $S = R \cap F$ is a good ring of $F$. It has a regular system of parameters $(\xi'_1, \dots, \xi'_m, t^p)$ with $\xi'_i = \xi_iw_i$ and $w_i \in R^\times$, so $\nu(\xi'_i) = \nu(\xi_i)$. The ring $R$ is a free $S$-module with the basis $1, t, \dots, t^{p-1}$.
2. (Case 2.) Assume that $D(t)$ does not generate $J_R(D)$, and number the $\xi_i$ so that $D(\xi_1)/\xi_1$ generates it. Then $R$ has a regular system of parameters $(\xi', t')$ with $\xi'_iR = \xi_iR$ for each $i$, and there are monomials $x_1, \dots, x_m$ in $\xi'$ and an element $t^* = t'\xi'^\gamma$ with $\gamma \in \mathbb{Z}^m$, all in $F$, such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ and $k(x, t^*) \subseteq F \subseteq k(x, t^*)^h$.

In both cases HR($F$) holds. By Proposition 3.50.7, M($F$) holds and $F$ has a good ring.

Status: a claim with a written proof, with quoted input of the project for M($F$): Proposition 3.50.7 and, through it, Theorem 3.47.2, part 3, and Lemma 3.45.8. When $\Gamma_F$ is not finitely generated, the step to M($F$) uses Theorem 3.47.2 in case (a), which has no literature support known to the project. HR($F$) does not need this input. The theorem had a line by line check by a reader of the project who did not write it, and the repair of that check (the proof that $1, t, \dots, t^{p-1}$ are free over $S$) is in the text. Step 3 of Case 2 replaces a quoted formula by an elementary recursion, and Step 7 of Case 2 is written here with Lemma 3.52.1. These two forms had no check by a second person. No outside expert has read the theorem.

Lean: the steps of the proof, with no named hypothesis. In the module `T3StepDerivationAlgebra` (tamnd/singularity-lean#852) are Case 1, Steps 1 to 3 and 5, with `Singularity.T3StepDerivationAlgebra.caseOne_normalForm`, and Case 2, Steps 1 to 6, with `caseTwo_normalForm`. Case 1, Step 4, is `Singularity.T3StepKernelRing.caseOne_step_four` (tamnd/singularity-lean#869): the ring $S = R \cap F$ is local and noetherian, essentially of finite type, with residue field $k$, fraction field $F$ and $\dim S = \dim R$. The regularity claims of Step 5 are `Singularity.T3StepKernelRegular.caseOne_step_five` and `caseTwo_step_five` (tamnd/singularity-lean#888). In Case 1, $S$ is a regular local ring with the system of parameters $(\xi', t^p)$. In Case 2, $t' \notin (\xi') + \mathfrak{m}_R^2$. Their input Proposition 3.50.5 is proved in Lean with no named hypothesis, as `Singularity.T7GoodRing.goodRingLeHenselization` (tamnd/singularity-lean#861). Case 1, Step 6, and Case 2, Steps 7 and 8, which apply it, are not in Lean, so the conclusion HR($F$) is not in Lean. The claim M($F$) is not in Lean.

*Proof of Case 1.* Step 1 (a normal form). Let $E = D/D(t)$. By Lemma 6.7.3, part 4, $J_R(E) = R$. So $E(t) = 1$ and $c_i = E(\xi_i)/\xi_i \in R$. By Lemma 6.7.3, part 2, $E(R) \subseteq R$. By Lemma 6.7.1, part 4, $E^p = cE$ with $c \in F$. Then $0 = E^{p-1}(1) = E^p(t) = cE(t) = c$, so $E^p = 0$. For $w \in R$ we have $E(\xi_iw) = \xi_i(E(w) + c_iw)$. So $E^j(\xi_i) \in \xi_iR$ for each $j \ge 0$. The kernel of $E$ is $F$, so $S = \{f \in R : E(f) = 0\}$.

Step 2 (a projection). For $f \in R$ let
$$\pi(f) = \sum_{j=0}^{p-1}\frac{(-t)^j}{j!}E^j(f).$$
This lies in $R$, because $j!$ is a unit for $j \le p - 1$. Since $E(t) = 1$,
$$E(\pi(f)) = \sum_{j=1}^{p-1}\frac{-(-t)^{j-1}}{(j-1)!}E^j(f) + \sum_{j=0}^{p-1}\frac{(-t)^j}{j!}E^{j+1}(f) = \frac{(-t)^{p-1}}{(p-1)!}E^p(f) = 0,$$
because the terms of the first sum cancel the terms of the second sum with $j \le p - 2$. So $\pi(f) \in S$. Next,
$$\sum_{j=0}^{p-1}\frac{t^j}{j!}\pi(E^j(f)) = \sum_{n \ge 0}t^nE^n(f)\sum_{i+j=n,\ i, j \le p-1}\frac{(-1)^i}{i!\,j!}.$$
For $n \ge p$ we have $E^n = 0$. For $1 \le n \le p - 1$ the inner sum is $(1 - 1)^n/n! = 0$, and for $n = 0$ it is $1$. So
$$f = \sum_{j=0}^{p-1}t^j\,\frac{\pi(E^j(f))}{j!},$$
and $1, t, \dots, t^{p-1}$ generate $R$ as an $S$-module.

Step 3 (a basis). For $s \in S$ and $0 \le j \le p - 1$ we have $E^n(st^j) = j(j-1)\cdots(j-n+1)st^{j-n}$, which is $0$ for $n > j$. Let $\sum_{j=0}^{p-1}s_jt^j = 0$ with $s_j \in S$. Apply $E^{p-1}$. This gives $(p-1)!\,s_{p-1} = 0$, so $s_{p-1} = 0$. Then apply $E^{p-2}$, and so on. So all $s_j$ are $0$, and $R$ is free over $S$ with the basis $1, t, \dots, t^{p-1}$.

Step 4 (the ring $S$). If $s \in S$ and $s \notin \mathfrak{m}_R$, then $s^{-1} \in R \cap F = S$. So $S$ is local with the maximal ideal $\mathfrak{m}_S = S \cap \mathfrak{m}_R$. Its residue field lies between $k \subseteq S$ and $R/\mathfrak{m}_R = k$, so it is $k$. Also $R \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_S \subseteq \mathfrak{m}_R \subseteq \mathfrak{m}_\nu$, so $\nu$ dominates $S$. Let $R^p = \{f^p : f \in R\}$. Then $R^p \subseteq R \cap F'^p \subseteq S$. Write $R = B_{\mathfrak{q}}$ with $B = k[b_1, \dots, b_r]$ a finitely generated $k$-algebra and $\mathfrak{q}$ a prime of $B$. Since $k^p = k$, the ring $B$ is generated as a module over $B^p = k[b_1^p, \dots, b_r^p]$ by the monomials $b^\alpha$ with $0 \le \alpha_i < p$. For $f \in B$ and $g \in B \setminus \mathfrak{q}$ write $fg^{p-1} = \sum_\alpha h_\alpha^pb^\alpha$ with $h_\alpha \in B$. Then $f/g = \sum_\alpha(h_\alpha/g)^pb^\alpha$. So $R$ is generated over $R^p$ by the finitely many $b^\alpha$. The ring $R^p$ is isomorphic to $R$ by the Frobenius map, so it is noetherian. The ring $R^p$ is the localization of $B^p$ at the prime $\mathfrak{n} = B^p \cap \mathfrak{q}$, because each element of $B^p \setminus \mathfrak{n}$ is $g^p$ with $g \in B \setminus \mathfrak{q}$. The ring $S$ is an $R^p$-submodule of the finitely generated $R^p$-module $R$. So $S = \sum_lR^ps_l$ for finitely many $s_l \in S$, and $S$ is noetherian. Let $C = B^p[s_1, \dots, s_q]$, a finitely generated $k$-algebra in $S$, and let $\mathfrak{q}' = C \cap \mathfrak{m}_S$. The elements of $C \setminus \mathfrak{q}'$ are units of $S$, so $C_{\mathfrak{q}'} \subseteq S$. The elements of $B^p \setminus \mathfrak{n}$ are units of $R^p$, so they lie in $C \setminus \mathfrak{q}'$, and $R^p \subseteq C_{\mathfrak{q}'}$. So $S = \sum_lR^ps_l \subseteq C_{\mathfrak{q}'}$, and $S = C_{\mathfrak{q}'}$ is essentially of finite type over $k$. Let $a \in F$. Write $a = b/c$ with $b, c \in R$ and $c \ne 0$. Then $c^p \in S$, and $bc^{p-1} = ac^p \in R \cap F = S$. So $a = bc^{p-1}/c^p$, and $\operatorname{Frac}S = F$. By (D1) of Lemma 3.43.2, $\dim S = \operatorname{trdeg}_kF - 0 = m + 1$.

Step 5 (the parameters). Let $\xi'_i = \pi(\xi_i)$. By Step 1, $E^j(\xi_i) = \xi_iv_j$ with $v_j \in R$, so $\xi'_i = \xi_i(1 + tw)$ with $w \in R$. So $\xi'_i = \xi_iw_i$ with $w_i = 1 + tw \in R^\times$. The elements $\xi'_i$ and $t^p$ lie in $S \cap \mathfrak{m}_R = \mathfrak{m}_S$. Let $I = (\xi'_1, \dots, \xi'_m, t^p)S$. Then $IR = (\xi_1, \dots, \xi_m, t^p)R$. The ring $R/(\xi)R$ is regular of dimension $1$ [Mat, Theorem 14.2], so it is a discrete valuation ring, and the class of $t$ generates its maximal ideal [Mat, Theorem 11.2]. So $R/IR$ has length $p$ as an $R$-module, with all composition factors isomorphic to $R/\mathfrak{m}_R = k$. Each such factor is a simple $S$-module, because $S \to R/\mathfrak{m}_R$ has the kernel $\mathfrak{m}_S$ and the image $k$. So $R/IR$ has length $p$ as an $S$-module. By Step 3, $IR = \bigoplus_jIt^j$, so $R/IR \cong (S/I)^p$ as $S$-modules, and this module has the length $p\,\ell_S(S/I)$. So $\ell_S(S/I) = 1$, and $I = \mathfrak{m}_S$. So $\mathfrak{m}_S$ has $m + 1 = \dim S$ generators, $S$ is regular, and $(\xi', t^p)$ is a regular system of parameters. The values $\nu(\xi'_i) = \nu(\xi_i)$ are linearly independent over $\mathbb{Q}$. So $S$ is a good ring of $F$.

Step 6. Proposition 3.50.5 for $S$ gives $k(\xi', t^p) \subseteq F \subseteq k(\xi', t^p)^h$, that is, HR($F$). Proposition 3.50.7 gives M($F$). $\square$

*Proof of Case 2.* Step 1 (a normal form). Let $E = (\xi_1/D(\xi_1))D$. By Lemma 6.7.3, part 4, $J_R(E) = R$, and $E(\xi_1) = \xi_1$. Let $u_i = E(\xi_i)/\xi_i \in R$, so $u_1 = 1$, and let $b = E(t) \in R$. If $b$ were a unit, then $E(t)$ would generate $J_R(E)$, and $D(t)$ would generate $J_R(D)$. So $b \in \mathfrak{m}_R$. By Lemma 6.7.3, part 2, $E(R) \subseteq R$. Each $f \in \mathfrak{m}_R$ is $f = \sum_ir_i\xi_i + rt$ with $r_i, r \in R$, and $E(f) = \sum_i(E(r_i)\xi_i + r_iu_i\xi_i) + E(r)t + rb \in \mathfrak{m}_R$. So $E(\mathfrak{m}_R) \subseteq \mathfrak{m}_R$. Each $f \in R$ is $f = \lambda + g$ with $\lambda \in k$ and $g \in \mathfrak{m}_R$, and $E(\lambda) = 0$. So $E(R) \subseteq \mathfrak{m}_R$. By Lemma 6.7.1, part 4, $E^p = cE$ with $c \in F$, and $\xi_1 = E^p(\xi_1) = cE(\xi_1) = c\xi_1$. So $c = 1$ and $E^p = E$.

Step 2 (a grading). For $i \in \mathbb{F}_p$ let
$$e_i = \prod_{j \in \mathbb{F}_p,\ j \ne i}\frac{E - j}{i - j},$$
a $k$-linear map $R \to R$. In $\mathbb{F}_p[X]$ we have $X^p - X = \prod_{j \in \mathbb{F}_p}(X - j)$, and $\sum_i\prod_{j \ne i}(X - j)/(i - j) = 1$, because the left side has degree at most $p - 1$ and takes the value $1$ at the $p$ points of $\mathbb{F}_p$. The maps $E - j$ commute. So $\sum_ie_i = 1$ and $(E - i)e_i = (E^p - E)/\prod_{j \ne i}(i - j) = 0$ on $R$. Let $R_i = \{f \in R : E(f) = if\}$. Then $e_i(R) \subseteq R_i$, $e_i$ is the identity on $R_i$, and $e_i(R_j) = 0$ for $j \ne i$, because the factor $E - j$ kills $R_j$. So $R = \bigoplus_{i \in \mathbb{F}_p}R_i$, and $e_i$ is the projection onto $R_i$. The Leibniz rule gives $R_iR_j \subseteq R_{i+j}$. Also $R_0 = R \cap F$.

Step 3 (the residues of the $u_i$). Let $P_0 = 1$ and $P_{n+1} = E(P_n) + u_iP_n$. By induction $P_n \in R$ and $E^n(\xi_i) = P_n\xi_i$. Since $E(R) \subseteq \mathfrak{m}_R$, we get $P_{n+1} \equiv u_iP_n$ modulo $\mathfrak{m}_R$, so $P_n \equiv u_i^n$. Since $E^p = E$, we have $P_p\xi_i = E^p(\xi_i) = E(\xi_i) = u_i\xi_i$, so $P_p = u_i$. So the residue $a_i \in k$ of $u_i$ has $a_i^p = a_i$, that is, $a_i \in \mathbb{F}_p$. Also $a_1 = 1$.

Step 4 (the eigenvectors $\xi'_i$). Let $w \in R^\times$ and $j \in \mathbb{F}_p$ with $j \ne a_i$. Then $(E - j)(w\xi_i) = (E(w) + w(u_i - j))\xi_i$. Here $E(w) \in \mathfrak{m}_R$, and $w(u_i - j)$ has the residue $\bar w(a_i - j) \ne 0$. So $(E - j)(w\xi_i)$ is a unit times $\xi_i$. Let $\xi'_i = e_{a_i}(\xi_i)$. By the definition of $e_{a_i}$ and this remark, $\xi'_i = w_i\xi_i$ with $w_i \in R^\times$. Also $E(\xi'_i) = a_i\xi'_i$, by Step 2.

Step 5 (the eigenvector $t'$). Let $V = \mathfrak{m}_R/\mathfrak{m}_R^2$, a $k$-vector space of dimension $m + 1$. For $f, g \in \mathfrak{m}_R$ we have $E(fg) = fE(g) + gE(f) \in \mathfrak{m}_R^2$, because $E(\mathfrak{m}_R) \subseteq \mathfrak{m}_R$. So $E$ induces a $k$-linear map $\bar E$ of $V$, with $\bar E^p = \bar E$. As in Step 2, $V = \bigoplus_{i \in \mathbb{F}_p}V_i$ with $V_i = \ker(\bar E - i)$, and $e_i$ induces the projection $\bar e_i$ onto $V_i$. Let $W \subseteq V$ be the span of the classes of $\xi'_1, \dots, \xi'_m$. The class of $\xi'_i$ is $\bar w_i$ times the class of $\xi_i$, with $\bar w_i \in k^\times$, so $\dim W = m$ and $W \ne V$. If each $V_i$ were in $W$, then $V = W$. So there are $a_0 \in \mathbb{F}_p$ and $v \in V_{a_0}$ with $v \notin W$. Let $y \in \mathfrak{m}_R$ have the class $v$, and let $t' = e_{a_0}(y)$. Then $t' \in \mathfrak{m}_R$, its class is $\bar e_{a_0}(v) = v$, and $E(t') = a_0t'$. The classes of $\xi'_1, \dots, \xi'_m, t'$ are a basis of $V$. By Nakayama's lemma they generate $\mathfrak{m}_R$, so $(\xi', t')$ is a regular system of parameters of $R$, with $\xi'_iR = \xi_iR$. By Lemma 6.7.3, part 3, $R$ is a good ring with the parameters $(\xi', t')$.

Step 6 (the elements $x$ and $t^*$). Let $a = (a_1, \dots, a_m)$, and let $\Lambda_0 = \{\beta \in \mathbb{Z}^m : \sum_i\beta_ia_i = 0 \text{ in } \mathbb{F}_p\}$. It is the kernel of a surjective map $\mathbb{Z}^m \to \mathbb{F}_p$, because $a_1 = 1$. So $\Lambda_0$ has index $p$, and it is free of rank $m$. For $\beta \in \mathbb{Z}^m$ the vector $\beta - (\sum_i\beta_ia_i)e_1$, with the $a_i$ lifted to integers, lies in $\Lambda_0$. So $\mathbb{Z}^m = \Lambda_0 + \mathbb{Z}e_1$. Let $\beta^{(1)}, \dots, \beta^{(m)}$ be a basis of $\Lambda_0$, and let $x_j = \xi'^{\beta^{(j)}}$. Then $E(x_j)/x_j = \sum_i\beta^{(j)}_ia_i = 0$, so $x_j \in \ker E = F$. The map $\beta \mapsto \sum_i\beta_i\nu(\xi'_i)$ is injective on $\mathbb{Z}^m$ and extends to an injective $\mathbb{Q}$-linear map on $\mathbb{Q}^m$. The vectors $\beta^{(j)}$ are linearly independent over $\mathbb{Q}$. So the values $\nu(x_j)$ are linearly independent over $\mathbb{Q}$. Lift $a_0$ to an integer, let $\gamma = -a_0e_1$, and let $t^* = t'\xi'^\gamma$. Then $E(t^*)/t^* = a_0 - a_0a_1 = 0$, so $t^* \in F$.

Step 7 (a count of degrees). Let $K = k(\xi', t')$ and $H_0 = k(x, t^*)$. Then $H_0 \subseteq F$. Each $\xi'_i$ is $\xi'^{\lambda}\xi'^{ne_1}$ with $\lambda \in \Lambda_0$ and $n \in \mathbb{Z}$, so $k(\xi') = k(x, \xi'_1)$, and $K = H_0(\xi'_1)$. Also $pe_1 \in \Lambda_0$, so $\xi'^p_1 \in k(x)$. Let $\Omega$ be a henselization of $F'$ (fact (a) of Section 3.45), and write $h(E_1) = h_\Omega(E_1)$ for a subfield $E_1 \subseteq \Omega$. Proposition 3.50.5 for $R$ with the parameters $(\xi', t')$ gives an embedding of $F'$ in $K^h$ over $K$ that respects the valuations. By Lemma 3.52.1, parts 0 and 4, $\Omega = h(F') = h(K)$. Let $H = h(H_0)$. The field $h(F)$ is henselian and contains $H_0$, so $H \subseteq h(F)$ by Lemma 3.52.1, part 1. The field $H(\xi'_1)$ is a finite extension of the henselian field $H$, so it is henselian (fact (b) of Section 3.45), and it contains $H_0(\xi'_1) = K$. So $\Omega = h(K) \subseteq H(\xi'_1)$ by Lemma 3.52.1, part 1. So
$$H \subseteq h(F) \subseteq \Omega \subseteq H(\xi'_1).$$
The extension $h(F) | F$ is separable algebraic (fact (a)). The element $\xi'_1$ is purely inseparable over $F$, because $\xi'^p_1 \in F'^p \subseteq F$, and $\xi'_1 \notin F$, because $E(\xi'_1) = \xi'_1 \ne 0$. An element that is separable and purely inseparable over $F$ lies in $F$. So $\xi'_1 \notin h(F)$, and in particular $\xi'_1 \notin H$. Let $g = \xi'^p_1 \in H$. If $g = h_1^p$ with $h_1 \in H$, then $h_1 = \xi'_1$, because $p$-th roots are unique in characteristic $p$. So $g \notin H^p$. Then $X^p - g = (X - \xi'_1)^p$ is irreducible over $H$: a monic factor of degree $j$ with $0 < j < p$ is $(X - \xi'_1)^j$, and its coefficient $-j\xi'_1$ of $X^{j-1}$ would lie in $H$. So $[H(\xi'_1) : H] = p$. This degree is prime, so $h(F)$ is $H$ or $H(\xi'_1)$. It is not $H(\xi'_1)$, because $\xi'_1 \notin h(F)$. So $h(F) = H$.

Step 8. So $k(x, t^*) \subseteq F \subseteq H$, and $H$ with the inclusion of $H_0 = k(x, t^*)$ is a henselization of $H_0$ (the proof of Lemma 3.52.1). So HR($F$) holds with $x$ and $t^*$. Proposition 3.50.7 gives M($F$) and a good ring of $F$. $\square$

**Remark 6.7.5 (the two cases).** In Case 1 the ring $R \cap F$ is regular, with the parameters $(\xi', t^p)$. The monomial parameters stay the same up to units, and $t$ is replaced by $t^p$. In Case 2 the proof does not show that $R \cap F$ is regular, and it does not use this ring. The decomposition $R = \bigoplus_{i \in \mathbb{F}_p}R_i$ with $R_iR_j \subseteq R_{i+j}$ is a grading of $R$ by $\mathbb{Z}/p\mathbb{Z}$. It gives the ring map $R \to R[s]/(s^p - 1)$, $f \mapsto \sum_{i=0}^{p-1}e_i(f)s^i$, that is, a coaction of the group scheme $\mu_p = \operatorname{Spec}k[s]/(s^p - 1)$, and $R_0 = R \cap F$ is the ring of the invariants. In the parameters $(\xi', t')$ the weights are $(a_1, \dots, a_m, a_0) \in \mathbb{F}_p^{m+1}$, and $a_1 = 1$. The proof takes the monomials $x_j$ and $t^*$ of weight $0$. They form a monomial chart: $k(\xi', t')$ has degree $p$ over $k(x, t^*)$, and the henselization does the rest.

### Two consequences

**Proposition 6.7.6 (Case 1, an equivalent form).** These statements are equivalent.

1. Some good ring $R$ of $F'$ has parameters $(\xi, t)$ such that $D(t)$ generates $J_R(D)$.
2. Some good ring $S$ of $F$ has a regular system of parameters $(y_1, \dots, y_m, \sigma)$ with $\nu(y_1), \dots, \nu(y_m)$ linearly independent over $\mathbb{Q}$ and $\sigma \in F'^p \setminus F^p$.

Status: a claim with a written proof. It had a line by line check by a reader of the project who did not write it. Some details of the step from 2 to 1 (that $R$ is local, and that it is essentially of finite type) are written here and had no check by a second person. No outside expert has read it.

This statement is not in Lean.

*Proof.* 1 gives 2. Theorem 6.7.4, Case 1, gives the good ring $S = R \cap F$ with the parameters $(\xi', t^p)$, and $\nu(\xi'_i) = \nu(\xi_i)$. Here $t \notin F$, because $D(t) \ne 0$. So $t^p \in F'^p$, and $t^p \notin F^p$, because the Frobenius map is injective.

2 gives 1. Let $\tau \in F'$ with $\tau^p = \sigma$. Then $\tau \notin F$, because $\sigma \notin F^p$. By Lemma 6.7.1, part 1, $F' = F(\tau)$, and $1, \tau, \dots, \tau^{p-1}$ are linearly independent over $F$. Let $R = S[\tau]$. Since $\tau^p = \sigma \in S$, the ring $R$ is a free $S$-module with the basis $1, \tau, \dots, \tau^{p-1}$. Let $\mathfrak{n} = \mathfrak{m}_SR + \tau R$. Then $R/\mathfrak{n} \cong S[T]/(T^p - \sigma, \mathfrak{m}_S, T) \cong k$, so $\mathfrak{n}$ is a maximal ideal, and $\mathfrak{n} \cap S = \mathfrak{m}_S$. Let $f \in R \setminus \mathfrak{n}$, and write $f = s_0 + \tau g$ with $s_0 \in S \setminus \mathfrak{m}_S$ and $g \in R$. Then $g^p$ lies in $S$, because $(\sum_js_j\tau^j)^p = \sum_js_j^p\sigma^j$. So $f^p = s_0^p + \sigma g^p \in S$, and $f^p \notin \mathfrak{m}_S$, because $\sigma \in \mathfrak{m}_S$. So $f^p$ is a unit of $S$, and $f^{-1} = f^{p-1}(f^p)^{-1} \in R$. So $R$ is local with the maximal ideal $\mathfrak{n} = (y_1, \dots, y_m, \sigma, \tau)R = (y_1, \dots, y_m, \tau)R$, and its residue field is $k$. It is noetherian, because it is finite over $S$. Write $S = C_{\mathfrak{q}}$ with $C$ a finitely generated $k$-algebra. Then $C[\tau] \subseteq R$, the elements of $C[\tau] \setminus \mathfrak{n}$ are units of $R$, and the elements of $C \setminus \mathfrak{q}$ lie in $S \setminus \mathfrak{m}_S$ and so outside $\mathfrak{n}$. So $R = C[\tau]_{\mathfrak{n} \cap C[\tau]}$ is essentially of finite type over $k$. Its fraction field contains $F$ and $\tau$, so it is $F'$. By (D1) of Lemma 3.43.2, $\dim R = m + 1$. So $\mathfrak{m}_R$ has $\dim R$ generators, $R$ is regular, and $(y, \tau)$ is a regular system of parameters. The ring $R$ lies in $\mathcal{O}_\nu$, and $\nu(y_i) > 0$ and $\nu(\tau) = \nu(\sigma)/p > 0$, so $\nu$ dominates $R$. So $R$ is a good ring of $F'$ with the parameters $(y, \tau)$. By Lemma 6.7.1, parts 2 and 3, we may take $D = D_\tau$. Then $D(y_i) = 0$, because $y_i \in F$, and $D(\tau) = 1$. So $J_R(D) = R$, and $D(\tau)$ generates it. $\square$

The Frobenius map is an isomorphism of $F'$ onto $F'^p$, and it maps $F$ onto $F^p$. So $F'^p = F^p(\sigma)$ for each $\sigma \in F'^p \setminus F^p$. Statement 2 asks that one element of $F^p(\sigma) \setminus F^p$ be a regular parameter of a good ring of $F$, together with $m$ monomial parameters.

**Proposition 6.7.7 (the ramified step).** Assume that $F$ has a good ring and that $\Gamma_F \ne \Gamma_{F'}$. Then $F'$ has a good ring $S'$ with parameters $(x', t)$ such that $J_{S'}(D) = S'$. Here $D(t) = 0$, some $D(x'_l)/x'_l$ generates $J_{S'}(D)$, and Case 2 of Theorem 6.7.4 applies.

Status: a claim with a written proof, with the input of Lemma 3.50.10, which uses Proposition 3.50.7 and so Theorem 3.47.2. It had a line by line check by a reader of the project who did not write it. The argument with the determinant in the proof is written here, and it had no check by a second person. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $y \in F'$ with $\nu(y) \notin \Gamma_F$. Then $y \notin F$, so $F' = F(y)$ by Lemma 6.7.1, part 1, and $g = y^p \in F$. If $\nu(g) = p\nu(f)$ with $f \in F^\times$, then $\nu(y) = \nu(f) \in \Gamma_F$, because $\Gamma_{F'} \subseteq \mathbb{R}$ has no torsion. So $\nu(g) \notin p\Gamma_F$. The field $F$ is in the Setting and has a good ring. So Lemma 3.50.10 applies with $E = F$, $\ell = p$ and $\theta = y$. Its proof gives a good ring $R$ of $F$ with parameters $(x, t)$, an element $z = yx^c$ with $c \in \mathbb{N}^m$, a vector $r = (a, -p) \in \mathbb{Z}^{m+1}$, and vectors $\beta_1, \dots, \beta_m \in \mathbb{Z}^{m+1}$ such that $(\beta_1, \dots, \beta_m, r)$ is a basis of $\mathbb{Z}^{m+1}$. Let $x'_l$ be the monomial of $\beta_l$ in $(x, z)$. The proof gives a good ring $S'$ of $F'$ with the parameters $(x', t)$. Here $\nu(z) = \nu(y) + \nu(x^c) \notin \Gamma_F$, so $z \notin F$, and by Lemma 6.7.1, part 3, we may take $D$ with $D(z) = z$. The elements $x_i$ and $t$ lie in $F$, so $D(x_i) = D(t) = 0$, and $D(x'_l)/x'_l = \beta_{l,m+1}$, the last coordinate of $\beta_l$, as an element of $\mathbb{F}_p \subseteq k$. The matrix with the rows $\beta_1, \dots, \beta_m, r$ has the determinant $\pm 1$. Its last column is $(\beta_{1,m+1}, \dots, \beta_{m,m+1}, -p)$. If $p$ divided each $\beta_{l,m+1}$, then $p$ would divide the determinant. So $\beta_{l,m+1} \ne 0$ in $\mathbb{F}_p$ for some $l$, and $D(x'_l)/x'_l$ is a unit of $S'$. So $J_{S'}(D) = S'$. Since $D(t) = 0$, the element $D(t)$ does not generate it. $\square$

This is the direction up: the proposition assumes that $F$ has a good ring. It does not help the descent. It shows that Question 6.7.11 has a positive answer in the ramified case, when $F$ has a good ring. If $\Gamma_F = \Gamma_{F'}$, then $F' | F$ is immediate, because both residue fields are $k$. This is the open case.

### The case $m = 1$

**Lemma 6.7.8 (the form of $J_R(D)$ for $m = 1$).** Let $m = 1$, and let $R$ be a good ring of $F'$ with parameters $(\xi, t)$. For $f \in R$ write $df = f_\xi d\xi + f_tdt$ in $\Omega_{R/k}$, with $f_\xi, f_t \in R$ (Lemma 6.7.3, part 1).

1. $[F : F'^p] = p$, and $F = F'^p(\varphi)$ for each $\varphi \in F \setminus F'^p$. There is such a $\varphi$ in $R$.
2. Let $\varphi \in R \cap F$ with $\varphi \notin F'^p$. Then $(\varphi_\xi, \varphi_t) \ne (0, 0)$, and there is $\lambda \in F'^\times$ with $D(\xi) = \lambda\varphi_t$ and $D(t) = -\lambda\varphi_\xi$.
3. $J_R(D) = \lambda\xi^{-1}(\varphi_t, \xi\varphi_\xi)R$. So $J_R(D)$ is principal if and only if the ideal $(\varphi_t, \xi\varphi_\xi)$ of $R$ is principal. Then $D(t)$ generates $J_R(D)$ if and only if $\xi\varphi_\xi$ generates the ideal, and $D(\xi)/\xi$ generates $J_R(D)$ if and only if $\varphi_t$ generates the ideal.

Status: a claim with a written proof. The formulas had a line by line check by a reader of the project who did not write them. The proof of part 2 given here had no check by a second person. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) By (F3), $[F' : F'^p] = p^2$, so $[F : F'^p] = p^2/p = p$. Let $\varphi \in F \setminus F'^p$. Then $F'^p \subsetneq F'^p(\varphi) \subseteq F$, and $p$ is prime, so $F'^p(\varphi) = F$. Let $\varphi_0 \in F \setminus F'^p$, and write $\varphi_0 = a/b$ with $a, b \in R$. Then $\varphi = \varphi_0b^p = ab^{p-1}$ lies in $R$ and in $F$, and $\varphi \notin F'^p$, because $\varphi_0 = \varphi/b^p$.

(2) Let $\psi \in F' \setminus F$, and let $F_2 = F'^p(\psi)$. Then $\psi \notin F'^p$, so $[F_2 : F'^p] = p$ and $[F' : F_2] = p$. If $\varphi \in F_2$, then $F = F'^p(\varphi) \subseteq F_2$, both have degree $p$ over $F'^p$, so $F = F_2$ and $\psi \in F$, which is false. So $\varphi \notin F_2$. Lemma 6.7.1 for $F_2 \subseteq F'$ gives a derivation $D_2$ of $F'$ with the kernel $F_2$, so $D_2(\varphi) \ne 0$. It is zero on $k$. By Lemma 6.7.3, part 1, $D_2(\varphi) = \varphi_\xi D_2(\xi) + \varphi_tD_2(t)$. So $(\varphi_\xi, \varphi_t) \ne (0, 0)$. By the same formula, $0 = D(\varphi) = \varphi_\xi D(\xi) + \varphi_tD(t)$. The vectors $(v_1, v_2) \in F'^2$ with $\varphi_\xi v_1 + \varphi_tv_2 = 0$ form the line spanned by $(\varphi_t, -\varphi_\xi)$, because the linear form is not zero. So $(D(\xi), D(t)) = \lambda(\varphi_t, -\varphi_\xi)$ for some $\lambda \in F'$. By Lemma 6.7.3, part 5, $J_R(D) \ne 0$, so $\lambda \ne 0$.

(3) By part 2, $J_R(D)$ is generated by $\lambda\varphi_t/\xi$ and $-\lambda\varphi_\xi$, that is, $J_R(D) = \lambda\xi^{-1}(\varphi_t, \xi\varphi_\xi)R$. Multiplication by $\lambda\xi^{-1}$ is an isomorphism of $R$-modules of $F'$ onto itself, and it maps the generators $\varphi_t$ and $-\xi\varphi_\xi$ to $D(\xi)/\xi$ and $D(t)$. $\square$

By Lemma 6.7.8, $F = F'^p(\varphi)$, and the map $f \mapsto f^{1/p}$ into an algebraic closure maps $F$ isomorphically onto $F'(\varphi^{1/p})$. The ideal $(\varphi_t, \xi\varphi_\xi)$ is a logarithmic form of the ideal $(\varphi_\xi, \varphi_t)$ of the partial derivatives of $\varphi$, for the divisor $\xi = 0$.

For $m = 1$ a good ring $R$ of $F'$ is a regular local ring of dimension $2$, essentially of finite type over $k$, and $\nu$ dominates it. Let $R_1$ be the quadratic transform of $R$ along $\nu$ (Volume 5, Definition 1.1.2). By the remark after that definition, $R_1$ does not depend on the choice of the parameters. If $R_1$ were a discrete valuation ring, then $R_1$ would have dimension $1$, with the residue field $k$ of $\nu$, and (D1) of Lemma 3.43.2 would give $\dim R_1 = 2$. So case 2 of Volume 5, Proposition 1.1.3, holds. The residue field $k$ is algebraically closed, so the polynomial $h$ there is $Y - c$ with $c \in k$. So if $(\xi, t)$ is a regular system of parameters of $R$ with $\nu(\xi) \le \nu(t)$, then $R_1$ has the regular system of parameters $(\xi, t/\xi - c)$, where $c \in k$ is the residue of $t/\xi$. If $\nu(t) < \nu(\xi)$, then $R_1$ has the regular system of parameters $(t, \xi/t)$, because the residue of $\xi/t$ is $0$. The ring $R_1$ contains $R$, it is essentially of finite type over $k$, its fraction field is $F'$, and $\nu$ dominates it. Both parameters have positive values. So $R_1$ is a good ring of $F'$, and either parameter can play the part of $\xi$.

**Proposition 6.7.9 (stability under quadratic transforms, $m = 1$).** Let $m = 1$, let $R$ be a good ring of $F'$ with parameters $(\xi, t)$ such that $J_R(D)$ is principal, and let $R_1$ be the quadratic transform of $R$ along $\nu$. Then $R_1$ has a regular system of parameters $(\xi_1, t_1)$ such that $J_{R_1}(D)$ is principal. So if $R = R_0 \subseteq R_1 \subseteq R_2 \subseteq \cdots$ is the sequence of the quadratic transforms along $\nu$, then each $R_n$ has parameters with $J_{R_n}(D)$ principal.

Status: a claim with a written proof. It had a line by line check by a reader of the project who did not write it. The form given here, with Volume 5, Definition 1.1.2, and the four charts written out, had no check by a second person. No outside expert has read it.

This statement is not in Lean.

*Proof.* We use the normal forms of the proof of Theorem 6.7.4 and Lemma 6.7.3, part 4. By Lemma 6.7.3, part 5, Case 1 or Case 2 holds.

Case 1. Let $E = D/D(t)$, so $E(t) = 1$ and $E(\xi) = c_1\xi$ with $c_1 \in R$. The element $1 - c_1t$ is a unit of $R$, and so of $R_1$, because $R_1$ dominates $R$. If $\nu(\xi) \le \nu(t)$, let $\xi_1 = \xi$ and $t_1 = t/\xi - c$. Then $E(\xi_1)/\xi_1 = c_1$ and $E(t_1) = (1 - c_1t)/\xi$. So $J_{R_1}(E) = \xi^{-1}(c_1\xi, 1 - c_1t)R_1 = \xi^{-1}R_1$, and $E(t_1)$ generates it. If $\nu(t) < \nu(\xi)$, let $\xi_1 = \xi/t$ and $t_1 = t$. Then $E(\xi_1)/\xi_1 = c_1 - 1/t = -(1 - c_1t)/t$ and $E(t_1) = 1$. So $J_{R_1}(E) = t^{-1}(1 - c_1t, t)R_1 = t^{-1}R_1$, and $E(\xi_1)/\xi_1$ generates it.

Case 2. The proof of Theorem 6.7.4 gives $E$ and a regular system of parameters $(\xi', t')$ of $R$ with $E(\xi') = \xi'$ and $E(t') = a_0t'$, where $a_0 \in \mathbb{F}_p$. Compute $R_1$ with these parameters. If $\nu(\xi') \le \nu(t')$, let $\xi_1 = \xi'$ and $t_1 = t'/\xi' - c$. Then $E(\xi_1)/\xi_1 = 1$ and $E(t_1) = (a_0 - 1)t'/\xi' = (a_0 - 1)(t_1 + c) \in R_1$. So $J_{R_1}(E) = R_1$. If $\nu(t') < \nu(\xi')$, let $\xi_1 = \xi'/t'$ and $t_1 = t'$. Then $E(\xi_1)/\xi_1 = 1 - a_0$ and $E(t_1) = a_0t_1$. If $a_0 \ne 1$, then $J_{R_1}(E) = R_1$. If $a_0 = 1$, then $J_{R_1}(E) = t_1R_1$, and $E(t_1)$ generates it.

In each case $J_{R_1}(D)$ is a nonzero multiple of $J_{R_1}(E)$, so it is principal. The ring $R_1$ is again a good ring of $F'$, so induction on $n$ gives the last claim. $\square$

The proof shows that the two cases can change into each other: Case 1 gives Case 2 in the chart with $\nu(t) < \nu(\xi)$, and Case 2 with $a_0 = 1$ gives Case 1 in the chart with $\nu(t') < \nu(\xi')$.

**Example 6.7.10 (the choice of $\xi$, $p = 2$).** Let $p = 2$ and $m = 1$. Let $F' = k(x, t)$ with a valuation $\nu$ such that $(F', \nu)$ is in the Setting and $R = k[x, t]_{(x, t)}$ is a good ring with parameters $(x, t)$, for example the valuation of Example 3.50.16. Let $\varphi = t^3 + xt$ and $F = F'^2(\varphi)$.

1. $\varphi \notin F'^2$, so $[F : F'^2] = 2$ and $[F' : F] = 2$.
2. With $\xi = x$ the module $J_R(D)$ is not principal. With $\xi = t$ and the parameters $(t, x)$ it is $R$, and Case 2 of Theorem 6.7.4 applies.
3. The proof of Case 2 gives $\xi'_1 = t$, $t' = t^2 + x$, $a_0 = 1$, $x_1 = t^2$ and $t^* = (t^2 + x)/t = t + x/t$. In fact $F = k(t^2, t + x/t)$.

Status: a check by hand, with a written proof. It had a line by line check by a reader of the project who did not write it. It does not depend on the choice of $\nu$, and it is not an example of the wild case.

This statement is not in Lean.

*Proof.* (1) We have $F'^2 = k(x^2, t^2)$, and $(x, t)$ is a $2$-basis of $F'$ by (F3), so $1, x, t, xt$ are a basis of $F'$ over $F'^2$. The element $\varphi = t^2 \cdot t + 1 \cdot xt$ has nonzero coefficients at $t$ and at $xt$, so $\varphi \notin F'^2$. By Lemma 6.7.8, part 1, $[F : F'^2] = 2$, so $[F' : F] = 4/2 = 2$.

(2) Here $\varphi_x = t$ and $\varphi_t = 3t^2 + x = t^2 + x$. With $\xi = x$, Lemma 6.7.8 gives the ideal $(t^2 + x, xt)$. If it were principal, one of the two generators would generate it (as in Lemma 6.7.3, part 5). But $t^2 + x \notin \mathfrak{m}_R^2$ and $xt \in \mathfrak{m}_R^2$, so $t^2 + x \notin xtR$. Also $R/(t^2 + x)R \cong k[t]_{(t)}$ by $x \mapsto t^2$, and $xt$ maps to $t^3 \ne 0$, so $xt \notin (t^2 + x)R$. With $\xi = t$ and the second parameter $x$, Lemma 6.7.8 with the roles of the two variables exchanged gives the ideal $(\varphi_x, t\varphi_t) = (t, t(t^2 + x)) = tR$. It is generated by $\varphi_x$, which corresponds to $D(t)/t$, and not by $t\varphi_t$, which corresponds to $D(x)$, because $t^2 + x \in \mathfrak{m}_R$. So Case 2 applies.

(3) Let $\partial_x$ and $\partial_t$ be the partial derivatives of $k(x, t)$, and let $E = (t^2 + x)\partial_x + t\partial_t$. Then $E(\varphi) = (t^2 + x)t + t(3t^2 + x) = 4t^3 + 2xt = 0$, and $E$ is zero on $F'^2$. So $E(F) = 0$, and $E \ne 0$. Also $E(t) = t$ and $E(x) = t^2 + x$. So $E$ is the normal form of Step 1 of Case 2, with $\xi_1 = t$. Over $\mathbb{F}_2$ we have $e_1 = E$ and $e_0 = E + 1$. So $\xi'_1 = e_1(t) = t$. On $V = \mathfrak{m}_R/\mathfrak{m}_R^2$ the map $\bar E$ fixes the class of $t$, and it maps the class of $x$ to the class of $t^2 + x$, which is the class of $x$. So $\bar E = 1$, $V = V_1$, and $a_0 = 1$ with $v$ the class of $x$. Then $t' = e_1(x) = t^2 + x$. Here $\Lambda_0 = 2\mathbb{Z}$, so $x_1 = t^2$, and $\gamma = -1$, so $t^* = (t^2 + x)/t$. Directly: $t^* = \varphi/t^2 \in F$ and $t^2 \in F$, so $k(t^2, t^*) \subseteq F$. Also $F' = k(t, t^*)$, because $x = tt^* - t^2$, and $[k(t, t^*) : k(t^2, t^*)] \le 2$. Since $[F' : F] = 2$, we get $F = k(t^2, t^*)$. $\square$

In this example $F$ is a rational function field, so HR($F$) is clear. The example only tests the definitions and the proof of Case 2.

### What stays open

**Question 6.7.11 (a good ring with a principal module).** Let $(F', \nu)$ be in the Setting with a good ring, let $F$ be a subfield with $F'^p \subseteq F$ and $[F' : F] = p$, and let $D$ be as in this section. Is there a good ring $R$ of $F'$ with $J_R(D)$ principal?

Status: open.

This statement is not in Lean.

A positive answer gives HR($F$) by Theorem 6.7.4. Proposition 6.7.7 gives a positive answer when $\Gamma_F \ne \Gamma_{F'}$ and $F$ has a good ring. The open case is the immediate case $\Gamma_F = \Gamma_{F'}$. Over the valuation ring the module is always principal: among the finitely many generators of $J_R(D)$ take one, $g$, of least value; then each generator is $g$ times an element of $\mathcal{O}_\nu$, and so $J_R(D)\mathcal{O}_\nu = g\mathcal{O}_\nu$. The difficulty is that the quotients must lie in $R$, and that the generators change with $R$. For $m = 1$ Proposition 6.7.9 shows that a principal module stays principal along the quadratic transforms. It does not show that it becomes principal. For $m \le 2$, HR($F$) holds by Theorem 3.48.7 and Proposition 3.50.7, but this does not answer the question: we do not know how to get a good ring of $F'$ with a principal module from good rings of $F$ and of $F'$. The question asks for a good ring of $F'$ itself. A good ring of a finite extension $F''$ of $F'$ inside $F'^h$ with a principal module would give HR only for the kernel of $D$ on $F''$, a finite extension of $F$ inside $F^h$. We do not know how to pass from that field to $F$ when $\Gamma_F$ is not finitely generated. See Section 7.12.

### What this section does not prove

- It does not answer Question 6.7.11, also not for $m = 1$.
- It gives no field of the wild case for which Theorem 6.7.4 gives HR($F$) and the earlier sections do not.
- It does not show that Problem 6.1.2 reduces to purely inseparable steps of degree $p$, and it does not treat the Artin-Schreier defect step (Problem 3.50.20).
- It does not prove M($F$) without Theorem 3.47.2 for the field $k(x, t^*)$ or $k(\xi', t^p)$. When $\Gamma_F$ is not finitely generated this is case (a) of that theorem, which has no literature support known to the project.
- It does not prove an analogue of Proposition 6.7.9 for $m \ge 2$, or for other transforms than the quadratic transforms.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Lemma 6.7.3, Theorem 6.7.4, Propositions 6.7.6, 6.7.7 and 6.7.9, Lemma 6.7.8 and Example 6.7.10 are claims with a written proof. They had a line by line check by a reader of the project who did not write them, and the repairs of that check are in the text. No outside expert has read them, and they are not in a journal.
- The parts that this text writes in a new form had no check by a second person: the proof of Lemma 6.7.1, Steps 3 and 7 of Case 2 of Theorem 6.7.4, the details of the step from 2 to 1 in Proposition 6.7.6, the argument with the determinant in Proposition 6.7.7, part 2 of Lemma 6.7.8, and the four charts in the proof of Proposition 6.7.9.
- M($F$) in Theorem 6.7.4 depends on Proposition 3.50.7, on Theorem 3.47.2 in case (a), and on Lemma 3.45.8. Proposition 6.7.7 depends on Lemma 3.50.10, and so on the same input.
- Question 6.7.11 is open.
- In Lean, Lemma 6.7.1 and the steps of Theorem 6.7.4 that Hypothesis 7.12.2 (H2) uses are proved, with no named hypothesis (tamnd/singularity-lean#852, tamnd/singularity-lean#869, tamnd/singularity-lean#888). This is box D2 of tamnd/singularity-lean#673. Parts 2, 4 and 5 of Lemma 6.7.3 are in Lean for an abstract ring (tamnd/singularity-lean#829). Proposition 3.50.5, the input of Case 1, Step 6, and of Case 2, Step 7, is in Lean (`Singularity.T7GoodRing.goodRingLeHenselization`, tamnd/singularity-lean#861). The conclusion HR($F$) of Theorem 6.7.4 and the other statements of this section are not in Lean. The map has no nodes for these statements yet.

### Notes and references

Lemma 6.7.1 is the case of degree $p$ of the correspondence of Jacobson between the subfields of a purely inseparable extension of exponent one and the restricted Lie algebras of derivations. We use only this case, and we prove it. The two cases of Theorem 6.7.4 recall the regular and the multiplicative singularities of $1$-foliations in characteristic $p$, as in [Pos24]. This is an analogy only. We did not compare the section with that paper, and nothing here uses it. We know no source for Theorem 6.7.4 or for Question 6.7.11. This was not checked against the literature in full, and it does not show that they are new.

- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Proposition 8.7 and Theorem 8.8, in Lemma 6.7.3, part 1.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Theorem 2.4 in Lemma 6.7.3, part 1; Theorems 11.2 and 14.2 in Step 5 of Case 1 of Theorem 6.7.4; Section 26 ($p$-bases), through (F3) and Lemma 3.55.5.
- [Pos24] Q. Posva, Resolution of 1-foliations singularities on surfaces and threefolds, arXiv 2405.05735. Not used. Cited for comparison only.
