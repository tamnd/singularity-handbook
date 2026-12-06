---
title: "The exchange property and the case tau = 1"
nodes: []
sources: [BGR, EP, Kap42, Te]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The exchange property and the case tau = 1

Section 9.60 settles the descent from the henselization when $\tau = 2$. When $\tau = 1$ it stops at Proposition 9.60.13. There a henselian presentation with M leads to the gap of Theorem 9.4.6 at an element $s \in F$, or to a presentation in which each coordinate lies in the closure of the other. This section continues the study of $\tau = 1$. It works in Setting G of Section 9.60, so it applies to every pair of $\mathcal{P}_m$ and not only to the fields of the data of Target T5.

The first tool is Theorem 9.10.9 in Setting G (Theorem 9.66.1). If $F$ is algebraic over $L_u$ for some $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, separable or not, then condition (C) holds at an element of $F$. So the inseparable branch of case (ii) of Proposition 9.60.13 is empty. The second tool is a short lemma: a good element that lies in a closure is dense (Lemma 9.66.3). With these two tools we fix the shape of a henselian good pair on the fields that have neither (C) nor a datum of Theorem 9.4.6. The first coordinate lies outside $F$, and the pair that Lemma 9.4.4 gives from it is in a configuration that we call (R) (Corollary 9.66.11). The first version of Remark 9.60.14 gave a wrong reason for this obstruction. Section 9.60 now carries the correct reason.

On the fields of (O) with $\tau = 1$, a henselian good pair breaks the exchange property of the closure operator $u \mapsto \operatorname{cl}(u)$ (Proposition 9.66.13). So (TERM), together with the exchange property (EX-O) on the fields of (O) with $\tau = 1$, makes this part of (O) empty (Corollary 9.66.14). This is a reformulation, not a reduction: under (TERM), (EX-O) is equivalent to the statement that (O) has no field with $\tau = 1$. The exchange property fails for some data of T5-R with $\tau = 1$ (Theorem 9.71.8), so we state it only on (O). We also show that a positive answer to Question 3.59.15 at $\tau = 1$, together with (TERM), gives M on all fields of (O) with $\tau = 1$ (Corollary 9.66.15).

The section has seven parts. Part A transfers Theorem 9.10.9 to Setting G and states what remains of the descent at $\tau = 1$. Part B gives two lemmas on closures, and it shows that a presentation at an element of $F$ is a gap of Type I. Part C treats henselian dense subfields and sorts the remaining fields into four kinds. Part D studies the pairs that fail condition 4 of Definition 9.4.19, and the henselian good pairs. Part E shows that the present tools cannot repair configuration (R). Part F treats the exchange property. Part G tests the results on known examples.

The tools are Section 9.8 (closures and the invariant $\tau$), Section 9.10 (fields that are algebraic over a completion), Section 9.46 (the class (O) and Step A), Section 9.51 (the transfer to the completion of an immediate field), Section 9.60 (Setting G), Section 9.62 (henselian dense subfields) and Lemma 9.6.1 on approximation types.

### Setting

We use Setting G of Section 9.60, with its facts (R1) to (R6) and Lemma 9.60.1. So $(F, \nu)$ is a valued function field over $k$ of rank one with residue field $k$ and $\operatorname{trdeg}_kF = m + 2$, the values of $x = (x_1, \dots, x_m)$ form a basis of $\Gamma_F$, $K_0 = k(x)$, and $\mathbb{M}$ is a big field. Closures and henselizations of subfields of $F^h$ are taken in $\hat F$, and $h(B)$ is the henselization of $B$ inside $F^h$. The fields $\operatorname{cl}(S)$ and $L_u$ are those of Definition 9.8.1, and $\tau_x(F)$ is the invariant of Section 9.60. For a subfield $B$ of $\mathbb{M}$, $B^{ac}$ is its algebraic closure in $\mathbb{M}$. For the data of Target T5 we write $N_2 = F^h$, as in Section 9.24.

We use these words.

