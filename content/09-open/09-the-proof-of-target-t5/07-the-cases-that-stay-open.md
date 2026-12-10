---
title: The cases that stay open
nodes: []
sources: [Kap42, KK09, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The cases that stay open

This section ends the chapter. It collects what Sections 9.2 to 9.6 prove about Target T5, and it states each open part exactly. For T5-R the open part is a part of cell 4, the step of algebraic type with no good pair of generators. Sections 9.4 and 9.5 reduce it to a short list of questions: the finiteness of certain relative algebraic closures and the non-maximality statement (NAM), the infinite form of the gap, the existence of a polynomial of Setting S with a root in the henselization, the two remaining parts of the smallest open case, and the compositum of the two first level fields. Later sections close the smallest open case: both of its parts are empty (Corollaries 9.20.20 and 9.31.8), and Corollary 9.31.8, part 3, answers Question 3.59.23 with yes. Later sections also reduce cell 4 to the class (O) (Theorem 9.10.16, part 1), and Theorem 9.11.17 splits (O) into three classes. For T5-HR the open part is the dominant index theorem at the second level, the obstructions of Section 9.6, and the purely inseparable step of Section 3.60. We relate these questions to the open problems of Kuhlmann in Section 2.6. In Lean, T5-R depends only on (SLE$_w$) (Corollary 9.7.12), boxes G1 to G7 of the Lean plan are proved, among them box G4 (Theorem 3.59.14, part 4) and box G7 (Corollary 9.5.29), and T5-HR stays open. We end with an exact account of dimension four.

The section proves one new statement, Proposition 9.7.1, and one elementary lemma, Lemma 9.7.3. The other statements are questions, or summaries of results that are proved in other sections. Corollary 9.7.12 records the state of T5-R in Lean: T5-R follows from the weak form (SLE$_w$) of the statement SLE alone, and (SLE$_w$) is open. Corollary 9.7.12 is the only statement of this section that is in Lean.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and the notation of Section 9.6. We assume $\lambda_1 < \infty$, so $m \ge 2$ by Lemma 3.57.3, part 2. For a subfield $B$ of $F^h$ we write $B^{ac}$ for its algebraic closure in $\tilde\Omega$ and $\bar B$ for its closure in $\hat F$. An element $v$ of $\hat F$ that is transcendental over $B$ is *dense* over $B$ if $v \in \bar B$. Assume that $v$ is not dense over $B$. If $\nu(v - B)$ has no largest element, then $v$ is of transcendental type or of algebraic type over $B$ (Definition 3.58.2 and Lemma 3.58.4). In general $\nu(v - B)$ can have a largest element, and then $v$ has neither type. This fourth case does not occur if $K_0 \subseteq B$. Indeed, $\hat F$ is immediate over $K_0$, so $B(v)/B$ is immediate. If $\nu(v - c)$ were the largest element of $\nu(v - B)$, with $c \in B$, take $b \in B$ with $\nu(b) = \nu(v - c)$ and $a \in B$ whose residue is the residue of $(v - c)/b$. Then $\nu(v - c - ab) > \nu(v - c)$, a contradiction. So for $K_0 \subseteq B$ the three cases dense, transcendental type and algebraic type are exclusive and cover each $v \in \hat F$ that is transcendental over $B$. A pair $(u, v)$ of elements of $F^h$ is *good* if $v$ is transcendental over $k(x, u)$, and $v$ is dense or of transcendental type over $k(x, u)$. Cell 3 of Section 9.1 is the case where $F = k(x, u, v)$ for a good pair $(u, v)$ with $u, v \in F$. Cell 4 is Setting S in its main case (Definition 3.59.1) with no such pair.

### What is proved for T5-R

The first statement is a form of cell 3 in which $u$ and $v$ need not generate $F$.

**Proposition 9.7.1 (a good pair in the henselization).** Assume the data of Target T5. Let $u, v \in F$, and assume that $F \subseteq h(k(x, u, v))$ and that $(u, v)$ is good. Then M($F$) holds.

Status: a result of this project, with the cited input of Proposition 9.3.2 and Proposition 3.59.25; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $L = k(x, u)$. The field $F$ is algebraic over $k(x, u, v)$ and has the transcendence degree $m + 2$ over $k$. So $x, u, v$ are algebraically independent over $k$, and $u$ is transcendental over $K_0$. The field $K_0(u)$ lies in $F$, so it is immediate over $K_0$. By Proposition 9.3.2 applied to $u$ in the place of $t_1$ (its proof uses only that $u$ is transcendental over $K_0$ and that $K_0(u)/K_0$ is immediate), M($L$) holds. If $v$ is dense over $L$, then $v$ is transcendental over $L$ and lies in the closure of $L$. If $v$ is of transcendental type over $L$ and not dense, then $\nu(v - L)$ has no largest element and is bounded, and Lemma 3.58.4, part 2, gives a pseudo Cauchy sequence in $L$ with the limit $v$, cofinal in $\nu(v - L)$. Its type is the type of $v$, so it is of transcendental type. In both cases Proposition 3.59.25 with this $L$ and $y = v$ applies, because $F \subseteq h(L(v))$. It gives M($F$). $\square$

Sections 9.4 and 9.5 show that the form of this statement with $v \in F^h$ instead of $v \in F$ (the statement SLE of the research notes) is equivalent to it. They also show that the transcendental type passes to the henselization: if $\eta$ is dense or of transcendental type over $B$, then each $w \in h(B(\eta)) \setminus h(B)$ is transcendental over $B$ and of the same kind as $\eta$, and $h(B)$ is relatively algebraically closed in $h(B(\eta))$. This answers the question that the research notes call Q$^h$. So Q$^h$ is not on the list of this section. This direction needs no hypothesis on $B$ beyond $\eta$ transcendental over $B$. The converse direction (if $w$ is of algebraic type over $B$, then so is $\eta$) needs the fourth case above to be excluded, for example by $K_0 \subseteq B$ and $\eta, w \in F^h$. Each use of the converse in this section has a base that contains $K_0$. A consequence is the following. Let $B \subseteq F$ have M($B$), and let $\eta \in F^h$ be of transcendental type over $B$ and not dense, with $F \subseteq h(B(\eta))$. Then Sections 9.4 and 9.5 give $\eta' \in F$ of transcendental type over $B$ with $F \subseteq h(B(\eta'))$, and Proposition 3.59.25 gives M($F$). If in addition $B = k(x, u)$ with $u \in F$, this is Proposition 9.7.1. So Theorem P (Theorem 9.4.6) is new, over a base $B$ with M($B$), only when $\eta$ is not of transcendental type over $B$ (for $K_0 \subseteq B$: of algebraic type) and $\operatorname{dist}(\eta, B^{ac}) < \infty$.

