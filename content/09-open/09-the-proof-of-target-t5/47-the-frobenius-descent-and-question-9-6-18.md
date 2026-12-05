---
title: "The Frobenius descent and Question 9.6.18"
nodes: []
sources: [EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Frobenius descent and Question 9.6.18

Section 9.6 follows the proof of Theorem 4.4.4 at the second level. The proof of Theorem 4.4.4 moves the base by the Frobenius map, and at the second level the natural base is $N_1^{1/q}$ (Lemma 9.6.12). Definition 9.6.16 gives the Frobenius reduction over this base, and Corollary 9.6.17 computes the distance of the reduced generator $T$ under two hypotheses (H1) and (H2). Question 9.6.18 lists what stays between this computation and a proof of T5-HR for one step: the obstructions (O0) to (O4). The Lean module `Singularity.T5FrobeniusReduction` (tamnd/singularity-lean#967) proves the swap of Lemma 4.5.10 over $N_1^{1/q}$, and its documentation calls the missing part *the descent from $N_1^{1/q}$ to $N_1$*.

This section decides the parts of Question 9.6.18 that can be decided, and it reduces the rest to one exact question. The obstruction (O0) is resolved by Corollary 9.26.20. We show that (O1) has a negative answer: in the data of Theorem 9.28.23 the hypothesis (H1) holds, while (H2) and the weaker condition of (O1) fail (Theorem 9.47.7). The failure comes from the defect of the base. A first level defect class inside $[g]_{N_2}$ bounds the distance of $T$ from above (Proposition 9.47.8). In the same data the conclusion that (O2) to (O4) aim at is false (Corollary 9.47.9): the Frobenius reduction over $N_1^{1/q}$ succeeds, but no representative over $N_1$ in the coordinate $t_2$ is constant or has $M = \{1\}$.

What remains is a different form of the descent. After the Frobenius map, the Lean reduction gives a generator of the conjugate step with the partner $t_1$ (Theorem 9.47.4). The descent that gives T5-HR in the form (b) of Theorem 9.28.27 needs a generator with the partner $s = t_2^q$ (Theorem 9.47.5). So the descent is a partner exchange $t_1 \to s$ in one field. We state it as Question 9.47.11. It holds in every worked example (Example 9.47.10), and the simplest invariant, the $p$-basis, gives no obstruction to it (Lemma 9.47.12).

The section has five parts. Part A gives the Frobenius subfields and two field lemmas. Part B reads the Lean reduction after the Frobenius map. Part C proves that the descent in the transport form is a partner exchange. Part D answers (O1) and shows that the conclusion of (O2) to (O4) is false. Part E works out the examples and states the question that remains. The section refers to earlier sections only by number.

### Setting

We use the Setting of Section 9.6. The field $k$ is algebraically closed of characteristic $p$. The data of Target T5 (Definition 9.1.1) are $x = (x_1, \dots, x_m)$, $K_0 = k(x)$ with the value group $\Gamma$, the elements $t_1$ and $t_2$, the fields $E = K_0(t_1)$ and $F = E(t_2) = k(x, t_1, t_2)$, the distances $\lambda_1$ and $\lambda_2$, and $N_1 = h(E)$ and $N_2 = h(F)$. The field $\tilde\Omega$ is an algebraic closure of $\hat F$ with the unique extension of $\nu$. We take all henselizations inside $\tilde\Omega$, and $h(A)$ is the henselization of a subfield $A$. For a subfield $B$ and $u \in \tilde\Omega$, $\operatorname{dist}(u, B) = \sup\nu(u - B)$. For a power $q$ of $p$, $B^{1/q}$ is the set of the $u \in \tilde\Omega$ with $u^q \in B$, and $B^q$ is the set of the $u^q$ with $u \in B$. We write $\wp(u) = u^p - u$, and $[a]_B = a + \wp(B)$ for the class of $a \in B$. A *defect step* over a henselian field $B$ is an extension $B(\theta)/B$ of degree $p$, immediate, with $\wp(\theta) \in B$.

The Frobenius map. Fix $e \ge 1$ and $q = p^e$. As in Section 9.6, $\varphi(u) = u^q$. It is an automorphism of $\tilde\Omega$, because $\tilde\Omega$ is algebraically closed, and $\nu(\varphi(u)) = q\nu(u)$. So $\varphi$ maps the valuation ring of $\tilde\Omega$ onto itself. By Lemma 3.52.1, part 3, and as in the proof of Lemma 9.6.12, part 1, $\varphi$ maps the henselization of a subfield $A$ onto the henselization of $\varphi(A)$. For a polynomial $P$ over $\tilde\Omega$ we write $P^\varphi$ for the polynomial that we get when we apply $\varphi$ to each coefficient. Then $P^\varphi(u^q) = \varphi(P(u))$, and $(P^\varphi)^{[i]} = (P^{[i]})^\varphi$ for the Hasse derivatives.

The Frobenius fields. For a defect step $\wp(\theta) = g$ over $N_2$ we put
$$s = t_2^q, \qquad N_2' = h(k(x, t_1, s)), \qquad L = N_2(\theta), \qquad M^* = N_2'(\theta^q). \tag{47.1}$$
The letter $s$ in this section always means $t_2^q$. It is not the series $s$ of Proposition 4.4.5 and Theorem 9.28.23, and it is not the supremum $s$ of Lemma 9.28.1. For the supremum of a class $[g]_{N_2}$ we write $\varepsilon_g$. As in the proof of Lemma 9.26.19,
$$\theta^{p^i} = \theta + \sum_{j < i}g^{p^j} \quad (i \ge 0), \qquad \text{so} \quad \theta^q - \theta = \sum_{i < e}g^{p^i} \in N_2 \quad \text{and} \quad g^q = g + \wp\Big(\sum_{i < e}g^{p^i}\Big). \tag{47.2}$$
The last identity holds because $\sum_{i < e}\wp(g^{p^i}) = g^q - g$.

Representatives and generators. The set $R$ of representatives, the values $\beta_i(f) = \nu(f^{[i]}(t_2))$, the dominant set $M(f)$ and the two kinds of steps are as in Definition 9.26.17 and the Setting of Section 9.26. A step is of the *first kind* if $[g]_{N_2}$ contains an element of $N_1$, and of the *second kind* if it contains $f_1(t_2)$ with $f_1 \in N_1[S]$ nonconstant and $M(f_1) = \{1\}$. A *t-element* is as in Definition 9.26.2. The set $\mathrm{Gen}(N_2)$ and its partners are as in Definition 9.28.26. We apply these definitions also to other data of Target T5, in particular to the data $(x, t_1, s)$ of Lemma 9.47.1, part 5. For these data the field $N_2$ is $N_2'$.

Linear dominance. Let $B$ be a subfield of $\tilde\Omega$, let $P \in B[S]$, let $W \in \tilde\Omega$ and let $\gamma$ be a real number. We say that $P$ is *linearly dominant at $W$ with the value $\gamma$* if $P^{[1]}(W) \ne 0$ and
$$\nu(P^{[1]}(W)) + \gamma < \nu(P^{[i]}(W)) + i\gamma \quad \text{for } 2 \le i \le \deg P.$$
This is the Lean predicate `Singularity.IsLinearlyDominant` in additive notation. If $W$ has the finite distance $\delta$ to $B$, then $M(P) = \{1\}$ in the sense of Section 9.26 is linear dominance with the value $\delta$. If $P$ is linearly dominant with a value $\gamma$ and $\gamma < \delta$, then it is linearly dominant with the value $\delta$, because for $i \ge 2$
$$\big(\nu(P^{[i]}(W)) + i\delta\big) - \big(\nu(P^{[1]}(W)) + \delta\big) = \big(\nu(P^{[i]}(W)) + i\gamma - \nu(P^{[1]}(W)) - \gamma\big) + (i - 1)(\delta - \gamma) > 0. \tag{47.3}$$
This is the computation in the proof of Proposition 9.6.10, part 2.

What transfers by the Frobenius map. The map $\varphi^{-1}$ restricts to an isomorphism of fields $N_1 \to N_1^{1/q}$ that divides the values by $q$. So $N_1^{1/q}$ has the value group $q^{-1}\Gamma$, the residue field $k$, and the same defects, classes and henselian rationality as $N_1$, with the values divided by $q$. A property of $N_1^{1/q}$ alone therefore transfers to $N_1$ with no work. The descent problem is relative. The extension $N_1^{1/q}/N_1$ has the defect $q$, in the direction $\tau = t_1^{1/q}$ (Lemma 9.6.12, parts 1 to 3). The Lean reduction moves the base from $N_1$ to $N_1^{1/q}$, but it keeps $t_2$. After $\varphi$ the base is $N_1$ again, and $t_2$ becomes $s$. So the field where the output lives is $N_2'$, which lies strictly between $N_2^q$ and $N_2$.

We use these results of other sections by number.

- Lemma 3.52.1 (henselizations inside a henselian field), Lemma 3.58.5, part 2, and Lemma 3.60.3 ($p$-bases).
- Definition 4.3.8, Lemma 4.3.9, Definition 4.3.10, Theorem 4.4.2, Theorem 4.4.4, Proposition 4.4.5, Corollary 4.3.11 and Lemma 4.5.10.
- Definition 9.1.1 and Definition 9.1.5.
- Lemma 9.6.1, Lemma 9.6.3, Lemma 9.6.4, Lemma 9.6.9, Proposition 9.6.10, Question 9.6.11, Lemma 9.6.12, Proposition 9.6.13, Definition 9.6.16, Corollary 9.6.17 and Question 9.6.18.
- Definition 9.26.2, Lemma 9.26.3, Proposition 9.26.5, Proposition 9.26.6, Definition 9.26.17, Lemma 9.26.19, Corollary 9.26.20, Proposition 9.26.21 and Remark 9.26.27.
- Lemma 9.28.1, Lemma 9.28.2, Lemma 9.28.14, Proposition 9.28.16, Proposition 9.28.17, Corollary 9.28.21, Lemma 9.28.22, Theorem 9.28.23, Example 9.28.24, Corollary 9.28.25, Definition 9.28.26, Theorem 9.28.27, Corollary 9.28.28, Theorem 9.28.51, Proposition 9.28.52 and Question 9.28.53.
- Proposition 9.32.14 and Proposition 9.32.15.

### Part A. The Frobenius subfields

The Frobenius map turns the step $\wp(\theta) = g$ over $N_2$ into the step $\wp(\theta^q) = g^q$. This conjugate step is defined over the smaller field $N_2'$. The first lemma describes the fields of (47.1) and the classes in them. The two lemmas after it are the field theory that moves a generating pair up and down a purely inseparable extension.

**Lemma 9.47.1 (the Frobenius subfields).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and use the notation (47.1).

1. $N_2' = N_2^q(x, t_1)$, $[N_2 : N_2'] = q$ and $N_2 = N_2'(t_2)$. The extension $N_2/N_2'$ is immediate and purely inseparable.
2. $M^* = L^q(x, t_1)$, $[M^* : N_2'] = p$, $[L : M^*] = q$ and $L = M^*(t_2)$. The equation $\wp(\theta^q) = g^q$ is a defect step over $N_2'$, and $L/M^*$ is immediate and purely inseparable.
3. $M^*$ is the set of the elements of $L$ that are separable over $N_2'$, and $M^* \cap N_2 = N_2'$.
4. $[g]_{N_2} \cap N_2' = [g^q]_{N_2'}$.
5. The triple $(x, t_1, s)$, with the field $k(x, t_1, s)$, is a set of data of Target T5. Its fields $N_1$ and $N_2$ are $N_1$ and $N_2'$. If $t_2$ is a t-element over $N_1$, then $s$ is a t-element over $N_1$, and $\operatorname{dist}(s, N_1) = q\lambda_2$.

Status: a result of this project from the H7 research notes, checked by the referee report on them. The proof of the type in part 5 is the repaired proof that the report gives.

This statement is not in Lean.

*Proof.* We first find $p$-bases. The field $k(x, t_1, t_2)$ is purely transcendental over the perfect field $k$, so $(x, t_1, t_2)$ is a $p$-basis of it. The field $N_2$ is separable algebraic over $k(x, t_1, t_2)$, because a henselization is a separable algebraic extension [EP]. The field $L$ is separable algebraic over $N_2$, because $X^p - X - g$ is separable. By Lemma 3.60.3, part 3, $(x, t_1, t_2)$ is a $p$-basis of $N_2$ and of $L$. As in the proof of Lemma 9.6.12, part 1, induction gives $N_2 = N_2^q(x, t_1, t_2)$, with the basis of the monomials $x^at_1^it_2^j$ over $N_2^q$, where $a \in \{0, \dots, q - 1\}^m$ and $i, j < q$. The same holds for $L$ over $L^q$.

(1) The field $N_2^q = \varphi(N_2)$ is the henselization of $\varphi(k(x, t_1, t_2)) = k(x^q, t_1^q, s)$. The field $N_2^q(x, t_1)$ is finite over the henselian field $N_2^q$, so it is henselian. It contains $k(x, t_1, s)$, so it contains $N_2'$ by Lemma 3.52.1, part 1. Conversely, $N_2'$ is henselian and contains $k(x^q, t_1^q, s)$, so it contains $N_2^q$, and it contains $x$ and $t_1$. So $N_2' = N_2^q(x, t_1)$. The elements $x_i$ and $t_1$ are roots of $X^q - x_i^q$ and $X^q - t_1^q$ over $N_2^q$, so the monomials $x^at_1^i$ with exponents less than $q$ span $N_2^q(x, t_1)$ over $N_2^q$. They are part of the basis above, so they are linearly independent. So $[N_2' : N_2^q] = q^{m + 1}$ and $[N_2 : N_2'] = q^{m + 2}/q^{m + 1} = q$. The field $N_2'(t_2)$ contains every basis monomial, so it is $N_2$. Since $t_2^q = s \in N_2'$, the extension is purely inseparable. The field $N_2$ is immediate over $K_0$, and $K_0 \subseteq N_2' \subseteq N_2$, so $N_2'$ has the value group $\Gamma$ and the residue field $k$, and $N_2/N_2'$ is immediate.

(2) Since $L = N_2(\theta)$, we have $L^q = N_2^q(\theta^q)$. So $L^q(x, t_1) = N_2^q(x, t_1)(\theta^q) = N_2'(\theta^q) = M^*$. The basis of $L$ over $L^q$ gives $[L : L^q(x, t_1)] = q$ and $L = M^*(t_2)$, as in (1). Then
$$[M^* : N_2'] = \frac{[L : N_2][N_2 : N_2']}{[L : M^*]} = \frac{pq}{q} = p.$$
The element $\theta^q$ is a root of $X^p - X - g^q$, because $\wp(\theta^q) = \wp(\theta)^q$, and $g^q \in N_2^q \subseteq N_2'$. The field $L$ is immediate over $K_0$, because $L/N_2$ is immediate, and $K_0 \subseteq N_2' \subseteq M^* \subseteq L$. So $M^*/N_2'$ and $L/M^*$ are immediate. Since $M^* = N_2'(\theta^q)$ has degree $p$ over $N_2'$, the equation $\wp(\theta^q) = g^q$ is a defect step over $N_2'$. Since $t_2^q \in M^*$, the extension $L/M^*$ is purely inseparable.

