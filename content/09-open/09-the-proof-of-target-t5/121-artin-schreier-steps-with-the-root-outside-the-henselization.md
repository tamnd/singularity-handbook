---
title: "Artin-Schreier steps with the root outside the henselization of the base"
nodes: []
sources: [Kap42, Kuh-book, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Artin-Schreier steps with the root outside the henselization of the base

Question 9.8.26 asks whether some field with $\tau = 2$ lies in cell 4. It is leaf R-CP1 of Target T5. A negative answer makes (O2) empty (Remark 9.19.1). Section 9.117 studied one kind of candidate: a field $F = K'(y)$ made from a field $K'$ of cell 3 by one Artin-Schreier step $y^2 + y = f$ of degree two, with $y$ in the henselization $K'^h$. All those steps give cell 3. This section studies the same steps with no condition on $y$. The case $y \notin K'^h$ is new, and it is the only case in which a step over a field of cell at most 3 with $\tau = 2$ can give a field of (O2).

The main tool is a first entry with an algebraically maximal henselization. Let $K' = K_0(w, s)$, let $h(K_0(w))$ be algebraically maximal, and let $s$ have transcendental type over $K = K_0(w)$ at the distance $\Lambda$. Then every second entry over $K_0(w)$ in an immediate extension is good, and the question is only one of generation. For a representative $g = G(s)$ of the Artin-Schreier class of $f$ we define the root radius $r(g)$: the largest value $\nu(s'' - s)$ over the other solutions $s''$ of $G(s'') = g$. If $r(g) < \Lambda$, then $s$ lies in $h(K(g))$ by Krasner's lemma, and the step has a henselian good pair. So a step that gives (O2) must have every representative of large root radius, with a strong oscillation on the disc of radius $\Lambda$ around $s$.

We prove these things.

- Tools (Lemmas 9.121.2 to 9.121.7). An algebraically maximal first entry makes every second entry good, also in $\mathbb{M}$. The map $\varphi$ moves distances by an explicit function $\psi$. Density and the transcendental type pass from $y$ to $\varphi(y)$. If they do not pass back, then the base is not algebraically maximal. A henselian field $L$ is relatively algebraically closed in $h(L(x))$ when $x$ has transcendental type over $L$.
- Steps with the root in the henselization (Theorem 9.121.8, Corollary 9.121.9, Proposition 9.121.10). Over an algebraically maximal field $h(A)$ inside $F'^h$, the root of $y^2 + y = a + g$ with $a \in h(A)$ and $\nu(g) > 0$ lies in $F'^h$. Over every datum of Test 2 type with $\tau = 2$, every step of the shape of Section 9.117 has a henselian good pair, also when $g$ is only in $F'^h$.
- The relative algebraic closure of an algebraically maximal first entry (Theorem 9.121.11). If it is larger than $K_0(w)$, or if $F$ is rational over it, then $F$ lies in cell at most 3.
- The root radius (Definition 9.121.12 to Remark 9.121.17). A product criterion and an oscillation bound, a local derivative condition (LD), the dichotomy $s \in h(K(g))$ if and only if $r(g) < \Lambda$, and a linear twist that gives (LD) when the oscillation is positive.
- Steps over an algebraically maximal first entry (Theorem 9.121.18 and Corollary 9.121.19). A representative with $r < \Lambda$ gives a henselian good pair. A step in (O2) must satisfy five necessary conditions. Over the data of Test 2 type with $\tau = 2$ this applies with $(w, s) = (t_2, t_1)$, and it covers $F_{ell}$ again.
- The model case and conics (Proposition 9.121.20 to Example 9.121.24). The step $f = cws^2$ always lies in cell at most 3. The step $f = ct_2t_1^3$ lies in cell at most 3 if $\nu(c) \le 5\sqrt2 + 2$. At $\nu(c) = 8 + \sqrt2$ the cell is open.
- The single-step dichotomy (Theorem 9.121.25). A step in (O2) over a base of cell at most 3 with $\tau = 2$ is of kind (O-a) or of kind (O-b). This is not a reduction of Question 9.8.26 (Remark 9.121.26).
- The four steps of an (O2) datum (Propositions 9.121.27 to 9.121.30 and Example 9.121.31). Every field of (O2) is a step over four bases. One base is always in (O2), two bases have the same henselization, and what remains is whether three pairs can be good.
- One-class bases (Remark 9.121.32 to Remark 9.121.35). Theorem 9.34.8 and Theorem 9.53.18 give one-class members with $\tau = 2$ in cell 3. Over one such base there is a step with the root outside $K'^h$, and it lies in cell at most 3.

Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved here. They stay open.

No proof here uses (LOC), (LOC*), Proposition 9.55.7, part 2, the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No proof uses property M as an input.

### Setting

We keep the setting of Section 9.20. So $p = 2$, $k$ is algebraically closed, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^G))$. The field $H$ is henselian and maximally complete, and $\mathbb{M}$ is complete and algebraically closed [Kap42]. We put $u_1 = u$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $x = (u_1, u_2)$ and $m = 2$. The value group $\Gamma_0$ is dense in $\mathbb{R}$. For a subfield $L$ of $\mathbb{M}$, $L^{ac}$ is its algebraic closure in $\mathbb{M}$, $h(L)$ is its henselization in $\mathbb{M}$, and $\hat L$ is its closure in $\mathbb{M}$. For $t \in \mathbb{M}$ we write $\operatorname{dist}(t, L) = \sup\nu(t - L)$. We write $\varphi(T) = T^2 + T$. This map is additive, and $\varphi(T) + T = T^2$.

We keep the numbers of Section 9.20: $\lambda = \sqrt2 - 1$, $\vartheta = u_1^{-2}\sum_n\tau_n \in H$, $c'_N \in K_0$ and $\gamma_N = -1 - \lambda^{N + 1}$. The numbers $\gamma_N$ increase to $-1$. Section 9.20 writes $w$ for the series $\sum_n\tau_n$. We do not need that series, and in this section the letter $w$ is a first entry. For distances we use the letter $\Lambda$.

Data of Test 2 type. For a datum $(\vartheta^\circ, z)$ of Test 2 type (Definition 9.20.1) we keep $t_1 = \varphi(\vartheta^\circ)$, $t_2 = \vartheta^\circ + z$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $B = K_0(\vartheta^\circ)$. We write $F' = K_0(t_1, t_2)$ for the field of the datum. Section 9.20 calls it $F$. We use these facts: $\nu(\vartheta^\circ) = -\sqrt2$, $\nu(t_1) = -2\sqrt2$ and $\nu(t_2) = -\sqrt2$ (Lemma 9.20.2, parts 2 and 3); $\vartheta^\circ \in F'^h$ (Lemma 9.20.2, part 5); and $h(B)$ is algebraically maximal (Lemma 9.111.1 and Lemma 9.111.3, part 2). If $\tau(F') = 2$, then the datum is in regime (b1). Indeed, regime (A) is empty (Corollary 9.31.8, part 1), and regime (b0) has $\tau = 1$ (Corollary 9.20.13). Corollary 9.31.8 rests on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23 and 9.30, which have had no outside reading. In regime (b1) we put $\Lambda_0 = \operatorname{dist}(z, B)$. By Theorem 9.20.17, $(t_2, t_1)$ is a good pair that generates $F'$, and $t_1$ has transcendental type over $U$ and is not dense, with $\operatorname{dist}(t_1, U) = \operatorname{dist}(t_1, U^{ac}) = \Lambda_0$.

Good pairs and cells. A pair $(u, v)$ of elements of a field $F$ is good if $v$ is transcendental over $K_0(u)$ and $v$ is dense or of transcendental type over $K_0(u)$ (Section 9.1). It generates $F$ if $F = K_0(u, v)$. By Proposition 9.20.6, a field of data of Target T5 lies in cell 4 if and only if no good pair generates it. We say that $F$ lies in *cell at most 3* if some good pair generates $F$. A henselian good pair (HGP) of $F$ is a pair $(u, v)$ in $F^h$ with $F^h = h(K_0(u, v))$ and $v$ transcendental and good over $K_0(u)$ (Definition 9.24.17, part 1). We use these facts on (O2) and HGPs.

- (O2) is the class of the fields of cell 4 with $\tau = 2$ on which M fails (Remark 9.19.1).
- Let $F$ be a field of data of T5-R with $\tau(F) = 2$. If $F^h$ has an HGP, then $F$ is not in (O) and M($F$) holds (Corollary 9.60.7, part 1). No field of (O2) has an HGP (Corollary 9.60.7, part 3).
- For data of T5-R with the fixed $x$ and $\tau = 2$, the membership in (O2) and property M depend only on $F^h$ (Corollary 9.60.6, parts 2 and 3).
- Let $F$ have $\tau = 2$, and let $F$ be algebraic over a field $F'' = K_0(s_1, s_2)$ of data of Target T5. Then $\tau(F'') = 2$ and both distances of $F''$ are finite, so $F''$ is a field of data of T5-R (Lemma 9.24.16).
- The invariant $\tau$ depends only on the algebraic closure. Indeed, $\operatorname{cl}(u)$ is algebraically closed (Lemma 9.8.2, part 1), so $F \subseteq \operatorname{cl}(u)$ if and only if $F^{ac} \subseteq \operatorname{cl}(u)$ (Definition 9.8.1).

Types. Let $K_0 \subseteq L \subseteq \mathbb{M}$, and let $t \in \mathbb{M}$ be transcendental over $L$. If $L(t)/L$ is immediate, then $t$ is dense over $L$, or of transcendental type over $L$ and not dense, or of algebraic type over $L$ and not dense, and exactly one of these holds (the trichotomy of Section 9.4). We use Lemma 9.6.1 in $\mathbb{M}$. If $\Lambda = \operatorname{dist}(t, L)$ is finite, then $t$ has transcendental type over $L$ if and only if $\nu(t - a) < \Lambda$ for every $a \in L^{ac}$. Then $\Lambda$ is also the distance over every algebraic extension $L'$ of $L$, it is not attained there, and the type over $L'$ is transcendental. The distance and the type over $L$ and over $h(L)$ are the same (Lemma 9.24.15).

Henselizations. Krasner's lemma (Theorem 4.2.9) puts a separable element into a henselian field when an element of the field is closer to it than its conjugates. The universal property of the henselization (fact (a) of Section 3.45) says: for each henselian valued field extension $(\Omega', \nu)$ of a valued field $L$, there is exactly one embedding $h(L) \to \Omega'$ over $L$ that respects the valuations. If $L \subseteq N \subseteq \mathbb{M}$ and $N$ is henselian, then $h(L) \subseteq N$. Hensel's lemma for a simple root of the residue polynomial [EP] gives this: if $c \in L$ and $\nu(c) > 0$, then $T^2 + T + c$ has a root $e \in h(L)$ with $\nu(e) = \nu(c)$.

### Part A. Tools

**Definition 9.121.1 (steps and presentations).** Let $K'$ be a field of data of T5-R with $\tau(K') = 2$.

1. A *step* over $K'$ is a field $F = K'(y)$ with $\varphi(y) = f \in K'$ and $[F : K'] = 2$, such that $F = K_0(s_1, s_2)$ for some data $(x, s_1, s_2)$ of T5-R.
2. A *presentation* of $K'$ is a pair $(w, s)$ with $K' = K_0(w, s)$. Its *first entry* is $w$. A *coordinate* of $K'$ is the first entry of some presentation (Definition 9.117.1, part 2).
3. A *representative* of the step is an element $g = f + \varphi(q)$ with $q \in K'^h$. Then $\varphi(y + q) = g$.

Status: a definition of this project, from the q9826e research notes.

This statement is not in Lean.