- Dense and good elements. Let $L$ be a subfield of $\mathbb{M}$, and let $y \in \mathbb{M}$ be transcendental over $L$. The element $y$ is *dense* over $L$ if $\operatorname{dist}(y, L) = \infty$, that is, if $y$ lies in the closure of $L$. It is *good* over $L$ if it is dense, or of transcendental type over $L$ with $\operatorname{dist}(y, L) < \infty$ (Section 9.46).
- Condition (C). Condition (C) *holds at* $V$ if $V \in \hat F$ and $F \subseteq L_V$. In Setting G the field $K_0(V)$ is immediate over $K_0$, because $\hat F$ is. So this is the condition (C) of Section 9.46. It gives M($F$) and local uniformization on $F$ (Theorem 3.57.5 with $t_1 = V$ and $s = 2$, and Corollary 3.57.6).
- Data of Theorem 9.4.6. A *datum of Theorem 9.4.6* is a pair $(B, \eta)$ with $k \subseteq B \subseteq F$, $\eta \in F^h$, $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. Then M($F$) holds (Theorem 9.4.6). The definition does not use $x$.
- The conditions of an exchange pair. Conditions 1 to 4 of Definition 9.4.19 make sense in Setting G, with $k(x, u) = K_0(u)$. We use them for pairs $(u, v)$ with $u \in F$ and $v \in F^h$. By (R5), condition 4 fails exactly when $v \notin F$ and $v \in \operatorname{cl}(u)$.
- Presentations. A *henselian presentation* of $F^h$ is a pair $t' = (t'_1, t'_2)$ of elements of $F^h$ with $F^h = h(K_0(t'_1, t'_2))$. Then $t'_1$ and $t'_2$ are algebraically independent over $K_0$. The presentation *has M* if M($K_0(t'_1, t'_2)$) holds. It is a *henselian good pair* if also $t'_2$ is good over $K_0(t'_1)$. For the data of T5-R this is a henselian good pair for $N_2$ (Definition 9.24.17, part 1, and Lemma 9.24.15). The presentation is *bi-closed* if $t'_1 \in \operatorname{cl}(t'_2)$ and $t'_2 \in \operatorname{cl}(t'_1)$.
- Gaps of Type I. Let $s \in F$ and $\eta \in F^h$ with $F \subseteq h(K_0(s, \eta))$ and M($K_0(s, \eta)$). The pair $(K_0(s), \eta)$ is a *gap of Type I at $s$* if $\operatorname{dist}(\eta, K_0(s)) < \infty = \operatorname{dist}(\eta, K_0(s)^{ac})$ and $\eta$ is transcendental over $L_s$. Then Theorem 9.4.6 does not apply to $(K_0(s), \eta)$. Since $L_s$ is the closure of $h(K_0(s))$ (Lemma 9.8.2, part 4), this is the case that the text after Corollary 9.5.18 calls Type I (Corollary 9.10.10, part 2).
- The class $(\mathrm O)_G$. It is the set of the pairs $(F, x)$ in Setting G with $\tau_x(F) = 1$ such that (C) fails at each $V \in \hat F$ and $F$ has no datum of Theorem 9.4.6. When $x$ is fixed we write $F \in (\mathrm O)_G$.
- (TERM) at a field. For the data of T5-R, (TERM) *holds at* $F$ if the statement (TERM) of Definition 9.24.17, part 2, holds for $F$. Each field of (O) lies in cell 4, so the hypothesis of (TERM) holds there (Proposition 9.24.18, part 1). So on a field of (O), (TERM) says that $N_2$ has a henselian good pair.

We use two more facts.

- (H) Let $L \subseteq \hat F$ be a complete field, and let $K \subseteq L$ be a subfield of $F^h$. Then $h(K) \subseteq L$. Indeed, $L$ is henselian by (R1), so (R6) with $H = \hat F$ gives $h_{\hat F}(K) \subseteq L$. Also $h_{\hat F}(K) = h(K)$, because by (R6) each of the two fields lies in the other. We use (H) with $L = L_u$ for $u \in \hat F$. Then $L_u \subseteq \hat F$, because $\hat F$ is closed in $\mathbb{M}$.
- (A) Step A in Setting G. Let $v \in \hat F$ be transcendental over $K_0$, and put $B = K_0(v)$. Let $y \in \hat F$ be of transcendental type over $B$ with $\lambda = \operatorname{dist}(y, B) < \infty$. Then $\operatorname{dist}(y, B^{ac}) < \infty$, and M($B(y)$) holds.

*Proof of (A).* The field $B$ is immediate over $K_0$, because $\hat F$ is. So $B$ is in Setting RF (Definition 3.46.1), and M($B$) holds by Theorem 3.47.2, part 3. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$ and $L = B$, gives $\nu(y - a) < \lambda$ for each $a \in B^{ac}$. So $\operatorname{dist}(y, B^{ac}) \le \lambda < \infty$. Lemma 3.58.4, part 2, gives a pseudo Cauchy sequence in $B$ of transcendental type with the limit $y$. Theorem 3.58.7, applied to the valued function field $B(y)$ with $E = B$ and $t = y$, gives M($B(y)$). $\square$

This is the proof of Step A (Proposition 9.46.1, part 1). It uses no T5 field.

### Part A. Theorem 9.10.9 in Setting G and the scope of the descent

Section 9.10 proves its results for the data of Target T5. Section 9.51 shows that they hold on the completion of any field that is immediate over $K_0$ inside the field $\tilde\Omega$ of such data. We first move them to Setting G. Then we show which pairs with $\tau = 1$ remain open.

**Theorem 9.66.1 (Theorem 9.10.9 in Setting G).** Assume Setting G.

1. Let $m \ge 2$. Then Proposition 9.51.1, parts 1, 2 and 4, hold with $\hat L$ replaced by $\hat F$. In particular:
   - (a) Lemma 9.10.2 holds for each $V \in \hat F \setminus \operatorname{cl}(\emptyset)$ and each $V^* \in L_V$;
   - (b) if $y \in \hat F$ is transcendental over $K_0$ and $\operatorname{dist}(y, K_0) < \infty$, then $y \notin \operatorname{cl}(\emptyset)$;
   - (c) if $u \in \hat F \setminus \operatorname{cl}(\emptyset)$ and $M$ is a field with $L_u \subseteq M \subseteq \hat F$ and $[M : L_u] < \infty$, then $M = L_{V'}$ for some $V' \in M \setminus \operatorname{cl}(\emptyset)$.
2. Let $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and let $F$ be algebraic over $L_u$, separable or not. Then $m \ge 2$, $\hat F = L_u(F)$, and there is $V \in F \setminus \operatorname{cl}(\emptyset)$ with $\hat F = L_V$. So (C) holds at $V$, M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project from the gap1 research notes, checked by the referee report on them, with the repair R1 of the report: part 1 writes out the transfer to a T5 field. It has the cited input of Theorem 4.1.2, through Proposition 9.51.1.

This statement is not in Lean.

*Proof.* (1) The pair $(F, \nu)$ lies in $\mathcal{P}_m$, because $\Gamma_F \cong \mathbb{Z}^m$. By Theorem 11.31.12, part 1, there is a T5 field $K = k(x, t_1, t_2) \subseteq F$ with $F/K$ finite. So $(x, t_1, t_2)$ are data of Target T5 with this $m$, and we allow $\lambda_2 = \infty$. Let $\tilde\Omega$ be the field of Definition 9.1.5 for these data, and let $\mathbb{M}_K$ be its completion. As in the proof of Corollary 9.60.8, there is an embedding $\iota$ of $F^h$ into $\tilde\Omega$ over $K$ that respects the valuations. The field $L = \iota(F)$ contains $K_0$, and it is immediate over $K_0$, because $F$ is. The map $\iota$ is isometric, so it extends by continuity to an isometric embedding of $\hat F$ into $\mathbb{M}_K$, with the image $\hat L$. With this embedding we view $\hat F$ as a valued subfield of $\mathbb{M}_K$, and $\hat F = \hat L$. Then $\mathbb{M}_K$ is a big field for Setting G, and the embedding fixes $K_0$. For this big field, the fields $\operatorname{cl}(S)$ and $L_u$ of Setting G are the fields of Definition 9.8.1 for the data of $K$, because both are defined from $K_0 = k(x)$ inside $\mathbb{M}_K$. So Proposition 9.51.1, parts 1, 2 and 4, applied to $L$, give (a), (b) and (c) for this big field. Each claim states that an element of $\hat F$ lies in a field $\operatorname{cl}(S)$ or $L_u$ with $S \subseteq \hat F$ and $u \in \hat F$, or it states a bound on a distance $\operatorname{dist}(y, K_0(S)^{ac})$ with $y \in \hat F$. So it does not depend on the big field (Lemma 9.8.2, part 2, which holds in Setting G). There is a second proof. The proof of Proposition 9.51.1 uses only that $\hat L$ is complete of rank one, that it contains $K_0$, that it has the value group $\Gamma$ and the residue field $k$, and that $m \ge 2$ for Theorem 4.1.2. All of this holds for $\hat F$ when $m \ge 2$.

(2) Let $m = 1$. Then $F \subseteq \hat K_0 \subseteq \operatorname{cl}(\emptyset)$ by Proposition 9.60.3, part 3. The field $\operatorname{cl}(\emptyset)$ is complete (R4), so $\hat F \subseteq \operatorname{cl}(\emptyset)$ and $u \in \operatorname{cl}(\emptyset)$. This is a contradiction, so $m \ge 2$.

The field $F$ is finitely generated and algebraic over $L_u$. So $M = L_u(F)$ is finite over $L_u$, and it is complete. It lies in $\hat F$, because $u \in \hat F$, and it contains $F$. So $M = \hat F$. Part 1 (c) gives $V' \in \hat F \setminus \operatorname{cl}(\emptyset)$ with $\hat F = L_{V'}$. Put $\Lambda = \operatorname{dist}(V', K_0^{ac})$. It is finite by (R5). The field $F$ is dense in $\hat F$, so there is $V \in F$ with $\nu(V - V') > \Lambda$. Then $V \in L_{V'}$, and part 1 (a) gives $L_V = L_{V'} = \hat F$ and $V \notin \operatorname{cl}(\emptyset)$. So $F \subseteq L_V$, and (C) holds at $V$. Theorem 3.57.5 with $t_1 = V$ and $s = 2$, and Corollary 3.57.6, give M($F$) and local uniformization. $\square$

Theorem 9.66.1, part 2, contains Proposition 9.60.10 when $u \notin \operatorname{cl}(\emptyset)$. That proposition asks $u \in F^h$ and $F$ separable algebraic over $L_u$. Theorem 9.66.1 allows $u \in \hat F$ and the inseparable case, and it gives (C) at an element of $F$. When $u \in \operatorname{cl}(\emptyset)$, the hypothesis gives $\tau_x(F) = 0$ (proof of Proposition 9.66.2), and Proposition 9.60.3 applies.

**Proposition 9.66.2 (the scope of the descent at $\tau = 1$).** Assume Setting G with $\tau_x(F) = 1$.

1. The following are equivalent:
   - (a) (C) holds at some $V \in \hat F$;
   - (b) $F$ is algebraic over $L_u$ for some $u \in \hat F$ that is transcendental over $K_0$;
   - (c) $F$ is separable algebraic over $L_u$ for some $u \in F^h$ that is transcendental over $K_0$;
   - (d) $F \subseteq L_V$ for some $V \in F$.

   If they hold, then M($F$) holds, and $\nu$ has local uniformization on $F$.
2. If (C) fails at each $V \in \hat F$ and $F$ has a datum of Theorem 9.4.6, then M($F$) holds. So M holds on all pairs of Setting G with $\tau_x(F) = 1$ if and only if it holds on $(\mathrm O)_G$.

Status: a result of this project from the gap1 research notes, checked by the referee report on them. The proof of part 1 is the shorter proof of the report.

This statement is not in Lean.

*Proof.* (1) First an observation. Let $u \in \operatorname{cl}(\emptyset)$, and let $F$ be algebraic over $L_u$. Then $L_u \subseteq \operatorname{cl}(u) = \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 4, and (R4)). The field $\operatorname{cl}(\emptyset)$ is algebraically closed, so $F \subseteq \operatorname{cl}(\emptyset)$, and $\tau_x(F) = 0$. This is a contradiction. So in (a) to (d) the element is never in $\operatorname{cl}(\emptyset)$. Such an element is transcendental over $K_0$, because $K_0^{ac} \subseteq \operatorname{cl}(\emptyset)$.

(a) gives (b) with $u = V$. (b) gives (d) by Theorem 9.66.1, part 2. (d) gives (c) with $u = V$, because $F \subseteq L_V$ and $V \in F \subseteq F^h$. (c) gives (b), because $F^h \subseteq \hat F$. (d) gives (a). The last claim holds because (C) gives M($F$) and local uniformization.

(2) This is Theorem 9.4.6. By part 1 and part 2, M($F$) holds for each pair with $\tau_x(F) = 1$ outside $(\mathrm O)_G$. $\square$

So $(\mathrm O)_G$ is what remains of the descent at $\tau = 1$. For the data of T5-R, Proposition 9.66.7 compares it with the class (O).

### Part B. Good elements in closures and gaps of Type I

The next lemma is the key step of this section. It needs no hypothesis of Target T5, because Lemma 9.6.1 is a statement on one element over one valued field.

**Lemma 9.66.3 (a good element in a closure is dense).** Let $w, y \in \mathbb{M}$, and let $y$ be good over $K_0(w)$. If $y \in \operatorname{cl}(w)$, then $y$ is dense over $K_0(w)$, that is, $y \in L_w$. So for a good element $y$, we have $y \in \operatorname{cl}(w)$ if and only if $y \in L_w$.

Status: a result of this project from the gap1 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $y$ be not dense over $K_0(w)$. Then $y$ is of transcendental type over $K_0(w)$ with $\lambda = \operatorname{dist}(y, K_0(w)) < \infty$. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$ and $L = K_0(w)$, gives $\nu(y - a) < \lambda$ for each $a \in K_0(w)^{ac}$. So $\operatorname{dist}(y, K_0(w)^{ac}) \le \lambda < \infty$, and $y \notin \operatorname{cl}(w)$ by (R5). For the last claim, $L_w \subseteq \operatorname{cl}(w)$ by Lemma 9.8.2, part 4. $\square$

**Lemma 9.66.4 (the orientation of a presentation).** Assume Setting G with $\tau_x(F) = 1$. Let $s', \eta \in F^h$ with $F \subseteq h(K_0(s', \eta))$.

