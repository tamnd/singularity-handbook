---
title: The small cases m = 1 and m = 2
nodes: []
sources: [Gir83, CP19, CJS20, CP08, CP09, Tem13, KK05, Kuh10, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The small cases m = 1 and m = 2

For $m \ge 3$, Target T3 has a written proof in Theorem 7.14.1, a claim of this project that no outside expert has read. For $m = 1$ and $m = 2$ it is known, and this section explains why. The reason is not the same for the two values. For $m = 1$ there is a proof by hand. The derivations of the field that kill an element $c$ form a line, and the normal form theorem of Giraud for functions on surfaces controls this line after finitely many blowups. This gives the step by a $p$-th root (UP$_1$), and then T3($1$) by Theorem 7.1.3. For $m = 2$ we know no proof by hand. Here the input is Theorem 3.48.7, a result of this project that rests on the resolution of threefolds of Cossart and Piltant [CP19] and on the embedded resolution of surfaces of Cossart, Jannsen and Saito [CJS20]. It gives M for every valued function field of transcendence degree at most 3. This covers all fields of the Setting with $m \le 2$, and it gives (UP$_2$) and T3($2$) at once.

The section has four parts. First we say what the wild condition $s < m$ means when $m$ is small, with examples of value groups and of fields. Second we write again the proof of (UP$_1$) of Section 6.13, in our own words, with each step in full; we found some small gaps there, and we repair them (Remark 7.7.29). Third we deduce T3($1$) and T3($2$), and we list exactly which quoted results each route uses. Fourth we explain why the handbook has no elementary proof of (UP$_2$): we reduce (UP$_m$) to a statement on the hypersurfaces $W^p = c$ of dimension $m + 1$, and we say what a proof by the method of Section 6.13 would need. Five worked examples decide explicit elements step by step.

We assume Sections 7.1 to 7.5. Section 7.6 is written in parallel, and we use nothing from it. We never claim T3($m$) or (UP$_m$) for $m \ge 3$ in this section. Theorem 7.14.1 gives both a written proof, a claim of this project that no outside expert has read (Problem 6.11.13 and Problem 6.1.2).

### Setting and notation

We keep the notation of Section 7.1. The field $k$ is algebraically closed of characteristic $p > 0$. A field $(F, \nu)$ in the Setting (Definition 7.1.1) has the invariants $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$ and $d$, with $[\hat F : \hat F^p] = p^d$ and $s \le d \le m + 1$ (Lemma 7.2.3). Target T3($m$), the rational complete fields, the analytic regime, and (UP$_m$) are as in Definition 7.1.2. As in Section 7.4, $\mathcal{G}(\mathbb{F})$ is the set of the good elements of a rational complete field $\mathbb{F}$ of the analytic regime: the elements $c \in \mathbb{F} \setminus \mathbb{F}^p$ such that $\mathbb{F}(c^{1/p})$ is again a rational complete field of rational rank $m$. So (UP$_m$) says that $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each such $\mathbb{F}$. Section 6.11 writes $\mathcal{S}$ for $\mathcal{G}(\mathbb{F})$ and $s$ for the element $c$. Section 6.13 also writes $c$ for a different object, the factor in $E^p = cE$. We write $\kappa$ for that factor, because $c$ is the element.

We use these results on good elements, with their numbers in Chapter 6.

- Proposition 7.4.28 (Proposition 6.11.11), parts 1 to 4: automorphisms preserve $\mathcal{G}(\mathbb{F})$; elements close to $c$ are images of $c$ under automorphisms; $c$ is good if and only if each $c'$ with $\mathbb{F}^p(c') = \mathbb{F}^p(c)$ is good; the coordinates are good. We do not use part 5, which rests on Proposition 3.50.7.
- Lemma 6.12.6: a monomial $\zeta^v$ in a rational coordinate system $\zeta$, with $v \notin p\mathbb{Z}^{m+1}$, is good.
- Proposition 6.12.7: if $\zeta$ is a positive rational coordinate system, $u$ is a unit of $k[[\zeta]]$, $v \notin p\mathbb{Z}^{m+1}$ and $a \ne 0$, then $b^p + a^p\zeta^vu$ is good.
- Proposition 6.12.11: $k[\zeta] \cap \mathbb{F}^p = k[\zeta^p]$, and (UP$_m$) holds for $\mathbb{F}$ if each polynomial $c \in k[\zeta] \setminus k[\zeta^p]$ is good.
- Lemma 6.12.3 and Proposition 6.12.4: for a positive rational coordinate system $\zeta$ the power series ring $k[[\zeta]]$ embeds in $\mathbb{F}$, and a regular system of parameters of $k[[\zeta]]$ whose last $m$ values are linearly independent over $\mathbb{Q}$ is again a positive rational coordinate system, with the same power series ring.
- Lemma 6.12.15, part 1: for $c \notin \mathbb{F}^p$, the field $\mathbb{F}^p(c)$ is the set of the $h$ with $D(h) = 0$ for each derivation $D$ of $\mathbb{F}$ with $D(c) = 0$.
- (P5) of Section 6.13: if $c \notin \mathbb{F}^p$ and $c' \in \mathbb{F}^p(c) \setminus \mathbb{F}^p$, then $\mathbb{F}^p(c') = \mathbb{F}^p(c)$. The proof is short: the minimal polynomial of $c$ over $\mathbb{F}^p$ divides $(Z - c)^p$, so it is $(Z - c)^j$ for some $j \le p$; its coefficient $-jc$ lies in $\mathbb{F}^p$, so $j = p$; and then $[\mathbb{F}^p(c') : \mathbb{F}^p]$ divides $p$ and is not $1$.

A rational coordinate system $\zeta$ is *positive* if all its values are positive. Each rational coordinate system gives a positive one with the same field $k(\zeta)$: invert the elements of negative value, and subtract its residue from $T$ if $\nu(T) = 0$ (Section 6.12).

### The wild condition for m = 1 and m = 2

For $m = 1$ the value group $\Gamma$ has the rational rank 1. Then $s \le 1$, and the field is wild exactly when $s = 0$, that is, when $\Gamma = p\Gamma$. For $m = 2$ the field is wild when $s \le 1$. We describe these conditions on the group, and we give examples.

**Lemma 7.7.1 (the wild condition for $m = 1$).** Let $\Gamma \subseteq \mathbb{R}$ be a group of rational rank 1, and let $\gamma_0 \in \Gamma$ be nonzero. Put $\Gamma_0 = \gamma_0^{-1}\Gamma$, so that $1 \in \Gamma_0 \subseteq \mathbb{Q}$. Then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \le 1$, and $\Gamma = p\Gamma$ if and only if $\mathbb{Z}[1/p] \subseteq \Gamma_0$. In particular, if $\Gamma = p\Gamma$, then $\Gamma$ is not finitely generated.

Status: a claim with a written proof, no check by a second person.

This statement is not in Lean.

The idea. A rank one group is a subgroup of $\mathbb{Q}$ up to scaling. Division by $p$ inside such a group only needs the fractions $1/p^e$, because the part of a denominator that is prime to $p$ can be removed by Bezout.

*Proof.* Multiplication by $\gamma_0^{-1}$ is an isomorphism $\Gamma \to \Gamma_0$, so we may work with $\Gamma_0$. Each element of $\Gamma_0$ is a rational multiple of $1$, so $\Gamma_0 \subseteq \mathbb{Q}$.

The bound. Let $a, b \in \Gamma_0$ be nonzero. Write $a/b = v/u$ with coprime integers $u, v$. Then $ua = vb$. One of $u$ and $v$ is prime to $p$. If $p \nmid u$, then the class of $a$ is $u^{-1}v$ times the class of $b$ in $\Gamma_0/p\Gamma_0$. If $p \nmid v$, the classes are dependent in the same way. So any two classes are linearly dependent over $\mathbb{F}_p$, and the dimension is at most 1.

Let $\Gamma_0 = p\Gamma_0$. Then $1 = p\gamma_1$ with $\gamma_1 \in \Gamma_0$, so $1/p \in \Gamma_0$. By induction, $1/p^e = p \cdot (1/p^{e+1})$ gives $1/p^{e+1} \in \Gamma_0$ for each $e$. So $\mathbb{Z}[1/p] \subseteq \Gamma_0$.

Conversely, let $\mathbb{Z}[1/p] \subseteq \Gamma_0$, and let $\gamma \in \Gamma_0$. Write $\gamma = r/(p^en')$ with $r \in \mathbb{Z}$, $e \ge 0$, $n' \ge 1$ and $p \nmid n'$. Choose integers $\alpha, \beta$ with $\alpha n' + \beta p^{e+1} = 1$. Then
$$\frac{\gamma}{p} = \frac{r(\alpha n' + \beta p^{e+1})}{p^{e+1}n'} = \frac{r\alpha}{p^{e+1}} + \beta\frac{r}{n'}.$$
The first term lies in $\mathbb{Z}[1/p] \subseteq \Gamma_0$. The second term is $\beta p^e\gamma$, which lies in $\Gamma_0$. So $\gamma/p \in \Gamma_0$, and $\gamma \in p\Gamma_0$.

Last, a nonzero finitely generated subgroup of $\mathbb{R}$ is free of some rank $r \ge 1$, because it is torsion free. Then $\Gamma/p\Gamma \cong (\mathbb{Z}/p)^r \ne 0$. $\square$

**Example 7.7.2 (value groups and fields for $m = 1$).** In each case we scale so that $1 \in \Gamma$.

1. Wild groups: $\mathbb{Z}[1/p]$; $\mathbb{Z}[1/(p\ell)]$ for a prime $\ell \ne p$; the group $\mathbb{Z}_{(\ell)}$ of the fractions whose denominator is prime to $\ell$, for a prime $\ell \ne p$, which contains $1/p$; and $\mathbb{Q}$. Each contains $\mathbb{Z}[1/p]$, so $s = 0$ by Lemma 7.7.1.
2. Tame groups: $\mathbb{Z}$; $\mathbb{Z}[1/\ell]$ for $\ell \ne p$; and $\mathbb{Z}_{(p)}$. None of them contains $1/p$, so $s = 1$.
3. Wild fields with each possible $d$. For $m = 1$ and $s = 0$ Lemma 7.2.3 allows $d \in \{0, 1, 2\}$, and each value occurs with $\Gamma_F = \mathbb{Z}[1/p]$. Example 7.2.6 (Example 6.10.22) has $d = 0$: its completion is perfect. Theorem 6.10.20 gives a field with $d = 1$. Theorem 6.10.15, used again in Example 7.4.24, gives a field $F = k(x, t)$ with $d = 2$.

By Theorem 7.1.3, part 1 (Theorem 7.3.12), HR($F$) holds when $d \le 1 = m$, with no hypothesis on (UP$_1$). So for $m = 1$ the step (UP$_1$) only matters for the fields with $d = 2$, such as the field of Theorem 6.10.15.

Status: an example. Parts 1 and 2 follow from Lemma 7.7.1. Part 3 restates the cited results. No check by a second person.

This statement is not in Lean.

For $m = 2$ we give a simple sufficient condition for $s \le 1$. Say that $\gamma \in \Gamma$ has *infinite $p$-height* if $\gamma \in p^e\Gamma$ for each $e \ge 0$.

**Lemma 7.7.3 (a sufficient condition for $s \le 1$ when $m = 2$).** Let $\Gamma \subseteq \mathbb{R}$ be a group of rational rank 2 that has a nonzero element $\gamma$ of infinite $p$-height. Then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \le 1$. So each field of the Setting with $m = 2$ and such a value group is wild.

Status: a claim with a written proof, no check by a second person.

This statement is not in Lean.

The idea. The line through $\gamma$ is a $p$-divisible rank one piece of $\Gamma$, so it contributes nothing to $\Gamma/p\Gamma$, and the quotient has rank one.

*Proof.* Put $\Gamma_1 = \Gamma \cap \mathbb{Q}\gamma$. For each $e$ we have $\gamma = p^e\delta_e$ with $\delta_e \in \Gamma$, and $\delta_e = \gamma/p^e \in \mathbb{Q}\gamma$. So $\gamma^{-1}\Gamma_1$ contains $\mathbb{Z}[1/p]$, and Lemma 7.7.1 gives $\Gamma_1 = p\Gamma_1$. The quotient $\bar\Gamma = \Gamma/\Gamma_1$ is torsion free: if $n\delta \in \Gamma_1$ with $n \ge 1$ and $\delta \in \Gamma$, then $\delta \in \mathbb{Q}\gamma \cap \Gamma = \Gamma_1$. It has rational rank $2 - 1 = 1$. The functor $- \otimes \mathbb{Z}/p$ is right exact, so the sequence $\Gamma_1/p\Gamma_1 \to \Gamma/p\Gamma \to \bar\Gamma/p\bar\Gamma \to 0$ is exact. Its first term is $0$. So $\Gamma/p\Gamma \cong \bar\Gamma/p\bar\Gamma$. A torsion free group of rational rank 1 embeds in $\mathbb{Q}$, so the bound of Lemma 7.7.1 gives dimension at most 1. $\square$

We do not discuss the converse, and we do not need it.

**Example 7.7.4 (value groups and fields for $m = 2$).** Let $\gamma_2 \in \mathbb{R}$ be irrational.

1. $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2$ has $s = 1$, and $\Gamma = \mathbb{Z}[1/p]w_1 \oplus \mathbb{Z}[1/p]w_2$, with $w_1, w_2$ linearly independent over $\mathbb{Q}$, has $s = 0$. The group $\mathbb{Q} \oplus \mathbb{Z}\gamma_2$ has $s = 1$. These are wild. The groups $\mathbb{Z} \oplus \mathbb{Z}\gamma_2$ and $\mathbb{Z}[1/\ell] \oplus \mathbb{Z}[1/\ell]\gamma_2$ with $\ell \ne p$ have $s = 2$, so they are tame.
2. A field with $s = 1$ and $d = 3$: Corollary 6.10.17 with $m = 2$ gives $F = k(x_1, x_2, t)$ with $\nu(x_1) = 1$, $\nu(x_2) = \gamma_2$, $t = \sum_{i \ge 1}a_ix_1^{-1/p^i}$ for a sequence $a$ with hypothesis (G) of Definition 6.10.9, and $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2$.
3. A field with $s = 0$ and $d = 3$: Proposition 6.22.16 with $m = 2$ gives a rational complete field $\mathbb{F}$ of rational rank 2 of the analytic regime, with a rational coordinate system $(T, x_1, x_2)$ and $\Gamma_{\mathbb{F}} = \mathbb{Z}[1/p]w_1 \oplus \mathbb{Z}[1/p]w_2$. By Lemma 7.4.10, part 1 (Lemma 6.11.9), the dense subfield $k(T, x_1, x_2)$ is in the Setting, with completion $\mathbb{F}$ and $d = 3$, and it has the value group of $\mathbb{F}$, so $s = 0$.

Status: an example. Part 1 follows from Lemma 7.7.3 and a direct count. Parts 2 and 3 restate the cited results. No check by a second person.

This statement is not in Lean.

So the open class of Section 6.12, the rational complete fields of the analytic regime with $s < m$, is not empty for $m = 1$ and for $m = 2$. For these fields the problem is real, and the rest of this section solves it.

### Derivations that kill an element

From here to the end of the proof of Theorem 7.7.15 we fix $m = 1$. So $\mathbb{F}$ is a rational complete field of rational rank 1 of the analytic regime, with the valuation $\nu$, the value group $\Gamma$ and $[\mathbb{F} : \mathbb{F}^p] = p^2$. A rational coordinate system is a pair $(T, X)$ of elements that are algebraically independent over $k$, with $\nu(X) \ne 0$ and $k(T, X)$ dense in $\mathbb{F}$. A nonzero real number is linearly independent over $\mathbb{Q}$. So if $(T, X)$ is a positive rational coordinate system, then so is $(X, T)$. We say that such a pair is positive *in either order*. For a local ring $R$ with residue field $k$ and $f \in R$ we write $f(0) \in k$ for the residue of $f$.

Let $(x, y)$ be a rational coordinate system. It is a $p$-basis of $\mathbb{F}$ (Lemma 7.4.10, part 1). So there are derivations $\partial_x, \partial_y$ of $\mathbb{F}$ with $\partial_x(x) = \partial_y(y) = 1$ and $\partial_x(y) = \partial_y(x) = 0$, and each derivation $D$ of $\mathbb{F}$ is $D(x)\partial_x + D(y)\partial_y$ (Section 6.12, before Lemma 6.12.15). We write $h_x = \partial_x(h)$ and $h_y = \partial_y(h)$. A derivation of $\mathbb{F}$ kills $\mathbb{F}^p$, so it kills $k = k^p$ and is $k$-linear.

Here is the main idea of the method. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$. Then $dc \ne 0$ (Lemma 6.12.15, part 1), so $(c_x, c_y) \ne (0, 0)$. The derivation $\alpha\partial_x + \beta\partial_y$ kills $c$ if and only if $\alpha c_x + \beta c_y = 0$. So the set $\mathfrak{D}_c$ of the derivations that kill $c$ is a line over $\mathbb{F}$. By Lemma 6.12.15, part 1, the field $\mathbb{F}^p(c)$ is the kernel of any nonzero $E \in \mathfrak{D}_c$. Now suppose that in some rational coordinate system $(x, y)$ we have $E = (\text{unit})\cdot\partial_x$. Then $E(y) = 0$, so $y \in \mathbb{F}^p(c)$, so $\mathbb{F}^p(y) = \mathbb{F}^p(c)$ by (P5), and $c$ is good because the coordinate $y$ is good. Or suppose that $E = (\text{unit})\cdot(\lambda_1y_1\partial_{y_1} + \lambda_2y_2\partial_{y_2})$ with $\lambda_i \in \mathbb{F}_p^\times$. Then a suitable monomial $y_1^{n_1}y_2^{n_2}$ lies in the kernel, and $c$ is good because monomials are good. So we must put the generator of a line of derivations into one of these two shapes. We do it on the local rings of the blowups along the valuation. The rest of this part makes this precise.

**Lemma 7.7.5 (the quadratic sequence; Lemma 6.13.1).** Let $(\xi, \eta)$ be a positive rational coordinate system of $\mathbb{F}$. Put $(\xi_0, \eta_0) = (\xi, \eta)$. For $n \ge 0$, if $\nu(\xi_n) \le \nu(\eta_n)$, let $\lambda_n \in k$ be the residue of $\eta_n/\xi_n$ and put $(\xi_{n+1}, \eta_{n+1}) = (\xi_n, \eta_n/\xi_n - \lambda_n)$; if $\nu(\xi_n) > \nu(\eta_n)$, put $(\xi_{n+1}, \eta_{n+1}) = (\xi_n/\eta_n, \eta_n)$. Let $R_n$ be the localization of $k[\xi_n, \eta_n]$ at $(\xi_n, \eta_n)$, with maximal ideal $\mathfrak{m}_n$.

1. Each $(\xi_n, \eta_n)$ is a positive rational coordinate system in either order, with $k(\xi_n, \eta_n) = k(\xi, \eta)$. The ring $R_n$ is regular local of dimension 2 with residue field $k$, $\nu \ge 0$ on $R_n$, and $\mathfrak{m}_n$ is the set of the elements of $R_n$ of positive value.
2. $R_n \subseteq R_{n+1}$. Let $z \in \mathfrak{m}_n$ have the least value on $\mathfrak{m}_n$, let $B_z = R_n[\mathfrak{m}_n/z]$, and let $P_z$ be the set of its elements of positive value. Then $P_z$ is a prime ideal and $R_{n+1} = (B_z)_{P_z}$.
3. Let $(x, y)$ be a regular system of parameters of $R_n$ with $\nu(x) \le \nu(y)$, and let $\mu$ be the residue of $y/x$. Then $(x, y/x - \mu)$ is a regular system of parameters of $R_{n+1}$, and $\mathfrak{m}_nR_{n+1} = xR_{n+1}$.
4. Let $A_n = k[[\xi_n, \eta_n]]$ be the image of the embedding of Lemma 6.12.3 for $(\xi_n, \eta_n)$. Then $R_n \subseteq A_n$, and $\mathfrak{m}_nA_n$ is the maximal ideal of $A_n$.

Status: a claim with a written proof. This is Lemma 6.13.1, with the status given there. The proof below is written again for this section, with no check by a second person.

This statement is not in Lean.

The idea. Part 2 says that $R_{n+1}$ is the local ring of the blowup of $R_n$ at the point that $\nu$ picks. The residue field $k$ is what makes the next center a closed point again, so the sequence never stops.

*Proof.* (1) Induction on $n$. Let the claim hold for $n$. In the first case $\nu(\eta_n/\xi_n) \ge 0$, and the residue $\lambda_n$ exists because the residue field is $k$. The element $\eta_n - \lambda_n\xi_n$ is not $0$, since $\xi_n, \eta_n$ are algebraically independent, so $\eta_{n+1} \ne 0$, and $\nu(\eta_{n+1}) > 0$ by the choice of $\lambda_n$. In the second case $\nu(\xi_{n+1}) > 0$. In both cases each of the pairs $(\xi_n, \eta_n)$ and $(\xi_{n+1}, \eta_{n+1})$ is expressed rationally in the other, so the two fields are equal. This field has transcendence degree 2 and is dense in $\mathbb{F}$, so its two generators are algebraically independent, and the pair is a positive rational coordinate system in either order. The ring $R_n$ is the local ring of the affine plane at a $k$-point, so it is regular of dimension 2 with residue field $k$. The values on $k[\xi_n, \eta_n]$ are at least $0$. The elements of positive value form a proper ideal that contains the maximal ideal $(\xi_n, \eta_n)$, so they form exactly this ideal. Hence the elements outside it have value $0$, $\nu \ge 0$ on $R_n$, and $\mathfrak{m}_n$ is the set of the elements of positive value.

(2) Put $w = \xi_n$ in the first case and $w = \eta_n$ in the second. Then $k[\xi_{n+1}, \eta_{n+1}]$ is $k[\xi_n, \eta_n/\xi_n]$ or $k[\xi_n/\eta_n, \eta_n]$, so it contains $k[\xi_n, \eta_n]$. An element of $k[\xi_n, \eta_n]$ of value $0$ lies outside the maximal ideal of $R_{n+1}$ by part 1 for $n + 1$, so it is a unit there. Hence $R_n \subseteq R_{n+1}$. Since $\mathfrak{m}_n = (\xi_n, \eta_n)R_n$ and $\nu \ge 0$ on $R_n$, the least value on $\mathfrak{m}_n$ is $\nu(w)$. For $z$ with $\nu(z) = \nu(w)$, the elements of $B_z$ have values at least $0$, so $P_z$ is a prime ideal. The $R_n$-module $\mathfrak{m}_n/w$ is generated by $\xi_n/w$ and $\eta_n/w$; one of them is $1$, and the other is $\eta_{n+1} + \lambda_n$ or $\xi_{n+1}$. So $B_w = R_n[\xi_{n+1}, \eta_{n+1}] \subseteq R_{n+1}$. The elements of $B_w \setminus P_w$ have value $0$, so they are units of $R_{n+1}$, and $(B_w)_{P_w} \subseteq R_{n+1}$. Conversely, $R_{n+1}$ consists of quotients of elements of $k[\xi_{n+1}, \eta_{n+1}] \subseteq B_w$ by elements of value $0$, so $R_{n+1} \subseteq (B_w)_{P_w}$. For a general $z$, the elements $z/w \in B_w$ and $w/z \in B_z$ have value $0$. From $f/z = (f/w)(w/z)$ and $w/z = (z/w)^{-1}$ we get $B_z \subseteq (B_w)_{P_w}$, hence $(B_z)_{P_z} \subseteq (B_w)_{P_w}$, and the same argument with $z$ and $w$ exchanged gives equality.

(3) By part 2 with $z = x$, $R_{n+1} = (B_x)_P$ with $B_x = R_n[y/x]$. Put $y_1 = y/x - \mu$, of positive value, and $J = (x, y_1)B_x$. Each element of $B_x$ is a polynomial in $y_1 + \mu$ over $R_n = k + \mathfrak{m}_n$, and $\mathfrak{m}_n = (x, x(y_1 + \mu)) \subseteq J$. So $B_x = k + J$, and $J$ is a maximal ideal. Since $J \subseteq P \ne B_x$, we get $J = P$. So the maximal ideal of $R_{n+1}$ is $(x, y_1)$, and since $R_{n+1}$ is regular of dimension 2 these two elements form a regular system of parameters. Finally $\mathfrak{m}_nR_{n+1} = (x, x(y_1 + \mu))R_{n+1} = xR_{n+1}$.

(4) The embedding $\varepsilon$ of Lemma 6.12.3 sends a polynomial $h$ to $h(\xi_n, \eta_n)$. An element of $k[\xi_n, \eta_n]$ outside $(\xi_n, \eta_n)$ is $h(\xi_n, \eta_n)$ with $h(0, 0) \ne 0$, which is a unit of $A_n$. So $R_n \subseteq A_n$, and the maximal ideal of $A_n$ is $\varepsilon((Y_0, Y_1)) = (\xi_n, \eta_n)A_n$. $\square$

**Lemma 7.7.6 (the generator of the line; Lemma 6.13.2).** Let $R$ be a ring $R_n$ of Lemma 7.7.5, or $R = k[[\xi, \eta]]$ for a positive rational coordinate system $(\xi, \eta)$. Let $\mathfrak{m}$ be its maximal ideal, let $\mathcal{D}(R)$ be the set of the derivations $D$ of $\mathbb{F}$ with $D(R) \subseteq R$, and let $c \in R \setminus \mathbb{F}^p$.

1. $R$ is factorial. Each regular system of parameters $(x, y)$ of $R$ is a positive rational coordinate system in either order, and $\mathcal{D}(R) = \{\alpha\partial_x + \beta\partial_y : \alpha, \beta \in R\}$.

Fix a regular system of parameters $(x, y)$. Then $c_x, c_y \in R$, not both $0$. Let $g$ be a greatest common divisor of $c_x$ and $c_y$ in $R$, and put $a = c_y/g$, $b = -c_x/g$ and $E = a\partial_x + b\partial_y$. We call $E$ the *generator* of $c$ on $R$.

2. $E(c) = 0$, and $a, b$ have no common prime factor. The derivations $D \in \mathcal{D}(R)$ with $D(c) = 0$ are the multiples $rE$ with $r \in R$. If also $D(x), D(y)$ have no common prime factor, then $r$ is a unit. So $E$ depends only on $c$ and $R$, up to a unit.
3. The kernel of $E$ on $\mathbb{F}$ is $\mathbb{F}^p(c)$.
4. $E^p = \kappa E$ with $\kappa \in R$.
5. $E(\kappa) = 0$.
6. If $a, b \in \mathfrak{m}$, then $E(\mathfrak{m}^j) \subseteq \mathfrak{m}^j$ for each $j \ge 1$, and $E$ induces a $k$-linear map $L$ of $\mathfrak{m}/\mathfrak{m}^2$. The generator is in *case (R)* if $a$ or $b$ is a unit, and in *case (N)* if $a, b \in \mathfrak{m}$ and $L$ is not nilpotent. The cases depend only on $c$ and $R$.
7. If $a, b \in \mathfrak{m}$, then $L^p = \kappa(0)L$. In case (N), $\kappa$ is a unit and $L$ is diagonalizable over $k$.
8. For $R = R_n$, the generator on $R_n$ is also a generator of $c$ on $A_n$, and it is in case (R), in case (N) or in neither case, on both rings alike.

Status: a claim with a written proof. This is Lemma 6.13.2, with the status given there, including the repaired step on the field of fractions in part 4. The proof below is written again for this section, with no check by a second person.

Lean: only parts over the field $\mathbb{F}$ with $[\mathbb{F} : \mathbb{F}^p] = p^2$, in the module `T3StepRankOneDerivation` (tamnd/singularity-lean#747). Part 2 over the field is `Singularity.T3StepRankOne.exists_eq_mul_of_apply_eq_zero`: the derivations that kill $c$ form a line. Part 3 is `apply_eq_zero_iff_mem`. The first step of part 4, that $D^p$ is a derivation, is `derivation_pow_char_apply_mul` and `powChar`. Part 5 is `apply_eq_zero_of_pow_eq_mul`, and parts 4 and 5 over the field are `exists_pow_eq_mul`. No named hypothesis. Part 1, the claims on the ring $R$ in parts 2 and 4, and parts 6 to 8 are not in Lean.

The idea. In a factorial ring a line of derivations has a generator with coprime coefficients, and it is unique up to a unit. Case (R) means that the generator does not vanish at the closed point. Case (N) means that it vanishes there, but its linear part is not nilpotent. Since $E^p$ is again in the line, $L^p$ is a multiple of $L$, and this forces $L$ to be semisimple.

*Proof.* (1) $R_n$ is a localization of a polynomial ring, and $k[[\xi, \eta]] \cong k[[Y_0, Y_1]]$ is a regular local ring, so both are factorial [Mat, Theorem 20.3]. Let $R = k[[\xi, \eta]]$ and let $(x, y)$ be a regular system of parameters. Its values are positive and so linearly independent over $\mathbb{Q}$, and Proposition 6.12.4 shows that $(x, y)$, and also $(y, x)$, is a positive rational coordinate system with $k[[x, y]] = R$. For $R = R_n$, a regular system of parameters of $R_n$ generates the maximal ideal of $A_n$ by Lemma 7.7.5, part 4, so the same holds.

If $D \in \mathcal{D}(R)$, then $D(x), D(y) \in R$. For the converse we show $\partial_x, \partial_y \in \mathcal{D}(R)$. For $R = k[[x, y]]$: group the monomials of a power series by their exponents modulo $p$ and take $p$-th roots of the coefficients in the perfect field $k$. This writes each $f \in R$ as $\sum_{0 \le i, j < p}f_{ij}^px^iy^j$ with $f_{ij} \in R$, and then $\partial_x(f) = \sum if_{ij}^px^{i-1}y^j \in R$. For $R = R_n$, the derivations $\partial = \partial_{\xi_n}$ and $\partial' = \partial_{\eta_n}$ map $k[\xi_n, \eta_n]$ into itself, and so map $R_n$ into itself by the quotient rule. Write $x \equiv c_{11}\xi_n + c_{12}\eta_n$ and $y \equiv c_{21}\xi_n + c_{22}\eta_n$ modulo $\mathfrak{m}_n^2$. The matrix $(c_{ij})$ is invertible because $(x, y)$ is a regular system of parameters. A derivation in $\mathcal{D}(R_n)$ maps $\mathfrak{m}_n^2$ into $\mathfrak{m}_n$, so the matrix $J$ with rows $(\partial x, \partial' x)$ and $(\partial y, \partial' y)$ is congruent to $(c_{ij})$ modulo $\mathfrak{m}_n$, and $J$ is invertible over $R_n$. Writing $\partial_x = \partial_x(\xi_n)\partial + \partial_x(\eta_n)\partial'$ and applying it to $x$ and $y$ gives $J\,(\partial_x(\xi_n), \partial_x(\eta_n))^{\mathsf{T}} = (1, 0)^{\mathsf{T}}$. So the coefficients of $\partial_x$ lie in $R_n$, and the same holds for $\partial_y$. Hence $c_x, c_y \in R$, and they are not both $0$ by the remark before the lemma.

(2) $E(c) = (c_yc_x - c_xc_y)/g = 0$. A common prime factor $\pi$ of $a$ and $b$ would make $g\pi$ a common divisor of $c_x, c_y$. Let $D = \alpha\partial_x + \beta\partial_y \in \mathcal{D}(R)$ with $D(c) = 0$. Then $\alpha c_x + \beta c_y = 0$, so $\beta a = \alpha b$. If $a = 0$, then every prime divides $a$, so $b$ has no prime factor and is a unit, $\alpha = 0$, and $D = (\beta/b)E$. If $a \ne 0$, then $a \mid \alpha b$ and $a$ is coprime to $b$, so $\alpha = ra$ with $r \in R$, and then $\beta = rb$. If $\alpha, \beta$ have no common prime factor, then $r$ divides both and is a unit. For another regular system of parameters the new generator $E'$ lies in $\mathcal{D}(R)$ and kills $c$, so $E' = rE$ and $E = r'E'$, hence $rr' = 1$.

(3) $E \ne 0$ lies in the line $\mathfrak{D}_c$, so the kernel of $E$ is the common kernel of $\mathfrak{D}_c$, which is $\mathbb{F}^p(c)$ by Lemma 6.12.15, part 1.

(4) By the rule of Leibniz, $E^p(fh) = \sum_i\binom{p}{i}E^i(f)E^{p-i}(h) = E^p(f)h + fE^p(h)$. So $E^p$ is a derivation that kills $c$, and $E^p = \kappa E$ with $\kappa \in \mathbb{F}$. If $a \ne 0$, then $\kappa = E^p(x)/a$; if $a = 0$, then $\kappa = E^p(y)/b$. In both cases $\kappa$ lies in the fraction field of $R$. Write $\kappa = u/v$ with $u, v \in R$ without common prime factor. From $va\kappa = vE^p(x)$ and $vb\kappa = vE^p(y)$ we get $ua = vE^p(x)$ and $ub = vE^p(y)$, so $v$ divides $ua$ and $ub$, hence $a$ and $b$. Thus $v$ is a unit and $\kappa \in R$.

(5) For each $h$, $E^{p+1}(h) = E(\kappa E(h)) = E(\kappa)E(h) + \kappa E^2(h)$, and also $E^{p+1}(h) = E^p(E(h)) = \kappa E^2(h)$. So $E(\kappa)E(h) = 0$ for each $h$, and $E(\kappa) = 0$ since $E \ne 0$.

(6) For $f \in R$, $E(f) = af_x + bf_y \in \mathfrak{m}$ when $a, b \in \mathfrak{m}$, and by the rule of Leibniz $E$ maps a product of $j$ elements of $\mathfrak{m}$ into $\mathfrak{m}^j$. Another generator is $wE$ with $w$ a unit. Its coefficients are units exactly when those of $E$ are, and it induces $w(0)L$ with $w(0) \ne 0$, because $(w - w(0))E(\mathfrak{m}) \subseteq \mathfrak{m}^2$. So the cases do not depend on choices.

(7) $E^p$ induces $L^p$, and $\kappa E$ induces $\kappa(0)L$, as in part 6. So $L^p = \kappa(0)L$. In case (N) $L$ is not nilpotent, so $\kappa(0) \ne 0$. Then $L$ is killed by $Z^p - \kappa(0)Z$, whose derivative is the nonzero constant $-\kappa(0)$, so this polynomial has $p$ distinct roots in $k$, and $L$ is diagonalizable.

(8) A regular system of parameters $(x, y)$ of $R_n$ is one of $A_n$, by part 1, and the derivations $\partial_x, \partial_y$ of $\mathbb{F}$ do not depend on the ring. So $E \in \mathcal{D}(A_n)$ and $E(c) = 0$, and by part 2 for $A_n$ it is enough that $a, b$ have no common prime factor in $A_n$. If $a$ or $b$ is a unit of $R_n$, it is a unit of $A_n$. Otherwise let $I = (a, b)R_n$. A prime ideal $P \supseteq I$ of height 1 would be principal, generated by a prime element dividing $a$ and $b$, which is impossible. So the only prime ideal containing $I$ is $\mathfrak{m}_n$, and $\mathfrak{m}_n^N \subseteq I$ for some $N$. A prime $\pi$ of $A_n$ dividing $a$ and $b$ would divide $x^N$ and $y^N$, hence $x$ and $y$, and then the maximal ideal of $A_n$ would be principal, which is false in dimension 2. For the cases: the elements of positive value are the non-units in both rings, and $\mathfrak{m}_n/\mathfrak{m}_n^2 \to \mathfrak{m}_{A_n}/\mathfrak{m}_{A_n}^2$ maps the basis $(\bar x, \bar y)$ to a basis and commutes with the maps induced by $E$. $\square$

The two cases do not cover everything. For $p \ge 5$ and $c = \eta^2 + \xi^3$, the generator on $R_0$ is $2\eta\partial_\xi - 3\xi^2\partial_\eta$, and its linear part is nilpotent (Example 7.7.26).

### The two normal forms

**Theorem 7.7.7 (the two normal forms; Theorem 6.13.3).** Let $R$, $c$, $E$ and $\kappa$ be as in Lemma 7.7.6.

1. Case (R). There is a regular system of parameters $(x, y)$ of $R$ with $E(x)$ a unit and $E = E(x)\partial_x$. For each such system, $\mathbb{F}^p(c) = \mathbb{F}^p(y)$ and $c \in \mathcal{G}(\mathbb{F})$.
2. Case (N), for $R = k[[\xi, \eta]]$. There are a unit $\gamma$ of $R$ with $\gamma^{p-1} = \kappa^{-1}$ and $E(\gamma) = 0$, a regular system of parameters $(y_1, y_2)$ of $R$, and $\lambda_1, \lambda_2 \in \mathbb{F}_p^\times$ with $\gamma E = \lambda_1y_1\partial_{y_1} + \lambda_2y_2\partial_{y_2}$. Let $n_1, n_2 \in \{1, \dots, p - 1\}$ with $n_1 \equiv \lambda_2$ and $n_2 \equiv -\lambda_1$ modulo $p$, and put $M = y_1^{n_1}y_2^{n_2}$. Then $\mathbb{F}^p(c) = \mathbb{F}^p(M)$ and $c \in \mathcal{G}(\mathbb{F})$.
3. Case (N), for $R = R_n$. The eigenvalues of $L$ are not $0$, and $c \in \mathcal{G}(\mathbb{F})$.

Status: a claim with a written proof. This is Theorem 6.13.3, with the status given there. The proof below is written again for this section, with no check by a second person.

Lean: only the algebra of the two normal forms, over the field $\mathbb{F}$ with $[\mathbb{F} : \mathbb{F}^p] = p^2$. The last claim of part 1 is `Singularity.T3StepRankOne.isGoodElement_of_derivation_coordinate` (tamnd/singularity-lean#747). The other steps are in the module `T3StepRankOneNormalForm` (tamnd/singularity-lean#750), in the same namespace. For part 1, `exists_apply_eq_zero_of_isUnit` constructs $y$, and `inv_smul_pow_eq_zero` and `exists_mem_pthPowerAdjoin_of_isUnit` give $E'^p = 0$ and $\mathbb{F}^p(y) = \mathbb{F}^p(c)$. For part 2, `apply_eq_zero_of_pow_mul_eq_one` gives $E(\gamma) = 0$, `smul_pow_eq_self` gives $(\gamma E)^p = \gamma E$, `apply_pow_mul_pow_eq_zero` gives $\gamma E(M) = 0$, `gradingProj_sub_mem` gives the classes of $y_1, y_2$ in $\mathfrak{m}/\mathfrak{m}^2$, and `isGoodElement_iff_monomial` gives that $c$ is good if and only if $M$ is good. No named hypothesis. The regular systems of parameters, the unit $\gamma$ and part 3 are not in Lean.

The idea. In case (R) we normalize $E$ so that it sends $x$ to $1$. Then $E^p = 0$, and a truncated Taylor formula produces a second coordinate $y$ that $E$ kills. In case (N) we rescale $E$ by a unit $\gamma$ that $E$ kills, so that $(\gamma E)^p = \gamma E$. An operator with this identity splits into eigenspaces with eigenvalues in $\mathbb{F}_p$, and explicit projectors produce eigencoordinates.

*Proof.* (1) Start with any regular system of parameters $(x, y_0)$. In case (R), $E(x)$ or $E(y_0)$ is a unit; rename if needed so that $E(x)$ is a unit. Put $E' = E(x)^{-1}E \in \mathcal{D}(R)$. Then $E'(x) = 1$ and $E'(c) = 0$. As in Lemma 7.7.6, part 4, $E'^p = \kappa'E'$, and $\kappa' = E'^p(x) = E'^{p-1}(1) = 0$. So $E'^p = 0$. Put
$$y = \sum_{j=0}^{p-1}\frac{(-x)^j}{j!}E'^j(y_0) \in R.$$
Since $E'((-x)^j/j!) = -(-x)^{j-1}/(j-1)!$ for $j \ge 1$, the sum for $E'(y)$ telescopes, and $E'(y) = ((-x)^{p-1}/(p-1)!)E'^p(y_0) = 0$. The terms with $j \ge 2$ lie in $\mathfrak{m}^2$, so $y \equiv y_0 - E'(y_0)(0)\,x$ modulo $\mathfrak{m}^2$, and $(x, y)$ is a regular system of parameters, hence a positive rational coordinate system in either order (Lemma 7.7.6, part 1). In its $p$-basis, $E' = E'(x)\partial_x + E'(y)\partial_y = \partial_x$, so $E = E(x)\partial_x$.

Now take any $(x, y)$ as in the statement. Then $E(y) = 0$, so $y \in \mathbb{F}^p(c)$ by Lemma 7.7.6, part 3. As an element of a $p$-basis, $y \notin \mathbb{F}^p$, so $\mathbb{F}^p(y) = \mathbb{F}^p(c)$ by (P5). The coordinate $y$ of the rational coordinate system $(y, x)$ is good (Proposition 7.4.28, part 4), so $c$ is good (Proposition 7.4.28, part 3).

(2) By Lemma 7.7.6, part 7, $\kappa$ is a unit. Write $\kappa^{-1} = \lambda(1 + w)$ with $\lambda = \kappa^{-1}(0) \in k^\times$ and $w \in \mathfrak{m}$. For $N \ge 0$ put $z_N = \prod_{j<N}(1 + w^{p^j})^{-1}$. Since $(1 + w^{p^j})^p = 1 + w^{p^{j+1}}$, we have $(1 + w^{p^j})^{-(p-1)} = (1 + w^{p^j})/(1 + w^{p^{j+1}})$, and the product telescopes to $z_N^{p-1} = (1 + w)/(1 + w^{p^N})$. Also $z_{N+1} - z_N \in \mathfrak{m}^{p^N}$. The ring $R \cong k[[Y_0, Y_1]]$ is $\mathfrak{m}$-adically complete, so $z = \lim z_N$ exists, and $z^{p-1} = 1 + w$. Choose $z_0 \in k$ with $z_0^{p-1} = \lambda$ and put $\gamma = z_0z$, a unit with $\gamma^{p-1} = \kappa^{-1}$. Applying $E$ to $\gamma^{p-1}\kappa = 1$ and using $E(\kappa) = 0$ gives $-\gamma^{p-2}\kappa E(\gamma) = 0$, so $E(\gamma) = 0$.

Put $E_1 = \gamma E$. Since $E(\gamma) = 0$, $E_1^p = \gamma^pE^p = \gamma^p\kappa E = E_1$. The coefficients $\gamma a, \gamma b$ lie in $\mathfrak{m}$ and are coprime, so $E_1$ is a generator in case (N), and its linear map $L_1 = \gamma(0)L$ satisfies $L_1^p = L_1$. The polynomial $Z^p - Z = \prod_{i \in \mathbb{F}_p}(Z - i)$ has distinct roots, so there are $f_1, f_2 \in \mathfrak{m}$ whose classes form a basis of $\mathfrak{m}/\mathfrak{m}^2$ with $L_1\bar f_r = \lambda_r\bar f_r$ and $\lambda_r \in \mathbb{F}_p$.

For $i \in \mathbb{F}_p$ let $P_i(Z) = 1 - (Z - i)^{p-1}$. Since $(Z - i)^p = Z^p - i$ in $\mathbb{F}_p[Z]$, we have $(Z - i)P_i(Z) = (Z - i) - (Z - i)^p = -(Z^p - Z)$ and $P_i(i) = 1$. Put $y_r = P_{\lambda_r}(E_1)(f_r) \in \mathfrak{m}$. Then $(E_1 - \lambda_r)(y_r) = -(E_1^p - E_1)(f_r) = 0$, and the class of $y_r$ is $P_{\lambda_r}(L_1)\bar f_r = \bar f_r$. So $(y_1, y_2)$ is a regular system of parameters, a positive rational coordinate system in either order, and $E_1 = \lambda_1y_1\partial_{y_1} + \lambda_2y_2\partial_{y_2}$ in its $p$-basis. By Lemma 7.7.6, part 2, the coefficients $\lambda_1y_1, \lambda_2y_2$ are coprime. If $\lambda_1 = 0$, then $y_2$ would divide both, so $\lambda_1 \ne 0$, and in the same way $\lambda_2 \ne 0$. The eigenvalues of $L$ are $\lambda_r/\gamma(0) \ne 0$.

Now $E_1(M) = (n_1\lambda_1 + n_2\lambda_2)M = (\lambda_2\lambda_1 - \lambda_1\lambda_2)M = 0$, so $M \in \mathbb{F}^p(c)$. The exponent $(n_1, n_2)$ is not in $p\mathbb{Z}^2$, so $M$ is good by Lemma 6.12.6, and in particular $M \notin \mathbb{F}^p$. So $\mathbb{F}^p(M) = \mathbb{F}^p(c)$ by (P5), and $c$ is good by Proposition 7.4.28, part 3.

(3) By Lemma 7.7.6, part 8, the generator on $R_n$ is a generator on $A_n$, in case (N) there, with the same linear map up to the natural isomorphism. Since $c \in R_n \subseteq A_n$ and $(\xi_n, \eta_n)$ is a positive rational coordinate system, part 2 for $A_n$ gives the claims. $\square$

For $p = 2$ the formulas are short: in part 1, $y = y_0 - xE'(y_0)$; in part 2, $\gamma = \kappa^{-1}$, $\lambda_1 = \lambda_2 = 1$, $P_1(Z) = Z$, $y_r = E_1(f_r)$ and $M = y_1y_2$.

This theorem uses only parts 3 and 4 of Proposition 7.4.28, Lemma 6.12.6, and Lemmas 6.12.3 and 6.12.15 with what they use. None of these uses Proposition 3.50.7 or Theorem 3.47.2.

### The normal form of Giraud

Theorem 7.7.7 decides $c$ as soon as its generator is in case (R) or in case (N) on one ring $R_n$. Neither case need hold on $R_0$. We need an outside input that says that the cases are reached after finitely many blowups. This input is the normal form theorem of Giraud [Gir83] for a function on a regular surface. We quote it in French, and we give an English version. We use Giraud's condition $(\ast\ast)$ of [Gir83, Définition 1.2] only through the two statements below, so we do not need its definition.

Giraud works with a regular scheme $X$ of characteristic $p$ such that the module $\Omega_X$ of differentials over $\mathbb{F}_p$ is locally free of finite rank. He calls a sequence $(x_1, \dots, x_r)$ of functions "différentiellement libre" if the submodule $\sum\mathcal{O}_Xdx_i$ is locally a direct factor of $\Omega_X$ [Gir83, 1.1]. In the quotations, $\xi$ is a point of $X$, as in Giraud's text.

**Theorem 7.7.8 (Giraud, [Gir83, Théorème 2.4, p. 117]; Theorem 6.13.4).** "Soit $X$ un schéma régulier de caractéristique $p > 0$ et de dimension $2$ tel que $\Omega_X$ soit de rang fini et soit $f \in \mathcal{O}_X(X)$ qui n'est pas une puissance $p$-ième. Il existe un morphisme $u \colon X' \to X$, obtenu par une suite d'éclatements de points fermés, tel que $f \circ u$ satisfasse $(\ast\ast)$ en tout point de $X'$."

In English: let $X$ be a regular scheme of characteristic $p > 0$ and of dimension 2 with $\Omega_X$ of finite rank, and let $f$ be a global function on $X$ that is not a $p$-th power. Then a finite sequence of blowups of closed points gives $u \colon X' \to X$ such that $f \circ u$ satisfies $(\ast\ast)$ at every point of $X'$.

Status: quoted from [Gir83]. We did not check its proof. Section 3.37 states it as Theorem 3.37.14. Counterexample 3.37.17 shows that two formulas in the proof of [Gir83, Lemma 2.3] are false. Lemma 3.37.18 gives a corrected proof of that step, and Proposition 3.37.19 deduces the theorem, with the status that Section 3.37 gives.

This statement is not in Lean.

**Proposition 7.7.9 (Giraud, [Gir83, Proposition 1.5, p. 112]; Proposition 6.13.5).** "Soit $f \in \mathcal{O}_X(X)$ et soit $\xi \in X$. Les conditions suivantes sont équivalentes : (i) il existe un voisinage ouvert $X'$ de $\xi$ tel que la restriction de $f$ à $X'$ satisfasse $(\ast\ast)$ ; (ii) il existe un voisinage ouvert affine $X' = \operatorname{Spec}(R)$ du point $\xi$, des éléments $g, x_1, \dots, x_r, u$ de $R$ et des entiers naturels $a(1), \dots, a(r)$ tels que, dans $R$, on ait $f = g^p + x^au$ avec les conditions supplémentaires suivantes : (a) $x_1, \dots, x_r$ est une partie d'un système régulier de paramètres au point $\xi$ ; (b) $a(i) \ge 2$ pour $1 \le i \le r$ ; (c) au moins une des deux conditions suivantes est satisfaite : (c-1) $a \not\equiv 0 \bmod p$ et $u$ est une unité ; (c-2) $x_1, \dots, x_r, u$ sont différentiellement libres."

In English: for a global function $f$ and a point $\xi$, these are equivalent. (i) $f$ satisfies $(\ast\ast)$ on some open neighbourhood of $\xi$. (ii) On some affine open neighbourhood $\operatorname{Spec}(R)$ of $\xi$ we can write $f = g^p + x_1^{a(1)}\cdots x_r^{a(r)}u$ with $g, x_i, u \in R$ and natural numbers $a(i)$, such that (a) the $x_i$ are part of a regular system of parameters at $\xi$, (b) each $a(i)$ is at least 2, and (c) either (c-1) $a \not\equiv 0$ modulo $p$ and $u$ is a unit, or (c-2) $x_1, \dots, x_r, u$ are differentially free.

Status: quoted from [Gir83]. We did not check its proof. Section 3.37 states it as Proposition 3.37.15.

This statement is not in Lean.

**Remark 7.7.10 (how we read Giraud).** We use Theorem 7.7.8 and Proposition 7.7.9 with the readings (G1) to (G4) of Section 6.13. We say them again, and we explain why the last two are forced on us.

- (G1) "Une suite d'éclatements de points fermés" is a chain $X_N \to \dots \to X_0 = X$ in which each map blows up a finite set of closed points with the reduced structure.
- (G2) "Satisfasse $(\ast\ast)$ en tout point" means condition (i) of Proposition 7.7.9 at each point.
- (G3) For $r \ge 1$, "$a \not\equiv 0 \bmod p$" means that $p$ does not divide some $a(i)$. For $r = 0$ the empty vector counts as $\equiv 0$, so (c-1) cannot hold when $r = 0$.
- (G4) At a closed point with residue field $k$ and maximal ideal $\mathfrak{m}$, (c-2) means that the classes of $x_1, \dots, x_r$ and $u - u(0)$ in $\mathfrak{m}/\mathfrak{m}^2$ are linearly independent over $k$.

The other readings of (G3) and (G4) do not give what we need. Suppose that for $r = 0$ the empty vector counted as $\not\equiv 0$. Then (ii) would hold at each point where $f$ is a unit, with $g = 0$ and $u = f$. For $p \ge 5$, the function $f = 1 + \eta^2 + \xi^3$ is a unit at the origin, and its generator $2\eta\partial_\xi - 3\xi^2\partial_\eta$ is in neither case. Suppose next that (c-2) were read as the literal sentence of [Gir83, 1.1]. For $r = 2$ the forms $dx_1, dx_2$ already generate $\Omega_X$ near $\xi$, so with $du$ added the module is all of $\Omega_X$, a direct factor, for every $u$. Then for $p \ge 5$ the function $f = \xi^p\eta^p(1 + \eta^2 + \xi^3)$ would satisfy (ii) at the origin with $a = (p, p)$. Since $\xi^p\eta^p \in \mathbb{F}^p$, its generator equals the generator of $1 + \eta^2 + \xi^3$, which is in neither case. So under either other reading Lemma 7.7.11 below is false. The word "libre" points to (G4), and Proposition 3.37.15 states (c-2) in the form (G4). We did not compare (G4) with Giraud's definition line by line, and the route to (UP$_1$) depends on it.

Status: a remark. The readings are those of Section 6.13. The two examples that force (G3) and (G4) are new here, a claim with a written proof, no check by a second person.

This statement is not in Lean.

### The cases on the blowups

We now show three things. A point in Giraud's normal form is a point of case (R) or of case (N). The two cases persist under the blowup at the center of $\nu$. The rings $R_n$ occur as local rings on every chain of point blowups. Together with Giraud's theorem this gives Theorem 7.7.14.

**Lemma 7.7.11 (Giraud's form gives a case; Lemma 6.13.6).** Let $c \in R_n \setminus \mathbb{F}^p$, with maximal ideal $\mathfrak{m}_n$. Assume $c = g^p + x_1^{e_1}\cdots x_r^{e_r}u$ with $g, x_i, u \in R_n$, where (a) $x_1, \dots, x_r$ is part of a regular system of parameters of $R_n$, (b) each $e_i \ge 2$, and (c) either (c-1) $p \nmid e_i$ for some $i$ and $u$ is a unit, or (c-2) the classes of $x_1, \dots, x_r, u - u(0)$ in $\mathfrak{m}_n/\mathfrak{m}_n^2$ are linearly independent. Then the generator of $c$ on $R_n$ is in case (R) or in case (N).

Status: a claim with a written proof. This is Lemma 6.13.6, with the status given there. The step on regular systems for $r \le 1$ is added here (Remark 7.7.29). The proof below is written again for this section, with no check by a second person.

This statement is not in Lean.

The idea. A derivation kills $g^p$, so the generator of $c$ is the generator of the monomial part $t = x^eu$. For a monomial times a unit, or a monomial times a new coordinate, we can write the generator down. It has a unit coefficient, or it has the shape $\alpha x\partial_x + \beta y\partial_y$ plus higher terms with $(\alpha, \beta) \ne (0, 0)$.

*Proof.* Put $t = x_1^{e_1}\cdots x_r^{e_r}u$. Each derivation of $\mathbb{F}$ kills $g^p$, so $c_x = t_x$ and $c_y = t_y$ for each regular system of parameters $(x, y)$. Hence $c$ and $t$ have the same generator. Since $\dim\mathfrak{m}_n/\mathfrak{m}_n^2 = 2$, (a) gives $r \le 2$. Put $u_0 = u(0)$. We use one fact from commutative algebra. In a regular local ring of dimension 2, two elements whose classes form a basis of $\mathfrak{m}/\mathfrak{m}^2$ generate $\mathfrak{m}$ by Nakayama's lemma, so they form a regular system of parameters. In particular an element whose class is not $0$ is part of a regular system of parameters.

$r = 0$. Here $t = u$. By (G3) the condition (c-1) fails, so (c-2) holds, and the class of $y = u - u_0$ is not $0$. By the fact above there is $x$ such that $(x, y)$ is a regular system of parameters. Then $t_x = 0$ and $t_y = 1$, so $g = 1$ and $E = \partial_x$, with the unit coefficient $1$. Case (R).

$r = 1$. Write $x = x_1$ and $e = e_1$.

Under (c-1), $p \nmid e$ and $u$ is a unit. Complete $x$ to a regular system of parameters $(x, y)$. Then $t_x = x^{e-1}(eu + xu_x)$ and $t_y = x^eu_y$. The factor $eu + xu_x$ is a unit since $e \ne 0$ in $k$. So $x^{e-1}$ is a greatest common divisor, and $E = xu_y\partial_x - (eu + xu_x)\partial_y$. The coefficient of $\partial_y$ is a unit. Case (R).

Under (c-2), the classes of $x$ and $y = u - u_0$ are a basis of $\mathfrak{m}_n/\mathfrak{m}_n^2$, so $(x, y)$ is a regular system of parameters by the fact above. Now $t = x^e(y + u_0)$, $t_x = ex^{e-1}(y + u_0)$ and $t_y = x^e$. If $p \mid e$, then $t_x = 0$, $E = \partial_x$, and we are in case (R). Let $p \nmid e$. Then $x^{e-1}$ is a greatest common divisor, since $x$ is prime and does not divide $y + u_0$, and $E = x\partial_x - e(y + u_0)\partial_y$. If $u_0 \ne 0$, the second coefficient is a unit, and we are in case (R). If $u_0 = 0$, then $E = x\partial_x - ey\partial_y$, its coefficients lie in $\mathfrak{m}_n$, and $L = \operatorname{diag}(1, -e)$ in the basis $(\bar x, \bar y)$. This is not nilpotent. Case (N).

$r = 2$. Write $x = x_1$ and $y = x_2$. They form a regular system of parameters, so three independent classes cannot exist in $\mathfrak{m}_n/\mathfrak{m}_n^2$, and (c-2) fails under (G4). So (c-1) holds: $u$ is a unit, and $p$ does not divide both $e_1$ and $e_2$. Put $U_1 = e_1u + xu_x$ and $U_2 = e_2u + yu_y$. Then $t_x = x^{e_1-1}y^{e_2}U_1$ and $t_y = x^{e_1}y^{e_2-1}U_2$.

If $p \nmid e_1e_2$, then $U_1, U_2$ are units, $x^{e_1-1}y^{e_2-1}$ is a greatest common divisor, and $E = xU_2\partial_x - yU_1\partial_y$. Its coefficients lie in $\mathfrak{m}_n$, and $L = u_0\operatorname{diag}(e_2, -e_1)$ with $u_0 \ne 0$. Case (N).

If $p \mid e_1$, then $p \nmid e_2$, $U_1 = xu_x$, and $U_2$ is a unit. So $t_x = x^{e_1}y^{e_2}u_x$ and $t_y = x^{e_1}y^{e_2-1}U_2$. A greatest common divisor is $x^{e_1}y^{e_2-1}$, and $E = U_2\partial_x - yu_x\partial_y$. Case (R). The case $p \mid e_2$ is symmetric. $\square$

**Lemma 7.7.12 (the cases persist; Lemma 6.13.7).** Let $c \in R_n \setminus \mathbb{F}^p$. If the generator of $c$ on $R_n$ is in case (R) or in case (N), then so is the generator of $c$ on $R_{n+1}$. Case (R) on $R_n$ leads to case (N) on $R_{n+1}$ only when the new point is the origin of chart 1 (defined in the proof), and then $L = \operatorname{diag}(1, -1)$.

Status: a claim with a written proof. This is Lemma 6.13.7, with the status given there. The proof below is written again for this section, with no check by a second person.

This statement is not in Lean.

The idea. We transport a good representative of the line $\mathfrak{D}_c$ to the new chart with the chain rule, and we read off the new coefficients. Case (R) normalizes to $\partial_x$, which becomes $x\partial_x - (y_1 + \mu)\partial_{y_1}$ or $\partial_{x_1}$ up to a unit. Case (N) normalizes to a derivation with diagonal linear part. On the blowup the diagonal $(\lambda_1, \lambda_2)$ becomes triangular with the diagonal $(\lambda_1, \lambda_2 - \lambda_1)$, which is again not nilpotent.

*Proof.* We have $c \in R_n \subseteq R_{n+1}$ (Lemma 7.7.5, part 2), and the line $\mathfrak{D}_c$ does not depend on the ring. So by Lemma 7.7.6, part 2, it is enough to find $D \in \mathfrak{D}_c \cap \mathcal{D}(R_{n+1})$ with coprime coefficients in some regular system of parameters of $R_{n+1}$, and to decide the case of $D$. We use that each element of a regular system of parameters of a regular local ring of dimension 2 is prime, since the quotient is a regular local ring of dimension 1, and that two elements of one system are not associates.

Let $(x, y)$ be a regular system of parameters of $R_n$. If $\nu(x) \le \nu(y)$, let $\mu$ be the residue of $y/x$ and $y_1 = y/x - \mu$; by Lemma 7.7.5, part 3, $(x, y_1)$ is a regular system of parameters of $R_{n+1}$. We call this chart 1. If $\nu(y) < \nu(x)$, put $x_1 = x/y$; the residue of $x/y$ is $0$, and $(x_1, y)$ is a regular system of parameters of $R_{n+1}$. We call this chart 2. Write $\partial'_x, \partial'_{y_1}$ and $\partial''_{x_1}, \partial''_y$ for the derivations of the two $p$-bases. For a derivation $D$ with $D(x) = \alpha$ and $D(y) = \beta$ the quotient rule gives $D(y_1) = (\beta - (y_1 + \mu)\alpha)/x$ and $D(x_1) = (\alpha - x_1\beta)/y$. So
$$D = \alpha\partial'_x + \frac{\beta - (y_1 + \mu)\alpha}{x}\partial'_{y_1} = \frac{\alpha - x_1\beta}{y}\partial''_{x_1} + \beta\partial''_y.$$

Case (R). By Theorem 7.7.7, part 1, choose $(x, y)$ with $E = E(x)\partial_x$, so $\partial_x \in \mathfrak{D}_c$. In chart 1, $x\partial_x = x\partial'_x - (y_1 + \mu)\partial'_{y_1}$. If $\mu \ne 0$, the second coefficient is a unit, and the case is (R). If $\mu = 0$, the coefficients $x$ and $-y_1$ are two non-associate primes, so they are coprime; they lie in the maximal ideal, and $L = \operatorname{diag}(1, -1)$. The case is (N). In chart 2, $y\partial_x = \partial''_{x_1}$, and the case is (R).

Case (N). By Lemma 7.7.6, part 7, choose $(x, y)$ whose classes are eigenvectors of $L$, with eigenvalues $\lambda_1, \lambda_2$. They are not $0$ by Theorem 7.7.7, part 3. So $E(x) = \lambda_1x + q_1$ and $E(y) = \lambda_2y + q_2$ with $q_1, q_2 \in \mathfrak{m}_n^2$. In chart 1, $\mathfrak{m}_nR_{n+1} = xR_{n+1}$, so $q_i = x^2\varphi_i$ with $\varphi_i \in R_{n+1}$. Insert $y = x(y_1 + \mu)$ in the formula:
$$E = x(\lambda_1 + x\varphi_1)\partial'_x + h\,\partial'_{y_1}, \qquad h = (\lambda_2 - \lambda_1)(y_1 + \mu) + x\varphi', \qquad \varphi' = \varphi_2 - (y_1 + \mu)\varphi_1.$$
Here $\lambda_1 + x\varphi_1$ is a unit.

- If $\lambda_1 = \lambda_2$, then $h = x\varphi'$, and $x^{-1}E = (\lambda_1 + x\varphi_1)\partial'_x + \varphi'\partial'_{y_1}$ lies in $\mathfrak{D}_c \cap \mathcal{D}(R_{n+1})$ and has a unit coefficient. Case (R).
- If $\lambda_1 \ne \lambda_2$ and $\mu \ne 0$, then $h(0) = (\lambda_2 - \lambda_1)\mu \ne 0$, so $h$ is a unit. Case (R).
- If $\lambda_1 \ne \lambda_2$ and $\mu = 0$, a common prime factor of the two coefficients would divide $x$, so it would be an associate of $x$, and then $x$ would divide $h - x\varphi' = (\lambda_2 - \lambda_1)y_1$, so $x$ would divide $y_1$. This is false. So $E$ has coprime coefficients in the maximal ideal. Modulo the square of the maximal ideal, $E(x) \equiv \lambda_1x$ and $E(y_1) \equiv (\lambda_2 - \lambda_1)y_1 + \varphi'(0)x$. So $L$ is triangular with the diagonal $(\lambda_1, \lambda_2 - \lambda_1)$, and it is not nilpotent since $\lambda_1 \ne 0$. Case (N).

Chart 2 is chart 1 with $x$ and $y$ exchanged, $\lambda_1$ and $\lambda_2$ exchanged, and $\mu = 0$. It gives case (R) if $\lambda_1 = \lambda_2$, and case (N) with the diagonal $(\lambda_2, \lambda_1 - \lambda_2)$ otherwise. $\square$

The eigenvalues in case (N) behave like the Euclidean algorithm: one step replaces $(\lambda_1, \lambda_2)$ by $(\lambda_1, \lambda_2 - \lambda_1)$ or $(\lambda_2, \lambda_1 - \lambda_2)$, up to the order. Case (R) is reached when the two eigenvalues become equal. Over $\mathbb{F}_p$ they need not become equal: for $p = 5$ and $(1, 2)$, chart 2 gives $(2, -1) = (2, 4) = 2\cdot(1, 2)$, the same pair up to a factor (Remark 6.13.14). This is why the proof of (UP$_1$) does not try to reach case (R), and why Theorem 7.7.7 has a part for case (N).

**Lemma 7.7.13 (the rings $R_n$ on the blowups; Lemma 6.13.8).** Let $(\xi, \eta)$ be a positive rational coordinate system, let $R_n$ be as in Lemma 7.7.5, and put $X_0 = \operatorname{Spec}k[\xi, \eta]$. Let $X_N \to \dots \to X_0$ be a chain as in (G1). View each $X_i$ as an integral scheme of finite type over $k$ with the function field $k(\xi, \eta)$, and its local rings as subrings of this field. Then there are $Q \in X_N$ and $n \le N$ with $\mathcal{O}_{X_N, Q} = R_n$. The point $Q$ is closed, and its residue field is $k$.

Status: a claim with a written proof. This is Lemma 6.13.8, with the status given there. The last sentence is added here; Section 6.13 uses it without saying it (Remark 7.7.29). The proof below is written again for this section, with no check by a second person.

This statement is not in Lean.

The idea. The center of $\nu$ on $X_i$ is the point whose local ring is dominated by $\nu$. Either the blowup does not touch it, or it is blown up, and then the new center is the local ring of the blowup that $\nu$ picks, which is $R_{n+1}$ by Lemma 7.7.5, part 2.

*Proof.* We find by induction points $Q_i \in X_i$ and $n_i \le i$ with $\mathcal{O}_{X_i, Q_i} = R_{n_i}$. Take for $Q_0$ the origin, with $n_0 = 0$. Let $Q = Q_{i-1}$ and $n = n_{i-1}$. If $Q$ is not in the blown up set $S_i$, the blowup is an isomorphism near $Q$, and the point above $Q$ has the same local ring.

Let $Q \in S_i$. Choose an affine open $\operatorname{Spec}B \subseteq X_{i-1}$ that contains $Q$ and no other point of $S_i$; this is possible since a finite set of closed points is closed. Let $\mathfrak{n} = (f_1, \dots, f_l)$ be the maximal ideal of $B$ at $Q$, with all $f_j \ne 0$. Over $\operatorname{Spec}B$ the blowup is covered by the charts $\operatorname{Spec}B[\mathfrak{n}/f_j]$. Since $B_\mathfrak{n} = R_n$, we have $\nu \ge 0$ on $B$, $\mathfrak{n} = B \cap \mathfrak{m}_n$, and $\mathfrak{n}R_n = \mathfrak{m}_n$. Choose $j$ with $\nu(f_j)$ least among the $\nu(f_{j'})$. Each element of $\mathfrak{m}_n$ is an $R_n$-combination of the $f_{j'}$, so $\nu(f_j)$ is the least value on $\mathfrak{m}_n$. On $C = B[\mathfrak{n}/f_j]$ the values are at least $0$, so the elements of positive value form a prime $P$. Let $Q_i$ be this point of the chart. The elements of $B \setminus \mathfrak{n}$ have value $0$, so they are units in $C_P$, and $R_n \subseteq C_P$. Hence $C \subseteq R_n[\mathfrak{m}_n/f_j] \subseteq C_P$. In both rings the elements of positive value form a prime, and localizing there inverts exactly the elements of value $0$. So $C_P$ is the localization of $R_n[\mathfrak{m}_n/f_j]$ at its elements of positive value, which is $R_{n+1}$ by Lemma 7.7.5, part 2. Put $n_i = n + 1$.

For the last sentence: $\mathcal{O}_{X_N, Q} = R_n$ has dimension 2, which is the dimension of the integral scheme $X_N$ of finite type over $k$. So the closure of $Q$ has dimension $0$, and $Q$ is closed. Its residue field is the residue field of $R_n$, which is $k$. $\square$

**Theorem 7.7.14 (the cases are reached; Theorem 6.13.9).** Assume (G1) to (G4). Let $(\xi, \eta)$ be a positive rational coordinate system of $\mathbb{F}$, and let $c \in k[\xi, \eta] \setminus k[\xi^p, \eta^p]$. Then $c \notin \mathbb{F}^p$, and there is $n_0$ such that the generator of $c$ on $R_n$ is in case (R) or in case (N) for every $n \ge n_0$.

Status: a claim with a written proof that depends on the quoted Theorem 7.7.8 and Proposition 7.7.9 and on (G1) to (G4). This is Theorem 6.13.9, with the status given there. The check of Giraud's hypothesis on $X_N$ and the remark on units are added here (Remark 7.7.29). The proof below is written again for this section, with no check by a second person.

This statement is not in Lean.

The idea. Apply Giraud's theorem on the plane $\operatorname{Spec}k[\xi, \eta]$. On the final surface the center of $\nu$ is some $R_{n_0}$, where Giraud's normal form holds. Lemma 7.7.11 turns the normal form into a case, and Lemma 7.7.12 keeps the case along the rest of the sequence.

*Proof.* By Proposition 6.12.11, part 1, $k[\xi, \eta] \cap \mathbb{F}^p = k[\xi^p, \eta^p]$, so $c \notin \mathbb{F}^p$. Since $k$ is perfect, the $p$-th powers in $k[\xi, \eta]$ are the elements of $k[\xi^p, \eta^p]$, so $c$ is not a $p$-th power in $k[\xi, \eta]$.

We check Giraud's hypothesis on every surface we use. Let $Y$ be a regular integral scheme of finite type over $k$ of dimension 2. A derivation of a $k$-algebra into a module over $\mathbb{F}_p$ kills $k = k^p$, so $\Omega_{Y/\mathbb{F}_p} = \Omega_{Y/k}$. Since $k$ is perfect, $Y$ is smooth over $k$, and $\Omega_{Y/k}$ is locally free of rank 2. This applies to $X_0 = \operatorname{Spec}k[\xi, \eta]$ and to each $X_i$ of a chain as in (G1), since the blowup of a regular surface at a closed point is regular. So we do not need the sentence of [Gir83, 1.1] on the stability of the hypothesis.

Theorem 7.7.8 with (G1) and (G2) gives a chain $X_N \to \dots \to X_0$ such that condition (i) of Proposition 7.7.9 holds for $c$ at every point of $X_N$. By Lemma 7.7.13 there is a closed point $Q \in X_N$ with residue field $k$ and $\mathcal{O}_{X_N, Q} = R_{n_0}$ for some $n_0 \le N$. Proposition 7.7.9, applied on $X_N$ at $Q$, gives an affine open $\operatorname{Spec}R \ni Q$ and $g, x_i, u \in R$ with $c = g^p + x^au$ and (a), (b), (c) at $Q$. The ring $R_{n_0}$ is a localization of $R$, so these elements lie in $R_{n_0}$. If "unité" means a unit of $R$, it is a unit of $R_{n_0}$; if it means a unit at $Q$, it is a unit of $R_{n_0}$ by definition. So both readings give a unit of $R_{n_0}$. By (G3) and (G4), which apply because $Q$ is closed with residue field $k$, we get the hypotheses of Lemma 7.7.11 with $e_i = a(i)$. So the generator of $c$ on $R_{n_0}$ is in case (R) or in case (N). Lemma 7.7.12 and induction on $n$ give the same for each $n \ge n_0$. $\square$

### The step for m = 1 and Target T3 for m = 1

**Theorem 7.7.15 ((UP$_1$)).** Assume (G1) to (G4). Let $\mathbb{F}$ be a rational complete field of rational rank 1 of the analytic regime. Then $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$, so (UP$_1$) holds. More precisely, let $(\xi, \eta)$ be a positive rational coordinate system and $c \in k[\xi, \eta] \setminus k[\xi^p, \eta^p]$. Then for some $n$ one of these holds.

1. There is a regular system of parameters $(x, y)$ of $R_n$ such that $(y, x)$ is a positive rational coordinate system and $\mathbb{F}^p(c) = \mathbb{F}^p(y)$.
2. There are a regular system of parameters $(y_1, y_2)$ of $A_n = k[[\xi_n, \eta_n]]$, which is a positive rational coordinate system, and $n_1, n_2 \in \{1, \dots, p - 1\}$ with $\mathbb{F}^p(c) = \mathbb{F}^p(y_1^{n_1}y_2^{n_2})$.

This is Corollary 6.13.10.

Status: a claim with a written proof that depends on the quoted Theorem 7.7.8 and Proposition 7.7.9, on the corrections of Section 3.37 to the proof of [Gir83, Lemma 2.3], and on (G1) to (G4). It has the status of Corollary 6.13.10. The statement (UP$_1$) is not new: it also follows from Theorem 3.48.7 (Corollary 7.7.21 below). The proof below is written again for this section, with no check by a second person.

This statement is not in Lean.

The idea. Reduce to polynomials. For a polynomial, Giraud's theorem and Lemma 7.7.12 give a ring $R_n$ where the generator is in case (R) or in case (N). Theorem 7.7.7 then writes down a good element that generates the same field $\mathbb{F}^p(c)$.

*Proof.* Let $(T, X)$ be a rational coordinate system of $\mathbb{F}$, and let $(\xi, \eta)$ be the positive one with $k(\xi, \eta) = k(T, X)$ (Section 6.12). By Proposition 6.12.11, part 2, it is enough to show that each $c \in k[\xi, \eta] \setminus k[\xi^p, \eta^p]$ is good. Fix such a $c$. Theorem 7.7.14 gives $n$ such that the generator of $c$ on $R_n$ is in case (R) or in case (N), and $c \in R_0 \subseteq R_n$. In case (R), Theorem 7.7.7, part 1, gives part 1 of the claim, and $c \in \mathcal{G}(\mathbb{F})$. In case (N), Lemma 7.7.6, part 8, shows that the generator of $c$ on $A_n$ is in case (N), and Theorem 7.7.7, part 2, for $R = A_n$ gives part 2 of the claim, and $c \in \mathcal{G}(\mathbb{F})$. The positivity of the systems comes from Lemma 7.7.6, part 1. $\square$

The proof is effective in one direction only. Given $c$, we can compute the generators on $R_0, R_1, \dots$ and stop at the first ring where the case is (R) or (N). Giraud's theorem says that we stop, but it gives no bound for $n$. Example 7.7.26 stops at $n = 2$. Lemma 7.7.12 says that we never need to look back.

Now we deduce Target T3 for $m = 1$. The deduction is an assembly of results of this volume, and we want to list exactly what it uses.

**Corollary 7.7.16 (T3($1$) by the route of Giraud).** Assume (G1) to (G4). Let $(F, \nu)$ be in the Setting with the rational rank 1 and $s = 0$. Then HR($F$) and M($F$) hold, and $\nu$ has local uniformization on $F$. So T3($1$) holds.

Status: an assembly of results of this project, with their status. The list of inputs below is new here; Remark 7.1.4 does not give it. A claim with a written proof, no check by a second person.

This statement is not in Lean.

The idea. HR($F$) is the central property (Theorem 7.1.3). For $d \le 1$ it holds without any step. For $d = 2$ it follows from (UP$_1$) by the tower of Theorem 7.4.27, part 4. Then HR gives M and local uniformization, and the wild condition makes the value group not finitely generated, which is the case of Section 7.5 where all steps are written out.

*Proof.* Step 1: HR($F$). We have $d \le m + 1 = 2$ (Lemma 7.2.3). If $d \le 1$, Theorem 7.1.3, part 1, which is Theorem 7.3.12, gives HR($F$). If $d = 2$, Theorem 7.7.15 gives (UP$_1$), and Theorem 7.1.3, part 2, which is Theorem 7.4.27, part 4, gives HR($F$).

Step 2: M($F$) and local uniformization. By Lemma 7.7.1, $\Gamma_F = p\Gamma_F$ is not finitely generated. So Theorem 7.5.36, from 3 to 1, gives M($F$), and its proof in this case uses only Corollary 5.12.4, part 1, Lemma 7.5.45 and the facts (Hen1) to (Hen6), not Theorems 7.5.11 to 7.5.13 and not Theorem 3.47.2. Lemma 7.5.3 gives local uniformization. Corollary 7.5.39 gives local uniformization also without M.

By Definition 7.1.2, part 1, this is T3($1$). $\square$

**Remark 7.7.17 (the inputs of T3($1$) by the route of Giraud).** We list each input with its source. Step 1 for $d = 2$ uses:

- (UP$_1$), Theorem 7.7.15. It quotes [Gir83, Théorème 2.4 and Proposition 1.5], with (G1) to (G4) and with the corrections of Section 3.37 to the proof of [Gir83, Lemma 2.3]. Inside the handbook it uses Lemma 6.12.3 (with [Mat, Theorem 29.4]), Proposition 6.12.4 (with [Mat, Theorem 8.4]), Lemma 6.12.6, Proposition 6.12.11, Lemma 6.12.15, Proposition 7.4.28, parts 3 and 4, Lemma 7.4.10, part 1, and [Mat, Theorem 20.3].
- Theorem 7.4.27, part 4. It uses Theorem 7.4.19, which quotes [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4] and uses the facts (A1) to (A6) of Section 7.4.

Step 1 for $d \le 1$ uses Theorem 7.3.12 and nothing quoted from outside the volume beyond what Section 7.3 lists. Step 2 uses Theorem 7.5.36 for a group that is not finitely generated: Corollary 5.12.4, part 1, Lemma 7.5.45, and (H1) to (H6). It does not use Theorem 7.5.11 ([Kuh10]), Theorem 7.5.12 ([Nar21]) or Theorem 7.5.13 ([NN]). The route does not use [CP19], [CJS20], Theorem 3.48.7, Theorem 3.47.2 or Theorem 5.1.1. Corollary 7.1.5 is not needed for T3($1$); it adds the converse, and the converse uses Theorem 5.1.1.

Status: a remark. It reads the dependencies off the proofs named.

This statement is not in Lean.

### The case m = 2

For $m = 2$ there is no proof by hand in the handbook. Both (UP$_2$) and T3($2$) come from a monomialization theorem of Chapter 3, which in turn rests on two resolution theorems from the literature. We state the three results exactly.

**Theorem 7.7.18 (monomialization in transcendence degree at most 3; Theorem 3.48.7).** "Let $k$ be a field, and let $(E, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kE \le 3$. The valuation $\nu$ can have each rank. Then M($E$) holds. In addition, for each state $(A_0, D_0)$ of $E$ and each finite set $\Sigma \subseteq E^\times$, the later state $(A, D)$ of M can be chosen such that $\sigma/\tau \in A^\times$ for all $\sigma, \tau \in \Sigma$ with $\nu(\sigma) = \nu(\tau)$."

Status: a result of this project that depends on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4], as Section 3.48 states. No outside expert has read its proof.

This statement is not in Lean.

**Theorem 7.7.19 (Cossart and Piltant, [CP19, Theorem 1.1]).** "Let $\mathcal{X}$ be a reduced and separated Noetherian scheme which is quasi-excellent and of dimension at most three. There exists a proper birational morphism $\pi \colon \mathcal{X}' \to \mathcal{X}$ with the following properties: (i) $\mathcal{X}'$ is everywhere regular; (ii) $\pi$ induces an isomorphism $\pi^{-1}(\operatorname{Reg}\mathcal{X}) \simeq \operatorname{Reg}\mathcal{X}$; (iii) $\pi^{-1}(\operatorname{Sing}\mathcal{X})$ is a strict normal crossings divisor on $\mathcal{X}'$."

Status: quoted from [CP19], as Section 3.48 quotes it. We did not check its proof.

This statement is not in Lean.

**Theorem 7.7.20 (Cossart, Jannsen and Saito, [CJS20, Corollary 0.4]).** "Let $Z$ be a regular excellent scheme (of any dimension), and let $X \subset Z$ be a reduced closed subscheme of dimension at most two. Then there exists a projective surjective morphism $\pi \colon Z' \to Z$ which is an isomorphism over $Z - X$, such that $\pi^{-1}(X)$, with the reduced subscheme structure, is a simple normal crossings divisor on $Z'$."

Status: quoted from [CJS20], as Section 3.48 quotes it. We did not check its proof.

This statement is not in Lean.

Section 3.48 uses the first theorem to resolve a model of $E$, and the second to make a divisor on the resolved threefold simple normal crossings. Then it runs the combinatorial part of the proof of M. We do not repeat this.

**Corollary 7.7.21 ((UP$_2$) and T3($2$)).** Let $m \le 2$.

1. For each $(F, \nu)$ in the Setting with the rational rank $m$, M($F$) and HR($F$) hold, and $\nu$ has local uniformization on $F$. So T3($m$) holds, and HR holds also in the tame case.
2. (UP$_m$) holds.

For $m = 1$ this gives a second proof of Theorem 7.7.15 and Corollary 7.7.16, without (G1) to (G4).

Status: a claim with a written proof from Theorem 7.7.18, with its status. It is Remark 7.1.4, part 1, with the route made exact, and Theorem 6.11.10, part 3, which is Theorem 7.4.27, part 3. Written again here, no check by a second person.

This statement is not in Lean.

The idea. All fields of the Setting with $m \le 2$ have transcendence degree $m + 1 \le 3$. So Theorem 7.7.18 gives M for all of them at once. M gives local uniformization and HR. HR for all fields of the Setting is exactly what the converse direction of Theorem 7.4.27 needs to give (UP$_m$).

*Proof.* (1) A field $(F, \nu)$ in the Setting with the rational rank $m$ has $\operatorname{trdeg}_kF = m + 1 \le 3$ (Definition 7.1.1). Theorem 7.7.18 gives M($F$), and Lemma 7.5.3 gives local uniformization. This is T3($m$) for the wild fields. Lemma 7.5.35 gives a good ring of $F$, and Proposition 7.5.34 gives HR($F$). These two steps do not use Theorem 3.47.2.

(2) By part 1, HR($L$) holds for each $(L, \nu)$ in the Setting with the rational rank $m$. Theorem 7.1.3, part 4, which is Theorem 7.4.27, part 3 (Theorem 6.11.10, part 3), gives (UP$_m$). $\square$

So for $m = 2$ the order of the argument is the reverse of the order for $m = 1$. For $m = 1$ we prove (UP$_1$) first and deduce HR, M and T3($1$). For $m = 2$ we get M first from the literature, and then HR, T3($2$) and finally (UP$_2$). This route does not use Theorem 7.4.19, Theorem 7.4.27, part 4, or Theorem 7.5.36. It uses Theorem 7.7.18 (hence [CP19] and [CJS20]), Lemma 7.5.3, Lemma 7.5.35, Proposition 7.5.34, and Theorem 7.4.27, part 3.

### Why there is no elementary proof for m = 2

We first put (UP$_m$) in a geometric form. It says that local uniformization, in the strong form HR, holds on a special class of hypersurfaces of dimension $m + 1$.

**Proposition 7.7.22 (the hypersurface form of (UP$_m$)).** Let $m \ge 1$. Let $R = k(y_1, \dots, y_m, T)$ be as in Definition 7.4.26, part 2, and let $c \in k[y, T] \setminus k[y^p, T^p]$. Then $W^p - c$ is irreducible in $k[y, T, W]$. Let $H_c \subseteq \mathbb{A}^{m+2}_k$ be the hypersurface $W^p = c$, of dimension $m + 1$, and let $L_c = k(H_c) = R(c^{1/p})$, with the unique extension of $\nu$.

1. (UP$_m$) holds if and only if HR($L_c$) holds for every such $R$ and every such polynomial $c$.
2. If M($L_c$) holds for every such $R$ and $c$, then (UP$_m$) holds.
3. If (UP$_m$) holds, then for every such $R$ and $c$ the valuation $\nu$ has local uniformization on $L_c$; and M($L_c$) holds, with the inputs of Theorem 7.5.36.

Status: a claim with a written proof, no check by a second person.

This statement is not in Lean.

The idea. An element of $R \setminus R^p$ and a polynomial multiple of it by a $p$-th power give the same extension. So we may take $c$ to be a polynomial, and then $R(c^{1/p})$ is the function field of an explicit hypersurface.

*Proof.* The ring $k[y, T]$ is factorial and integrally closed, so $k[y, T] \cap R^p = k[y, T]^p = k[y^p, T^p]$, using that $k$ is perfect. So $c \notin R^p$, and $W^p - c$, which has the only root $c^{1/p}$, is irreducible over $R$. It is primitive in $W$, so it is irreducible in $k[y, T, W]$ by the lemma of Gauss. So $H_c$ is integral of dimension $m + 1$, with the function field $R(c^{1/p})$. The extension of $\nu$ is unique because the extension is purely inseparable. Its value group lies in $p^{-1}\Gamma_R$ and its residue field is purely inseparable over $k$, so it is $k$, and $L_c$ is in the Setting.

Conversely, let $c_0 = P/Q \in R \setminus R^p$ with $P, Q \in k[y, T]$. Put $c = PQ^{p-1} = c_0Q^p$. Then $R(c^{1/p}) = R(c_0^{1/p})$ and $c \notin R^p$, so $c \in k[y, T] \setminus k[y^p, T^p]$. Hence (UP-rat$_m$) is the statement that HR($L_c$) holds for all $R$ and all polynomials $c$ as in the claim, and part 1 is Theorem 7.4.27, part 1. Part 2 follows, because M($L_c$) gives a good ring (Lemma 7.5.35) and then HR($L_c$) (Proposition 7.5.34). For part 3, part 1 gives HR($L_c$), and Theorem 7.5.36 gives M($L_c$) and local uniformization. When $\Gamma_{L_c}$ is not finitely generated, Corollary 7.5.39 gives local uniformization directly. $\square$

So a proof of (UP$_m$) needs, in substance, local uniformization of the valuations of the Setting on the hypersurfaces $W^p = c$ of dimension $m + 1$, in the strong form HR or M. These are purely inseparable covers of degree $p$ of the affine space $\mathbb{A}^{m+1}$. For $m = 1$ they are surfaces, and Section 6.13 gets around the surface by working on the base plane with the derivations that kill $c$. For $m = 2$ they are threefolds.

**Remark 7.7.23 (why the handbook has no elementary proof of (UP$_2$)).**

1. The geometric problem. By Proposition 7.7.22, (UP$_2$) asks for HR on the function fields of the threefolds $W^p = c$ in $\mathbb{A}^4_k$. This is local uniformization in dimension 3 in characteristic $p$, for a special class of threefolds. The only proof that the handbook knows is through Theorem 7.7.18, and so through the resolution of threefolds [CP19] and the embedded resolution of surfaces [CJS20]. The earlier papers [CP08] and [CP09] of Cossart and Piltant treat the purely inseparable and Artin-Schreier coverings of degree $p$ of regular threefolds, which is the shape of $H_c$. We did not read them for this section, and we make no claim on what they give for $H_c$.
2. The method of Section 6.13. For $m = 2$ the derivations of $\mathbb{F}$ that kill $c$ form a space $\mathfrak{D}_c$ of dimension 2 over $\mathbb{F}$, the kernel of $dc$ on a space of dimension 3. There is no single generator. The three requirements that Problem 6.13.15 lists for $m \ge 3$ apply already to $m = 2$: (a) a basis $D_1, D_2$ of $\mathfrak{D}_c$ of commuting derivations with $D_i^p = D_i$ and a common basis of eigenvectors on $\mathfrak{m}/\mathfrak{m}^2$, or another normal form that does the work of case (R); (b) eigencoordinates whose last two values are linearly independent over $\mathbb{Q}$, so that they form a rational coordinate system; (c) a choice of the centers on threefolds and a proof that the normal form is reached, in place of Theorem 7.7.8 and Lemma 7.7.12. Problem 6.13.15 is posed for $m \ge 3$ only because $m = 2$ is known by Theorem 7.7.18, not because the method works for $m = 2$. Example 7.7.28 shows that (b) is a real condition: there (a) holds, and (b) fails for the natural eigencoordinates.
3. What is missing. The handbook has no normal form theorem of the type of Giraud for a function on a regular threefold, with point and curve centers, along a valuation of rational rank 2. It also has no stability statement like Lemma 7.7.12 for the module $\mathfrak{D}_c$. We do not claim that the method of Section 6.13 extends to $m = 2$, and we do not claim that it does not.

Status: a remark. Part 2 restates Problem 6.13.15 for $m = 2$. Part 3 reports what the handbook contains.

This statement is not in Lean.

### Worked examples

In Examples 7.7.24 to 7.7.27, $m = 1$, $(\xi, \eta)$ is a positive rational coordinate system of $\mathbb{F}$, and all generators are computed in $R_0$ or on the blowups of Lemma 7.7.5. We write $c_\xi, c_\eta$ for the partial derivatives.

**Example 7.7.24 (a monomial: case (N) at once).** Let $c = \xi\eta^{p-1}$. Then $c_\xi = \eta^{p-1}$ and $c_\eta = (p - 1)\xi\eta^{p-2} = -\xi\eta^{p-2}$. A greatest common divisor is $g = \eta^{p-2}$, so $a = c_\eta/g = -\xi$, $b = -c_\xi/g = -\eta$, and $E = -(\xi\partial_\xi + \eta\partial_\eta)$. Its coefficients lie in $\mathfrak{m}_0$, and $L = -\mathrm{id}$. Case (N). Since $(\xi\partial_\xi)^p = \xi\partial_\xi$ and the two terms commute, $E^p = (-1)^pE^{(1)}$ with $E^{(1)} = \xi\partial_\xi + \eta\partial_\eta$, so $E^p = E$ and $\kappa = 1$. Take $\gamma = 1$. The eigencoordinates are $y_1 = \xi$, $y_2 = \eta$ with $\lambda_1 = \lambda_2 = -1$. So $n_1 \equiv \lambda_2 = -1$, $n_1 = p - 1$, and $n_2 \equiv -\lambda_1 = 1$, $n_2 = 1$. Then $M = \xi^{p-1}\eta$, and $E(M) = -(p - 1 + 1)M = 0$. Indeed $cM = (\xi\eta)^p$, so $M = (\xi\eta)^pc^{-1}$ and $\mathbb{F}^p(M) = \mathbb{F}^p(c)$ directly. Of course $c$ is good by Lemma 6.12.6 too. The example shows the bookkeeping of the exponents: the formula gives $M$, not $c$, and the two generate the same field.

**Example 7.7.25 (a circle: eigencoordinates with equal values).** Let $p$ be odd, $c = \xi^2 + \eta^2$, and $i \in k$ with $i^2 = -1$. Then $c_\xi = 2\xi$, $c_\eta = 2\eta$, $g = 1$, and $E = 2\eta\partial_\xi - 2\xi\partial_\eta$. The linear map $L$ sends $\bar\xi \mapsto 2\bar\eta$ and $\bar\eta \mapsto -2\bar\xi$, so $L^2 = -4\,\mathrm{id}$, and $L$ is not nilpotent. Case (N). Put $y_1 = \xi + i\eta$ and $y_2 = \xi - i\eta$. Then $E(y_1) = 2\eta - 2i\xi = -2iy_1$ and $E(y_2) = 2\eta + 2i\xi = 2iy_2$. So $E = -2iy_1\partial_{y_1} + 2iy_2\partial_{y_2}$ exactly, $E^p = (2i)^{p-1}E$, $\kappa = (2i)^{p-1}$, and we take $\gamma = (2i)^{-1}$. Then $\gamma E = -y_1\partial_{y_1} + y_2\partial_{y_2}$, $\lambda = (-1, 1)$, $n_1 = n_2 = 1$, and $M = y_1y_2 = c$. The pair $(y_1, y_2)$ is a regular system of parameters of $k[[\xi, \eta]]$, so it is a positive rational coordinate system (Lemma 7.7.6, part 1), although $\nu(y_1) = \nu(y_2) = \min(\nu(\xi), \nu(\eta))$ when $\nu(\xi) \ne \nu(\eta)$. For $m = 1$ equal values do no harm, because only one value must be nonzero. Example 7.7.28 shows that for $m = 2$ the same situation is a real obstacle.

**Example 7.7.26 (a cusp: two blowups to case (R)).** Let $p \ge 5$, $c = \eta^2 + \xi^3$, and assume $\nu(\eta) > 2\nu(\xi)$.

On $R_0$: $c_\xi = 3\xi^2$, $c_\eta = 2\eta$, $g = 1$, $E = 2\eta\partial_\xi - 3\xi^2\partial_\eta$. The coefficients lie in $\mathfrak{m}_0$, and $L$ sends $\bar\xi \mapsto 2\bar\eta$ and $\bar\eta \mapsto 0$. So $L \ne 0$ and $L^2 = 0$. Neither case.

On $R_1$: $\nu(\eta) > \nu(\xi)$, so $\mu = 0$, and $\eta_1 = \eta/\xi$. The chart formula of Lemma 7.7.12 with $\alpha = 2\eta = 2\xi\eta_1$ and $\beta = -3\xi^2$ gives $E(\eta_1) = (\beta - \eta_1\alpha)/\xi = -(2\eta_1^2 + 3\xi)$, so $E = 2\xi\eta_1\partial_\xi - (2\eta_1^2 + 3\xi)\partial_{\eta_1}$. A common prime factor would be $\xi$ or $\eta_1$, and neither divides both coefficients, so this is the generator. As a check, $c = \xi^2(\eta_1^2 + \xi)$ gives $c_\xi = \xi(2\eta_1^2 + 3\xi)$ and $c_{\eta_1} = 2\xi^2\eta_1$, with $g = \xi$. Here $L$ sends $\bar\xi \mapsto 0$ and $\bar\eta_1 \mapsto -3\bar\xi$. Nilpotent again. Neither case.

On $R_2$: $\nu(\eta_1) = \nu(\eta) - \nu(\xi) > \nu(\xi)$, so again $\mu = 0$, and $\eta_2 = \eta_1/\xi = \eta/\xi^2$. With $\alpha = 2\xi\eta_1 = 2\xi^2\eta_2$ and $\beta = -(2\xi^2\eta_2^2 + 3\xi)$ we get $E(\eta_2) = (\beta - \eta_2\alpha)/\xi = -(3 + 4\xi\eta_2^2)$. So $E = 2\xi^2\eta_2\partial_\xi - (3 + 4\xi\eta_2^2)\partial_{\eta_2}$, and the second coefficient is a unit since $3 \ne 0$ in $k$. Case (R), with $n_0 = 2$.

The normal form. Now $c = \xi^3u$ with $u = 1 + \xi\eta_2^2$. Since $3 \ne 0$ in $k$, the unit $u$ has a cube root in $A_2 = k[[\xi, \eta_2]]$, by the binomial series. Put $y = \xi u^{1/3}$. Then $y^3 = c$, so $3y^2E(y) = E(c) = 0$ and $E(y) = 0$. Also $y \equiv \xi$ modulo $\mathfrak{m}^2$, so $(\eta_2, y)$ is a regular system of parameters of $A_2$, and $E = E(\eta_2)\partial_{\eta_2}$ in it. This is the normal form of Theorem 7.7.7, part 1, on $A_2$; the theorem itself finds such a $y$ in $R_2$ by the Taylor formula. Since $\gcd(3, p) = 1$, write $3r + ps = 1$; then $y = c^ry^{ps}$, so $\mathbb{F}^p(y) = \mathbb{F}^p(c)$. The element $y$ is a coordinate of the positive rational coordinate system $(y, \eta_2)$, so $c$ is good. Proposition 6.12.7 with $v = (3, 0)$ gives the same at once.

**Example 7.7.27 (three lines: case (N) after one blowup).** Let $c = \xi\eta(\xi + \eta)$.

Let $p \ge 5$. Then $c_\xi = \eta(2\xi + \eta)$ and $c_\eta = \xi(\xi + 2\eta)$, $g = 1$, and $E = \xi(\xi + 2\eta)\partial_\xi - \eta(2\xi + \eta)\partial_\eta$. Both coefficients lie in $\mathfrak{m}_0^2$, so $L = 0$. Neither case. We blow up once.

- If $\nu(\xi) < \nu(\eta)$: $\mu = 0$, $y_1 = \eta/\xi$, and $c = \xi^3y_1(1 + y_1)$. Then $c_\xi = 3\xi^2y_1(1 + y_1)$ and $c_{y_1} = \xi^3(1 + 2y_1)$, $g = \xi^2$, and $E = \xi(1 + 2y_1)\partial_\xi - 3y_1(1 + y_1)\partial_{y_1}$. Here $L = \operatorname{diag}(1, -3)$, not nilpotent. Case (N).
- If $\nu(\eta) < \nu(\xi)$: the same in chart 2, with $\xi$ and $\eta$ exchanged.
- If $\nu(\xi) = \nu(\eta)$ and $\mu \ne -1$, where $\mu \ne 0$ is the residue of $\eta/\xi$: $c = \xi^3u$ with the unit $u = (y_1 + \mu)(y_1 + 1 + \mu)$. Then $c_\xi = 3\xi^2u$, $c_{y_1} = \xi^3u'$ with $u' = 2y_1 + 1 + 2\mu$, $g = \xi^2$, and $E = \xi u'\partial_\xi - 3u\partial_{y_1}$. The second coefficient is a unit. Case (R).
- If $\mu = -1$, that is, $\nu(\xi + \eta) > \nu(\xi) = \nu(\eta)$: $y_1 = \eta/\xi + 1$ and $c = \xi^3y_1(y_1 - 1)$. Then $g = \xi^2$ and $E = \xi(2y_1 - 1)\partial_\xi - 3y_1(y_1 - 1)\partial_{y_1}$. Here $L = \operatorname{diag}(-1, 3)$. Case (N).

In each case $c$ is a monomial times a unit in a positive rational coordinate system of $R_1$, with an exponent not in $p\mathbb{Z}^2$, so $c$ is good by Proposition 6.12.7. The example shows that one blowup can be needed, and that case (R) and case (N) both occur on $R_1$, depending on $\nu$.

Let $p = 3$. Then $2 = -1$, $c_\xi = \eta(\eta - \xi)$ and $c_\eta = \xi(\xi - \eta)$, so $g = \xi - \eta$ and $E = \xi\partial_\xi + \eta\partial_\eta$. Case (N) on $R_0$, with $L = \mathrm{id}$, $\kappa = 1$, $\gamma = 1$, $\lambda = (1, 1)$, $n_1 = 1$, $n_2 = 2$ and $M = \xi\eta^2$. Indeed $c = \xi^2\eta + \xi\eta^2 = M^2\eta^{-3} + M \in \mathbb{F}^3(M)$. So for $p = 3$ no blowup is needed.

**Example 7.7.28 (m = 2: the normal form exists but gives no coordinates).** Let $m = 2$. Take Corollary 6.10.17 with $\gamma_2 = \sqrt 2$ and let $\mathbb{F} = \hat F$ be the completion of $F = k(x_1, x_2, t)$, with $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$ and $\nu(t) = -1/p$ (the first coefficient of the series $t$ is not $0$, because it is the first determinant of hypothesis (G)). Since $d = 3$, $\mathbb{F}$ is a rational complete field of rational rank 2 of the analytic regime, with $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt 2$ and $s = 1$. Put $T = t^{-1}$. Then $\zeta = (T, x_1, x_2)$ is a positive rational coordinate system with values $(1/p, 1, \sqrt 2)$. Let $p$ be odd, and let $c = x_1^2 + x_2^2$. By Proposition 6.12.11, part 1, $c \notin \mathbb{F}^p$.

Put $y_\pm = x_1 \pm ix_2$. Then $(T, y_+, y_-)$ is a $p$-basis, and the derivations $D_1 = T\partial_T$ and $D_2 = y_+\partial_{y_+} - y_-\partial_{y_-}$ of this $p$-basis commute, satisfy $D_i^p = D_i$, and kill $c = y_+y_-$. They span $\mathfrak{D}_c$, and $(T, y_+, y_-)$ is a common basis of eigenvectors. So requirement (a) of Remark 7.7.23 holds at the origin, with no blowup. The natural candidate is the monomial $y_+y_- = c$. But $\nu(y_+) = \nu(y_-) = 1$, and $\nu(T) = 1/p$. In every order of $(T, y_+, y_-)$ the last two values are linearly dependent over $\mathbb{Q}$. So no order is a rational coordinate system, Lemma 6.12.6 does not apply, and requirement (b) fails.

The element is good all the same. Put $x_2' = x_2/x_1$, of value $\sqrt 2 - 1$. Then $k(T, x_1, x_2') = k(\zeta)$, and the values $1$ and $\sqrt 2 - 1$ are linearly independent over $\mathbb{Q}$, so $\zeta' = (T, x_1, x_2')$ is a positive rational coordinate system (Remark 6.12.5, part 2). Now $c = x_1^2(1 + x_2'^2)$, with a unit of $k[[\zeta']]$ and the exponent $(0, 2, 0) \notin p\mathbb{Z}^3$, so $c$ is good by Proposition 6.12.7. The repair used a blowup with a center chosen by the values, which separated the two equal values. For a general $c$ no such recipe is known.

Status of Examples 7.7.24 to 7.7.28: examples, computed by hand. Examples 7.7.27 and 7.7.28 are new here. A claim with a written proof, no check by a second person.

This statement is not in Lean.

### The check of Section 6.13

**Remark 7.7.29 (gaps in Section 6.13 and their repairs).** We read the proof of Corollary 6.13.10 line by line while we wrote Lemmas 7.7.5 to 7.7.13, Theorem 7.7.14 and Theorem 7.7.15. We found no false step. We found these gaps, and we repaired them in the text above.

1. Regular systems from (c-2). In Lemma 6.13.6, for $r = 0$ and for $r = 1$ under (c-2), the proof uses a regular system of parameters that contains $u - u(0)$, or $x_1$ and $u - u(0)$, without saying why one exists. The reason is Nakayama's lemma: elements whose classes form a basis of $\mathfrak{m}/\mathfrak{m}^2$ generate $\mathfrak{m}$. Repaired in the proof of Lemma 7.7.11.
2. The center is a closed point with residue field $k$. The reading (G4) is stated at closed points with residue field $k$. Theorem 6.13.9 applies it at the point $Q$ of Lemma 6.13.8, and Lemma 6.13.8 does not say that $Q$ is such a point. It is, because $\mathcal{O}_{X_N, Q} = R_n$ has dimension 2 and residue field $k$. Repaired in Lemma 7.7.13.
3. The word "unité". Proposition 6.13.5 says that $u$ is a unit, without saying of which ring. Both readings, a unit of the affine ring or a unit at the point, give a unit of $R_{n_0}$. Repaired in the proof of Theorem 7.7.14.
4. Giraud's hypothesis on $X_N$. Theorem 6.13.9 applies Proposition 6.13.5 on $X_N$, and it gets Giraud's hypothesis there from a quoted sentence of [Gir83, 1.1]. The hypothesis can be checked directly: $X_N$ is a regular surface of finite type over the perfect field $k$, so $\Omega_{X_N/\mathbb{F}_p} = \Omega_{X_N/k}$ is locally free of rank 2. This removes one quoted input. Repaired in the proof of Theorem 7.7.14.
5. Why the readings (G3) and (G4) matter. Section 6.13 says that (G4) is not checked against Giraud's definition. Remark 7.7.10 adds two examples: under the other reading of (G3), or under the literal reading of the definition in [Gir83, 1.1], Lemma 6.13.6 is false. So the route of Section 6.13 needs exactly these readings. This is not a repair, but it makes the dependence visible.
6. The inputs of T3($1$). Remark 7.1.4, part 2, names the route of Section 6.13 but does not list what the deduction of T3($1$) uses. Remark 7.7.17 gives the list.

We did not check the proofs of Giraud's results, and we did not check (G4) against [Gir83]. Section 6.13 relies on Counterexample 3.37.17, Lemma 3.37.18 and Proposition 3.37.19 for the proof of [Gir83, Lemma 2.3], and so do we.

Status: a remark. Items 1 to 4 and 6 are repairs made in this section; item 5 is new. A claim with a written proof, no check by a second person.

This statement is not in Lean.

### Exercises

1. Let $m = 1$. Show that $\Gamma = \mathbb{Z}[1/p]\oplus\mathbb{Z}$ has rational rank 2, so it is not the value group of a field of the Setting with $m = 1$. Show that $\Gamma = \frac{1}{3}\mathbb{Z}[1/p]$ has $s = 0$. *Hint:* Lemma 7.7.1.
2. Let $p = 2$ and $c = \xi\eta(\xi + \eta)$. Compute the generator on $R_0$ and show that $L = 0$. Blow up once with $\nu(\xi) < \nu(\eta)$ and show that the generator on $R_1$ is in case (N) with $L = \operatorname{diag}(1, 1)$. Find $M$. *Hint:* $c = \xi^3y_1(1 + y_1)$, $c_\xi = \xi^2y_1(1 + y_1)$ and $c_{y_1} = \xi^3$ in characteristic 2.
3. In Example 7.7.26 assume instead $\nu(\xi) < \nu(\eta) < 2\nu(\xi)$. Show that the generator on $R_1$ is the same as there, and that the second step is the blowup in chart 2, with $\xi_2 = \xi/\eta_1$. Show that $c = \xi_2^2\eta_1^3(\eta_1 + \xi_2)$ and that $L = 0$ on $R_2$, so that more blowups are needed. Compare with Example 7.7.27. *Hint:* now $\nu(\eta_1) < \nu(\xi)$; the chart 2 formula of Lemma 7.7.12 gives $E = \xi_2(4\eta_1 + 3\xi_2)\partial_{\xi_2} - \eta_1(2\eta_1 + 3\xi_2)\partial_{\eta_1}$.
4. Let $p \ge 5$ and $c = \eta^2 + \xi^3$ with $\nu(\eta) = 2\nu(\xi)$, so $\mu \ne 0$ at the second step. Show that the generator on $R_2$ is in case (R). *Hint:* $E(\eta_2)$ is computed as in Example 7.7.26, now with $\eta_2 = \eta_1/\xi - \mu$.
5. Show that case (N) with $\lambda_1 = \lambda_2$ always gives case (R) on the next ring. Show that for $p = 5$ and $(\lambda_1, \lambda_2) = (1, 2)$ the chart 2 point is again in case (N) with eigenvalues proportional to $(1, 2)$. *Hint:* the proof of Lemma 7.7.12; Remark 6.13.14.
6. Let $p \ge 3$ and let $E' = \partial_x + x\partial_\eta$ on $k[[x, \eta]]$, for a positive rational coordinate system $(x, \eta)$. Show that $E'^p = 0$. Compute the element $y$ of Theorem 7.7.7, part 1, for $y_0 = \eta$, and check that $E'(y) = 0$. Find an element $c$ whose generator is $E'$ up to a unit. Why does the construction fail for $p = 2$? *Hint:* $E'^2(\eta) = 1$ and $E'^3(\eta) = 0$; you should find $y = \eta - x^2/2$, and $c = y$ works. For $p = 2$, $E'^2(\eta) = 1 \ne 0$.
7. In the field of Example 7.7.28 let $p \ge 5$ and $c = x_1^2 + T^3$. Put $x_1'' = x_1/T^2$, of value $1 - 2/p$. Show that $(T, x_1'', x_2)$ is a positive rational coordinate system and that $c = T^3(1 + Tx_1''^2)$. Conclude that $c$ is good. What changes for $p = 3$? *Hint:* Remark 6.12.5, part 2, and Proposition 6.12.7; for $p = 3$, $T^3 \in \mathbb{F}^3$, so $c$ is good if and only if $Tx_1''^2$ is good, and Lemma 6.12.6 applies.
8. Prove directly that $W^p - c$ is irreducible over $R$ when $c \notin R^p$. *Hint:* a factor of $W^p - c$ in $R[W]$ of degree $j$ with $0 < j < p$ has the coefficient $-jc^{1/p}$ in degree $j - 1$.
9. Let $m = 2$ and let $\mathbb{F}$ be as in Example 7.7.28. Write down a nonzero element of $\mathfrak{D}_c$ for $c = x_1x_2 + T$, and show that $c$ is good. *Hint:* $c$ is a coordinate after a change of the coordinate $T$, by Remark 6.12.5, part 2.

Exercise 6 shows why the proof of Theorem 7.7.7, part 1, needs $E'^p = 0$, and why it gets it from $E'(x) = 1$ and $E'(c) = 0$ together: a derivation with $E'(x) = 1$ alone can fail $E'^p = 0$.

### What this section does not prove

- It does not prove T3($m$) or (UP$_m$) for any $m \ge 3$. It does not solve Problems 6.1.2, 6.11.13, 6.12.17 or 6.13.15.
- It gives no proof of (UP$_2$) or T3($2$) that avoids Theorem 7.7.18, and so [CP19] and [CJS20]. It does not extend the method of Section 6.13 to $m = 2$.
- It does not check the proofs of Giraud's Theorem 7.7.8 and Proposition 7.7.9, and it does not check (G4) against the definition in [Gir83, 1.1]. It does not check the proofs in [CP19] and [CJS20], and it did not read [CP08] and [CP09].
- It gives no bound for the index $n$ in Theorems 7.7.14 and 7.7.15, and it does not show that case (R) is reached.
- It does not prove local uniformization in dimension 4 or more in characteristic $p$, and it does not prove HR on the hypersurfaces $W^p = c$ of dimension at least 4.
- The theorem numbers of [Mat] were not compared with the book.

### Status

- Lemma 7.7.1, Lemma 7.7.3, Corollary 7.7.16, Remark 7.7.17, Proposition 7.7.22, the two examples of Remark 7.7.10, Examples 7.7.27 and 7.7.28, and Remark 7.7.29 are new here. They are claims with a written proof, with no check by a second person.
- Lemmas 7.7.5, 7.7.6, 7.7.11, 7.7.12 and 7.7.13 and Theorems 7.7.7, 7.7.14 and 7.7.15 restate Lemmas 6.13.1, 6.13.2, 6.13.6, 6.13.7 and 6.13.8, Theorems 6.13.3 and 6.13.9 and Corollary 6.13.10, with the status given there. The proofs here are written again, with the repairs of Remark 7.7.29, and had no check by a second person.
- Theorem 7.7.15 and Corollary 7.7.16 depend on the quoted Theorem 7.7.8 and Proposition 7.7.9, on the corrections of Section 3.37, and on (G1) to (G4). Corollary 7.7.16 also depends on Theorem 7.4.19, which quotes [Tem13] and [KK05], and on Theorem 7.5.36 with its inputs.
- Corollary 7.7.21 depends on Theorem 7.7.18, which is Theorem 3.48.7, a result of this project that depends on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4].
- Most of this section is not in Lean. Lean proves the parts of Lemma 7.7.6 and Theorem 7.7.7 over the field $\mathbb{F}$, with no named hypothesis (tamnd/singularity-lean#747, tamnd/singularity-lean#750). The rings $R_n$ and $k[[\xi, \eta]]$ and the other statements of this section are not in Lean.

### Notes and references

The generator of Lemma 7.7.6 is the saturated generator of the $p$-closed foliation $\ker dc$ on a regular surface. Cases (R) and (N) are the regular and the multiplicative points of Section 3.37. The idea to control this foliation along a valuation with Giraud's normal form is that of Section 6.13. The reduction of the step by a $p$-th root to purely inseparable covers $W^p = c$ is the reduction of Section 6.11, put in geometric form. Cossart and Piltant reduced resolution of threefolds to local uniformization on Artin-Schreier and purely inseparable coverings in [CP08]; we name this as context only.

- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983), 109-124. Used: Théorème 2.4 (page 117), Proposition 1.5 (page 112) and the definition of "différentiellement libre" in 1.1, in Theorem 7.7.8, Proposition 7.7.9 and Remark 7.7.10.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868 (version 2). Used: Theorem 1.1, quoted in Theorem 7.7.19, through Theorem 7.7.18.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv:0905.2191 (version 2); Lecture Notes in Math. 2270. Used: Corollary 0.4, quoted in Theorem 7.7.20, through Theorem 7.7.18.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Named as context in Remark 7.7.23. Not read for this section.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Named as context in Remark 7.7.23. Not read for this section.
- [Tem13] and [KK05]: through Theorem 7.4.19, in Corollary 7.7.16.
- [Kuh10]: Theorem 7.5.11 quotes it. Corollary 7.7.16 does not need it, since Theorem 7.5.30 uses Corollary 5.12.4, part 1, in its place.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and the extension of valuations, through Sections 7.4 and 6.12.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 20.3 (regular local rings are factorial) in Lemma 7.7.6, and Theorems 8.4 and 29.4 through Proposition 6.12.4 and Lemma 6.12.3.
