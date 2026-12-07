---
title: "The reduction of T5 to M at tau = 2 and the class R_bi"
nodes: []
sources: [EP, Lan02, Kuh10, Kap42, Ig51, Sa53]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The reduction of T5 to M at $\tau = 2$ and the class R_bi

After Section 9.112 the open part of Target T5 has four leaves. Two of them belong to T5-R: R-CP1, the emptiness of (O2), and R-CP3, property M on the class R_bi. Two belong to T5-HR: HR-SEP2, which is (SEP) on cell 2, and HR-NG2, which is (SEP-NG) at $\tau = 2$. The fifth leaf, HR-NG1, is (SEP-NG) at $\tau = 1$, and Section 9.112 proved it (Theorem 9.112.9 and Corollary 9.112.11).

This section shows that three of the four leaves are one statement. R-CP1, HR-SEP2 and HR-NG2 together say exactly that property M holds on every pair of $\mathcal P_m$ with $\tau = 2$. So T5 is equivalent to two statements: M at $\tau = 2$, and M on R_bi. The proof is an assembly of known results, but the assembly needs care, because each of the four leaves is a statement about a different class of fields. The key input is the descent of Section 9.60: at $\tau = 2$ a henselian presentation can always be moved into the field.

The rest of the section studies the objects that this reduction leaves. Part B describes the NG bases with $\tau = 2$ exactly. Part C proves a theorem on dense henselian subfields of full $p$-degree, and with it a criterion for a presentation of $F^h$ by two elements of $\hat F$. Part D describes the first entries of henselian good pairs.

We prove these things.

- The reduction (Theorems 9.113.4 and 9.113.5 and Corollary 9.113.6). For each fixed $m$, M on the pairs of $\mathcal P_m$ with $\tau = 2$ is equivalent to T5-R and (HR-R) at $\tau = 2$, and to (O2)$_m = \emptyset$, (SEP) and (SEP-NG)$_{\tau=2}$. For $m \ge 2$, Target T5 with this $m$ is equivalent to M at $\tau = 2$ together with M on R_bi.
- The NG bases with $\tau = 2$ (Theorem 9.113.9). With $x$ fixed, the property NG depends only on the henselization, an NG base has all its presentations in cell 4, and the NG bases with $\tau = 2$ are the fields of (O2) together with a class $X$ of fields with M and no exchange pair. No presentation of an NG field has a maximal first level (Lemma 9.113.11).
- Dense henselian subfields (Theorem 9.113.15). A dense henselian subfield of a complete field of rank one with the same finite $p$-degree is relatively algebraically closed. At $\tau = 2$ this gives $F^h = F^{ac} \cap \hat F$ (Theorem 9.113.16), and $F \subseteq h(K_0(a, b))$ if and only if $F$ is algebraic over $K_0(a, b)$ and $K_0(a, b)$ is dense (Corollary 9.113.17). Each hypothesis is needed (Example 9.113.20).
- First entries (Theorem 9.113.21 and Corollary 9.113.27). An element $u$ is the first entry of a henselian good pair if and only if no element of $F^h$ has the algebraic type over $K_0(u)$, given a partner $v$ with $F^h = h(K_0(u, v))$. In cell 4, an element $u \in F$ such that $F$ is a rational function field in one variable over the algebraic closure of $K_0(u)$ in $F$ is the first entry of no henselian good pair.

No proof here uses SecondLevelExchange, the degree reduction of Remark 9.86.16, (LOC*), or any statement that Section 9.104 refutes.

### Setting

We keep the setting of Sections 9.99 and 9.112. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ has values that form a basis of $\Gamma$, and $K_0 = k(x)$. The valuation $\nu$ has rank one and real values. The field $\tilde\Omega$ is an algebraic closure of $\hat F$ with the unique extension of $\nu$, and $\mathbb{M}$ is its completion. All henselizations are taken in $\tilde\Omega$, and all closures in $\mathbb{M}$. We write $h(B)$ for the henselization of a field $B$, and $E = k(x, t_1)$, $U = k(x, t_2)$, $N_1 = h(E)$, $N_2 = F^h$. For $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ (Definition 9.8.1). It is complete and algebraically closed (Lemma 9.8.2, part 1). The cells, the class (O) and its parts are as in Sections 9.1, 9.10, 9.11 and 9.13. HR, the NG bases, (SEP-NG) and the minimal forms are as in Definition 9.99.1, and the henselian good pairs, (TERM), (HR-R), (SEP) and (SLE$_w$) as in Definition 9.24.17. We write HGP for a henselian good pair. The class $\mathcal P_m$ and the T5 fields are as in Definition 11.31.9.

Notation. For a field $L$ and an element $u$ transcendental over $K_0$ we put

$$A_L(u) = \{a \in L : a \text{ is algebraic over } K_0(u)\},$$

as in Section 9.112. We put $E_a = h(K_0(a))$. A *presentation* of a henselian field $N \subseteq \tilde\Omega$ is a pair $(a, b) \in N^2$ with $N = h(K_0(a, b))$, for the fixed $K_0 = k(x)$. We write $\mathrm{NG}_2$ for the class of the NG bases $F'$ with $\tau(F') = 2$. For a class $\mathcal C$ of fields with data and an integer $m$, $\mathcal C_m$ is the class of the fields of $\mathcal C$ whose data have this $m$. In particular (O2)$_m$ is the class of the fields of (O2) with this $m$.

We use these standard facts.

- (H) A henselian subfield of $\tilde\Omega$ contains $h(B)$ for each subfield $B$ of it. A field algebraic over a henselian field is henselian. A complete field of rank one is henselian, and a finite extension of it is complete. The henselization of a field lies in its closure (Theorem 4.2.11, part 3).
- (Fact A) If $H \subseteq \mathbb{M}$ is henselian, then each element of $\hat H$ that is separable algebraic over $H$ lies in $H$ (Section 9.16, Fact A). This is Krasner's lemma (Theorem 4.2.9).
- (T) The trichotomy. Let $K_0 \subseteq B \subseteq N_2$, and let $y \in N_2$ be transcendental over $B$. Then $B(y)/B$ is immediate, so the fourth case of Section 9.4 does not occur, and exactly one of these holds: $y$ is dense over $B$; $y$ has the transcendental type over $B$ and is not dense; $y$ has the algebraic type over $B$. "Good" means one of the first two. So $y$ is not good over $B$ if and only if $y$ has the algebraic type over $B$. By Lemma 9.24.15 each of the three cases is the same over $B$ and over $h(B)$.
- (P) $p$-bases. A field $K$ of characteristic $p$ has the $p$-degree $[K : K^p]$. If $K$ is finitely generated over the perfect field $k$ with transcendence degree $n$, then $[K : K^p] = p^n$, and a separating transcendence basis is a $p$-basis. If $K = k(y_1, \dots, y_n)$ is purely transcendental, then $(y_1, \dots, y_n)$ is a $p$-basis.

### Part A. The reduction of T5 to M at $\tau = 2$

We first fix the names of the statements. Target T5 is the conjunction of T5-R (Definition 9.1.4) and T5-HR (Definition 9.1.5). Both are statements about all data of Target T5, for all $m$. A field of the data keeps its $m$ under each construction of this chapter that keeps $x$, so it makes sense to fix $m$.

**Definition 9.113.1 (the statements with a fixed $m$).** Let $m \ge 1$.

1. T5$_m$ is the statement: T5-R holds for all data of T5-R with this $m$, and T5-HR holds for all data of Target T5 with this $m$.
2. M2$_m$ is the statement: M($G$) holds for every $(G, \nu) \in \mathcal P_m$ that has a value basis $x$ with $\tau_x(G) = 2$.
3. R-CP3$_m$ is the statement: M($F$) holds for every field $F$ of R_bi whose data have this $m$.

Status: a definition written for this section.

This statement is not in Lean.

The next lemma sorts the fields of (O) one at a time. Corollary 9.105.53, part 2, says that M holds on (O) if and only if (O2) is empty and M holds on R_bi. That statement is about all data at once. We need the same thing field by field, with $m$ fixed.

**Lemma 9.113.2 (the split of (O) field by field).** Let $F$ lie in (O), for data $(x, t_1, t_2)$ of T5-R. Then one of the following holds: $F$ lies in (O2); M($F$) holds; $F$ lies in R_bi for the data $(x, t_1, t_2)$ or for the swapped data $(x, t_2, t_1)$. The swapped data have the same $m$.

Status: written for this section. It is relative to Lemma 9.100.5, through Corollary 9.100.17, part 1. The other inputs, Theorem 9.11.10, Corollary 9.93.10 and Corollary 9.105.51, part 2, need no outside input beyond their status lines; Corollary 9.105.51, part 2, needs only [EP].

This statement is not in Lean.

*Proof.* The data of T5-R have $m \ge 2$ (Theorem 9.2.4, part 2). By Theorem 9.10.16, part 3, $\tau(F) \in \{1, 2\}$. If $\tau(F) = 2$, then $F$ lies in (O2) (Theorem 9.11.17).

Let $\tau(F) = 1$. By Theorem 9.11.10, parts 1, 3 and 5, after a swap of $t_1$ and $t_2$ the data are again data of T5-R, $F$ lies in (O) for them, and $F \subseteq \operatorname{cl}(t_2)$. So $F$ lies in (O1-K) or in (O1-W) (Theorem 9.11.17). If $F$ lies in (O1-K), then $t_1$ is Krasner approximable over $L_{t_2}$, and M($F$) holds by Corollary 9.100.17, part 1. Let $F$ lie in (O1-W). It lies in (O1-W, disc) or in (O1-W, cont) (Section 9.13). If $F$ lies in (O1-W, cont), then after a second swap $F$ lies in (O1-K), so M($F$) holds, or in (O1-W, disc) (Corollary 9.93.10, part 2).

So we may assume that $F$ lies in (O1-W, disc) for one order of the data. By Corollary 9.105.51, part 2, the data are bi-closed, so $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. For the swapped data $(x, t_2, t_1)$ the field $F$ lies in (O) and has $\tau(F) = 1$ (Theorem 9.11.10, part 3), and it lies in the closure of the new second coordinate $t_1$. So for the swapped data $F$ lies in (O1-K) or in (O1-W). In the first case M($F$) holds by Corollary 9.100.17, part 1, applied to the swapped data. In the second case $F$ lies in R_bi (Definition 9.101.1, part 2). The swap does not change $x$, so it does not change $m$. $\square$

