---
title: "Density without outside input at the bases with deficit one"
nodes: []
sources: [EP, Lan02, Neu, Kuh-book, Kuh10, KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Density without outside input at the bases with deficit one

Section 9.102 reduced (SEP-NG)$_{\tau=1}$ to one density statement. Let $(x, t_1, t_2)$ be data of T5-R such that $\partial_1$ is not continuous. Then the field $A(U)$ of the elements of $F^h$ that are algebraic over $U = K_0(t_2)$ should be dense in $\hat F$. This is Proposition 9.55.7, part 2, and Corollary 9.102.26 shows that it is the same statement as the local statement (LOC*). Its earlier proof used [KT18, Lemma 2.4]. This section proves it with no outside input when the deficit $\delta(F)$ of Definition 9.78.1 is $1$. When $\partial_1$ is not continuous, the deficit is $1$ or $2$. At deficit two we show that the statement fails only through one explicit tower of purely inseparable steps. Section 9.104 shows that this tower occurs, so the statement is false at deficit two.

The idea is short. Let $L'$ be the closure of $A(U)$. It is complete, and it is separably closed in $\hat F$ (Lemma 9.102.20). Suppose that $L' \ne \hat F$. Then $t_1 \notin L'$, but $t_1$ is a limit of elements that are algebraic over $L'$. A Galois argument shows that $t_1$ is then a limit of elements that are purely inseparable over $L'$. So $t_1$ lies in the closed perfect hull $P(L')$ of Definition 9.80.1. At deficit one, the $p$-basis $(x, t_2)$ of $L'$ stays $p$-independent in $\hat F$. A bound on the coordinates over $\hat F^p$ then shows that $L'$ is closed under purely inseparable limits inside $\hat F$. So $t_1 \in L'$, and this is a contradiction.

We prove these things.

