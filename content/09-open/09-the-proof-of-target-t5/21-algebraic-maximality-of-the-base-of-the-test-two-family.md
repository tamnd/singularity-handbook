---
title: "Algebraic maximality of the base of the Test 2 family"
nodes: []
sources: [Kap42, Kuh10, Kuh10b, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Algebraic maximality of the base of the Test 2 family

Section 9.20 reduces the Test 2 family with $\vartheta^\circ = \vartheta$ to one henselian field, $L = h(B)$ with $B = k(u_1, u_2, w)$. If $L$ is algebraically maximal, then every datum of Test 2 type with $\vartheta^\circ = \vartheta$ lies in cell 3 and M holds for it (Proposition 9.20.23, part 4). Question 9.20.33 asks whether $L$ has an immediate algebraic extension outside its completion. This section studies the field $L$. It does not decide the question, but it reduces it to a concrete question about the Hahn field $H = k((u^{\Gamma_0}))$, and it excludes the natural candidates for a negative answer.

We prove four main facts. First, $L$ has no proper immediate purely inseparable extension. In fact each extension $L(\sqrt c)$ with $c \notin L^2$ is ramified (Theorem 9.21.9). The proof splits $w^{1/2} = P + u_2^{1/2}Q$ into the even and odd parts of $w$, and the key fact is that the distances of $P$ and $Q$ to $L$ lie in two different cosets of the value group. Second, as a consequence, every Artin-Schreier defect extension of $L$, or of a tame extension of $L$ of odd degree, is independent, and its roots lie in a Hahn field (Propositions 9.21.13 and 9.21.14). Third, these facts give the equivalence theorem: $L$ is algebraically maximal if and only if $L$ is relatively algebraically closed in $H$, if and only if each element of $H$ that is algebraic over $B$ lies in the closure of $B$, if and only if regime (A) of Section 9.20 is empty for $\vartheta^\circ = \vartheta$ (Theorem 9.21.16). Fourth, the natural candidates fail. Elements of degree one in $w$ and elements with finite negative support give no immediate Artin-Schreier extension (Lemma 9.21.17 and Proposition 9.21.19). The even part $W_e$ of $w$ would give a negative answer if it were algebraic over $B$ (Proposition 9.21.23), but $W_e$ is transcendental over $B$ (Theorem 9.21.26).

The section ends with the question whether $L$ is relatively algebraically closed in $H$ (Question 9.21.28), and with a plan for it. Section 9.20 now states Proposition 9.20.24 for every algebraically closed field $k$ of characteristic $2$, and so the results of this section hold for every such $k$.

The tools are Hahn series and the Frobenius map, Kaplansky's lemma on best approximations, Hensel's lemma, Krasner's lemma, the defect of a finite extension of a henselian field, $2$-bases, and an additive form of Ostrowski's lemma for difference fields. Each statement that uses a result from outside the handbook says so.

### Setting

We keep the setting of Section 9.20. Let $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $G = \mathbb{Q}\Gamma_0$. Let $k$ be an algebraically closed field of characteristic $2$. We make no other assumption on $k$. Let $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^G))$. The field $\mathbb{M}$ is complete and algebraically closed. Put $u_1 = u^1$, $u_2 = u^{\sqrt2}$ and $K_0 = k(u_1, u_2)$. For a subfield $F$ of $\mathbb{M}$, $F^{ac}$ is its algebraic closure in $\mathbb{M}$, the closure of $F$ is its closure in $\mathbb{M}$ (it is the completion of $F$), and $h(F)$ is the henselization of $F$ in $\mathbb{M}$. For $y \in \mathbb{M}$ we write $\operatorname{dist}(y, F) = \sup\nu(y - F)$, a real number or $\infty$. We write $\varphi(X) = X^2 + X$. This map is additive.

We keep the data of Test 2: $\lambda = \sqrt2 - 1$, $\lambda^n = A_n + B_n\sqrt2$ with $A_n, B_n \in \mathbb{Z}$, $s_n = 1 - \lambda^n$, $\tau_n = u^{s_n}$, $w = \sum_{n \ge 1}\tau_n$, $\vartheta = u_1^{-2}w$ and $t_1 = \varphi(\vartheta)$. Put
$$B = K_0(\vartheta) = K_0(w) = k(u_1, u_2, w), \qquad L = h(B).$$
Since $\lambda^{n+1} = \lambda^n(\sqrt2 - 1)$, we have $A_{n+1} = -A_n + 2B_n$ and $B_{n+1} = A_n - B_n$, with $A_1 = -1$ and $B_1 = 1$. By induction $A_n$ is odd and $B_n \equiv n \pmod 2$. So $s_n = (1 - A_n) - B_n\sqrt2$ lies in $2\Gamma_0$ if and only if $n$ is even, and $s_n - \sqrt2 \in 2\Gamma_0$ if $n$ is odd.

We use these facts from Section 9.20.

- (F1) The element $w$ is transcendental over $K_0$, and each field $F$ with $K_0 \subseteq F \subseteq H$ is immediate over $K_0$: its value group is $\Gamma_0$ and its residue field is $k$ (Lemma 9.20.2, parts 2 and 4).
- (F2) The field $H$ is henselian, so $L \subseteq H$, and $L$ lies in the closure of $B$ (Lemma 3.57.1, parts 1 and 3).

Groups of odd index. Throughout, $\Gamma$ is a subgroup of $G$ with $\Gamma_0 \subseteq \Gamma$ and $[\Gamma : \Gamma_0]$ finite and odd. We put
$$H_\Gamma = k((u^\Gamma)), \quad K_\Gamma = k(u^g : g \in \Gamma), \quad B_\Gamma = K_\Gamma(w), \quad L_\Gamma = h(B_\Gamma).$$
The Hahn field $H_\Gamma$ is henselian and maximally complete [Kap42], so $L_\Gamma \subseteq H_\Gamma$. Each field between $K_\Gamma$ and $H_\Gamma$ has value group $\Gamma$ and residue field $k$. For $\Gamma = \Gamma_0$ these fields are $H$, $K_0$, $B$ and $L$.

Hahn series. For $c = \sum_e c_eu^e \in \mathbb{M}$ we write $c_e$ for the coefficient of $u^e$ and $\operatorname{supp}(c)$ for the support. The support is a well-ordered subset of $G$. Since $k$ is perfect, $c^2 = \sum_e c_e^2u^{2e}$ and $c^{1/2} = \sum_e c_e^{1/2}u^{e/2}$, and both maps commute with sums of summable families.

Words. A valued field $F$ is *algebraically maximal* if it has no proper immediate algebraic extension, and *separable-algebraically maximal* if it has no proper immediate separable algebraic extension. An *Artin-Schreier extension* of $F$ is an extension $F(y)/F$ with $\varphi(y) \in F$ and $y \notin F$. It is a Galois extension of degree $2$, and its other root is $y + 1$. A field $F$ is *relatively algebraically closed* in a field $F' \supseteq F$ if each element of $F'$ that is algebraic over $F$ lies in $F$. A polynomial $A \in k[X]$ is *additive* if $A(X + Y) = A(X) + A(Y)$. In characteristic $2$ these are the polynomials $\sum_jc_jX^{2^j}$. For a finite extension $F'/F$ of a henselian field, with ramification index $e$ and residue degree $f$, we have $[F' : F] = d\,e\,f$, where the defect $d$ is a power of $2$ [Kuh-book]. The extension is immediate if and only if $e = f = 1$.

We use these results of other sections by number.

- Lemma 3.57.1, Proposition 3.58.12 and Question 3.59.23.
- Theorem 4.2.9 (Krasner's lemma).
- Lemma 9.2.2.
- Definition 9.20.1, Lemma 9.20.2, Corollary 9.20.18, Propositions 9.20.23 and 9.20.24, Example 9.20.25, Question 9.20.33, and Exercise 2 of Section 9.20.

### Artin-Schreier equations in Hahn fields

**Lemma 9.21.1 (the roots in $\mathbb{M}$).** Let $c \in H_\Gamma$. Write $c = c_- + c_0 + c_+$, where $c_-$ is the sum of the terms of $c$ with negative exponents, $c_0 \in k$ is the coefficient of $u^0$, and $c_+$ is the sum of the terms with positive exponents. Then the sums
$$y_- = \sum_{j \ge 1}c_-^{1/2^j}, \qquad y_+ = \sum_{j \ge 0}c_+^{2^j}$$
define elements $y_- \in \mathbb{M}$ and $y_+ \in H_\Gamma$. Let $y_0 \in k$ with $y_0^2 + y_0 = c_0$. Then $y = y_- + y_0 + y_+$ satisfies $\varphi(y) = c$, and the roots of $\varphi(X) = c$ in $\mathbb{M}$ are $y$ and $y + 1$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. Nart and Novacoski give the same formula for Artin-Schreier equations over Hahn fields [NN25, Lemma 3.13]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We may assume $c_- \ne 0$. Let $X = \operatorname{supp}(c_-)$ and $g = \min X < 0$. Then $2^{-j}X \subseteq [g/2^j, 0)$. Let $v_1 > v_2 > \cdots$ be a strictly decreasing sequence in $\bigcup_{j \ge 1}2^{-j}X$. All its terms are below $v_1 < 0$, and an element of $2^{-j}X$ is at least $g/2^j$, so the sequence lies in the union of the sets $2^{-j}X$ with $g/2^j < v_1$. These are finitely many well-ordered sets, so the sequence is finite. Hence the union is well-ordered. A given exponent $e < 0$ comes from the $j$ with $2^je \in X$, and $2^je \ge g$ holds only for finitely many $j$. So the family $(c_-^{1/2^j})_{j \ge 1}$ is summable, and $y_- \in \mathbb{M}$. The values $\nu(c_+^{2^j}) = 2^j\nu(c_+)$ tend to $\infty$, so $y_+$ converges in the complete field $H_\Gamma$. Since squaring commutes with the sums,
$$y_-^2 = \sum_{j \ge 0}c_-^{1/2^j} = c_- + y_-, \qquad y_+^2 = \sum_{j \ge 1}c_+^{2^j} = y_+ + c_+.$$
So $\varphi(y_-) = c_-$ and $\varphi(y_+) = c_+$ in characteristic $2$, and $\varphi(y_0) = c_0$. By additivity $\varphi(y) = c$. The polynomial $X^2 + X - c$ has the roots $y$ and $y + 1$. $\square$

**Lemma 9.21.2 (when the root lies in $H_\Gamma$).** In Lemma 9.21.1, for $g \in \Gamma$ with $g < 0$ and $g \notin 2\Gamma$, put
$$S_g(c) = \sum_{i \ge 0}(c_{2^ig})^{1/2^i}.$$
This is a finite sum.

1. Each exponent of $y_-$ outside $\Gamma$ has the form $g/2^m$ with $m \ge 1$ and $g$ as above, and the coefficient of $y_-$ at $g/2^m$ is $S_g(c)^{1/2^m}$.
2. The following are equivalent: $y \in H_\Gamma$; $y_- \in H_\Gamma$; $S_g(c) = 0$ for each $g \in \Gamma$ with $g < 0$ and $g \notin 2\Gamma$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The method is that of Nart and Novacoski [NN25, Lemma 3.9 and Lemma 3.13]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The sum is finite because $c_{2^ig} \ne 0$ needs $2^ig \ge \nu(c)$, and $2^ig$ tends to $-\infty$.

(1) By Lemma 9.21.1 the coefficient of $y_-$ at $e < 0$ is the sum of the elements $(c_{2^je})^{1/2^j}$ over the $j \ge 1$ with $2^je \in \operatorname{supp}(c) \subseteq \Gamma$. Let $e$ be an exponent of $y_-$ with $e \notin \Gamma$. Then $2^je \in \Gamma$ for some $j$. Let $m \ge 1$ be the least such $j$, and put $g = 2^me$. Then $g < 0$, and $g \notin 2\Gamma$, since otherwise $2^{m-1}e \in \Gamma$. For $j < m$ the number $2^je$ is not in $\Gamma$, so it gives nothing. For $j = m + i$ with $i \ge 0$ we have $2^je = 2^ig$, and the term is $(c_{2^ig})^{1/2^{m+i}} = ((c_{2^ig})^{1/2^i})^{1/2^m}$. The sum of these terms is $S_g(c)^{1/2^m}$.

(2) The element $y_0 + y_+$ lies in $H_\Gamma$, so $y \in H_\Gamma$ if and only if $y_- \in H_\Gamma$. If $S_g(c) = 0$ for each $g$, then part 1 shows that $y_-$ has no exponent outside $\Gamma$. If $S_g(c) \ne 0$ for some $g$, then the exponent $g/2$ of $y_-$ is not in $\Gamma$, because $g \notin 2\Gamma$. $\square$

**Lemma 9.21.3 (immediacy in degree two).** Let $F \subseteq \mathbb{M}$ be a subfield and $x \in \mathbb{M}$ with $[F(x) : F] = 2$. Then $F(x)/F$ is immediate if and only if $\nu(x - F)$ has no largest element. This holds for separable and for purely inseparable $x$.

Status: standard. It is the degree $2$ case of Kaplansky's lemma on best approximations [Kap42]. We give the proof.

This statement is not in Lean.

*Proof.* If $F(x)/F$ is immediate, then $\nu(x - F)$ has no largest element by Lemma 9.2.2, part 1. Conversely, assume that $F(x)/F$ is not immediate. By the fundamental inequality $e\,f \le [F(x) : F] = 2$ [Kuh-book], so $e = 2$ or $f = 2$. If $e = 2$, choose $b \in F(x)$ with $\nu(b) \notin \nu(F^\times)$. If $f = 2$, choose $b \in F(x)$ with $\nu(b) = 0$ whose residue is not in the residue field of $F$. In both cases $b \notin F$, so $\{1, b\}$ is a basis of $F(x)$ over $F$, and $\nu(a + a'b) = \min(\nu(a), \nu(a'b))$ for $a, a' \in F$. For $e = 2$ this holds because the two values lie in different cosets of $\nu(F^\times)$. For $f = 2$, if $\nu(a) = \nu(a')$ and $a' \ne 0$, then $(a + a'b)/a'$ has the residue $\overline{a/a'} + \bar b \ne 0$. Write $x = a + a'b$, with $a' \ne 0$ since $x \notin F$. For $d \in F$ we get $\nu(x - d) = \min(\nu(a - d), \nu(a'b)) \le \nu(a'b)$, with equality for $d = a$. So $\nu(x - F)$ has the largest element $\nu(a'b)$. $\square$

**Lemma 9.21.4 (the remainder test).** Let $F \subseteq H_\Gamma$ be a henselian field with value group $\Gamma$ and residue field $k$. Let $c \in F$, and let $y \in \mathbb{M}$ with $\varphi(y) = c$ and $y \notin F$. Put $V(c) = \{\nu(c + \varphi(d)) : d \in F\}$.

1. If some $c' = c + \varphi(d)$ with $d \in F$ has $\nu(c') < 0$ and $\nu(c') \notin 2\Gamma$, then $\nu(c')$ is the largest element of $V(c)$, and $\nu(y + d) = \nu(c')/2 \notin \Gamma$. So $F(y)/F$ is ramified, and it is not immediate.
2. Otherwise $V(c)$ has no largest element, $V(c) \subseteq 2\Gamma \cap (-\infty, 0)$, $\nu(y - d) = \nu(c + \varphi(d))/2$ for each $d \in F$, and $\operatorname{dist}(y, F) = \sup V(c)/2 \le 0$. In this case $F(y)/F$ is immediate.

So $F(y)/F$ is immediate if and only if $V(c)$ has no largest element.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. Example 9.20.25 is a case of part 1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $d \in F$ and $c' = c + \varphi(d)$. Then $\varphi(y + d) = c'$, and the roots of $\varphi(X) = c'$ are $y + d$ and $y + d + 1$, which are not in $F$. We look at $\delta = \nu(c')$.

If $\delta > 0$, the residue polynomial of $X^2 + X - c'$ is $X^2 + X$, with the simple roots $0$ and $1$, so Hensel's lemma gives a root in $F$. This is excluded. If $\delta = 0$, choose $b \in k$ with $b^2 + b$ equal to the residue of $c'$. Then $\nu(c' + \varphi(b)) > 0$, and $y + d + b$ would lie in $F$ as before. This is excluded too. So $\delta < 0$ for each $d$.

