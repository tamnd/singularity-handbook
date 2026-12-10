---
title: "The implicit constant field and the finiteness question"
nodes: []
sources: [Kap42, Kuh10, Kuh10b, Kuh10c, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The implicit constant field and the finiteness question

Section 9.15 reduces the discontinuous part of (O) to the finiteness FIN of Question 9.7.4 at $U = k(x, t_2)$, and it ends with FIN on (O1) as the next target (Question 9.15.21). This section studies FIN through the implicit constant field of $U(t_1)/U$, in the sense of Kuhlmann [Kuh10c] and Dutta [Du22]. We prove four main facts. First, the separable algebraic part $S_L$ of $\hat F$ over $L = L_{t_2}$ is $L \cdot A(U)$, and $[S_L : L] = [A(U) : N(U)]$. This needs no hypothesis on $t_1$ and no result of [Du] (Theorem 9.16.2). So Proposition 9.11.14, parts 4 and 5, and Corollary 9.15.18 no longer depend on [Du, Proposition 1.5] (Corollary 9.16.4). Second, FIN holds if and only if the closure of $S_L$ is algebraic over $L$ (Theorem 9.16.8). Third, FIN reduces in one direction to a finiteness over the perfect field $K^*$, the perfect hull of the absolute ramification field of $N(U)$. If $t_1$ is as close to $K^*$ as to $U^{ac}$, then $A(U) = N(U)$ (Theorem 9.16.18). Fourth, FIN can fail at a field $k(x, u)$ for some data if and only if $h(k(x, u))$ has an infinite chain of finite separable immediate extensions. Such data have the shape of (O1-K) after the swap of the generators (Proposition 9.16.24).

The section does not prove FIN on any part of (O), and it gives no field where FIN fails. It ends with an updated map of cell 4 and with FIN on the continuous part of (O) as the next target (Question 9.16.27).

Most proofs are short. They use Krasner's lemma, the theorem of Lang on Galois extensions and linear disjointness [Lan02, Chapter VI, Theorem 1.12], the approximation types of Kaplansky [Kap42], and one lemma of Kuhlmann on pure extensions [Kuh10c, Lemma 3.7]. Each statement that uses a result from outside the handbook says so.

### Setting

We keep the data of Target T5 with $\lambda_2 < \infty$, the data of T5-R, and the notation of Sections 9.8 and 9.10 to 9.15: the big field $\mathbb{M}$, which is complete and algebraically closed, the closures $\operatorname{cl}(S)$ and $L_u$ (Definition 9.8.1), the invariant $\tau(F)$, condition (C), the class (O) and its parts (O2), (O1-K), (O1-W), (O1), (O1-W, disc) and (O1-W, cont) (Theorem 9.11.17 and Section 9.13), the derivations $\partial_1$ and $\partial_2$, and the number $\kappa_B(a)$ of Section 9.11. Henselizations of subfields of $\hat F$ are taken in $\hat F$. Henselizations of other subfields of $\mathbb{M}$ are taken in $\mathbb{M}$, which is complete, hence henselian. By Theorem 4.2.11, part 1, the henselization in $\mathbb{M}$ of a subfield of $\hat F$ lies in $\hat F$, so the two choices agree. For $y \in \mathbb{M}$ and a set $S \subseteq \mathbb{M}$ we put $\operatorname{dist}(y, S) = \sup_{s \in S}\nu(y - s)$, as in Section 9.1. For a field $B \subseteq \mathbb{M}$ we write $\hat B$ for the closure of $B$ in $\mathbb{M}$. It is a completion of $B$. We say that $y$ is *dense* over $B$ if $y \in \hat B$, that is, $\operatorname{dist}(y, B) = \infty$. We do not write $\operatorname{cl}(B)$ for $\hat B$, because $\operatorname{cl}(B)$ is the closure of $K_0(B)^{ac}$.

*The fields.* Put $U = k(x, t_2) = K_0(t_2)$ and $L = L_{t_2} = \hat U$. As in Section 9.11, $N(U) = h(U)$, $A(U)$ is the set of elements of $F^h$ that are algebraic over $U$, and $S_L$ is the set of elements of $\hat F$ that are separable algebraic over $L$. We write $\hat S_L$ for the closure of $S_L$. It lies in $\hat F$. The field $L$ is complete, hence henselian, so $N(U) \subseteq L$ (Theorem 4.2.11, part 1). We write $U^{ac}$ for the algebraic closure of $U$ in $\mathbb{M}$. Its value group is the divisible hull $\mathbb{Q} \otimes \Gamma$ of $\Gamma$, and its residue field is $k$.

*The tame and perfect hull.* Let $U^r$ be the absolute ramification field of the henselian field $N(U)$. It is the fixed field of the ramification group in the absolute Galois group of $N(U)$, and we take it inside $\mathbb{M}$. Let $K^* = (U^r)^{1/p^\infty}$ be its perfect hull in $\mathbb{M}$. Put $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$ and $\delta^* = \operatorname{dist}(t_1, K^*)$. Since $K^* \subseteq U^{ac}$, we have $\delta^* \le \delta^{ac}$.

*Three standard facts.* We use three facts of valuation theory. We give the proofs, and we do not claim them as results of the project.

*Fact A (separable closedness in the completion).* Let $H \subseteq \mathbb{M}$ be a henselian field. Then each $b \in \hat H$ that is separable algebraic over $H$ lies in $H$. Indeed, if $b \notin H$, then $\kappa_H(b)$ is a real number. Choose $c \in H$ with $\nu(b - c) > \kappa_H(b)$. Krasner's lemma (Theorem 4.2.9) over $H$ gives $b \in H$, a contradiction. This is the argument of the proof of Lemma 9.11.13.

*Fact B (continuity of roots).* Let $P$ be monic of degree $n$ over a subfield of $\mathbb{M}$, let $s$ be a root of $P$, and let $g$ be monic of degree $n$ such that each coefficient of $g - P$ has value at least $N$. Then some root $s'$ of $g$ has $\nu(s - s') \ge (N + n\min(0, \nu(s)))/n$. Indeed, $g(s) = g(s) - P(s)$ is a sum of terms $c_js^j$ with $j < n$ and $\nu(c_j) \ge N$, so $\nu(g(s)) \ge N + n\min(0, \nu(s))$. Also $g(s) = \prod_j(s - s'_j)$ over the roots $s'_j$ of $g$, so some factor has value at least $\nu(g(s))/n$. The bound tends to $\infty$ with $N$.

*Fact C (no best approximation in an immediate extension).* Let $B \subseteq \mathbb{M}$ be a field, and let $y \in \mathbb{M} \setminus B$ with $B(y)/B$ immediate. Then the set $\nu(y - B)$ has no largest element. Indeed, let $\gamma = \nu(y - c)$ with $c \in B$. Then $\gamma$ lies in the value group of $B(y)$, which is $\nu(B^\times)$. Take $d \in B$ with $\nu(d) = -\gamma$. The residue of $d(y - c)$ lies in the residue field of $B(y)$, which is the residue field of $B$. So there is $b \in B$ with $\nu(d(y - c) - b) > 0$, and then $\nu(y - (c + b/d)) > \gamma$. This is the argument of [Kuh10c, Lemma 3.6] and of Kaplansky [Kap42]. We use Fact C in three cases. (a) $K_0 \subseteq B \subseteq \hat F$ and $y \in \hat F$: both fields have the value group $\Gamma$ and the residue field $k$. (b) $B = U^{ac}$ and $y = t_1$: the field $U^{ac}(t_1)$ is algebraic over $F$, so its value group lies in $\mathbb{Q} \otimes \Gamma$ and its residue field is $k$. These are the value group and the residue field of $U^{ac}$. (c) $B = K^*$ and $y = t_1 \notin K^*$, by Theorem 9.16.18, part 1.

*Approximation types.* We use Definition 3.58.2. The approximation type of $y$ over $B$ fixes the value of $f \in B[X]$ if there is $\gamma \in \nu(y - B)$ such that $\nu(f(c))$ is the same for all $c$ in the ball $\{c \in B : \nu(y - c) \ge \gamma\}$. It is transcendental if $\nu(y - B)$ has no largest element and it fixes the value of each $f$. It is algebraic if $\nu(y - B)$ has no largest element and it does not fix the value of some $f$. A dense element satisfies the words of the definition of transcendental type. As in the Setting of Section 9.7, we treat dense elements apart. So when we say that $y$ has transcendental type over $B$, we also assume that $y \notin \hat B$.

We use these results of other sections by number.

- Theorem 3.1.4 (Ostrowski).
- Theorem 4.2.5 (algebraic maximality of $K_0^h$) and the text after it ($K_0^h$ is defectless), Theorem 4.2.6 (Kaplansky), Theorem 4.2.9 (Krasner's lemma) and Theorem 4.2.11 (henselization).
- Definition 3.58.2 (approximation types) and Lemma 3.58.4 (pseudo Cauchy sequences and approximation types).
- Theorem 9.4.6, Propositions 9.5.5 and 9.5.11 to 9.5.13, Examples 9.5.23 and 9.5.24, Lemma 9.7.3 and Question 9.7.4 (FIN and NAM).
- Definition 9.8.1, Proposition 9.8.6, Theorem 9.8.15 (the field $F_*$), Question 9.8.17 and Proposition 9.8.25.
- Definition 9.10.15 and Theorem 9.10.16, part 3.
- Lemma 9.11.2, Theorem 9.11.3, part 1, Corollary 9.11.6, parts 1 and 3, Theorem 9.11.10, Lemma 9.11.11, part 1, Lemmas 9.11.12 and 9.11.13, Proposition 9.11.14, Theorem 9.11.17 and Questions 9.11.18 to 9.11.20.
- Corollary 9.12.3, parts 1 and 3, and Theorem 9.12.7.
- Theorem 9.13.1 and Corollary 9.13.11, parts 1 and 2.
- Corollary 9.14.4, Lemma 9.14.11, part 3, Remark 9.14.12, part 1, and Theorem 9.14.16.
- Corollaries 9.15.9, 9.15.10 and 9.15.18, and Question 9.15.21 with the strategy after it.

### The separable part of the completion

Section 9.11 compares $S_L$ with $A(U)$ through [Du, Proposition 1.5], and it needs $t_1$ transcendental over $L$. Here we compare them directly. The tools are Krasner's lemma, Facts A and B, and one theorem of Galois theory.

**Lemma 9.16.1 (Galois closures and linear disjointness).** Let $\Omega$ be a field, and let $K \subseteq E$ and $K \subseteq G$ be subfields of $\Omega$.

1. Let $G/K$ be finite and Galois. Then $GE/E$ is Galois, and $[GE : E] = [G : G \cap E]$.
2. Let $K$ be separably closed in $E$, that is, each element of $E$ that is separable algebraic over $K$ lies in $K$. Let $A \subseteq \Omega$ be a separable algebraic extension of $K$. Then $A$ and $E$ are linearly disjoint over $K$: each finite subset of $A$ that is linearly independent over $K$ stays linearly independent over $E$. In particular $[AE : E] = [A : K]$, in the sense that both degrees are infinite or both are finite and equal.

Status: standard. Part 1 is [Lan02, Chapter VI, Theorem 1.12]. We give the short proof of part 2.

This statement is not in Lean.

*Proof.* (1) This is [Lan02, Chapter VI, Theorem 1.12].

(2) First let $A$ be finite over $K$. Let $G$ be the Galois closure of $A$ over $K$ in $\Omega$. It is finite and Galois over $K$, because $A/K$ is separable. The field $G \cap E$ lies in $E$ and is separable algebraic over $K$, so $G \cap E = K$. By part 1, $[GE : E] = [G : K]$. A basis of $G$ over $K$ spans $GE = E[G]$ over $E$. Its number of elements is $[GE : E]$, so it is linearly independent over $E$. Each finite subset of $G$ that is linearly independent over $K$ extends to such a basis, so it stays independent over $E$. This holds in particular for subsets of $A$, so $[AE : E] = [A : K]$. In general, a finite subset of $A$ lies in a finite subextension of $A/K$, and the degree $[AE : E]$ is the supremum of the degrees $[A'E : E] = [A' : K]$ over the finite subextensions $A'$. $\square$

**Theorem 9.16.2 (the separable part of $\hat F$ over $L$).** Assume the data of T5-R, and put $U = k(x, t_2)$ and $L = L_{t_2}$.

1. $A(U)$ is separable over $N(U)$.
2. $S_L = L \cdot A(U)$.
3. $A(U)$ and $L$ are linearly disjoint over $N(U)$. So $[S_L : L] = [A(U) : N(U)]$, in the sense of Lemma 9.16.1, part 2.

Status: a result of this project. It needs no hypothesis on $t_1$ over $L$, and it does not use [Du]. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean. For the field $F_{ex}$ of the Lean form of Setting 9.71.6, two parts of it are named statements, which are not proved (tamnd/singularity-lean#1203): part 1 is `Singularity.T5ExchangeFailureHahn.AlgebraicPartSeparable`, and the first claim of part 3 is `Singularity.T5ExchangeFailureHahn.AlgebraicPartLinearDisjoint`, in the form that a family of elements of $A(U)$ that is linearly independent over $N(U)$ stays linearly independent over $L$. `Singularity.T5ExchangeFailureHahn.separablePartDegree_of` proves from these two the consequence of part 3 that the Lean proof of Theorem 9.71.9, part 4, uses: if $[A(U) : N(U)] = \infty$, then $L \cdot A(U)$ is infinite over $L$ (the named statement `Singularity.T5ExchangeFailureHahn.SeparablePartDegree`, tamnd/singularity-lean#1197). `AlgebraicPartSeparable` and `AlgebraicPartLinearDisjoint` are two of the four named statements on which the Lean proof that $F_{ex}$ exists rests (see the Lean line of Theorem 9.71.8).

*Proof.* (1) The element $t_1$ is transcendental over $U$, so $F = U(t_1)$ is purely transcendental over $U$, hence separable over $U$. The extension $F^h/F$ is separable algebraic. By the transitivity of separability [Lan02, Chapter VIII, Section 4], $F^h/U$ is separable. So each element of $F^h$ that is algebraic over $U$ is separable algebraic over $U$, hence over $N(U)$.

(2) Each element of $A(U)$ lies in $F^h \subseteq \hat F$ and is separable algebraic over $U \subseteq L$. So $L \cdot A(U) \subseteq S_L$. Conversely, let $s \in S_L \setminus L$, and let $P$ be its minimal polynomial over $L$, of degree $n$. Then $\kappa_L(s)$ is a real number. The polynomial $P$ is separable, so its discriminant is not $0$. The discriminant is a polynomial in the coefficients, and $U$ is dense in $L$. So we can choose a monic $g \in U[X]$ of degree $n$ whose coefficients are so close to those of $P$ that $g$ has a nonzero discriminant and, by Fact B, a root $s'$ with $\nu(s - s') > \kappa_L(s)$. The field $L(s')$ is finite over $L$, so it is henselian (Theorem 4.2.11, part 4). The conjugates of $s$ over $L(s')$ are among its conjugates over $L$. So Krasner's lemma (Theorem 4.2.9) over $L(s')$ gives $s \in L(s')$. Since $[L(s') : L] \le n = [L(s) : L]$, we get $L(s') = L(s)$, and $s' \in L(s) \subseteq \hat F$. The element $s'$ is a root of the separable polynomial $g$ over $U$, so it is separable algebraic over $F^h$. The field $F^h$ is henselian and dense in $\hat F$. By Fact A, $s' \in F^h$. So $s' \in A(U)$, and $s \in L(s') \subseteq L \cdot A(U)$.

