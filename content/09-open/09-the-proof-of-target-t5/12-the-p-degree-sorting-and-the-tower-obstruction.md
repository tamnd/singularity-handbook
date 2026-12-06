---
title: "The $p$-degree sorting of the class (O) and the obstruction to towers"
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The $p$-degree sorting of the class (O) and the obstruction to towers

Section 9.11 states the open part of cell 4 as three classes (O2), (O1-K) and (O1-W) (Theorem 9.11.17). It also relates the continuity of the derivations $\partial_1$ and $\partial_2$ to the $p$-degree $[\hat F : \hat F^p]$ (Lemma 9.11.11). This section connects the two descriptions. The tool is a bound that the chapter already has: the derivation $d/dt$ over a base $B$ is bounded when $t$ has a finite distance to $B^{ac}$ (Lemma 9.4.2). With it we show that a discontinuous $\partial_1$ forces $F \subseteq \operatorname{cl}(t_2)$ (Proposition 9.12.1). Then $\tau(F) = 2$ forces the full $p$-degree $p^{m+2}$ (Theorem 9.12.2), and the $p$-degree sorts the three classes (Corollary 9.12.3). The field $F_*$ of Section 9.8 has the $2$-degree $2^4$ (Example 9.12.5). In the second part we ask how $\partial_1$ can be discontinuous. The simplest way is $t_1 \in \hat F^p$. We give two obstructions (Theorem 9.12.7). First, $t_1 \in \hat F^p$ forces $K_0^p(t_1)/K_0^p$ to be immediate. Second, a tower of additive equations $s_n^q - \pi s_n = s_{n-1}$, which is the mechanism of Temkin [Te], cannot lie in a field with the value group $\mathbb{Z}^m$ unless an exact cancellation occurs at every level. A field built with such a tower over $K_0 = k(u_1, u_2)$ shows the obstruction at work: it has the pattern $F \subseteq \operatorname{cl}(t_2)$, $F \not\subseteq \operatorname{cl}(t_1)$ of Temkin, and it is not immediate over $K_0$ (Example 9.12.8). We end with the next target, a field of (O) with $t_1 \in \hat F^p(x, t_2) \setminus \hat F^p$ (Question 9.12.10). We do not prove M on (O), and we do not decide whether (O) is empty. No statement of this section is in Lean.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and assume $\lambda_2 < \infty$, the hypothesis of T5-R. Then $m \ge 2$. We keep the notation of Sections 9.8, 9.10 and 9.11: the big field $\mathbb{M}$, the closures $\operatorname{cl}(S)$, the closures $L_u$ of $K_0(u)$ in $\mathbb{M}$, the invariant $\tau(F)$, condition (C), the class (O) of Definition 9.10.15, the number $\kappa_L(a)$ of Krasner's lemma, the derivations $\partial_1$ and $\partial_2$ of $F$, and the three classes (O2), (O1-K) and (O1-W) of Theorem 9.11.17. For a subfield $B$ of $\mathbb{M}$ we write $B^{ac}$ for its algebraic closure in $\mathbb{M}$.

A derivation $D$ of a subfield $F'$ of $\mathbb{M}$ is *bounded with the constant $C$* if $\nu(Dy) \ge \nu(y) - C$ for each $y \in F'$. If $K_0 \subseteq F'$, then $D$ is continuous if and only if it is bounded with some constant (Lemma 9.11.2, part 1).

The $p$-degree of $\hat F$ takes one of three values. By Theorem 9.11.3, part 1, $\hat F = \hat F^p(x, t_1, t_2)$. By Lemma 9.8.19, $[\hat F^p(x) : \hat F^p] = p^m$. The $p$-th powers of $t_1$ and $t_2$ lie in $\hat F^p$, so the adjunction of $t_1$ and then of $t_2$ multiplies the degree by $1$ or by $p$ each time. Hence $[\hat F : \hat F^p] \in \{p^m, p^{m+1}, p^{m+2}\}$. Lemma 9.11.11 tells which value occurs: $\partial_1$ is continuous if and only if $t_1 \notin \hat F^p(x, t_2)$, $\partial_2$ is continuous if and only if $t_2 \notin \hat F^p(x, t_1)$, and the $p$-degree is $p^{m+2}$ if and only if both are continuous.

We use these results of other sections by number.

- Lemma 9.4.2 (the Hasse bound in one direction): if $\eta$ is transcendental over a field $B$ and $\Lambda = \sup_{a \in B^{ac}}\nu(\eta - a) < \infty$, then $\nu(\partial^{[l]}y) \ge \nu(y) - l\Lambda$ for each $y \in B(\eta)$. For $l = 1$, $\partial^{[1]}$ is the derivation $d/d\eta$ of $B(\eta)$ over $B$.
- Lemma 9.8.2 (closures), Lemma 9.8.5 (two generators), Proposition 9.8.6 ($\tau$ is never $0$), Lemma 9.8.13 (the coefficient lemma), Theorem 9.8.15 (the field $F_*$), Lemma 9.8.19 ($x$ is $p$-independent) and Proposition 9.8.20 (a $p$-degree test).
- Lemma 9.10.1 (the derivation of $L_V$), Theorem 9.10.16 (the reduction of cell 4).
- Lemma 9.11.1 (Krasner absorption), Lemma 9.11.2 (continuous derivations), Theorem 9.11.3, part 1, Example 9.11.5, Theorem 9.11.10 (the swap symmetry), Lemma 9.11.11 (continuity and the $p$-degree), Proposition 9.11.14 (Krasner absorption and the relative degree) and Theorem 9.11.17 (what stays open in cell 4).

### Discontinuity and closure

Lemma 9.11.11 translates the $p$-degree into the continuity of $\partial_1$ and $\partial_2$. The invariant $\tau(F)$ is defined by closures. To compare the two, we need a link between continuity and closure. The Hasse bound of Lemma 9.4.2 gives it. If $t_1$ has a finite distance to the algebraic closure of $K_0(t_2)$, then $d/dt_1$ is bounded. So a derivation that is not bounded forces $t_1$ into the closure. We state this without the data of T5-R, because Example 9.12.8 uses it for a field that is not a datum.

**Proposition 9.12.1 (discontinuity forces closure).** Let $\mathbb{M}$ be a field of characteristic $p$ with a valuation $\nu$ of rank one, complete and algebraically closed. Let $k \subseteq \mathbb{M}$ be a subfield, let $x \in \mathbb{M}^m$, put $K_0 = k(x)$, and define $\operatorname{cl}(S)$ as in Definition 9.8.1. Let $t_1, t_2 \in \mathbb{M}$ with $t_1$ transcendental over $K_0(t_2)$. Put $F = K_0(t_1, t_2)$, let $\hat F$ be the closure of $F$ in $\mathbb{M}$, and let $\partial_1$ be the derivation of $F$ over $K_0(t_2)$ with $\partial_1t_1 = 1$.

1. Let $\delta = \operatorname{dist}(t_1, K_0(t_2)^{ac})$. If $\delta < \infty$, then $\partial_1$ is bounded with the constant $\delta$.
2. If $\partial_1$ is not bounded, then $t_1 \in \operatorname{cl}(t_2)$ and $F \subseteq \operatorname{cl}(t_2)$.
3. If $t_1 \in \hat F^p(x, t_2)$, then $\partial_1$ is not bounded. This holds in particular if $t_1 \in \hat F^p$.
4. If $t_1 \in \hat F^p(x, t_2)$, then $F \subseteq \operatorname{cl}(t_2)$.

The same holds with $t_1$ and $t_2$ exchanged, if $t_2$ is transcendental over $K_0(t_1)$.