Since $F/K'$ is algebraic, $F^{ac} = K'^{ac}$, and so $\tau(F) = \tau(K') = 2$. The field $F$ is immediate over $K_0$, since it is a field of data of T5-R.

**Lemma 9.121.2 (an algebraically maximal first entry).** Let $w \in \mathbb{M}$ be transcendental over $K_0$ with $h(K_0(w))$ algebraically maximal. Let $N \subseteq \mathbb{M}$ be a field with $K_0(w) \subseteq N$ and $N$ immediate over $K_0$. Let $y \in h(N)$ be transcendental over $K_0(w)$. Then $y$ is dense or of transcendental type over $K_0(w)$. So $y$ is good over $K_0(w)$.

Status: a result of this project from the q9826d research notes, in the form of the repair R4 of the referee report on them. It is Lemma 9.111.4 for $y$ in an immediate extension in place of $y \in H$. It uses [Kap42], Theorem 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $L = h(K_0(w))$. By Lemma 9.24.15 it is enough to work over $L$. We have $L \subseteq h(N)$, and $h(N)$ is immediate over $K_0$, so $L(y)$ is immediate over $K_0$. The field $L$ is immediate over $K_0$ too. So $L(y)/L$ is immediate. The element $y$ is not in $L$, because $L$ is algebraic over $K_0(w)$. By Lemma 9.2.2, part 1, the set $\nu(y - L)$ has no largest element. From here the proof of Lemma 9.111.4 applies word for word, with Lemma 9.2.2, part 1, in place of Lemma 9.20.2, part 6. Assume that $y$ is not dense over $L$. Choose $c_\rho \in L$ such that the values $\nu(y - c_\rho)$ increase strictly and are cofinal in $\nu(y - L)$. Then $(c_\rho)$ is a pCs with the limit $y$ and with no limit in $L$. If it had algebraic type, then [Kap42], Theorem 3, would give a proper immediate algebraic extension of $L$. So it has transcendental type, and $y$ has transcendental type over $L$ (Lemma 3.58.4, part 1). $\square$

Read backwards, the lemma says this. Let $(u, v)$ be any pair, and let some $y \in F^h$ that is transcendental over $K_0(u)$ have algebraic type over $K_0(u)$. Then $h(K_0(u))$ is not algebraically maximal. So a step that destroys goodness forces a first entry that is not algebraically maximal.

**Lemma 9.121.3 (elements near $\vartheta$).**

1. Let $\omega \in \mathbb{M}$ with $\nu(\omega - \vartheta) \ge -1$. Then $\omega$ is transcendental over $K_0$, $\omega \mapsto \vartheta$ gives a valued isomorphism $K_0(\omega) \to K_0(\vartheta)$ over $K_0$, and $h(K_0(\omega))$ is algebraically maximal.
2. Let $(\vartheta^\circ, z)$ be a datum of Test 2 type. Then $\nu(t_2 - \vartheta) \ge -1$, and $h(U)$ is algebraically maximal.

Status: a result of this project from the q9826d and q9826e research notes, with the repair R3 of the q9826d referee report. Part 1 is Lemma 9.111.3, parts 1 and 2, for $\omega \in \mathbb{M}$ in place of $f \in H$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $\nu(\vartheta - c'_N) = \gamma_N < -1$ for each $N$ (Section 9.111, before Lemma 9.111.1, where $\gamma_N$ is written $\gamma^T_N$). So $\nu(\omega - c'_N) = \gamma_N$ for each $N$. The sequence $(c'_N)$ is a pCs in $K_0$ of transcendental type (Lemma 9.20.2, part 1), with the limits $\omega$ and $\vartheta$. By Lemma 3.58.3, part 3, for each nonzero $P \in K_0[T]$ the values $\nu(P(\omega))$ and $\nu(P(\vartheta))$ are both the eventual value of $\nu(P(c'_N))$, and they are finite. So $\omega$ is transcendental over $K_0$, and $\omega \mapsto \vartheta$ is a valued isomorphism. By the universal property it extends to a valued isomorphism $h(K_0(\omega)) \to h(K_0(\vartheta))$. The element $\vartheta \in H$ is of $\vartheta$-type, so $h(K_0(\vartheta))$ is algebraically maximal (Lemma 9.111.3, part 2). A valued isomorphism keeps this property.

(2) By Lemma 9.111.1, $\nu(\vartheta^\circ - \vartheta) \ge -1$. Also $\nu(t_2 - \vartheta^\circ) = \nu(z) > 0$. So $\nu(t_2 - \vartheta) \ge -1$, and $t_2 \in H$ is of $\vartheta$-type. Lemma 9.111.3, part 2, gives the claim. $\square$

**Lemma 9.121.4 (the map $\psi$).** Put $\psi(d) = 2d$ for $d < 0$, $\psi(d) = d$ for $d \ge 0$, and $\psi(\infty) = \infty$. The map $\psi$ is strictly increasing.

1. For $y, a \in \mathbb{M}$ we have $\nu(\varphi(y) - \varphi(a)) = \psi(\max(\nu(y - a), \nu(y - a - 1)))$.
2. Let $C \subseteq \mathbb{M}$ be a subfield. Then $\operatorname{dist}(\varphi(y), C) \ge \psi(\operatorname{dist}(y, C))$ and $\operatorname{dist}(\varphi(y), C^{ac}) = \psi(\operatorname{dist}(y, C^{ac}))$.

Status: a result of this project from the q9826e research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Put $e = y - a$. Then $\varphi(y) - \varphi(a) = \varphi(e) = e(e + 1)$. If $\nu(e) > 0$, then $\nu(e + 1) = 0$, and the value is $\nu(e)$, which is the maximum. If $\nu(e) < 0$, then $\nu(e + 1) = \nu(e)$, and the value is $2\nu(e)$, which is $\psi$ of the maximum. If $\nu(e) = 0$, then $\nu(e + 1) \ge 0$, the maximum is $\nu(e + 1)$, and the value is $\nu(e + 1)$. The case $e = 0$ is clear.

(2) For $c \in C$ we have $\varphi(c) \in C$ and $\nu(\varphi(y) - \varphi(c)) \ge \psi(\nu(y - c))$ by part 1. Take the supremum over $c$. For the second claim, each element of $C^{ac}$ has the form $\varphi(a)$ with $a \in C^{ac}$, and then $a$ and $a + 1$ both lie in $C^{ac}$. Part 1 gives both inequalities. $\square$

**Lemma 9.121.5 (the forward transfer).** Let $C \subseteq \mathbb{M}$ be a subfield, and let $y \in \mathbb{M}$ be dense or of transcendental type over $C$. Then $\varphi(y)$ is dense or of transcendental type over $C$.

Status: a result of this project from the q9826e research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* If $y$ is dense, then $\varphi(y)$ is dense by Lemma 9.121.4, part 2. Let $y$ have transcendental type, with $\Lambda = \operatorname{dist}(y, C) < \infty$. By Lemma 9.6.1, part 1, $\nu(y - a) < \Lambda$ for every $a \in C^{ac}$. Let $e \in C^{ac}$, and write $e = \varphi(a)$ with $a \in C^{ac}$. Lemma 9.121.4, part 1, and the fact that $\psi$ is strictly increasing give $\nu(\varphi(y) - e) < \psi(\Lambda)$. By Lemma 9.121.4, part 2, $\operatorname{dist}(\varphi(y), C) \ge \psi(\Lambda)$. So $\operatorname{dist}(\varphi(y), C) = \psi(\Lambda)$, and Lemma 9.6.1, part 2, gives the transcendental type. $\square$

**Proposition 9.121.6 (the reverse failure).** Let $C \subseteq \mathbb{M}$ be a field with $K_0 \subseteq C$. Let $y \in \mathbb{M}$ be transcendental over $C$, with $C(y)/C$ immediate, and let $y$ be neither dense nor of transcendental type over $C$. Put $\Lambda = \operatorname{dist}(y, C)$. Let $\varphi(y)$ be dense or of transcendental type over $C$. Then there is $a \in C^{ac}$ with $\varphi(a) \in C$ and $\nu(y - a) > \Lambda$. For each such $a$ we have $\operatorname{dist}(a, C) = \Lambda$, not attained, and $a \notin h(C)$. The field $h(C)$ is not algebraically maximal.

Status: a result of this project from the q9826e research notes, checked by the referee report on them. It uses [Kap42], Theorem 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The element $y$ is not dense, so $\Lambda < \infty$. By Lemma 9.2.2, part 1, the set $\nu(y - C)$ has no largest element. The type of $y$ is not transcendental, so by Lemma 9.6.1, part 2, there is $a_0 \in C^{ac}$ with $\nu(y - a_0) \ge \Lambda$. Then $\nu(\varphi(y) - \varphi(a_0)) \ge \psi(\Lambda)$ by Lemma 9.121.4, part 1. Assume that $\operatorname{dist}(\varphi(y), C) = \psi(\Lambda)$. Then $\varphi(y)$ is not dense, so it has transcendental type, and Lemma 9.6.1, part 1, gives $\nu(\varphi(y) - \varphi(a_0)) < \psi(\Lambda)$. This is a contradiction. With Lemma 9.121.4, part 2, we get $\operatorname{dist}(\varphi(y), C) > \psi(\Lambda)$. So there is $c \in C$ with $\nu(\varphi(y) - c) > \psi(\Lambda)$. Let $a$ be the root of $\varphi(T) = c$ with $\nu(y - a) \ge \nu(y - a - 1)$. Lemma 9.121.4, part 1, gives $\psi(\nu(y - a)) > \psi(\Lambda)$, so $\nu(y - a) > \Lambda$.

Now let $a \in C^{ac}$ be any element with $\varphi(a) \in C$ and $\nu(y - a) > \Lambda$. For $c' \in C$ we have $\nu(y - c') < \Lambda < \nu(y - a)$, so $\nu(a - c') = \nu(y - c')$. So $\operatorname{dist}(a, C) = \Lambda$, and it is not attained. The field $h(C)$ lies in $\hat C$, because $\nu$ has rank one, and each element of $\hat C$ has the distance $\infty$ to $C$. So $a \notin h(C)$. Choose $c_n \in C$ such that $\nu(a - c_n)$ increases strictly to $\Lambda$. Then $(c_n)$ is a pCs in $h(C)$ with the limit $a$. It is not of transcendental type over $h(C)$: otherwise Lemma 3.58.3, part 3, applied to the minimal polynomial of $a$ over $h(C)$, would give a nonzero value at $a$. It has no limit $d \in h(C)$. Indeed, for such a $d$ we would have $\nu(a - d) \ge \Lambda$. Choose $c \in C$ with $\nu(d - c) > \Lambda$. Then $\nu(a - c) \ge \Lambda$, and this contradicts the fact that $\Lambda$ is not attained. By [Kap42], Theorem 3, $h(C)$ has a proper immediate algebraic extension. $\square$

**Lemma 9.121.7 (no new algebraic elements).** Let $L \subseteq \mathbb{M}$ be henselian, and let $t \in \mathbb{M}$ have transcendental type over $L$ with a finite distance. Then $L$ is relatively algebraically closed in $h(L(t))$.

Status: a result of this project from the q9826e research notes, checked by the referee report on them. It uses the conjugacy of the extensions of a valuation in a Galois extension and the decomposition field [EP]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $\Lambda = \operatorname{dist}(t, L)$. Let $a \in h(L(t))$ be algebraic over $L$. The minimal polynomial of $a$ over $L$ stays irreducible over the purely transcendental extension $L(t)$, and $a$ is separable over $L(t)$, because $h(L(t))/L(t)$ is separable. So $a$ is separable over $L$. Let $N/L$ be a finite Galois extension with $a \in N$. Then $N(t)/L(t)$ is Galois, and its group is $\operatorname{Gal}(N/L)$, acting trivially on $t$. By Lemma 9.6.1, part 3, $t$ has transcendental type over $N$ with the distance $\Lambda$, not attained. Choose $c_n \in L$ such that $\nu(t - c_n)$ increases strictly to $\Lambda$. By Lemma 3.58.4, part 2, $(c_n)$ is a pCs of transcendental type over $N$. Let $P \in N[T]$ be nonzero and $\sigma \in \operatorname{Gal}(N/L)$. By Lemma 3.58.3, part 3, $\nu(P(t))$ is the eventual value of $\nu(P(c_n))$, and $\nu((\sigma P)(t))$ is the eventual value of $\nu(\sigma(P(c_n)))$. Since $L$ is henselian, $\nu \circ \sigma = \nu$ on $N$. So $\nu \circ \sigma = \nu$ on $N(t)$. All extensions of $\nu$ from $L(t)$ to $N(t)$ are conjugate under the Galois group [EP], so the extension is unique. Then the decomposition field of $N(t)/L(t)$ is $L(t)$. This decomposition field is $h(L(t)) \cap N(t)$ [EP]. So $a \in L(t) \cap L^{ac} = L$. $\square$

### Part B. Steps with the root in the henselization

