---
title: "The typed descent at the second level and T5-HR for m = 1"
nodes: []
sources: [Kap42, KV, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The typed descent at the second level and T5-HR for m = 1

Box A4 of the plan is T5-HR of Definition 9.1.5: each finite immediate extension $L$ of $N_2$ is the henselization of $k(x, t'_1, t'_2)$ for some $t'_1, t'_2 \in L$. The plan reaches A4 through a tame base change. Upstairs, over $L(y)$, one hopes for a generating pair $(s_1, s_2)$. The tame descent statement TD2 of Remark 9.26.16 then brings the pair down to $L$. TD2 asks this for every pair $(s_1, s_2)$, and Remark 9.26.16 says that in this generality it is out of reach of the method of Chapter 4. This section shows that A4 does not need TD2 in that generality. It needs only the typed descent of Theorem 9.26.11, where the second generator is a t-element over a base that comes from $L$.

We prove five main facts. First, the typed forms of henselian rationality agree. A t-coordinate of $L(y)$ over $B(y)$ for one tame base change, a t-coordinate of $L$ over $B$, and a t-coordinate over a $G$-stable base upstairs all give the same condition $\mathrm{HR}^{tt}(L)$ (Theorem 9.50.7). So the tame base change neither creates nor destroys a typed form. Second, the hypothesis (D) of Corollary 9.26.14 is not needed, and the hypothesis (G) can be weakened to a condition (G$^*$) (Corollary 9.50.8 and Theorem 9.50.10). The same holds for Proposition 9.28.32 and for part 1 of Target statement 9.28.34 (Corollary 9.50.11). Third, (G$^*$) is strictly weaker than (G) for a first generator in the data of Theorem 9.28.23 (Example 9.50.12). Fourth, a descent with no type condition works over a separable-algebraically maximal base (Proposition 9.50.13). Fifth, T5-HR holds for every $L$ when $m = 1$, and for every $L$ in the closure of $h(K_0)$ (Theorem 9.50.16). The section ends with a reduction of TD2 to two named statements and with the consequences for the Lean plan.

TD2 itself stays open. The section has six parts. Part A gives the first facts. Part B treats typed bases. Part C treats the hypotheses (G) and (D). Part D treats untyped data. Part E proves T5-HR for $m = 1$. Part F gives the reduction and the Lean side. The section refers to earlier sections only by number.

### Setting

We keep the setting of Section 9.26. The field $k$ is algebraically closed of characteristic $p$, and $\nu$ has rank one. We have $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $N_1 = h(k(x, t_1))$ and $N_2 = h(k(x, t_1, t_2))$. The group $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ is free of rank $m$ (Definition 9.1.1). All fields lie in $\tilde\Omega$, and $h(E)$ is the henselization of a subfield $E$ inside $\tilde\Omega$. By Lemma 3.52.1, part 1, it lies in each henselian subfield of $\tilde\Omega$ that contains $E$. We write $C = h(K_0)$.

The field $L$ is as in Definition 9.1.5: $N_2 \subseteq L \subseteq \tilde\Omega$, $[L : N_2] < \infty$ and $L/N_2$ immediate. Then $L$ is henselian, with the value group $\Gamma$ and the residue field $k$. We fix $n_0 \ge 1$ prime to $p$ and $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$, and we use $G = \mathrm{Gal}(L(y)/L)$, the index set $A$, the monomials $y^a$ and the characters $\chi_a$ of Lemma 4.5.4. The value group of $L(y)$ is $\Gamma'$, and its residue field is $k$. We put $K' = h(k(y)) = C(y)$, a henselian monomial base (Lemma 4.5.4). Each $s \in L(y)$ is $s = \sum_{a \in A}y^au_a$ with unique $u_a \in L$, the *components* of $s$. Let $\hat L$ be a completion of $L(y)$, and let $\hat C$ be the closure of $C$ in $\hat L$. It is a field, and it is a completion of $C$. An element $z \in L(y)$ lies in $\hat C$ if and only if $\operatorname{dist}(z, C) = \infty$.

The conditions. We use the t-elements and t-coordinates of Definition 9.26.2, and $\mathrm{HR}^t(L)$ of Definition 9.26.28.

- $\mathrm{HRAB}(L)$: there are $n_0$, $y$ and $s_1, s_2 \in L(y)$ with $L(y) = h(k(y, s_1, s_2))$.
- TD2 for $(L, n_0, y)$: the tame descent statement of Remark 9.26.16. If $L(y) = h(k(y, s_1, s_2))$ for some $s_1, s_2 \in L(y)$, then T5-HR holds for $L$.
- $\mathrm{HR}^{tt}(L)$: there are $c, V \in L$ such that $V$ is a t-element over $h(k(x, c))$ and $L = h(k(x, c, V))$.
- A *typed pair* is a pair $(s_1, s_2)$ with $L(y) = h(k(y, s_1, s_2))$ and $s_2$ a t-element over $h(k(y, s_1))$.

$\mathrm{HR}^{tt}(L)$ gives T5-HR for $L$ with $t'_1 = c$ and $t'_2 = V$. For a pair $(s_1, s_2)$ with $L(y) = h(k(y, s_1, s_2))$ we put $B'_1 = h(k(y, s_1))$, $Gs_1 = \{\sigma(s_1) : \sigma \in G\}$ and $B'_G = h(k(y, Gs_1))$. The conditions on the pair are:

- (G) $\sigma(B'_1) = B'_1$ for each $\sigma \in G$;
- (G$^*$) each $\sigma(s_1)$ with $\sigma \in G$ is algebraic over $k(y, s_1)$;
- (D) $\operatorname{dist}(s_1, K') < \infty$;
- (t) $s_2$ is a t-element over $B'_1$.

These are the conditions of Corollary 9.26.14 and Proposition 9.28.32, and (G$^*$) is new.

### Part A. First facts

TD2 has a trivial part. We state it first, so that the rest of the section can concentrate on the part that is not trivial.

**Lemma 9.50.1 (the trivial cases).** Let $L$ be as in Definition 9.1.5.

1. If T5-HR holds for $L$, then TD2 holds for $(L, n_0, y)$ for every $n_0$ and $y$.
2. If $n_0 = 1$, then TD2 holds for $(L, n_0, y)$.
3. TD2 holds for $(L, n_0, y)$ for every $n_0$ and $y$ if and only if $\mathrm{HRAB}(L)$ implies T5-HR for $L$.

Status: elementary. A result of this project from the research notes on box H2, checked by the referee report on them.

Lean: part 1 is `Singularity.T5SecondLevelType.tameDescentSecondLevel_of_henselianRationalSecondLevel`, for all $L$ at once. Parts 2 and 3 are not in Lean.

*Proof.* Part 1 is Proposition 9.26.30, part 2: the conclusion of TD2 is T5-HR for $L$, and it does not mention $s_1$ or $s_2$. For part 2, $n_0 = 1$ gives $y = x$ and $L(y) = L$, so the hypothesis of TD2 is its conclusion. For part 3, assume TD2 for every $(n_0, y)$, and assume $\mathrm{HRAB}(L)$ with the witness $(n_0, y, s_1, s_2)$. Then TD2 for this $(n_0, y)$ gives T5-HR. Conversely, assume that $\mathrm{HRAB}(L)$ implies T5-HR, and let $L(y) = h(k(y, s_1, s_2))$. Then $\mathrm{HRAB}(L)$ holds, so T5-HR holds, and this is the conclusion of TD2. $\square$

So TD2 for $L$ is the implication from $\mathrm{HRAB}(L)$ to T5-HR, and $\mathrm{HRAB}(L)$ with the witness $n_0 = 1$ is T5-HR itself. The next lemma shows that each $L$ is separable over $K_0$, also when $L/N_2$ is purely inseparable. We use it to apply Kuhlmann's Theorem 2.6.7, which needs a separable function field.

**Lemma 9.50.2 (separability).** Let $M$ be a field with $K_0 \subseteq M \subseteq \tilde\Omega$ and the value group $\Gamma$.

1. $M$ is separable over $K_0$.
2. Let $C'$ be a field with $K_0 \subseteq C' \subseteq M$ and $C'$ algebraic over $K_0$. Then $M$ is separable over $C'$.

In particular, each $L$ of Definition 9.1.5 is separable over $K_0$ and over $C$.

Status: elementary. A result of this project from the research notes on box H2, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The field $k$ is perfect, so $K_0^{1/p} = k(x^{1/p})$ with $x^{1/p} = (x_1^{1/p}, \dots, x_m^{1/p})$. The $p^m$ monomials $x^{a/p}$ with $a \in \{0, \dots, p - 1\}^m$ span $K_0^{1/p}$ over $K_0$. They also span $M(x^{1/p})$ over $M$. The value group of $M(x^{1/p})$ contains $\frac1p\Gamma$, and $(\frac1p\Gamma : \Gamma) = p^m$, because the $\nu(x_i)$ are a basis of $\Gamma$. The fundamental inequality (Theorem 4.2.10) gives $[M(x^{1/p}) : M] \ge p^m$. So the $p^m$ monomials are linearly independent over $M$. So $M$ and $K_0^{1/p}$ are linearly disjoint over $K_0$, and $M/K_0$ is separable by MacLane's criterion.

(2) By part 1, $C'$ is separable and algebraic over $K_0$. So $C' = C'^pK_0$, and $C'^{1/p} = C'(x^{1/p})$ is spanned over $C'$ by the same $p^m$ monomials. By the proof of part 1 they are linearly independent over $M$. So $M$ and $C'^{1/p}$ are linearly disjoint over $C'$, and $M/C'$ is separable by MacLane's criterion. For $L$, take $M = L$ and $C' = C$. $\square$

The next lemma reads a henselian field off the components of its generators upstairs. It is the degree count of Step 4 of the proof of Theorem 9.26.11, for a finite set of generators.

**Lemma 9.50.3 (components).** Let $B_1$ be a henselian field with $C \subseteq B_1 \subseteq \tilde\Omega$, the value group $\Gamma$ and the residue field $k$. Let $S \subseteq B_1(y)$ be finite with $B_1(y) = h(k(y, S))$. For $s \in S$ write $s = \sum_{a \in A}y^au_{s, a}$ with $u_{s, a} \in B_1$ (Lemma 4.5.4).

1. $B_1 = h(k(x, \{u_{s, a}\}))$.
2. $y^au_{s, a}$ is the $\chi_a$-component of $s$, that is, $y^au_{s, a} = |G|^{-1}\sum_{\sigma}\chi_a(\sigma)^{-1}\sigma(s)$, the sum over $\sigma \in \mathrm{Gal}(B_1(y)/B_1)$, as in Lemma 4.6.1 with $B_1$ in the place of $F^h$.

Status: elementary, from Lemma 4.5.4. A result of this project from the research notes on box H2, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Put $B_0 = h(k(x, \{u_{s, a}\}))$. It lies in $B_1$, it is henselian, and it contains $C$ by Lemma 3.52.1, part 1. It has the value group $\Gamma$ and the residue field $k$, because $K_0 \subseteq B_0 \subseteq B_1$. The field $B_0(y)$ is finite over $B_0$, so it is henselian. It contains $y$ and each $s = \sum_ay^au_{s, a}$, so it contains $h(k(y, S)) = B_1(y)$. So $B_0(y) = B_1(y)$. Lemma 4.5.4 for $B_0$ and for $B_1$ gives $[B_0(y) : B_0] = n_0^m = [B_1(y) : B_1]$. With $B_0 \subseteq B_1 \subseteq B_0(y)$ this gives $B_0 = B_1$.

(2) Each $\sigma$ maps $y^a$ to $\chi_a(\sigma)y^a$ and fixes $u_{s, a}$. So $y^au_{s, a}$ lies in the $\chi_a$-eigenspace. The components of Lemma 4.6.1 also lie in these eigenspaces, and they sum to $s$. The decomposition of $s$ in the basis $(y^a)$ is unique, so the two decompositions agree. $\square$

For $B_1 = L$ the lemma gives $L = h(k(x, \{u_{s, a}\}))$ with $2n_0^m$ generators. This does not reduce the number of generators, since $L = h(k(x, t_1, t_2, \theta_1, \dots, \theta_r))$ anyway. We use the lemma for fields of transcendence degree one, where it does matter.

The last fact of this part moves a t-coordinate between $L$ and $L(y)$. It extracts Steps 4 and 5 of the proof of Theorem 9.26.11.

**Lemma 9.50.4 (a t-coordinate goes up and down).** Let $B$ be a henselian field with $C \subseteq B \subseteq L$, and let $V \in L$. Then $V$ is a t-coordinate of $L$ over $B$ if and only if $V$ is a t-coordinate of $L(y)$ over $B(y)$.

Status: elementary, from Lemmas 4.5.4 and 4.5.5. A result of this project from the research notes on box H2, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The fields $B$, $L$, $B(y)$ and $L(y)$ are henselian. The fields $B$ and $L$ have the value group $\Gamma$ and the residue field $k$, and $B(y)$ and $L(y)$ have $\Gamma'$ and $k$ (Lemma 4.5.4). So $L/B$ and $L(y)/B(y)$ are immediate.

Distances. Since $B \subseteq B(y)$, $\operatorname{dist}(V, B) \le \operatorname{dist}(V, B(y))$. Let $c \in B(y)$, and write $c = \sum_ay^ac_a$ with $c_a \in B$. Then $V - c = (V - c_0) - \sum_{a \ne 0}y^ac_a$, with all coefficients in $L$. Lemma 4.5.5, part 1, for $B_1 = L$ gives $\nu(V - c) \le \nu(V - c_0)$. So $\operatorname{dist}(V, B(y)) = \operatorname{dist}(V, B)$.

Type. An element of $\tilde\Omega$ is algebraic over $B$ if and only if it is algebraic over $B(y)$. The distances are equal. So the algebraic point tests of Definition 9.26.2 for $V$ over $B$ and over $B(y)$ are the same condition.

Generation. Let $L = B(V)^h$. The field $B(y)(V)^h$ is henselian and contains $B(V)$, so it contains $L$ and $y$, and so it contains $L(y)$. The other inclusion is clear. Conversely, let $L(y) = B(y)(V)^h$, and put $B_V = B(V)^h \subseteq L$. The field $B_V(y)$ is henselian and contains $B(y)(V)$, so $B_V(y) = L(y)$. Lemma 4.5.4 gives $[L(y) : B_V] = n_0^m = [L(y) : L]$, and $B_V \subseteq L$, so $B_V = L$. $\square$

### Part B. Typed bases

Theorem 9.26.11 needs a henselian base $B$ between $C$ and $L$ and a t-coordinate of $L(y)$ over $B(y)$. It gives $L = B(V)^h$. For T5-HR one also needs $B = h(k(x, c))$. In Corollary 9.26.14 this came from (D) and a second use of Theorem 9.26.11 over the monomial base $K'$. The next lemma gives it for every base of transcendence degree one that is finitely generated up to henselization, with no distance hypothesis. It is the first level theory, used inside $L$.

**Lemma 9.50.5 (the first level inside $L$).** Let $B$ be a henselian field with $C \subseteq B \subseteq L$, and let $B = h(E)$ with $E$ finitely generated over $K_0$ of transcendence degree $1$.

1. Assume that $\operatorname{dist}(e, C) = \infty$ for each $e \in E$. Then $B = h(k(x, t))$ for each separating transcendence basis $t$ of $E/K_0$.
2. In general, $B = h(k(x, c))$ for some $c \in B$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them. Part 1 rests on Kuhlmann's Theorem 2.6.7 [ER2, Theorem 2.3] alone. Part 2 also rests on Theorem 4.1.2, part 1, which is a result of this project and is not in Lean, and on Kuhlmann's Theorem 4.2.5 [Kuh10]. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* The extensions $B/C$ and $E/K_0$ are immediate, because $K_0 \subseteq E \subseteq B \subseteq L$. By Lemma 9.50.2, part 1, $E/K_0$ is separable, so separating transcendence bases exist.

(1) Put $F = C(E)$. Then $E \subseteq \hat C$ and $C \subseteq \hat C$, so $F \subseteq \hat C$. The field $F$ is finitely generated of transcendence degree $1$ over $C$, and it is separable over $C$ by Lemma 9.50.2, part 2, with $M = F$ and $C' = C$. Let $t$ be a separating transcendence basis of $E/K_0$. Then $E/k(x, t)$ is finite separable, so $F/C(t)$ is finite separable, and $t$ is a separating transcendence basis of $F/C$. The field $\hat C$ is a completion of $C$. So $F$ is a separable subextension of $C^c/C$, and Theorem 2.6.7 gives $F \subseteq C(t)^h$, the henselization of $C(t)$ inside the henselian field $\hat C$. So the inclusion is an embedding of $F$ into a henselization of $C(t)$ over $C(t)$ that respects the valuations. Lemma 3.52.1, part 4, with $H = L$, $E_1 = C(t)$ and $E_2 = F$ gives $h(F) = h(C(t))$. The field $h(k(x, t))$ is henselian and contains $C$ and $t$, so it contains $h(C(t))$, and the other inclusion holds by Lemma 3.52.1, part 1. In the same way $h(F) = h(E) = B$. So $B = h(k(x, t))$.

(2) If every element of $E$ has infinite distance from $C$, part 1 applies. Otherwise some $w \in E$ has $\operatorname{dist}(w, C) < \infty$.

Step 1: $m \ge 2$. If $m = 1$, then $\Gamma = \mathbb{Z}\nu(x_1)$ is discrete. For $z \in L \setminus C$ the extension $C(z)/C$ is immediate, and Lemma 9.2.2, part 2, gives $\operatorname{dist}(z, C) = \infty$. This is against the choice of $w$.

Step 2: the choice of $t$. The module $\Omega_{E/K_0}$ of differentials has dimension $1$ over $E$, and $u \in E$ is a separating transcendence basis of $E/K_0$ if and only if $du \ne 0$. Let $t_0$ be one. If $t_0 \notin \hat C$, put $t = t_0$. Otherwise, if $dw \ne 0$, put $t = w$. Otherwise put $t = t_0 + w$. Then $d(t_0 + w) = dt_0 \ne 0$, and $t_0 + w \notin \hat C$, because $t_0 \in \hat C$ and $w \notin \hat C$. In each case $t$ is a separating transcendence basis, and $\operatorname{dist}(t, C) < \infty$.

Step 3: $t$ is transcendental over $C$. Otherwise $C(t)/C$ is a finite immediate extension, and $t \in C$ by Theorem 4.2.5. Then $t \in \hat C$, which is false.

Step 4. The extension $C(t)/C$ is immediate, since it lies in $L$, and $\operatorname{dist}(t, C) < \infty$. The field $E$ is finite separable over $k(x, t)$, and $E/k(x, t)$ is immediate. The $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, because they are a basis of the free group $\Gamma$. So Theorem 4.1.2, part 1, applies to $F = E$, with $K^h = C$. It gives $V \in E^h$ with $E^h = k(x, V)^h$. The field $B = h(E)$ with the inclusion of $E$ is a henselization of $E$ (proof of Lemma 3.52.1). So there is an isomorphism $\varphi$ of $E^h$ onto $B$ over $E$ that respects the valuations. The field $E^h$ with the inclusion of $k(x, V)$ is a henselization of $k(x, V)$, so $h_{E^h}(k(x, V)) = E^h$ by Lemma 3.52.1, part 0. Lemma 3.52.1, part 3, with $H = E^h$ and $H_2 = L$ gives $B = \varphi(E^h) = h(k(x, c))$ with $c = \varphi(V) \in B$. $\square$

Now we can descend through any base upstairs that is stable under $G$, with no hypothesis on the distance of its generators.

**Proposition 9.50.6 (descent through a $G$-stable typed base).** Let $B'$ be a henselian field with $h(k(y)) \subseteq B' \subseteq L(y)$, with $\sigma(B') = B'$ for each $\sigma \in G$, and with $B' = h(k(y, S))$ for a finite set $S$. Let $T \in L(y)$ be a t-coordinate of $L(y)$ over $B'$.

0. $B'$ has transcendence degree $1$ over $k(y)$.
1. $B = B' \cap L$ is henselian, and $B' = B(y)$.
2. $B = h(k(x, c))$ for some $c \in B$.
3. There is $V \in L$, a t-element over $B$, with $L = h(k(x, c, V))$. So $\mathrm{HR}^{tt}(L)$ holds.

Status: a result of this project from the research notes on box H2, checked by the referee report on them, with its repair that part 0 is a consequence and not a hypothesis. It rests on Theorem 9.26.11 and on Lemma 9.50.5, part 2, so on Theorem 4.1.2, part 1, and on Theorems 2.6.7 and 4.2.5. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (0) A t-coordinate is transcendental over $B'$ (Definition 9.26.2), and $L(y) = B'(T)^h$ is algebraic over $B'(T)$. The field $L(y)$ has transcendence degree $2$ over $k(y)$. So $B'$ has transcendence degree $1$ over $k(y)$.

(1) This is the first paragraph of the proof of Corollary 9.26.14, with $B'$ in the place of $B'_1$. The field $h(B)$ lies in $B'$ and in $L$ by Lemma 3.52.1, part 1, so $B$ is henselian. It contains $x_i = y_i^{n_0}$, so it contains $C$, and it has the value group $\Gamma$ and the residue field $k$. The restriction of $G$ to $B'$ is injective, because $y \in B'$. Its fixed field is $B' \cap L = B$. By Artin's theorem $[B' : B] = n_0^m$. By Lemma 4.5.4, $[B(y) : B] = n_0^m$, and $B(y) \subseteq B'$. So $B' = B(y)$.

(2) $B(y) = h(k(y, S))$. Lemma 9.50.3 with $B_1 = B$ gives $B = h(E)$ with $E = k(x, \{u_{s, a}\})$, finitely generated over $K_0$. The field $B$ is algebraic over $E$, and $B(y)$ is finite over $B$. So by part 0, $E$ has transcendence degree $1$ over $K_0$. Lemma 9.50.5, part 2, gives $B = h(k(x, c))$.

(3) The extension $L(y)/B(y)$ is immediate, and $T$ is a t-coordinate of $L(y)$ over $B(y) = B'$. The field $B$ is henselian with $C \subseteq B$, the value group $\Gamma$ and the residue field $k$, and $L/B$ is immediate. Theorem 9.26.11 with this $B$ gives $V \in L$, a t-element over $B$, with $L = B(V)^h$. The field $h(k(x, c, V))$ contains $B$ and $V$, so it equals $L$. $\square$

The proposition needs neither a separability hypothesis nor a distance hypothesis on $S$. The typed forms now agree.

**Theorem 9.50.7 (the typed forms agree).** Let $L$ be as in Definition 9.1.5, and fix $n_0$ and $y$. The following are equivalent.

- (a) $\mathrm{HR}^{tt}(L)$.
- (b) There is a henselian field $B$ with $C \subseteq B \subseteq L$ that is the henselization of a field finitely generated of transcendence degree $1$ over $K_0$, and a t-coordinate of $L$ over $B$.
- (c) There is $B$ as in (b) and a t-coordinate $T \in L(y)$ of $L(y)$ over $B(y)$.
- (d) There is $B'$ as in Proposition 9.50.6 and a t-coordinate of $L(y)$ over $B'$.
- (e) $\mathrm{HR}^t(L)$ holds with this $n_0$ and $y$.

In particular, $\mathrm{HR}^t(L)$ for one $(n_0, y)$ gives $\mathrm{HR}^{tt}(L)$, and $\mathrm{HR}^{tt}(L)$ gives $\mathrm{HR}^t(L)$ for every $(n_0, y)$. The equivalence of (a) and (e) uses only Theorem 9.26.11, and not Theorem 4.1.2.

Status: a result of this project from the research notes on box H2, checked by the referee report on them, with its repair: the arrow from (e) to (a) is Proposition 9.26.29 directly, and the transcendence degree in (a) implies (b) is proved. The arrows from (b), (c) and (d) to (a) rest on Proposition 9.50.6, so on Theorem 4.1.2, part 1. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (a) implies (b). Let $L = h(k(x, c, V))$ with $V$ a t-element over $B = h(k(x, c))$. If $c$ were algebraic over $K_0$, then $B$ would be algebraic over $K_0$, and $L = h(k(x, c, V))$ would have transcendence degree at most $1$ over $K_0$. But it has transcendence degree $2$. So $B$ is the henselization of $k(x, c)$, of transcendence degree $1$. By Lemma 3.52.1, part 2, $B(V)^h = h(k(x, c, V)) = L$, and $L/B$ is immediate. So $V$ is a t-coordinate of $L$ over $B$.

(b) implies (c) by Lemma 9.50.4.

(c) implies (d). Put $B' = B(y)$, and write $B = h(k(x, e_1, \dots, e_r))$. Then $B(y) = h(k(y, e_1, \dots, e_r))$: the field $B(y)$ is finite over $B$, so it is henselian and contains $h(k(y, e_1, \dots, e_r))$, and this field contains $x$, the $e_i$ and $y$, so it contains $B$ and $B(y)$. Each $\sigma \in G$ fixes $B$ and maps $y_i$ to a root of unity times $y_i$, so it maps $B(y)$ onto itself.

(d) implies (a) by Proposition 9.50.6.

(a) implies (e). By (a) implies (b) and Lemma 9.50.4, $V$ is a t-coordinate of $L(y)$ over $B(y)$ with $B = h(k(x, c))$. This is $\mathrm{HR}^t(L)$ with $t'_1 = c$ and $T = V$.

(e) implies (a). Proposition 9.26.29 gives $V \in L$, a t-element over $B = h(k(x, t'_1))$, with $L = h(k(x, t'_1, V))$. This is $\mathrm{HR}^{tt}(L)$ with $c = t'_1$.

The last claims follow, because (a) does not depend on $(n_0, y)$. $\square$

So $\mathrm{HR}^{tt}(L)$ is the case $n_0 = 1$ of $\mathrm{HR}^t(L)$ (Exercise 7), and the tame base change gains nothing for typed data. TD2 is needed only for presentations $L(y) = h(k(y, s_1, s_2))$ that are not typed over any base $B(y)$ with $B \subseteq L$.

### Part C. The hypotheses (G) and (D)

The proof of Corollary 9.26.14 has three paragraphs. The first one uses (G) once: it makes $B'_1$ stable under $G$, so that Artin's theorem gives $B'_1 = B(y)$ with $B = B'_1 \cap L$. The second one uses (t) and neither (G) nor (D). The third one uses (D) once: it makes $s_1$ a t-coordinate of $B(y)$ over the monomial base $K'$, so that Theorem 9.26.11 gives $B = h(k(x, u))$. Proposition 9.28.32 uses (G) and (D) only through Corollary 9.26.14, and Target statement 9.28.34, part 1, asks for them only so that Proposition 9.28.32 applies. We first drop (D) and keep (G).

**Corollary 9.50.8 (Corollary 9.26.14 without (D)).** Let $L$ be as in Definition 9.1.5, and let $L(y) = h(k(y, s_1, s_2))$. Assume (G) and (t). Then $\mathrm{HR}^{tt}(L)$ holds. In particular there are $u, V \in L$ with $L = h(k(x, u, V))$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them, with its repair on the cited input. It is from Theorem 9.26.11 and Theorem 2.6.7 [ER2, Theorem 2.3]. When (D) holds, the proof of Corollary 9.26.14 applies, and Theorem 2.6.7 is not used. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* The first two paragraphs of the proof of Corollary 9.26.14 do not use (D). They give $B = B'_1 \cap L$, henselian with $C \subseteq B$, $B'_1 = B(y)$, and $V \in L$, a t-element over $B$, with $L = B(V)^h$. It remains to show $B = h(k(x, u))$ for some $u \in B$. Then $L = h(k(x, u, V))$, as in Proposition 9.50.6, part 3.

If $\operatorname{dist}(s_1, K') < \infty$, the third paragraph of the proof of Corollary 9.26.14 gives $u$. Let $\operatorname{dist}(s_1, K') = \infty$. Then $s_1$ lies in the closure of $K'$ in $\hat L$, and so does $K'(s_1)$. The field $K'(s_1)$ is dense in $K'(s_1)^h = B'_1$ (Lemma 4.5.1). So each $b \in B'_1$ has $\operatorname{dist}(b, K') = \infty$. For $b \in B \subseteq L$, Lemma 4.5.5, part 2, with $B_1 = L$ gives $\operatorname{dist}(b, C) = \operatorname{dist}(b, K') = \infty$.

Now $B(y) = B'_1 = h(k(y, s_1))$. Lemma 9.50.3 with $B_1 = B$ and $S = \{s_1\}$ gives $B = h(E)$ with $E = k(x, \{u_a\})$, where the $u_a$ are the components of $s_1$. The field $L(y)$ is algebraic over $k(y, s_1, s_2)$ and has transcendence degree $m + 2$ over $k$, so $s_1$ is transcendental over $k(y)$. So $B(y)$ has transcendence degree $1$ over $k(y)$, and $E$ has transcendence degree $1$ over $K_0$. Each element of $E$ lies in $B$, so it has infinite distance from $C$. Lemma 9.50.5, part 1, gives $B = h(k(x, u))$ for each separating transcendence basis $u$ of $E/K_0$. $\square$

To weaken (G), we replace $B'_1$ by the smallest $G$-stable field that contains it. The next lemma describes this field through the components of $s_1$.

**Lemma 9.50.9 (the $G$-hull).** Let $L(y) = h(k(y, s_1, s_2))$, and let $u_a \in L$ be the components of $s_1$. Put $B_0 = h(k(x, \{u_a\})) \subseteq L$.

1. $k(y, Gs_1) = k(y, \{u_a\})$.
2. $B'_G = B_0(y)$. It is $G$-stable, and $h(k(y)) \subseteq B'_1 \subseteq B'_G$.
3. (G$^*$) holds if and only if $k(x, \{u_a\})$ has transcendence degree $1$ over $K_0$.
4. (G) holds if and only if $u_a \in B'_1$ for each $a \in A$, and if and only if $B'_1 = B'_G$.
5. (G) implies (G$^*$).
6. If (G$^*$) holds, then $B'_G = B'_1(Gs_1)$, and $B'_G/B'_1$ is a finite immediate extension of henselian fields. So (G$^*$) without (G) means that $B'_1$ has the proper finite immediate extension $B'_G$ inside $L(y)$.

Status: elementary, from Lemma 4.5.4. A result of this project from the referee report on the research notes on box H2, which asks for this form in the handbook.

This statement is not in Lean.

*Proof.* The elements $y, s_1, s_2$ are algebraically independent over $k$, because $L(y)$ is algebraic over $k(y, s_1, s_2)$ and has transcendence degree $m + 2$ over $k$. So $s_1$ is transcendental over $k(y)$.

(1) For $\sigma \in G$, $\sigma(s_1) = \sum_a\chi_a(\sigma)y^au_a$ lies in $k(y, \{u_a\})$. Conversely, by Lemma 9.50.3, part 2, with $B_1 = L$, $y^au_a = |G|^{-1}\sum_\sigma\chi_a(\sigma)^{-1}\sigma(s_1)$, so $u_a \in k(y, Gs_1)$.

(2) The field $B_0(y)$ is finite over $B_0$, so it is henselian. It contains $k(y, \{u_a\}) = k(y, Gs_1)$, so it contains $B'_G$. The field $B'_G$ is henselian and contains $k(x, \{u_a\})$ and $y$, so it contains $B_0$ and $B_0(y)$. So $B'_G = B_0(y)$. Each $\sigma \in G$ fixes $B_0 \subseteq L$ and maps each $y_i$ to a root of unity times $y_i$, so $\sigma(B'_G) = B'_G$. The inclusions hold by Lemma 3.52.1, part 1.

(3) By part 1, $k(y, Gs_1) = k(y, \{u_a\})$ is finite over $k(x, \{u_a\})$, so the two fields have the same transcendence degree over $k(y)$ and over $K_0$. The field $k(y, Gs_1)$ contains $k(y, s_1)$, which has transcendence degree $1$ over $k(y)$. So $k(y, Gs_1)$ is algebraic over $k(y, s_1)$ if and only if its transcendence degree is $1$.

(4) Assume (G). Then $\sigma(s_1) \in B'_1$ for each $\sigma$, so $k(y, Gs_1) \subseteq B'_1$, and $u_a \in B'_1$ by part 1. If $u_a \in B'_1$ for each $a$, then $B'_G = h(k(y, \{u_a\})) \subseteq B'_1$, so $B'_1 = B'_G$ by part 2. If $B'_1 = B'_G$, then $B'_1$ is $G$-stable by part 2, which is (G).

(5) Under (G), each $\sigma(s_1)$ lies in $B'_1$, which is algebraic over $k(y, s_1)$.

(6) Under (G$^*$), $k(y, Gs_1)$ is finitely generated and algebraic over $k(y, s_1)$, so $B'_1(Gs_1)$ is finite over $B'_1$. So it is henselian, and it contains $k(y, Gs_1)$. So $B'_G \subseteq B'_1(Gs_1) \subseteq B'_G$. Both $B'_1$ and $B'_G$ lie between $k(y)$ and $L(y)$, so both have the value group $\Gamma'$ and the residue field $k$. The extension is proper exactly when (G) fails, by part 4. $\square$

**Theorem 9.50.10 (the typed descent under (G$^*$)).** Let $L$ be as in Definition 9.1.5, and let $L(y) = h(k(y, s_1, s_2))$. Assume (G$^*$) and (t). Then $\mathrm{HR}^{tt}(L)$ holds. In particular there are $u, V \in L$ with $L = h(k(x, u, V))$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them, with its repairs on the distance of $s_2$ and on the cited input. It is from Theorem 9.26.11, Theorem 4.1.2 (part 1), and Theorems 2.6.7 and 4.2.5. Theorem 4.1.2 is a result of this project, and it is not in Lean. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.50.9, parts 2 and 6, $B'_G$ is henselian and $G$-stable, $h(k(y)) \subseteq B'_1 \subseteq B'_G$, $B'_G = h(k(y, Gs_1))$ with the finite set $Gs_1$, and $B'_G/B'_1$ is algebraic. By (t), $s_2$ is a t-element over $B'_1$. Proposition 9.26.5, part 2, with $B = B'_1$ and $B' = B'_G$ gives $\operatorname{dist}(s_2, B'_G) = \operatorname{dist}(s_2, B'_1)$, and $s_2$ is a t-element over $B'_G$. The field $B'_G(s_2)^h$ is henselian and contains $k(y, s_1, s_2)$, so it equals $L(y)$. The extension $L(y)/B'_G$ is immediate, because both fields have the value group $\Gamma'$ and the residue field $k$. So $s_2$ is a t-coordinate of $L(y)$ over $B'_G$, and Proposition 9.50.6 with $B' = B'_G$ and $T = s_2$ gives $\mathrm{HR}^{tt}(L)$. $\square$

The cost of the two versions differs. With (G) kept, dropping (D) costs Kuhlmann's Theorem 2.6.7 (Corollary 9.50.8). With (G$^*$) in place of (G), it also costs Theorem 4.1.2, part 1, for a base $B'_G \cap L$ that is not a monomial base. Now we read these results in the language of Section 9.28.

**Corollary 9.50.11 (Proposition 9.28.32 and Target statement 9.28.34 without (D)).** Let $L$ be as in Definition 9.1.5 with $L = L_s$, assume the hypothesis of Lemma 9.28.31 with $n \ge 1$, and let $L(y) = h(k(y, \theta', z))$ as there. Put $B'_1 = h(k(y, z))$.

1. Assume (G) for $z$ and (t) for $\theta'$ over $B'_1$. Then $\mathrm{HR}^{tt}(L)$ holds, so T5-HR holds for $L$.
2. Assume (G$^*$) for $z$, that is, each $\sigma(z)$ is algebraic over $k(y, z)$, and (t). Then $\mathrm{HR}^{tt}(L)$ holds.
3. The second claim of Proposition 9.28.32 holds as stated, and it uses neither (G) nor (D).
4. Let part 1 of Target statement 9.28.34 be weakened: the last partner $z$ need only satisfy (G$^*$), and (D) is dropped. Then this weakened part 1 and part 2 still give T5-HR for $L_s$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them. Part 1 is from Theorem 9.26.11 and Theorem 2.6.7 [ER2, Theorem 2.3]. Parts 2 and 4 are from Theorem 9.26.11, Theorem 4.1.2 (part 1), and Theorems 2.6.7 and 4.2.5. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Part 1 is Corollary 9.50.8 with $s_1 = z$ and $s_2 = \theta'$, and part 2 is Theorem 9.50.10 with the same choice. Part 3 is the proof of the second claim of Proposition 9.28.32, which applies Proposition 9.26.8 with $B = B'_1$ and uses only $y, z \in L_{n - 1}$. Part 4 follows from part 2, exactly as Proposition 9.28.32 follows from Corollary 9.26.14. For $n = 0$ there is nothing to prove. $\square$

Two remarks place the conditions. If $z \in L$, in particular if $z = t_2$, then $\sigma(z) = z$, and (G) and (G$^*$) both hold (Remark 9.28.33). For a first generator outside $L$, (G$^*$) can hold while (G) fails. The next example shows this in the data of Theorem 9.28.23.

**Example 9.50.12 (a first generator with (G$^*$) and without (G)).** Take the data of Theorem 9.28.23: $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, Setting H inside the Hahn field $H$, and $t_1 = \wp(x_1^{-2}s)$ as in Proposition 4.4.5. In this example we write $\eta = x_1^{-2}s$ for the element called $\sigma$ in Section 9.28, because $\sigma$ denotes elements of $G$ here. So $\wp(\eta) = t_1$ and $\operatorname{dist}(\eta, K_0) = -1$. Put $L = N_2(\eta)$. Let $n_0 \ge 2$, take $a \in \{0, \dots, n_0 - 1\}^m$ with $a \ne 0$, so that $\nu(y^a) > 0$, and put
$$s_1 = t_1 + y^a\eta = P(\eta), \qquad P = X^p + (y^a - 1)X \in k(y)[X].$$

1. $L$ is as in Definition 9.1.5, $[L : N_2] = p$, and $L = h(k(x, \eta, t_2))$.
2. (G$^*$) holds for $s_1$.
3. $\operatorname{dist}(s_1, K') = -p$. So (D) holds for $s_1$.
4. $\eta \notin B'_1 = h(k(y, s_1))$, and (G) fails for $s_1$.

Status: a result of this project, new in the referee report on the research notes on box H2. The proof has not had an outside reading. Whether $s_1$ is the first member of a typed pair is open.

This statement is not in Lean.

*Proof.* (1) The field $H$ is henselian (Theorem 4.2.7), and it contains $x$, $t_1$, $t_2$ and $\eta$. So $N_2 \subseteq H$ by Lemma 3.52.1, part 1, and $L = N_2(\eta) \subseteq H$. So $L$ has the value group $\Gamma$ and the residue field $k$, and $L/N_2$ is immediate. The element $t_2$ is a t-element over $N_1$ (Lemma 9.28.22, part 2), so $\eta \notin N_2$ by Lemma 9.28.14. Since $\wp(\eta) = t_1 \in N_2$, the extension $N_2(\eta)/N_2$ is an Artin-Schreier extension of degree $p$. The field $L$ is henselian and contains $k(x, \eta, t_2) \ni t_1$, and $h(k(x, \eta, t_2))$ contains $N_2$ and $\eta$. So $L = h(k(x, \eta, t_2))$.

(2) For $\sigma \in G$, $\sigma(s_1) = t_1 + \chi_a(\sigma)y^a\eta$ lies in $k(y, \eta)$. The element $\eta$ is a root of $P(X) - s_1$, a polynomial of degree $p$ over $k(y, s_1)$. So $\sigma(s_1)$ is algebraic over $k(y, s_1)$.

(3) By Lemma 4.5.1, $\operatorname{dist}(\eta, C) = \operatorname{dist}(\eta, K_0) = -1$. Lemma 4.5.5, part 2, with $B_1 = L$ gives $\operatorname{dist}(\eta, K') = -1$. The element $\eta$ is transcendental over $K'$, because $\wp(\eta) = t_1$ is transcendental over $K_0$ (Proposition 4.4.5) and $K'$ is algebraic over $K_0$. Put $M = K'(\eta)^h \subseteq L(y)$. It lies between $K'$ and $L(y)$, so $M/K'$ is immediate. So $\eta$ is a coordinate of $M$ over the henselian monomial base $K'$ in the sense of Section 4.5, and a t-coordinate by Example 9.26.4, part 1. Now compute the Taylor coefficients of $P$: $P^{[1]} = y^a - 1$, $P^{[i]} = 0$ for $1 < i < p$, and $P^{[p]} = 1$. Since $\nu(y^a) > 0$, $\beta_1(P) = 0$, and $\beta_p(P) = 0$. With $\delta = -1$ the two values are $\beta_1(P) + \delta = -1$ and $\beta_p(P) + p\delta = -p < -1$. So $\mu_P = -p$, and the minimum is attained only at $i = p$, so $M_\eta(P) = \{p\}$. Proposition 9.26.6 gives $\operatorname{dist}(s_1, K') = \mu_P = -p$.

(4) Assume $\eta \in B'_1 = K'(s_1)^h$. Then $K'(s_1)^h$ contains $K'(\eta)^h = M$, and $M$ contains $s_1 = P(\eta)$, so $K'(s_1)^h = M$. The element $s_1$ is transcendental over $K'$ and has the finite distance $-p$ by part 3. So $\eta$ and $s_1$ are both coordinates of $M$ over $K'$. Lemma 4.5.11 with $W = \eta$, $W' = s_1$ and $f = P$ applies, because $\nu(s_1 - P(\eta)) = \infty$. It gives $M_\eta(P) = \{1\}$. This is against part 3. So $\eta \notin B'_1$. Now assume (G). The character $\chi_a$ is not trivial, because $a \ne 0$ in $A$ (Lemma 4.5.4). Take $\sigma \in G$ with $\chi_a(\sigma) = \zeta \ne 1$. Then $s_1 - \sigma(s_1) = (1 - \zeta)y^a\eta$ lies in $B'_1$, and $y \in B'_1$, so $\eta \in B'_1$. This is false. So (G) fails. $\square$

In the language of Lemma 9.50.9, the components of $s_1$ are $u_0 = t_1$ and $u_a = \eta$, and $B'_G = h(k(y, \eta))$ is the proper finite immediate extension $M$ of $B'_1$ of degree $p$. It is open whether $s_1$ is the first member of a typed pair $(s_1, s_2)$. For $s_2 = t_2$ this needs $L(y) = h(k(y, s_1, t_2))$, that is, $\eta \in h(k(y, s_1, t_2))$, and we do not decide this.

### Part D. Untyped data

If the second generator has no type condition, the tools of Section 4.5 do not apply. Kuhlmann's Theorem 2.6.8 replaces them, at a price: the base must be separable-algebraically maximal.

**Proposition 9.50.13 (untyped descent over a separable-algebraically maximal base).** Let $L$ be as in Definition 9.1.5. Let $c \in L$, and put $B = h(k(x, c))$. Assume that $B$ is separable-algebraically maximal, that $L/B$ is separable, and that $L(y) = B(y)(T)^h$ for some $T \in L(y)$, with no condition on the type or the distance of $T$. Then $L = h(k(x, c, V))$ for some $V \in L$. So T5-HR holds for $L$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them, with its two repairs: the case split follows the embedding hypothesis of Theorem 2.6.8, and the transcendence basis lies in the function field. It is from Theorems 2.6.7 and 2.6.8 [ER2, Theorems 2.3 and 1.4]. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Setup. If $c$ were algebraic over $K_0$, then $L(y) = B(y)(T)^h$ would have transcendence degree at most $1$ over $k(y)$. So $c$ is transcendental over $K_0$, and $L$ has transcendence degree $1$ over $B$. Write $L = N_2(\theta_1, \dots, \theta_r)$. Write $T = \sum_ay^aT_a$ with $T_a \in L$ (Lemma 4.5.4), and put
$$F_1 = B(t_1, t_2, \theta_1, \dots, \theta_r, \{T_a\}) \subseteq L.$$
Then $h(F_1) = L$, because $h(F_1)$ contains $N_2$ and the $\theta_i$. The extension $F_1/B$ is a valued function field of transcendence degree $1$. It is separable, because $L/B$ is separable, and immediate, because $F_1 \subseteq L$. The valuation has rank one. The element $T$ lies in $F_1(y)$, and it is transcendental over $B(y)$, because $L(y)$ is algebraic over $B(y)(T)$ and has transcendence degree $1$ over $B(y)$.

The extension $B(y)/B$ is tame (Definition 2.6.1). Let $E'$ be a field with $B \subseteq E' \subseteq B(y)$. By Lemma 4.5.4, $e(B(y)/B) = n_0^m = [B(y) : B]$, and the residue field of $B(y)$ is $k$. The index $e(E'/B)$ divides $n_0^m$, so it is prime to $p$, which is (TE1), and (TE2) holds because the residue fields are equal to $k$. The fundamental inequality (Theorem 4.2.10) gives $e(E'/B) \le [E' : B]$ and $e(B(y)/E') \le [B(y) : E']$. The products of the two sides are $n_0^m = n_0^m$, so both are equalities, which is (TE3).

The compositum $F_1.B(y) = F_1(y)$ lies in $L(y) = B(y)(T)^h$, and $T \in F_1(y)$. So $F_1(y)/B(y)$ is henselian rational in the sense of Definition 2.6.2, with the transcendence basis $\{T\}$ inside $F_1(y)$.

Case 1: there is an embedding $\iota$ of $F_1$ into $B^c$ over $B$ that respects the valuations. Then $\iota(F_1)$ is a separable subextension of $B^c/B$. Let $V \in F_1$ be a separating transcendence basis of $F_1/B$. Then $\iota(V)$ is one of $\iota(F_1)/B$, and Theorem 2.6.7 gives $\iota(F_1) \subseteq B(\iota(V))^h$. The isomorphism $B(V) \to B(\iota(V))$ induced by $\iota$ extends to an isomorphism $\tilde\iota$ of the henselizations that respects the valuations. Then $\tilde\iota^{-1} \circ \iota$ is an embedding of $F_1$ into $B(V)^h$ over $B(V)$ that respects the valuations. Lemma 3.52.1, part 4, with $H = L$, $E_1 = B(V)$ and $E_2 = F_1$ gives $h(F_1) = h(B(V))$.

Case 2: there is no such embedding. This is the hypothesis of Theorem 2.6.8. Apply it with the base $B$, which is separable-algebraically maximal of rank one, the function field $F_1$, and the tame extension $B(y)$ in the place of its $L$. It gives that $F_1/B$ is henselian rational: there is $V \in F_1$, transcendental over $B$, with an embedding of $F_1$ into $B(V)^h$ over $B(V)$. Lemma 3.52.1, part 4, gives $h(F_1) = h(B(V))$.

In both cases $L = h(F_1) = h(B(V)) = h(k(x, c, V))$, by Lemma 3.52.1, part 2, since $k(x, c, V) \subseteq B(V) \subseteq h(k(x, c, V))$. $\square$

The hypothesis on $B$ is a real restriction. The field $N_1$ can fail it: by Remark 9.6.8, item (B2), the defect step $\wp(\theta) = t_1$ is a proper separable immediate extension of $N_1$. Lemma 9.50.2 does not give $L/B$ separable, because $B$ is transcendental over $K_0$. And TD2 gives no base $B$ at all: a bare pair $(s_1, s_2)$ does not single out a field $B \subseteq L$ with $L(y) = B(y)(T)^h$.

The components of an untyped pair still give a separating pair downstairs.

**Lemma 9.50.14 (a separating pair of components).** Let $L(y) = h(k(y, s_1, s_2))$, and let $u_{j, a} \in L$ be the components of $s_j$. Then there are $a, b \in A$ such that $(u_{1, a}, u_{2, b})$ is a separating transcendence basis of $L$ over $K_0$, and $L$ is finite and separable over $B_2 = h(k(x, u_{1, a}, u_{2, b}))$.

Status: elementary. A result of this project from the research notes on box H2, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Put $E_1 = k(y, s_1, s_2, \{u_{j, a}\}) \subseteq L(y)$. A henselization is a separable algebraic extension, so $E_1$ is finite and separable over $k(y, s_1, s_2)$. So $(s_1, s_2)$ is a separating transcendence basis of $E_1/k(y)$, and $ds_1 \wedge ds_2 \ne 0$ in $\Lambda^2\Omega_{E_1/k(y)}$. Since $s_j = \sum_ay^au_{j, a}$ and $d(y^au) = y^a\,du$ over $k(y)$,
$$ds_1 \wedge ds_2 = \sum_{a, b \in A}y^{a}y^{b}\,du_{1, a} \wedge du_{2, b}.$$
So $du_{1, a} \wedge du_{2, b} \ne 0$ for some $a, b$. Then $(u_{1, a}, u_{2, b})$ is a separating transcendence basis of $E_1/k(y)$, and $E_1$ is finite separable over $k(y, u_{1, a}, u_{2, b})$. As in Theorem 9.50.7, (c) implies (d), $h(k(y, u_{1, a}, u_{2, b})) = B_2(y)$. The compositum $B_2(y)E_1$ is finite over $B_2(y)$, so it is henselian. It contains $k(y, s_1, s_2)$, so it equals $L(y)$. So $L(y)$ is finite and separable over $B_2(y)$. Lemma 4.5.4 for $B_2$ and for $L$ gives $[L : B_2] = [L(y) : B_2(y)]$. The extension $B_2(y)/B_2$ is separable, so $L(y)/B_2$ is separable, and so is $L/B_2$. Since $B_2$ is separable algebraic over $k(x, u_{1, a}, u_{2, b})$, the pair is a separating transcendence basis of $L$ over $K_0$. $\square$

The lemma does not give $L = B_2$, and it does not single out the right components. The next example shows how the hypotheses of this part depend on the presentation, while the conclusion does not.

**Example 9.50.15 (presentations of $N_2(\theta)$).** Take the data of Theorem 9.28.23, with $\wp(\theta) = g = t_1 + \kappa_0t_2^p$ and $L = N_2(\theta)$. By Theorem 9.28.41, $L(y) = h(k(y, t_2, \theta))$, and $\theta$ is a t-element over $h(k(y, t_2))$, for each $n_0$. Let $n_0 \ge 2$, and take $a, b \in \{0, \dots, n_0 - 1\}^m$, both nonzero. Take $\sigma \in G$ with $\chi_a(\sigma) = \zeta \ne 1$.

1. $s_1 = t_2$, $s_2 = \theta$. Then (G), (D) and (t) hold (Theorem 9.28.41, part 3), and Corollary 9.26.14 applies.
2. $s_1 = \theta + y^at_2$, $s_2 = t_2$. These generate $k(y, \theta, t_2)$, so $L(y) = h(k(y, s_1, s_2))$. In this order (G$^*$) fails. In the other order, $(t_2, \theta + y^at_2)$, (G) holds, and Corollary 9.50.8 applies.
3. $s_1 = \theta + y^at_2$, $s_2 = t_2 + y^b\theta$. Then $L(y) = h(k(y, s_1, s_2))$, and (G$^*$) fails in both orders. But Lemma 9.50.3 gives $L = h(k(x, \theta, t_2))$ directly.
4. In item 3, the pairs $(a', b')$ with $du_{1, a'} \wedge du_{2, b'} \ne 0$ in Lemma 9.50.14 are $(0, 0)$ and $(a, b)$. Both give $B_2 = h(k(x, \theta, t_2)) = L$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The elements $x, \theta, t_2$ are algebraically independent over $k$ (Theorem 9.28.23, part 4).

(1) This is Theorem 9.28.41, part 3.

(2) Since $t_2 = s_2$ and $\theta = s_1 - y^as_2$, $k(y, s_1, s_2) = k(y, \theta, t_2)$. Now $\sigma(s_1) = \theta + \zeta y^at_2$, so $k(y, s_1, \sigma(s_1))$ contains $(1 - \zeta)y^at_2$, and so $t_2$ and $\theta$. It has transcendence degree $2$ over $k(y)$, so $\sigma(s_1)$ is not algebraic over $k(y, s_1)$. In the other order, the first generator $t_2$ lies in $L$, so (G) holds (Exercise 7 of Section 9.26 with $b = 0$). The element $\theta$ is a t-element over $B' = h(k(y, t_2))$ (Theorem 9.28.41, part 2), so $\theta + y^at_2$ is a t-element over $B'$ by Lemma 9.26.7, part 2, with $b = 1$ and $c = y^at_2 \in B'$. So (t) holds. The hypothesis of TD2 is symmetric in $s_1$ and $s_2$, so we may choose the order.

(3) The linear system $s_1 = \theta + y^at_2$, $s_2 = y^b\theta + t_2$ has the determinant $1 - y^{a + b}$, which is not $0$, because $\nu(y^{a + b}) > 0$. By Cramer's rule, $\theta, t_2 \in k(y, s_1, s_2)$, so $k(y, s_1, s_2) = k(y, \theta, t_2)$ and $L(y) = h(k(y, s_1, s_2))$. The argument of item 2 shows that (G$^*$) fails for $s_1$, and the same argument with a $\sigma$ with $\chi_b(\sigma) \ne 1$ shows that it fails for $s_2$. The components of $s_1$ are $u_{1, 0} = \theta$ and $u_{1, a} = t_2$, and those of $s_2$ are $u_{2, 0} = t_2$ and $u_{2, b} = \theta$. All other components are $0$. Lemma 9.50.3 with $B_1 = L$ and $S = \{s_1, s_2\}$ gives $L = h(k(x, \theta, t_2))$.

(4) A pair with a zero component gives $0$. The remaining pairs are $(0, 0)$ with $(\theta, t_2)$, $(0, b)$ with $(\theta, \theta)$, $(a, 0)$ with $(t_2, t_2)$, and $(a, b)$ with $(t_2, \theta)$. The forms $d\theta \wedge d\theta$ and $dt_2 \wedge dt_2$ are $0$. The forms $d\theta \wedge dt_2$ and $dt_2 \wedge d\theta$ are not $0$, because $\theta, t_2$ are algebraically independent over $k(y)$ and $k(y, \theta, t_2)$ is purely transcendental over $k(y)$. $\square$

The hypotheses (G), (G$^*$) and (t) depend on the presentation $(s_1, s_2)$, and the conclusion of TD2 does not. Once a typed form exists for $L$, TD2 holds for every presentation, however bad (Lemma 9.50.1, part 1, and Theorem 9.50.7).

### Part E. T5-HR for $m = 1$

Section 9.2 proves that M($F$) holds when $m = 1$ (Theorem 9.2.4), and it does not treat the finite immediate extensions of $N_2$. For $m = 1$ the value group is discrete, and every element of $L$ lies in the closure of $C$. Then Kuhlmann's Theorem 2.6.7 gives T5-HR in one step.

**Theorem 9.50.16 (T5-HR in the closure of $C$, and for $m = 1$).** Let $L$ be as in Definition 9.1.5.

1. If $m = 1$, then $\operatorname{dist}(z, C) = \infty$ for each $z \in L$.
2. Assume that $\operatorname{dist}(z, C) = \infty$ for each $z \in L$. Then $L = h(k(x, T_1, T_2))$ for some $T_1, T_2 \in L$. So T5-HR holds for $L$, and TD2 holds for $(L, n_0, y)$ for every $n_0$ and $y$.
3. If $m \ge 2$, the hypothesis of part 2 forces $\lambda_1 = \lambda_2 = \infty$ and $L_s = N_2$, so $L/N_2$ is purely inseparable.

Status: a result of this project from the research notes on box H2, checked by the referee report on them. It is a short consequence of Kuhlmann's Theorem 2.6.7 [ER2, Theorem 2.3], and it is new to the handbook. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.1.3, $m \ge 1$, and for $m = 1$ the group $\Gamma = \mathbb{Z}\nu(x_1)$ is discrete. Let $z \in L \setminus C$. The extension $C(z)/C$ is immediate, since it lies in $L$. By Lemma 4.5.2, the set $\nu(z - C)$ has no largest element. It lies in $\Gamma = \mathbb{Z}\nu(x_1)$, and a subset of this group that is bounded above has a largest element. So the set is not bounded above. This is Lemma 9.2.2, part 2, and it is the argument of Theorem 9.2.4, part 1, where $K_0$ is dense in $F$. So $\operatorname{dist}(z, C) = \infty$.

(2) Write $L = N_2(\theta_1, \dots, \theta_r)$, and put $F = C(t_1, t_2, \theta_1, \dots, \theta_r) \subseteq L$. By hypothesis $F \subseteq \hat C$, a completion of $C$. The field $F$ is finitely generated of transcendence degree $2$ over $C$, and it is separable over $C$ by Lemma 9.50.2, part 2. So $F$ is a separable subextension of $C^c/C$, and it has a separating transcendence basis $(T_1, T_2) \subseteq F$. Theorem 2.6.7 gives $F \subseteq C(T_1, T_2)^h$, inside the henselian field $\hat C$. Lemma 3.52.1, part 4, with $H = L$ gives $h(F) = h(C(T_1, T_2))$. The field $h(F)$ contains $N_2$ and the $\theta_i$, so $h(F) = L$. The field $h(k(x, T_1, T_2))$ is henselian and contains $C$, $T_1$ and $T_2$, and it lies in $h(C(T_1, T_2))$. So $L = h(k(x, T_1, T_2))$. TD2 follows by Lemma 9.50.1, part 1.

(3) Let $m \ge 2$. Then $\lambda_1 = \operatorname{dist}(t_1, C) = \infty$ and $\lambda_2 = \operatorname{dist}(t_2, N_1) \ge \operatorname{dist}(t_2, C) = \infty$. Let $z \in L_s$. It is separable algebraic over $N_2$, and it lies in the closure of $N_2$ in $\hat L$, which is a completion of $N_2$. A henselian field of rank one is separable-algebraically closed in its completion (the remark after Theorem 2.6.7). So $z \in N_2$, and $L_s = N_2$. $\square$

So for $m \ge 2$ the theorem is new only for purely inseparable $L$ in the closure of $C$. For $m = 1$ it covers every $L$. Section 2.6 lists the first level case $m = 1$ as known, and Theorem 9.50.16 is its analogue at the second level.

### Part F. The reduction and the Lean side

We now name the two statements that remain between TD2 and the results above.

- (TQ) *The type question* for $(L, n_0, y)$: if $L(y) = h(k(y, s_1, s_2))$ for some $s_1, s_2$, then $L(y)$ has a typed pair $(s'_1, s'_2)$.
- (TDG) *The typed descent* for $(L, n_0, y)$: if $(s_1, s_2)$ is a typed pair, then $\mathrm{HR}^{tt}(L)$ holds.
- (TDG$^\circ$) TDG restricted to the typed pairs for which some $\sigma(s_1)$ with $\sigma \in G$ is transcendental over $k(y, s_1)$.

**Proposition 9.50.17 (the reduction).** Let $L$ be as in Definition 9.1.5.

1. If TQ and TDG hold for $(L, n_0, y)$, then TD2 holds for $(L, n_0, y)$. If also $L(y) = h(k(y, s_1, s_2))$ for some $s_1, s_2$, then $\mathrm{HR}^{tt}(L)$ holds.
2. TDG holds for each typed pair with (G$^*$). So TDG for $(L, n_0, y)$ is equivalent to TDG$^\circ$ for $(L, n_0, y)$.
3. If $\mathrm{HR}^{tt}(L)$ holds, then TDG and TD2 hold for $(L, n_0, y)$ for every $n_0$ and $y$.
4. TD2 holds for $(L, n_0, y)$ if there are $c$ and $T$ as in Proposition 9.50.13.
5. TD2 holds for every $L$ if $m = 1$, and for every $L$ in the closure of $C$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them. Part 2 has the cited input of Theorem 9.50.10, part 4 that of Proposition 9.50.13, and part 5 that of Theorem 9.50.16. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $L(y) = h(k(y, s_1, s_2))$. TQ gives a typed pair, and TDG gives $\mathrm{HR}^{tt}(L)$, which gives T5-HR for $L$. (2) is Theorem 9.50.10: a typed pair either has (G$^*$) or is a pair of TDG$^\circ$. (3) The conclusion of TDG is then true, and so is the conclusion of TD2. (4) is Proposition 9.50.13. (5) is Theorem 9.50.16. $\square$

Two statements are open: TDG$^\circ$ and TQ. In TDG$^\circ$ the $G$-stable field $B'_G$ has transcendence degree $2$ over $k(y)$ (Exercise 6). Then $L(y)$ is algebraic over $B'_G$, and the descent in one variable has no base to act on. TQ does not need the tame base change: for $n_0 = 1$ its hypothesis is T5-HR for $L$, and it asks for a typed pair. This is the type problem of Remark 9.6.8, item (B2), and of Proposition 9.26.30, part 3, and it belongs with the question (AM$^*$) of Proposition 9.26.9.

The contrapositives of the results above describe a counterexample to TD2.

**Corollary 9.50.18 (the shape of a counterexample).** Let $L(y) = h(k(y, s_1, s_2))$ for some $n_0$, $y$, $s_1$, $s_2$, and assume that T5-HR fails for $L$, so that TD2 fails for $(L, n_0, y)$. Then:

1. $n_0 \ge 2$ and $m \ge 2$;
2. $L \ne N_2$, and $L$ lies in none of the families where T5-HR is known: Proposition 9.6.10, Theorem 9.28.23, part 4, Theorem 9.28.41, Corollary 9.28.50 and Example 9.6.19;
3. $\mathrm{HR}^{tt}(L)$ fails, so for every $(n'_0, y')$ no henselian $B$ with $C \subseteq B \subseteq L$ that is the henselization of a field finitely generated of transcendence degree $1$ over $K_0$ carries a t-coordinate of $L(y')$ over $B(y')$;
4. in both orders of $(s_1, s_2)$, either (G$^*$) fails for the first generator, or the second generator is not a t-element over the henselization of $k(y)$ and the first;
5. there are no $c$ and $T$ as in Proposition 9.50.13;
6. some element of $L$ has finite distance from $C$.

Status: a result of this project from the research notes on box H2, checked by the referee report on them, with its repair of the wording of item 3. Each item has the cited input of the result that it inverts. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Each item is the contrapositive of a cited result. Item 1 uses Lemma 9.50.1, part 2, Theorem 9.50.16 and Lemma 9.1.3. Item 2 uses that T5-HR holds for $N_2$ and for the fields of the cited results. Item 3 is Theorem 9.50.7, (c) implies (a). Item 4 is Theorem 9.50.10, item 5 is Proposition 9.50.13, and item 6 is Theorem 9.50.16. $\square$

We have no candidate for such a field, and we have no method that could certify one.

**Remark 9.50.19 (the Lean side).** The Lean names below are in tamnd/singularity-lean.

1. Box A4 is `Singularity.T5Assembly.HenselianRationalSecondLevel`, TD2 is `Singularity.T5TameSecondLevel.TameDescentSecondLevel`, HRAB is `Singularity.T5TameSecondLevel.HenselianRationalAfterBaseChange`, and $\mathrm{HR}^t$ is `Singularity.T5SecondLevelType.HenselianRationalAfterBaseChangeType`. The theorem `Singularity.T5TameSecondLevel.henselianRationalSecondLevel_of_tameDescent` gives A4 from TD2 and HRAB. The theorem `Singularity.T5SecondLevelType.henselianRationalSecondLevel_of_type` gives A4 from a hypothesis `hD` for TD2 and a hypothesis `hU` for $\mathrm{HR}^t$.
2. By Proposition 9.26.29, $\mathrm{HR}^t$ gives A4 through Theorem 9.26.11 alone. So `hD` can be removed from `henselianRationalSecondLevel_of_type` as soon as Theorem 9.26.11 is in Lean. This does not need Lemma 9.50.5, Proposition 9.50.6 or Theorem 4.1.2.
3. The cost is a port of Theorem 9.26.11. By Remark 9.26.31, item 4, this is a port of the whole first level descent, with the algebraic point test in the place of the maximality of the monomial base. It is not a short lemma.
4. Theorem 4.1.2 is not in Lean. Only the complete case of the first level, Theorem 3.57.5, part 4, is in Lean, as `Singularity.T4Assembly.HenselianRationalCompleteFirstLevel`. Theorem 2.6.7 is not in Lean either.
5. If the upstream steps deliver $L_s(y) = h(k(y, \theta', z))$ as in Target statement 9.28.34, the cheapest Lean route keeps (G) and (D) in a first port of Corollary 9.26.14. That costs Theorem 9.26.11 twice, and (D) holds in the known cases ($z = t_2$ with $\lambda_2 < \infty$, Remark 9.28.33). The removal of (D) is a result on paper (Corollary 9.50.8 and Theorem 9.50.10). In Lean it would cost Theorem 2.6.7, and with (G$^*$) also Theorem 4.1.2, part 1.
6. TD2 stays an open named proposition. It leaves the critical path only on the route through $\mathrm{HR}^t$. On the route through HRAB, `henselianRationalSecondLevel_of_tameDescent`, it stays.
7. The open content moves, and it does not shrink. By Theorem 9.50.7, $\mathrm{HR}^t$ for some $(n_0, y)$ is $\mathrm{HR}^{tt}$. So proving $\mathrm{HR}^t$ for every $L$ is T5-HR together with the type question TQ at $n_0 = 1$.

This statement is not in Lean.

### What stays open

1. TD2 (Remark 9.26.16), for presentations that are not typed over a base from $L$.
2. TDG$^\circ$: the typed descent for a typed pair whose first generator has a $G$-hull of transcendence degree $2$.
3. TQ: the type question, which at $n_0 = 1$ is the type problem of Remark 9.6.8, item (B2), and of Proposition 9.26.30, part 3.
4. In Example 9.50.12: whether $s_1$ is the first member of a typed pair, and in particular whether $\eta \in h(k(y, s_1, t_2))$.
5. Whether $\mathrm{HR}^{tt}$ holds for the field $L$ of Example 9.6.19, where T5-HR holds.
6. The Lean ports of Theorem 9.26.11, Theorem 2.6.7 and Theorem 4.1.2.

### Exercises

1. Let $s_1 = y^bu$ with $b \in A$ and $u \in L$. Show (G) through Lemma 9.50.9, part 4. *Hint:* the only nonzero component of $s_1$ is $u_b = u = y^{-b}s_1$, and it lies in $B'_1$. Compare Exercise 7 of Section 9.26.
2. In Example 9.50.12 with $p = 2$, compute $\mu_P$ and $M_\eta(P)$ directly. *Hint:* $P = X^2 + (y^a - 1)X$, and the two values are $\beta_1(P) - 1 = -1$ and $\beta_2(P) - 2 = -2$.
3. Show that $N_1$ is not separable-algebraically maximal in the data of Proposition 4.4.5. Then explain why Lemma 9.50.2 does not give $L/B$ separable for $B = h(k(x, c))$ with $c$ transcendental over $K_0$. *Hint:* for the first claim use Remark 9.6.8, item (B2). For the second, the proof of Lemma 9.50.2, part 2, uses $C' = C'^pK_0$, which needs $C'$ separable algebraic over $K_0$.
4. Let $M$ be the perfect hull of $K_0$ inside $\tilde\Omega$. Show that $M/K_0$ is not separable, and find where the proof of Lemma 9.50.2 fails for $M$. *Hint:* the value group of $M$ is $\bigcup_n p^{-n}\Gamma$, not $\Gamma$.
5. In Example 9.50.15, item 3, solve for $\theta$ and $t_2$ in terms of $s_1$ and $s_2$. *Hint:* Cramer's rule with the matrix with rows $(1, y^a)$ and $(y^b, 1)$.
6. Let $(s_1, s_2)$ be a typed pair, and let $\sigma(s_1)$ be transcendental over $k(y, s_1)$ for some $\sigma \in G$. Show that $B'_G$ has transcendence degree $2$ over $k(y)$, and that $L(y)$ is algebraic over $B'_G$. *Hint:* $k(y, s_1, \sigma(s_1)) \subseteq k(y, Gs_1)$, and $L(y)$ has transcendence degree $2$ over $k(y)$.
7. Show that $\mathrm{HR}^{tt}(L)$ is $\mathrm{HR}^t(L)$ with $n_0 = 1$. *Hint:* for $n_0 = 1$, $y = x$ and $B(y) = B$, and use Lemma 3.52.1, part 2, as in Theorem 9.50.7, (a) implies (b).

### What this section does not prove

1. It does not prove TD2, TDG$^\circ$ or TQ. Target T5-HR stays open for $m \ge 2$.
2. It does not decide whether the first generator of Example 9.50.12 completes to a typed pair.
3. It does not prove that $B_2 \ne L$ can occur in Lemma 9.50.14.
4. It gives no presentation for which the conclusion of TD2 fails, and no method to certify one.
5. It gives no Lean proof. None of its statements is in Lean, except part 1 of Lemma 9.50.1.

### The next step

Three steps are in order. First, decide whether $\eta \in h(k(y, s_1, t_2))$ in Example 9.50.12. A positive answer gives a typed pair with (G$^*$) and without (G), so Theorem 9.50.10 would then be needed and not only Corollary 9.50.8. Second, test TQ on the field of Example 9.6.19, where T5-HR is known and the type of a second generator is not. Third, on the Lean side, port Theorem 9.26.11 first, then Proposition 9.26.29, and then remove `hD` from `henselianRationalSecondLevel_of_type`. Corollary 9.26.14 with (G) and (D) comes next. The ports of Theorems 2.6.7 and 4.1.2 come last.

### Status

- Lemmas 9.50.1 to 9.50.5, Proposition 9.50.6, Theorem 9.50.7, Corollary 9.50.8, Theorem 9.50.10, Corollary 9.50.11, Proposition 9.50.13, Lemma 9.50.14, Example 9.50.15, Theorem 9.50.16, Proposition 9.50.17 and Corollary 9.50.18 are results of this project from the research notes on box H2. The referee report on those notes checked them, and we apply its repairs.
- Lemma 9.50.9 is the form that the referee report asks for. Example 9.50.12 is new in the referee report.
- The repairs that we apply: the direct arrow from (e) to (a) in Theorem 9.50.7 and the proof of the transcendence degree there; part 0 of Proposition 9.50.6 as a consequence; the use of Proposition 9.26.5, part 2, for the distance of $s_2$ in Theorem 9.50.10; the cited input in the status lines of Corollaries 9.50.8 and 9.50.11 and of Theorem 9.50.10; Example 9.50.12; the case split by the embedding hypothesis of Theorem 2.6.8 and the enlarged function field $F_1$ in Proposition 9.50.13; the citations of Lemma 9.2.2, Theorem 9.2.4 and Lemma 9.1.3 in Theorem 9.50.16; the wording of item 3 of Corollary 9.50.18; the restriction of Example 9.50.15 to presentations whose generation is proved; the correction that Theorem 4.1.2 is not in Lean; and the two stale rows of the table of Section 9.6.
- Left out, as the report asks: a heuristic on a descent by averaging over pairs, with its row of the table of tools; the heuristic that no counterexample is reachable; and a presentation with the first generator $\theta + y^at_1$, whose generation is not proved.
- Cited input: Theorem 9.26.11 throughout; Kuhlmann's Theorems 2.6.7 and 2.6.8 [ER2]; Theorem 4.2.5 [Kuh10]; and Theorem 4.1.2, part 1, a result of this project. The status line of each statement says which of them it uses.
- In Lean, only part 1 of Lemma 9.50.1 is proved, as `Singularity.T5SecondLevelType.tameDescentSecondLevel_of_henselianRationalSecondLevel`. None of the other statements is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A typed form of henselian rationality does not see the tame base change: a t-coordinate upstairs over a base from $L$ comes down to a t-coordinate downstairs, and the base itself comes down by the first level theory (Theorem 9.50.7). So box A4 needs the typed descent of Theorem 9.26.11, not TD2 in full. The hypothesis (D) of Corollary 9.26.14 only served to make the base of the descent a henselian rational field over $K_0$, and Kuhlmann's results on henselian rationality [ER2] give this in general. Kuhlmann deduces the tame descent of Theorem 2.6.8 from Theorem 14.5 of Kuhlmann and Vlahu [KV]. The pseudo Cauchy sequences of Kaplansky [Kap42] enter through Definition 9.26.2 and Section 4.5. A referee of the project checked the research notes and asked for the repairs that are in this text. Example 9.50.12 is the referee's own addition.

- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508, with the numbers of the arXiv version of 25 January 2019. Used: Theorems 2.3 and 1.4, through Theorems 2.6.7 and 2.6.8, in Lemma 9.50.5, Corollaries 9.50.8 and 9.50.11, Theorem 9.50.10, Proposition 9.50.13 and Theorem 9.50.16.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their types, through Definition 9.26.2 and Lemma 4.5.2.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Theorem 4.2.5, in Lemma 9.50.5, part 2.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Theorem 14.5, as the source of the descent along a tame extension that Theorem 2.6.8 states, in Proposition 9.50.13.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, completions in rank one, and the fact that a henselian field of rank one is separable-algebraically closed in its completion, in Theorem 9.50.16, part 3.