**Theorem 9.7.2 (the proved part of T5-R).** Assume the data of Target T5. Then M($F$) holds in each of the following cases.

1. Cell 1: $\lambda_1 = \infty$ (Proposition 9.2.1).
2. Cell 2: the type of $t_2$ over $E$ is transcendental, for each $\lambda_1$ and $\lambda_2$ (Theorem 9.3.3).
3. Cell 3: $F = k(x, u, v)$ for a good pair $(u, v)$ in $F$ (Corollary 3.59.11, Theorem 3.59.13).
4. There are $u, v \in F$ with $F \subseteq h(k(x, u, v))$ and $(u, v)$ good (Proposition 9.7.1).
5. There are a subfield $B \subseteq F$ and $\eta \in F^h$ with $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$ (Theorem 9.4.6, Theorem P).
6. There is $V \in \hat F$ with $K_0(V)/K_0$ immediate and $F \subseteq \overline{K_0(V)}$ (Theorem 3.57.5 and Corollary 3.57.6). Here $V$ need not be transcendental over $K_0$, and its distance to $K_0$ need not be finite: Theorem 3.57.5 covers both $\lambda = \infty$ and $\lambda < \infty$.
7. The gap is finite: there are $u \in F$ with $\operatorname{dist}(u, K_0) < \infty$ and $\eta \in F^h$ with $F \subseteq h(k(x, u)(\eta))$, such that $\eta$ lies in the closure of $h(k(x, u, a))$ for some $a \in F^h$ that is separable algebraic over $k(x, u)$ (Sections 9.4 and 9.5).
8. The descents from the field of condition H2 in Sections 9.4 and 9.5: a polynomial $g = P(X) - t_1$ of Setting S has a root $\eta \in F^h$, the element $z = t_2 - \eta$ is dense or of transcendental type over $K_0(\eta)$, and some $r \in F \setminus E$ with $z \in h(K_0(\eta, r))$ is not in the total gap: $\eta$ is dense or of transcendental type over $K_0(r)$, or $\operatorname{dist}(\eta, K_0(r)^{ac}) < \infty$.
9. The data of Question 3.59.23 in the cases of Proposition 3.59.22, and in the two further cases of Section 9.5.

In each case $\nu$ has local uniformization on $F$, by Lemma 3.45.6.

Status: a summary. Each case is proved in the place that is cited, and each proof there is a result of this project that has not had an outside reading. This section adds only case 4.

This statement is not in Lean.

Cases 7 and 8 are special cases of cases 5 and 6, but they are the forms that one can check on examples. The research notes state case 5 with the remark that, when M($B$) holds and $\eta$ is of transcendental type, it is a case of case 4. This is false for a general $B$, because case 4 needs a base of the form $k(x, u)$ with $u \in F$. The correct form is this. If M($B$) holds and $\eta$ is of transcendental type over $B$ and not dense, then the reduction of Sections 9.4 and 9.5 gives $\eta' \in F$ of transcendental type over $B$ with $F \subseteq h(B(\eta'))$, and M($F$) follows from Proposition 3.59.25 with $L = B$. If in addition $B = k(x, u)$ with $u \in F$, this is a case of case 4. The proof of Theorem 9.7.2 does not use the remark. Criterion (F) of Theorem 9.5.16 is an intrinsic test for M($F$). By Theorem 9.5.22 it gives no fields beyond the cases of Theorem 9.7.2. Later sections extend the list. Corollary 9.31.8, part 3, gives M($F$) for all data of Question 3.59.23, so case 9 now covers each $z$ there. Theorem 9.10.16, part 1, gives M($F$) for each field of cell 4 outside the class (O) of Definition 9.10.15.

### The ping-pong tower and the relative degrees

In cell 4 the proof of Section 3.59 alternates between the two sides. Theorem 3.59.14 (condition H2) puts a root $\eta$ of $g$ into $F^h$ and moves the base from $E$ to $E(\eta)$. If the type of the new generator is again algebraic, one starts again from the other side. We now state the invariant that controls this process.

For a subfield $U \subseteq F^h$ that is finitely generated over $K_0$ of transcendence degree one, put $N(U) = h(U)$, and let $A(U)$ be the set of the elements of $F^h$ that are algebraic over $U$. A *state* is a pair $(U, V)$ of such fields with $h(UV) = F^h$. A *move on side 1* replaces $U$ by $U(\eta)$ for some $\eta \in F^h \setminus N(U)$ that is algebraic over $U$. A move on side 2 does the same for $V$. A state is *good on side 1* if $U = k(x, u)$ and $V = k(x, v)$ with $(u, v)$ good, and good on side 2 with the roles exchanged.

**Lemma 9.7.3 (the tower climbs inside a fixed field).**