**Theorem 9.121.8 (steps over an algebraically maximal subfield).** Let $F' \subseteq \mathbb{M}$ be a field with $K_0 \subseteq F'$. Let $A$ be a field with $K_0 \subseteq A \subseteq F'^h$, such that $h(A)$ is algebraically maximal and immediate over $K_0$. Let $y \in \mathbb{M}$ satisfy
$$\varphi(y) = a + g, \qquad a \in h(A), \quad g \in F'^h, \quad \nu(g) > 0,$$
and let $F'(y)$ be immediate over $K_0$. Then $y \in F'^h$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, which found it correct as stated. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $Y_g = \sum_{i \ge 0}g^{2^i}$. The series converges, since $\nu(g) > 0$, and $\varphi(Y_g) = g$ because the sum telescopes in characteristic $2$. By Hensel's lemma, $T^2 + T + g$ has a root of value $\nu(g)$ in $h(K_0(g)) \subseteq F'^h$, and this root is $Y_g$, since the other root $Y_g + 1$ has value $0$. Put $y_a = y + Y_g$. Then $\varphi(y_a) = a$. The field $h(A)(y_a)$ lies in $h(F'(y))$, which is immediate over $K_0$. So $h(A)(y_a)$ is an immediate algebraic extension of $h(A)$. Since $h(A)$ is algebraically maximal, $y_a \in h(A) \subseteq F'^h$. So $y = y_a + Y_g \in F'^h$. $\square$

**Corollary 9.121.9 (steps of Theorem H shape over Test 2 data).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type with $\tau(F') = 2$. Let $c \in K_0^\times$, let $a \in K_0(ct_1)$, let $g \in F'^h$ with $\nu(g) > 0$, and let $y \in \mathbb{M}$ with $\varphi(y) = a + g$ and $F'(y)$ immediate over $K_0$. Then $y \in F'^h$. Let $F$ be a field with $F' \subseteq F \subseteq F'^h$ that is the field of some data of Target T5, for example $F = F'(y)$ when $g \in F'$ and this field is generated by two elements over $K_0$. Then $\tau(F) = 2$, $F^h = F'^h$ has the HGP $(t_2, t_1)$, $F$ is not in (O), M($F$) holds, and $F$ is not in (O2).

Status: a result of this project from the q9826d research notes, checked by the referee report on them, with the repairs R2 and R5 of the report: it holds for $\tau = 2$ only, that is, in regime (b1), and $F$ must be a field of data of Target T5. It rests on Corollary 9.31.8, and through it on Sections 9.21 to 9.23 and 9.30, which have had no outside reading. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Take $A = B$. Then $h(B)$ is algebraically maximal (Setting), and $B \subseteq F'^h$ because $\vartheta^\circ \in F'^h$. The field $h(B)$ lies in $H$, so it is immediate over $K_0$ (Lemma 9.20.2, part 4). Also $a \in K_0(t_1) = E \subseteq B$, since $t_1 = \varphi(\vartheta^\circ)$. Theorem 9.121.8 gives $y \in F'^h$. Now let $F$ be as stated. Then $F^h = F'^h$, and $F$ is algebraic over $F'$, so $\tau(F) = \tau(F') = 2$. By the Setting the datum is in regime (b1), and $(t_2, t_1)$ is a good pair that generates $F'$ (Theorem 9.20.17, part 3). So $(t_2, t_1)$ is an HGP of $F^h$. Lemma 9.24.16 makes $F$ a field of data of T5-R. Corollary 9.60.7, parts 1 and 3, gives the rest. $\square$

So the step of Theorem 9.117.26 keeps an HGP also when $g$ is any element of $F'^h$ of positive value, with no special form. The same proof works over every datum for which some field $A$ with $E \subseteq A \subseteq F'^h$ has an algebraically maximal henselization. For a datum of Hahn type the analogue of $\vartheta^\circ \in F'^h$ holds by the same Hensel argument, since $t_2 = Y + z$ with $\nu(z) > 0$.

**Proposition 9.121.10 (the root in the henselization of the base).** Let $K'$ be a field of data of T5-R with $\tau(K') = 2$ in cell at most 3, and let $F = K'(y)$ be a step with $y \in K'^h$. Then $F^h = K'^h$ has an HGP. So $F$ is not in (O), M($F$) holds, and $F$ is not in (O2).

Status: a result of this project from the q9826d research notes, checked by the referee report on them, which found it correct. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $(u, v)$ be a good pair that generates $K'$. Then $K'^h = h(K_0(u, v))$, so $(u, v)$ is an HGP of $K'^h$. Since $y \in K'^h$, $F^h = K'^h$. Also $\tau(F) = 2$. Corollary 9.60.7, parts 1 and 3, gives the claims. $\square$

So only steps with $y \notin K'^h$ can give a field of (O2). The rest of the section is about them.

### Part C. The relative algebraic closure of an algebraically maximal first entry

**Theorem 9.121.11 (the relative algebraic closure).** Let $F = K_0(t_1, t_2)$ be a field of data of T5-R. Let $w \in F$ be transcendental over $K_0$ with $h(K_0(w))$ algebraically maximal, and let $K_1$ be the relative algebraic closure of $K_0(w)$ in $F$.

1. $K_1 \subseteq h(K_0(w))$. There is $w_1 \in K_1$ with $K_1 = K_0(w_1)$, and $h(K_0(w_1)) = h(K_0(w))$.
2. If $F = K_1(v)$ for some $v \in F$, then $(w_1, v)$ is a good pair that generates $F$. So $F$ lies in cell at most 3.
3. Let $K' = K_0(w, s)$ be a field of data of T5-R with $\tau(K') = 2$, and let $F = K'(y)$ be a step. If $K_1 \ne K_0(w)$, then $F = K_1(s)$, and $F$ lies in cell at most 3.

So if $F$ lies in cell 4, then $K_0(w)$ is relatively algebraically closed in $F$, and $F$ is not rational over $K_0(w)$.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, which found that algebraic maximality is used correctly. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $h(K_1)$ lies in $F^h$ and contains $h(K_0(w))$. It is algebraic over $h(K_0(w))$. Both fields are immediate over $K_0$, as subfields of $F^h$ that contain $K_0$. So $h(K_1)$ is an immediate algebraic extension of $h(K_0(w))$, and algebraic maximality gives $h(K_1) = h(K_0(w))$. So $K_1 \subseteq h(K_0(w))$. The field $K_1$ lies between $K_0$ and $K_0(t_1, t_2)$, and $\operatorname{trdeg}_{K_0}K_1 = 1$. Theorem 9.74.2 with $K = K_0$ and $n = 2$ gives $K_1 = K_0(w_1)$. Then $h(K_0(w_1)) = h(K_1) = h(K_0(w))$.

(2) The element $v$ is transcendental over $K_1$, since $\operatorname{trdeg}_{K_0}F = 2$. The field $h(K_0(w_1))$ is algebraically maximal, and $F$ is immediate over $K_0$. Lemma 9.121.2 with $N = F$ makes $v$ good over $K_0(w_1)$, and $F = K_0(w_1, v)$.

(3) The field $K_1 = K_0(w_1)$ is finite over $K_0(w)$, since $w_1$ is algebraic over $K_0(w)$ and $w \in K_0(w_1)$. The element $s$ is transcendental over $K_1$. So $[K_1(s) : K_0(w)(s)] = [K_1 : K_0(w)] \ge 2$. We have $K' = K_0(w)(s) \subseteq K_1(s) \subseteq F$ and $[F : K'] = 2$. So $K_1(s) = F$, and part 2 applies with $v = s$.

For the last claim, a field of cell 4 is generated by no good pair. Part 3 gives $K_1 = K_0(w)$, and part 2 shows that $F \ne K_0(w)(v)$ for every $v \in F$. $\square$