(3) Let $L_{sep}$ be the set of the elements of $L$ that are separable over $N_2'$. It is a field, and it contains $M^*$, because $M^* = N_2'(\theta^q)$ with $\theta^q$ a root of a separable polynomial over $N_2'$. The extension $L/M^*$ is purely inseparable, so $L_{sep}/M^*$ is purely inseparable. It is also separable, so $L_{sep} = M^*$. An element of $M^* \cap N_2$ is separable over $N_2'$, because it lies in $M^*$, and purely inseparable over $N_2'$, because it lies in $N_2$. So it lies in $N_2'$.

(4) First let $w \in [g^q]_{N_2'}$, that is, $w = g^q - \wp(c)$ with $c \in N_2'$. By (47.2), $w = g + \wp(\sum_{i < e}g^{p^i} - c)$, and $\sum_{i < e}g^{p^i} - c \in N_2$. So $w \in [g]_{N_2} \cap N_2'$. Conversely, let $w = g - \wp(c)$ with $c \in N_2$ and $w \in N_2'$. The element $\theta - c$ is a root of $X^p - X - w \in N_2'[X]$, so it is separable over $N_2'$, and by (3) it lies in $M^*$. Put $c' = \theta^q - (\theta - c)$. It lies in $M^*$, and by (47.2) $c' = \sum_{i < e}g^{p^i} + c$ lies in $N_2$. By (3), $c' \in N_2'$. Then $w = \wp(\theta - c) = \wp(\theta^q - c') = g^q - \wp(c')$, so $w \in [g^q]_{N_2'}$.

(5) We check Definition 9.1.1 for the field $F' = k(x, t_1, s) \subseteq F$ with the restriction of $\nu$. Items 1 and 2 hold because they hold for $F$, with the same $x$ and $\Gamma$. Item 3 is the same for both. For item 4, $s$ is transcendental over $E$, because $t_2$ is a root of $X^q - s$ and $t_2$ is transcendental over $E$. The extension $F'/E$ is immediate, because $E \subseteq F' \subseteq F$ and $F/E$ is immediate. The fields $N_1$ and $N_2$ of these data are $h(E) = N_1$ and $h(F') = N_2'$.

Now let $t_2$ be a t-element over $N_1$. For $a \in N_1$ we have $\nu(s - a) = \nu(\varphi(t_2 - a^{1/q})) = q\nu(t_2 - a^{1/q})$, and $a \mapsto a^{1/q}$ is a bijection of $N_1$ onto $N_1^{1/q}$. So $\operatorname{dist}(s, N_1) = q\operatorname{dist}(t_2, N_1^{1/q})$. This is also Lemma 9.6.3, part 1, applied $e$ times. The field $N_1^{1/q}$ is algebraic over $N_1$, so Lemma 9.6.1, part 3, gives $\operatorname{dist}(t_2, N_1^{1/q}) = \lambda_2$. So $\operatorname{dist}(s, N_1) = q\lambda_2 < \infty$. For the type, let $a \in \tilde\Omega$ be algebraic over $N_1$. Then $a^{1/q}$ is algebraic over $N_1$, and Lemma 9.6.1, part 1, gives
$$\nu(s - a) = q\nu(t_2 - a^{1/q}) < q\lambda_2.$$
By Lemma 9.6.1, part 2, the approximation type of $s$ over $N_1$ is transcendental. So $s$ is a t-element over $N_1$. $\square$

Proposition 9.26.6 gives a second proof of the type in part 5: $s = P(t_2)$ with $P = S^q$, and a polynomial in a t-element is a t-element. Part 5 makes the results of Sections 9.6, 9.26 and 9.28 available for the data $(x, t_1, s)$. For these data, $\wp(\theta^q) = g^q$ is a defect step over their field $N_2'$ by part 2.

**Lemma 9.47.2 (adjoining a $q$-th root of a generator).** Let $q$ be a power of $p$, let $M \subseteq \tilde\Omega$ be a field with $M = h(k(x, u, v))$ for some $u, v \in M$, and let $v' \in \tilde\Omega$ with $v'^q = v$. Then $M(v') = h(k(x, u, v'))$.