1. $A(U)$ is a henselian field, and $A(U') = A(U)$ if $U'$ is algebraic over $U$.
2. A move on side 1 keeps $h(UV) = F^h$ and $A(U)$, and $N(U(\eta)) = N(U)(\eta)$ is an immediate extension of $N(U)$ of degree a power of $p$, at least $p$.
3. In a tower that starts at $(U_0, V_0)$, the number of moves on side 1 is at most $\log_p[A(U_0) : N(U_0)]$, and the same holds for side 2 with $V_0$.
4. If the state $(U, V)$ is good on side 1, then $A(U) = N(U)$.

Status: parts 1 to 3 are elementary; we give the proof, and we do not claim that they are new. Part 4 is a result of this project with the cited input of the statement about the henselization in Sections 9.4 and 9.5.

This statement is not in Lean.

*Proof.* (1) The set of the elements of a field that are algebraic over a subfield is a field. It is an algebraic extension of the henselian field $N(U)$ inside the henselian field $F^h$, and an algebraic extension of a henselian field is henselian. If $U'$ is algebraic over $U$, an element is algebraic over $U'$ if and only if it is algebraic over $U$. (2) $UV \subseteq U(\eta)V \subseteq F^h$, so $h(U(\eta)V) = F^h$. Part 1 gives $A(U(\eta)) = A(U)$. The field $N(U)(\eta)$ is finite over the henselian field $N(U)$, so it is henselian. It contains $U(\eta)$ and lies in $N(U(\eta))$, so it is $N(U(\eta))$. It differs from $N(U)$ because $\eta \notin N(U)$. It lies in $F^h$, which is immediate over $K_0 \subseteq N(U)$, so it is immediate over $N(U)$. The residue field $k$ has the characteristic $p$, and the lemma of Ostrowski gives a degree that is a power of $p$. (3) By part 2, each move on side 1 multiplies $[N(U) : N(U_0)]$ by at least $p$, and $N(U) \subseteq A(U_0)$ for each $U$ in the tower. (4) We have $U = k(x, u)$, which contains $K_0$, and $F^h = h(k(x, u)(v))$. The element $v$ is transcendental over $k(x, u)$, and it is dense or of transcendental type over $k(x, u)$. So the statement on the henselization of Sections 9.4 and 9.5 applies with $B = U$, $\eta = v$ and $H = F^h$, and it shows that $N(U) = h(k(x, u))$ is relatively algebraically closed in $F^h$. So $A(U) = N(U)$. Part 4 uses only the direction of that statement from $v$ to the elements of $F^h$, not its converse. $\square$

So a tower stops if both degrees $[A(U_0) : N(U_0)]$ and $[A(V_0) : N(V_0)]$ are finite. It need not stop in a good state: it can also stop because no polynomial of the current Setting S has a root in $F^h$, or because the descent meets the gap. A tower that stops in a state good on side 1 has climbed to $N(U) = A(U_0)$. In Test 2 (Example 3.59.18) with (K), the root $\vartheta$ of $X^2 + X + t_1$ lies in $F^h$ and not in $N_1 = E^h$ (Proposition 3.59.4, part 3, and Theorem 3.59.14, part 1). So $[A(E) : N(E)] \ge 2$ there, and no good pair $(u, v)$ with $F \subseteq h(k(x, u, v))$ has $u \in E$: if $u \in E \setminus K_0$, then $E$ is algebraic over $k(x, u)$, so $A(k(x, u)) = A(E)$ contains $\vartheta$, while $N(k(x, u)) \subseteq N_1$ does not, and Lemma 9.7.3, part 4, excludes the pair.

**Question 9.7.4 (the relative degrees).**

1. (FIN) In cell 4, is $[A(U) : N(U)]$ finite for $U = E = k(x, t_1)$ and for $U = k(x, t_2)$? Is it finite for each $U = k(x, u)$ with $u \in F$ and $\operatorname{dist}(u, K_0) < \infty$?
2. (NAM) Let $V$ be transcendental over $K_0$ with $K_0(V)/K_0$ immediate and $\operatorname{dist}(V, K_0) < \infty$. Does $h(k(x, V))$ always have a proper finite separable immediate extension?

Status: both parts now have the answer no. Part 1 fails at the field $F_{ex}$ of Section 9.71 in each of its three forms (Theorem 9.81.13, part 5). Part 2 fails because the fields $h(k(u_1, u_2, w))$ of Corollary 9.31.7 and $h(K_0(Y))$ of Corollary 9.41.5, part 3, and of Corollary 9.57.5, part 1, are algebraically maximal, while their generators are transcendental over $K_0$, immediate and of finite distance (Section 9.81). Proposition 9.5.13 assumes (NAM), so it is conditional on a statement that is false in general (Remark 9.82.11).

This statement is not in Lean.

The two parts pull in opposite directions. A yes to (FIN) gives the termination of every ping-pong tower, by Lemma 9.7.3, part 3. A yes to (NAM) gives, by Theorem 4.1.2 applied again and again, an infinite strictly increasing chain of finite separable immediate extensions of $N_1$. Proposition 9.5.11 shows that such a chain gives data of Target T5 with $[A(E) : N(E)] = \infty$, in which no tower that starts on side 1 at $E$ ends in a state good on side 1. This is conditional on the chain, that is, on (NAM) or on a direct construction of the chain. Theorem 9.5.48 and Corollary 9.5.49 give such a direct construction for the explicit bases $N_1 = h(k(x, g_0))$ of Section 9.5, with the value group $\Gamma \cong \mathbb{Z}^m$. So for these bases (IT') holds and Proposition 9.5.11 needs no hypothesis. Those results do not show that their data lie in cell 4, and they do not show that their towers are towers of the alternating exchange (Remark 9.5.50). The last step is as follows. Let $U$ be finitely generated and algebraic over $E$. The field $U$ need not contain $E$, so $N(U)$ need not contain $N_1$. But $N(U)N_1$ lies in $N_1U$, which is finite over $N_1$. If $A(U) = N(U)$, then $A(E) = A(U)$ lies in $N(U)N_1$, so $A(E)$ is finite over $N_1$, a contradiction. So $A(U) \ne N(U)$, and Lemma 9.7.3, part 4, excludes a state good on side 1. They do not show that these data lie in cell 4, and this chapter does not reproduce the construction. The first step of (NAM) holds in two examples: for the $t$ of Proposition 4.4.5, and in Test 2, where $E^h(\vartheta)/E^h$ is a separable immediate extension of degree $2$ (Proposition 3.59.4). Remark 9.6.8 explains why the proof of Theorem 4.2.5 does not apply to $h(k(x, V))$. Both parts are now answered in the negative, as the Status says. The field $F_{ex}$ lies in cell 4 and has $[A(E) : N(E)] = \infty$ (Theorem 9.71.8, part 5, and Corollary 9.79.3), so it gives such data without (NAM).

### The gap and the root in the henselization

Let $B = k(x, u)$ with $u \in F$ and $\operatorname{dist}(u, K_0) < \infty$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. The *gap* is the case $\operatorname{dist}(\eta, B) < \operatorname{dist}(\eta, B^{ac}) = \infty$. In the gap Theorem P (Theorem 9.4.6) does not apply, and by Lemma 9.6.1, part 1, $\eta$ is not of transcendental type over $B$. Approximation data alone do not exclude the gap (Sections 9.4 and 9.5). Case 7 of Theorem 9.7.2 shows that the gap does no harm if $\eta$ lies in the closure of a finite separable extension of $h(B)$ inside $F^h$.

**Question 9.7.5 (the infinite gap).** In the data of Target T5, can the gap occur with $F \subseteq h(B(\eta))$ and with $\eta$ outside the closure of $h(B(a))$ for each $a \in F^h$ that is separable algebraic over $B$?

Status: open.

This statement is not in Lean.

Here $\eta$ is transcendental over $B$, and $F^h = h(B(\eta))$. The field $A(B)$ is separable over $B$: an element of $A(B)$ is separable over $B(\eta)$, and $B$ is algebraically closed in the purely transcendental extension $B(\eta)$, so its minimal polynomial over $B$ is its minimal polynomial over $B(\eta)$. If $[A(B) : N(B)]$ is finite, then $A(B) = N(B)(a)$ for one separable $a$, and $A(B) = h(B(a))$. In the gap, $\eta$ has approximants in $B^{ac}$ as close as we like, and those that lie in $F^h$ lie in $A(B)$. So a yes to Question 9.7.5 needs an infinite degree $[A(B) : N(B)]$, or approximants of $\eta$ in $B^{ac}$ that do not lie in $F^h$. The same degrees control the termination of Lemma 9.7.3, part 3.

Theorem 3.59.14 asks that $g$ is separable and that the Krasner condition (K) holds. Sections 9.4 and 9.5 show that it suffices that some root of $g$ lies in $F^h$: then $g$ is separable, it is the minimal polynomial of the root over $F$, and parts 2 to 4 of Theorem 3.59.14 hold.

**Question 9.7.6 (a root in the henselization).** In cell 4, is there always a polynomial $g$ of Setting S, over $E$ or over $k(x, t_2)$, with a root in $F^h$?

Status: open.

This statement is not in Lean.

If $A(E) = E^h$, no polynomial of Setting S over $E$ has a root in $F^h$, and condition H2 cannot start on side 1. For $g$ of degree $p$ in Artin-Schreier form, the question asks for $b_1 \in E$ with $\nu(\wp(t_2) - b_1) > 0$ such that $X^p - X - b_1$ has no root in $E^h$.

### The smallest open case

We use the data of Question 3.59.23, with $x = (u_1, u_2)$, the element $\vartheta \in H$, $t_1 = \vartheta^2 + \vartheta$, $z \in H$ with $\nu(z) > 0$, transcendental over $K_0(\vartheta)$ and not in the closure of $K_0(\vartheta)$, $t_2 = \vartheta + z$ and $\zeta = z^2 + z$. Then $F = k(u_1, u_2, t_1, t_2)$, and $t_2$ is of algebraic type over $E$. Proposition 3.59.22 gives M($F$) if $\vartheta$ lies in the closure of $K_0(z)$ or is of transcendental type over $K_0(z)$. Section 9.5 gives two further cases. Sections 9.4 and 9.5 split the rest into two parts.

- (Q-a) $z$ is of transcendental type over $K_0(\vartheta)$ and not dense, and $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) = \operatorname{dist}(\vartheta, K_0(z)^{ac}) = \infty$.
- (Q-b) $z$ is of algebraic type over $K_0(\vartheta)$.

Later sections show that both parts are empty. Section 9.20 shows that (Q-a) never holds (Corollary 9.20.20). The data of Question 3.59.23 are the data of Test 2 type of Definition 9.20.1 with $\vartheta^\circ = \vartheta$, and (Q-b) is regime (A) for them, because $z$ is not dense over $K_0(\vartheta)$. Section 9.31 shows that regime (A) is empty (Corollary 9.31.8, part 1). So $F$ lies in cell 3 and M($F$) holds for each $z$ as above (Corollary 9.31.8, parts 1 and 3). The rest of this part keeps the questions as this section states them, and their Status lines give the answers.

Let $\mathcal{O}$ be the valuation ring of $K_0$. For $\varphi = \sum_i\varphi_iX^i \in \mathcal{O}[X]$ such that the residue of $\varphi_1$ is not $1$, put $r_\varphi = t_2 + \varphi(\zeta)$. For $\varphi = 0$ this is $t_2$. Sections 9.4 and 9.5 show that $z \in h(K_0(\vartheta, r_\varphi))$ for each such $\varphi$, so that case 8 of Theorem 9.7.2 applies to $r = r_\varphi$ unless $\vartheta$ is in the total gap at $r_\varphi$: of algebraic type over $K_0(r_\varphi)$, not in its closure, and with $\operatorname{dist}(\vartheta, K_0(r_\varphi)^{ac}) = \infty$. The same holds for $r = \zeta$.

**Question 9.7.7 (Q-a in the simultaneous total gap).** Is there $z$ as in (Q-a) such that $\vartheta$ is in the total gap at $\zeta$ and at each $r_\varphi$, and case 7 of Theorem 9.7.2 applies to none of $t_2$ and the $r_\varphi$? For such $z$, does M($F$) hold?

Status: open in this section. Section 9.20 answers it: (Q-a) never holds (Corollary 9.20.20), so no such $z$ exists, and the question is vacuous.

This statement is not in Lean.

In this case each base that we know gives $\operatorname{dist}(\vartheta, \cdot^{ac}) = \infty$. The perturbation of Theorem P (Theorem 9.4.6) needs the uniform continuity that a finite distance gives, so it has nothing to work with.

**Question 9.7.8 (Q-b).** Assume (Q-b). Then $E' = K_0(\vartheta)$ and $t_2$ are again in Setting S, in the main case, with $\vartheta$ in the role of $t_1$, and $h(E'(t_2)) = F^h$. Does some polynomial $g'$ of Setting S over $E'$, of degree $2^{e'}$, have a root in $F^h$? Does the ping-pong tower that starts at $(E', k(u_1, u_2, t_2))$ end in a good state?

