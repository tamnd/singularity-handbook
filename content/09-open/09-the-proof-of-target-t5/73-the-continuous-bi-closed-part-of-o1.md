---
title: "The continuous bi-closed part of (O1)"
nodes: []
sources: [KK09, KT18, Te, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The continuous bi-closed part of (O1)

Section 9.62 split the statement (N2) into two halves (Theorem 9.62.12). The half (N2-disc) concerns the fields of (O1-bi) on which a derivation is not continuous. There a dense subfield of small transcendence degree exists, and two routes of the handbook stay open. The other half, (N2-cont), asks for M on (O1-bi, cont), the fields of (O1-bi) of full $p$-degree. On this half no listed tool gives M. Under FIN at both bases, Theorem 9.62.12, part 4, says that (O1-bi, disc) is empty, so that (N2-cont) carries all of (N2). This holds for the fields with $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). It is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that its proof used. This section studies (N2-cont). Section 9.93 later shows that (O1-bi, cont) is empty (Corollary 9.93.9, part 3). So (N2-cont) holds vacuously.

The main new fact is simple. Let $F$ be a field of the data of T5-R with $\tau(F) = 1$ and full $p$-degree. Then every henselian presentation $(a, b)$ of $F^h$ gives again data of T5-R of full $p$-degree, and both derivations of $K_0(a, b)$ are continuous (Lemma 9.73.5). Section 9.66 showed that on the fields of (O) with $\tau = 1$ a henselian good pair breaks the exchange property of the closure operator $u \mapsto \operatorname{cl}(u)$ (Proposition 9.66.13). At full $p$-degree this failure is therefore witnessed by a field of the data of T5-R with M whose two derivations are continuous (Corollary 9.73.6). We call a field of the data of T5-R with $\tau = 1$, full $p$-degree and data that are not bi-closed a *CT field*. The letters stand for "continuous" and "Temkin": Temkin's examples are the known failures of the exchange property. Every known failure has a derivation that is not continuous. So the existence of CT fields is a sharp form of the open problem on (O1-bi, cont). Section 9.93 later shows that no field of the data of T5-R has $\tau(F) = 1$ and full $p$-degree (Theorem 9.93.2). So there is no CT field, and the hypothesis of Lemma 9.73.5 holds for no field.

We prove five main facts.

1. The class (O1-bi, cont) has an exact description, with a list of properties (Proposition 9.73.2). No known field lies in it (Remark 9.73.3).
2. At full $p$-degree a field is closed in each of its purely inseparable extensions, and a dense subfield of the same transcendence degree gives a separable extension (Lemma 9.73.4). This needs no hypothesis on the value group or on the residue field.
3. The list of tools of Proposition 9.62.6 can be extended by Theorem 4.1.3, Proposition 3.60.17 and tools of Sections 9.51, 9.60 and 9.66. On the full-$p$-degree part of (O) the conclusion of Proposition 9.62.6 does not change (Proposition 9.73.8).
4. If Temkin's inseparable local uniformization works with a Frobenius root $F^{1/p^n}$, then it gives a regular center on a model of $F$ itself (Proposition 9.73.9). At full $p$-degree each descent from Temkin's extension is a descent along a step that is not dense. The handbook has no tool for such a step.
5. The statements (CT), (CT$_h$) and (CT$_{bi}$) are related to (N1'), (TERM), (EX-O) and Question 9.11.21 (Theorem 9.73.11). The statement (N2-cont) splits into the part where (TERM) holds and the part where it fails (Remark 9.73.12).

The section has five parts. Part A defines CT fields and describes (O1-bi, cont). Part B proves two lemmas, one on the full $p$-degree and one on henselian presentations. Part C applies them to henselian good pairs and to the full-$p$-degree part of (O) with $\tau = 1$. Part D goes through the tools of the handbook one by one. Part E collects the relations among the open statements.

The section proves no case of M on (O1-bi, cont). It does not show that this class is empty, and it does not show that it is not empty. Section 9.93 shows that it is empty.

### Setting

We use the setting and the notation of Sections 9.11, 9.46, 9.62 and 9.66. So $(x, t_1, t_2)$ are data of T5-R (Definition 9.1.4), $K_0 = k(x)$, $E = K_0(t_1)$ and $F = K_0(t_1, t_2)$, with $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E) < \infty$. The field $k$ is algebraically closed, so it is perfect. By Lemma 9.1.2, $F$ is a valued function field over $k$ of rank one and of transcendence degree $m + 2$, and $\hat F$ is immediate over $K_0$. We fix a big field $\mathbb{M}$ (Section 9.8). For a set $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure in $\mathbb{M}$ of $K_0(S)^{ac}$, and for $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$. The invariant $\tau(F)$ is that of Definition 9.8.1. Henselizations are taken in $\mathbb{M}$, and $B^h$ or $h(B)$ is the henselization of a field $B$. Since $\nu$ has rank one, $B^h$ lies in the completion $\hat B$ (Theorem 4.2.11, part 3). We put $N_1 = h(E)$ and $N_2 = F^h$.

Closures. Each field $\operatorname{cl}(S)$ is complete and algebraically closed (Lemma 9.8.2, part 1). So if $y \in \operatorname{cl}(w)$, then $K_0(y)^{ac} \subseteq \operatorname{cl}(w)$, and $\operatorname{cl}(y) \subseteq \operatorname{cl}(w)$. Also, if $B \subseteq \operatorname{cl}(S)$ and $B' / B$ is algebraic, then $B' \subseteq \operatorname{cl}(S)$.

The derivations and the $p$-degree. As in Section 9.11, $\partial_1$ is the derivation of $F$ over $k(x, t_2)$ with $\partial_1t_1 = 1$, and $\partial_2$ is the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$. A derivation is continuous if and only if it is bounded (Lemma 9.11.2). The number $[\hat F : \hat F^p]$ is the *$p$-degree* of $\hat F$. It is at most $p^{m+2}$ (Theorem 9.11.3, part 1). We say that $F$ has *full $p$-degree* if $[\hat F : \hat F^p] = p^{m+2}$. By Lemma 9.11.11, part 2, this holds if and only if $\partial_1$ and $\partial_2$ are both continuous. The $p$-degree does not depend on the order of $t_1$ and $t_2$.

$p$-bases. Let $G$ be a field of characteristic $p$, and let $B = (b_1, \dots, b_n)$ be elements of $G$. For $\alpha = (\alpha_1, \dots, \alpha_n)$ with $0 \le \alpha_i < p$ we write $B^\alpha = b_1^{\alpha_1} \cdots b_n^{\alpha_n}$. The family $B$ is a *$p$-basis* of $G$ if the $p^n$ monomials $B^\alpha$ form a basis of $G$ over $G^p$. Then $[G : G^p] = p^n$.

The classes. The class (O) is that of Definition 9.10.15. The classes (O1), (O2), (O1-K) and (O1-W) are those of Theorem 9.11.17, and (O1-W, cont) is the set of the fields of (O1-W) on which $\partial_1$ is continuous (Section 9.46). The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, and (O1-bi) is the set of the fields of (O) with bi-closed data. The classes (O1-bi, cont) and (O1-bi, disc), the statements (N2-cont) and (N2-disc), and the class $\mathcal H(F) = \{E' : k \subseteq E' \subseteq F,\ F \subseteq E'^h\}$ are those of Section 9.62. On a field of (O) with $\tau(F) = 1$ we may and do assume $F \subseteq \operatorname{cl}(t_2)$ (Theorem 9.11.10, part 5). The statements (N1), (N2) and (N1') are those of Theorem 9.46.5. FIN at $U = k(x, t_2)$ and at $U' = k(x, t_1)$ is as in Section 9.62.

Presentations. As in Section 9.66, a *henselian presentation* of $F^h$ is a pair $(a, b)$ of elements of $F^h$ with $F^h = h(K_0(a, b))$. The pair $(t_1, t_2)$ is one. The presentation *has M* if M($K_0(a, b)$) holds. It is *bi-closed* if $a \in \operatorname{cl}(b)$ and $b \in \operatorname{cl}(a)$, that is, if $K_0(a, b) \subseteq \operatorname{cl}(a) \cap \operatorname{cl}(b)$. A *henselian good pair for $N_2$* is that of Definition 9.24.17, part 1, and (TERM) *holds at* $F$ if the statement (TERM) of Definition 9.24.17, part 2, holds for $F$. On a field of (O), (TERM) at $F$ says that $N_2$ has a henselian good pair (Proposition 9.24.18, part 1). A *datum of Theorem 9.4.6*, configuration (R) and the property (EX-O) are those of Section 9.66. Where a tool of Section 9.60 needs it, we use Setting G of that section. Each field of the data of Target T5 is in Setting G, and then $\tau_x(F) = \tau(F)$.

The separability constant. For a field $L \subseteq \mathbb{M}$ and an element $a \in \mathbb{M}$ that is separable algebraic over $L$, $\kappa_L(a)$ is the largest value $\nu(a - \sigma a)$ over the $L$-conjugates $\sigma a \ne a$ of $a$ (Section 9.11). It is not defined for a purely inseparable element $a \notin L$.

### Part A. CT fields and the description of (O1-bi, cont)

The open half (N2-cont) concerns fields of full $p$-degree with $\tau = 1$. We first name the fields of this kind whose data are not bi-closed. Then we collect what the handbook already knows about (O1-bi, cont).

**Definition 9.73.1 (CT fields and three statements).**

1. A *CT field* is a field $F$ of the data of T5-R with $\tau(F) = 1$, $[\hat F : \hat F^p] = p^{m+2}$, and data that are not bi-closed, that is, $F \not\subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$.
2. (CT) is the statement: no CT field exists. Equivalently, every field of the data of T5-R with $\tau = 1$ and full $p$-degree has bi-closed data.
3. (CT$_h$) is the statement: for each field $F$ of (O) with $\tau(F) = 1$ and full $p$-degree, every henselian presentation of $F^h$ is bi-closed.
4. (CT$_{bi}$) is the statement: no field of (O1-bi, cont) has a henselian presentation that is not bi-closed.

Status: a definition of this project from the n2cont research notes, checked by the referee report on them.

This statement is not in Lean.

The statement (CT) has a form that uses only one derivation. It is equivalent to the following statement: for the data of T5-R with $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $\partial_1$ continuous, also $F \subseteq \operatorname{cl}(t_1)$. Indeed, assume (CT), and let such data have $F \not\subseteq \operatorname{cl}(t_1)$. Then $\partial_2$ is continuous by Theorem 9.12.2, part 1, so $F$ has full $p$-degree by Lemma 9.11.11, part 2. Its data are not bi-closed, so $F$ is a CT field, against (CT). Conversely, assume the statement, and let $F$ be a CT field. Apply Lemma 9.73.5 below to the presentation $(t_1, t_2)$. Part 4 gives $t_1 \in \operatorname{cl}(t_2)$ or $t_2 \in \operatorname{cl}(t_1)$, and part 2 shows that $(x, t_2, t_1)$ are again data of T5-R. So after a swap we may assume $F \subseteq \operatorname{cl}(t_2)$. Both derivations are continuous, so the statement gives $F \subseteq \operatorname{cl}(t_1)$, and the data are bi-closed. This is a contradiction. Lemma 9.73.5 does not use this remark.