- The Galois step (Theorem 9.103.4). Let $L_0$ and $N$ be complete, let $t$ be a limit of elements algebraic over $L_0$, let $N$ be the closure of $L_0(t)$, and let $L_0$ be separably closed in $N$. Then $t \in P(L_0)$. The proof uses natural irrationalities, isometric extensions of automorphisms, and an elementary Ax lemma in characteristic $p$ (Lemma 9.103.3). It needs no transcendence and no finite $p$-degree.
- Purely inseparable limits (Propositions 9.103.6 and 9.103.7). Let $E \subseteq N$ be complete fields of finite $p$-degree with $E \cap N^p = E^p$. Then $N \cap P(E) = E$. This holds if a finite $p$-basis of $E$ stays $p$-independent in $N$.
- Density at deficit one (Theorem 9.103.10 and Corollary 9.103.11). If $F \subseteq \operatorname{cl}(t_2)$ and $(x, t_2)$ stays $p$-independent in $\hat F$, then $A(U)$ and $S_L$ are dense in $\hat F$. So Proposition 9.55.7, part 2, holds with no outside input when $\delta(F) = 1$. For data with $F \subseteq \operatorname{cl}(t_2)$, the only obstruction to the density of $A(U)$ is $t_1 \in P(L') \setminus L'$ (Corollary 9.103.13).
- Consequences (Part E). (SEP-NG) holds at each NG base with $\tau = 1$ and $\delta = 1$, so Question 9.99.18 has a positive answer at these bases (Corollary 9.103.14). (HR-R) holds at each datum of T5-R with $\tau = 1$ and $\delta = 1$ (Theorem 9.103.15). Corollary 9.101.7, part 2, holds with no outside input at $\delta = 1$, Proposition 9.101.21 holds with no outside input, and Theorem 9.103.10 replaces the external theorem of Remark 9.101.6 (Corollary 9.103.16). Proposition 9.80.6, part 3, holds with no outside input at $\delta = 1$ (Corollary 9.103.17).
- Deficit two (Part F). If $\partial_1$ is not continuous, $\delta(F) = 2$ and $A(U)$ is not dense, then $\hat F$ is the closure of an infinite tower of purely inseparable steps of degree $p$ over $L'$ (Theorem 9.103.19). If the density fails in both orders, the tower occurs in both orders (Corollary 9.103.20). Question 9.103.22 asks whether the tower occurs. Section 9.104 answers it: the swapped data of the field $F_\pi$ give the tower.

None of these results uses [KT18], FIN, [Du22], or the transcendence of $t_1$ over $L$.

### Setting

We keep the setting of Section 9.101. So we have data of T5-R (Definition 9.1.1, with $\lambda_2 < \infty$), $k$ is algebraically closed of characteristic $p > 0$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, the valuation has rank one, $F = K_0(t_1, t_2)$ is immediate over $K_0$, and $U = K_0(t_2)$. By Theorem 9.2.4, $m \ge 2$. We fix a big field $\mathbb{M}$ with its valuation $\nu$, as in Section 9.8. It is complete and algebraically closed, and it contains $\hat F$. Larger values mean closer. All closures are taken in $\mathbb{M}$. As in Section 9.102, henselizations and finite extensions are taken in the algebraic closure $\tilde\Omega$ of Section 9.99. We use the closures $\operatorname{cl}(S)$, the fields $L_u$ and the invariant $\tau(F)$ of Definition 9.8.1, and we put $L = L_{t_2}$. We put $N_2 = h(F)$, $N(U) = U^h$ and $A(U) = U^{ac} \cap F^h$, and we let $S_L$ be the set of elements of $\hat F$ that are separable algebraic over $L$. By Theorem 9.16.2, $A(U)$ is separable over $N(U)$, and $S_L = L \cdot A(U)$. The derivation $\partial_1$ of $F$ over $U$ has $\partial_1t_1 = 1$, and $\partial_2$ of $F$ over $K_0(t_1)$ has $\partial_2t_2 = 1$. The deficit is $\delta(F) = m + 2 - \log_p[\hat F : \hat F^p]$ (Definition 9.78.1).

We let $L'$ be the closure of $A(U)$. This is the notation of Part F of Section 9.102 for the data $(x, t_1, t_2)$. Section 9.80 uses the letter $L'$ for $L_{t_1}$. To avoid a clash, Remark 9.103.8 writes $L_{t_1}$.

Notation for a subfield $L_0$ of $\mathbb{M}$. We write $L_0^a$ for the algebraic closure of $L_0$ in $\mathbb{M}$, $L_0^s$ for its separable closure in $\mathbb{M}$, and $L_0^{1/p^\infty} = \bigcup_{n \ge 0}L_0^{1/p^n}$ for its perfect hull. We put $C(L_0) = \overline{L_0^a}$, the closure of $L_0^a$. If $L_0$ is complete, $P(L_0)$ is the closure of $L_0^{1/p^\infty}$ (Definition 9.80.1). The field $C(L_0)$ is not the field $\operatorname{cl}(S)$ of Definition 9.8.1, which is the closure of $K_0(S)^{ac}$. The *$p$-degree* of $L_0$ is $[L_0 : L_0^p]$. A finite set $b$ is *$p$-independent* in $L_0$ if the monomials $b^\mu$ with exponents $0 \le \mu_i < p$ are linearly independent over $L_0^p$. It is a *$p$-basis* of $L_0$ if also $L_0 = L_0^p(b)$.

We recall two facts from the Setting of Section 9.102.

- (P) Let $M/B$ be a finite extension of fields of characteristic $p$ with $[B : B^p]$ finite. Then $[M : M^p] = [B : B^p]$.
- (H) A henselian subfield $H$ of $\tilde\Omega$ contains $h(B)$ for each subfield $B \subseteq H$. A complete field of rank one is henselian, and a finite extension of it is complete [Kuh-book]. If $N$ is dense in $\hat N$ and $L_1 = N(w_1, \dots, w_r)$ is finite over $N$, then $\hat N(w_1, \dots, w_r)$ is the closure of $L_1$.

The statements HR, NG base and (SEP-NG) are those of Definition 9.99.1. (HR-R) for $F$ is the statement of Definition 9.24.17, part 4: each finite immediate extension of $N_2$ in $\tilde\Omega$ is HR.

### Part A. Two facts on complete fields and a bound for coordinates

The proofs below often pass from a dense subfield to its closure. Two facts make this possible. The first says that Frobenius keeps completeness. The second says that a finite dimensional subspace over a complete field is closed, so a finite spanning set of a field over its $p$-th powers still spans the closure.

**Lemma 9.103.1 (two facts on complete fields).**

1. (Fr) Let $L_0 \subseteq \mathbb{M}$ be a complete field. Then $L_0^p$ and $L_0^{1/p^j}$ for $j \ge 0$ are complete.
2. (CS) Let $K'$ be a complete subfield of $\mathbb{M}$, and let $W \subseteq \mathbb{M}$ be a finite dimensional $K'$-subspace. Then $W$ is closed in $\mathbb{M}$. Consequently, let $A$ be a subfield of $\mathbb{M}$ with $A = A^p(b_1, \dots, b_r)$. Then the closure $\bar A$ of $A$ satisfies $\bar A = \bar A^{\,p}(b_1, \dots, b_r)$.

Status: elementary and standard. It is a result of this project from the density note, checked by this project's referee report on the density note. Part 2 is the argument of Lemma 9.62.1, part 1.

This statement is not in Lean.

*Proof.* (1) In characteristic $p$ we have $y^p - z^p = (y - z)^p$, so $\nu(y^p - z^p) = p\,\nu(y - z)$. So the map $y \mapsto y^p$ is a bijection from $\mathbb{M}$ onto $\mathbb{M}$ that multiplies all distances by $p$. It maps Cauchy sequences to Cauchy sequences in both directions. Let $(z_n)$ be a Cauchy sequence in $L_0^p$, with $z_n = y_n^p$. Then $(y_n)$ is a Cauchy sequence in $L_0$, so it has a limit $y \in L_0$, and $z_n \to y^p \in L_0^p$. The same argument with the inverse map gives the claim for $L_0^{1/p}$, and induction gives it for $L_0^{1/p^j}$.

(2) Let $w_1, \dots, w_n$ be a basis of $W$ over $K'$. The function $\sum_ia_iw_i \mapsto \min_i\nu(a_i)$ and the restriction of $\nu$ to $W$ are two norms on $W$ over the complete field $K'$ of rank one. All norms on a finite dimensional space over such a field are equivalent [Neu, Chapter II, Proposition 4.9]. So there is a constant $C_0$ with $\min_i\nu(a_i) \ge \nu(\sum_ia_iw_i) - C_0$. Let $v_n = \sum_ia_{n,i}w_i$ be a sequence in $W$ with a limit $v \in \mathbb{M}$. Then $(v_n)$ is a Cauchy sequence, so each $(a_{n,i})_n$ is a Cauchy sequence in $K'$, with a limit $a_i \in K'$. So $v_n \to \sum_ia_iw_i$, and $v = \sum_ia_iw_i \in W$. So $W$ is closed.

For the consequence, put $W = \sum_\mu\bar A^{\,p}b^\mu$, the sum over the monomials $b^\mu$ with $0 \le \mu_i < p$. The field $\bar A$ is complete, so $\bar A^{\,p}$ is complete by part 1, and $W$ is a finite dimensional $\bar A^{\,p}$-subspace of $\mathbb{M}$. So $W$ is closed. Each element of $A = A^p(b)$ is a sum $\sum_\mu a_\mu^pb^\mu$ with $a_\mu \in A$, because $b_i^p \in A^p$. So $A \subseteq W$, and then $\bar A \subseteq W$. Also $W \subseteq \bar A$, since $\bar A$ is a field that contains $\bar A^{\,p}$ and $b$. So $\bar A = W = \bar A^{\,p}(b)$. $\square$

The next lemma turns a closed kernel into a bound. We use it for the coordinates of an element over the $p$-th powers.

**Lemma 9.103.2 (a closed kernel gives a bound).**

1. Let $K'$ be a complete subfield of $\mathbb{M}$, let $V \subseteq \mathbb{M}$ be a $K'$-subspace, and let $\pi : V \to K'$ be a nonzero $K'$-linear map whose kernel $H$ is closed in $V$. Then there is a real number $C$ with $\nu(\pi(w)) \ge \nu(w) - C$ for all $w \in V$.
2. Let $N \subseteq \mathbb{M}$ be a complete field of finite $p$-degree, let $(b_\alpha)$ be the monomial basis of $N$ over $N^p$ for a $p$-basis of $N$, with $b_0 = 1$, and let $\pi_\alpha : N \to N^p$ be the coordinate maps, so that $y = \sum_\alpha\pi_\alpha(y)b_\alpha$. Then there is a real number $C \ge 0$ with $\nu(\pi_\alpha(y)) \ge \nu(y) - C$ for all $\alpha$ and all $y \in N$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. The report notes that $V$ need not be complete, and that part 2 needs both the finite $p$-degree of $N$ and the completeness of $N^p$. It needs no outside input.

This statement is not in Lean.

*Proof.* (1) Choose $v \in V$ with $\pi(v) = 1$. Suppose that no such $C$ exists. Then for each $n$ there is $w_n \in V$ with $\nu(\pi(w_n)) < \nu(w_n) - n$. In particular $\pi(w_n) \ne 0$. Put $w'_n = w_n/\pi(w_n)$. Then $\pi(w'_n) = 1$ and $\nu(w'_n) = \nu(w_n) - \nu(\pi(w_n)) > n$. So $v - w'_n \in H$, and $v - w'_n \to v$. Since $H$ is closed in $V$, we get $v \in H$. This contradicts $\pi(v) = 1$.

(2) The map $\pi_\alpha$ is $N^p$-linear and nonzero, since $\pi_\alpha(b_\alpha) = 1$. Its kernel is the $N^p$-span of the monomials $b_\beta$ with $\beta \ne \alpha$. This span is finite dimensional, because $N$ has finite $p$-degree, and $N^p$ is complete by Lemma 9.103.1, part 1. So the kernel is closed by Lemma 9.103.1, part 2. Part 1 with $K' = N^p$ and $V = N$ gives a constant $C_\alpha$ for each $\alpha$. There are finitely many $\alpha$. Put $C = \max(0, \max_\alpha C_\alpha)$. $\square$

### Part B. The Galois step

Let $L_0$ be complete, and let $t$ be a limit of elements algebraic over $L_0$. We want to show that $t$ is a limit of elements purely inseparable over $L_0$, when $L_0$ is separably closed in the closure of $L_0(t)$. The Galois group of $L_0^a$ over $L_0$ then fixes $t$, in a sense that we make precise. So the approximants of $t$ have all their conjugates close to each other. The next lemma says that such an element is close to an element of the base, if the base is perfect. It is an elementary form of a lemma of Ax in characteristic $p$.

We use Hasse derivatives on a polynomial ring $K[X]$. For $r \ge 0$ the $r$-th Hasse derivative $D^{(r)}$ is the $K$-linear map with $D^{(r)}X^n = \binom{n}{r}X^{n-r}$. It maps $K[X]$ to $K[X]$. It satisfies the Leibniz rule $D^{(r)}(f_1 \cdots f_n) = \sum\prod_{i=1}^nD^{(r_i)}f_i$, where the sum runs over the tuples $(r_1, \dots, r_n)$ of integers $r_i \ge 0$ with $r_1 + \dots + r_n = r$.

**Lemma 9.103.3 (an Ax lemma in characteristic $p$).** Let $K \subseteq \mathbb{M}$ be a perfect field, let $c$ be a real number, and let $\alpha \in K^a$. Assume that each $K$-conjugate $\alpha_i$ of $\alpha$ satisfies $\nu(\alpha_i - \alpha) \ge c$. Then for each $\varepsilon > 0$ there is $a \in K$ with $\nu(\alpha - a) > c - \varepsilon$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses only that $K$ is perfect. It needs no completeness and no henselian property. The report notes that the loss $\varepsilon$ cannot be removed in general (Exercise 3). It needs no outside input.

This statement is not in Lean.

*Proof.* We use strong induction on $n = [K(\alpha) : K]$. Since $K$ is perfect, $\alpha$ is separable over $K$, and its minimal polynomial is $f = \prod_{i=1}^n(X - \alpha_i) \in K[X]$, with $\alpha_1 = \alpha$. Put $\delta_i = \alpha_i - \alpha$, so $\nu(\delta_i) \ge c$ and $\delta_1 = 0$. If $n = 1$, take $a = \alpha$. Let $n \ge 2$, and write $n = p^km$ with $k \ge 0$ and $p \nmid m$.

Case 1: $m \ge 2$. Put $s = p^k$, so $1 \le s < n$. We have $D^{(1)}(X - \alpha_i) = 1$ and $D^{(j)}(X - \alpha_i) = 0$ for $j \ge 2$. So in the Leibniz rule for $D^{(n - s)}f$ only the tuples with all $r_i \in \{0, 1\}$ give a nonzero term. Each such tuple has exactly $s$ entries $r_i = 0$. So
$$g := D^{(n - s)}f = \sum_{|S| = s}\prod_{i \in S}(X - \alpha_i),$$
where $S$ runs over the subsets of $\{1, \dots, n\}$ with $s$ elements. The polynomial $g$ lies in $K[X]$, and its leading coefficient is the number $\binom{n}{s}$ of these subsets. In base $p$, the number $s = p^k$ has the single digit $1$ in place $k$, and the digit of $n = p^km$ in place $k$ is the residue of $m$ modulo $p$. By the theorem of Lucas, $\binom{n}{s} \equiv m \not\equiv 0 \pmod p$. So $\binom{n}{s}$ is a unit of the prime field, and $h = \binom{n}{s}^{-1}g$ is a monic polynomial of degree $s$ in $K[X]$.

We substitute $X = \alpha + Y$. Then $X - \alpha_i = Y - \delta_i$, and
$$h(\alpha + Y) = Y^s + \sum_{j=1}^sc_jY^{s-j}, \qquad c_j = \binom{n}{s}^{-1}(-1)^j\sum_{|S| = s}e_j\big((\delta_i)_{i \in S}\big),$$
where $e_j$ is the $j$-th elementary symmetric function. Each $e_j((\delta_i)_{i \in S})$ is a sum of products of $j$ elements of value at least $c$. So $\nu(c_j) \ge jc$. Let $y$ be a root of $h(\alpha + Y)$, and suppose that $\nu(y) < c$. Then for $j \ge 1$ we have $\nu(c_jy^{s-j}) \ge jc + (s - j)\nu(y) > s\,\nu(y) = \nu(y^s)$. So $\nu(h(\alpha + y)) = \nu(y^s) < \infty$, and $h(\alpha + y) \ne 0$. This is a contradiction. So each root $\beta$ of $h$ satisfies $\nu(\beta - \alpha) \ge c$.

Fix one root $\beta$ of $h$. Then $\beta \in K^a$, and $[K(\beta) : K] \le s < n$. Each $K$-conjugate $\beta'$ of $\beta$ is a root of $h$, since $h \in K[X]$. So $\nu(\beta' - \beta) \ge \min(\nu(\beta' - \alpha), \nu(\alpha - \beta)) \ge c$. By the induction hypothesis there is $a \in K$ with $\nu(\beta - a) > c - \varepsilon$. Then $\nu(\alpha - a) \ge \min(\nu(\alpha - \beta), \nu(\beta - a)) > c - \varepsilon$.

Case 2: $m = 1$, so $n = p^k$ with $k \ge 1$. First we prove one step. Let $\gamma \in K^a$ be an element of degree $n$ over $K$ whose conjugates are $\gamma + \delta_1, \dots, \gamma + \delta_n$, and assume $\nu(\gamma) < c$. The norm $\prod_i(\gamma + \delta_i)$ lies in $K$. Since $K$ is perfect and $n$ is a power of $p$, its $n$-th root $a$ lies in $K$. Since $n$ is a power of $p$, $(\gamma - a)^n = \gamma^n - a^n$. Also
$$a^n = \prod_{i=1}^n(\gamma + \delta_i) = \gamma^n + \sum_{l=1}^ne_l(\delta_1, \dots, \delta_n)\gamma^{n-l}.$$
So $(\gamma - a)^n = -\sum_{l=1}^ne_l(\delta)\gamma^{n-l}$. The term with index $l$ has value at least $lc + (n - l)\nu(\gamma) = c + (n - 1)\nu(\gamma) + (l - 1)(c - \nu(\gamma))$, and this is at least $c + (n - 1)\nu(\gamma)$, since $c > \nu(\gamma)$. So $n\,\nu(\gamma - a) \ge c + (n - 1)\nu(\gamma)$, that is,
$$c - \nu(\gamma - a) \le \Big(1 - \frac{1}{n}\Big)\big(c - \nu(\gamma)\big).$$
The element $\gamma - a$ has degree $n$ over $K$, and its conjugates are $\gamma - a + \delta_i$, with the same differences $\delta_i$.

Now we iterate. Put $\gamma_0 = \alpha$. If $\nu(\gamma_r) \ge c$, we stop. Otherwise the step gives $a_r \in K$, and we put $\gamma_{r+1} = \gamma_r - a_r$. Each $\gamma_r$ has the form $\alpha - b_r$ with $b_r \in K$, so it satisfies the hypothesis of the step. If the process stops at $\gamma_r$, then $a = b_r$ has $\nu(\alpha - a) \ge c$. If it does not stop, then $0 < c - \nu(\gamma_r) \le (1 - 1/n)^r(c - \nu(\alpha))$, and this tends to $0$. In both cases some $a = b_r \in K$ has $\nu(\alpha - a) > c - \varepsilon$. $\square$

**Theorem 9.103.4 (the Galois step).** Let $L_0 \subseteq \mathbb{M}$ be a complete field, let $t \in C(L_0)$, and let $N$ be the closure of $L_0(t)$. Assume that each element of $N$ that is separable algebraic over $L_0$ lies in $L_0$, that is, $L_0^s \cap N = L_0$. Then $t \in P(L_0)$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses the completeness of $L_0$ and of $N$, only through the henselian property and the extension to the closure, and the hypothesis $L_0^s \cap N = L_0$. It does not use finite $p$-degree, the transcendence of $t$, or the data of T5-R. It needs no outside input beyond the standard facts cited in the proof.

This statement is not in Lean.

*Proof.* Step 1 (isometries). The fields $N$ and $L_0$ are complete of rank one, so they are henselian by (H). So the valuation of $N$ has a unique extension to $N^a$, and the valuation of $L_0$ has a unique extension to $L_0^a$ [EP]. Let $\tau$ be an automorphism of $N^a$ over $N$. Then $\nu \circ \tau$ is again a valuation of $N^a$ that extends $\nu$ on $N$, so $\nu \circ \tau = \nu$. So $\tau$ is an isometry. In the same way each automorphism of $L_0^a$ over $L_0$ is an isometry. An isometric automorphism of a subfield of $\mathbb{M}$ maps Cauchy sequences to Cauchy sequences. So it extends uniquely to a continuous automorphism of the closure of that subfield, and the extension is again an isometry. For $\sigma \in \operatorname{Aut}(L_0^a/L_0)$ we write $\hat\sigma$ for its extension to $C(L_0)$.

Step 2 ($\hat\sigma$ fixes $t$). Let $\sigma \in \operatorname{Aut}(L_0^a/L_0)$. The extension $L_0^s/L_0$ is Galois, and $L_0^s \cap N = L_0$. By the theorem on natural irrationalities [Lan02, Chapter VI, Theorem 1.12], which holds for infinite Galois extensions, $NL_0^s/N$ is Galois, and restriction is an isomorphism from $\operatorname{Gal}(NL_0^s/N)$ onto $\operatorname{Gal}(L_0^s/L_0)$. So some $\tau_0 \in \operatorname{Gal}(NL_0^s/N)$ agrees with $\sigma$ on $L_0^s$. Extend $\tau_0$ to an automorphism $\tau$ of $N^a$ over $N$. The field $L_0^a$ is the set of the elements of $N^a$ that are algebraic over $L_0$, and $\tau$ fixes $L_0$. So $\tau(L_0^a) = L_0^a$. The restrictions of $\tau$ and $\sigma$ to $L_0^a$ agree on $L_0^s$. They agree on all of $L_0^a$: for $y \in L_0^a$ some power $y^{p^e}$ lies in $L_0^s$, so $\tau(y)^{p^e} = \sigma(y)^{p^e}$, and Frobenius is injective. Let $\hat\tau$ be the continuous extension of $\tau$ to the closure of $N^a$. This closure contains $C(L_0)$ and $N$. On $C(L_0)$ the maps $\hat\tau$ and $\hat\sigma$ are continuous, and they agree on the dense subfield $L_0^a$. So $\hat\tau = \hat\sigma$ on $C(L_0)$. Also $\hat\tau$ is the identity on $N$, since $\tau$ is the identity on $N$. Since $t \in N \cap C(L_0)$, we get $\hat\sigma(t) = \hat\tau(t) = t$.

Step 3 (approximation). Let $\lambda$ be a real number. Since $t \in C(L_0)$, there is $\alpha \in L_0^a$ with $\nu(t - \alpha) \ge \lambda$. For each $\sigma \in \operatorname{Aut}(L_0^a/L_0)$, the map $\hat\sigma$ is an isometry that fixes $t$, so
$$\nu(\sigma\alpha - \alpha) \ge \min\big(\nu(\hat\sigma\alpha - \hat\sigma t), \nu(t - \alpha)\big) = \nu(t - \alpha) \ge \lambda.$$
Put $K = L_0^{1/p^\infty}$. It is perfect, and $K^a = L_0^a$. Each $K$-conjugate of $\alpha$ is the image of $\alpha$ under an automorphism of $L_0^a$ over $K$, and such an automorphism fixes $L_0$. So each $K$-conjugate $\alpha_i$ of $\alpha$ satisfies $\nu(\alpha_i - \alpha) \ge \lambda$. Lemma 9.103.3 with $c = \lambda$ and $\varepsilon = 1$ gives $a \in K$ with $\nu(\alpha - a) > \lambda - 1$. So $\nu(t - a) \ge \lambda - 1$. Since $\lambda$ is arbitrary, $t$ lies in the closure of $K$, which is $P(L_0)$. $\square$

**Remark 9.103.5 (on the Galois step).**

1. Theorem 9.103.4 does not need $t$ to be transcendental over $L_0$. If $t$ is algebraic over $L_0$ and $L_0^s \cap N = L_0$, then $t$ is purely inseparable over $L_0$, and the conclusion is clear.
2. The theorem is a converse of the P-obstruction of Proposition 9.80.6, part 1. There $t_1 \in P(L)$ and $t_1$ transcendental over $L$ force $S_L = L$. Here $L_0$ separably closed in $N$ forces $t \in P(L_0)$.
3. In the case of type 1 of [KT18, Lemma 2.4], the first step is a reduction to an element of the closed perfect hull. Theorem 9.103.4 is an elementary form of this step under the hypothesis $L_0^s \cap N = L_0$. We use nothing from [KT18].

Status: a remark written for this section from the density note. It is not used in the proofs.

This statement is not in Lean.

### Part C. Purely inseparable limits in complete fields of finite $p$-degree

Lemma 9.73.4, part 2, says that a finitely generated field $G$ of full $p$-degree has no purely inseparable elements in $\hat G \setminus G$. We now prove a form of this for complete fields, with the closed perfect hull $P(E)$ in place of $E^{1/p^\infty}$. The key point is a uniform bound: when we pass from $t^{p^j}$ to $t^{p^{j-1}}$, we lose at most a fixed amount $D$ of precision, and then we divide the precision by $p$. The losses add up to at most $D/(p - 1)$.

**Proposition 9.103.6 (purely inseparable limits).** Let $E \subseteq N$ be complete subfields of $\mathbb{M}$, both of finite $p$-degree, with $E \cap N^p = E^p$. Then $N \cap P(E) = E$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses the completeness of $E$ and of $N$, the finite $p$-degree of $E$ and of $N$, and $E \cap N^p = E^p$. It needs no outside input beyond the equivalence of norms.

This statement is not in Lean.

*Proof.* Let $(b_\alpha)$, $\pi_\alpha$ and $C$ be as in Lemma 9.103.2, part 2, for $N$. Since $E$ has finite $p$-degree, we can choose an $E^p$-subspace $V$ of $E$ with $E = E^p \oplus V$. It is finite dimensional over $E^p$. For $\alpha \ne 0$ the maps $\pi_\alpha$ are $N^p$-linear, so they are $E^p$-linear. The map $\Psi = (\pi_\alpha)_{\alpha \ne 0}$ is injective on $V$. Indeed, let $v \in V$ with $\pi_\alpha(v) = 0$ for all $\alpha \ne 0$. Then $v = \pi_0(v) \in N^p \cap E = E^p$, so $v \in V \cap E^p = 0$. So the function $v \mapsto \min_{\alpha \ne 0}\nu(\pi_\alpha(v))$ gives a norm on $V$ over $E^p$. The restriction of $\nu$ gives a second norm. The field $E^p$ is complete by Lemma 9.103.1, part 1, and $V$ is finite dimensional. So the two norms are equivalent [Neu, Chapter II, Proposition 4.9], and there is $C' \ge 0$ with $\nu(v) \ge \min_{\alpha \ne 0}\nu(\pi_\alpha(v)) - C'$ for all $v \in V$. Put $D = C + C'$.

The key step. Let $t \in N$, let $j \ge 1$, let $y \in E$, and let $\nu(t^{p^j} - y) \ge W$ for a real number $W$. Since $j \ge 1$, $t^{p^j} \in N^p$, so $\pi_\alpha(t^{p^j}) = 0$ for $\alpha \ne 0$. So for $\alpha \ne 0$,
$$\nu(\pi_\alpha(y)) = \nu(\pi_\alpha(y - t^{p^j})) \ge W - C.$$
Write $y = e + v$ with $e \in E^p$ and $v \in V$. For $\alpha \ne 0$ we have $\pi_\alpha(e) = 0$, so $\pi_\alpha(v) = \pi_\alpha(y)$. So $\nu(v) \ge W - C - C' = W - D$, and $\nu(t^{p^j} - e) \ge \min(\nu(t^{p^j} - y), \nu(v)) \ge W - D$. Write $e = w^p$ with $w \in E$. Then $(t^{p^{j-1}} - w)^p = t^{p^j} - e$, so
$$\nu(t^{p^{j-1}} - w) \ge \frac{W - D}{p}.$$

Now let $t \in N \cap P(E)$, and let $\lambda$ be a real number. Choose $e_0 \ge 0$ and $u \in E^{1/p^{e_0}}$ with $\nu(t - u) \ge \lambda$. Then $y = u^{p^{e_0}} \in E$, and $\nu(t^{p^{e_0}} - y) \ge p^{e_0}\lambda$. If $e_0 = 0$, then $y \in E$ and $\nu(t - y) \ge \lambda$. If $e_0 \ge 1$, put $W_{e_0} = p^{e_0}\lambda$ and $W_{j-1} = (W_j - D)/p$. Apply the key step $e_0$ times, with $j = e_0, e_0 - 1, \dots, 1$. This gives $w \in E$ with
$$\nu(t - w) \ge W_0 = \lambda - D\sum_{i=1}^{e_0}p^{-i} \ge \lambda - \frac{D}{p - 1}.$$
The bound does not depend on $e_0$. Since $\lambda$ is arbitrary, $t$ lies in the closure of $E$, which is $E$. So $N \cap P(E) \subseteq E$. The other inclusion is clear. $\square$

**Proposition 9.103.7 (a $p$-basis that stays independent).** Let $E \subseteq N$ be complete subfields of $\mathbb{M}$, and let $N$ have finite $p$-degree. Let $E$ have a finite $p$-basis $b$ that stays $p$-independent in $N$. Then $E \cap N^p = E^p$, and $N \cap P(E) = E$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It needs no outside input.

This statement is not in Lean.

*Proof.* Since $b$ is $p$-independent in $N$ and $N$ has finite $p$-degree, we can extend $b$ to a $p$-basis $b \cup b'$ of $N$. Let $y \in E \cap N^p$. Since $b$ is a $p$-basis of $E$, we can write $y = \sum_\mu e_\mu^pb^\mu$ with $e_\mu \in E$, over the monomials $b^\mu$ in $b$ with exponents below $p$. Each $e_\mu^p$ lies in $N^p$. So this is also the expansion of $y$ in the monomial basis of $N$ over $N^p$ for $b \cup b'$, with zero coefficients at the monomials that involve $b'$. Since $y \in N^p$, its expansion has only the coefficient at the monomial $1$. By uniqueness, $e_\mu = 0$ for $\mu \ne 0$. So $y = e_0^p \in E^p$. This proves $E \cap N^p = E^p$. The field $E$ has finite $p$-degree, since $b$ is finite. Proposition 9.103.6 gives $N \cap P(E) = E$. $\square$

We do not claim that the hypotheses of completeness or of finite $p$-degree can be dropped. The proof uses the finite $p$-degree of $N$ and the completeness of $N^p$ for the constant $C$, and the completeness and finite $p$-degree of $E$ for the constant $C'$ and for $\bar E = E$.

**Remark 9.103.8 (two checks).**

1. Let $s$ be transcendental over $k$, let $E = k((s))$ with the $s$-adic valuation inside a suitable $\mathbb{M}$, and let $t = \sum_{i \ge 1}s^{i + 1/p^i}$. Then $E$ is complete with the $p$-basis $\{s\}$, and $t \in P(E) \setminus E$. Let $N$ be the closure of $E(t)$. By Proposition 9.103.7, either $N$ has infinite $p$-degree, or $s \in N^p$.
2. Keep Setting 9.80.11, and write $L_{t_1}$ for the closure of $K_0(t_1)$ (Section 9.80 calls it $L'$). Then $t_1 \in \hat F_\pi^p(x)$. This is Theorem 9.80.13, part 3, without the hypothesis that $t_1$ and $t_2$ are algebraically independent over $K_0$.
3. In Setting 9.80.11 the following are equivalent: $t_1 \notin L_{t_1}^p(x)$; $t_2 \notin L_{t_1}$; $t_2$ is transcendental over $L_{t_1}$. This does not decide which case holds. So the sentence after Proposition 9.80.14 that the transcendence of $t_2$ is open was accurate when written. For $q_n = p$, Section 9.104 shows that $t_2$ is transcendental over $L_{t_1}$.

Status: a remark of this project from the density note, checked by this project's referee report on the density note. Parts 2 and 3 are in the form of its repair R2, which we apply: the transcendence of $t_2$ over $L_{t_1}$ comes from Proposition 9.80.14, part 2, and the $p$-basis of $L_{t_1}$ from Proposition 9.80.14, part 3. It needs no outside input.

This statement is not in Lean.

*Proof.* (1) The element $t$ is the limit of the partial sums $\sum_{i \le n}s^{i + 1/p^i}$, which lie in $E^{1/p^n}$. So $t \in P(E)$. The exponents $i + 1/p^i$ are not integers, so $t \notin E$. If $N$ has finite $p$-degree and $s \notin N^p$, then $\{s\}$ is a $p$-basis of $E$ that stays $p$-independent in $N$, and Proposition 9.103.7 gives $t \in N \cap P(E) = E$. This is false.

(2) Suppose that $t_1 \notin \hat F_\pi^p(x)$. Then $t_1 \notin L_{t_1}^p(x)$, since $L_{t_1} \subseteq \hat F_\pi$. By Proposition 9.80.14, part 3, $(x, t_1)$ is a $p$-basis of $L_{t_1}$. The elements $x$ are $p$-independent in $\hat F_\pi$ (Lemma 9.8.19), and $t_1 \notin \hat F_\pi^p(x)$, so $(x, t_1)$ stays $p$-independent in $\hat F_\pi$. By Proposition 9.80.14, part 2, $t_2$ is transcendental over $L_{t_1}$. Since $k = k^p$, we have $F_\pi = F_\pi^p(x, t_1, t_2)$, so $\hat F_\pi = \hat F_\pi^p(x, t_1, t_2)$ by Lemma 9.103.1, part 2. So $\hat F_\pi$ has finite $p$-degree. Proposition 9.103.7 with $E = L_{t_1}$ and $N = \hat F_\pi$ gives $\hat F_\pi \cap P(L_{t_1}) = L_{t_1}$. By Proposition 9.80.12, part 1, $t_2 \in P(L_{t_1})$. So $t_2 \in L_{t_1}$. This contradicts the transcendence of $t_2$ over $L_{t_1}$. So $t_1 \in \hat F_\pi^p(x)$. The argument did not use the algebraic independence of $t_1$ and $t_2$.

(3) If $t_1 \notin L_{t_1}^p(x)$, then $t_2$ is transcendental over $L_{t_1}$ by Proposition 9.80.14, part 2. If $t_2$ is transcendental over $L_{t_1}$, then $t_2 \notin L_{t_1}$. Let $t_1 \in L_{t_1}^p(x)$. Then $L_{t_1} = L_{t_1}^p(x)$ by Proposition 9.80.14, part 3, so $x$ is a $p$-basis of $L_{t_1}$, and it stays $p$-independent in $\hat F_\pi$ (Lemma 9.8.19). As in (2), $\hat F_\pi$ has finite $p$-degree, and Proposition 9.103.7 gives $t_2 \in \hat F_\pi \cap P(L_{t_1}) = L_{t_1}$. So $t_2 \notin L_{t_1}$ implies $t_1 \notin L_{t_1}^p(x)$. $\square$

### Part D. Density at deficit one

We return to the data of T5-R. First we compute a spanning set of $L'$ over $L'^p$. Then the Galois step and Proposition 9.103.7 give the density.

**Lemma 9.103.9 (the $p$-basis of $L'$).** Assume the data of T5-R. Then $L' = L'^p(x, t_2)$, and $[L' : L'^p] \in \{p^m, p^{m+1}\}$. Also $\hat F = \hat F^p(x, t_1, t_2)$, so $\hat F$ has finite $p$-degree.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses Theorem 9.16.2, part 1, and Lemma 9.8.19. It needs no outside input.

This statement is not in Lean.

*Proof.* By Theorem 9.16.2, part 1, $A(U)$ is separable algebraic over $N(U) = U^h$, and $U^h$ is separable algebraic over $U$. So each $a \in A(U)$ is separable algebraic over $U$. For such an element, $U(a) = U(a^p)$: the extension $U(a)/U(a^p)$ is separable, since $a$ is separable over $U$, and purely inseparable, since $a^p \in U(a^p)$, so it is trivial. Since $k = k^p$ and $k \subseteq A(U)$, we have $k \subseteq A(U)^p$, so $U = k(x, t_2) \subseteq A(U)^p(x, t_2)$. Also $a^p \in A(U)^p$. So $a \in U(a^p) \subseteq A(U)^p(x, t_2)$. Hence $A(U) = A(U)^p(x, t_2)$. Lemma 9.103.1, part 2, gives $L' = L'^p(x, t_2)$. So $[L' : L'^p] \le p^{m+1}$. The elements $x$ are $p$-independent in $L'$ (Lemma 9.8.19), so $[L' : L'^p] \ge p^m$. The degree is a power of $p$, and it is $p^m$ if $t_2 \in L'^p(x)$ and $p^{m+1}$ otherwise. In the same way $F = k(x, t_1, t_2) = F^p(x, t_1, t_2)$, and Lemma 9.103.1, part 2, gives $\hat F = \hat F^p(x, t_1, t_2)$. $\square$

**Theorem 9.103.10 (density when $(x, t_2)$ stays $p$-independent).** Assume the data of T5-R and $F \subseteq \operatorname{cl}(t_2)$, and let $(x, t_2)$ be $p$-independent in $\hat F$. Then $A(U)$ is dense in $\hat F$, and so is $S_L$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses Lemma 9.102.20, Theorem 9.103.4, Proposition 9.103.7, Lemma 9.103.9 and Theorem 9.16.2, part 2, with the status given there. It does not use the hypothesis that $\partial_1$ is not continuous, the transcendence of $t_1$ over $L$, FIN, [Du22] or [KT18]. It needs no outside input.

This statement is not in Lean.

*Proof.* Lemma 9.102.20 with $N' = N_2$ and $K_1 = U$ applies to $A = A_{N_2}(U) = A(U)$. It says that $L'$ is a complete field, that $L' \subseteq \hat F$, and that each element of $\hat F$ that is separable algebraic over $L'$ lies in $L'$. Since $F \subseteq \operatorname{cl}(t_2)$, the element $t_1$ is a limit of elements of $K_0(t_2)^{ac}$. Since $K_0(t_2) = U \subseteq A(U) \subseteq L'$, we have $K_0(t_2)^{ac} \subseteq L'^a$. So $t_1 \in C(L')$.

Suppose that $L' \ne \hat F$. Then $t_1 \notin L'$. Indeed, if $t_1 \in L'$, then $L'$ contains $K_0(t_1, t_2) = F$, and $L'$ is closed, so $L' \supseteq \hat F$. Let $N$ be the closure of $L'(t_1)$. It contains $F$ and lies in $\hat F$, so $N = \hat F$. So $L'^s \cap N = L'$. Theorem 9.103.4 with $L_0 = L'$ and $t = t_1$ gives $t_1 \in P(L')$.

By Lemma 9.103.9, $L' = L'^p(x, t_2)$. The pair $(x, t_2)$ is $p$-independent in $\hat F$, so it is $p$-independent in the subfield $L'$, since $L'^p \subseteq \hat F^p$. So $(x, t_2)$ is a finite $p$-basis of $L'$ that stays $p$-independent in $\hat F$. Also $\hat F$ has finite $p$-degree (Lemma 9.103.9). Proposition 9.103.7 with $E = L'$ and $N = \hat F$ gives $\hat F \cap P(L') = L'$. So $t_1 \in L'$. This is a contradiction. Hence $L' = \hat F$, that is, $A(U)$ is dense in $\hat F$. Since $A(U) \subseteq S_L$ (Theorem 9.16.2, part 2), $S_L$ is dense too. $\square$

The hypothesis that $\partial_1$ is not continuous is not used. It follows: under the hypotheses of Theorem 9.103.10, $A(U)$ is dense, so $\partial_1$ is not continuous by Proposition 9.55.7, part 1.

**Corollary 9.103.11 (Proposition 9.55.7, part 2, at deficit one).** Assume the data of T5-R, let $\partial_1$ be not continuous, and let $\delta(F) = 1$. Then $A(U)$ and $S_L$ are dense in $\hat F$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses Theorem 9.103.10, Theorem 9.12.2, part 3, and Lemma 9.101.4, with the status given there. It needs no outside input. So Proposition 9.55.7, part 2, needs no outside input when $\delta(F) = 1$. When $\delta(F) = 2$ it is false (Section 9.104).

This statement is not in Lean.

*Proof.* Since $\partial_1$ is not continuous, $F \subseteq \operatorname{cl}(t_2)$ by Theorem 9.12.2, part 3. By Lemma 9.101.4, $\delta(F) = 1$ means that $(x, t_2)$ stays $p$-independent in $\hat F$. Theorem 9.103.10 gives the claim. $\square$

**Remark 9.103.12 (which fields have deficit one).** Assume the data of T5-R with $\tau(F) = 1$ and $F \not\subseteq \operatorname{cl}(t_1)$. Then $\partial_1$ is not continuous and $\delta(F) = 1$. So Corollary 9.103.11 applies to them. In the other direction, $\delta(F) = 2$ and $\partial_1$ not continuous force bi-closed data on which $\partial_2$ is not continuous too (Corollary 9.103.20). On (O1-W, disc) this is Proposition 9.101.9, part 1.

Status: a remark of this project, from this project's referee report on the density note, as its repair R4, which we apply. It uses Theorem 9.12.2, parts 1 and 5, Theorem 9.93.7 and Lemma 9.11.11, part 1, with the status given there.

This statement is not in Lean.

*Proof.* Since $F \not\subseteq \operatorname{cl}(t_1)$, part 1 of Theorem 9.12.2 shows that $\partial_2$ is continuous. Since $\tau(F) = 1$, Theorem 9.93.7 shows that $\partial_1$ and $\partial_2$ are not both continuous. So $\partial_1$ is not continuous. Then Theorem 9.12.2, part 5, gives $[\hat F : \hat F^p] = p^{m+1}$, so $\delta(F) = 1$. $\square$

**Corollary 9.103.13 (the only obstruction to density).** Assume the data of T5-R and $F \subseteq \operatorname{cl}(t_2)$. Then $A(U)$ is not dense in $\hat F$ if and only if $t_1 \in P(L') \setminus L'$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses Theorem 9.103.4 and Lemma 9.102.20. It needs no outside input.

This statement is not in Lean.

*Proof.* Let $A(U)$ be not dense. Then $L' \ne \hat F$. As in the proof of Theorem 9.103.10, $t_1 \notin L'$, and Theorem 9.103.4 gives $t_1 \in P(L')$. Conversely, let $t_1 \notin L'$. Since $t_1 \in \hat F$, we get $L' \ne \hat F$, so $A(U)$ is not dense. $\square$

So the obstruction of Proposition 9.80.6, part 1, with $L'$ in place of $L$, is the only one. By Proposition 9.103.7, it cannot occur when a finite $p$-basis of $L'$ stays $p$-independent in $\hat F$.

### Part E. Consequences at deficit one

The density of Corollary 9.103.11 was the input that Section 9.102 first took from [KT18, Lemma 2.4], through Proposition 9.55.7, part 2. We now remove this input at $\delta = 1$. At $\delta = 2$ the input is false (Section 9.104). The deficit does not depend on the order of the coordinates, since it depends only on $\hat F$ and $m$ (Proposition 9.101.9, part 3).

**Corollary 9.103.14 ((SEP-NG) at the NG bases with $\tau = 1$ and $\delta = 1$).** Let $F' = k(x, s_1, s_2)$ be an NG base with $\tau(F') = 1$ and $\delta(F') = 1$, and put $N' = h(F')$.

1. In an order of the coordinates where the derivation of $F'$ over $K_0(s_2)$ is not continuous, $A_{N'}(s_2)$ is dense in $\hat F'$. Such an order exists. So case 1 of Theorem 9.102.25 holds, and the hypotheses of (LOC*) never hold for these data.
2. Each finite separable immediate extension of $N'$ in $\tilde\Omega$ is HR. So (SEP-NG) holds at $F'$.

In particular, Question 9.99.18 has a positive answer at each datum of T5-R with $\tau = 1$ of pure Type I and with $\delta = 1$. By Remark 9.103.12 this includes each NG base with $\tau = 1$ and $F' \not\subseteq \operatorname{cl}(s_1)$.

Status: a result of this project from the density note, checked by this project's referee report on the density note, with its repair R3, which we apply. It uses neither [KT18], nor (LOC), nor the external theorem of Remark 9.101.6. It is relative to Theorem 4.1.2, so to [Kuh10], through Theorem 9.102.3 in the last claim of Theorem 9.102.25, and to Theorem 9.11.3, through Corollary 9.11.6 in the proof of Theorem 9.102.17. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Definition 9.99.1, part 2, the data $(x, s_1, s_2)$ are data of T5-R. By Theorem 9.93.7, $\tau(F') = 1$ means that the derivation of $F'$ over $K_0(s_2)$ or the derivation of $F'$ over $K_0(s_1)$ is not continuous. If only the second one is not continuous, we swap $s_1$ and $s_2$. The swapped data are data of T5-R by the proof of Theorem 9.102.17, and $F'$, $N'$, $\tau$ and $\hat F'$ do not change. By Proposition 9.101.9, part 3, $\delta$ does not change either. So we may assume that the derivation $\partial_1$ of the data $(x, s_1, s_2)$ is not continuous.

(1) Corollary 9.103.11 for the data $(x, s_1, s_2)$ shows that $A_{N'}(s_2)$ is dense in $\hat F'$. This is case 1 of Theorem 9.102.25. The hypotheses of (LOC*) for the closure $\hat F'$ of $A_{N'}(s_2)$ ask that $s_1$ be transcendental over $\hat F'$, and this fails.

(2) The field $F'$ is an NG base with $\tau = 1$, and case 1 of Theorem 9.102.25 holds. The last claim of Theorem 9.102.25 says that each finite separable immediate extension of $N'$ in $\tilde\Omega$ is HR.

For the last sentence, Lemma 9.99.3, part 2, says that the NG bases with $\tau = 1$ are exactly the fields of pure Type I with $\tau = 1$. So Question 9.99.18 asks for (SEP-NG) at these bases, and part 2 answers it at the bases with $\delta = 1$. $\square$

The "equivalently" form of Question 9.99.18 asks for (HR-R) at all data of T5-R with $\tau = 1$. Theorem 9.99.7 does not give (HR-R) at one field from (SEP-NG) at that field alone, because its proof changes the base. The next theorem shows that the deficit does not change along the bases that the proof meets, when the target field is fixed.

**Theorem 9.103.15 ((HR-R) at deficit one).** Let $F$ be data of T5-R with $\tau(F) = 1$ and $\delta(F) = 1$. Then (HR-R) holds for $F$: each finite immediate extension $L_\star$ of $N_2 = h(F)$ in $\tilde\Omega$ is HR.

Status: a result of this project, from this project's referee report on the density note, as its repair R1 of a claim of the density note, which we apply. It uses neither [KT18], nor (LOC), nor the external theorem of Remark 9.101.6. It is relative to Corollary 9.103.14, so to Theorem 4.1.2 and to Theorem 9.11.3, and to the proof of Theorem 9.99.7 with the status of that theorem: Theorem 9.51.2 (so Section 9.10, which has had no outside reading, Theorem 4.1.2 and Theorem 3.57.5) and the other statements listed there. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Fix $L_\star$. Let $D(F)$ be as in the proof of Theorem 9.99.7: the set of the data $(x, s_1, s_2)$ of Target T5 for fields $F' = k(x, s_1, s_2) \subseteq \tilde\Omega$ such that $F$ is algebraic over $F'$. For $F' \in D(F)$ put $N' = h(F')$. By (T4) of Section 9.99, each $F' \in D(F)$ has $\tau(F') = 1$.

Step 1 (the deficit does not change). Let $F' \in D(F)$ with $N' \subseteq L_\star$ and $L_\star/N'$ finite. We show that $\delta(F') = 1$. The field $N'$ is algebraic over $F'$ and lies in the henselian field $\hat F'$ by (H), so the closure of $N'$ is $\hat F'$. Write $L_\star = N'(w_1, \dots, w_r)$. By (H), the closure $\hat L_\star$ of $L_\star$ is $\hat F'(w_1, \dots, w_r)$, a finite extension of $\hat F'$. In the same way, $L_\star$ is finite over $N_2$, and $\hat L_\star$ is a finite extension of $\hat F$. Since $F' = F'^p(x, s_1, s_2)$, Lemma 9.103.1, part 2, shows that $\hat F'$ has finite $p$-degree. So does $\hat F$, by Lemma 9.103.9. By (P), $[\hat F' : \hat F'^p] = [\hat L_\star : \hat L_\star^p] = [\hat F : \hat F^p]$. The number $m$ is the same for $F'$ and $F$. So $\delta(F') = \delta(F) = 1$.

Step 2 (the induction with $L_\star$ fixed). For $d \ge 1$ consider the claim:

P$_\star(d)$: for each $F' \in D(F)$ with $N' \subseteq L_\star$, $L_\star/N'$ finite, separable and immediate, and $[L_\star : N'] \le d$, the field $L_\star$ is HR.

P$_\star(1)$ holds, since then $L_\star = N' = h(k(x, s_1, s_2))$. Let $d \ge 2$, assume P$_\star(d - 1)$, and let $F'$ be as in P$_\star(d)$ with $[L_\star : N'] = d$. We follow the cases of the proof of Theorem 9.99.7 with $L = L_\star$. In Case A (one distance of $F'$ is infinite) and in Case B1 ((C) holds for $F'$), Theorem 9.51.2, part 3, says that $L_\star$ is HR. These cases have no condition on $\delta$. Case B2 does not occur, since $\tau(F') = 1$ (Remark 9.99.10, part 4). In Case B3, $F'$ is an NG base with $\tau(F') = 1$, and $\delta(F') = 1$ by Step 1. Choose a field $L_1$ with $N' \subsetneq L_1 \subseteq L_\star$ such that no field lies strictly between $N'$ and $L_1$. The extension $L_1/N'$ is finite, separable and immediate. By Corollary 9.103.14, part 2, $L_1$ is HR, so $L_1 = h(F'')$ with $F'' = k(x, s'_1, s'_2)$ for some $s'_1, s'_2 \in L_1$. As in the proof of Theorem 9.99.7, $F'' \in D(F)$. Also $h(F'') = L_1 \subseteq L_\star$, the extension $L_\star/L_1$ is finite, separable and immediate, and $[L_\star : L_1] < d$. By P$_\star(d - 1)$ for $F''$, the field $L_\star$ is HR. This proves P$_\star(d)$ for all $d$.

Step 3 (the end). By Proposition 9.24.31 there are $s_1, s_2 \in L_\star$ such that $(x, s_1, s_2)$ are data of Target T5 for $F' = k(x, s_1, s_2)$, $N' = h(F') \subseteq L_\star$, and $L_\star/N'$ is finite, separable and immediate. The field $F$ lies in $L_\star$, and $L_\star$ is algebraic over $F'$, so $F' \in D(F)$. P$_\star([L_\star : N'])$ says that $L_\star$ is HR. $\square$

So (HR-R) holds at each datum of T5-R with $\tau = 1$ and $\delta = 1$, whether it is an NG base or not. (HR-R) for all data of T5-R with $\tau = 1$, and so Question 9.99.18 in its "equivalently" form, stays open at $\delta = 2$.

**Corollary 9.103.16 (consequences in Section 9.101).**

1. Let $F$ lie in (O1-W, disc) with $\delta(F) = 1$. Then $A(U)$ and $S_L$ are dense in $\hat F$, and FIN fails at $U$. This holds on Q3. So Corollary 9.101.7, part 2, holds with no outside input on the fields of (O1-W, disc) with $\delta = 1$, and in particular on Q3.
2. Proposition 9.101.21 holds with no outside input: for each field of Q3$^\infty$, the weak constants grow along the tower.
3. The separable density theorem of Remark 9.101.6 follows from Theorem 9.103.10, and its transcendence hypothesis is not needed. Precisely, assume the data of T5-R, let a $p$-basis of $L$ stay $p$-independent in $\hat F$, and let $t_1 \in \operatorname{cl}(t_2)$. Then $A(U)$ and $S_L$ are dense in $\hat F$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. Parts 1 and 2 have the status of Corollary 9.103.11, together with Corollary 9.101.7, part 1, and Theorem 9.16.2, part 1. Part 3 has the status of Theorem 9.103.10 and Lemma 9.101.3. None of the parts uses [KT18], [Du22] or the external theorem of Remark 9.101.6.

This statement is not in Lean.

*Proof.* (1) On (O1-W, disc), $\partial_1$ is not continuous by definition. Corollary 9.103.11 gives the density of $A(U)$ and of $S_L$. The element $t_1$ is transcendental over $L$ by (F1) of Section 9.101. Corollary 9.101.7, part 1, which needs no outside input, then shows that FIN fails at $U$. On Q3 we have $\delta(F) = 1$ by (F4) of Section 9.101.

(2) The proof of Proposition 9.101.21 uses only the density of $A(U)$, which it takes from Corollary 9.101.7, part 2, and Theorem 9.16.2, part 1. Each field of Q3$^\infty$ lies in Q3 (Definition 9.101.1, part 3). So part 1 gives the density with no outside input.

(3) By Lemma 9.101.3, $(x, t_2)$ is a $p$-basis of $L$ and $[L : L^p] = p^{m+1}$. So each $p$-basis $b$ of $L$ has $m + 1$ elements. Since $L = L^p(b)$ and $L^p \subseteq \hat F^p$, the field $\hat F^p(b)$ is the field $\hat F^p(L)$, and this field does not depend on $b$. The set $b$ stays $p$-independent in $\hat F$ if and only if $[\hat F^p(b) : \hat F^p] = p^{m+1}$. So one $p$-basis of $L$ stays $p$-independent in $\hat F$ if and only if $[\hat F^p(L) : \hat F^p] = p^{m+1}$, if and only if $(x, t_2)$ stays $p$-independent in $\hat F$. Also $t_1 \in \operatorname{cl}(t_2)$ is the same as $F \subseteq \operatorname{cl}(t_2)$, since $\operatorname{cl}(t_2)$ is a closed field that contains $K_0(t_2)$. Theorem 9.103.10 gives the claim. $\square$

**Corollary 9.103.17 (two consequences for the continuity of the derivations).**

1. Assume the data of T5-R, and let $t_1 \in P(L)$ be transcendental over $L$. Then $t_2 \in \hat F^p(x)$. If also $\partial_1$ is not continuous, then $\delta(F) = 2$. So under the hypotheses of Proposition 9.80.6, $\delta(F) = 1$ implies that $\partial_1$ is continuous. That is, Proposition 9.80.6, part 3, holds with no outside input when $\delta(F) = 1$.
2. Assume the data of T5-R, let $F \subseteq \operatorname{cl}(t_2)$, and let $\partial_1$ be continuous. This holds on (O1-W, cont). Then $t_2 \in \hat F^p(x)$, $(x, t_1)$ is a $p$-basis of $\hat F$, $[\hat F : \hat F^p] = p^{m+1}$, and $\partial_2$ is not continuous.

Status: a result of this project from the density note, checked by this project's referee report on the density note. Part 1 uses Proposition 9.103.7, Lemma 9.101.3, Lemma 9.103.9, Lemma 9.11.11, part 1, and Proposition 9.101.9, part 2. Part 2 uses Theorem 9.103.10, Proposition 9.55.7, part 1, Lemma 9.11.11, part 1, and Lemma 9.103.9. It needs no outside input. At $\delta = 2$, the earlier proof of Proposition 9.80.6, part 3, used the direction of [KT18, Lemma 2.4](b) that Section 9.104 refutes, and Section 9.104 shows that it is false there.

This statement is not in Lean.

*Proof.* (1) Suppose that $t_2 \notin \hat F^p(x)$. The elements $x$ are $p$-independent in $\hat F$ (Lemma 9.8.19), so $(x, t_2)$ is $p$-independent in $\hat F$. By Lemma 9.101.3, $(x, t_2)$ is a $p$-basis of $L$. The field $L$ is complete, and $\hat F$ has finite $p$-degree (Lemma 9.103.9). Proposition 9.103.7 with $E = L$ and $N = \hat F$ gives $\hat F \cap P(L) = L$. So $t_1 \in L$, against the transcendence of $t_1$ over $L$. So $t_2 \in \hat F^p(x)$. If also $\partial_1$ is not continuous, then $t_1 \in \hat F^p(x, t_2) = \hat F^p(x)$ by Lemma 9.11.11, part 1. So $\hat F = \hat F^p(x, t_1, t_2) = \hat F^p(x)$, and $\delta(F) = 2$ by Proposition 9.101.9, part 2.

(2) Suppose that $t_2 \notin \hat F^p(x)$. Then $(x, t_2)$ is $p$-independent in $\hat F$, as in (1), and Theorem 9.103.10 shows that $A(U)$ is dense. Then $\partial_1$ is not continuous by Proposition 9.55.7, part 1. This is false. So $t_2 \in \hat F^p(x)$. Since $\partial_1$ is continuous, $t_1 \notin \hat F^p(x, t_2) = \hat F^p(x)$ by Lemma 9.11.11, part 1. So $(x, t_1)$ is $p$-independent in $\hat F$. By Lemma 9.103.9, $\hat F = \hat F^p(x, t_1, t_2) = \hat F^p(x, t_1)$. So $(x, t_1)$ is a $p$-basis of $\hat F$, and $[\hat F : \hat F^p] = p^{m+1}$. Finally $t_2 \in \hat F^p(x) \subseteq \hat F^p(x, t_1)$, so $\partial_2$ is not continuous by Lemma 9.11.11, part 1. On (O1-W, cont), $F \subseteq \operatorname{cl}(t_2)$ by the definition of (O1) in Section 9.13, and $\partial_1$ is continuous by definition. $\square$

Part 2 agrees with (F5) of Section 9.101, which says that (O1-W, cont) lies in (O1-bi, disc). It adds the exact $p$-degree. Part 1 agrees with Remark 9.103.8, part 2, in the swapped order.

### Part F. Deficit two: one exceptional tower

At $\delta = 2$ the method of Part D stops at one point. Proposition 9.103.6 needs a complete field $E$ with $E \cap \hat F^p = E^p$. We show that this fails for every field in a natural tower over $L'$, and that the failure forces a very rigid structure. In this part we assume the data of T5-R, $\partial_1$ not continuous and $\delta(F) = 2$. So $[\hat F : \hat F^p] = p^m$, and $\hat F = \hat F^p(x)$ (Proposition 9.101.9, part 2). We put $N = \hat F$ and, for $j \ge 0$,
$$F_j = N \cap L'^{1/p^j}.$$

**Lemma 9.103.18 (the fields $F_j$).** Assume the data of T5-R, and define $N$ and $F_j$ as above. Then for each $j \ge 0$:

1. $F_j$ is complete, $L' = F_0 \subseteq F_1 \subseteq \dots$, and $F_j$ is purely inseparable over $L'$ of exponent at most $j$.
2. $F_j$ is finite over $L'$, and $[F_j : F_j^p] = [L' : L'^p]$.
3. $P(F_j) = P(L')$.
4. $F_j \cap N^p = F_{j+1}^p$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses Lemma 9.102.20, Lemma 9.103.1, Lemma 9.103.9 and (P). It needs no outside input.

This statement is not in Lean.

*Proof.* (1) The field $L'$ is complete by Lemma 9.102.20. So $L'^{1/p^j}$ is complete by Lemma 9.103.1, part 1, and it is closed in $\mathbb{M}$. The field $N$ is closed too. So $F_j$ is a closed subfield of the complete field $\mathbb{M}$, and it is complete. We have $L' \subseteq N$ and $L'^{1/p^j} \subseteq L'^{1/p^{j+1}}$, so $L' = F_0 \subseteq F_j \subseteq F_{j+1}$. Each $y \in F_j$ has $y^{p^j} \in L'$.

(2) The map $y \mapsto y^{p^j}$ is an isomorphism from $L'^{1/p^j}$ onto $L'$ that maps $L'$ onto $L'^{p^j}$. So $[L'^{1/p^j} : L'] = [L' : L'^{p^j}] = [L' : L'^p]^j$, and this is finite by Lemma 9.103.9. So $F_j$ is finite over $L'$, and (P) gives $[F_j : F_j^p] = [L' : L'^p]$.

(3) Since $L' \subseteq F_j \subseteq L'^{1/p^j}$, we have $F_j^{1/p^\infty} = L'^{1/p^\infty}$. So the closures agree.

(4) Let $z \in F_{j+1}$. Then $z^p \in N^p$, and $z^p \in N \cap L'^{1/p^j} = F_j$. Conversely, let $y \in F_j \cap N^p$, so $y = z^p$ with $z \in N$. Then $z^{p^{j+1}} = y^{p^j} \in L'$, so $z \in N \cap L'^{1/p^{j+1}} = F_{j+1}$. $\square$

**Theorem 9.103.19 (the exceptional tower at deficit two).** Assume the data of T5-R, let $\partial_1$ be not continuous, let $\delta(F) = 2$, and suppose that $A(U)$ is not dense in $\hat F$. Then all of the following hold.

1. $t_1 \in P(L') \setminus L'$, and $t_1$ is transcendental over $L'$.
2. $t_2 \notin L'^p(x)$. So $(x, t_2)$ is a $p$-basis of $L'$, and $[L' : L'^p] = p^{m+1}$.
3. For every $j \ge 0$: $F_j \cap N^p \ne F_j^p$, $F_j = F_{j+1}^p(x)$, and $[F_{j+1} : F_j] = p$. So $F_\infty = \bigcup_jF_j$ is an infinite purely inseparable extension of $L'$.
4. $\hat F$ is the closure of $F_\infty$. In particular $\hat F \subseteq P(L')$, and $x$ is a $p$-basis of the closure of $F_\infty$.

Status: a result of this project from the density note, checked by this project's referee report on the density note. It uses Propositions 9.103.6 and 9.103.7, Corollary 9.103.13, Lemma 9.103.18, and Steps 1 and 3 of the proof of Theorem 9.102.25, with the status given there. It needs no outside input. It describes the only possible counterexample to Proposition 9.55.7, part 2. It does not claim that such a counterexample exists. Section 9.104 gives one: the field $F_\pi$ with $q_n = p$, in the order $(t_2, t_1)$.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.12.2, part 3, $F \subseteq \operatorname{cl}(t_2)$. Corollary 9.103.13 gives $t_1 \in P(L') \setminus L'$. Step 3 of the proof of Theorem 9.102.25, for the data $(x, t_1, t_2)$, shows that $t_1$ is transcendental over $L'$.

Step a (no $F_j$ is closed under $p$-th roots in $N$). Suppose that $F_j \cap N^p = F_j^p$ for some $j \ge 0$. The fields $F_j$ and $N$ are complete of finite $p$-degree, by Lemma 9.103.18 and Lemma 9.103.9. Proposition 9.103.6 with $E = F_j$ gives $N \cap P(F_j) = F_j$. Since $P(F_j) = P(L')$ by Lemma 9.103.18, part 3, we get $t_1 \in F_j$. So $t_1^{p^j} \in L'$. If $j = 0$, this says $t_1 \in L'$. If $j \ge 1$, Step 1 of the proof of Theorem 9.102.25 shows that $t_1$ lies in the closure $C_j$ of $L(t_1^{p^j})$. The field $L'$ is closed, and it contains $L$, since it contains $K_0(t_2)$. It also contains $t_1^{p^j}$. So $C_j \subseteq L'$, and $t_1 \in L'$. In both cases this contradicts (1).

(2) Suppose that $t_2 \in L'^p(x)$. By Lemma 9.103.9, $L' = L'^p(x, t_2) = L'^p(x)$. So $x$ is a finite $p$-basis of $L'$, since $x$ is $p$-independent in $L'$ (Lemma 9.8.19). It stays $p$-independent in $N$ (Lemma 9.8.19). Proposition 9.103.7 gives $L' \cap N^p = L'^p$. This contradicts Step a with $j = 0$. So $t_2 \notin L'^p(x)$, and Lemma 9.103.9 gives the rest.

(3) Fix $j \ge 0$. By (2) and Lemma 9.103.18, part 2, $[F_j : F_j^p] = p^{m+1}$. The field $F_j \cap N^p$ lies between $F_j^p$ and $F_j$. So $[F_j : F_j \cap N^p]$ divides $p^{m+1}$, and it is a power of $p$. It is less than $p^{m+1}$ by Step a. The elements $x$ lie in $F_j$, and $x_i^p \in F_j \cap N^p$. The monomials $x^\mu$ with $0 \le \mu_i < p$ are linearly independent over $N^p$ (Lemma 9.8.19), so they are linearly independent over $F_j \cap N^p$. So the field $(F_j \cap N^p)(x)$ has degree $p^m$ over $F_j \cap N^p$, and $[F_j : F_j \cap N^p] \ge p^m$. Hence $[F_j : F_j \cap N^p] = p^m$, and $F_j = (F_j \cap N^p)(x)$. By Lemma 9.103.18, part 4, $F_j = F_{j+1}^p(x)$. The monomials in $x$ are linearly independent over $F_{j+1}^p \subseteq N^p$, so $[F_j : F_{j+1}^p] = p^m$. Then
$$p^{m+1} = [F_{j+1} : F_{j+1}^p] = [F_{j+1} : F_j]\,[F_j : F_{j+1}^p] = [F_{j+1} : F_j]\,p^m,$$
so $[F_{j+1} : F_j] = p$.

(4) By (3), each element of $F_j$ lies in $F_{j+1}^p(x) \subseteq F_\infty^p(x)$. So $F_\infty = F_\infty^p(x)$. Let $E'$ be the closure of $F_\infty$. By Lemma 9.103.1, part 2, $E' = E'^p(x)$. The field $E'$ is complete, it lies in $N$, and $x$ is $p$-independent in $N$, so in $E'$. So $x$ is a finite $p$-basis of $E'$ that stays $p$-independent in $N$. Proposition 9.103.7 gives $N \cap P(E') = E'$. Since $L' \subseteq E'$, we have $t_1 \in P(L') \subseteq P(E')$, so $t_1 \in E'$. Also $K_0(t_2) \subseteq L' \subseteq E'$. So $E'$ contains $F$, and it is closed, so it contains $\hat F = N$. Hence $E' = \hat F$. Finally $F_\infty \subseteq L'^{1/p^\infty}$, so $\hat F \subseteq P(L')$. $\square$

**Corollary 9.103.20 (both orders at deficit two).** Assume the data of T5-R, let $\partial_1$ be not continuous, and let $\delta(F) = 2$.

1. Then $\partial_2$ is not continuous, and the data are bi-closed: $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$.
2. If $A(U)$ is not dense in $\hat F$, then the swapped data $(x, t_2, t_1)$ are data of T5-R, with the same $\hat F$ and $\delta = 2$, and with a derivation $\partial_1$ that is not continuous. So Theorem 9.103.19 applies in both orders whenever the density fails in both orders.
3. Let $F' = k(x, s_1, s_2)$ be an NG base with $\tau(F') = 1$ and $\delta(F') = 2$. If the field of the elements of $h(F')$ that are algebraic over $K_0(s_b)$ is dense in $\hat F'$ for one $b \in \{1, 2\}$, then (SEP-NG) holds at $F'$. So (SEP-NG) can fail at $F'$ only if (1) to (4) of Theorem 9.103.19 hold in both orders, and $F'$ is not in the Krasner class of Proposition 9.102.24. The same holds for each NG base $F''$ with $\tau(F'') = 1$ and $h(F'') = h(F')$.

Status: a result of this project from the density note, checked by this project's referee report on the density note, with its repair R4, which we apply: part 2 states why the swapped data are data of T5-R. Parts 1 and 2 need no outside input. Part 3 is relative to Theorem 4.1.2, so to [Kuh10], through Theorem 9.102.3, and to Theorem 9.11.3, through Corollary 9.11.6 in the proof of Theorem 9.102.17.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.101.4, $t_2 \in \hat F^p(x) \subseteq \hat F^p(x, t_1)$. So $\partial_2$ is not continuous by Lemma 9.11.11, part 1. By Theorem 9.12.2, part 3, applied to $i = 1$ and to $i = 2$, $F \subseteq \operatorname{cl}(t_2)$ and $F \subseteq \operatorname{cl}(t_1)$.

(2) Let $A(U)$ be not dense. By Theorem 9.103.19, part 1, $t_1 \notin L'$. Since $L \subseteq L'$, $t_1 \notin L$, so $\operatorname{dist}(t_1, K_0(t_2)) < \infty$. As in the proof of Theorem 9.102.17, the swapped data are data of Target T5, because all the fields lie in the immediate extension $F$ of $K_0$, and the distance that Definition 9.1.1 asks to be finite is now $\operatorname{dist}(t_1, K_0(t_2))$. So they are data of T5-R. They have the same $F$ and $\hat F$, so the same $\delta$ (Proposition 9.101.9, part 3). Their derivation $\partial_1$ is our $\partial_2$, which is not continuous by (1).

(3) By the proof of Theorem 9.102.17, $\operatorname{dist}(s_1, K_0) < \infty$ and $\operatorname{dist}(s_2, K_0) < \infty$, and the swapped data are data of T5-R. If the field of the elements of $h(F')$ algebraic over $K_0(s_b)$ is dense, Corollary 9.102.22 gives condition (ii) of Theorem 9.102.3 with $i = b$ for each finite separable immediate extension of $h(F')$, and condition (i) holds. So each such extension is HR. By part 1, applied in the order where $\partial_1$ is not continuous, and by part 2, the density fails in an order only if Theorem 9.103.19 applies in that order. On the Krasner class the density holds by Proposition 9.102.24. The last sentence holds because (SEP-NG) at $F''$ is a statement about the extensions of $h(F'') = h(F')$. $\square$

**Remark 9.103.21 (the deficit is an invariant, and a partial form of (LOC)).**

1. The deficit depends only on the base. Let $F''$ be data of Target T5 with $h(F'') = h(F')$. Then $\hat F'' = \hat F'$, so $\delta(F'') = \delta(F')$ (Proposition 9.101.9, part 3). So no change of presentation moves a base with $\delta = 2$ to $\delta = 1$. At $\delta = 1$ a change of presentation is not needed (Corollary 9.103.14). At $\delta = 2$ it can help only if it reaches the Krasner class, or a presentation in which the tower of Theorem 9.103.19 does not occur. The tower depends on the presentation, since $L'$ does. Whether a change of presentation can reach the Krasner class is Question 9.102.35. Step 1 of the proof of Theorem 9.103.15 shows that the deficit does not change along the reduction of Theorem 9.99.7 either.
2. (LOC) in general is not proved. Theorem 9.103.4 and Proposition 9.103.6 give only this partial form. Let $L_0 \supseteq K_0$ be a complete subfield of $\mathbb{M}$, let $t \in C(L_0) \setminus L_0$, let $N$ be the closure of $L_0(t)$, and let $L_0$ be separably closed in $N$. Then $t \in P(L_0)$. If also $L_0$ and $N$ have finite $p$-degree and $L_0 \cap N^p = L_0^p$, then no such $t$ exists, since $N \cap P(L_0) = L_0$. So (LOC) holds for these data, because its hypotheses never hold. (LOC) for $t \notin C(L_0)$, or with $L_0 \cap N^p \ne L_0^p$, is not treated.

Status: a remark of this project from the density note, checked by this project's referee report on the density note. It needs no outside input. Section 9.104 shows that (LOC) is false in general, so part 2 gives a class of data where it holds, not a step toward a proof of it.

This statement is not in Lean.

**Question 9.103.22 (the exceptional tower).** Are there data of T5-R with $\partial_1$ not continuous, $\delta(F) = 2$, and $A(U)$ not dense in $\hat F$? Equivalently, are there data of T5-R with $\partial_1$ not continuous and $\delta(F) = 2$ for which (1) to (4) of Theorem 9.103.19 hold? By Corollary 9.103.20, part 3, for (SEP-NG) it is enough to exclude the case where (1) to (4) hold in both orders.

Status: answered. A question of this project from the density note, checked by this project's referee report on the density note. The answer is yes: the field $F_\pi$ of Setting 9.80.11 with $q_n = p$, in the order $(t_2, t_1)$, has $\partial_1$ not continuous, $\delta = 2$, and $A(U)$ not dense (Section 9.104). So Proposition 9.55.7, part 2, is false at $\delta = 2$, and a negative answer cannot occur. Also $\delta = 2$ does occur at these data, so the question cannot be closed by excluding $\delta = 2$. On (O1-bi, disc) the question is Question 9.101.10, which stays open, since it is not known whether $F_\pi$ lies in (O). Status note (Section 9.112): the exceptional tower is no obstruction to (SEP-NG). In the tower case $\hat F \subseteq P(L')$, and this perfect density is enough for the descent (Lemma 9.112.3 and Theorem 9.112.9).

This statement is not in Lean.

In the exceptional case, $\hat F \subseteq P(L')$, and $\hat F$ is the closure of $L'(t_1)$ with $t_1$ transcendental over $L'$. Section 9.104 shows that such a tower $F_j = F_{j+1}^p(x)$ of steps of degree $p$ can be topologically generated over $L'$ by one element $t_1$ that lies in the closure of $L(t_1^p)$.

### What stays open

1. The NG bases with $\tau = 1$ and $\delta = 2$ outside the Krasner class, where (SEP-NG) can fail only if the exceptional tower occurs in both orders (Corollary 9.103.20, part 3). The tower itself occurs (Section 9.104), so Proposition 9.55.7, part 2, and (LOC*) are false. One order is not enough for a failure of (SEP-NG): for $p \ge 3$ the field $F_\pi$ has the tower in the order $(t_2, t_1)$, but it lies in the Krasner class (Proposition 9.80.15, parts 2 and 3, and Corollary 9.80.16, part 4), so (SEP-NG) holds at it (Proposition 9.102.24). For $p = 2$ it is open whether $F_\pi$ has the tower in both orders (Question 9.80.18). Status note: for each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$, $A(U)$ is dense in the order $(t_1, t_2)$, and (SEP-NG) holds at $F_\pi$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, parts 1 and 3). For every admissible choice, $S_L$ is dense in $\hat F_\pi$ (Corollary 9.107.55, part 1). Status note (Section 9.112): closed. (SEP-NG) holds at these bases too, in one order or both (Theorem 9.112.9).
2. Whether $\delta = 2$ occurs at all on (O1-bi, disc) (Question 9.101.10).
3. (HR-R) for all data of T5-R with $\tau = 1$, and Question 9.99.18 in its "equivalently" form, at the data with $\delta = 2$. Status note (Section 9.112): closed by Corollary 9.112.11.
4. The data where (LOC) holds. (LOC) is false in general (Section 9.104), and Remark 9.103.21, part 2, gives one class where it holds.
5. Whether $F_{ex}^h$ has a proper finite separable immediate extension (Question 9.102.32).
6. (SEP-NG)$_{\tau=2}$ and (SEP). This section gives nothing there.
7. An outside reading of Theorem 4.1.2, of Section 9.10, and of the handbook results that the proofs here use (Theorem 9.12.2, Theorem 9.16.2 and Lemma 9.102.20).
8. The Lean form of this section.

### Exercises

1. Let $L_0 \subseteq \mathbb{M}$ be complete, and let $j \ge 1$. Show that $L_0^{1/p^j}$ is closed in $\mathbb{M}$. *Hint:* Lemma 9.103.1, part 1, and a complete subset of a metric space is closed.
2. Let $K$ be a field of characteristic $p$, and let $n = p^km$ with $p \nmid m$ and $m \ge 2$. Show directly that $\binom{n}{p^k} \equiv m \pmod p$. *Hint:* compare the coefficients of $X^{p^k}$ in $(1 + X)^n = (1 + X^{p^k})^m$ in $\mathbb{F}_p[X]$.
3. Let $K$ be the perfect hull of $k(t)$ inside the Hahn field $k((t^{\mathbb{Q}}))$, with the $t$-adic valuation. Let $\alpha = \sum_{i \ge 1}t^{-1/p^i}$. Show that $\alpha^p - \alpha = t^{-1}$, that the conjugates of $\alpha$ over $K$ are $\alpha + c$ with $c \in \mathbb{F}_p$, and that $\nu(\alpha - a) < 0$ for each $a \in K$. So Lemma 9.103.3 holds with $c = 0$ but not with $\varepsilon = 0$. *Hint:* each $a \in K$ lies in $k(t^{1/p^e})$ for some $e$, so in the Laurent series field $k((t^{1/p^e}))$, whose exponents lie in $p^{-e}\mathbb{Z}$. The term $t^{-1/p^{e+1}}$ of $\alpha$ survives in $\alpha - a$.
4. Let $K'$ be a complete subfield of $\mathbb{M}$, let $V = K'w_1 \oplus K'w_2$ be a $K'$-subspace of $\mathbb{M}$ of dimension $2$, and let $\pi$ be the coordinate of $w_1$. Show directly that the kernel of $\pi$ is closed, and give the constant $C$ of Lemma 9.103.2 in terms of the constant of the equivalence of norms. *Hint:* the kernel is $K'w_2$. If $\min(\nu(a_1), \nu(a_2)) \ge \nu(a_1w_1 + a_2w_2) - C_0$, take $C = C_0$.
5. Let $M/B$ be a finite extension of fields of characteristic $p$, and let $a \in M$ be separable over $B$. Show that $B(a) = B(a^p)$. *Hint:* the extension $B(a)/B(a^p)$ is separable and purely inseparable.
6. In Proposition 9.103.6, let $E = N$. Show that the proposition then says only that $N \cap P(N) = N$, and check this directly. Then let $E = N^p$ with $N$ complete of finite $p$-degree $> 1$. Show that $E \cap N^p \ne E^p$, and that $N \cap P(E) = N \ne E$. So the hypothesis $E \cap N^p = E^p$ cannot be dropped. *Hint:* $P(N^p) = P(N)$, and $E \cap N^p = N^p \ne N^{p^2} = E^p$.
7. Assume the data of T5-R and $F \subseteq \operatorname{cl}(t_2)$, and let $\partial_1$ be continuous. Show that $A(U)$ is not dense in $\hat F$, and deduce from Corollary 9.103.13 that $t_1 \in P(L') \setminus L'$. *Hint:* Proposition 9.55.7, part 1.
8. In Lemma 9.103.18, show that $F_1 = L'$ when $L' \cap N^p = L'^p$. *Hint:* part 4 with $j = 0$ gives $F_1^p = L'^p$, and Frobenius is injective.
9. Assume the data of T5-R with $\partial_1$ not continuous and $\delta(F) = 2$. Show that $\hat F = \hat F^p(x)$, that $x$ is a $p$-basis of $\hat F$, and that $(x, t_2)$ is not $p$-independent in $\hat F$. *Hint:* Proposition 9.101.9, part 2, and Lemma 9.8.19.
10. Let $F'$ be an NG base with $\tau(F') = 1$ and $F' \not\subseteq \operatorname{cl}(s_1)$. Show that (SEP-NG) holds at $F'$ with no use of [KT18]. *Hint:* Remark 9.103.12 and Corollary 9.103.14.

### What this section does not prove

1. It does not prove Proposition 9.55.7, part 2, at $\delta = 2$. There it is false (Section 9.104).
2. It does not prove (LOC), and it does not claim that (LOC) and (LOC*) have the same strength in general. Section 9.104 shows that both are false in general.
3. It does not prove or refute the existence of the exceptional tower of Theorem 9.103.19, and it does not decide whether $\delta = 2$ occurs. Section 9.104 shows that both occur.
4. It does not prove (HR-R) for all data of T5-R with $\tau = 1$, and it does not answer Question 9.99.18 at the bases with $\delta = 2$ outside the Krasner class. Status note (Section 9.112): Corollary 9.112.11 proves it, with Proposition 9.112.7, which is Corollary 9.103.13 used in Theorem S.
5. It does not decide which case of the equivalence of Remark 9.103.8, part 3, holds on $F_\pi$. For $q_n = p$, Section 9.104 shows that $t_2$ is transcendental over $L_{t_1}$.
6. It does not treat (SEP-NG)$_{\tau=2}$ or (SEP).
7. It does not formalize any statement in Lean.

### The next step

Question 9.103.22 is answered (Section 9.104). The most concrete next step is the case of Corollary 9.103.20, part 3, where the exceptional tower occurs in both orders. The first test is $F_\pi$ with $p = 2$: is $S_L$ dense in the order $(t_1, t_2)$ (Question 9.80.18)? Status note: yes, for every admissible choice (Corollary 9.107.55, part 1). In the exceptional case, the field $L'$ has the $p$-basis $(x, t_2)$, and $F_1 = L'(\beta_1)$ for an element $\beta_1$ with $\beta_1^p \in L'$. Then $(x, \beta_1^p)$ is again a $p$-basis of $L'$, so $\beta_1^p$ can replace $t_2$, and the tower behaves like $t_2^{1/p^\infty}$ up to corrections. One should test whether the property of Step 1 of the proof of Theorem 9.102.25, that $t_1$ lies in the closure of $L(t_1^{p^e})$ for every $e$, is compatible with this tower in both orders at once. In Lean, the first targets are Lemma 9.103.3 and Proposition 9.103.6, which need only Hasse derivatives, Lucas's theorem and the equivalence of norms.

### Status

- Lemmas 9.103.1, 9.103.2, 9.103.3, 9.103.9 and 9.103.18, Theorems 9.103.4, 9.103.10 and 9.103.19, Propositions 9.103.6 and 9.103.7, Corollaries 9.103.11, 9.103.13, 9.103.14, 9.103.16, 9.103.17 and 9.103.20, Remarks 9.103.8 and 9.103.21, and Question 9.103.22 are a result of this project from the density research notes, checked by this project's referee report on the density note. The report found no false statement and no gap that blocks the main result.
- The repairs of the report, which we apply. R1: (HR-R) at one field needs the argument that the deficit does not change along the reduction of Theorem 9.99.7 for a fixed target field; this is Theorem 9.103.15, which holds at each datum of T5-R with $\tau = 1$ and $\delta = 1$. R2: the transcendence of $t_2$ over $L_{t_1}$ and the $p$-basis of $L_{t_1}$ in Remark 9.103.8, parts 2 and 3, come from Proposition 9.80.14, parts 2 and 3. R3: the status lines of Corollary 9.103.14 and Theorem 9.103.15 keep Theorem 4.1.2 and Theorem 9.11.3, and Theorem 9.103.15 keeps the inputs of Theorem 9.99.7. R4: Remark 9.103.12 says why $\partial_1$ is not continuous when $F \not\subseteq \operatorname{cl}(t_1)$, and Corollary 9.103.20, part 2, says why the swapped data are data of T5-R.
- Written for this section, not yet refereed separately: Remark 9.103.5, the converse direction in Remark 9.103.12, the text after Question 9.103.22, and the exercises.
- Left out: the consequences of the density note for two statements of another note on (O1-W, disc), which are not handbook statements. Corollary 9.103.16, part 1, contains their content on Q3. Also left out: the heuristic comparison with the proof of [KT18, Lemma 2.4], beyond Remark 9.103.5, part 3.
- Relativity: Lemmas 9.103.1, 9.103.2, 9.103.3, 9.103.9 and 9.103.18, Theorem 9.103.4, Propositions 9.103.6 and 9.103.7, Remark 9.103.8, Theorem 9.103.10, Corollaries 9.103.11, 9.103.13, 9.103.16 and 9.103.17, Theorem 9.103.19, parts 1 and 2 of Corollary 9.103.20, and Remark 9.103.21 need no outside input, beyond the cited handbook statements with their status. Corollary 9.103.14 and part 3 of Corollary 9.103.20 are relative to Theorem 4.1.2, so to [Kuh10], and to Theorem 9.11.3, through Corollary 9.11.6. Theorem 9.103.15 is relative to these and to Theorem 9.99.7, with the status of that theorem. No statement of this section uses [KT18], (LOC), FIN, [Du22], or the external theorem of Remark 9.101.6.
- Changes after Section 9.104, which gives the exceptional tower at the swapped data of $F_\pi$ with $q_n = p$. Question 9.103.22 is answered yes. The text that called the tower the only open part, or said that it must occur in both orders, now says that (SEP-NG) can fail only if it occurs in both orders. Proposition 9.55.7, part 2, is false at $\delta = 2$, (LOC*) and (LOC) are false in general, and the results of this section are not affected.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. Let $L'$ be the closure of the algebraic part $A(U)$. It is complete and separably closed in $\hat F$. So the Galois group of its algebraic closure fixes each limit of algebraic elements that lies in $\hat F$, and an Ax lemma in characteristic $p$ turns such a limit into a limit of purely inseparable elements. At deficit one, a finite $p$-basis of $L'$ stays $p$-independent in $\hat F$, and a uniform bound on the coordinates over $\hat F^p$ shows that $L'$ has no purely inseparable limits in $\hat F$ outside itself. So $L' = \hat F$. At deficit two this bound is not available, and the failure is an explicit tower of purely inseparable steps.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the uniqueness of the extension of a henselian valuation to an algebraic extension, in Theorem 9.103.4.
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Chapter VI, Theorem 1.12 (natural irrationalities), for an infinite Galois extension, in Theorem 9.103.4.
- [Neu] J. Neukirch, Algebraic Number Theory, Springer, 1999. Used: Chapter II, Proposition 4.9 (all norms on a finite dimensional vector space over a complete field are equivalent), in Lemma 9.103.1 and Proposition 9.103.6.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a complete field of rank one is henselian, and a finite extension of it is complete, in (H).
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2, in Corollary 9.103.14, Theorem 9.103.15 and Corollary 9.103.20, part 3.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used. Named in Remark 9.103.5 and in the status lines, because the results of this section remove Lemma 2.4 of it from Proposition 9.55.7, part 2, at $\delta = 1$. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).

Cross-references: Section 3.57 (Theorem 3.57.5), Section 4.1 (Theorem 4.1.2), Section 9.1 (Definition 9.1.1), Section 9.2 (Theorem 9.2.4), Section 9.8 (Definition 9.8.1, Lemma 9.8.19), Section 9.10, Section 9.11 (Theorem 9.11.3, Corollary 9.11.6, Lemma 9.11.11), Section 9.12 (Theorem 9.12.2), Section 9.13 (the class (O1)), Section 9.16 (Theorem 9.16.2), Section 9.24 (Definition 9.24.17, Proposition 9.24.31), Section 9.51 (Theorem 9.51.2), Section 9.55 (Proposition 9.55.7, (LOC)), Section 9.62 (Lemma 9.62.1), Section 9.73 (Lemma 9.73.4), Section 9.78 (Definition 9.78.1), Section 9.80 (Definition 9.80.1, Proposition 9.80.6, Setting 9.80.11, Propositions 9.80.12, 9.80.14 and 9.80.15, Theorem 9.80.13, Corollary 9.80.16, Question 9.80.18), Section 9.93 (Theorem 9.93.7), Section 9.99 ((T4), Definition 9.99.1, Lemma 9.99.3, Theorem 9.99.7, Remark 9.99.10, Question 9.99.18), Section 9.101 ((F1), (F4), (F5), Definition 9.101.1, Lemmas 9.101.3 and 9.101.4, Corollaries 9.101.5 and 9.101.7, Remark 9.101.6, Proposition 9.101.9, Question 9.101.10, Proposition 9.101.21), Section 9.102 ((P), (H), Theorem 9.102.3, Theorem 9.102.17, Lemma 9.102.20, Corollary 9.102.22, Proposition 9.102.24, Theorem 9.102.25, Corollaries 9.102.26 and 9.102.27, Questions 9.102.32 and 9.102.35), Section 9.104.