The next lemma is the tool that makes $\tau = 2$ special. Let $F'$ be a datum of T5-R and let $L$ be a finite immediate extension of $h(F')$. The step $L$ is generated over $h(F')$ by finitely many elements, and they generate a finite extension $G$ of $F'$. At $\tau = 2$ the question whether $L$ is HR is a question about $G$ alone.

**Lemma 9.113.3 (a finite step over a base with $\tau = 2$).** Let $F'$ be a datum of T5-R with $\tau(F') = 2$, and put $N' = h(F')$. Let $L \subseteq \tilde\Omega$ be a finite immediate extension of $N'$, write $L = N'(\theta_1, \dots, \theta_r)$, and put $G = F'(\theta_1, \dots, \theta_r)$.

1. $h(G) = L$. The pair $(G, \nu)$ lies in $\mathcal P_m$ with the value basis $x$, and $\tau_x(G) = 2$.
2. $L$ is HR if and only if there are $a, b \in G$ with $G \subseteq h(K_0(a, b))$. This condition does not depend on the choice of the $\theta_i$.
3. If M($G$) holds, then $L$ is HR. If $L = h(K_0(a, b))$ with $a, b \in G$ and M($K_0(a, b)$) holds, then M($G$) holds.

Status: a result of this project from the ng2 research notes, checked by the referee report on them, with its repairs R6 and R7, which we apply: part 2 states the condition itself and does not use the word "kind (K1)" of Section 9.66, and the content of part 2 is Theorem 9.60.4, part 2, not Krasner's lemma. Part 3 is Proposition 9.99.17, parts 1 and 2, so it is relative to Theorems 9.77.2 and 9.60.4.

This statement is not in Lean.

*Proof.* (1) The field $L$ is finite over the henselian field $N'$, so it is henselian (H), and it contains $G$. So $h(G) \subseteq L$. Also $h(G) \supseteq h(F') = N'$ and $h(G)$ contains each $\theta_i$, so $L \subseteq h(G)$. The field $G$ contains $K_0$ and lies in $L$, which is immediate over $N'$, and $N'$ is immediate over $K_0$. So $G$ has the value group $\Gamma \cong \mathbb Z^m$ and the residue field $k$, and $x$ is a value basis of $G$. It is finitely generated over $k$ of transcendence degree $m + 2$, and $\nu$ has rank one on it. So $(G, \nu) \in \mathcal P_m$ (Definition 11.31.9). Each pair of $\mathcal P_m$ with a value basis is in Setting G (Section 9.60). The extension $G/F'$ is algebraic, so $\tau_x(G) = \tau_x(F') = 2$ by Lemma 9.60.1.

(2) Let $a, b \in G$ with $G \subseteq h(K_0(a, b))$. Then $h(K_0(a, b)) \supseteq h(G) = L$. Also $a, b \in L$ and $L$ is henselian, so $h(K_0(a, b)) \subseteq L$. So $L = h(K_0(a, b))$, and $L$ is HR. Conversely, let $L = h(K_0(t'_1, t'_2))$ with $t'_1, t'_2 \in L = G^h$. By part 1, $(G, x)$ is in Setting G with $\tau_x(G) = 2$. Theorem 9.60.4, part 2, gives $s_1, s_2 \in G$ with $h(K_0(s_1, s_2)) = G^h$, so $G \subseteq h(K_0(s_1, s_2))$. The property HR of $L$ does not mention the $\theta_i$.

(3) This is Proposition 9.99.17, part 1, and part 2 at the datum $(x, a, b)$. $\square$

The descent from $L$ to $G$ is true by the definition of $G$. The content of part 2 is Theorem 9.60.4: at $\tau = 2$ a presentation of $G^h$ can be moved into $G$. At $\tau = 1$ this step fails, and Section 9.112 needed the perfect descent there.

**Theorem 9.113.4 (the three leaves at $\tau = 2$ are M at $\tau = 2$).** Fix $m \ge 1$. The following statements are equivalent.

- (i) M2$_m$.
- (ii) T5-R and (HR-R) hold for all data of T5-R with $\tau = 2$ and this $m$.
- (iii) (O2)$_m$ is empty, (SEP) holds for the data with this $m$, and (SEP-NG)$_{\tau=2}$ holds for the NG bases with this $m$.

Status: a result of this project from the ng2 research notes, checked by the referee report on them, with its repairs R8 and R9, which we apply: the statement fixes $m$ and writes (O2)$_m$, and the status names every input. It is relative to Theorem 9.99.7 at $\tau_0 = 2$; to Corollary 9.60.8, so to Theorem 11.31.12 and Theorem 9.60.4; to Proposition 9.99.17, so to Theorem 9.77.2; to Theorem 9.7.2; to Remark 9.19.1, so to Theorem 9.4.6, Definition 9.10.15 and Lemma 9.11.8; to condition (C) of Corollary 9.10.10 through Lemma 9.99.3, part 3; and to Lemma 9.24.16. At $\tau_0 = 2$ only Cases B2 and B3 of the proof of Theorem 9.99.7 occur, so Theorem 9.51.2 is not used.

This statement is not in Lean.

*Proof.* (i) implies (ii). Let $F'$ be a datum of T5-R with $\tau = 2$ and this $m$. The field $F'$ is immediate over $K_0$ (Lemma 9.1.2, part 2), so it has the value group $\mathbb Z^m$ and the residue field $k$. So $(F', \nu) \in \mathcal P_m$ with the value basis $x$, and $\tau_x(F') = \tau(F') = 2$ (Section 9.60, Setting G). So (i) gives M($F'$), and T5-R holds at $F'$. Let $L$ be a finite immediate extension of $h(F')$, and let $G$ be as in Lemma 9.113.3. By part 1 of that lemma, $(G, \nu) \in \mathcal P_m$ with $\tau_x(G) = 2$. So M($G$) holds, and $L$ is HR by Lemma 9.113.3, part 3. Proposition 9.99.17, part 1, needs no separability, so this covers each finite immediate $L$. So (HR-R) holds at $F'$.

(ii) implies (i). This is the closing sentence of Corollary 9.60.8. Let $(G, \nu) \in \mathcal P_m$ have a value basis $x$ with $\tau_x(G) = 2$. A T5 field $K$ of $G$ with this $x$ exists (Theorem 11.31.12, part 1), and its data are data of T5-R with $\tau = 2$ and this $m$ (Corollary 9.60.8, part 1). (HR-R) at $K$ gives the datum $F'$ of Corollary 9.60.8, part 3, which has $\tau = 2$ and this $m$. T5-R gives M($F'$), and Corollary 9.60.8, part 3, gives M($G$).

(ii) is equivalent to (iii). First, T5-R for the data with $\tau = 2$ and this $m$ is equivalent to (O2)$_m = \emptyset$. A datum with $\tau = 2$ has $\lambda_1 < \infty$ (Proposition 9.8.6, last paragraph), so it lies in cell 2, 3 or 4. Cells 2 and 3 have M (Theorem 9.7.2). In cell 4 with $\tau = 2$, M fails exactly on (O2) (Remark 9.19.1). Second, (HR-R) for the data with $\tau = 2$ is equivalent to (SEP) and (SEP-NG)$_{\tau=2}$ by Theorem 9.99.7 with $\tau_0 = 2$, direction (a) to (b) and back. The data of (SEP) are the data of cell 2 with $\lambda_1 < \infty$, and they have $\tau = 2$ (Proposition 9.94.4). The proof of Theorem 9.99.7 keeps $x$ and $K_0$, so it uses (SEP) and (SEP-NG)$_{\tau=2}$ only at data with the same $m$. So the equivalence holds for a fixed $m$. $\square$

So the three leaves R-CP1, HR-SEP2 and HR-NG2 are, for each $m$, together one statement: property M on the pairs of $\mathcal P_m$ with $\tau = 2$. None of the three is known to imply another.

**Theorem 9.113.5 (T5 with a fixed $m$).** Let $m \ge 2$. Then T5$_m$ holds if and only if M2$_m$ and R-CP3$_m$ hold.

Status: written for this section, as an assembly of proved results. It has the status of Theorem 9.113.4. It is also relative to Lemma 9.100.5, through Lemma 9.113.2; to Section 9.10, through Theorem 9.10.16, part 1, and through Theorem 9.51.2, case (i); to Theorem 4.1.2 and Theorem 3.57.5, through Theorem 9.51.2; to Theorem 9.99.13; and to Corollary 9.112.11, which has the status of Theorems 9.99.7 and 9.112.9.

This statement is not in Lean.

*Proof.* Let T5$_m$ hold. Then T5-R and (HR-R) hold for the data of T5-R with $\tau = 2$ and this $m$, since (HR-R) is T5-HR for data of T5-R with $x$ kept (Definition 9.24.17, part 4). So M2$_m$ holds by Theorem 9.113.4. Each field of R_bi lies in (O), so it is a field of data of T5-R, and T5-R gives M on it. So R-CP3$_m$ holds.

Conversely, let M2$_m$ and R-CP3$_m$ hold. We first prove T5-R for a datum $F$ of T5-R with this $m$. In cells 1, 2 and 3, M($F$) holds by Theorem 9.7.2. In cell 4 outside (O), M($F$) holds by Theorem 9.10.16, part 1. Let $F$ lie in (O). By Lemma 9.113.2, $F$ lies in (O2), or M($F$) holds, or $F$ lies in R_bi for one order of the data. A field of (O2) with this $m$ is a datum of T5-R with $\tau = 2$, so it lies in $\mathcal P_m$ with $\tau_x = 2$, and M2$_m$ gives M($F$). A field of R_bi with this $m$ has M by R-CP3$_m$.

Next we prove T5-HR for the data of Target T5 with this $m$. We follow the proof of Corollary 9.99.15. If $\lambda_1 = \lambda_2 = \infty$, T5-HR holds by Theorem 9.99.13. If $\lambda_1 < \infty = \lambda_2$, it holds by Theorem 9.51.2, case (i), part 3, as in the proof of Corollary 9.99.15. Let $\lambda_2 < \infty$. Then the data are data of T5-R (Definition 9.1.4), and T5-HR for them is (HR-R). By Proposition 9.8.6, $\tau \in \{1, 2\}$. At $\tau = 1$, (HR-R) holds by Corollary 9.112.11. At $\tau = 2$, (HR-R) holds by Theorem 9.113.4, (i) to (ii). $\square$

**Corollary 9.113.6 (T5 for all $m$).** Target T5 holds for all data of Target T5 if and only if M2$_m$ and R-CP3$_m$ hold for every $m \ge 2$. For $m = 1$, T5$_1$ holds, M2$_1$ holds because its hypothesis is never met, and R-CP3$_1$ holds for the same reason.

Status: written for this section. It has the status of Theorem 9.113.5, together with that of Theorems 9.2.4 and 9.99.13.