Let $\delta < 0$ with $\delta \notin 2\Gamma$. For $e \in F$, $\nu(\varphi(e)) = 2\nu(e) \in 2\Gamma$ if $\nu(e) < 0$, and $\nu(\varphi(e)) \ge 0$ otherwise. So $\nu(\varphi(e)) \ne \delta$, and $\nu(c' + \varphi(e)) = \min(\delta, \nu(\varphi(e))) \le \delta$. Since $c + \varphi(d + e) = c' + \varphi(e)$, this shows that $\delta$ is the largest element of $V(c)$. By Exercise 2 of Section 9.20, $\nu(y + d) = \delta/2$, which is not in $\Gamma$. This proves part 1.

Let $\delta = 2g$ with $g \in \Gamma$. Choose $e_1 \in F$ with $\nu(e_1) = g$, let $r \in k^\times$ be the residue of $c'/e_1^2$, and choose $e_2 \in F$ with residue $r^{1/2}$. For $e = e_1e_2$ the element $c'/e^2$ has the residue $1$, so $\nu(c' + e^2) > \delta$. Also $\nu(e) = g > \delta$, because $\delta < 0$. So $\nu(c' + \varphi(e)) > \delta$, and $\delta$ is not the largest element of $V(c)$.

So if no element of $V(c)$ is negative and outside $2\Gamma$, then all elements of $V(c)$ are negative and in $2\Gamma$, and $V(c)$ has no largest element. For each $d$, Exercise 2 of Section 9.20 gives $\nu(y + d) = \nu(c + \varphi(d))/2$. In characteristic $2$, $y - d = y + d$, so $\nu(y - F) = V(c)/2$ has no largest element, and Lemma 9.21.3 shows that $F(y)/F$ is immediate. $\square$

### The even and odd parts of $w$

**Lemma 9.21.5 (groups of odd index).** Let $\Gamma$ be as in the setting, and $n = [\Gamma : \Gamma_0]$.

1. $\Gamma \cap \frac12\Gamma_0 = \Gamma_0$, and $2\Gamma \cap \Gamma_0 = 2\Gamma_0$.
2. The numbers $0$, $\frac12$, $\frac{\sqrt2}2$ and $\frac{1 + \sqrt2}2$ lie in four different cosets of $\Gamma$ in $\mathbb{R}$.
3. A nonzero element of $\Gamma$ lies in $2^j\Gamma$ for only finitely many $j$.

Status: elementary. It comes from the round 16 research notes.

Lean: in `Singularity.T5TestTwoExponents` (tamnd/singularity-lean#1012), where `IsOddIndex Δ` says that $\Gamma_0 \subseteq \Delta$ and that $[\Delta : \Gamma_0]$ is finite and odd. Part 1 is `Singularity.T5TestTwoExponents.IsOddIndex.mem_gamma0_of_two_mul_mem` (the first equality) and `Singularity.T5TestTwoExponents.IsOddIndex.two_inf_gamma0` (the second equality). Part 2 is `Singularity.T5TestTwoExponents.IsOddIndex.half_sub_half_mem_iff`: the class of $\frac{a + b\sqrt2}2$ modulo $\Gamma$ is given by the classes of $a$ and $b$ modulo $2$. Part 3 is `Singularity.T5TestTwoExponents.IsOddIndex.finite_two_pow_dvd`. In Lean $\Gamma$ is a subgroup of $\mathbb{R}$.

*Proof.* (1) Let $g \in \Gamma$ with $2g \in \Gamma_0$. The order of $g + \Gamma_0$ in $\Gamma/\Gamma_0$ divides $n$, so $ng \in \Gamma_0$. Since $n$ is odd, $g = ng - \frac{n-1}2(2g) \in \Gamma_0$. This gives the first equality. If $2g \in \Gamma_0$ with $g \in \Gamma$, then $g \in \Gamma_0$, so $2g \in 2\Gamma_0$. This gives the second.

(2) The differences of the four numbers are $\pm\frac12$, $\pm\frac{\sqrt2}2$, $\pm\frac{1 + \sqrt2}2$ and $\pm\frac{1 - \sqrt2}2$. They lie in $\frac12\Gamma_0 \setminus \Gamma_0$, so not in $\Gamma$ by part 1.

(3) We have $n\Gamma \subseteq \Gamma_0$, so $\Gamma \subseteq \frac1n\Gamma_0$, a free abelian group with the basis $\frac1n, \frac{\sqrt2}n$. If $g \in 2^j\Gamma$ for infinitely many $j$, both coordinates of $g$ in this basis are divisible by infinitely many powers of $2$, so $g = 0$. $\square$

**Lemma 9.21.6 (accumulation points of supports).** For a well-ordered set $X \subseteq \mathbb{R}$, call $\alpha \in \mathbb{R}$ an accumulation point of $X$ if $\alpha$ is the limit of a strictly increasing sequence in $X$. Let $e$ be an element of the closure of $B_\Gamma$, for example $e \in L_\Gamma$. Then every accumulation point of $\operatorname{supp}(e)$ lies in $\Gamma$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

Lean: `Singularity.T5TestTwoHahn.isAccPt_mem_of_isInClosure_BD` (tamnd/singularity-lean#1016), for $e$ in the closure of $B_\Gamma$, and `Singularity.T5TestTwoHahn.isGood_support_of_mem_BD` for $e \in B_\Gamma$. The main step of the proof, on sumsets of good sets, is `Singularity.T5TestTwoHahn.isGood_add`, and the last step is `Singularity.T5TestTwoHahn.IsSupportClass.of_isInClosure`. In Lean the exponents are real numbers, $\Gamma$ is any subgroup of $\mathbb{R}$ that contains $\Gamma_0$, and $B_\Gamma = K_\Gamma(u_1^{-1}w)$ is a subfield of `HahnSeries ℝ k`. The case $e \in L_\Gamma$ is not stated in Lean.

*Proof.* Call a set $X \subseteq \Gamma$ good if it is well-ordered and all its accumulation points lie in $\Gamma$. A subset of a good set is good. A finite union of good sets is good, since a strictly increasing sequence in the union has a strictly increasing subsequence in one of the sets.

Let $X, Y$ be good. The sumset $X + Y$ is well-ordered (the standard fact behind the multiplication of Hahn series). Let $(x_i + y_i)$ be a strictly increasing sequence in $X + Y$ with the limit $\alpha$. A sequence in a well-ordered set has a nondecreasing subsequence: it has a monotone subsequence, and a nonincreasing sequence in a well-ordered set is eventually constant. So we may assume that $(x_i)$ and $(y_i)$ are nondecreasing. They are bounded above, since $x_i \le \alpha - \min Y$ and $y_i \le \alpha - \min X$. Let $x$ and $y$ be their limits. Then $x \in X$ if $(x_i)$ is eventually constant, and $x$ is an accumulation point of $X$ otherwise. In both cases $x \in \Gamma$, and in the same way $y \in \Gamma$. So $\alpha = x + y \in \Gamma$, and $X + Y$ is good.

The supports of the monomials $u^g$ with $g \in \Gamma$ are points. The support of $w$ is $\{s_n\}$, with the single accumulation point $1 \in \Gamma$. Since $\operatorname{supp}(ab) \subseteq \operatorname{supp}(a) + \operatorname{supp}(b)$ and $\operatorname{supp}(a + b) \subseteq \operatorname{supp}(a) \cup \operatorname{supp}(b)$, each element of the ring $k[u^g : g \in \Gamma][w]$ has a good support. Let $b \ne 0$ be in this ring. Write $b = au^g(1 - x)$ with $a \in k^\times$, $g = \nu(b)$ and $\nu(x) > 0$. The support $S$ of $x$ is good, and it lies in $[\delta, \infty)$ with $\delta = \nu(x) > 0$. Then $1/b = a^{-1}u^{-g}\sum_{m \ge 0}x^m$, and its support lies in $-g + \bigcup_{m \ge 0}mS$, where $mS$ is the sumset of $m$ copies of $S$ and $0S = \{0\}$. The points of $mS$ are at least $m\delta$. So below a bound $R$ the union is contained in the finite union of the good sets $mS$ with $m \le R/\delta$. An accumulation point $\alpha$, and a decreasing sequence, lie below such a bound, so $\bigcup_m mS$ is good. Hence every element of $B_\Gamma$ has a good support.

Let $e$ be in the closure of $B_\Gamma$, and let $\alpha$ be an accumulation point of $\operatorname{supp}(e)$. Choose $b \in B_\Gamma$ with $\nu(e - b) > \alpha + 1$. Then $e$ and $b$ have the same coefficients below $\alpha + 1$, so $\alpha$ is an accumulation point of $\operatorname{supp}(b)$, and $\alpha \in \Gamma$. Finally $L_\Gamma$ lies in the closure of $B_\Gamma$ by Lemma 3.57.1, part 1. $\square$

**Proposition 9.21.7 (the even and odd parts of $w$).** Put, with $n \ge 1$ in all sums,
$$W_e = \sum_{n \text{ even}}\tau_n, \quad W_o = \sum_{n \text{ odd}}\tau_n, \quad P = \sum_{n \text{ even}}u^{s_n/2}, \quad Q = \sum_{n \text{ odd}}u^{(s_n - \sqrt2)/2}.$$

1. $P, Q \in H$, $W_e = P^2$, $W_o = u_2Q^2$ and $w = W_e + W_o = P^2 + u_2Q^2$. So $w^{1/2} = P + u_2^{1/2}Q$ in $\mathbb{M}$.
2. $\nu(P) = \sqrt2 - 1$ and $\nu(Q) = 1 - \sqrt2$.
3. $\operatorname{dist}(P, L_\Gamma) = \frac12$ and $\operatorname{dist}(Q, L_\Gamma) = \frac{1 - \sqrt2}2$. Neither distance is attained, and $P, Q \notin L_\Gamma$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By the setting, $s_n \in 2\Gamma_0$ for $n$ even and $s_n - \sqrt2 \in 2\Gamma_0$ for $n$ odd. So the exponents of $P$ and $Q$ lie in $\Gamma_0$, and $P, Q \in H$. In characteristic $2$, $P^2 = \sum_{n \text{ even}}u^{s_n} = W_e$ and $u_2Q^2 = \sum_{n \text{ odd}}u^{\sqrt2 + s_n - \sqrt2} = W_o$.

(2) The least exponents are $s_2/2$ and $(s_1 - \sqrt2)/2$. Here $s_2 = 1 - (3 - 2\sqrt2) = 2\sqrt2 - 2$ and $s_1 = 2 - \sqrt2$, so $\nu(P) = \sqrt2 - 1$ and $\nu(Q) = 1 - \sqrt2$.

(3) The partial sums of $P$ lie in $K_0 \subseteq L_\Gamma$, and the error after the term with index $n$ has the value $s_{n+2}/2$, which increases to $\frac12$. So $\operatorname{dist}(P, L_\Gamma) \ge \frac12$. Let $d \in L_\Gamma$ with $\nu(P - d) \ge \frac12$. Since $\frac12 \notin \Gamma$ by Lemma 9.21.5 and $\nu(P - d) \in \Gamma \cup \{\infty\}$, we get $\nu(P - d) > \frac12$. Then $d$ and $P$ have the same coefficients up to $\frac12$, and $\frac12$ is an accumulation point of $\operatorname{supp}(P)$, so also of $\operatorname{supp}(d)$. This contradicts Lemma 9.21.6. So $\nu(P - d) < \frac12$ for each $d \in L_\Gamma$, and the distance is $\frac12$ and is not attained. In particular $P \notin L_\Gamma$. The same argument works for $Q$: the exponents $(s_n - \sqrt2)/2$ increase to $\frac{1 - \sqrt2}2$, which is not in $\Gamma$. $\square$

**Lemma 9.21.8 (distances of sums).** Let $F \subseteq \mathbb{M}$ be a subfield and $y_1, y_2 \in \mathbb{M}$.

1. If $\operatorname{dist}(y_1, F) < \operatorname{dist}(y_2, F)$, then $\operatorname{dist}(y_1 + y_2, F) = \operatorname{dist}(y_1, F)$.
2. $\operatorname{dist}(ty_1, F) = \nu(t) + \operatorname{dist}(y_1, F)$ for $t \in F^\times$, and $\operatorname{dist}(y_1 + a, F) = \operatorname{dist}(y_1, F)$ for $a \in F$.
3. If $F \subseteq H_\Gamma$, $y_1 \in H_\Gamma$, and $\operatorname{dist}(y_1, F)$ is a real number not in $\Gamma$, then $\nu(y_1 - d) < \operatorname{dist}(y_1, F)$ for each $d \in F$. In particular $y_1 \notin F$, and $\nu(y_1) < \operatorname{dist}(y_1, F)$.

Status: elementary. It comes from the round 16 research notes.

This statement is not in Lean.

*Proof.* (1) Put $D = \operatorname{dist}(y_1, F)$, a real number. For $d_1, d_2 \in F$, $\nu(y_1 + y_2 - d_1 - d_2) \ge \min(\nu(y_1 - d_1), \nu(y_2 - d_2))$, so the distance of $y_1 + y_2$ is at least $D$. If $\nu(y_1 + y_2 - d) > D$ for some $d \in F$, choose $d_2 \in F$ with $\nu(y_2 - d_2) > D$. Then $\nu(y_1 - (d - d_2)) > D$, which is impossible. (2) The maps $d \mapsto td$ and $d \mapsto d + a$ are bijections of $F$. (3) Each value $\nu(y_1 - d)$ lies in $\Gamma \cup \{\infty\}$ and is at most the distance, which is finite and not in $\Gamma$. Take $d = 0$ for the last claim. $\square$

### No immediate purely inseparable extension

**Theorem 9.21.9 (no immediate purely inseparable extension).** Let $k$ be an algebraically closed field of characteristic $2$, and let $\Gamma$ be as in the setting.

1. For each $c \in L_\Gamma \setminus L_\Gamma^2$ there is $d \in L_\Gamma$ with $\nu(c^{1/2} - d) \notin \Gamma$. So the extension $L_\Gamma(c^{1/2})/L_\Gamma$ is ramified.
2. $L_\Gamma$ has no proper immediate purely inseparable algebraic extension.

In particular this holds for $L = h(k(u_1, u_2, w))$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked each step, including the identity $\operatorname{dist}(x_0, L_\Gamma) = \frac{\sqrt2}2 + \operatorname{dist}(x_2, L_\Gamma)$ of Step 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 1 (a $2$-basis). The field $B = k(u_1, u_2, w)$ is purely transcendental of degree $3$ over the perfect field $k$, by (F1). So $B = B^2(u_1, u_2, w)$, and the eight monomials $u_1^iu_2^jw^l$ with $i, j, l \in \{0, 1\}$ are a basis of $B$ over $B^2$. The field $K_\Gamma$ is generated over $K_0$ by elements $u^g$ with $(u^g)^n \in K_0$ for the odd number $n = [\Gamma : \Gamma_0]$, so $K_\Gamma/K_0$ and $B_\Gamma/B$ are separable algebraic. A henselization is a separable algebraic extension [Kuh-book], so $L_\Gamma/B$ is separable algebraic. For a finite separable extension $F'/F$ in characteristic $2$ we have $F' = F'^2F$ and $[F' : F'^2] = [F : F^2]$ (Exercise 3). So the eight monomials span $L_\Gamma$ over $L_\Gamma^2$. They are linearly independent over $L_\Gamma^2$, because a linear relation involves finitely many elements, which lie in a finite subextension of $L_\Gamma/B$. Hence each $c \in L_\Gamma$ has a unique expression
$$c = \sum_{i, j, l \in \{0, 1\}}a_{ijl}^2u_1^iu_2^jw^l, \qquad a_{ijl} \in L_\Gamma.$$

Step 2 (four components). By Proposition 9.21.7, part 1, $x = c^{1/2} = \sum a_{ijl}u_1^{i/2}u_2^{j/2}(P + u_2^{1/2}Q)^l$. We collect the terms by the four factors $1$, $u_1^{1/2}$, $u_2^{1/2}$ and $(u_1u_2)^{1/2}$. With $n_0 = a_{001}$ and $n_1 = a_{011}$ this gives
$$x = x_0 + u_1^{1/2}x_1 + u_2^{1/2}x_2 + (u_1u_2)^{1/2}x_3,$$
$$x_0 = a_{000} + n_0P + n_1u_2Q, \quad x_1 = a_{100} + a_{101}P + a_{111}u_2Q, \quad x_2 = a_{010} + n_0Q + n_1P, \quad x_3 = a_{110} + a_{111}P + a_{101}Q.$$
All $x_i$ lie in $H_\Gamma$. The four summands have values in the cosets $\Gamma$, $\frac12 + \Gamma$, $\frac{\sqrt2}2 + \Gamma$ and $\frac{1 + \sqrt2}2 + \Gamma$, which are different by Lemma 9.21.5. So for $d \in L_\Gamma$,
$$\nu(x - d) = \min(\nu(x_0 - d), m), \qquad m = \min\left(\tfrac12 + \nu(x_1), \tfrac{\sqrt2}2 + \nu(x_2), \tfrac{1 + \sqrt2}2 + \nu(x_3)\right),$$
and $m$, if it is finite, is not in $\Gamma$.

Step 3 (the key identity). Assume $(n_0, n_1) \ne (0, 0)$. By Proposition 9.21.7 and Lemma 9.21.8, part 2, $\operatorname{dist}(n_0P, L_\Gamma) = \nu(n_0) + \frac12$ and $\operatorname{dist}(n_1u_2Q, L_\Gamma) = \nu(n_1) + \sqrt2 + \frac{1 - \sqrt2}2 = \nu(n_1) + \frac{1 + \sqrt2}2$, where a distance is $\infty$ if the coefficient is $0$. The two distances lie in the different cosets $\frac12 + \Gamma$ and $\frac{1 + \sqrt2}2 + \Gamma$, or one of them is $\infty$, so they are different. Lemma 9.21.8, parts 1 and 2, gives
$$D_1 := \operatorname{dist}(x_0, L_\Gamma) = \min\left(\nu(n_0) + \tfrac12, \ \nu(n_1) + \tfrac{1 + \sqrt2}2\right).$$
In the same way $\operatorname{dist}(n_0Q, L_\Gamma) = \nu(n_0) + \frac{1 - \sqrt2}2$ and $\operatorname{dist}(n_1P, L_\Gamma) = \nu(n_1) + \frac12$ lie in the different cosets $\frac{1 + \sqrt2}2 + \Gamma$ and $\frac12 + \Gamma$, so
$$\operatorname{dist}(x_2, L_\Gamma) = \min\left(\nu(n_0) + \tfrac{1 - \sqrt2}2, \ \nu(n_1) + \tfrac12\right) = D_1 - \tfrac{\sqrt2}2.$$
This number is finite and lies in $\frac{1 - \sqrt2}2 + \Gamma$ or in $\frac12 + \Gamma$, so it is not in $\Gamma$. By Lemma 9.21.8, part 3, $x_2 \ne 0$ and $\nu(x_2) < D_1 - \frac{\sqrt2}2$. Hence $m \le \frac{\sqrt2}2 + \nu(x_2) < D_1$. Since $D_1$ is the supremum of $\nu(x_0 - L_\Gamma)$, there is $d \in L_\Gamma$ with $\nu(x_0 - d) > m$, and then $\nu(x - d) = m \notin \Gamma$.

Step 4 (the degenerate case). If $n_0 = n_1 = 0$, then $x_0 = a_{000} \in L_\Gamma$ and $\nu(x - a_{000}) = m$. If $m$ is finite, it is not in $\Gamma$. If $m = \infty$, then $x = a_{000} \in L_\Gamma$ and $c \in L_\Gamma^2$, which is excluded. This proves part 1: the value group of $L_\Gamma(x)$ contains $m \notin \Gamma$.

Step 5 (part 2). Let $F/L_\Gamma$ be a proper purely inseparable algebraic extension. Take $y \in F \setminus L_\Gamma$, and let $r \ge 1$ be least with $y^{2^r} \in L_\Gamma$. Then $x = y^{2^{r-1}} \notin L_\Gamma$ and $c = x^2 \in L_\Gamma \setminus L_\Gamma^2$. By part 1, $L_\Gamma(x)/L_\Gamma$ is ramified, so $F/L_\Gamma$ is not immediate. $\square$

For $c = w$ the proof gives $x_0 = P$, $x_2 = Q$ and $m = \frac{\sqrt2}2 + \nu(Q) = 1 - \frac{\sqrt2}2$ (Exercise 1).

Theorem 9.21.9 holds for a much wider class of bases. Theorem 9.33.29 proves it for every series $\sum_nc_nu^{-\delta_n}$ whose exponents satisfy the hypotheses (H0) and (H2) of Section 9.33, in every rank. The proof of Lemma 9.33.27 shows that Lemma 9.21.6 holds in the same generality: its proof uses only that the support of the generator of the base is well ordered and has all its accumulation points in $\Gamma$.

**Corollary 9.21.10 (consequences).** Let $\Gamma$ be as in the setting.

1. Each element of $H_\Gamma$ that is purely inseparable over $L_\Gamma$ lies in $L_\Gamma$. The elements $P$, $Q$, $W_e$ and $W_o$ are not in $L_\Gamma$.
2. $L_\Gamma$ is algebraically maximal if and only if it is separable-algebraically maximal.
3. The extension $L^{1/2} = L(u_1^{1/2}, u_2^{1/2}, w^{1/2})$ of $L$ has degree $8$, ramification index $4$, residue degree $1$ and defect $2$. The step $L(u_2^{1/2}, w^{1/2})/L(u_2^{1/2})$ is immediate of degree $2$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $y \in H_\Gamma$ be purely inseparable over $L_\Gamma$. The field $L_\Gamma(y) \subseteq H_\Gamma$ has value group $\Gamma$ and residue field $k$, so it is immediate over $L_\Gamma$, and Theorem 9.21.9, part 2, gives $y \in L_\Gamma$. Proposition 9.21.7, part 3, gives $P, Q \notin L_\Gamma$. If $W_e \in L_\Gamma$, then $P = W_e^{1/2} \in H$ is purely inseparable over $L_\Gamma$, so $P \in L_\Gamma$, which is false. In the same way $W_o \in L_\Gamma$ would give $Q = (u_2^{-1}W_o)^{1/2} \in L_\Gamma$.

(2) An algebraically maximal field is separable-algebraically maximal. Conversely, let $F/L_\Gamma$ be a proper immediate algebraic extension, and let $F_s$ be the separable closure of $L_\Gamma$ in $F$. Then $F/F_s$ is purely inseparable. If $F_s = L_\Gamma$, then $F/L_\Gamma$ is purely inseparable and immediate, so $F = L_\Gamma$ by Theorem 9.21.9, which is false. So $F_s/L_\Gamma$ is a proper immediate separable algebraic extension.

(3) By Step 1 of the proof of Theorem 9.21.9, $\{u_1, u_2, w\}$ is a $2$-basis of $L$, so $L^{1/2} = L(u_1^{1/2}, u_2^{1/2}, w^{1/2})$ and $[L^{1/2} : L] = [L : L^2] = 8$. The Frobenius map is an isomorphism from $L^{1/2}$ onto $L$, so the value group of $L^{1/2}$ is $\frac12\Gamma_0$ and its residue field is $k^{1/2} = k$. So $e = [\frac12\Gamma_0 : \Gamma_0] = 4$, $f = 1$ and $d = 8/4 = 2$. Put $L' = L(u_2^{1/2})$ and $\Gamma' = \Gamma_0 + \mathbb{Z}\frac{\sqrt2}2$. Then $L' \subseteq k((u^{\Gamma'}))$ has value group $\Gamma'$. By Proposition 9.21.7, $w^{1/2} = P + u_2^{1/2}Q \in k((u^{\Gamma'}))$, so $L'(w^{1/2})$ also has value group $\Gamma'$ and residue field $k$. The degree $[L'(w^{1/2}) : L']$ is $2$, since $u_2$ and $w$ are part of a $2$-basis of $L$. $\square$