(3) The field $N(U)$ is henselian, and its closure is $L$. By Fact A, $N(U)$ is separably closed in $L$. By part 1, $A(U)$ is separable algebraic over $N(U)$. Lemma 9.16.1, part 2, gives the linear disjointness and $[L \cdot A(U) : L] = [A(U) : N(U)]$. Part 2 finishes the proof. $\square$

If $t_1$ is transcendental over $L$, then Lemma 9.11.13 gives $S_L = \operatorname{IC}(L(t_1)/L)$. So part 2 says $\operatorname{IC}(L(t_1)/L) = L \cdot \operatorname{IC}(U(t_1)/U)$, which is the conclusion of [Du, Proposition 1.5] in our case. Part 1 uses the shape $F = U(t_1)$. The next example shows that it can fail for other fields $U$.

**Example 9.16.3 (an inseparable implicit constant).** Let $F$ lie in cell 4 with $\lambda_1 < \infty$, and put $U_1 = k(x, t_1^p)$. It is a subfield of $F^h$, finitely generated of transcendence degree one over $K_0$, so $A(U_1)$ and $N(U_1)$ are defined (Lemma 9.7.3).

1. $\operatorname{dist}(t_1^p, K_0) < \infty$. So $U_1$ is a field $k(x, u)$ of the kind in Question 9.7.4, part 1.
2. $t_1 \in A(U_1)$, and $t_1$ is purely inseparable of degree $p$ over $N(U_1)$. So $A(U_1)/N(U_1)$ is not separable.

Status: a direct computation, with the cited input of Proposition 9.8.25.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.8.25, $t_1 \notin \operatorname{cl}(\emptyset)$, the closure of $K_0^{ac}$. So $\delta_0 = \operatorname{dist}(t_1, K_0^{ac})$ is finite. For $c \in K_0$ let $c^{1/p}$ be its $p$-th root in $\mathbb{M}$. Then $t_1^p - c = (t_1 - c^{1/p})^p$, so $\nu(t_1^p - c) = p\nu(t_1 - c^{1/p}) \le p\delta_0$.

(2) The element $t_1$ lies in $F \subseteq F^h$ and is a root of $X^p - t_1^p \in U_1[X]$, so $t_1 \in A(U_1)$. The element $t_1$ is transcendental over $K_0$, so $t_1 \notin K_0(t_1^p) = U_1$. The extension $N(U_1)/U_1$ is separable algebraic (Theorem 4.2.11), and $t_1$ is purely inseparable over $U_1$. So $t_1 \notin N(U_1)$. Then $X^p - t_1^p = (X - t_1)^p$ is irreducible over $N(U_1)$, because each monic factor of it is $(X - t_1)^j$, and the coefficient $-jt_1$ of $X^{j-1}$ is not in $N(U_1)$ for $0 < j < p$. $\square$

**Corollary 9.16.4 (the results that depended on [Du]).**

1. Proposition 9.11.14, part 4, holds without its hypothesis on $t_1$ and without [Du, Proposition 1.5], with equality: $S_L = L \cdot A(U)$ and $[S_L : L] = [A(U) : N(U)]$. Proposition 9.11.14, part 5, holds without [Du, Proposition 1.5]. So the claims of Theorem 9.11.17 and of Question 9.11.19 that were stated relative to [Du, Proposition 1.5] hold with no outside input. In particular FIN fails at $k(x, t_2)$ on (O1-K).
2. Corollary 9.15.18 does not depend on [Du, Proposition 1.5]. At $\delta(F) = 1$ it holds with no outside input.
3. Parts 1 and 2 of Question 9.15.21 are equivalent.

Status: a result of this project. Parts 1 and 3 need no outside input. Part 2 holds at $\delta(F) = 1$ with no outside input, by Corollary 9.103.11. At $\delta(F) = 2$ Corollary 9.15.18 is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that its old proof used. The old form of part 2 said that Corollary 9.15.18 holds relative to [KT18, Lemma 2.4] at every $\delta$. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The first claim is Theorem 9.16.2. The proof of Proposition 9.11.14, part 5, uses part 4 only in the form $[S_L : L] \le [A(U) : N(U)]$, and Theorem 9.16.2 gives this. The claims of Theorem 9.11.17 and Question 9.11.19 that used [Du, Proposition 1.5] used it only through Proposition 9.11.14, parts 4 and 5. On (O1-K), Proposition 9.11.14, part 3, gives $[S_L : L] = \infty$, so $[A(U) : N(U)] = \infty$.

(2) The proof of Corollary 9.15.18, part 1, uses [Du, Proposition 1.5] only through Proposition 9.11.14, part 4. Replace this step by Theorem 9.16.2, part 3. At $\delta(F) = 1$ the density step of that proof is Corollary 9.103.11, which needs no outside input. Parts 2 to 4 of Corollary 9.15.18 follow from part 1 as before.

(3) This is Theorem 9.16.2, part 3. $\square$

### Other generators, countable dimension and a Baire criterion

Theorem 9.16.2 moves FIN from $U$ to the complete field $L$. In this part we give three more forms of FIN. The first form lets us replace $t_1$ by another transcendental element of $F^h$. The second form says that FIN fails exactly when the closure of $S_L$ is transcendental over $L$. The third form adds the derivation $\partial_1$ when it is continuous.

**Definition 9.16.5 (implicit constant field).** Let $K \subseteq \mathbb{M}$ be a field, and let $X \in \mathbb{M}$ be transcendental over $K$. The *implicit constant field* of $K(X)/K$ is
$$\operatorname{IC}(K(X)/K) = K^{ac} \cap K(X)^h,$$
where $K^{ac}$ is the algebraic closure of $K$ in $\mathbb{M}$, and $K(X)^h$ is the henselization in $\mathbb{M}$. It contains $K^h$.

This is the definition of [Kuh10c] and [Du22], for the valuation of $\mathbb{M}$. It agrees with the use in Section 9.11. By the Setting, $\operatorname{IC}(U(t_1)/U) = U^{ac} \cap F^h = A(U)$.

**Proposition 9.16.6 (independence of the generator).** Assume the data of T5-R. Let $Y \in F^h$ be transcendental over $U$, and put $A_Y = \operatorname{IC}(U(Y)/U)$. Then $N(U) \subseteq A_Y \subseteq A(U)$, the field $F^h$ is finite over $U(Y)^h$, and
$$[A(U) : A_Y] \le [F^h : U(Y)^h] < \infty.$$
So FIN holds at $U$ if and only if $[A_Y : N(U)] < \infty$, for one such $Y$ or for each such $Y$.

Status: a result of this project, with the cited input of Theorem 4.2.11. It is the bound of Dutta and Ghosh [DG, Proposition 8.6] without their hypothesis that the base is perfect. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $U(Y)$ lies in the henselian field $F^h$, so $U(Y)^h \subseteq F^h$ by Theorem 4.2.11, part 1, and $A_Y \subseteq A(U)$. Also $N(U) \subseteq U(Y)^h$, and $N(U)$ is algebraic over $U$, so $N(U) \subseteq A_Y$. The field $F^h$ has transcendence degree one over $U$, so $t_1$ is algebraic over $U(Y)$. The field $U(Y)^h(t_1)$ is finite over a henselian field, so it is henselian (Theorem 4.2.11, part 4). It contains $F = U(t_1)$, so it contains $F^h$. Since $U(Y)^h(t_1) \subseteq F^h$, we get $F^h = U(Y)^h(t_1)$, and $[F^h : U(Y)^h] < \infty$.

The field $A_Y$ is relatively algebraically closed in $U(Y)^h$: an element of $U(Y)^h$ that is algebraic over $A_Y$ is algebraic over $U$, so it lies in $A_Y$. In particular $A_Y$ is separably closed in $U(Y)^h$. By Theorem 9.16.2, part 1, $A(U)$ is separable over $N(U)$, hence over $A_Y$. Lemma 9.16.1, part 2, with $K = A_Y$, $E = U(Y)^h$ and $A = A(U)$, gives $[A(U) \cdot U(Y)^h : U(Y)^h] = [A(U) : A_Y]$. The left side is at most $[F^h : U(Y)^h]$, because $A(U) \cdot U(Y)^h \subseteq F^h$. The last claim follows from $[A(U) : N(U)] = [A(U) : A_Y][A_Y : N(U)]$. $\square$

The proof of [DG, Proposition 8.6] uses the linear disjointness of an algebraic extension with $K(X)^h$ over the relatively algebraically closed field $\operatorname{IC}$. This step needs separability. Over a perfect base it is free. Here Theorem 9.16.2, part 1, gives it. Example 9.16.3 shows that the step can fail for other fields in place of $U$.

**Proposition 9.16.7 (countable dimension).** Assume the data of T5-R. There are $a_1, a_2, \dots \in U^{ac}$ with $A(U) \subseteq N(U)(a_n : n \ge 1)$. So $A(U)$ is the union of an increasing sequence $B_1 \subseteq B_2 \subseteq \dots$ of fields of finite degree over $N(U)$, and $S_L$ is the union of the increasing sequence of fields $S_j = L \cdot B_j$, each of finite degree over $L$.

Status: a result of this project relative to [Du22, Theorem 6.2]. That theorem rests on [Kuh10c, Lemma 3.7]. It comes from the round 11 research notes, and the referee report on them checked it after a repair, which we apply here.

This statement is not in Lean.

*Proof.* The extension $F/U$ is immediate, so it is valuation algebraic in the sense of [Du22]. Dutta's construction in [Du22, Section 5] starts from a cofinal well ordered subset $\{\gamma_\nu\}_{\nu < \lambda}$ of the set $\nu(t_1 - U^{ac}) = \{\nu(t_1 - a) : a \in U^{ac}\}$. By Fact C, case (b), this set has no largest element. It lies in $\mathbb{R}$. So it has a strictly increasing cofinal sequence $(\gamma_n)_{n \ge 1}$, and we can take $\lambda = \omega$. This holds also if $\delta^{ac} = \infty$. The construction gives elements $a_n \in U^{ac}$, and [Du22, Theorem 6.2] gives
$$\operatorname{IC}(U(t_1)/U) \subseteq U(a_n : n \ge 1)^h.$$
The left side is $A(U)$. Let $K'$ be an algebraic extension of $U$ in $\mathbb{M}$. Then $K' \cdot N(U)$ is algebraic over the henselian field $N(U)$, so it is henselian (Theorem 4.2.11, part 4), and it contains $K'$. So $K'^h \subseteq K' \cdot N(U)$ (Theorem 4.2.11, part 1). Conversely $K'^h$ is henselian and contains $U$, so it contains $N(U)$ and $K'$. So $K'^h = K' \cdot N(U)$. With $K' = U(a_n : n \ge 1)$ we get $A(U) \subseteq N(U)(a_n : n \ge 1)$. Put $B_j = A(U) \cap N(U)(a_1, \dots, a_j)$. It is finite over $N(U)$, and $A(U)$ is the union of the $B_j$. By Theorem 9.16.2, part 2, $S_L = L \cdot A(U)$ is the union of the fields $S_j = L \cdot B_j$, and $[S_j : L] \le [B_j : N(U)]$. $\square$

The research notes took Dutta's set to be $\nu(t_1 - U)$. The referee report showed that [Du22, Section 5] uses $\nu(t_1 - U^{ac})$. The bars are lost in the arXiv text, and the introduction of [Du22] fixes an algebraic closure of $K$. The repair costs nothing, because Fact C, case (b), gives the missing step.

**Theorem 9.16.8 (a Baire form of FIN).** Assume the data of T5-R. The following are equivalent.

1. FIN holds at $U$, that is, $[A(U) : N(U)] < \infty$.
2. $[S_L : L] < \infty$.
3. $\hat S_L$ is algebraic over $L$.
4. $S_L$ is closed in $\hat F$.

So if FIN fails at $U$, then $\hat S_L$ is a closed subfield of $\hat F$ that is transcendental over $L$, and its separable algebraic part $S_L$ over $L$ is dense in it.