So a step of cell 4 over an algebraically maximal first entry is a function field in one variable over $K_0(w)$ that is not rational. Since $F/K_0(w)$ is separable and $K_0(w)$ is relatively algebraically closed in $F$, the extension is regular. So it has positive genus, or it is a conic with no point of degree one, or it is not conservative. Corollary 9.113.27 is related: in cell 4, a first entry $u$ with $F = A_F(u)(v')$ is the first entry of no HGP.

### Part D. The root radius

In Part D, $K \subseteq \mathbb{M}$ is a field with $K_0 \subseteq K$, and $s \in \mathbb{M}$ has transcendental type over $K$ with the finite distance $\Lambda = \operatorname{dist}(s, K)$. So $s$ is transcendental over $K$, $\nu(s - a) < \Lambda$ for each $a \in K^{ac}$ (Lemma 9.6.1, part 1), and $\sup\nu(s - K) = \Lambda$.

**Definition 9.121.12 (the root radius and the oscillation).** Let $g \in K(s) \setminus K$. Write $g = G(s)$ with $G = N/D \in K(T)$, where $N, D \in K[T]$ are coprime. The function $G$ is unique and not constant. Put $P(T) = N(T) - gD(T) \in K(g)[T]$, so that $P(s) = 0$.

1. The *root radius* is $r(g) = \infty$ if $G'(s) = 0$. Otherwise $r(g)$ is the largest value $\nu(s'' - s)$ over the roots $s'' \ne s$ of $P$ in $\mathbb{M}$, and $r(g) = -\infty$ if there is no such root.
2. Write $G = c\prod_j(T - a_j)^{m_j}$ with $c \in K^\times$, pairwise distinct $a_j \in K^{ac}$ and nonzero integers $m_j$. Put $d_j = \nu(s - a_j) < \Lambda$, $d^* = \max_jd_j$ and $J^* = \{j : d_j = d^*\}$. Fix $j_0 \in J^*$ and put $S(g) = \sum_{j \in J^*}m_j(s - a_{j_0})/(s - a_j)$. Each term of $S(g)$ has value $0$, so $\nu(S(g)) \ge 0$, and whether $\nu(S(g)) = 0$ does not depend on $j_0$.
3. The *Hasse derivatives* $D_iG \in K(T)$ are given by $G(T + \Delta) = \sum_{i \ge 0}(D_iG)(T)\Delta^i$ in $K(T)[[\Delta]]$. We write $D_ig = (D_iG)(s)$. So $D_0g = g$ and $D_1g = G'(s)$.
4. The *oscillation* is $\operatorname{osc}_\Lambda(g) = \inf_{i \ge 1}(\nu(D_ig) + i\Lambda)$.
5. The *local derivative condition* (LD) is: $\nu(D_1g) + \Lambda < \nu(D_ig) + i\Lambda$ for each $i \ge 2$.

Status: a definition of this project, from the q9826d research notes.

This statement is not in Lean.

The roots of $P$ are the elements $s''$ with $G(s'') = g$, since $N$ and $D$ have no common root. We have $P'(s) = N'(s) - gD'(s) = D(s)G'(s)$ and $D(s) \ne 0$. So $s$ is a simple root of $P$ if and only if $G'(s) \ne 0$. Since $\nu(0) = \infty$, (LD) implies $D_1g \ne 0$.

**Lemma 9.121.13 (the product criterion and the oscillation bound).** Let $g \in K(s) \setminus K$.

1. If $\nu(S(g)) = 0$, then $G'(s) \ne 0$ and $r(g) \le d^* < \Lambda$. More precisely, $\nu(G(s + \Delta) - g) = \nu(g) + \nu(\Delta) - d^*$ for each $\Delta \in \mathbb{M}$ with $\nu(\Delta) > d^*$.
2. For each $i \ge 1$ we have $\nu(D_ig) \ge \nu(g) - id^*$. So $\operatorname{osc}_\Lambda(g) \ge \nu(g) + (\Lambda - d^*)$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, which found it correct. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $\nu(\Delta) > d^*$, and put $x_j = \Delta/(s - a_j)$. Then $\nu(x_j) = \nu(\Delta) - d_j \ge \nu(\Delta) - d^* > 0$. In the complete field $\mathbb{M}$,
$$\frac{G(s + \Delta)}{g} = \prod_j(1 + x_j)^{m_j} = 1 + \sum_jm_jx_j + R,$$
where the binomial series converge, and the part of total degree $n \ge 2$ in the $x_j$ has value at least $n(\nu(\Delta) - d^*)$.

(1) The linear part is $\frac{\Delta}{s - a_{j_0}}\big(S(g) + \sum_{j \notin J^*}m_j\frac{s - a_{j_0}}{s - a_j}\big)$. For $j \notin J^*$ the quotient has the value $d^* - d_j > 0$. So the bracket has value $0$, and the linear part has the value $\nu(\Delta) - d^*$. The rest has a strictly larger value. This gives the formula. So $G(s'') \ne g$ for every $s'' \ne s$ with $\nu(s'' - s) > d^*$, and $r(g) \le d^*$. Also $G'(s)/g = \sum_jm_j/(s - a_j)$ is $1/(s - a_{j_0})$ times the same bracket, so $G'(s) \ne 0$.

(2) The quotient $D_ig/g$ is the coefficient of $\Delta^i$ in the expansion. It is a sum, with integer coefficients, of products of $i$ factors $1/(s - a_j)$, each of value at least $-d^*$. So $\nu(D_ig) + i\Lambda \ge \nu(g) + i(\Lambda - d^*) \ge \nu(g) + (\Lambda - d^*)$. $\square$

**Lemma 9.121.14 (the local derivative condition).** Let $g \in K(s) \setminus K$ satisfy (LD). Then $r(g) < \Lambda$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, which found it correct. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Each $d_j$ is less than $\Lambda$, so the expansion in the proof of Lemma 9.121.13 converges for $\nu(\Delta) \ge \Lambda$, and $G(s + \Delta) = \sum_i(D_ig)\Delta^i$ there. Let $\Delta \ne 0$ with $\nu(\Delta) \ge \Lambda$, and let $i \ge 2$. Then
$$\nu(D_ig\,\Delta^i) - \nu(D_1g\,\Delta) = \nu(D_ig) - \nu(D_1g) + (i - 1)\nu(\Delta) \ge (\nu(D_ig) + i\Lambda) - (\nu(D_1g) + \Lambda) > 0.$$
The terms of the series tend to $0$, so the minimum of their values over $i \ge 2$ is attained, and it is larger than $\nu(D_1g\,\Delta)$. So $G(s + \Delta) - g$ has the finite value $\nu(D_1g) + \nu(\Delta)$. Hence no root $s'' \ne s$ of $P$ has $\nu(s'' - s) \ge \Lambda$. Also $G'(s) = D_1g \ne 0$. So $r(g) < \Lambda$. $\square$

**Theorem 9.121.15 (the root radius dichotomy).** Let $g \in K(s) \setminus K$.

1. If $r(g) < \Lambda$, then $s \in h(K(g))$.
2. If $r(g) \ge \Lambda$, then $s \notin h(K(g))$. If also $\varphi(y) = g$ and $y \notin h(K(s))$, then $s \notin h(K(y))$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, with the repairs R7 and R8 of the report for the case $G'(s) = 0$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Here $G'(s) \ne 0$, so $s$ is a simple root of $P$ and is separable over $K(g)$. Put $L = h(K(g))$. The conjugates of $s$ over $L$ are roots of $P$, so each conjugate $s'' \ne s$ has $\nu(s'' - s) \le r(g)$. Since $\sup\nu(s - K) = \Lambda > r(g)$, there is $b \in K$ with $\nu(s - b) > r(g)$. Krasner's lemma over the henselian field $L$ gives $s \in L(b) = L$.

(2) First let $G'(s) = 0$. The polynomial $N(T) - gD(T)$ is linear in the transcendental element $g$ and has coprime coefficients, so it is irreducible in $K[g][T]$, and in $K(g)[T]$ by the lemma of Gauss. Since $P'(s) = D(s)G'(s) = 0$, the element $s$ is inseparable over $K(g)$. The field $h(K(g))$ is separable over $K(g)$, so $s \notin h(K(g))$. The element $y$ is separable over $K(g)$, since $T^2 + T - g$ is separable, and $h(K(y))$ is separable over $K(y)$. So $h(K(y))$ is separable over $K(g)$, and $s \notin h(K(y))$. Here the hypothesis $y \notin h(K(s))$ is not needed.

Now let $G'(s) \ne 0$. Choose a root $s'' \ne s$ of $P$ with $\nu(s'' - s) \ge \Lambda$. For $a \in K^{ac}$ we have $\nu(s - a) < \Lambda \le \nu(s'' - s)$, so $\nu(s'' - a) = \nu(s - a)$. In particular $s'' \notin K^{ac}$. For $Q = c\prod_i(T - b_i) \in K[T]$ with $b_i \in K^{ac}$ this gives $\nu(Q(s'')) = \nu(Q(s))$. So the $K$-isomorphism $\sigma : K(s) \to K(s'')$ with $\sigma(s) = s''$ respects the valuations, and $\sigma(g) = G(s'') = g$. By the universal property, $\sigma$ extends to a valued isomorphism $\tilde\sigma : h(K(s)) \to h(K(s''))$. The identity and $\tilde\sigma$ restrict to two valued embeddings of $h(K(g))$ over $K(g)$ into the henselian field $\mathbb{M}$. By the universal property they agree. Since $\tilde\sigma(s) = s'' \ne s$, we get $s \notin h(K(g))$.

For the second claim, $T^2 + T - g$ is irreducible over $h(K(s))$, since $y \notin h(K(s))$. Apply $\tilde\sigma$, which fixes $g$. Then $T^2 + T - g$ is irreducible over $h(K(s''))$. So $\tilde\sigma$ extends to a field isomorphism $\sigma_1 : h(K(s))(y) \to h(K(s''))(y)$ with $\sigma_1(y) = y$. The map $\nu \circ \sigma_1$ is a valuation on $h(K(s))(y)$ that extends $\nu$ on the henselian field $h(K(s))$. So $\nu \circ \sigma_1 = \nu$, and $\sigma_1$ is valued. The field $h(K(s))(y)$ is henselian and contains $K(y)$, so it contains $h(K(y))$. The maps $\sigma_1$ and the identity are two valued embeddings of $h(K(y))$ over $K(y)$ into $\mathbb{M}$, so they agree. Since $\sigma_1(s) = s'' \ne s$, we get $s \notin h(K(y))$. $\square$

**Lemma 9.121.16 (the twist).** Let $g \in K(s)$ with $\operatorname{osc}_\Lambda(g) > 0$. Choose $c \in K_0^\times$ with $-\Lambda < \nu(c) < \operatorname{osc}_\Lambda(g) - \Lambda$. Then $\tilde g = g + \varphi(cs)$ satisfies (LD). So $\tilde g \notin K$ and $r(\tilde g) < \Lambda$. If $\varphi(y) = g$, then $\varphi(y + cs) = \tilde g$ and $K(s, y) = K(s, y + cs)$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, which found it correct. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The interval $(-\Lambda, \operatorname{osc}_\Lambda(g) - \Lambda)$ is open and not empty, and $\Gamma_0$ is dense, so a monomial $c$ with the stated value exists. In characteristic $2$, $\varphi(c(T + \Delta)) - \varphi(cT) = c\Delta + c^2\Delta^2$. So $D_1\tilde g = D_1g + c$, $D_2\tilde g = D_2g + c^2$, and $D_i\tilde g = D_ig$ for $i \ge 3$. Since $\nu(D_1g) + \Lambda \ge \operatorname{osc}_\Lambda(g) > \nu(c) + \Lambda$, we get $\nu(D_1\tilde g) = \nu(c)$. For $i = 2$, $\nu(D_2\tilde g) + 2\Lambda \ge \min(\nu(D_2g) + 2\Lambda, 2\nu(c) + 2\Lambda)$. The first entry is at least $\operatorname{osc}_\Lambda(g) > \nu(c) + \Lambda$, and the second is larger than $\nu(c) + \Lambda$ because $\nu(c) > -\Lambda$. For $i \ge 3$, $\nu(D_i\tilde g) + i\Lambda \ge \operatorname{osc}_\Lambda(g) > \nu(c) + \Lambda$. So (LD) holds, $D_1\tilde g \ne 0$, $\tilde g \notin K$, and Lemma 9.121.14 gives $r(\tilde g) < \Lambda$. The last claims are clear. $\square$

**Remark 9.121.17 (a twist of higher degree).** In characteristic $2$, $\varphi(T^2 + T) = T^4 + T$. So
$$T^4 + \alpha T + \varphi(T^2 + T) = (1 + \alpha)T.$$
A twist can turn a representative of high degree into a linear one. We do not claim that twists of higher degree help in general. A twist by $\varphi(ds^{2^j})$ with $j \ge 1$ moves the Hasse derivative $D_{2^j}$ into $D_{2^{j+1}}$ with its value doubled, and this does not lower the oscillation.

### Part E. Steps over an algebraically maximal first entry

**Theorem 9.121.18 (steps over an algebraically maximal first entry).** Let $K' = K_0(w, s)$ be a field of data of T5-R with $\tau(K') = 2$. Put $K = K_0(w)$. Assume that $h(K)$ is algebraically maximal, and that $s$ has transcendental type over $K$ with the finite distance $\Lambda$. Let $F = K'(y)$ be a step with $\varphi(y) = f$.

1. Every element of $F^h$ that is transcendental over $K$ is good over $K$.
2. If $y \in K'^h$, then $F$ has an HGP.
3. Let $q \in K'^h$ with $g = f + \varphi(q) \in K(s) \setminus K$ and $r(g) < \Lambda$. Then $(w, y + q)$ is an HGP of $F$. So $F$ is not in (O), and M($F$) holds. This holds whether or not $y \in K'^h$.
4. If in part 3 also $q \in K'$ and $G$ is a Möbius function, that is, $G = (\alpha T + \beta)/(\gamma T + \delta)$ with $\alpha\delta \ne \beta\gamma$, then $r(g) = -\infty$, $F = K_0(w, y + q)$, and $F$ lies in cell at most 3.
5. (The obstruction.) Let $F$ lie in (O2). Then $y \notin K'^h$, and no element of $(f + \varphi(K'^h)) \cap K(s)$ lies in $K$. Every $g \in (f + \varphi(K'^h)) \cap K(s)$ satisfies all of these: $r(g) \ge \Lambda$; (LD) fails; $\nu(S(g)) > 0$; $\operatorname{osc}_\Lambda(g) \le 0$; and $\nu(g) \le -(\Lambda - d^*(g))$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, with the repairs R4, R9 and R10 of the report. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.121.2 with $N = F$, which is immediate over $K_0$.

(2) Since $\nu(s - a) < \Lambda$ for each $a \in K^{ac}$, the element $s$ is not in $K^{ac}$. So $s$ is transcendental over $K$, and it is good over $K$ by part 1. Then $F^h = K'^h = h(K_0(w, s))$, and $(w, s)$ is an HGP.

(3) Put $y' = y + q$. Then $\varphi(y') = g$, so $K(g) \subseteq K_0(w, y')$. By Theorem 9.121.15, part 1, $s \in h(K(g)) \subseteq h(K_0(w, y'))$. So $K'^h \subseteq h(K_0(w, y'))$, and $y = y' + q \in h(K_0(w, y'))$. Also $y' \in F^h$. So $F^h = h(K_0(w, y'))$. Since $\operatorname{trdeg}_{K_0}F = 2$, the element $y'$ is transcendental over $K$, and it is good by part 1. So $(w, y')$ is an HGP. We have $\tau(F) = 2$, and Corollary 9.60.7, part 1, gives the rest.

(4) For a Möbius function the polynomial $P$ has degree one, so $s$ is its only root, and $G'(s) \ne 0$. So $r(g) = -\infty$. Also $s \in K(g) \subseteq K_0(w, y')$. Since $q \in K'$, we have $y' \in F$ and $y = y' + q \in K_0(w, s, y') = K_0(w, y')$. So $F = K_0(w, y')$, and $y'$ is good over $K$ by part 1.

(5) By Corollary 9.60.7, part 3, $F$ has no HGP. So $y \notin K'^h$ by part 2. Let $g = f + \varphi(q) \in K$ with $q \in K'^h$. Then $y' = y + q$ is algebraic over $K$ and lies in $F^h$, which is immediate over $K_0$. So $h(K)(y')$ is an immediate algebraic extension of $h(K)$, and $y' \in h(K) \subseteq K'^h$. Then $y = y' + q \in K'^h$, a contradiction. So $g \notin K$. By part 3, $r(g) \ge \Lambda$. By Lemma 9.121.14, (LD) fails. By Lemma 9.121.13, part 1, $\nu(S(g)) \ne 0$, so $\nu(S(g)) > 0$. If $\operatorname{osc}_\Lambda(g) > 0$, then Lemma 9.121.16 gives the representative $\tilde g = g + \varphi(cs) \in K(s) \setminus K$ with $q + cs \in K'^h$ and $r(\tilde g) < \Lambda$, and this contradicts part 3. So $\operatorname{osc}_\Lambda(g) \le 0$. Lemma 9.121.13, part 2, gives $\nu(g) + (\Lambda - d^*) \le \operatorname{osc}_\Lambda(g) \le 0$. $\square$