Part 3 shows that $L$ is not inseparably defectless, so Theorem 9.21.9 is a statement about extensions of degree $2$ of $L_\Gamma$ itself and does not follow from a statement on defectless fields. The field $L' = L(u_2^{1/2})$ has a value group of index $2$ over $\Gamma_0$, so it is not one of the fields $L_\Gamma$. The element $w = P^2 + u_2Q^2$ has the shape of the element $s = x^p + ty^p$ in Example 2.2 of [Kuh18].

### Reduction to Artin-Schreier steps

**Proposition 9.21.11 (extensions of odd degree).** Let $L'' \subseteq \mathbb{M}$ be a finite extension of $L$ of odd degree, and let $\Gamma = \nu(L''^\times)$. Then $[\Gamma : \Gamma_0] = [L'' : L]$, and $L'' = L(u^g : g \in \Gamma) = L_\Gamma$. The extension $L_\Gamma/L$ is Galois.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The referee report asks for the citation of the fact that a finite tame extension of a henselian field lies in its absolute ramification field. We cite it, and we also give a direct argument for our case. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $L''$ is henselian, as an algebraic extension of a henselian field. We have $[L'' : L] = d\,e\,f$, where the defect $d$ is a power of $2$ that divides the odd degree, so $d = 1$, and $f = 1$ since $k$ is algebraically closed. So $n := [\Gamma : \Gamma_0] = e = [L'' : L]$ is odd, and $L''/L$ is tame. A finite tame extension of a henselian field lies in its absolute ramification field [Kuh-book], [EP, Section 5.2], and since the residue field $k$ is algebraically closed, this field is generated over $L$ by roots of order prime to $2$ of elements of $L$. In our case we can see this directly, as follows.