Status: a result of this project relative to Proposition 9.16.7, hence relative to [Du22, Theorem 6.2]. The equivalence of parts 1 and 2 needs no outside input. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Parts 1 and 2 are equivalent by Theorem 9.16.2, part 3.

(2) gives (4). A vector space of finite dimension over the complete field $L$ is complete [Kuh-book]. So $S_L$ is complete, hence closed.

(4) gives (3). If $S_L$ is closed, then $\hat S_L = S_L$, which is algebraic over $L$.

(3) gives (2). Let $y \in \hat S_L$. It is algebraic over $L$, so $y^{p^e}$ is separable over $L$ for some $e \ge 0$. Also $y^{p^e} \in \hat F$, so $y^{p^e} \in S_L$. By Proposition 9.16.7, $y^{p^e} \in S_j$ for some $j$. So $\hat S_L$ is the union of the countably many sets
$$V_{j,e} = \hat S_L \cap S_j^{1/p^e}, \qquad j \ge 1, \ e \ge 0.$$
The field $S_j$ is finite over $L$, so it is complete. The map $z \mapsto z^{1/p^e}$ is a bijection from $S_j$ onto $S_j^{1/p^e}$, and it multiplies the values of differences by $p^{-e}$. So $S_j^{1/p^e}$ is complete, hence closed in $\mathbb{M}$, and $V_{j,e}$ is closed in $\hat S_L$. Each $V_{j,e}$ is a field that contains $L$, because $L \subseteq S_j \subseteq S_j^{1/p^e}$. The field $\hat S_L$ is closed in the complete field $\mathbb{M}$, so it is a complete metric space. By the theorem of Baire, some $V = V_{j,e}$ contains a ball $\{z \in \hat S_L : \nu(z - y) \ge \gamma\}$ with $y \in V$. Since $V$ is closed under subtraction, $V$ contains the ball $B_\gamma = \{z \in \hat S_L : \nu(z) \ge \gamma\}$. Let $z \in \hat S_L$ be nonzero. Choose $c \in L$ with $\nu(cz) \ge \gamma$. Then $cz \in V$, so $z = c^{-1}(cz) \in V$. So $\hat S_L = V \subseteq S_j^{1/p^e}$. Each $s \in S_L$ is then separable over $S_j$, because it is separable over $L$, and purely inseparable over $S_j$, because $s^{p^e} \in S_j$. So $s \in S_j$. Hence $S_L = S_j$, and $[S_L : L] < \infty$.

The last claim restates the equivalence of parts 1 and 3. The field $S_L$ is dense in $\hat S_L$ by definition. $\square$

This is the argument that shows that $\mathbb{C}_p$ is not algebraic over $\mathbb{Q}_p$.

**Lemma 9.16.9 (the closure of $S_L$ is separably closed in $\hat F$).** Assume the data of T5-R. Each element of $\hat F$ that is separable algebraic over $\hat S_L$ lies in $\hat S_L$.

Status: a result of this project. The proof is elementary. It comes from the round 11 research notes, and the referee report on them checked it.

This statement is not in Lean.