Part 5 is a list of necessary conditions only. It controls the representatives in $K(s)$. It says nothing on representatives in $K'^h$ outside $K(s)$.

**Corollary 9.121.19 (steps over Test 2 data).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type with $\tau(F') = 2$, and let $F = F'(y)$ be a step over $F'$ with $\varphi(y) = f$.

1. Theorem 9.121.18 applies with $(w, s) = (t_2, t_1)$, $K = U$ and $\Lambda = \Lambda_0$.
2. Let $f = A(t_1) + b$ with $b \in U$ and $A \in U(T) \setminus U$. Then $r(f) = r(A(t_1))$. If $A(t_1)$ satisfies the hypothesis of Lemma 9.121.13, part 1, or (LD), then $(t_2, y)$ is an HGP of $F$, $F$ is not in (O), M($F$) holds, and $F$ is not in (O2).
3. Let $A(T) = eT^3$ with $e \in U^\times$. Then $D_1 = et_1^2$, $D_2 = et_1$ and $D_3 = e$, and (LD) holds. So part 2 applies to every step $f = et_1^3 + b$ with $b \in U$. This contains the field $F_{ell}$ of Section 9.117, with $e = c^3$ and $b = \varepsilon t_2$.
4. Let $f = t_2t_1^2$. Then $D_1 = 0$, $D_2 = t_2$ and $D_i = 0$ for $i \ge 3$. So $r(f) = \infty$ and $\operatorname{osc}_{\Lambda_0}(f) = 2\Lambda_0 - \sqrt2$. The twist of Lemma 9.121.16 applies if and only if $\Lambda_0 > \sqrt2/2$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, with the repairs R2 and R11 of the report. It rests on Corollary 9.31.8, and through it on Sections 9.21 to 9.23 and 9.30, which have had no outside reading. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The datum is in regime (b1) (Setting). The field $h(U)$ is algebraically maximal by Lemma 9.121.3, part 2. By Theorem 9.20.17, part 2, $t_1$ has transcendental type over $U$ with the finite distance $\Lambda_0$. Also $F' = K_0(t_2, t_1)$ has $\tau = 2$.

(2) Since $b \in U$, the equation $A(T) + b = f$ has the same solutions in $\mathbb{M}$ as $A(T) = A(t_1)$, and the two functions have the same derivative. So $r(f) = r(A(t_1))$. Lemma 9.121.13, part 1, or Lemma 9.121.14 gives $r(A(t_1)) < \Lambda_0$. Theorem 9.121.18, part 3, with $q = 0$ gives the HGP $(t_2, y)$, and Corollary 9.60.7, part 3, gives the last claim.

(3) In characteristic $2$, $(T + \Delta)^3 = T^3 + T^2\Delta + T\Delta^2 + \Delta^3$. This gives the Hasse derivatives. (LD) for $i = 2$ reads $\nu(e) + 2\nu(t_1) + \Lambda_0 < \nu(e) + \nu(t_1) + 2\Lambda_0$, that is, $\nu(t_1) < \Lambda_0$. For $i = 3$ it reads $2\nu(t_1) < 2\Lambda_0$. Both hold, since $0 \in U^{ac}$ and so $\nu(t_1) = \nu(t_1 - 0) < \Lambda_0$ (Lemma 9.6.1, part 1).

(4) In characteristic $2$, $t_2(T + \Delta)^2 = t_2T^2 + t_2\Delta^2$. So $D_1 = 0$ and $D_2 = t_2$. Then $G'(t_1) = 0$ and $r(f) = \infty$. Also $\nu(t_2) = -\sqrt2$, so $\operatorname{osc}_{\Lambda_0}(f) = 2\Lambda_0 - \sqrt2$, and this is positive if and only if $\Lambda_0 > \sqrt2/2$. $\square$

### Part F. The model case and conics

**Proposition 9.121.20 (conic steps).** Let $K' = K_0(w, s)$ be a field of data of T5-R with $\tau(K') = 2$, and put $K = K_0(w)$. Let $h(K)$ be algebraically maximal. Let $F = K'(y)$ be a step with
$$f = \alpha s^2 + \beta s + \gamma, \qquad \alpha, \beta, \gamma \in K.$$
If $f(c) \in \varphi(K)$ for some $c \in K$, or $\alpha \in K^2$, or $\alpha = \beta^2$, then $F$ lies in cell at most 3. The case $c = 0$ is $\gamma \in \varphi(K)$.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, which found it correct. The identities were checked by exact computation over $\mathbb{F}_2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* First let $\gamma = \varphi(y_0)$ with $y_0 \in K$. Put $y' = y + y_0$ and $\xi = y'/s$. Then $\varphi(y') = \alpha s^2 + \beta s$, that is, $\xi^2s^2 + \xi s = \alpha s^2 + \beta s$, and so $s(\xi^2 + \alpha) = \xi + \beta$. If $\xi^2 + \alpha \ne 0$, then $s = (\xi + \beta)/(\xi^2 + \alpha) \in K(\xi)$ and $y' = \xi s$, so $F = K(\xi)$. If $\xi^2 + \alpha = 0$, then $\xi + \beta = 0$, and $\alpha = \beta^2$.

If $f(c) \in \varphi(K)$ with $c \in K$, put $s' = s + c$. Then $K' = K(s')$, and $f = \alpha s'^2 + \beta s' + f(c)$. The first case applies to $s'$.

Let $\alpha = a^2$ with $a \in K$. Put $v = y + as$. Then $\varphi(v) = (\beta + a)s + \gamma$. If $\beta \ne a$, then $s \in K(v)$, so $F = K(v)$. If $\beta = a$, then $\alpha = \beta^2$.

Let $\alpha = \beta^2$. Put $v = y + \beta s$. Then $\varphi(v) = \gamma \in K$, so $v$ is algebraic over $K$. If $v \in K$, then $y \in K'$, against $[F : K'] = 2$. So $K(v) \ne K$, and the relative algebraic closure $K_1$ of $K$ in $F$ is not $K$. Theorem 9.121.11, part 3, gives cell at most 3.

In the other cases $F = K(\xi)$ or $F = K(v)$ with $\xi$ or $v$ transcendental over $K$. Then $K$ is relatively algebraically closed in $F$, and Theorem 9.121.11, part 2, gives cell at most 3. $\square$

If $\alpha \ne \beta^2$, then the conic $Y^2 + YZ + \alpha S^2 + \beta SZ + \gamma Z^2 = 0$ is smooth, and a classical argument shows that $F$ is rational over $K$ if and only if the conic has a $K$-point, that is, if and only if $\alpha \in K^2$ or $f(c) \in \varphi(K)$ for some $c \in K$. We do not use this. The open case is a conic with no $K$-point.

**Theorem 9.121.21 (the model case).** Let $K' = K_0(w, s)$ be a field of data of T5-R with $\tau(K') = 2$, with $h(K_0(w))$ algebraically maximal. Let $c \in K_0^\times$, and let $F = K'(y)$ be a step with $f = cws^2$. Put $\xi = y/s$. Then
$$s = \frac{\xi}{\xi^2 + cw}, \qquad y = \frac{\xi^2}{\xi^2 + cw},$$
$F = K_0(w, \xi)$, and $(w, \xi)$ is a good pair. So $F$ lies in cell at most 3, and $F$ is not in (O2). Over a datum of Test 2 type with $\tau = 2$ this holds for $f = ct_2t_1^2$ with $(w, s) = (t_2, t_1)$, for every $c$ and every value of $\Lambda_0$.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, which found it correct. The parametrization was checked by exact computation over $\mathbb{F}_2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* This is the first case of the proof of Proposition 9.121.20, with $\alpha = cw$ and $\beta = \gamma = 0 = \varphi(0)$. If $\xi^2 + cw = 0$, then $\xi = 0$ and $cw = 0$, which is false. So $s = \xi/(\xi^2 + cw)$ and $y = \xi s$. The element $\xi$ is transcendental over $K_0(w)$, since $\operatorname{trdeg}_{K_0}F = 2$, and Lemma 9.121.2 with $N = F$ makes it good. For data of Test 2 type, $h(U)$ is algebraically maximal (Lemma 9.121.3, part 2). $\square$

**Remark 9.121.22 (the model case and immediacy).** Theorem 9.121.18, part 5, singles out the shape $f = t_2t_1^2$ with $\Lambda_0 \le \sqrt2/2$, where the linear twist fails. Theorem 9.121.21 shows that this shape never gives cell 4. We note three facts.