This statement is not in Lean.

*Proof.* For $m = 1$, both distances are infinite (Theorem 9.2.4, part 1), so there are no data of T5-R (Theorem 9.2.4, part 2), and T5-HR holds by Theorem 9.99.13. So T5$_1$ holds. Let $(G, \nu) \in \mathcal P_1$ have a value basis $x$ with $\tau_x(G) = 2$. Then a T5 field of $G$ has data of T5-R with $m = 1$ (Corollary 9.60.8, part 1), which is impossible. So no such pair exists, and M2$_1$ holds. R_bi has no field with $m = 1$, since its fields are fields of data of T5-R. For $m \ge 2$ use Theorem 9.113.5. $\square$

**Remark 9.113.7 (the open faces of T5).** By Theorem 9.113.4, M2 is the conjunction of three faces. The table lists all the faces of T5 and their state.

| Face | Statement | State |
|---|---|---|
| R-CP1 | (O2) is empty | open; a face of M2 |
| HR-SEP2 | (SEP) on cell 2 | open; a face of M2 |
| HR-NG2 | (SEP-NG)$_{\tau=2}$ | open; a face of M2 |
| R-CP3 | M on R_bi | open |
| HR-NG1 | (SEP-NG)$_{\tau=1}$ | proved (Theorem 9.112.9) |
| CP2' | M on the Krasner class | proved for every $m \ge 2$ (Corollary 9.100.17) |
| (N1) | the first exclusion | proved (Corollary 9.105.51, part 4) |
| $m = 1$ | all of T5$_1$ | proved (Corollary 9.113.6) |

So Target T5 has two open statements: M at $\tau = 2$, and M on R_bi. A negative answer to Question 9.8.26 would remove two faces of M2. Indeed, if no field with $\tau = 2$ lies in cell 4, then (O2) is empty (Remark 9.19.1), and there is no NG base with $\tau = 2$, since each of them lies in cell 4 (Lemma 9.99.3, part 1). Then M2$_m$ is equivalent to (SEP) for the data with this $m$.

Status: written for this section. The state of each face is the status of the cited statement.

This statement is not in Lean.

### Part B. The NG bases with $\tau = 2$

The face HR-NG2 is a statement about the NG bases with $\tau = 2$. We now describe this class exactly. Lemma 9.99.3, part 3, says that at $\tau = 2$ an NG base is a datum whose henselization has no HGP. Each field of (O2) is one. The status line of Question 9.99.19 names the difference: the fields of cell 4 with $\tau = 2$, with no HGP, that have a datum of Theorem 9.4.6.

**Definition 9.113.8 (the class $X$ and (MG)$_2$).**

1. $X$ is the class of the fields $F' \in \mathrm{NG}_2$ for which M($F'$) holds.
2. (MG)$_2$ is the statement: every datum of T5-R in cell 4 with $\tau = 2$ for which M holds has an exchange pair (Definition 9.4.19).

Status: a definition of this project from the ng2 research notes, checked by the referee report on them.

This statement is not in Lean.

**Theorem 9.113.9 (the NG bases with $\tau = 2$).** Let $F'$ be a datum of T5-R with $\tau(F') = 2$, and put $N = h(F')$. We keep $x$ fixed.

1. $F' \in \mathrm{NG}_2$ if and only if no presentation of $N$ lies in cell 1, 2 or 3, and if and only if every presentation of $N$ lies in cell 4. If $F' \in \mathrm{NG}_2$ and $(a, b)$ is a presentation of $N$, then $K_0(a, b) \in \mathrm{NG}_2$. So, with $x$ fixed, the property NG at $\tau = 2$ depends only on $N$.
2. Let $F'$ lie in cell 4. Then $N$ has an HGP if and only if $F'$ has an exchange pair.
3. $\mathrm{NG}_2$ is the disjoint union of (O2) and $X$. A datum $F'$ of T5-R with $\tau = 2$ lies in $X$ if and only if it lies in cell 4, it has a datum of Theorem 9.4.6, and it has no exchange pair. It lies in (O2) if and only if it lies in cell 4 and has no datum of Theorem 9.4.6. With $x$ fixed, both classes depend only on $N$: if $(a, b)$ is a presentation of $N$, then $F' \in X$ if and only if $K_0(a, b) \in X$, and the same holds for (O2).

Status: a result of this project from the ng2 research notes, checked by the referee report on them, with its repair R1, which we apply: parts 1 and 3 are stated for a fixed $x$. A side claim of the notes on the invariants of Remark 9.19.16 was a heuristic, and we leave it out (repair R3). It is relative to Corollary 9.60.6, Corollary 9.60.7, Proposition 9.24.23, Lemma 9.99.3 and Remark 9.19.1, with their status.

This statement is not in Lean.

*Proof.* (1) Let $(a, b)$ be a presentation of $N$, and put $G = K_0(a, b)$. By Corollary 9.60.6, part 1, $G$ is a datum of T5-R with $\tau(G) = 2$, and $h(G) = N$. By Lemma 9.99.3, part 3, $F'$ is an NG base if and only if $N$ has no HGP, and $G$ is an NG base if and only if $h(G) = N$ has no HGP. So $G$ is NG if and only if $F'$ is NG. This is the last claim. If $F'$ is NG, then each presentation is NG, so it lies in cell 4 (Lemma 9.99.3, part 1). Let $F'$ not be NG, so $N$ has an HGP. If $F'$ lies in cell 2 or 3, then its own generators form a presentation in that cell. Cell 1 does not occur, since $\lambda_1(F') < \infty$ (Lemma 9.24.16). If $F'$ lies in cell 4, then $\lambda_1 < \infty$, $t_2$ has the algebraic type over $E$, and $\tau = 2$, so Proposition 9.24.23, (i) to (ii), gives a presentation of $N$ in cell 2. The cells partition the data of T5-R, so the two forms of the condition agree.

(2) In cell 4, $\lambda_1 < \infty$ and $t_2$ has the algebraic type over $E$, so also over $N_1$ (Proposition 9.24.18, part 1). So the hypotheses of (TERM) and of (SLE$_w$) both hold for $F'$. The conclusion of (TERM) is that $N$ has an HGP, and that of (SLE$_w$) is that an exchange pair exists. Corollary 9.60.7, part 2, says that (TERM) and (SLE$_w$) are equivalent for $F'$.

(3) Let $F' \in \mathrm{NG}_2$. It lies in cell 4 by part 1. By Remark 9.19.1, $F'$ lies in (O) if and only if M($F'$) fails. So the fields of $\mathrm{NG}_2$ without M lie in (O2), and (O2) $\subseteq \mathrm{NG}_2$ by Lemma 9.99.3, part 3. So $\mathrm{NG}_2$ is the disjoint union of (O2) and $X$. Let $F'$ lie in cell 4 with $\tau = 2$. Condition (C) fails (Lemma 9.99.3, part 3), so $F'$ lies in (O2) if and only if it has no datum of Theorem 9.4.6 (Definition 9.10.15). If $F' \notin$ (O2), then M($F'$) holds (Remark 9.19.1). So M($F'$) holds if and only if $F'$ has a datum of Theorem 9.4.6. By part 2, "no HGP" is the same as "no exchange pair". This gives both descriptions. For the invariance, let $(a, b)$ be a presentation and $G = K_0(a, b)$. Part 1 gives $G \in \mathrm{NG}_2$ if and only if $F' \in \mathrm{NG}_2$. Corollary 9.60.6, part 2, gives M($G$) if and only if M($F'$), and part 3 gives the same for (O2). $\square$

**Corollary 9.113.10 ((TERM) at $\tau = 2$ and the weak question).** Fix $m \ge 2$.

1. (TERM) holds for all data of T5-R with $\tau = 2$ and this $m$ if and only if $\mathrm{NG}_{2,m}$ is empty, and if and only if (O2)$_m$ and $X_m$ are both empty.
2. (O2)$_m$ is empty if and only if M holds on every NG base with $\tau = 2$ and this $m$.
3. The weak form of Question 9.99.19 for this $m$, "every NG base with $\tau = 2$ lies in (O2)", is the statement $X_m = \emptyset$. This is (MG)$_2$ for the data with this $m$.

So (TERM)$_{\tau=2}$ holds for this $m$ if and only if (O2)$_m$ is empty and (MG)$_2$ holds for this $m$.

Status: a result of this project from the ng2 research notes, checked by the referee report on them, with its repairs R2 and R8, which we apply. By R2, part 1 is not new: Remark 9.99.6, part 1, and the status line of Question 9.99.19 already say it. The new part is the exact form of $X$ in Theorem 9.113.9 and the name (MG)$_2$. By R8, the statement carries the index $m$.

This statement is not in Lean.

*Proof.* (1) A datum with $\tau = 2$ has $\lambda_1 < \infty$ (Proposition 9.8.6), so it lies in cell 2, 3 or 4. In cells 2 and 3 the conclusion of (TERM) holds (Lemma 9.99.2), so (TERM) holds. In cell 4 the hypothesis of (TERM) holds (proof of Theorem 9.113.9, part 2), so (TERM) holds if and only if $N_2$ has an HGP, that is, if and only if the datum is not NG (Lemma 9.99.3, part 3). The second equivalence is Theorem 9.113.9, part 3.

(2) By Theorem 9.113.9, part 3, the fields of $\mathrm{NG}_{2,m}$ without M are the fields of (O2)$_m$.

(3) By Theorem 9.113.9, part 3, $\mathrm{NG}_2 \setminus$ (O2) $= X$, and $X$ is the class of the data of cell 4 with $\tau = 2$, with M and with no exchange pair. $\square$

So HR-NG2 is not a part of R-CP1. The statement that makes HR-NG2 hold with no step to treat is (TERM)$_{\tau=2}$, which is R-CP1 together with (MG)$_2$. No member of $X$ is known, and no proof that $X$ is empty is known. Property M at $\tau = 2$ gives a presentation inside the field (Theorem 9.77.2), not an HGP.

**Lemma 9.113.11 (no presentation of an NG field has a maximal first level).** Let $F' \in \mathrm{NG}_2$, put $N = h(F')$, and let $(a, b)$ be a presentation of $N$. Then $E_a = h(K_0(a))$ is not algebraically maximal, and it is not separable-algebraically maximal. The same holds for $E_b$.

Status: a result of this project from the ng2 research notes, checked by the referee report on them, with its repair R10, which we apply: the separable form is relative to Lemma 9.24.16 and Corollary 9.24.8, as in Corollary 9.63.10. The first form uses Lemma 9.59.3, which is known [Kap42, Theorem 3].

This statement is not in Lean.

*Proof.* Suppose that $E_a$ is algebraically maximal. The field $N$ has transcendence degree $m + 2$ over $k$, and $E_a$ has transcendence degree $m + 1$. So $b$ is transcendental over $E_a$, and so over $K_0(a)$. The field $N$ is immediate over $K_0$, so $E_a(b) \subseteq N$ is immediate over $E_a$. Lemma 9.59.3 says that $b$ is good over $E_a$, so over $K_0(a)$ (Lemma 9.24.15). Since $N = h(K_0(a, b))$, the pair $(a, b)$ is an HGP for $N$ (Definition 9.24.17, part 1). But $N$ has no HGP, since $F'$ is NG (Lemma 9.99.3, part 3). This is a contradiction.

For the separable form, $(x, a, b)$ are data of T5-R with finite distances (Corollary 9.60.6, part 1), so $\operatorname{dist}(a, K_0) < \infty$. Corollary 9.59.5, part 2, says that $E_a$ is separable-algebraically maximal if and only if it is algebraically maximal. The pair $(b, a)$ is also a presentation of $N$, which gives the claim for $E_b$. $\square$

On (O2) this is Corollary 9.63.10, part 1. The lemma extends it to all of $\mathrm{NG}_2$, so to $X$ as well. In particular the first level of a presentation of an NG field with $\tau = 2$ always has proper immediate algebraic extensions.

The next proposition is the exact form of HR-NG2. It is an equivalence, not a proof.

**Proposition 9.113.12 (the exact form of (SEP-NG)$_{\tau=2}$).** The following statements are equivalent.

- (a) (SEP-NG)$_{\tau=2}$.
- (b) For each $F' \in \mathrm{NG}_2$ and each field $G \supseteq F'$, finite over $F'$, such that $h(G)$ is immediate and separable over $h(F')$, there are $a, b \in G$ with $G \subseteq h(K_0(a, b))$.