Status: a result of this project from the H7 research notes, checked by the referee report on them. It is elementary.

This statement is not in Lean.

*Proof.* The field $H = h(k(x, u, v'))$ is henselian and contains $v = v'^q$. So it contains $k(x, u, v)$, and by Lemma 3.52.1, part 1, it contains $M$. It also contains $v'$, so $M(v') \subseteq H$. Conversely, $M(v')$ is finite over the henselian field $M$, so it is henselian, and it contains $x$, $u$ and $v'$. By Lemma 3.52.1, part 1, $H \subseteq M(v')$. $\square$

**Lemma 9.47.3 (the degree count).** Let $q$ be a power of $p$, let $M \subseteq \tilde\Omega$ be a henselian field, let $v \in M$, and let $v' \in \tilde\Omega$ with $v'^q = v$ and $[M(v') : M] = q$. Let $u \in M$ with $M(v') = h(k(x, u, v'))$. Then $M = h(k(x, u, v))$.

Status: a result of this project from the H7 research notes, checked by the referee report on them. It is the degree count of the proof of Theorem 9.28.27.

This statement is not in Lean.

*Proof.* Put $M'' = h(k(x, u, v))$. Since $M$ is henselian and contains $x$, $u$ and $v$, $M'' \subseteq M$. The field $M''(v')$ is finite over $M''$, so it is henselian, and it contains $x$, $u$ and $v'$. So it contains $M(v') = h(k(x, u, v'))$. The element $v'$ is a root of $X^q - v \in M''[X]$. So
$$q \ge [M''(v') : M''] \ge [M(v') : M''] = [M(v') : M][M : M''] = q[M : M''].$$
So $[M : M''] = 1$, that is, $M = M''$. $\square$

### Part B. The Lean reduction after the Frobenius map

The Lean theorem `mem_of_frobeniusReduction_secondLevel` works over the base $K = N_1^{1/q}$. It says: either the class of $f$ has a constant representative over $K$, or there is $r \in K[S]$ such that each henselian field that contains $K$ and $\theta - r(t_2)$ contains $t_2$. We now read this statement after the Frobenius map. The base $K$ goes back to $N_1$, and $t_2$ goes to $s$. The result is a statement about the conjugate step over $N_2'$. It says that this step is of the first kind or of the second kind for the data $(x, t_1, s)$.

**Theorem 9.47.4 (the Lean reduction after the Frobenius map).** Let $\lambda_2 < \infty$, and let $t_2$ be a t-element over $N_1$. Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = f(t_2)$ and $f \in N_1[S]$. Let $e \ge 1$ with $\deg f < p^{e + 1}$, put $q = p^e$ and $K = N_1^{1/q}$, and use the notation (47.1). Then one of the following holds.

1. Some $r \in K[S]$ makes $f - \wp(r) = b$ constant. Then there is $c'' \in N_2$ with $g - \wp(c'') = b^q \in N_1$, and the step is of the first kind.
2. No such $r$ exists. Then there are $r \in K[S]$ and $a \in N_1$ such that $P = f - \wp(r)$ is linearly dominant at $t_2$ with the value $\gamma = \nu(t_2 - a)$, and $\gamma < \lambda_2$. For this $r$ put $c = r^\varphi(s) \in N_1[s]$, $G = P^\varphi \in N_1[S]$ and $w_1 = g^q - \wp(c)$. Then:
   - $w_1 = G(s)$, and $M(G) = \{1\}$ at $W = s$ over $N_1$, with $\operatorname{dist}(s, N_1) = q\lambda_2$. So the conjugate step $\wp(\theta^q) = g^q$ over $N_2'$ is of the second kind for the data $(x, t_1, s)$.
   - $M^* = h(k(x, t_1, \theta^q - c))$. Equivalently, $w_1 \in [g^q]_{N_2'} \cap \mathrm{Gen}(N_2')$ with the partner $t_1$, that is, $N_2' = h(k(x, t_1, w_1))$.
   - $L = h(k(x, t_1, \theta^q - c, t_2))$.
   - The disjunct (ii) of `mem_of_frobeniusReduction_secondLevel` holds for this $r$: each henselian field $E' \supseteq K$ with $\theta - r(t_2) \in E'$ contains $t_2$.

Status: a result of this project from the H7 research notes, checked by the referee report on them. It is a Lean theorem read after the Frobenius map, plus field theory. The report asks for two repairs, which we apply. The linear dominance in part 2 does not come from the statement of `mem_of_frobeniusReduction_secondLevel`, which exports no dominance. It comes from `exists_isLinearlyDominant_frobeniusBase`, and the proof of `mem_of_frobeniusReduction` gives the disjunct (ii) for the same $r$. The dominance holds with the value $\gamma = \nu(t_2 - a)$, not with $\lambda_2$, and (47.3) moves it to $\lambda_2$.

Lean: the input is `Singularity.T5FrobeniusReduction.mem_of_frobeniusReduction_secondLevel`, with `Singularity.T5FrobeniusReduction.exists_isLinearlyDominant_frobeniusBase` and the proof of `Singularity.T5FrobeniusReduction.mem_of_frobeniusReduction` (tamnd/singularity-lean#967). The transport by the Frobenius map is not in Lean, so the statement itself is not in Lean.

*Proof.* The Lean theorems work in an algebraically closed field $\Omega$ that is algebraic over $F$, with a valuation of rank one. We take for $\Omega$ the algebraic closure of $F$ in $\tilde\Omega$. All fields of this proof are algebraic over $F$, so they lie in $\Omega$. The Lean data of Part T5-R are the data of Definition 9.1.1 with $\lambda_2 < \infty$. The type of $t_2$ over $k(x, t_1)$ is transcendental, because it is transcendental over $N_1$ (Lemma 3.58.5, part 2).

Step 1, the Lean input. By Lemma 9.26.3 there is a pseudo Cauchy sequence $(a_n)$ in $N_1$ of transcendental type with the limit $t_2$. Assume that no $r \in K[S]$ makes $f - \wp(r)$ constant. Then `exists_isLinearlyDominant_frobeniusBase`, applied to $N = N_1$, this sequence, $t = t_2$ and $f$, gives $n$ and $r \in K[S]$ such that $P = f - \wp(r)$ is linearly dominant at $t_2$ with the value $\gamma = \nu(t_2 - a_{n+1})$. Put $a = a_{n+1}$. The distance $\lambda_2$ of $t_2$ to $N_1$ is not attained (Lemma 9.6.1, part 3, with $L' = N_1$), so $\gamma < \lambda_2$. The proof of `mem_of_frobeniusReduction` takes this $r$ and proves the disjunct (ii) for it, through `dominance_of_isLinearlyDominant` and the swap. This is the last item of part 2.

Step 2, part 1. Let $f - \wp(r) = b$ with $r \in K[S]$ and $b \in K$. Put $c_0 = r(t_2)$. Then $\wp(\theta - c_0) = f(t_2) - \wp(r)(t_2) = b$, and $c_0^q = r^\varphi(s) \in N_1[s] \subseteq N_2$. Lemma 9.26.19 with $L_2 = N_2$ and $c = c_0$ gives $c'' \in N_2$ with $g - \wp(c'') = b^q$. Since $b \in K$, $b^q \in \varphi(K) = N_1$. So $b^q$ is a constant element of $R$, and the step is of the first kind.

Step 3, the conjugate representative. Let $r$ and $P$ be as in Step 1. Since $r \in K[S]$, the polynomial $r^\varphi$ has its coefficients in $\varphi(K) = N_1$, so $c = r^\varphi(s) \in N_1[s] \subseteq N_2'$. Also $f^\varphi \in N_1^q[S] \subseteq N_1[S]$, so $G = P^\varphi = f^\varphi - \wp(r^\varphi)$ lies in $N_1[S]$. We have
$$G(s) = \varphi(P(t_2)) = \varphi(g - \wp(r(t_2))) = g^q - \wp(c) = w_1.$$
So $G \in N_1[S]$ represents the class $[g^q]_{N_2'}$ for the data $(x, t_1, s)$. For each $i \ge 1$, $G^{[i]}(s) = (P^{[i]})^\varphi(s) = \varphi(P^{[i]}(t_2))$, so $\nu(G^{[i]}(s)) = q\nu(P^{[i]}(t_2))$. In particular $G^{[1]}(s) \ne 0$, and $\deg G = \deg P$. We multiply the inequalities of the linear dominance of $P$ by $q$:
$$\nu(G^{[1]}(s)) + q\gamma < \nu(G^{[i]}(s)) + iq\gamma \quad \text{for } 2 \le i \le \deg G.$$
So $G$ is linearly dominant at $s$ with the value $q\gamma$. By Lemma 9.47.1, part 5, $s$ is a t-element over $N_1$ with $\operatorname{dist}(s, N_1) = q\lambda_2$, and $q\gamma < q\lambda_2$. By (47.3), $G$ is linearly dominant at $s$ with the value $q\lambda_2$, that is, $M(G) = \{1\}$ at $W = s$ over $N_1$. So the conjugate step is of the second kind for the data $(x, t_1, s)$. This is the first item of part 2.

Step 4, the generator. Proposition 9.6.10, part 2, for the data $(x, t_1, s)$ of Lemma 9.47.1, part 5, applies to the defect step $\wp(\theta^q) = g^q$ over $N_2'$, the element $c \in N_2'$ and $f_1 = G$. Its distance hypothesis is $\operatorname{dist}(s, N_1) = q\lambda_2 < \infty$, and its dominance hypothesis is Step 3. It gives $N_2'(\theta^q) = h(k(x, t_1, \theta^q - c))$, that is, $M^* = h(k(x, t_1, \theta^q - c))$.

The Lean statement (ii) gives the same equation through $\varphi$. Put $T_0 = \theta - r(t_2)$ and $E' = h(K(T_0))$. By (ii), $t_2 \in E'$. The map $\varphi$ maps $E'$ onto $h(N_1(T_0^q))$, and $T_0^q = \theta^q - c$. As $N_1 = h(k(x, t_1))$, Lemma 3.52.1, parts 1 and 2, gives $h(N_1(\theta^q - c)) = H$ with $H = h(k(x, t_1, \theta^q - c))$. So $H$ contains $s = \varphi(t_2)$, so it contains $N_2'$ and $\theta^q$, and so $M^* \subseteq H$. Conversely, $M^*$ is finite over $N_2'$, so it is henselian, and it contains $x$, $t_1$ and $\theta^q - c$. So $H \subseteq M^*$.

Step 5, the equivalence. Let $M^* = h(k(x, t_1, \theta^q - c))$, and put $N'' = h(k(x, t_1, w_1))$. Since $w_1 \in N_2'$, $N'' \subseteq N_2'$. The field $N''(\theta^q - c)$ is henselian and contains $x$, $t_1$ and $\theta^q - c$, so it contains $M^*$. The element $\theta^q - c$ is a root of $X^p - X - w_1 \in N''[X]$. So
$$p \ge [N''(\theta^q - c) : N''] \ge [M^* : N''] = [M^* : N_2'][N_2' : N''] = p[N_2' : N''],$$
and $N'' = N_2'$. Conversely, let $N_2' = h(k(x, t_1, w_1))$. The field $h(k(x, t_1, \theta^q - c))$ contains $w_1 = \wp(\theta^q - c)$, so it contains $N_2'$, and then $M^* = N_2'(\theta^q - c)$. The field $M^*$ is henselian and contains the generators, so the two fields are equal. This is the argument of Theorem 9.28.27, (a) implies (b), for the data $(x, t_1, s)$.

Step 6, the field $L$. The field $h(k(x, t_1, \theta^q - c, t_2))$ contains $M^*$ and $t_2$, so it contains $M^*(t_2) = L$ (Lemma 9.47.1, part 2). The field $L$ is henselian and contains the generators. So the two fields are equal. $\square$

So the content of the Lean reduction is this. Each defect step over $N_2$ that is not of the first kind becomes a step of the second kind after the purely inseparable change of data $t_2 \mapsto t_2^q$, where $p^{e + 1} > \deg f$. Proposition 9.28.13 goes the other way: it conjugates the base and keeps $t_2$.

### Part C. The descent in the transport form

Theorem 9.47.4 gives a generator of $N_2'$ in the class $[g^q]_{N_2'}$, with the partner $t_1$. We want a generating pair of $L$. Lemma 9.47.2 lifts a generating pair of $M^*$ to $L$ when its second member is $s$, because $L = M^*(t_2)$ and $t_2^q = s$. So the useful partner is $s$, not $t_1$. The next theorem makes this exact.

**Theorem 9.47.5 (the transport descent).** Let $\wp(\theta) = g$ be a defect step over $N_2$, let $e \ge 1$, and use the notation (47.1). The following are equivalent.

1. There is $\theta' \in M^*$ with $\theta' - \theta \in N_2$ and $L = h(k(x, \theta', t_2))$.
2. There is $w \in [g^q]_{N_2'}$ with $N_2' = h(k(x, w, s))$, that is, $w \in \mathrm{Gen}(N_2')$ with the partner $s$.
3. There is $w \in [g]_{N_2} \cap N_2'$ with $N_2 = h(k(x, w, t_2))$.
4. There is $\theta' \in \theta^q + N_2'$ with $M^* = h(k(x, \theta', s))$.

Each of them gives the form (b) of Theorem 9.28.27 for $L$ with the partner $z = t_2$, and so T5-HR for $L$. For $q = p$, condition 4 is the first test of Question 9.28.53 for the data $(x, t_1, s)$ of Lemma 9.47.1, part 5, with $M = M^*$ and $b = s$, and with the extra demand that the first member lies in $\theta^p + N_2'$.

Status: a result of this project from the H7 research notes, checked by the referee report on them. The report asks for one repair, which we apply: Question 9.28.53 is set for a field $M \supseteq N_2$, and $M^*$ does not contain $N_2$. So the identification with its first test holds only for $q = p$ and for the data $(x, t_1, s)$, where $N_2'$ takes the place of $N_2$.

This statement is not in Lean. The step from 2 to 4 is the argument of the Lean theorem `Singularity.T5FrobeniusReduction.isHenselizationIn_sup_of_isHenselizationIn` (tamnd/singularity-lean#967).

*Proof.* By (47.2), $\theta^q - \theta \in N_2$.

(2) implies (4). Let $w = g^q - \wp(c)$ with $c \in N_2'$ and $N_2' = h(k(x, w, s))$. Put $\theta' = \theta^q - c$, so $\wp(\theta') = w$. The field $h(k(x, \theta', s))$ contains $w$, so it contains $N_2'$ (Lemma 3.52.1, part 1), and then $N_2'(\theta') = N_2'(\theta^q) = M^*$. The field $M^*$ is henselian and contains $x$, $\theta'$ and $s$. So $M^* = h(k(x, \theta', s))$.

(4) implies (1). We have $\theta' - \theta = (\theta' - \theta^q) + (\theta^q - \theta) \in N_2' + N_2 = N_2$. Lemma 9.47.2 with $M = M^*$, $u = \theta'$, $v = s$ and $v' = t_2$ gives $M^*(t_2) = h(k(x, \theta', t_2))$, and $M^*(t_2) = L$ by Lemma 9.47.1, part 2.

(1) implies (4). The element $\theta' - \theta^q = (\theta' - \theta) - (\theta^q - \theta)$ lies in $N_2$ and in $M^*$. By Lemma 9.47.1, part 3, it lies in $N_2'$. So $\theta' \in \theta^q + N_2'$. Lemma 9.47.3 with $M = M^*$, $v = s$, $v' = t_2$, $u = \theta'$ and $[L : M^*] = q$ (Lemma 9.47.1, part 2) gives $M^* = h(k(x, \theta', s))$.

(4) implies (2). Put $c = \theta^q - \theta' \in N_2'$ and $w = \wp(\theta') = g^q - \wp(c) \in [g^q]_{N_2'}$. Put $N'' = h(k(x, w, s)) \subseteq N_2'$. The field $N''(\theta')$ is henselian and contains $x$, $\theta'$ and $s$, so it contains $M^*$. Since $\theta'$ is a root of $X^p - X - w \in N''[X]$,
$$p \ge [N''(\theta') : N''] \ge [M^* : N''] = p[N_2' : N''].$$
So $N'' = N_2'$.

(2) if and only if (3). By Lemma 9.47.1, part 4, the two conditions take $w$ from the same set $[g^q]_{N_2'} = [g]_{N_2} \cap N_2'$. If $N_2' = h(k(x, w, s))$, Lemma 9.47.2 with $M = N_2'$, $u = w$, $v = s$ and $v' = t_2$ gives $N_2 = N_2'(t_2) = h(k(x, w, t_2))$. Conversely, if $N_2 = h(k(x, w, t_2))$ with $w \in N_2'$, Lemma 9.47.3 with $M = N_2'$, $u = w$, $v = s$, $v' = t_2$ and $[N_2 : N_2'] = q$ (Lemma 9.47.1, part 1) gives $N_2' = h(k(x, w, s))$.

The form (b). Condition 1 gives $\theta'$ with $\theta' - \theta \in N_2$ and $z = t_2 \in N_2$ with $N_2(\theta) = h(k(x, \theta', t_2))$. This is (b) of Theorem 9.28.27, and that theorem says that $x$, $\theta'$ and $t_2$ are algebraically independent over $k$. So T5-HR holds for $L$.

The question. Let $q = p$. By Lemma 9.47.1, part 5, $(x, t_1, s)$ are data of Target T5 with the field $N_2'$ in the place of $N_2$. The field $M^*$ contains $N_2'$, and $[M^* : N_2'] = p$. Since $L = M^*(t_2)$ has degree $p$ over $M^*$, $t_2 \notin M^*$, so $s = t_2^p \notin (M^*)^p$, and $M^*(s^{1/p}) = L$ is immediate over $M^*$. So $M^*$ and $b = s$ satisfy the hypotheses of Question 9.28.53 for these data. Its first test asks for $u' \in M^*$ with $M^* = h(k(x, u', s))$. Condition 4 asks for such a $u'$ in $\theta^p + N_2'$. $\square$

The next corollary gives two shapes of a class element that satisfy condition 3. They are the cases of Proposition 9.28.17 and Corollary 9.28.28 in which the coefficients lie in $h(k(x, s))$.

**Corollary 9.47.6 (two sufficient conditions).** Let $\wp(\theta) = g$ be a defect step over $N_2$, let $e \ge 1$, and use the notation (47.1).

1. Assume that $[g]_{N_2}$ contains $w = ut_1 + v$ with $u, v \in h(k(x, s))$ and $u \ne 0$. Then $w \in N_2'$, and the conditions of Theorem 9.47.5 hold.
2. Assume that $[g]_{N_2}$ contains $w = D_1 + D_2$ with $D_1 \in N_1$, $N_1 = h(k(x, D_1))$ and $D_2 \in h(k(x, s))$. Then $w \in N_2'$, and the conditions of Theorem 9.47.5 hold.

Status: a result of this project from the H7 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The field $N_2'$ is henselian and contains $x$, $t_1$ and $s$, so it contains $h(k(x, s))$ and $N_1$. So in both cases $w \in N_2'$. We check condition 3 of Theorem 9.47.5. Put $H = h(k(x, w, t_2))$. It contains $s = t_2^q$, so it contains $h(k(x, s))$.

(1) $H$ contains $u$ and $v$, so it contains $t_1 = (w - v)/u$. So it contains $k(x, t_1, t_2)$ and then $N_2$. Conversely $N_2$ is henselian and contains $x$, $w$ and $t_2$. So $H = N_2$.

(2) $H$ contains $D_2$, so it contains $D_1 = w - D_2$, then $N_1 = h(k(x, D_1))$, then $t_1$, and then $N_2$. As in (1), $H = N_2$. $\square$

### Part D. The obstruction (O1) and the targets of (O2) to (O4)

Corollary 9.6.17 needs two hypotheses. Corollary 9.26.20 settles (H1): for each index $r$, either $\mu' \le 0$ or the step is of the first kind. The obstruction (O1) asks whether (H2) holds, and it notes that a weaker condition is enough for the proof. We now show that both fail in the data of Theorem 9.28.23, for each index $r$. The reason is the class $[t_1]$, a defect class of the base $N_1$ that sits inside $[g]_{N_2}$. It keeps $\theta$ far from $N_2$, and so it keeps $T$ far from $N_1^{1/q}$.

**Theorem 9.47.7 ((O1) has a negative answer).** Take the data of Theorem 9.28.23: $p$ any prime, $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $t_1$ the element of Proposition 4.4.5 with $\lambda_1 = -p$, $t_2$ from Lemma 9.28.22, part 2, with $\lambda_2 = 1/2$, and $g = t_1 + \kappa_0t_2^p$, where $\kappa_0 = x_1^{1 - p}$ for $p$ odd and $\kappa_0 = x_1x_2^{-2}$ for $p = 2$. Put $\beta = \nu(\kappa_0)$ and $f = t_1 + \kappa_0S^p$. In Definition 9.6.16 we have $D = p$, $e = 1$ and $q = p$. Take any sequence $(a_r)$ as in Definition 9.6.16. Then for each index $r$:

1. $c_r = \kappa_0^{1/p}(S - a_r)$, and $f^{(r)} = d_0 + \kappa_0^{1/p}(S - a_r)$ with $d_0 = t_1 + \kappa_0a_r^p \in N_1$. Also $G_1 = \kappa_0$, and $G_{j'} = 0$ for $j' \ge 2$. Each index $r$ is good.
2. $\mu' = \beta/p + 1/2$. This is $1/p - 1/2$ for $p$ odd, which lies in $(-1/2, -1/6]$, and $1 - \sqrt2$ for $p = 2$. So (H1) holds, and $\mu' > -1/2$. Also $\mu^* = p\mu'$ for the $\mu^*$ of Theorem 9.28.23, part 3.
3. $T^p = \theta + d_0$, and $p\delta_T \le \operatorname{dist}(\theta, N_2) = -1 < \mu'$, where $\delta_T = \operatorname{dist}(T, N_1^{1/p})$. So the weaker condition of (O1), $\operatorname{dist}(T^p, N_1^{1/p}) = p\operatorname{dist}(T, N_1^{1/p})$, fails, (H2) fails, the conclusion $\operatorname{dist}(T, N_1^{1/p}) = \mu'/p$ of Corollary 9.6.17 fails, and the bound $\operatorname{dist}(T, N_1^{1/p}) \ge \mu'/p$ of Corollary 4.3.11, part 5, fails at the second level.
4. The same holds in the data of Theorem 9.28.51, part 2, where $g = t_1 + x_1^{-1}t_2^p$ and $\lambda_2 = 1/p$. There $\mu' = 0$, the case of (O3), and again $p\delta_T \le -1 < 0 = \mu'$.

Status: a result of this project from the H7 research notes, checked by the referee report on them. The report found it correct as written, and it rechecked the numbers of part 2 for all primes $p < 300$ with a script. No proof rests on the script. The interval in part 2 corrects a slip of the notes and of the report, which give $[-1/6, 0)$.

This statement is not in Lean.

*Proof.* The data satisfy the conditions of Definition 9.6.16: $\lambda_1 = -p$ and $\lambda_2 = 1/2$ are finite, $t_2$ is a t-element over $N_1$ by Lemma 9.28.22, and $g = f(t_2)$ with $f \in N_1[S]$ of degree $D = p$, so $e = 1$ and $q = p$. A sequence $(a_r)$ exists, for example the partial sums of Lemma 9.28.22.

(1) In characteristic $p$, $(S - a_r)^p = S^p - a_r^p$. So the Taylor formula at $a_r$ reads
$$f = (t_1 + \kappa_0a_r^p) + \kappa_0(S - a_r)^p.$$
So $d_0 = t_1 + \kappa_0a_r^p$, $d_p = \kappa_0$, and $d_j = 0$ for $0 < j < p$. In Definition 4.3.8 the only $j \ge 1$ with $e(j) \ge 1$ is $j = p$, with $e(j) = 1$ and $j' = 1$. So $c_r = d_p^{1/p}(S - a_r) = \kappa_0^{1/p}(S - a_r)$, $b_1 = d_1 + d_p^{1/p} = \kappa_0^{1/p}$, and $b_{j'} = 0$ for $j' \ge 2$. Lemma 4.3.9, part 1, gives $f^{(r)} = d_0 + \kappa_0^{1/p}(S - a_r)$. Directly, $\wp(c_r) = \kappa_0(S - a_r)^p - \kappa_0^{1/p}(S - a_r)$, and $f - \wp(c_r) = d_0 + \kappa_0^{1/p}(S - a_r)$. By Lemma 4.3.9, part 2, $G_1 = (f^{[1]})^p + f^{[p]} = 0 + \kappa_0$, and $G_{j'} = f^{[j']} = 0$ for $2 \le j' < p$. So $\nu(b_1) = \beta/p = \nu(G_1(t_2))/p$. There is only one index $j'$ with $G_{j'} \ne 0$, so the conditions of Definition 4.3.10 hold for each $r$.

(2) For a subfield $B$, $a \in B^\times$, $b \in B$ and $u \in \tilde\Omega$ we have $\operatorname{dist}(au + b, B) = \nu(a) + \operatorname{dist}(u, B)$, because $v \mapsto av + b$ is a bijection of $B$ (Exercise 3). Here $f^{(r)}(t_2) = \kappa_0^{1/p}t_2 + (d_0 - \kappa_0^{1/p}a_r)$, with $\kappa_0^{1/p} \in K_0^{1/p} \subseteq N_1^{1/p}$ and $d_0 - \kappa_0^{1/p}a_r \in N_1^{1/p}$. So $\mu' = \beta/p + \operatorname{dist}(t_2, N_1^{1/p})$. The field $N_1^{1/p}$ is algebraic over $N_1$, so Lemma 9.6.1, part 3, gives $\operatorname{dist}(t_2, N_1^{1/p}) = \lambda_2 = 1/2$. For $p$ odd, $\beta = 1 - p$ and $\mu' = (1 - p)/p + 1/2 = 1/p - 1/2$. This is $-1/6$ for $p = 3$, it decreases as $p$ grows, and it stays above $-1/2$. For $p = 2$, $\beta = 1 - 2\sqrt2$ and $\mu' = 1 - \sqrt2$, which is about $-0.414$. In each case $-1/2 < \mu' < 0$. Theorem 9.28.23, part 3, gives $\mu^* = \beta + p/2 = p\mu'$. The sign of $\mu'$ agrees with Corollary 9.26.20: the step is not of the first kind (Theorem 9.28.23, part 2), so $\mu' \le 0$.

(3) Since $\theta^p = \theta + g$ and $(t_2 - a_r)^p = t_2^p - a_r^p$,
$$T^p = \theta^p - \kappa_0(t_2 - a_r)^p = \theta + t_1 + \kappa_0t_2^p - \kappa_0t_2^p + \kappa_0a_r^p = \theta + d_0. \tag{47.4}$$
By Lemma 9.6.3, part 1, with $N = N_1$, $\operatorname{dist}(T^p, N_1) = p\operatorname{dist}(T, N_1^{1/p}) = p\delta_T$. Since $N_1 \subseteq N_2$ and $d_0 \in N_2$,
$$p\delta_T = \operatorname{dist}(\theta + d_0, N_1) \le \operatorname{dist}(\theta + d_0, N_2) = \operatorname{dist}(\theta, N_2).$$
The polynomial $P = \kappa_0S^p$ has $\nu(P(t_2)) = \beta + p\nu(t_2) = \beta > -p = \lambda_1$, because $\nu(t_2) = \zeta_1 = 0$. So Proposition 9.28.16 says that $[g]_{N_2}$ has the supremum $-p$, and it is a defect class by Lemma 9.28.2. The field $N_2$ is henselian, contains $K_0$, and has the value group $\Gamma$ and the residue field $k$. So Lemma 9.28.2 with $B = N_2$ gives $\operatorname{dist}(\theta, N_2) = -p/p = -1$. So $p\delta_T \le -1 < -1/2 < \mu'$. Also $\delta_T \ge \nu(T) > -\infty$, because $T \ne 0$, so $\delta_T$ is a real number with $\delta_T \le -1/p < 0$.

The weaker condition. We have $T^p = T + \wp(T) = T + f^{(r)}(t_2)$. For $b_1, b_2 \in N_1^{1/p}$,
$$\nu(T^p - b_1 - b_2) \ge \min\big(\nu(T - b_1), \nu(f^{(r)}(t_2) - b_2)\big).$$
We take the suprema over $b_1$ and $b_2$ and get $\operatorname{dist}(T^p, N_1^{1/p}) \ge \min(\delta_T, \mu')$. Now $\delta_T > p\delta_T$, because $\delta_T < 0$, and $\mu' > -1 \ge p\delta_T$. So
$$\operatorname{dist}(T^p, N_1^{1/p}) > p\delta_T = p\operatorname{dist}(T, N_1^{1/p}),$$
and the weaker condition of (O1) fails.

(H2). If the type of $T$ over $N_1^{1/p}$ were transcendental, then Lemma 9.6.3, part 2, with $N = N_1^{1/p}$ and the finite distance $\delta_T$, would give the weaker condition. So (H2) fails. In the language of Proposition 9.26.21, part 3: $f^{(r)}$ is nonconstant and $p\delta_T \ne \mu'$. The conclusion of Corollary 9.6.17 and the bound of Corollary 4.3.11, part 5, fail, because $\delta_T \le -1/p < \mu'/p$.

(4) The same computation applies with $\kappa = x_1^{-1}$ in the place of $\kappa_0$, $\beta = -1$ and $\lambda_2 = 1/p$. Lemma 9.28.22, part 2, gives the t-element $t_2$ with $\nu(t_2) = 0$, as in the proof of Theorem 9.28.51, part 2. Parts 1 and 3 hold word for word, and $\mu' = -1/p + 1/p = 0$. The supremum of $[g]_{N_2}$ is $-p$ by Proposition 9.28.16, because $\nu(x_1^{-1}t_2^p) = -1 > -p$. So $p\delta_T \le -1 < 0 = \mu'$. For the weaker condition, $\min(\delta_T, 0) = \delta_T > p\delta_T$. $\square$

The proof shows what goes wrong in general. The distance of $T$ to $N_1^{1/q}$ is bounded by the distance of $\theta$ to $N_2$, and this is the supremum of the class divided by $p$. The value $\mu'$ does not see this bound.

**Proposition 9.47.8 (the defect bound for (H2)).** In Definition 9.6.16, let $f^{(r)}$ be nonconstant. The index $r$ need not be good. Let $\varepsilon_g$ be the supremum of $\nu([g]_{N_2})$, and let $\delta_T = \operatorname{dist}(T, N_1^{1/q})$.

1. $[g]_{N_2}$ is a defect class, $\varepsilon_g \le 0$, and $p\delta_T \le \varepsilon_g/q$.
2. If $\mu' > \varepsilon_g/q$, then (H2) fails.
3. Let $\theta^* = T^q$ and $\wp(\theta^*) = F(t_2)$ be as in Proposition 9.26.21, part 4. Then $F(t_2) \in [g]_{N_2}$ and $q\mu' = \operatorname{dist}(F(t_2), N_1)$. So (H2) fails if $\operatorname{dist}(F(t_2), N_1) > \varepsilon_g$.

Status: a result of this project from the H7 research notes, checked by the referee report on them. The report asks for one repair in the comment after the statement, which we apply: the proposition gives a sufficient condition for the failure of (H2), not a characterization.

This statement is not in Lean.

*Proof.* (1) The field $N_2$ satisfies the hypotheses of Lemma 9.28.1. Since $\wp(\theta) = g$ is a defect step over $N_2$, Lemma 9.28.2 says that $[g]_{N_2}$ is a defect class, and Lemma 9.28.1, part 3, gives $\varepsilon_g \le 0$. Lemma 9.28.2 also gives $\operatorname{dist}(\theta, N_2) = \varepsilon_g/p$. By Proposition 9.26.21, part 4, $q\delta_T = \operatorname{dist}(\theta^*, N_1)$, and $\theta^* = \theta - c^*$ with $c^* \in N_2$. So
$$q\delta_T = \operatorname{dist}(\theta^*, N_1) \le \operatorname{dist}(\theta^*, N_2) = \operatorname{dist}(\theta, N_2) = \varepsilon_g/p,$$
and $p\delta_T \le \varepsilon_g/q$.

(2) If $\mu' > \varepsilon_g/q$, then $\mu' > p\delta_T$, so $p\delta_T \ne \mu'$. By Proposition 9.26.21, part 3, (H2) fails.

(3) Since $\theta^* = \theta - c^*$ with $c^* \in N_2$, $F(t_2) = \wp(\theta^*) = g - \wp(c^*) \in [g]_{N_2}$. Also $\wp(\theta^*) = \wp(T)^q = \varphi(f^{(r)}(t_2))$. The map $\varphi$ is a bijection of $N_1^{1/q}$ onto $N_1$, and it multiplies the values by $q$. So $\operatorname{dist}(F(t_2), N_1) = q\operatorname{dist}(f^{(r)}(t_2), N_1^{1/q}) = q\mu'$. The last claim is (2). $\square$

The supremum $\varepsilon_g$ is low when $[g]_{N_2}$ contains a first level defect class with a low supremum. An example is $[t_1]_{N_2}$, with the supremum $-p$ (Lemma 9.28.14). Then the Frobenius output $F(t_2)$ can be nearer to $N_1$ than the values of the class allow, and (H2) fails. In particular, (H2) fails when a first level defect part with a low supremum dominates the class. We do not know a converse. Proposition 9.26.21, part 5, gives (H2) when $N_1$ satisfies (AM$^*$), and neither result is a converse of the other.

The next corollary concerns (O2), (O3) and (O4). These obstructions ask for methods: a form of Theorem 4.4.2 with the approximate grading, a way to do Case 2 of Theorem 4.4.4, and a second level form of Corollary 4.3.11, part 5. Each method is meant to give the conclusion of Theorem 4.4.4 over $N_1$ in the coordinate $t_2$: a representative of the class that is constant, or that has $M = \{1\}$. We show that this conclusion is false, even when the Frobenius reduction over $N_1^{1/q}$ succeeds.

**Corollary 9.47.9 (the conclusion that (O2) to (O4) aim at is false).** Take the data of Theorem 9.28.23, or of Theorem 9.28.51, part 2, with $f = t_1 + \kappa_0S^p$, or $f = t_1 + x_1^{-1}S^p$. Let $e = 1$, $q = p$ and $K = N_1^{1/p}$.

1. For each index $r$, the disjunct (ii) of `mem_of_frobeniusReduction_secondLevel` holds with the polynomial $c_r$ of Theorem 9.47.7, part 1: each field $E' \supseteq K$ with $\theta - c_r(t_2) \in E'$ contains $t_2$.
2. No $r \in K[S]$ makes $f - \wp(r)$ constant. So the disjunct (i) holds for no $r$.
3. The class $[g]_{N_2}$ contains no element of $N_1$ and no element $f_1(t_2)$ with $f_1 \in N_1[S]$ and $M(f_1) = \{1\}$.

So the output of the Frobenius reduction over $N_1^{1/p}$ cannot be turned into the conclusion of Theorem 4.4.4 over $N_1$ in the coordinate $t_2$. The conclusion that (O2), (O3) and (O4) aim at is false (Corollary 9.28.25). In particular, the second level form of Theorem 4.4.2 that (O2) asks for is the property (P2) (Remark 9.26.27), and (P2) fails by Corollary 9.28.21, part 2.

Status: a result of this project from the H7 research notes, checked by the referee report on them. The report asks for one repair, which we apply. We state which disjunct of the Lean theorem holds and with which polynomial, and we say that the conclusion of (O2) to (O4) is false, not that the obstructions are false. They are questions about methods.

This statement is not in Lean.

*Proof.* (1) Put $T = \theta - c_r(t_2)$ and $\kappa = \kappa_0$, or $\kappa = x_1^{-1}$. By Theorem 9.47.7, part 1, $\wp(T) = f^{(r)}(t_2) = d_0 + \kappa^{1/p}(t_2 - a_r)$. So
$$t_2 = a_r + \kappa^{-1/p}\big(\wp(T) - d_0\big),$$
and $a_r$, $d_0$ and $\kappa^{1/p}$ lie in $K$. So $t_2 \in K(T)$, and each field $E' \supseteq K$ with $T \in E'$ contains $t_2$.

(2) If $f - \wp(r) = b \in K$, then Theorem 9.47.4, part 1, gives $c'' \in N_2$ with $g - \wp(c'') = b^p \in N_1$. This is against Theorem 9.28.23, part 2, and against Theorem 9.28.51, part 1.

(3) This is Corollary 9.28.25, part 1, for the data of Theorem 9.28.23, and Theorem 9.28.51, part 1, for the other data. $\square$

### Part E. The worked examples and the question that remains

The examples where Section 9.28 proves T5-HR all pass the test of Theorem 9.47.5. In each of them the class contains an element of $N_2'$ that generates with $t_2$.

**Example 9.47.10 (the descent in the worked examples).**

1. The data of Theorem 9.28.23, with $q = p$. Here $g = t_1 + \kappa_0s \in N_2'$. The field $h(k(x, g, t_2))$ contains $s$ and $\kappa_0$, so it contains $t_1 = g - \kappa_0s$ and then $N_2$. So $w = g$ satisfies condition 3 of Theorem 9.47.5. Since $g = g^p - \wp(g)$, the proof of Theorem 9.47.5 gives $c = g$ and $\theta' = \theta^p - g = \theta$. So $L = h(k(x, \theta, t_2))$, which is Theorem 9.28.23, part 4, again. Here $M^* = N_2'(\theta)$, because $\theta^p = \theta + g$ with $g \in N_2'$. Theorem 9.47.4 gives the other partner. With $r = c_r = \kappa_0^{1/p}(S - a_r)$ we get $c = r^\varphi(s) = \kappa_0(s - a_r^p)$, $\theta^p - c = \theta + d_0$ by (47.4), and $G = d_0^p + \kappa_0(S - a_r^p)$, which is linear. So $M^* = h(k(x, t_1, \theta + d_0))$ and $M^* = h(k(x, \theta, s))$: both partners occur.
2. The representative of Example 9.28.24, part 1, with $p = 3$: $f = t_1 + (x_1^{-2} + x_1^{-3})S^3 - x_1^{-1}S$. It represents the same class, so condition 3 of Theorem 9.47.5 holds as in item 1. That condition depends only on $[g]_{N_2} \cap N_2'$, not on the representative $f$ or the index $r$. We compute the reduction. The Taylor formula at $a_r$ gives $d_1 = -x_1^{-1}$, $d_2 = 0$ and $d_3 = x_1^{-2} + x_1^{-3}$. In characteristic $3$, $d_3^{1/3} = x_1^{-2/3} + x_1^{-1}$. So $c_r = d_3^{1/3}(S - a_r)$ and $b_1 = d_1 + d_3^{1/3} = x_1^{-2/3}$, with $b_1^3 = x_1^{-2} = \kappa_0$. Also $G_1 = (f^{[1]})^3 + f^{[3]} = -x_1^{-3} + x_1^{-2} + x_1^{-3} = \kappa_0$, and $G_2 = f^{[2]} = 0$. So each $r$ is good, $f^{(r)} = d_0 + x_1^{-2/3}(S - a_r)$, and $\mu' = -2/3 + 1/2 = -1/6$. By Proposition 9.26.21, part 4, $\wp(\theta^*) = d_0^3 + \kappa_0(s - a_r^3)$: it is linear in $s$ with the same coefficient $\kappa_0$ as in item 1. The class has the supremum $\varepsilon_g = -3$, and $\mu' = -1/6 > -1 = \varepsilon_g/q$. So Proposition 9.47.8 shows that (H2) fails for this representative too.
3. The data of Theorem 9.28.51, part 2. Here $g = t_1 + x_1^{-1}t_2^p = t_1 + x_1^{-1}s \in N_2'$ with $q = p$. As in item 1, $w = g$ satisfies condition 3, and $L = h(k(x, \theta, t_2))$. This is the case $\mu' = 0$ of (O3) (Theorem 9.47.7, part 4). So the descent in the transport form succeeds where (H2) fails and the route of (O3) gives nothing.

Status: a result of this project from the H7 research notes, checked by the referee report on them. The report rechecked the identity of item 2 as a polynomial identity over $\mathbb{F}_3$ with a script. No proof rests on the script.

This statement is not in Lean.

Theorem 9.47.4 gives a generator of $N_2'$ in the class with the partner $t_1$. Theorem 9.47.5 needs one with the partner $s$. The question that remains is whether the partner can be exchanged.

**Question 9.47.11 (the partner exchange).** Let $\lambda_1, \lambda_2 < \infty$, and let $t_2$ be a t-element over $N_1$. Let $\wp(\theta) = g$ be a defect step over $N_2$ that is not of the first kind, with $g = f(t_2)$ and $f \in N_1[S]$. Let $e \ge 1$ with $\deg f < p^{e + 1}$, put $q = p^e$, and use the notation (47.1). Theorem 9.47.4 gives $w_1 \in [g^q]_{N_2'}$ with $N_2' = h(k(x, t_1, w_1))$. Is there $w \in [g^q]_{N_2'}$ with $N_2' = h(k(x, w, s))$? Equivalently (Lemma 9.47.1, part 4), is there $w \in [g]_{N_2} \cap N_2'$ with $N_2 = h(k(x, w, t_2))$?

Status: open. We have no counterexample and no proof. The question comes from the H7 research notes, and the referee report on them checked that it is well posed.

This statement is not in Lean.

By Theorem 9.47.5, a positive answer gives the form (b) of Theorem 9.28.27 for $L$ with the partner $t_2$, and so T5-HR for $L$. Conversely, the form (b) with $\theta' \in M^*$ and $z = t_2$ gives a positive answer. The question contains no valuation estimate beyond the Lean reduction. It is an exchange question in the one field $N_2'$. For $q = p$ it is the first test of Question 9.28.53 for the data $(x, t_1, s)$, with $M = M^*$ and $b = s$, and with the extra demand that the first member lies in $\theta^p + N_2'$ (Theorem 9.47.5). For $q = p^e$ with $e \ge 2$, the tower $M^* \subseteq M^*(t_2^{q/p}) \subseteq \dots \subseteq L$ has $e$ steps of degree $p$, and Lemma 9.47.2 carries a pair with the partner $s$ up the tower (Exercise 7).

The Lean statement `Singularity.T5FrobeniusReduction.GeneratorStepSecondLevel` is the form (b) of Theorem 9.28.27 for each step, with any partner. If it is proved, the form (b) holds, and Question 9.47.11 is not needed. We do not know whether Question 9.47.11 follows from it. A partner $z \ne s$ of a generator of $N_2'$ gives $L = h(k(x, \theta', z, t_2))$, with three generators, so the question does not obviously follow. So Question 9.47.11 is an alternative route to the form (b) for one step, and `GeneratorStepSecondLevel` dominates it. It is not a lemma for that statement.

The last lemma shows that the simplest invariant does not obstruct the question.

**Lemma 9.47.12 (the $p$-basis condition is always met).** Use the notation (47.1).

1. If $w \in N_2'$ and $N_2' = h(k(x, w, s))$, then $(x, w, s)$ is a $p$-basis of $N_2'$.
2. Each class $[a]_{N_2'}$ with $a \in N_2'$ contains an element $w$ such that $(x, w, s)$ is a $p$-basis of $N_2'$. In particular $[g^q]_{N_2'}$ contains such an element.

Status: a result of this project from the H7 research notes, checked by the referee report on them. We give a shorter proof of part 2 than the notes. It does not use Theorem 9.47.4.

This statement is not in Lean.

*Proof.* The field $N_2'$ is algebraic over $k(x, t_1, s)$, so it has the transcendence degree $m + 2$ over $k$. As in the proof of Lemma 9.47.1, $(x, t_1, s)$ is a $p$-basis of $k(x, t_1, s)$, and so of $N_2'$ by Lemma 3.60.3, part 3. So $[N_2' : P] = p^{m + 2}$ with $P = (N_2')^p$.

(1) The field $N_2'$ is algebraic over $k(x, w, s)$, so $x$, $w$ and $s$ are algebraically independent over $k$. So $k(x, w, s)$ is purely transcendental over $k$, and $(x, w, s)$ is a $p$-basis of it. The field $N_2'$ is the henselization of $k(x, w, s)$, so it is separable algebraic over it [EP]. By Lemma 3.60.3, part 3, $(x, w, s)$ is a $p$-basis of $N_2'$.

(2) Put $Q = P(x, s)$. The family $(x, s, t_1)$ is $p$-independent, so by Lemma 3.60.3, part 0, $t_1 \notin Q$. If $a \notin Q$, put $w = a$. Otherwise put $w = a + \wp(t_1) = a + t_1^p - t_1$. If $w$ were in $Q$, then $t_1 = a + t_1^p - w$ would be in $Q$, because $t_1^p \in P \subseteq Q$. So $w \notin Q$. In both cases $w \in [a]_{N_2'}$ and $w \notin Q$. The family $(x, s)$ is $p$-independent, and $w \notin P(x, s)$, so Lemma 3.60.3, part 0, says that $(x, s, w)$ is $p$-independent. It has $m + 2$ members, so $[P(x, s, w) : P] = p^{m + 2} = [N_2' : P]$. So $P(x, s, w) = N_2'$, and $(x, w, s)$ is a $p$-basis of $N_2'$. $\square$

So a counterexample to Question 9.47.11 needs an invariant finer than the $p$-basis. No technique in the handbook shows that a class misses $\mathrm{Gen}(\cdot)$ with a given partner. Corollary 9.28.25 excludes only the dominant index forms, not generators.

### What stays open

1. Question 9.47.11, the partner exchange $t_1 \to s$ for the conjugate step.
2. The Lean statement `GeneratorStepSecondLevel`, the form (b) of Theorem 9.28.27 for each step with any partner. It dominates Question 9.47.11. We do not know whether Question 9.47.11 follows from it.
3. A converse of Proposition 9.47.8. We do not know whether the failure of (H2) forces a first level defect part with a low supremum in the class.
4. The case where the type of $t_2$ over $N_1$ is algebraic. Definition 9.6.16 and the Lean reduction assume the transcendental type, and this section does too.
5. T5-HR (Definition 9.1.5) and Target T5.

### Exercises

1. Let $B$ be a field of characteristic $p$, let $a \in B$, and let $q = p^e$. Show that $[a^q]_B = [a]_B$. *Hint:* $a^q - a = \sum_{i < e}\wp(a^{p^i})$.
2. In Lemma 9.47.1, show that $t_2 \notin N_2'$, and that $X^q - s$ is the minimal polynomial of $t_2$ over $N_2'$. *Hint:* $[N_2 : N_2'] = q$ and $N_2 = N_2'(t_2)$.
3. Let $B \subseteq \tilde\Omega$ be a subfield, let $a \in B^\times$, $b \in B$ and $u \in \tilde\Omega$. Show that $\operatorname{dist}(au + b, B) = \nu(a) + \operatorname{dist}(u, B)$, and that one distance is attained if and only if the other is. *Hint:* $au + b - (av + b) = a(u - v)$.
4. In Theorem 9.47.7, compute $\mu'$ for $p = 3, 5, 7$, and show that $1/p - 1/2 \in (-1/2, -1/6]$ for each odd prime $p$. For $p = 2$, check that $\mu' = 1 - \sqrt2$ and that $-1/2 < \mu' < 0$. *Hint:* the values are $-1/6$, $-3/10$ and $-5/14$.
5. In characteristic $3$, check that $(x_1^{-2} + x_1^{-3})^{1/3} = x_1^{-2/3} + x_1^{-1}$. Then recompute $b_1$, $G_1$ and $\mu'$ in Example 9.47.10, part 2. *Hint:* the Frobenius map is additive.
6. Let $P = (N_2')^p$. Show that the monomials $x^as^j$ with $a \in \{0, \dots, p - 1\}^m$ and $j < p$ form a basis of $P(x, s)$ over $P$, and that $t_1 \notin P(x, s)$. *Hint:* use the $p$-basis $(x, t_1, s)$ of $N_2'$ and Lemma 3.60.3, part 0.
7. Let $q = p^2$, and assume $M^* = h(k(x, u, s))$. Show that $M^*(t_2^p) = h(k(x, u, t_2^p))$ and that $L = h(k(x, u, t_2))$. *Hint:* apply Lemma 9.47.2 with the power $p$ twice.
8. Let $B \subseteq \tilde\Omega$ be a subfield, and let $u, v \in \tilde\Omega$. Show that $\operatorname{dist}(u + v, B) \ge \min(\operatorname{dist}(u, B), \operatorname{dist}(v, B))$. Show by an example that the inequality can be strict. *Hint:* take $v = -u + b$ with $b \in B$.

### What this section does not prove

1. It does not prove T5-HR for any step that Section 9.28 does not already cover. Corollary 9.47.6 and Example 9.47.10 treat cases of Proposition 9.28.17 and Corollary 9.28.28.
2. It does not answer Question 9.47.11, and it does not prove `GeneratorStepSecondLevel`.
3. It does not show that Question 9.47.11 follows from `GeneratorStepSecondLevel`, and it does not show that it fails to follow.
4. It does not prove a converse of Proposition 9.47.8.
5. It does not say that (O2), (O3) and (O4) are false. They are questions about methods. It shows that the conclusion they aim at is false in the data of Theorems 9.28.23 and 9.28.51.
6. It proves nothing in Lean. The Lean theorems it uses are in tamnd/singularity-lean#967.

### The next step

The next step is Question 9.47.11. It is a question on the generators of one field, $N_2'$, for the data $(x, t_1, s)$. For $q = p$ it is the first test of Question 9.28.53 for these data. So the techniques of Section 9.32 for Question 9.28.53, such as Propositions 9.32.14 and 9.32.15, can be tried on it, with $(x, t_1, s)$ in the place of $(x, t_1, t_2)$ and $N_2'$ in the place of $N_2$. On the Lean side, Lemma 9.47.1 and Theorems 9.47.4 and 9.47.5 are field theory and the Frobenius map, and they need no new valuation input. A formal statement of Theorem 9.47.4 should export the dominance, for example as a form of `mem_of_frobeniusReduction` whose second disjunct includes `IsLinearlyDominant`. The documentation of the module `Singularity.T5FrobeniusReduction`, of `mem_of_frobeniusReduction_secondLevel` and of `GeneratorStepSecondLevel` says that the descent is Question 9.6.18 and that Proposition 9.6.13 (box H6) enters only in this descent. After this section, the descent is Question 9.47.11. No known route through this section uses Proposition 9.6.13. A proof of Question 9.47.11 could still use it.

### Status

- Lemmas 9.47.1, 9.47.2, 9.47.3 and 9.47.12, Theorems 9.47.4, 9.47.5 and 9.47.7, Corollaries 9.47.6 and 9.47.9, Proposition 9.47.8 and Example 9.47.10 are results of this project from the H7 research notes. The referee report on those notes checked them and found no wrong result. Question 9.47.11 is open.
- The section applies every repair of the report: the proof of the type of $s$ in Lemma 9.47.1, part 5; the source of the dominance in Theorem 9.47.4, and the value at which it holds; the setting of Question 9.28.53 in Theorem 9.47.5 and Question 9.47.11, which holds for $q = p$ and for the data $(x, t_1, s)$ only; "in particular" and not "exactly" in the comment after Proposition 9.47.8; the wording on Lean and on (O2) to (O4) in Corollary 9.47.9; and the weaker claims on Proposition 9.6.13 and on `GeneratorStepSecondLevel` in Question 9.47.11 and The next step.
- The notes include two routine facts, the transfer of the valuation data by $\varphi^{-1}$ and the defect $q$ of $N_1^{1/q}/N_1$. We state them without numbers in the Setting. The second is Lemma 9.6.12, parts 1 to 3.
- Left out: a frame criterion for Question 9.47.11 through Proposition 9.32.14, which the notes label heuristic and do not use, and two remarks on Example 9.6.14 and Example 9.6.19, which the report classifies as commentary.
- The notes and the report include scripts that recheck the numbers of Theorem 9.47.7 and Example 9.47.10. No proof rests on them.
- The input of Theorem 9.47.4 is a Lean theorem of tamnd/singularity-lean#967. None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. The Frobenius reduction of Section 4.3 moves the base, and at the second level the moved base $N_1^{1/q}$ has the same defects as $N_1$. So no property of the base alone can be gained by the move. What changes is the relation of the base to $t_2$. After the Frobenius map, the reduction lives over the field $N_2' = h(k(x, t_1, t_2^q))$, and the step from $N_2'$ to $N_2$ is purely inseparable of degree $q$. The defect classes of $N_1$ survive inside $N_2$, and they bound the distances that the method of Section 4.3 needs. This is why (H2) fails. The same purely inseparable step is harmless for generators, because a $q$-th root of a generator generates. This is why the descent becomes a question on partners.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a henselization is a separable algebraic and immediate extension, and a finite extension of a henselian field is henselian, in Lemmas 9.47.1, 9.47.2, 9.47.3 and 9.47.12.