Status: a result of this project. The proof is elementary, with the cited input of Lemma 9.4.2, Lemma 9.8.2 and Lemma 9.11.2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $B = K_0(t_2)$. Then $F = B(t_1)$, and $t_1$ is transcendental over $B$, so $\partial_1$ is the derivation $d/dt_1$ of $B(t_1)$ over $B$.

(1) Apply Lemma 9.4.2 with this $B$, with $\eta = t_1$, with $l = 1$, and with the restriction of $\nu$ to $B^{ac}(t_1) \subseteq \mathbb{M}$ as the extension $\bar\nu$. The number $\Lambda$ of Lemma 9.4.2 is $\delta$. So $\nu(\partial_1y) \ge \nu(y) - \delta$ for each $y \in F$.

(2) By part 1, $\delta = \infty$. The proof of Lemma 9.8.2, part 3, uses only that $\nu$ has rank one, so it holds in $\mathbb{M}$, and it gives $t_1 \in \operatorname{cl}(t_2)$. The set $\operatorname{cl}(t_2)$ is the closure of a field, so it is a field. It contains $K_0$, $t_2$ and $t_1$, so it contains $F$.

(3) Let $\partial_1$ be bounded. The proof of Lemma 9.11.2, part 2, uses only that $\mathbb{M}$ is complete of rank one. So $\partial_1$ extends to a continuous derivation $D$ of $\hat F$. For $y \in \hat F$ we have $D(y^p) = py^{p-1}Dy = 0$, so $D$ kills $\hat F^p$. It kills $x$ and $t_2$, because $\partial_1$ kills $K_0(t_2)$. The kernel of a derivation is a subfield, so $D$ kills $\hat F^p(x, t_2)$. Since $Dt_1 = 1$, we get $t_1 \notin \hat F^p(x, t_2)$. This is the contrapositive of part 3. The second sentence holds because $\hat F^p \subseteq \hat F^p(x, t_2)$.

(4) Combine parts 2 and 3. $\square$

Part 1 is Lemma 9.4.2 with $l = 1$. Lemma 9.10.1 uses the same bound with the base $K_0$. Here the base is $K_0(t_2)$, of transcendence degree $1$ over $K_0$. For data of T5-R, part 3 has a converse: by Lemma 9.11.11, part 1, $\partial_1$ is not continuous if and only if $t_1 \in \hat F^p(x, t_2)$. We do not use a converse of part 2 here. Theorem 9.93.5 gives a joint converse: if $\partial_1$ and $\partial_2$ are both continuous, then $\delta_1$ and $\delta_2$ are finite (Theorem 9.93.7). Example 9.93.8 shows that the continuity of one derivation is not enough.

### The $p$-degree and the invariant $\tau$

Proposition 9.8.20 shows that the $p$-degree $p^{m+2}$ excludes (C). The next theorem starts from $\tau(F)$. If $\tau(F) = 2$, then neither generator lies in the closure of the field generated by the other, and Proposition 9.12.1 makes both derivations continuous. Lemma 9.11.11 then gives the full $p$-degree.

**Theorem 9.12.2 ($\tau = 2$ forces the full $p$-degree).** Assume the data of T5-R.

1. If $F \not\subseteq \operatorname{cl}(t_2)$, then $\delta_1 = \operatorname{dist}(t_1, K_0(t_2)^{ac})$ is finite, $\partial_1$ is bounded with the constant $\delta_1$, and $t_1 \notin \hat F^p(x, t_2)$. If $F \not\subseteq \operatorname{cl}(t_1)$, then $\delta_2 = \operatorname{dist}(t_2, K_0(t_1)^{ac})$ is finite, $\partial_2$ is bounded with the constant $\delta_2$, and $t_2 \notin \hat F^p(x, t_1)$.
2. If $\tau(F) = 2$, then $[\hat F : \hat F^p] = p^{m+2}$, and $(x, t_1, t_2)$ is a $p$-basis of $\hat F$.
3. If $[\hat F : \hat F^p] \le p^{m+1}$, then $\tau(F) = 1$. More exactly, for each $i \in \{1, 2\}$ such that $\partial_i$ is not continuous, $F \subseteq \operatorname{cl}(t_{3-i})$.
4. The $p$-degree is $p^m$ if and only if $t_1, t_2 \in \hat F^p(x)$. In this case $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$.
5. If $\partial_1$ is not continuous and $F \not\subseteq \operatorname{cl}(t_1)$, then $[\hat F : \hat F^p] = p^{m+1}$, and $(x, t_2)$ is a $p$-basis of $\hat F$.

The same statements hold for each pair $u, v \in F$ with $F = K_0(u, v)$ in place of $(t_1, t_2)$, with the derivations of $F$ over $K_0(v)$ and over $K_0(u)$ in place of $\partial_1$ and $\partial_2$.

Status: a result of this project, with the cited input of Proposition 9.12.1, Lemmas 9.8.2 and 9.8.5, Proposition 9.8.6, Lemma 9.8.19, Lemma 9.11.2, Theorem 9.11.3, part 1, and Lemma 9.11.11. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $F$ has the transcendence degree $2$ over $K_0$, so $t_1$ is transcendental over $K_0(t_2)$ and $t_2$ is transcendental over $K_0(t_1)$. So Proposition 9.12.1 applies on both sides, with the big field $\mathbb{M}$.

(1) The field $\operatorname{cl}(t_2)$ contains $K_0$ and $t_2$. So $F \subseteq \operatorname{cl}(t_2)$ if and only if $t_1 \in \operatorname{cl}(t_2)$. Let $F \not\subseteq \operatorname{cl}(t_2)$. Then $t_1 \notin \operatorname{cl}(t_2)$, and Lemma 9.8.2, part 3, gives $\delta_1 < \infty$. Proposition 9.12.1, part 1, shows that $\partial_1$ is bounded with the constant $\delta_1$, and part 3 of it gives $t_1 \notin \hat F^p(x, t_2)$. The second sentence is the same with the indices exchanged.

(2) By Lemma 9.8.5, $\tau(F) = 2$ means $F \not\subseteq \operatorname{cl}(t_1)$ and $F \not\subseteq \operatorname{cl}(t_2)$. By part 1, $\partial_1$ and $\partial_2$ are bounded, hence continuous (Lemma 9.11.2, part 1). Lemma 9.11.11, part 2, gives $[\hat F : \hat F^p] = p^{m+2}$. By Theorem 9.11.3, part 1, the $p^{m+2}$ monomials in $x$, $t_1$ and $t_2$ with exponents below $p$ span $\hat F$ over $\hat F^p$. So they are a basis, and $(x, t_1, t_2)$ is a $p$-basis.

(3) By Proposition 9.8.6, $\tau(F) \ge 1$. Let $[\hat F : \hat F^p] \le p^{m+1}$. By Lemma 9.11.11, part 2, some $\partial_i$ is not continuous. For each such $i$, part 1 gives $F \subseteq \operatorname{cl}(t_{3-i})$, because otherwise $\partial_i$ would be bounded. So $\tau(F) \le 1$ by Lemma 9.8.5, and $\tau(F) = 1$.

(4) By Theorem 9.11.3, part 1, $\hat F = \hat F^p(x)(t_1, t_2)$, and by Lemma 9.8.19, $[\hat F^p(x) : \hat F^p] = p^m$. So the $p$-degree is $p^m$ if and only if $\hat F = \hat F^p(x)$, that is, if and only if $t_1, t_2 \in \hat F^p(x)$. In this case $t_1 \in \hat F^p(x, t_2)$ and $t_2 \in \hat F^p(x, t_1)$. By Lemma 9.11.11, part 1, neither $\partial_1$ nor $\partial_2$ is continuous, and part 3 gives both inclusions.