Also (SEP-NG)$_{\tau=2}$ holds if M($G$) holds for each field $G$ as in (b).

Status: a result of this project from the ng2 research notes, checked by the referee report on them, with its repair R6 and the remark of the report that $G$ must contain $F'$, which we apply. It has the status of Lemma 9.113.3.

This statement is not in Lean.

*Proof.* Let $N' = h(F')$. Each finite separable immediate extension $L$ of $N'$ is $N'(\theta_1, \dots, \theta_r)$, and then $G = F'(\theta_1, \dots, \theta_r)$ is as in (b), with $h(G) = L$ (Lemma 9.113.3, part 1). Conversely, let $G$ be as in (b). Then $G = F'(\theta_1, \dots, \theta_r)$ for finitely many $\theta_i$, and $h(G) = N'G$ by (H). This field is finite over $N'$, and it is immediate and separable over $N'$ by hypothesis. So the fields $L$ of (SEP-NG)$_{\tau=2}$ are exactly the fields $h(G)$ with $G$ as in (b). Lemma 9.113.3, part 2, says that $h(G)$ is HR if and only if the condition of (b) holds for $G$. The last claim is Lemma 9.113.3, part 3. $\square$

At $\tau = 1$, Section 9.112 made a step HR in two halves: a descent of the step to the first level of one coordinate, and then Corollary 9.24.27. At $\tau = 2$ the first half fails for every coordinate (Corollary 9.102.30 and Proposition 9.112.14), but the second half survives (Remark 9.102.31). We name the missing half.

**Remark 9.113.13 (the descent statement (DESC$_2$)).** (DESC$_2$) is the statement: for each $F' \in \mathrm{NG}_2$ and each minimal finite separable immediate step $L \ne N' = h(F')$, there are a presentation $(a, b)$ of $N'$ and a finite extension $L'$ of $E_a$ with $L = N'L'$. Relative to Theorem 4.1.2, (DESC$_2$) implies (SEP-NG)$^{\min}_{\tau=2}$. Indeed, $(x, a, b)$ are data of T5-R with $\operatorname{dist}(a, K_0) < \infty$ (Corollary 9.60.6, part 1). For them $N_1 = E_a$ and $N_2 = N'$, and Corollary 9.24.27 gives $L = N'L' = h(k(x, V, b))$ for some $V \in L'$. Together with (SEP)$^{\min}$, Theorem 9.99.7, (c) to (b), then gives (SEP-NG)$_{\tau=2}$ and (SEP). The converse is not known, and (DESC$_2$) itself is open.

Status: a remark of this project from the ng2 research notes, checked by the referee report on them, which found the implication correct, relative to Theorem 4.1.2.

This statement is not in Lean.

### Part C. Dense henselian subfields at full $p$-degree

At $\tau = 2$ the completion $\hat F$ has the full $p$-degree $p^{m+2}$ (Theorem 9.93.7). We now show what this gives for presentations. The main point is a general fact about complete fields. A dense subfield can lose inseparable elements: an element of the completion can be purely inseparable over it. Full $p$-degree is exactly what stops this.

**Lemma 9.113.14 (the $p$-degree of a dense subfield).** Let $L$ be a complete field of characteristic $p$ with a valuation of rank one, and let $M \subseteq L$ be a dense subfield with $[M : M^p] = p^n$ finite. Let $\beta = (\beta_1, \dots, \beta_n)$ be a $p$-basis of $M$, and let $\mathcal B$ be the set of the monomials $\beta^e = \beta_1^{e_1}\cdots\beta_n^{e_n}$ with $0 \le e_i < p$. Then $\mathcal B$ spans $L$ over $L^p$. So $[L : L^p] \le p^n$, and equality holds if and only if $L/M$ is separable.

Status: a result of this project from the referee report on the cp1gen research notes, where it is the general form of Step 1 of the proof of Theorem D of those notes.

This statement is not in Lean.

*Proof.* The Frobenius map $y \mapsto y^p$ is a bijection from $L$ onto $L^p$, and $\nu(y^p - z^p) = p\nu(y - z)$. So it maps Cauchy sequences to Cauchy sequences in both directions, and $L^p$ is complete. The field $L^p(\beta)$ is finite over $L^p$, so it is complete (H), and so it is closed in $L$. It contains $M^p$ and $\beta$, so it contains $M = M^p(\beta)$. Since $M$ is dense in $L$, we get $L^p(\beta) = L$. Each $\beta_i^p$ lies in $L^p$, so $L^p(\beta)$ is spanned over $L^p$ by $\mathcal B$. So $[L : L^p] \le |\mathcal B| = p^n$.

Equality holds if and only if $\mathcal B$ is linearly independent over $L^p$. The set $\mathcal B$ is a basis of $M$ over $M^p$. So $\mathcal B$ is independent over $L^p$ if and only if $M$ and $L^p$ are linearly disjoint over $M^p$. By MacLane's criterion [Lan02, Chapter VIII, Section 4], this holds if and only if $L/M$ is separable. $\square$

**Theorem 9.113.15 (dense henselian subfields of full $p$-degree).** Let $L$ and $M$ be as in Lemma 9.113.14. Assume also that $M$ is henselian and that $[L : L^p] = p^n$. Then $M$ is relatively algebraically closed in $L$.

Status: a result of this project from the cp1gen research notes, in the general form that the referee report on them gives, which checked the proof as correct.

This statement is not in Lean.

*Proof.* Step 1. Let $a \in L$ with $a^p \in M$. By Lemma 9.113.14, $\mathcal B$ is a basis of $L$ over $L^p$. Write $a^p = \sum_{\mu \in \mathcal B}c_\mu^p\mu$ with $c_\mu \in M$, in the basis $\mathcal B$ of $M$ over $M^p$. Also $a^p = a^p \cdot 1$ with $a^p \in L^p$. The set $\mathcal B$ is independent over $L^p \supseteq M^p$, so $c_\mu = 0$ for $\mu \ne 1$, and $c_1^p = a^p$. So $a = c_1 \in M$.

Step 2. Let $b \in L$ be separable algebraic over $M$. The field $M$ is henselian of rank one and dense in $L$, so $\hat M = L$. By Krasner's lemma, as in (Fact A), $b \in M$.

Step 3. Let $a \in L$ be algebraic over $M$. Then $a^{p^e}$ is separable algebraic over $M$ for some $e \ge 0$, so $a^{p^e} \in M$ by Step 2. Step 1, applied $e$ times to $a^{p^{e-1}}, \dots, a$, gives $a \in M$. $\square$

The separable part of Step 3 needs no hypothesis on the $p$-degree. A henselian field of rank one is always separably closed in its completion, even if it has a separable defect. The hypothesis on the $p$-degree removes only the purely inseparable elements. Defects are not removed. They are moved out of the completion, as Corollary 9.113.18 shows.

**Theorem 9.113.16 (presentations at $\tau = 2$).** Let the data be data of T5-R with $\tau(F) = 2$.

1. $F^h = F^{ac} \cap \hat F$.
2. Let $a, b \in \hat F$ with $\operatorname{trdeg}_k k(x, a, b) = m + 2$, and let $K_0(a, b)$ be dense in $\hat F$. Then $h(K_0(a, b))$ is relatively algebraically closed in $\hat F$.

Status: a result of this project from the cp1gen research notes, checked by the referee report on them, which found the proof correct. It is relative to Theorem 9.93.7.

This statement is not in Lean.

*Proof.* By Theorem 9.93.7, $[\hat F : \hat F^p] = p^{m+2}$. We use Theorem 9.113.15 with $L = \hat F$ and $n = m + 2$.

First we show: if $K$ is a field of characteristic $p$ with a $p$-basis $\beta$ of $n$ elements, and $K'$ is a separable algebraic extension of $K$, then $\beta$ is a $p$-basis of $K'$. Let $K''$ be a finite subextension. It is separable over $K$, so $K'' = K''^pK$, and so $K'' = K''^p(\beta)$. The Frobenius map is an isomorphism of $K''$ onto $K''^p$ that maps $K$ onto $K^p$, so $[K''^p : K^p] = [K'' : K]$. Then

$$[K'' : K''^p] = \frac{[K'' : K^p]}{[K''^p : K^p]} = \frac{[K'' : K][K : K^p]}{[K'' : K]} = p^n.$$

So the $p^n$ monomials in $\beta$ span $K''$ over $K''^p$ and are a basis. A linear relation over $K'^p$ among them has finitely many coefficients, which lie in $K''^p$ for some finite $K''$. So the monomials are independent over $K'^p$, and they span $K'$ over $K'^p$, since each element of $K'$ lies in some $K''$.

(1) The field $F$ is purely transcendental over $k$ with the basis $(x, t_1, t_2)$, so it has this $p$-basis (P). The field $F^h$ is separable algebraic over $F$, so $[F^h : (F^h)^p] = p^{m+2}$. It is henselian, it lies in $\hat F$ (H), and it is dense in $\hat F$. Theorem 9.113.15 says that $F^h$ is relatively algebraically closed in $\hat F$. Each element of $F^{ac} \cap \hat F$ is algebraic over $F^h$, so it lies in $F^h$. Conversely $F^h \subseteq \hat F$ is algebraic over $F$.

(2) The field $k(x, a, b)$ has transcendence degree $m + 2$ and $m + 2$ generators over $k$, so it is purely transcendental with the $p$-basis $(x, a, b)$ (P). The field $M = h(K_0(a, b))$ is separable algebraic over it, so it has the $p$-degree $p^{m+2}$. It is henselian, it lies in $\hat F$ (H), and it is dense in $\hat F$ because $K_0(a, b)$ is. Theorem 9.113.15 applies. $\square$

**Corollary 9.113.17 (the dense pair criterion).** Let the data be data of T5-R with $\tau(F) = 2$, and let $a, b \in \hat F$. The following statements are equivalent.

- (i) $F \subseteq h(K_0(a, b))$.
- (ii) $F$ is algebraic over $K_0(a, b)$, and $K_0(a, b)$ is dense in $\hat F$.
- (iii) $F$ is algebraic over $K_0(a, b)$, and $\operatorname{dist}(t_1, K_0(a, b)) = \operatorname{dist}(t_2, K_0(a, b)) = \infty$.

If they hold, then $a, b \in F^h$ and $F^h = h(K_0(a, b))$.

Status: a result of this project from the cp1gen research notes, checked by the referee report on them. It has the status of Theorem 9.113.16.

This statement is not in Lean.

*Proof.* (i) implies (ii). The field $h(K_0(a, b))$ is algebraic over $K_0(a, b)$, and it lies in the closure of $K_0(a, b)$ (H). So $F$ lies in that closure. A closed subfield of $\hat F$ that contains $F$ is $\hat F$. (ii) implies (iii) by the definition of the distance. (iii) implies (ii). The closure of $K_0(a, b)$ is a field that contains $K_0$, $t_1$ and $t_2$. So it contains $F$, and then $\hat F$. (ii) implies (i). Since $F$ is algebraic over $K_0(a, b)$, $\operatorname{trdeg}_k k(x, a, b) = m + 2$. By Theorem 9.113.16, part 2, $M = h(K_0(a, b))$ is relatively algebraically closed in $\hat F$. The elements $t_1, t_2 \in \hat F$ are algebraic over $M$, so they lie in $M$, and $F \subseteq M$.

For the last claim, $M$ is henselian and contains $F$, so $F^h \subseteq M$. The field $M$ has the transcendence degree of $F$, so it is algebraic over $F$, and $M \subseteq \hat F$. By Theorem 9.113.16, part 1, $M \subseteq F^{ac} \cap \hat F = F^h$. $\square$

So at $\tau = 2$, $N_2$ has an HGP if and only if there are $a, b \in \hat F$ such that $F$ is algebraic over $K_0(a, b)$, $K_0(a, b)$ is dense in $\hat F$, and $b$ is good over $K_0(a)$. At $\tau = 2$ "good" here means "of the transcendental type and not dense". Indeed, if $b$ were dense over $K_0(a)$, then $\operatorname{dist}(b, K_0(a)^{ac}) = \infty$, and Lemma 9.60.2 gives a finite distance. This holds at every datum with $\tau = 2$, not only on (O2).

**Corollary 9.113.18 (the defects are not dense).** Let the data be data of T5-R with $\tau(F) = 2$. Let $a, b \in F^h$ with $F$ algebraic over $K_0(a, b)$, and let $N'' = h(K_0(a, b)) \ne F^h$. Then $N''$ is not dense in $\hat F$, and $\operatorname{dist}(t_i, N'') < \infty$ for some $i \in \{1, 2\}$. This applies to the field $N''$ of Corollary 9.63.10, part 2.

Status: a result of this project from the cp1gen research notes, checked by the referee report on them. It has the status of Theorem 9.113.16.

This statement is not in Lean.

*Proof.* If $N''$ were dense in $\hat F$, then $K_0(a, b)$ would be dense, since $N''$ lies in the closure of $K_0(a, b)$ (H). Corollary 9.113.17 would give $F^h = N''$. So $N''$ is not dense. The closure of $N''$ is a field that contains $K_0$. If both $t_1$ and $t_2$ were in it, it would contain $F$ and then $\hat F$. So some $t_i$ is not in it, and $\operatorname{dist}(t_i, N'') < \infty$. $\square$

On (O2), Corollary 9.63.10, part 2, gives a proper finite immediate extension $N_2/N''$ of degree $p^d$. Corollary 9.113.18 says that in this extension some generator keeps a finite distance to $N''$. If $N_2/N''$ is separable, (Fact A) alone gives this. Theorem 9.113.16 is needed only for an inseparable part of $N_2/N''$.

**Corollary 9.113.19 (invariance under algebraic change of the field).** Let $F = k(x, t_1, t_2)$ and $F' = k(x, t'_1, t'_2)$ be fields of data of T5-R with the same $x$, with $F'$ algebraic over $F$, $\hat F' = \hat F$ and $\tau(F) = 2$. Then $F'^h = F^h$. So $F \in$ (O2) if and only if $F' \in$ (O2), and M($F$) holds if and only if M($F'$) holds.