**Proposition 9.73.2 (the description of (O1-bi, cont)).** Let $F$ lie in (O), with $F \subseteq \operatorname{cl}(t_2)$ if $\tau(F) = 1$. The following are equivalent.

- (a) $F$ lies in (O1-bi, cont).
- (b) $\tau(F) = 1$, the data are bi-closed, and $[\hat F : \hat F^p] = p^{m+2}$.
- (c) $\operatorname{cl}(t_1) = \operatorname{cl}(t_2) \supseteq F$, and $\partial_1$ and $\partial_2$ are both continuous.

Each such $F$ has the following properties.

1. $(x, t_1, t_2)$ is a $p$-basis of $\hat F$.
2. $F$ is of pure Type I: $t_1$ is transcendental over $L_{t_2}$, and $t_2$ is transcendental over $L_{t_1}$.
3. Condition (C) fails for every choice of coordinates. No field $G \subseteq \hat F$ that is finitely generated over $k$ with $\hat G = \hat F$ is algebraic over the closure of a field $E'' \subseteq \hat F$ that is finitely generated over $k$ with $\operatorname{trdeg}_kE'' \le m + 1$.
4. Let $E'$ be a subfield of $F$ with $k \subseteq E'$ that is dense in $F$. Then $\operatorname{trdeg}_kE' = m + 2$, $F/E'$ is finite and separable, and $E' \in \mathcal H(F)$.
5. $F$ is not in (O1-K), in either order of $t_1$ and $t_2$. It lies in (O1-W, cont) in both orders.
6. Put $L = L_{t_2}$ and $L' = L_{t_1}$. Neither $A(U)$ nor $A(U')$ is dense in $\hat F$. Neither $S_L$ nor $S_{L'}$ is dense in $\hat F$.
7. Let $w \in F$ be transcendental over $K_0$, and let $y \in F^h$ with $F \subseteq h(K_0(w)(y))$. Then $y$ has algebraic type over $K_0(w)$, and $y$ is not dense over $K_0(w)$. Each sequence $a_n \in K_0(t_1)^{ac}$ with $a_n \to t_2$ has $[K_0(t_1, a_n) : K_0(t_1)] \to \infty$. The same holds with $t_1$ and $t_2$ exchanged.
8. Let $\partial_1$ be bounded with the constant $C$. Then $\nu(t_1 - a) \le \max(C, \kappa_L(a))$ for each $a \in \mathbb{M}$ that is separable algebraic over $L$. The same holds with $t_1$ and $t_2$ exchanged. The separable elements are dense in $L^{ac}$ (Section 9.11, after Lemma 9.11.12), so this bound controls every approximation of $t_1$ from $L^{ac}$.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R1 of the report: in part 8 the element $a$ is separable over $L$.

This statement is not in Lean.

*Proof.* (a) and (b). The class (O1-bi) is the set of the fields of (O) with bi-closed data, and (O1-bi, cont) is its part where $\partial_1$ and $\partial_2$ are both continuous. By Lemma 9.11.11, part 2, this is the part of full $p$-degree. Bi-closed data give $F \subseteq \operatorname{cl}(t_1)$. On (O) we have $t_1, t_2 \notin \operatorname{cl}(\emptyset)$ (Theorem 9.10.16, part 3), so $F \not\subseteq \operatorname{cl}(\emptyset)$ and $\tau(F) = 1$.

(b) and (c). On (O1-bi), Proposition 9.62.8, part 1, gives $\operatorname{cl}(t_1) = \operatorname{cl}(t_2) = \operatorname{cl}(F)$. Conversely, $\operatorname{cl}(t_1) = \operatorname{cl}(t_2) \supseteq F$ says that the data are bi-closed, and then $\tau(F) = 1$ as above. The continuity of both derivations is the full $p$-degree by Lemma 9.11.11, part 2.

(1) Theorem 9.11.3, part 1, gives $\hat F = \hat F^p(x, t_1, t_2)$. Each of the $m + 2$ elements satisfies $y^p \in \hat F^p$, so the $p^{m+2}$ monomials in $x, t_1, t_2$ with exponents below $p$ span $\hat F$ over $\hat F^p$. Since $[\hat F : \hat F^p] = p^{m+2}$, they form a basis.

(2) Theorem 9.10.16, part 4, in both orders, and Proposition 9.62.8, part 2.

(3) Lemma 9.62.3, part 2, and Theorem 9.62.12, part 3.

(4) By Proposition 9.62.4, part 1, $\operatorname{trdeg}(F/E') \ge 1$ would force $[\hat F : \hat F^p] \le p^{m+1}$. So $\operatorname{trdeg}_kE' = m + 2$. Lemma 9.73.4, part 3, below shows that $F/E'$ is separable, and $F/E'$ is finite because $F$ is finitely generated and algebraic over $E'$. Proposition 9.62.4, part 2, gives $E' \in \mathcal H(F)$.

(5) In (O1-K) the element $t_1$ is Krasner approximable over $L_{t_2}$, so $\partial_1$ is not continuous (Proposition 9.11.14, part 1). The swap of Theorem 9.11.10 keeps (O) and bi-closed data, and it exchanges $\partial_1$ and $\partial_2$. Both derivations are continuous, so neither order gives a field of (O1-K). By Theorem 9.11.17 each order gives a field of (O1-W), and there $\partial_1$ is continuous.

(6) Proposition 9.55.7, part 1, in contrapositive form, for both orders. For $S_L$, Proposition 9.16.10, part 1, with the bounded $\partial_1$; for $S_{L'}$, the same after the swap.

(7) Proposition 9.62.8, parts 3 and 4.

(8) Lemma 9.11.12, part 2, in both orders. $\square$

Part 8 is the only quantitative statement that continuity gives. It is not useful for $a \in L^{ac}$ that is purely inseparable over $L$, because then $\kappa_L(a)$ is not defined. This costs nothing, because such an $a$ is a limit of separable elements (Exercise 3).

**Remark 9.73.3 (known fields and emptiness).** No known field lies in (O1-bi, cont). The only known field of cell 4 is the field $F_{ex}$ of Section 9.71 (Corollary 9.79.3). Its data are not bi-closed, so it does not lie in (O1-bi). The candidate fields fail as follows.

- Example 9.55.1. There $t_2$ is algebraic over $L_{t_1}$, so (C) holds by Theorem 9.11.3, part 2. By Theorem 9.11.3, part 3, the $p$-degree is $p^{m+1}$.
- The bi-closed Krasner limit field of Theorem 9.58.7. Both of its derivations are not continuous.
- The field of Theorem 9.71.8, on which the exchange property fails. Its data are not bi-closed, and its derivation $\partial_1$ is not continuous (Section 9.71).
- The examples of Temkin [Te], over complete bases (Remarks 9.15.20 and 9.55.4). In them the derivation on the open side is not bounded.
- The fields of the families of Proposition 9.51.11. By its parts 3 and 4 they have (C), so their $p$-degree is less than $p^{m+2}$ (Lemma 9.11.11, part 3).

On emptiness we know three things.

1. Let FIN hold at $U$ and at $U'$ for each field of (O1-bi). Then no field of (O1-bi) with $\delta = 1$ lies in (O1-bi, disc) (Theorem 9.62.12, part 4). If FIN holds at both bases for each field of (O), then no field of (O) has $\delta = 1$ (Corollary 9.15.18, part 3). Both claims need no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). The claims that (O1-bi) is equal to (O1-bi, cont) and that each field of (O) has full $p$-degree are open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that their proofs used. So FIN does not empty (O1-bi, cont). It moves all of (N2) onto this class, except possibly the fields of (O1-bi, disc) with $\delta = 2$. Section 9.93 shows that (O1-bi, cont) is empty. So under this hypothesis (O1-bi) has no field with $\delta \le 1$, and Corollary 9.93.11, part 6, which says that (O1-bi) is empty, is open at $\delta = 2$.
2. A negative answer to the third part of Question 9.11.21 (no field of the data of T5-R with $\tau = 1$ and full $p$-degree) empties (O1-bi, cont), because each of its fields is such a field (Proposition 9.73.2, (b)). It also makes every statement of Part E vacuous. Section 9.93 gives this negative answer (Theorem 9.93.2).
3. Nothing in the handbook decides the third part of Question 9.11.21. Section 9.93 later decides it (Theorem 9.93.2).

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R10(a) of the report: the citations for the known fields.

This statement is not in Lean.

*Proof.* The proofs are given in the items. $\square$

### Part B. The full $p$-degree and henselian presentations

This part proves two lemmas. The first is a fact about $p$-bases: if a finitely generated field has a completion of the largest possible $p$-degree, then the completion adds no $p$-th roots. The second shows that every henselian presentation of a field of full $p$-degree with $\tau = 1$ is again a field of the same kind.

**Lemma 9.73.4 (full $p$-degree and purely inseparable elements).** Let $G \subseteq \mathbb{M}$ be a field that is finitely generated over the perfect field $k$, with $\operatorname{trdeg}_kG = n$. Let $G$ carry the restriction of $\nu$, which is nontrivial of rank one, and let $\hat G$ be its closure in $\mathbb{M}$. Assume $[\hat G : \hat G^p] = p^n$. Then:

1. Every $p$-basis of $G$ is a $p$-basis of $\hat G$. The field $G$ has a $p$-basis with $n$ elements.
2. $\hat G \cap G^{1/p^\infty} = G$. That is, if $z \in \hat G$ and $z^{p^e} \in G$ for some $e \ge 0$, then $z \in G$.
3. Let $E \subseteq G$ be dense in $G$, with $k \subseteq E$ and $\operatorname{trdeg}_kE = n$. Then $G/E$ is separable.
4. No field $G' \subseteq G$ with $\hat G' = \hat G$ and $\operatorname{trdeg}_kG' = n$ has the form $G' = E(z)$ with $E$ dense in $G'$, $z^p \in E$ and $z \notin E$. In particular, let $F$ be a field of the data of Target T5 of full $p$-degree. Then no field of $\mathcal H(F)$ has the form $E(z)$ of Question 3.45.16.
5. Let $F$ be a field of the data of Target T5 of full $p$-degree, and let $F \subsetneq L \subseteq F^{1/p^\infty}$, with $L \subseteq \mathbb{M}$. Then $L \cap \hat F = F$. So $F$ is closed in $L$, $F$ is not dense in $L$, and $L$ does not lie in $\hat F$.

The lemma uses no hypothesis on the value group or on the residue field of $G$.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R2 of the report: in part 4 the facts on $\mathcal H(F)$ come from $G' \subseteq F \subseteq G'^h \subseteq \hat G'$.

This statement is not in Lean.

*Proof.* We first find a $p$-basis of $G$. The field $G$ is finitely generated over the perfect field $k$, so it has a separating transcendence basis $B = (b_1, \dots, b_n)$. Since $k$ is perfect, $k(B)^p = k(b_1^p, \dots, b_n^p)$, and the monomials $B^\alpha$ form a basis of $k(B)$ over $k(B)^p$. The extension $G/k(B)$ is finite and separable, so $G = G^p \cdot k(B) = G^p[B]$. So the $p^n$ monomials $B^\alpha$ span $G$ over $G^p$. As in the Setting of Section 9.62, $[G : G^p] = p^n$ (Lemma 9.8.18). So the monomials form a basis, and $B$ is a $p$-basis of $G$ with $n$ elements.

(1) Let $B$ be a $p$-basis of $G$. It has $n$ elements, because $[G : G^p] = p^n$. The map $y \mapsto y^p$ is an injective ring homomorphism of $\hat G$ onto $\hat G^p$, and $\nu(y^p) = p\nu(y)$. So it maps Cauchy sequences to Cauchy sequences in both directions, and $\hat G^p$ is complete. Put $W = \sum_\alpha \hat G^p B^\alpha$. It is a finite-dimensional vector space over the complete field $\hat G^p$, so it is closed in $\hat G$ (the proof of Lemma 9.62.1, part 1). It contains $G^p B^\alpha$ for each $\alpha$, so it contains $G = \sum_\alpha G^p B^\alpha$. Since it is closed, it contains $\hat G$. So the $p^n$ monomials span $\hat G$ over $\hat G^p$. Since $[\hat G : \hat G^p] = p^n$, they form a basis.

(2) First let $e = 1$, and put $f = z^p \in G$. Since $G = \sum_\alpha G^p B^\alpha$, there are $g_\alpha \in G$ with $f = \sum_\alpha g_\alpha^p B^\alpha$. Also $f = z^p \cdot B^0$ with $z^p \in \hat G^p$. Both expansions have coefficients in $\hat G^p$, because $G^p \subseteq \hat G^p$. By part 1 the $B^\alpha$ are linearly independent over $\hat G^p$. So $g_\alpha = 0$ for $\alpha \ne 0$, and $z^p = g_0^p$. The map $y \mapsto y^p$ is injective, so $z = g_0 \in G$. For $e \ge 2$, the element $z^{p^{e-1}}$ lies in $\hat G$, and its $p$-th power lies in $G$. So the case $e = 1$ gives $z^{p^{e-1}} \in G$. Repeat this with $z^{p^{e-2}}$, and so on, down to $z$.

(3) Let $E_s$ be the separable closure of $E$ in $G$. The field $G$ is algebraic over $E$, because both have transcendence degree $n$, and it is finitely generated, so $G/E$ is finite. So $G/E_s$ is finite and purely inseparable. Suppose that $G \ne E_s$. Take $y \in G \setminus E_s$, and let $e \ge 1$ be the least exponent with $y^{p^e} \in E_s$. Then $z = y^{p^{e-1}}$ satisfies $z \notin E_s$ and $z^p \in E_s$. The field $E_s$ contains $E$, so it is dense in $G$, and $\hat E_s = \hat G$. It is a subfield of a finitely generated extension of $k$, so it is finitely generated over $k$, and $\operatorname{trdeg}_kE_s = n$. So $E_s$ satisfies the hypotheses of the lemma. Part 2 for $E_s$, with $z \in G \subseteq \hat E_s$ and $z^p \in E_s$, gives $z \in E_s$. This is a contradiction. So $G = E_s$, and $G/E$ is separable.

(4) Suppose $G' = E(z)$ is such a field. Then $E$ is dense in $G'$, so $\hat E = \hat G' = \hat G$. The field $E$ is finitely generated over $k$, and $\operatorname{trdeg}_kE = n$, because $G'/E$ is finite. So $E$ satisfies the hypotheses of the lemma. Part 2 for $E$, with $z \in \hat E$ and $z^p \in E$, gives $z \in E$. This is a contradiction. For the second claim, put $G = F$ and $n = m + 2$, and let $G' \in \mathcal H(F)$. Then $G' \subseteq F \subseteq G'^h \subseteq \hat G'$, so $\hat G' = \hat F$. Also $F/G'$ is algebraic, so $\operatorname{trdeg}_kG' = m + 2$. The first claim applies.

(5) Let $y \in L \cap \hat F$. Then $y^{p^e} \in F$ for some $e$. Part 2 with $G = F$ and $n = m + 2$ gives $y \in F$. So $L \cap \hat F = F$. If $F$ were dense in $L$, then $L \subseteq \hat F$, so $L = L \cap \hat F = F$, against $L \ne F$. For the same reason $L \not\subseteq \hat F$. $\square$

Part 4 shows that the extra tool of Proposition 9.62.6, part 6, never applies at full $p$-degree. The first field of a chain that lies in $\mathcal H(F)$ would be a field $E''(z)$ with $E''$ dense in it, $z^p \in E''$ and $z \notin E''$, and part 4 excludes such a field. Part 5 says that a field of full $p$-degree sees each purely inseparable extension as a discrete jump. This matters for Temkin's theorem in Part D.

**Lemma 9.73.5 (henselian presentations at full $p$-degree).** Let $F$ be a field of the data of T5-R with $\tau(F) = 1$ and $[\hat F : \hat F^p] = p^{m+2}$. Let $(a, b)$ be a henselian presentation of $F^h$, and put $K = K_0(a, b)$. Then:

1. $K^h = F^h$, $\hat K = \hat F$, $\operatorname{trdeg}_kK = m + 2$ and $[\hat K : \hat K^p] = p^{m+2}$.
2. The distances $\operatorname{dist}(a, K_0)$, $\operatorname{dist}(b, K_0)$, $\operatorname{dist}(b, K_0(a))$ and $\operatorname{dist}(a, K_0(b))$ are finite. So $a, b \notin \operatorname{cl}(\emptyset)$, and $(x, a, b)$ and $(x, b, a)$ are both data of T5-R for $K$, with $\lambda_1 < \infty$.
3. Both derivations of $K$, over $K_0(b)$ and over $K_0(a)$, are continuous.
4. $\tau(K) = 1$. For each set $S \subseteq \mathbb{M}$, $F \subseteq \operatorname{cl}(S)$ if and only if $K \subseteq \operatorname{cl}(S)$. Also $a \in \operatorname{cl}(b)$ or $b \in \operatorname{cl}(a)$.
5. If $(a, b)$ is not bi-closed, then $K$ is a CT field. If $a \in \operatorname{cl}(b)$, the order $(x, a, b)$ has $K \subseteq \operatorname{cl}(b)$, as in Theorem 9.11.17.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R10(b) of the report: the citations in parts 2 and 4.

This statement is not in Lean.

*Proof.* (1) By hypothesis $h(K) = F^h$. The henselization lies in the completion, so $K$ is dense in $K^h = F^h$. The field $F^h$ contains $F$ and lies in $\hat F$, so its closure is $\hat F$. So $\hat K = \hat F$. The field $F^h$ is algebraic over $K$ and over $F$, so $\operatorname{trdeg}_kK = \operatorname{trdeg}_kF = m + 2$. The $p$-degree of $\hat K = \hat F$ is $p^{m+2}$ by hypothesis.

(2) The field $K$ is finitely generated over $k$, $K \subseteq \hat F$, and $\hat K = \hat F$ has full $p$-degree. So Lemma 9.62.3, part 2, applies to $G = K$: the field $K$ is algebraic over the closure of no finitely generated field $E'' \subseteq \hat F$ with $\operatorname{trdeg}_kE'' \le m + 1$. Suppose that $\operatorname{dist}(b, K_0(a)) = \infty$. Then $b \in L_a$, so $K \subseteq L_a$, and $L_a$ is the closure of $K_0(a) \subseteq \hat F$, of transcendence degree at most $m + 1$. This is a contradiction. The same argument works for $\operatorname{dist}(a, K_0(b))$. Suppose that $\operatorname{dist}(a, K_0) = \infty$. Then $a \in \hat K_0 \subseteq L_b$, so $K \subseteq L_b$, with the same contradiction. The same works for $b$.

Since $\operatorname{trdeg}_kK = m + 2$ and $K = K_0(a, b)$, the elements $a$ and $b$ are algebraically independent over $K_0$. So $a$ is transcendental over $K_0$, $a \in \hat F$, and $\operatorname{dist}(a, K_0) < \infty$. Proposition 9.8.6 gives $a \notin \operatorname{cl}(\emptyset)$. The same holds for $b$.

The field $K$ lies in $F^h \subseteq \hat F$, and $\hat F$ is immediate over $K_0$. So $K_0(a)$ is immediate over $K_0$, and $K$ is immediate over $K_0(a)$. The element $b$ is transcendental over $K_0(a)$, and $\operatorname{dist}(b, K_0(a)) < \infty$. So $(x, a, b)$ are data of Target T5 (Definition 9.1.1) with $\lambda_2 < \infty$, that is, data of T5-R, and $\lambda_1 = \operatorname{dist}(a, K_0) < \infty$. The same argument works for $(x, b, a)$.

(3) Lemma 9.11.11, part 2, for the data $(x, a, b)$ of $K$, with $\hat K = \hat F$ of full $p$-degree.

(4) Let $F \subseteq \operatorname{cl}(S)$. The field $\operatorname{cl}(S)$ is algebraically closed, and $F^h$ is algebraic over $F$, so $K \subseteq F^h \subseteq \operatorname{cl}(S)$. Conversely, if $K \subseteq \operatorname{cl}(S)$, then $F \subseteq K^h \subseteq \operatorname{cl}(S)$ in the same way. This is also Lemma 9.60.1. By Definition 9.8.1, $\tau(K) = \tau(F) = 1$. So $a, b \in \operatorname{cl}(u)$ for some $u \in \mathbb{M}$. By part 2, $a, b \notin \operatorname{cl}(\emptyset)$. Theorem 9.8.4 (two against one) gives $a \in \operatorname{cl}(b)$ or $b \in \operatorname{cl}(a)$.

(5) By parts 1, 2 and 4, $K$ is a field of the data of T5-R with $\tau(K) = 1$ and full $p$-degree. If $(a, b)$ is not bi-closed, its data are not bi-closed, so $K$ is a CT field. If $a \in \operatorname{cl}(b)$, then $K = K_0(a, b) \subseteq \operatorname{cl}(b)$. $\square$

So the class "data of T5-R with $\tau = 1$ and full $p$-degree" is closed under the passage to any henselian presentation. A presentation that is not bi-closed is a CT field. For a field of (O), Lemma 9.74.3 gives parts 1 and 2 and the failure of (C) in Setting G. The new content of Lemma 9.73.5 is the full $p$-degree of the presentation and part 3.

### Part C. Henselian good pairs and the part of (O) with $\tau = 1$

Section 9.66 showed that a henselian good pair on a field of (O) with $\tau = 1$ ends in configuration (R) and breaks the exchange property (Corollary 9.66.11 and Proposition 9.66.13). Lemma 9.73.5 adds the information on continuity.

**Corollary 9.73.6 (the exchange failure is continuous at full $p$-degree).** Let $F$ lie in (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$. Let $(t'_1, t'_2)$ be a henselian good pair for $N_2$, and put $K = K_0(t'_1, t'_2)$.

1. $t'_1 \in \operatorname{cl}(t'_2) \setminus \operatorname{cl}(\emptyset)$, $t'_2 \notin \operatorname{cl}(t'_1)$, $F \subseteq \operatorname{cl}(t'_2)$, $F \not\subseteq \operatorname{cl}(t'_1)$ and $t'_1 \notin F$.
2. $(x, t'_1, t'_2)$ are data of T5-R for $K$, and $K$ lies in cell 2 for these data. M($K$) holds. Also $K \subseteq \operatorname{cl}(t'_2)$, $K \not\subseteq \operatorname{cl}(t'_1)$ and $\operatorname{cl}(t'_2) = \operatorname{cl}(t_2)$. If $F$ lies in (O1-bi), then this field is $\operatorname{cl}(t_1) = \operatorname{cl}(F)$.
3. There is an isometric field embedding $\varphi$ of $\operatorname{cl}(t_2)$ into itself over $\operatorname{cl}(\emptyset)$ with the image $\operatorname{cl}(t'_1)$. It is not surjective, and $\varphi(t'_2)$ is algebraic over $K_0(t'_1)$. If $F$ lies in (O1-bi), it is a non-surjective isometric self-embedding of $\operatorname{cl}(F)$ over $\operatorname{cl}(\emptyset)$.
4. Let $F$ have full $p$-degree, in particular let $F$ lie in (O1-bi, cont). Then $K$ is a CT field with M, and both of its derivations are continuous.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R3 of the report: $K$ lies in cell 2, and Theorem 9.3.3 gives M($K$) for each $\lambda_1$. Parts 1 and 3 are Corollary 9.66.11, part 2, and Proposition 9.66.13, parts 1 and 3. Part 4 is new. Part 4 has no instance: no field of (O) with $\tau(F) = 1$ has full $p$-degree (Theorem 9.93.2). Section 9.94 shows that the hypothesis is never met (Corollary 9.94.9, part 1).

This statement is not in Lean.

*Proof.* (1) By Proposition 9.66.7, part 1, the pair $(F, x)$ lies in $(\mathrm O)_G$. Corollary 9.66.11, part 2, gives $t'_2 \notin \operatorname{cl}(t'_1)$, $t'_1 \in \operatorname{cl}(t'_2) \setminus \operatorname{cl}(\emptyset)$, $F \subseteq F^h \subseteq \operatorname{cl}(t'_2)$, $F \not\subseteq \operatorname{cl}(t'_1)$ and $t'_1 \notin F$. This is also Proposition 9.66.13, part 1.

(2) The element $t'_1$ does not lie in $\operatorname{cl}(\emptyset)$. This field contains $K_0^{ac}$ and $\hat K_0$. So $t'_1$ is transcendental over $K_0$, and $\lambda_1(K) = \operatorname{dist}(t'_1, K_0) < \infty$. The element $t'_2$ is transcendental over $K_0(t'_1)$ by Definition 9.24.17, part 1. The field $K$ lies in $F^h \subseteq \hat F$, which is immediate over $K_0$. So $K_0(t'_1)$ is immediate over $K_0$, and $K$ is immediate over $K_0(t'_1)$. Suppose that $\operatorname{dist}(t'_2, K_0(t'_1)) = \infty$. Then $t'_2 \in L_{t'_1} \subseteq \operatorname{cl}(t'_1)$, against part 1. So $\lambda_2(K) < \infty$, and $(x, t'_1, t'_2)$ are data of T5-R.

The element $t'_2$ is good over $K_0(t'_1)$ and not dense over it. By the definition of a good element (Section 9.46), it has transcendental type over $K_0(t'_1)$. So $K$ lies in cell 2, and Theorem 9.3.3 gives M($K$), for each value of $\lambda_1$. Corollary 9.66.11, part 2, also contains M($K$).

Since $t'_1 \in \operatorname{cl}(t'_2)$, $K \subseteq \operatorname{cl}(t'_2)$. Since $t'_2 \notin \operatorname{cl}(t'_1)$, $K \not\subseteq \operatorname{cl}(t'_1)$. Next, $t_2 \in F \subseteq \operatorname{cl}(t'_2)$, so $\operatorname{cl}(t_2) \subseteq \operatorname{cl}(t'_2)$. Also $t'_2 \in F^h \subseteq \operatorname{cl}(t_2)$, because $F \subseteq \operatorname{cl}(t_2)$ and $F^h$ is algebraic over $F$. So $\operatorname{cl}(t'_2) \subseteq \operatorname{cl}(t_2)$. On (O1-bi), Proposition 9.62.8, part 1, gives $\operatorname{cl}(t_2) = \operatorname{cl}(t_1) = \operatorname{cl}(F)$.

(3) This is Proposition 9.66.13, part 3, with part 2 above for $\operatorname{cl}(F)$. A second proof: by parts 1 and 2, the field $K$ with the data $(x, t'_1, t'_2)$ satisfies the hypotheses of Proposition 9.55.3, namely $t'_1 \in \operatorname{cl}(t'_2)$ and $t'_1 \notin \operatorname{cl}(\emptyset)$, and its data are not bi-closed. Part 4 of Proposition 9.55.3 gives the embedding, and part 2 above identifies $\operatorname{cl}(t'_2)$.

(4) The pair $(t'_1, t'_2)$ is a henselian presentation of $F^h$, and it is not bi-closed by part 1. The field $F$ is a field of the data of T5-R with $\tau(F) = 1$ and full $p$-degree. Lemma 9.73.5, parts 3 and 5, gives the claim. M($K$) holds by part 2. $\square$

What this adds to Section 9.66. Let $F$ lie in (O1-bi, cont). It lies in cell 4, and $\lambda_1 < \infty$ (Theorem 9.10.16, part 3), so the hypothesis of (TERM) holds at $F$ (Proposition 9.24.18, part 1). So $F^h$ has a henselian good pair if and only if (TERM) holds at $F$. Such a pair breaks the exchange property (Corollary 9.73.6, part 1). This reformulates the question at the end of Part F of Section 9.66, whether the failure of the exchange property in Proposition 9.66.13 can occur on (O1-bi, cont). The same reformulation is the paragraph after Corollary 9.66.14. It does not answer the question. The new content is part 4: when the failure occurs, it is witnessed by a CT field with M, and both of its derivations are continuous. So it is never of the kind of the examples of Temkin or of the field of Theorem 9.71.8, where a derivation is not continuous. Whether it occurs is open. Section 9.93 shows that (O1-bi, cont) is empty, so this case does not occur.

**Corollary 9.73.7 (the full-$p$-degree part of (O) with $\tau = 1$).** Let $F$ lie in (O) with $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and full $p$-degree. Then $F$ lies in (O1-W, cont), and exactly one of the following holds.

- $F \subseteq \operatorname{cl}(t_1)$, and $F$ lies in (O1-bi, cont).
- $F \not\subseteq \operatorname{cl}(t_1)$, and $F$ is a CT field.

Conversely, each field of (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$ has full $p$-degree.

Status: a result of this project from the n2cont research notes, checked by the referee report on them. Section 9.93 shows that the hypothesis holds for no field, and that the converse has no instance (Corollary 9.93.9, parts 3 and 5).

This statement is not in Lean.

*Proof.* Both derivations are continuous (Lemma 9.11.11, part 2). So $F$ is not in (O1-K) (Proposition 9.11.14, part 1), and it lies in (O1-W) with $\partial_1$ continuous (Theorem 9.11.17). If $F \subseteq \operatorname{cl}(t_1)$, the data are bi-closed, and $F$ lies in (O1-bi, cont). Otherwise $F$ is a field of the data of T5-R with $\tau = 1$, full $p$-degree and data that are not bi-closed, that is, a CT field. Conversely, let $F$ lie in (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$. Then $\partial_2$ is continuous by Theorem 9.12.2, part 1, and $\partial_1$ is continuous by the definition of (O1-W, cont). Lemma 9.11.11, part 2, gives full $p$-degree. $\square$

So the full-$p$-degree part of (O) with $\tau = 1$ is the union of (O1-bi, cont) and of the CT fields in (O1-W, cont). By Corollary 9.46.4, part 2, M fails on the second set. The statement (N1') of Theorem 9.46.5, part 4, says that the second set is empty. Section 9.93 shows that both sets are empty (Corollary 9.93.9, parts 3 and 5).

### Part D. The tools of the handbook on (O1-bi, cont)

We now go through the tools of the handbook. Proposition 9.62.6 showed that no chain of a list of tools reaches a field of $\mathcal H(F)$ when $F$ lies in (O) and has full $p$-degree. Section 9.62 left out some tools (its open item 7). We add them here. Then we treat Temkin's theorem, and we sum up where each tool stops.

**Proposition 9.73.8 (the extended list of tools).** Let $F$ lie in (O) with $[\hat F : \hat F^p] = p^{m+2}$. Add the following tools to the tools T1 to T6 of Proposition 9.62.6.

- T7: Theorem 4.1.3, and each tool that concludes M only for fields of transcendence degree at most $m + 1$ over $k$.
- T8: Proposition 3.60.17, parts 1 and 2.
- T9: Theorem 9.51.2, part 4, and Corollary 9.51.3, part 3.
- T10: Proposition 9.60.10, Corollary 9.60.11, part 1, and Theorem 9.66.1, part 2.
- T11: Theorem 9.60.4, part 3, Corollary 9.60.6, part 2, Corollary 9.60.8, part 3, and Corollary 9.60.9.

Define chains with the extended list as in Proposition 9.62.6. Then parts 5 and 6 of Proposition 9.62.6 still hold. In particular no chain contains M($F$). The value of $\tau(F)$ plays no role.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repairs R5, R6 and R10(e) of the report: the proof for T9 goes through the element $u$ of (HF), Theorem 9.66.1 is added to T10, and the proof for T11 works for all coordinates and all $\tau$.

This statement is not in Lean.

*Proof.* We follow the proof of Proposition 9.62.6, part 5. Suppose that some $G_i$ of a chain lies in $\mathcal H(F)$, and let $i$ be the least such index. Put $G = G_i$. By Proposition 9.62.6, parts 1 to 3, we have $\hat G = \hat F$, $\operatorname{trdeg}_kG = m + 2$, $G$ has full $p$-degree, $G$ is algebraic over the closure of no finitely generated field $E'' \subseteq \hat F$ with $\operatorname{trdeg}_kE'' \le m + 1$, and $G$ has no datum of Theorem 9.4.6. The proof of Proposition 9.62.6 excludes T1 to T6 at this index. We show that no new tool concludes M($G$).

- T7. $\operatorname{trdeg}_kG = m + 2 > m + 1$.
- T8. Part 1 of Proposition 3.60.17 works in Setting H, with data $(x', t_1, t_2)$ and $\lambda_2 = \infty$. The values of $x'$ are linearly independent over $\mathbb{Q}$, so $x'$ has at most $m$ elements (Lemma 9.62.3, part 1). The element $t_2$ lies in the closure of $k(x', t_1)$, and each field that part 1 concludes contains $k(x', t_1, t_2)$ and is algebraic over it. If $G$ were such a field, then $t_1 \in G \subseteq \hat F$, and $G$ would be algebraic over the closure of $k(x', t_1)$, of transcendence degree at most $m + 1$. This is excluded. Part 2 of Proposition 3.60.17 concludes M of no field.
- T9. Theorem 9.51.2, part 4, concludes M($F''$) only for $F_{\rm tool} \subseteq F'' \subseteq L$. Here $F_{\rm tool} = k(x', t_1, t_2)$ are data of Target T5 with (HF), that is, $\hat F_{\rm tool} = L_u$ for some $u \in \hat F_{\rm tool}$, and $L$ is a finite immediate extension of $h(F_{\rm tool})$. Let $F'' = G$. Then $G$ is algebraic over $F_{\rm tool}$, because $L$ is. Also $u \in \hat F_{\rm tool} \subseteq \hat G = \hat F$, and $F_{\rm tool} \subseteq L_u$. So $G$ is algebraic over $L_u$, the closure of $k(x', u) \subseteq \hat F$, of transcendence degree at most $m + 1$. This is excluded. Corollary 9.51.3, part 3, concludes M($F''$) for $k(x', t_1, t_2) \subseteq F'' \subseteq F'$, with $F'$ finite over $h(k(x', t_1, t_2))$ and $\lambda_2 = \infty$. Then $t_2$ lies in the closure of $k(x', t_1)$, and $t_1 \in G$. So $G$ is algebraic over the closure of $k(x', t_1)$, which is excluded in the same way.
- T10. Proposition 9.60.10 needs $G$ separable algebraic over $L_u$ for coordinates $x'$ of $G$ and some $u \in G^h \subseteq \hat F$. Corollary 9.60.11, part 1, needs $G$ finite over $k(x', y, t)$ with $t$ in the closure of $k(x', y)$, so $G$ is algebraic over the closure of $k(x', y)$ with $y \in G$. Theorem 9.66.1, part 2, needs $G$ algebraic over $L_u$ with $u \in \hat G = \hat F$. Each of these is excluded.
- T11. Each of these tools concludes M($G$), for coordinates $x'$ of $G$ with $\tau_{x'}(G) = 2$, through Theorem 9.60.4, part 3, applied to $G$ and a henselian presentation $(a, b)$ of $G^h$ over $k(x')$ with M($k(x', a, b)$). This is direct for Theorem 9.60.4, part 3. It holds by the proofs for Corollaries 9.60.6, part 2, and 9.60.9. For Corollary 9.60.8, part 3, it holds after the valued isomorphism $\iota$ of its proof. Theorem 9.60.4, part 2, then gives $s_1, s_2 \in G$ such that $K' = k(x', s_1, s_2)$ is valued-isomorphic over $k(x')$ to $k(x', a, b)$, with $G \subseteq K'^h$. M is invariant under valued isomorphisms, so M($K'$) holds. Lemma 9.60.2, for the coordinates $x'$, gives $\operatorname{dist}(s_2, k(x', s_1)^{ac}) < \infty$. So $(B, \eta) = (k(x', s_1), s_2)$ is a datum of Theorem 9.4.6 for $G$: $k \subseteq B \subseteq G$, $\eta \in G$, $G \subseteq h(B(\eta)) = K'^h$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. This is excluded by Proposition 9.62.6, part 3, which uses no coordinates.

So no $G_i$ lies in $\mathcal H(F)$, and part 5 holds. Part 6 follows as in Proposition 9.62.6. By Lemma 9.73.4, part 4, it has no instance at full $p$-degree. $\square$

This settles open item 7 of Section 9.62 on the full-$p$-degree part of (O). On (O1-bi, disc) that item stays open.

Next we turn to the strongest general result in the inseparable direction, the theorem of Temkin (Volume 5, Theorem 4.1.1). For a perfect $k$ it says the following. Let $X$ be an affine $k$-model of the valuation ring $F^\circ$. Then there are a finite purely inseparable extension $L/F$ and an affine model $X'$ of $F^\circ$ that refines $X$ such that the extension of $F^\circ$ to $L$ is centered on a $k$-smooth point of the normalization $\operatorname{Nr}_L(X')$. The extension $l/k$ of the theorem is trivial, because $k$ is perfect. Each finite purely inseparable $L/F$ lies in $F^{1/p^n}$ for some $n$, where $F^{1/p^n} = \{y \in \mathbb{M} : y^{p^n} \in F\}$. The next proposition treats the largest case $L = F^{1/p^n}$.

**Proposition 9.73.9 (the Frobenius case of Temkin's theorem).** Let $F$ be a function field over the perfect field $k$, let $F^\circ$ be a valuation ring of $F$ that contains $k$, and let $X$ be an affine $k$-model of $F^\circ$. Let $n \ge 0$, put $L = F^{1/p^n}$, and let $X'$ be an affine model of $F^\circ$ that refines $X$ such that the extension $L^\circ$ of $F^\circ$ to $L$ is centered on a $k$-smooth point of $\operatorname{Nr}_L(X')$. Then there is an affine model $Z$ of $F^\circ$ that refines $X'$, and so $X$, such that $F^\circ$ is centered on a regular point of $Z$. This point is $k$-smooth.

So if $F^\circ$ has no regular center on any affine model that refines $X$, then each $L$ that Theorem 4.1.1 of Volume 5 gives for $X$ satisfies $F \subsetneq L \subsetneq F^{1/p^n}$ for each $n$ with $L \subseteq F^{1/p^n}$.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R9 of the report: affine models, and the semilinearity of the Frobenius map. It is relative to Volume 5, Theorem 4.1.1 [Tem13], as cited there.

This statement is not in Lean.

*Proof.* We use the words of Volume 5, Section 4.1. Write $X' = \operatorname{Spec} A'$, with $A' \subseteq F^\circ$ a finitely generated $k$-algebra with fraction field $F$. Let $B'$ be the integral closure of $A'$ in $L$, so $\operatorname{Nr}_L(X') = \operatorname{Spec} B'$. Let $\mathfrak q = \mathfrak m_{L^\circ} \cap B'$ be the center of $L^\circ$. By hypothesis $B'_{\mathfrak q}$ is a regular local ring.

Let $\varphi \colon L \to F$ be the map $y \mapsto y^{p^n}$. It is a ring homomorphism, because the characteristic is $p$. It is injective, and it is onto $F$ by the definition of $L$. So it is a ring isomorphism. On $k$ it is the $n$-th power of the Frobenius map, which is an automorphism $\sigma$ of $k$, because $k$ is perfect. So $\varphi(cy) = \sigma(c)\varphi(y)$ for $c \in k$, that is, $\varphi$ is semilinear over $\sigma$. The extension $L^\circ$ is unique, and $\nu(\varphi(y)) = p^n\nu(y)$. So $\varphi(L^\circ) = F^\circ$ and $\varphi(\mathfrak m_{L^\circ}) = \mathfrak m_{F^\circ}$.

Put $A'' = \varphi(A')$ and $B'' = \varphi(B')$. If $A' = k[g_1, \dots, g_r]$, then $A'' = k[g_1^{p^n}, \dots, g_r^{p^n}]$, because $\varphi(k) = k$. A ring isomorphism keeps integral closures, so $B''$ is the integral closure of $A''$ in $F$. Each $g \in A'$ is a root of $T^{p^n} - g^{p^n} \in A''[T]$, so $A' \subseteq B''$. The ring $B'$ is a finite $A'$-module. This is the finiteness of the integral closure of a domain that is a finitely generated algebra over a field, in a finite extension of its fraction field, a theorem of E. Noether. Volume 5, Proposition 4.2.1, states it for a normal $A'$. So $B''$ is a finite $A''$-module, and $B''$ is a finitely generated $k$-algebra. Its fraction field is $F$, because $A' \subseteq B'' \subseteq F$. Also $B' \subseteq L^\circ$, because $B'$ is integral over $A' \subseteq L^\circ$ and $L^\circ$ is integrally closed. So $B'' \subseteq F^\circ$. Hence $Z = \operatorname{Spec} B''$ is an affine model of $F^\circ$, and it refines $X'$ because $A' \subseteq B''$.

The center of $F^\circ$ on $Z$ is $\mathfrak m_{F^\circ} \cap B'' = \varphi(\mathfrak q)$. The ring isomorphism $\varphi$ maps $B'_{\mathfrak q}$ onto $B''_{\varphi(\mathfrak q)}$. Regularity is a property of the ring alone, so $B''_{\varphi(\mathfrak q)}$ is regular. Over the perfect field $k$, a local ring of a scheme of finite type is smooth over $k$ if and only if it is regular. So the center is $k$-smooth.

For the last claim, let $L$ be given by Theorem 4.1.1 for $X$. If $L = F^{1/p^n}$, the first part gives a regular center on a model that refines $X$. If $L = F$, then $\operatorname{Nr}_L(X')$ is the normalization of $X'$, which is a model of $F^\circ$ that refines $X$. Both are excluded. $\square$

The descent that remains. Let $F$ have full $p$-degree, for example let $F$ lie in (O1-bi, cont), and let $F \subsetneq L \subsetneq F^{1/p^n}$ be the field of Temkin's theorem for some model $X$. By Lemma 9.73.4, part 5, $F$ is closed in $L$. So the descent from $L$ to $F$ is never a completion step. Theorem 3.45.12 and Question 3.45.16 both need density, and they do not apply. By the argument of Proposition 9.73.9, the map $\varphi$ carries the regular center on $\operatorname{Nr}_L(X')$ to a regular center on a model of the subfield $G = L^{p^n}$ of $F$. Here $F^{p^n} \subsetneq G \subsetneq F$, and $F/G$ is purely inseparable. The field $G$ is not dense in $F$ (Exercise 2, from Lemma 9.73.4, part 2). So the descent needed is a descent along a purely inseparable step that is not dense. The handbook has no tool for such a step. Regularity does not descend along purely inseparable extensions in general (Volume 5, Example 4.2.2).

A heuristic. The following two points are not proved. First, Temkin's $L$ depends on the model $X$, while M is a property of the field. So even a descent for one $X$ would not give M($F$). Second, Section 9.27, The next step, proposes a candidate analogue of Theorem 9.4.6 across a purely inseparable step $E' \subseteq F = E'(z)$: a bounded derivation $D$ with $D(E') = 0$ and $Dz = 1$, together with $\operatorname{dist}(z, E') < \infty$. On (O1-bi, cont) both derivations are bounded (Proposition 9.73.2, (c)). So continuity does not exclude this candidate, unlike the dense routes. We see no other direction of the handbook that full $p$-degree does not rule out.

**Remark 9.73.10 (the tools one by one).** Let $F$ lie in (O1-bi, cont). For each tool we say what it gives and the exact step where it stops.

1. Theorems 4.1.2 and 4.1.3. Theorem 4.1.3 gives M for each valued function field of transcendence degree $m + 1$ with residue field $k$ and a finitely generated value group of rational rank $m$. Each field $G$ with $K_0 \subseteq G \subseteq \hat F$ that is finitely generated with $\operatorname{trdeg}_kG = m + 1$ is such a field: $G$ lies in $\hat F$, which is immediate over $K_0$. Examples are $K_0(t_1)$, $K_0(t_2)$ and $K_0(w)$ for each $w \in \hat F$ transcendental over $K_0$. Theorem 4.1.2 gives the henselian rational form at this level. To reach $F$ one needs a step from such a base $B$ to $F$, with $F \subseteq h(B(y))$. For $B = K_0(w)$ with $w \in F$, each such $y$ has algebraic type over $B$ and is not dense (Proposition 9.73.2, part 7). This is exactly the open case. For a general base $B \subseteq F$ with M($B$): a step of transcendental type is excluded by Proposition 9.62.7; a step with $\operatorname{dist}(y, B^{ac}) < \infty$ and M($B(y)$) is excluded by Proposition 9.62.6, part 3; a dense step needs a dense base of transcendence degree at most $m + 1$, which is excluded by Proposition 9.73.2, part 4. The uses of Theorem 4.1.2 at the second level (Theorem 9.10.9 and Proposition 9.60.10) need $F$ algebraic over some $L_u$. Theorem 9.10.16, part 3, excludes this on all of (O).
2. The closure coordinate (Theorem 9.51.2). Its hypothesis (HF) is $\hat F = L_u$ for some $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. Lemma 9.62.1, part 2, gives $[L_u : L_u^p] \le p^{m+1}$, because $K_0(u)$ has transcendence degree $m + 1$. So (HF) fails at full $p$-degree. Proposition 9.51.1, part 4, and Theorem 9.66.1, part 1, give a coordinate $V'$ for each finite extension of $L_u$ inside $\hat F$. But $\hat F$ is never finite over $L_u$ here, because then $F$ would be algebraic over $L_u$, against Lemma 9.62.3, part 2. So the coordinate $V$ never exists.
3. Continuity of the derivations (Section 9.55). By Proposition 9.73.2, parts 6 and 8, the fields $A(U)$, $A(U')$, $S_L$ and $S_{L'}$ are not dense, and the approximations of $t_1$ by separable elements over $L$ obey $\nu(t_1 - a) \le \max(C, \kappa_L(a))$, and symmetrically. Each use of Section 9.55 that produces M is on the other side. Remark 9.55.8 assumes $\partial_1$ not continuous. Theorem 9.55.5 assumes data that are not bi-closed. Proposition 9.55.3, parts 4 and 5, characterizes data that are not bi-closed. On (O1-bi, cont) only the negative information remains: by Proposition 9.55.3, part 5, no non-surjective isometric self-embedding of $\operatorname{cl}(t_2)$ over $\operatorname{cl}(\emptyset)$ maps $t_2$ into $K_0(t_1)^{ac}$. By Corollary 9.73.6, part 3, if (TERM) holds at $F$, there is such an embedding for the pair $(t'_1, t'_2)$. The following is a heuristic, and we do not prove it. The bound of part 8 is the only quantitative output on the continuous side. With Proposition 9.62.8, part 4, it says that $t_1$ is approximated from $L^{ac}$ only by elements of unbounded degree whose separability constant grows at least as fast as the approximation. We found no way to turn this into M or into a contradiction.
4. Completion arguments. Theorem 3.45.12 needs a dense $E \subseteq F$ with M($E$) such that $F$ is separably generated over $E$. Proposition 9.73.2, part 4, forces $E \in \mathcal H(F)$. So Theorem 3.45.12 moves M only inside $\mathcal H(F)$, and it needs M of a member of $\mathcal H(F)$ first. Proposition 9.62.6, part 5, with Proposition 9.73.8, shows that no chain of known tools reaches $\mathcal H(F)$. The dense purely inseparable step of Question 3.45.16 has no instance in $\mathcal H(F)$ (Lemma 9.73.4, part 4). The theorem of Knaf and Kuhlmann [KK09, Theorem 1.5] (Theorem 3.23.2 and Theorem 2.7.7) needs $F$ inside the completion of a subfield $F_0$ on which the valuation is Abhyankar. Such an $F_0 \subseteq F$ is dense in $F$, with residue field $k$ and a value group of rational rank $m$, so $\operatorname{trdeg}_kF_0 = m$ by the Abhyankar equality. Lemma 9.62.1, part 3, then gives $[\hat F : \hat F^p] \le p^m$, against full $p$-degree. Proposition 3.60.17 concludes only inside a closure of transcendence degree $m + 1$ (Proposition 9.73.8, T8). So every completion argument of the handbook needs a dense subfield of smaller transcendence degree, or a dense purely inseparable step. Full $p$-degree excludes both.
5. Henselian rationality (Sections 9.50 and 9.51). The statement (HR-R) for $F$, with $x$ kept, gives henselian presentations of the finite immediate extensions of $N_2$. For $N_2$ itself a presentation exists trivially, namely $(t_1, t_2)$. The useful form is (TERM), a henselian good pair. By Corollary 9.73.6 such a pair on (O1-bi, cont) is a CT presentation with M. Theorem 9.51.5, part 2, derives (HR-R) on $\tau = 1$ from (TERM) and (SEP), so this route needs (TERM). It stops at three places. First, henselian rationality is a statement about $F^h$. The descent from M($K$), with $K^h = F^h$, down to M($F$) is Question 3.59.15 for a finite step $F \subseteq F(\cdot)$ (item 6). Second, a presentation inside $F$, that is, $K = K_0(a, b) \subseteq F$ with $F \subseteq K^h$, lies again in (O) (Proposition 9.62.5 and Theorem 9.66.6, part 1), and M($K$) puts it in (O1-bi) (Theorem 9.66.6, part 2), and so in (O1-bi, cont). This route is circular. Third, let $K = K_0(a, b)$ be any henselian presentation. Then:
   - (C) fails for $K$. If $K \subseteq L_V$, then $L_V \supseteq \hat K = \hat F \supseteq F$, as in the transfer in the proof of Theorem 9.66.6, part 1. This is excluded by Proposition 9.73.2, part 3.
   - $K$ is not in cell 1, by Lemma 9.73.5, part 2.
   - If $K$ lies in cell 2 or cell 3, then $N_2$ has a henselian good pair, and (TERM) holds at $F$. In cell 2 the presentation itself is such a pair. In cell 3 the good pair $(u', v')$ with $K = k(x, u', v')$ is one (Proposition 9.24.18, part 2).
   - Let $K$ lie in cell 4. If $K$ has a datum of Theorem 9.4.6 with base in $K$, then M($K$) holds, and $K$ is not in (O). If it has none, then $K$ lies in (O) (Definition 9.10.15), because (C) fails. Then M($K$) fails if $(a, b)$ is not bi-closed (Corollary 9.46.4, part 2). If $(a, b)$ is bi-closed, then $K$ lies in (O1-bi, cont) by Lemma 9.73.5, and M($K$) is an instance of (N2-cont).
   - In every case the descent of the first place is still needed.
   So henselian rationality never leaves the class of the data of T5-R with $\tau = 1$ and full $p$-degree. The first three cases are also Lemma 9.74.3, parts 2 and 3.
6. The descent from the henselization (Section 9.60). Theorem 9.60.4 needs $\tau_x = 2$ for the finite cross distances of Lemma 9.60.2. On (O1-bi, cont) we have $\tau = 1$ (Proposition 9.73.2), and Remark 9.60.14 explains why Corollary 9.60.7 stops at $\tau = 1$. Proposition 9.60.10, Corollary 9.60.11, part 1, and Theorem 9.66.1 are excluded at full $p$-degree (Proposition 9.73.8, T10). Proposition 9.60.13 treats $\tau = 1$. Let $(t'_1, t'_2)$ be a henselian presentation with M. Then exactly one of the following holds.
   - (i) Case (i) of part 1 or part 2 of Proposition 9.60.13: $t'_2$ is algebraic over $L_s$, separable or not, or the same after the exchange. This case does not occur, because $F$ is algebraic over no $L_u$ (Theorem 9.10.16, part 3).
   - (ii) The presentation is not bi-closed. By Lemma 9.73.5, part 5, it is a CT presentation. Case (ii) of part 1 or part 2 of Proposition 9.60.13 applies. It gives $s \in F$ such that $K_0(s, t'_2)$, or $K_0(t'_1, s)$, is a CT field with M, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_2)$, or for $F \subseteq F(t'_1)$.
   - (iii) The presentation is bi-closed. This is part 3 of Proposition 9.60.13. Both distances to the algebraic closures are infinite, so the move of Lemma 9.4.4 applies to neither coordinate. M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_1, t'_2)$.

   So on (O1-bi, cont), Section 9.60 reduces M($F$) to Question 3.59.15. It does so only after a presentation with M is given. If (TERM) holds at $F$, such a presentation exists, and it is of type (ii) (Corollary 9.73.6). Without (TERM), a presentation with M is, by item 5, either a presentation in cell 4 with a datum of Theorem 9.4.6, which is a CT presentation or a bi-closed one, or a bi-closed presentation that is itself a field of (O1-bi, cont) with M. The handbook neither excludes nor produces either kind. The CT kind is the analogue, for the fields of the data of T5-R, of kind (K2) and configuration (R\*) of Section 9.66 (Proposition 9.66.7, part 4).

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repairs R7, R8 and R10(d) of the report: the exact case split in item 5, the restated case (i) and the corrected summary in item 6, and the immediacy of $G \subseteq \hat F$ in item 1. The paragraph in item 3 that is marked as a heuristic is not proved.

This statement is not in Lean.

*Proof.* The proofs are given in the items. In item 6, the three cases are exclusive and cover all presentations with M: by Lemma 9.73.5, part 4, $t'_1 \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(t'_1)$, and Proposition 9.60.13 sorts the presentations by these two conditions. $\square$

### Part E. Relations among the open statements

We now relate (CT), (CT$_h$) and (CT$_{bi}$) to the statements of Sections 9.11, 9.46 and 9.66.

**Theorem 9.73.11 (relations).**

1. (CT) implies (CT$_h$). Also (CT$_h$) holds if and only if (N1') and (CT$_{bi}$) both hold.
2. (EX-O) implies (CT$_h$).
3. A negative answer to the third part of Question 9.11.21 implies (CT), and it implies that (O1-bi, cont) is empty.
4. Let $F$ lie in (O1-bi, cont), and let (TERM) hold at $F$. Then $F^h$ has a henselian presentation that is not bi-closed, namely a CT presentation with M. So (CT$_{bi}$), together with (TERM) at each field of (O1-bi, cont), implies that (O1-bi, cont) is empty, and then (N2-cont) holds.
5. (CT$_h$), together with (TERM) at each field of (O) with $\tau = 1$, implies that (O) has no field with $\tau = 1$ and full $p$-degree. If also FIN holds at $U$ and at $U'$ for each field of (O), and no field of (O) has $\delta = 2$, then (O) has no field with $\tau = 1$. Then (N1) and (N2) hold, and M holds on (O) if and only if (O2) is empty.
6. Assume (TERM) at each field of (O) with $\tau = 1$. Then (CT$_h$) holds if and only if (O) has no field with $\tau = 1$ and full $p$-degree. If also FIN holds at both bases for each field of (O), and no field of (O) has $\delta = 2$, then (CT$_h$) holds if and only if (O) has no field with $\tau = 1$, and if and only if (EX-O) holds.
7. Assume (CT$_{bi}$), and let $F$ lie in (O1-bi, cont). Then every henselian presentation of $F^h$ with M is bi-closed, so only case (iii) of Remark 9.73.10, item 6, occurs. Every field of (O) with $\tau = 1$ is of kind (K1) (Proposition 9.66.7, part 1), so the kinds of Section 9.66 do not separate these fields. Every route to M($F$) through a henselian presentation with M passes through Question 3.59.15 for $F \subseteq F(a, b)$, with $(a, b)$ bi-closed and M($K_0(a, b)$), or through a presentation inside $F$, which is kind (K1) and circular by Theorem 9.66.6, part 2.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repairs R10(c), R10(f) and R11 of the report: Corollary 9.15.18, part 3, alone gives part 5 under FIN, parts 2 and 6 use the definition of (EX-O) in Section 9.66 and the remark after Corollary 9.66.14, and part 7 is reworded. Section 9.93 gives the negative answer of part 3 (Theorem 9.93.2). So (CT) holds, (CT$_h$) and (CT$_{bi}$) hold vacuously, and (O1-bi, cont) is empty (Corollary 9.93.9, parts 2 and 3). The hypothesis "no field of (O) has $\delta = 2$" in parts 5 and 6 replaces a step that used [KT18, Lemma 2.4] through Corollary 9.15.18, part 3. That corollary holds at $\delta = 1$ (Corollary 9.103.11 with Corollary 9.101.7, part 1), and it is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that its proof used. Without this hypothesis, the claims of parts 5 and 6 under FIN are open. The first claim of part 5 holds without (CT$_h$) and (TERM) (Corollary 9.93.11, part 5). The other claims of Corollary 9.93.11, part 5, hold at $\delta = 1$ and are open at $\delta = 2$. By Corollary 9.94.9, (TERM) fails at each field of (O1-bi, cont), and the hypothesis of parts 5 and 6 holds only if (O) has no field with $\tau = 1$ (Remark 9.94.12, item 3).

This statement is not in Lean.

*Proof.* (1) Let (CT) hold, let $F$ lie in (O) with $\tau(F) = 1$ and full $p$-degree, and let $(a, b)$ be a henselian presentation of $F^h$ that is not bi-closed. By Lemma 9.73.5, part 5, $K_0(a, b)$ is a CT field, against (CT). So (CT$_h$) holds.

For the equivalence, orient each field of (O) with $\tau = 1$ so that $F \subseteq \operatorname{cl}(t_2)$. By Corollary 9.73.7, the fields of (O) with $\tau = 1$ and full $p$-degree are the fields of (O1-bi, cont) and the fields of (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$. Assume (CT$_h$). Let $F$ lie in (O1-W, cont) with $F \not\subseteq \operatorname{cl}(t_1)$. By Corollary 9.73.7 it has full $p$-degree, and the presentation $(t_1, t_2)$ is not bi-closed, against (CT$_h$). So (N1') holds. The statement (CT$_{bi}$) is the restriction of (CT$_h$) to (O1-bi, cont). Conversely, assume (N1') and (CT$_{bi}$). By (N1') the fields concerned all lie in (O1-bi, cont), and there (CT$_{bi}$) is (CT$_h$).

(2) Let $F$ lie in (O) with $\tau(F) = 1$ and full $p$-degree, and let $(a, b)$ be a henselian presentation of $F^h$. By Lemma 9.73.5, part 4, we may number it so that $a \in \operatorname{cl}(b)$. By part 2 of the same lemma, $a \notin \operatorname{cl}(\emptyset)$. (EX-O) (Section 9.66, Part F), at $y = a$ and $w = b$ in $F^h$, gives $b \in \operatorname{cl}(a)$. So $(a, b)$ is bi-closed.

(3) Under the negative answer there is no field of the data of T5-R with $\tau = 1$ and full $p$-degree. So there is no CT field, and (CT) holds. Each field of (O1-bi, cont) is such a field (Proposition 9.73.2, (b)), so the class is empty.

(4) The field $F$ lies in cell 4 with $\lambda_1 < \infty$ (Theorem 9.10.16, part 3), so the hypothesis of (TERM) holds at $F$ (Proposition 9.24.18, part 1). So (TERM) gives a henselian good pair $(t'_1, t'_2)$ for $N_2$. By Corollary 9.73.6, parts 1, 2 and 4, it is a henselian presentation that is not bi-closed, and $K_0(t'_1, t'_2)$ is a CT field with M. (CT$_{bi}$) forbids such a presentation. So no such $F$ exists, and (N2-cont) holds because it has no instance.

(5) Let $F$ lie in (O) with $\tau(F) = 1$ and full $p$-degree, oriented with $F \subseteq \operatorname{cl}(t_2)$. Corollary 9.73.6 does not need bi-closed data. As in part 4, (TERM) at $F$ gives a henselian presentation of $F^h$ that is not bi-closed, against (CT$_h$). So no such $F$ exists. Under FIN at both bases for each field of (O), no field of (O) has $\delta = 1$ (Corollary 9.15.18, parts 1 and 2, which hold at $\delta = 1$ (Corollary 9.103.11 with Corollary 9.101.7, part 1)). By hypothesis no field of (O) has $\delta = 2$. So each field of (O) has full $p$-degree. So (O) has no field with $\tau = 1$, and (O1) is empty. Then (N1) and (N2) hold because they have no instance, and Theorem 9.46.5, part 2, gives the last claim.

(6) The direction from (CT$_h$) is part 5. Conversely, if (O) has no field with $\tau = 1$ and full $p$-degree, then (CT$_h$) has no instance. The form under FIN follows as in part 5. The last equivalence is the remark after Corollary 9.66.14: under (TERM) at each field of (O) with $\tau = 1$, (EX-O) holds if and only if (O) has no field with $\tau = 1$.

(7) By (CT$_{bi}$) a presentation with M of $F^h$ is bi-closed. In Remark 9.73.10, item 6, case (i) never occurs, and case (ii) needs a presentation that is not bi-closed. So only case (iii) remains, and it reduces M($F$) to Question 3.59.15 for $F \subseteq F(a, b)$. A presentation inside $F$ gives $F \subseteq F(a, b) = F$, and then M($K_0(a, b)$) puts $K_0(a, b)$ in (O1-bi) by Theorem 9.66.6, part 2. At full $p$-degree it is again a field of (O1-bi, cont), so this route is circular. $\square$

Part 6 shows that (CT$_h$) is a reformulation of the target on $\tau = 1$ under (TERM), not a reduction to a weaker statement. Under (TERM) and FIN, and if no field of (O) has $\delta = 2$, it is equivalent to (EX-O), as the remark after Corollary 9.66.14 is.

**Remark 9.73.12 (the split of (N2-cont)).** We split (N2-cont) into two statements.

- (N2-cont, T): M holds on each field of (O1-bi, cont) at which (TERM) holds.
- (N2-cont, $\neg$T): M holds on each field of (O1-bi, cont) at which (TERM) fails, that is, whose $N_2$ has no henselian good pair.

Then (N2-cont) holds if and only if both hold.

1. Let $F$ lie in (O1-bi, cont), and let (TERM) hold at $F$, with the henselian good pair $(t'_1, t'_2)$. Corollary 9.66.11, part 2, gives $s \in F$ such that $(s, t'_1)$ is in configuration (R). Then $h(K_0(t'_1, s)) = F^h$, M($K_0(t'_1, s)$) holds, $s \notin \operatorname{cl}(t'_1)$ and $t'_1 \in \operatorname{cl}(s)$. By Proposition 9.60.13, part 2, in case (ii), M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_1)$. Case (i) does not occur on (O). This is also Theorem 9.66.8, part 3. The presentation $(t'_1, s)$ is not bi-closed, so $K_0(t'_1, s)$ is a CT field by Lemma 9.73.5, part 5. So (N2-cont, T) is Question 3.59.15 restricted to the configuration (R) steps of full $p$-degree. Under (CT$_{bi}$) it has no instance (Theorem 9.73.11, part 4).
2. Let $F$ lie in (O1-bi, cont), and let (TERM) fail at $F$. Let $(a, b)$ be a henselian presentation, and put $K = K_0(a, b)$. Then $K$ is a field of the data of T5-R with $\tau = 1$ and full $p$-degree (Lemma 9.73.5). In general $a, b \notin F$, so $K$ is not in $\mathcal H(F)$, and Proposition 9.62.6, part 5, for $F$ says nothing about M($K$). By Remark 9.73.10, item 5, $K$ lies in cell 4, because cell 1 is excluded and cells 2 and 3 would give (TERM) at $F$.
   - If $K$ lies in (O), then $K$ has full $p$-degree and $K \in \mathcal H(K)$, so Proposition 9.62.6, part 5, applied to $K$, with Proposition 9.73.8, excludes every chain that concludes M($K$). If $K$ is not bi-closed, M($K$) fails (Corollary 9.46.4, part 2).
   - If $K$ is not in (O), then $K$ has a datum of Theorem 9.4.6, and M($K$) holds. Then $F$ falls under Proposition 9.60.13 with a presentation of type (ii) or (iii) of Remark 9.73.10, item 6. Whether such a $K$ exists is open.
   So in the branch $\neg$T a presentation with M, if any, is a CT presentation or a bi-closed one in cell 4 with a datum, or a bi-closed presentation that is itself a field of (O1-bi, cont) with M.
3. The following implications hold. If (TERM) holds at each field of (O1-bi, cont), and Question 3.59.15 has a positive answer for each configuration (R) step $F \subseteq F(t'_1)$ of item 1, then (N2-cont) holds. If (TERM) and (CT$_{bi}$) hold on (O1-bi, cont), then this class is empty (Theorem 9.73.11, part 4), and (N2-cont) holds. The second form does not involve Question 3.59.15. It asks for one exchange property on the continuous side and for the termination of the algebraic type.

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R12 of the report: the exact case split of item 2 replaces a claim that no tool gives M of any presentation. Section 9.93 shows that (O1-bi, cont) is empty (Corollary 9.93.9, part 3). So both halves of the split hold vacuously. By Corollary 9.94.9, part 1, no field of (O1-bi, cont) has (TERM), so (N2-cont, T) has no instance.

This statement is not in Lean.

*Proof.* The proofs are given in the items. $\square$

**Remark 9.73.13 (relations to other open statements).**

1. (N2-disc). It concerns a disjoint class (Theorem 9.62.12, part 1). It has tools that (N2-cont) lacks: the dense subfields $P_i$ (Remark 9.62.2), the question (D3), and Question 3.45.16 for $(P_i, t_i)$ (Proposition 9.62.11). Under FIN at both bases it has no instance with $\delta = 1$ (Theorem 9.62.12, part 4, which holds at $\delta = 1$ (Corollary 9.103.11 with Corollary 9.101.7, part 1)). Under FIN an instance with $\delta = 2$ is not excluded, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that the proof used. It has no analogue of Corollary 9.73.6, part 4, because Lemma 9.73.5 needs full $p$-degree. So the two halves of (N2) need different methods: (N2-disc) needs a tool for a dense step, and (N2-cont) needs an exchange statement or a descent statement.
2. (EX-O). By Theorem 9.73.11, parts 1 and 2, (EX-O) implies (CT$_h$), which implies (CT$_{bi}$) and (N1'). The statement (CT$_h$) restricts (EX-O) in two ways: to henselian presentations, and to full $p$-degree. Under (TERM) and FIN, and if no field of (O) has $\delta = 2$, the two are equivalent (Theorem 9.73.11, part 6).
3. Question 3.59.15. On $\tau = 1$, together with (TERM) on (O1), a positive answer gives (N1) and (N2) (Corollary 9.66.15). On (O1-bi, cont) only the configuration (R) steps $F \subseteq F(t'_1)$ of Remark 9.73.12, item 1, are needed. Each such step descends from a field whose henselian presentation is a continuous failure of the exchange property (Corollary 9.73.6).
4. Question 9.11.21. A negative answer to its third part empties everything in this section. A positive answer witnessed by a CT field is exactly what (CT) forbids. So (CT) is a negative answer to the third part of Question 9.11.21, restricted to data that are not bi-closed. Section 9.93 gives this negative answer (Theorem 9.93.2).

The evidence on (CT) is heuristic. Every known failure of the exchange property has a derivation that is not continuous: the examples of Temkin (Remarks 9.15.20 and 9.55.4) and the field of Theorem 9.71.8. A failure of the exchange property gives a non-surjective isometric self-embedding of a closure $\operatorname{cl}(t_2)$ over $\operatorname{cl}(\emptyset)$ (Proposition 9.55.3, part 4, and Proposition 9.66.13, part 3). Such embeddings exist in Temkin's examples. Nothing in the handbook links the continuity of the derivations to the surjectivity of such an embedding. So we see no reason that (CT) should hold, and none that it should fail. Section 9.93 later proves (CT) by another route: full $p$-degree forces $\tau(F) = 2$ (Corollary 9.93.9, part 2).

Status: a result of this project from the n2cont research notes, checked by the referee report on them, with the repair R10(f) of the report: the relations to (EX-O) cite Section 9.66. The last paragraph is a heuristic and is not proved.

This statement is not in Lean.

*Proof.* The proofs are given in the items. $\square$

### What stays open

- (CT), (CT$_h$) and (CT$_{bi}$). Under (TERM), (CT$_h$) is a reformulation of the statement that (O) has no field with $\tau = 1$ and full $p$-degree (Theorem 9.73.11, part 6). Section 9.80 makes $\partial_1$ continuous by purely inseparable approximation of $t_1$ over $L_{t_2}$ (Proposition 9.80.6), shows that such an approximation together with $t_2 \notin \operatorname{cl}(t_1)$ would give a CT field (Proposition 9.80.7, part 2), and states the open part as Question 9.80.18. Section 9.93 settles this item: (CT) holds, and (CT$_h$) and (CT$_{bi}$) hold vacuously (Corollary 9.93.9, part 2).
- (N2-cont, T), that is, Question 3.59.15 for the configuration (R) steps of full $p$-degree, and (N2-cont, $\neg$T). Both have no instance, since (O1-bi, cont) is empty (Corollary 9.93.9, part 3).
- In the branch $\neg$T: whether a field of (O1-bi, cont) has a henselian presentation in cell 4 with a datum of Theorem 9.4.6, of the CT kind or of the bi-closed kind. This has no instance (Corollary 9.93.9, part 3).
- Whether (TERM) holds on (O1-bi, cont), that is, whether the continuous failure of the exchange property of Corollary 9.73.6 occurs. This has no instance (Corollary 9.93.9, part 3).
- Whether (O1-bi, cont) is empty, and the third part of Question 9.11.21. Section 9.93 settles this item: the class is empty, and the third part has the answer no (Corollary 9.93.9, parts 1 and 3).
- A descent along a purely inseparable step that is not dense, as Temkin's theorem would need at full $p$-degree.
- Open item 7 of Section 9.62 on (O1-bi, disc).
- Under FIN at both bases, whether (O) has a field with $\delta = 2$. Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that excluded such fields, so the claims of this section under FIN are proved only at $\delta \le 1$.

### Exercises

1. Let $(x, t_1, t_2)$ be data of T5-R of full $p$-degree. Show directly that $(x, t_1, t_2)$ is a $p$-basis of $F$ and of $\hat F$. *Hint:* $k(x, t_1, t_2)^p = k(x^p, t_1^p, t_2^p)$ because $k$ is perfect; for $\hat F$ use Theorem 9.11.3, part 1, and count dimensions.
2. Let $F$ be a field of the data of Target T5 of full $p$-degree, and let $F \subsetneq L \subsetneq F^{1/p^n}$. Put $G = L^{p^n}$. Show that $F^{p^n} \subsetneq G \subsetneq F$, and that $G$ is not dense in $F$. *Hint:* $y \mapsto y^{p^n}$ is injective. If $G$ were dense, then $\hat G = \hat F$ has $p$-degree $p^{m+2}$, and $G$ is finitely generated of transcendence degree $m + 2$. Apply Lemma 9.73.4, part 2, to $G$ and to an element $z \in F \setminus G$, with $z^{p^n} \in F^{p^n} \subseteq G$.
3. Let $L \subseteq \mathbb{M}$ be a complete field of characteristic $p$, and let $a \in \mathbb{M} \setminus L$ with $a^p = c \in L$. Explain why Lemma 9.11.12, part 2, says nothing about $a$. Then show that $a$ is a limit of elements that are separable algebraic over $L$. *Hint:* $a$ has no $L$-conjugate $\sigma a \ne a$, so $\kappa_L(a)$ is not defined. For $\varepsilon \in L$ with large value, the polynomial $X^p - \varepsilon X - c$ is separable, and it has a root near $a$; compare Exercise 6 of Section 9.11.
4. Let $(x, t_1, t_2)$ be data of T5-R with $F \not\subseteq \operatorname{cl}(t_1)$. Show that $F$ has full $p$-degree if and only if $\partial_1$ is continuous. *Hint:* Theorem 9.12.2, part 1, and Lemma 9.11.11, part 2.
5. Let $(a, b)$ be a henselian presentation of $F^h$ with $a \in \operatorname{cl}(b)$ and $b \in \operatorname{cl}(a)$. Show that $\operatorname{cl}(a) = \operatorname{cl}(b) \supseteq F^h$. *Hint:* the closures are complete and algebraically closed (Lemma 9.8.2, part 1), and $F^h$ is algebraic over $K_0(a, b)$.
6. Let $F$ lie in (O1-bi, cont). Show that no subfield $E' \subseteq F$ with $k \subseteq E'$ and $\operatorname{trdeg}_kE' \le m + 1$ is dense in $F$. *Hint:* Lemma 9.62.1, part 3.

### What this section does not prove

- It does not prove M on (O1-bi, cont), that is, (N2-cont). Section 9.93 shows that (N2-cont) holds vacuously.
- It does not show that (O1-bi, cont) is empty, and it does not show that it is not empty. Section 9.93 shows that it is empty.
- It does not prove (CT), (CT$_h$) or (CT$_{bi}$), and it does not decide whether (TERM) holds on (O1-bi, cont). Section 9.93 proves (CT), and (CT$_h$) and (CT$_{bi}$) hold vacuously.
- It gives no link between the continuity of the derivations and the surjectivity of the self-embedding of Proposition 9.66.13.
- It does not answer Question 3.59.15 for any configuration (R) step.

### The next step

Two directions remain on (O1-bi, cont). The first is an exchange statement on the continuous side: either a proof of (CT$_{bi}$), which with (TERM) empties the class, or a CT field with M, which would show that continuity does not force the exchange property. A test is to look for a CT field among variants of the construction of Theorem 9.71.8 in which $\partial_1$ is continuous. Section 9.80 carries out one such test with a purely inseparable tower. The resulting field is always bi-closed, and $\partial_1$ is unbounded on it for every $p$ (Theorem 9.80.13). The second direction is a descent statement: a tool for purely inseparable steps that are not dense, such as the candidate analogue of Theorem 9.4.6 in Section 9.27. Both derivations are bounded on (O1-bi, cont), so continuity does not exclude this candidate. Section 9.93 later shows that (O1-bi, cont) is empty (Corollary 9.93.9, part 3), so neither direction is needed on this class.

### Status

- Definition 9.73.1, Proposition 9.73.2, Remark 9.73.3, Lemmas 9.73.4 and 9.73.5, Corollaries 9.73.6 and 9.73.7, Propositions 9.73.8 and 9.73.9, Remark 9.73.10, Theorem 9.73.11 and Remarks 9.73.12 and 9.73.13 are results of this project from the n2cont research notes. The referee report on those notes checked them, and we apply its repairs R1 to R12. The report found two gaps in summary sentences of the notes, on presentations with M when (TERM) fails. The exact case splits of Remark 9.73.10, items 5 and 6, and of Remark 9.73.12, item 2, replace them.
- Proposition 9.73.9 is relative to Volume 5, Theorem 4.1.1 [Tem13]. Where they use FIN, Theorem 9.73.11, parts 5 and 6, Remark 9.73.3, item 1, and Remark 9.73.13, items 1 and 2, hold at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). They are open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that their old proofs used. Theorem 9.73.11, parts 5 and 6, now state this as a hypothesis.
- The paragraphs marked as heuristic, after Proposition 9.73.9, in Remark 9.73.10, item 3, and at the end of Remark 9.73.13, are not proved.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on two short arguments. The first is the closed-span argument of Lemma 9.73.4: a finite-dimensional space over the complete field $\hat G^p$ is closed, so a $p$-basis of $G$ stays a $p$-basis of $\hat G$ when the $p$-degree is full. The second is Lemma 9.73.5: a henselian presentation of a field of full $p$-degree has the same completion, so it inherits the full $p$-degree and the continuity of both derivations. The closure operator and its exchange property are those of the topological transcendence degree of Temkin [Te].

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5, through Theorems 3.23.2 and 2.7.7, in Remark 9.73.10, item 4, only to show that it does not apply.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used: Lemma 2.4, through Corollary 9.15.18 and Theorem 9.62.12, in Remark 9.73.3 and Theorem 9.73.11. We have not checked the proof of Lemma 2.4. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the closure operator and its exchange property, and the examples of Remarks 9.15.20 and 9.55.4.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 1.3.2, through Volume 5, Theorem 4.1.1, in Proposition 9.73.9 and the paragraph after it.