Status: open in this section. Section 9.31 answers it: (Q-b) is regime (A) of Definition 9.20.1 with $\vartheta^\circ = \vartheta$, and regime (A) is empty (Corollary 9.31.8, part 1). So (Q-b) never holds, and the question is vacuous. M($F$) holds for each $z$ of Question 3.59.23 (Corollary 9.31.8, part 3).

This statement is not in Lean.

Sections 9.4 and 9.5 show that in (Q-b) no good pair $(u, v)$ with $h(k(x, u)) = h(K_0(\vartheta))$ exists: the base must change. This uses the converse direction of the statement on the henselization, with the base $K_0(\vartheta)$, which contains $K_0$, so the fourth case of the setup does not occur. By Lemma 9.7.3, part 4, a tower can end in a good state only at the full relative algebraic closure.

### The compositum of the first level fields

The fields $E_1 = k(x, t_1)$ and $E_2 = k(x, t_2)$ have M, by Proposition 9.3.2 applied to $t_1$ and to $t_2$, and $F = E_1E_2$.

**Question 9.7.9 (the compositum).** In cell 4, can M($F$) be derived from M($E_1$) and M($E_2$)?

Status: open.

This statement is not in Lean.

Test 2 shows the difficulty. In characteristic $2$, $(t_2^2 + t_2) + t_1 = (\vartheta + z)^2 + \vartheta + z + \vartheta^2 + \vartheta = z^2 + z = \zeta$. The two summands $t_2^2 + t_2 \in E_2$ and $t_1 \in E_1$ have the value $2\nu(\vartheta) < -2$ (Proposition 3.58.12, part 3, with $c = 0$), while $\nu(\zeta) = \nu(z) > 0$. To make $\zeta$ a monomial is a cancellation problem of the same kind as the original one, and a state of $E_1$ or of $E_2$ alone does not see it.