Status: a result of this project from the cp1gen research notes, checked by the referee report on them. It has the status of Theorem 9.113.16 and of Corollary 9.60.6.

This statement is not in Lean.

*Proof.* The field $F$ is algebraic over $F'$, since both have the transcendence degree $m + 2$. So $\tau(F') = 2$ by Lemma 9.24.16. The field $F'^h$ lies in $\hat F' = \hat F$ and is algebraic over $F$, so $F'^h \subseteq F^{ac} \cap \hat F = F^h$ by Theorem 9.113.16, part 1, for $F$. In the same way, part 1 for $F'$ gives $F^h \subseteq F'^{ac} \cap \hat F' = F'^h$. So $F'^h = F^h$, and $(t'_1, t'_2)$ is a presentation of $F^h$. Corollary 9.60.6, parts 2 and 3, gives the rest. $\square$

**Example 9.113.20 (each hypothesis of Theorem 9.113.15 is needed).** Let the data be data of T5-R.

1. Henselian. Let $\tau(F) = 2$ and $M = F$. Then $F$ is dense in $\hat F$ and has the full $p$-degree, but it is not relatively algebraically closed in $\hat F$. Indeed, $\nu(x_1) \ne 0$, so we can choose $c \in \{x_1, x_1^{-1}\}$ with $\nu(c) > 0$. The polynomial $Y^p - Y - c$ has the simple residue root $0$, so by Hensel's lemma it has a root $\alpha \in F^h \subseteq \hat F$. The field $K_0$ is algebraically closed in the purely transcendental extension $F = K_0(t_1, t_2)$, so $\alpha \in F$ would give $\alpha \in K_0$. But $Y^p - Y - c$ has no root in $K_0$. For $c = x_1$, let $r \in K_0$ have the degree $d$ in $x_1$, as a rational function over $k(x_2, \dots, x_m)$. If $d > 0$, then $r^p - r$ has the degree $pd \ne 1$. If $d \le 0$, then $r^p - r$ has a degree at most $0$. For $c = x_1^{-1}$ use the order at $x_1 = 0$ in the same way. So $\alpha \in \hat F$ is algebraic over $F$ and not in $F$.
2. Dense. Let $\tau(F) = 2$ and $M = h(K_0(t_1, t_2^p))$. It is henselian, and it has the $p$-degree $p^{m+2}$, since $K_0(t_1, t_2^p)$ is purely transcendental of transcendence degree $m + 2$. The element $t_2 \in \hat F$ has $t_2^p \in M$. It is not in $M$: it is purely inseparable of degree $p$ over $K_0(t_1, t_2^p)$, and $M$ is separable over this field. So $M$ is not relatively algebraically closed in $\hat F$, and by Theorem 9.113.15, $M$ is not dense in $\hat F$. So $K_0(t_1, t_2^p)$ is not dense at $\tau = 2$. This agrees with Remark 9.62.2, part 1, and Theorem 9.93.7, (a) and (c): at $\tau = 2$ the derivation $\partial_2$ is continuous.
3. Full $p$-degree of $L$. Let $\tau(F) = 1$. By Theorem 9.93.7, $\partial_1$ or $\partial_2$ is not continuous. Say $\partial_2$ is not continuous. By Remark 9.62.2, part 1, $P_2 = K_0(t_1, t_2^p)$ is dense in $\hat F$. Then $M = h(P_2)$ is henselian and dense, and it has the $p$-degree $p^{m+2}$. As in item 2, $t_2^p \in M$ and $t_2 \notin M$. So the conclusion of Theorem 9.113.15 fails at every datum with $\tau = 1$. If $\partial_1$ is not continuous, the same holds with $P_1 = K_0(t_1^p, t_2)$ and $t_1$. Here $[\hat F : \hat F^p] < p^{m+2}$ (Theorem 9.93.7, (b)), and Lemma 9.113.14 says that $\hat F/M$ is not separable.

Status: a result of this project from the referee report on the cp1gen research notes. The notes stated item 3 as a heuristic, and the report proved it.

This statement is not in Lean.

### Part D. First entries of henselian good pairs

R-CP1 asks whether a field of cell 4 with $\tau = 2$ can lack M. Such a field has no HGP (Corollary 9.60.7, part 3). So it helps to know which elements $u \in N_2$ can be the first entry of an HGP. Section 9.108 answered this for many elements of one family at $p = 2$. We now give a criterion for all data.

**Theorem 9.113.21 (the first entry criterion).** Let the data be data of T5-R, with any $\tau$. Let $u \in N_2$ be transcendental over $K_0$, put $B = K_0(u)$, and consider the condition

(b) no $w \in N_2$ that is transcendental over $B$ has the algebraic type over $B$.

1. If $(u, v)$ is an HGP for some $v \in N_2$, then each $w \in N_2$ that is transcendental over $B$ is good over $B$. So (b) holds. Also $h(B) = A_{N_2}(u)$.
2. If (b) fails, then $u$ is the first entry of no HGP.
3. Let $v \in N_2$ with $N_2 = h(K_0(u, v))$. Then $(u, v)$ is an HGP if and only if (b) holds. At $\tau = 2$ the condition $N_2 = h(K_0(u, v))$ is the same as: $K_0(u, v)$ is dense in $\hat F$.
4. In part 3, if $(u, v)$ is not an HGP, then $h(B)$ is not algebraically maximal.

