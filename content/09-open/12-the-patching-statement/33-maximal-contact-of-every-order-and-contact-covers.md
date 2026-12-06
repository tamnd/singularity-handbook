---
title: Maximal contact of every order and contact covers
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [Gir75, Cut09, CPS26, Nar83, Kol07, EGA4, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Maximal contact of every order and contact covers

Section 12.21 works out the route of small multiplicity. A marked ideal $(I, m)$ on a regular 4-fold with $m < p$ has local hypersurfaces of maximal contact, and these persist under admissible blowups. Theorem 12.21.22 then gives weak principalization, given [Cut09, Theorem 5.6], under a gluing condition: at the start of each stage the cosupport is finite or has one global maximal contact. Two questions remain. First, which steps of Section 12.21 really need $m < p$? Second, is one global hypersurface the right gluing condition, or can several hypersurfaces share the work?

This section answers the first question completely and the second one partly. The proof of Giraud's lemma in Section 12.21 goes by induction on the order $j$ of the operators, through the identity $D^j = D^1(D^{j-1})$, and this identity fails for $j \ge p$. So Lemma 12.21.11 is stated there only for $j < p$. But the lemma itself holds for every order and every $p$. This is a classical result of Giraud [Gir75]. We give a full proof with the Taylor map, in which no integer is inverted. As a consequence, the bound $m < p$ in Section 12.21 is used only to produce local maximal contacts. Once the contacts are given, every other step works for every marking.

For the second question we define a contact cover: finitely many global hypersurfaces $H_1, \dots, H_r$, each one a maximal contact on an open set $U_j$, with the $U_j$ covering the cosupport and the $H_j$ in simple normal crossings with each other at the cosupport. We show that a contact cover is enough to clear a stage, and we can treat the hypersurfaces one at a time, with no gluing and no canonicity. We then show where contact covers can fail, and we test the definition on the case (R) pair. The main results are these.

1. Theorem 12.33.3 (Giraud's lemma for every order [Gir75]). For an admissible blowup of a marked ideal $(I, m)$, $I_F^{-(m-j)} \sigma^* D^j(I) \subseteq D^j(I_1)$ for all $0 \le j \le m$, in every characteristic.
2. Corollary 12.33.5 (persistence of maximal contact for every marking). A maximal contact persists through an admissible blowup, with no condition $m < p$.
3. Corollary 12.33.6 (where $m < p$ is used). In Section 12.21 the bound $m < p$ is used only to produce local maximal contacts (Proposition 12.21.10), and in Lemma 12.21.17 only in its finite case.
4. Theorem 12.33.12 (one stage with a contact cover). If the cosupport of $(J, a)$ at the maximal order $a$ has a contact cover, then a finite sequence of admissible blowups clears it, for every $a$, given Theorem 12.21.7.
5. Corollary 12.33.13 (Theorems 12.21.22 and 12.21.19 with contact covers). The gluing condition of these theorems can be replaced by contact covers, and in Theorem 12.21.22 the bound $\operatorname{ord} I' < p$ can be dropped, provided the contacts are given.
6. Example 12.33.16 and Question 12.33.17 (contact covers need not exist). For $a \ge p$ there can be no maximal contact at all. For $a < p$ the existence of a contact cover is open.
7. Proposition 12.33.23 and Remark 12.33.24 (a test case). For the smallest case (R) pair $(F, xy)$, the candidate divisors fail at stage 1 (Proposition 12.33.19). A member of the pencil of the ideal is a maximal contact off the origin (Proposition 12.33.22), and the question at stage 1 reduces to the fibre over the origin (Proposition 12.33.23). A computation [C] finds a member that is a global maximal contact at stage 1 for $p = 7, 11, 13, 17, 19, 23, 29, 31$.

The idea of Theorem 12.33.12 is simple. On $H_1$ we run the 3-dimensional resolution of the coefficient ideal (Theorem 12.21.7). This clears the cosupport over $U_1$. Every later center lies in the cosupport, so it does not meet the preimage of $U_1$ again, and the cosupport stays empty there. Then we do the same on $H_2$, and so on. The price is the normal crossings condition: the run on $H_1$ must keep $H_2, \dots, H_r$ regular and in normal crossings, so the run on $H_1$ must respect them as a boundary.

We say which parts are proved and which parts use citations. Theorem 12.33.3 and Corollaries 12.33.5 and 12.33.6 are proved here by hand and use no citation beyond standard facts. Theorem 12.33.12 and Corollary 12.33.13 are proved here, given Theorem 12.21.7, that is, given [Cut09, Theorem 5.6], as Theorem 12.21.22 is. The facts on the case (R) pair are proved by hand, except Remark 12.33.24, which is a computation. K1 for the case (R) pair is already Theorem 12.25.18, and Remark 12.33.25 explains why this section adds nothing to it.

### Conventions

We use the conventions of Section 12.21. Throughout, $k$ is an algebraically closed field of characteristic $p > 0$, and a regular variety $W$ over $k$ is smooth over $k$. For a coherent ideal $I$ on $W$ we write $D^j(I)$ for the ideal generated by the $D(f)$, with $D$ a local section of the sheaf $\mathcal{D}^j$ of differential operators of order at most $j$ and $f$ a local section of $I$. If $x_1, \dots, x_n$ are étale coordinates on an open set, then $\mathcal{D}^j$ is free there on the Hasse derivatives $\partial^{(\beta)}$ with $|\beta| \le j$ [EGA4, 16.11], the Hasse derivatives satisfy the Leibniz rule, and $D^j(I)$ is generated by the $\partial^{(\beta)} f_l$ with $|\beta| \le j$ and $f_l$ generators of $I$. We use the facts (D1) to (D4) of Section 12.21. In particular, $\operatorname{Sing}(I, m) = V(D^{m-1}(I))$ by (D1). The fact (D2), $D^j(I) = D^1(D^{j-1}(I))$, holds only for $1 \le j < p$.

A marked ideal is a pair $(I, m)$ with $m \ge 1$. An admissible blowup $\sigma \colon W_1 \to W$ for $(I, m)$ is the blowup along a regular closed subscheme $C \subseteq \operatorname{Sing}(I, m)$, with exceptional divisor $F = \sigma^{-1}(C)$ and controlled transform $I_1 = I_F^{-m} \sigma^* I$. If $C$ has codimension 1, then $\sigma$ is the identity, $F = C$, and the strict transform of a divisor that has $C$ as a component is the divisor with this component removed. In particular the strict transform of a component equal to $C$ is empty. A boundary is an snc divisor $E$, and a center has normal crossings with $E$ if there is a regular system of parameters at each of its points in which the center is a coordinate subspace and the components of $E$ are coordinate hyperplanes. A maximal contact at $q \in \operatorname{Sing}(I, m)$ is a regular closed hypersurface $H$ of an open neighborhood of $q$ with $H = V(u)$ near $q$, $u \in D^{m-1}(I)$ and $\operatorname{ord}_q u = 1$. For $q \in \operatorname{Sing}(I, m)$ we write $\tau(q)$ for the dimension of the image of $D^{m-1}(I)_q$ in $\mathfrak{m}_q / \mathfrak{m}_q^2$. So $q$ has a maximal contact if and only if $\tau(q) \ge 1$.

### Hasse derivatives and the Taylor map

In characteristic 0 the Taylor formula $f(x + X) = \sum_\beta \partial^\beta f(x) X^\beta / \beta!$ divides by $\beta!$. In characteristic $p$ we cannot divide, but the coefficients of $f(x + X)$ still make sense, and they are the Hasse derivatives. The key point of this section is that the map $f \mapsto f(x + X)$ is a ring homomorphism, and that a ring homomorphism out of a ring with étale coordinates is fixed by its values on the coordinates. This replaces every computation with derivations by one identity of ring maps.

**Lemma 12.33.1 (the Taylor map).** Let $W'$ be an affine regular variety over $k$ with étale coordinates $x_1, \dots, x_n$, that is, the map $k[x_1, \dots, x_n] \to \mathcal{O} = \mathcal{O}(W')$ is étale. Let $X = (X_1, \dots, X_n)$ be new variables.

1. The map $\Theta \colon \mathcal{O} \to \mathcal{O}[[X]]$, $\Theta(g) = \sum_\beta \partial^{(\beta)}(g) X^\beta$, is a homomorphism of $k$-algebras. It sends $x_i$ to $x_i + X_i$, and it reduces to the identity modulo $(X)$.
2. Let $A$ be a $k$-algebra and $N \subseteq A$ an ideal such that $A$ is complete and separated for the $N$-adic topology. Let $\varphi, \varphi' \colon \mathcal{O} \to A$ be homomorphisms of $k$-algebras that agree on $k[x_1, \dots, x_n]$ and agree modulo $N$. Then $\varphi = \varphi'$.
3. In particular, $\Theta$ is the only homomorphism $\mathcal{O} \to \mathcal{O}[[X]]$ of $k$-algebras that sends each $x_i$ to $x_i + X_i$ and reduces to the identity modulo $(X)$.

Lean: none.

Status: proved here.

*Proof.* (1) The map $\Theta$ is $k$-linear. The Leibniz rule $\partial^{(\beta)}(gh) = \sum_{\gamma + \delta = \beta} \partial^{(\gamma)}(g) \, \partial^{(\delta)}(h)$ says that $\Theta(gh) = \Theta(g) \Theta(h)$, and $\Theta(1) = 1$ because $\partial^{(\beta)}(1) = 0$ for $\beta \ne 0$. In the completion at a point, $\partial^{(\beta)} x^\gamma = \binom{\gamma}{\beta} x^{\gamma - \beta}$, so $\partial^{(0)} x_i = x_i$, $\partial^{(e_i)} x_i = 1$, and all other $\partial^{(\beta)} x_i$ are 0. So $\Theta(x_i) = x_i + X_i$. The coefficient of $X^0$ is $\partial^{(0)} g = g$.

(2) An étale map is formally étale [EGA4, 17.1.1 and 17.3.1]. We show by induction on $n \ge 1$ that $\varphi \equiv \varphi'$ modulo $N^n$. For $n = 1$ this is the hypothesis. Assume it for $n$. Make $B = A / N^{n+1}$ into a $k[x]$-algebra through the common restriction of $\varphi$ and $\varphi'$ to $k[x]$. The ideal $N^n / N^{n+1}$ of $B$ has square zero, and the two maps $\mathcal{O} \to B$ induced by $\varphi$ and $\varphi'$ are homomorphisms of $k[x]$-algebras with the same composite $\mathcal{O} \to A / N^n$. Since $k[x] \to \mathcal{O}$ is formally étale, there is only one such lift, so $\varphi \equiv \varphi'$ modulo $N^{n+1}$. So $\varphi(g) - \varphi'(g)$ lies in $\bigcap_n N^n = 0$ for each $g$.

(3) Apply part 2 with $A = \mathcal{O}[[X]]$ and $N = (X)$. $\square$

So the Hasse derivatives of $\mathcal{O}$ are the coefficients of the unique "substitution $x \mapsto x + X$". We use part 2 with rings $A$ that are not of the form $\mathcal{O}[[X]]$.

**Example 12.33.2 (the $p$-th power).** Let $\mathcal{O} = k[x]$. Then $\Theta(x^p) = (x + X)^p = x^p + X^p$. So $\partial^{(i)}(x^p) = 0$ for $1 \le i \le p - 1$, and $\partial^{(p)}(x^p) = 1$. In particular, $D^{p-1}((x^p)) = (x^p)$ and $D^1(D^{p-1}((x^p))) = (x^p)$, while $D^p((x^p)) = (1)$. So (D2) fails for $j = p$. An induction on $j$ that goes through (D2) cannot pass the order $p$, even though the operator $\partial^{(p)}$ of order $p$ is perfectly well behaved.

### Giraud's lemma for every order

**Theorem 12.33.3 (Giraud's lemma for every order).** Let $W$ be a regular variety over $k$, let $(I, m)$ be a marked ideal on $W$, and let $\sigma \colon W_1 \to W$ be an admissible blowup along $C \subseteq \operatorname{Sing}(I, m)$, of any codimension $c \ge 1$, with exceptional divisor $F$ and controlled transform $I_1$. Then for every $j$ with $0 \le j \le m$,
$$I_F^{-(m-j)} \sigma^* D^j(I) \subseteq D^j(I_1).$$
There is no condition on $p$, on $m$ or on $j$.

Lean: none.

Status: proved here. The statement is due to Giraud [Gir75]. Lemma 12.21.11 is the case $j \le m - 1$, $j < p$. The proof below with the Taylor map is a complete proof of this known result.

*Proof.* Off $F$ the map $\sigma$ is an isomorphism and $I_1 = I$, so there is nothing to prove there. Let $q \in C$. By (D1) and Lemma 12.21.4, part 1, every $f \in I$ lies in $I_C^m$ near $C$, and the computation below shows that $\sigma^* D^j(I) \subseteq I_F^{m-j}$, so the left side is an ideal.

Choose a regular system of parameters $x_1, \dots, x_c, y_1, \dots, y_s$ of $W$ at $q$ with $C = V(x_1, \dots, x_c)$ near $q$. There is an affine integral open neighborhood $W'$ of $q$ on which these functions are étale coordinates, $C \cap W' = V(x)$, and $I \subseteq I_C^m$. Put $\mathcal{O} = \mathcal{O}(W')$. The preimage $\sigma^{-1}(W')$ is covered by the charts of $x_1, \dots, x_c$. By symmetry we treat the chart $W'_1$ of $x_1$. Put $e = x_1$ and $t_i = x_i / x_1$ for $2 \le i \le c$. If $c = 1$ there are no $t_i$, and $W'_1 = W'$. The chart $W'_1$ is the base change of a chart of the blowup of $\mathbb{A}^{c+s}_k$ along a coordinate subspace by the étale map $W' \to \mathbb{A}^{c+s}_k$ [Stacks, Tag 0805]. So $e, t_2, \dots, t_c, y_1, \dots, y_s$ are étale coordinates on the affine integral scheme $W'_1$, with $F = V(e)$ there, and
$$\sigma^* x_1 = e, \qquad \sigma^* x_i = e t_i \ (2 \le i \le c), \qquad \sigma^* y_l = y_l.$$
Put $\mathcal{O}_1 = \mathcal{O}(W'_1)$. Let $T_1, \dots, T_c, S_1, \dots, S_s$ be new variables, $A = \mathcal{O}_1[[T, S]]$ and $N = (T, S)$. The ring $A$ is complete and separated for the $N$-adic topology.

*Step 1 (two maps $\mathcal{O} \to A$).* Let $\Theta \colon \mathcal{O} \to \mathcal{O}[[X, Y]]$ be the Taylor map in the coordinates $(x, y)$, with Hasse derivatives $\partial^{(\alpha)}$. Apply $\sigma^*$ to the coefficients and substitute $X_i = e T_i$, $Y_l = e S_l$. This substitution is a continuous homomorphism $\mathcal{O}_1[[X, Y]] \to A$, since $e T_i$ and $e S_l$ lie in $N$. We get a homomorphism of $k$-algebras
$$\Phi \colon \mathcal{O} \to A, \qquad \Phi(g) = \sum_\alpha \sigma^*\big(\partial^{(\alpha)} g\big) \, e^{|\alpha|} (T, S)^\alpha.$$
It satisfies $\Phi(x_i) = \sigma^* x_i + e T_i$ and $\Phi(y_l) = y_l + e S_l$, and it reduces to $\sigma^*$ modulo $N$.

Let $\Theta_1 \colon \mathcal{O}_1 \to \mathcal{O}_1[[E', T', Y']]$ be the Taylor map of $\mathcal{O}_1$ in the coordinates $(e, t, y)$, with Hasse derivatives $\partial_1^{(\gamma)}$. The element $1 + T_1$ is a unit of $A$. Put
$$U_e = e T_1, \qquad U_{t_i} = \frac{T_i - t_i T_1}{1 + T_1} \ (2 \le i \le c), \qquad U_{y_l} = e S_l.$$
They lie in $N$, so the substitution $E' = U_e$, $T'_i = U_{t_i}$, $Y'_l = U_{y_l}$ is a continuous homomorphism $\mathcal{O}_1[[E', T', Y']] \to A$. Let $\psi \colon \mathcal{O}_1 \to A$ be $\Theta_1$ followed by this substitution. So $\psi(h) = \sum_\gamma \partial_1^{(\gamma)}(h) \, U^\gamma$, where $U^\gamma$ is the monomial in the $U$'s, and $\psi$ reduces to the identity modulo $N$.

*Step 2 (the identity $\Phi = \psi \circ \sigma^*$).* Both maps are homomorphisms of $k$-algebras $\mathcal{O} \to A$. On the coordinates,
$$\psi(\sigma^* x_1) = \psi(e) = e + e T_1 = \Phi(x_1),$$
$$\psi(\sigma^* x_i) = \psi(e) \psi(t_i) = e (1 + T_1) \Big(t_i + \frac{T_i - t_i T_1}{1 + T_1}\Big) = e t_i + e T_i = \Phi(x_i),$$
$$\psi(\sigma^* y_l) = y_l + e S_l = \Phi(y_l).$$
So the two maps agree on $k[x, y]$. Both reduce to $\sigma^*$ modulo $N$. By Lemma 12.33.1, part 2, $\Phi = \psi \circ \sigma^*$.

*Step 3 (comparison of coefficients).* Let $f \in I$. Since $f \in I_C^m$ on $W'$, we have $\sigma^* f = e^m f'$ with $f' \in I_1$. By Step 2,
$$\Phi(f) = \psi(e)^m \psi(f') = e^m (1 + T_1)^m \sum_\gamma \partial_1^{(\gamma)}(f') \, U^\gamma.$$
Each $U^\gamma$ is a power series in $(T, S)$ with coefficients in $\mathcal{O}_1$, and it lies in $N^{|\gamma|}$. Fix $\alpha$ and compare the coefficients of $(T, S)^\alpha$. On the left the coefficient is $e^{|\alpha|} \sigma^*(\partial^{(\alpha)} f)$. On the right only the $\gamma$ with $|\gamma| \le |\alpha|$ contribute. So
$$e^{|\alpha|} \sigma^*\big(\partial^{(\alpha)} f\big) = e^m h_\alpha, \qquad h_\alpha \in \big(\partial_1^{(\gamma)} f' : |\gamma| \le |\alpha|\big) \subseteq D^{|\alpha|}(I_1).$$
Let $|\alpha| \le j \le m$. The ring $\mathcal{O}_1$ is a domain, so we may cancel $e^{|\alpha|}$, and $\sigma^*(\partial^{(\alpha)} f) = e^{m - |\alpha|} h_\alpha$. Hence
$$e^{-(m-j)} \sigma^*\big(\partial^{(\alpha)} f\big) = e^{j - |\alpha|} h_\alpha \in D^{|\alpha|}(I_1) \subseteq D^j(I_1).$$
The elements $\partial^{(\alpha)} f$ with $f$ in a set of generators of $I$ and $|\alpha| \le j$ generate $D^j(I)$ on $W'$. So $I_F^{-(m-j)} \sigma^* D^j(I) \subseteq D^j(I_1)$ on the chart $W'_1$, and by symmetry on each chart over $W'$. $\square$

No integer is inverted in this proof. The only inputs are the Taylor maps, which exist in every characteristic by the Leibniz rule, and formal étaleness. The case $j = 1$ is the computation with derivations in the proof of Lemma 12.21.11. The point is that we do not need (D2) to pass from $j - 1$ to $j$.

**Example 12.33.4 (an order beyond $p$).** Let $W = \mathbb{A}^2_k$ with coordinates $x, y$, let $I = (x^p y)$ and $m = p + 1$. On $V(x)$ minus the origin the order of $I$ is $p$, and on $V(y)$ minus the origin it is 1, so $\operatorname{Sing}(I, p + 1)$ is the origin. Blow up the origin. In the chart of $y$, with $y = e$ and $x = e s$, we get $\sigma^*(x^p y) = e^{p+1} s^p$, so $I_1 = (s^p)$. Take $j = p = m - 1$ and $\alpha = (p, 0)$. Then $\partial^{(\alpha)}(x^p y) = y$, and $e^{-1} \sigma^* y = 1$. Theorem 12.33.3 says that $1 \in D^p(I_1)$, and indeed $\partial_s^{(p)} s^p = 1$. So $\operatorname{Sing}(I_1, p + 1)$ is empty in this chart. But $D^1(D^{p-1}(I_1)) = D^1((s^p)) = (s^p)$ by Example 12.33.2. So the induction through (D2) gives only $e^{-1} \sigma^* D^p(I) \subseteq (s^p)$ at best, which is false. In the chart of $x$, with $x = e$ and $y = e t$, we get $I_1 = (t)$, and $D^1(I_1) = (1)$.

### Persistence of maximal contact for every marking

**Corollary 12.33.5 (persistence of maximal contact).** Let $(I, m)$ be a marked ideal on a regular variety $W$ over $k$, let $U \subseteq W$ be open, and let $H$ be a closed hypersurface of $U$ with $I_H \subseteq D^{m-1}(I)$ on $U$. Let $\sigma \colon W_1 \to W$ be an admissible blowup along $C$, and assume that $H$ is regular at each point of $C \cap U$.

1. If $C$ has codimension at least 2 in $W$, then $C \cap U \subseteq H$, $\sigma^* I_H = I_F I_{H_1}$ on $\sigma^{-1}(U)$ with $H_1$ the strict transform of $H$, $I_{H_1} \subseteq D^{m-1}(I_1)$ on $\sigma^{-1}(U)$, and $\operatorname{Sing}(I_1, m) \cap \sigma^{-1}(U) \subseteq H_1$. The hypersurface $H_1$ is regular at each point over $C \cap U$, so it is a maximal contact at each point of $\operatorname{Sing}(I_1, m) \cap \sigma^{-1}(U)$ at which $H_1$ is regular.
2. If $C$ has codimension 1, then $H = C$ near $C \cap U$, and $D^{m-1}(I_1) = (1)$ near $C \cap U$.

There is no condition $m < p$, and $H$ need be regular only along the center.

Lean: none.

Status: proved here.

*Proof.* On $U$ we have $C \subseteq \operatorname{Sing}(I, m) = V(D^{m-1}(I)) \subseteq V(I_H) = H$ by (D1). Off $C$ nothing changes, so let $q \in C \cap U$, and let $H = V(u)$ near $q$. Since $H$ is regular at $q$, $\operatorname{ord}_q u = 1$, and $u \in I_{C, q}$. Let $x_1, \dots, x_c$ be part of a regular system of parameters at $q$ that generates $I_{C, q}$. Write $u = \sum_i a_i x_i$. Some $a_i(q) \ne 0$, since otherwise $u \in \mathfrak{m}_q I_C \subseteq \mathfrak{m}_q^2$. Renumber so that $a_1(q) \ne 0$, and replace $x_1$ by $u$.

(2) If $c = 1$, then $u$ generates $I_C = I_F$ near $q$, and $H = C$ near $q$. Theorem 12.33.3 with $j = m - 1$ gives $u^{-1} \sigma^* u = 1 \in D^{m-1}(I_1)$ near $q$.

(1) Let $c \ge 2$. In the chart of $x_1 = u$ the same argument gives $1 \in D^{m-1}(I_1)$, so $\operatorname{Sing}(I_1, m)$ misses this chart. In the chart of $x_l$ with $2 \le l \le c$, with $x_l$ the equation of $F$, we have $\sigma^* u = x_l \cdot (x_1 / x_l)$, so $I_F^{-1} \sigma^* I_H = (x_1 / x_l)$, which is the ideal of the strict transform $H_1$ in this chart (Volume 2, Lemma 2.2.2). The strict transform does not meet the part of the chart of $x_1$ outside the other charts, and there $I_F^{-1} \sigma^* I_H = (1)$. So $\sigma^* I_H = I_F I_{H_1}$ near the fibre over $q$. Theorem 12.33.3 with $j = m - 1$ gives
$$I_{H_1} = I_F^{-1} \sigma^* I_H \subseteq I_F^{-1} \sigma^* D^{m-1}(I) \subseteq D^{m-1}(I_1).$$
By (D1), $\operatorname{Sing}(I_1, m) \subseteq V(I_{H_1}) = H_1$ over a neighborhood of $q$. In the chart of $x_l$ the strict transform is the coordinate hyperplane $V(x_1 / x_l)$, so it is regular at each point over $q$. A local equation of $H_1$ at a regular point has order 1 and lies in $D^{m-1}(I_1)$. $\square$

Lemma 12.21.11 states the persistence for a maximal contact $H$ at a point, for $m < p$. Corollary 12.33.5 removes the bound. It also asks only that $H$ be regular along the center, and we use this in the proof of Theorem 12.33.12, where the hypersurfaces are regular only at the points of the cosupport.

**Corollary 12.33.6 (where $m < p$ is used).** In Section 12.21 the following hold for every marking $m \ge 1$.

1. Lemma 12.21.11, for all $0 \le j \le m$ and every $c \ge 1$ (Theorem 12.33.3 and Corollary 12.33.5).
2. Proposition 12.21.12, parts 2 and 3.
3. Lemma 12.21.20, part 1. Part 2 of Lemma 12.21.20 never used $m < p$.
4. Proposition 12.21.15 and Lemma 12.21.16, parts 1 and 2, once the local maximal contacts $H_q$ (for Proposition 12.21.15 and Lemma 12.21.16, part 2) or the global maximal contact (for Lemma 12.21.16, part 1) are given as hypotheses.
5. Lemma 12.21.17, under its hypothesis $\dim \Sigma_t < t$ for each $t$, which includes $\Sigma_0 = \emptyset$.

So in Section 12.21 the bound $m < p$ is used only to produce local maximal contacts, by Proposition 12.21.10. This includes the finite case of Lemma 12.21.17, in which $\Sigma_0 = \emptyset$ comes from Proposition 12.21.10, and the start of each stage in Theorems 12.21.19 and 12.21.22. The fact (D2) is used only in the proof of Lemma 12.21.11.

Lean: none.

Status: proved here, by inspection of the proofs of Section 12.21.

*Proof.* We go through the uses of the bound. The proof of Lemma 12.21.11 uses (D2) for $2 \le j \le m - 1$, and this is the only use of (D2) in Section 12.21. Theorem 12.33.3 and Corollary 12.33.5 prove the lemma without it. Proposition 12.21.12, part 2, uses $m < p$ only through Lemma 12.21.11: once for $(I_i, m)$ with $j \le m - 1$, and once on $Z_i$ for the marked ideal $(T^{(j)}_i, m - j)$ with the operator order $|a| - j \le m - j - 1$. In both uses the operator order is less than the marking, which is all that Theorem 12.33.3 needs. Part 3 uses Lemma 12.21.11 with $j = m - 1$ and part 2. Lemma 12.21.20, part 1, uses Lemma 12.21.11 for $j$ and for $m - 1$. Part 2 uses only the Taylor formula and Lemma 6.3.4 of Volume 1. The proofs of Proposition 12.21.15 and Lemma 12.21.16 use $m < p$ only through Lemma 12.21.11 (the last part, and the case $c = 1$) and Proposition 12.21.12, parts 2 and 3. The proof of Lemma 12.21.17 uses $m < p$ only in its sentence on finite $\Sigma$, through Proposition 12.21.10. Proposition 12.21.10 itself needs $m < p$: by Example 12.33.2, $D^{p-1}((x^p))$ has no element of order 1 at the origin. In the proofs of Theorems 12.21.19 and 12.21.22 the bound is used to get the local maximal contacts at the start of each stage, by Proposition 12.21.10, and to apply the lemmas above. For hypersurfaces these proofs also use Corollary 12.21.5, which is characteristic free. $\square$

Corollary 12.33.6 is a statement about proofs, so we say exactly what it does not claim. It does not say that a marked ideal with $m \ge p$ has local maximal contacts. Example 12.33.16 shows that it can have none. It says that once the contacts are given, the rest of the machinery of Section 12.21 does not see the characteristic.

We also need one fact about blowups at the maximal order.

**Lemma 12.33.7 (blowups at the maximal order).** Let $J$ be a nonzero ideal on a regular variety $W$ over $k$, let $a = \max_q \operatorname{ord}_q J$, and let $\sigma \colon W_1 \to W$ be an admissible blowup for $(J, a)$ along $C$, with controlled transform $J_1$.

1. $\max_{q'} \operatorname{ord}_{q'} J_1 \le a$, and $\operatorname{Sing}(J_1, a) \subseteq \sigma^{-1}(\operatorname{Sing}(J, a))$.
2. If $\operatorname{Sing}(J, a)$ has no irreducible component of codimension 1 in $W$, then neither has $\operatorname{Sing}(J_1, a)$ in $W_1$.

Lean: none.

Status: proved here.

*Proof.* (1) Every point of $C$ has order exactly $a$, because $C \subseteq \operatorname{Sing}(J, a)$ and $a$ is the maximum. So Lemma 12.21.4, part 2, gives $\operatorname{ord} J_1 \le a$ at each point of $F$. Off $F$ the map $\sigma$ is an isomorphism and $J_1 = J$. This also gives the second claim.

(2) Let $D'$ be an irreducible component of $\operatorname{Sing}(J_1, a)$ of codimension 1. By Lemma 12.21.4, part 3, applied to each connected component $C_0$ of $C$, $J_1 \not\subseteq I_{F_0}$ with $F_0 = \sigma^{-1}(C_0)$. Each component of $F$ is irreducible, because it is a projective bundle over a connected component of the regular scheme $C$. So no component of $F$ lies in $V(J_1)$, and hence none lies in $\operatorname{Sing}(J_1, a)$. So $D'$ is not contained in $F$, and $D' \setminus F$ is a nonempty open subset of $D'$. Its image is a locally closed irreducible subset of $\operatorname{Sing}(J, a) \setminus C$ of codimension 1, and its closure is an irreducible closed subset of $\operatorname{Sing}(J, a)$ of codimension 1 in $W$. Since $\operatorname{Sing}(J, a) \ne W$ on each component by (D4), this closure is an irreducible component of $\operatorname{Sing}(J, a)$, which contradicts the hypothesis. $\square$

### Contact covers

Theorem 12.21.22 asks, at the start of each stage, for one regular hypersurface that is a maximal contact at every point of the cosupport. This is a strong condition. The local maximal contacts exist when the marking is less than $p$, but they need not glue. The next definition asks for less: finitely many global hypersurfaces, each one a maximal contact on an open set, and all of them in simple normal crossings with each other at the cosupport.

We use this setting in the rest of the section. Let $k$ be algebraically closed of characteristic $p > 0$, let $W$ be a regular quasi-projective 4-fold over $k$, let $J$ be an ideal that is nonzero on each connected component of $W$, let $a = \max_q \operatorname{ord}_q J \ge 1$, and put $\Sigma = \operatorname{Sing}(J, a)$. Let $E = E^+ + E^-$ be an snc divisor, where $E^+$ and $E^-$ have no common component, and assume that $\Sigma \cap E^- = \emptyset$. A finite family of closed hypersurfaces $H_1, \dots, H_r$ and components of $E^+$ is *snc at a point* $q$ if there is a regular system of parameters $x_1, \dots, x_4$ at $q$ such that each member of the family through $q$ is $V(x_i)$ near $q$ for some $i$, with distinct members through $q$ given by distinct indices $i$.

**Definition 12.33.8 (contact cover).** In the setting above, a *contact cover* of $\Sigma$ with $E^+$ is a list of nonempty reduced closed hypersurfaces $H_1, \dots, H_r$ of $W$ and open sets $U_1, \dots, U_r$ of $W$ with these properties.

- (CC1) Each $H_j$ is regular at each point of $\Sigma \cap H_j$.
- (CC2) The divisor $B = H_1 + \dots + H_r + E^+$ is snc at each point of $\Sigma$.
- (CC3) $I_{H_j} \subseteq D^{a-1}(J)$ on $U_j$, for each $j$.
- (CC4) $\Sigma \subseteq U_1 \cup \dots \cup U_r$.

Lean: none.

Status: definition.

**Remark 12.33.9 (first properties).** (1) By (CC3) and (D1), $\Sigma \cap U_j \subseteq V(D^{a-1}(J)) \cap U_j \subseteq H_j$. So by (CC1) the hypersurface $H_j$ is a maximal contact at each point of $\Sigma \cap U_j$. (2) A GMC $(U, H)$ with $E^+$ in the sense of Definition 12.21.14 gives a contact cover with $r = 1$. Let $H_1$ be the closure of $H$ in $W$, and $U_1 \subseteq U$ an open neighborhood of $\Sigma$ on which $I_H \subseteq D^{a-1}(J)$. Since $H$ is closed in $U$ and $\Sigma \subseteq U$, we have $H_1 \cap U = H$ and $\Sigma \cap H_1 = \Sigma \cap H$, so (CC1) to (CC4) hold. (3) If each $H_j$ is a component of an snc divisor that contains $E^+$, for example a component of an old boundary, then (CC1) and (CC2) hold by themselves, and only (CC3) and (CC4) must be checked. This is the pattern "each point of $\Sigma$ has a boundary component that is a maximal contact there". We test it in case (R) below.

The definition puts no condition on the $H_j$ away from $\Sigma$. They may be singular there, and they may meet each other in any way. This matters, because in the proof the runs on the different $H_j$ only see a neighborhood of the cosupport.

**Proposition 12.33.10 (the $\tau$ bound).** Let $H_1, \dots, H_r$, $U_1, \dots, U_r$ be a contact cover of $\Sigma$ with $E^+$. Then for each $q \in \Sigma$,
$$\tau(q) \ge \#\{j : q \in U_j\}.$$

Lean: none.

Status: proved here.

*Proof.* Let $q \in U_j$. By Remark 12.33.9, part 1, $q \in H_j$, and a local equation $u_j$ of $H_j$ at $q$ lies in $D^{a-1}(J)_q$ by (CC3). By (CC2) the hypersurfaces $H_j$ with $q \in U_j$ are distinct members of the family through $q$, so there is a regular system of parameters in which they are distinct coordinate hyperplanes. So the classes of the $u_j$ in $\mathfrak{m}_q / \mathfrak{m}_q^2$ are linearly independent, and they lie in the image of $D^{a-1}(J)_q$. $\square$

**Corollary 12.33.11 (the locus $\tau = 1$).** Let $\Sigma^{(1)} = \{q \in \Sigma : \tau(q) = 1\}$, and let $H_1, \dots, H_r$, $U_1, \dots, U_r$ be a contact cover of $\Sigma$ with $E^+$. Then each point of $\Sigma^{(1)}$ lies in exactly one $U_j$, and each connected component of $\Sigma^{(1)}$ lies in one $U_j$. So on each connected component of $\Sigma^{(1)}$ one global hypersurface $H_j$ is a maximal contact at every point. If $\tau = 1$ on all of $\Sigma$, then the sets $\Sigma \cap U_j$ are open and closed in $\Sigma$, and the contact cover is a GMC on each of them.

Lean: none.

Status: proved here.

*Proof.* By (CC4) each point of $\Sigma^{(1)}$ lies in some $U_j$, and by Proposition 12.33.10 in at most one. So the sets $\Sigma^{(1)} \cap U_j$ are open in $\Sigma^{(1)}$, pairwise disjoint, and cover $\Sigma^{(1)}$. Each of them is the complement of the union of the others, so it is also closed in $\Sigma^{(1)}$. A connected set that meets one of them lies in it. The last claim is the case $\Sigma^{(1)} = \Sigma$, with Remark 12.33.9, part 1. $\square$

So a contact cover gains over a GMC only at the points where $\tau \ge 2$. There two transversal maximal contacts may share a point. This is the case for the boundary components in Section 12.21, and it is the case we have in mind.

### One stage with a contact cover

**Theorem 12.33.12 (one stage with a contact cover).** In the setting of Definition 12.33.8, assume that $\Sigma$ has a contact cover $H_1, \dots, H_r$, $U_1, \dots, U_r$ with $E^+$. Then there is a finite sequence of admissible blowups $W_N \to \dots \to W_0 = W$ for $(J, a)$ with these properties.

1. Each center $C_i$ is a regular closed subscheme of $W_i$ with $C_i \subseteq \operatorname{Sing}(J_i, a)$, it has normal crossings with $E_i = E^+_i + E^-_i$, and it lies over $\Sigma$ and misses $E^-_i$. Here $J_{i+1}$ is the controlled transform of $J_i$, $E^-_{i+1}$ is the strict transform of $E^-_i$, and $E^+_{i+1}$ is the strict transform of $E^+_i$ plus the exceptional divisor.
2. The center $C_0$ may have codimension 1. All other centers have codimension at least 2.
3. $\operatorname{Sing}(J_N, a) = \emptyset$.

There is no condition on $a$ and $p$.

Lean: none.

Status: proved here, given Theorem 12.21.7, that is, given [Cut09, Theorem 5.6].

*Proof.* We write $\Sigma_i = \operatorname{Sing}(J_i, a)$. Each center will lie in $\Sigma_i$. By Lemma 12.33.7, part 1, $a$ stays the maximal order of $J_i$ (or $\Sigma_i$ is empty), and $\Sigma_{i+1}$ lies over $\Sigma_i$, hence over $\Sigma$. The strict transform of $E^-$ lies over $E^-$, which misses $\Sigma$, so $\Sigma_i \cap E^-_i = \emptyset$ for all $i$. So every center misses $E^-_i$, and normal crossings with $E_i$ means normal crossings with $E^+_i$.

*Step 0 (the components of codimension 1).* Let $\Sigma^1$ be the union of the irreducible components of $\Sigma$ of codimension 1 in $W$. Let $D$ be such a component and $q \in D$. Choose $j$ with $q \in U_j$. Near $q$ we have $\Sigma \subseteq H_j$ by Remark 12.33.9, and $H_j$ is regular at $q$ by (CC1), so $H_j$ is irreducible near $q$. The set $D$ has dimension 3 and lies in $H_j$ near $q$, so $D = H_j$ near $q$, and $\Sigma = D$ near $q$. So the components of $\Sigma^1$ are regular and pairwise disjoint, and $\Sigma^1$ is open and closed in $\Sigma$. In particular $\Sigma^1$ is closed in $W$. By (CC2) it has normal crossings with $E^+$, since near $q$ it is the member $H_j$ of a family that is snc at $q$. Blow up $\Sigma^1$. This is the identity, with exceptional divisor $F = \Sigma^1$. By Corollary 12.33.5, part 2, applied to $H_j$ on $U_j$, we get $D^{a-1}(J_1) = (1)$ near $\Sigma^1$. So $\Sigma_1 = \Sigma \setminus \Sigma^1$, which is closed and has no component of codimension 1. By the convention on centers of codimension 1, the strict transform of $H_j$ is $H_j$ with the components that lie in $\Sigma^1$ removed, and $F$ enters $E^+_1$. So $B$ stays reduced. Replace $U_j$ by $U_j \setminus \Sigma^1$, and drop the $H_j$ that become empty. Near $\Sigma_1$ nothing has changed, so we again have a contact cover of $\Sigma_1$ with $E^+_1$. If $\Sigma^1 = \emptyset$ we skip this step.

From now on $\Sigma_i$ has no irreducible component of codimension 1, for every $i$, by Lemma 12.33.7, part 2.

*The invariants.* We treat $H_1, \dots, H_r$ in this order. Write $W'$, $J'$, $\Sigma'$, $E^{+\prime}$ for the current data, $H'_l$ for the strict transform of $H_l$, $U'_l$ for the preimage of $U_l$, and $B' = H'_1 + \dots + H'_r + E^{+\prime}$. We keep these four properties.

- (I1) $B'$ is snc at each point of $\Sigma'$. In particular each $H'_l$ is regular at the points of $\Sigma' \cap H'_l$.
- (I2) For each $l$, $I_{H'_l} \subseteq D^{a-1}(J')$ on $U'_l$.
- (I3) $\Sigma'$ lies over $\Sigma$.
- (I4) For each $l$ already treated, $\Sigma' \cap U'_l = \emptyset$.

After Step 0, (I1) to (I3) are (CC1) to (CC3), and (I4) is empty.

*Step $j$ (the run on $H_j$).* Let $V$ be the set of points of $H'_j$ at which $H'_j$ is regular and $B'$ is snc. It is open in $H'_j$, and it contains $\Sigma' \cap H'_j$ by (I1). Remove from $V$ its connected components that miss $\Sigma'$. They are open and closed in $V$, so the new $V$ is still open in $H'_j$. Then $V$ is a regular quasi-projective scheme of pure dimension 3, and the restriction $B_V$ of $B' - H'_j$ to $V$ is an snc divisor on $V$. The scheme $V$ is not closed in $W'$, so we work on the open set
$$W'' = W' \setminus (H'_j \setminus V).$$
The set $H'_j \setminus V$ is closed in $H'_j$, hence in $W'$, so $W''$ is open. It contains $V$ as a regular closed hypersurface, and it contains $\Sigma' \cap U'_j$, because $\Sigma' \cap U'_j \subseteq \Sigma' \cap H'_j \subseteq V$ by (I2), (D1) and (I1).

By Corollary 12.33.6, Proposition 12.21.12 holds for every marking. Let $C_V(J')$ be the coefficient ideal of Proposition 12.21.12 for $Z = V$ in $W''$, with the marking $a!$. It is nonzero on each component $V_c$ of $V$. Otherwise $\operatorname{Sing}(C_V(J'), a!)$ contains $V_c$, so $V_c \subseteq \Sigma'$ by Proposition 12.21.12, part 1. Then the closure of $V_c$ in $W'$ is an irreducible closed subset of $\Sigma'$ of codimension 1, and $\Sigma'$ would have a component of codimension 1. Apply Theorem 12.21.7 to $(V, C_V(J'), a!, B_V)$. It gives blowups $V_{n+1} \to V_n$ along centers $C_n \subseteq \operatorname{Sing}(C_V(J')_n, a!)$ that have normal crossings with the transform $B_{V, n}$ of $B_V$, and at the end $\operatorname{Sing}(C_V(J')_{N'}, a!) = \emptyset$.

We blow up $W'_n$ along the same centers, and we check by induction on $n$ that this is possible and keeps (I1) to (I4). At each $n$ we use the open set $W''_n = W'_n \setminus (H'_{j,n} \setminus V_n)$, where $V_n$ is the strict transform of $V$. Since the centers lie in $V_n$, it is the preimage of $W''$.

- The centers are admissible. The controlled transforms $C_V(J')_n$ are nonzero on each component of $V_n$, so by (D4) $C_n$ contains no component of $V_n$. By Proposition 12.21.12, part 2, for every marking, $\operatorname{Sing}(C_V(J')_n, a!) = \Sigma'_n \cap V_n$. So $C_n \subseteq \Sigma'_n$, and the blowup of $W'_n$ along $C_n$ is admissible for $(J'_n, a)$. It has codimension at least 2 in $W'_n$, because it lies in the hypersurface $V_n$ and contains no component of it.
- The centers are closed in $W'_n$. The set $K_n = \Sigma'_n \cap H'_{j,n}$ is closed in $W'_n$. Its points lie over $\Sigma' \cap H'_j$ by (I3) for the run, and $\Sigma' \cap H'_j \subseteq V$, so $K_n \subseteq V_n \subseteq W''_n$. The center $C_n$ is closed in $W''_n$ and lies in $K_n$, so it is closed in $K_n$, and hence in $W'_n$.
- (I1) persists. At a point $q \in C_n$, the divisor $B'_n$ is snc by (I1). Apply Lemma 12.21.13, part 2, near $q$, with $Z = V_n$, with $u$ a local equation of $H'_{j,n}$, and with $E$ the other members of $B'_n$ through $q$, which do not contain $V_n$ near $q$. Since $C_n$ has normal crossings with $B_{V,n}$ in $V_n$, it has normal crossings with $B'_n$ in $W'_n$. So there is a regular system of parameters at $q$ in which $C_n$ is a coordinate subspace and the members of $B'_n$ through $q$ are distinct coordinate hyperplanes. In each chart of the blowup the strict transforms of the members and the new exceptional divisor $F$ are again distinct coordinate hyperplanes (Volume 2, Lemma 2.2.2, as in the proof of Lemma 12.21.13, part 1). So the new $B'$ is snc at each point over $C_n$. Off $F$ nothing changes, and $\Sigma'_{n+1}$ lies over $\Sigma'_n$. So (I1) holds again.
- The run on $V$ is the run of Theorem 12.21.7. The strict transforms of the members of $B' - H'_j$ meet $V_{n+1}$ in the strict transforms of their traces, and $F$ meets $V_{n+1}$ in the exceptional divisor of $V_{n+1} \to V_n$. So the transform of $B_V$ is the restriction of the new $B' - H'_j$. This also holds when $C_n$ has codimension 1 in $V_n$. Then $C_n$ has codimension 2 in $W'_n$, the blowup of $W'_n$ is not the identity, $V_{n+1} \to V_n$ is an isomorphism, and $F \cap V_{n+1}$ is $C_n$. A member of $B' - H'_j$ whose trace on $V_n$ is $C_n$ has a strict transform that misses $V_{n+1}$. This is the convention of Theorem 12.21.7, which puts $C_n$ into the boundary of $V$ and removes the old component.
- (I2) persists. Let $l$ be any index. Over $U'_l$ the center lies in $\Sigma'_n$, and $\Sigma'_n \cap U'_l \subseteq H'_{l,n}$ by (I2) and (D1). The hypersurface $H'_{l,n}$ is regular at the points of $\Sigma'_n \cap H'_{l,n}$ by (I1), so at the points of $C_n \cap U'_l$. The center has codimension at least 2. So Corollary 12.33.5, part 1, gives $I_{H'_{l,n+1}} \subseteq D^{a-1}(J'_{n+1})$ on $U'_{l,n+1}$.
- (I3) persists, because $\Sigma'_{n+1}$ lies over $\Sigma'_n$.
- (I4) persists. Let $l$ be already treated. Then $\Sigma'_n \cap U'_l = \emptyset$, so $C_n$ misses $U'_l$. The blowup is an isomorphism over $U'_l$, $J'$ does not change there, and $\Sigma'_{n+1} \cap U'_{l,n+1} = \emptyset$.

At the end of the run on $V$, $\operatorname{Sing}(C_V(J')_{N'}, a!) = \emptyset$, so $\Sigma'_{N'} \cap V_{N'} = \emptyset$ by Proposition 12.21.12, part 2. By (I2), (D1) and the second bullet, $\Sigma'_{N'} \cap U'_{j, N'} \subseteq K_{N'} \subseteq V_{N'}$. So $\Sigma'_{N'}$ misses $U'_{j, N'}$, and (I4) now holds for $l = j$.

*End of the proof.* After Step $r$, (I4) holds for every $l$. So the final cosupport misses the preimage of $U_1 \cup \dots \cup U_r$. By (I3) it lies over $\Sigma$, which lies in this union by (CC4). So it is empty. The centers are regular, closed, lie in the current cosupport, and have normal crossings with $E^+_i$ by (I1), since $E^+_i$ is part of $B'$. They miss $E^-_i$, as shown at the start. $\square$

The heart of the proof is invariant (I4). Once the cosupport is empty over $U_j$, every later center lies in the cosupport, so it does not meet the preimage of $U_j$. Each later blowup is then an isomorphism over the preimage of $U_j$, the controlled transform does not change there, and the cosupport stays empty there. So the runs on $H_1, \dots, H_r$ can be done one after the other, with no gluing of runs and no canonicity. The price is (CC2). The run on $H_j$ blows up centers that need not lie in $H_l$, and each $H_l$ must stay regular and stay a maximal contact over $U_l$. This is why the run on $H_j$ must respect the traces of the other $H_l$ as a boundary.

**Corollary 12.33.13 (Theorems 12.21.22 and 12.21.19 with contact covers).**

1. Let $k$, $U$ and $I = \mathcal{O}_U(-D) I'$ be as in Theorem 12.21.22, but drop the condition $\operatorname{ord}_q I' < p$. Run the stages $a = \max_q \operatorname{ord}_q I', \dots, 1$ as there. Assume that at the start of each stage one of these holds: (i) $\operatorname{Sing}(J, a)$ is finite and each of its points has a maximal contact; (ii) $\operatorname{Sing}(J, a)$ has a contact cover with $E^+ = \emptyset$. Then $\mathrm{Princ}_4^{\rm bl}$, $\mathrm{Princ}_4^{\rm w}$ and $\mathrm{Princ}_4$ hold for $(U, I)$.
2. If $a < p$, then in (i) the maximal contacts exist by Proposition 12.21.10, so finiteness is enough. If $a \ge p$, then the maximal contacts in (i) must be given. They can fail to exist (Example 12.33.16), and then neither alternative holds.
3. Let $k$, $W$, $E$ and $X$ be as in Theorem 12.21.19, with $\operatorname{mult}_q X < p$ at each point. Assume that there is a run of the scheme of Definition 12.21.14 in which, at the start of each Phase H, the set $\Sigma$ is finite or has a contact cover with the $E^+$ of that phase. Then the conclusion of Theorem 12.21.19 holds.

By Remark 12.33.9, part 2, a GMC is a contact cover, so part 1 contains Theorem 12.21.22, and part 3 contains Theorem 12.21.19.

Lean: none.

Status: proved here, given Theorem 12.21.7, that is, given [Cut09, Theorem 5.6], and for part 3 also given Corollary 12.21.8.

*Proof.* (1) In the proof of Theorem 12.21.22 the stage $a$ is used only through Lemma 12.21.16. It provides a finite sequence of admissible blowups for $(J_i, a)$ along regular closed centers $C_i \subseteq \operatorname{Sing}(J_i, a)$ that ends with $\operatorname{Sing}(J_N, a) = \emptyset$. The other steps do not use the bound $p$ or the way the stage is run: the form $I \mathcal{O}_{U_i} = \mathcal{O}(-D_i) M_i J_i$ comes from Lemma 12.21.4, part 1; the bound $\max \operatorname{ord} J_{i+1} \le a$ comes from Lemma 12.21.4, part 2; and the centers lie over $V(I')$ because they lie in $V(J_i)$. The same holds for Corollary 12.21.22A, whose proof says that the gluing condition is used only to get the centers. In case (ii), Theorem 12.33.12 with $E^- = E^+ = \emptyset$ gives such centers. Its Step 0 does not occur, because by the proof of Corollary 12.21.22A the set $V(J_i)$ has no divisorial component. In case (i), Lemma 12.21.16, part 2, gives such centers. It holds for every marking once the maximal contacts are given, by Corollary 12.33.6, part 4. The boundary is empty at the start of each stage, so $E^- = \emptyset$ and the condition $H_q + E^+$ snc is empty. (2) This is Proposition 12.21.10 and Corollary 12.33.6. (3) In the proof of Theorem 12.21.19 a Phase H is used only through Lemma 12.21.16, part 1 or part 2, to get centers $C_i \subseteq \Sigma_i$ that are regular, closed, of codimension at least 2, with normal crossings with the boundary, ending with $\Sigma_N = \emptyset$. At the start of a Phase H we have $\Sigma \cap E^- = \emptyset$ by Proposition 12.21.15. Theorem 12.33.12 gives such centers. Its Step 0 does not occur, because $\Sigma$ lies in the singular locus of the reduced hypersurface, which has codimension at least 2 in $W$ when $m \ge 2$. Phase s, the moved components and the last stage are as before. $\square$

In part 1 the bound $\operatorname{ord} I' < p$ is gone. But it has not become irrelevant. For $a < p$ the local maximal contacts are free, and one only has to make them global. For $a \ge p$ even the local contacts are part of the hypothesis.

**Remark 12.33.14 (any admissible run of a stage).** The proof of Corollary 12.33.13, part 1, shows more. In Theorem 12.21.22 and Corollary 12.21.22A, any finite sequence of admissible blowups for $(J_i, a)$ along regular closed centers $C_i \subseteq \operatorname{Sing}(J_i, a)$ that ends with $\operatorname{Sing}(J_N, a) = \emptyset$ may replace Lemma 12.21.16 in the stage $a$. Normal crossings with a boundary is not needed for this, because the boundary is empty at the start of each stage and Theorem 12.21.22 does not keep track of it. The bookkeeping $I \mathcal{O}_{U_i} = \mathcal{O}(-D_i) M_i J_i$, the bound on the order and the location of the centers over $V(I')$ do not depend on how the stage is run. We use this remark in Proposition 12.33.23, where stage 2 is run by explicit blowups.

### The 3-dimensional input

**Remark 12.33.15 (what the runs on the $H_j$ need).** On each $H_j$ the proof of Theorem 12.33.12 needs a resolution of a marked ideal on a regular quasi-projective 3-fold with three features. (1) The marking is $a!$, for the coefficient ideal $C_V(J')$. This is in general not the maximal order of $C_V(J')$, and the coefficient ideal can have order at least $p$ (Section 12.16). (2) There is an snc boundary $B_V$, made of $E^+$ and the traces of the other $H_l$, and the centers must have normal crossings with its transforms. This is what keeps the later $H_l$ regular, that is, (I1). (3) No canonicity and no compatibility with étale maps are needed, because each $H_j$ is global and the runs are never glued.

Theorem 12.21.7 supplies this, given [Cut09, Theorem 5.6]. The preprint [CPS26] alone does not. Its result in dimension at most 3 ([CPS26, Claim 3.1] in dimension 3, which gives [CPS26, Corollary 1.7]) works only at the maximal marking (Remark 12.29.27, item 4). But the proof of Theorem 12.21.7 calls Theorem 12.21.1 only at the maximal order: for $(\emptyset, E, J, V)$ with $r = \max \operatorname{ord} J$ in the case $\rho \ge a$, and for the companion ideal $K = J^{a-r} + M^r$ at its maximal order $b = r(a - r)$ in the case $\rho < a$, always with the snc boundary $E$ and with centers that have normal crossings with $E_i$. The case $\rho = 0$ is Lemma 12.21.6, and the proof checks that $b$ stays the maximal order of $K_i$ along any admissible run. So, if the centers of [CPS26] have the normal crossings property that Theorem 12.21.1 provides, the same proof with [CPS26, Claim 3.1] in place of [Cut09, Theorem 5.6] gives Theorem 12.21.7 for regular quasi-projective 3-folds over a field. We claim nothing over a more general excellent base: the proofs of Theorem 12.21.7 and of Lemma 12.21.4 work with closed points, and Section 12.21 works with quasi-projective varieties over a field throughout. This route is conditional on [CPS26], which is version 1 and not refereed, and no result of this section uses it.

### Contact covers need not exist

Theorem 12.33.12 is a real gain only if contact covers exist in cases where a GMC does not. We now show that they can fail completely when the marking is at least $p$, and we say what is open below $p$.

**Example 12.33.16 (no maximal contact at all).** Let $W = \mathbb{A}^4_k$ with coordinates $x, y, w, z$, and let $J = (f)$ with $f = x^p + y^{p+1}$. At a point with $y \ne 0$ we have $\partial_y f = (p + 1) y^p = y^p \ne 0$, so the order is at most 1. At a point with $y = 0$ and $x \ne 0$ we have $f \ne 0$. At a point of $V(x, y)$ the order is $p$. So $a = \max \operatorname{ord} J = p$ and $\Sigma = \operatorname{Sing}(J, p) = V(x, y)$. The Hasse derivatives of order at most $p - 1$ act as follows. $\partial_x^{(i)} x^p = \binom{p}{i} x^{p-i} = 0$ for $1 \le i \le p - 1$. By Lucas's theorem, $\binom{p+1}{j} \equiv \binom{1}{0} \binom{1}{j} \pmod p$ for $0 \le j \le p - 1$, so $\partial_y^{(j)} y^{p+1} = \binom{p+1}{j} y^{p+1-j}$ is nonzero only for $j = 0$ and $j = 1$, where it is $y^{p+1}$ and $y^p$. Mixed derivatives and derivatives in $w$ and $z$ kill $f$. So
$$D^{p-1}(J) = (x^p + y^{p+1}, y^p) = (x^p, y^p).$$
This ideal has order $p \ge 2$ at every point of $\Sigma$. So $\tau = 0$ on $\Sigma$, there is no maximal contact at any point of $\Sigma$, and $\Sigma$ has no contact cover. The set $\Sigma$ lies in regular hypersurfaces, for example in $V(x)$, but none of them satisfies (CC3). In the example of Narasimhan [Nar83] the failure is stronger: there the equimultiple locus of a hypersurface in characteristic 2 is not contained in any regular hypersurface near a point.

**Question 12.33.17 (contact covers below $p$).** (1) Let $W$ be a regular quasi-projective 4-fold over $k$, and let $J$ be an ideal with $a = \max \operatorname{ord} J < p$. Does $\operatorname{Sing}(J, a)$ always have a contact cover with $E^+ = \emptyset$? By Proposition 12.21.10 the local maximal contacts exist. Proposition 12.33.19 below shows only that the candidate divisors, the components of the boundary and the exceptional divisors, can fail to form one. (2) Is there a form of Theorem 12.33.12 in which $H_j$ and $H_l$ may be tangent at points of $U_j \cap U_l$, for example two maximal contacts with the same tangent hyperplane at a point with $\tau = 1$? The proof above would need the run on $H_j$ to keep $H_l$ regular when $H_l$ is not transversal to $H_j$, that is, a resolution of marked ideals on 3-folds with a boundary that is not snc. We know no such statement.

Lean: none.

Status: open.

### Case (R): the candidate divisors and a member of the pencil

We test the definitions on the pair of case (R). Let $p \ge 7$, let $W = \mathbb{A}^4_k$ with coordinates $x, y, w, z$, and put
$$F = z^p + (w^2 - y^3)^2 + x w^5, \qquad M = x^a y^b \ (a, b \ge 1), \qquad J = (F, M).$$
Put $Z = V(J)$, $X = V(F)$, $L = V(y, w, z)$, $\Gamma = V(x, z, w^2 - y^3)$ and $C_0 = V(x, y, z^p + w^4)$. The curve $\Gamma$ is the image of $t \mapsto (0, t^2, t^3, 0)$, and $C_0$ meets $L$ only at $0$. The partial derivatives are
$$F_x = w^5, \qquad F_y = -6 y^2 (w^2 - y^3), \qquad F_w = 4 w (w^2 - y^3) + 5 x w^4, \qquad F_z = 0.$$
By Proposition 12.21.24, part 1, with $e = p$, we have $\operatorname{Sing} X = L$, the order of $F$ is 4 on $L$, and it is 1 on $X \setminus L$. So $\operatorname{ord} J \le 4 < p$ at every point of $\mathbb{A}^4_k$, and the class condition of Theorem 12.21.22 holds everywhere. Only the gluing condition matters. On $L \setminus \{0\}$ the order of $J$ is $\min(4, b)$, at $0$ it is $\min(4, a + b)$, and on $Z \setminus L$ it is 1. The candidate divisors are $V(x)$, $V(y)$ and the exceptional divisors of the run.

**Example 12.33.18 (stage 4).** Let $b \ge 4$. Then $\max \operatorname{ord} J = 4$ and $\Sigma = \operatorname{Sing}(J, 4) = L$. The Hasse derivative $\partial_w^{(3)} F = 4 w + 10 x w^2 = w (4 + 10 x w)$ lies in $D^3(J)$, as in Proposition 12.21.24, part 2, since $\partial_w^{(3)}$ kills $z^p$ and $w^2 y^3$. So $V(w)$ on $U = \{4 + 10 x w \ne 0\}$ is a GMC at $L$ with $E^+ = \emptyset$. The candidates fail at $0$. At $0$ the ideal $D^3(M)$ has order $a + b - 3 \ge 2$, and the image of $D^3(F)$ in $\mathfrak{m}_0 / \mathfrak{m}_0^2$ is spanned by the class of $w$, because all other Hasse derivatives of order at most 3 of the monomials of $F$ have order at least 2 at $0$. So $\tau(0) = 1$, the tangent hyperplane of every maximal contact at $0$ is $V(w)$, and neither $V(x)$ nor $V(y)$ is a maximal contact at $0$. The divisor $V(x)$ does not contain $L$, so it fails on all of $L$. At $q \in L \setminus \{0\}$ the same computation gives the class of $w$, and $D^3(M)$ adds the class of $y$ if $b = 4$ (since $\partial_y^{(3)}(x^a y^4) = 4 x^a y$ with $x$ a unit at $q$) and nothing if $b \ge 5$. So for $b \ge 5$ we have $\tau = 1$ on all of $L$, and by Corollary 12.33.11 a contact cover is a GMC. Here the stage is covered by Theorem 12.21.22 itself, with the non-candidate $V(w)$.

**Proposition 12.33.19 (the candidates fail on $C_0 \setminus \{0\}$ at stage 1).** Let $a, b \ge 1$. Let $W_N \to \dots \to W_0 = \mathbb{A}^4_k$ be a finite sequence of admissible blowups for $(J_i, s_i)$ with markings $s_i \ge 2$, for example the stages $s \ge 2$ of Theorem 12.21.22, and let $q \in C_0 \setminus \{0\}$. Write $q = (0, 0, w_0, z_0)$ with $w_0 \ne 0$.

1. All centers lie over $\operatorname{Sing}(J, 2) \subseteq L$. So $W_N \to \mathbb{A}^4_k$ is an isomorphism over a neighborhood of $q$, $J_N = J$ near $q$, $q$ lies in the cosupport $V(J_N)$ of stage 1, and no exceptional divisor passes through $q$.
2. For the marking 1 we have $\tau(q) = 1$, and the image of $J_q$ in $\mathfrak{m}_q / \mathfrak{m}_q^2$ is spanned by $dF(q) = w_0^5 \, dx + 4 w_0^3 \, dw$.
3. Neither $V(x)$ nor $V(y)$ is a maximal contact at $q$. So no candidate divisor is a maximal contact at $q$. Every maximal contact at $q$ contains $V(J)$ near $q$, which is the union of the two surfaces $X \cap V(x)$ and $X \cap V(y)$, and each of $V(x)$ and $V(y)$ contains only one of them.

Lean: none.

Status: proved here.

*Proof.* (1) A point where $J$ has order at least 2 is a point where $F$ has order at least 2, so $\operatorname{Sing}(J, 2) \subseteq L$. Each center $C_i$ lies in $\operatorname{Sing}(J_i, s_i) \subseteq \operatorname{Sing}(J_i, 2)$. Off the exceptional divisor nothing changes, and the exceptional divisor lies over $C_i$, so $\operatorname{Sing}(J_{i+1}, 2)$ lies over $\operatorname{Sing}(J_i, 2)$. By induction all centers lie over $\operatorname{Sing}(J, 2)$, a closed set that does not contain $q$, since $C_0 \cap L = \{0\}$. (2) At $q$ the generator $M = x^a y^b$ lies in $\mathfrak{m}_q^2$, since $a + b \ge 2$. The coefficient of $dy$ in $dF(q)$ has the factor $y^2$, so $dF(q) = w_0^5 \, dx + 4 w_0^3 \, dw \ne 0$. The image of $f F + g M$ is $f(q) \, dF(q)$. (3) A maximal contact at $q$ for $(J_N, 1)$ is $V(u)$ near $q$ with $u \in D^0(J_N) = J_q$ and $\operatorname{ord}_q u = 1$. So the class of $u$ is a nonzero multiple of $dF(q)$, and $V(u) \supseteq V(J)$ near $q$. If $V(x) = V(u)$ near $q$, then $u$ is a unit times $x$, and its class is a multiple of $dx$. This is not a multiple of $dF(q)$, because $4 w_0^3 \ne 0$ (here $p \ne 2$). The same argument works for $V(y)$, because $w_0^5 \ne 0$. The exceptional divisors miss $q$ by part 1. Near $q$ we have $V(J) = V(F, xy) = (X \cap V(x)) \cup (X \cap V(y))$, and $X \cap V(y)$ is not contained in $V(x)$ near $q$, and conversely. $\square$

So, for every $a, b \ge 1$, the pattern of Remark 12.33.9, part 3, fails on the curve $C_0 \setminus \{0\}$ at stage 1. A contact cover, if there is one, must use other hypersurfaces there.

**Corollary 12.33.20 (one contact for $a, b \ge 2$).** Let $a, b \ge 2$, and consider the cosupport $\Sigma$ of stage 1 after the stages $s \ge 2$, as in Proposition 12.33.19. Then $\tau = 1$ at every point of $\Sigma$ that does not lie over $L$, and these points form a connected set, identified with $Z \setminus L$. So any contact cover of $\Sigma$ has one member $H_j$ that is a maximal contact at every point of $Z \setminus L$.

Lean: none.

Status: proved here.

*Proof.* The blowups are isomorphisms over $\mathbb{A}^4_k \setminus L$ by Proposition 12.33.19, part 1, so the points of $\Sigma$ that do not lie over $L$ form a copy of $Z \setminus L$, with $J_N = J$ there. At a point of $Z$ we have $x = 0$ or $y = 0$, so $d(x^a y^b) = a x^{a-1} y^b \, dx + b x^a y^{b-1} \, dy = 0$, since $a, b \ge 2$. On $Z \setminus L$ we have $dF \ne 0$, since $\operatorname{Sing} X = L$. So $\tau = 1$ there, as in Proposition 12.33.19, part 2.

The set $Z \setminus L$ is connected. We have $X \cap V(x) = V(x, z^p + (w^2 - y^3)^2)$ and $X \cap V(y) = V(y, z^p + w^4 + x w^5)$. A polynomial $z^p - c$ over a field of characteristic $p$ is irreducible when $c$ is not a $p$-th power. Here $c = -(w^2 - y^3)^2$ is not a $p$-th power in $k(y, w)$, and $c = -(w^4 + x w^5)$ is not a $p$-th power in $k(x, w)$. The polynomials are monic in $z$, so by Gauss's lemma they are irreducible in the polynomial rings, and both surfaces are irreducible. The set $L$ meets each of them in a proper closed subset, so the surfaces minus $L$ are irreducible, hence connected. They meet along $C_0 \setminus \{0\}$, which is not empty. So their union $Z \setminus L$ is connected. It lies in $\Sigma^{(1)}$, so it lies in one connected component of $\Sigma^{(1)}$, and Corollary 12.33.11 gives the claim. $\square$

So for $a, b \ge 2$ a contact cover gives nothing beyond a GMC on the part of $\Sigma$ that contains $Z \setminus L$. Every $s = F + g M$ with a polynomial $g$ gives a hypersurface $V(s)$ that is regular along $Z \setminus L$, since $ds = dF$ there. Whether one such $V(s)$ is regular at the points of $\Sigma$ over $L$ we do not know for these $a$ and $b$.

#### The smallest pair

Now let $a = b = 1$, so that $J = (F, xy)$. By Proposition 12.21.24, part 5, the maximal order is 2, attained only at $0$. So stage 2 has the finite cosupport $\{0\}$. Here even the candidate works: $\partial_y(xy) = x$ and $\partial_x(xy) = y$ lie in $D^1(J)$, so $V(x)$ is a GMC for stage 2. At stage 1 the hypothesis of Lemma 12.21.17 fails (Proposition 12.21.24, part 5), and by Proposition 12.33.19 the candidates fail on $C_0 \setminus \{0\}$. The way out is a hypersurface $V(\alpha F + \beta xy)$ of the pencil of $J$, with polynomial coefficients.

**Lemma 12.33.21 (the bad set of the pencil).** The set of points $q \in V(J) \setminus \{0\}$ at which $dF(q)$ and $d(xy)(q)$ are linearly dependent is $(\Gamma \cup L \cup C_0) \setminus \{0\}$. On $\Gamma \setminus \{0\}$, at the point with parameter $t \ne 0$, $dF = t^{15} \, dx$ and $d(xy) = t^2 \, dx$. On $L \setminus \{0\}$, $dF = 0$ and $d(xy) = x \, dy \ne 0$. On $C_0 \setminus \{0\}$, $d(xy) = 0$ and $dF \ne 0$.

Lean: none.

Status: proved here.

*Proof.* We have $d(xy) = y \, dx + x \, dy$ and $F_z = 0$. So the $2 \times 2$ minors of the pair $(dF, d(xy))$ are $x F_x - y F_y$, $y F_w$ and $x F_w$, up to sign, and the minors with the $z$ column are 0. Let $q \in V(F, xy)$ be a point at which these minors vanish. If $x = 0$ and $y = 0$, then $q \in C_0$. If $x = 0$ and $y \ne 0$, then $F_y = 0$ and $F_w = 0$. From $F_y = 0$ we get $w^2 = y^3$, then $F = z^p = 0$ gives $z = 0$, so $q \in \Gamma$. If $y = 0$ and $x \ne 0$, then $x F_x = x w^5 = 0$ gives $w = 0$, then $F = z^p = 0$ gives $z = 0$, so $q \in L$. Conversely, $\Gamma$, $L$ and $C_0$ lie in $V(J)$. On $\Gamma$ we have $x = 0$ and $w^2 = y^3$, so $F_y = F_w = 0$, $F_x = w^5 = t^{15}$, and $d(xy) = y \, dx = t^2 \, dx$. On $L$ we have $y = w = 0$, so $F_x = F_y = F_w = 0$ and $d(xy) = x \, dy$. On $C_0$ we have $x = y = 0$, so $d(xy) = 0$, and $dF = w^5 \, dx + 4 w^3 \, dw$, which is nonzero off $0$, because $w = 0$ on $C_0$ forces $z = 0$. $\square$

**Proposition 12.33.22 (a contact off the origin).** Let $c \in k$ with $c \ne 0$, and put
$$s_c = F + (c - w^3 y^2) \, xy.$$
Then $s_c \in J$, and $V(s_c)$ is regular at every point of $V(J) \setminus \{0\}$. So $V(s_c)$ is a maximal contact for $(J, 1)$ at every point of $V(J) \setminus \{0\}$.

Lean: none.

Status: proved here.

*Proof.* Put $g = c - w^3 y^2$. On $V(J)$ we have $xy = 0$, so $ds_c = dF + g \, d(xy)$ there. If $dF$ and $d(xy)$ are independent at $q$, then $ds_c(q) \ne 0$. Otherwise $q$ lies in the bad set of Lemma 12.33.21. On $C_0 \setminus \{0\}$, $ds_c = dF \ne 0$. On $L \setminus \{0\}$, $w = 0$, so $g = c$ and $ds_c = c x \, dy \ne 0$. On $\Gamma \setminus \{0\}$, $w^3 y^2 = t^9 t^4 = t^{13}$, so $ds_c = (t^{15} + (c - t^{13}) t^2) \, dx = c t^2 \, dx \ne 0$. A local equation of $V(s_c)$ lies in $J = D^0(J)$ and has order 1. $\square$

The correction term $w^3 y^2$ is needed. For a constant $g = c \ne 0$, $d(F + c xy) = (t^{15} + c t^2) \, dx$ on $\Gamma$, which vanishes at the points with $t^{13} = -c$. For $g = 0$, $V(F)$ is singular along $L$.

At stage 1 we need $V(s_c)$, or another member of the pencil, to be regular also at the points of the cosupport over $0$, after the stage-2 run. Every global function on $W_N$ is pulled back from $\mathbb{A}^4_k$, because $W_N$ is normal and the map is proper and birational. So its value on the fibre over $0$ is constant, and only the values $\alpha(0)$ and $\beta(0)$ of the coefficients matter there.

**Proposition 12.33.23 (reduction to the fibre over the origin).** Fix an admissible run of stage 2 for $(J, 2)$, that is, a finite sequence of admissible blowups $\sigma \colon W_N \to \mathbb{A}^4_k$ along regular closed centers $C_i \subseteq \operatorname{Sing}(J_i, 2)$ with $\operatorname{Sing}(J_N, 2) = \emptyset$, for example the run of Lemma 12.21.16, part 2, or the run of Remark 12.33.24. Near each point, $J_N$ is generated by the controlled transforms $F_N$ and $M_N$ of $F$ and $xy$, and these are determined up to a common unit.

1. The centers lie over $0$. For each $v \in V(J_N)$ we have $\tau(v) \in \{1, 2\}$. The set $\Sigma_0^{(1)}$ of the points $v \in V(J_N) \cap \sigma^{-1}(0)$ with $\tau(v) = 1$ is closed in $W_N$. For $v \in \Sigma_0^{(1)}$ there is a unique $\varphi(v) = [\alpha : \beta] \in \mathbb{P}^1(k)$ with $\alpha \, dF_N(v) + \beta \, dM_N(v) = 0$ in $\mathfrak{m}_v / \mathfrak{m}_v^2$.
2. Assume that some $[\alpha_0 : \beta_0] \in \mathbb{P}^1(k)$ is not in $\varphi(\Sigma_0^{(1)})$. Then there are polynomials $\alpha, \beta \in k[x, y, w, z]$ such that, with $s = \alpha F + \beta xy$ and $s_N$ its controlled transform, $(W_N \setminus \operatorname{Sing} V(s_N), V(s_N))$ is a GMC at $V(J_N)$ with $E^+ = \emptyset$ for stage 1. So Theorem 12.21.22, with Remark 12.33.14 for stage 2, and Corollary 12.21.22A give $\mathrm{Princ}_4^{\rm bl}$, $\mathrm{Princ}_4^{\rm w}$ and $\mathrm{Princ}_4$ for $(\mathbb{A}^4_k, J)$.

Lean: none.

Status: part 1 is proved here. Part 2 is proved here, given Theorem 12.21.7, that is, given [Cut09, Theorem 5.6], which stage 1 uses through Lemma 12.21.16, part 1.

*Proof.* (1) As in the proof of Proposition 12.33.19, part 1, the centers lie over $\operatorname{Sing}(J, 2) = \{0\}$. Let $v \in V(J_N)$. Since $\operatorname{Sing}(J_N, 2) = \emptyset$, the order of $J_N$ at $v$ is exactly 1, so some element of $J_{N, v}$ has order 1 and $\tau(v) \ge 1$. The image of $J_{N, v}$ in $\mathfrak{m}_v / \mathfrak{m}_v^2$ is spanned by $dF_N(v)$ and $dM_N(v)$, so $\tau(v) \le 2$. Near $v$ the condition $\tau \le 1$ on $V(J_N)$ is the vanishing of the $2 \times 2$ minors of the partial derivatives of $F_N$ and $M_N$ in étale coordinates, so it is closed. The fibre $\sigma^{-1}(0)$ is closed. So $\Sigma_0^{(1)}$ is closed. If $\tau(v) = 1$, the relations between $dF_N(v)$ and $dM_N(v)$ form a line in $k^2$, and a change of the common unit does not change it.

(2) We choose $s$ by cases.

- If $\alpha_0 \ne 0$ and $c = \beta_0 / \alpha_0 \ne 0$, let $s = s_c$ of Proposition 12.33.22, with $\alpha = 1$ and $\beta = c - w^3 y^2$.
- If $[\alpha_0 : \beta_0] = [1 : 0]$, let $s = F + (x + y - w^3 y^2) \, xy$. On $V(J)$, $ds = dF + (x + y - w^3 y^2) \, d(xy)$. On $\Gamma \setminus \{0\}$, $ds = (t^{15} + (t^2 - t^{13}) t^2) \, dx = t^4 \, dx$. On $L \setminus \{0\}$, $ds = x \cdot x \, dy = x^2 \, dy$. On $C_0 \setminus \{0\}$, $ds = dF$.
- If $[\alpha_0 : \beta_0] = [0 : 1]$, let $s = (w^2 - y^3) F + xy$. On $V(J)$, $ds = (w^2 - y^3) \, dF + d(xy)$. On $\Gamma \setminus \{0\}$ and on $L \setminus \{0\}$, $w^2 - y^3 = 0$, so $ds = d(xy) \ne 0$. On $C_0 \setminus \{0\}$, $ds = w^2 \, dF \ne 0$.

In each case $[\alpha(0) : \beta(0)] = [\alpha_0 : \beta_0]$. Off the bad set of Lemma 12.33.21 the differentials $dF$ and $d(xy)$ are independent, and the coefficient of one of them in $ds$ is a unit there, so $ds \ne 0$. With the values on the bad set computed above, $V(s)$ is regular at every point of $V(J) \setminus \{0\}$.

We have $s \in J$, and $J_i \subseteq I_{C_i}^2$ near $C_i$ by Lemma 12.21.4, part 1. So the controlled transforms $s_{i+1} = I_F^{-2} \sigma^* s_i$ are defined, and $s_N = \sigma^*(\alpha) F_N + \sigma^*(\beta) M_N$ near each point. It is not a function on $W_N$. It is a section of the line bundle $\mathcal{O}(\Delta)$, where $\Delta = \sum_i 2 \, G_i$ and $G_i$ is the pullback to $W_N$ of the $i$-th exceptional divisor. Its local equations differ by units, so $V(s_N)$ is a well-defined closed subscheme with $I_{V(s_N)} \subseteq J_N$.

Let $v \in V(J_N)$. If $v$ is not over $0$, then $\sigma$ is an isomorphism near $v$, and $V(s_N)$ is regular at $v$ by the choice of $s$. If $v$ is over $0$, then $\sigma^*(\alpha)(v) = \alpha(0)$ and $\sigma^*(\beta)(v) = \beta(0)$. Since $F_N(v) = M_N(v) = 0$,
$$ds_N(v) = \alpha(0) \, dF_N(v) + \beta(0) \, dM_N(v).$$
If $\tau(v) = 2$, this is nonzero because $(\alpha(0), \beta(0)) \ne 0$. If $\tau(v) = 1$, then $v \in \Sigma_0^{(1)}$, and it is nonzero because $[\alpha(0) : \beta(0)] \ne \varphi(v)$. So $V(s_N)$ is regular at every point of $V(J_N)$, and its local equations lie in $J_N = D^0(J_N)$ and have order 1 there. Put $U = W_N \setminus \operatorname{Sing} V(s_N)$. It is open and contains $V(J_N)$, and $V(s_N) \cap U$ is a regular closed hypersurface of $U$. So it is a GMC at $V(J_N)$ for $(J_N, 1)$ with $E^+ = \emptyset$. The ideal $J$ has no divisorial part, since $V(J)$ has dimension 2, so $I = J$ is as in Lemma 12.7.9 with $D = 0$. Stage 2 is the fixed run, which is allowed by Remark 12.33.14, and stage 1 has a GMC. Theorem 12.21.22 and Corollary 12.21.22A give the conclusion. $\square$

**Remark 12.33.24 (an explicit stage-2 run, a computation).** We describe one admissible run of stage 2 and a computer check that $\varphi$ takes only the values $[1 : 0]$ and $[0 : 1]$ over $0$, for $p = 7, 11, 13, 17, 19, 23, 29, 31$. The run blows up $\operatorname{Sing}(J_i, 2)$ at each step. The first three blowups can be done by hand.

- Blow up $0$. In the chart of $z$, with $x = z x'$, $y = z y'$, $w = z w'$, we get $J_1 = (z^2 F', x' y')$ with $F' = z^{p-4} + (w'^2 - z y'^3)^2 + z^2 x' w'^5$. The set $\operatorname{Sing}(J_1, 2)$ is the line $l = V(x', y')$ in the exceptional divisor. It lies in the charts of $w$ and $z$.
- Blow up $l$. In the chart of $z$, with $z = e$, $x' = e X_1$, $y' = e Y_1$, $w' = W_1$, we get $J_2 = (e^{p-4} + (W_1^2 - e^4 Y_1^3)^2 + e^3 X_1 W_1^5, \, X_1 Y_1)$. In this chart the only point of order 2 is the origin $Q$.
- Blow up $Q$. For $p \ge 11$, in the chart of $e$, with $X_1 = e a'$, $Y_1 = e b'$, $W_1 = e c'$, we get $J_3 = (e^2 [e^{p-8} + (c'^2 - e^5 b'^3)^2 + e^5 a' c'^5], \, a' b')$.

The ideal $J_3$ has the shape of $J_1$, with a factor $e^2$ in front, so the next center is again a line and then a point. The inner exponents change, and the exponent $p - 4$ drops by 4 at each level. So the run has the pattern "point, line (two charts), point, line (two charts), ...", and it ends with a chain of points. For $p = 7$ the centers are $0$, the line $l$ in its two charts, $Q$, and a chain of three points, so 7 blowups counted chart by chart. For $p = 11$ the centers are $0$, a line in two charts, $Q$, a line in two charts, a point, and a chain of three points, which is the tail of the case $p = 7$, since $p - 8 = 3$. So there are 10 chart blowups.

The program of the appendix does this run chart by chart. Each chart of each blowup is an affine space with coordinates $x, y, w, z$. In each chart the program computes $\operatorname{Sing}(J, 2) = V(F, M, \partial F, \partial M)$, where $\partial$ runs over the first partial derivatives. First partial derivatives detect the order at least 2 in every characteristic. It finds the coordinates that lie in the radical of this ideal, by the Rabinowitsch trick, and checks that all generators vanish on the coordinate subspace that they cut out. So the center is the reduced $\operatorname{Sing}(J, 2)$ of the chart, and it is a coordinate subspace. Otherwise the program stops. It never stopped. It blows up in every chart of the center, divides $F$ and $M$ by the square of the exceptional coordinate (and checks that the remainder is 0), and goes on until $\operatorname{Sing}(J, 2)$ is empty in every chart. Since every center is the whole $\operatorname{Sing}(J_i, 2)$ of its chart, the chart blowups glue to blowups of $W_i$ along regular closed centers in $\operatorname{Sing}(J_i, 2)$. So the run is an admissible run of stage 2. Gröbner bases over $\mathbb{F}_p$ decide whether an ideal is the unit ideal, and radical membership, over every field of characteristic $p$, because a field extension is faithfully flat.

In each final chart the program makes these tests, with $F_N$, $M_N$ the transforms in the chart and $s_N = F_N + (1 - w^3 y^2) M_N$, where $w$ and $y$ are pulled back.

- (T1) The ideal $(F_N, M_N, \partial s_N)$ is the unit ideal. So $V(s_N)$ is regular at every point of $V(J_N)$ in the chart, over $0$ and off $0$.
- (T2) The ideal $(F_N, M_N, \sigma^* x, \sigma^* y, \sigma^* w, \sigma^* z, \partial (F_N + M_N))$ is the unit ideal. So $[1 : 1] \notin \varphi(\Sigma_0^{(1)})$.
- ($\varphi$) Let $P$ be the ideal of $F_N$, $M_N$, the pullbacks of $x, y, w, z$ and the $2 \times 2$ minors of the partial derivatives of $F_N$ and $M_N$. Every product $\partial_i F_N \cdot \partial_j M_N$ lies in the radical of $P$. So at the points over $0$ where $dF_N$ and $dM_N$ are dependent, one of them is 0, and $\varphi$ takes only the values $[1 : 0]$ and $[0 : 1]$.
- Controls, for $p = 7$. (g1) The test (T1) for $F_N + M_N$, with no correction term, should fail at the points of $\Gamma$ with $t^{13} = -1$. (c0) The test (T1) for $F_N$ should fail along $L$. (cm1) The test (T2) for $F_N - M_N$ should pass, since $\varphi$ misses $[1 : -1]$.

The results are in the table. The column "failing charts" counts the final charts in which (T1) or (T2) fails, and the column $\varphi$ those in which the test ($\varphi$) fails.

| $p$ | chart blowups | final charts | failing charts | $\varphi$ |
|---|---|---|---|---|
| 7 | 7 | 20 | 0 | 0 |
| 11 | 10 | 27 | 0 | 0 |
| 13 | 9 | 22 | 0 | 0 |
| 17 | 12 | 29 | 0 | 0 |
| 19 | 16 | 41 | 0 | 0 |
| 23 | 19 | 48 | 0 | not run |
| 29 | 21 | 50 | 0 | not run |
| 31 | 25 | 62 | 0 | not run |

For $p = 7$ the control g1 fails in 3 final charts, c0 fails in 14, and cm1 passes. So the tests can detect a failure. With (T1), Proposition 12.33.22 is not even needed for these primes, since $V(s_N)$ is checked on all of $V(J_N)$. With (T2) and Proposition 12.33.23 for $[\alpha_0 : \beta_0] = [1 : 1]$, stage 1 has the GMC $V(s_N)$ with $s = F + (1 - w^3 y^2) xy$. So for these eight primes the gluing condition of Theorem 12.21.22 holds for $(F, xy)$, with this run of stage 2 in place of Lemma 12.21.16 (Remark 12.33.14).

Lean: none.

Status: [C]. This is a computation over $\mathbb{F}_p$ for eight primes, not a proof. The counts were found by the author of the research note for $p \le 19$, reproduced independently by the referee for all eight primes, and reproduced again with the program of the appendix.

**Remark 12.33.25 (what the test gives).** K1 for the pair $(F, xy)$ is not open. Theorem 12.25.18 and Corollary 12.25.19 prove the strong form $\mathrm{Princ}_4$ for $(F, x^a y^b)$ for every $p \ge 7$, every $a, b \ge 1$ and every field of characteristic $p$, given [Kol07, Theorem 68] through Theorem 12.25.7 and Theorem 12.16.14, and without [Cut09]. So Remark 12.33.24 gives a weaker result, for eight primes and given [Cut09, Theorem 5.6], for a case that is already settled. What it shows is something else. The gluing condition of Theorem 12.21.22 can be met in a case where Lemma 12.21.17 fails (Proposition 12.21.24, part 5) and the candidate divisors fail (Proposition 12.33.19), by a member of the pencil of $J$ instead of a boundary component. The extension to every $p \ge 7$ would follow the chart computation level by level. We have not done it, and it is of low priority, because Theorem 12.25.18 already gives K1.

### Exercises

1. Check Example 12.33.16 for $p = 3$: compute $D^2(J)$ for $J = (x^3 + y^4)$ and show that it equals $(x^3, y^3)$. Hint: $\binom{4}{1} = 4 \equiv 1$ and $\binom{4}{2} = 6 \equiv 0$ modulo 3.
2. In Example 12.33.16, show that $\operatorname{ord}_q J = p$ at each point $q \in V(x, y)$, by finding an operator of order $p$ that maps $f$ to a unit. Hint: $\partial_x^{(p)} x^p = 1$.
3. Compute the controlled transform of $J = (F, xy)$ in the chart of $z$ of the blowup of $0$, and check the formula for $J_1$ in Remark 12.33.24. Hint: $F(z x', z y', z w', z) = z^4 (z^{p-4} + (w'^2 - z y'^3)^2 + z^2 x' w'^5)$, and the controlled transform divides by $z^2$.
4. Show that for $c \in k^\times$ the hypersurface $V(F + c x y)$ is singular at the points of $\Gamma$ with $t^{13} = -c$. Hint: these points lie on $V(F + c x y)$, and there $d(F + c x y) = (t^{15} + c t^2) \, dx$.
5. Show that the hypothesis $a, b \ge 2$ in Corollary 12.33.20 cannot be dropped: for $a = 1$, find points of $Z \setminus L$ with $\tau = 2$. Hint: at a point of $X \cap V(x)$ with $y \ne 0$, $d(x y^b) = y^b \, dx$.
6. In Example 12.33.18 with $b = 4$, show that $\tau(q) = 2$ at each $q \in L \setminus \{0\}$, and that $V(y)$ is a maximal contact at $q$. Hint: $\partial_y^{(3)} (x^a y^4) = 4 x^a y$, and $x$ is a unit at $q$.
7. Show that $X \cap V(y) = V(y, z^p + w^4 + x w^5)$ is irreducible. Hint: $w^4 + x w^5$ has degree 1 in $x$, so it is not a $p$-th power in $k(x, w)$.

### What this section does not prove

- It does not prove that a contact cover exists when $a < p$, and it does not prove that one can fail to exist when $a < p$ (Question 12.33.17, part 1). Example 12.33.16 shows non-existence only for $a \ge p$.
- It does not allow tangent members in a contact cover (Question 12.33.17, part 2).
- It does not remove the hypothesis on the contacts when the order is at least $p$: Corollary 12.33.13, part 2, needs the contacts to be given, also in the finite alternative.
- It does not use the route through [CPS26] of Remark 12.33.15, and it does not remove the dependence on [Cut09, Theorem 5.6].
- It does not prove the conclusion of Remark 12.33.24 for every $p \ge 7$. That remark is a computation for eight primes.
- It does not decide whether a member of the pencil of $J$ is regular at the points over $L$ when $a, b \ge 2$, so it does not check the gluing condition for $(F, x^a y^b)$ with $a, b \ge 2$.
- It gives no new case of K1. For case (R), K1 is Theorem 12.25.18 and Corollary 12.25.19.

### Status

- Lemmas 12.33.1, 12.33.7 and 12.33.21, Theorem 12.33.3, Corollaries 12.33.5, 12.33.6, 12.33.11 and 12.33.20, Propositions 12.33.10, 12.33.19 and 12.33.22, part 1 of Proposition 12.33.23, and Examples 12.33.2, 12.33.4, 12.33.16 and 12.33.18 are proved here by hand. Theorem 12.33.3 is a classical result of Giraud [Gir75], and we give a complete proof of it.
- Theorem 12.33.12, Corollary 12.33.13, Remark 12.33.14 and part 2 of Proposition 12.33.23 are proved here, given Theorem 12.21.7, that is, given [Cut09, Theorem 5.6]. Part 3 of Corollary 12.33.13 also uses Corollary 12.21.8.
- Question 12.33.17 is open. Remark 12.33.24 is a computation with the tag [C], and no other item depends on it. Remark 12.33.15 describes a route that no item uses.
- No result of this section is formalized in Lean.
- The results come from a research note of this project and from a referee report on it. The referee read the hand proofs and reran the computations. While we checked the note, we made these corrections. (1) The lemma on the transforms of derivatives of every order is due to Giraud [Gir75]. We give the proof with the Taylor map as a proof of a known result. Its consequence for maximal contact needs $H$ regular only along the center (Corollary 12.33.5). (2) The list of the uses of $m < p$ in Section 12.21 is complete (Corollary 12.33.6). Proposition 12.21.15, Lemma 12.21.16, part 2, and Lemma 12.21.20, part 1, hold for every marking once the contacts are given, Lemma 12.21.20, part 2, never used $m < p$, and $m < p$ enters Lemma 12.21.17 only through its finite case. (3) In Step 0 of the proof of Theorem 12.33.12 the strict transform of a boundary component that equals the center is empty, so the boundary stays reduced. (4) In Step $j$ of that proof we shrink to $W'' = W' \setminus (H'_j \setminus V)$ at every step $n$ of the run. (5) A sentence on centers of codimension 1 in $V$ is added. (6) The input from [CPS26] applies only to regular quasi-projective 3-folds over a field, not over a general excellent base (Remark 12.33.15). (7) Non-existence is proved only for $a \ge p$, and the case $a < p$ is open. For $a \ge p$ the finite alternative of Corollary 12.33.13 needs the contacts to be given. (8) The set $\Sigma_0^{(1)}$ is closed because $\tau \ge 1$ after stage 2 and $\tau \le 1$ is a closed condition, and $s_N$ is a section of a line bundle, not a function (Proposition 12.33.23). (9) The run of Remark 12.33.24 is described as it is: point, line in two charts, point, line, and so on, ending with a chain of points. The computation is marked [C], and for K1 it is superseded by Theorem 12.25.18 (Remark 12.33.25).

### Notes and references

Maximal contact goes back to Abhyankar and Hironaka in characteristic 0, where it is the main tool of the induction on the dimension. In positive characteristic Giraud [Gir75] proved that the ideals of derivatives behave well under blowups in every order, and Narasimhan [Nar83] showed that maximal contact itself can fail. This section separates the two roles that the bound $m < p$ plays in Section 12.21: it is needed to produce local maximal contacts, and it is not needed to keep them. The contact cover is a way to glue local maximal contacts without canonicity, at the price of normal crossings between the members. The results are results of this project, except Theorem 12.33.3.

- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv:math/0606530. Used: Theorem 5.6, through Theorem 12.21.7, in Theorem 12.33.12, Corollary 12.33.13 and Proposition 12.33.23, part 2.
- [CPS26] V. Cossart, O. Piltant and B. Schober, Principalization of ideals using desingularization, preprint, arXiv:2611.36073v1 (2026), not refereed. Mentioned: Claim 3.1 and Corollary 1.7, as reported in Remark 12.29.27, item 4, in Remark 12.33.15. Not used.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS. Used: 16.11 (differential operators of a smooth scheme in étale coordinates), in the conventions; 17.1.1 and 17.3.1 (formally étale maps), in Lemma 12.33.1.
- [Gir75] J. Giraud, Contact maximal en caractéristique positive, Ann. Sci. École Norm. Sup. 8 (1975). Used: the statement of Theorem 12.33.3, which we prove here.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Cited: Theorem 68, through Theorem 12.25.18, in Remark 12.33.25.
- [Nar83] R. Narasimhan, Hyperplanarity of the equimultiple locus, Proc. Amer. Math. Soc. 87 (1983). Cited: the failure of maximal contact in characteristic 2, in Example 12.33.16.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups commute with flat base change), in Theorem 12.33.3.

### Appendix: reproducibility

All computations are exact: Gröbner bases over $\mathbb{F}_p$ in sympy. No floating point is used. No Lean was run. The program below is a condensed form of the programs of the referee report. It does the run of Remark 12.33.24 chart by chart and makes the tests (T1), (T2) and ($\varphi$) and the controls. The mode `main` makes (T1) and (T2), the mode `phi` makes ($\varphi$), and the modes `g1`, `c0` and `cm1` are the controls. The usage is `python3 stage2.py p MODE`. It was run with sympy 1.14.0 on 2026-12-06, for $p = 7, 11, 13, 17, 19, 23, 29, 31$ in the mode `main`, for $p \le 19$ in the mode `phi`, and for $p = 7$ in the control modes. The output is the table of Remark 12.33.24. The test ($\varphi$) for $p \ge 23$ was not run, because the radical memberships are slow, and it is not needed for (T1) and (T2).

```python
# Stage-2 run for J = (F, xy), F = z^p + (w^2 - y^3)^2 + x w^5, and the tests of Remark 12.33.24.
# Usage: python3 stage2.py p MODE, with MODE in main, g1, c0, phi, cm1.
import sys
from sympy import symbols, groebner, Poly, expand, diff, div, S
p, MODE = int(sys.argv[1]), sys.argv[2]
x, y, w, z = symbols('x y w z')
F0 = z**p + (w**2 - y**3)**2 + x*w**5
M0 = x*y
def is_unit(gens, vs):
    G = groebner([g for g in gens if g != 0], *vs, modulus=p, order='grevlex')
    return list(G.exprs) == [1]
def in_rad(f, gens, vs):
    t = symbols('t_rab')
    return is_unit(list(gens) + [1 - t*f], list(vs) + [t])
def modp(e, vs):
    e = expand(e)
    return S(0) if e == 0 else Poly(e, *vs, modulus=p).as_expr()
finals, blowups = [], []
def process(vs, F, M, pb, path):
    sing = [modp(g, vs) for g in [F, M] + [diff(F, v) for v in vs] + [diff(M, v) for v in vs]]
    if is_unit(sing, vs):
        finals.append((F, M, pb, path)); return
    center = [v for v in vs if in_rad(v, sing, vs)]
    sub = {v: 0 for v in center}
    if not center or any(modp(g.subs(sub), vs) != 0 for g in sing):
        print('center is not a coordinate subspace', path); raise SystemExit(1)
    blowups.append((path, [str(v) for v in center]))
    for vi in center:
        sub2 = {vj: vi*vj for vj in center if vj != vi}
        Fn, Mn = expand(F.subs(sub2, simultaneous=True)), expand(M.subs(sub2, simultaneous=True))
        qF, rF = div(Fn, vi**2, *vs); qM, rM = div(Mn, vi**2, *vs)
        assert rF == 0 and rM == 0
        pbn = {k: expand(e.subs(sub2, simultaneous=True)) for k, e in pb.items()}
        process(vs, modp(qF, vs), modp(qM, vs), pbn, path + [str(vi)])
vs = [x, y, w, z]
process(vs, F0, M0, {'x': x, 'y': y, 'w': w, 'z': z}, [])
print('p', p, 'chart blowups', len(blowups), 'final charts', len(finals))
bad = 0
for F, M, pb, path in finals:
    fib = [F, M] + [pb[k] for k in 'xywz']
    grad = lambda s: [modp(diff(s, v), vs) for v in vs]
    if MODE == 'main':
        sN = modp(F + (1 - pb['w']**3*pb['y']**2)*M, vs)
        r = is_unit([F, M] + grad(sN), vs) and is_unit(fib + grad(F + M), vs)
    elif MODE == 'g1':
        r = is_unit([F, M] + grad(F + M), vs)
    elif MODE == 'c0':
        r = is_unit([F, M] + grad(F), vs)
    elif MODE == 'cm1':
        r = is_unit(fib + grad(F - M), vs)
    elif MODE == 'phi':
        gF, gM = grad(F), grad(M)
        base = fib + [modp(gF[i]*gM[j] - gF[j]*gM[i], vs) for i in range(4) for j in range(i+1, 4)]
        r = all(in_rad(modp(gF[i]*gM[j], vs), base, vs) for i in range(4) for j in range(4))
    bad += 0 if r else 1
print('p', p, MODE, 'failing charts', bad)
```

**Summary.** The table lists each statement, its proof, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Theorem 12.33.3 | by hand, a known result [Gir75] | referee read the proof |
| Corollaries 12.33.5 and 12.33.6 | by hand | referee read the proofs and the list of uses |
| Theorem 12.33.12 and Corollary 12.33.13 | by hand, given [Cut09, Theorem 5.6] | referee read the proofs (Fixes (3) to (5)) |
| Example 12.33.16 | by hand | none needed |
| Propositions 12.33.19 and 12.33.22 and Lemma 12.33.21 | by hand | referee (controls g1 and c0 of Remark 12.33.24) |
| Proposition 12.33.23 | by hand; part 2 given [Cut09, Theorem 5.6] | referee read the proof |
| Remark 12.33.24 | computation [C] | author ($p \le 19$); referee and the program above (all eight primes) |
