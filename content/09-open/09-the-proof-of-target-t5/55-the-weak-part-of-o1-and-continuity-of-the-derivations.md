---
title: "The weak part of (O1) and continuity of the derivations"
nodes: []
sources: [Ax70, KT18, Lan02, Te]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The weak part of (O1) and continuity of the derivations

Section 9.46 reduced the case of algebraic type of T5-R to three statements: (O2) is empty, (N1) and (N2) (Theorem 9.46.5, part 2). Under FIN at $k(x, t_2)$ on (O1), the statement (N1) becomes (N1'): no field of (O1-W, cont) has $F \not\subseteq \operatorname{cl}(t_1)$ (Theorem 9.46.5, part 4, and Corollary 9.55.6, part 3). This needs no outside input (Remark 9.103.12 and Corollary 9.103.16, part 1). This section studies the class (O1-W) from the side of the derivation $\partial_1$. On (O1-W, cont) the derivation $\partial_1$ is continuous, and on (O1-W, disc) it is not.

The section first repairs an error. Proposition 9.25.38 claimed that $d/dt$ over $U = k(x, u)$ is never continuous when $t \in \operatorname{cl}(U)$. This is false. The proof there uses only the closure $L_u$ of $U$, and not the much larger field $\operatorname{cl}(U)$, the closure of $U^{ac}$. Example 9.55.1 gives a datum of T5-R with $t_2 \in \operatorname{cl}(t_1)$ and $\partial_2$ continuous. The corrected statement asks that $t$ lies in the closure of the elements that are separable algebraic over $L_u$. The old claim, read literally, would have emptied (O1-W, cont), so the correction matters for (N1').

Then the section describes the class of (N1'). A field of cell 4 with $F \subseteq \operatorname{cl}(t_2)$, $F \not\subseteq \operatorname{cl}(t_1)$ and $\partial_1$ continuous lies in (O) exactly when M fails, and such a field has the invariants of (O2) except two (Remark 9.55.2). Bi-closedness is the equality $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$, and a field that is not bi-closed carries a non-surjective isometric self-embedding of $\operatorname{cl}(t_2)$ (Proposition 9.55.3). So (N1) is an exchange property of the closure operator $u \mapsto \operatorname{cl}(u)$ (Remark 9.55.4). Under FIN at $k(x, t_2)$ a change of generator moves each counterexample to (N1') to one with $A(U) = N(U)$ (Theorem 9.55.5). The hypothesis of Theorem 9.46.5, part 4, can be weakened to FIN on the fields of (O1) that are not bi-closed (Corollary 9.55.6). Section 9.93 shows that the class of (N1') is empty, since full $p$-degree forces $\tau(F) = 2$ (Theorem 9.93.2).

On the discontinuous side, the density of the field $A(U)$ forces $\partial_1$ to be discontinuous with no outside input (Proposition 9.55.7). The converse holds when $\delta(F) = 1$ (Corollary 9.103.11), and it is false in general (Section 9.104). Under FIN the question whether (O1-W, disc) is empty reduces to a local statement (LOC) about one complete field (Remark 9.55.8). Section 9.104 shows that (LOC) is false, so this reduction gives no result.

The section proves no case of M. It does not prove (N1'), and it does not decide whether (O1-W, disc) is empty. Section 9.93 later proves (N1') with no hypothesis (Corollary 9.93.9, part 5).

### Setting

We use the setting and the notation of Sections 9.8, 9.11, 9.16 and 9.46, and we do not repeat them. In particular $K_0 = k(x)$, $E = K_0(t_1)$, $U = k(x, t_2) = K_0(t_2)$ and $F = K_0(t_1, t_2)$ for data $(x, t_1, t_2)$ of T5-R. For a set $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure in $\mathbb{M}$ of $K_0(S)^{ac}$, and for $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$ (Definition 9.8.1). So $L_u \subseteq \operatorname{cl}(u)$ (Lemma 9.8.2, part 4). The field $\operatorname{cl}(u)$ is complete and algebraically closed (Lemma 9.8.2, part 1), and $L_u$ is in general far from it. We put $L = L_{t_2}$, $N(U) = h(U)$, $A(U) = U^{ac} \cap F^h$, and we let $S_L$ be the set of elements of $\hat F$ that are separable algebraic over $L$. FIN at $U$ means $[A(U) : N(U)] < \infty$ (Question 9.7.4).

The derivation $\partial_1 = d/dt_1$ of $F$ is taken over $U$, and $\partial_2 = d/dt_2$ over $E$. We put $\delta_1 = \operatorname{dist}(t_1, U^{ac})$ and $\delta_2 = \operatorname{dist}(t_2, E^{ac})$. By Lemma 9.11.2, part 1, a derivation is continuous if and only if it is bounded, and by Lemma 9.11.11, part 1, $\partial_1$ is continuous if and only if $t_1 \notin \hat F^p(x, t_2)$.

The classes are those of Sections 9.11, 9.13 and 9.46. (O1) is the set of fields of (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$. (O1-K) is the part of (O1) where $t_1$ is Krasner approximable over $L$ (Section 9.11), and (O1-W) is the rest of (O1). (O1-W, disc) and (O1-W, cont) are the parts of (O1-W) where $\partial_1$ is not continuous and where it is continuous (Section 9.13). The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. (N1) says that the data of each field of (O) with $\tau(F) = 1$ are bi-closed, and (N1') says that no field of (O1-W, cont) has $F \not\subseteq \operatorname{cl}(t_1)$ (Section 9.46). For a field of (O1), the data are bi-closed if and only if $F \subseteq \operatorname{cl}(t_1)$.

We use two standard facts on fields of characteristic $p$ [Lan02, Chapter V, Section 6]. Let $B$ be a field and $w$ algebraic over $B$. Then $w$ is separable over $B$ if and only if $B(w) = B(w^p)$. If $a \notin B$ and $a^p \in B$, then $X^p - a^p$ is irreducible over $B$ (Exercise 1).

### Part A. A correction to Section 9.25

Proposition 9.25.38 had a general claim: for data $F'' = k(x, u, t)$ of Target T5 with $t \in \operatorname{cl}(U)$, where $U = k(x, u)$, the derivation $d/dt$ over $U$ is not continuous. Its proof extends a continuous $d/dt$ to $\widehat{F''}$, notes that it vanishes on the closure of $U$, and says that this closure contains $t$. But the closure of $U$ in $\widehat{F''}$ is $L_u$, and not $\operatorname{cl}(U) = \operatorname{cl}(u)$, which is the closure of $U^{ac}$. So the proof shows the claim only for $t \in L_u$. For $t \in \operatorname{cl}(U) \setminus L_u$ the claim is false: Example 9.55.1 below is a counterexample.

We correct Section 9.25 in place, as follows.

- The general claim of Proposition 9.25.38 now reads: let $t$ be transcendental over $U$; if $t$ lies in the closure in $\mathbb{M}$ of the set of elements of $\widehat{F''}$ that are separable algebraic over $L_u$, in particular if $t \in L_u$, then $d/dt$ over $U$ is not continuous. The proof is the argument of Proposition 9.16.10, part 1. A continuous $d/dt$ is bounded and extends to $\widehat{F''}$. The extension vanishes on $L_u$. It vanishes on each element $s$ that is separable algebraic over $L_u$, because $0 = D(P(s)) = P'(s)Ds$ for the minimal polynomial $P$ of $s$ over $L_u$, and $P'(s) \ne 0$. By continuity it vanishes on the closure of these elements, which contains $t$. But $D(t) = 1$.
- This form is stronger than "$t \in L_u$" and contains the first claim of Proposition 9.25.38 as a special case. In Proposition 9.16.24, part 3, the element $t$ is transcendental over $L_u$, so $t \notin L_u$, but $S_{L_u}$ is dense in $\widehat{F'}$.
- The sentence "So both derivations are not continuous for $F'$, in either order of $(u, t)$" had no proof. The first claim gives only that $d/dt$ over $U$ is not continuous. The continuity of $d/du$ over $K_0(t)$ is the condition $u \notin \widehat{F'}^p(x, t)$ of Lemma 9.11.11, part 1, which the construction of Proposition 9.16.24 does not control. Question 9.25.41, part 4, asks for exactly this continuity. The sentence now reads: "So $F'$ does not satisfy AFG_2, in either order of $(u, t)$." This holds because one discontinuous derivation is enough to make AFG_2 fail (Definition 9.25.32).
- The last sentence of the text after Question 9.25.41 said that $t \notin \operatorname{cl}(U)$. It rested only on the old general claim. It now reads: such an element $t$ is not in the closure of the elements of the completion of $U(t)$ that are separable algebraic over $L_u$; in particular $t \notin L_u$.
- Theorem 9.46.5, part 4, gets a pointer to Corollary 9.55.6.

No other statement of the handbook used the general claim, and the text after Proposition 9.25.38 does not use it.

The old claim, read literally, would have given more than it should. Let $F$ lie in (O1-W, cont). Then $t_1 \in \operatorname{cl}(t_2) = \operatorname{cl}(k(x, t_2))$, the derivation $\partial_1$ is continuous, and $(x, t_2, t_1)$ are data of Target T5 by Theorem 9.11.10, part 1. So the old claim, with $u = t_2$ and $t = t_1$, would make (O1-W, cont) empty, and then (N1') would hold under the hypothesis of Theorem 9.46.5, part 4. The handbook treats (O1-W, cont) as open: Question 9.11.20, Question 9.17.22, part 4, the remark after Proposition 9.17.17, and Theorem 9.46.5, part 4. The correction removes this conflict.

The set in the corrected claim has a simple description. Let $F$ be data of T5-R, and take $u = t_2$ and $t = t_1$. By Fact A of Section 9.16, applied to the henselian field $F^h$, each element of $\hat F$ that is separable algebraic over $U$ lies in $F^h$, so it lies in $A(U)$. Conversely each element of $A(U)$ is separable over $U$ (Theorem 9.16.2, part 1). So the elements of $\hat F$ that are separable algebraic over $U$ form the field $A(U)$ (Exercise 3). Proposition 9.55.7, part 1, is the corrected claim in this language.

**Example 9.55.1 (a closed element with a continuous derivation).** Let $F$ be the field of Example 9.34.7. We write $x'$ for the element of $u_1k[[u_1]]$ that the example calls $x$, as in Example 9.46.8, and $x = (u^{g_1}, u^{g_2})$, so that $K_0 = k(x)$. So $p = 2$, $Z^2 = u_1Y$, $z = Z + x'$, $t_1 = Y^2 + Y$ and $t_2 = Y + z$. Put $u = t_1$ and $t = t_2$, so that $U = k(x, t_1) = E$ and $d/dt$ over $U$ is $\partial_2$. Then:

1. $(x, t_1, t_2)$ are data of T5-R;
2. $t_2$ is algebraic and inseparable over $L_{t_1}$, so $t_2 \in \operatorname{cl}(t_1) = \operatorname{cl}(U)$, and $t_2 \notin L_{t_1}$;
3. $\partial_2$ is continuous.

So the general claim of Proposition 9.25.38 in its earlier form fails for this datum.

Status: a result of this project from the o1w research notes, checked by the referee report on them. The report checked part 3 in two independent ways, and the second proof below is from the report. Not in Lean.

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.34.1, part 3, as Example 9.34.7 says.

(2) By Proposition 9.34.6, $F$ is inseparable over $L = L_{t_1}$, and $F$ realizes the inseparable case of Proposition 9.8.22 with $u = t_1$ and $\eta = t_2$. So $t_2$ is algebraic over $L$, $\hat F = L(t_2)$, and $t_2$ is inseparable over $L$. One also sees the algebraicity directly: $Y$ is a root of $X^2 + X - t_1$, $Z^2 = u_1Y$, and $x' \in L_\emptyset \subseteq L$. The field $\operatorname{cl}(t_1)$ is algebraically closed and contains $L$, so $t_2 \in \operatorname{cl}(t_1)$. If $t_2 \in L$, then $\hat F = L$ would be separable over $L$. So $t_2 \notin L$.

(3) First proof. Put $L' = L(t_2^p)$. It is finite over the complete field $L$, so it is complete. If $t_2 \in L'$, then $L(t_2) = L(t_2^p)$, and $t_2$ would be separable over $L$. So $t_2 \notin L'$, and $X^p - t_2^p$ is irreducible over $L'$. Put $N = L'(t_2)$. Then $N = L(t_2) = \hat F$, and $N \cong L'[X]/(X^p - t_2^p)$. The $L'$-derivation $d/dX$ of $L'[X]$ maps $X^p - t_2^p$ to $pX^{p-1} = 0$, so it maps the ideal $(X^p - t_2^p)$ into itself, and it induces an $L'$-derivation $D$ of $N$ with $D(t_2) = 1$. The field $L'$ is complete, $[N : L'] = p$, and $D(L') = 0$, so $D$ is bounded (Lemma 9.11.2, part 3). Now $D$ vanishes on $E \subseteq L \subseteq L'$, and $D(t_2) = 1$. So $D$ maps $F = E(t_2)$ into $F$, and its restriction to $F$ is $\partial_2$. The restriction of a bounded derivation is bounded with the same constant. So $\partial_2$ is continuous.

Second proof. By Lemma 9.11.11, part 1, $\partial_2$ is continuous if and only if $t_2 \notin \hat F^p(x, t_1)$. By Proposition 9.8.21, part 2, the inseparability of $F$ over $L_{t_1}$ means $t_1 \in \hat F^p(x) \setminus L^p(x)$. So $\hat F^p(x, t_1) = \hat F^p(x)$. By Proposition 9.8.22, part 1, $t_2 \notin \hat F^p(x)$. So $t_2 \notin \hat F^p(x, t_1)$. $\square$

This datum is not a field of (O): M($F$) holds and $\tau(F) = 1$ (Proposition 9.34.6). It does not need to be. The general claim was stated for all data of Target T5, and one datum refutes it. The example agrees with the corrected claim: since $\partial_2$ is continuous, $t_2$ is not in the closure of the elements of $\hat F$ that are separable algebraic over $L_{t_1}$. Example 9.93.8 uses this field to show that the equivalences of Theorem 9.93.7 need both derivations.

### Part B. The class of (N1')

We first recognize the fields that (N1') is about, and list what is known about them.

**Remark 9.55.2 (the fields of (N1') and their invariants).** Let $F$ be a field of cell 4 with $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$. Then $\tau(F) = 1$, and $F$ lies in (O) if and only if M($F$) fails. If $\partial_1$ is continuous, then $t_1$ is not Krasner approximable over $L$. So (N1') holds if and only if each field of cell 4 with $F \subseteq \operatorname{cl}(t_2)$, $F \not\subseteq \operatorname{cl}(t_1)$ and $\partial_1$ continuous has M.

Let now $F$ lie in (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$. Then:

1. $\delta_1 = \infty$ and $\delta_2 < \infty$. The derivation $\partial_2$ is bounded with the constant $\delta_2$, and $\partial_1$ is bounded.
2. $[\hat F : \hat F^p] = p^{m+2}$, $(x, t_1, t_2)$ is a $p$-basis of $\hat F$, and $F$ satisfies AFG_2.
3. M($F$) fails. For each $\eta \in F^h$ with $F \subseteq h(E(\eta))$ we have $\operatorname{dist}(\eta, E^{ac}) < \infty$, and M($E(\eta)$) fails.
4. There is no root of condition H2 on side 2.
5. $S_L$ is not dense in $\hat F$, and $A(U)$ is not dense in $\hat F$. The elements of $\hat F$ that are separable algebraic over $L_{t_1}$ are not dense in $\hat F$.
6. $t_1$ is transcendental over $L$, and $t_2$ is transcendental over $L_{t_1}$.
7. The extension of $\partial_1$ to $F \cdot U^{sep}$ is not bounded.

A field of (O2) has the invariants of parts 2 to 6 too, but $\delta_1 < \infty$ there (Corollary 9.12.3, part 1), and part 7 needs $t_1 \in \operatorname{cl}(t_2)$, which fails on (O2). So the derivations and the $p$-degree do not tell a counterexample to (N1') from a field of (O2), apart from $\delta_1$ and part 7.

Status: a remark of this project from the o1w research notes, checked by the referee report on them, after repairs of citations in parts 5 and 6 and of the comparison with (O2), which we apply. Part 7 uses Proposition 9.17.17, which no longer needs [Ax70]. Not in Lean. Section 9.93 shows that no field satisfies the hypothesis of this remark: part 2 gives full $p$-degree, which forces $\tau(F) = 2$ (Theorem 9.93.2). So the class of this remark is empty, and (N1') holds (Corollary 9.93.9, part 5).

This statement is not in Lean.

*Proof.* The first two claims are Corollary 9.46.4, part 3, since $F$ lies in exactly one of $\operatorname{cl}(t_1)$ and $\operatorname{cl}(t_2)$. If $t_1$ were Krasner approximable over $L$, then $\partial_1$ would not be continuous (Proposition 9.11.14, part 1).

For the equivalence, let (N1') hold, and let $F$ be a field of cell 4 with $F \subseteq \operatorname{cl}(t_2)$, $F \not\subseteq \operatorname{cl}(t_1)$, $\partial_1$ continuous and no M. Then $F$ lies in (O) with $\tau(F) = 1$, so in (O1). The element $t_1$ is not Krasner approximable over $L$, so $F$ lies in (O1-W), and in (O1-W, cont). This contradicts (N1'). Conversely, let each such field have M, and let $F$ lie in (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$. Then $F$ is such a field, so M($F$) holds. But M($F$) fails by Corollary 9.46.4, part 2. So no such $F$ exists, and (N1') holds.

(1) Since $t_1 \in \operatorname{cl}(t_2)$, Lemma 9.8.2, part 3, gives $\delta_1 = \infty$. Since $F \not\subseteq \operatorname{cl}(t_1)$, Theorem 9.12.2, part 1, gives $\delta_2 < \infty$ and $\partial_2$ bounded with the constant $\delta_2$. The derivation $\partial_1$ is continuous, so it is bounded (Lemma 9.11.2, part 1).

(2) Corollary 9.12.3, part 3, gives the $p$-degree. Lemma 9.11.11, part 2, and Definition 9.25.32 give AFG_2, and Theorem 9.25.39, part 1, gives the $p$-basis.

(3) Corollary 9.46.4, part 2, gives the failure of M($F$). Let $\eta$ be as stated. Since $F \not\subseteq \operatorname{cl}(E) = \operatorname{cl}(t_1)$, Lemma 9.11.8 with $B = E$ gives $\operatorname{dist}(\eta, E^{ac}) < \infty$. If M($E(\eta)$) held, then $(E, \eta)$ would be a datum of Theorem 9.4.6, against condition 3 of Definition 9.10.15.

(4) By Theorem 9.11.10, part 4, a root on side 2 would give $F \subseteq \operatorname{cl}(t_1)$.

(5) The derivation $\partial_1$ is bounded, so $S_L$ is not dense in $\hat F$ (Proposition 9.16.10, part 1). Since $A(U) \subseteq S_L$ (Theorem 9.16.2, part 2), $A(U)$ is not dense either. The last claim is Remark 9.15.19, part 3, since $\partial_2$ is continuous.

(6) The first claim is Corollary 9.13.11, part 2. For the second, $L_{t_1}^{ac} \subseteq \operatorname{cl}(t_1)$, since $\operatorname{cl}(t_1)$ is algebraically closed and contains $L_{t_1}$. If $t_2$ were algebraic over $L_{t_1}$, then $t_2 \in \operatorname{cl}(t_1)$, and $F \subseteq \operatorname{cl}(t_1)$.

(7) This is Proposition 9.17.17, which applies because $t_1 \in \operatorname{cl}(t_2)$. $\square$

The third claim of the remark is already in Theorem 9.11.17 in another form: (O1-W) contains each field of (O) with $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $t_1 \notin \hat F^p(x, t_2)$. The remark puts it next to the recognition of the class.

Next we write bi-closedness as an equality of closures.

**Proposition 9.55.3 (the closure form of bi-closedness).** Assume the data of T5-R, with $t_1 \in \operatorname{cl}(t_2)$ and $t_1 \notin \operatorname{cl}(\emptyset)$. This holds on (O1), by Theorem 9.10.16, part 3. Put $\rho = \operatorname{dist}(t_1, \operatorname{cl}(\emptyset))$. Then $\rho < \infty$, and there is $a \in U^{ac}$ with $\nu(t_1 - a) > \rho$. For each such $a$:

1. $\operatorname{cl}(a) = \operatorname{cl}(t_2)$, and $\operatorname{cl}(t_1) \subseteq \operatorname{cl}(t_2)$.
2. There is an isometric field isomorphism $\hat\psi : \operatorname{cl}(t_1) \to \operatorname{cl}(t_2)$ with $\hat\psi = \mathrm{id}$ on $\operatorname{cl}(\emptyset)$ and $\hat\psi(t_1) = a$.
3. The data are bi-closed if and only if $t_2 \in \operatorname{cl}(t_1)$, and if and only if $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$.
4. Let the data be not bi-closed. Then $\varphi = \hat\psi^{-1}$ is an isometric field embedding of $\operatorname{cl}(t_2)$ into itself over $\operatorname{cl}(\emptyset)$, and it is not surjective. It gives a strictly decreasing chain $\operatorname{cl}(t_2) \supsetneq \operatorname{cl}(t_1) \supsetneq \varphi(\operatorname{cl}(t_1)) \supsetneq \varphi^2(\operatorname{cl}(t_1)) \supsetneq \cdots$. The element $b = \varphi(t_2) \in \operatorname{cl}(t_1)$ is algebraic over $K_0(t_1)$: there is $P \in K_0[X, Y]$ with $P(b, t_1) = 0$ and $P(X, t_1) \ne 0$.
5. Conversely, let $\varphi'$ be an isometric field embedding of $\operatorname{cl}(t_2)$ into itself over $\operatorname{cl}(\emptyset)$ that is not surjective, with $\varphi'(t_2)$ algebraic over $K_0(t_1)$. Then the data are not bi-closed.

So the data are not bi-closed if and only if $\operatorname{cl}(t_2)$ has a non-surjective isometric self-embedding over $\operatorname{cl}(\emptyset)$ that maps $t_2$ into $K_0(t_1)^{ac}$.

Status: a result of this project from the o1w research notes, checked by the referee report on them. Part 5 is from the report. Not in Lean.

This statement is not in Lean.

*Proof.* The field $\operatorname{cl}(\emptyset)$ is complete and algebraically closed, and it contains $K_0$ (Lemma 9.8.2, part 1). Since $t_1 \notin \operatorname{cl}(\emptyset)$, Lemma 9.8.3, part 1, with $M = \operatorname{cl}(\emptyset)$ and $s = t_1$, gives $\rho < \infty$. The field $\operatorname{cl}(t_2)$ is the closure of $U^{ac}$, and it contains $t_1$. So some $a \in U^{ac}$ has $\nu(t_1 - a) > \rho$.

(1) By Lemma 9.8.3, part 1, $a \notin \operatorname{cl}(\emptyset)$, so $a$ is transcendental over $K_0$. Since $a \in U^{ac}$ and $U^{ac}$ has transcendence degree $1$ over $K_0^{ac}$, we get $K_0(a)^{ac} = U^{ac}$, and $\operatorname{cl}(a) = \operatorname{cl}(t_2)$. The field $\operatorname{cl}(t_2)$ is complete and algebraically closed, and it contains $K_0$ and $t_1$. So it contains $K_0(t_1)^{ac}$ and its closure $\operatorname{cl}(t_1)$.

(2) Lemma 9.8.3, part 2, with $M = \operatorname{cl}(\emptyset)$ and $s = t_1$, gives an isometric isomorphism $\hat\psi$ from the closure of $M(t_1)^{ac}$ onto the closure of $M(a)^{ac}$, with $\hat\psi = \mathrm{id}$ on $M$ and $\hat\psi(t_1) = a$. The closure of $M(t_1)^{ac}$ is $\operatorname{cl}(t_1)$. Indeed it contains $K_0(t_1)^{ac}$, so it contains $\operatorname{cl}(t_1)$. Conversely $M \subseteq \operatorname{cl}(t_1)$, and $\operatorname{cl}(t_1)$ is closed, algebraically closed and contains $t_1$, so it contains the closure of $M(t_1)^{ac}$. In the same way the closure of $M(a)^{ac}$ is $\operatorname{cl}(a) = \operatorname{cl}(t_2)$.

(3) Since $t_1 \in \operatorname{cl}(t_2)$, we have $F \subseteq \operatorname{cl}(t_2)$. So the data are bi-closed if and only if $F \subseteq \operatorname{cl}(t_1)$, and since $F = K_0(t_1, t_2)$, if and only if $t_2 \in \operatorname{cl}(t_1)$. If $t_2 \in \operatorname{cl}(t_1)$, then the argument of part 1 gives $\operatorname{cl}(t_2) \subseteq \operatorname{cl}(t_1)$, and with part 1 the two fields are equal. If they are equal, then $t_2 \in \operatorname{cl}(t_1)$.

(4) The map $\varphi$ is an injective isometric field homomorphism from $\operatorname{cl}(t_2)$ onto $\operatorname{cl}(t_1)$, and $\operatorname{cl}(t_1) \ne \operatorname{cl}(t_2)$ by part 3. Since $\varphi$ is injective, $\varphi^n(\operatorname{cl}(t_2)) \supsetneq \varphi^{n+1}(\operatorname{cl}(t_2))$ for each $n \ge 0$, which is the chain. The element $a$ is transcendental over $K_0$ and algebraic over $U = K_0(t_2)$, so $t_2$ is algebraic over $K_0(a)$. Choose $P = \sum_i c_i(Y)X^i \in K_0[X, Y]$ with $P(t_2, a) = 0$ and $P(X, a) \ne 0$. Apply $\varphi$, which fixes $K_0 \subseteq \operatorname{cl}(\emptyset)$ and maps $a$ to $t_1$. This gives $P(b, t_1) = 0$. Some $c_i(a) \ne 0$, so $c_i \ne 0$ in $K_0[Y]$, and $c_i(t_1) \ne 0$ because $t_1$ is transcendental over $K_0$. So $P(X, t_1) \ne 0$.

(5) Put $b' = \varphi'(t_2)$. The map $\varphi'$ fixes $K_0$ and is injective, and $t_2$ is transcendental over $K_0$, so $b'$ is transcendental over $K_0$. Since $b'$ is algebraic over $K_0(t_1)$, we get $K_0(b')^{ac} = K_0(t_1)^{ac}$. The image $\varphi'(K_0(t_2)^{ac})$ is an algebraically closed field, algebraic over $K_0(b')$, so it is $K_0(b')^{ac}$. The image $\varphi'(\operatorname{cl}(t_2))$ is complete, because $\varphi'$ is isometric, and $\varphi'(K_0(t_2)^{ac})$ is dense in it. So $\varphi'(\operatorname{cl}(t_2))$ is the closure of $K_0(b')^{ac}$, which is $\operatorname{cl}(b') = \operatorname{cl}(t_1)$. Since $\varphi'$ is not surjective, $\operatorname{cl}(t_1) \ne \operatorname{cl}(t_2)$, and part 3 shows that the data are not bi-closed. $\square$

**Remark 9.55.4 ((N1) is an exchange property).** On (O1), (N1) says: for each field of (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$, the element $t_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$ satisfies $t_2 \in \operatorname{cl}(t_1)$. This is the exchange property of the closure operator $u \mapsto \operatorname{cl}(u)$ at the pair $(t_1, t_2)$. By Remark 9.55.2, (N1') is the same property, restricted to the pairs where $\partial_1$ is continuous. The exchange property can fail in general. Temkin [Te] constructs, over complete base fields, an element in the closure of an algebraic closure of the completion of $k(y)$ such that $y$ is not in the corresponding closure for that element (the text after Question 9.11.21). In his construction the derivation on the open side is not bounded (Remark 9.15.20). By Remark 9.15.19, part 3, this is the asymmetry of (O1-K) and (O1-W, disc). So the known failures of exchange have $\partial_1$ discontinuous. They bear on (N1) over (O1-K) and (O1-W, disc), and not on (N1').

Status: a remark of this project from the o1w research notes, checked by the referee report on them. It uses [Te] only as context. Not in Lean.

A henselian good pair on a field of (O1) gives a failure of the exchange property at $(t'_1, t_2)$ inside $F^h$ (Proposition 9.66.13). On (O1-bi) this is the only failure that (TERM) produces. The exchange property for all data of T5-R with $\tau = 1$ is false (Theorem 9.71.8). The open form is (EX-O) of Section 9.66. Whether the exchange property can fail on (O1-bi, cont) is open (Corollary 9.73.6 and the remark after it). On the field of Theorem 9.71.8 exchange fails at $(t_1, t_2)$ with $\partial_1$ not continuous and $\partial_2$ continuous (Theorem 9.71.9, part 5). Whether exchange at $(t_1, t_2)$ can fail on a field of (O1) with $\partial_1$ continuous is the open statement (N1') (Proposition 9.71.2, part 1).

### Part C. Change of generator on the fields of (O1) that are not bi-closed

Proposition 9.19.3 changes the generator $t_2$ to an element $V$ of $A(U)$ on (O2), under FIN at $U$. Its proof uses $\tau(F) = 2$ only to get $F \not\subseteq \operatorname{cl}(t_1)$. So it works on the fields of (O1) that are not bi-closed. We write (N1'$_N$) for the statement: no field of (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$ has $A(U) = N(U)$.

**Theorem 9.55.5 (change of generator on the part of (O1) that is not bi-closed).** Let $F$ lie in (O) with $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$, and let FIN hold at $U$. Then there is $V \in A(U)$, transcendental over $K_0$, with $\operatorname{dist}(V, K_0) < \infty$ and $A(U) = h(K_0(V)) = U^h(V)$. Put $F_V = K_0(t_1, V)$. Then:

1. $F_V \subseteq F^h$, $F \subseteq h(F_V)$, $F_V^h = F^h$, $\hat F_V = \hat F$ and $\tau(F_V) = 1$.
2. $(x, t_1, V)$ are data of T5-R for $F_V$, with $\lambda_1(F_V) = \lambda_1 < \infty$ and $\lambda_2(F_V) \le \operatorname{dist}(V, E^{ac}) < \infty$.
3. $F_V \subseteq \operatorname{cl}(V) = \operatorname{cl}(t_2)$ and $F_V \not\subseteq \operatorname{cl}(t_1)$.
4. M($F_V$) fails, $V$ has algebraic type over $E$, and $F_V$ lies in cell 4 and in (O1) with the data $(x, t_1, V)$, with no swap.
5. $L_V = L(V) = L \cdot A(U) = S_L$, and this field is the closure of $A(U)$. It equals $L$ if and only if $A(U) = N(U)$. Neither $F$ nor $F_V$ lies in (O1-K). The derivation $\partial_1$ of $F_V$ over $K_0(V)$ is continuous if and only if $\partial_1$ of $F$ over $U$ is continuous. So $F$ and $F_V$ lie in the same one of the classes (O1-W, disc) and (O1-W, cont).
6. $A_{F_V}(K_0(V)) = A(U) = h(K_0(V)) = N_{F_V}(K_0(V))$. So side 2 of $F_V$ has $A = N$. Also $t_1$ lies in the completion of $K^*_{K_0(V)}$.

So if FIN holds at $k(x, t_2)$ for each field of (O1) that is not bi-closed, then (N1') is equivalent to (N1'$_N$).

Status: a result of this project from the o1w research notes, checked by the referee report on them, after a repair of part 5, which we apply: $L_V = S_L$, which is $L$ only when $A(U) = N(U)$, and the claim on (O1-K) is proved through Corollary 9.16.4, part 1. The last claim of part 6 uses Theorem 9.17.12, part 4, which no longer needs [Ax70]. Not in Lean.

This statement is not in Lean.

*Proof.* Step 0 (the element $V$). The proof of Lemma 9.18.10, part 1, uses only the data of T5-R, Theorem 9.2.4, Theorem 9.16.2, part 1, and Theorem 4.1.2, and not (O2). Proposition 9.19.5, part 2, records this. With $N = A(U)$, which is finite over $N(U)$ by FIN, it gives $V \in A(U)$, transcendental over $K_0$, with $A(U) = h(K_0(V))$ and $\operatorname{dist}(V, K_0) < \infty$. Then $t_2 \in U^h \subseteq h(K_0(V))$. Step 0 of the proof of Proposition 9.19.3 gives $K_0(V)^{ac} = U^{ac}$ and $A(U) = U^h(V)$. From now on we use only these facts: $V \in F^h$, $V$ is transcendental over $K_0$, and $t_2 \in h(K_0(V))$. FIN enters only through Step 0.

(1) The proof of Proposition 9.19.3, part 1, uses only the three facts of Step 0, and it gives the first four claims. Remark 9.19.2 gives $\tau(F_V) = \tau(F) = 1$.

(2) The proof of Proposition 9.19.3, part 2, gives clauses 1 to 4 of Definition 9.1.1 for $(x, t_1, V)$, since it needs only $F_V \subseteq F^h$ and the transcendence of $t_1$ over $U^{ac} = K_0(V)^{ac}$. The number $\lambda_1$ does not change, and it is finite by Theorem 9.10.16, part 3. That proof uses $\tau(F) = 2$ only to get $F \not\subseteq \operatorname{cl}(t_1)$, which is our hypothesis. So Lemma 9.11.8 with $B = E$ and $\eta = V$, where $F \subseteq h(E(V))$ by part 1, gives $\operatorname{dist}(V, E^{ac}) < \infty$, and $\lambda_2(F_V) = \sup\nu(V - E) \le \operatorname{dist}(V, E^{ac})$.

(3) Since $K_0(V)^{ac} = U^{ac}$, we have $\operatorname{cl}(V) = \operatorname{cl}(t_2)$. The field $F^h$ is algebraic over $F \subseteq \operatorname{cl}(t_2)$, and $\operatorname{cl}(t_2)$ is algebraically closed, so $F_V \subseteq F^h \subseteq \operatorname{cl}(t_2)$. Suppose that $F_V \subseteq \operatorname{cl}(t_1)$. Then $F^h = F_V^h \subseteq \operatorname{cl}(t_1)$, since $\operatorname{cl}(t_1)$ is algebraically closed, and $F \subseteq \operatorname{cl}(t_1)$. This is false.

(4) Suppose that M($F_V$) holds. Then $(E, V)$ is a datum of Theorem 9.4.6 for $F$: $k \subseteq E \subseteq F$, $V \in F^h$, $F \subseteq h(E(V))$, M($E(V)$) is M($F_V$), and $\operatorname{dist}(V, E^{ac}) < \infty$ by part 2. This is against condition 3 of Definition 9.10.15 for $F$. So M($F_V$) fails. The element $V$ is transcendental over $E$, and $F_V/E$ is immediate, so $\nu(V - E)$ has no largest element (Lemma 9.2.2, part 1). Since $\lambda_2(F_V) < \infty$, $V$ is not dense over $E$, so its type over $E$ is transcendental or algebraic (Definition 3.58.2). If it were transcendental, Lemma 3.58.4 and Theorem 3.58.7, with M($E$) from Proposition 9.3.2, would give M($E(V)$) = M($F_V$), as in the proof of Corollary 9.19.4 and of Proposition 9.19.3, part 4. So $V$ has algebraic type over $E$. The paragraph of Section 9.1 on the algebraic type then gives Setting S in the main case for $(x, t_1, V)$, as in the proof of Proposition 9.19.3, part 4. By Proposition 9.20.5, part 4, $F_V$ lies in cell 3 or in cell 4. In cell 3 there is a good pair, and Corollary 3.59.11 would give M($F_V$). So $F_V$ lies in cell 4. Since M($F_V$) fails, Corollary 9.46.4, part 1, puts $F_V$ in (O). With $\tau(F_V) = 1$ and $F_V \subseteq \operatorname{cl}(V)$, the field $F_V$ lies in (O1) with the data $(x, t_1, V)$.

(5) The field $L_V$ is the closure of $K_0(V)$. It contains $h(K_0(V))$ (Lemma 9.8.2, part 4), so it contains $t_2$ and $L$. It contains $V$, so it contains $L(V)$. The field $U^h$ lies in $L$ (Lemma 9.8.2, part 4), so $A(U) = U^h(V) \subseteq L(V)$, and $L(V) = L \cdot A(U)$. By Theorem 9.16.2, part 2, $L \cdot A(U) = S_L$. The element $V$ is algebraic over $U \subseteq L$, so $L(V)$ is finite over the complete field $L$, hence complete. It contains $K_0(V)$, so $L_V \subseteq L(V)$. So $L_V = L(V) = S_L$. The closure of $A(U)$ contains $L$ and $A(U)$, so it contains $S_L$; and $S_L$ is complete and contains $A(U)$. So $S_L$ is the closure of $A(U)$. By Theorem 9.16.2, part 3, $[S_L : L] = [A(U) : N(U)]$, so $S_L = L$ if and only if $A(U) = N(U)$.

FIN holds at $U$, so $F$ is not in (O1-K) by Corollary 9.16.4, part 1. By part 6 below, FIN holds at $K_0(V)$ for the data $(x, t_1, V)$, so $F_V$ is not in (O1-K) by the same corollary. So both lie in (O1-W).

For the continuity, by Lemma 9.11.11, part 1, for both data, it is enough to show $\hat F^p(x, V) = \hat F^p(x, t_2)$. The element $V$ is separable algebraic over $N(U)$ (Theorem 9.16.2, part 1), and $N(U)$ is separable over $U$, so $V$ is separable algebraic over $U$. So $V \in U(V^p)$, and $U(V^p) \subseteq \hat F^p(x, t_2)$, because $U = k(x, t_2)$ and $k = k^p \subseteq \hat F^p$. The element $t_2 \in h(K_0(V))$ is separable algebraic over $K_0(V)$, since a henselization is a separable algebraic extension. So $t_2 \in K_0(V)(t_2^p) \subseteq \hat F^p(x, V)$. So the two fields are equal, and $\partial_1$ is continuous for $F_V$ if and only if it is for $F$.

(6) By Step 0 and part 1, $A_{F_V}(K_0(V)) = K_0(V)^{ac} \cap F_V^h = U^{ac} \cap F^h = A(U) = h(K_0(V))$, and $N_{F_V}(K_0(V)) = h(K_0(V))$ by definition. The data $(x, t_1, V)$ are data of T5-R by part 2, $F_V$ lies in (O1) by part 4, and $F_V \subseteq \operatorname{cl}(V)$. So Theorem 9.17.12, part 4, applies to these data, and it gives the last claim.

For the last sentence, (N1') implies (N1'$_N$). Conversely, let $F$ lie in (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$, and let FIN hold at $U$. By parts 3 to 6, $F_V$ lies in (O1-W, cont), $F_V \not\subseteq \operatorname{cl}(t_1)$, and $A = N$ on side 2 of $F_V$. So a counterexample to (N1') gives a counterexample to (N1'$_N$). $\square$

*What the change does not give.* On (O2), Corollary 9.19.6 changes both generators at once. On the part of (O1) that is not bi-closed, the change on side 1 is not available. A change $t_1 \to W$ with $W \in A(E)$ under FIN at $E$ would need Theorem 9.4.6 at the base $K_0(V)$, with $\operatorname{dist}(W, K_0(V)^{ac}) = \operatorname{dist}(W, U^{ac}) < \infty$. But $W \in A(E) \subseteq \operatorname{cl}(t_1) \subseteq \operatorname{cl}(t_2) = \operatorname{cl}(V)$, so this distance is $\infty$ (Lemma 9.8.2, part 3). So the step "M($F_{W,V}$) gives M($F_V$)" of Corollary 9.19.6 fails here. Corollary 9.11.9, part 1, with $B = K_0(V)$ and $\eta = W$, would only give $F_V \subseteq \operatorname{cl}(V)$, which is true, so it gives no contradiction.

The next corollary weakens the hypothesis of Theorem 9.46.5, part 4. The proof of that part needs FIN only on the fields of (O1) that are not bi-closed: (N1) concerns only these fields, and the emptiness of (O1-K) and of (O1-W, disc) is used only on them.

**Corollary 9.55.6 (FIN only off the bi-closed fields).** Assume that FIN holds at $k(x, t_2)$ for each data of T5-R whose field lies in (O1) and whose data are not bi-closed.

1. No field of (O1-K) has $F \not\subseteq \operatorname{cl}(t_1)$.
2. No field of (O1-W, disc) has $F \not\subseteq \operatorname{cl}(t_1)$.
3. (N1) is equivalent to (N1').
4. (N1') is equivalent to (N1'$_N$).

So the equivalence of Theorem 9.46.5, part 4, holds under this weaker hypothesis, and (N1) is equivalent to (N1'$_N$).

Status: a result of this project from the o1w research notes, checked by the referee report on them. No part needs outside input. Earlier versions proved part 2 through Corollary 9.15.18, part 1, relative to [KT18, Lemma 2.4]. Section 9.104 refutes the direction of that lemma that this proof used. The proof below uses Section 9.103 instead: the fields of part 2 have $\delta(F) = 1$ (Remark 9.103.12), and Corollary 9.103.16, part 1, applies. Part 3 uses only parts 1 and 2, on data that are not bi-closed. The emptiness of the bi-closed part of (O1-W, disc) under FIN, which Theorem 9.46.5, part 4, also states, is not a part of this corollary. It holds at $\delta(F) = 1$ (Corollary 9.103.16, part 1), and it is open at $\delta(F) = 2$. Not in Lean. Since (N1') holds (Corollary 9.93.9, part 5), part 3 gives (N1) under the hypothesis (Corollary 9.93.11, part 3).

This statement is not in Lean.

*Proof.* (1) FIN fails at $k(x, t_2)$ on each field of (O1-K), with no outside input (Corollary 9.16.4, part 1).

(2) Let $F$ lie in (O1-W, disc) with $F \not\subseteq \operatorname{cl}(t_1)$. Then $\tau(F) = 1$, so $\delta(F) = 1$ by Remark 9.103.12. By Corollary 9.103.16, part 1, FIN fails at $k(x, t_2)$, with no outside input. The data are not bi-closed, so this contradicts the hypothesis.

(3) Let $F$ lie in (O) with $\tau(F) = 1$ and data that are not bi-closed. By Theorem 9.11.10, parts 3 and 5, after a swap if needed, $F$ lies in (O1) with $F \not\subseteq \operatorname{cl}(t_1)$, and its data are still not bi-closed. By parts 1 and 2, $F$ lies in (O1-W, cont). So a counterexample to (N1) gives a counterexample to (N1'). The converse is clear: a field of (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$ has $\tau(F) = 1$ and data that are not bi-closed.

(4) This is the last sentence of Theorem 9.55.5. $\square$

### Part D. The discontinuous part

The density of $S_L$ in $\hat F$ forces $\partial_1$ to be discontinuous (Proposition 9.16.10, part 1). The converse is false in general (Section 9.104). The field $A(U)$ lies inside $F^h$, and it is the field that FIN is about. The next proposition puts the density on $A(U)$.

**Proposition 9.55.7 (the density of $A(U)$ and the discontinuous part).** Assume the data of T5-R.

1. If $A(U)$ is dense in $\hat F$, then $\partial_1$ is not continuous.
2. If $\partial_1$ is not continuous, then $A(U)$ is dense in $\hat F$. This is false in general, and true when $\delta(F) = 1$ (see the correction below).
3. (O1-W, disc) contains each field of (O1-W) in which $A(U)$ is dense. Among the fields of (O1-W) with $\delta(F) = 1$, (O1-W, disc) is exactly the set of these fields.
4. If (O1-W, disc) is empty (Question 9.13.13, part 2), then $t_1$ is Krasner approximable over $L$ for each field of (O1) in which $A(U)$ is dense. Conversely, if $t_1$ is Krasner approximable over $L$ for each field of (O1) in which $A(U)$ is dense, then (O1-W, disc) has no field with $\delta(F) = 1$.

Status: a result of this project from the o1w research notes, checked by the referee report on them, after repairs of citations and labels, which we apply. Parts 1 and 4, in the direction stated first, need no outside input. Part 2 is false in general (see the correction). Part 2 at $\delta(F) = 1$, the equality in part 3 and the converse in part 4 need no outside input, by Corollary 9.103.11. At $\delta(F) = 2$ the equality in part 3 and the full converse in part 4 (that (O1-W, disc) is empty) are open. Not in Lean.

*Correction.* Part 2 is false. Section 9.104 gives a counterexample: the field $F_\pi$ of Setting 9.80.11 with $q_n = p$, with the data in the order $(t_2, t_1)$. These are data of T5-R, and $\delta(F_\pi) = 2$. In this order the derivation $d/dt_2$ over $K_0(t_1)$ is not continuous, but the closure of $A(K_0(t_1))$ is $L_{t_1}$, which is not dense in $\hat F_\pi$. The proof of part 2 fails at its first step. It uses Theorem 9.15.17, part 5, in the direction "not continuous implies $S_L$ dense". This direction rests on the forward direction of [KT18, Lemma 2.4(b)], and Section 9.104 refutes that direction in characteristic $p$. Part 2 holds with no outside input when $\delta(F) = 1$ (Corollary 9.103.11). Parts 3 and 4 use part 2 only in the equality of part 3 and in the converse of part 4. These are open at $\delta(F) = 2$, and not refuted, because it is not known whether $F_\pi$ lies in (O).

This statement is not in Lean.

*Proof.* (1) By Theorem 9.16.2, part 2, $A(U) \subseteq S_L$, so $S_L$ is dense in $\hat F$. If $\partial_1$ were bounded, Proposition 9.16.10, part 1, would show that $S_L$ is not dense. So $\partial_1$ is not bounded, and it is not continuous (Lemma 9.11.2, part 1). This is the corrected general claim of Proposition 9.25.38 with $u = t_2$ and $t = t_1$.

(2) When $\delta(F) = 1$, this is Corollary 9.103.11. The earlier proof follows. It is not valid in general, because its first step is the direction of Theorem 9.15.17, part 5, that Section 9.104 refutes (see the correction). By Theorem 9.15.17, part 5, $S_L$ is dense in $\hat F$. Let $\hat A$ be the closure of $A(U)$ in $\hat F$. It is a field. It contains $U$, so it contains the closure $L$ of $U$. It contains $A(U)$. So it contains $L \cdot A(U) = S_L$ (Theorem 9.16.2, part 2), and hence the closure of $S_L$, which is $\hat F$.

(3) The inclusion is part 1, and the equality is part 2 at $\delta(F) = 1$ (Corollary 9.103.11).

(4) Let (O1-W, disc) be empty, and let $F$ lie in (O1) with $A(U)$ dense. By part 1, $\partial_1$ is not continuous. So $F$ is not in (O1-W, cont), nor in (O1-W, disc), which is empty. So $F$ lies in (O1-K), and $t_1$ is Krasner approximable over $L$. Conversely, let the statement on (O1) hold, and let $F$ lie in (O1-W, disc) with $\delta(F) = 1$. By Corollary 9.103.11, $A(U)$ is dense, so $t_1$ is Krasner approximable over $L$, and $F$ lies in (O1-K). This is against $F \in$ (O1-W). So (O1-W, disc) has no field with $\delta(F) = 1$. $\square$

On (O1-K), $S_L$ is dense with no outside input (Proposition 9.11.14, part 1), and the argument of part 2 then shows that $A(U)$ is dense. So on (O1-K) the element $t_1$ is a limit of elements of $A(U)$ with no outside input. On (O1-W, disc) it is so when $\delta(F) = 1$ (Corollary 9.103.11), and this is open when $\delta(F) = 2$. The two classes differ in whether some of these approximants are Krasner approximants (Corollary 9.13.11, part 3).

Under FIN the question of part 4 becomes a question about one complete field. Write (LOC) for the following statement.

(LOC) Let $L' \subseteq \mathbb{M}$ be a complete subfield with $K_0 \subseteq L'$, let $t \in \mathbb{M}$ be transcendental over $L'$, and let $N$ be the closure of $L'(t)$. Let each element of $N$ that is separable algebraic over $L'$ lie in $L'$. Then $t$ is not in the closure of $L'(t^p)$.

*Correction.* The statement (LOC) is false. Section 9.104 gives a counterexample: the field $F_\pi$ of Setting 9.80.11 with $q_n = p$, with the data in the order $(t_2, t_1)$, $L' = L_{t_1}$, $t = t_2$ and $N = \hat F_\pi$. The element $t_2$ is transcendental over $L_{t_1}$, and the closure of $L_{t_1}(t_2)$ is $\hat F_\pi$. The elements of $\hat F_\pi$ that are separable algebraic over $L_{t_1}$ lie in $L_{t_1}$. The derivation $d/dt_2$ is not continuous, so Lemma 9.13.6, part 3, applied to the data in this order, puts $t_2$ in the closure of $L_{t_1}(t_2^p)$. Also $t_2$ lies in $\operatorname{cl}(t_1)$, which is the closure of $L_{t_1}^{ac}$ (Proposition 9.80.12, part 1). So (LOC) is false also with the extra hypothesis that $t$ lies in the closure of $L'^{ac}$. The special case (LOC*) of Section 9.102 fails on the same data (Theorem 9.102.25 and Corollary 9.102.26).

**Remark 9.55.8 (the discontinuous part under FIN reduces to (LOC)).** Let $F$ lie in (O1), let $\partial_1$ be not continuous, and let FIN hold at $U$. Put $L' = S_L$. Then:

1. $L' = L \cdot A(U)$ is finite and separable over $L$. It is complete, and each element of $\hat F$ that is separable algebraic over $L'$ lies in $L'$.
2. $\hat F$ is the closure of $L'(t_1)$. The element $t_1$ is transcendental over $L'$. It lies in the closure of $L'^{ac}$, which is $\operatorname{cl}(t_2)$, and in the closure of $L'(t_1^p)$.

So (LOC), with $t = t_1$, excludes $F$. Hence (LOC) implies that FIN at $U$ keeps each field of (O1) out of (O1-W, disc). This implication stays true, but (LOC) is false (Section 9.104), so it gives no result. The proof below also shows that the forward direction of [KT18, Lemma 2.4(b)] implies (LOC). This implication also stays true, but both sides are false (Section 9.104).

Status: a remark of this project from the o1w research notes, checked by the referee report on them. The reduction needs no outside input. The statement (LOC) is false (Section 9.104), so the reduction gives no result. Not in Lean.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.16.2, $S_L = L \cdot A(U)$, $A(U)$ is separable over $N(U)$, and $[S_L : L] = [A(U) : N(U)]$, which is finite by FIN. Each element of $S_L$ is separable algebraic over $L$, so $L'/L$ is finite and separable. A finite extension of a complete field of rank one is complete. Let $y \in \hat F$ be separable algebraic over $L'$. Since $L'/L$ is separable, $y$ is separable algebraic over $L$, so $y \in S_L = L'$.

(2) We have $F = K_0(t_1, t_2) \subseteq L(t_1) \subseteq L'(t_1) \subseteq \hat F$, so the closure of $L'(t_1)$ is $\hat F$. The element $t_1$ is transcendental over $L$ (Corollary 9.13.11, part 2), so it is transcendental over the algebraic extension $L'$ of $L$. The field $L'$ lies in $\hat F \subseteq \operatorname{cl}(t_2)$, and $\operatorname{cl}(t_2)$ is closed and algebraically closed, so the closure of $L'^{ac}$ lies in $\operatorname{cl}(t_2)$. It contains $K_0(t_2)^{ac}$, so it is $\operatorname{cl}(t_2)$, and it contains $t_1$. Since $\partial_1$ is not continuous, Lemma 9.13.6, part 3, puts $t_1$ in the closure of $L(t_1^p)$, which lies in the closure of $L'(t_1^p)$. So $F$, with $L'$ and $t = t_1$, contradicts (LOC).

The next argument derives (LOC) from Theorem 9.15.17, part 3. That part rests on the forward direction of [KT18, Lemma 2.4(b)], which Section 9.104 refutes. So the argument shows only that this direction implies (LOC). Let $L'$, $t$ and $N$ be as there, and let $D$ be the derivation of $L'(t)$ over $L'$ with $Dt = 1$. The local setting of Section 9.15 needs only a complete subfield with a nontrivial valuation and a transcendental element. The set of elements of $N$ that are separable algebraic over $L'$ is $L'$, which is closed and does not contain $t$, so it is not dense in $N$. By Theorem 9.15.17, part 3, $D$ is bounded. By Lemma 9.11.2, part 2, it extends to a continuous derivation of $N$. The extension vanishes on $L'(t^p)$ and on its closure, and $D(t) = 1$. So $t$ is not in the closure of $L'(t^p)$. $\square$

So with FIN at $U$ the reduction gains a local statement, but this statement is false. Under FIN at $U$, (O1-W, disc) has no field with $\delta(F) = 1$ (Corollary 9.103.16, part 1). Whether it has a field with $\delta(F) = 2$ is open.

Section 9.102 removes the FIN hypothesis from this reduction. Without FIN, (LOC) still implies Proposition 9.55.7, part 2, for all data of T5-R, and a special case (LOC*) of (LOC) is equivalent to it (Theorem 9.102.25 and Corollary 9.102.26). Section 9.104 shows that (LOC*), (LOC) and Proposition 9.55.7, part 2, are false.

### What stays open

1. (N1'), in the form of an exchange question: let $F$ be data of T5-R in cell 4 with $t_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$ and $\partial_1$ continuous; is $t_2 \in \operatorname{cl}(t_1)$? Under FIN at $U$ one may assume $A(U) = N(U)$ (Theorem 9.55.5), and then $t_1$ lies in the completion of $K^*$ (Theorem 9.17.12, part 4). Each tool of this handbook that detects bi-closedness goes through a derivation, the $p$-degree, a datum of Theorem 9.4.6 or (C). By Remark 9.55.2 the first two do not see the difference, and the last two are absent on (O) by definition. Section 9.93 answers this question: yes (Corollary 9.93.9, part 5).
2. Whether (O1-W, disc) is empty (Question 9.13.13, part 2), in the form of Proposition 9.55.7, part 4: does each field of (O1) in which $A(U)$ is dense have $t_1$ Krasner approximable over $L$? No candidate field is known. Section 9.101 shows that on (O1-W) no generator of $F$ over $k(x, t_2)$ is Krasner approximable over any field between $k(x, t_2)$ and $L$ (Theorem 9.101.13), and it reduces M on (O1-W, disc) to (N1) and M on a class R_bi of bi-closed fields (Corollary 9.101.27).
3. An elementary proof of (LOC), with or without the hypothesis that $t$ lies in the closure of $L'^{ac}$. Section 9.104 settles this item: (LOC) is false, also with this hypothesis.
4. FIN at $k(x, t_2)$ on the fields of (O1) that are not bi-closed. The fields of (O1-W, cont) are bi-closed (Corollary 9.93.10, part 1), so this concerns only (O1-K) and (O1-W, disc). FIN at $k(x, t_2)$ fails on each field of (O1-W, disc) with $F \not\subseteq \operatorname{cl}(t_1)$, with no outside input (Remark 9.103.12 and Corollary 9.103.16, part 1). So the hypothesis of Corollary 9.55.6 is equivalent to (N1) (Section 9.101, Part B). Whether FIN fails on the bi-closed fields of (O1-W, disc) with $\delta(F) = 2$ (Corollary 9.101.7, part 2) is open, and this equivalence does not need it.
5. Whether FIN at $k(x, t_2)$ implies (N1'). FIN is not known to be a sufficient condition for (N1'). As a heuristic remark only: we know no invariant that rules out FIN on a counterexample to (N1'). Section 9.93 settles this item: (N1') holds with no hypothesis (Corollary 9.93.9, part 5).
6. Question 9.25.41, with its corrected last sentence.

### Exercises

1. Let $B$ be a field of characteristic $p$, and let $a \notin B$ with $a^p \in B$. Show that $X^p - a^p$ is irreducible over $B$. *Hint:* over $B(a)$ it is $(X - a)^p$. A monic factor in $B[X]$ of degree $j$ with $0 < j < p$ is $(X - a)^j$, and its coefficient of $X^{j-1}$ is $-ja$.
2. Let $D$ be a derivation of a subfield $F'$ of $\mathbb{M}$, bounded with the constant $C$, and let $F_0 \subseteq F'$ be a subfield with $D(F_0) \subseteq F_0$. Show that the restriction of $D$ to $F_0$ is bounded with the constant $C$. Use it to finish the first proof of Example 9.55.1, part 3. *Hint:* the inequality $\nu(Dy) \ge \nu(y) - C$ holds for each $y \in F'$.
3. Let $F$ be data of T5-R. Show that the set of elements of $\hat F$ that are separable algebraic over $U$ is $A(U)$. *Hint:* Fact A of Section 9.16 for $H = F^h$, and Theorem 9.16.2, part 1.
4. Keep the setting of Remark 9.55.8. Let $t_1$ be Krasner approximable over $L$. Show that it is Krasner approximable over $L'$. *Hint:* for $a$ separable algebraic over $L$, the $L'$-conjugates of $a$ are among its $L$-conjugates, so $\kappa_{L'}(a) \le \kappa_L(a)$.
5. Let $M \subseteq \mathbb{M}$ be a closed subfield, and let $s \in \mathbb{M} \setminus M$. Show that $\operatorname{dist}(s, M) < \infty$. *Hint:* if the distance is $\infty$, then $s$ is a limit of elements of $M$.
6. In Example 9.55.1, show directly that $t_2 \notin L_{t_1}$ from $\hat F = L_{t_1}(t_2)$ and the inseparability of $F$ over $L_{t_1}$. Then explain why the proof of the old general claim of Proposition 9.25.38 does not apply to this datum. *Hint:* the proof needs $t_2$ in the closure of $E$ in $\hat F$, which is $L_{t_1}$.
7. In Proposition 9.55.3, part 4, show that $\varphi^n(\operatorname{cl}(t_2)) \supsetneq \varphi^{n+1}(\operatorname{cl}(t_2))$ for each $n \ge 0$. *Hint:* apply the injective map $\varphi^n$ to $\operatorname{cl}(t_2) \supsetneq \operatorname{cl}(t_1) = \varphi(\operatorname{cl}(t_2))$.

### What this section does not prove

1. It does not prove (N1') or (N1'$_N$), and it does not decide whether some field of (O1-W, cont) has $F \not\subseteq \operatorname{cl}(t_1)$. Section 9.93 proves (N1'), so no such field exists.
2. It does not decide whether (O1-W, disc) or (O1-K) is empty. It does not decide (LOC); Section 9.104 shows that (LOC) is false.
3. It does not prove FIN on any class of fields, and it does not give a change of generator on side 1 for the fields of (O1) that are not bi-closed.
4. It does not prove M on any field of (O). Target T5 stays open.

### The next step

By Corollary 9.55.6 and Theorem 9.55.5, under FIN on the fields of (O1) that are not bi-closed, (N1) is the statement (N1'$_N$) about fields with $A(U) = N(U)$. On these fields Theorem 9.17.12, part 4, describes $t_1$ as an element of the completion of $K^*$. The next step is to test (N1'$_N$) against this description: to decide whether an element of the completion of $K^*$ with $\partial_1$ continuous can have $t_2 \notin \operatorname{cl}(t_1)$. Section 9.93 proves (N1') directly (Corollary 9.93.9, part 5). So this step is no longer needed for (N1').

### Status

- Example 9.55.1, Propositions 9.55.3 and 9.55.7, Theorem 9.55.5 and Corollary 9.55.6 are results of this project from the o1w research notes, checked by the referee report on them. Remarks 9.55.2, 9.55.4 and 9.55.8 are remarks from the same notes, checked by the same report.
- The section applies every repair of the report: the corrected Proposition 9.25.38 and Question 9.25.41 (Part A), the citations in Remark 9.55.2, the converse in Proposition 9.55.3, part 5, the form $L_V = S_L$ in Theorem 9.55.5, part 5, the citations and the split of the outside input in Proposition 9.55.7, and the labels in Remark 9.55.8.
- The correction of Proposition 9.25.38 and Question 9.25.41 comes from the notes and the report. The report found the second defect of Proposition 9.25.38, the sentence on both derivations.
- No statement of this section rests on [KT18, Lemma 2.4]. Corollary 9.55.6, parts 2 and 3, need no outside input (Remark 9.103.12 and Corollary 9.103.16, part 1). Proposition 9.55.7, part 2, is false in general and true when $\delta(F) = 1$ (Corollary 9.103.11). The equality in part 3 and the converse in part 4 hold when $\delta(F) = 1$ and are open when $\delta(F) = 2$. The statement (LOC) is false (Section 9.104), and the reduction of Remark 9.55.8 stays true but gives no result. Remark 9.55.2, part 7, and Theorem 9.55.5, part 6, no longer need [Ax70]: they use Proposition 9.17.17 and Theorem 9.17.12, part 4, which now have proofs without [Ax70].
- Left out: the open exchange question of the notes, which appears here only as item 1 of What stays open; a heuristic series for a counterexample to (N1'); a summary of what Corollary 9.15.18 and Corollary 9.16.4 give on (O1-W, disc), which is already in Section 9.15 and 9.16; a status list for the discontinuous part; the restatements of the plan of the project; and an unproved bound on the degrees of the approximants of $t_1$.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is that the closure of $U$ and the closure of $U^{ac}$ are very different fields, and that a bounded derivation sees only the first, through the separable algebraic elements over it. The second is that bi-closedness is an exchange property of the operator $u \mapsto \operatorname{cl}(u)$, and that under FIN the change of generator of Section 9.19 works on the part of (O1) where exchange may fail.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used the Theorem on p. 417 through Proposition 9.17.17 in Remark 9.55.2, part 7, and through Theorem 9.17.12, part 4, in Theorem 9.55.5, part 6. Section 9.17 now proves both results without it.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Earlier versions used Lemma 2.4, through Theorem 9.15.17, parts 3 and 5, and Corollary 9.15.18, in Corollary 9.55.6, Proposition 9.55.7 and Remark 9.55.8. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true). No statement of this section now rests on [KT18].
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter V, Section 6, for the separability criterion $B(w) = B(w^p)$ and for purely inseparable extensions of degree $p$.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: only as context, in Remark 9.55.4. No result of [Te] is used in a proof.
