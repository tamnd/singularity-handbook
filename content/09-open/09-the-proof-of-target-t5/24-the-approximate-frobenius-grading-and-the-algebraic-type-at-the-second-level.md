---
title: "The approximate Frobenius grading and the algebraic type at the second level"
nodes: []
sources: [KT18, Ax70, BGR, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The approximate Frobenius grading and the algebraic type at the second level

Target T5-HR (Definition 9.1.5) asks that each finite immediate extension $L$ of $N_2 = h(F)$ be the henselization of a field $k(x, t'_1, t'_2)$. Section 9.6 showed which parts of the proof of Chapter 4 go through over the base $N_1 = h(E)$, and where each part stops. This section treats three of the stopping points. It proves what can be proved about each of them with the tools of the handbook, and it states exactly what stays open.

The first stopping point is the grading. In Chapter 4 a sum $\sum_a c_a^px^a$ has the value of its least term, because the terms have values in distinct classes modulo $p\Gamma$ (Lemma 4.3.5). At the second level the field $N_1$ has a $p$-basis $(x, t_1)$, and in the direction of $t_1$ there is no class separation. Part A shows that the loss is still bounded: a sum $\sum c_{a,j}^px^at_1^j$ over $N_1$ loses at most $C^* = (p - 1)(\lambda_1 - \nu(t_1))$ against its least term when $\lambda_1 < \infty$ (Theorem 9.24.5). The constant is sharp (Proposition 9.24.7), and the grading holds exactly when $\lambda_1 < \infty$, when $d/dt_1$ is continuous, and when the completion of $N_1$ has $p$-degree $p^{m+1}$ (Corollary 9.24.8). The grading of $N_2$ in the basis $x^at_1^jt_2^l$ is a different matter. It holds exactly when $[\hat F : \hat F^p] = p^{m+2}$ (Proposition 9.24.13). It holds on (O2), and it fails on (O1-K).

The second stopping point is the algebraic type. Chapter 4 uses the transcendental type of the second coordinate. When $t_2$ has the algebraic type over $N_1$, one asks for a new pair of coordinates of $N_2$ with the transcendental type. Part B shows that this question has content only on cell 4 (Proposition 9.24.18), that the second level exchange (SLE$_w$) of Section 9.5 answers it (Proposition 9.24.19), and that for $\tau(F) = 2$ it says: $N_2$ is also the henselization of a field of cell 2 with the same $x$ (Proposition 9.24.23). It also shows why the question is hard on (O2): a pair of this kind can have no coordinate in $F$, up to henselization (Corollary 9.24.22).

The third stopping point is the purely inseparable part of Lemma 9.6.6. Part C shows that at the first level no purely inseparable step needs a separate proof: each finite immediate extension of $N_1$, separable or not, is $h(k(x, V))$, relative to Theorem 4.1.2 (Proposition 9.24.26). So every descended step of Section 3.60 is henselian rational with $x$ kept (Corollary 9.24.27). At the second level, a purely inseparable step of degree $p$ has a coordinate in $N_2$ if and only if it is descended for a suitable pair of generators (Proposition 9.24.28), and the purely inseparable statement reduces to the separable one over another base (Proposition 9.24.31) and to steps of degree $p$ (Proposition 9.24.32).

Part D collects what Target T5-HR with $\lambda_2 < \infty$ now needs (Proposition 9.24.34). For $\tau(F) = 2$ it needs two statements: the separable statement on cell 2 and the statement on the algebraic type. The purely inseparable statement is then not needed. The section ends with a paragraph on what is open.

The tools are the Taylor map with a Hasse bound of Section 9.6, Hasse derivatives, the exact grading by classes modulo $p\Gamma$, $p$-bases, the closures $\operatorname{cl}(S)$ of Section 9.8, Theorem 4.1.2, and the results of Sections 9.11, 9.12, 9.15, 9.16 and 9.19 on the open class. Each statement that uses Theorem 4.1.2 or a result from outside the handbook says so.

### Setting

Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $(F, \nu, x, t_1, t_2)$ be data of Target T5 (Definition 9.1.1), with $x = (x_1, \dots, x_m)$, $K_0 = k(x)$, $E = K_0(t_1)$ and $U = K_0(t_2)$. Put $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$. We call the data *data of T5-R* if $\lambda_2 < \infty$, as in Definition 9.1.4. Let $\tilde\Omega$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$, as in Definition 9.1.5. Henselizations are taken inside $\tilde\Omega$: $h(A)$ is the henselization of a subfield $A$, $N_1 = h(E)$ and $N_2 = h(F) = F^h$. We use $\varphi(u) = u^q$ for a power $q$ of $p$, and we write $A_q = \{0, \dots, q - 1\}^m$.

Values. By Lemma 9.1.2, part 1, the valuation on $K_0$ is the monomial valuation, and its value group is $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, with the $\nu(x_i)$ linearly independent over $\mathbb{Q}$. We call this condition (C1): the values $\nu(x_1), \dots, \nu(x_m)$ are a basis of the value group $\Gamma$. Each subfield of a finite immediate extension of $N_2$ that contains $K_0$ has the value group $\Gamma$ and the residue field $k$, by Lemma 9.1.2, part 2, and since the extension is immediate. If $\lambda_1 < \infty$, then $m \ge 2$, the supremum $\lambda_1$ is not attained, and there are $a_r \in K_0$ with $\nu(t_1 - a_r)$ strictly increasing to $\lambda_1$ (Lemma 3.57.3, part 2). In particular $\nu(t_1) < \lambda_1$, since $0 \in K_0$.

The fact (HA). Let $L \subseteq \tilde\Omega$ be a henselian field, let $A \subseteq L$ be a subfield, and let $\beta \in L$ be algebraic over $A$. Then $h(A)(\beta) = h(A(\beta))$. Indeed, $h(A)(\beta)$ is a finite extension of the henselian field $h(A)$, so it is henselian, and it contains $A(\beta)$. So it contains $h(A(\beta))$. Conversely, $h(A(\beta))$ is henselian and contains $A$, so it contains $h(A)$, and it contains $\beta$. Section 3.60 calls this fact (H1). Its proof uses only that a finite extension of a henselian field is henselian, so it holds in $\tilde\Omega$.

The Taylor map. Let $\lambda_1 < \infty$. As in the display before Proposition 9.6.13, there is a ring homomorphism $T_0 : N_1 \to N_1[[Z]]$, $T_0(g) = \sum_{l \ge 0}D^{[l]}(g)Z^l$, with $T_0(t_1) = t_1 + Z$, $T_0$ the identity on $K_0$, and
$$\text{(T)} \qquad \nu(D^{[l]}(g)) \ge \nu(g) - l\lambda_1 \quad \text{for } g \in N_1 \text{ and } l \ge 0.$$
It comes from Lemma 3.57.3, part 3 (the bound $C_0 = \lambda_1$), and the Taylor map of Lemma 3.52.2. The map $D^{[1]}$ is a derivation of $N_1$ over $K_0$ with $D^{[1]}(t_1) = 1$, so on $E$ it is $d/dt_1$.

Closures. $\mathbb{M}$ is the big field of Section 9.8, and $\operatorname{cl}(S)$ is the closure in $\mathbb{M}$ of $K_0(S)^{ac}$ (Definition 9.8.1). It is complete and algebraically closed (Lemma 9.8.2, part 1), and it grows with $S$. The number $\tau(F)$ is as in Section 9.8. It does not depend on the big field (the text after Lemma 9.8.5), and it depends only on $F^h$ (Remark 9.19.2). By Proposition 9.8.6, an element $y \in \hat F$ that is transcendental over $K_0$ with $\operatorname{dist}(y, K_0) < \infty$ does not lie in $\operatorname{cl}(\emptyset)$.

Goodness. Let $B \subseteq \tilde\Omega$ be a subfield and let $\eta \in \tilde\Omega$. We say that $\eta$ is *good over $B$* if $\eta$ is dense over $B$, that is $\operatorname{dist}(\eta, B) = \infty$, or $\eta$ has the transcendental approximation type over $B$ (Definition 3.58.2). This is the word of Section 9.1 and Section 9.7. A *good pair* $(u, v)$ is a pair with $v$ transcendental over $k(x, u)$ and good over $k(x, u)$. The cells 1 to 4 are as in Section 9.1: cell 1 is $\lambda_1 = \infty$; cell 2 is $\lambda_1 < \infty$ and $t_2$ of transcendental type over $E$; cells 3 and 4 have $\lambda_1 < \infty$ and $t_2$ of algebraic type over $E$, and a good pair $(u, v)$ in $F$ with $F = k(x, u, v)$ exists in cell 3 and does not exist in cell 4. By Proposition 9.20.6, cell 4 depends only on $(k, x, F)$.

The open class. The derivations $\partial_1$ and $\partial_2$, the class (O) (Definition 9.10.15), its parts (O1-K), (O1-W), (O1-W, disc) and (O2), the fields $A(B) = B^{ac} \cap F^h$ and $N(B) = h(B)$, and FIN at $B$, that is $[A(B) : N(B)] < \infty$, are as in Sections 9.10 to 9.19. Here $\partial_1$ is the derivation of $F$ over $k(x, t_2)$ with $\partial_1t_1 = 1$, and $\partial_2$ is the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$. Corollary 9.15.18 writes $U' = k(x, t_1)$. This is $E$. By Remark 9.19.1, (O2) is the class of data of T5-R in cell 4 with $\tau(F) = 2$ for which M($F$) fails.

### Part A. The grading at the first level

The grading is a statement about the pair $(x, t_1)$ and the field $N_1$. The element $t_2$ plays no role in Part A until Definition 9.24.12.

**Definition 9.24.1 (the approximate Frobenius grading).** Let $C \ge 0$. The pair $(x, t_1)$ has the *approximate Frobenius grading with the constant $C$* if for each family $(c_{a,j})$ with $c_{a,j} \in N_1$, $a \in A_p$ and $0 \le j < p$, and for $g = \sum_{a,j}c_{a,j}^px^at_1^j$, we have
$$\nu(c_{a,j}^px^at_1^j) \ge \nu(g) - C \quad \text{for each } (a, j).$$
We call the terms $c_{a,j}^px^at_1^j$ the *components* of $g$, and $\nu(g) - \min_{a,j}\nu(c_{a,j}^px^at_1^j)$ the *loss* of the family.

Status: a definition of the Lean plan of Target T5 (box H6 of the plan, tamnd/singularity-lean#678).

Lean: `Singularity.T5Assembly.ApproximateFrobeniusGrading` (statement only; see Remark 9.24.2).

Here $\nu(0) = \infty$. The inequality $\nu(g) \ge \min\nu(c_{a,j}^px^at_1^j)$ always holds. So the grading says that the sum loses at most $C$ against its least component. For $g = 0$ it says that every $c_{a,j}$ is $0$.

**Remark 9.24.2 (the Lean form).** The Lean statement `Singularity.T5Assembly.ApproximateFrobeniusGrading` is written with the multiplicative valuation, inside an algebraic closure $\Omega$ of $F$, for data of T5-R with $\lambda_1 < \infty$. It asks for $y_0 \ne 0$ such that each component $u$ of each sum $g$ satisfies $\nu(g) \le \nu(u) + \nu(y_0)$. If such $y_0$ exists, the grading holds with $C = \max(\nu(y_0), 0)$. Conversely, let the grading hold with $C$. Take $z \in K_0$ with $\nu(z) > 0$ and $n \ge 1$ with $n\nu(z) \ge C$. Then $y_0 = z^n$ works. So the Lean statement is the grading with some constant. A finite extension of $N_2$ is the same object in $\Omega$ and in $\tilde\Omega$.

Status: elementary.

This statement is not in Lean.

**Lemma 9.24.3 (the exact grading in $x$).** Let $q$ be a power of $p$, and let $L \subseteq \tilde\Omega$ be a field that contains $K_0$ and has the value group $\Gamma$. For $b_a \in L$, $a \in A_q$,
$$\nu\Big(\sum_{a \in A_q}b_a^qx^a\Big) = \min_a\nu(b_a^qx^a).$$

Status: elementary. It is Lemma 4.3.5, part 1, and Lemma 9.6.12, part 2, in this form.

This statement is not in Lean.

*Proof.* A nonzero term has the value $q\nu(b_a) + \sum_ia_i\nu(x_i)$. It lies in the coset $\sum_ia_i\nu(x_i) + q\Gamma$, since $\nu(b_a) \in \Gamma$. By (C1) the $\nu(x_i)$ are a basis of $\Gamma$, and $0 \le a_i < q$, so distinct $a$ give distinct cosets. So the nonzero terms have distinct values, and the least one is the value of the sum. $\square$

Put $M = N_1^p(x)$. Since $x_i^p \in N_1^p$, we have $M = N_1^p[x] = \{\sum_{a \in A_p}b_a^px^a : b_a \in N_1\}$, and the expression is unique by Lemma 9.24.3. Also $K_0 \subseteq M$, since $k$ is perfect and $K_0 = k(x^p)(x)$.

**Corollary 9.24.4 (reduction to the direction of $t_1$).** The grading of Definition 9.24.1 holds with the constant $C$ if and only if for all $G_0, \dots, G_{p-1} \in M$
$$\nu(G_jt_1^j) \ge \nu\Big(\sum_{l < p}G_lt_1^l\Big) - C \quad \text{for each } j.$$

Status: elementary.

This statement is not in Lean.

*Proof.* Write $G_j = \sum_ac_{a,j}^px^a$ with $c_{a,j} \in N_1$. By Lemma 9.24.3 with $L = N_1$, we have $\nu(c_{a,j}^px^at_1^j) \ge \nu(G_jt_1^j)$ for each $a$, with equality for the $a$ where the minimum is reached. $\square$

**Theorem 9.24.5 (the grading holds).** Let $\lambda_1 < \infty$. Then $(x, t_1)$ has the approximate Frobenius grading with the constant
$$C^* = (p - 1)(\lambda_1 - \nu(t_1)),$$
and $C^* > 0$. In the Lean form of Remark 9.24.2, a witness is $y_0 = (e/t_1)^{p-1}$ for each $e \ne 0$ with $\nu(e) \ge \nu(t_1 - c)$ for all $c \in K_0$.

Status: a result of this project. It is Proposition 9.6.13 with $q = p$, transported by the Frobenius (Remark 9.24.6). The proofs in this section have not had an outside reading. Proof B uses only Lemma 3.57.3, part 3, for polynomials, and elementary facts.

This statement is not in Lean. The Lean statement of Remark 9.24.2 is not proved in Lean.

*Proof A (on $N_1$).* Step 1. For $0 < l < p$, the map $D^{[l]}$ vanishes on $M$. Indeed $T_0(b^p) = T_0(b)^p$, and in characteristic $p$ we have $(\sum_i\beta_iZ^i)^p = \sum_i\beta_i^pZ^{ip} \in N_1[[Z^p]]$. Also $T_0(x^a) = x^a$. So $T_0(M) \subseteq N_1[[Z^p]]$.

Step 2. Let $G_j \in M$ and $g = \sum_{j < p}G_jt_1^j$. Modulo $Z^p$ we have $T_0(g) \equiv \sum_jG_j(t_1 + Z)^j$. So for $l < p$
$$D^{[l]}(g) = \sum_{j = l}^{p-1}\binom{j}{l}G_jt_1^{j-l}.$$

Step 3. Put $S_l = t_1^lD^{[l]}(g) = \sum_{j \ge l}\binom{j}{l}G_jt_1^j$ and $\delta = \lambda_1 - \nu(t_1)$. Then $\delta > 0$ by the Setting, and (T) gives $\nu(S_l) \ge \nu(g) - l\delta$.

Step 4. We show $\nu(G_lt_1^l) \ge \nu(g) - (p - 1)\delta$ by descending induction on $l$. For $l = p - 1$, $G_{p-1}t_1^{p-1} = S_{p-1}$. For $l < p - 1$, $G_lt_1^l = S_l - \sum_{j > l}\binom{j}{l}G_jt_1^j$. The binomial coefficients lie in $\mathbb{F}_p$, so their values are $0$ or $\infty$. By Step 3 and the induction hypothesis, each term has a value at least $\nu(g) - (p - 1)\delta$.

Step 5. Corollary 9.24.4 gives the grading with $C^* = (p - 1)\delta$. For the witness: $\nu(e) \ge \lambda_1$, so $\nu(y_0) = (p - 1)(\nu(e) - \nu(t_1)) \ge C^*$. $\square$

If $g = 0$, the proof gives $G_l = 0$ for each $l$, and so $c_{a,j} = 0$ for all $(a, j)$. So the proof also shows that $(x, t_1)$ is $p$-independent in $N_1$.

*Proof B (polynomials only).* This proof avoids the Taylor map on $N_1$. It uses the polynomial form of Lemma 3.57.3, part 3: for a nonzero $P \in K_0[T]$ and $i \ge 1$, $\nu(P^{[i]}(t_1)) + i\lambda_1 > \nu(P(t_1))$, where $P^{[i]}$ is the Hasse derivative.

Step 1 (density). We show: the grading on $E$ with a constant $C$, that is for families with $c_{a,j} \in E$, gives the grading on $N_1$ with the same $C$. Let $c_{a,j} \in N_1$, let $g$ be the sum, and fix a component $u_0 = c_{a_0,j_0}^px^{a_0}t_1^{j_0} \ne 0$. Choose a real number $R$ with $R > \nu(u_0) + C$, and $R > \nu(g)$ if $g \ne 0$. Since $\nu$ has rank one, $E$ is dense in $N_1$, so there are $e_{a,j} \in E$ with $p\nu(c_{a,j} - e_{a,j}) + \nu(x^at_1^j) > R$ for all $(a, j)$. The new components differ from the old ones by elements of value greater than $R$, and so does the new sum $g'$ from $g$. So the new component $u'_0$ has $\nu(u'_0) = \nu(u_0)$. If $g \ne 0$, then $\nu(g') = \nu(g)$, and the grading on $E$ gives $\nu(u_0) \ge \nu(g) - C$. If $g = 0$, then $\nu(g') > R > \nu(u'_0) + C$, against the grading on $E$. So $u_0 = 0$ when $g = 0$.

Step 2 (denominators). Let $c_{a,j} \in E$. Take $h \in K_0[t_1]$, $h \ne 0$, with $hc_{a,j} \in K_0[t_1]$ for all $(a, j)$. Multiplying $g$ by $h^p$ shifts the values of $g$ and of all components by $p\nu(h)$. So we may assume $c_{a,j} = P_{a,j}(t_1)$ with $P_{a,j} \in K_0[T]$.

Step 3. Put $P = \sum_{a,j}P_{a,j}^px^aT^j$ and $G_j = \sum_aP_{a,j}^px^a$. Then $G_j \in K_0[T^p]$. For $0 < i < p$ the Hasse derivative of $T^{pn}$ is $\binom{pn}{i}T^{pn-i}$, and $\binom{pn}{i} \equiv 0$ modulo $p$. So $G_j^{[i]} = 0$ for $0 < i < p$, and the Leibniz rule for Hasse derivatives gives $P^{[l]} = \sum_{j \ge l}\binom{j}{l}G_jT^{j-l}$ for $l < p$.

Step 4. If $P(t_1) \ne 0$, then $P \ne 0$ and the polynomial bound gives $\nu(P^{[l]}(t_1)) > \nu(P(t_1)) - l\lambda_1$ for $l \ge 1$. If $P(t_1) = 0$, then $P = 0$, because $t_1$ is transcendental over $K_0$ (Lemma 3.57.3, part 3), and all $P^{[l]}$ are $0$. In both cases Steps 3 and 4 of Proof A, with $G_j(t_1)$ in place of $G_j$, give $\nu(G_l(t_1)t_1^l) \ge \nu(g) - C^*$. Lemma 9.24.3 with $L = E$ finishes the proof. $\square$

Proof B is the route for Lean. The polynomial bound is `Singularity.T4TaylorBound.taylorBound`, and the density of $E$ in $N_1$ is in the file `T1HenselizationDense.lean` for an arbitrary intermediate field. We have not run Lean for this proof.

**Remark 9.24.6 (Theorem 9.24.5 is Proposition 9.6.13 for $q = p$).** Take $q = p$ and the center $a = 0$ in Proposition 9.6.13. Then $\sigma = \tau = t_1^{1/p}$ and $\kappa = (\lambda_1 - \nu(t_1))/p$. Part 4 of Proposition 9.6.13, with the grading in $y$ of Lemma 9.6.12, part 2, says that $w = \sum_j\tau^jw_j$ with $w_j \in N_1(y)$ loses at most $(p - 1)\kappa$ against its least component. Apply $\varphi(u) = u^p$. Then $\varphi(w) = \sum_jt_1^jw_j^p$, and $w_j^p \in M$: if $w_j = \sum_by^bc_b$, then $w_j^p = \sum_bx^bc_b^p$. The map $\varphi$ multiplies values by $p$, so the loss becomes $p(p - 1)\kappa = C^*$. So Proof A is the proof of Proposition 9.6.13 written on $N_1$. The loss in the basis $t_1^j$ is $(p - 1)(\lambda_1 - \nu(t_1))$. It is $(p - 1)\lambda_1$ only when $\nu(t_1) = 0$, as the text after Proposition 9.6.13 says.

This statement is not in Lean.

**Proposition 9.24.7 (the constant is sharp).** Let $(x, t_1)$ be as in the Setting.

1. If $\lambda_1 < \infty$, the grading fails for each constant $C < C^*$. So $C^*$ is the least admissible constant.
2. If $\lambda_1 = \infty$, the grading fails for each constant.

Status: a result of this project, elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Choose $a_r \in K_0$ with $\gamma_r = \nu(t_1 - a_r)$ strictly increasing to $\lambda_1$ (to $\infty$ if $\lambda_1 = \infty$). This is Lemma 3.57.3, part 2, if $\lambda_1 < \infty$, and the definition of the distance if $\lambda_1 = \infty$. For large $r$ we have $\gamma_r > \nu(t_1)$, and then $\nu(a_r) = \nu(t_1)$. Put
$$w_r = (t_1 - a_r)^{p-1} = \sum_{j < p}\binom{p-1}{j}(-a_r)^{p-1-j}t_1^j.$$
Here $\binom{p-1}{j} \equiv (-1)^j \not\equiv 0$ modulo $p$, so each coefficient $G_j = \binom{p-1}{j}(-a_r)^{p-1-j}$ is a nonzero element of $K_0 \subseteq M$. Each $G_jt_1^j$ has the value $(p - 1)\nu(t_1)$, while $\nu(w_r) = (p - 1)\gamma_r$. Write $G_j = \sum_ac_{a,j}^px^a$ with $c_{a,j} \in K_0$. By Lemma 9.24.3 some component $c_{a,j}^px^at_1^j$ has the value $(p - 1)\nu(t_1)$. So the loss of this family is at least $(p - 1)(\gamma_r - \nu(t_1))$. This tends to $C^*$ from below if $\lambda_1 < \infty$, and to $\infty$ if $\lambda_1 = \infty$. $\square$

For $p = 2$ the witness is $w_r = t_1 - a_r$. This is the phenomenon of Lemma 9.6.12, part 4, and Example 9.6.14.

**Corollary 9.24.8 (when the grading holds).** For $(x, t_1)$ as in the Setting the following are equivalent:

- (a) the grading of Definition 9.24.1 holds with some constant;
- (b) $\lambda_1 < \infty$;
- (c) $\operatorname{dist}(t_1, M) < \infty$, with $M = N_1^p(x)$;
- (d) the derivation $d/dt_1$ of $E$ over $K_0$ is continuous;
- (e) $[\hat N_1 : \hat N_1^p] = p^{m+1}$, where $\hat N_1$ is the completion of $N_1$.

When they hold, $\operatorname{dist}(t_1, M) = \lambda_1$.

Status: a result of this project. The proof in this section has not had an outside reading. Part (e) uses the fact that a finite dimensional vector space over a complete field of rank one is complete [Kuh-book].

This statement is not in Lean.

*Proof.* (a) and (b) are equivalent by Theorem 9.24.5 and Proposition 9.24.7.

(b) implies (c), with the value. For $c \in M$ we have $D^{[1]}(t_1 - c) = 1$ by Step 1 of Proof A. So (T) with $l = 1$ gives $0 \ge \nu(t_1 - c) - \lambda_1$, and $\operatorname{dist}(t_1, M) \le \lambda_1$. Since $K_0 \subseteq M$, also $\operatorname{dist}(t_1, M) \ge \lambda_1$.

(c) implies (b), since $K_0 \subseteq M$.

(b) implies (d): (T) with $l = 1$, since $D^{[1]} = d/dt_1$ on $E$.

(d) implies (b). If $\lambda_1 = \infty$, choose $a_r$ as in the proof of Proposition 9.24.7. Then $t_1 - a_r \to 0$, while $d/dt_1(t_1 - a_r) = 1$. So $d/dt_1$ is not continuous at $0$.

(b) and (e) are equivalent. The field $\hat N_1^p$ is complete, because $\varphi$ multiplies values by $p$ and so maps Cauchy sequences to Cauchy sequences in both directions. A finite dimensional vector space over a complete field of rank one is complete [Kuh-book], so it is closed in each valued extension. So $\hat N_1^p(x)$ and $\hat N_1^p(x, t_1)$ are closed in $\hat N_1$. The second contains $N_1 = N_1^p(x, t_1)$ (Lemma 9.6.12, part 1, with $q = p$, transported by $\varphi$), which is dense, so it is $\hat N_1$. The first is the closure of $M$: it is closed, it contains $M$, and each $\sum_ab_a^px^a$ with $b_a \in \hat N_1$ is a limit of elements of $M$. The field $\hat N_1$ has the value group $\Gamma$, so $x$ is $p$-independent in $\hat N_1$ by Lemma 9.24.3. So $[\hat N_1 : \hat N_1^p] = p^{m+1}$ if and only if $t_1$ is not in the closure of $M$. If $\lambda_1 < \infty$, the derivation $D^{[1]}$ is bounded on $N_1$ by (T), so it extends to a continuous derivation of $\hat N_1$ (Lemma 9.11.2, part 2). It kills $M$, so it kills the closure of $M$, while it maps $t_1$ to $1$. So $t_1$ is not in the closure of $M$. If $\lambda_1 = \infty$, then $t_1 = \lim a_r$ lies in the closure of $K_0$, so in the closure of $M$. $\square$

Corollary 9.24.8 is the first level analogue of Lemma 9.11.11: continuity of the derivation and the $p$-degree of the completion.

**Proposition 9.24.9 (any power of $p$ and a moved center).** Let $\lambda_1 < \infty$. Let $q = p^e$ with $e \ge 1$, let $b \in K_0$, and put $s = t_1 - b$. Put $N_1^q(x) = \{\sum_{a \in A_q}c_a^qx^a : c_a \in N_1\}$. Then:

1. $N_1 = \bigoplus_{j < q}N_1^q(x)s^j$.
2. For $G_j \in N_1^q(x)$ and $g = \sum_{j < q}G_js^j$ we have $\nu(G_js^j) \ge \nu(g) - (q - 1)(\lambda_1 - \nu(s))$ for each $j$.
3. The constant of part 2 is the least admissible one.
4. For each $\varepsilon > 0$ there is $b \in K_0$ with $(q - 1)(\lambda_1 - \nu(s)) < \varepsilon$.

Inside $N_1^q(x)$ the grading in $x$ is exact, by Lemma 9.24.3.

Status: a result of this project. It is Proposition 9.6.13 for general $q$, with $a = b^{1/q}$, transported by $\varphi$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Lemma 9.6.12, part 1, gives $[N_1^{1/q} : N_1] = q^{m+1}$ with the basis $y^a\tau^j$. Transported by $\varphi$, the monomials $x^at_1^j$, $a \in A_q$, $j < q$, are a basis of $N_1$ over $N_1^q$. Since $K_0 = k(x^q)(x) \subseteq N_1^q(x)$, we have $b \in N_1^q(x)$, and the change from $t_1^j$ to $s^j$ is triangular over $N_1^q(x)$ with $1$ on the diagonal.

(2) Since $b \in K_0$, $\operatorname{dist}(s, K_0) = \lambda_1$, so $\nu(s) < \lambda_1$. We have $T_0(c^q) \in N_1[[Z^q]]$, $T_0(x) = x$ and $T_0(s) = s + Z$. So for $l < q$, $D^{[l]}(g) = \sum_{j \ge l}\binom{j}{l}G_js^{j-l}$, and $\nu(s^lD^{[l]}(g)) \ge \nu(g) - l(\lambda_1 - \nu(s))$ by (T). The descending induction of Proof A, from $l = q - 1$, gives part 2.

(3) Take $a_r$ as in the proof of Proposition 9.24.7 and $w_r = (s - (a_r - b))^{q-1} = (t_1 - a_r)^{q-1}$. By Lucas's theorem $\binom{q-1}{j} \equiv (-1)^j$ modulo $p$ for each $j < q$, since all digits of $q - 1$ in base $p$ are $p - 1$. The coefficients lie in $K_0 \subseteq N_1^q(x)$. For large $r$ we have $\nu(a_r - b) = \nu(s)$, each component has the value $(q - 1)\nu(s)$, and $\nu(w_r) = (q - 1)\nu(t_1 - a_r)$ tends to $(q - 1)\lambda_1$.

(4) Take $b = a_r$ with $r$ large. $\square$

The center matters. Remark 9.6.15 says that a strict inequality of the first level survives at the second level if the loss is less than a margin that does not depend on the center. Part 4 is what makes the loss small, and the Lean statement of Remark 9.24.2 has neither a general $q$ nor a center.

**Example 9.24.10 (Example 9.6.14 again).** Let $p = 2$, $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, and let $t_1 = \sum_kx^{n_k}$ with values $s_k = \nu(x^{n_k})$ and $1 - 2^{-k} < s_k < 1 - 2^{-k-1}$, as in Example 9.6.14. As there, we assume that $t_1$ is transcendental over $K_0$ and that $K_0(t_1)/K_0$ is immediate, and we do not check it here. Then $\lambda_1 = 1$ and $\nu(t_1) = s_1$, so Theorem 9.24.5 gives $C^* = 1 - s_1$. With $a_r = \sum_{k \le r}x^{n_k}$, the witnesses $w_r = t_1 - a_r$ of Proposition 9.24.7 have the components $t_1$ and $a_r$, both of value $s_1$, and $\nu(w_r) = s_{r+1}$. Their losses $s_{r+1} - s_1$ increase to $1 - s_1$, and the constant is not attained. With the center $b = a_r$ of Proposition 9.24.9, the constant becomes $1 - s_{r+1} < 2^{-r-1}$.

This statement is not in Lean.

**Proposition 9.24.11 (the grading and the open class).**

1. Each field of the class (O) has $\lambda_1 < \infty$ (Theorem 9.10.16, part 3). So Theorem 9.24.5 holds on (O), in particular on (O2), (O1-K) and (O1-W).
2. The grading of Definition 9.24.1 is a statement about $x$ and $N_1$ alone. FIN at $E$ is a statement about $A(E)$, which depends on $t_2$. So no statement about $N_1$ alone decides FIN at $E$.
3. On each field of (O1-K) the grading holds, and FIN fails at $U$ (Corollary 9.16.4, part 1). Let $\delta(F) = m + 2 - \log_p[\hat F : \hat F^p]$ be the deficit of Definition 9.78.1. At $\delta(F) = 1$: on each field of (O) on which $\partial_2$ is not continuous the grading holds, and FIN fails at $E$ (Corollary 9.15.18, part 2). We know no field of (O1-K) (Question 9.11.19) and no field of (O) with a discontinuous derivation (Question 9.12.10). So these are conditional counterexamples to "the grading implies FIN".

Status: a result of this project. Part 3, second statement, needs no outside input. At $\delta(F) = 1$, Corollary 9.15.18, part 2, holds by Corollary 9.103.11 and Corollary 9.101.7, part 1, after the swap of $t_1$ and $t_2$. At $\delta = 2$ the second statement is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof used.

This statement is not in Lean.

*Proof.* Part 1 is Theorem 9.10.16, part 3, with Theorem 9.24.5. Part 2 is a reading of Definition 9.24.1. Part 3 is part 1 with the cited corollaries, which hold at $\delta(F) = 1$ as the status line says. $\square$

The grading at the second level is the one that sees the open class.

**Definition 9.24.12 (the grading at the second level).** Let the data be data of T5-R. The field $F$ has the *approximate Frobenius grading at the second level* if there is $C \ge 0$ such that for each family $(c_{a,j,l})$ with $c_{a,j,l} \in N_2$, $a \in A_p$ and $0 \le j, l < p$, and for $g = \sum c_{a,j,l}^px^at_1^jt_2^l$, each component satisfies $\nu(c_{a,j,l}^px^at_1^jt_2^l) \ge \nu(g) - C$.

Status: a definition of this section.

This statement is not in Lean.

By Lemma 9.6.6, part 3, $(x, t_1, t_2)$ is a $p$-basis of $N_2$, so each element of $N_2$ is such a sum $g$, in exactly one way.

**Proposition 9.24.13 (the grading at the second level and the $p$-degree).** Let the data be data of T5-R.

1. $F$ has the grading at the second level if and only if $\partial_1$ and $\partial_2$ are both continuous, and so (Lemma 9.11.11, part 2) if and only if $[\hat F : \hat F^p] = p^{m+2}$.
2. If $\partial_1$ and $\partial_2$ are bounded with the constants $\delta_1$ and $\delta_2$ (Lemma 9.11.2, part 1), then $C = (p - 1)(\delta_1 - \nu(t_1)) + (p - 1)(\delta_2 - \nu(t_2))$ is admissible.
3. The grading at the second level holds on (O2), with $\delta_1 = \operatorname{dist}(t_1, K_0(t_2)^{ac})$ and $\delta_2 = \operatorname{dist}(t_2, K_0(t_1)^{ac})$. It fails on each field of (O1-K) and of (O1-W, disc).
4. Let $F$ lie in (O) with $\delta(F) \le 1$, and let FIN hold at $U$ and at $E$. Then $F$ has the grading at the second level. At $\delta(F) = 2$ this is open (Section 9.104).

Status: a result of this project. Part 4 needs no outside input. It uses Corollary 9.15.18, parts 1 and 2, at $\delta(F) = 1$, where they hold by Corollary 9.103.11 and Corollary 9.101.7, part 1. The old form of part 4 had no hypothesis on $\delta(F)$, and it was relative to [KT18, Lemma 2.4] through Corollary 9.15.18, part 3. At $\delta = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof used. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Part 2 and the "if" direction of part 1. By Lemma 9.11.2, part 1, continuity is boundedness with some constant. A bounded $\partial_i$ extends to a continuous derivation of $\hat F$ with the same constant (Lemma 9.11.2, part 2). Since $N_2 \subseteq \hat F$, its restriction to $N_2$ is a derivation of $N_2$, bounded with the constant $\delta_i$. It kills $N_2^p$, $x$ and the other $t_{i'}$, and $\partial_it_i = 1$. From $\partial_it_i = 1$ we get $0 \ge \nu(t_i) - \delta_i$, so $\delta_i \ge \nu(t_i)$. For $l < p$, the map $\partial_i^l/l!$ is defined, because $l! \in \mathbb{F}_p^\times$ has the value $0$, and $\nu(\partial_i^ly/l!) \ge \nu(y) - l\delta_i$. Write $g = \sum_{l < p}H_lt_2^l$ with $H_l \in N_2^p(x, t_1)$. Then $\partial_2^l(g)/l! = \sum_{j \ge l}\binom{j}{l}H_jt_2^{j-l}$, and the descending induction of Proof A of Theorem 9.24.5 gives $\nu(H_lt_2^l) \ge \nu(g) - (p - 1)(\delta_2 - \nu(t_2))$. Next write $H_l = \sum_{j < p}G_{j,l}t_1^j$ with $G_{j,l} \in N_2^p(x)$. The derivation $\partial_1$ kills $N_2^p(x)$, and the same induction gives $\nu(G_{j,l}t_1^j) \ge \nu(H_l) - (p - 1)(\delta_1 - \nu(t_1))$. Multiply by $t_2^l$. Lemma 9.24.3 with $L = N_2$ gives the components of $G_{j,l}$, and finishes the proof.

The "only if" direction of part 1. Let the grading hold with $C$. Extend $\partial_1$ to the separable algebraic extension $N_2$ of $F$. The extension is unique, it kills $N_2^p$, $x$ and $t_2$, and $\partial_1t_1 = 1$. Let $y \in F$, and write $y = \sum c_{a,j,l}^px^at_1^jt_2^l$ with $c_{a,j,l} \in N_2$. Then $\partial_1y = \sum_{j \ge 1}jc_{a,j,l}^px^at_1^{j-1}t_2^l$. Each term has the value of a component of $y$ minus $\nu(t_1)$, or the value $\infty$, so it has a value at least $\nu(y) - C - \nu(t_1)$. So $\nu(\partial_1y) \ge \nu(y) - C - \nu(t_1)$, and $\partial_1$ is bounded, so continuous (Lemma 9.11.2, part 1). The case of $\partial_2$ is the same with $t_1$ and $t_2$ exchanged.

(3) On (O2), Corollary 9.12.3, part 1, gives the bounds, and part 2 applies. On (O1-K), $t_1$ is Krasner approximable over $L_{t_2}$, so $\partial_1$ is not continuous (Proposition 9.11.14, part 1). On (O1-W, disc), $\partial_1$ is not continuous by definition. In both cases part 1 shows that the grading fails.

(4) If $\delta(F) = 0$, then $[\hat F : \hat F^p] = p^{m+2}$, and part 1 applies. Let $\delta(F) = 1$. Then $\partial_1$ or $\partial_2$ is not continuous (Lemma 9.11.11, part 2). At $\delta(F) = 1$, Corollary 9.15.18, parts 1 and 2, hold with no outside input (Corollary 9.103.11 and Corollary 9.101.7, part 1). So FIN fails at $U$ or at $E$. This is against the hypothesis. $\square$

The converse of part 4 is open: we do not know whether the grading at the second level, that is $[\hat F : \hat F^p] = p^{m+2}$, implies FIN at $U$ or at $E$. On (O2) the grading holds, and FIN on (O2) is open. Theorem 9.24.5 is the part of the grading at the second level that involves only $t_1$. It holds whenever $\lambda_1 < \infty$, because $d/dt_1$ over $K_0$ is bounded by $\lambda_1$. At the second level the corresponding bound is over $K_0(t_2)$, and it can fail (Section 9.12). By Theorem 9.93.7 the grading at the second level holds if and only if $\tau(F) = 2$, that is, if and only if the $p$-degree is full.

### Part B. Three lemmas

**Lemma 9.24.14 (the distance of a $p$-th power).** Let $y \in \tilde\Omega$ be such that $K_0(y)$ has the value group $\Gamma$. Then $\operatorname{dist}(y^p, K_0) = p \cdot \operatorname{dist}(y, K_0)$.

Status: elementary. It is the argument of fact (F3) of Section 3.60 and of Lemma 3.55.4, written for distances.

This statement is not in Lean.

*Proof.* For $c \in K_0$, $\nu(y^p - c^p) = p\nu(y - c)$. So $\operatorname{dist}(y^p, K_0) \ge p\operatorname{dist}(y, K_0)$. Conversely, $x$ is a $p$-basis of $K_0$, so each $c \in K_0$ is $c = \sum_{e \in A_p}x^ec_e^p$ with $c_e \in K_0$. Then $y^p - c = (y - c_0)^p - \sum_{e \ne 0}x^ec_e^p$. The first term has a value in $p\Gamma \cup \{\infty\}$, because $y - c_0 \in K_0(y)$. A nonzero term $x^ec_e^p$ has a value in $\sum_ie_i\nu(x_i) + p\Gamma$. By (C1) these classes are distinct, and they differ from $p\Gamma$ for $e \ne 0$. So $\nu(y^p - c)$ is the least value of the terms, and $\nu(y^p - c) \le p\nu(y - c_0) \le p\operatorname{dist}(y, K_0)$. $\square$

**Lemma 9.24.15 (goodness over $B$ and over $h(B)$).** Let $B \subseteq \tilde\Omega$ be a subfield, and let $\eta \in \tilde\Omega$ be transcendental over $B$. Then $\operatorname{dist}(\eta, B) = \operatorname{dist}(\eta, h(B))$, and $\eta$ has the transcendental approximation type over $B$ if and only if it has it over $h(B)$. So $\eta$ is good over $B$ if and only if it is good over $h(B)$.

Status: a consequence of Lemma 3.58.5, parts 1 and 2.

Lean: `Singularity.T5Termination.isGoodOver_henselization_iff`, tamnd/singularity-lean#914. The Lean form works inside an algebraic closure $\Omega$ of $F$, in rank one.

*Proof.* The field $h(B)$ is algebraic over $B$, so $\eta \notin h(B)$. Lemma 3.58.5, part 1, gives $\nu(\eta - B) = \nu(\eta - h(B))$, so the distances agree. Part 2 of the same lemma gives the types. $\square$

**Lemma 9.24.16 ($\tau = 2$ is stable under a change of data).** Let the data be data of Target T5 with $\tau(F) = 2$. Let $(x, s_1, s_2)$ be data of Target T5 for a field $F' = k(x, s_1, s_2) \subseteq \tilde\Omega$ such that $F$ is algebraic over $F'$. For example, $F \subseteq h(F')$, or $F \subseteq L$ for a finite extension $L$ of $h(F')$. Then $\tau(F') = 2$, $\operatorname{dist}(s_1, K_0) < \infty$ and $\operatorname{dist}(s_2, k(x, s_1)) < \infty$. In particular $(x, s_1, s_2)$ are data of T5-R.

Status: a result of this project, elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $u \in \mathbb{M}$ with $F' \subseteq \operatorname{cl}(u)$. Since $\operatorname{cl}(u)$ is algebraically closed and $F$ is algebraic over $F'$, we get $F \subseteq \operatorname{cl}(u)$, against $\tau(F) = 2$. The same argument with $\operatorname{cl}(\emptyset)$ shows $F' \not\subseteq \operatorname{cl}(\emptyset)$. Since $F' \subseteq \operatorname{cl}(\{s_1, s_2\})$, we get $\tau(F') = 2$. If $\operatorname{dist}(s_2, k(x, s_1)) = \infty$, then $s_2$ lies in the closure of $K_0(s_1)$, so in $\operatorname{cl}(s_1)$, and $F' \subseteq \operatorname{cl}(s_1)$. If $\operatorname{dist}(s_1, K_0) = \infty$, then $s_1 \in \operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(s_2)$, and $F' \subseteq \operatorname{cl}(s_2)$. Both are excluded. $\square$

### Part B. The algebraic type: the statements

**Definition 9.24.17 (the statements of Target T5-HR at the second level).** Let the data be data of T5-R.

1. A *henselian good pair for $N_2$* is a pair $(t'_1, t'_2)$ of elements of $N_2$ such that $t'_2$ is transcendental over $k(x, t'_1)$, $N_2 = h(k(x, t'_1, t'_2))$, and $t'_2$ is good over $h(k(x, t'_1))$. By Lemma 9.24.15, the last condition is the same as: $t'_2$ is good over $k(x, t'_1)$.
2. (TERM), the termination of the algebraic type: if $\lambda_1 < \infty$ and $t_2$ has the algebraic approximation type over $N_1$, then $N_2$ has a henselian good pair.
3. (PURE), the purely inseparable statement: each field $L$ with $N_2 \subseteq L \subseteq \tilde\Omega$, $L/N_2$ finite, immediate and purely inseparable, is $h(k(x, t'_1, t'_2))$ for some $t'_1, t'_2 \in L$.
4. (HR-R), the henselian rational statement: the same for each finite immediate $L$. This is Target T5-HR (Definition 9.1.5) for data of T5-R, with $x$ kept.
5. (SEP), the separable statement on cell 2: if $\lambda_1 < \infty$ and $t_2$ has the transcendental approximation type over $N_1$, then each finite separable immediate $L \supseteq N_2$ in $\tilde\Omega$ is $h(k(x, t'_1, t'_2))$ for some $t'_1, t'_2 \in L$.
6. (SLE$_w$) is the statement of Section 9.5: if $\lambda_1 < \infty$ and $t_2$ has the algebraic type over $E$, then an exchange pair exists (Definition 9.4.19).

We say that one of these statements holds for $F$ if it holds for the given data, and that it holds if it holds for all data of T5-R.

Status: definitions of the Lean plan of Target T5 (boxes A4 and H8 of the plan, tamnd/singularity-lean#678), and of this section for (SEP). Section 9.94 shows that a henselian good pair, where (C) fails, forces $[\hat F : \hat F^p] = p^{m+2}$ (Theorem 9.94.7). So (TERM) fails at each field of (O) (Corollary 9.94.9, part 3).

Lean: (TERM) is `Singularity.T5Assembly.AlgebraicTypeTermination`, (PURE) is `Singularity.T5Assembly.PurelyInseparableSecondLevel`, (HR-R) is `Singularity.T5Assembly.HenselianRationalSecondLevel`, and (SLE$_w$) is `Singularity.T5Assembly.SecondLevelExchange`. The Lean statements work inside an algebraic closure $\Omega$ of $F$. The Lean plan also has `Singularity.T5Assembly.HenselianSkeleton`, which is the implication from the grading, (TERM) and (PURE) to (HR-R). Section 9.79 shows on paper that (TERM) and (SLE$_w$) are false for every prime $p$, at the field $F_{ex}$ of Section 9.71 (Corollaries 9.79.5 and 9.79.6). So `AlgebraicTypeTermination` and `SecondLevelExchange` are false. In Lean they are refuted under one named hypothesis, `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, which is Theorem 9.4.10, part A4: `Singularity.T5Unconditional.ExchangeFailure.not_algebraicTypeTermination` and `Singularity.T5Unconditional.ExchangeFailure.not_secondLevelExchange`. `HenselianSkeleton` holds only because its premise is false (Remark 9.79.7). The forms on $\tau = 2$ stay open (Definition 9.79.8).

The pair of (TERM) lies in $N_2$, not in $F$. The hypothesis of (TERM) is the algebraic type over $N_1$. The hypothesis of (SLE$_w$) is the algebraic type over $E$. Proposition 9.24.18, part 1, shows that they agree.

### Part B. Where the termination has content

**Proposition 9.24.18 (the termination is a statement about cell 4).** Let the data be data of T5-R with $\lambda_1 < \infty$.

1. The type of $t_2$ over $N_1$ is algebraic if and only if the type of $t_2$ over $E$ is algebraic. So the hypothesis of (TERM) says: $F$ lies in cell 3 or in cell 4.
2. If $F$ lies in cell 3, the conclusion of (TERM) holds, with a good pair $(u, v)$ in $F$ that generates $F$.
3. So (TERM) is equivalent to: for each datum of T5-R in cell 4, $N_2$ has a henselian good pair. In particular (TERM) holds if no datum of T5-R lies in cell 4. The field $F_{ex}$ of Section 9.71 is a datum in cell 4 whose $N_2$ has no henselian good pair, so (TERM) is false (Corollary 9.79.5).
4. The conclusion of (TERM) depends only on $(k, x, N_2)$, so only on $(k, x, F^h)$. It does not see the choice of $(t_1, t_2)$, and it does not see the subfield $F$ of $N_2$.

Status: a result of this project, elementary. The proof in this section has not had an outside reading.

Lean: `Singularity.T5Termination.isAlgebraicApproximationType_henselization_iff` (part 1), `Singularity.T5Termination.exists_termination_of_isGeneratingGoodPair` with `Singularity.T5Termination.IsGeneratingGoodPair` (part 2), and `Singularity.T5Termination.algebraicTypeTermination_iff_cellFour` with `Singularity.T5Termination.AlgebraicTypeTerminationCellFour` (part 3), tamnd/singularity-lean#914.

*Proof.* (1) The set $\nu(t_2 - E)$ has no largest element (Lemma 9.2.2, part 1), and $\lambda_2 < \infty$. So $t_2$ is not dense over $E$, and its type over $E$ is transcendental or algebraic (Definition 3.58.2). The element $t_2$ is transcendental over $E$, so Lemma 9.24.15 applies with $B = E$: the distances over $E$ and over $N_1$ agree, so $t_2$ is not dense over $N_1$, and the transcendental types agree. So the algebraic types agree too.

(2) Let $(u, v)$ be a good pair in $F$ with $F = k(x, u, v)$. Then $x, u, v$ are algebraically independent (Lemma 9.1.2, part 3), $N_2 = h(F) = h(k(x, u, v))$, and $v$ is good over $k(x, u)$, so over $h(k(x, u))$ by Lemma 9.24.15. Take $(t'_1, t'_2) = (u, v)$.

(3) By part 1 the hypothesis of (TERM) is "cell 3 or cell 4", and by part 2 cell 3 gives the conclusion.

(4) The conclusion is about pairs of elements of $N_2$ and henselizations inside $N_2$, with the fixed $x$. $\square$

A henselian good pair is weaker than a good pair in $F$ that generates $F$: the pair may lie in $N_2 \setminus F$, and it must generate only $N_2$. So (TERM) does not say that cell 4 is empty. It says that the henselian form of cell 3 holds everywhere. By part 4, (TERM) is blind in the sense of Remark 9.19.16(d): it cannot tell $F$ from another field $F'$ with $F'^h = F^h$, so it cannot by itself tell a field of (O2) from a field outside (O2) with the same henselization. Correction (Section 9.60): for data of T5-R with the same $x$ and $\tau = 2$, the membership in (O2) also depends only on $F^h$ (Corollary 9.60.6, part 3), so no such two fields exist.

**Proposition 9.24.19 (the second level exchange gives the termination).** Let the data be data of T5-R. If (SLE$_w$) holds for $F$, then (TERM) holds for $F$. More precisely, let $(u, v)$ be a pair with $u \in F$ and $v \in F^h$ that satisfies conditions 1 to 3 of Definition 9.4.19. In case (a), $(u, v)$ is a henselian good pair for $N_2$. In case (b), $(v, u - v)$ is one.

Status: a result of this project, elementary. The proof uses conditions 1 to 3 of Definition 9.4.19 only. The proof in this section has not had an outside reading.

Lean: `Singularity.T5Termination.exists_termination_of_isExchangePair` (the pair) and `Singularity.T5Termination.algebraicTypeTermination_of_secondLevelExchange` (the implication), tamnd/singularity-lean#914. The same file proves `Singularity.T5Termination.t5Hypotheses_of_secondLevelExchange`, `Singularity.T5Termination.t5OpenHypotheses_of_secondLevelExchange` and `Singularity.T5Termination.henselianRationalSecondLevel_of_secondLevelExchange`: the Lean assembly of (HR-R) with no hypothesis (TERM). The file does not prove (SLE$_w$), (TERM) on cell 4 or (HR-R).

*Proof.* By Proposition 9.24.18, part 1, the hypothesis of (TERM) gives the hypothesis of (SLE$_w$). So let $(u, v)$ be a pair as in the statement. Since $u, v \in N_2$ and $N_2$ is henselian, $h(k(x, u, v)) \subseteq N_2$. By condition 2, $F \subseteq h(k(x, u, v))$, so $N_2 = h(F) \subseteq h(k(x, u, v))$. So $N_2 = h(k(x, u, v))$, and $x, u, v$ are algebraically independent, since $\operatorname{trdeg}_kN_2 = m + 2$. In case (a), $v$ is transcendental over $k(x, u)$ by condition 1 and good over $k(x, u)$ by condition 3, so $(u, v)$ is a henselian good pair (Definition 9.24.17, part 1). In case (b), $k(x, v, u - v) = k(x, u, v)$, so $N_2 = h(k(x, v, u - v))$, and $u - v$ is transcendental and good over $k(x, v)$ by condition 3. So $(v, u - v)$ is a henselian good pair. $\square$

**Proposition 9.24.20 (a partial converse).** Let the data be data of T5-R with $\tau(F) = 2$, and let $(t'_1, t'_2)$ be a henselian good pair for $N_2$ with $t'_1 \in F$. Then $(t'_1, t'_2)$ is an exchange pair of case (a) (Definition 9.4.19).

Status: a result of this project, elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $u = t'_1 \in F$ and $v = t'_2 \in N_2 = F^h$. Condition 1 is part of Definition 9.24.17, part 1. Condition 2 holds, since $F \subseteq N_2 = h(k(x, u, v))$. Condition 3, case (a), holds by Lemma 9.24.15. Condition 4: suppose $\operatorname{dist}(v, k(x, u)^{ac}) = \infty$. Then $v$ lies in the closure of $K_0(u)^{ac}$, which is $\operatorname{cl}(u)$. So $k(x, u, v) \subseteq \operatorname{cl}(u)$. The field $N_2$ is algebraic over $k(x, u, v)$ and $\operatorname{cl}(u)$ is algebraically closed, so $F \subseteq N_2 \subseteq \operatorname{cl}(u)$, against $\tau(F) = 2$. $\square$

So (TERM) and (SLE$_w$) differ in one point: (SLE$_w$) asks that one coordinate of the pair lies in $F$. The next results show that this is the point where M is decided. On (O2) no henselian good pair with $t'_1 \in F$ exists, because no field of (O) has an exchange pair (Proposition 9.46.1). Correction (Section 9.60): when $\tau = 2$ the point is empty. Then (TERM) and (SLE$_w$) are equivalent for each field, and on (O2) no henselian good pair exists at all (Corollary 9.60.7). When $\tau = 1$, Proposition 9.24.20 holds in the form of Corollary 9.66.10. The difference between (TERM) and (SLE$_w$) lies on the fields of (O1) with a henselian good pair, where the pair is in configuration (R) and breaks the exchange property (Section 9.66).

### Part B. The termination and the property M

**Proposition 9.24.21 (what a henselian good pair gives).** Let the data be data of T5-R, and let $(t'_1, t'_2)$ be a henselian good pair for $N_2$. Put $F'' = k(x, t'_1, t'_2)$ and $F^+ = F(t'_1, t'_2) \subseteq N_2$.

1. $(x, t'_1, t'_2)$ are data of Target T5 for $F''$, and M($F''$) and M($F^+$) hold.
2. $F \subseteq F^+ \subseteq F^h$, and $F^+/F$ is finite. If Question 3.59.15 has a positive answer for $F \subseteq F^+$, then M($F$) holds.
3. Let $\tau(F) = 2$, and let there be $u \in F$ with $h(k(x, u)) = h(k(x, t'_1))$. Then M($F$) holds.

Status: a result of this project, with the cited input of Lemma 9.6.5 and Theorem 9.8.9. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Lemma 9.6.5, part 1, with $L = N_2$, gives the data. The element $t'_2$ is good over $k(x, t'_1) = K_0(t'_1)$: it has infinite distance or the transcendental type. So Lemma 9.6.5, part 3, gives M($F''$). The field $F^+ = F''(t_1, t_2)$ is generated over $F''$ by two elements of $N_2 = h(F'')$, which are algebraic over $F''$. So $F'' \subseteq F^+ \subseteq N_2$ with $[F^+ : F''] < \infty$, and Lemma 9.6.5, part 2, gives M($F^+$).

(2) $F^+ = F(t'_1, t'_2)$ with $t'_1, t'_2 \in F^h$, algebraic over $F$. This is the situation of Question 3.59.15 with $F' = F^+$, and M($F^+$) holds by part 1.

(3) Put $b = u \in F$ and $\eta = t'_2 \in F^h$. The field $h(K_0(u, t'_2))$ contains $h(k(x, u)) = h(k(x, t'_1))$, so it contains $t'_1$, and so it contains $F''$ and $N_2 = h(F'')$. Since $u, t'_2 \in N_2$, we get $N_2 = h(k(x, u, t'_2))$, and in particular $F \subseteq h(K_0(u, t'_2))$. The element $t'_2$ is good over $h(k(x, u)) = h(k(x, t'_1))$, so it is good over $k(x, u)$ by Lemma 9.24.15. Lemma 9.6.5, parts 1 and 3, for the pair $(u, t'_2)$ and $L = N_2$, gives M($K_0(u, t'_2)$). Theorem 9.8.9 gives M($F$). $\square$

This sharpens the remark after Lemma 9.6.5 in one point. That remark says that the step from M($F'$) to M($F$) is Question 3.59.15 if $F \subseteq F' \subseteq N_2$. For $L = N_2$ the inclusion $F \subseteq F''$ is not needed: one passes to $F^+$, which carries M and contains $F$. When $\tau(F) = 2$, Theorem 9.60.4 gives M($F$) from M($F''$) directly, with no use of Question 3.59.15 (Corollary 9.60.9).

**Corollary 9.24.22 (the termination against (O2)).**

1. If (TERM) holds, and Question 3.59.15 has a positive answer for the extensions $F \subseteq F^+$ of Proposition 9.24.21, then M holds for all data of T5-R, and (O2) is empty. For the claim that (O2) is empty, (TERM) alone suffices, and Question 3.59.15 is needed only for M on the data with $\tau = 1$ (Corollary 9.60.7, part 3).
2. Let $F$ lie in (O2). If (TERM) holds for $F$, then Question 3.59.15 has a negative answer for $F \subseteq F^+$. So if (O2) is not empty, then (TERM) fails for some datum, or Question 3.59.15 has a negative answer. The hypothesis of this part is never satisfied, because (TERM) fails for each field of (O2) (Corollary 9.60.7, part 3). So the part is empty, and the first case of its last sentence holds whenever (O2) is not empty.
3. Let $F$ lie in (O2). Then no henselian good pair $(t'_1, t'_2)$ for $N_2$ has $h(k(x, t'_1)) = h(k(x, u))$ for some $u \in F$. In particular no henselian good pair has $t'_1 \in F$.
4. Under FIN at $U$, and relative to Theorem 4.1.2: let $F$ lie in (O2), and let $F_V$ be the field of Proposition 9.19.3. There is no pair $(u, v)$ with $u \in F_V$, $v \in F^h$, $v$ transcendental and good over $k(x, u)$ and $F^h = h(k(x, u, v))$. This strengthens Proposition 9.19.3, part 4, which says that there is no good pair inside $F_V$.
5. The first case of Corollary 9.19.4 is the case $u = t_1$ of Proposition 9.24.21, part 3.

Status: a result of this project. Part 4 is relative to Theorem 4.1.2, through Lemma 9.18.10 and Proposition 9.19.3. The proof in this section has not had an outside reading. The hypothesis "(TERM) holds" of part 1 is false (Corollary 9.79.5), so part 1 gives nothing. Its content on $\tau = 2$ is Corollary 9.60.7, part 3.

This statement is not in Lean.

*Proof.* (1) Let the data be data of T5-R. If $\lambda_1 = \infty$, Proposition 9.2.1, part 4, gives M($F$). If $t_2$ has the transcendental type over $E$, Theorem 9.3.3 gives M($F$). Otherwise the hypothesis of (TERM) holds (Proposition 9.24.18, part 1), and Proposition 9.24.21, part 2, gives M($F$). By Remark 9.19.1, (O2) is the class of fields of cell 4 with $\tau = 2$ where M fails, so it is empty.

(2) A field of (O2) is a datum of T5-R in cell 4 (Remark 9.19.1). So (TERM) gives a pair, and M($F^+$) holds by Proposition 9.24.21, part 1, while M($F$) fails.

(3) A field of (O2) has $\tau(F) = 2$, and M($F$) fails. Proposition 9.24.21, part 3, excludes such a pair.

(4) By Proposition 9.19.3, parts 1 and 4, $F_V$ lies in (O2) and $F_V^h = F^h$. A pair as in part 4 is a henselian good pair for $F_V^h$ with first coordinate in $F_V$ (Lemma 9.24.15). Part 3 for $F_V$ excludes it.

(5) In the first case of Corollary 9.19.4, $V \in F^h$ has the transcendental type over $E$ and $t_2 \in h(K_0(V))$. Then $F = K_0(t_1, t_2) \subseteq h(E(V)) \subseteq F^h$, so $h(E(V)) = F^h$, and $V$ is transcendental over $E$ since $\operatorname{trdeg}_kF^h = m + 2$. So $(t_1, V)$ is a henselian good pair with $t_1 \in F$, and Proposition 9.24.21, part 3, with $u = t_1$, gives M($F$) when $\tau(F) = 2$. $\square$

Part 3 does not leave room for a henselian good pair with its first coordinate far from $F$. When $\tau = 2$, Step 1 of the proof of Theorem 9.60.4 moves the first coordinate of any henselian good pair into $F$, and keeps the henselization and the goodness. So on (O2) no henselian good pair exists, and no construction of any kind gives (TERM) on (O2) (Corollary 9.60.7, part 3). Every way to make a good pair in the handbook (Theorem 3.59.13, Theorem 9.5.10, Corollary 9.20.18) gives a pair inside $F$ or with one coordinate in $F$.

**Proposition 9.24.23 (the termination for $\tau = 2$).** Let the data be data of T5-R with $\lambda_1 < \infty$, $t_2$ of algebraic type over $E$, and $\tau(F) = 2$. The following are equivalent.

- (i) $N_2$ has a henselian good pair, that is, the conclusion of (TERM) holds for $F$.
- (ii) There are $s_1, s_2 \in N_2$ such that $(x, s_1, s_2)$ are data of T5-R for $k(x, s_1, s_2)$ that lie in cell 2, and $h(k(x, s_1, s_2)) = N_2$.

Also, each henselian good pair $(t'_1, t'_2)$ for $N_2$ has $\operatorname{dist}(t'_1, K_0) < \infty$ and $\operatorname{dist}(t'_2, k(x, t'_1)) < \infty$, and $t'_2$ has the transcendental type over $k(x, t'_1)$ and is not dense over it. The implication from (ii) to (i) does not use $\tau(F) = 2$.

Status: a result of this project, elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* From (i) to (ii), and the last claim. By Lemma 9.6.5, part 1, $(x, t'_1, t'_2)$ are data of Target T5, and $F$ is algebraic over $k(x, t'_1, t'_2)$, since $F \subseteq N_2 = h(k(x, t'_1, t'_2))$. Lemma 9.24.16 gives both distances finite, so these are data of T5-R. The element $t'_2$ is good over $h(k(x, t'_1))$, and its distance to $h(k(x, t'_1))$ is finite by Lemma 9.24.15. So it has the transcendental type over $h(k(x, t'_1))$, and so over $k(x, t'_1)$ by Lemma 9.24.15. This is cell 2.

From (ii) to (i). The type of $s_2$ over $k(x, s_1)$ is transcendental, so $s_2$ is good over $k(x, s_1)$, and so over $h(k(x, s_1))$ by Lemma 9.24.15. $\square$

So for $\tau = 2$, (TERM) says: each field of cell 4 has the same henselization, with the same $x$, as some field of cell 2. Cell 4 depends on $(k, x, F)$ (Proposition 9.20.6), while $\tau$ depends only on $F^h$ (Remark 9.19.2). (TERM) asks that cell 4 is never a property of $(k, x, F^h)$.

### Part B. The termination and FIN on (O2)

**Proposition 9.24.24 (the termination and FIN on (O2)).** Let $F$ lie in (O2).

1. Relative to Theorem 4.1.2: if FIN holds at $U$, Proposition 9.19.3 gives $V \in A(U)$ with $F^h = h(K_0(t_1, V))$ and $t_1 \in F$. But $V$ has algebraic type over $E$, so $(t_1, V)$ is not a henselian good pair.
2. If $(t'_1, t'_2)$ is a henselian good pair for $N_2$, then $h(k(x, t'_1)) \ne h(k(x, u))$ for each element $u$ of each field $F^\star$ of (O2) with $F^{\star h} = F^h$. Such fields are: $F$ itself; relative to Theorem 4.1.2, the field $F_N = K_0(t_1, V_N)$ of Proposition 9.19.9 for each finite N, with no FIN hypothesis; relative to Theorem 4.1.2, the field $F_V$ of Proposition 9.19.3 under FIN at $U$, and the field $F_{W,V}$ of Corollary 9.19.6 under FIN at $E$ and $U$; relative to Theorem 4.1.2, the fields $F^{(j)}$ of the chain of Proposition 9.19.11 when FIN fails at $U$. In particular $h(k(x, t'_1))$ is not $N(E) = h(E)$, and, relative to Theorem 4.1.2, it is none of the finite N of Proposition 9.19.9, not $A(U)$ under FIN at $U$, and not $A(E)$ under FIN at $E$ and $U$. The hypothesis of this part is never satisfied: $N_2$ has no henselian good pair (Corollary 9.60.7, part 3). So the part is empty.
3. No pair $(u, v)$ of elements of $F^h$ with $F^h = h(k(x, u, v))$ has both $u \in F$ and $v$ transcendental and good over $k(x, u)$.
4. Relative to Theorem 4.1.2: if FIN holds at both bases for every field of (O2), and statement (b) of Corollary 9.19.6 holds, then (O2) is empty, and so (TERM) on (O2) is empty of content. If (TERM) holds and Question 3.59.15 has a positive answer for the extensions $F \subseteq F^+$, then (O2) is empty (Corollary 9.24.22, part 1), and FIN on (O2) is empty of content. (TERM) alone suffices here, with no answer to Question 3.59.15 (Corollary 9.60.7, part 3).
5. The conclusions of (TERM) and of (HR-R) depend only on $(k, x, F^h)$ (Proposition 9.24.18, part 4). Each field $F^{(j)}$ of the chain of Proposition 9.19.11 and each $F_N$ of Proposition 9.19.9 has the same henselization $F^h$. So (TERM) and (HR-R) have the same truth value on all of them, and they cannot tell a field of (O2) from these fields. In the sense of Remark 9.19.16(d), they are blind to the chain. By contrast, FIN at $U$ depends on the generator $t_2$ of $F$, and Proposition 9.19.11 is exactly the failure of FIN along the chain.

Status: a result of this project. Parts 1, 2 and 4 and the facts on $F_N$ and $F^{(j)}$ in part 5 are relative to Theorem 4.1.2, through Lemma 9.18.10. The chain of Proposition 9.19.11 was also relative to [Ax70, p. 417], and it no longer needs [Ax70]. Part 3 and the rest of part 5 use no outside input. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Proposition 9.19.3, parts 1 and 4: $F_V = K_0(t_1, V)$, $F_V^h = F^h$, and $V$ has algebraic type over $E$, so it is not good over $E$.

(2) Each listed field $F^\star$ lies in (O2) with $F^{\star h} = F^h$ (Proposition 9.19.9, parts 1 and 4; Proposition 9.19.3, parts 1 and 4; Corollary 9.19.6, part 1; Proposition 9.19.11, part 2). A henselian good pair for $F^h$ is one for $F^{\star h}$, with the same $x$, and Corollary 9.24.22, part 3, applies to $F^\star$. The listed fields are $h(E)$ with $t_1 \in F$; $N = h(K_0(V_N))$ with $V_N \in F_N$ (Proposition 9.19.9); $A(U) = h(K_0(V))$ with $V \in F_V$ (Proposition 9.19.3); and $A(E) = h(K_0(W))$ with $W \in F_{W,V}$ (Corollary 9.19.6, part 2).

(3) This is Corollary 9.24.22, part 3, with Lemma 9.24.15.

(4) The first statement is Corollary 9.19.6, which is relative to Theorem 4.1.2 through Lemma 9.18.10. The second is Corollary 9.24.22, part 1.

(5) Proposition 9.24.18, part 4, and Proposition 9.19.11, part 3, with Proposition 9.19.9, part 1. $\square$

**Remark 9.24.25 (FIN and the termination).** FIN at $U$ is a statement about the algebraic part $A(U)$ of $N_2$ over one base, and its conclusion is about generation: it gives a generator with a coordinate in $F$ (Proposition 9.24.24, part 1). (TERM) is about the goodness of a transcendental second coordinate. On (O2) no pair has both properties (Proposition 9.24.24, part 3). (TERM) fails on each field of (O2) (Corollary 9.60.7, part 3). So the implication from (TERM) on (O2) to FIN on (O2) holds, with an empty hypothesis. We know no implication from FIN at $U$, or FIN at both bases, to (TERM) on (O2). This is a statement about what we checked in Sections 9.18 and 9.19, and it is not a theorem. This remark is corrected in Section 9.60.

This statement is not in Lean.

### Part C. The first level: every finite immediate extension

Theorem 4.1.2 is stated for a finite separable immediate extension of $k(x, t)$. Its henselian form extends to all finite immediate extensions, separable or not, by a change of the coordinate.

**Proposition 9.24.26 (the first level, separable or not).** Assume (C1): the values $\nu(x_1), \dots, \nu(x_m)$ are a basis of $\Gamma$. Let $s_0 \in \tilde\Omega$ be transcendental over $K_0$ with $K_0(s_0)/K_0$ immediate and $\operatorname{dist}(s_0, K_0) < \infty$, and put $N' = h(K_0(s_0))$. Let $L'$ be a field with $N' \subseteq L' \subseteq \tilde\Omega$ and $L'/N'$ finite and immediate. Then, relative to Theorem 4.1.2:

1. $m \ge 2$.
2. There is $V \in L'$, transcendental over $K_0$, with $L' = h(k(x, V))$ and $\operatorname{dist}(V, K_0) < \infty$.
3. Write $L' = N'(w_1, \dots, w_r)$ and $F_1 = k(x, s_0, w_1, \dots, w_r)$. Then $L' = h(F_1)$, and M($F_1$) holds.

In particular this holds for $N' = N_1$ when $\lambda_1 < \infty$, for every finite immediate $L' \supseteq N_1$, purely inseparable or not.

Status: a result of this project, relative to Theorem 4.1.2. Part 1 and the first claim of part 3 use no outside input. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Lemma 3.57.3, part 2.

(3), first claim. By (HA) applied $r$ times, $h(F_1) = N'(w_1, \dots, w_r) = L'$.

(2) The field $F_1$ is a finitely generated extension of $k$ of transcendence degree $m + 1$, with a valuation of rank one, trivial on $k$, with the residue field $k$ and the value group $\Gamma$, since $F_1 \subseteq L'$ and $L'$ is immediate over $N'$, which is immediate over $K_0$. By (C1), the classes of the $\nu(x_i)$ in $\Gamma/p\Gamma$ are linearly independent over $\mathbb{F}_p$. So Proposition 3.55.7, part 1, gives $s \in F_1$ such that $(x, s)$ is a $p$-basis of $F_1$, and for each such $s$ the elements $x, s$ are algebraically independent and $F_1/k(x, s)$ is finite and separable. Put $s' = s + s_0^p$. Then $s' \equiv s$ modulo $F_1^p$, so $(x, s')$ is again a $p$-basis of $F_1$, with the same conclusions. The distances $\operatorname{dist}(s, K_0)$ and $\operatorname{dist}(s', K_0)$ are not both $\infty$. Otherwise there are $c_n, c'_n \in K_0$ with $\nu(s - c_n) \to \infty$ and $\nu(s' - c'_n) \to \infty$, so $\nu(s_0^p - (c'_n - c_n)) \to \infty$, and $\operatorname{dist}(s_0^p, K_0) = \infty$. But $K_0(s_0)$ has the value group $\Gamma$, so Lemma 9.24.14 gives $\operatorname{dist}(s_0^p, K_0) = p\operatorname{dist}(s_0, K_0) < \infty$. Choose $s^\star \in \{s, s'\}$ with $\operatorname{dist}(s^\star, K_0) < \infty$. Put $K^h = h(K_0)$. Then $s^\star$ is transcendental over $K^h$, $K^h(s^\star)/K^h$ is immediate (it lies in $L'$), and $\operatorname{dist}(s^\star, K^h) = \operatorname{dist}(s^\star, K_0) < \infty$ (Lemma 9.24.15). The field $F_1$ is a finite separable immediate extension of $k(x, s^\star)$, and $m \ge 2$ by part 1. Theorem 4.1.2 applies. Its part 1 gives $V \in F_1^h = L'$, transcendental over $K_0$, with $L' = h(k(x, V))$ and $\operatorname{dist}(V, K_0) < \infty$. Its part 3 gives M($F_1$). $\square$

The separable case of part 2 at the base $N_1$ is in the handbook twice: in the proof of Proposition 9.6.10, part 1, and in Lemma 9.18.10, part 1. The new point is the change $s \mapsto s + s_0^p$, which removes the separability hypothesis. Remark 4.6.8 says that the main line of Chapter 4 has no purely inseparable step. Proposition 9.24.26 shows that at the first level none is needed: a purely inseparable finite immediate extension of $N'$ is a finite separable immediate extension of another base $h(k(x, s^\star))$.

**Corollary 9.24.27 (descended extensions are henselian rational).** Let the data be data of Target T5 with $\lambda_1 < \infty$; $\lambda_2$ may be $\infty$. Let $L'$ be a finite extension of $N_1$ inside $\tilde\Omega$ such that $N_2L'$ is immediate over $N_2$. Then $L'/N_1$ is immediate, and, relative to Theorem 4.1.2, $N_2L' = h(k(x, V, t_2))$ for each $V$ as in Proposition 9.24.26, part 2, for $N' = N_1$. So $L = N_2L'$ is henselian rational with $x$ kept, with $(t'_1, t'_2) = (V, t_2)$. In particular:

1. Relative to Theorem 4.1.2: each immediate descended step $N_2(b^{1/p})$ with $b \in N_1 \setminus N_1^p$ (Definition 3.60.1, part 3, read in $\tilde\Omega$) is henselian rational with $x$ kept, and so is each immediate $N_2(b^{1/q})$ with $b \in N_1$ and $q$ a power of $p$.
2. Relative to Theorem 4.1.2: the hypothesis "$N_1(b^{1/p}) = h(k(y'))$" of Lemma 3.60.6, part 3, holds with $y' = (x, V)$. So the entry of Remark 3.60.18 for the cell $(< \infty, \infty)$, "a descended step is HR if the step below it is HR", can be read as "a descended step is HR". The same holds in the cell $(< \infty, < \infty)$.
3. With no outside input: Lemma 3.60.6, parts 1, 2 and 4, hold outside Setting H, for all data of Target T5 in $\tilde\Omega$.

Status: a result of this project. Parts 1 and 2 and the main claim are relative to Theorem 4.1.2 through Proposition 9.24.26. Part 3 uses no outside input. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $L'$ lies in $N_2L'$, which has the value group $\Gamma$ and the residue field $k$. So $L'/N_1$ is immediate. Let $V$ be as in Proposition 9.24.26, part 2. The field $h(k(x, V, t_2))$ is henselian and contains $h(k(x, V)) = L' \ni t_1$, so it contains $N_2$ and $L'$, hence $N_2L'$. Conversely $V \in L'$ and $t_2 \in N_2$ lie in $N_2L'$, which is henselian as a finite extension of $N_2$. This is the argument of the proof of Proposition 9.6.10, part 1.

(1) Take $L' = N_1(b^{1/q})$. If $N_2(b^{1/q})$ is immediate over $N_2$, the main claim applies.

(2) This is the main claim with $L' = N_1(b^{1/p})$, since $h(k(x, V)) = N_1(b^{1/p})$.

(3) We prove three facts. Let $F' \supseteq N_2$ be purely inseparable of degree $p$ inside $\tilde\Omega$, so $F' = N_2(\theta)$ with $\theta^p = a \in N_2 \setminus N_2^p$.

(i) $N_1 \cap N_2^p = N_1^p$. By Lemma 9.6.12, part 1, transported by $\varphi$, $(x, t_1)$ is a $p$-basis of $N_1$, and by Lemma 9.6.6, part 3, $(x, t_1, t_2)$ is a $p$-basis of $N_2$. Write $f \in N_1$ as $\sum_{e,j}c_{e,j}^px^et_1^j$ with $c_{e,j} \in N_1$. The monomials $x^et_1^j$ are part of the monomial basis of $N_2$ over $N_2^p$. If $f \in N_2^p$, the uniqueness of the coordinates gives $c_{e,j} = 0$ for $(e, j) \ne 0$, so $f = c_{0,0}^p \in N_1^p$.

(ii) Let $b \in N_1 \setminus N_1^p$. Then $b \notin N_2^p$ by (i). If $N_2(b^{1/p})/N_2$ is immediate, then $N_1(b^{1/p})$, which lies in $N_2(b^{1/p})$, has the value group $\Gamma$ and the residue field $k$, so it is immediate over $N_1$.

(iii) The degree $p$ criterion. Let $z$ be $m + 1$ elements of $N_2$, and let $V \in F'$. Then $F' = h(k(z, V))$ if and only if $V \notin N_2$ and $N_2 = h(k(z, V^p))$. Indeed, $V^p \in F'^p = N_2^p(a) \subseteq N_2$. Let $F' = h(k(z, V))$. Then $V \notin N_2$, since otherwise $F' \subseteq N_2$. Put $N'' = h(k(z, V^p)) \subseteq N_2$. By (HA), $N''(V) = h(k(z, V)) = F'$, so $[F' : N''] \le p$. Since $N'' \subseteq N_2$ and $[F' : N_2] = p$, we get $N'' = N_2$. Conversely, let $V \notin N_2$ and $N_2 = h(k(z, V^p))$. By (HA), $h(k(z, V)) = N_2(V)$. It has degree $p$ over $N_2$ and lies in $F'$, so it is $F'$.

These are parts 1, 2 and 4 of Lemma 3.60.6. The proofs use only the two $p$-bases, (HA) and $[F' : N_2] = p$ with $F'^p \subseteq N_2$, and none of these uses Setting H. $\square$

### Part C. The step of degree $p$

Let $F'$ be an immediate purely inseparable extension of $N_2$ of degree $p$ inside $\tilde\Omega$. Then $F' = N_2(\theta)$ with $\theta^p = a \in N_2 \setminus N_2^p$, and $F' = N_2(a'^{1/p})$ for each $a' \in F'^p \setminus N_2^p$. A pair $(s_1, s_2)$ of elements of $N_2$ with $N_2 = h(k(x, s_1, s_2))$ is a *pair of generators of $N_2$*. Then $(x, s_1, s_2)$ are data of Target T5 for $k(x, s_1, s_2)$, by Lemma 9.6.5, part 1. We say that $F'$ is *descended for $(s_1, s_2)$* if $F' = N_2(b^{1/p})$ with $b \in h(k(x, s_1))$, as in Definition 3.60.1, part 3, for these data.

**Proposition 9.24.28 (a coordinate in $N_2$ is the same as a descent).** Let the data be data of Target T5, and let $F'$ be as above. The following are equivalent.

- (a) $F' = h(k(x, V_1, V))$ for some $V_1 \in N_2$ and $V \in F'$.
- (b) There are $b, s_2 \in N_2$ with $N_2 = h(k(x, b, s_2))$ and $F' = N_2(b^{1/p})$. That is, $F'$ is descended for the pair of generators $(b, s_2)$ of $N_2$, with $b$ the first generator itself.

Also:

- (c) Relative to Theorem 4.1.2: let $(s_1, s_2)$ be a pair of generators of $N_2$ with $\operatorname{dist}(s_1, K_0) < \infty$, and let $F'$ be descended for $(s_1, s_2)$. Then (a) holds, with $V_1 = s_2$.
- (d) Let $\lambda_1 < \infty$ or $\lambda_2 < \infty$. Then in (b) one may take $\operatorname{dist}(b, K_0) < \infty$. So (b) is the special case $s_1 = b$ of (c).

So, when $\lambda_1 < \infty$ or $\lambda_2 < \infty$, and relative to Theorem 4.1.2, "$F'$ is descended for some pair of generators of $N_2$ whose first coordinate has finite distance to $K_0$" is equivalent to (a), and it gives that $F'$ is henselian rational with $x$ kept.

Status: a result of this project. Part (c) is relative to Theorem 4.1.2 through Corollary 9.24.27. The rest uses no outside input. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* From (a) to (b). By Corollary 9.24.27, part 3 (iii), with $z = (x, V_1)$: $V \notin N_2$ and $N_2 = h(k(x, V_1, V^p))$. Put $b = V^p \in N_2$ and $s_2 = V_1$. Then $F' = N_2(V) = N_2(b^{1/p})$.

From (b) to (a). By (HA), $F' = h(k(x, b, s_2))(b^{1/p}) = h(k(x, b^{1/p}, s_2))$, since $b = (b^{1/p})^p$. Take $V = b^{1/p}$ and $V_1 = s_2$.

(c) The data $(x, s_1, s_2)$ are data of Target T5 (Lemma 9.6.5, part 1, with $L = N_2$), with first level $h(k(x, s_1))$ and second level $N_2$. Put $L' = h(k(x, s_1))(b^{1/p})$. Then $N_2L' = F'$ is immediate over $N_2$, and Corollary 9.24.27 for the data $(x, s_1, s_2)$ gives $F' = h(k(x, V, s_2))$ with $V \in L' \subseteq F'$.

(d) Let $b, s_2$ be as in (b). If $\operatorname{dist}(b, K_0) = \infty$, put $b' = b + s_2^p$. Then $b'^{1/p} = b^{1/p} + s_2$, so $N_2(b'^{1/p}) = F'$, and $k(x, b', s_2) = k(x, b, s_2)$. If also $\operatorname{dist}(b', K_0) = \infty$, then $\operatorname{dist}(s_2^p, K_0) = \infty$, as in the proof of Proposition 9.24.26. Since $K_0(s_2)$ has the value group $\Gamma$, Lemma 9.24.14 gives $\operatorname{dist}(s_2, K_0) = \infty$. Then $b$ and $s_2$ lie in the closure of $K_0$, so $N_2 = h(k(x, b, s_2))$ is algebraic over a subfield of $\operatorname{cl}(\emptyset)$, and $N_2 \subseteq \operatorname{cl}(\emptyset)$. In particular $t_1, t_2 \in \operatorname{cl}(\emptyset)$. If $\lambda_1 < \infty$, this contradicts Proposition 9.8.6 for $y = t_1$. If $\lambda_2 < \infty$, then $\operatorname{dist}(t_2, K_0) \le \lambda_2 < \infty$, and it contradicts Proposition 9.8.6 for $y = t_2$. $\square$

Descent for a pair $(b, s_2)$ whose first generator is $b$ itself is a weak notion: by (b) it holds as soon as $F'$ has a coordinate in $N_2$. The content of the proposition is in (c) and (d).

**Remark 9.24.29 (the known examples).** Each purely inseparable step of the handbook that is known to be henselian rational has the form (a) of Proposition 9.24.28. So it is descended for a suitable pair of generators.

- Example 3.60.15: $F' = h(k(x, \theta, \varepsilon))$ with $\varepsilon \in N_2$. Remark 3.60.18 calls this step not dense, not descended, and HR. It is not descended for $(t_1, t_2)$, but it is descended for the generators $(a, \varepsilon)$ of $N_2$, as Example 3.60.15, part 9, states. This example has $\lambda_2 = \infty$, so it is not a datum of T5-R. It illustrates Proposition 9.24.28, but it is not an instance of (PURE).
- Proposition 3.60.24, case (i): $F' = h(k(x, t_1, \theta_1))$, with $t_1 \in N_2$.
- Proposition 3.60.27: $F' = h(k(x, \theta, t_2))$.
- Example 3.60.38 and Proposition 3.60.41, part 4: $F' = h(k(x, \theta_3, t_2))$ if and only if $B \in h(k(x, t_2, a_3))$. This is the criterion of Corollary 9.24.27, part 3 (iii), for (a) with $V_1 = t_2$. Question 3.60.42, first half, asks whether it holds. Theorem 9.32.12 shows that it does not hold. Theorem 9.32.13 shows that $F'$ still has the form (a), with $V_1 = t_2$ and the coordinate $\theta_3 + x_1x_2^{-1}B$. So Proposition 3.60.41 is a step of the form (a).

Proposition 3.60.28 shows that in case (ii) no candidate $V = \theta - B_0t_2 - D$ with $B_0, D \in N_1$ gives $F' = h(k(x, t_1, V))$. So it excludes (a) with $V_1 = t_1$ and $V$ of this kind. It does not exclude (a) with another $V_1 \in N_2$.

This statement is not in Lean.

### Part C. Reductions of the purely inseparable statement

**Proposition 9.24.30 (the Frobenius form).** Let the data be data of T5-R, and let $q$ be a power of $p$. The map $\varphi(y) = y^q$ is an isomorphism of fields from $\tilde\Omega$ onto $\tilde\Omega$ that multiplies values by $q$. It maps $N_2$ onto $N_2^q$, and $h(A)$ onto $h(A^q)$ for each subfield $A$. For a finite purely inseparable $L \supseteq N_2$ with $L^q \subseteq N_2$, put $M' = L^q$. Then $N_2^q \subseteq M' \subseteq N_2$; $L/N_2$ is immediate if and only if $\nu(M'^\times) = q\Gamma$; and $L = h(k(x, t'_1, t'_2))$ if and only if $M' = h(k(x^q, t'^q_1, t'^q_2))$. So (PURE) for $F$ is equivalent to:

- (PURE$^q$) for each power $q$ of $p$ and each field $M'$ with $N_2^q \subseteq M' \subseteq N_2$ and $\nu(M'^\times) = q\Gamma$, there are $z_1, z_2 \in M'$ with $M' = h(k(x^q, z_1, z_2))$.

Status: elementary, a reformulation. It shows that (PURE) is a statement about subfields of $N_2$ between $N_2^q$ and $N_2$ whose values all lie in $q\Gamma$.

This statement is not in Lean.

*Proof.* The map $\varphi$ is a ring homomorphism in characteristic $p$. It is injective, and it is onto because $\tilde\Omega$ is perfect. We have $\nu(y^q) = q\nu(y)$. It maps $k$ onto $k$, a henselian subfield onto a henselian subfield, $h(A)$ onto $h(A^q)$, and $N_2 = h(F)$ onto $h(F^q) = N_2^q$. A field $L$ with $N_2 \subseteq L \subseteq N_2^{1/q}$ corresponds to $M' = L^q$ with $N_2^q \subseteq M' \subseteq N_2$. The residue field of $L$ is $k$ in any case, since $k$ is algebraically closed and $L/N_2$ is purely inseparable. So $L/N_2$ is immediate if and only if $\nu(L^\times) = \Gamma$, that is $\nu(M'^\times) = q\Gamma = \nu((N_2^q)^\times)$. The rest is the transport of the equality $L = h(k(x, t'_1, t'_2))$ by $\varphi$. Each finite purely inseparable $L$ has $L^q \subseteq N_2$ for some $q$. $\square$

**Proposition 9.24.31 (the separable case over another base).** Let the data be data of Target T5, and let $L \supseteq N_2$ be finite and immediate inside $\tilde\Omega$, separable or not. Then there are $s_1, s_2 \in L$ such that $(x, s_1, s_2)$ are data of Target T5 for $k(x, s_1, s_2)$, $N'_2 = h(k(x, s_1, s_2)) \subseteq L$, and $L/N'_2$ is finite, separable and immediate. So:

1. If, for all data $(x, s_1, s_2)$ of Target T5 ($\lambda_2 = \infty$ allowed), each finite separable immediate extension of $h(k(x, s_1, s_2))$ is henselian rational with $x$ kept, then (HR-R) holds, and in particular (PURE) holds.
2. If $\tau(F) = 2$, the new data $(x, s_1, s_2)$ are data of T5-R with $\tau = 2$ and both distances finite (Lemma 9.24.16). So the separable form of (HR-R) for data of T5-R with $\tau = 2$ gives (HR-R), and (PURE), for data of T5-R with $\tau = 2$.

Status: a result of this project, elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Write $L = N_2(w_1, \dots, w_r)$ and $F_2 = F(w_1, \dots, w_r)$. By (HA), $L = h(F_2)$. The field $F_2$ is a finitely generated extension of $k$ of transcendence degree $m + 2$, with the value group $\Gamma$ and the residue field $k$. By Lemma 3.55.4 and (C1), $x$ is $p$-independent in $F_2$. By Lemma 3.55.5, parts 1 and 3, $[F_2 : F_2^p] = p^{m+2}$, and there are $s_1, s_2 \in F_2$ such that $(x, s_1, s_2)$ is a $p$-basis. By Lemma 3.55.5, part 2, $x, s_1, s_2$ are algebraically independent, and $F_2/k(x, s_1, s_2)$ is finite and separable. Then $L = h(F_2)$ is generated over $h(k(x, s_1, s_2))$ by the elements of $F_2$, which are separable over $k(x, s_1, s_2)$. So $L$ is finite and separable over $N'_2$, and it is immediate, because all fields here contain $K_0$ and lie in $L$. For the same reason $K_0(s_1)/K_0$ and $k(x, s_1, s_2)/K_0(s_1)$ are immediate, so $(x, s_1, s_2)$ are data of Target T5.

(1) Apply the hypothesis to $L$ over $N'_2$.

(2) $F \subseteq N_2 \subseteq L$, and $L$ is algebraic over $k(x, s_1, s_2)$. So Lemma 9.24.16 applies. $\square$

What it costs. The new base $N'_2$ is not $N_2$, the new first level $h(k(x, s_1))$ has no relation to $N_1$, and the separable form of (HR-R) over $N'_2$ is as open as over $N_2$ (Questions 9.6.11 and 9.6.18). So the purely inseparable part of Lemma 9.6.6 is not a separate obstruction once the base may change, but this reduces (PURE) to the open separable part and does not prove it.

**Proposition 9.24.32 (steps of degree $p$).** Assume that for all data $(x, s_1, s_2)$ of Target T5 (respectively, of T5-R with $\tau = 2$), each immediate purely inseparable extension of degree $p$ of $h(k(x, s_1, s_2))$ inside $\tilde\Omega$ is $h(k(x, s'_1, s'_2))$ for some $s'_1, s'_2$ in it. Then (PURE) holds for all data of T5-R (respectively, for those with $\tau(F) = 2$).

Status: a result of this project, elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $L \supseteq N_2$ be finite, immediate and purely inseparable. Lemma 9.6.6, part 2, with $L_s = N_2$, gives a tower $N_2 = L^{(0)} \subset \dots \subset L^{(n)} = L$ of immediate purely inseparable steps of degree $p$. We show by induction that $L^{(i)} = h(k(x, s_1, s_2))$ for data $(x, s_1, s_2)$ of Target T5. For $i = 0$ take $(t_1, t_2)$. If it holds for $i$, the hypothesis applied to $L^{(i+1)}/L^{(i)}$ gives generators of $L^{(i+1)}$. They are data of Target T5 by Lemma 9.6.5, part 1, whose proof uses only that $L^{(i+1)}$ is finite and immediate over $N_2$. If $\tau(F) = 2$, Lemma 9.24.16 keeps the new data in T5-R with $\tau = 2$ at each step. $\square$

**Proposition 9.24.33 (the purely inseparable statement and Section 3.60).**

1. Let $F'$ be as in Question 3.60.42: Setting H, condition (T), $a$ in strict case (ii), $F' \subseteq H$ immediate and not descended. Then $(x, t_1, t_2)$ are data of T5-R, since condition (T) gives $\lambda_2 < \infty$ and Setting H gives the rest. With $\tilde\Omega$ replaced by the algebraic closure of $F$ in the completion of $H$, $F'$ is an immediate purely inseparable extension of $N_2$ of degree $p$. So (PURE) gives "$F'$ is HR with $x$ kept", which is the second half of Question 3.60.42. It does not decide the first half, whether $B \in h(k(x, t_2, a_3))$, which by Proposition 3.60.41, part 4, and Proposition 9.24.28 asks for a specific coordinate. In the data of Proposition 3.60.41 both halves are decided in Section 9.32 (Theorems 9.32.12 and 9.32.13), and the general part of Question 3.60.42 stays open.
2. (PURE) says nothing on Question 3.60.43 (the exchange) or Question 3.60.44 (the $p$-degree). Question 3.60.46 is about the cell $\lambda_1 < \infty = \lambda_2$, where (PURE) is not asked. For $\tau(F) = 1$ the change of data in Propositions 9.24.31 and 9.24.32 can lead to data with $\lambda_2 = \infty$, so Question 3.60.46 is relevant to the $\tau = 1$ part of those reductions. Corollary 9.51.3 answers Question 3.60.46, and Theorem 9.51.5 uses it to show that (PURE) is not needed for $\tau = 1$.

Status: readings of the definitions.

This statement is not in Lean.

*Proof.* Both parts are readings of Setting H, condition (T), Definition 3.60.1 and the questions cited. $\square$

### Part D. What the henselian rational statement needs

**Proposition 9.24.34 (the status of the henselian rational statement).** Let the data be data of T5-R.

1. (Proved cases.) The conclusion of (HR-R) holds for these $L$:
   - (a) $L = N_2$, with $(t_1, t_2)$;
   - (b) relative to Theorem 4.1.2: $L = N_2L'$ with $L'$ a finite extension of $N_1$, $\lambda_1 < \infty$, and $N_2L'/N_2$ immediate, separable or not (Corollary 9.24.27); in particular each immediate descended step and each immediate $N_2(b^{1/q})$ with $b \in N_1$;
   - (c) $L$ contained in the completion of $K_0(t)$ for one $t \in \hat L$ immediate over $K_0$ (Theorem 3.57.5, parts 2 and 3); this forces $\tau(F) \le 1$;
   - (d) the two kinds of Artin-Schreier steps of Proposition 9.6.10, the first kind relative to Theorem 4.1.2;
   - (e) the purely inseparable steps of the form (a) of Proposition 9.24.28, for example those of Propositions 3.60.24 and 3.60.27 and Example 3.60.38 in Setting H when they are data of T5-R;
   - (f) each $L$ reached from $N_2$ by a finite tower each of whose steps is of one of the kinds (b) to (e) for the data produced at the step before, provided the produced data have finite distances; by Lemma 9.24.16 this holds when $\tau(F) = 2$.
2. (Reductions.) (HR-R) for all $L$ follows from the separable form over all data of Target T5 (Proposition 9.24.31). (PURE) follows from the case of degree $p$ (Proposition 9.24.32), and it has the Frobenius form of Proposition 9.24.30. The separable part has the tame reduction and the chain of Proposition 9.6.7.
3. (The case $\tau = 2$.) Let $\tau(F) = 2$. If (TERM) and (SEP) hold for all data of T5-R with $\tau = 2$, then (HR-R) holds for $F$. (PURE) is not needed for this.

Status: a result of this project. Parts 1(b) and 1(d) are relative to Theorem 4.1.2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1)(a) is clear. (1)(b) is Corollary 9.24.27. (1)(c): write $L = h(F_2)$ with $F_2$ finitely generated, as in the proof of Proposition 9.24.31. If $F_2$ lies in the completion of $K_0(t)$, Theorem 3.57.5, part 2 or 3, with $s = 2$, gives $F_2^h = h(k(x, z, s_2))$ with $z, s_2 \in F_2$, and $F_2^h = L$ by (HA). Then $F \subseteq \operatorname{cl}(t)$, so $\tau(F) \le 1$. (1)(d) is Proposition 9.6.10. (1)(e) is Proposition 9.24.28, from (a) to (b), with (HA). (1)(f): at each step Lemma 9.6.5, part 1, makes the produced generators data of Target T5, and the kinds (b) and (d) need finite distances for the new data, which Lemma 9.24.16 gives when $\tau(F) = 2$.

(2) Propositions 9.24.30 to 9.24.32 and Proposition 9.6.7.

(3) Let $L \supseteq N_2$ be finite and immediate. By Proposition 9.24.31 there are data $(x, s_1, s_2)$ of T5-R with $\tau = 2$ and both distances finite, such that $L$ is finite, separable and immediate over $N'_2 = h(k(x, s_1, s_2))$. The element $s_2$ is not dense over $k(x, s_1)$, so its type over $h(k(x, s_1))$ is transcendental or algebraic (Proposition 9.24.18, part 1, for these data). If it is transcendental, (SEP) for $(x, s_1, s_2)$ gives $L = h(k(x, t'_1, t'_2))$. If it is algebraic, (TERM) for $(x, s_1, s_2)$ and Proposition 9.24.23 give data $(x, s'_1, s'_2)$ of T5-R in cell 2 with $h(k(x, s'_1, s'_2)) = N'_2$, and with $\tau = 2$ by Lemma 9.24.16. Then $L$ is finite, separable and immediate over $N'_2$, and (SEP) for $(x, s'_1, s'_2)$ gives $L = h(k(x, t'_1, t'_2))$. $\square$

Example 3.60.15 and Proposition 3.60.17 give henselian rational purely inseparable steps too, but they have $\lambda_2 = \infty$. So they are outside the scope of (HR-R), and part 1 does not list them. Theorem 9.51.2 shows that for data of T5-R with condition (C) every finite immediate extension $L$ of $N_2$ is of the kind 1(c). Theorem 9.51.5 is the analogue of part 3 for $\tau = 1$.

**Remark 9.24.35 ($\tau = 1$, and what remains).** For $\tau(F) = 1$ the change of base of Proposition 9.24.31 and the passage of Proposition 9.24.23 can lead to data with an infinite distance, which are not data of T5-R. So for $\tau = 1$ one needs the separable form of (HR-R) also for data of Target T5 with $\lambda_2 = \infty$ (the cell of Question 3.60.46) or $\lambda_1 = \infty$. Theorem 9.51.2 gives this separable form, and more, in both cells. By Theorem 9.51.5, (TERM) and (SEP) on all data of T5-R give (HR-R) for $\tau = 1$ too, so (PURE) is not needed for any $\tau$. What remains open: (SEP), whose earlier routes (Question 9.6.11, the tame descent of Remark 9.6.8, and the obstructions of Question 9.6.18) are recorded in Remark 9.76.1, and whose present reduction is Corollary 9.76.6; (TERM) on cell 4, which for $\tau = 2$ is the statement (ii) of Proposition 9.24.23; and (PURE) beyond the steps of the form (a) of Proposition 9.24.28, with the general part of Question 3.60.42 as its first open case. The first case of Question 3.60.42 is decided by Theorems 9.32.12 and 9.32.13. The Lean statement `Singularity.T5Assembly.HenselianSkeleton` does not contain (SEP). It is the implication from the grading, (TERM) and (PURE) to (HR-R). Its premise (TERM) is false, so it holds with no content (Remark 9.79.7, part 4). Its open form in Lean is `Singularity.T5HenselDescent.RestrictedHenselianSkeleton`, which has (TERM) on cell 4 for $\tau = 2$ and (TERM) on the fields of the class (O) for $\tau = 1$ in place of (TERM). The Lean data do not record $\tau$, so the Lean statements also quantify over $\tau = 1$, where the reduction of Proposition 9.24.34, part 3, leaves the Lean data.

This statement is not in Lean.

Section 9.48 returns to (TERM) and (PURE). An algebraically maximal first level $h(k(x, s_1))$ makes every second coordinate good, so it gives a henselian good pair (Proposition 9.48.8), and (TERM) reduces to Question 9.48.12. A descended step needs a first level that is not p.i.-maximal (Proposition 9.48.2), a step that is not dense comes with a separable immediate step of $N_2$ (Proposition 9.48.4), and a dense step needs $\hat N_2/N_2$ to be inseparable (Proposition 9.48.6). Remark 9.48.13 records that (PURE) is used only for $\tau = 1$, and Remark 9.48.14 separates (SEP) of Definition 9.24.17 from (SEP) of Section 9.33.

**Question 9.24.36 (the best representative at the second level).** In Definition 9.6.16 with $\mu' = 0$, is the supremum of $\operatorname{dist}(f(t_2), N_1^{1/q})$ over the polynomial representatives $f$ of the step attained? Is it at most $0$?

Status: open. At the first level both parts follow from Lemma 4.2.30, part 2, which rests on Theorem 4.2.5, the algebraic maximality of the base. The field $N_1$ need not be algebraically maximal (Remark 9.6.8). So this question is a form of the obstruction (O0) of Question 9.6.18.

This statement is not in Lean.

Why this question. Proposition 9.24.9, part 4, makes the loss as small as we like by a choice of the center. One might hope to use this to get the exact bound that Case 2 of Theorem 4.4.4 needs at the second level, the obstruction (O3) of Question 9.6.18. But the representative $f^0$ depends on the center, so the limit gives a family $f^0_b$ with distances at least $-(q - 1)\kappa_b$, and not one representative with the exact bound. Question 9.24.36 is what is left.

What is open. Target T5-HR with $\lambda_2 < \infty$ is not proved. Its separable core on cell 2, (SEP), is open. Theorem 9.76.3 reduces it to (DEG-p) over a first coordinate with (S1), and Corollary 9.76.4 does this when $N_1$ is separable-algebraically maximal. The route through the dominant index at the second level (Question 9.6.11) and the obstructions (O0) to (O4) of Question 9.6.18 does not work as stated: Question 9.6.11 has a negative answer (Corollary 9.28.25), (O0) is resolved by Corollary 9.26.20, (O1) has a negative answer (Theorem 9.47.7), and the conclusion that (O2) to (O4) aim at is false (Corollary 9.47.9). For one step, (SEP) now needs the form (b) of Theorem 9.28.27 (the Lean statement `Singularity.T5FrobeniusReduction.GeneratorStepSecondLevel`), for which Question 9.47.11 is one route, and it needs the tame descent. The grading of Part A removes the size of the loss as an obstruction, but it does not restore class separation. The termination (TERM) is a statement on cell 4. Section 9.79 found a field of cell 4 with $\tau = 1$ on which (TERM) fails (Corollary 9.79.5), and (TERM) on cell 4 with $\tau = 2$ is open. The bridge from (TERM) to M is Question 3.59.15 only when $\tau = 1$. When $\tau = 2$ no bridge is needed (Theorem 9.60.4 and Corollary 9.60.7). Whether the grading at the second level implies FIN is open. (PURE) is open beyond the steps of the form (a) of Proposition 9.24.28, and the general part of Question 3.60.42 is its first open case. The first case of Question 3.60.42 is decided by Theorems 9.32.12 and 9.32.13. For $\tau = 1$ the reductions need the cells with an infinite distance (Question 3.60.46). Corollary 9.51.3 and Theorem 9.51.2 treat these cells, and Theorem 9.51.5 shows that (TERM) and (SEP) suffice for $\tau = 1$ too.

### Exercises

1. Show that $\binom{p-1}{j} \equiv (-1)^j$ modulo $p$ for $0 \le j < p$. *Hint:* $\binom{p-1}{j} = \prod_{i=1}^j(p - i)/i$.
2. In Proposition 9.24.7, take $p = 3$. Write $w_r = (t_1 - a_r)^2$ in the basis $1, t_1, t_1^2$ over $M$, and check that each of the three components has the value $2\nu(t_1)$.
3. Let $\lambda_1 < \infty$. Show directly from (T) that $\operatorname{dist}(t_1, N_1^p(x)) \le \lambda_1$. *Hint:* apply $D^{[1]}$ to $t_1 - c$.
4. In the proof of Proposition 9.24.26, show that $(x, s + s_0^p)$ is a $p$-basis of $F_1$ when $(x, s)$ is one. *Hint:* $F_1^p(x, s + s_0^p) = F_1^p(x, s)$.
5. Let $y \in \tilde\Omega$ with $K_0(y)$ of value group $\Gamma$. Show that $\operatorname{dist}(y^q, K_0) = q\operatorname{dist}(y, K_0)$ for each power $q$ of $p$. *Hint:* iterate Lemma 9.24.14.
6. In Proposition 9.24.19, case (b), show that $u - v$ is transcendental over $k(x, v)$ when $x, u, v$ are algebraically independent.

### What this section does not prove

- It does not prove (SEP), (TERM), (PURE) or (HR-R). Target T5-HR is open. (TERM) is false on the data with $\tau = 1$ (Corollary 9.79.5).
- It does not decide whether the grading at the second level, that is $[\hat F : \hat F^p] = p^{m+2}$, implies FIN at $U$ or at $E$.
- It does not decide whether FIN implies (TERM) on (O2) (Remark 9.24.25). The converse holds with an empty hypothesis (Corollary 9.60.7).
- It does not give a field of cell 4, of (O2) or of (O1-K).
- It does not answer Question 3.59.15, Question 3.60.42 or Question 9.24.36. Section 9.32 later decides the first case of Question 3.60.42.
- It does not put into the text the parts of the research notes that rest on results not yet in the handbook: the embedding of $N_2$ into a Hahn field from a henselian good pair, and its use in Section 3.60.

### The next step

The first target is (SEP). Theorem 9.76.3 reduces it to (DEG-p) over a first coordinate with (S1), and Corollary 9.76.4 does this when $N_1$ is separable-algebraically maximal. Where no such first coordinate is known, the route is the form (b) of Theorem 9.28.27 for one step (the Lean statement `Singularity.T5FrobeniusReduction.GeneratorStepSecondLevel`, or Question 9.47.11) and the tame descent. The earlier route through Questions 9.6.11 and 9.6.18 does not work as stated (Corollary 9.28.25, Theorem 9.47.7 and Corollary 9.47.9). By Proposition 9.24.34, part 3, it is the core of Target T5-HR when $\tau = 2$: with Proposition 9.24.31 and Proposition 9.24.23, each case with $\tau = 2$ reduces to (SEP) on data of cell 2. Theorem 9.24.5 and Proposition 9.24.9 give the quantitative grading with an explicit constant that these questions ask for, and the data of cell 2 are concrete: Section 3.60 gives worked examples to test against.

Second, as a short side question with a fixed time limit: does the grading at the second level imply FIN? It holds on (O2) (Proposition 9.24.13), so a positive answer would give FIN on (O2), which is statement (a) of Corollary 9.19.6. Proposition 9.24.11 suggests that FIN is stronger, so the chance of a full proof is low.

Third, Question 3.59.15. It is the bridge from (TERM) to M (Corollary 9.24.22) when $\tau = 1$, but it pays off only together with (TERM). When $\tau = 2$ it is not needed (Section 9.60). When $\tau = 1$, (TERM) with the exchange property (EX-O) on the fields of (O) makes the part of (O) with $\tau = 1$ empty, and under (TERM) the two are equivalent (Corollary 9.66.14). (TERM) on all data of T5-R with $\tau = 1$ also empties kinds (K3) and, with (SEP), (K4a) of $(\mathrm O)_G$ (Section 9.74).

Section 9.71 limits what (TERM) gives for $\tau = 1$ through an exchange property. (TERM) on the fields of (O) with $\tau = 1$ together with the exchange property (EX-O) shows that (O) has no field with $\tau = 1$ (Corollary 9.66.14). Under (TERM), (EX-O) is equivalent to this statement (Proposition 9.71.2, part 4). Exchange for all data of T5-R with $\tau = 1$ is false (Theorem 9.71.8).

Last, (TERM) on cell 4. Section 9.79 found a field of cell 4, the field $F_{ex}$ of Section 9.71 with $\tau = 1$, and (TERM) fails on it (Corollary 9.79.5). (TERM) on cell 4 with $\tau = 2$ stays open, and by Proposition 9.24.24, part 5, the exclusion methods for (O2) cannot see the difference.

### Status

- Lemmas 9.24.3, 9.24.14 and 9.24.15, Corollary 9.24.4 and Proposition 9.24.30 are elementary.
- Theorem 9.24.5 is Proposition 9.6.13 for $q = p$, transported by the Frobenius, and Proposition 9.24.9 is Proposition 9.6.13 in general. Proposition 9.24.7 and Corollary 9.24.8 are results of this project. Proposition 9.6.13 and Lemma 3.57.3 have had no outside reading.
- Proposition 9.24.11, part 3, second statement, and Proposition 9.24.13, part 4, need no outside input at $\delta = 1$ (Corollaries 9.103.11 and 9.101.7, part 1). At $\delta = 2$ they are open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that their old proofs used.
- Corollary 9.24.22, part 4, Proposition 9.24.24, parts 1, 2, 4 and the facts on $F_N$ and $F^{(j)}$ in part 5, Proposition 9.24.26, parts 2 and 3, Corollary 9.24.27, Proposition 9.24.28 (c), and Proposition 9.24.34, parts 1(b) and 1(d), are relative to Theorem 4.1.2. The chain of Proposition 9.19.11 in Proposition 9.24.24 no longer needs [Ax70].
- All other results are results of this project, with full proofs here. Their proofs have not had an outside reading.
- Remark 9.24.25 is a statement about what we checked, not a theorem. Question 9.24.36 is open.
- Lemma 9.24.15 and Propositions 9.24.18 and 9.24.19 are in Lean, in `Singularity.T5Termination` (tamnd/singularity-lean#914). The Lean statement of the grading (Remark 9.24.2) is not proved in Lean. The other statements are not in Lean.
- No outside expert has read this section.

### Notes and references

Part A comes from a research note of this project on box H6 of the Lean plan, and Parts B to D from a research note on box H8 and box A4. A referee report of the project checked both notes and listed the results that are ready for the handbook, with repairs. This section contains those results, with the repairs applied. The results of the notes that rest on a result not yet in the handbook are not here: the embedding of $N_2$ into the Hahn field $k((u^\Gamma))$ from a henselian good pair, its use for the steps of Section 3.60, a family of tests built on Sections 9.20 and 9.21, and the conjectures and heuristics of the notes.

The grading of Theorem 9.24.5 is the kind of control of values that the proof of Chapter 4 gets from Lemma 4.3.5 for free. At the second level the class separation fails in the direction of $t_1$ (Example 9.6.14), and Proposition 9.24.7 shows that two components in different directions $t_1^j$ can cancel to any order below the loss. So no form of the grading alone restores class separation, and the obstruction (O2) of Question 9.6.18 is not about the size of the loss.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used the Theorem on p. 417 through Proposition 9.19.11, in Proposition 9.24.24. That proposition now has a proof without it.
- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: through Lemma 9.8.2, part 1, the completion of an algebraically closed field is algebraically closed, in Lemma 9.24.16, Proposition 9.24.20 and Proposition 9.24.28.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used. Earlier versions used Lemma 2.4, through Corollaries 9.15.18 and 9.16.4, in Propositions 9.24.11 and 9.24.13. These statements now hold at $\delta = 1$ through Section 9.103, and they are open at $\delta = 2$. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: on a finite dimensional vector space over a complete field of rank one all norms are equivalent, so the space is complete, in Corollary 9.24.8.