Status: a result of this project from the cp1gen2 research notes, checked by the referee report on them, with its repair, which we apply: condition (b) speaks only of the elements that are transcendental over $B$. The dense form of part 3 holds only at $\tau = 2$ (Example 9.113.23). It uses Theorem 9.4.10, Proposition 9.48.8, part (a), and, for the last sentence of part 3, Corollary 9.113.17.

This statement is not in Lean.

*Proof.* (1) By Definition 9.24.17, part 1, $v$ is transcendental over $B$, $N_2 = h(B(v))$, and $v$ is good over $B$. Apply Theorem 9.4.10 with $H = N_2$ and $\eta = v$. Then $H_0 = h(B)$ and $L = h(B(v)) = N_2$. If $v$ is not dense, part A3 says that each $w \in N_2 \setminus H_0$ has the transcendental type over $B$. If $v$ is dense, part B says that each $w \in N_2$ that is transcendental over $B$ is dense over $B$. An element that is transcendental over $B$ is not in $H_0$, since $H_0$ is algebraic over $B$. So each such $w$ is good. Parts A4 and B say that $H_0$ is relatively algebraically closed in $N_2$. Since $H_0 \subseteq A_{N_2}(u)$ and $A_{N_2}(u)$ is algebraic over $H_0$, we get $H_0 = A_{N_2}(u)$.

(2) If $(u, v)$ were an HGP, part 1 would make each $w$ good, and by (T) no $w$ would have the algebraic type.

(3) The field $N_2$ has transcendence degree $m + 2$ over $k$, and $B$ has $m + 1$, so $v$ is transcendental over $B$. If (b) holds, $v$ does not have the algebraic type, so $v$ is good by (T), and $(u, v)$ is an HGP. The converse is part 1. Let $\tau = 2$. If $N_2 = h(K_0(u, v))$, then $K_0(u, v)$ is dense, since its closure contains $h(K_0(u, v)) \supseteq F$ (H). Conversely, let $K_0(u, v)$ be dense. If $v$ were algebraic over $K_0(u)$, then $K_0(u, v) \subseteq \operatorname{cl}(u)$, which is complete, so $F \subseteq \operatorname{cl}(u)$ and $\tau(F) \le 1$ (Definition 9.8.1), a contradiction. So $K_0(u, v)$ has transcendence degree $m + 2$, and $F$ is algebraic over it, since $u, v \in N_2$ are algebraic over $F$. Corollary 9.113.17 gives $N_2 = h(K_0(u, v))$.

(4) The pair $(u, v)$ is a pair of generators of $N_2$ with the first level $h(B)$ (Section 9.48). If $h(B)$ were algebraically maximal, Proposition 9.48.8, part (a), would make $(u, v)$ an HGP. $\square$

So, given a partner $v$ with $N_2 = h(K_0(u, v))$, the HGP status of $(u, v)$ depends only on $u$. If $h(B)$ is algebraically maximal, then (b) holds by Kaplansky's argument (Lemma 9.59.3). On (O2) the condition (b) fails for every $u$ that has such a partner. This is a restatement of Corollary 9.60.7, part 3, through (T) and Theorem 9.4.10, and not a new obstruction.

**Corollary 9.113.22 (two invariances of the HGP status).** Let the data be data of T5-R, and let $u, u', v, v' \in N_2$.