### The general statements

**Question 9.7.10 (the general statements for T5-R).**

1. Does M($F$) hold in all of cell 4? Equivalently, since cells 1 to 3 are proved, does T5-R hold?
2. Is there, in each case of cell 4, a pair $(u, v)$ as in Proposition 9.7.1?
3. Question 3.59.15 outside the cases of Theorem P (Theorem 9.4.6): if $F \subseteq F' \subseteq F^h$ with $F'/F$ finite and M($F'$), does M($F$) hold?
4. Question 3.59.23 in full: does M($E(\vartheta + z)$) hold for each $z$ as there?

Status: parts 1 to 3 are open. Part 4 has the answer yes: Corollary 9.31.8, part 3, answers Question 3.59.23. For part 1, Theorem 9.10.16, part 1, reduces cell 4 to the class (O), and Question 9.10.17 and Theorem 9.11.17 state what stays open.

This statement is not in Lean.

Part 2 implies part 1 by Proposition 9.7.1. Part 3 would give part 1 if each case of cell 4 has a field $F'$ between $F$ and $F^h$, finite over $F$, with M($F'$). Condition H2 gives such a field $F' = F(\eta)$ when a root $\eta$ of $g$ lies in $F^h$, but M($F'$) needs the step of Theorem 3.59.14, part 2, which uses the type of $t - \eta$ over $E(\eta)$. A yes to Questions 9.7.4 (FIN), 9.7.5 (in the negative form: the gap is always finite) and 9.7.6, together with an end of each tower in a good state, would give part 2. We do not know that these are enough.

### The open statements of T5-HR

Section 9.6 proves T5-HR for two kinds of defect steps over $N_2$ (Proposition 9.6.10) and recalls the subfamily of Section 3.60 (Example 9.6.19). The open statements are these.