1. For $c = 1$ we get $\nu(f) = -\sqrt2 - 4\sqrt2 = -5\sqrt2 < 0$. So $\nu(y) = \nu(f)/2 = -5\sqrt2/2$, which is not in $\Gamma_0$. The extension $F/F'$ is ramified, and $F$ is not a step.
2. Since $\nu(t_1) = -2\sqrt2 < \Lambda_0$, the condition $\operatorname{osc}_{\Lambda_0}(f) = \nu(ct_2) + 2\Lambda_0 \le 0$ forces $\nu(f) = \nu(ct_2) + 2\nu(t_1) < 0$. Then immediacy needs $\nu(f) \in 2\Gamma_0$, that is, $\nu(c) \equiv \sqrt2$ modulo $2\Gamma_0$. Whether some $c$ gives an immediate step with $\operatorname{osc} \le 0$ is open. The cell is settled in any case.
3. Let $f = cws^2 + \varphi(q)$ with $q \in K'^h$. Put $y' = y + q$ and $\xi' = y'/s$. The same identities give $s, y' \in K_0(w, \xi')$, so $F^h = h(K_0(w, \xi'))$, and $\xi'$ is good by Lemma 9.121.2. This is an HGP, so $F$ is not in (O2). The cell of $F$ is not decided by this argument.

**Proposition 9.121.23 (the Frobenius coordinate).** Let $K' = K_0(w, s)$, let $F = K'(y)$ be a step with $f = wg_1(s) + g_2(s)$, where $g_1, g_2 \in K_0(s)$ and $g_1 \ne 0$. Put $\omega = w + y/g_1(s)$. Then
$$y^2 = \omega g_1(s) + g_2(s), \qquad F = K_0(\omega, s, y).$$
Now let $(\vartheta^\circ, z)$ be a datum of Test 2 type with $\tau(F') = 2$, let $c \in K_0^\times$, and let $F = F'(y)$ be a step with $f = ct_2t_1^3$. Put $\xi = y/t_1$. Then $\omega = y^2/(ct_1^3)$, $\xi^2 = c\omega t_1$ and $F = K_0(\omega, \xi)$. We have $\nu(f) = \nu(c) - 7\sqrt2$. If $\nu(c) \le 5\sqrt2 + 2$, then $\nu(\omega - t_2) = (5\sqrt2 - \nu(c))/2 \ge -1$, $h(K_0(\omega))$ is algebraically maximal, $(\omega, \xi)$ is a good pair, and $F$ lies in cell at most 3. For every $c$, the step satisfies (LD), so $(t_2, y)$ is an HGP and $F$ is not in (O2).

Status: a result of this project from the q9826e research notes, checked by the referee report on them, which recomputed the values. The identities were checked by exact computation over $\mathbb{F}_2$, and the values by exact arithmetic in $\mathbb{Q} + \mathbb{Q}\sqrt2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We have $\omega g_1 + g_2 = wg_1 + y + g_2 = \varphi(y) + y = y^2$. Also $w = \omega + y/g_1(s)$, so $K_0(w, s, y) = K_0(\omega, s, y)$.

For the application, $g_1 = ct_1^3$ and $g_2 = 0$. So $\omega = y^2/(ct_1^3)$, and $\xi^2 = y^2/t_1^2 = c\omega t_1$. So $t_1 = \xi^2/(c\omega)$ and $y = \xi t_1$ lie in $K_0(\omega, \xi)$, and $F = K_0(\omega, \xi)$. The values: $\nu(f) = \nu(c) + \nu(t_2) + 3\nu(t_1) = \nu(c) - \sqrt2 - 6\sqrt2$. Let $\nu(c) \le 5\sqrt2 + 2$. Since $5\sqrt2 + 2 < 7\sqrt2$, we get $\nu(f) < 0$, so $\nu(y) = \nu(f)/2$. Then $\nu(\omega - t_2) = \nu(y) - \nu(c) - 3\nu(t_1) = (\nu(c) - 7\sqrt2)/2 - \nu(c) + 6\sqrt2 = (5\sqrt2 - \nu(c))/2$, and this is at least $-1$. By Lemma 9.121.3, part 2, $\nu(t_2 - \vartheta) \ge -1$, so $\nu(\omega - \vartheta) \ge -1$. Lemma 9.121.3, part 1, makes $h(K_0(\omega))$ algebraically maximal. The element $\xi$ is transcendental over $K_0(\omega)$, and Lemma 9.121.2 with $N = F$ makes it good. The last claim is Corollary 9.121.19, part 3, with $e = ct_2$. $\square$

**Example 9.121.24 (an open value).** Take $\nu(c) = 8 + \sqrt2$ in Proposition 9.121.23. Then $\nu(c) > 5\sqrt2 + 2$, since $8 + \sqrt2 \approx 9.414$ and $5\sqrt2 + 2 \approx 9.071$. Also $\nu(f) = 8 - 6\sqrt2 \approx -0.485$ is negative and lies in $2\Gamma_0$, so the step passes the value test for immediacy. But $\nu(\omega - t_2) = 2\sqrt2 - 4 < -1$, and Proposition 9.121.23 gives no good pair. The step has the HGP $(t_2, y)$, so it is not in (O2). Its cell is open. The range $\nu(c) \ge 7\sqrt2$, where $\nu(f) \ge 0$, is open too, and there the computation of Proposition 9.121.23 does not apply.

Status: a computation of this project from the referee report on the q9826e research notes (its remark R2), checked by exact arithmetic in $\mathbb{Q} + \mathbb{Q}\sqrt2$.

This statement is not in Lean.

### Part G. The single-step dichotomy

**Theorem 9.121.25 (the single-step dichotomy).** Let $K'$ be a field of data of T5-R with $\tau(K') = 2$ in cell at most 3. Let $F = K'(y)$ be a step that lies in (O2). Then $y \notin K'^h$, and exactly one of these holds.

- (O-a) Some presentation $(w, s)$ of $K'$ has $h(K_0(w))$ algebraically maximal.
- (O-b) No coordinate $w$ of $K'$ has $h(K_0(w))$ algebraically maximal.

In case (O-a), for every presentation $(w, s)$ with $h(K_0(w))$ algebraically maximal, these hold. The element $s$ has transcendental type over $K = K_0(w)$ and is not dense, with a finite distance $\Lambda$, and $\nu(s - a) < \Lambda$ for each $a \in K^{ac}$. Every $g \in (f + \varphi(K'^h)) \cap K(s)$ lies outside $K$ and satisfies the five conditions of Theorem 9.121.18, part 5. The field $K_0(w)$ is relatively algebraically closed in $F$, and $F$ is not rational over $K_0(w)$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, with the repairs R10 and R14 of the report: it is a dichotomy for one step of degree two over a base of cell at most 3 with $\tau = 2$, and the conditions hold for every representative in $K(s)$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Proposition 9.121.10 gives $y \notin K'^h$. The two cases are complements. In case (O-a), the element $s$ is transcendental over $K$ and lies in the immediate field $K'$, so it is good over $K$ by Lemma 9.121.2. If $s$ were dense over $K$, then $s \in \operatorname{cl}(w)$, so $K' \subseteq \operatorname{cl}(w)$ and $\tau(K') \le 1$. So $s$ has transcendental type and is not dense, with a finite distance $\Lambda$. Lemma 9.6.1, part 1, gives $\nu(s - a) < \Lambda$ on $K^{ac}$. Theorem 9.121.18, part 5, gives the conditions on the representatives. The field $F$ lies in cell 4, so Theorem 9.121.11 gives the last claim. $\square$

**Remark 9.121.26 (what the dichotomy does not give).**

1. It is not a reduction of Question 9.8.26 or of (O2). It covers only the fields of (O2) that arise as one step of degree two over a base of cell at most 3 with $\tau = 2$. It does not treat towers of several steps, purely inseparable steps, separable steps of degree larger than two, or fields with no subfield of index two in cell at most 3. Part H shows that every field of (O2) is a step over four bases, but not that one of them lies in cell at most 3.
2. Case (O-b) has no proven member among the bases with $\tau = 2$. For the known data with $\tau = 2$ the fields $F^\flat$ and $F^\sharp$ lie in cell 3 (Corollary 9.61.12 and Theorem 9.61.13). Example 9.121.34 shows that a first entry that is not algebraically maximal in one presentation says nothing on (O-b).
3. A field of cell 4 with an HGP is not in (O2) (Corollary 9.60.7, part 3), but it is relevant to Question 9.8.26 as stated. Theorem 9.121.18, parts 3 and 4, gives an HGP in many cases, and the cell only when $G$ is a Möbius function or Part F applies.

### Part H. The four steps of an (O2) datum

In Part H, $F$ lies in (O2), and $(Y, z)$ is the generalized Hahn datum of Theorem 9.37.7, part 1, with $\Gamma = \Gamma_0$. So $F^\sharp = K_0(Y, z) \cong F$ by a valued isomorphism over $K_0$, and $F^\sharp$ and $F^\flat$ lie in (O2). We put $t_1 = \varphi(Y)$, $t_2 = Y + z$, $\zeta = \varphi(z)$, $B = K_0(Y)$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $F^\flat = K_0(t_1, t_2)$. Then $\nu(z) > 0$ (Definition 9.37.1, part 2), and $\varphi(t_2) = t_1 + \zeta$. By Corollary 9.61.15, part 1, $\tau(F^\sharp) = \tau(F^\flat) = 2$, the datum is in regime (A), and $F^\sharp$ and $F^\flat$ lie in cell 4.

**Proposition 9.121.27 (four steps).** Each of these is a step of degree two over a field of data of T5-R with $\tau = 2$.

1. $F^\flat$ over $K_0(t_1, \zeta)$, with the root $t_2$, since $\varphi(t_2) = t_1 + \zeta$.
2. $F^\flat$ over $K_0(t_2, \varphi(t_1))$, with the root $t_1$.
3. $F^\sharp$ over $K_0(t_1, z)$, with the root $Y$.
4. $F^\sharp$ over $K_0(Y, \zeta)$, with the root $z$.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, which found it correct as stated. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The elements $Y$ and $z$ are algebraically independent over $K_0$. So $K_0(Y, z)/K_0(t_1, \zeta)$ is Galois of degree $4$, with the group $(\mathbb{Z}/2)^2$ of the maps $Y \mapsto Y + i$, $z \mapsto z + j$. The element $t_2 = Y + z$ is fixed exactly by the maps with $i = j$. So $[K_0(t_1, \zeta, t_2) : K_0(t_1, \zeta)] = 2$. Since $\zeta = t_1 + \varphi(t_2) \in F^\flat$, we have $K_0(t_1, \zeta, t_2) = F^\flat$. (2), (3) and (4): $\varphi$ has degree two as a rational function, and the root is transcendental over the other generator of the base.

Each base is generated by two algebraically independent elements and lies in $F^\sharp$, which is immediate over $K_0$. It has the same algebraic closure as $F^\sharp$, so its $\tau$ is $2$. Lemma 9.24.16 makes it a field of data of T5-R. $\square$

This is almost formal: every field $K_0(t_1, t_2)$ of data of T5-R is a step of degree two over $K_0(\varphi(t_1), t_2)$. The content is in the cell of the bases.

**Proposition 9.121.28 (six pairs that are not good).** None of the pairs $(t_1, z)$, $(\zeta, Y)$, $(t_2, t_1)$, $(z, Y)$, $(\zeta, t_2)$ and $(\varphi(t_1), t_2)$ is good.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, which found it correct. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* In regime (A), $z$ has algebraic type over $B$. The field $B$ is algebraic over $E$, so $z$ has algebraic type over $E$ (Lemma 9.117.4, part 2). By Corollary 9.61.15, part 2, $Y$ has algebraic type over $K_0(z)$, and $K_0(z)$ is algebraic over $K_0(\zeta)$. So $Y$ has algebraic type over $K_0(\zeta)$. By Theorem 9.37.5, part 1, $t_2$ has algebraic type over $E$, and $E$ is algebraic over $K_0(\varphi(t_1))$. So $t_2$ has algebraic type over $K_0(\varphi(t_1))$. The pairs $(t_2, t_1)$, $(z, Y)$ and $(\zeta, t_2)$ are not good by Corollary 9.61.15, parts 2 and 3. In each use of Lemma 9.117.4 the two elements are algebraically independent. $\square$

**Corollary 9.121.29 (five fields that are not algebraically maximal).** We have $h(K_0(z)) = h(K_0(\zeta))$. None of $h(B)$, $h(E)$, $h(U)$, $h(K_0(z))$ and $h(K_0(\varphi(t_1)))$ is algebraically maximal.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, with its repair R4 (the fields $h(K_0(z))$ and $h(K_0(\zeta))$ are equal). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Since $\nu(\zeta) = \nu(z) > 0$, the element $z$ is the root of positive value of $T^2 + T + \zeta$, and Hensel's lemma puts $z$ in $h(K_0(\zeta))$. So $h(K_0(z)) = h(K_0(\zeta))$. Each of the five fields has an element of $F^\sharp$ that is transcendental over it and of algebraic type over it: $z$ over $B$, $t_2$ over $E$, $z$ over $U$ (Corollary 9.61.15, part 3), $Y$ over $K_0(z)$, and $t_2$ over $K_0(\varphi(t_1))$. By Lemma 9.121.2 with $N = F^\sharp$, none of the five fields is algebraically maximal. $\square$

So the natural first entries of the four bases of Proposition 9.121.27 are not algebraically maximal, and Theorem 9.121.18 can enter only through other coordinates.

**Proposition 9.121.30 (the four bases).**

1. $h(K_0(Y, \zeta)) = (F^\sharp)^h$, and $K_0(Y, \zeta)$ lies in (O2). So the base of Proposition 9.121.27, part 4, lies in cell 4, the pair $(Y, \zeta)$ is never good, and in that step the root $z$ lies in the henselization of the base.
2. $h(K_0(t_1, \zeta)) = h(K_0(t_1, z))$. So the bases of parts 1 and 3 of Proposition 9.121.27 both lie in (O2) or both lie outside it, and M holds for both or for neither.
3. The pair $(z, t_1)$ is good if and only if $(\zeta, t_1)$ is good.
4. Each of the three pairs $(t_1, \zeta)$, $(z, t_1)$ and $(t_2, \varphi(t_1))$ is good if and only if the transfer back along $\varphi$ fails for it, in this sense. For $(t_1, \zeta)$, the element $z$ has algebraic type over $E$, and the pair is good if and only if $\zeta = \varphi(z)$ is dense or of transcendental type over $E$. For $(z, t_1)$, the element $Y$ has algebraic type over $K_0(z)$, and the pair is good if and only if $t_1 = \varphi(Y)$ is dense or of transcendental type over $K_0(z)$. For $(t_2, \varphi(t_1))$, the element $t_1$ has algebraic type over $U$, and the pair is good if and only if $\varphi(t_1)$ is dense or of transcendental type over $U$. In each good case Proposition 9.121.6 gives an Artin-Schreier root $a$ of the base field $C$, with $a \in C^{ac} \setminus h(C)$ and $\varphi(a) \in C$, that is closer to the element than $C$ is.
5. If $Y \in h(K_0(t_1, z))$, then the bases of parts 1 and 3 of Proposition 9.121.27 lie in (O2).

Status: a result of this project from the referee report on the q9826e research notes (its remarks R3 and R5), which sharpens Proposition 3.4 of the notes. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Corollary 9.121.29, $z \in h(K_0(\zeta))$. So $F^\sharp \subseteq h(K_0(Y, \zeta)) \subseteq (F^\sharp)^h$, and the henselizations agree. Since $\tau(F^\sharp) = 2$, Corollary 9.60.6, part 3, puts $K_0(Y, \zeta)$ in (O2), and so in cell 4. A good pair $(Y, \zeta)$ would generate it.

(2) Again $z \in h(K_0(\zeta))$, so the henselizations agree. Both fields are fields of data of T5-R with $\tau = 2$ (Proposition 9.121.27). Corollary 9.60.6, parts 2 and 3, gives the rest.

(3) The element $t_1$ is transcendental over $K_0(z)$ if and only if it is transcendental over $K_0(\zeta)$. By Lemma 9.24.15 it is good over $K_0(z)$ if and only if it is good over $h(K_0(z)) = h(K_0(\zeta))$, and so if and only if it is good over $K_0(\zeta)$.

(4) The types are those of Proposition 9.121.28. For $t_1$ over $U$: $t_1$ is transcendental over $U$, $(t_2, t_1)$ is not good, and $F^\flat$ is immediate, so the trichotomy gives the algebraic type. The rest is the definition of a good pair, and Proposition 9.121.6 for the consequence.

(5) Then $F^\sharp \subseteq h(K_0(t_1, z))$, so $h(K_0(t_1, z)) = (F^\sharp)^h$. Corollary 9.60.6, part 3, and part 2 give the claim. $\square$

So, of the four bases, the base of part 4 is excluded, and the bases of parts 1 and 3 stand or fall together. What remains is whether $h(K_0(t_1, z))$ or $h(K_0(t_2, \varphi(t_1)))$ contains a field of cell at most 3. Through the natural pairs this is the question whether one of the three pairs $(t_1, \zeta)$, $(z, t_1)$ and $(t_2, \varphi(t_1))$ can be good. The next example shows that the transfer back along $\varphi$ can fail, so Proposition 9.121.6 alone does not decide these questions.

**Example 9.121.31 (the transfer back along $\varphi$ can fail).** Take the base of Theorem 9.61.13 with $p = 2$ and $\Gamma = \Gamma_0$, under the hypotheses of part 4 of that theorem: $k$ is algebraically closed, and the coefficients $c_k$ and $r_n$ are algebraically independent over $\mathbb{F}_2$. So $A = \sum_kc_ku^{-e_k}$, $Y = \varphi(A)$ and $B = K_0(Y)$. Let $\varrho = \sum_nr_nu^{l_n}$ be the series that Theorem 9.61.13 calls $w$, with $l_n \in \Gamma_0$ increasing strictly to $L_\varrho < \infty$, and assume $l_1 > e_1$. Put $v = A + \varrho$ and $F_X = K_0(Y, v)$.

1. $v$ is transcendental over $B$, $\operatorname{dist}(v, B) = 0$, and $v$ has algebraic type over $B$.
2. $\varphi(v) = Y + \varphi(\varrho)$ has transcendental type over $B$.
3. $F_X = K_0(\varphi(\varrho), v)$, the pair $(\varphi(\varrho), v)$ is good, $F_X$ is a field of data of T5-R with $\tau(F_X) = 2$, and $F_X$ lies in cell at most 3.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, with its repair R6 for $\tau = 2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Choose a monomial $\mu$ of $K_0$ with $e_1 < \nu(\mu) < l_1$. Then the hypotheses of Theorem 9.61.13, parts 3 and 4, hold for $\mu$ and $\varrho$. So (W) holds: $\nu(\varrho - a) < L_\varrho$ for each $a \in B^{ac}$. The partial sums of $\varrho$ lie in $K_0$ and give $\operatorname{dist}(\varrho, B) = L_\varrho$. So $\varrho$ has transcendental type over $B$ (Lemma 9.6.1, part 2), and it is transcendental over $B$. The fields $B$ and $F_X$ lie in $H$, so they are immediate over $K_0$.

(1) For $c \in B$, $\nu(A - c) < 0 < l_1 = \nu(\varrho)$ (Theorem 9.61.13, part 1). So $\nu(v - c) = \nu(A - c)$, and $\operatorname{dist}(v, B) = \operatorname{dist}(A, B) = 0$. If $v \in B^{ac}$, then $\varrho = v - A \in B^{ac}$, which is false. Since $A \in B^{ac}$ and $\nu(v - A) = l_1 > 0$, the type of $v$ over $B$ is algebraic (Lemma 9.117.4, part 1, for the field $F_X$).

(2) By Lemma 9.121.5, $\varphi(\varrho)$ has transcendental type over $B$. In characteristic $2$, $\varphi(v) = \varphi(A) + \varphi(\varrho) = Y + \varphi(\varrho)$. A translation by $Y \in B$ keeps the distance and the type.

(3) Put $C = K_0(\varphi(\varrho))$. Then $C^{ac} = K_0(\varrho)^{ac}$. For $a \in C^{ac}$, $v - a = A - (a - \varrho)$ with $a - \varrho \in K_0(\varrho)^{ac}$, and the proof of Theorem 9.61.13, part 4, gives $\nu(A - b) < 0$ for each $b \in K_0(\varrho)^{ac}$. So $\nu(v - a) < 0$ for each $a \in C^{ac}$. The partial sums $A_{\le N} = \sum_{k \le N}c_ku^{-e_k} \in K_0$ have $\nu(v - A_{\le N}) = -e_{N+1}$, which tends to $0$. So $\operatorname{dist}(v, C) = 0$, the element $v$ is transcendental over $C$, and it has transcendental type over $C$ (Lemma 9.6.1, part 2). So $(\varphi(\varrho), v)$ is good. Since $\varphi(v) = Y + \varphi(\varrho)$, we have $K_0(Y, v) = K_0(\varphi(\varrho), v)$. For $\tau$: by Theorem 9.61.13, parts 3 and 4, the generalized Hahn datum $(Y, \mu A + \varrho)$ has $\tau(F^\sharp) = 2$. Its field $K_0(Y, \mu A + \varrho)$ and $F_X$ have the same algebraic closure $K_0(A, \varrho)^{ac}$. So $\tau(F_X) = 2$, and Lemma 9.24.16 makes $F_X$ a field of data of T5-R. $\square$

The example is not an (O2) datum, and $F_X$ is not one of the bases of Proposition 9.121.27. It shows only that the transfer back along $\varphi$ can fail over a base whose henselization is not algebraically maximal, as Proposition 9.121.6 allows: here $a = A$.

### Part I. One-class bases

**Remark 9.121.32 (one-class members with $\tau = 2$).** Theorem 9.34.8 is in the one-class setting (S1), with $R = \{[1]\}$, $g = 1$ and $Z^2 = u_1Y$. Its fields have $\tau = 2$, and $F^\flat$ and $F^\sharp$ lie in cell 3 (Corollary 9.61.12, part 1). Theorem 9.53.18, under the hypothesis (Gen), gives another one-class member with $\tau = 2$, and its $F^\flat$ and $F^\sharp$ lie in cell 3 (Corollary 9.61.12, part 3). The members of Theorem 9.44.6 have $\tau \le 1$ (part 4 of that theorem). So one-class bases carry data with $\tau = 2$, and all known ones lie in cell 3.

**Proposition 9.121.33 (the first entry $t_2$ over a datum of Hahn type).** Let $(Y, z)$ be a datum of Hahn type (Definition 9.33.45). Then $\nu(t_2 - Y_{\le M}) = -\delta_{M+1}$ for each $M$, and there is a valued isomorphism $h(U) \to h(B)$ over $K_0$ that sends $t_2$ to $Y$. In a one-class setting, $h(U)$ is not algebraically maximal, so Theorem 9.121.18 cannot be used with $w = t_2$.

Status: a result of this project from the q9826d research notes, checked by the referee report on them, with its repair R12: the source is Remark 9.33.26. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.33.6, part 1, $\nu(Y - Y_{\le M}) = -\delta_{M+1} < 0$. Since $\nu(z) > 0$, $\nu(t_2 - Y_{\le M}) = -\delta_{M+1}$, and $t_2 \in H$. Remark 9.33.26 gives the valued isomorphism $K_0(Y) \to K_0(t_2)$ over $K_0$ and its extension to the henselizations. In a one-class setting $h(B)$ is not separably algebraically maximal (Corollary 9.44.3). A valued isomorphism keeps this property. $\square$

**Example 9.121.34 (a step with the root outside $K'^h$ over a one-class base).** Take $k$, $Y$ and the series $w$ of Theorem 9.34.8, and write $\varrho$ for that series: $\varrho = \sum_nr_nu^{e_n}$ with $e_n = 1 - \lambda^n$. Put $B = K_0(Y)$ and $L = h(B)$. Let $\theta \in \mathbb{M}$ satisfy $\varphi(\theta) = u_1^{-1}Y$ (Example 9.44.4, part 1). Let $\mu$ be a monomial of $K_0$ with $\nu(\mu) > \sqrt2 - 2$, for example $\mu = 1$. Put
$$b = \varphi(\mu\varrho), \qquad K' = K_0(Y, b), \qquad y = \theta + \mu\varrho, \qquad F = K'(y).$$
Then $\varphi(y) = u_1^{-1}Y + b \in K'$.

1. $(Y, b)$ is a good pair, and $h(B)$ is not algebraically maximal. The fields $K'$ and $F$ are fields of data of T5-R with $\tau = 2$, and $F$ is a step over $K'$.
2. $y \notin K'^h$, and $(Y, y)$ is not a good pair.
3. $F = K_0(b, y)$, $h(K_0(b)) = h(K_0(\varrho))$ is algebraically maximal, $(b, y)$ is a good pair, and $F$ lies in cell at most 3. The base $K'$ has the presentation $(b, Y)$ with an algebraically maximal first entry.

Status: a result of this project from the q9826e research notes, checked by the referee report on them, with its repair R8 (the citations of Lemma 9.44.1 and of Lemma 9.6.1, part 3). The identities were checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By step (i) of the proof of Theorem 9.34.8, $\nu(\varrho - a) < 1$ for each $a \in B^{ac}$, and the partial sums of $\varrho$ give $\operatorname{dist}(\varrho, B) = 1$. So $\varrho$ has transcendental type over $B$ (Lemma 9.6.1, part 2). Multiplication by $\mu$ keeps the type, and Lemma 9.121.5 gives the transcendental type of $b$ over $B$, with a finite distance. So $(Y, b)$ is good. The field $L$ is not algebraically maximal, and $L(\theta)/L$ is a proper immediate extension, with $\operatorname{dist}(\theta, L) = -1/2$, not attained (Corollary 9.44.3 and Example 9.44.4, part 1). By Lemma 9.6.1, part 3, $\mu\varrho$ has transcendental type over $L(\theta)$. So $L(\theta, \varrho)$ is immediate over $L(\theta)$ (Lemma 3.58.4, part 3), and so over $K_0$, since $L \subseteq H$. The fields $K'$ and $F$ lie in $L(\theta, \varrho)$. Their algebraic closure is $K_0(Y, \varrho)^{ac}$. This is also the algebraic closure of the field $K_0(Y, Z + \varrho)$ of Theorem 9.34.8, since $Z^2 = u_1Y$. That field has $\tau = 2$, so $\tau(K') = \tau(F) = 2$. By part 3, $F = K_0(b, y)$. Lemma 9.24.16 makes $K'$ and $F$ fields of data of T5-R. By part 2, $y \notin K'$, so $[F : K'] = 2$.

(2) We have $\nu(\varrho) = e_1 = 2 - \sqrt2$, so $\nu(\mu\varrho) > 0$. By Hensel's lemma, $\mu\varrho$ is the root of positive value of $T^2 + T + b$, so $\mu\varrho \in h(K_0(b)) \subseteq K'^h$. Also $K'^h = h(L(b))$. By Lemma 9.6.1, part 3, $b$ has transcendental type over the henselian field $L$, with a finite distance. If $y \in K'^h$, then $\theta = y - \mu\varrho \in h(L(b))$ is algebraic over $L$, so $\theta \in L$ by Lemma 9.121.7. But $\theta \notin L$. So $y \notin K'^h$. For the type, $B \subseteq L \subseteq \hat B$ and $\theta \notin L$, so $\operatorname{dist}(\theta, B) = -1/2$, not attained (Lemma 9.44.1). Since $\nu(\mu\varrho) > 0 > -1/2$, we get $\nu(y - c) = \nu(\theta - c)$ for $c \in B$, and $\operatorname{dist}(y, B) = -1/2$. The element $y$ is transcendental over $B$, and $\nu(y - \theta) = \nu(\mu\varrho) > -1/2$ with $\theta \in B^{ac}$. Lemma 9.117.4, part 1, gives the algebraic type of $y$ over $B$.

(3) We have $Y = u_1(\varphi(y) + b) \in K_0(b, y)$, so $F = K_0(b, y)$. Since $\mu\varrho \in h(K_0(b))$ and $b \in K_0(\varrho)$, we get $h(K_0(b)) = h(K_0(\varrho))$. The series $\varrho/u_1 = \sum_nr_nu^{-\lambda^n}$ has the exponent sequence E1, which satisfies (H0), (H2) and (SEP), so $h(K_0(\varrho)) = h(K_0(\varrho/u_1))$ is algebraically maximal (Theorem 9.33.36). The element $y$ is transcendental over $K_0(b)$, and Lemma 9.121.2 with $N = F$ makes it good. $\square$

The root $\theta$ lies in $F^h$: its only conjugate is $\theta + 1$, and $\nu(\theta - y) = \nu(\mu\varrho) > 0 = \nu(\theta - (\theta + 1))$, so Krasner's lemma applies. So $\theta$ lies in $F^h$ but not in $K'^h$. The example answers a point of the q9826d referee report: over a one-class base there is a step with the root outside $K'^h$. It does not give cell 4.

**Remark 9.121.35 (coordinates of the fields of Theorem 9.34.8).** For the fields of Theorem 9.34.8, with $\varrho$ as in Example 9.121.34, we know this.

- $h(K_0(Y))$ is not algebraically maximal (Corollary 9.44.3).
- $h(K_0(\varrho))$ is algebraically maximal, but $h(K_0(\varrho^2))$ is not. Indeed, $\varrho$ is purely inseparable over $K_0(\varrho^2)$, so it is not in the separable extension $L' = h(K_0(\varrho^2))$, and $L'(\varrho) \subseteq H$ is a proper immediate extension of $L'$. So algebraic maximality of a first entry is not stable under the Frobenius map.
- $h(K_0(z)) = h(K_0(\zeta))$, by the Hensel argument of Corollary 9.121.29. This field is algebraically maximal (Corollary 9.129.6, part 1). The proof there uses a base change by $u^{1/2}$ and a descent lemma, and not the criteria of Section 9.33 for the generator $z$.

### What stays open

1. The one-step reduction. Is every field of (O2), or every field of cell 4 with $\tau = 2$, a step of degree two over a base of cell at most 3 with $\tau = 2$? By Proposition 9.121.30 the question for an (O2) datum is whether $h(K_0(t_1, z))$ or $h(K_0(t_2, \varphi(t_1)))$ contains a field of cell at most 3.
2. The three pairs $(t_1, \zeta)$, $(z, t_1)$ and $(t_2, \varphi(t_1))$ of an (O2) datum: can one of them be good? Is $Y \in h(K_0(t_1, z))$?
3. The existence of a base of kind (O-b) with $\tau = 2$. Section 9.132 gives an algebraically maximal coordinate for the data of Theorems 9.53.18 and 9.61.13 when the tail passes a criterion of Section 9.33 (Corollaries 9.132.3 and 9.132.5), and the data of a candidate base with $\tau = 2$ in cell 3 where the center and the tail both have one class (Proposition 9.132.12). Its kind is decided later.
4. Whether $h(K_0(z)) = h(K_0(\zeta))$ is algebraically maximal for the fields of Theorem 9.34.8. Settled: it is algebraically maximal (Corollary 9.129.6).
5. The step $f = ct_2t_1^3$ over a datum of Test 2 type with $\nu(c) > 5\sqrt2 + 2$, for example $\nu(c) = 8 + \sqrt2$, and with $\nu(c) \ge 7\sqrt2$. An HGP is known, but the cell is not.
6. Steps of kind (O-a) that are not rational over $K_0(w)$: positive genus, conics with no $K$-point, and extensions that are not conservative.
7. Whether an immediate model step $f = ct_2t_1^2$ with $\operatorname{osc}_{\Lambda_0}(f) \le 0$ exists. Its cell is settled by Theorem 9.121.21.
8. Question 9.8.26 itself: does some field with $\tau = 2$ lie in cell 4? Leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved.

### Exercises

1. Check that $T^4 + \alpha T + \varphi(T^2 + T) = (1 + \alpha)T$ in characteristic $2$. *Hint:* $\varphi(T^2 + T) = T^4 + T^2 + T^2 + T$.
2. Check that $\varphi(c(T + \Delta)) - \varphi(cT) = c\Delta + c^2\Delta^2$ in characteristic $2$, and deduce the Hasse derivatives of $\tilde g$ in Lemma 9.121.16.
3. Check that $s = \xi/(\xi^2 + cw)$ and $y = \xi^2/(\xi^2 + cw)$ satisfy $\varphi(y) = cws^2$. *Hint:* $\varphi(y) = \xi^2cw/(\xi^2 + cw)^2$.
4. In Proposition 9.121.23, show that $\nu(\omega - t_2) = (5\sqrt2 - \nu(c))/2$, and that this is at least $-1$ if and only if $\nu(c) \le 5\sqrt2 + 2$. Show that $5\sqrt2 + 2 < 7\sqrt2$. *Hint:* $2 < 2\sqrt2$.
5. Show that the model step $f = t_2t_1^2$ is ramified, and that for $f = ct_2t_1^2$ with $\nu(f) < 0$ immediacy needs $\nu(c) \equiv \sqrt2$ modulo $2\Gamma_0$.
6. In Example 9.121.34, check that $Y = u_1(\varphi(y) + b)$. In Example 9.121.31, check that $\varphi(A + \varrho) = Y + \varphi(\varrho)$.
7. Let $y$ and $a$ lie in $\mathbb{M}$ with $\nu(y - a) = 0$. Show that $\nu(\varphi(y) - \varphi(a)) = \nu(y - a - 1) \ge 0$.
8. Show that the two maps in the proof of Proposition 9.121.27, part 1, that fix $t_2$ are the identity and $(Y, z) \mapsto (Y + 1, z + 1)$.

### What this section does not prove

1. It does not answer Question 9.8.26, and it does not prove leaf R-CP1 or $\mathrm{Res}(p, 4)$.
2. It does not reduce (O2), or the fields of cell 4 with $\tau = 2$, to one step of degree two over a base of cell at most 3.
3. It does not decide whether the three pairs of Proposition 9.121.30 can be good, or whether $Y \in h(K_0(t_1, z))$.
4. It does not find a base of kind (O-b), and it does not show that none exists.
5. It does not decide the cell of the step $f = ct_2t_1^3$ for $\nu(c) > 5\sqrt2 + 2$, or of the steps of kind (O-a) that are not rational over $K_0(w)$.
6. It does not decide whether $h(K_0(z))$ is algebraically maximal for the fields of Theorem 9.34.8. Section 9.129 decides it: the field is algebraically maximal (Corollary 9.129.6).
7. It does not use twists of higher degree or an independent defect, and it does not claim that they help.
8. It does not formalize any statement in Lean.

### The next step

The cheapest open point is the cell of the bases of Proposition 9.121.27, parts 1 to 3, for an (O2) datum. A proof that $Y \in h(K_0(t_1, z))$ would put two of them in (O2) and leave only $K_0(t_2, \varphi(t_1))$. A proof that one of the three pairs is good would give a base of cell at most 3, and then Theorem 9.121.25 applies to $F^\flat$ or $F^\sharp$. On the side of (O-a), the next test is the step $f = ct_2t_1^3$ at $\nu(c) = 8 + \sqrt2$, where the Frobenius coordinate fails by a small margin.

### Status

- Lemmas 9.121.2 to 9.121.7, Theorem 9.121.8, Corollary 9.121.9, Proposition 9.121.10, Theorem 9.121.11, Lemmas 9.121.13 and 9.121.14, Theorem 9.121.15, Lemma 9.121.16, Theorem 9.121.18, Corollary 9.121.19, Proposition 9.121.20, Theorem 9.121.21, Proposition 9.121.23, Theorem 9.121.25, Propositions 9.121.27, 9.121.28 and 9.121.30, Corollary 9.121.29, Proposition 9.121.33, and Examples 9.121.31 and 9.121.34 are results of this project. They come from the q9826d and q9826e research notes and the referee reports on them. We use only the items that the reports list as safe, with every repair applied: R2 to R5 and R7 to R16 of the q9826d report, and R1 to R8 of the q9826e report. Claim 2.2 of the q9826d notes is withdrawn, and Example 9.121.34 replaces it. The heuristics of the notes (twists of higher degree, an independent defect, and a Krasner twist) are not used.
- The exact computations were done on a server of the project in plain Python over $\mathbb{F}_2$ and in $\mathbb{Q} + \mathbb{Q}\sqrt2$. The referee checks of the q9826e notes are 42 checks, and all are true.
- Relativity: the results on data of Test 2 type rest on Corollary 9.31.8, and through it on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23 and 9.30. The results of Parts H and I rest on Sections 9.37, 9.44 and 9.61, and Lemma 9.117.4 is used in Parts H and I. Sections 9.21 to 9.23, 9.30, 9.61 and 9.117 have had no outside reading.
- Krasner's lemma (Theorem 4.2.9) is used in Theorem 9.121.15, part 1, and after Example 9.121.34. The universal property of the henselization (fact (a) of Section 3.45) is used in Lemma 9.121.3 and Theorem 9.121.15, part 2.
- Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved. They stay open.
- No proof uses (LOC), (LOC*), Proposition 9.55.7, part 2, Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

Section 9.117 treated the steps $y^2 + y = f$ with $y$ in the henselization of the base, and found cell 3 each time. This section treats the steps with $y$ outside it. The root radius is a local form of Krasner's lemma: the representative $g$ of the class sees $s$ in the henselization exactly when no other solution of $G(s'') = g$ comes within $\Lambda$ of $s$. The two cases (O-a) and (O-b) separate the bases on which this tool runs from those on which it cannot run. In the known examples, the obstruction to cell 3 that the tool predicts disappears through a different coordinate, such as $\xi = y/s$ in the model case, $\omega$ in the Frobenius case, and $b = \varphi(\mu\varrho)$ in Example 9.121.34.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3 (a pCs of algebraic type without a limit gives a proper immediate algebraic extension), in Lemma 9.121.2 and Proposition 9.121.6; Theorem 2, through Lemma 3.58.4, part 3, and Remark 9.33.26, in Proposition 9.121.33 and Example 9.121.34; the Hahn fields $H$ and $\mathbb{M}$, through the Setting.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the universal property of the henselization, through fact (a) of Section 3.45, in Lemma 9.121.3 and Theorem 9.121.15; Krasner's lemma, through Theorem 4.2.9, in Theorem 9.121.15 and after Example 9.121.34.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma for a simple root of the residue polynomial, in Theorem 9.121.8, Corollary 9.121.29 and Example 9.121.34; the conjugacy of the extensions of a valuation in a Galois extension and the decomposition field, in Lemma 9.121.7.

Cross-references: Section 3.45 (fact (a)), Section 3.58 (Lemmas 3.58.3 and 3.58.4), Section 4.2 (Theorem 4.2.9), Section 9.1 (the four cells), Section 9.2 (Lemma 9.2.2), Section 9.4 (the trichotomy), Section 9.6 (Lemma 9.6.1), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Question 9.8.26), Section 9.19 (Remark 9.19.1), Section 9.20 (Definition 9.20.1, Lemma 9.20.2, Proposition 9.20.6, Corollary 9.20.13, Theorem 9.20.17), Section 9.24 (Lemmas 9.24.15 and 9.24.16, Definition 9.24.17), Section 9.31 (Corollary 9.31.8), Section 9.33 (Remark 9.33.26, Lemma 9.33.6, Theorem 9.33.36, Definition 9.33.45), Section 9.34 (Theorem 9.34.8), Section 9.37 (Definition 9.37.1, Theorems 9.37.5 and 9.37.7), Section 9.44 (Lemma 9.44.1, Corollary 9.44.3, Example 9.44.4, Theorem 9.44.6), Section 9.53 (Theorem 9.53.18), Section 9.60 (Corollaries 9.60.6 and 9.60.7), Section 9.61 (Corollaries 9.61.12 and 9.61.15, Theorem 9.61.13), Section 9.74 (Theorem 9.74.2), Section 9.111 (Lemmas 9.111.1, 9.111.3 and 9.111.4), Section 9.113 (Corollary 9.113.27), Section 9.117 (Definition 9.117.1, Lemma 9.117.4, Theorem 9.117.26).