Let $g \in \Gamma$. Then $ng \in \Gamma_0$, so $u^{ng} \in K_0 \subseteq L$. Choose $a \in L''$ with $\nu(a) = g$. The element $a^n/u^{ng} \in L''$ has the value $0$. Let $r \in k^\times$ be its residue, choose $r_1 \in k$ with $r_1^n = r$, and put $b = a/r_1$. Then $b^n/u^{ng} = 1 + \eta$ with $\eta \in L''$ and $\nu(\eta) > 0$. The residue polynomial $X^n - 1$ of $X^n - (1 + \eta)$ has the simple root $1$, since $n$ is odd. Hensel's lemma gives a root $\zeta \in L''$ of $X^n - (1 + \eta)$. The element $b/u^g \in \mathbb{M}$ is also a root, and the roots in $\mathbb{M}$ are the elements $\zeta\mu$ with $\mu^n = 1$. Since $n$ is odd and $k$ is algebraically closed, these $\mu$ lie in $k \subseteq L''$. So $b/u^g \in L''$, and $u^g \in L''$.

Hence $L(u^\Gamma) := L(u^g : g \in \Gamma) \subseteq L''$. The value group of $L(u^\Gamma)$ contains $\Gamma$, so by the fundamental inequality $[L(u^\Gamma) : L] \ge [\Gamma : \Gamma_0] = [L'' : L]$. So $L'' = L(u^\Gamma)$. Choose a basis $g_1, g_2$ of $\Gamma$. Then $L(u^\Gamma) = L(u^{g_1}, u^{g_2})$ is the splitting field over $L$ of the separable polynomials $X^n - u^{ng_1}$ and $X^n - u^{ng_2}$, whose roots are the elements $u^{g_i}\mu$ with $\mu^n = 1$. So $L(u^\Gamma)/L$ is Galois.

Finally $L(u^\Gamma)$ is henselian and contains $B_\Gamma = K_\Gamma(w)$, so it contains $h(B_\Gamma)$ by Lemma 3.57.1, part 3. Conversely $h(B_\Gamma)$ is henselian and contains $B$, so it contains $L = h(B)$, and it contains the elements $u^g$. So $h(B_\Gamma) = L(u^\Gamma)$. $\square$

**Proposition 9.21.12 (reduction to Artin-Schreier steps).** If $L$ has a proper immediate separable algebraic extension, then for some $\Gamma$ as in the setting the field $L_\Gamma$ has an immediate Artin-Schreier extension.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $F/L$ be a proper immediate separable algebraic extension. A finite subextension is immediate too, so we may assume that $F/L$ is finite. Since $L$ is henselian, we may take $F \subseteq \mathbb{M}$. Let $N \subseteq \mathbb{M}$ be the normal closure of $F$ over $L$, let $S$ be a Sylow $2$-subgroup of $\operatorname{Gal}(N/L)$, and let $L'' = N^S$. Then $[L'' : L]$ is odd, and by Proposition 9.21.11, $L'' = L_\Gamma$ for $\Gamma = \nu(L''^\times)$, and $L''/L$ is Galois.

Since $L''/L$ is Galois, $[FL'' : F]$ divides $[L'' : L]$, so it is odd. The defect is multiplicative in towers, because the degree, the ramification index and the residue degree are. The defects of $L''/L$ and of $FL''/F$ are powers of $2$ that divide odd numbers, so they are $1$. Hence
$$d(FL''/L'') = d(FL''/L) = d(FL''/F)\,d(F/L) = [F : L].$$
Since $d(FL''/L'') \le [FL'' : L''] \le [F : L]$, we get $[FL'' : L''] = [F : L] = d(FL''/L'')$. So $FL''/L''$ is immediate of degree $[F : L] > 1$.

The group $\operatorname{Gal}(N/FL'')$ is a proper subgroup of the $2$-group $S = \operatorname{Gal}(N/L'')$. It lies in a maximal subgroup $S_1$ of $S$, and a maximal subgroup of a finite $2$-group is normal of index $2$. So $N^{S_1} \subseteq FL''$ is a Galois extension of $L''$ of degree $2$. In characteristic $2$ such an extension is an Artin-Schreier extension: it is generated by a root of a separable polynomial $X^2 + bX + c'$ with $b \ne 0$, and $X = bY$ turns it into $b^2(Y^2 + Y + c'/b^2)$. As a subextension of an immediate extension it is immediate. $\square$

**Proposition 9.21.13 (every Artin-Schreier defect is independent).** Let $F = L_\Gamma$, and let $F(y)/F$ be an immediate Artin-Schreier extension, with $\varphi(y) = c \in F$. Then $\operatorname{dist}(y, F) = 0$. In the terminology of Kuhlmann's classification of Artin-Schreier defect extensions [Kuh10b], in the form for rank one of Nart and Novacoski [NN25, Definition 2.6], every Artin-Schreier defect extension of $L_\Gamma$ is independent.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.21.4, part 2, $\delta := \operatorname{dist}(y, F) \le 0$, and the values $\nu(y - d)$ with $d \in F$ are less than $\delta$ and have the supremum $\delta$. Assume $\delta < 0$. Then $2\delta < \delta$, so there is $d \in F$ with $\gamma := \nu(y - d) \in (2\delta, \delta)$. Put $y_1 = y - d$ and $c_1 = \varphi(y_1) = c + \varphi(d) \in F$, and let $\eta = c_1^{1/2} \in \mathbb{M}$. Then $\eta = (y_1^2 + y_1)^{1/2} = y_1 + y_1^{1/2}$, and $\nu(y_1^{1/2}) = \gamma/2 > \delta$. For each $e \in F$ we have $\nu(y_1 - e) = \nu(y - (d + e)) < \delta < \nu(y_1^{1/2})$, so $\nu(\eta - e) = \nu(y_1 - e)$. So the set $\nu(\eta - F)$ equals $\nu(y - F)$, and it has no largest element. In particular $\eta \notin F$, so $F(\eta)/F$ is purely inseparable of degree $2$, and it is immediate by Lemma 9.21.3. This contradicts Theorem 9.21.9. So $\delta = 0$. $\square$

The field $E^h = h(K_0(t_1))$ shows what Proposition 9.21.13 excludes. By Proposition 3.58.12, part 3, $E^h(\vartheta)/E^h$ is an immediate Artin-Schreier extension, and $\nu(\vartheta - b) < -1$ for each $b \in E^h$, so $\operatorname{dist}(\vartheta, E^h) = -1 < 0$. The proof above, with $d = 0$, applies because $\nu(\vartheta) = -\sqrt2$ lies in $(-2, -1)$. It gives the immediate purely inseparable extension $E^h(t_1^{1/2})/E^h$: indeed $t_1^{1/2} = \vartheta + \vartheta^{1/2}$ and $\nu(\vartheta - b) < -1 < -\frac{\sqrt2}2 = \nu(\vartheta^{1/2})$ for each $b \in E^h$. So the defect of $E^h$ is dependent, and adjoining $\vartheta$ removes it. Over $L_\Gamma$ a defect of this kind is impossible.

**Proposition 9.21.14 (the root lies in the Hahn field).** Let $F = L_\Gamma$, and let $F(y)/F$ be an immediate Artin-Schreier extension. Then $y$ and $y + 1$ lie in $H_\Gamma$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The two roots differ by $1$, so we may take $y = y_- + y_0 + y_+$ as in Lemma 9.21.1. Since $y_0 + y_+ \in H_\Gamma$, it suffices to show that $\operatorname{supp}(y_-) \subseteq \Gamma$. If not, let $\varepsilon$ be the least element of $\operatorname{supp}(y_-) \setminus \Gamma$. Then $\varepsilon < 0$. By Proposition 9.21.13, $\operatorname{dist}(y, F) = 0 > \varepsilon$, so there is $e \in F$ with $\nu(y - e) > \varepsilon$. But $e \in H_\Gamma$ has the coefficient $0$ at $\varepsilon$, and the coefficient of $y$ at $\varepsilon$ is that of $y_-$, which is not $0$, because $y_0 + y_+$ has its support in $[0, \infty)$. So $\nu(y - e) \le \varepsilon$, a contradiction. $\square$

**Proposition 9.21.15 (projection to $H$).** Let $y \in H_\Gamma \setminus L_\Gamma$ be separable algebraic over $L_\Gamma$. Then there is $b \in H$, algebraic over $L$, with $\operatorname{dist}(b, L) < \infty$. The extension $L(b)/L$ is a proper immediate algebraic extension, and $b$ is not in the closure of $L$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $n = [\Gamma : \Gamma_0]$, and fix representatives $g_1 = 0, g_2, \ldots, g_n$ of the cosets of $\Gamma_0$ in $\Gamma$. Splitting the support by cosets, each $x \in H_\Gamma$ has a unique expression $x = \sum_iu^{g_i}h_i$ with $h_i \in H$. The group $\Xi = \operatorname{Hom}(\Gamma/\Gamma_0, k^\times)$ has $n$ elements, since $n$ is odd and $k$ is algebraically closed. For $\chi \in \Xi$ the map $\sigma_\chi(\sum_ea_eu^e) = \sum_e\chi(e + \Gamma_0)a_eu^e$ is a field automorphism of $H_\Gamma$, since $\chi$ is multiplicative and products of Hahn series are computed by sums over $e' + e'' = e$. It preserves the valuation and fixes $H$ pointwise. It maps $L_\Gamma = L(u^\Gamma)$ (Proposition 9.21.11) onto itself, since $\sigma_\chi(u^g) = \chi(g + \Gamma_0)u^g$. The orthogonality of characters gives $\sum_\chi\chi(g_i + \Gamma_0)^{-1}\chi(g_j + \Gamma_0) = n$ if $i = j$ and $0$ otherwise. So
$$h_i = \pi_i(x) := u^{-g_i}\,n^{-1}\sum_{\chi \in \Xi}\chi(g_i + \Gamma_0)^{-1}\sigma_\chi(x),$$
where $n^{-1}$ makes sense since $n$ is odd.

Apply this to $x = y$. Each $\sigma_\chi(y)$ is a root of the polynomial obtained by applying $\sigma_\chi$ to the coefficients of the minimal polynomial of $y$ over $L_\Gamma$, so it is algebraic over $L_\Gamma$, and over $L$. So $b_i := \pi_i(y) \in H$ is algebraic over $L$. Assume that $\operatorname{dist}(b_i, L) = \infty$ for each $i$. For each real $R$ choose $l_i \in L$ with $\nu(b_i - l_i) > R + \max_i|g_i|$. Then $\nu(y - \sum_iu^{g_i}l_i) \ge \min_i(g_i + \nu(b_i - l_i)) > R$, and $\sum_iu^{g_i}l_i \in L_\Gamma$. So $y$ lies in the closure of $L_\Gamma$. A henselian field is separable-algebraically closed in its completion [Kuh19, proof of Theorem 2.3], [Kuh-book]. In rank one this is Krasner's lemma (Theorem 4.2.9): choose $d \in L_\Gamma$ with $\nu(y - d)$ larger than $\nu(y' - y)$ for each conjugate $y' \ne y$ of $y$ over $L_\Gamma$; then $y \in L_\Gamma$. This contradicts $y \notin L_\Gamma$. So some $b = b_i$ has $\operatorname{dist}(b, L) < \infty$, and $b \notin L$. The field $L(b) \subseteq H$ has value group $\Gamma_0$ and residue field $k$, so $L(b)/L$ is proper, immediate and algebraic. $\square$

### The equivalence theorem

**Theorem 9.21.16 (the equivalence theorem).** Let $k$ be an algebraically closed field of characteristic $2$. These statements are equivalent.

1. $L = h(k(u_1, u_2, w))$ is algebraically maximal.
2. $L$ is separable-algebraically maximal.
3. For each $\Gamma$ as in the setting, $L_\Gamma$ has no immediate Artin-Schreier extension.
4. For each $\Gamma$ as in the setting, there is no $y \in H_\Gamma \setminus L_\Gamma$ with $\varphi(y) \in L_\Gamma$.
5. Each $b \in H$ that is algebraic over $B$ lies in the closure of $B$, that is, $\operatorname{dist}(b, B) = \infty$.
6. $L$ is relatively algebraically closed in $H$: $H \cap B^{ac} = L$.
7. Regime (A) of Definition 9.20.1 is empty for $\vartheta^\circ = \vartheta$.

If these statements fail, then each immediate Artin-Schreier extension $L_\Gamma(y)/L_\Gamma$ has $\operatorname{dist}(y, L_\Gamma) = 0$ and $y \in H_\Gamma$ (Propositions 9.21.13 and 9.21.14).