- The dominant index theorem at the second level, over $N_2$ and over each field of the chain of Proposition 9.6.7 (Question 9.6.11).
- The tame descent at the second level: Proposition 4.6.2 over the base $N_1(y)$, which lacks the properties (B1) and (B2) of Remark 4.6.9 (Remark 9.6.8).
- The hypotheses of Corollary 9.6.17 and the obstructions of Question 9.6.18: (O0) the bound $\mu' \le 0$, the second level form of Corollary 4.3.11, part 4; (O1) the exact Frobenius distance of $T$ over $N_1^{1/q}$; (O2) Case 1 of Theorem 4.4.4 without the class separation; (O3) Case 2 of Theorem 4.4.4 without a margin; (O4) Corollary 4.3.11, part 5, without the map $R$. These are now decided in part. (O0) is resolved by Corollary 9.26.20. (O1) has a negative answer, and (H2) fails in general (Theorem 9.47.7). The conclusion that (O2) to (O4) aim at is false (Corollary 9.28.25 and Corollary 9.47.9). What remains open of the descent from $N_1^{1/q}$ to $N_1$ is Question 9.47.11.
- The purely inseparable part $L/L_s$ of Lemma 9.6.6. Section 3.60 treats one step $\theta^p = A + Ct_2 + Bt_2^p$. Open there: the general part of strict case (ii) (Question 3.60.42, whose first case Section 9.32 decides with Theorems 9.32.12 and 9.32.13), the exchange (Question 3.60.43), the $p$-degree of the closure and the invariant (Question 3.60.44), and uncountable $k$ (Question 3.60.45). The cell with $\lambda_2 = \infty$ (Question 3.60.46) is settled by Corollary 9.51.3.
- T5-R and T5-HR do not give each other with the tools of this chapter (Lemma 9.6.5 and the text after it).

### Relation to the problems of Kuhlmann

**Remark 9.7.11 (Problems 2.6.19, 2.6.20 and 2.6.21).**

1. Problem 2.6.19 asks whether henselian rationality holds over a base that is not tame, and whether the hypothesis on the base can be dropped altogether. T5-HR with $t'_1 = t_1$ would follow from henselian rationality of $L$ over the base $N_1$: if $L = h(N_1(w))$, then $L = h(k(x, t_1, w))$. The base $N_1$ is henselian. It is not perfect, because $(x, t_1)$ is a $p$-basis of $N_1$ (Lemma 3.60.3). It is not separably tame: a root of $X^p - X - x_1^{-1}$ has the value $-\nu(x_1)/p \notin \Gamma$, so it gives a separable extension of degree $p$ that is not tame, by the argument of Example 2.6.14, part 2, which uses only the value group $\Gamma$. So $N_1$ is in the case of Problem 2.6.19 where the hypothesis on the base is dropped. Chapter 4 already solves one such case, the base $K_0^h$ (Theorem 4.1.2). Over $N_1$ the problem is open, and Proposition 3.60.28 shows that the evident candidates for $w$ fail in case (ii).
2. The tools of Section 2.6 do not apply to $N_1$. Theorems 2.6.6 and 2.6.8 and Proposition 2.6.13 need a tame or a separably tame base. Proposition 2.6.24 needs a henselian and algebraically maximal base, and $N_1$ need not be algebraically maximal (Proposition 4.4.5 and Remark 9.6.8). So Proposition 2.6.24 is not a test for T5-HR over $N_1$.
3. Problem 2.6.20 asks for local uniformization without an extension of the function field. It is open in positive characteristic for the transcendence degree $4$ and more. T5-R with $m = 2$ is a case of it in the transcendence degree $4$: M($F$) gives local uniformization of $\nu$ on $F$ (Lemma 3.45.6). The finite extensions of [KK09] are not immediate in general and do not lie in $F^h$, so Question 3.59.15 does not bring their uniformization down to $F$. The extensions in the work of Temkin are purely inseparable, and a purely inseparable extension of $F$ meets the separable extension $F^h$ only in $F$. So neither route gives a descent inside $F^h$.
4. Problem 2.6.21 is the purely inseparable descent over $K_0$. The step of Example 9.6.19 is purely inseparable over $N_2$, and $F(\theta)$ is purely inseparable of degree $p$ over $F$, because $\theta^p = a \in F$ and $\theta \notin N_2$. We do not claim M($k(x, \theta, t_2)$) or M($F(\theta)$) from Example 9.6.19, and a descent from $F(\theta)$ to $F$ would be a second level form of Problem 2.6.21.

This statement is not in Lean.

### The open part of T5-R in Lean

The Lean work on Target T5 reduces T5-R to one statement. Box C1 (Lemma 9.2.8), Corollaries P' and P'' of the plan (Corollaries 9.4.21 and 9.4.22), the descent of Corollary 9.4.23, the Krasner steps G1 to G6 of the plan, among them Krasner's lemma over a henselian field (box G3, Lemma 9.5.27) and the property M of the field $k(x, \eta)$ of condition H2 (box G4, Theorem 3.59.14, part 4), and box G7 (Theorem 9.5.28 and Corollary 9.5.29) are proved in Lean. What remains is the weak form (SLE$_w$) of the statement SLE (Section 9.5): in the data of Target T5 with $\lambda_1 < \infty$ and $t_2$ of algebraic type over $E$, an exchange pair exists (Definition 9.4.19).

**Corollary 9.7.12 (the open part of T5-R is one statement).** If (SLE$_w$) holds for each field of the data of Target T5, then T5-R holds. Let $F$ be a field of cell 4 with no exchange pair. If $F$ is not in the class (O) of Definition 9.10.15, then M($F$) holds. On (O) the property M is open: we do not know whether M holds on each field of (O), or whether (O) is empty (Question 9.10.17). No field of (O) has an exchange pair (Proposition 9.46.1). On the part of (O) with $F \not\subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, M fails for each field (Corollary 9.46.3), so there the open question is whether this part is empty.

Status: a result of this project, with the cited input of Corollaries 9.4.23 and 9.5.26, of Theorem 9.10.16, part 1, and of Proposition 9.46.1 and Corollary 9.46.3. The first sentence is conditional on (SLE$_w$), which is false (Corollary 9.79.6). So it does not prove T5-R.

Lean: `Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange`, tamnd/singularity-lean#823, for the first sentence. The hypothesis is `Singularity.T5Assembly.SecondLevelExchange` (box G8 of the plan). It is not proved, and it is false: Lean refutes it under one named hypothesis, `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, which is Theorem 9.4.10, part A4 (`Singularity.T5Unconditional.ExchangeFailure.not_secondLevelExchange`, see Corollary 9.79.6).