1. $F^h \subseteq \operatorname{cl}(s')$ or $F^h \subseteq \operatorname{cl}(\eta)$.
2. $\operatorname{dist}(\eta, K_0(s')^{ac}) < \infty$ if and only if $F \not\subseteq \operatorname{cl}(s')$. In this case $F^h \subseteq \operatorname{cl}(\eta)$.
3. Let $s' \in F$. Then $(K_0(s'), \eta)$ is a datum of Theorem 9.4.6 if and only if M($K_0(s', \eta)$) holds and $F \not\subseteq \operatorname{cl}(s')$.

Status: a result of this project from the gap1 research notes, checked by the referee report on them. It has the cited input of Theorem 9.8.4, which is known after [Te].

This statement is not in Lean.

*Proof.* (1) Since $\tau_x(F) = 1$, there is $u \in \mathbb{M}$ with $F \subseteq \operatorname{cl}(u)$. By Lemma 9.60.1, $F^h \subseteq \operatorname{cl}(u)$, so $s', \eta \in \operatorname{cl}(u)$. Theorem 9.8.4 gives $s' \in \operatorname{cl}(\eta)$ or $\eta \in \operatorname{cl}(s')$. In the first case $\operatorname{cl}(s', \eta) = \operatorname{cl}(\eta)$, and in the second case $\operatorname{cl}(s', \eta) = \operatorname{cl}(s')$ (R4). The field $h(K_0(s', \eta))$ is algebraic over $K_0(s', \eta)$, so $F$ is algebraic over $K_0(s', \eta)$. So $F \subseteq \operatorname{cl}(s', \eta)$, and $F^h \subseteq \operatorname{cl}(s', \eta)$ by Lemma 9.60.1.

(2) By (R5), the distance is finite if and only if $\eta \notin \operatorname{cl}(s')$. If $\eta \in \operatorname{cl}(s')$, then $\operatorname{cl}(s', \eta) = \operatorname{cl}(s')$, and $F \subseteq \operatorname{cl}(s')$ by the proof of part 1. If $F \subseteq \operatorname{cl}(s')$, then $\eta \in F^h \subseteq \operatorname{cl}(s')$ by Lemma 9.60.1. The last claim follows from part 1.

(3) We have $k \subseteq K_0(s') \subseteq F$, $\eta \in F^h$ and $F \subseteq h(K_0(s')(\eta))$. The two other conditions of a datum are M($K_0(s', \eta)$) and $\operatorname{dist}(\eta, K_0(s')^{ac}) < \infty$. Part 2 gives the claim. $\square$

**Proposition 9.66.5 (a presentation at an element of $F$ is a gap of Type I).** Let $(F, x) \in (\mathrm O)_G$. Let $s \in F$ and $\eta \in F^h$ with $F \subseteq h(K_0(s, \eta))$ and M($K_0(s, \eta)$).

1. $F \subseteq \operatorname{cl}(s)$, and $s \notin \operatorname{cl}(\emptyset)$.
2. $\operatorname{dist}(\eta, K_0(s)) < \infty = \operatorname{dist}(\eta, K_0(s)^{ac})$, and $\eta$ has the algebraic type over $K_0(s)$.
3. $\eta$ is transcendental over $L_s$. So $(K_0(s), \eta)$ is a gap of Type I at $s$.
4. M($F(\eta)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(\eta)$.

More generally, let $B$ be a field with $k \subseteq B \subseteq F$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$ and M($B(\eta)$). Then $F \subseteq \operatorname{cl}(B)$. This is Lemma 9.11.8 in Setting G.

Status: a result of this project from the gap1 research notes, checked by the referee report on them. Part 3 uses Theorem 9.66.1 in the inseparable case, where Proposition 9.60.10 does not suffice.

This statement is not in Lean.

*Proof.* (1) The field $F$ has no datum, so $F \subseteq \operatorname{cl}(s)$ by Lemma 9.66.4, part 3. If $s \in \operatorname{cl}(\emptyset)$, then $\operatorname{cl}(s) = \operatorname{cl}(\emptyset)$ by (R4), and $F \subseteq \operatorname{cl}(\emptyset)$. This contradicts $\tau_x(F) = 1$.

(2) The field $h(K_0(s, \eta))$ contains $F$, so it has transcendence degree $m + 2$ over $k$. So $\eta$ is transcendental over $K_0(s)$. By Lemma 9.60.1, $\eta \in F^h \subseteq \operatorname{cl}(s)$, so $\operatorname{dist}(\eta, K_0(s)^{ac}) = \infty$ by (R5). Let $\operatorname{dist}(\eta, K_0(s)) = \infty$. Then $\eta \in L_s$, so $K_0(s, \eta) \subseteq L_s$, and (H) gives $F \subseteq h(K_0(s, \eta)) \subseteq L_s$. Then (C) holds at $s$, a contradiction. So $\operatorname{dist}(\eta, K_0(s)) < \infty$. The fields $K_0(s)$ and $K_0(s, \eta)$ lie in $\hat F$, so they are immediate over $K_0$, and $K_0(s, \eta)$ is immediate over $K_0(s)$. So $\nu(\eta - K_0(s))$ has no largest element (Lemma 9.2.2, part 1). If $\eta$ had the transcendental type over $K_0(s)$, Lemma 9.6.1, part 1, would give $\operatorname{dist}(\eta, K_0(s)^{ac}) \le \operatorname{dist}(\eta, K_0(s)) < \infty$. So the type is algebraic (Definition 3.58.2).

(3) Let $\eta$ be algebraic over $L_s$. The field $F$ is algebraic over $K_0(s, \eta) \subseteq L_s(\eta)$, so $F$ is algebraic over $L_s$. By part 1, $s \in \hat F \setminus \operatorname{cl}(\emptyset)$. Theorem 9.66.1, part 2, gives (C) at an element of $F$, a contradiction. So $\eta$ is transcendental over $L_s$. With part 2, $(K_0(s), \eta)$ is a gap of Type I at $s$.

(4) The field $F(\eta)$ lies in $h(K_0(s, \eta))$. It is finitely generated and algebraic over $K_0(s, \eta)$, so it is finite over $K_0(s, \eta)$. Lemma 3.45.8 gives M($F(\eta)$). The extension $F(\eta)/F$ is finite and lies in $F^h$. So the last claim is the definition of a positive answer to Question 3.59.15 for $F \subseteq F(\eta)$.

The general form. Let $F \not\subseteq \operatorname{cl}(B)$. The field $\operatorname{cl}(B)$ is algebraically closed, and $F$ is algebraic over $B(\eta)$, so $\eta \notin \operatorname{cl}(B)$. By (R5), $\operatorname{dist}(\eta, K_0(B)^{ac}) < \infty$. Since $B^{ac} \subseteq K_0(B)^{ac}$, also $\operatorname{dist}(\eta, B^{ac}) < \infty$. So $(B, \eta)$ is a datum of Theorem 9.4.6, a contradiction. $\square$

### Part C. Henselian dense subfields and four kinds

Section 9.62 shows that (O) is closed under henselian dense subfields of the form $K_0(u, v)$ (Proposition 9.62.5). The same proof works in Setting G. This links $(\mathrm O)_G$ with the class (O) of the data of T5-R.

**Theorem 9.66.6 (henselian dense subfields).** Let $(F, x) \in (\mathrm O)_G$. Let $a, b \in F$, put $K = K_0(a, b)$, and let $F \subseteq K^h$.

1. $(x, a, b)$ are data of T5-R for $K$, with $\lambda_1(K) < \infty$, with $b$ of algebraic type over $K_0(a)$, and with $\tau(K) = 1$. The field $K$ lies in (O). After a swap of $a$ and $b$ if needed, it lies in (O1).
2. If M($K$) holds, then M($F$) holds, $F \subseteq \operatorname{cl}(a) \cap \operatorname{cl}(b)$, and $K$ lies in (O1-bi).
3. If (N1) and (N2) hold, then M($F$) holds. If the data $(x, a, b)$ are bi-closed, then (N2) alone gives M($F$).

Status: a result of this project from the gap1 research notes, checked by the referee report on them, with the repair R5 of the report: it is the form of Proposition 9.62.5 in Setting G, and the failure of (C) for $K$ is proved as in that proposition.

Lean: the theorem is in Lean in part, for a pair of $(\mathrm O)_G$ (`Singularity.T5KindsTwoToFour.IsClassOG`) with closures in an algebraically closed field $\Omega$, and with $\tau$ as in Definition 9.8.1. Of part 1, `Singularity.T5TauAlgebraic.isClassO_and_isTauOneIn_fieldIn` proves that $K$ lies in (O) and that $\tau(K) = 1$, for $K = K_0(a, b) \subseteq F$ as the field of the henselian presentation $(a, b)$ (`Singularity.T5KindOneM.isHenselianPresentation_of_le`) (tamnd/singularity-lean#1189). The transfer of the data is `Singularity.T5TauAlgebraic.isDescentDatum_of_le`. The swap into (O1) is not in Lean. Of part 2, only the claim that M($K$) gives M($F$) is in Lean: `Singularity.T5KindOneM.hasPropertyM_of_hasPresentationM_of_le`, by Lemma 3.45.8 (tamnd/singularity-lean#1187). Part 3 is `Singularity.T5KindOneM.hasPropertyM_of_isKindOne`, from the two named statements (N1), in the form of Definition 9.8.1 (`Singularity.T5TauAlgebraic.ClassONOneCl`), and (N2) (`Singularity.T5ClassO.ClassONTwo`) (tamnd/singularity-lean#1187 and #1189). Both are open. The bi-closed case is `Singularity.T5KindOneM.hasPropertyM_of_isBiClosedPresentation`, from (N2) alone. The proof does not use Theorem 9.8.4 (`Singularity.T5HenselDescent.TwoAgainstOne`): it gets $\tau = 1$ from Lemma 9.60.1 (`Singularity.T5TauAlgebraic.isTauOneIn_fieldIn`).

*Proof.* (1) We have $K \subseteq F \subseteq K^h \subseteq F^h$, so $K^h = F^h$ by (R6). The field $K$ is dense in $K^h$ (R2), so $\hat K = \hat F$. The field $F$ is algebraic over $K$, so $\operatorname{trdeg}_kK = m + 2$. So $a$ is transcendental over $K_0$, and $b$ is transcendental over $K_0(a)$. The fields $K_0(a)$ and $K$ lie in $F$, which is immediate over $K_0$, so $K$ is immediate over $K_0(a)$. As in the proof of Proposition 9.62.5, part 2, $(x, a, b)$ are data of Target T5 for $K$. We need two transfers.

- The transfer of (C). Let (C) hold for $K$ at $V$. Then $V \in \hat K = \hat F$ and $K \subseteq L_V$. The field $L_V$ is closed in $\mathbb{M}$, so it contains $\hat K \supseteq F$. So (C) holds for $F$ at $V$.
- The transfer of data. Let $(B, \eta)$ be a datum of Theorem 9.4.6 for $K$. Then $k \subseteq B \subseteq K \subseteq F$ and $\eta \in K^h = F^h$. The field $h(B(\eta))$ contains $K$, so it contains $K^h \supseteq F$ (R6). The conditions M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$ do not depend on the field. So $(B, \eta)$ is a datum for $F$.

Both conclusions contradict $F \in (\mathrm O)_G$. So (C) fails for $K$, and $K$ has no datum. Apply Step A (Proposition 9.46.1, part 1) to the data of $K$ with $w = a$ and $y = b$. If $b$ were dense over $K_0(a)$, Step A would give (C) at $a$ for $K$. So $\lambda_2(K) < \infty$, and the data are data of T5-R. If $b$ were of transcendental type over $K_0(a)$, Step A would give (C) at $a$, or the datum $(K_0(a), b)$ for $K$. So the type is algebraic. Proposition 9.46.9 gives $\lambda_1(K) < \infty$. By Proposition 9.20.5, part 4, $K$ lies in cell 3 or in cell 4. Let it lie in cell 3, with a good pair $(u', v')$ in $K$ and $K = k(x, u', v')$. As in the proof of Corollary 9.46.2, part 2, $(u', v')$ is an exchange pair of case (a) for $K$, and Proposition 9.46.1, part 2, gives (C) or a datum for $K$. This is excluded. So $K$ lies in cell 4, and $K$ lies in (O) by Definition 9.10.15. The field $F$ is algebraic over $K$, so $\tau(K) = \tau_x(F) = 1$ by Lemma 9.60.1. Theorem 9.11.10, part 5, gives the swap.

(2) The field $F \subseteq K^h$ is finite over $K$, so Lemma 3.45.8 gives M($F$). Corollary 9.46.3, for $K$ and the pair $(a, b)$, gives $K \subseteq \operatorname{cl}(a) \cap \operatorname{cl}(b)$. So the data $(x, a, b)$ are bi-closed, and $K$ lies in (O1-bi) by part 1. The fields $\operatorname{cl}(a)$ and $\operatorname{cl}(b)$ are algebraically closed, and $F$ is algebraic over $K$, so $F \subseteq \operatorname{cl}(a) \cap \operatorname{cl}(b)$.

(3) By part 1, $K$ lies in (O) with $\tau(K) = 1$. By (N1) its data are bi-closed, so $K$ lies in (O1-bi). By (N2), M($K$) holds, and part 2 gives M($F$). If the data are bi-closed, (N1) is not needed. $\square$

The kinds. We sort the pairs of $(\mathrm O)_G$ into four kinds. Each pair has the first kind in this list that fits it.

- (K1) There are $a, b \in F$ with $F \subseteq h(K_0(a, b))$.
- (K2) The pair is not of kind (K1), and $F^h$ has a henselian presentation with M that is not bi-closed.
- (K3) The pair is not of kind (K1) or (K2), and $F^h$ has a bi-closed henselian presentation with M.
- (K4) The pair is not of kind (K1), and $F^h$ has no henselian presentation with M.

Configuration (R\*). A pair $(u, v)$ is in *configuration (R\*)* if $u \in F$, $v \in F^h \setminus F$, $F \subseteq h(K_0(u, v))$, M($K_0(u, v)$) and $\operatorname{dist}(u, K_0(v)^{ac}) < \infty$. Then $(K_0(v), u)$ satisfies all the hypotheses of Theorem 9.4.6 except $K_0(v) \subseteq F$. The base does not lie in $F$, so Theorem 9.4.6 does not apply.

**Proposition 9.66.7 (the class (O) at $\tau = 1$ and the kinds).**

1. Let the data be data of T5-R, and let $F$ lie in (O) with $\tau(F) = 1$. Then $(F, x) \in (\mathrm O)_G$, and it has kind (K1), with $a = t_1$, $b = t_2$ and $K = F$.
2. M holds on each field of (O) with $\tau(F) = 1$ if and only if (N1) and (N2) hold.
3. If M($F$) holds for each pair $(F, x) \in (\mathrm O)_G$, then (N1) and (N2) hold. Conversely, (N1) and (N2) give M($F$) for each pair of $(\mathrm O)_G$ of kind (K1).
4. Each pair of $(\mathrm O)_G$ has exactly one of the kinds (K1) to (K4).
   - On kind (K2), let $t'$ be a henselian presentation with M that is not bi-closed, numbered so that $t'_1 \notin \operatorname{cl}(t'_2)$. Let $s \in F$ be the element of Proposition 9.60.13, part 1. Then $(K_0(s), t'_2)$ is a gap of Type I at $s$, $t'_2 \notin F$, and $(s, t'_2)$ is in configuration (R\*).
   - On kind (K3), no bi-closed henselian presentation is a henselian good pair. In fact on kind (K3), $F^h$ has no henselian good pair at all (Theorem 9.74.8, part 1).

Status: a result of this project from the gap1 research notes, checked by the referee report on them.

Lean: part 1, without the claim on the kind, is `Singularity.T5TauAlgebraic.isClassOG_of_isClassO_of_isTauOneIn`, with $\tau$ as in Definition 9.8.1 (tamnd/singularity-lean#1189). Of part 3, the first claim is `Singularity.T5TauAlgebraic.classONOneCl_of_propertyMClassOG` for (N1) in the form `Singularity.T5TauAlgebraic.ClassONOneCl`, if GAP$_m$ holds for each $m$, and the second claim is `Singularity.T5KindOneM.hasPropertyM_of_isKindOne` (see the Lean line of Theorem 9.66.6). Parts 2 and 4 are not in Lean.

*Proof.* (1) Cell 4 needs $m \ge 2$, so the data are in Setting G (Section 9.60), and $\tau_x(F) = \tau(F) = 1$. In Setting G, (C) at $V$ is the condition (C) of Section 9.46. By Definition 9.10.15, (C) fails at each $V$, and $F$ has no datum. So $(F, x) \in (\mathrm O)_G$. Kind (K1) holds, because $F = K_0(t_1, t_2) \subseteq h(F)$.

(2) Let (N1) and (N2) hold, and let $F$ lie in (O) with $\tau(F) = 1$. By (N1) the data are bi-closed, so $F$ lies in (O1-bi), and (N2) gives M($F$). Conversely, let M hold on each field of (O) with $\tau(F) = 1$. Then (N2) holds. If the data of such a field were not bi-closed, Corollary 9.46.4, part 2, would show that M($F$) fails. So (N1) holds.

(3) The first claim follows from parts 1 and 2. The second claim is Theorem 9.66.6, part 3.

(4) The kinds are exclusive by their order, and (K4) collects the pairs that fit no earlier kind. Let the pair have kind (K2). By Lemma 9.66.4, part 1, and Lemma 9.60.1, $t'_1 \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(t'_1)$, and not both. So we can number $t'$ so that $t'_1 \notin \operatorname{cl}(t'_2)$. Proposition 9.60.13, part 1, gives $s \in F$ with $h(K_0(s, t'_2)) = F^h$, M($K_0(s, t'_2)$) and $s \notin \operatorname{cl}(t'_2)$. Proposition 9.66.5 with $\eta = t'_2$ gives the gap of Type I. If $t'_2 \in F$, then $s, t'_2 \in F$ and $F \subseteq h(K_0(s, t'_2))$, so the pair has kind (K1). So $t'_2 \notin F$. Since $s \notin \operatorname{cl}(t'_2)$, (R5) gives $\operatorname{dist}(s, K_0(t'_2)^{ac}) < \infty$. So $(s, t'_2)$ is in configuration (R\*). Let now $t'$ be a bi-closed henselian good pair. Then $t'_2 \in \operatorname{cl}(t'_1)$, so $t'_2 \in L_{t'_1}$ by Lemma 9.66.3, and (H) gives $F \subseteq h(K_0(t'_1, t'_2)) \subseteq L_{t'_1}$. Then (C) holds at $t'_1$, which is excluded on $(\mathrm O)_G$. $\square$

So on kind (K1) the problem is the class (O) of the data of T5-R with $\tau = 1$. On kind (K2) it is configuration (R\*). On kind (K3) it is a bi-closed presentation that is not good, and so a failure of (TERM) on $\tau = 1$ (Theorem 9.74.8). On kind (K4) the problem is a failure of (HR-R) on $\tau = 1$ or a failure of (N1) or (N2) (Theorem 9.74.10).

### Part D. Pairs that fail condition 4

In this part we study pairs $(u, v)$ with $u \in F$ and $v \in F^h$ that satisfy conditions 1 to 3 of Definition 9.4.19 and fail condition 4. Corollary 9.66.9 shows that such pairs arise from henselian good pairs.

**Theorem 9.66.8 (pairs that fail condition 4).** Assume Setting G. Let $u \in F$ and $v \in F^h$ satisfy conditions 1 to 3 of Definition 9.4.19, and let condition 4 fail. Then $h(K_0(u, v)) = F^h$, $v \in \operatorname{cl}(u)$, $F^h \subseteq \operatorname{cl}(u)$ and $\tau_x(F) \le 1$.

1. In case (a) of condition 3, $v$ is dense over $K_0(u)$, (C) holds at $u$, and M($F$) holds.
2. In case (b), put $y = u - v$. Exactly one of the following holds.
   - (b1) $y$ is dense over $K_0(v)$. Then (C) holds at $v$.
   - (b2) $y$ is not dense over $K_0(v)$, and $v \in L_u$. Then (C) holds at $u$.
   - (b3) $y$ is not dense over $K_0(v)$, and $v$ is algebraic over $L_u$ and not in $L_u$. Then (C) holds at an element of $F$.
   - (R) $y$ is not dense over $K_0(v)$, and $v$ is transcendental over $L_u$.

   In the cases (b1), (b2) and (b3), M($F$) holds.
3. In case (R) we have $u \notin \operatorname{cl}(v)$, $u \notin \operatorname{cl}(\emptyset)$, $F \not\subseteq \operatorname{cl}(v)$ and $\tau_x(F) = 1$. The element $v$ has the algebraic type over $K_0(u)$, with $\operatorname{dist}(v, K_0(u)) < \infty = \operatorname{dist}(v, K_0(u)^{ac})$, and M($K_0(u, v)$) holds. So $(K_0(u), v)$ is a gap of Type I at $u$, and $(u, v)$ is in configuration (R\*). M($F(v)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(v)$.

Status: a result of this project from the gap1 research notes, checked by the referee report on them, with the repair R2 of the report: M($K_0(u, v)$) in case (R) comes from Step A in Setting G.

This statement is not in Lean.

A pair $(u, v)$ is in *configuration (R)* if it satisfies the hypotheses of Theorem 9.66.8 in case (b) of condition 3, and case (R) holds.

*Proof.* Condition 4 fails, so $v \notin F$ and $\operatorname{dist}(v, K_0(u)^{ac}) = \infty$. So $v \in \operatorname{cl}(u)$ by (R5). The field $h(K_0(u, v))$ lies in $F^h$, it is henselian, and it contains $F$ by condition 2. So it contains $F^h$ by (R6), and $h(K_0(u, v)) = F^h$. Then $K_0(u, v) \subseteq \operatorname{cl}(u)$ by (R4), and $F^h$ is algebraic over $K_0(u, v)$, so $F^h \subseteq \operatorname{cl}(u)$ by Lemma 9.60.1. So $\tau_x(F) \le 1$. The field $F^h$ has transcendence degree $m + 2$ over $k$, so $u$ and $v$ are algebraically independent over $K_0$. The fields $L_u$ and $L_v$ lie in $\hat F$.

(1) The element $v$ is good over $K_0(u)$ and lies in $\operatorname{cl}(u)$. Lemma 9.66.3 gives $v \in L_u$. So $K_0(u, v) \subseteq L_u$, and (H) gives $F^h \subseteq L_u$. So (C) holds at $u$.

(2) Here $y$ is transcendental and good over $K_0(v)$. In case (b1), $y \in L_v$, so $u = y + v \in L_v$, and (H) gives $F^h \subseteq L_v$. So (C) holds at $v \in \hat F$. Now let $y$ be not dense over $K_0(v)$. Then $y \notin L_v$, and Lemma 9.66.3 gives $y \notin \operatorname{cl}(v)$. Since $v \in \operatorname{cl}(v)$ and $\operatorname{cl}(v)$ is a field, $u \notin \operatorname{cl}(v)$. So $u \notin \operatorname{cl}(\emptyset)$. In case (b2), $K_0(u, v) \subseteq L_u$, and (H) gives $F^h \subseteq L_u$. In case (b3), $F$ is algebraic over $K_0(u, v) \subseteq L_u(v)$, and $v$ is algebraic over $L_u$, so $F$ is algebraic over $L_u$. Theorem 9.66.1, part 2, with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, gives (C) at an element of $F$. The four cases are exclusive, and they cover all cases. In each of the cases (b1), (b2) and (b3), (C) gives M($F$).

(3) We showed $u \notin \operatorname{cl}(v)$ and $u \notin \operatorname{cl}(\emptyset)$. Since $u \in F$, $F \not\subseteq \operatorname{cl}(v)$ and $F \not\subseteq \operatorname{cl}(\emptyset)$, so $\tau_x(F) = 1$. Since $v \notin L_u$, $\operatorname{dist}(v, K_0(u)) < \infty$. Also $\operatorname{dist}(v, K_0(u)^{ac}) = \infty$. The field $K_0(u, v) \subseteq \hat F$ is immediate over $K_0(u)$, so $\nu(v - K_0(u))$ has no largest element (Lemma 9.2.2, part 1). By Lemma 9.6.1, part 1, the type of $v$ over $K_0(u)$ is not transcendental, so it is algebraic. Now apply (A) with the element $v$, which is transcendental over $K_0$, and with $y$. The element $y$ is of transcendental type over $K_0(v)$ with finite distance. So $\operatorname{dist}(y, K_0(v)^{ac}) < \infty$, and M($K_0(v, y)$) holds. Here $K_0(v, y) = K_0(u, v)$. Since $u = y + v$, also $\operatorname{dist}(u, K_0(v)^{ac}) < \infty$. So $(u, v)$ is in configuration (R\*), and $(K_0(u), v)$ is a gap of Type I at $u$. The last claim follows as in the proof of Proposition 9.66.5, part 4. $\square$

**Corollary 9.66.9 (henselian good pairs at $\tau = 1$).** Assume Setting G with $\tau_x(F) = 1$, and let $(t'_1, t'_2)$ be a henselian good pair of $F^h$.

1. If $t'_2 \in \operatorname{cl}(t'_1)$, then $t'_2 \in L_{t'_1}$, (C) holds at $t'_1$, and M($F$) holds. This applies when the pair is bi-closed.
2. Let $t'_2 \notin \operatorname{cl}(t'_1)$. Then $t'_1 \in \operatorname{cl}(t'_2)$, $F^h \subseteq \operatorname{cl}(t'_2)$ and $F \not\subseteq \operatorname{cl}(t'_1)$. The element $t'_2$ has the transcendental type over $K_0(t'_1)$, $\Lambda = \operatorname{dist}(t'_2, K_0(t'_1)^{ac}) < \infty$, and M($K_0(t'_1, t'_2)$) holds.
   - (2a) If $t'_1 \in F$, then $(K_0(t'_1), t'_2)$ is a datum of Theorem 9.4.6, and M($F$) holds.
   - (2b) Let $t'_1 \notin F$, and let $s \in F$ with $\nu(s - t'_2) > \Lambda$. Then $h(K_0(t'_1, s)) = F^h$, $s$ is good over $K_0(t'_1)$, and M($K_0(t'_1, s)$) holds. The pair $(s, t'_1)$ satisfies conditions 1 to 3 of Definition 9.4.19 in case (b), and it fails condition 4. Case (b1) of Theorem 9.66.8 does not occur for it. So (C) holds at an element of $F$ and M($F$) holds, or $(s, t'_1)$ is in configuration (R).

Status: a result of this project from the gap1 research notes, checked by the referee report on them, with the repair R2 of the report: M($K_0(t'_1, t'_2)$) comes from Step A in Setting G. Part 1 corrects the reason given in the first version of Remark 9.60.14. On $(\mathrm O)_G$ part 2 has no instance: no pair of $(\mathrm O)_G$ has a henselian good pair (Corollary 9.94.11, part 4).

This statement is not in Lean.

*Proof.* (1) Lemma 9.66.3 with $w = t'_1$ and $y = t'_2$ gives $t'_2 \in L_{t'_1}$. The field $L_{t'_1} \subseteq \hat F$ is complete, and it contains $K_0(t'_1, t'_2)$. So (H) gives $F \subseteq F^h \subseteq L_{t'_1}$, and (C) holds at $t'_1$. A bi-closed pair has $t'_2 \in \operatorname{cl}(t'_1)$.

(2) Lemma 9.66.4, part 1, with $s' = t'_1$ and $\eta = t'_2$, gives $F^h \subseteq \operatorname{cl}(t'_1)$ or $F^h \subseteq \operatorname{cl}(t'_2)$. The first case would give $t'_2 \in \operatorname{cl}(t'_1)$. So $F^h \subseteq \operatorname{cl}(t'_2)$, and $t'_1 \in \operatorname{cl}(t'_2)$. If $F \subseteq \operatorname{cl}(t'_1)$, then $F^h \subseteq \operatorname{cl}(t'_1)$ by Lemma 9.60.1, and $t'_2 \in \operatorname{cl}(t'_1)$. So $F \not\subseteq \operatorname{cl}(t'_1)$. The element $t'_2$ is not dense over $K_0(t'_1)$, because $L_{t'_1} \subseteq \operatorname{cl}(t'_1)$. So it is of transcendental type with finite distance. The element $t'_1$ is transcendental over $K_0$, because $t'_1, t'_2$ are algebraically independent over $K_0$. Now (A) with $v = t'_1$ and $y = t'_2$ gives $\Lambda < \infty$ and M($K_0(t'_1, t'_2)$).

(2a) We have $k \subseteq K_0(t'_1) \subseteq F$, $t'_2 \in F^h$, $F \subseteq F^h = h(K_0(t'_1)(t'_2))$, M($K_0(t'_1, t'_2)$) and $\Lambda < \infty$. So $(K_0(t'_1), t'_2)$ is a datum, and Theorem 9.4.6 gives M($F$).

(2b) Put $B = K_0(t'_1)$. The field $F$ is dense in $F^h$ (R2), so $s$ exists. Lemma 9.4.4 with $H = F^h$, the base $B \subseteq H$, $\eta = t'_2$, $L = h(B(t'_2)) = F^h$ and $\eta' = s$ gives $h(B(s)) = F^h$. Lemma 9.4.3 shows that $s$ is transcendental over $B$, and that the $B$-isomorphism $\varphi \colon B(t'_2) \to B(s)$ with $\varphi(t'_2) = s$ keeps $\nu$. So $\nu(s - c) = \nu(t'_2 - c)$ and $\nu(f(s)) = \nu(f(t'_2))$ for each $c \in B$ and each $f \in B[X]$. So $\operatorname{dist}(s, B) = \operatorname{dist}(t'_2, B)$, and $s$ has the transcendental type over $B$, as $t'_2$ has (Definition 3.58.2). So $s$ is good over $B$ (Exercise 1). Lemma 9.4.5 gives M($B(s)$).

We check the conditions of Definition 9.4.19 for $(u, v) = (s, t'_1)$. Condition 1: $s$ is transcendental over $B$ and $t'_1$ is transcendental over $K_0$, so $s$ and $t'_1$ are algebraically independent over $K_0$. Condition 2: $F \subseteq F^h = h(K_0(s, t'_1))$. Condition 3 in case (b): $s - t'_1$ is transcendental over $B$, and it is good over $B$, because a translation by an element of $B$ keeps goodness (Exercise 2). Condition 4 fails. Indeed $t'_1 \notin F$. Also $s \in F \subseteq \operatorname{cl}(t'_2)$ and $t'_1 \in \operatorname{cl}(t'_2)$, so Theorem 9.8.4 gives $s \in \operatorname{cl}(t'_1)$ or $t'_1 \in \operatorname{cl}(s)$. If $s \in \operatorname{cl}(t'_1)$, then $K_0(t'_1, s) \subseteq \operatorname{cl}(t'_1)$, and $F^h \subseteq \operatorname{cl}(t'_1)$ by Lemma 9.60.1. This contradicts $F \not\subseteq \operatorname{cl}(t'_1)$. So $t'_1 \in \operatorname{cl}(s)$, and $\operatorname{dist}(t'_1, K_0(s)^{ac}) = \infty$ by (R5). So Theorem 9.66.8 applies to $(s, t'_1)$ in case (b). In case (b1), $s - t'_1$ would be dense over $B$, so $s \in L_{t'_1} \subseteq \operatorname{cl}(t'_1)$, which is excluded. The cases (b2) and (b3) give (C) at an element of $F$. The remaining case is (R). $\square$

**Corollary 9.66.10 (Proposition 9.24.20 at $\tau = 1$).** Let the data be data of T5-R with $\tau(F) = 1$, and let $(t'_1, t'_2)$ be a henselian good pair for $N_2$ with $t'_1 \in F$. Then (C) holds at $t'_1$, or $(k(x, t'_1), t'_2)$ is a datum of Theorem 9.4.6 and $(t'_1, t'_2)$ is an exchange pair of case (a). In both cases $F$ does not lie in (O), and M($F$) holds.

Status: a result of this project from the gap1 research notes, checked by the referee report on them, in the sharpened form of the report.

This statement is not in Lean.

*Proof.* The data are in Setting G, and $(t'_1, t'_2)$ is a henselian good pair of $F^h$. If $t'_2 \in \operatorname{cl}(t'_1)$, Corollary 9.66.9, part 1, gives (C) at $t'_1$. Otherwise part (2a) of that corollary gives the datum, with $\operatorname{dist}(t'_2, k(x, t'_1)^{ac}) < \infty$. So condition 4 of Definition 9.4.19 holds. Conditions 1, 2 and 3 in case (a) hold by Definition 9.24.17, part 1, and Lemma 9.24.15, as in the proof of Proposition 9.24.20. So the pair is an exchange pair of case (a). By Definition 9.10.15, a field of (O) has neither (C) nor a datum. M($F$) follows from (C) or from Theorem 9.4.6. $\square$

The proof of Proposition 9.24.20 uses $\tau = 2$ only for condition 4. At $\tau = 1$ condition 4 can fail, but then (C) holds.

**Corollary 9.66.11 (only configuration (R) on $(\mathrm O)_G$).** Let $(F, x) \in (\mathrm O)_G$.

1. No henselian good pair of $F^h$ has $t'_1 \in F$.
2. Let $(t'_1, t'_2)$ be a henselian good pair of $F^h$. Then $t'_2 \notin \operatorname{cl}(t'_1)$, $t'_1 \in \operatorname{cl}(t'_2) \setminus \operatorname{cl}(\emptyset)$, $F^h \subseteq \operatorname{cl}(t'_2)$, $F \not\subseteq \operatorname{cl}(t'_1)$ and $t'_1 \notin F$, and M($K_0(t'_1, t'_2)$) holds. For each $s \in F$ with $\nu(s - t'_2) > \operatorname{dist}(t'_2, K_0(t'_1)^{ac})$, the pair $(s, t'_1)$ is in configuration (R).
3. Let the data be data of T5-R, and let $F$ lie in (O). Then no henselian good pair for $N_2$ has $t'_1 \in F$. If $\tau(F) = 2$, then $N_2$ has no henselian good pair (Corollary 9.60.7, part 3).

Status: a result of this project from the gap1 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (2) Corollary 9.66.9, part 1, would give (C). So $t'_2 \notin \operatorname{cl}(t'_1)$, and part 2 of that corollary gives the inclusions and M($K_0(t'_1, t'_2)$). Part (2a) would give a datum, so $t'_1 \notin F$. In part (2b), each outcome other than (R) gives (C). So $(s, t'_1)$ is in configuration (R). It remains to show $t'_1 \notin \operatorname{cl}(\emptyset)$. Since $\tau_x(F) = 1$, $m \ge 2$ by Proposition 9.60.3, part 3. The element $t'_1 \in \hat F$ is transcendental over $K_0$. Let $t'_1 \in \operatorname{cl}(\emptyset)$. Then Theorem 9.66.1, part 1 (b), gives $\operatorname{dist}(t'_1, K_0) = \infty$, so $t'_1 \in \hat K_0 \subseteq L_{t'_2}$. Then $K_0(t'_1, t'_2) \subseteq L_{t'_2}$, and (H) gives $F^h \subseteq L_{t'_2}$. So (C) holds at $t'_2$, a contradiction.

(1) This follows from part 2.

(3) By Theorem 9.10.16, part 3, $\tau(F) \in \{1, 2\}$. If $\tau(F) = 1$, Proposition 9.66.7, part 1, and part 1 give the claim. If $\tau(F) = 2$, Corollary 9.60.7, part 3, gives it. $\square$

Compare the two values of $\tau$. By Corollary 9.60.7, part 3, no field of (O2) has a henselian good pair. At $\tau = 1$, Corollary 9.66.11 does not exclude henselian good pairs. It fixes their shape: the first coordinate lies outside $F$, and the pair that Lemma 9.4.4 produces is in configuration (R). This is the obstruction that Remark 9.60.14 describes.

### Part E. Configuration (R) and the present tools

**Proposition 9.66.12 (configuration (R) and the present tools).** Let $(F, x) \in (\mathrm O)_G$, and let $(u, v)$ be a pair in configuration (R). By Theorem 9.66.8, $u \in F$, $v \in F^h \setminus F$, $F^h = h(K_0(u, v))$, M($K_0(u, v)$), $v \in \operatorname{cl}(u)$, $v$ is transcendental over $L_u$, $u \notin \operatorname{cl}(v)$ and $F \not\subseteq \operatorname{cl}(v)$.

1. Lemma 9.4.4 with the base $K_0(u)$ cannot move $v$, because $\operatorname{dist}(v, K_0(u)^{ac}) = \infty$.
2. Let $u' \in F$ with $\nu(u' - u) > \operatorname{dist}(u, K_0(v)^{ac})$. Then $(u', v)$ is in configuration (R).
3. Let $s' \in F$ and $\eta \in F^h$ with $F \subseteq h(K_0(s', \eta))$ and M($K_0(s', \eta)$). Then $(K_0(s'), \eta)$ is not a datum of Theorem 9.4.6. It is a gap of Type I at $s'$.
4. If there is $w \in F$ with $F \subseteq h(K_0(u, w))$, then $(F, x)$ has kind (K1), and Theorem 9.66.6 applies to $K = K_0(u, w)$. We do not know whether such an element $w$ exists.
5. So each step that ends in (C) or in a datum of Theorem 9.4.6 is excluded. The descent from configuration (R) needs a new step, for example a positive answer to Question 3.59.15 for $F \subseteq F(v)$.
6. Let $x' \in F^m$ have values that form a basis of $\Gamma_F$, and let the closure of $k(x')$ in $\mathbb{M}$ be $\hat K_0$. Then the fields $\operatorname{cl}(S)$ and $L_u$ for $x'$ are the same as for $x$, and $(F, x') \in (\mathrm O)_G$.