(5) By part 1 with the indices exchanged, $t_2 \notin \hat F^p(x, t_1)$, so in particular $t_2 \notin \hat F^p(x)$. Since $t_2^p \in \hat F^p$, we get $[\hat F^p(x, t_2) : \hat F^p(x)] = p$. Since $\partial_1$ is not continuous, Lemma 9.11.11, part 1, gives $t_1 \in \hat F^p(x, t_2)$. With Theorem 9.11.3, part 1, $\hat F = \hat F^p(x, t_2)$. So $[\hat F : \hat F^p] = p^m \cdot p = p^{m+1}$, and the $p^{m+1}$ monomials in $x$ and $t_2$ with exponents below $p$ are a basis. So $(x, t_2)$ is a $p$-basis.

The pair $(u, v)$. The element $u$ is transcendental over $K_0(v)$, because $F = K_0(u, v)$ has the transcendence degree $2$ over $K_0$, and in the same way $v$ is transcendental over $K_0(u)$. Proposition 9.12.1 does not use the data of T5-R, so it holds for $(u, v)$. The field $\hat F^p(x, u, v)$ is finite over the complete field $\hat F^p$, so it is complete. It contains $k = k^p$, $x$, $u$ and $v$, so it contains $F$, and it lies in $\hat F$. So $\hat F = \hat F^p(x, u, v)$, as in Corollary 9.11.4. The proof of Lemma 9.11.11 uses the pair $(t_1, t_2)$ only through $\hat F = \hat F^p(x, t_1, t_2)$ and $F = K_0(t_2)(t_1) = K_0(t_1)(t_2)$, so it holds for $(u, v)$. Lemma 9.8.5 applies with $(s_1, s_2) = (u, v)$, because $u, v \in F \subseteq \operatorname{cl}(F)$ and $F \subseteq \operatorname{cl}(u, v)$, and $F \subseteq \operatorname{cl}(v)$ holds if and only if $u \in \operatorname{cl}(v)$. Proposition 9.8.6 and Lemma 9.8.19 do not depend on the generators. With these replacements the proofs of parts 1 to 5 hold for $(u, v)$. $\square$

Part 2 together with Proposition 9.8.20 shows again that $\tau(F) = 2$ makes $F$ algebraic over no $L_u$, which is Proposition 9.8.8. Part 3 says nothing about the converse of part 2. The converse holds: Theorem 9.93.2 shows that no datum has $\tau(F) = 1$ and the $p$-degree $p^{m+2}$, which answers the third part of Question 9.11.21. By the text after Proposition 9.10.11, such a field is of pure Type I.

Now we apply Theorem 9.12.2 to the class (O). Recall that in Theorem 9.11.17 the classes (O1-K) and (O1-W) are defined with $F \subseteq \operatorname{cl}(t_2)$, after the swap of Theorem 9.11.10, part 5.

**Corollary 9.12.3 (the $p$-degree sorting of (O)).** Let $F$ lie in (O).