*Proof.* The first sentence is Corollary 9.5.26. For the rest, let $F$ be a field of cell 4. Cell 4 needs $\lambda_1 < \infty$ (Section 9.1), and $t_2$ is of algebraic type over $E$. If an exchange pair exists for $F$, then Corollary 9.4.23 gives M($F$). Assume that no exchange pair exists. If $F$ is not in (O), then Theorem 9.10.16, part 1, gives M($F$). If $F$ is in (O), then no case of Theorem 9.7.2 applies (Theorem 9.10.16, part 2), and Question 9.10.17 and Theorem 9.11.17 describe what is missing. On the part of (O) with $\tau(F) = 2$, M($F$) fails for each field (Remark 9.19.1), so there the open question is whether this part is empty. More generally, M($F$) fails for each field of (O) with $F \not\subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ (Corollary 9.46.3), and no field of (O) has an exchange pair (Proposition 9.46.1). The last sentence of the statement records this state, and it claims no theorem. $\square$

So the questions of this section on T5-R are now questions on (SLE$_w$). Each of them asks for an exchange pair, or for a descent where no exchange pair is known. In the Lean plan (SLE$_w$) is box G8, and the Krasner steps G1 to G6 lie below it. These six steps are proved in Lean (tamnd/singularity-lean#886, #898 and #921). Among them are box G3, Krasner's lemma over $F^h$ (Lemma 9.5.27), and box G4, the property M of $k(x, \eta)$ in the main case of Setting S (Theorem 3.59.14, part 4, `Singularity.T5SettingSMain.hasPropertyM_adjoin_root_secondLevel`). Box G7, the class where the first exchange of a root stops, is proved on paper and in Lean with no hypothesis (Theorem 9.5.28 and Corollary 9.5.29, tamnd/singularity-lean#865). In this class an exchange pair exists and M($F$) holds. Box G8 is not proved: we do not know that the alternating exchange stops, and the gap case and the failure of (K) are not treated. Section 9.79 later shows that box G8 is false, at the field $F_{ex}$ of Theorem 9.71.8 (Corollary 9.79.6). T5-HR (boxes H1 to H8 of the plan) does not depend on (SLE$_w$), and it stays open. So Target T5 is not proved, and $\mathrm{Res}(p, 4)$ stays open.

### Dimension four

The first open dimension is $\operatorname{trdeg}_kF = 4$, that is $m = 2$. For $m = 1$ the data force $\lambda_1 = \lambda_2 = \infty$, and T5-R is empty (Theorem 9.2.4). For $m = 2$ the account is this.

| Part | Status for $m = 2$ | Where |
|---|---|---|
| cell 1, $\lambda_1 = \infty$ | proved | Proposition 9.2.1 |
| cell 2, transcendental type | proved | Theorem 9.3.3 |
| cell 3, a good pair of generators | proved | Corollary 3.59.11, Theorem 3.59.13 |
| cell 4, a good pair in the henselization | proved | Proposition 9.7.1 |
| cell 4, descent with a finite distance to $B^{ac}$ | proved | Theorem P (Theorem 9.4.6) |
| cell 4, inside the closure of one $K_0(V)$ | proved | Theorem 3.57.5, Corollary 3.57.6 |
| cell 4, the finite gap; the descents from the H2 field | proved | Sections 9.4 and 9.5 |
| Question 3.59.23 | proved for each $z$ (Corollary 9.31.8, part 3); (Q-a) is empty (Corollary 9.20.20), and (Q-b) is empty (Corollary 9.31.8, part 1), so Questions 9.7.7 and 9.7.8 are vacuous | Corollaries 9.20.19, 9.20.20 and 9.31.8, Questions 9.7.7, 9.7.8, 9.20.33 |
| cell 4, $F$ algebraic over the closure $L_u$ of one $K_0(u)$, separable or not | proved | Theorem 9.10.9 |
| cell 4 outside the class (O) | proved; M on (O) is open | Theorem 9.10.16, Question 9.10.17 |
| cell 4 with an exchange pair | proved; in Lean too | Corollary 9.4.23 |
| cell 4 where the first exchange stops (box G7) | proved; in Lean too | Theorem 9.5.28, Corollary 9.5.29 |
| cell 4 in the main case of Setting S, M of the field $k(x, \eta)$ of condition H2 (box G4) | proved; in Lean too | Theorem 3.59.14, part 4 |
| cell 4 in the class (O) | open; cell 4 reduces to (O); T5-R follows from (SLE$_w$) alone, in Lean too, but (SLE$_w$) is false (Corollary 9.79.6) | Theorem 9.10.16, Question 9.10.17, Theorem 9.11.17, Corollary 9.7.12 |
| T5-HR | proved for the steps of Proposition 9.6.10, for Example 9.6.19, and for the steps of Propositions 3.60.17 and 3.60.24; open in general | Section 9.6 |

The chapter does not prove T5-R for $m = 2$, and it does not prove T5-HR for $m = 2$. It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove the open problem $\mathrm{Res}(p, 4)$ of this volume.

### Exercises

1. Show that cell 2 is the case $(u, v) = (t_1, t_2)$ of Proposition 9.7.1, and that cell 3 is the case where $u$ and $v$ generate $F$ over $K_0$. Hint: in cell 2, $\lambda_2 = \infty$ means that $t_2$ is dense over $E$ (Proposition 9.2.3).
2. Prove Lemma 9.7.3, part 3, for side 2. Show that the number of moves on side 1 equals $\log_p[A(U_0) : N(U_0)]$ only if each move has the degree $p$ and the tower ends at $N(U) = A(U_0)$.
3. In Test 2, check the identity $(t_2^2 + t_2) + t_1 = z^2 + z$, and compute $\nu(t_1)$ from $\nu(\vartheta) < -1$. Hint: $\nu(\vartheta^2 + \vartheta) = 2\nu(\vartheta)$ because $\nu(\vartheta) < 0$.
4. Let $V$ be as in (NAM), and assume that $h(k(x, V))$ has a proper finite separable immediate extension $h(k(x, V))(a)$. Use Theorem 4.1.2 to find $V'$ with $h(k(x, V))(a) = h(k(x, V'))$ and $\operatorname{dist}(V', K_0) < \infty$, so that (NAM) applies again to $V'$. Hint: apply Theorem 4.1.2, part 1, to $t = V$ and $F = k(x, V, a)$.
5. Show that $N_1$ is not perfect and not separably tame. Hint: Lemma 3.60.3 and Example 2.6.14, part 2.
6. In Remark 9.7.11, part 3, show that a purely inseparable extension $F''$ of $F$ satisfies $F'' \cap F^h = F$. Hint: an element of $F^h$ is separable over $F$.

### What this section does not prove

- It does not prove T5-R in cell 4, and it does not prove any of Questions 9.7.4 to 9.7.10. Later sections show that Questions 9.7.7 and 9.7.8 are vacuous and answer Question 9.7.10, part 4 (Corollaries 9.20.20 and 9.31.8).
- It does not prove (SLE$_w$). Corollary 9.7.12 is conditional on it. Boxes G1 to G7 are proved in Lean, with box G4 as Theorem 3.59.14, part 4, and box G7 as Corollary 9.5.29. Box G8 is not proved, and it is false (Corollary 9.79.6).
- It does not prove T5-HR in any cell beyond the cases of Section 9.6 and Section 3.60.
- It does not prove (FIN) or (NAM), and it does not construct data in cell 4 with an infinite relative degree. Section 9.71 constructs such data, and Section 9.81 records that (FIN) and (NAM) have the answer no.
- It does not decide whether the gap can be infinite (Question 9.7.5).
- It does not prove Question 3.59.15 or Question 3.59.23. Corollary 9.31.8, part 3, answers Question 3.59.23.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Proposition 9.7.1 is a result of this project, with the cited input of Propositions 9.3.2 and 3.59.25. Its proof in this section has not had an outside reading.
- Theorem 9.7.2 is a summary. Its cases are proved in Sections 9.2 to 9.5, 3.57 and 3.59.
- Lemma 9.7.3, parts 1 to 3, is elementary. Part 4 rests on the result of Sections 9.4 and 9.5 on the henselization.
- Questions 9.7.4, 9.7.5, 9.7.6 and 9.7.9 and parts 1 to 3 of Question 9.7.10 are open. Questions 9.7.7 and 9.7.8 are vacuous (Corollaries 9.20.20 and 9.31.8, part 1). Question 9.7.10, part 4, has the answer yes (Corollary 9.31.8, part 3).
- Remark 9.7.11 compares this chapter with the problems of Section 2.6. It proves no new theorem.
- Corollary 9.7.12, first sentence, is conditional on (SLE$_w$), which is false (Corollary 9.79.6). The rest uses Theorem 9.10.16, part 1. The first sentence is in Lean as `Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange` (tamnd/singularity-lean#823).
- Box G7 is proved in Section 9.5 (Theorem 9.5.28 and Corollary 9.5.29), and in Lean as `Singularity.T5OneStep.secondLevelExchangeOneStep_holds` and `Singularity.T5OneStep.hasPropertyM_of_oneStepCase_holds` (tamnd/singularity-lean#865). It does not give (SLE$_w$).
- No other statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The list of this section comes from two rounds of research notes on Target T5. The second round answered the question Q$^h$ of the first round, and it reduced the step of algebraic type to the questions on the relative degrees, the gap and the root in the henselization. The part of the statement about the henselization that concerns elements $w$ transcendental over $B$ is due to Kuhlmann and Vlahu: it is [KV, Lemmas 10.2 and 10.6, with Corollary 8.3], applied with $K = B$. The hypothesis of [KV, (10.1)] that $B(\eta)/B$ is immediate holds automatically, because the type of $\eta$ is transcendental ([KV, Theorem 6.1], Lemma 3.58.4, part 3). So an earlier claim of the research notes, that their proof does not need the immediacy, has no content. The parts that the research notes add are the statements on the elements of $h(B(\eta))$ that are algebraic over $B$, and the relative algebraic closedness of $h(B)$ in $h(B(\eta))$. The dehenselization in the consequence after Proposition 9.7.1 is [KV, Theorem 11.1] with $K = B$. Its hypotheses hold: $F/B$ is a function field of transcendence degree one, and it is immediate because $F$ lies in $h(B(\eta))$, which is immediate over $B$. The research notes give a second proof through the perturbation lemma of Section 9.4. Pseudo Cauchy sequences and their two types are due to Kaplansky [Kap42]. The open problems (HR) and (LU) of Kuhlmann are in [Kuh-def], and Section 2.6 quotes them as Problems 2.6.19 and 2.6.20. Henselian rationality over tame bases is in [Kuh10] and the later parts of that series. A first round remark tied the gap to Example 2.6.14; that remark is wrong, and this section does not use it. Example 2.6.14 is used here only for the fact that $N_1$ is not separably tame.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their types.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: for comparison in Remark 9.7.11; its extensions do not lie in $F^h$.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Lemmas 10.2 and 10.6, Corollary 8.3 and Theorems 6.1 and 11.1. They give the part of the statement on the henselization that concerns transcendental elements, and the dehenselization.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2.
- [Kuh-def] F.-V. Kuhlmann, The defect, arXiv 1004.2135. Used: the open problems (HR) and (LU), through Problems 2.6.19 and 2.6.20.