Status: a result of this project from the gap1 research notes, checked by the referee report on them. Part 2 adds the checks through Lemmas 9.4.3, 9.4.4 and 9.4.5 that the report asks for.

This statement is not in Lean.

*Proof.* (1) Lemma 9.4.4 asks $\operatorname{dist}(\eta, B^{ac}) < \infty$ for the base $B$ and the moved element $\eta$. Here $v \in \operatorname{cl}(u)$, so the distance is infinite by (R5). Remark 3.52.7 shows that a bound of this kind cannot be dropped.

(2) Put $\Lambda' = \operatorname{dist}(u, K_0(v)^{ac})$. It is finite by (R5), because $u \notin \operatorname{cl}(v)$. Lemma 9.4.4 with $H = F^h$, the base $K_0(v)$, $\eta = u$ and $\eta' = u'$ gives $h(K_0(u', v)) = F^h$. Lemma 9.4.3 gives a valued $K_0(v)$-isomorphism $\varphi \colon K_0(v)(u) \to K_0(v)(u')$ with $\varphi(u) = u'$, and Lemma 9.4.5 gives M($K_0(u', v)$). The map $\varphi$ sends $u - v$ to $u' - v$. So $u' - v$ is transcendental over $K_0(v)$, it is good and not dense over $K_0(v)$, and it has the same distance (Exercise 1). Condition 1 holds, because $u'$ and $v$ are algebraically independent over $K_0$, and condition 2 holds, because $F \subseteq F^h$. Next, $u' \notin \operatorname{cl}(v)$. Indeed, $K_0(v)^{ac}$ is dense in $\operatorname{cl}(v)$, so $\operatorname{dist}(u, \operatorname{cl}(v)) = \Lambda'$, and Lemma 9.8.3, part 1, with $M = \operatorname{cl}(v)$, $s = u$ and $a = u'$ gives $u' \notin \operatorname{cl}(v)$. Lemma 9.66.4, part 1, gives $F^h \subseteq \operatorname{cl}(u')$, so $v \in \operatorname{cl}(u')$. Since $v \notin F$, condition 4 fails. So Theorem 9.66.8 applies to $(u', v)$ in case (b). Case (b1) does not occur, because $u' - v$ is not dense over $K_0(v)$. The cases (b2) and (b3) give (C), which is excluded. So case (R) holds.

(3) This is Proposition 9.66.5.

(4) This is the definition of kind (K1) and Theorem 9.66.6.

(5) This follows from parts 1 to 4 and Proposition 9.66.2.

(6) The field $\operatorname{cl}_{x'}(S)$, defined with $k(x')$ in place of $K_0$, is complete and contains $k(x')$, so it contains $\hat K_0 \supseteq K_0$. It is algebraically closed and contains $S$, so it contains the closure $\operatorname{cl}(S)$ of $K_0(S)^{ac}$. Each element of $x'$ lies in $\hat K_0$, so the same argument with $x$ and $x'$ exchanged gives the other inclusion. The same argument works for $L_u$. The invariant $\tau$, condition (C) and the class $(\mathrm O)_G$ are defined through these fields and through data of Theorem 9.4.6, which do not use $x$. So $(F, x') \in (\mathrm O)_G$. $\square$

### Part F. The exchange property

The closure operator $u \mapsto \operatorname{cl}(u)$ has the *exchange property* at a pair $(y, w)$ of elements of $\mathbb{M}$ if $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$ implies $w \in \operatorname{cl}(y)$. For the algebraic closure in place of $\operatorname{cl}$, this is the exchange property of algebraic dependence. Remark 9.55.4 shows that (N1) is the exchange property at the pair $(t_1, t_2)$ on the fields of (O) with $\tau = 1$.

The property (EX-O). (EX-O) is the statement: for each datum of T5-R whose field $F$ lies in (O) and has $\tau(F) = 1$, and for all $y, w \in F^h$ with $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$, we have $w \in \operatorname{cl}(y)$. We do not state the exchange property for all data of T5-R with $\tau = 1$. That form is false (Theorem 9.71.8).

**Proposition 9.66.13 (a henselian good pair on (O) breaks the exchange property).** Let the data be data of T5-R, and let $F$ lie in (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$. Let $(t'_1, t'_2)$ be a henselian good pair for $N_2$.

1. $t'_1 \in \operatorname{cl}(t'_2) \setminus \operatorname{cl}(\emptyset)$ and $t'_2 \notin \operatorname{cl}(t'_1)$. So the exchange property fails at $(t'_1, t'_2)$.
2. $t'_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$ and $t_2 \notin \operatorname{cl}(t'_1)$. So the exchange property also fails at $(t'_1, t_2)$.
3. $\operatorname{cl}(t'_1) \subsetneq \operatorname{cl}(t'_2) = \operatorname{cl}(t_2)$. There is an isometric field isomorphism of $\operatorname{cl}(t'_1)$ onto $\operatorname{cl}(t_2)$ that is the identity on $\operatorname{cl}(\emptyset)$. Its inverse $\varphi$ is an isometric field embedding of $\operatorname{cl}(t_2)$ into itself over $\operatorname{cl}(\emptyset)$ with the image $\operatorname{cl}(t'_1)$. So $\varphi$ is not surjective, and $\varphi(t'_2)$ is algebraic over $K_0(t'_1)$.
4. The closure form of part 3 holds for any pair. Let $y, w \in \mathbb{M}$ with $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$, and put $\lambda_y = \operatorname{dist}(y, \operatorname{cl}(\emptyset))$. Then $\lambda_y < \infty$, $w$ is transcendental over $K_0$, and there is $a \in K_0(w)^{ac}$ with $\nu(y - a) > \lambda_y$. For each such $a$, $\operatorname{cl}(a) = \operatorname{cl}(w) \supseteq \operatorname{cl}(y)$, and there is an isometric field isomorphism $\hat\psi \colon \operatorname{cl}(y) \to \operatorname{cl}(w)$ with $\hat\psi = \mathrm{id}$ on $\operatorname{cl}(\emptyset)$ and $\hat\psi(y) = a$. Also $w \in \operatorname{cl}(y)$ if and only if $\operatorname{cl}(y) = \operatorname{cl}(w)$. If $w \notin \operatorname{cl}(y)$, then $\varphi = \hat\psi^{-1}$ is an isometric field embedding of $\operatorname{cl}(w)$ into itself over $\operatorname{cl}(\emptyset)$, and it is not surjective. The element $\varphi(w)$ is algebraic over $K_0(y)$ and transcendental over $K_0$.

Status: parts 1 and 2 are a result of this project from the gap1 research notes, checked by the referee report on them, which gives the direct form of part 1. Parts 3 and 4, the closure form, are a result of this project from the ex research notes, checked by the referee report on them. The proof of part 4 is the proof of Proposition 9.55.3, parts 1 to 4, and it uses only $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$. It has the cited input of Lemma 9.8.3, which is known after [Te]. Section 9.94 shows that the hypothesis is never met: no field of (O) with $\tau = 1$ has a henselian good pair (Corollary 9.94.9, part 1).

This statement is not in Lean.

*Proof.* By Proposition 9.66.7, part 1, $(F, x) \in (\mathrm O)_G$.

(1) This is Corollary 9.66.11, part 2.

(2) By Lemma 9.60.1, $t'_1 \in N_2 \subseteq \operatorname{cl}(t_2)$. If $t_2 \in \operatorname{cl}(t'_1)$, then $\operatorname{cl}(t_2) \subseteq \operatorname{cl}(t'_1)$ by (R4), so $F \subseteq \operatorname{cl}(t'_1)$. This contradicts Corollary 9.66.11, part 2.

(4) Put $M = \operatorname{cl}(\emptyset)$. It is complete and algebraically closed, and it contains $K_0$ (Lemma 9.8.2, part 1). If $w \in M$, then $\operatorname{cl}(w) = M$ by (R4), which contradicts $y \notin M$. So $w \notin M$, and $w$ is transcendental over $K_0$, because $K_0^{ac} \subseteq M$. Lemma 9.8.3, part 1, with $s = y$, gives $\lambda_y < \infty$. The element $y$ lies in the closure of $K_0(w)^{ac}$, so $a$ exists. By Lemma 9.8.3, part 1, $a \notin M$, so $a$ is transcendental over $K_0$. The field $K_0(w)^{ac}$ has transcendence degree one over $K_0$, and it contains $a$. So $K_0(a)^{ac} = K_0(w)^{ac}$, and $\operatorname{cl}(a) = \operatorname{cl}(w)$. The field $\operatorname{cl}(w)$ is complete and algebraically closed, and it contains $K_0$ and $y$, so it contains $\operatorname{cl}(y)$. Lemma 9.8.3, part 2, with $s = y$, gives an isometric isomorphism $\hat\psi$ from the closure of $M(y)^{ac}$ onto the closure of $M(a)^{ac}$, with $\hat\psi = \mathrm{id}$ on $M$ and $\hat\psi(y) = a$. The closure of $M(y)^{ac}$ is $\operatorname{cl}(y)$. Indeed, it contains $K_0(y)^{ac}$, so it contains $\operatorname{cl}(y)$, and $\operatorname{cl}(y)$ is closed and algebraically closed and contains $M$ and $y$. In the same way, the closure of $M(a)^{ac}$ is $\operatorname{cl}(a) = \operatorname{cl}(w)$. If $w \in \operatorname{cl}(y)$, then $\operatorname{cl}(w) \subseteq \operatorname{cl}(y)$ by (R4), so the two fields are equal. The converse is clear. Now let $w \notin \operatorname{cl}(y)$. Then $\operatorname{cl}(y) \subsetneq \operatorname{cl}(w)$, so $\varphi$ is an embedding of $\operatorname{cl}(w)$ into itself, and it is not surjective. The element $w$ is algebraic over $K_0(a)$. Take $P \in K_0[X, Y]$ with $P(w, a) = 0$ and $P(X, a) \ne 0$. The map $\varphi$ fixes $K_0$ and sends $a$ to $y$, so $P(\varphi(w), y) = 0$. Some coefficient $c(Y) \in K_0[Y]$ of $P$ as a polynomial in $X$ has $c(a) \ne 0$. So $c \ne 0$, and $c(y) \ne 0$, because $y \notin M$ is transcendental over $K_0$. So $P(X, y) \ne 0$, and $\varphi(w)$ is algebraic over $K_0(y)$. The map $\varphi$ is injective and fixes $K_0$, and $w$ is transcendental over $K_0$. So $\varphi(w)$ is transcendental over $K_0$.

(3) By Corollary 9.66.11, part 2, $t_2 \in F \subseteq \operatorname{cl}(t'_2)$. By Lemma 9.60.1, $t'_2 \in N_2 \subseteq \operatorname{cl}(t_2)$. So $\operatorname{cl}(t'_2) = \operatorname{cl}(t_2)$ by (R4). Part 4 with $y = t'_1$ and $w = t'_2$ applies by part 1, and it gives the claims. $\square$

So the isometry type of $\operatorname{cl}(y)$ over $\operatorname{cl}(\emptyset)$ is that of $\operatorname{cl}(w)$, whether or not the exchange property holds at $(y, w)$. No argument that sees only this isometry type can prove the exchange property.

**Corollary 9.66.14 ((EX-O) and (TERM)).**

1. (EX-O) implies (N1).
2. (EX-O), together with (TERM) at each field of (O) with $\tau(F) = 1$, implies that (O) has no field with $\tau(F) = 1$. With Corollary 9.60.7, part 3, (EX-O) together with (TERM) on all data of T5-R implies that (O) is empty, and then T5-R holds (Theorem 9.46.5, parts 1 and 3).

Status: a result of this project from the gap1 research notes, checked by the referee report on them, with its repair R3, and with the hypothesis restricted to (EX-O) by the ex research notes and their referee report. (EX-O) is open. The exchange property for all data of T5-R with $\tau = 1$ is false (Theorem 9.71.8). The hypothesis of the second sentence of part 2 is false, because (TERM) fails at the field $F_{ex}$ of Section 9.71 (Corollary 9.79.5). Its proof uses (TERM) only on (O) with $\tau = 1$ and on $\tau = 2$, and Proposition 9.79.9, part 3, states it in this form. By Corollary 9.94.9, part 2, the hypothesis (TERM) alone is equivalent to the conclusion of part 2, so (EX-O) is superfluous there.

This statement is not in Lean.

*Proof.* The proof applies (EX-O) only at pairs of elements of $F^h$ for a field $F$ of (O) with $\tau(F) = 1$.

(1) Let $F$ lie in (O) with $\tau(F) = 1$. By Theorem 9.10.16, part 3, $t_1, t_2 \notin \operatorname{cl}(\emptyset)$. Since $\tau(F) = 1$, Theorem 9.8.4 gives $t_1 \in \operatorname{cl}(t_2)$ or $t_2 \in \operatorname{cl}(t_1)$, as in the proof of Lemma 9.66.4. By symmetry let $t_1 \in \operatorname{cl}(t_2)$. (EX-O) at $(t_1, t_2)$ gives $t_2 \in \operatorname{cl}(t_1)$. So $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$ by (R4), and this field contains $K_0(t_1, t_2) = F$. So the data are bi-closed.

(2) Let $F$ lie in (O) with $\tau(F) = 1$. By Theorem 9.11.10, part 5, we may assume $F \subseteq \operatorname{cl}(t_2)$ after a swap. By (TERM) at $F$, $N_2$ has a henselian good pair. Proposition 9.66.13, part 1, gives a pair of elements of $N_2 = F^h$ at which the exchange property fails. This contradicts (EX-O). For the second sentence, (O) has no field with $\tau(F) = 0$ (Theorem 9.10.16, part 3), and (TERM) on the data with $\tau = 2$ makes (O2) empty (Corollary 9.60.7, part 3). So (O) is empty. By Theorem 9.46.5, part 3, the case of algebraic type of T5-R holds, and by part 1 of that theorem T5-R holds. $\square$

Assume (TERM) at each field of (O) with $\tau(F) = 1$. Then (EX-O) holds if and only if (O) has no field with $\tau(F) = 1$. Indeed, part 2 gives one direction, and if (O) has no such field, then (EX-O) has no instance. So Corollary 9.66.14, part 2, restates the target on $\tau = 1$. It is a reformulation, not a reduction to a weaker statement. A proof of (EX-O) must use cell 4, the absence of a datum of Theorem 9.4.6, or the continuity of $\partial_1$. The failure of (C) does not suffice, because (C) fails on the field of Theorem 9.71.8 (Section 9.71).

On a field of (O1) whose data are not bi-closed, the exchange property already fails at $(t_1, t_2)$ (Remark 9.55.4). So Proposition 9.66.13 adds content only on (O1-bi), the class on which (N2) asks for M. Let $F$ lie in (O1-bi). Then $F$ lies in cell 4, so the hypothesis of (TERM) holds at $F$ (Proposition 9.24.18, part 1), and (TERM) at $F$ says that $N_2$ has a henselian good pair. The data are bi-closed, so $\operatorname{cl}(t_1) = \operatorname{cl}(t_2) \supseteq F$, and Proposition 9.66.13, part 2, gives a failure of the exchange property at $(t'_1, t_2)$ and at $(t'_1, t_1)$. So on (O1-bi), (TERM) at $F$ is itself a failure of the exchange property. If (EX-O) holds, then (N1) holds, and (O1) is equal to (O1-bi).

The exchange property fails over complete bases, by the construction of Temkin [Te], and inside the data of T5-R with $\tau = 1$ (Theorem 9.71.8). In the example of Temkin the derivation on the open side is not bounded (Remark 9.15.20), and on the field of Theorem 9.71.8 the derivation $\partial_1$ is not continuous (Section 9.71). On that field $t_1$ is also Krasner approximable over $L_{t_2}$ (Theorem 9.71.10), and the absence of a datum is the failure of M (Corollary 9.71.11). Proposition 9.66.13 says nothing about continuity at $t'_1$. We do not know whether its failure of the exchange property can occur on (O1-bi, cont). At full $p$-degree a henselian good pair gives a CT field with M whose derivations are both continuous (Corollary 9.73.6). On (O1-bi, cont) the failure occurs if and only if (TERM) holds at $F$. Whether it occurs is open.

**Corollary 9.66.15 (Question 3.59.15 at $\tau = 1$ carries (N1) and (N2)).** Assume that Question 3.59.15 has a positive answer for each field $F$ of the data of T5-R with $\tau(F) = 1$ and each field $F'$ with $F \subseteq F' \subseteq F^h$ and $F'/F$ finite. Assume that (TERM) holds at each field of (O1). Then M holds on each field of (O) with $\tau(F) = 1$, so (N1) and (N2) hold. Conversely, let $F$ be a field of (O1) whose data are not bi-closed, and let $F^h$ have a henselian presentation $t'$ with M. Then Question 3.59.15 has a negative answer for $F \subseteq F(t'_1, t'_2)$.

Status: a result of this project from the gap1 research notes, checked by the referee report on them, in the strong form R4 of the report. By Corollary 9.94.9, part 1, the hypothesis of the first claim holds only if (O1) is empty.

This statement is not in Lean.

*Proof.* Let $F$ lie in (O) with $\tau(F) = 1$. By Theorem 9.11.10, part 5, after a swap $F$ lies in (O1). By (TERM) at $F$, $N_2$ has a henselian good pair $t'$. By Proposition 9.66.7, part 1, and Corollary 9.66.11, part 2, M($K_0(t'_1, t'_2)$) holds. The field $F' = F(t'_1, t'_2)$ lies in $N_2 = h(K_0(t'_1, t'_2))$, and it is finite over $K_0(t'_1, t'_2)$. Lemma 3.45.8 gives M($F'$), and $F'/F$ is finite. The positive answer gives M($F$). Proposition 9.66.7, part 2, gives (N1) and (N2). For the converse, Lemma 3.45.8 gives M($F(t'_1, t'_2)$) in the same way, and M($F$) fails by Corollary 9.46.4, part 2. $\square$

### Part G. Tests on known examples

**Example 9.66.16 (tests).**

1. Let $F^\flat$ be the field of Example 9.34.7, with $U = k(x, t_2)$ as in Theorem 9.51.9. Its data are data of T5-R (Example 9.34.7), so $\lambda_2 = \operatorname{dist}(t_2, K_0(t_1)) < \infty$. By Proposition 9.51.11, part 1, $F^\flat$ is algebraic over $L_{t_1}$ and over $L_{t_2}$, so the data are bi-closed. By Theorem 9.51.9, part 2, $\operatorname{dist}(t_1, U) = \frac12$, so $t_1$ is not dense over $U$. Since $t_1 \in \operatorname{cl}(t_2)$, Lemma 9.66.3 shows that $t_1$ is not good over $U$. Since $\lambda_2 < \infty$ and $t_2 \in \operatorname{cl}(t_1)$, the same lemma shows that $t_2$ is not good over $K_0(t_1)$. This gives Theorem 9.51.9, part 3. The input $\lambda_2 < \infty$ comes from the data, and not from Lemma 9.66.3. Condition (C) and M hold for $F^\flat$ (Proposition 9.51.11, part 3).
2. The fields of Example 9.8.7, parts 2 and 3, have $\tau = 1$, and (C) holds at $t_2$. In part 2, $z \in \hat K_0 \subseteq L_{t_2}$, so $F = K_0(z, t_2) \subseteq L_{t_2}$. In part 3, $t_1 = t_2^2 + t_2 + \zeta$ with $\zeta \in \hat K_0$, so $t_1 \in L_{t_2}$. For the field of Proposition 3.59.20, $t_1$ lies in the closure of $K_0(t_2)$, which is $L_{t_2}$. So none of these fields is in $(\mathrm O)_G$, and none of them tests configuration (R).
3. Let $F$ be the field of Theorem 9.58.7. By its part 4, (C) fails, and by its part 2, the data are bi-closed. Let $N_2$ have a henselian good pair $(t'_1, t'_2)$ with $t'_1 \in F$. Corollary 9.66.9, part 1, would give (C), so part (2a) applies, and $(K_0(t'_1), t'_2)$ is a datum. Then M($F$) holds, and $F$ is not in (O). If $F$ lies in (O), then each henselian good pair has $t'_1 \notin F$, and it breaks the exchange property at $(t'_1, t_1)$ (Proposition 9.66.13, part 2, with $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$). By part 5 of Theorem 9.58.7, neither derivation is continuous on $F$. So this field does not lie in (O1-bi, cont), and it does not bear on the open question at the end of Part F.

Status: a result of this project from the gap1 research notes, checked by the referee report on them, with the repair R6 of the report: in part 1, $\lambda_2 < \infty$ is an input from the data.

This statement is not in Lean.

*Proof.* The proofs are given in the items. $\square$

### What stays open

- (EX-O), which under (TERM) is equivalent to the statement that (O) has no field with $\tau = 1$ (Corollary 9.66.14 and the remark after it). (EX-O) implies (N1). The form (N1') of Theorem 9.46.5, part 4, and (N2) also stay open. Status note: Section 9.105 proves (N1) (Corollary 9.105.51, part 4).
- The exchange property at all pairs of elements of $F^h$ fails for some data of T5-R with $\tau = 1$. A construction with additive polynomials of growing degree gives such data (Theorem 9.71.8). It lies in (O) exactly when M fails for it, and then it lies in (O1-K) (Corollary 9.71.11). Whether it does is open. It lies in cell 4 (Corollary 9.79.3). So the exchange property is asked here only on the fields of (O).
- Kind (K2), configuration (R\*): M fails there (Corollary 9.77.3), and whether it is empty is Question 9.77.12. Kinds (K3) and (K4) reduce to (TERM) and (SEP) on $\tau = 1$ and to (N1) and (N2) (Theorems 9.74.8 and 9.74.10). (TERM) on all data of T5-R with $\tau = 1$ is false (Corollary 9.79.5).
- The analogue of Theorem 9.60.4, part 2, at $\tau = 1$: does every pair of $(\mathrm O)_G$ with a henselian presentation with M have kind (K1)? Under (TERM) on all data of T5-R with $\tau = 1$, kind (K3) is empty, so this asks whether (K2) is empty (Section 9.74). That hypothesis is false (Corollary 9.79.5). A pair with M($F$) has kind (K1) (Theorem 9.77.2).
- Whether (C), and so the class $(\mathrm O)_G$, depend on $x$ beyond Proposition 9.66.12, part 6. We expect, but do not prove, that $\tau_x(F)$ does not depend on $x$. The topological transcendence degree of Temkin [Te] suggests this.
- Pure Type I (the text after Corollary 9.10.10, and Theorem 9.10.16, part 4) occurs: the field $F_{ex}$ of Section 9.71 is of pure Type I (Proposition 9.79.13, part 4). We do not know whether it occurs in (O).
- Whether the failure of the exchange property in Proposition 9.66.13 can occur on (O1-bi, cont). At full $p$-degree a henselian good pair gives a CT field with M whose derivations are both continuous (Corollary 9.73.6). On (O1-bi, cont) the failure occurs if and only if (TERM) holds at $F$. Whether it occurs is open.

### Exercises

1. Let $B \subseteq \mathbb{M}$ be a field, let $\eta, \eta' \in \mathbb{M}$ be transcendental over $B$, and let $\varphi \colon B(\eta) \to B(\eta')$ be a valued $B$-isomorphism with $\varphi(\eta) = \eta'$. Show that $\operatorname{dist}(\eta', B) = \operatorname{dist}(\eta, B)$, and that $\eta'$ is good over $B$ if and only if $\eta$ is good over $B$. *Hint:* $\nu(\eta' - c) = \nu(\eta - c)$ and $\nu(f(\eta')) = \nu(f(\eta))$ for $c \in B$ and $f \in B[X]$; use Definition 3.58.2.
2. Let $y \in \mathbb{M}$ be good over a field $B \subseteq \mathbb{M}$, and let $b \in B$. Show that $y - b$ is good over $B$. *Hint:* $c \mapsto c + b$ is a bijection of $B$, and $f(X) \mapsto f(X + b)$ is a bijection of $B[X]$.
3. In Proposition 9.60.13, part 1, show without Theorem 9.5.16 that $F$ is algebraic over $L_s$ if and only if $t'_2$ is algebraic over $L_s$, and that $\operatorname{dist}(t'_2, K_0(s)) < \infty$ when $t'_2$ is transcendental over $L_s$. *Hint:* $F$ is algebraic over $K_0(s, t'_2)$, and $t'_2 \in F^h$ is algebraic over $F$.
4. Assume Setting G with $\tau_x(F) = 1$, and let $(t'_1, t'_2)$ be a bi-closed henselian good pair of $F^h$. Show that (C) holds at $t'_1$. *Hint:* Lemma 9.66.3 and (H).
5. Let $m = 1$. Show that $(\mathrm O)_G$ is empty. *Hint:* Proposition 9.60.3, part 3, gives $\tau_x(F) = 0$.

### What this section does not prove

- It does not prove (EX-O), (N1) or (N2), and it does not decide whether (TERM) holds on the fields of (O) with $\tau = 1$.
- It does not prove M on configuration (R) or (R\*), or on the kinds (K2) to (K4) (Section 9.74 for (K3) and (K4)). It does not answer Question 3.59.15 at $\tau = 1$.
- It does not show that the exchange property at all pairs of elements of $N_2$ fails on a field of (O).
- It does not compare $(\mathrm O)_G$ for two bases $x$ with different closures $\hat K_0$.
- It does not decide whether pure Type I occurs.

### The next step

On the fields of (O) with $\tau = 1$, the open problem now has one shape. A henselian good pair, if it exists, ends in configuration (R) and breaks the exchange property inside $N_2$. A first step is to test configuration (R) on the bi-closed Krasner limit fields of Theorem 9.58.7, where (C) fails and both derivations are discontinuous. A second step is to decide whether the field of Theorem 9.71.8, on which the exchange property fails, lies in (O).

### Status

- Theorem 9.66.1, Propositions 9.66.2, 9.66.5, 9.66.7 and 9.66.12, Lemmas 9.66.3 and 9.66.4, Theorems 9.66.6 and 9.66.8, Corollaries 9.66.9, 9.66.10, 9.66.11 and 9.66.15, and Example 9.66.16 are results of this project from the gap1 research notes. The referee report on those notes checked them and found no wrong result, and we apply its repairs R1 to R6.
- Proposition 9.66.13, parts 1 and 2, and Corollary 9.66.14 come from the same notes and the same report. The restriction of the hypothesis to (EX-O), the closure form of Proposition 9.66.13, parts 3 and 4, and the remark after Corollary 9.66.14 come from the ex research notes and the referee report on them. (EX-O) is open.
- Lemma 9.8.3 and Theorem 9.8.4, used in Lemma 9.66.4 and Proposition 9.66.13, are known after [Te]. Theorem 9.66.1 is relative to Theorem 4.1.2, as Theorem 9.10.9 is.
- In Lean (tamnd/singularity-lean#1187 and #1189): Theorem 9.66.6, part 3, from the named statements (N1) and (N2), which are open; Theorem 9.66.6, parts 1 and 2, in part; and Proposition 9.66.7, parts 1 and 3, in part. The Lean line of each statement gives the details. The other statements of this section are not in Lean. Status note: Section 9.105 proves (N1) in the handbook (Corollary 9.105.51, part 4), but the Lean statement (N1) has no proof yet, and (N2) stays open.
- No outside expert has read this section.

### Notes and references

The section rests on one observation: an element of transcendental type over $K_0(w)$ with finite distance stays at finite distance from $K_0(w)^{ac}$ (Lemma 9.6.1). So a good element inside $\operatorname{cl}(w)$ is dense, and a henselian good pair on a field without (C) must have its second coordinate outside the closure of the first. The closure operator is the topgebraic closure of Temkin [Te], and the exchange property is the property that his topological transcendence degree studies.

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: through Lemma 9.8.2, part 1, the completion of an algebraically closed field is algebraically closed, and a big field exists; in Theorem 9.66.1, an isometric embedding extends to the completions.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations, their minimality and their density in rank one, through Section 3.52 and Theorem 4.2.11, in (H) and in Theorems 9.66.6 and 9.66.8.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: approximation types and pseudo Cauchy sequences, through Definition 3.58.2, Lemma 3.58.4 and Lemma 9.6.1, in (A), Lemma 9.66.3 and Proposition 9.66.5.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the language of topgebraic closures, Lemma 9.8.3 and Theorem 9.8.4 in substance, in Lemma 9.66.4 and Proposition 9.66.13, and the example of Remark 9.15.20, in Part F.