1. If $F$ lies in (O2), then $[\hat F : \hat F^p] = p^{m+2}$, $(x, t_1, t_2)$ is a $p$-basis of $\hat F$, and $\partial_1$ and $\partial_2$ are bounded with the finite constants $\delta_1 = \operatorname{dist}(t_1, K_0(t_2)^{ac})$ and $\delta_2 = \operatorname{dist}(t_2, K_0(t_1)^{ac})$.
2. If $F$ lies in (O1-K), then $[\hat F : \hat F^p] \le p^{m+1}$. If in addition $F \not\subseteq \operatorname{cl}(t_1)$, then $[\hat F : \hat F^p] = p^{m+1}$, and $(x, t_2)$ is a $p$-basis of $\hat F$.
3. Let $F$ lie in (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$. Then $\partial_2$ is continuous. If $\partial_1$ is continuous, then $[\hat F : \hat F^p] = p^{m+2}$. If $\partial_1$ is not continuous, then $[\hat F : \hat F^p] = p^{m+1}$, and $(x, t_2)$ is a $p$-basis of $\hat F$.
4. If $[\hat F : \hat F^p] \le p^{m+1}$, then $\tau(F) = 1$. If $[\hat F : \hat F^p] = p^{m+2}$, then $F$ lies in (O2), or, after the swap of $t_1$ and $t_2$, $F$ lies in (O1-W) and both $\partial_1$ and $\partial_2$ are continuous.

Status: a result of this project, with the cited input of Theorem 9.12.2, Lemma 9.8.5, Theorem 9.10.16, Theorem 9.11.10, Lemma 9.11.11 and Proposition 9.11.14, part 1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Theorem 9.12.2, part 2, gives the $p$-degree and the $p$-basis. By Lemma 9.8.5, $F \not\subseteq \operatorname{cl}(t_1)$ and $F \not\subseteq \operatorname{cl}(t_2)$, and Theorem 9.12.2, part 1, gives the two bounds.

(2) In (O1-K), $t_1$ is Krasner approximable over $L_{t_2}$, so $\partial_1$ is not continuous (Proposition 9.11.14, part 1). Lemma 9.11.11, part 2, gives $[\hat F : \hat F^p] \le p^{m+1}$. If also $F \not\subseteq \operatorname{cl}(t_1)$, Theorem 9.12.2, part 5, applies.

(3) Theorem 9.12.2, part 1, with the indices exchanged, shows that $\partial_2$ is continuous. If $\partial_1$ is continuous too, Lemma 9.11.11, part 2, gives $p^{m+2}$. Otherwise Theorem 9.12.2, part 5, applies.

(4) The first claim is Theorem 9.12.2, part 3. Let $[\hat F : \hat F^p] = p^{m+2}$. By Lemma 9.11.11, part 2, both $\partial_1$ and $\partial_2$ are continuous. By Theorem 9.10.16, part 3, $\tau(F) \in \{1, 2\}$. If $\tau(F) = 2$, then $F$ lies in (O2). Let $\tau(F) = 1$. By Theorem 9.11.10, parts 3 and 5, after a swap $F$ lies in (O) and $F \subseteq \operatorname{cl}(t_2)$. The swap exchanges $\partial_1$ and $\partial_2$, so both are still continuous. By Proposition 9.11.14, part 1, $t_1$ is not Krasner approximable over $L_{t_2}$, because $\partial_1$ is continuous. So $F$ lies in (O1-W). $\square$

So the $p$-degree separates (O2) from (O1-K): every field of (O2) has the $p$-degree $p^{m+2}$, and every field of (O1-K) has a smaller one. By Theorem 9.93.2 the class (O1-W) has only $p$-degrees at most $p^{m+1}$, so the value $p^{m+2}$ below does not occur. The following describes the situation before that theorem. The class (O1-W) can have both values $p^{m+1}$ and $p^{m+2}$, and on its part with $F \not\subseteq \operatorname{cl}(t_1)$ the continuity of $\partial_1$ alone decides which. On (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$, the derivation $\partial_2$ is continuous with no further hypothesis.

The $p$-degree has a reading in terms of the defect. We use the defect of Volume 3, Definition 3.2.1, and the theorem of Ostrowski (Volume 3, Theorem 3.1.4).

**Corollary 9.12.4 (the defect of $\hat F^{1/p}/\hat F$).** Assume the data of T5-R. Let $\hat F^{1/p} = \{y \in \mathbb{M} : y^p \in \hat F\}$, and let $d$ be the defect of the finite extension $\hat F^{1/p}/\hat F$.

1. $d = [\hat F : \hat F^p]/p^m$, so $d \in \{1, p, p^2\}$.
2. If $\tau(F) = 2$, then $d = p^2$. If $d \le p$, then $\tau(F) = 1$. If $d = 1$, then $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$.

Status: part 1 is a direct computation, with the cited input of the theorem of Ostrowski. Part 2 is a restatement of Theorem 9.12.2, parts 2 to 4.

This statement is not in Lean.

*Proof.* (1) The map $y \mapsto y^p$ is an isomorphism of fields from $\hat F^{1/p}$ onto $\hat F$, and from $\hat F$ onto $\hat F^p$, with $\nu(y^p) = p\nu(y)$. So $[\hat F^{1/p} : \hat F] = [\hat F : \hat F^p]$, which is finite. The value group of $\hat F$ is $\Gamma$, because $F$ is dense in $\hat F$ and $\nu(F^\times) = \Gamma$ (Lemma 9.1.2, part 2). So the value group of $\hat F^{1/p}$ is $\frac1p\Gamma$, and the ramification index is $e = [\frac1p\Gamma : \Gamma] = p^m$, because $\Gamma \cong \mathbb{Z}^m$. The residue field of $\hat F$ is $k$. If $\nu(y) = 0$ and $y^p \in \hat F$, then the residue of $y$ is a $p$-th root of an element of $k$, and it lies in $k$, because $k$ is perfect. So the residue degree is $f = 1$. The field $\hat F$ is complete of rank one, so it is henselian, and the theorem of Ostrowski gives $[\hat F^{1/p} : \hat F] = d\,e\,f = d\,p^m$. The $p$-degree is $p^m$, $p^{m+1}$ or $p^{m+2}$ (Setting).

(2) Part 1 turns Theorem 9.12.2, parts 2, 3 and 4, into these statements. $\square$

### Two examples

**Example 9.12.5 (the field $F_*$).** Take the field $F_*$ of Theorem 9.8.15, with $p = 2$, $m = 2$, $x = (u_1, u_2)$, $\lambda_1 = -2$, $\lambda_2 = -1$ and $\tau(F_*) = 2$.

1. $[\hat F_* : \hat F_*^2] = 2^4 = 16$, and $(u_1, u_2, t_1, t_2)$ is a $2$-basis of $\hat F_*$.
2. Both $\partial_1$ and $\partial_2$ are continuous, with the finite constants $\operatorname{dist}(t_1, K_0(t_2)^{ac})$ and $\operatorname{dist}(t_2, K_0(t_1)^{ac})$.
3. The extension $\hat F_*^{1/2}/\hat F_*$ has the degree $16$, the ramification index $4$ and the defect $4$.

Status: a direct consequence of Theorem 9.8.15, Theorem 9.12.2 and Corollary 9.12.4.

This statement is not in Lean.

*Proof.* By Theorem 9.8.15, parts 1 and 2, $F_*$ is a field of the data of T5-R with $\tau(F_*) = 2$. Theorem 9.12.2, part 2, gives part 1, with $p^{m+2} = 2^4$. By Lemma 9.8.5, $F_* \not\subseteq \operatorname{cl}(t_1)$ and $F_* \not\subseteq \operatorname{cl}(t_2)$, and Theorem 9.12.2, part 1, gives part 2. Corollary 9.12.4, part 1, gives part 3: $d = 16/2^2 = 4$, and $e = 2^2 = 4$. $\square$

This agrees with Theorem 9.8.15, part 3: by Proposition 9.8.20, a field of the $p$-degree $p^{m+2}$ is algebraic over no $L_u$. Example 9.11.16 shows that $F_*$ is not in (O). So $F_*$ illustrates Theorem 9.12.2. It is not an element of (O2).

**Example 9.12.6 (a field with $\tau = 1$ and $p$-degree $p^{m+1}$).** Take the field of Example 9.11.5, with $p = 2$ and $m = 2$. There $t_1 = t_2^2 + t_2 + \zeta$ with $\zeta \in \bar K_0$, and $\hat F = L_{t_2}$.

1. $[\hat F : \hat F^2] = 2^3$, neither $\partial_1$ nor $\partial_2$ is continuous, $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. The defect of $\hat F^{1/2}/\hat F$ is $2$.
2. $t_1 \in \hat F^2(x, t_2)$ and $t_1 \notin \hat F^2$. The same holds with $t_1$ and $t_2$ exchanged.
3. $(x, t_2)$ is a $2$-basis of $\hat F$, and so is $(x, t_1)$.

Status: a direct computation, with the cited input of Example 9.11.5, Proposition 9.8.6, Lemma 9.10.1, Lemma 9.11.11 and Corollary 9.12.4.

This statement is not in Lean.

*Proof.* (1) Example 9.11.5, parts 3, 4 and 5, give the $p$-degree, the two discontinuities, $\tau(F) = 1$ and the two inclusions. Corollary 9.12.4, part 1, gives $d = 2^3/2^2 = 2$.

(2) $\partial_1$ is not continuous, so Lemma 9.11.11, part 1, gives $t_1 \in \hat F^2(x, t_2)$. By Example 9.11.5, part 3, $t_1 \notin \hat F^2(x)$, and $\hat F^2 \subseteq \hat F^2(x)$. The other side is the same, with $\partial_2$ and $t_2 \notin \hat F^2(x)$.

(3) The element $t_2$ is not in $\operatorname{cl}(\emptyset)$ by Proposition 9.8.6, and $t_2 \in \hat F$. By Lemma 9.10.1, part 3, $(x, t_2)$ is a $2$-basis of $L_{t_2} = \hat F$. By part 2, $\hat F = \hat F^2(x, t_1, t_2) = \hat F^2(x, t_1)$, so the $2^3$ monomials in $x$ and $t_1$ with exponents below $2$ span $\hat F$ over $\hat F^2$, and they are a basis. $\square$

The example fits Theorem 9.12.2, part 3, on both sides at once. Part 5 of the theorem does not apply, because $F \subseteq \operatorname{cl}(t_1)$, and its conclusion holds here all the same. Part 2 of the example shows that the condition $t_1 \in \hat F^p(x, t_2) \setminus \hat F^p$ alone is easy to meet. In Question 9.12.10 it comes together with the failure of (C), which this field does not have.

### The obstruction to towers

Proposition 9.12.1 and Theorem 9.12.2 show that every field of (O) with the $p$-degree below $p^{m+2}$ has a discontinuous derivation $\partial_i$, and then $t_i \in \hat F^p(x, t_{3-i})$. To find such fields one wants a mechanism that puts $t_1$ into $\hat F^p(x, t_2)$. The simplest target is $t_1 \in \hat F^p$. Temkin [Te] has such a mechanism for complete base fields. It uses a tower $s_0, s_1, \dots$ with $s_n^{q} - \pi s_n = s_{n-1}$, where $q$ is a power of $p$ and $\nu(\pi) > 0$. If all $s_n$ lie in $\hat F$, then $s_{n-1} \equiv -\pi s_n$ modulo $\hat F^p$ when $\pi$ is a $p$-th power, and the iteration shows that $s_0$ is a limit of elements of $\hat F^p$. The next theorem shows two limits of this approach in the data of T5-R. Part 1 is a necessary condition for $t_1 \in \hat F^p$. Part 2 shows that such a tower cannot live in a field whose value group is $\mathbb{Z}^m$, except in a degenerate case.

**Theorem 9.12.7 (the obstruction to towers).**

1. Assume the data of T5-R. For each $y \in \hat F^p$ the extension $K_0^p(y)/K_0^p$ is immediate. In particular, if $t_1 \in \hat F^p$, then $\nu(t_1 - c) \in p\Gamma$ for each $c \in K_0^p$. The same holds for $t_2$.
2. Let $(L, \nu)$ be a valued field of characteristic $p$ with real values, with $k \subseteq L$ and $\nu$ trivial on $k$. Assume that each element of $L$ of value $0$ has the same residue as some element of $k$, and that $\bigcap_{j \ge 0}p^j\nu(L^\times) = 0$. Let $\pi \in L$ with $c = \nu(\pi) > 0$, let $q_0, q_1, \dots$ be powers of $p$ with $q_n \ge p$, and let $s_0, s_1, \dots \in L$ with $\nu(s_0) = 0$ and $s_n^{q_{n-1}} - \pi s_n = s_{n-1}$ for each $n \ge 1$. Then $\nu(s_n) = 0$ for each $n$. For each $n$ let $b_n \in k$ be the element with $\nu(s_n - b_n) > 0$, and put $v_n = \nu(s_n - b_n) \in (0, \infty]$. Then $v_n = c$ for each $n \ge 0$.
3. Assume the data of Target T5 with $m \ge 1$. Then $L = \hat F$ satisfies the hypotheses of part 2. So every tower in $\hat F$ as in part 2 has $\nu(s_n - b_n) = \nu(\pi)$ for each $n$.

Status: a result of this project. The proof is elementary, with the cited input of Lemma 9.1.2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The map $y \mapsto y^p$ is an isomorphism from $\hat F$ onto $\hat F^p$ with $\nu(y^p) = p\nu(y)$. The value group of $\hat F$ is $\Gamma$, because $F$ is dense in $\hat F$ and $\nu(F^\times) = \Gamma$ (Lemma 9.1.2, part 2). So the value group of $\hat F^p$ is $p\Gamma$. The residue field of $\hat F$ is $k$, so the residue field of $\hat F^p$ is $k^p = k$, because $k$ is algebraically closed. By Lemma 9.1.2, part 1, $K_0$ has the value group $\Gamma$ and the residue field $k$, so $K_0^p$ has the value group $p\Gamma$ and the residue field $k$. For $y \in \hat F^p$ we have $K_0^p \subseteq K_0^p(y) \subseteq \hat F^p$, and the two outer fields have the same value group and the same residue field. So $K_0^p(y)/K_0^p$ is immediate. Let $t_1 \in \hat F^p$ and $c \in K_0^p$. Then $t_1 \ne c$, because $t_1$ is transcendental over $K_0$, and $t_1 - c \in K_0^p(t_1)$. So $\nu(t_1 - c) \in p\Gamma$. The argument for $t_2$ is the same.

(2) First, $\nu(s_n) = 0$, by induction on $n$. Let $\nu(s_{n-1}) = 0$ and $q = q_{n-1}$. If $\nu(s_n) > 0$, then $s_{n-1} = s_n^q - \pi s_n$ has a positive value, which is false. If $\nu(s_n) < 0$, then $\nu(s_n^q) = q\nu(s_n) < c + \nu(s_n) = \nu(\pi s_n)$, because $(q - 1)\nu(s_n) < 0 < c$. Then $\nu(s_{n-1}) = q\nu(s_n) < 0$, which is false. So $\nu(s_n) = 0$.

The element $b_n$ exists by the hypothesis on residues, and it is unique, because $\nu$ is trivial on $k$. Next, $b_n^{q_{n-1}} = b_{n-1}$ for $n \ge 1$. Put $q = q_{n-1}$. Since $q$ is a power of $p$, $(s_n - b_n)^q = s_n^q - b_n^q$, and this has the value $qv_n > 0$. Also $s_n^q - s_{n-1} = \pi s_n$ has the value $c > 0$. So $\nu(s_{n-1} - b_n^q) > 0$. Together with $\nu(s_{n-1} - b_{n-1}) > 0$ this gives $\nu(b_n^q - b_{n-1}) > 0$, and $b_n^q = b_{n-1}$, because both lie in $k$. Hence
$$(s_n - b_n)^{q_{n-1}} = s_n^{q_{n-1}} - b_{n-1} = (s_{n-1} - b_{n-1}) + \pi s_n.$$
The term $\pi s_n$ has the value $c$. So if $v_{n-1} \ne c$, then
$$q_{n-1}v_n = \min(v_{n-1}, c),$$
where $\min(\infty, c) = c$.

Now assume that $v_N \ne c$ for some $N \ge 0$. Then $v_{N+1} = \min(v_N, c)/q_N \le c/p < c$, and $v_{N+1}$ is finite and positive. By induction, $v_n < c$ and $v_{n+1} = v_n/q_n$ for each $n \ge N + 1$. So for each $n \ge N + 1$,
$$v_{N+1} = q_{N+1}q_{N+2}\cdots q_{n-1}\,v_n,$$
with the empty product $1$ for $n = N + 1$. Each $v_n$ is finite, so it is the value of the nonzero element $s_n - b_n$ of $L$, and $v_n \in \nu(L^\times)$. The product $q_{N+1}\cdots q_{n-1}$ is a power $p^a$ with $a \ge n - N - 1$. So $v_{N+1} \in p^{n-N-1}\nu(L^\times)$ for each $n$, and $v_{N+1} \in \bigcap_jp^j\nu(L^\times) = 0$. This contradicts $v_{N+1} > 0$. So $v_n = c$ for each $n$.

(3) By Lemma 9.1.2, part 2, and the density of $F$ in $\hat F$, the value group of $\hat F$ is $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and its residue field is $k$. An element of $p^j\Gamma$ has all its coordinates divisible by $p^j$, so $\bigcap_jp^j\Gamma = 0$. The field $\hat F$ contains $k$, and $\nu$ is trivial on $k$. So part 2 applies to $L = \hat F$. $\square$

In part 2 the hypothesis on the value group is necessary. Over an algebraically closed field with residue field $k$, such as the field $\mathbb{H}$ of Section 9.8, a tower exists for each start $s_0$, and $v_n$ can differ from $c$ (Exercise 1). The value group of such a field is divisible. Example 9.12.8 shows what happens when the tower is forced into $\hat F$: the values $v_n$ leave $\Gamma$, and the field is no longer immediate over $K_0$.

### A worked example: the tower in a Hahn field

We use the Hahn fields of Section 9.8: $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, $H = k((u^{\Gamma_0}))$, $\mathbb{H}_{k'} = k'((u^G))$, $\mathbb{H} = \mathbb{H}_k$, $u_1 = u$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$ and $m = 2$. The field $\mathbb{H}$ is complete, algebraically closed and maximally complete, so it serves as $\mathbb{M}$. For a set $S \subseteq \mathbb{H}$, $k_S$ is the algebraic closure in $k$ of the field generated over $\mathbb{F}_p$ by the coefficients of the elements of $S$. For $e \in \Gamma_0$ the monomial $u^e$ lies in $K_0$.

The data. Let $k$ be the algebraic closure of $\mathbb{F}_p(\sigma_j, r_n : j, n \ge 0)$, where all $\sigma_j$ and $r_n$ are algebraically independent over $\mathbb{F}_p$. Let $k_1$ be the algebraic closure of $\mathbb{F}_p(\sigma_j : j \ge 0)$ in $k$.

- Let $\gamma_0 = 0 < \gamma_1 < \gamma_2 < \cdots$ be elements of $\Gamma_0$ with a finite limit $\lambda$, such that $\gamma_1 < p$ and $\gamma_1 \notin p\Gamma_0$. For example $\gamma_1 = \sqrt2 - 1$, whose coordinates $-1$ and $1$ are not divisible by $p$. Put $t_1 = \sum_{j \ge 0}\sigma_ju^{\gamma_j} \in H$.
- Put $\pi = u_1^p \in K_0^p$, so $\nu(\pi) = p$. Put $q_n = p^{n+1}$, and $\kappa_n = p/(p^n - 1)$ for $n \ge 1$.
- Put $s_0 = t_1$. For $n \ge 0$ let $s_{n+1} \in \mathbb{H}$ be a root of $P_{n+1}(Y) = Y^{q_n} - \pi Y - s_n$.
- Let $e_0 = 0$, let $e_1 \in \Gamma_0$ with $e_1 > 0$, and for $n \ge 1$ choose $e_{n+1} \in \Gamma_0$ with $\kappa_n < e_{n+1} - e_n < \kappa_n + 2^{-n}$. This is possible, because $\Gamma_0$ is dense in $\mathbb{R}$. The sum of the $\kappa_n$ is finite, so $e_n$ increases strictly to a finite limit $\rho$.
- Put $\pi_n = r_nu^{e_n} \in K_0$ and $c_n = \sum_{i < n}\pi_is_i$.
- Let $t_2 \in \mathbb{H}$ be a pseudo limit of $(c_n)$, put $E = K_0(t_1)$ and $F = K_0(t_1, t_2)$, and let $\hat F$ be the closure of $F$ in $\mathbb{H}$.

**Example 9.12.8 (Temkin's tower over $K_0 = k(u_1, u_2)$).** With these data:

1. $\nu(s_n) = 0$ and $s_n \in \mathbb{H}_{k_1}$ for each $n$. The roots of $P_n$ are pairwise at the distance $\kappa_n$. The sequence $(c_n)$ is a pseudo Cauchy sequence with $\nu(c_{n+1} - c_n) = e_n$, it has a pseudo limit $t_2$, and $\nu(t_2 - c_n) = e_n$ for each $n$.
2. $t_1$ is transcendental over $K_0$, $E/K_0$ is immediate, and $\operatorname{dist}(t_1, K_0) = \lambda < \infty$.
3. $t_2$ is transcendental over $E$, $\operatorname{dist}(t_2, E^{ac}) = \rho < \infty$, and $t_2 \notin \operatorname{cl}(t_1)$.
4. $s_n \in \hat F$ for each $n$, and $t_1 \in \hat F^p$.
5. $\partial_1$ is not bounded, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$.
6. $\gamma_1/p \in \nu(F^\times)$ and $\gamma_1/p \notin \Gamma_0$. So $F/E$ is not immediate, and $F$ is not a field of the data of Target T5.

Status: a direct computation, with the cited input of the theorem of Kaplansky [Kap42], Lemma 9.8.13, Lemma 9.11.1, Proposition 9.12.1 and the proof of Theorem 9.12.7. The tower is the mechanism of [Te], written out for these data. Part 6 was found by the referee reading of the round 7 research notes.

This statement is not in Lean.

*Proof.* (1) The proof of Theorem 9.12.7, part 2, gives $\nu(s_n) = 0$, because $\nu(t_1) = \gamma_0 = 0$. The elements $t_1$ and $\pi$ lie in $\mathbb{H}_{k_1}$, which is algebraically closed. If $s_n \in \mathbb{H}_{k_1}$, then all roots of $P_{n+1}$ lie in $\mathbb{H}_{k_1}$, so $s_{n+1} \in \mathbb{H}_{k_1}$. The map $Y \mapsto Y^{q} - \pi Y$ is additive when $q$ is a power of $p$. So $P_n(s_n + \zeta) = \zeta^{q_{n-1}} - \pi\zeta$, and the roots of $P_n$ are the elements $s_n + \zeta$ with $\zeta^{q_{n-1}} = \pi\zeta$. A nonzero such $\zeta$ has $\zeta^{q_{n-1} - 1} = \pi$, so $\nu(\zeta) = p/(p^n - 1) = \kappa_n$. The derivative of $P_n$ is $-\pi \ne 0$, so the roots are distinct, and two distinct roots differ by a nonzero $\zeta$. Next, $c_{n+1} - c_n = \pi_ns_n$ has the value $e_n$, and the $e_n$ increase strictly. So $(c_n)$ is a pseudo Cauchy sequence. The field $\mathbb{H}$ is maximally complete, so the sequence has a pseudo limit in $\mathbb{H}$ [Kap42]. For a pseudo limit $t_2$ of a sequence with strictly increasing values $\nu(c_{n+1} - c_n)$ we have $\nu(t_2 - c_n) = \nu(c_{n+1} - c_n) = e_n$.

(2) The coefficients of $t_1$ at the exponents $\gamma_j$ are the $\sigma_j$. They are algebraically independent over $k_\emptyset = \overline{\mathbb{F}}_p$, and $\gamma_j$ increases to $\lambda$. Lemma 9.8.13 with $S = \emptyset$ gives $\nu(t_1 - a) < \lambda$ for each $a \in K_0^{ac}$. So $t_1 \notin K_0^{ac}$, and $t_1$ is transcendental over $K_0$. The field $E$ lies in $H$, which has the value group $\Gamma_0$ and the residue field $k$, the same as $K_0$. So $E/K_0$ is immediate. The partial sums $\sum_{j < N}\sigma_ju^{\gamma_j}$ lie in $K_0$ and have the distance $\gamma_N$ to $t_1$. So $\operatorname{dist}(t_1, K_0) = \lambda$.

(3) We compute the coefficient $\theta_n$ of $t_2$ at $e_n$. Write $t_2 = c_n + \pi_ns_n + (t_2 - c_{n+1})$. The last term has the value $e_{n+1} > e_n$, so its coefficient at $e_n$ is $0$. The term $\pi_ns_n = r_nu^{e_n}s_n$ has the coefficient $r_nb_n$ at $e_n$, where $b_n$ is the coefficient of $s_n$ at $0$. By part 1, $b_n \ne 0$ and $b_n \in k_1$. For $i < n$ all coefficients of $\pi_is_i$ lie in $r_ik_1$. So the coefficient $A_n$ of $c_n$ at $e_n$ lies in $k_1(r_0, \dots, r_{n-1})$, and $\theta_n = A_n + r_nb_n$. By induction on $n$, $k_1(\theta_0, \dots, \theta_n) = k_1(r_0, \dots, r_n)$. The $r_n$ are algebraically independent over $k_1$, so the $\theta_n$ are algebraically independent over $k_1 = k_{\{t_1\}}$. The exponents $e_n$ increase to $\rho$. Lemma 9.8.13 with $S = \{t_1\}$ gives $\nu(t_2 - a) < \rho$ for each $a \in K_0(t_1)^{ac} = E^{ac}$. So $t_2 \notin E^{ac}$, and $t_2$ is transcendental over $E$. Each $s_i$ is algebraic over $E$, so $c_n \in E^{ac}$, and $\nu(t_2 - c_n) = e_n$ tends to $\rho$. So $\operatorname{dist}(t_2, E^{ac}) = \rho$. By Lemma 9.8.2, part 3, $t_2 \notin \operatorname{cl}(t_1)$.

(4) We show $s_n \in \hat F$ by induction on $n$. First, $s_0 = t_1 \in F$. Let $n \ge 1$, and let $s_0, \dots, s_{n-1} \in \hat F$. Then $c_n \in \hat F$, because $\pi_i \in K_0$. Put $w_n = (t_2 - c_n)/\pi_n \in \hat F$. Then $w_n - s_n = (t_2 - c_{n+1})/\pi_n$ has the value $e_{n+1} - e_n > \kappa_n$, by part 1. The polynomial $P_n$ has its coefficients in $\hat F$, it is separable, and $s_n$ is a root. The $\hat F$-conjugates of $s_n$ are roots of $P_n$, so $\kappa_{\hat F}(s_n) \le \kappa_n < \nu(w_n - s_n)$. The proof of Lemma 9.11.1 uses only that the big field is complete and algebraically closed of rank one, so the lemma holds in $\mathbb{H}$. The field $\hat F$ is closed in $\mathbb{H}$, so it is complete. Lemma 9.11.1 with $N = L = \hat F$, $t = w_n$ and $a = s_n$ gives $s_n \in \hat F$.

Next, $t_1 - (-1)^n\pi^ns_n \in \hat F^p$ for each $n$. For $n = 0$ this is $0 \in \hat F^p$. From $s_n = s_{n+1}^{q_n} - \pi s_{n+1}$ we get
$$(-1)^n\pi^ns_n = (-1)^n\pi^ns_{n+1}^{q_n} + (-1)^{n+1}\pi^{n+1}s_{n+1}.$$
The first term on the right lies in $\hat F^p$: $\pi = u_1^p$, $(-1)^n \in \mathbb{F}_p = \mathbb{F}_p^p$, $s_{n+1} \in \hat F$ and $p$ divides $q_n$. This gives the step from $n$ to $n + 1$. Now $\nu(\pi^ns_n) = pn$ tends to $\infty$, so $t_1$ is a limit of elements of $\hat F^p$. The Frobenius map is a bijection from $\hat F$ onto $\hat F^p$ that multiplies values by $p$, so $\hat F^p$ is complete and closed in $\mathbb{H}$. Hence $t_1 \in \hat F^p$.

(5) By parts 2 and 3, $F$ has the transcendence degree $2$ over $K_0$, so $t_1$ is transcendental over $K_0(t_2)$. By part 4, $t_1 \in \hat F^p \subseteq \hat F^p(x, t_2)$. Proposition 9.12.1, parts 3 and 4, with $\mathbb{M} = \mathbb{H}$ and $x = (u_1, u_2)$, shows that $\partial_1$ is not bounded and that $F \subseteq \operatorname{cl}(t_2)$. By part 3, $t_2 \notin \operatorname{cl}(t_1)$, so $F \not\subseteq \operatorname{cl}(t_1)$.

(6) Let $b \in k$ with $b^p = \sigma_0$. Since $s_1^p = t_1 + \pi s_1$,
$$(s_1 - b)^p = (t_1 - \sigma_0) + \pi s_1.$$
Here $\nu(t_1 - \sigma_0) = \gamma_1$, because $\sigma_1 \ne 0$, and $\nu(\pi s_1) = p > \gamma_1$. So $\nu(s_1 - b) = \gamma_1/p$. By part 4, $s_1 - b \in \hat F$, and $F$ is dense in $\hat F$, so $\gamma_1/p \in \nu(\hat F^\times) = \nu(F^\times)$. Since $\gamma_1 \notin p\Gamma_0$, $\gamma_1/p \notin \Gamma_0 = \nu(E^\times)$. So $F/E$ is not immediate, and part 4 of Definition 9.1.1 fails. $\square$

The example has the pattern of Temkin [Te]: $t_1 \in \operatorname{cl}(t_2)$, $t_2 \notin \operatorname{cl}(t_1)$, with $E/K_0$ immediate and $\operatorname{dist}(t_2, E^{ac}) < \infty$. If it were a datum of T5-R in (O), it would lie in (O1-K) or in the part of (O1-W) where $\partial_1$ is not continuous, and Theorem 9.12.2, part 5, would give the $p$-degree $p^{m+1}$. It is not a datum, and Theorem 9.12.7 says why. In the language of part 2 of the theorem, $b_0 = \sigma_0$ and $v_0 = \gamma_1 \ne p = \nu(\pi)$. Then $v_1 = \gamma_1/p$, and the proof shows that the values $v_n$ are $\gamma_1/(q_0q_1\cdots q_{n-1})$. They all lie in $\nu(F^\times)$ (Exercise 3). Part 1 of the theorem gives a second reason: $t_1 \in \hat F^p$, and $\nu(t_1 - \sigma_0) = \gamma_1 \notin p\Gamma_0$ with $\sigma_0 \in k \subseteq K_0^p$.

A change of the free parameters does not help. The choices of $e_n$, of $r_n$ and of the roots $s_n$ do not enter part 6. Parts 1 to 5 do not use the conditions $\gamma_1 < p$ and $\gamma_1 \notin p\Gamma_0$. For each choice of $\gamma_1 \ne p$ the tower lies in $\hat F$ by part 4, and $v_0 = \nu(t_1 - \sigma_0) = \gamma_1 \ne \nu(\pi)$. So Theorem 9.12.7, part 3, shows that $F$ is not a field of the data of Target T5, also when $\gamma_1 \in p\Gamma_0$.

**Remark 9.12.9 (what the obstruction covers).** Theorem 9.12.7 is a statement about one mechanism.

1. The Krasner step of Example 9.12.8, part 4, works for each start $s_0 \in F$ of value $0$, each $\pi \in K_0$ with $\nu(\pi) > 0$ and all $\pi_n \in K_0^\times$, as soon as $\nu(t_2 - c_{n+1}) - \nu(\pi_n)$ is larger than the distance $\nu(\pi)/(q_{n-1} - 1)$ between two roots of $P_n$ for each $n \ge 1$. Then all $s_n$ lie in $\hat F$, and in a datum of Target T5, Theorem 9.12.7, part 3, forces $\nu(s_n - b_n) = \nu(\pi)$ for each $n$.
2. The degenerate case $\nu(s_n - b_n) = \nu(\pi)$ for each $n$ is not excluded. It needs an exact cancellation at every level: the leading term of $s_{n-1} - b_{n-1}$ must cancel the leading term of $\pi s_n$ (Exercise 5). We do not know whether such a tower can occur in $\hat F$ for a datum of T5-R.
3. The theorem says nothing about towers of other polynomials, and nothing about other ways to put $t_1$ into $\hat F^p(x, t_2)$. Part 1 of the theorem concerns only $t_1 \in \hat F^p$. Theorem 9.71.8 is such a tower, of the affine maps $X^{q_n} - zX + c_n$ with growing degrees $q_n$, inside $F^h$ of a datum of T5-R.

Status: a remark. Part 2 is open.

This statement is not in Lean.

### The next target

Theorem 9.12.7, part 1, restricts the target $t_1 \in \hat F^p$. The theory needs less. For a datum of T5-R, $\partial_1$ is not continuous if and only if $t_1 \in \hat F^p(x, t_2)$ (Lemma 9.11.11, part 1). Example 9.12.6 shows that this condition alone is easy to meet when (C) holds. The question is whether it can hold in the class (O).

**Question 9.12.10 (the next target).**

1. Is there a field of the data of T5-R with $\lambda_1 < \infty$ in which (C) fails and $t_1 \in \hat F^p(x, t_2) \setminus \hat F^p$?
2. Is there such a field in the class (O)?
3. Let $F$ lie in (O) with $t_1 \in \hat F^p(x, t_2)$. Does M($F$) hold? Such a field has $F \subseteq \operatorname{cl}(t_2)$ (Proposition 9.12.1, part 4), so the question has two parts.
   - (a) Is there such a field with $F \not\subseteq \operatorname{cl}(t_1)$? M fails on each such field (Corollary 9.46.4, part 2).
   - (b) Let also $F \subseteq \operatorname{cl}(t_1)$. Does M($F$) hold?

Status: part 1 has the answer yes (Corollary 9.58.8, and Remark 9.71.16 with $F \not\subseteq \operatorname{cl}(t_1)$). Parts 2 and 3 are open. If M fails for the field of Remark 9.71.16, then it lies in (O1-K), and parts 2 and 3(a) have the answer yes (Corollary 9.71.11).

This statement is not in Lean.

We relate the question to the questions of Section 9.11. Let $F$ be a field of (O) with $t_1 \in \hat F^p(x, t_2)$. Proposition 9.12.1, part 4, gives $F \subseteq \operatorname{cl}(t_2)$, so $\tau(F) = 1$, and $F$ is not in (O2). So Question 9.11.18 does not meet this target. By Lemma 9.11.11, part 1, $\partial_1$ is not continuous. So $F$ lies in (O1-K) or in the part of (O1-W) where $\partial_1$ is not continuous, with no swap needed. If $F \not\subseteq \operatorname{cl}(t_1)$, its $p$-degree is $p^{m+1}$ (Theorem 9.12.2, part 5). Conversely, every field of (O1-K) has $t_1 \in \hat F^p(x, t_2)$ (Proposition 9.11.14, part 1, and Lemma 9.11.11, part 1). So a field of part 2 lies in (O), and it answers the question "Is (O) empty?" of Question 9.11.21 with no. Part 3 is about (O1-K) and the part of (O1-W) where $\partial_1$ is not continuous. Part 3(a) asks whether the fields of these two classes with $F \not\subseteq \operatorname{cl}(t_1)$ exist, and part 3(b) asks for M on their fields with $F \subseteq \operatorname{cl}(t_1)$. Question 9.11.19 asks whether the first of these two classes is empty, and Question 9.11.20 asks the same two questions on all of (O1-W).

The link to FIN of Question 9.7.4, part 1, goes through Krasner absorption. A field of part 2 in which $t_1$ is Krasner approximable over $L_{t_2}$ lies in (O1-K). By Proposition 9.11.14, part 5, FIN fails at $k(x, t_2)$ for it, relative to [Du, Proposition 1.5]. Such a field would answer Question 9.11.19 with no, and, relative to [Du, Proposition 1.5], Question 9.7.4, part 1, with no. If FIN holds at $k(x, t_2)$ for every field of cell 4, then every field of part 2 lies in (O1-W), again relative to [Du, Proposition 1.5]. Theorem 9.12.7 does not block part 1: its part 1 needs $t_1 \in \hat F^p$, and its part 2 excludes only one mechanism.

### Exercises

1. Take the field $\mathbb{H}$ of Section 9.8. Let $\pi \in \mathbb{H}$ with $c = \nu(\pi) > 0$, and let $s_0 \in \mathbb{H}$ with $\nu(s_0) = 0$ and $\nu(s_0 - b_0) \ne c$ for the $b_0 \in k$ with $\nu(s_0 - b_0) > 0$. Show that there is a tower $s_0, s_1, \dots$ in $\mathbb{H}$ with $s_n^p - \pi s_n = s_{n-1}$, and compute $v_n$. Explain why this does not contradict Theorem 9.12.7, part 2. Hint: $\mathbb{H}$ is algebraically closed with residue field $k$. Its value group $G$ is divisible, so $\bigcap_jp^jG = G$. The proof of part 2 gives $v_n = \min(v_0, c)/p^n$.
2. Assume the data of T5-R with $[\hat F : \hat F^p] = p^m$. Show that neither $\partial_1$ nor $\partial_2$ is continuous, and that $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$. Hint: Theorem 9.12.2, part 4, and Lemma 9.8.2, part 1.
3. In Example 9.12.8, show that $\nu(s_n - b_n) = \gamma_1/(q_0q_1\cdots q_{n-1})$ for each $n \ge 1$, and that all these values lie in $\nu(F^\times)$. Deduce that $\nu(F^\times)$ is not finitely generated. Hint: follow the proof of Theorem 9.12.7, part 2, with $v_0 = \gamma_1 < p$. A finitely generated subgroup $\Delta$ of $\mathbb{R}$ is free of finite rank, so $\bigcap_jp^j\Delta = 0$.
4. Assume the data of T5-R, and let $t_1 \in \hat F^p$. Show that $\partial_1$ is not continuous, that $F \subseteq \operatorname{cl}(t_2)$, and that $\hat F = \hat F^p(x, t_2)$. Show that $[\hat F : \hat F^p] = p^{m+1}$ if and only if $t_2 \notin \hat F^p(x)$. Hint: Proposition 9.12.1 and Theorem 9.11.3, part 1.
5. In Theorem 9.12.7, part 2, assume that $v_n = c$ for each $n$. Show that $\nu\big((s_{n-1} - b_{n-1}) + \pi b_n\big) \ge \min(q_{n-1}c, 2c) > c$ for each $n \ge 1$. So the leading terms of $s_{n-1} - b_{n-1}$ and of $\pi b_n$ cancel. Hint: write $\pi s_n = \pi b_n + \pi(s_n - b_n)$ in the identity $(s_n - b_n)^{q_{n-1}} = (s_{n-1} - b_{n-1}) + \pi s_n$.

### What this section does not prove

- It does not prove M on any of the classes (O2), (O1-K) and (O1-W), and it does not prove T5-R in cell 4.
- It does not decide whether (O) or cell 4 is empty, and it gives no field in (O).
- It does not show that $\tau(F) = 1$ and the $p$-degree $p^{m+2}$ cannot occur together. Theorem 9.93.2 shows this.
- It does not treat the degenerate case of Theorem 9.12.7, part 2, where $\nu(s_n - b_n) = \nu(\pi)$ for each $n$.
- It gives no datum of T5-R with $t_1 \in \hat F^p$, and no field of (O) with $t_1 \in \hat F^p(x, t_2)$.
- It does not prove FIN of Question 9.7.4 at any base.
- It does not transfer the constructions of Temkin [Te] to the data of T5-R. Example 9.12.8 is not a datum.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Proposition 9.12.1, Theorem 9.12.2, Corollary 9.12.3 and Theorem 9.12.7 are results of this project. They rest on the statements of Sections 9.4, 9.8, 9.10 and 9.11 that they cite. Corollary 9.12.3, parts 2 and 4, use Proposition 9.11.14, part 1, which is not relative to [Du].
- Corollary 9.12.4 is a restatement of Theorem 9.12.2 with the theorem of Ostrowski.
- Examples 9.12.5, 9.12.6 and 9.12.8 are computations. Remark 9.12.9 is a remark, and its part 2 is open. Question 9.12.10 is open, except part 1, which Corollary 9.58.8 answers with yes.
- A reading inside the project (research notes, round 7, with a referee report on them) checked the proofs of these statements in an earlier form. It found one false claim in the notes: that the field of Example 9.12.8 might be immediate over $E$. Part 6 of the example corrects it, and Theorem 9.12.7 is the general form of the correction from the referee report. The reading also found that the distance bound of the notes is Lemma 9.4.2 with $l = 1$, so this section cites Lemma 9.4.2 and adds no new lemma for it. No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The statements of this section come from the seventh round of research notes on Target T5 and from the referee report on it. Proposition 9.12.1 and Theorem 9.12.2 are from the notes. Theorem 9.12.7 and part 6 of Example 9.12.8 are from the referee report. Example 9.12.8 was proposed in the notes as a datum in the shape of T5-R, and the referee report showed that it is not one. The next target of Question 9.12.10 is the one that the referee report proposes.

- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the tower of additive equations and the pattern $x \in \operatorname{cl}(y)$, $y \notin \operatorname{cl}(x)$ of its Theorems 5.1.3, 5.1.12 and 5.2.2, as the model for Example 9.12.8. The Krasner step and the $p$-th power argument are written out here. No result of [Te] is used in a proof.
- [Du] A. Dutta, Extensions of valuations to rational function fields over completions, arXiv 2203.04801. Used: only through Proposition 9.11.14, part 5, in the text after Question 9.12.10.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: every pseudo Cauchy sequence in a maximally complete field has a pseudo limit, in Example 9.12.8.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the theorem of Ostrowski and the defect, through Volume 3, in Corollary 9.12.4.