*Proof.* Let $y \in \hat F \setminus \hat S_L$ be separable algebraic over $\hat S_L$, with the minimal polynomial $P$ of degree $n$. The field $\hat S_L$ is complete, hence henselian, and $\kappa_{\hat S_L}(y)$ is a real number. The field $S_L$ is dense in $\hat S_L$. As in the proof of Theorem 9.16.2, part 2, choose a monic $g \in S_L[X]$ of degree $n$ with a nonzero discriminant and a root $y'$ with $\nu(y - y') > \kappa_{\hat S_L}(y)$. Krasner's lemma over the henselian field $\hat S_L(y')$ gives $y \in \hat S_L(y')$, and the degrees give $\hat S_L(y') = \hat S_L(y) \subseteq \hat F$. So $y' \in \hat F$. The element $y'$ is separable algebraic over $S_L$, and $S_L$ is separable algebraic over $L$. So $y'$ is separable algebraic over $L$, and $y' \in S_L$. Then $y \in \hat S_L(y') = \hat S_L$, a contradiction. $\square$

**Proposition 9.16.10 (derivations and the closure of $S_L$).** Assume the data of T5-R. Let $\partial_1$ be bounded with the constant $C$, and let $D$ be its continuous extension to $\hat F$ (Lemma 9.11.2, part 2).

1. $D$ vanishes on $L$, on $S_L$ and on $\hat S_L$. So $\operatorname{dist}(t_1, \hat S_L) \le C$, and $S_L$ is not dense in $\hat F$.
2. The kernel of $D$ is $M_0 = \hat F^p(x, t_2) = \hat F^p \cdot L$. It is a closed subfield of $\hat F$, and $[\hat F : M_0] = p$. So $\hat S_L \subseteq M_0$.
3. Let $y \in \hat S_L \cap F^h$ be transcendental over $U$. Then $t_1$ is algebraic and inseparable over $U(y)$.
4. If FIN fails at $U$, then $L \subsetneq \hat S_L \subseteq M_0 \subsetneq \hat F$, and $\hat S_L$ is transcendental over $L$.

On (O2), Corollary 9.12.3, part 1, gives the constant $C = \delta_1 = \operatorname{dist}(t_1, K_0(t_2)^{ac})$. On (O1-W, cont), a constant $C$ exists by definition.

Status: a result of this project, with the cited input of Lemmas 9.11.2 and 9.11.11 and Theorem 9.11.3. Part 4 is relative to Theorem 9.16.8. It is a quantitative form of the continuity obstruction of Lemma 9.11.12. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The derivation $D$ is continuous and vanishes on $U$, so it vanishes on $L$. Let $s \in S_L$ with the minimal polynomial $P$ over $L$. The coefficients of $P$ lie in the kernel of $D$, so $0 = D(P(s)) = P'(s)Ds$. Since $s$ is separable, $P'(s) \ne 0$, and $Ds = 0$. By continuity $D$ vanishes on $\hat S_L$. Let $s \in \hat S_L$. Then $D(t_1 - s) = 1$, and the bound $\nu(D(t_1 - s)) \ge \nu(t_1 - s) - C$ gives $\nu(t_1 - s) \le C$. A dense subset of $\hat F$ would contain elements $s$ with $\nu(t_1 - s) > C$.

(2) Since $\partial_1$ is continuous, $t_1 \notin M_0$ by Lemma 9.11.11, part 1. As in its proof, Theorem 9.11.3, part 1, gives $\hat F = M_0(t_1)$, and $t_1^p \in M_0$, so $[\hat F : M_0] = p$. The derivation $D$ vanishes on $\hat F^p$, on $x$ and on $t_2$, so $M_0 \subseteq \ker D$. Also $\ker D \ne \hat F$, because $Dt_1 = 1$. An extension of prime degree $p$ has no field strictly between its ends, so $\ker D = M_0$. The field $M_0$ is finite over the complete field $\hat F^p$, so it is complete. It contains $U$, so it contains $L$. So the compositum $\hat F^p \cdot L$ lies in $M_0$. Conversely $\hat F^p \cdot L$ is a field that contains $\hat F^p$, $x$ and $t_2$, so it contains $M_0$. So $M_0 = \hat F^p \cdot L$. Part 1 gives $\hat S_L \subseteq M_0$.

(3) The restriction of $D$ to $F^h$ is a derivation that extends $\partial_1$. The field $F^h$ is separable algebraic over $F$, so this is the unique extension of $\partial_1$ to $F^h$. It vanishes on $U(y)$, because $y \in \hat S_L$. A derivation that vanishes on a field vanishes on each separable algebraic extension of it in its domain. Since $Dt_1 = 1$, the element $t_1$ is not separable algebraic over $U(y)$. It is algebraic over $U(y)$, because $F^h$ has transcendence degree one over $U$.

(4) Theorem 9.16.8 gives that $\hat S_L$ is transcendental over $L$, so $L \ne \hat S_L$. Part 2 gives the rest. $\square$

So on the continuous part of (O), a failure of FIN gives a closed field $\hat S_L$ with five properties. It lies strictly between $L$ and $\hat F$. It is transcendental over $L$. It is separably closed in $\hat F$ (Lemma 9.16.9). Its separable algebraic part over $L$ is dense in it. It lies in the subfield $\hat F^p(x, t_2)$ of index $p$. We know no contradiction among these properties.

### Approximation types and the types of Dutta

The known finiteness results for implicit constant fields need a transcendental approximation type [Kuh10c, Lemma 3.7] or an extension of Type II in the sense of Dutta [DG, Proposition 8.7]. In this part we show that neither holds over $U$ on (O). First we put the criterion for the type into the form of balls of Definition 3.58.2.

**Lemma 9.16.11 (approximation types by distance).** Let $B \subseteq \mathbb{M}$ be a field, and let $y \in \mathbb{M} \setminus B$ be such that $\nu(y - B)$ has no largest element and $\delta = \operatorname{dist}(y, B) < \infty$.

1. The approximation type of $y$ over $B$ is algebraic if and only if some $a \in B^{ac}$ has $\nu(y - a) \ge \delta$.
2. Let $U \subseteq B \subseteq L$, and let $y \notin L$. Then $\nu(y - U) = \nu(y - B) = \nu(y - L)$, and the approximation types of $y$ over $U$, over $B$ and over $L$ are all algebraic or all transcendental.

Status: known in substance. It is the root counting argument of the proof of Proposition 9.5.11, part 1. It comes from the round 11 research notes, and the referee report on them checked it. We write it with balls.

This statement is not in Lean.

*Proof.* Since $\nu(y - B)$ has no largest element, $\nu(y - c) < \delta$ for each $c \in B$.

(1) Let each $a \in B^{ac}$ have $\nu(y - a) < \delta$. Let $f \in B[X]$ be nonzero, and write $f = b\prod_{i=1}^n(X - a_i)$ with $a_i \in B^{ac}$. Choose $\gamma \in \nu(y - B)$ with $\gamma > \nu(y - a_i)$ for each $i$. Let $c \in B$ with $\nu(y - c) \ge \gamma$. Then $\nu(c - a_i) = \nu(y - a_i)$ for each $i$, so $\nu(f(c)) = \nu(b) + \sum_i\nu(y - a_i)$ does not depend on $c$. So the type fixes the value of $f$. This holds for each $f$, so the type is transcendental.

Conversely, let $a \in B^{ac}$ have $\nu(y - a) \ge \delta$. Let $f$ be the minimal polynomial of $a$ over $B$, and write $f = \prod_{i=1}^n(X - a_i)$ with $a_1 = a$. Let $I$ be the set of $i$ with $\nu(y - a_i) < \delta$. It does not contain $1$. Choose $\gamma' \in \nu(y - B)$ with $\gamma' > \nu(y - a_i)$ for each $i \in I$. Let $c \in B$ with $\nu(y - c) \ge \gamma'$. For $i \in I$ we have $\nu(c - a_i) = \nu(y - a_i)$. For $i \notin I$ we have $\nu(y - c) < \delta \le \nu(y - a_i)$, so $\nu(c - a_i) = \nu(y - c)$. So
$$\nu(f(c)) = \sum_{i \in I}\nu(y - a_i) + r\nu(y - c), \qquad r = n - |I| \ge 1.$$
Let $\gamma \in \nu(y - B)$. Each ball $\{c \in B : \nu(y - c) \ge \gamma\}$ contains the ball for $\max(\gamma, \gamma')$. Since $\nu(y - B)$ has no largest element, this smaller ball contains elements $c'$ and $c''$ with $\nu(y - c'') > \nu(y - c')$. Then $\nu(f(c'')) - \nu(f(c')) = r(\nu(y - c'') - \nu(y - c')) > 0$. So the type does not fix the value of $f$, and it is algebraic.

(2) Let $c \in L$ with $\nu(y - c) = \gamma$. The field $U$ is dense in $L$, so there is $c' \in U$ with $\nu(c - c') > \gamma$, and then $\nu(y - c') = \gamma$. So $\nu(y - L) \subseteq \nu(y - U) \subseteq \nu(y - B) \subseteq \nu(y - L)$, and the three sets are equal. In particular they have the same supremum $\delta$, and $\delta < \infty$, because $y \notin L$ and $L$ is closed. Let $a \in L^{ac}$ have $\nu(y - a) \ge \delta$, with the minimal polynomial $P$ over $L$. Approximate the coefficients of $P$ by elements of $U$. Fact B gives a root $a' \in U^{ac}$ of the approximation with $\nu(a - a') \ge \delta$, so $\nu(y - a') \ge \delta$. Since $U^{ac} \subseteq B^{ac} \subseteq L^{ac}$, the condition of part 1 holds for one of the three fields if and only if it holds for all three. Part 1 finishes the proof. $\square$

**Corollary 9.16.12 (the types over $U$, $N(U)$ and $L$).** Assume the data of T5-R.

1. In cell 4, $t_1 \notin L$, and $t_1$ has algebraic type over $U$, over $N(U)$ and over $L$.
2. On (O1), each $y \in \hat F \setminus L$ has algebraic type over $L$, over $N(U)$ and over $U$.
3. On (O), each $Y \in F^h \setminus U^{ac}$ is transcendental over $L$.

Status: a result of this project, with the cited input of Theorem 9.11.10, parts 1 and 2, Corollary 9.11.6, part 1, and Theorem 9.10.16, part 3. Part 1 for $U$ is Theorem 9.11.10, part 2. For $t_1$, Corollary 9.13.11, part 2, already gives part 2. It comes from the round 11 research notes, and the referee report on them checked it after a repair of the citations, which we apply here.

This statement is not in Lean.

*Proof.* (1) Theorem 9.11.10, part 1, gives $\operatorname{dist}(t_1, U) = \lambda'_2 < \infty$. So $t_1 \notin \hat U = L$. Theorem 9.11.10, part 2, says that $t_1$ has algebraic type over $E' = K_0(t_2) = U$. By Fact C, case (a), $\nu(t_1 - B)$ has no largest element for $B = U$, $N(U)$ and $L$. Lemma 9.16.11, part 2, with $B = N(U)$ gives the other two fields.

(2) On (O1), $F \subseteq \operatorname{cl}(t_2)$. The field $\operatorname{cl}(t_2)$ is the closure of $U^{ac}$. It is closed and contains $F$, so it contains $\hat F$. Let $y \in \hat F \setminus L$. Then $\delta = \operatorname{dist}(y, L) < \infty$, because $L$ is closed. By Fact C, case (a), $\nu(y - L)$ has no largest element. Choose $a \in U^{ac}$ with $\nu(y - a) > \delta$. Lemma 9.16.11, part 1, gives the algebraic type over $L$, and part 2 gives it over $N(U)$ and $U$.

(3) By Theorem 9.10.16, part 3, $\lambda_1 < \infty$ on (O), and (C) fails by Definition 9.10.15. So Corollary 9.11.6, part 1, shows that $t_1$ is transcendental over $L$. Let $Y \in F^h \setminus U^{ac}$. Then $Y$ is transcendental over $U$, and $F^h$ has transcendence degree one over $U$. So $t_1$ is algebraic over $U(Y)$. If $Y$ were algebraic over $L$, then $t_1$ would be algebraic over $L(Y)$, hence over $L$. This is false. $\square$

**Remark 9.16.13 (purity does not apply over $U$).** Kuhlmann calls $K(X)/K$ *pure* in $X$ if some $d(X - c)^e$ with $c \in K$ is valuation transcendental over $K$, or $X$ is the limit of a pseudo Cauchy sequence in $K$ of transcendental type. It is *weakly pure* if it is pure, or if some $d(X - c)^e$ has value $0$ and a residue transcendental over the residue field of $K$. By [Kuh10c, Lemma 3.7], weak purity gives $\operatorname{IC}(K(X)/K) = K^h$. In cell 4 this lemma never applies with $K = U$ and $X = t_1$. On (O1) it never applies with $K = U$ and $X = Y$ for any $Y \in F^h \setminus U^{ac}$. Indeed, the extension $U(Y)/U$ lies in $\hat F$, so it is immediate, and the clauses with a valuation transcendental element or a transcendental residue cannot hold. If $Y$ were the limit of a pseudo Cauchy sequence in $U$ of transcendental type, then by Lemma 3.58.4, part 1, the type of $Y$ over $U$ would be transcendental. Corollary 9.16.12, parts 1 and 2, excludes this. For part 2 we use $Y \notin L$, which holds by Corollary 9.16.12, part 3.

Status: a remark.

**Proposition 9.16.14 (Type I on (O), and finiteness in Type II).**

1. Assume the data of T5-R, and let $F$ lie in (O). For each $Y \in F^h \setminus U^{ac}$, the extension $U(Y)/U$ is valuation algebraic of Type I in the sense of [Du]. Here the induced valuation on $L(Y)$ is the one of $\mathbb{M}$. So the Type II criterion of [DG, Proposition 8.7] never applies on (O).
2. Let $K$ be a henselian field of rank one, and let $K(X)/K$ be a valued simple transcendental extension of Type II. Then $[\operatorname{IC}(K(X)/K) : K] \le [\operatorname{IC}(\hat K(X)/\hat K) : \hat K] < \infty$.

Status: part 1 is a result of this project relative to [Du, Theorems 1.1 and 4.2]. Part 2 is a result of this project relative to [Du21, Theorem 1.1], as quoted in [Du22, Introduction]. Part 2 needs no perfectness, and it is the finiteness half of [DG, Proposition 8.7] over each henselian base of rank one. Both come from the round 11 research notes, and the referee report on them checked them after a repair of part 1, which we apply here. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Corollary 9.16.12, part 3, $Y$ is transcendental over $L$. The extension $U(Y)/U$ lies in $\hat F$, so it is immediate, hence valuation algebraic. [Du] fixes an extension of the valuation to the algebraic closure of $\hat K = L$ and a common extension to $U^{ac}(Y)$. By [Du, Theorem 1.1], each common extension to $L^{ac}(Y)$ restricts to the same valuation on $L(Y)$. Inside $\mathbb{M}$, the valuation on $L^{ac}(Y)$ is such a common extension, because $Y$ is transcendental over $L^{ac}$. So we may compute the induced valuation on $L(Y)$ in $\mathbb{M}$. The extension $L(Y)/L$ lies in $\hat F$, so it is immediate, hence valuation algebraic. This is Case IIA of [Du, Introduction], which is Type I.

We can also argue as in Corollary 9.11.6, part 3. In Type II, [Du, Section 4, Case A] gives approximants $a_\nu \in U^{ac}$ with $\nu(Y - a_\nu)$ cofinal in $\nu(Y - U^{ac})$ that form a Cauchy sequence with a limit $a$ algebraic over $L$. Then $\nu(Y - a_\nu) \to \infty$, so $Y$ is a limit of the same sequence in $\mathbb{M}$. Limits are unique in rank one, so $Y = a$ is algebraic over $L$. This is false.

(2) Put $I = \operatorname{IC}(K(X)/K)$ and $\hat I = \operatorname{IC}(\hat K(X)/\hat K)$. The extension $K(X)^h/K$ is separable, so $I$ is separable algebraic over $K$. By Fact A, $K$ is separably closed in $\hat K$. Lemma 9.16.1, part 2, gives $[I : K] = [I\hat K : \hat K]$. Also $I \subseteq K(X)^h \subseteq \hat K(X)^h$, so $I\hat K \subseteq \hat K^{ac} \cap \hat K(X)^h = \hat I$. This is the inclusion [Du, (9.1)] that [DG] cite. In Type II, the extension $\hat K(X)/\hat K$ is valuation transcendental with a pair of definition $(a, \gamma)$ [Du, Introduction, Case IIB]. Then [Du21, Theorem 1.1], as quoted in [Du22, Introduction], gives $\hat I \subseteq \hat K(a)^h = \hat K(a)$, which is finite over $\hat K$. $\square$

The introduction of [DG] describes Type II as the case where $X$ is a limit of a Cauchy sequence in the algebraic closure of $K$. On (O1) this holds for $X = t_1$, because $\delta^{ac} = \infty$, and yet $U(t_1)/U$ is of Type I by part 1. Type II needs a limit that is algebraic over $\hat K$. So we do not use that description.

Part 1 checks the hypothesis of step 1 of the strategy after Question 9.15.21. On (O), $U(t_1)/U$ is valuation algebraic of Type I, which is [Du, Theorem 4.2, Case I]. So, by that theorem, a complete sequence of key polynomials for $t_1$ over $U$ is also one over $L$, and $L(t_1)/U(t_1)$ is immediate.

### Purity over finite extensions and the perfect tame hull

Remark 9.16.13 shows that purity fails over $U$. It can still hold over a larger base. In this part we enlarge the base in two ways. First we pass to a finite extension of $N(U)$. Then we pass to the perfect field $K^*$, over which each finite extension is immediate. The second step gives a criterion for $A(U) = N(U)$ in terms of two distances.

**Proposition 9.16.15 (purity over a finite extension).** Assume the data of T5-R. Let $Y \in F^h$ be transcendental over $U$, and let $K'$ be a finite extension of $N(U)$ in $\mathbb{M}$. Assume that $Y$ is the limit of a pseudo Cauchy sequence in $K'$ of transcendental type, or that $Y \in \hat{K'}$. Then
$$[A(U) : N(U)] \le [K' : N(U)]\,[F^h : U(Y)^h] < \infty.$$
For $Y = t_1$ this gives $[A(U) : N(U)] \le [K' : N(U)]$.

Status: a result of this project relative to [Kuh10c, Lemma 3.7] in the first case. The second case is elementary. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $K'$ is algebraic over $U$, so $Y$ is transcendental over $K'$, and $K'^{ac} = U^{ac}$. The field $K'$ is finite over the henselian field $N(U)$, so it is henselian. The field $h(K'(Y))$ is henselian and contains $U(Y)$, so $U(Y)^h \subseteq h(K'(Y))$. Hence
$$A_Y = U^{ac} \cap U(Y)^h \subseteq K'^{ac} \cap h(K'(Y)) = \operatorname{IC}(K'(Y)/K').$$
In the first case $K'(Y)/K'$ is pure in $Y$, and [Kuh10c, Lemma 3.7] gives $\operatorname{IC}(K'(Y)/K') = K'^h = K'$. In the second case $\hat{K'}$ is complete, hence henselian, and it contains $K'(Y)$. So $A_Y \subseteq h(K'(Y)) \subseteq \hat{K'}$. Each element of $A_Y$ is separable algebraic over $N(U)$ by Theorem 9.16.2, part 1, hence over $K'$. By Fact A, $A_Y \subseteq K'$. In both cases $[A_Y : N(U)] \le [K' : N(U)]$. Proposition 9.16.6 gives $[A(U) : A_Y] \le [F^h : U(Y)^h]$. For $Y = t_1$ we have $U(Y)^h = F^h$. $\square$

**Corollary 9.16.16 (if FIN fails, then purity fails over each finite $K'$).** Assume the data of T5-R, and let $F$ lie in (O).

1. Let FIN fail at $U$. Let $K'$ be a field with $N(U) \subseteq K' \subseteq A(U)$ and $[K' : N(U)] < \infty$, and let $Y \in F^h \setminus U^{ac}$. Then $Y \notin \hat{K'}$, $Y$ has algebraic type over $K'$, and $K'$ is not separable-algebraically maximal.
2. Let $t_1$ have transcendental type over a field $K'$ with $N(U) \subseteq K' \subseteq A(U)$ and $[K' : N(U)] < \infty$. Then $A(U) = K'$.

Status: a result of this project relative to [Kuh10c, Lemma 3.7]. The last claim of part 1 is relative also to [ER2, Lemma 4.6]. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $K'$ lies in $A(U) \subseteq \hat F$. The field $L \cdot K'$ is finite over $L$, so it is complete, and it lies in $\hat{K'}$, because $U$ is dense in $L$. So $\hat{K'} = L \cdot K'$.

(1) By Corollary 9.16.12, part 3, $Y$ is transcendental over $L$, so $Y \notin L \cdot K' = \hat{K'}$. By Fact C, case (a), $\nu(Y - K')$ has no largest element. If the type of $Y$ over $K'$ were transcendental, then Lemma 3.58.4, part 2, would give a pseudo Cauchy sequence in $K'$ of transcendental type with the limit $Y$, and Proposition 9.16.15 would give $[A(U) : N(U)] < \infty$. This is false, so the type is algebraic. The extension $K'(Y)/K'$ lies in $\hat F$, so it is immediate, and it is transcendental. Kuhlmann [ER2, Lemma 4.6] states: "Take an immediate transcendental extension $(K(x)|K, v)$ and assume that $K$ is separable-algebraically maximal. Then the approximation type of $x$ over $K$ is transcendental." So $K'$ is not separable-algebraically maximal.

(2) By our convention $t_1 \notin \hat{K'}$. Lemma 3.58.4, part 2, gives a pseudo Cauchy sequence in $K'$ of transcendental type with the limit $t_1$. The proof of Proposition 9.16.15 with $Y = t_1$ gives $A(U) = A_{t_1} \subseteq K' \subseteq A(U)$. $\square$

A field is *separable-algebraically maximal* if it has no proper immediate separable algebraic extension.

**Proposition 9.16.17 ($N(U)$ is not separable-algebraically maximal).** Let $F$ lie in cell 4. Then $N(U) = h(k(x, t_2))$ and $N_1 = h(k(x, t_1))$ are not separable-algebraically maximal. Each has a proper finite separable immediate extension.

Status: a result of this project relative to [ER2, Lemma 4.6]. It strengthens Proposition 9.5.5, part 2, which gives a proper immediate separable extension of $N_1$ when the polynomial $g$ of Setting S is separable. Here there is no condition on $g$. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The element $t_1 \in \hat F$ is transcendental over $N(U)$, and $N(U)(t_1)/N(U)$ is immediate. By Corollary 9.16.12, part 1, $t_1$ has algebraic type over $N(U)$. By [ER2, Lemma 4.6], $N(U)$ is not separable-algebraically maximal. So it has a proper immediate separable algebraic extension. A finite subextension of it other than $N(U)$ is a proper finite separable immediate extension. By Theorem 9.11.10, parts 1 to 3, the swapped data $(x, t_2, t_1)$ are data of T5-R that lie in cell 4. The field $N_1$ is the field $N(U)$ of the swapped data. $\square$

So the sufficient condition "if $N(U)$ is separable-algebraically maximal, then $A(U) = N(U)$" is vacuous in all of cell 4. Proposition 9.16.17 also gives (NAM) of Question 9.7.4, part 2, at $V = t_2$, and at $V = t_1$ when $\lambda_1 < \infty$. This is the first step of the chain in the proof of Proposition 9.5.13. The second step would need an element of algebraic type over the new field $K^{(1)}$. Corollary 9.16.16 gives such elements only when $K^{(1)} \subseteq A(U)$.

**Theorem 9.16.18 (the perfect tame hull).** Assume the data of T5-R.

1. $K^*$ is a perfect henselian field of rank one. Its value group is $\mathbb{Q} \otimes \Gamma$, its residue field is $k$, and it is its own absolute ramification field. Each finite extension of $K^*$ is immediate, and $K^*(t_1)/K^*$ is immediate. Also $t_1 \notin K^*$.
2. $A(U)$ and $K^*$ are linearly disjoint over $N(U)$, and $A(U) \cap K^* = N(U)$.
3. $[A(U) : N(U)] = [A(U) \cdot K^* : K^*] \le [\operatorname{IC}(K^*(t_1)/K^*) : K^*]$.
4. If $\delta^* = \delta^{ac}$, then $A(U) = N(U)$. The equality $\delta^* = \delta^{ac}$ holds if and only if (a) $t_1 \in \widehat{K^*}$, or (b) $t_1$ has transcendental type over $K^*$.
5. If $A(U) \ne N(U)$, in particular if FIN fails at $U$, then $\delta^* < \delta^{ac}$. That is, some $a \in U^{ac} \setminus K^*$ has $\nu(t_1 - a) > \operatorname{dist}(t_1, K^*)$.

Status: a result of this project. Part 4 is relative to [Kuh10c, Lemma 3.7] in case (b), and case (a) is elementary. Parts 1 and 2 use standard facts of ramification theory [Kuh-book]. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We use these standard facts on the henselian field $N(U)$, whose value group is $\Gamma$ and whose residue field $k$ is algebraically closed [Kuh-book]. The extension $U^r/N(U)$ is Galois, because the ramification group is normal in the absolute Galois group. Each finite subextension of $U^r/N(U)$ is tame, hence defectless. The value group of $U^r$ is $\{\gamma/n : \gamma \in \Gamma, \ p \nmid n\}$, and its residue field is $k$.

(1) The field $K^*$ is algebraic over $N(U)$, so it is henselian (Theorem 4.2.11, part 4). It lies in $\mathbb{M}$, so it has rank one. It is perfect by construction. Its value group is the union of the groups $p^{-n}\nu(U^{r\times})$, which is $\mathbb{Q} \otimes \Gamma$. Its residue field is purely inseparable over $k$, so it is $k$. Each algebraic extension of $K^*$ in $\mathbb{M}$ lies in $U^{ac}$. So its value group lies in $\mathbb{Q} \otimes \Gamma$, and its residue field is $k$. So each finite extension of $K^*$ is immediate. A finite tame extension of $K^*$ is defectless and immediate, so it is trivial. So $K^*$ is its own absolute ramification field. The field $K^*(t_1)$ lies in $U^{ac}(t_1)$, which is algebraic over $F$. So its value group lies in $\mathbb{Q} \otimes \Gamma$ and its residue field is $k$, and $K^*(t_1)/K^*$ is immediate. The element $t_1$ is transcendental over $U$, and $K^*$ is algebraic over $U$, so $t_1 \notin K^*$.

(2) Let $B$ be a finite subextension of $A(U)/N(U)$. It lies in $F^h$, so its value group is $\Gamma$ and its residue field is $k$. So $B/N(U)$ is immediate. The field $B \cap U^r$ is a finite subextension of $U^r/N(U)$, so it is defectless and immediate over $N(U)$. So $B \cap U^r = N(U)$. Let $G \subseteq U^r$ be finite and Galois over $N(U)$. Then $G \cap B = N(U)$, and Lemma 9.16.1, part 1, gives $[GB : B] = [G : N(U)]$. So $G$ and $B$ are linearly disjoint over $N(U)$. This holds for each such $G$, and $U^r$ is the union of them, so $[B \cdot U^r : U^r] = [B : N(U)]$. The field $B \cdot U^r$ is separable over $U^r$, by Theorem 9.16.2, part 1, and $K^*$ is purely inseparable over $U^r$. A separable algebraic extension and a purely inseparable extension are linearly disjoint [Lan02, Chapter V, Section 6]. So $[B \cdot K^* : K^*] = [B \cdot U^r : U^r] = [B : N(U)]$. This holds for each $B$, which is the linear disjointness. Now let $b \in A(U) \cap K^*$. It is separable over $N(U)$, hence over $U^r$, and it is purely inseparable over $U^r$. So $b \in U^r$. Put $B = N(U)(b)$. Then $B = B \cap U^r = N(U)$, so $b \in N(U)$.

(3) The equality follows from part 2, by taking the supremum over the finite subextensions $B$. The field $h(K^*(t_1))$ is henselian and contains $F$, so it contains $F^h$ and $A(U)$. So $A(U) \cdot K^* \subseteq K^{*ac} \cap h(K^*(t_1)) = \operatorname{IC}(K^*(t_1)/K^*)$.

(4) Let $\delta^* = \delta^{ac}$.

Case $\delta^* = \infty$. Then $t_1 \in \widehat{K^*}$. The field $\widehat{K^*}$ is complete, hence henselian, and it contains $K^*(t_1)$. So $h(K^*(t_1)) \subseteq \widehat{K^*}$, and $A(U) \cdot K^* \subseteq \widehat{K^*}$ by the proof of part 3. Each element of $A(U) \cdot K^*$ is separable algebraic over $K^*$, by Theorem 9.16.2, part 1. By Fact A, $A(U) \cdot K^* = K^*$. Part 3 gives $A(U) = N(U)$.

Case $\delta^* < \infty$. By part 1 and Fact C, case (c), $\nu(t_1 - K^*)$ has no largest element. By Fact C, case (b), $\nu(t_1 - U^{ac})$ has no largest element. So each $a \in K^{*ac} = U^{ac}$ has $\nu(t_1 - a) < \delta^{ac} = \delta^*$. Lemma 9.16.11, part 1, with $B = K^*$ shows that $t_1$ has transcendental type over $K^*$. Lemma 3.58.4, part 2, gives a pseudo Cauchy sequence in $K^*$ of transcendental type with the limit $t_1$. So $K^*(t_1)/K^*$ is pure in $t_1$, and [Kuh10c, Lemma 3.7] gives $\operatorname{IC}(K^*(t_1)/K^*) = K^{*h} = K^*$. Part 3 gives $A(U) = N(U)$.

For the last claim, the case $\delta^* = \infty$ is (a), because $\delta^* \le \delta^{ac}$. The case $\delta^* = \delta^{ac} < \infty$ gives (b), as we just saw. Conversely, let (b) hold. By our convention $t_1 \notin \widehat{K^*}$, so $\delta^* < \infty$. Lemma 9.16.11, part 1, shows that each $a \in U^{ac}$ has $\nu(t_1 - a) < \delta^*$. So $\delta^{ac} \le \delta^*$, and $\delta^* = \delta^{ac}$.

(5) By part 4, $\delta^* < \delta^{ac}$. Take $a \in U^{ac}$ with $\nu(t_1 - a) > \delta^*$. Then $a \notin K^*$. $\square$

Theorem 9.17.10 makes part 3 an equality, $\operatorname{IC}(K^*(t_1)/K^*) = A(U) \cdot K^*$, and Theorem 9.17.12 makes part 4 an equivalence: $A(U) = N(U)$ if and only if $\delta^* = \delta^{ac}$.

**Proposition 9.16.19 (algebraicity over the completion of $K^*$).** Assume the data of T5-R. Let $t_1$ be algebraic of degree $d$ over $\widehat{K^*}$. Then $[A(U) : N(U)] \le d$.

Status: a result of this project. It comes from the referee report on the round 11 research notes. The case $d = 1$ is Theorem 9.16.18, part 4, case (a). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $\widehat{K^*}(t_1)$ is finite over a complete field of rank one, so it is complete, hence henselian. It contains $K^*(t_1)$, so it contains $h(K^*(t_1))$. By the proof of Theorem 9.16.18, part 3, $A(U) \cdot K^* \subseteq \widehat{K^*}(t_1)$. The field $A(U) \cdot K^*$ is separable algebraic over $K^*$ by Theorem 9.16.2, part 1. By Fact A, $K^*$ is separably closed in $\widehat{K^*}$. Lemma 9.16.1, part 2, gives
$$[A(U) \cdot K^* : K^*] = [A(U) \cdot \widehat{K^*} : \widehat{K^*}] \le [\widehat{K^*}(t_1) : \widehat{K^*}] = d.$$
Theorem 9.16.18, part 3, finishes the proof. $\square$

Over $L$ in place of $\widehat{K^*}$, the analogous statement is vacuous on (O), because $t_1$ is transcendental over $L$. The field $\widehat{K^*}$ is much larger than $L$. Proposition 9.16.19 is the Type II case over the base $K^*$. The extension $K^*(t_1)/K^*$ is of Type II exactly when the approximants of $t_1$ in $K^{*ac} = U^{ac}$ have a limit algebraic over $\widehat{K^*}$. On (O1) this means that $t_1$ is algebraic over $\widehat{K^*}$.

**Example 9.16.20 (an Artin-Schreier element over $N(U)$ and over $K^*$).** Choose $\pi \in \{x_1, x_1^{-1}\}$ with $\gamma = \nu(\pi) > 0$, and let $\theta \in \mathbb{M}$ be a root of $X^p - X - \pi^{-1}$.

1. $\nu(\theta) = -\gamma/p$, and $[N(U)(\theta) : N(U)] = p$ with ramification index $p$. Also $\operatorname{dist}(\theta, N(U)) = -\gamma/p < 0 = \kappa_{N(U)}(\theta)$.
2. $\theta \notin K^*$, and $\operatorname{dist}(\theta, K^*) = 0 = \kappa_{K^*}(\theta)$.

Status: a direct computation.

This statement is not in Lean.

*Proof.* (1) The root $\theta$ has $\nu(\theta) < 0$, because $\nu(\theta^p - \theta) = -\gamma < 0$. So $\nu(\theta^p) < \nu(\theta)$, and $p\nu(\theta) = -\gamma$. The value $\nu(x_1)$ is a member of a basis of $\Gamma$, so $\gamma/p \notin \Gamma$. So the ramification index of $N(U)(\theta)/N(U)$ is at least $p$. The degree is at most $p$, so the degree and the index are $p$. The roots of $X^p - X - \pi^{-1}$ are $\theta + i$ with $i \in \mathbb{F}_p$, so $\kappa_{N(U)}(\theta) = 0$. For $c \in N(U)$ we have $\nu(c) \ne -\gamma/p$, so $\nu(\theta - c) = \min(-\gamma/p, \nu(c)) \le -\gamma/p$, with equality for $c = 0$.

(2) The value group of $U^r$ is $\{\gamma'/n : \gamma' \in \Gamma, \ p \nmid n\}$. If $-\gamma/p = \gamma'/n$ with $p \nmid n$, then $-n\gamma = p\gamma'$, and the coefficient of $\nu(x_1)$ gives $p \mid n$. So $\nu(\theta) \notin \nu(U^{r\times})$ and $\theta \notin U^r$. The element $\theta$ is separable over $U^r$, and $K^*$ is purely inseparable over $U^r$, so $\theta \notin K^*$. The roots of $X^p - X - \pi^{-1}$ are $\theta + i$, so $\kappa_{K^*}(\theta) = 0$, and Krasner's lemma gives $\nu(\theta - c) \le 0$ for each $c \in K^*$. The field $K^*$ is perfect, so it contains $\pi^{-1/p^i}$ for each $i$. Put $c_n = \sum_{i=1}^n\pi^{-1/p^i} \in K^*$. Then $c_n^p - c_n = \pi^{-1} - \pi^{-1/p^n}$, so
$$(\theta - c_n)^p - (\theta - c_n) = \pi^{-1/p^n}.$$
As in part 1, $\nu(\theta - c_n) = -\gamma/p^{n+1}$. This tends to $0$. So $\operatorname{dist}(\theta, K^*) = 0$. $\square$

Over $N(U)$ the distance of $\theta$ is smaller than its Krasner number. Over the perfect field $K^*$ the two are equal. Step 1 of the strategy after Question 9.16.27 asks whether this holds for each separable element over $K^*$.

**Remark 9.16.21 (how to read Theorem 9.16.18).**

1. The obstruction to $A(U) = N(U)$ is a wild gap: elements algebraic over $U$ and outside the perfect tame hull $K^*$ must approximate $t_1$ better than each element of $K^*$.
2. On (O1), $F \subseteq \operatorname{cl}(t_2)$, so $\delta^{ac} = \infty$. So $A(U) = N(U)$ if $t_1 \in \widehat{K^*}$, and FIN holds if $t_1$ is algebraic over $\widehat{K^*}$ (Proposition 9.16.19). On (O2), $U^{ac} = K_0(t_2)^{ac}$, so $\delta^{ac} = \delta_1$, the constant of Corollary 9.12.3, part 1. So $A(U) = N(U)$ if $\delta^* = \delta_1$, that is, if $t_1$ has transcendental type over $K^*$.
3. On (O1-K), FIN fails (Corollary 9.16.4, part 1). So $t_1$ is transcendental over $\widehat{K^*}$ by Proposition 9.16.19, and $\delta^* < \delta^{ac} = \infty$. On the fields of (O1-W, disc) with $\delta(F) = 1$, and so on Q3 (Definition 9.101.1, part 1), FIN fails with no outside input (Corollary 9.103.16, part 1). So the same holds there. On the bi-closed fields of (O1-W, disc) with $\delta(F) = 2$ this is open (Section 9.104).
4. The field $K^*$ is a perfect henselian field of rank one and characteristic $p$ that is its own absolute ramification field, and $K^*(t_1)/K^*$ is an immediate function field of transcendence degree one. This is the base of [DG, Section 8] and of [DG, Problem 9.2]. By Theorem 9.16.18, part 3, FIN at $U$ follows from the finiteness of $\operatorname{IC}(K^*(t_1)/K^*)$. Over such a base, [DG, Proposition 8.4] states that each pseudo Cauchy sequence in $I^* = \operatorname{IC}(K^*(t_1)/K^*)$ with the limit $t_1$ and no limit in $I^*$ is of transcendental type. Its proof uses perfectness through the independence of Artin-Schreier defect extensions, by [Kuh10b, Lemma 2.14(k)] (cited in [DG] as [Kuh10]), and it uses [ER2, Lemma 5.1]. We have not checked these steps. The reduction runs one way: finiteness over $K^*$ gives FIN at $U$.
5. Finiteness over $K^*$ is not automatic. By Proposition 9.16.17, $N(U)$ has a proper finite separable immediate extension $B$. By Theorem 9.16.18, part 2, $B \cdot K^*$ is a proper separable extension of $K^*$. So $K^*$ is not separably closed. By the theorem of Artin and Schreier, a field of characteristic $p$ that is not separably closed has an infinite absolute Galois group, so $K^*$ has a countably infinite separable algebraic extension $K_1$. By [Kuh10c, Proposition 3.16] there is an extension of the valuation to $K^*(X)$ with $K_1(X)/K_1$ immediate and $\operatorname{IC}(K^*(X)/K^*) = K_1$. So an infinite implicit constant field occurs over $K^*$ for some $X$, and a proof of FIN must use the special element $t_1$. We make no further claim.
6. The field $U$ has the $p$-basis $(x, t_2)$, and the perfect hull of $N(U)$ is $N(U)(x^{1/p^\infty}, t_2^{1/p^\infty})$. Theorem 9.16.18 uses only the perfect hull and the tame part. We found no further use of the $p$-basis.
7. If $K^*$ is algebraically maximal, then $A(U) = N(U)$. Indeed, let $\delta^* < \infty$. A pseudo Cauchy sequence in $K^*$ with the limit $t_1$ and cofinal in $\nu(t_1 - K^*)$ has no limit in $K^*$, because $\nu(t_1 - K^*)$ has no largest element. The field $K^*$ has no proper immediate algebraic extension, so by Theorem 4.2.6 (Kaplansky [Kap42, Theorem 3]) the sequence is of transcendental type. By Lemma 3.58.4, part 1, $t_1$ has transcendental type over $K^*$, and case (b) of Theorem 9.16.18, part 4, holds. If $\delta^* = \infty$, case (a) holds.

Status: a remark. Items 1 to 3 and 7 follow from the cited results. Item 5 comes from the referee report on the round 11 research notes.

**Remark 9.16.22 (other conditions from the literature).**

1. Dutta's lower bound. [Du22, Theorem 6.2] also gives $U(b_n)^h \subseteq A(U)$, where $U(b_n) = U(a_n) \cap U^r$. Here $b_n \in A(U) \cap U^r = N(U)$ by Theorem 9.16.18, part 2. So the lower bound is $N(U)$, and it says nothing.
2. Tame bases. [Du22, Corollary 6.3] and [DK23, Theorem 1 and Corollary 2] describe the implicit constant field explicitly over a tame base, that is, a henselian field whose absolute ramification field is algebraically closed. The field $N(U)$ is not tame, because $\Gamma$ is not $p$-divisible. The field $K^*$ is not tame, because it is its own absolute ramification field and it is not separably closed (Remark 9.16.21, item 5).
3. No transcendence defect. The function field $F/k$ has transcendence degree $m + 2$, and its valuation has rational rank $m$ and residue field $k$. So it has a transcendence defect, and the results for function fields without transcendence defect, such as [Kuh10, Theorem 1.1], do not apply to it.
4. Valuation transcendental extensions. The extension $F/U$ is immediate, so the results for valuation transcendental extensions do not apply.
5. Bounded approximant fields. Let all the approximants $a_n$ of Proposition 9.16.7 lie in one finite extension $K'$ of $N(U)$. On (O1), $\delta^{ac} = \infty$, so $t_1 = \lim a_n \in \hat{K'} = L \cdot K'$, which is algebraic over $L$. This contradicts Corollary 9.16.12, part 3. So this can happen only on (O2). On (O2), $\delta^{ac} < \infty$. Then $\operatorname{dist}(t_1, K') = \delta^{ac}$, and each element $a$ of $K'^{ac} = U^{ac}$ has $\nu(t_1 - a) < \delta^{ac}$ by Fact C, case (b). So $t_1 \notin \hat{K'}$, and $\nu(t_1 - K')$ has no largest element. Lemma 9.16.11, part 1, and Lemma 3.58.4, part 2, give a pseudo Cauchy sequence in $K'$ of transcendental type with the limit $t_1$, and Proposition 9.16.15 gives FIN. We cannot decide whether the approximants lie in one finite extension.
6. Henselian rationality. [ER2, Theorem 1.4] needs a separable-algebraically maximal base of rank one and henselian rationality over a tame extension. The field $K_0^h$ is algebraically maximal (Theorem 4.2.5), so the first hypothesis holds for it. The obstruction is the second hypothesis: [ER2, Proposition 5.3] would have to be applied over the tame extension $K_0^r$, and $K_0^r$ is not separably tame, because $\Gamma$ is not $p$-divisible. So this route gives no result, even when $t_2$ has transcendental type over $K_0$.
7. The distances. On (O), $\lambda_1 < \infty$ (Theorem 9.10.16, part 3), and $\lambda_2 < \infty$ is a hypothesis of T5-R. There is no further split of (O) by these distances.

Status: a remark. Items 1, 2 and 5 come from the referee report on the round 11 research notes. Item 6 states the hypothesis of [ER2, Theorem 1.4] as the referee report corrects it.

### Can FIN fail

We now turn to the other direction. Proposition 9.5.12 shows that FIN depends only on the base $N(U)$. Here we make this an equivalence, and we show that the towers of constants that give infinite implicit constant fields in the work of Kuhlmann cannot occur over $N(U)$.

**Lemma 9.16.23 (forms of (IT')).** Let $H \subseteq \mathbb{M}$ be a henselian field of rank one. The following are equivalent.

1. (IT') $H$ has an infinite strictly increasing chain $H = K^{(0)} \subsetneq K^{(1)} \subsetneq \cdots$ of finite separable immediate extensions in $\mathbb{M}$.
2. $H$ has an infinite separable immediate algebraic extension in $\mathbb{M}$.
3. For some maximal immediate extension $H'$ of $H$, the set of elements of $H'$ that are separable algebraic over $H$ is a field of infinite degree over $H$.

Status: standard. It comes from the round 11 research notes, and the referee report on them checked it.

This statement is not in Lean.

*Proof.* (1) gives (2): the union of the chain is a separable immediate algebraic extension of infinite degree. (2) gives (1): an infinite separable algebraic extension $A$ of $H$ has elements $b_1, b_2, \dots$ with $b_{n + 1} \notin H(b_1, \dots, b_n)$. Put $K^{(n)} = H(b_1, \dots, b_n)$. Each $K^{(n)}$ is finite and separable over $H$, and it is immediate, because it lies in the immediate extension $A$. (2) gives (3): by the theorem of Krull, each valued field has a maximal immediate extension, and by the Zorn argument of Kaplansky [Kap42] each immediate extension $A$ of $H$ lies in a maximal immediate extension $H'$ of $A$. Then $H'$ is a maximal immediate extension of $H$, and its separable algebraic part over $H$ contains $A$. (3) gives (2): the separable algebraic part of $H'$ over $H$ is a subfield of $H'$ that contains $H$, so it is immediate over $H$. It lies in an algebraic closure of $H$, and we may take this closure in $\mathbb{M}$, with the unique extension of the valuation (Theorem 4.2.11, part 4). $\square$

**Proposition 9.16.24 (FIN fails somewhere if and only if (IT') holds).** Let $u \in \mathbb{M}$ be transcendental over $K_0$ with $K_0(u)/K_0$ immediate and $\operatorname{dist}(u, K_0) < \infty$. Put $U = k(x, u)$.

1. Let $F$ be data of T5-R with $u \in F^h$, and let $[A(U) : N(U)] = \infty$, computed in $F^h$. Then (IT') holds for $N(U)$.
2. If (IT') holds for $N(U)$, then there are data $F' = k(x, u, t)$ of Target T5 in Setting S over $k(x, u)$ with $[A(U) : N(U)] = \infty$, computed in $F'^h$.
3. Let $F' = k(x, u, t)$ be the data of part 2, built as in the proof of Proposition 9.5.11 with $K = N(U)$ and with the elements $a_n$ of that proof, and put $L_u = \hat U$. Then $t$ is transcendental over $L_u$, $t$ is Krasner approximable over $L_u$, $F' \subseteq \operatorname{cl}(u)$, $[S_{L_u} : L_u] = \infty$, $S_{L_u}$ is dense in $\hat{F'}$, and the derivation of $F'$ over $k(x, u)$ with $t \mapsto 1$ is not continuous. Here $S_{L_u}$ is the set of elements of $\hat{F'}$ that are separable algebraic over $L_u$.

So FIN can fail at $k(x, u)$ for some data if and only if (IT') holds for $h(k(x, u))$. If the field $F'$ of part 3 lies in (O), then, with $t_1 := u$ and $t_2 := t$ as in Proposition 9.5.11, it lies in the mirror image of (O1-K) under the swap of $t_1$ and $t_2$.

Status: a result of this project. Part 2 is Proposition 9.5.12, part 2. It comes from the round 11 research notes, and the referee report on them checked it after a repair of part 1, which we apply here. We do not know whether $F'$ lies in cell 4 or in (O). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $F^h$ has transcendence degree $2$ over $k(x)$, and $U$ has transcendence degree $1$ over $k(x)$. So $t_1$ or $t_2$ is transcendental over $U$. Call it $Y$. The extension $U(Y)/U$ is purely transcendental, hence separable, and $U(Y)^h/U(Y)$ is separable algebraic. So $U(Y)^h/U$ is separable. Put $A_Y = \operatorname{IC}(U(Y)/U)$. It lies in $U(Y)^h$ and is algebraic over $U$, so it is separable algebraic over $U$, hence over $N(U)$. The field $F^h$ is algebraic over $U(Y)$, because $u \in F^h$ is algebraic over $F$. The field $U(Y)^h(t_1, t_2)$ is finite over a henselian field, so it is henselian, and it contains $F$. So $F^h = U(Y)^h(t_1, t_2)$ is finite over $U(Y)^h$. The field $A_Y$ is relatively algebraically closed in $U(Y)^h$. The field $U(Y)^h$ is separable over $U$, hence over $A_Y$. So $U(Y)^h/A_Y$ is a regular extension, and it is linearly disjoint over $A_Y$ from each algebraic extension of $A_Y$ [Lan02, Chapter VIII, Section 4]. With the algebraic extension $A(U)$ we get $[A(U) : A_Y] = [A(U) \cdot U(Y)^h : U(Y)^h] \le [F^h : U(Y)^h] < \infty$. So $[A_Y : N(U)] = \infty$. The field $A_Y$ lies in $F^h$, which is immediate over $K_0$, so $A_Y/N(U)$ is immediate. So $A_Y$ is an infinite separable immediate algebraic extension of $N(U)$, and Lemma 9.16.23 gives (IT').

(2) This is Proposition 9.5.12, part 2.

(3) We take the algebraic closure of $K$ and its completion inside $\mathbb{M}$. The proof of Proposition 9.5.11 gives $a_n$ separable over $K$, with $K(a_n) = K^{(n)}$ of unbounded degree over $K$, and with $\nu(t - a_n) > \kappa_K(a_n)$ and $\nu(t - a_n) \to \infty$. By Fact A, $K$ is separably closed in $L_u = \hat K$. Lemma 9.16.1, part 2, gives $[L_u(a_n) : L_u] = [K(a_n) : K]$, which is unbounded. The $L_u$-conjugates of $a_n$ are among its $K$-conjugates, so $\kappa_{L_u}(a_n) \le \kappa_K(a_n) < \nu(t - a_n)$. So the $a_n$ are Krasner approximants of $t$ over $L_u$, and $t$ is Krasner approximable over $L_u$. Assume that $t$ is algebraic over $L_u$. The field $L_u(t)$ is finite over the complete field $L_u$, so it is complete, hence henselian. Krasner's lemma over $L_u(t)$ gives $a_n \in L_u(t)$ for each $n$, against the unbounded degrees. So $t$ is transcendental over $L_u$. Each $a_n$ is algebraic over $K$, which is algebraic over $K_0(u)$. So $t = \lim a_n$ lies in the closure of $K_0(u)^{ac}$, which is $\operatorname{cl}(u)$, and $F' = k(x, u, t) \subseteq \operatorname{cl}(u)$. By the proof of Proposition 9.5.11, part 2, $a_n \in h(K(t)) \subseteq F'^h \subseteq \hat{F'}$. So $a_n \in S_{L_u}$, and $[S_{L_u} : L_u] \ge [L_u(a_n) : L_u]$ for each $n$. So $[S_{L_u} : L_u] = \infty$. The closure of $S_{L_u}$ is a closed field that contains $x$, $u$ and $t = \lim a_n$, so it contains $\hat{F'}$, and $S_{L_u}$ is dense in $\hat{F'}$. Let $D$ be the derivation of $F'$ over $k(x, u)$ with $Dt = 1$, and assume that it is continuous. Its continuous extension to $\hat{F'}$ vanishes on $L_u$, and so it vanishes on the separable algebraic elements $a_n$ over $L_u$, as in the proof of Proposition 9.16.10, part 1. Then $Dt = \lim Da_n = 0$, a contradiction.

For the last claim, $F' \subseteq \operatorname{cl}(t_1)$, so $\tau(F') \le 1$, and $\tau(F') \ne 0$ in T5-R (Proposition 9.8.6). With the roles of $t_1$ and $t_2$ exchanged, part 3 gives the conditions of (O1-K) in Theorem 9.11.17. $\square$

The field $F'$ of part 3 is built from a tower of $N(U)$. Condition (C) for $F'$ asks whether $u$ is algebraic over $L_t$. It fails, and $u$ is transcendental over $L_t$ (Corollary 9.58.3). Cell 4 and the condition that there is no datum of Theorem 9.4.6 concern $F'$ itself, and the construction controls neither. Proposition 9.5.11 has the same gap. So the question "can FIN fail at $k(x, u)$" is a question on the base $h(k(x, u))$ alone. Its value group is $\Gamma$, which is free of rank $m$, and its residue field is $k$.

**Proposition 9.16.25 (towers of constants stay ramified).** Let $u \in \mathbb{M}$ be transcendental over $K_0$ with $K_0(u)/K_0$ immediate, and put $U = k(x, u)$.

1. $N(U) \cap K_0^{ac} = K_0^h$.
2. Let $K'$ be a finite separable extension of $K_0^h$ in $\mathbb{M}$. Then $[K' \cdot N(U) : N(U)] = [K' : K_0^h]$, and $K' \cdot N(U)/N(U)$ has the same ramification index and the same residue degree as $K'/K_0^h$, and no defect. In particular $K' \cdot N(U)/N(U)$ is not immediate unless $K' = K_0^h$.
3. Let $B$ be a finite separable immediate extension of $N(U)$ with $B \subseteq K_0^{ac} \cdot N(U)$. Then $B = N(U)$.

Status: a result of this project relative to Theorem 4.2.5 and the defectlessness of $K_0^h$ stated after it. It comes from the round 11 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $K_0^h$ is henselian and contains $K_0$, and $N(U)$ is henselian and contains $K_0$. So $K_0^h \subseteq N(U)$ (Theorem 4.2.11, part 1). The field $N(U) \cap K_0^{ac}$ is algebraic over $K_0^h$. It lies in $N(U)$, which is immediate over $U = K_0(u)$, hence over $K_0$. So it is an immediate algebraic extension of $K_0^h$. By Theorem 4.2.5, $K_0^h$ is algebraically maximal, so the intersection is $K_0^h$.

(2) Let $G$ be the Galois closure of $K'$ over $K_0^h$. Then $G \cap N(U) \subseteq K_0^{ac} \cap N(U) = K_0^h$. Lemma 9.16.1, part 1, gives $[G \cdot N(U) : N(U)] = [G : K_0^h]$, so $G$ and $N(U)$ are linearly disjoint over $K_0^h$. In particular $[K' \cdot N(U) : N(U)] = [K' : K_0^h] = n$. The field $K_0^h$ is defectless, so $n = ef$, where $e$ and $f$ are the ramification index and the residue degree of $K'/K_0^h$. Let $e'$, $f'$ and $d'$ be the ramification index, the residue degree and the defect of $K' \cdot N(U)/N(U)$. Then $n = e'f'd'$ (Theorem 3.1.4). The fields $N(U)$ and $K_0^h$ have the same value group $\Gamma$ and the same residue field $k$, and $K' \cdot N(U)$ contains $K'$. So $e' \ge e$ and $f' \ge f$. With $e'f'd' = ef$ we get $e' = e$, $f' = f$ and $d' = 1$. If $K' \cdot N(U)/N(U)$ is immediate, then $e = f = 1$, so $n = 1$.

(3) The field $K_0^{ac} \cdot N(U)$ is purely inseparable over $K_0^{sep} \cdot N(U)$, where $K_0^{sep}$ is the separable closure of $K_0$ in $\mathbb{M}$. The field $B$ is separable over $N(U)$, hence over $K_0^{sep} \cdot N(U)$. An element that is both separable and purely inseparable over a field lies in it. So $B \subseteq K_0^{sep} \cdot N(U)$. The field $B$ is finite over $N(U)$, so $B \subseteq K' \cdot N(U)$ for a finite separable extension $K'$ of $K_0^h$. By part 2, $K' \cdot N(U)/N(U)$ has no defect. The defect is multiplicative in towers of finite extensions of a henselian field [Kuh-book], so $B/N(U)$ has no defect. It is immediate, so $[B : N(U)] = 1$. $\square$

Proposition 9.16.25 covers only the steps $B$ that lie in $K_0^{ac} \cdot N(U)$. A step of an (IT') chain at $N(U)$ must not lie in $K_0^{ac} \cdot N(U)$. The proposition says nothing on mixed steps, in which $u$ and the constants interact.

**Remark 9.16.26 (the towers of Kuhlmann).** Kuhlmann [Kuh10c, Theorem 1.2] gives a field $K$ and an element $y$ with an infinite implicit constant field. In the second proof there, $K$ is algebraically closed, $K(x)$ has the $x$-adic valuation, and $K(x)^h$ has two linearly disjoint infinite towers of ramified Artin-Schreier extensions. Then [Kuh10c, Proposition 3.16] chooses $y$ such that the implicit constant field of $K(x)^h(y)/K(x)^h$ is the union of the first tower. This makes the value group $p$-divisible. Over a $p$-divisible value group with an algebraically closed residue field, each finite extension of degree $p$ is immediate, and the second tower becomes a tower of immediate defect extensions. The first proof there uses a power series $y = \sum_ix^{-p^{-e_i}}$ and has the same value group $\frac{1}{p^\infty}\mathbb{Z}$.

In our setting $N(U)$ has the value group $\Gamma \cong \mathbb{Z}^m$, which is not $p$-divisible. By Proposition 9.16.25, no tower of constants becomes immediate over $N(U)$. Each step of an (IT') chain must involve $u$. Two such steps are known: one over $N_1$ from the roots of $g$ (Proposition 9.5.5, part 2), and one over $N(U)$ in cell 4 (Proposition 9.16.17). The additive towers $s_n^q - \pi s_n = s_{n - 1}$ of the mechanism of Temkin are blocked over the value group $\mathbb{Z}^m$, except in the degenerate case (Theorems 9.12.7 and 9.13.1). The round 11 research notes tried towers with the coefficients $x^{\beta_n}$. The leading terms are consistent, but the lower terms are not under control, and no counterexample came out. Theorem 9.5.48 and Corollary 9.5.49 of Section 9.5 later gave (IT') for the explicit bases $h(k(x, g_0))$ with the value group $\Gamma \cong \mathbb{Z}^m$. Their towers have the fixed polynomial $X^p - zX$ and monomial constants, and the constants are essential (Remark 9.5.50, point 1). These towers are not shown to be towers of the alternating exchange, and their fields are not shown to lie in cell 4.

Over the base $K^*$ of Theorem 9.16.18 the picture changes. The value group of $K^*$ is divisible, so each finite extension of $K^*$ is immediate, and by Remark 9.16.21, item 5, an infinite implicit constant field occurs over $K^*$. The content of FIN at $U$ is that the special element $t_1$, which lies in $\hat F$, does not give one.

Assume that $F$ lies in (O) and that FIN fails at $k(x, t_2)$. Then (O) is not empty, and Question 9.7.4, part 1, has the answer no. If $F$ lies in (O1-K), then (O1-K) is not empty, and Question 9.11.19 has the answer no. By Theorem 9.16.8, $\hat S_L$ is a closed subfield of $\hat F$ that is transcendental over $L$. By Theorem 9.16.18, part 5, $\delta^* < \delta^{ac}$. Such a field would not refute T5-R, because M($F$) is a separate statement, and Corollary 9.15.18 runs in one direction only. A field where FIN fails at $U$ and which is outside (O) gives nothing new, because there (C) holds or a datum of Theorem 9.4.6 exists, and M($F$) is known. Proposition 9.16.24 gives fields of this undecided kind.

Status: a remark. The readings of [Kuh10c, Theorem 1.2 and Proposition 3.16] are from the round 11 research notes, and the referee report on them checked both against the text of [Kuh10c].

### The map of cell 4 and the next target

We update the map of Section 9.15. The first column names the class up to the swap of $t_1$ and $t_2$, and the second column says which of $\partial_1$ and $\partial_2$ is continuous. Throughout, $U = k(x, t_2)$ and $L = L_{t_2}$. On each class, $t_1$ has algebraic type over $U$, $N(U)$ and $L$ (Corollary 9.16.12, part 1), $N(U)$ is not separable-algebraically maximal (Proposition 9.16.17), and FIN at $U$ holds if and only if $\hat S_L$ is algebraic over $L$ (Theorem 9.16.8, relative to [Du22, Theorem 6.2]).

| Class | Derivations | What is known |
|---|---|---|
| (O2) | $\partial_1$ and $\partial_2$ continuous | $[\hat F : \hat F^p] = p^{m+2}$ (Corollary 9.12.3, part 1). $\operatorname{dist}(t_1, \hat S_L) \le \delta_1$ and $\hat S_L \subseteq \hat F^p(x, t_2)$ (Proposition 9.16.10). $\delta^{ac} = \delta_1$, and $A(U) = N(U)$ if $\delta^* = \delta_1$ (Theorem 9.16.18, part 4). FIN holds if the approximants of Proposition 9.16.7 lie in one finite extension of $N(U)$ (Remark 9.16.22, item 5). FIN is open, and M($F$) is Question 9.11.18. |
| (O1-K) | $\partial_1$ not continuous | FIN fails at $k(x, t_2)$ with no outside input (Corollary 9.16.4, part 1). $t_1$ is transcendental over $\widehat{K^*}$, and $\delta^* < \delta^{ac} = \infty$ (Remark 9.16.21, item 3). Whether the class is empty is Question 9.11.19. |
| (O1-W, disc) | $\partial_1$ not continuous | FIN fails at $k(x, t_2)$ when $\delta(F) = 1$, with no outside input (Corollary 9.103.16, part 1). So then $t_1$ is transcendental over $\widehat{K^*}$. This holds on Q3. On the bi-closed part with $\delta(F) = 2$ it is open (Section 9.104). If $F \not\subseteq \operatorname{cl}(t_1)$, then $[\hat F : \hat F^p] = p^{m+1}$ (Corollary 9.12.3, part 3). |
| (O1-W, cont) | $\partial_1$ continuous | $\hat S_L \subseteq \hat F^p(x, t_2)$ and $\operatorname{dist}(t_1, \hat S_L) < \infty$ (Proposition 9.16.10). $A(U) = N(U)$ if $t_1 \in \widehat{K^*}$ (Theorem 9.16.18, part 4), and FIN holds if $t_1$ is algebraic over $\widehat{K^*}$ (Proposition 9.16.19). If $\partial_2$ is not continuous, FIN fails at $k(x, t_1)$ when $\delta(F) = 1$ (Corollary 9.15.18, part 2), and this is open when $\delta(F) = 2$. M($F$) is Question 9.11.20. |

FIN at $k(x, t_2)$ on all of (O1) would empty (O1-K), and by Remark 9.16.21, item 3, this is the statement that $t_1$ is never transcendental over $\widehat{K^*}$ on (O1-K). The continuous classes are where FIN can still hold and where the bound of Proposition 9.16.10 is available. So the next target is FIN on the continuous part of (O), through the base $K^*$.

**Question 9.16.27 (FIN on the continuous part of (O)).** Let $F$ lie in (O2) or in (O1-W, cont), and put $U = k(x, t_2)$.

1. Let $K \subseteq \mathbb{M}$ be a perfect henselian field of rank one and characteristic $p$ that is its own absolute ramification field. Is $\operatorname{dist}(a, K) = \kappa_K(a)$ for each $a$ separable algebraic over $K$ with $a \notin K$?
2. On (O2), is $\delta^* = \delta_1$? A yes gives $A(U) = N(U)$ by Theorem 9.16.18, part 4.
3. On (O1-W, cont), is $t_1$ algebraic over $\widehat{K^*}$? A yes gives FIN at $U$ by Proposition 9.16.19.

Status: part 1 is answered, and parts 2 and 3 are open. Section 9.17 answers part 1 with no in general: the distance is the least value $\mu_K(a)$ of a difference of two conjugates of $a$ (Theorem 9.17.4), which can be smaller than $\kappa_K(a)$ (Examples 9.17.6 and 9.17.7), and the equality holds for each $a$ of degree $p$. Parts 2 and 3 are carried on as Question 9.17.22, parts 1 and 4. Remark 9.104.17 lists this question among the statements that need new status text at $\delta = 2$.

This statement is not in Lean.

*A strategy for Question 9.16.27.* We state a plan, and we prove none of its steps. It comes from the referee report on the round 11 research notes.

1. A lemma over a perfect base. Part 1 is pure valuation theory, and it does not need T5. Krasner's lemma always gives $\operatorname{dist}(a, K) \le \kappa_K(a)$. For an Artin-Schreier generator of degree $p$ equality holds, as in Example 9.16.20, part 2. Over a perfect base each Artin-Schreier defect extension is independent [Kuh10b, Lemma 2.14(k)], as [DG, Proposition 8.4] uses it. The next step is to follow towers of Artin-Schreier extensions with [ER2, Lemma 5.1], or to find the right inequality. This is the place where perfectness enters. Over $L$ the inequality $\operatorname{dist}(\beta_n, L) < \kappa_L(\beta_n)$ of Lemma 9.14.11, part 3, occurs on (O1-K) and on (O1-W), and it has the shape of a dependent defect (Remark 9.14.12, part 1). So we do not expect part 1 over $N(U)$ or over $L$.
2. Use on (O2). Let $\delta^* < \delta^{ac} = \delta_1$, and take $a \in U^{ac}$ with $\nu(t_1 - a) > \delta^*$. By Fact C, case (c), $\nu(t_1 - c) < \delta^*$ for each $c \in K^*$, so $\nu(a - c) = \nu(t_1 - c)$, and $\operatorname{dist}(a, K^*) = \delta^*$. If step 1 gives $\kappa_{K^*}(a) = \delta^*$, then $\nu(t_1 - a) > \kappa_{K^*}(a)$, and Krasner's lemma over $h(K^*(t_1))$ gives $a \in \operatorname{IC}(K^*(t_1)/K^*)$. So a failure of $A(U) = N(U)$ on (O2) would give Krasner approximants of $t_1$ over $K^*$ at all depths up to $\delta_1$. The aim is to turn them into Krasner approximants over $L$, or over $L \cdot K^*$ with control of the degree, and to compare with Corollaries 9.14.4, 9.15.9 and 9.15.10 and Theorem 9.14.16. Outside (O1-K), Krasner approximability over $L$ does not occur on (O). This would give $\delta^* = \delta_1$.
3. Use on (O1-W, cont). The criterion is Proposition 9.16.19. One form to test is whether the orbit of $t_1$ under the Galois group of $U^{sep}/U^r$, acting on the closure of $U^{ac}$, is finite. This needs a theorem of Ax-Sen-Tate type over the perfect field $K^*$. We must check that such a theorem holds in characteristic $p$ for perfect henselian fields of rank one before we use it. The bound $\operatorname{dist}(t_1, \hat S_L) \le C$ of Proposition 9.16.10 and the fact that late approximants of $t_1$ over $L$ are not Krasner approximants (Corollary 9.14.4) are the other inputs. A first test is the explicit fields of Theorem 9.8.15 and Examples 9.5.23 and 9.5.24, although we do not know whether they lie in cell 4 (Question 9.8.17). An example with $\delta^* < \delta^{ac}$ and $A(U) = N(U)$, or the reverse, would calibrate the method.

A secondary target goes the other way. By Proposition 9.16.24, FIN at each $k(x, u)$ is equivalent to the absence of (IT') at each $h(k(x, u))$. One test is $u = \sum_nc_nx^{\beta_n}$ with $\beta_n \in \Gamma$ increasing to a real limit and $\beta_{n + 1} - \beta_n \in p^{k_n}\Gamma$ with $k_n \to \infty$. Such $\beta_n$ exist, because $\Gamma$ is dense in $\mathbb{R}$ when $m \ge 2$. The question is whether an Artin-Schreier tower $\theta_{j + 1}^p - \theta_{j + 1} = \theta_j/x^{\gamma_j}$ stays immediate over $h(k(x, u))$, and how it compares with the blocking results of Theorems 9.12.7 and 9.13.1. A positive construction would answer Question 9.15.21, part 3, for data outside the known classes, and a proof that such towers are always blocked would prove FIN at each such $U$. Theorem 9.5.48 of Section 9.5 later gave a test element of this form, $g_0 = \sum_jt^{\varepsilon_j}$ with $\varepsilon_j \in p^j\Gamma$ increasing to a real limit, and Theorem 9.5.48 and Corollary 9.5.49 give (IT') for $h(k(x, g_0))$, with the value group $\Gamma \cong \mathbb{Z}^m$ (Remark 9.5.50, point 3). They use the polynomial $X^p - zX$ with monomial constants, not the Artin-Schreier tower above. They do not show that their fields lie in cell 4, and they do not show that their towers are towers of the alternating exchange.

### Exercises

1. Let $K = \mathbb{Q}$, $E = \mathbb{Q}(\sqrt 2)$ and $A = \mathbb{Q}(\sqrt 2)$. Show that $[AE : E] \ne [A : K]$. Which hypothesis of Lemma 9.16.1, part 2, fails? Hint: $AE = E$.
2. Let $B = k(s)$ with the $s$-adic valuation, normalized by $\nu(s) = 1$, and let $y = s^{1/2}$ in an algebraic closure. Show that $\nu(y - B)$ has the largest element $1/2$. Which hypothesis of Fact C fails? Hint: $\nu(c) \in \mathbb{Z} \cup \{\infty\}$ for $c \in B$, so $\nu(y - c) = \min(1/2, \nu(c))$.
3. Let $\theta$ be as in Example 9.16.20. Show that $\nu(\theta - N(U))$ has the largest element $-\gamma/p$, and explain why this agrees with Fact C. Hint: Example 9.16.20, part 1, gives the ramification index $p$.
4. Let $p = 2$ in Example 9.16.20. Show directly that $\nu(\theta - c_1) = -\gamma/4$ and $\nu(\theta - c_2) = -\gamma/8$. Hint: $(\theta - c)^2 - (\theta - c) = \pi^{-1} - c^2 + c$.
5. Show that $K^*(\theta)/K^*$ in Example 9.16.20 is an immediate extension of degree $p$, so its defect is $p$. Hint: a polynomial $X^p - X - b$ is irreducible over a field of characteristic $p$ if it has no root there. Use Theorem 9.16.18, part 1.
6. Let $\ell \ne p$ be a prime, and let $K' = K_0^h(x_1^{1/\ell})$. Show directly that $[K' \cdot N(U) : N(U)] = \ell$ and that $K' \cdot N(U)/N(U)$ has the ramification index $\ell$. Compare with Proposition 9.16.25, part 2. Hint: $\nu(x_1)/\ell \notin \Gamma$, and the degree is at most $\ell$.
7. Show that the algebraic closure of $\mathbb{Q}_p$ is not complete. Hint: $\mathbb{Q}_p$ has only finitely many extensions of each degree in a fixed algebraic closure. Let $K_n$ be the compositum of those of degree at most $n$. Each $K_n$ is complete, and a proper closed subspace has no interior points. Use the theorem of Baire as in the proof of Theorem 9.16.8.
8. Let $F$ lie in cell 4. Show that Proposition 9.16.15 with $K' = N(U)$ and $Y = t_1$ never applies. Hint: Corollary 9.16.12, part 1, and $t_1 \notin L$, which is the closure of $N(U)$.
9. Let $H \subseteq \mathbb{M}$ be a henselian field with a divisible value group and an algebraically closed residue field. Show that (IT') holds for $H$ if and only if $H$ has an infinite separable algebraic extension. Hint: each finite extension of $H$ is immediate, and Lemma 9.16.23.

### What this section does not prove

- It does not prove FIN of Question 9.7.4 at any base on (O), and it gives no field where FIN fails.
- It does not decide whether (O), (O1-K) or (O1-W, disc) is empty.
- It does not prove (IT') for any $h(k(x, u))$ with value group $\mathbb{Z}^m$. Only one step of such a chain is known (Propositions 9.5.5, part 2, and 9.16.17).
- It does not decide whether the field $F'$ of Proposition 9.16.24 lies in cell 4.
- It does not prove the finiteness of $\operatorname{IC}(K^*(t_1)/K^*)$, and it does not check [DG, Proposition 8.4].
- It does not check the proofs of [Du22, Theorem 6.2], [Du, Theorem 1.1], [Du21, Theorem 1.1], [Kuh10c, Lemma 3.7 and Proposition 3.16], [ER2, Lemma 4.6] or [KT18, Lemma 2.4]. Each statement that uses one of them says so. Section 9.104 refutes the forward direction of [KT18, Lemma 2.4(b)] in characteristic $p$, so no statement of this section rests on it.
- It does not prove that FIN fails on the bi-closed fields of (O1-W, disc) with $\delta(F) = 2$.
- It does not prove M on any class of cell 4.
- It does not prove $\mathrm{Res}(p, 4)$, or local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemma 9.16.1, Lemma 9.16.23 and Facts A to C are standard. We give full proofs.
- Theorem 9.16.2, Corollary 9.16.4, part 1, Proposition 9.16.6, Lemma 9.16.9, Proposition 9.16.10, Lemma 9.16.11, Corollary 9.16.12, Proposition 9.16.19 and Proposition 9.16.25 are results of this project with complete proofs. They rest on the statements of other sections that they cite.
- Corollary 9.16.4, part 2, holds at $\delta(F) = 1$ with no outside input (Corollary 9.103.11), and it is open at $\delta(F) = 2$ (Section 9.104). Proposition 9.16.7 and Theorem 9.16.8 are relative to [Du22, Theorem 6.2], except the equivalence of parts 1 and 2 of Theorem 9.16.8. Proposition 9.16.14 is relative to [Du, Theorems 1.1 and 4.2] in part 1 and to [Du21, Theorem 1.1] in part 2. Proposition 9.16.15, Corollary 9.16.16 and Theorem 9.16.18, part 4, are relative to [Kuh10c, Lemma 3.7]. Corollary 9.16.16, part 1, and Proposition 9.16.17 are relative to [ER2, Lemma 4.6]. Theorem 9.16.18, parts 1 to 3 and 5, use standard facts of ramification theory. Proposition 9.16.24 is a result of this project, and its part 2 is Proposition 9.5.12, part 2.
- Examples 9.16.3 and 9.16.20 are computations. Remarks 9.16.13, 9.16.21, 9.16.22 and 9.16.26 are remarks. Question 9.16.27 is open, and the strategy after it is a plan.
- A reading inside the project (research notes, round 11, with a referee report on them) checked the proofs of these statements in an earlier form. This section makes these repairs. Proposition 9.16.7 uses Dutta's set $\nu(t_1 - U^{ac})$ in place of $\nu(t_1 - U)$, with Fact C, case (b), for the missing step. Corollary 9.16.12 cites Theorem 9.11.10, part 2, and Corollary 9.11.6, part 1, for the types. Proposition 9.16.14, part 1, uses [Du, Theorem 1.1] to compute the induced valuation on $L(Y)$ in $\mathbb{M}$. Proposition 9.16.24, part 1, first passes to the separable field $A_Y$, because $A(U)$ need not be separable over $N(U)$ when $u \ne t_2$. Proposition 9.16.25 covers only the steps in $K_0^{ac} \cdot N(U)$. Remark 9.16.21, item 5, proves that $K^*$ has an infinite separable algebraic extension. Remark 9.16.22, item 6, states the hypotheses of [ER2, Theorem 1.4] correctly. The authors of [DG] are A. Dutta and R. Ghosh.
- The notes contain discussions of the subclasses of (O) and of possible counterexamples (Sections 3 and 4 of the notes). The referee report asks that they stay out of the main text. We keep only the short Remarks 9.16.22 and 9.16.26.
- No outside expert has read this section.
- None of these statements is in Lean. For the field $F_{ex}$ of the Lean form of Setting 9.71.6, Theorem 9.16.2, part 1, and the first claim of part 3 are named statements in Lean, which are not proved, and Lean proves from them a consequence of part 3 (tamnd/singularity-lean#1197 and #1203).

### Notes and references

The statements of this section come from the eleventh round of research notes on Target T5 and from the referee report on it. Theorem 9.16.2, Corollary 9.16.4, Propositions 9.16.6, 9.16.7 and 9.16.10, Theorem 9.16.8, Lemma 9.16.9, Corollary 9.16.12, Proposition 9.16.14, Proposition 9.16.15, Corollary 9.16.16, Proposition 9.16.17, Theorem 9.16.18, Lemma 9.16.23 and Propositions 9.16.24 and 9.16.25 are from the notes. Proposition 9.16.19, item 5 of Remark 9.16.21, item 5 of Remark 9.16.22 and the strategy after Question 9.16.27 are from the referee report. The proofs here were written for this section. Examples 9.16.3 and 9.16.20, the form of Lemma 9.16.11 with balls and the exercises are new.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: approximation types through Definition 3.58.2, the Zorn argument in Lemma 9.16.23, and Theorem 3, through Theorem 4.2.6, in Remark 9.16.21, item 7.
- [Kuh10c] F.-V. Kuhlmann, Value groups, residue fields and bad places of rational function fields, Trans. Amer. Math. Soc. 356 (2004), arXiv 1003.5685. Used: Lemma 3.7 in Remark 9.16.13, Proposition 9.16.15, Corollary 9.16.16 and Theorem 9.16.18, part 4; Lemma 3.6 as the source of Fact C; Theorem 1.2 and Proposition 3.16 in Remarks 9.16.21 and 9.16.26.
- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), 927-958, arXiv 1701.05508. Used: Lemma 4.6 in Corollary 9.16.16 and Proposition 9.16.17; Theorem 1.4 and Proposition 5.3 in Remark 9.16.22; Lemma 5.1 in Remark 9.16.21 and in step 1 of the strategy.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Used: Theorem 1.1 in Remark 9.16.22, item 3, as a result that does not apply.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010). Used: Lemma 2.14(k) in Remark 9.16.21, item 4, and in step 1 of the strategy. We have not checked it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the completeness of finite dimensional spaces over a complete field, the facts on the absolute ramification field in Theorem 9.16.18, and the multiplicativity of the defect in Proposition 9.16.25.
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter VI, Theorem 1.12, in Lemma 9.16.1; the linear disjointness of separable and purely inseparable extensions (Chapter V, Section 6) and of regular extensions (Chapter VIII, Section 4); the theorem of Artin and Schreier in Remark 9.16.21, item 5.
- [Du] A. Dutta, Extensions of valuations to rational function fields over completions, arXiv 2203.04801. Used: Theorem 1.1, Theorem 4.2 and the cases of its introduction in Proposition 9.16.14. Proposition 1.5 is no longer used (Corollary 9.16.4).
- [Du21] A. Dutta, Minimal pairs, minimal fields and implicit constant fields, J. Algebra 588 (2021). Used: Theorem 1.1, as quoted in [Du22, Introduction], in Proposition 9.16.14, part 2. We have not read [Du21] itself.
- [Du22] A. Dutta, On the implicit constant fields and key polynomials for valuation algebraic extensions, J. Commut. Algebra 14 (2022), arXiv 2111.14344. Used: Section 5 and Theorem 6.2 in Proposition 9.16.7; Corollary 6.3 in Remark 9.16.22.
- [DK23] A. Dutta and F.-V. Kuhlmann, Tame key polynomials, J. Algebra 629 (2023). Used: Theorem 1 and Corollary 2 in Remark 9.16.22, as results that do not apply.
- [DG] A. Dutta and R. Ghosh, Relative approximation degrees and the henselian rationality problem over perfect fields, preprint, arXiv 2609.03451. Used: Propositions 8.4, 8.6 and 8.7 and Problem 9.2 as comparisons in Proposition 9.16.6, Proposition 9.16.14 and Remark 9.16.21. No result of [DG] is used in a proof.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used formerly: Lemma 2.4, through Corollary 9.15.18, in Corollary 9.16.4, part 2, and in Remark 9.16.21, item 3. These statements now rest on Section 9.103 at $\delta(F) = 1$. We have not checked the proof of Lemma 2.4. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