Status: a result of this project. Items 1 to 5 and 7 come from the round 16 research notes, and the referee report on them checked every implication. Item 6 comes from the referee report. Item 4 of the research notes has the extra condition $\operatorname{dist}(y, L_\Gamma) = 0$, which the referee report shows to be redundant; we drop it. The proof of the equivalence of items 1 and 7 uses Propositions 9.20.23 and 9.20.24 in place of the round 15 statements that the research notes cite. The proof in this section has not had an outside reading.

This statement is not in Lean. Only item 5 is in Lean, as the open statement `Singularity.T5TestTwoHahn.AlgMaxItemFive` (tamnd/singularity-lean#1016). The statement `Singularity.T5TestTwoHahn.AlgMaxStatement` says that item 5 holds for every algebraically closed $k$ of characteristic $2$. The equivalence of the items is not in Lean.

*Proof.* (1) implies (2): clear. (2) implies (1): Corollary 9.21.10, part 2.

(3) implies (2): this is Proposition 9.21.12. (1) implies (3): let $L_\Gamma(y)/L_\Gamma$ be an immediate Artin-Schreier extension. By Proposition 9.21.14, $y \in H_\Gamma$, and $y$ is separable over $L_\Gamma$. Proposition 9.21.15 gives a proper immediate algebraic extension of $L$, so (1) fails.

(3) and (4) are equivalent. If $y \in H_\Gamma \setminus L_\Gamma$ with $\varphi(y) \in L_\Gamma$, then $L_\Gamma(y) \subseteq H_\Gamma$ has value group $\Gamma$ and residue field $k$, so it is an immediate Artin-Schreier extension. Conversely, the root of an immediate Artin-Schreier extension of $L_\Gamma$ lies in $H_\Gamma$ by Proposition 9.21.14.

(1) implies (6): let $b \in H$ be algebraic over $B$, hence over $L$. Then $L(b) \subseteq H$ has value group $\Gamma_0$ and residue field $k$, so it is immediate over $L$. By (1), $L(b) = L$. (6) implies (5): $L$ lies in the closure of $B$ by (F2).

(5) implies (1): assume that (1) fails. Then (2) fails, and by Proposition 9.21.12 some $L_\Gamma$ has an immediate Artin-Schreier extension $L_\Gamma(y)$. By Proposition 9.21.14, $y \in H_\Gamma \setminus L_\Gamma$, and Proposition 9.21.15 gives $b \in H$, algebraic over $L$ and so over $B$, with $\operatorname{dist}(b, L) < \infty$. Since $B \subseteq L$ and $L$ lies in the closure of $B$, $\operatorname{dist}(b, B) = \operatorname{dist}(b, L) < \infty$. So (5) fails.

(1) and (7) are equivalent. If (7) fails, Proposition 9.20.23, part 3, shows that $L$ is not algebraically maximal. If (1) fails, then (2) fails, so $L$ has a proper immediate separable algebraic extension, and the last sentence of Proposition 9.20.24 shows that regime (A) for $\vartheta^\circ = \vartheta$ is not empty. Proposition 9.20.24 holds for every algebraically closed field $k$ of characteristic $2$. $\square$

One can also go from (5) to (6) directly, as the referee report does. Let $b \in H \cap B^{ac}$. Under (5) the field $L(b)$ lies in the closure of $L$. Its separable part over $L$ is then $L$, since a henselian field is separable-algebraically closed in its completion. So $L(b)/L$ is purely inseparable, and $b \in L$ by Corollary 9.21.10, part 1.

Theorem 9.21.16 answers a concern recorded after the round 15 research notes. Question 9.20.33 asks about immediate algebraic extensions of $L$ in $\mathbb{M}$, and their roots need not lie in $H$. A negative answer to the question "does $H$ contain an element $b$ algebraic over $B$ with $\operatorname{dist}(b, B) < \infty$?" thus seemed weaker than a negative answer to Question 9.20.33. By items 5 and 7, for this field $B$ the two questions are equivalent. The two ingredients are Theorem 9.21.9, which makes every Artin-Schreier defect independent with its root in a Hahn field, and the projection of Proposition 9.21.15, which handles the passage to the tame extensions $L_\Gamma$.

### Explicit tests

By Theorem 9.21.16 it suffices to test Artin-Schreier extensions of the fields $L_\Gamma$, and by Proposition 9.21.14 a root of an immediate one lies in $H_\Gamma$. Lemma 9.21.2 turns this into the conditions $S_g(c) = 0$. This part shows that the natural candidates fail.

**Lemma 9.21.17 (finite negative support).** Let $F = L_\Gamma$ and $c \in F$. If $c_-$ has finite support, then the extension $F(y)/F$ with $\varphi(y) = c$ is trivial or not immediate.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. Compare Nart and Novacoski [NN25, Corollary 3.14], which goes in the other direction. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Assume that $F(y)/F$ is immediate and proper. By Proposition 9.21.14 we may take $y = y_- + y_0 + y_+ \in H_\Gamma$, so $\operatorname{supp}(y_-) \subseteq \Gamma$. By Lemma 9.21.1, $\operatorname{supp}(y_-)$ lies in the union of the sets $2^{-j}\operatorname{supp}(c_-)$ with $j \ge 1$. For each of the finitely many $\gamma \in \operatorname{supp}(c_-)$ only finitely many $j$ have $\gamma/2^j \in \Gamma$, by Lemma 9.21.5, part 3. So $y_-$ is a finite sum of terms $au^g$ with $a \in k$ and $g \in \Gamma$, and $y_- \in K_\Gamma \subseteq F$. Then $y - y_-$ is a root of $\varphi(X) = c - \varphi(y_-) = c_0 + c_+$, an element of $F$ of value at least $0$. The residue polynomial of $X^2 + X - (c_0 + c_+)$ has two simple roots in $k$, so Hensel's lemma puts both roots in the henselian field $F$. Hence $y \in F$, a contradiction. $\square$

**Lemma 9.21.18 (supports in $K_0$).** Each element of $K_0$ has only finitely many support points below each real bound.

Status: elementary. It comes from the round 16 research notes.

This statement is not in Lean.

*Proof.* A Laurent polynomial in $u_1$ and $u_2$ has finite support. Let $b \ne 0$ be such a polynomial, and write $b = au^g(1 - x)$ as in the proof of Lemma 9.21.6, with $\operatorname{supp}(x)$ finite and contained in $[\delta, \infty)$, $\delta > 0$. The support of $1/b$ lies in $-g + \bigcup_mmS$ with $S = \operatorname{supp}(x)$. Below a bound $R + g$ only the finitely many finite sets $mS$ with $m \le (R + g)/\delta$ contribute. A product of two elements with this property, each with support bounded below, has it too. $\square$

**Proposition 9.21.19 (candidates of degree one).** Let $\mu \in K_0^\times$, $\kappa \in K_0$ and $c = \mu w + \kappa$, and let $\varphi(y) = c$.

1. If $\nu(\mu) > -1$, then $c_-$ has finite support, and $L(y)/L$ is trivial or not immediate by Lemma 9.21.17.
2. If $\nu(\mu) \le -1$, then $y \notin H$. So $L(y)/L$ is a proper extension and is not immediate.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked both cases. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $\alpha = \nu(\mu)$, and let $m_\alpha \in k^\times$ be the coefficient of $\mu$ at $\alpha$. By Lemma 9.21.18, $\operatorname{supp}(\mu)$ and $\operatorname{supp}(\kappa)$ have only finitely many points below each bound. Write $\operatorname{supp}(\mu) = \{\alpha_j\}$.

(1) A negative exponent of $\mu w$ has the form $\alpha_j + s_n < 0$. Then $\alpha_j < 0$, which leaves finitely many $j$, and $s_n < -\alpha_j \le -\alpha < 1$, which leaves finitely many $n$. With $\kappa_-$ finite, $c_-$ is finite.

(2) Put $\gamma_n = \alpha + s_n$. Then $\gamma_n < \alpha + 1 \le 0$. By the setting, $\gamma_n \in \alpha + 2\Gamma_0$ for $n$ even, and $\gamma_n \in \alpha + \sqrt2 + 2\Gamma_0$ for $n$ odd. These two classes differ by $\sqrt2 \notin 2\Gamma_0$, so one of them is not $2\Gamma_0$. Fix the parity for which $\gamma_n \notin 2\Gamma_0$. We show that $S_{\gamma_n}(c) = m_\alpha$ for all large $n$ of this parity. Then Lemma 9.21.2, with $\Gamma = \Gamma_0$, gives $y \notin H$.

(a) The coefficient of $c$ at $\gamma_n$. A term of $\mu w$ at $\gamma_n$ comes from $\alpha_j$ and $m$ with $\alpha_j + s_m = \alpha + s_n$, that is, $\alpha_j - \alpha = \lambda^m - \lambda^n \in [0, 1)$. Only finitely many $\alpha_j$ lie in $[\alpha, \alpha + 1)$. For $\alpha_j = \alpha$ we need $m = n$, which gives $m_\alpha$. For $\alpha_j > \alpha$, put $\delta = \alpha_j - \alpha > 0$. Then $\lambda^m > \delta$, which leaves finitely many $m$, and each $m$ gives at most one $n$. The numbers $\gamma_n$ are distinct and negative, and $\kappa$ has finitely many support points below $0$. So for all large $n$ the coefficient of $c$ at $\gamma_n$ is $m_\alpha$.

(b) The coefficients at $2^i\gamma_n$ with $i \ge 1$ vanish for large $n$. We use that $\lambda^m = 2^i\lambda^n$ is impossible for $i \ge 1$, and that $(i, n) \mapsto 2^i\lambda^n$ is injective (Exercise 9). Case $\alpha + 1 < 0$. A nonzero coefficient at $2^i\gamma_n < 2^i(\alpha + 1)$ needs $2^i\gamma_n \ge \nu(c)$, which bounds $i$. Fix $i$. A term of $\mu w$ at $2^i\gamma_n$ comes from $\alpha_j \in [\alpha, 0)$, a finite set, and $m$ with $\lambda^m - 2^i\lambda^n = \varepsilon$, where $\varepsilon = \alpha_j + 1 - 2^i(\alpha + 1)$. If $\varepsilon = 0$ this is impossible. If $\varepsilon > 0$, then $\lambda^m > \varepsilon$ bounds $m$, and each $m$ gives at most one $n$. If $\varepsilon < 0$, then $2^i\lambda^n > |\varepsilon|$ bounds $n$. For $\kappa$, each of its finitely many negative support points equals $2^i\gamma_n$ for at most one $n$. Case $\alpha = -1$. Then $2^i\gamma_n = -2^i\lambda^n$, and a term of $\mu w$ there comes from $\alpha_j \in [-1, 0)$ and $m$ with $\lambda^m - 2^i\lambda^n = \alpha_j + 1 =: \varepsilon \ge 0$. Again $\varepsilon = 0$ is impossible. For $\varepsilon > 0$ the condition $\lambda^m > \varepsilon$ bounds $m$, and each pair $(j, m)$ determines $2^i\lambda^n$, hence at most one pair $(i, n)$. For $\kappa$, each negative support point is $-2^i\lambda^n$ for at most one pair $(i, n)$. In both cases only finitely many $n$ are affected.

So $S_{\gamma_n}(c) = c_{\gamma_n} = m_\alpha \ne 0$ for all large $n$ of the chosen parity, and $y \notin H$. The same holds for $y + 1$. So $L(y) \not\subseteq H$, and $L(y)/L$ is proper. By Proposition 9.21.14, with $\Gamma = \Gamma_0$, it is not immediate. $\square$

**Example 9.21.20 (three tests).** Let $\varphi(y) = c$ with $c$ as follows.

1. $c = u_1^2t_1$. Then $c = \varphi(u_1^{-1}w) + (1 + u_1^{-1})w$, and Proposition 9.21.19, part 2, applies with $\mu = 1 + u_1^{-1}$ and $\nu(\mu) = -1$. The element $(1 + u_1^{-1})w$ has the value $-1 + s_1 = 1 - \sqrt2$, which is negative and not in $2\Gamma_0$, so Lemma 9.21.4, part 1, shows directly that $L(y)/L$ is ramified. This is Example 9.20.25 for $\vartheta^\circ = \vartheta$.
2. $c = \nu_2^2w^2 + \mu w + \kappa$ with $\nu_2, \mu, \kappa \in K_0$. Then $c = \varphi(\nu_2w) + (\mu + \nu_2)w + \kappa$, and $L(y) = L(y + \nu_2w)$ with $\varphi(y + \nu_2w) = (\mu + \nu_2)w + \kappa$. If $\mu + \nu_2 \ne 0$, Proposition 9.21.19 applies. If $\mu + \nu_2 = 0$, then $\varphi(y + \nu_2w) = \kappa \in K_0$, which has finite negative support by Lemma 9.21.18, and Lemma 9.21.17 applies. In both cases $L(y)/L$ is trivial or not immediate. This covers $c = \mu't_1$ for each $\mu' \in K_0^2$ and $c = \mu'\vartheta$ for each $\mu' \in K_0$.
3. $c = u_1^{-1}w = \sum_nu^{-\lambda^n}$. This element of $L$ has negative support that accumulates at $0$, which is the shape that an independent defect needs. Each exponent $-\lambda^n = -A_n - B_n\sqrt2$ has $A_n$ odd, so it is not in $2\Gamma_0$, and Proposition 9.21.19, part 2, applies with $\alpha = -1$. The extension is ramified by Lemma 9.21.4, part 1, with $c' = c$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked it. The case $\mu + \nu_2 = 0$ of part 2 is the repair that the referee report asks for. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $t_1 = u_1^{-4}w^2 + u_1^{-2}w$, so $u_1^2t_1 = u_1^{-2}w^2 + w$. Since $\varphi(u_1^{-1}w) = u_1^{-2}w^2 + u_1^{-1}w$, the difference is $w + u_1^{-1}w$. The value of $(1 + u_1^{-1})w$ is $\nu(u_1^{-1}) + \nu(w) = -1 + s_1 = 1 - \sqrt2$. Its coefficients $1$ and $-1$ are odd, so it is not in $2\Gamma_0$.

(2) $\varphi(\nu_2w) = \nu_2^2w^2 + \nu_2w$ gives the identity, and the rest is as stated. For $c = \mu't_1$ with $\mu' = a^2$, $a \in K_0$, take $\nu_2 = au_1^{-2}$, $\mu = a^2u_1^{-2}$ and $\kappa = 0$. For $c = \mu'\vartheta$ take $\nu_2 = 0$, $\mu = \mu'u_1^{-2}$ and $\kappa = 0$.

(3) $u_1^{-1}\tau_n = u^{s_n - 1} = u^{-\lambda^n}$. Here $\mu = u_1^{-1}$ and $\kappa = 0$. The value of $c$ is $-\lambda = 1 - \sqrt2$, which is negative and not in $2\Gamma_0$. $\square$

The general quadratic $\mu_2w^2 + \mu_1w + \kappa$ with $\mu_2 \notin K_0^2$ is not covered. The field $L$ is not perfect, so it cannot be reduced in the same way.

**Remark 9.21.21 (a relation between the exponents of $w$).** The relation $\lambda^2 + 2\lambda - 1 = 0$ gives $2\lambda^{n+1} = \lambda^n - \lambda^{n+2}$, so $2s_{n+1} + s_{n+2} = 3 - \lambda^n = 2 + s_n$, that is,
$$\tau_{n+1}^2\tau_{n+2} = u_1^2\tau_n.$$
On the other hand $2^i\lambda^n = \lambda^m$ is impossible for $i \ge 1$. The conditions $S_g(c) = 0$ of Lemma 9.21.2 relate the coefficients of $c$ at $g, 2g, 4g, \ldots$. For $c$ of degree one in $w$ they fail, because of the second fact. The identity shows that products of several $\tau_n$ do give coincidences between exponents, so the counting of Proposition 9.21.19 does not extend directly to elements of higher degree in $w$, or to quotients.

Status: the identity is elementary. It comes from the round 16 research notes, and the referee report on them checked it. The heuristic in the research notes that a defect candidate must involve denominators in $w$ is not included here, except as a plan after Question 9.21.28.

This statement is not in Lean.

**Remark 9.21.22 (the automorphism $\psi$).** The map $\psi(\sum_ga_gu^g) = \sum_ga_gu^{\lambda g}$ is a field automorphism of $H$ with $\nu(\psi(x)) = \lambda\nu(x)$, since $\lambda > 0$ is a unit of $\mathbb{Z}[\sqrt2]$ and so $g \mapsto \lambda g$ is an order-preserving automorphism of $\Gamma_0$. We have:

1. $\psi(u_1) = u_1^{-1}u_2$, $\psi(u_2) = u_1^2u_2^{-1}$, and $\psi^{-1}(u_1) = u_1u_2$, $\psi^{-1}(u_2) = u_1^2u_2$. So $\psi(K_0) = K_0$.
2. $\psi(\tau_n) = u^{\lambda - 1}\tau_{n+1}$ with $u^{\lambda - 1} = u_1^{-2}u_2$, and $u^{\lambda - 1}\tau_1 = 1$. So $\psi(w) = u_1^{-2}u_2w + 1$, $\psi(B) = B$ and $\psi(L) = L$.
3. $\psi(W_e) = u^{\lambda - 1}(W_o + \tau_1)$, $\psi(W_o) = u^{\lambda - 1}W_e$, $\psi(P) = 1 + u_1^{-1}u_2Q$ and $\psi(Q) = u_1^{-2}u_2P$. So $B(W_e)$ is stable under $\psi$.

Status: a result of this project. It comes from the round 16 research notes, and the referee report on them checked all the formulas. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We use $\lambda^2 = 1 - 2\lambda$ and $\lambda\sqrt2 = 2 - \sqrt2$. (1) $\lambda = -1 + \sqrt2$, $\lambda\sqrt2 = 2 - \sqrt2$, $\lambda^{-1} = 1 + \sqrt2$ and $\lambda^{-1}\sqrt2 = 2 + \sqrt2$. (2) $\lambda s_n = \lambda - \lambda^{n+1} = (\lambda - 1) + s_{n+1}$, and $\lambda - 1 = \sqrt2 - 2$, $\lambda - 1 + s_1 = 0$. So $\psi(w) = u^{\lambda - 1}\sum_{n \ge 2}\tau_n = u^{\lambda - 1}(w + \tau_1) = u_1^{-2}u_2w + 1$ in characteristic $2$. Hence $\psi(B) \subseteq B$, and $w = \psi^{-1}(u_1^{-2}u_2)\psi^{-1}(w) + 1$ gives $\psi^{-1}(B) \subseteq B$. The field $\psi(L)$ is henselian, algebraic over $\psi(B) = B$ and contained in $H$, and the same holds for $\psi^{-1}(L)$. By Lemma 3.57.1, part 3, both contain $L$, so $\psi(L) = L$. (3) The shift $n \mapsto n + 1$ exchanges the parities, which gives the formulas for $W_e$ and $W_o$. Then $\psi(P)^2 = \psi(W_e) = u_1^{-2}u_2(u_2Q^2 + \tau_1) = (u_1^{-1}u_2Q)^2 + 1$, and square roots are unique in characteristic $2$. In the same way $\psi(Q)^2 = \psi(u_2^{-1})\psi(W_o) = u_1^{-2}u_2 \cdot u_1^{-2}u_2P^2$. $\square$

### The even part of $w$ is transcendental

The first candidate for a negative answer is the even part $W_e$ of $w$.

**Proposition 9.21.23 (a route to a negative answer, now closed).** Assume that $W_e$ is algebraic over $B$. Then $\operatorname{dist}(W_e, B) < \infty$, item 5 of Theorem 9.21.16 fails for $b = W_e$, and $L$ is not algebraically maximal. The same holds with $W_o$, $P$ or $Q$ in place of $W_e$, and each of these four elements is algebraic over $B$ if and only if $W_e$ is. By Theorem 9.21.26 the hypothesis is false.

Status: a result of this project, as an implication. It comes from the round 16 research notes. The referee report on them checked it, and it supplied the proof that $\operatorname{dist}(W_e, B) < \infty$, which the research notes did not give. The hypothesis is false by Theorem 9.21.26. We keep the statement as a record of a closed route. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Corollary 9.21.10, part 1, $W_e \in H \setminus L$. Assume that $\operatorname{dist}(W_e, B) = \infty$. Since $L$ lies in the closure of $B$, the field $F = L(W_e)$ lies in the closure of $L$. Let $F_s$ be the separable closure of $L$ in $F$. Then $F_s$ lies in the closure of $L$ and is separable algebraic over $L$, so $F_s = L$, because a henselian field is separable-algebraically closed in its completion (Krasner's lemma, as in the proof of Proposition 9.21.15). So $F/L$ is purely inseparable, and $F \subseteq H$, so $W_e \in L$ by Corollary 9.21.10, part 1. This is false. So $\operatorname{dist}(W_e, B) < \infty$, and item 5 of Theorem 9.21.16 fails. For the last claims: $W_o = w + W_e$, $P = W_e^{1/2}$ and $Q = (u_2^{-1}W_o)^{1/2}$, and $W_o, P, Q$ lie in $H \setminus L$ by Corollary 9.21.10, so the same argument applies to them. $\square$

The proof that $W_e$ is transcendental uses the automorphism $\sigma = \psi^2$ of $H$, which maps $u^g$ to $u^{\lambda^2g}$. Put
$$e_n = u^{-\lambda^n} \in K_0, \qquad Y_1 = u_1^{-1}W_e = \sum_{n \text{ even}}e_n, \qquad Y_2 = u_1^{-1}W_o = \sum_{n \text{ odd}}e_n,$$
with $n \ge 1$, and $Y = u_1^{-1}w = Y_1 + Y_2$, so that $B = K_0(Y)$. Here $u_1^{-1}\tau_n = u^{s_n - 1} = e_n$. Since $\psi(e_n) = e_{n+1}$, we get $\sigma(e_n) = e_{n+2}$, and in characteristic $2$
$$\sigma(Y_1) = Y_1 + e_2, \qquad \sigma(Y_2) = Y_2 + e_1, \qquad \sigma^{-1}(Y_1) = Y_1 + e_0, \qquad \psi(Y) = Y + e_1,$$
with $e_0 = u^{-1}$.

**Lemma 9.21.24 (fixed fields).** The automorphisms $\psi$ and $\sigma = \psi^2$ of $H$ map $K_0$ onto $K_0$, and the fixed field of each of them in $H$ is $k$.

Status: elementary. It comes from the referee report on the round 16 research notes. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Remark 9.21.22, part 1, gives $\psi(K_0) = K_0$, and so $\sigma(K_0) = K_0$. Let $\rho = \psi^r$ with $r \in \{1, 2\}$, and let $x = \sum_ga_gu^g$ with $\rho(x) = x$. Comparing coefficients gives $a_{\lambda^rg} = a_g$ for each $g$. Assume $a_g \ne 0$ for some $g \ne 0$. If $g > 0$, the points $\lambda^{rm}g$ with $m \ge 1$ lie in $\operatorname{supp}(x)$ and form a strictly decreasing sequence. If $g < 0$, the points $\lambda^{-rm}g$ do the same. Both contradict the well-ordering of the support. So $\operatorname{supp}(x) \subseteq \{0\}$ and $x \in k$. $\square$

**Lemma 9.21.25 (an additive Ostrowski lemma).** Let $\rho$ be an automorphism of $H$ whose fixed field is $k$. Let $F \subseteq H$ be a subfield with $k \subseteq F$ and $\rho(F) = F$. Let $y \in H$ be algebraic over $F$ with $a := \rho(y) - y \in F$. Then there is a monic additive polynomial $A \in k[X]$ of degree $[F(y) : F]$ with $A(y) \in F$.

Status: a result of this project. It comes from the referee report on the round 16 research notes, as Step 1 of its proof of Theorem 9.21.26. The multiplicity count in the proof below is a detail that the report leaves short. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $q \in F[X]$ be the minimal polynomial of $y$, and let $q^\rho$ be the polynomial obtained by applying $\rho$ to its coefficients. The polynomial $q^\rho(X + a)$ lies in $F[X]$, is monic of the same degree, and $q^\rho(y + a) = q^\rho(\rho(y)) = \rho(q(y)) = 0$. So $q^\rho(X + a) = q(X)$. Put $R(X) = q(X + y) \in H[X]$. Then
$$R^\rho(X) = q^\rho(X + \rho(y)) = q^\rho(X + y + a) = q(X + y) = R(X).$$
So the coefficients of $R$ are fixed by $\rho$, and $R \in k[X]$. Let $V$ be the set of roots of $R$. It lies in $k$, since $k$ is algebraically closed. For $d \in V$ the polynomial $q(X + d)$ lies in $F[X]$, is monic of the same degree, and vanishes at $y$, since $q(y + d) = R(d) = 0$. So $q(X + d) = q(X)$. Hence the set of roots of $q$ is stable under the translation by $d$, and $V + d = V$. So $V$ is a finite subgroup of $(k, +)$.

Write $q(X) = q_0(X^{2^s})$ with $q_0$ irreducible and separable. Each root $\beta$ of $q_0$ gives the factor $X^{2^s} - \beta = (X - \beta^{1/2^s})^{2^s}$, and these roots are distinct, so each root of $q$ has the multiplicity $2^s$. So $R(X) = L_V(X)^{2^s}$ with $L_V(X) = \prod_{d \in V}(X - d)$. The polynomial $L_V$ is additive. Indeed, if $V = V' \oplus \{0, a'\}$, then by induction on $|V|$, $L_V(X) = L_{V'}(X)L_{V'}(X + a') = L_{V'}(X)^2 + L_{V'}(a')L_{V'}(X)$, which is additive. Hence
$$q(X) = R(X - y) = L_V(X + y)^{2^s} = L_V(X)^{2^s} + L_V(y)^{2^s}.$$
The constant term shows $L_V(y)^{2^s} \in F$. Put $A = L_V^{2^s}$. It is monic, additive, has its coefficients in $k$ and degree $\deg q = [F(y) : F]$, and $A(y) \in F$. $\square$

**Theorem 9.21.26 (the even and odd parts of $w$ are algebraically independent).** Let $k$ be an algebraically closed field of characteristic $2$. Then $Y_1 = u_1^{-1}W_e$ and $Y_2 = u_1^{-1}W_o$ are algebraically independent over $K_0$. Consequently $W_e$, $W_o$, $P$ and $Q$ are transcendental over $B = k(u_1, u_2, w)$, and $B(W_e) = K_0(W_e, W_o)$ has transcendence degree $2$ over $K_0$.

Status: a result of this project. It comes from the referee report on the round 16 research notes (Section D), which states and proves it. We checked each step for this section. The proof below adds two details that the report leaves short: the multiplicity count in Lemma 9.21.25, and in Step 4 the coefficient of $X^j$ also contains the term $m_j$, which the report omits; the conclusion is the same. The report asks that the next research round check the theorem again. The round 17 research notes prove it again independently, as the case $N = 2$ of the independence of the subseries of $w$ along all residue classes modulo $N$, and the referee report on them checked this proof. Section 9.22 gives it as Theorem 9.22.3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We use two facts on exponents. The map $(j, n) \mapsto 2^j\lambda^n$ on $\mathbb{Z}_{\ge 0} \times \mathbb{Z}$ is injective (Exercise 9). For an additive polynomial $A = \sum_jc_jX^{2^j} \in k[X]$ and $T \subseteq \{n \ge 0\}$, the Frobenius rule for Hahn series gives
$$A\Big(\sum_{n \in T}e_n\Big) = \sum_j\sum_{n \in T}c_ju^{-2^j\lambda^n},$$
and by injectivity the exponents on the right are pairwise distinct, so the coefficient of this element at $-2^j\lambda^n$ is $c_j$.

Step 1 ($Y_1$ is transcendental over $K_0$). Assume not. Lemma 9.21.25 with $\rho = \sigma$, $F = K_0$, $y = Y_1$ and $a = e_2$ (Lemma 9.21.24) gives a monic additive $A = \sum_jc_jX^{2^j} \in k[X]$ with $A(Y_1) \in K_0$. Let $2^J$ be its degree, so $c_J = 1$. Then the support of $A(Y_1)$ contains $-2^J\lambda^n$ for each even $n \ge 2$. These are infinitely many points in $(-2^J, 0)$, which contradicts Lemma 9.21.18.

Step 2 (setting up). Let $F_1 = K_0(Y_1)$. Since $\sigma(Y_1) = Y_1 + e_2$ and $\sigma^{-1}(Y_1) = Y_1 + e_0$, with $e_0, e_2 \in K_0$, we have $\sigma(F_1) = F_1$. Assume that $Y_2$ is algebraic over $F_1$. Lemma 9.21.25 with $\rho = \sigma$, $F = F_1$, $y = Y_2$ and $a = e_1$ gives a monic additive $A = \sum_jc_jX^{2^j} \in k[X]$, of degree $2^J$, with $Z := A(Y_2) \in F_1$. Since $A$ has coefficients in $k$ and is additive, $\sigma(Z) = A(Y_2 + e_1) = Z + A(e_1)$, and $b := A(e_1) \in K_0$.

Step 3 (the denominator). By Step 1, $F_1$ is a rational function field over $K_0$ in $Y_1$, so $Z = N(Y_1)/D(Y_1)$ with unique coprime $N, D \in K_0[X]$, $D$ monic. Apply $\sigma$: since $\sigma(Z) = Z + b$,
$$Z = \frac{N^\sigma(Y_1 + e_2) + b\,D^\sigma(Y_1 + e_2)}{D^\sigma(Y_1 + e_2)}.$$
The numerator and the denominator on the right are coprime polynomials in $Y_1$ over $K_0$, and the denominator is monic, since $\sigma$ is an automorphism of $K_0$ and a translation of the variable keeps coprimality. By uniqueness $D^\sigma(X + e_2) = D(X)$ and $N^\sigma(X + e_2) + bD(X) = N(X)$. Put $\tilde D(X) = D(X + Y_1) \in H[X]$. Then $\tilde D^\sigma(X) = D^\sigma(X + Y_1 + e_2) = D(X + Y_1) = \tilde D(X)$, so $\tilde D \in k[X]$ by Lemma 9.21.24. If $\deg D \ge 1$, then $\tilde D$ has a root $\kappa \in k$, so $D(Y_1 + \kappa) = 0$ and $Y_1$ is algebraic over $K_0$, against Step 1. So $D = 1$ and $Z = N(Y_1)$.

Step 4 (the numerator). Now $N^\sigma(X + e_2) = N(X) + b$. Put $\tilde N(X) = N(X + Y_1) \in H[X]$. Then $\tilde N^\sigma(X) = N^\sigma(X + Y_1 + e_2) = N(X + Y_1) + b = \tilde N(X) + b$. So the coefficients of $X^i$ with $i \ge 1$ in $\tilde N$ are fixed by $\sigma$, and lie in $k$ by Lemma 9.21.24. The constant term of $\tilde N$ is $N(Y_1) = Z$. So $\tilde N(X) = T(X) + Z$ with $T = \sum_{i \ge 1}m_iX^i \in k[X]$. Then $N(X) = \tilde N(X + Y_1) = T(X + Y_1) + Z$, and with $X = 0$ we get $N(0) = T(Y_1) + Z$. So
$$N(X) - N(0) = T(X + Y_1) - T(Y_1) \in K_0[X].$$
For $j \ge 1$ the coefficient of $X^j$ on the right is $m_j + \sum_{i > j}m_i\binom ij Y_1^{i - j}$, and it lies in $K_0$. Since $Y_1$ is transcendental over $K_0$ and the $m_i$ lie in $k$, this forces $m_i\binom ij = 0$ in $k$ for all $1 \le j < i$. If $i \ge 1$ is not a power of $2$, let $2^t$ be the largest power of $2$ below $i$; then $\binom i{2^t}$ is odd by Lucas's theorem. So $m_i = 0$ unless $i$ is a power of $2$, and $T$ is additive. In characteristic $2$ we get $Z = T(Y_1) + N(0)$ with $N(0) \in K_0$.

Step 5 (the contradiction). By Steps 2 and 4, $A(Y_2) + T(Y_1) = N(0) \in K_0$. By the formula at the start of the proof,
$$A(Y_2) + T(Y_1) = \sum_j\sum_{n \text{ odd}}c_ju^{-2^j\lambda^n} + \sum_i\sum_{n \text{ even}}m_{2^i}u^{-2^i\lambda^n},$$
and all exponents on the right are pairwise distinct. So the support contains $-2^J\lambda^n$ for each odd $n$, infinitely many points in $(-2^J, 0)$. This contradicts Lemma 9.21.18. Hence $Y_2$ is transcendental over $K_0(Y_1)$.

The consequences: $B(W_e) = K_0(Y_1 + Y_2, Y_1) = K_0(Y_1, Y_2)$ has transcendence degree $2$ over $K_0$, while $B = K_0(Y_1 + Y_2)$ has transcendence degree $1$. So $W_e = u_1Y_1$ is transcendental over $B$. Then $W_o = w + W_e$ is transcendental over $B$, and so are $P = W_e^{1/2}$ and $Q = (u_2^{-1}W_o)^{1/2}$. $\square$

The same proof with $\psi$ in place of $\sigma$, and $Y$ in place of $Y_1$, shows again that $w$ is transcendental over $K_0$, which is (F1) (Exercise 6). By Proposition 9.21.23 and Theorem 9.21.26, the elements obtained from $w$ by splitting its support into even and odd indices give no defect: not through purely inseparable extensions (Theorem 9.21.9), and not through algebraic relations over $B$ (Theorem 9.21.26).

### Consequences for the Test 2 family

**Corollary 9.21.27 (the Test 2 family with $\vartheta^\circ = \vartheta$).** Let $k$ be an algebraically closed field of characteristic $2$.

1. If $L = h(k(u_1, u_2, w))$ is algebraically maximal, or satisfies any other item of Theorem 9.21.16, then every datum of Test 2 type with $\vartheta^\circ = \vartheta$ lies in cell 3 and M holds for its field. For $k = \overline{\mathbb{F}}_2$ the answer to Question 3.59.23 is then yes.
2. If $L$ is not algebraically maximal, there is $b \in H$, algebraic over $B$, with $\operatorname{dist}(b, B) < \infty$ (Theorem 9.21.16, item 5). For each such $b$, each monomial $\mu \in K_0$ with $\nu(\mu b) > 0$, each integer $N > \nu(\mu) + \operatorname{dist}(b, B)$ and each $x \in u_1^Nk[[u_1]]$ transcendental over $B$, the element $z = \mu b + x$ lies in regime (A) for $\vartheta^\circ = \vartheta$.

Status: a result of this project, as two implications. It comes from the round 16 research notes, and the referee report on them checked it. Part 2 uses the argument after Proposition 9.20.24 for every algebraically closed $k$, as the referee report asks. Which case occurs is open for every $k$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.20.23, part 4, with Corollary 9.20.18. A field of Question 3.59.23 is the field $F$ of the datum $(\vartheta, z)$ of Test 2 type.

(2) Put $\Lambda = \operatorname{dist}(b, B)$. Since $L$ lies in the closure of $B$, $\Lambda = \operatorname{dist}(b, L)$, and since $L(b)/L$ is immediate and $b \notin L$, the supremum is not attained (Lemma 9.2.2, part 1). In particular $\nu(b) < \Lambda$. Choose $c_n \in B$ such that $\gamma_n = \nu(b - c_n)$ increases strictly to $\Lambda$, with $\gamma_1 > \nu(b)$. Then $\nu(z - \mu c_n) = \nu(\mu(b - c_n) + x) = \nu(\mu) + \gamma_n$, since $\nu(x) \ge N > \nu(\mu) + \Lambda$. These values are cofinal in $\nu(z - B)$: if $c \in B$ had $\nu(z - c) \ge \nu(\mu) + \Lambda$, then $\nu(\mu b - c) \ge \nu(\mu) + \Lambda$, and $\operatorname{dist}(\mu b, B) = \nu(\mu) + \Lambda$ would be attained, which is false. So $\operatorname{dist}(z, B) < \infty$, and $z$ is not dense over $B$. The pCs $(\mu c_n)$ in $B$ has the limit $\mu b$, which is algebraic over $B$, so it is of algebraic type (Lemma 3.58.3, part 3). As in Step 4 of the proof of Proposition 9.20.24, the type of $z$ over $B$ is then not transcendental, and since $B(z) \subseteq H$ is immediate over $B$, it is algebraic. Also $\nu(z) = \nu(\mu b) > 0$, since $\nu(x) \ge N > \nu(\mu b)$. If $z$ were algebraic over $B$, then $x = z - \mu b$ would be algebraic over $B$. So $z$ is transcendental over $B$, and $z$ lies in regime (A). Elements $x$ as required exist by the paragraph after Proposition 9.20.24. $\square$

### The open question

By Theorem 9.21.16, Question 9.20.33 becomes a question on the Hahn field $H$.

**Question 9.21.28 (is $L$ relatively algebraically closed in $H$?).** Let $k = \overline{\mathbb{F}}_2$. Is $L = h(k(u_1, u_2, w))$ relatively algebraically closed in $H = k((u^{\Gamma_0}))$? Equivalently, does each element of $H$ that is algebraic over $k(u_1, u_2, w)$ lie in $L$?

Status: answered. Corollary 9.31.7 answers this question: the answer is yes, and $L$ is algebraically maximal for every algebraically closed field $k$ of characteristic $2$. Before Section 9.31 the question was open, and partly reduced, for $k = \overline{\mathbb{F}}_2$ and for every other algebraically closed field $k$ of characteristic $2$. By Theorem 9.21.16 and Proposition 9.20.24, a yes to Question 9.21.28 is the same as a no to Question 9.20.33. A yes answers Question 3.59.23 positively (Corollary 9.21.27, part 1). A no gives explicit members of regime (A) as soon as an element $b$ is explicit (Corollary 9.21.27, part 2). Each $\Gamma$ gives the same kind of question for $L_\Gamma$ in $H_\Gamma$, by the same proof. The question is partly reduced in Section 9.22: Theorem 9.22.17, Corollary 9.22.18 and Proposition 9.22.20 settle chains, monomials, quadratics and nondegenerate polynomials in $Y$, Theorem 9.22.23 settles pole chains, and Theorem 9.22.27 and Proposition 9.22.28 reduce every element of $B$ to a narrow window of exponents.

This statement is not in Lean.

A counterexample must have this form, by the results above. It is an element $y \in H_\Gamma \setminus L_\Gamma$ for some $\Gamma$, with $c = \varphi(y) \in L_\Gamma$. The extension $L_\Gamma(y)/L_\Gamma$ is then an independent Artin-Schreier defect extension with $\operatorname{dist}(y, L_\Gamma) = 0$. Each element of $c + \varphi(L_\Gamma)$ has infinitely many negative support points (Lemma 9.21.17), and $S_g(c) = 0$ for each negative $g \in \Gamma \setminus 2\Gamma$ (Lemma 9.21.2). Proposition 9.21.15 then gives an element $b \in H$ algebraic over $B$ at finite distance from $B$.

These approaches do not decide the question.

- Supports. By Lemma 9.21.6, the elements of $L_\Gamma$ have accumulation points of their supports only in $\Gamma$, and $y$ is approximated by elements of $L_\Gamma$ up to every negative value, so the negative accumulation points of $\operatorname{supp}(y)$ lie in $\Gamma$. This is a constraint, not a contradiction: $u_1^{-1}w = \sum_nu^{-\lambda^n} \in L$ has negative support that accumulates at $0$.
- Values. The group $2\Gamma$ is dense in $\mathbb{R}$, so the remainder test of Lemma 9.21.4 gives no obstruction from values alone. Over a field with a discrete value group there is no independent defect.
- Kuhlmann's normal forms [Kuh19, Lemma 4.6, Lemma 4.7, Proposition 4.8]. Lemma 4.6 needs a separable-algebraically maximal base. The field $h(K_0)$ is one: its valuation has no transcendence defect, since the rational rank $2$ plus the transcendence degree $0$ of the residue field equals the transcendence degree $2$ of $K_0$ over $k$, so $h(K_0)$ is defectless by the generalized stability theorem [Kuh10, Theorem 1.1]. So Lemma 4.6 applies to $w$ over $h(K_0)$. Lemma 4.7 is a statement about henselian generators. Proposition 4.8 needs a separably tame base of rank one, and $h(K_0)$ is not separably tame, because its value group $\Gamma_0$ is not $2$-divisible. So Proposition 4.8 does not apply. These results describe $h(K_0(w))$ by henselian generators, but they do not by themselves decide whether it is algebraically maximal. The field $E^h = h(K_0(t_1))$ has the same kind of description, and it is not algebraically maximal (Proposition 3.58.12, part 3).

The following plan comes from Section G of the referee report on the round 16 research notes. It is a plan, not a result. Let $Y = u_1^{-1}w$, so that $B = K_0(Y)$.

First, polynomial candidates. Show that no $c \in K_0[Y]$, of any degree in $Y$, gives an immediate Artin-Schreier extension of $L$. Reduce $c$ modulo $\varphi(K_0[Y])$, write each coefficient in the $2$-basis as $a_0^2 + u_1a_1^2 + u_2a_2^2 + u_1u_2a_3^2$, and show that some negative exponent outside $2\Gamma_0$ keeps a nonzero $S_g(c)$. The exponents of $c$ are of the form $-(2^{j_1}\lambda^{n_1} + \cdots + 2^{j_r}\lambda^{n_r})$, and the relation of Remark 9.21.21 controls their coincidences. The first open case is $\mu_2Y^2 + \mu_1Y + \kappa$ with $\mu_2 \notin K_0^2$. Section 9.22 carries out this step for chains, all quadratics and nondegenerate polynomials (Theorem 9.22.17 and Proposition 9.22.20).

Second, denominators. Test $c = a/(Y + b)$ and $c = a/(Y^2 + bY + d)$ with $a, b, d \in K_0$. These give the simplest supports with accumulation of the second order. If $\nu(b) < -1$, then $1/(Y + b)$ is a geometric series in $Y/b$ with a support that one can control. If $\nu(b) = -1$ and the leading terms cancel, one gets a series in $Y - Y_N$, where $Y_N$ is the $N$-th partial sum of $Y$, and $\nu(Y - Y_N) = -\lambda^{N+1}$. Here the relation of Remark 9.21.21 might produce the cancellations $S_g(c) = 0$. A $c$ of this kind with all $S_g(c) = 0$ that is not equivalent modulo $\varphi(L)$ to an element of value at least $0$ would give a no, by Theorem 9.21.16. Section 9.22 settles every pole chain $\sum_sa_s/(Y + b)^{2^se'}$ (Theorem 9.22.23 and Example 9.22.24).

Third, difference algebra. The field $B = K_0(Y)$ is a difference field for $\psi$, with $\psi(Y) = Y + e_1$. The fields $L$, $H$, $\mathbb{M}$, and the relative algebraic closure of $B$ in $H$, are stable under $\psi$. The aim is to show that each element of this relative algebraic closure satisfies a difference relation over $L$ of a restricted form, and then to run the argument of Lemma 9.21.25 with $F = L$. A first test: if a finite extension $L(b)$ inside $H$ is stable under some power $\psi^N$, then for a degree $2$ Artin-Schreier extension the conditions $\psi^N(y) - y \in L$ and the comparison of the roots $y$ and $y + 1$ might contradict support bounds of the kind of Lemma 9.21.18. This is speculative. Section 9.22 records the first steps of this plan (Remarks 9.22.32 to 9.22.34).

### Exercises

1. In the proof of Theorem 9.21.9, take $c = w$ and $c = u_2w$. Show that $m = 1 - \frac{\sqrt2}2$ for $c = w$ and $m = \frac{3\sqrt2}2 - 1$ for $c = u_2w$, and find $d \in L$ with $\nu(c^{1/2} - d) = m$ in the first case. *Hint:* for $c = w$, $x_0 = P$ and $x_2 = Q$. A partial sum of $P$ with error of value above $1 - \frac{\sqrt2}2 \approx 0.2929$ will do. For $c = u_2w$, $x_0 = u_2Q$ and $x_2 = P$.
2. Show with Lemma 9.21.18 that $P \notin K_0$ and $W_e \notin K_0$. *Hint:* the supports are infinite and bounded above by $\frac12$ and by $1$.
3. Let $F'/F$ be a finite separable extension of fields of characteristic $2$. Show that $F' = F'^2F$ and $[F' : F'^2] = [F : F^2]$. *Hint:* $F'$ is separable and purely inseparable over $F'^2F$. The Frobenius map carries $F'$ onto $F'^2$ and $F$ onto $F^2$, so $[F'^2 : F^2] = [F' : F]$. Compute $[F' : F^2]$ in two ways.
4. Let $c = u_1^{-1}w$. Show that $S_{-\lambda}(c) = 1$, and that the root $y$ of $\varphi(X) = c$ with $y = y_- + y_0 + y_+$ has the coefficient $1$ at $-\lambda/2$. *Hint:* $c_{-\lambda} = 1$, and $-2^i\lambda$ is not of the form $-\lambda^m$ for $i \ge 1$.
5. Let $V = \mathbb{F}_4 \subseteq k$. Compute $L_V(X) = \prod_{d \in V}(X - d)$ and check that it is additive. *Hint:* the elements of $\mathbb{F}_4$ are the roots of $X^4 - X$.
6. Show again that $w$ is transcendental over $K_0$: use $\psi(Y) = Y + e_1$ with $Y = u_1^{-1}w$, Lemma 9.21.25 with $\rho = \psi$ and $F = K_0$, and Lemma 9.21.18. *Hint:* $\psi(u_1^{-1}) = u_1u_2^{-1} = u^{1 - \sqrt2} = e_1$. If $A(Y) \in K_0$ with $A$ monic additive of degree $2^J$, its support contains $-2^J\lambda^n$ for all $n \ge 1$.
7. Show that $L(u_1^{1/2}, w^{1/2})/L(u_1^{1/2})$ is ramified. So the order of the steps in Corollary 9.21.10, part 3, matters. *Hint:* the value group of $L(u_1^{1/2})$ is $\Gamma_0 + \mathbb{Z}\frac12$. Write $w^{1/2} = P + u_2^{1/2}Q$ and compare $\frac{\sqrt2}2 + \nu(Q) = 1 - \frac{\sqrt2}2$ with $\operatorname{dist}(P, L(u_1^{1/2}))$, using the proof of Theorem 9.21.9.
8. Show that $\sigma^{-1}(Y_1) = Y_1 + e_0$ with $e_0 = u^{-1}$, and deduce $\sigma(K_0(Y_1)) = K_0(Y_1)$. *Hint:* $\sigma^{-1}(e_n) = e_{n-2}$, and $\lambda^0 = 1$.
9. Show that $2^j\lambda^n = 2^{j'}\lambda^{n'}$ with $j, j' \ge 0$ and $n, n' \in \mathbb{Z}$ implies $j = j'$ and $n = n'$. *Hint:* the norm $N(a + b\sqrt2) = a^2 - 2b^2$ is multiplicative, $N(\lambda) = -1$ and $N(2) = 4$.

### What this section does not prove

- It does not decide Question 9.21.28, for any algebraically closed field $k$ of characteristic $2$. Corollary 9.31.7 answers it with yes, and with Corollary 9.31.8 it answers Questions 9.20.33 and 3.59.23. The family has no member of regime (A) and no field in cell 4.
- It does not treat the general quadratic $\mu_2w^2 + \mu_1w + \kappa$ with $\mu_2 \notin K_0^2$, polynomials in $w$ of higher degree, or elements with denominators in $w$. Section 9.22 treats chains, all quadratics, nondegenerate polynomials and pole chains. General polynomials in $w$, sums of polynomials and poles, poles at several points and other denominators stay open.
- It does not compare the answer for two algebraically closed fields $k \subseteq k'$. A coefficientwise $k$-linear retraction $k' \to k$ does not obviously map $k'(u_1, u_2, w)$ into the closure of $B$.

### Status

- Lemmas 9.21.1, 9.21.2, 9.21.4, 9.21.6 and 9.21.17, Propositions 9.21.7, 9.21.11 to 9.21.15 and 9.21.19, Theorem 9.21.9, Corollary 9.21.10, Theorem 9.21.16 (items 1 to 5 and 7), Example 9.21.20 and Remark 9.21.22 are results of this project from the round 16 research notes. The referee report on them checked each of them, and this section applies all the repairs that it asks for.
- Lemmas 9.21.3, 9.21.5, 9.21.8 and 9.21.18 and the identity of Remark 9.21.21 are elementary or standard.
- Item 6 of Theorem 9.21.16, the proof of the finite distance in Proposition 9.21.23, Lemmas 9.21.24 and 9.21.25, and Theorem 9.21.26 come from the referee report on the round 16 research notes. We checked the proof of Theorem 9.21.26 step by step and found no gap. The round 17 research notes reprove it independently, the referee report on them checked this proof, and Theorem 9.22.3 gives the version modulo $N$.
- Proposition 9.21.23 is a correct implication with a false hypothesis. It records a closed route.
- Corollary 9.21.27 consists of two implications. Corollary 9.31.7 answers Question 9.21.28 with yes.
- The repairs of the referee report are applied as follows. The fact that a henselian field is separable-algebraically closed in its completion is cited to the proof of Theorem 2.3 of [Kuh19], which cites Warner. Proposition 9.20.24 now holds for every algebraically closed $k$, by the simplified argument of the referee report, which Section 9.20 carries. Proposition 9.21.11 cites the absolute ramification field and gives a direct argument. Example 9.21.20, part 2, treats the case $\mu + \nu_2 = 0$. Proposition 9.21.23 has the finite distance argument. The citation of [Kuh19] after Question 9.21.28 names Lemma 4.6, Lemma 4.7 and Proposition 4.8, with the condition of Proposition 4.8. Lemmas 9.21.1 and 9.21.2 credit Nart and Novacoski.
- Compared with the research notes and the referee report, this section is weaker in these points. Heuristic 16.22 of the research notes and the heuristic sentence of their Remark 16.19 are not included. The remark of the research notes that $\psi$ maps $L_\Gamma$ onto $L_{\lambda\Gamma}$ and multiplies distances by $\lambda$ is not included. No lemma number of [Kuh10b] is cited, since the referee could not check a copy. The fact that a finite tame extension lies in the absolute ramification field is cited without a theorem number.
- No outside expert has read this section.
- Lemmas 9.21.5 and 9.21.6 are in Lean (tamnd/singularity-lean#1012 and #1016). Item 5 of Theorem 9.21.16 is only stated in Lean. The fact of the setting that $s_n \in 2\Gamma_0$ if and only if $n$ is even is `Singularity.T5TestTwoExponents.one_sub_lam_pow_mem_two_iff` (tamnd/singularity-lean#1012). The Lean lines give the details. None of the other statements of this section is in Lean.

### Notes and references

The material comes from the round 16 research notes on Target T5 and from the referee report on them. The research notes prove Theorem 9.21.9 and the equivalence theorem, and run the explicit tests. The referee report checks every step, adds item 6 of Theorem 9.21.16, and proves Theorem 9.21.26 with a new difference field argument.

The main idea of Theorem 9.21.9 is short. The square root $w^{1/2} = P + u_2^{1/2}Q$ has two parts whose distances to $L$ lie in different cosets of the value group, so in every element of $L^{1/2}$ the part with the factor $u_2^{1/2}$ cannot be approximated as well as the part without it. The idea of Theorem 9.21.26 is an additive form of Ostrowski's lemma for the difference field $(H, \sigma)$: an element $y$ with $\sigma(y) - y$ in a $\sigma$-stable field $F$ is algebraic over $F$ only through an additive polynomial with constant coefficients, and the supports of the series exclude this.

The defect of henselian fields, Artin-Schreier defect extensions, and the theory of tame extensions are treated in [Kuh-book]. Kuhlmann's classification of Artin-Schreier defect extensions into dependent and independent ones is in [Kuh10b]. Nart and Novacoski [NN25] treat Artin-Schreier defect towers over Hahn fields and give the formulas behind Lemmas 9.21.1 and 9.21.2.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Section 5.2, ramification theory of henselian fields, in the remark on tame extensions in the proof of Proposition 9.21.11. The proof given does not depend on it.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the maximal completeness of the Hahn fields $H_\Gamma$; the degree $2$ case of the lemma on best approximations in Lemma 9.21.3; Theorem 3 through Propositions 9.20.23 and 9.20.24 in Theorem 9.21.16.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, for the fact that $h(K_0)$ is defectless, in the discussion after Question 9.21.28.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: the notions of dependent and independent Artin-Schreier defect extensions, by content only, in Proposition 9.21.13. The form was not compared with the source.
- [Kuh18] F.-V. Kuhlmann, Correction and notes to the paper "A classification of Artin-Schreier defect extensions and characterizations of defectless fields", arXiv 1812.01836. Used: Example 2.2, for comparison after Corollary 9.21.10.
- [Kuh19] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. (2019), arXiv 1701.05508. Used: the statement in the proof of Theorem 2.3 that a henselian field is separable-algebraically closed in its completion, which cites [Wa, Theorem 32.19], in Propositions 9.21.15 and 9.21.23; Lemma 4.6, Lemma 4.7 and Proposition 4.8, in the discussion after Question 9.21.28.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the defect and the fundamental equality and inequality, henselizations as separable algebraic extensions, tame extensions and the absolute ramification field, and the fact that a henselian field is separable-algebraically closed in its completion.
- [NN25] E. Nart and J. Novacoski, Depth of Artin-Schreier defect towers, arXiv 2503.18827. Used: Lemma 3.13 (the roots of Artin-Schreier equations in Hahn fields) and Lemma 3.9, credited in Lemmas 9.21.1 and 9.21.2; Definition 2.6 (independent defect in rank one) in Proposition 9.21.13; Corollary 3.14, for comparison with Lemma 9.21.17.
- [Wa] S. Warner, Topological Fields, North-Holland, 1989. Cited in [Kuh19] for Theorem 32.19; not used directly.