1. Let $h(K_0(u)) = h(K_0(u'))$. Then (b) holds for $u$ if and only if it holds for $u'$, and $h(K_0(u, v)) = h(K_0(u', v))$. So $(u, v)$ is an HGP if and only if $(u', v)$ is one.
2. Let $N_2 = h(K_0(u, v)) = h(K_0(u', v'))$, and let $\varphi \colon K_0(u, v) \to K_0(u', v')$ be a $K_0$-isomorphism with $\varphi(u) = u'$ and $\varphi(v) = v'$ that keeps $\nu$. Then $(u, v)$ is an HGP if and only if $(u', v')$ is one.

Status: a result of this project from the cp1gen2 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The fields $K_0(u)$ and $K_0(u')$ are both algebraic over $H = h(K_0(u))$. So an element is transcendental over one of them if and only if it is transcendental over $H$, and by (T) its type over each of them is its type over $H$. So (b) for $u$ and for $u'$ say the same thing. Also $u' \in H \subseteq h(K_0(u, v))$, so $h(K_0(u', v)) \subseteq h(K_0(u, v))$ by (H), and the other inclusion holds in the same way. By Theorem 9.113.21, parts 2 and 3, the HGP status of $(u, v)$ and of $(u', v)$ is the status of (b).

(2) The element $v$ is transcendental over $K_0(u)$ if and only if $v'$ is transcendental over $K_0(u')$. The map $\varphi$ restricts to a valued isomorphism of $K_0(u)$ onto $K_0(u')$. For $c \in K_0(u)$ and $f \in K_0(u)[X]$ it gives $\nu(v' - \varphi(c)) = \nu(v - c)$ and $\nu(f^\varphi(v')) = \nu(f(v))$, where $f^\varphi$ has the coefficients mapped by $\varphi$. The distance and the approximation type (Definition 3.58.2) are defined by these values. So $v$ is good over $K_0(u)$ if and only if $v'$ is good over $K_0(u')$. $\square$

**Example 9.113.23 (the dense form of part 3 fails at $\tau = 1$).** Let the data be data of T5-R with $\lambda_1 = \infty$, that is, in cell 1. Then $\tau(F) = 1$ (Proposition 9.8.6), and $(t_2, t_1)$ is an HGP (Lemma 9.99.2). So $u = t_2$ satisfies (b) by Theorem 9.113.21, part 1. Put $v = t_1^p$. The closure of $K_0(t_2, t_1^p)$ contains the closure of $K_0$, which contains $t_1$. So it contains $F$, and $K_0(u, v)$ is dense in $\hat F$. But $t_1$ is purely inseparable of degree $p$ over $K_0(t_2, t_1^p)$, and $h(K_0(t_2, t_1^p))$ is separable over this field. So $t_1 \notin h(K_0(u, v))$, and $(u, v)$ is not an HGP. So density and (b) together do not give an HGP when $\tau < 2$.

Status: a result of this project from the referee report on the cp1gen2 research notes.

This statement is not in Lean.

In cell 4 the definition of the cell already excludes many first entries. A good pair $(u, v)$ in $F$ with $F = k(x, u, v)$ puts $F$ outside cell 4. The next results turn this into statements about HGPs.

**Proposition 9.113.24 (generating first entries in cell 4).** Let $F$ lie in cell 4, with any $\tau$. Let $u \in F$ be transcendental over $K_0$, and let $F = K_0(u, v')$ for some $v' \in F$. Then $v'$ has the algebraic type over $K_0(u)$ and over $h(K_0(u))$, the element $u$ is the first entry of no HGP, and $h(K_0(u))$ is not algebraically maximal.

Status: a result of this project from the cp1gen2 research notes, checked by the referee report on them, which found it correct for any $\tau$.

This statement is not in Lean.

*Proof.* By the transcendence degree, $v'$ is transcendental over $K_0(u)$. If $v'$ were good over $K_0(u)$, then $(u, v')$ would be a good pair in $F$ with $F = k(x, u, v')$, and $F$ would not lie in cell 4. So $v'$ is not good, and by (T) it has the algebraic type over $K_0(u)$ and over $h(K_0(u))$. Theorem 9.113.21, part 2, with $w = v'$, shows that $u$ is the first entry of no HGP. Also $N_2 = h(F) = h(K_0(u, v'))$, so Theorem 9.113.21, part 4, shows that $h(K_0(u))$ is not algebraically maximal. $\square$

**Proposition 9.113.25 (Möbius generators).**

1. Let $w \in F$. Then $F = K_0(w, t_2)$ if and only if $w = (at_1 + b)/(ct_1 + d)$ with $a, b, c, d \in U$ and $ad - bc \ne 0$.
2. Let $F$ lie in cell 4, with any $\tau$, and let $w$ be as in part 1. Then $t_2$ has the algebraic type over $K_0(w)$ and over $h(K_0(w))$, $w$ is the first entry of no HGP, and $h(K_0(w))$ is not algebraically maximal.
3. The same holds with $E$ and $t_1$ in place of $U$ and $t_2$, for $w = (at_2 + b)/(ct_2 + d)$ with $a, b, c, d \in E$.

Status: a result of this project from the cp1gen research notes, checked by the referee report on them, with its repairs, which we apply: the elements $w$ are called Möbius generators over $U$, not first entries, and parts 2 and 3 hold on all of cell 4 by the short proof of the report. The question (Q-Möb) of the notes asked for such a $w$ with $t_2$ of the transcendental type over $K_0(w)$ in cell 4. By part 2 its answer is no, so we do not state it as open.

This statement is not in Lean.

*Proof.* (1) We have $K_0(w, t_2) = U(w)$ and $F = U(t_1)$, with $t_1$ transcendental over $U$. If $w$ is a Möbius image of $t_1$, then $t_1 = (dw - b)/(a - cw) \in U(w)$. Conversely, let $U(w) = U(t_1)$. Then $w \notin U$, and $w = P(t_1)/Q(t_1)$ with coprime $P, Q \in U[X]$. The element $t_1$ is a root of $P(X) - wQ(X) \in U(w)[X]$. This polynomial is irreducible in $U[w][X]$: it has degree $1$ in the variable $w$, and its coefficients $P$ and $Q$ are coprime. By Gauss's lemma it is irreducible over $U(w)$. Its degree in $X$ is $\max(\deg P, \deg Q)$, and this is $[U(t_1) : U(w)] = 1$. So $w$ is a Möbius image of $t_1$.

(2) By part 1, $F = K_0(w, t_2)$, and Proposition 9.113.24 with $u = w$ and $v' = t_2$ gives the claims.

(3) The proof of part 1 with $E$ and $t_2$ gives $F = K_0(w, t_1)$. Use Proposition 9.113.24 with $v' = t_1$. $\square$

Proposition 9.113.24 needs $F = K_0(u, v')$. The next lemma and corollary remove most of this hypothesis. Let $u \in F$ be transcendental over $K_0$. The field $A_F(u)$ is the relative algebraic closure of $K_0(u)$ in $F$. It need not be $K_0(u)$. But it is always a rational function field in one variable over $K_0$.

**Lemma 9.113.26 (the Lüroth reduction).** Let $u \in F$ be transcendental over $K_0$. Then $A_F(u) = K_0(g)$ for some $g \in F$.

Status: a result of this project. The cp1gen2 research notes stated it as a heuristic, and the referee report on them gave a proof. The proof here uses the generalized Lüroth theorem (Theorem 9.74.2), which is known [Ig51], [Sa53].

This statement is not in Lean.

*Proof.* The field $A_F(u)$ lies between $K_0$ and $F = K_0(t_1, t_2)$, and $t_1, t_2$ are algebraically independent over $K_0$. It contains $u$ and is algebraic over $K_0(u)$, so $\operatorname{trdeg}_{K_0}A_F(u) = 1$. Theorem 9.74.2 with $K = K_0$ and $n = 2$ gives $A_F(u) = K_0(g)$ with $g \in A_F(u)$. $\square$

The referee report gives a second proof, with the classical theorem of Lüroth only. Choose a line $\ell$ in the $(t_1, t_2)$-plane over $K_0$ on which $u$ is defined and not constant. The local ring of $K_0[t_1, t_2]$ at $\ell$ is a discrete valuation ring of $F$ with the residue field $K_0(s)$, where $s$ is a parameter of $\ell$. Its valuation is trivial on $K_0(u)$, since the residue of $u$ is transcendental over $K_0$, so it is trivial on $A_F(u)$. So the residue map embeds $A_F(u)$ into $K_0(s)$ over $K_0$, and Lüroth's theorem in one variable applies (Exercise 7).

**Corollary 9.113.27 (the automatic failure in cell 4).** Let $F$ lie in cell 4, with any $\tau$. Let $u \in F$ be transcendental over $K_0$, and let $F = A_F(u)(v')$ for some $v' \in F$. Then $u$ is the first entry of no HGP.

Status: a result of this project from the referee report on the cp1gen2 research notes. It contains Proposition 9.113.24, and, for the fields of cell 4, Proposition 9.108.5.

This statement is not in Lean.

*Proof.* Suppose that $(u, v)$ is an HGP for some $v \in N_2$. By Theorem 9.113.21, part 1, $A_F(u) \subseteq A_{N_2}(u) = h(K_0(u))$. By Lemma 9.113.26, $A_F(u) = K_0(g)$. Then $K_0(u) \subseteq K_0(g) \subseteq h(K_0(u))$, so $h(K_0(g)) = h(K_0(u))$ by (H). The element $v'$ is transcendental over $K_0(u)$, since otherwise $F = A_F(u)(v')$ would be algebraic over $K_0(u)$. By Theorem 9.113.21, part 1, $v'$ is good over $K_0(u)$. By (T) it is good over $h(K_0(u)) = h(K_0(g))$, and so over $K_0(g)$. Now $F = K_0(g, v') = k(x, g, v')$, so $(g, v')$ is a good pair in $F$ that generates $F$. This contradicts cell 4. $\square$

If $F = K_0(u, v')$, then $F = A_F(u)(v')$, so Corollary 9.113.27 contains Proposition 9.113.24. Let $w \in E \setminus K_0$. Then $E$ is algebraic over $K_0(w)$ and relatively algebraically closed in $F = E(t_2)$, so $A_F(w) = E$ and $F = A_F(w)(t_2)$. So in cell 4 the corollary contains Proposition 9.108.5, part 2, and in the same way part 1. On cell 4, a first entry $u \in F$ of an HGP needs $F$ to be not rational over $A_F(u)$: the extension $F/A_F(u)$ is not separable, or it has a positive genus, or it has genus $0$ and no rational point.

**Theorem 9.113.28 (cell 4 together with an HGP).** Let $F$ lie in cell 4 with $\tau(F) = 2$, and let $N_2$ have an HGP. By Corollary 9.60.7, part 1, there is an HGP $(s_1, t'_2)$ with $s_1 \in F$.

1. Each $s \in F$ with $h(K_0(s)) = h(K_0(s_1))$ has $F \ne A_F(s)(v')$ for every $v' \in F$. In particular $F \ne K_0(s, v')$ for every $v' \in F$.
2. $A_F(s_1) \subseteq h(K_0(s_1))$.
3. For any data of T5-R, with any $\tau$: if $s \in F$ satisfies (b) of Theorem 9.113.21 and $F = K_0(s, v')$ for some $v' \in F$, then $F$ does not lie in cell 4.

Status: a result of this project from the cp1gen2 research notes, checked by the referee report on them, with its repair, which we apply: part 3 says "not in cell 4", not "in cell 3". Part 1 uses Corollary 9.113.27, from the same report, in place of the form $F \ne K_0(s, v')$ of the notes.

This statement is not in Lean.

*Proof.* (3) We have $N_2 = h(F) = h(K_0(s, v'))$. By Theorem 9.113.21, part 3, $(s, v')$ is an HGP, so $v'$ is good over $K_0(s)$. So $(s, v')$ is a good pair in $F$ with $F = k(x, s, v')$, and $F$ is not in cell 4.

(1) By Corollary 9.113.22, part 1, $(s, t'_2)$ is an HGP. Corollary 9.113.27 gives $F \ne A_F(s)(v')$. Since $K_0(s, v') \subseteq A_F(s)(v')$, also $F \ne K_0(s, v')$.

(2) $A_F(s_1) \subseteq A_{N_2}(s_1) = h(K_0(s_1))$ by Theorem 9.113.21, part 1. $\square$

**Remark 9.113.29 (where an HGP can live at $\tau = 2$).** Let $\tau(F) = 2$. The pairs that can be HGPs are the pairs $(u, v) \in N_2^2$ with $N_2 = h(K_0(u, v))$, that is, with $K_0(u, v)$ dense in $\hat F$ (Theorem 9.113.21, part 3). Sort them into three classes. Class I: $u, v \in F$ and $F = K_0(u, v)$. Class II: $u, v \in F$ and $K_0(u, v) \ne F$. Then $F/K_0(u, v)$ is finite, since $F$ is finitely generated and both fields have the transcendence degree $m + 2$, and $K_0(u, v)$ lies in the class $\mathcal H(F)$ of Section 9.62, by the definition of that class. Class III: $u \notin F$ or $v \notin F$.

Theorem 9.60.4, part 2, maps each HGP $(t'_1, t'_2)$ by a valued $K_0$-isomorphism to a pair $(s_1, s_2)$ of class I or II with $h(K_0(s_1, s_2)) = N_2$. By Corollary 9.113.22, part 2, $(s_1, s_2)$ is again an HGP. By Proposition 9.24.23, the second entry of an HGP has the transcendental type and is not dense. So a pair of class I or II is an HGP if and only if $s_2$ has the transcendental type over $K_0(s_1)$. In cell 4 no pair of class I is an HGP, by the definition of the cell. So a field $F$ of cell 4 with $\tau = 2$ has an HGP if and only if there are $s_1, s_2 \in F$ with $K' = K_0(s_1, s_2) \ne F$, $F \subseteq h(K')$, and $s_2$ of the transcendental type over $K_0(s_1)$. Then $(x, s_1, s_2)$ are data of T5-R for $K'$ with $\lambda_1 < \infty$ (Lemma 9.24.16), and $K'$ lies in cell 2 for these data.

Status: a remark of this project from the cp1gen2 research notes, checked by the referee report on them. The report found the content mostly in Theorem 9.60.4 and Proposition 9.24.23, so we state it as a remark with these citations, with its repairs, which we apply: the finiteness in class II comes from the transcendence degree, the membership in $\mathcal H(F)$ comes from the definition, and $K'$ lies in cell 2.

This statement is not in Lean.

**Example 9.113.30 (three first entries).** Let the data be data of T5-R, and let $c \in K_0^\times$.

1. $w = t_1^p + ct_2$ is a generating first entry: $t_2 = (w - t_1^p)/c$, so $F = K_0(w, t_1)$. If $F$ lies in cell 4, then $w$ is the first entry of no HGP (Proposition 9.113.24). In particular $K_0(w)$ is relatively algebraically closed in $F$.
2. $w = (t_1 + t_2)^p$ is not a generating first entry, since $w \in F^p$ and a generator of $F$ over $K_0$ together with one more element must be $p$-independent of $x$. But $A_F(w) = K_0(t_1 + t_2)$, because $K_0(t_1 + t_2)$ is relatively algebraically closed in the purely transcendental extension $F = K_0(t_1 + t_2, t_2)$. So $F = A_F(w)(t_2)$, and in cell 4 the element $w$ is the first entry of no HGP (Corollary 9.113.27).
3. $w = t_1^p + x_1t_2^p$ is not a generating first entry. Indeed, $(x, t_1, t_2)$ is a $p$-basis of $F$ (P). If $F = K_0(w, v')$, then $F = F^p(x, w, v')$, so $(x, w, v')$ is also a $p$-basis. But $w \in F^p(x_1)$, so $F^p(x, w, v') = F^p(x, v')$ has a degree at most $p^{m+1}$ over $F^p$, a contradiction. For the family of Section 9.106 at $p = 2$, with $x_1 = u_1$, Theorem 9.108.20 with $s = 1$ and $\Phi(X) = u_1X^2$ shows that $t_2$ has the algebraic type over $K_0(w)$, so $w$ is the first entry of no HGP there (Theorem 9.113.21, part 2). In general we do not know whether $F$ is rational over $A_F(w)$, so Corollary 9.113.27 does not decide this entry.

Status: a result of this project from the referee report on the cp1gen2 research notes. The notes proposed item 1 as an element with $K_0(w)$ not relatively algebraically closed in $F$. The report showed that this is false, and we give the correct statement.

This statement is not in Lean.

### What stays open

1. M2: property M on the pairs of $\mathcal P_m$ with $\tau = 2$. By Theorem 9.113.4 it is R-CP1, HR-SEP2 and HR-NG2 together.
2. R-CP1, the emptiness of (O2). A negative answer to Question 9.8.26 would give it (Remark 9.19.1), and it would also make HR-NG2 vacuous (Remark 9.113.7).
3. (MG)$_2$, that is, whether the class $X$ is empty. A member of $X$ would be a field of cell 4 with $\tau = 2$, with M and with no exchange pair.
4. HR-SEP2, that is, (SEP) on cell 2, and HR-NG2, that is, (SEP-NG)$_{\tau=2}$ in the form of Proposition 9.113.12. The statement (DESC$_2$) of Remark 9.113.13 would give HR-NG2 at the minimal steps.
5. R-CP3, property M on R_bi. No member of R_bi is known.
6. Whether every $u \in N_2$ transcendental over $K_0$ has a partner $v$ with $N_2 = h(K_0(u, v))$. Given such a partner, Theorem 9.113.21 decides the HGP status by $u$ alone.
7. Whether a field of cell 4 with $\tau = 2$ exists, and whether one with an HGP exists.
8. An outside reading of this section and of the results it assembles, and the Lean form of this section.

### Exercises

1. Show that the field $L^p$ of Lemma 9.113.14 is complete. *Hint:* the Frobenius map is a bijection of $L$ onto $L^p$, and $\nu(y^p - z^p) = p\nu(y - z)$.
2. Let $K$ be a field of characteristic $p$ and $K'/K$ a finite extension. Show that $[K' : K'^p] = [K : K^p]$ when both are finite. *Hint:* compute $[K' : K^p]$ through $K$ and through $K'^p$, and use that the Frobenius map sends $K'$ onto $K'^p$ and $K$ onto $K^p$.
3. In Example 9.113.20, item 1, show that $Y^p - Y - x_1^{-1}$ has no root in $K_0$. *Hint:* use the order of vanishing at $x_1 = 0$ over $k(x_2, \dots, x_m)$.
4. Let $F$ be a datum of T5-R with $\tau(F) = 2$. Show that no subfield $K \subseteq \hat F$ of transcendence degree at most $m + 1$ over $k$ with $K_0 \subseteq K$ is dense in $\hat F$. *Hint:* such a field lies in $\operatorname{cl}(u)$ for a suitable $u$, or in $\operatorname{cl}(\emptyset)$, and $\operatorname{cl}(u)$ is closed.
5. Prove that the cells 1 to 4 partition the data of T5-R. *Hint:* for $\lambda_1 < \infty$, the extension $E(t_2)/E$ is immediate, so the fourth case of Section 9.4 does not occur.
6. In Theorem 9.113.9, part 1, explain why a presentation of $N$ can never lie in cell 1 when $\tau = 2$. *Hint:* Lemma 9.24.16, or Proposition 9.8.6.
7. Complete the second proof of Lemma 9.113.26. Show that a valuation that is trivial on a field $K_1$ is trivial on each algebraic extension of $K_1$. *Hint:* if $\nu(a) \ne 0$ for a root $a$ of $X^n + c_{n-1}X^{n-1} + \dots + c_0$ with $\nu(c_i) = 0$ or $c_i = 0$, and $c_0 \ne 0$, compare the values of the terms.
8. Let $F$ lie in cell 4, and let $w = t_1 + \Phi(t_2) + \beta$ with $\Phi \in K_0[X]$ and $\beta \in K_0$. Show that $w$ is the first entry of no HGP. *Hint:* $F = K_0(w, t_2)$ and Proposition 9.113.24.
9. Show that the class (O2)$_m$ is empty if and only if M holds on each field of cell 4 with $\tau = 2$ and this $m$. *Hint:* Remark 9.19.1.

### What this section does not prove

1. It does not prove M2 or any of its three faces. It shows only that they form one statement.
2. It does not prove M on R_bi, and it does not decide whether R_bi is empty.
3. It does not decide whether $X$ is empty, so it does not answer the weak form of Question 9.99.19.
4. It does not prove (DESC$_2$), (SEP) or (SEP-NG)$_{\tau=2}$.
5. It does not answer Question 9.8.26.
6. It gives no new obstruction for (O2). Theorem 9.113.21 and Corollary 9.113.27 restrict the possible first entries of an HGP, but they do not show that a field of cell 4 has no HGP.
7. It does not rewrite earlier sections, and it does not formalize any statement in Lean.

### The next step

The two open statements are now M2 and R-CP3. For M2 the most direct test is (MG)$_2$ on the family of Section 9.106 at $p = 2$: take a member in cell 4 with a datum of Theorem 9.4.6 and decide whether it has an exchange pair. A member without one would be the first known element of $X$. In the other direction, Corollary 9.113.27 shows where an HGP of a field of cell 4 must start: at an element $u \in F$ such that $F$ is not rational over $A_F(u)$. The inseparable entries of Example 9.113.30, item 3, and the entries with a curve of positive genus are the real tests.

### Status

- Lemma 9.113.3, Theorem 9.113.4, Definition 9.113.8, Theorem 9.113.9, Corollary 9.113.10, Lemma 9.113.11, Proposition 9.113.12 and Remark 9.113.13 are results of this project from the ng2 research notes, checked by the referee report on them. The repairs of that report, which we apply: R1, $x$ fixed in Theorem 9.113.9; R2, Corollary 9.113.10, part 1, is marked as not new; R3, the heuristic on the invariants of Remark 9.19.16 is left out; R6 and R7, the wording of Lemma 9.113.3; R8, the index $m$; R9, the full status of Theorem 9.113.4; R10, the status of the separable form of Lemma 9.113.11. Following R4, the notes' statements on the failure of density at $\tau = 2$ and on descended steps are not repeated, since Section 9.102 has them (Theorem 9.102.28, Corollary 9.102.30, Remark 9.102.31).
- Theorems 9.113.15 and 9.113.16, Corollaries 9.113.17 to 9.113.19 and Proposition 9.113.25 are from the cp1gen research notes, checked by the referee report on them, with its repairs, which we apply. Lemma 9.113.14 and Example 9.113.20 come from that report. The routes of those notes toward R-CP1 are left out, as the report found them unproved, and the question (Q-Möb) is answered by Proposition 9.113.25.
- Theorem 9.113.21, Corollary 9.113.22, Proposition 9.113.24, Theorem 9.113.28 and Remark 9.113.29 are from the cp1gen2 research notes, checked by the referee report on them, with its repairs, which we apply. Example 9.113.23, the proof of Lemma 9.113.26, Corollary 9.113.27 and Example 9.113.30 come from that report. The claims of those notes on the entries $g(t_1)$, on the element $t_1^p + ct_2$ and on the additive entries were found false by the report, and are left out or corrected in Example 9.113.30. A statement of the notes on Theorem 9.4.6 is the proof of Remark 9.19.1 and is not repeated.
- Written for this section: Definition 9.113.1, Lemma 9.113.2, Theorem 9.113.5, Corollary 9.113.6, Remark 9.113.7, the exercises, and the motivation.
- Relativity: Theorems 9.113.4 and 9.113.5 and Corollary 9.113.6 are relative as their status lines say, in particular to Theorem 4.1.2, Section 9.10 and Lemma 9.100.5. Remark 9.113.13 is relative to Theorem 4.1.2. Part C needs only [EP], [Lan02] and Theorem 9.93.7. Part D uses [Ig51] and [Sa53] through Theorem 9.74.2, and it is relative to Theorem 9.4.10, Proposition 9.48.8, part (a), Theorem 9.60.4 and Theorem 9.74.2, with their status.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The four open leaves of T5 were stated for four different classes of fields: (O2), R_bi, cell 2 and the NG bases with $\tau = 2$. The descent of Section 9.60 is what joins three of them. At $\tau = 2$ a henselian presentation of $F^h$ can be moved into $F$ by a valued isomorphism, so a finite step over a base is HR exactly when its generating field has a presentation inside its henselization. Property M on these generating fields then controls both T5-R and T5-HR at $\tau = 2$. Part C explains why $\tau = 2$ is the case of full $p$-degree in which dense presentations behave well: a dense henselian subfield of full $p$-degree can lose no inseparable element. Part D is a field-theoretic form of the tests of Sections 9.108 and 9.109.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a complete field of rank one is henselian, a finite extension of it is complete, and Hensel's lemma, in Lemma 9.113.14, Theorem 9.113.15 and Example 9.113.20; through Corollary 9.105.51, part 2, in Lemma 9.113.2.
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Chapter VIII, Section 4 (MacLane's criterion for separability), in Lemma 9.113.14; Gauss's lemma, in Proposition 9.113.25.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2, in Remark 9.113.13 and Theorem 9.113.5.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Lemma 9.59.3, in Lemma 9.113.11 and after Theorem 9.113.21.
- [Ig51] J. Igusa, On a theorem of Lueroth, Mem. Coll. Sci. Univ. Kyoto Ser. A Math. 26 (1951), 251-253. Used: the generalized Lüroth theorem (Theorem 9.74.2), in Lemma 9.113.26.
- [Sa53] P. Samuel, Some remarks on Lüroth's theorem, Mem. Coll. Sci. Univ. Kyoto Ser. A Math. 27 (1953), 223-224. Used: a field-theoretic proof of Theorem 9.74.2, in Lemma 9.113.26.

Cross-references: Section 3.58 (Definition 3.58.2), Section 4.1 (Theorem 4.1.2), Section 4.2 (Theorems 4.2.9 and 4.2.11), Section 9.1 (Lemma 9.1.2, Definitions 9.1.4 and 9.1.5), Section 9.2 (Theorem 9.2.4), Section 9.4 (Theorems 9.4.6 and 9.4.10, Definition 9.4.19), Section 9.7 (Theorem 9.7.2), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Proposition 9.8.6, Question 9.8.26), Section 9.10 (Corollary 9.10.10, Definition 9.10.15, Theorem 9.10.16), Section 9.11 (Lemma 9.11.8, Theorems 9.11.10 and 9.11.17), Section 9.16 (Fact A), Section 9.19 (Remark 9.19.1), Section 9.24 (Corollary 9.24.8, Lemmas 9.24.15 and 9.24.16, Definition 9.24.17, Propositions 9.24.18 and 9.24.23, Corollary 9.24.27), Section 9.48 (Proposition 9.48.8), Section 9.51 (Theorem 9.51.2), Section 9.59 (Lemma 9.59.3, Corollary 9.59.5), Section 9.60 (Lemmas 9.60.1 and 9.60.2, Theorem 9.60.4, Corollaries 9.60.6 to 9.60.8), Section 9.62 (Remark 9.62.2), Section 9.63 (Corollary 9.63.10), Section 9.74 (Theorem 9.74.2), Section 9.77 (Theorem 9.77.2), Section 9.93 (Theorem 9.93.7, Corollary 9.93.10), Section 9.94 (Proposition 9.94.4), Section 9.99 (Definition 9.99.1, Lemmas 9.99.2 and 9.99.3, Remark 9.99.6, Theorems 9.99.7 and 9.99.13, Corollary 9.99.15, Proposition 9.99.17, Question 9.99.19), Section 9.100 (Lemma 9.100.5, Corollary 9.100.17), Section 9.101 (Definition 9.101.1), Section 9.102 (Theorem 9.102.28, Corollary 9.102.30, Remark 9.102.31), Section 9.105 (Corollaries 9.105.51 and 9.105.53), Section 9.106, Section 9.108 (Proposition 9.108.5, Theorem 9.108.20), Section 9.112 (Theorem 9.112.9, Corollary 9.112.11), Section 11.31 (Definition 11.31.9, Theorem 11.31.12).
