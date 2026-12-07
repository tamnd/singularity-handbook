---
title: "The twisted bound and the boundary of the gap"
nodes: []
sources: [EP, ER2]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The twisted bound and the boundary of the gap

Section 9.124 split the free locus $X_x$ into the part $X^{\rm nb}$, where each first entry fails condition (b), and the part $X^{\rm b}$, where some first entry $u$ satisfies (b) but has no partner (Theorem 9.124.15). In $X^{\rm b}$ the field $N = F^h$ is built from the first level $H = h(K_0(u))$ by immediate steps of degree $p$. Each separable step has a twisted Artin-Schreier generator $\psi$ with $\psi^p - a\psi = f(s)$, where $f$ is a polynomial over $H$ and $s$ is a coordinate of the level below the step (Proposition 9.124.30 and Lemma 9.124.32). Section 9.124 turned some shapes of $f$ into a partner of $u$ or a failure of (b). It left a gap for the shape $As^{p^2}$ (Remark 9.124.43) and a missing case for $As^p + Bs + E$ with $E \notin \mathrm{AS}_a(H)$.

This section continues that work. The main new tool is a bound on all the representatives of a step at once. Under (b), no element of the class of a step comes closer to $H$ than $\kappa = p\nu(a)/(p - 1)$ (Theorem 9.128.1). For $a = 1$ this is the bound $D \le 0$ of Proposition 9.32.3. The second tool is a test against $H^p$: under (b), no $y \in N$ has $y^p$ closer to an element $h \in H$ than the distance from $h$ to $H^p$ (Lemma 9.128.4). With these two tools we shrink the gap of Remark 9.124.43 to a hypersurface, and we treat three further questions of Section 9.124.

We prove these things.

- The twisted bound (Theorem 9.128.1 and Corollary 9.128.2). Under (b), every representative $f$ of a step has the least weight $\mu_f \le \kappa$. For the shape $As^{p^2}$ this gives $\delta_s \le \Theta$, so Proposition 9.124.41 never applies under (b).
- Two tools (Theorem 9.128.3 and Lemma 9.128.4). A representative whose least weight sits only at the index $1$ gives a generator $T$ with $N' = h(H(T))$. Under (b), $\nu(y^p - h) \le \operatorname{dist}(h, H^p)$ for every $y \in N$ and $h \in H$.
- The linear coefficient move for every constant term (Theorem 9.128.5 and Corollary 9.128.7). Part 2 of Theorem 9.124.36 holds for every $E \in H$ under (b), with no density hypothesis on $\Gamma$. The full theorem holds when the representative takes a value in $\mathrm{AS}_a(H)$ at a point of $H$.
- The shape $As^{p^2}$ (Lemma 9.128.8 to Remark 9.128.13). Under (b), either an explicit $T_2 = \psi - q_1s^p - q_0s$ satisfies $N = h(H(T_2))$, or the data lie on the boundary $\rho_1 = \rho_A + p(p - 1)\nu(s) \le R_1$, with $\rho_1$ and $\rho_A$ both attained or both not attained.
- Galois steps (Proposition 9.128.14 and Lemma 9.128.15). For a Galois step, a generator in the coset $\psi + L'$ exists if and only if (C-step) of Theorem 9.75.2 holds. A twisted step is Galois if and only if $\nu(a) \in (p - 1)\Gamma$, and then it rescales to $a = 1$.
- The level-$n$ test (Proposition 9.128.16), for additive representatives with any number of terms.
- Section 9.59 (Proposition 9.128.17). $D(H)$ is empty if and only if $u$ satisfies condition (i) of Section 9.59. So a first entry of Case I with (b) and $D(H) = \emptyset$ gives a positive answer to Question 9.59.28 at $F$ and a negative answer to Question 9.59.26.
- Case II (Proposition 9.128.18 to Proposition 9.128.20). In Case II of Proposition 9.124.24 the field $N$ is never separable over a second level, and (b) forces a tie in the expansion $u = \sum_i x^iw_i^p$.

None of this proves (MG)$_2$, M2, HR-NG2 or $\mathrm{Res}(p, 4)$. What stays open is listed at the end of the section.

No proof here uses SecondLevelExchange, the degree reduction of Remark 9.86.16, (LOC*), or any statement that Section 9.104 refutes.

### Setting

We keep the setting of Section 9.124. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ is a value basis, $K_0 = k(x)$, and $\Gamma = \nu(K_0^\times)$ is free of rank $m$ on $\nu(x_1), \dots, \nu(x_m)$. The field $F = K_0(t_1, t_2)$ is a datum of T5-R for $x$ with $\tau(F) = 2$, and $N = F^h$. The element $u \in N$ is transcendental over $K_0$, $B = K_0(u)$, and $H = h(B)$ is the first level of $u$. We use the notation $\mathrm{AS}_a(X) = X^p - aX$ for $a \in K_0^\times$, $\operatorname{dist}(y, S)$, $D(H)$, $\mathrm{Ball}_H(a)$, $\delta_H(a)$, partners, $X^{\rm b}$ and $X^{\rm nb}$ of Section 9.124, and the facts (I), (HF) and (PB) of its Setting. For a multi-index $i = (i_1, \dots, i_m)$ we write $x^i = x_1^{i_1}\cdots x_m^{i_m}$.

Distance to $p$-th powers. For $h \in H$ we put $\rho(h) = \operatorname{dist}(h, H^p) = \sup_{c \in H}\nu(h - c^p)$. We say that $\rho(h)$ is *attained* if $\rho(h) = \nu(h - c^p)$ for some $c \in H$.

Second levels and steps. Let $s \in N$ be transcendental over $H$. We put $L' = h(H(s))$ and $\delta = \delta_s = \operatorname{dist}(s, H)$. A *step* over $L'$ is a henselian field $N'$ with $L' \subseteq N' \subseteq N$ and $N' = L'(\psi)$, where $\psi \notin L'$ and $\mathrm{AS}_a(\psi) \in L'$ for some $a \in K_0^\times$. Then $[N' : L'] = p$, and $N'/L'$ is immediate by (I). The *class* of the step is
$$C_a(\psi) = \mathrm{AS}_a(\psi) + \mathrm{AS}_a(L') = \{\mathrm{AS}_a(\psi + c) : c \in L'\}.$$
A *representative* of the step is a polynomial $f \in H[X]$ with $f(s) \in C_a(\psi)$. By Lemma 9.124.32, under (b) each step has a representative. The elements $T = \psi + c$ with $c \in L'$ are the *generators in the coset* $\psi + L'$.

Weights. Let $f \in H[X]$, and let $f^{[j]}$ be its $j$-th Hasse derivative, so that $f(X + Y) = \sum_{j \ge 0}f^{[j]}(X)Y^j$. For $j \ge 1$ we put $\beta_j(f) = \nu(f^{[j]}(s))$ and $w_j(f) = \beta_j(f) + j\delta$, the *weight* of $f$ at $j$. If $f$ is nonconstant, $\mu_f = \min_{j \ge 1}w_j(f)$ and $M(f)$ is the set of the $j$ where the minimum is attained. These are the weights, $\mu_P$ and $M(P)$ of Definition 9.32.1, read in the triple $(H, L', s)$. An *additive* polynomial is $f = \sum_{i=0}^nD_iX^{p^i}$ with $D_i \in H$. We put $\kappa = p\nu(a)/(p - 1)$.

Standing facts. When $u$ satisfies (b), we use three facts.

- (TT) Each $v' \in N$ transcendental over $H$ has a finite distance to $H$, this distance is not attained, and $v'$ has the transcendental type over $H$ (Proposition 9.124.27, part 1). So $v'$ is a t-element over $H$ in the sense of Definition 9.26.2. In particular $\nu(s) < \delta < \infty$, since $0 \in H$.
- (AC) No element of $N \setminus H$ is algebraic over $H$ (Corollary 9.124.19).
- (I) Every nonzero element of $N$ has its value in $\Gamma$, and $N/H$ is immediate (the fact (I) of Section 9.124).

We say that $F$ and $u$ form a *witness of* $X^{\rm b}$ if $F \in X_x$ and $u$ satisfies (b). Then $F \in X^{\rm b}$, and $u$ has no partner (Theorem 9.124.15, part 1).

### Part A. The twisted bound and two tools

Proposition 9.32.3, part 2, says that in a frame the frame supremum $D$ of a defect class is at most $0$ unless the class meets the base. Its proof is short. If an element of the class were very close to the base, an Artin-Schreier root would correct it and put an element of the class into the base. The same idea works for the twisted map $\mathrm{AS}_a$. The threshold for the correction changes from $0$ to $\kappa$, and the condition "the class does not meet the base" becomes (AC).

We use Proposition 9.26.6 in the following form. Assume (b), and let $f \in H[X]$ be nonconstant. By (TT), $s$ is a t-element over $H$. So Proposition 9.26.6 with $B = H$ and $W = s$ gives $\operatorname{dist}(f(s), H) = \mu_f$, and $f(s)$ is a t-element over $H$. A t-element passes the algebraic point test of Definition 9.26.2 with the points of $H$, so the distance is not attained: $\nu(f(s) - h) < \mu_f$ for each $h \in H$.

**Theorem 9.128.1 (the twisted bound).** Assume that $u$ satisfies (b). Let $N' = L'(\psi)$ be a step with $\mathrm{AS}_a(\psi) \in L'$ and $a \in K_0^\times$. Then each $e \in C_a(\psi)$ has $\operatorname{dist}(e, H) \le \kappa$. Each representative $f$ of the step is nonconstant and has $\mu_f \le \kappa$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct. It uses only the threshold $\nu(d) > p\nu(a)/(p - 1)$ of Step 1 of Lemma 9.124.32.

This statement is not in Lean.

*Proof.* Write $e = \mathrm{AS}_a(\psi + c)$ with $c \in L'$. Suppose that $\nu(e - h) > \kappa$ for some $h \in H$. The element $d = e - h$ lies in $L'$, and $L'$ is henselian and contains $a$. Step 1 of Lemma 9.124.32 gives $r' \in L'$ with $\mathrm{AS}_a(r') = d$. Put $T' = \psi + c - r'$. Since $\mathrm{AS}_a$ is additive, $\mathrm{AS}_a(T') = e - d = h \in H$. So $T'$ is a root of $X^p - aX - h \in H[X]$, and $T'$ is algebraic over $H$. Also $T' \notin L'$, because $\psi \notin L'$ and $c - r' \in L'$. So $T' \in N \setminus H$ is algebraic over $H$, against (AC). Hence $\nu(e - h) \le \kappa$ for each $h \in H$, and $\operatorname{dist}(e, H) \le \kappa$.

Let $f$ be a representative. If $f$ were a constant $h$, then $f(s) = h = \mathrm{AS}_a(\psi + c)$ for some $c \in L'$. Then $\psi + c \notin L'$ would be algebraic over $H$, against (AC) again. So $f$ is nonconstant, and $\mu_f = \operatorname{dist}(f(s), H) \le \kappa$ by Proposition 9.26.6. $\square$

With $a = 1$ we have $\kappa = 0$, and Theorem 9.128.1 is the bound $D \le 0$ of Proposition 9.32.3, part 2, in the frame $(H, L', s)$. Under (b) the class does not meet $H$, by (AC).

The first use is the shape $As^{p^2}$ of Section 9.124. We recall it.

(C) $s \in N$ is transcendental over $H$, $L' = h(H(s))$, $\psi \in N \setminus L'$ with $N = L'(\psi)$, and $\psi^p - a\psi = As^{p^2}$ with $a \in K_0^\times$ and $A \in H^\times$.

As in Section 9.124 we put $\Theta = \nu(a)/(p(p - 1)) - \nu(A)/p^2$. Then $\nu(s) < \Theta$ (see before Proposition 9.124.41).

**Corollary 9.128.2 (the shape $As^{p^2}$ under (b)).** Assume (b) and (C). Then $\nu(A) + p^2\delta_s \le \kappa$, that is, $\delta_s \le \Theta$. So no $\gamma \in H^\times$ satisfies the hypothesis $M_\gamma < \delta_s$ of Proposition 9.124.41, and the first condition of the gap in Remark 9.124.43 holds for every witness of $X^{\rm b}$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Put $f = AX^{p^2}$. Its Hasse derivatives are $f^{[j]} = \binom{p^2}{j}AX^{p^2 - j}$. For $0 < j < p^2$ the prime $p$ divides $\binom{p^2}{j}$, so $f^{[j]} = 0$. So the only weight is $w_{p^2}(f) = \nu(A) + p^2\delta_s$, and $\mu_f = \nu(A) + p^2\delta_s$. Since $f(s) = \mathrm{AS}_a(\psi) \in C_a(\psi)$, Theorem 9.128.1 gives $\nu(A) + p^2\delta_s \le \kappa$. Divide by $p^2$: $\delta_s \le \nu(a)/(p(p - 1)) - \nu(A)/p^2 = \Theta$. The proof of Proposition 9.124.41 shows that $\Theta$ is the least value of $M_\gamma$ over all real values of $\nu(\gamma)$. So $M_\gamma \ge \Theta \ge \delta_s$ for each $\gamma$. $\square$

The second tool turns a representative into a generator. Lemma 9.124.33 needs a bound on the roots of $f(X) - f(s)$. When the index $1$ carries the least weight alone, the bound follows from the weights.

**Theorem 9.128.3 (the swap for a single dominant index).** Let $s \in N$ be transcendental over $H$ with $\delta = \delta_s$ finite, and let $N' = L'(\psi)$ be a step with $\mathrm{AS}_a(\psi) \in L'$. Let $T \in N'$ with $T - \psi \in L'$, and assume that $\mathrm{AS}_a(T) = f(s) + E$ with $f \in H[X]$, $E \in H$ and $M(f) = \{1\}$. Then $N' = h(H(T))$. This does not use (b).

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Put $\sigma = f(s)$. Since $1 \in M(f)$, the weight $w_1(f)$ is finite, so $f'(s) = f^{[1]}(s) \ne 0$. A root of $f(X) - \sigma$ other than $s$ has the form $s + Y$ with $Y \ne 0$ and $\sum_{j \ge 1}f^{[j]}(s)Y^j = 0$. Suppose that $g = \nu(Y) \ge \delta$. For $j \ge 2$ with $f^{[j]}(s) \ne 0$,
$$(\beta_j(f) + jg) - (\beta_1(f) + g) = (w_j(f) - w_1(f)) + (j - 1)(g - \delta) > 0,$$
because $w_j(f) > w_1(f)$ when $M(f) = \{1\}$. So the term with $j = 1$ has the strictly least value, and the sum is not $0$. Hence $\nu(Y) < \delta$ for each such root. Lemma 9.124.33 gives $s \in h(H(\sigma))$. Now $\sigma = \mathrm{AS}_a(T) - E \in H(T)$, since $a \in K_0 \subseteq H$. So $L' = h(H(s)) \subseteq h(H(T))$. Then $\psi = T + (\psi - T) \in h(H(T))$, so $N' = L'(\psi) \subseteq h(H(T)) \subseteq N'$. $\square$

Additive representatives. Let $f = \sum_{i=0}^nD_iX^{p^i}$. By Lucas' theorem, $\binom{p^l}{j}$ is divisible by $p$ for $0 < j < p^l$. So $f^{[p^i]} = D_i$, and $f^{[j]} = 0$ when $j \ge 1$ is not a power of $p$. The weights of $f$ are the numbers $\omega_i = \nu(D_i) + p^i\delta$ at the indices $p^i$, and $M(f) = \{1\}$ means that $i = 0$ is the only index with the least $\omega_i$. With $a = 1$ in a frame, Theorem 9.128.3 is the mechanism of Proposition 9.32.3, parts 3 and 4. Under (b), each representative of the two kinds in Corollary 9.124.35 has $M(f) = \{1\}$. For $1 \le \deg f < p$ this is Proposition 9.26.18, part 3, since $s$ is a t-element by (TT). For $f = AX^n + E$ with $p \nmid n$, the weights are $w_j(f) = \nu(A) + n\nu(s) + j(\delta - \nu(s))$ on the indices $j$ with $\binom{n}{j} \not\equiv 0$ modulo $p$. They increase strictly in $j$, since $\nu(s) < \delta$, and $j = 1$ is such an index. So Theorem 9.128.3 contains Corollary 9.124.35 under (b).

The third tool compares $p$-th powers in $N$ with the distance to $H^p$. Section 9.124 used it in special cases (Theorem 9.124.36, part 3, and Proposition 9.124.42, part 2). Here is the general form.

**Lemma 9.128.4 (the Frobenius test against $H^p$).** Let $h \in H$ with $\rho(h)$ finite.

1. If $\rho(h)$ is attained, then $\rho(h) \notin p\Gamma$. This does not use (b).
2. Assume that $u$ satisfies (b). Then $\nu(y^p - h) \le \rho(h)$ for every $y \in N$, and equality holds only if $\rho(h)$ is attained.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* (1) Let $\rho(h) = \nu(h - c^p)$ with $c \in H$, and suppose that $\rho(h) = p\gamma$ with $\gamma \in \Gamma$. Take $d \in K_0$ with $\nu(d) = \gamma$. Then $(h - c^p)/d^p$ is a unit of $H$. Its residue lies in $k$, and $k$ is perfect, so the residue is $e'^p$ for some $e' \in k$. Then $\nu(h - c^p - d^pe'^p) > \rho(h)$, and $c^p + d^pe'^p = (c + de')^p$ with $c + de' \in H$. This contradicts the definition of $\rho(h)$ as a supremum.

(2) First let $\rho(h)$ be not attained. By Corollary 9.124.11, $\eta = h^{1/p}$ lies in $D(H)$ with $\delta_H(\eta) = \rho(h)/p$, and $y \in \mathrm{Ball}_H(\eta)$ if and only if $\nu(y^p - h) \ge \rho(h)$. By Theorem 9.124.5, condition (b) means that $N$ meets no defect ball of $H$. So $\nu(y^p - h) < \rho(h)$ for each $y \in N$.

Now let $\rho(h) = \nu(h - c^p)$ with $c \in H$, and suppose that $\nu(y^p - h) > \rho(h)$ for some $y \in N$. Then $y^p - c^p = (y^p - h) + (h - c^p)$ has the value $\rho(h)$, so $y \ne c$. But $\nu(y^p - c^p) = p\nu(y - c) \in p\Gamma$ by (I). This contradicts part 1. So $\nu(y^p - h) \le \rho(h)$. $\square$

In (C), put $y = \psi/s^p$, $V' = \nu(a) + \nu(A)/p - p(p - 1)\nu(s)$ and $\rho_A = \rho(A)$. Proposition 9.124.42, part 2, gives $\nu(y^p - A) = V'$. So under (b), Lemma 9.128.4 gives $V' \le \rho_A$, with equality only if $\rho_A$ is attained. This statement is equivalent to the last two sentences of Proposition 9.124.42, part 2. It is not a new case. What is new is Lemma 9.128.4 for every $h \in H$ and every $y \in N$, which Parts C and F use.

### Part B. Linear representatives with any constant term

Theorem 9.124.36 treats a step with the representative $As^p + Bs + E$, but only when $E \in \mathrm{AS}_a(H)$. Section 9.124 lists the case $E \in H \setminus \mathrm{AS}_a(H)$ as open (its item 3(b) of "What stays open"). The obstacle there was a hypothesis on the density of $\Gamma$. The twisted bound removes it.

In this part $N' = L'(\psi) \subseteq N$ is a step with $\psi \notin L'$ and
$$\psi^p - a\psi = As^p + Bs + E, \qquad a \in K_0^\times,\ A, B, E \in H,$$
and $\delta = \delta_s$ is finite (this is automatic under (b), by (TT)). Put $\psi_1 = \psi + (B/a)s$. Since $\mathrm{AS}_a((B/a)s) = (B/a)^ps^p - Bs$, we get $\mathrm{AS}_a(\psi_1) = A's^p + E$ with $A' = A + (B/a)^p$. As in Theorem 9.124.36 we put $\rho = \rho(A')$ and $R = \nu(a) + \nu(A')/p - (p - 1)\delta$. For $\beta \in H$ put $T_\beta = \psi_1 - \beta s$. Then
$$\mathrm{AS}_a(T_\beta) = (A' - \beta^p)s^p + a\beta s + E.$$
The representative $f_\beta = (A' - \beta^p)X^p + a\beta X$ is additive, with the weights $\omega_0 = \nu(a) + \nu(\beta) + \delta$ and $\omega_1 = \nu(A' - \beta^p) + p\delta$. We say that $\beta$ *works* if $\beta \ne 0$ and $\omega_0 < \omega_1$. Then $M(f_\beta) = \{1\}$, and Theorem 9.128.3 gives $N' = h(H(T_\beta))$. So "$\beta$ works" is the criterion of Theorem 9.128.3. We do not claim that $N' \ne h(H(T_\beta))$ when $\beta$ does not work.

**Theorem 9.128.5 (the linear coefficient move for every constant term).** In the setting of this part:

1. If $A' = 0$, some $\beta$ works. If $u$ satisfies (b), then $A' \ne 0$.
2. If $\rho = \infty$, then $A' = c^p$ with $c \in H$, and if $c \ne 0$, then $\beta = c$ works.
3. If $\nu(A') \in p\Gamma$ and $\rho > R$, then some $\beta$ with $\nu(\beta) = \nu(A')/p$ works.
4. If $\nu(A') \notin p\Gamma$, then $\rho = \nu(A')$, and $\beta$ works if and only if $\nu(\beta)$ lies in the open interval
$$I = \left(\frac{\nu(a)}{p - 1} - \delta,\ \nu(A') - \nu(a) + (p - 1)\delta\right).$$
The interval $I$ is nonempty if and only if $\nu(A') + p\delta > \kappa$, if and only if $\rho > R$. So some $\beta$ works if and only if $\Gamma$ meets $I$. This holds when $\rho > R$ and $\Gamma$ is dense in $\mathbb R$, for instance when $m \ge 2$.
5. Assume that $u$ satisfies (b). Then case 4 never has $\rho > R$. So if $\rho > R$, including $\rho = \infty$, some $\beta$ works, and $N' = h(H(T_\beta))$. This holds for every $E \in H$, with no hypothesis on $\Gamma$. If $N' = N$, then $T_\beta$ is a partner of $u$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct, with its repair R3, which we apply: in part 4, "$\beta$ works" means $\omega_0 < \omega_1$, the criterion of Theorem 9.128.3.

This statement is not in Lean.

*Proof.* (1) If $A' = 0$, then $\omega_1 = p\nu(\beta) + p\delta$, and $\omega_0 < \omega_1$ means $(p - 1)(\nu(\beta) + \delta) > \nu(a)$. Each $\beta \in H$ of large enough value satisfies this. Under (b), $A' = 0$ would give $\mathrm{AS}_a(\psi_1) = E \in H$. Then $\psi_1$ would be algebraic over $H$, and $\psi_1 \notin L'$ since $\psi_1 - \psi \in L'$. This is against (AC).

(2) If $\rho = \infty$, then $A'$ lies in $H$ and in the closure of $H^p$. By Corollary 9.124.20, $A' = c^p$ with $c \in H$. If $c \ne 0$, then $\mathrm{AS}_a(T_c) = acs + E$. Its only weight is $\omega_0$, which is finite, and $\omega_1 = \infty$. So $c$ works.

(3) Let $S = \{\beta \in H : \nu(\beta) = \nu(A')/p\}$. It is not empty, since $\nu(A')/p \in \Gamma$. For $c \in H \setminus S$, $\nu(A' - c^p) = \min(\nu(A'), p\nu(c)) \le \nu(A')$. For $\beta \in S$, $\nu(A' - \beta^p) \ge \nu(A')$. So $\rho = \sup_{\beta \in S}\nu(A' - \beta^p)$, and there is $\beta \in S$ with $\nu(A' - \beta^p) > R$. For this $\beta$,
$$\omega_1 - \omega_0 = \nu(A' - \beta^p) + p\delta - \nu(a) - \frac{\nu(A')}{p} - \delta = \nu(A' - \beta^p) - R > 0.$$

(4) Here $p\nu(c) \in p\Gamma$ and $\nu(A') \notin p\Gamma$, so $\nu(A' - c^p) = \min(\nu(A'), p\nu(c))$ for each $c \in H$. Hence $\rho = \nu(A')$, attained at $c = 0$. Put $b = \nu(\beta)$. Then $\omega_0 < \omega_1$ reads $\nu(a) + b + \delta < \min(\nu(A'), pb) + p\delta$. This is the pair of conditions $b > \nu(a)/(p - 1) - \delta$ and $b < \nu(A') - \nu(a) + (p - 1)\delta$, that is, $b \in I$. The interval is nonempty if and only if $\nu(a)/(p - 1) - \delta < \nu(A') - \nu(a) + (p - 1)\delta$, that is, $\nu(A') + p\delta > \nu(a) + \nu(a)/(p - 1) = \kappa$. On the other side, $\rho = \nu(A') > R$ means $(p - 1)\nu(A')/p + (p - 1)\delta > \nu(a)$. Multiply by $p/(p - 1)$: this is the same inequality $\nu(A') + p\delta > \kappa$. A dense subgroup of $\mathbb R$ meets each nonempty open interval. A subgroup of $\mathbb R$ that is free of rank $m \ge 2$ is not cyclic, so it is dense.

(5) The element $\psi_1 - \psi$ lies in $L'$, so $A's^p + E = \mathrm{AS}_a(\psi_1) \in C_a(\psi)$. So $f = A'X^p + E$ is a representative of the step. By part 1, $A' \ne 0$. The only nonzero Hasse derivative of positive order of $f$ is $f^{[p]} = A'$, so $\mu_f = \nu(A') + p\delta$. Theorem 9.128.1 gives $\nu(A') + p\delta \le \kappa$. By the computation in part 4, this says $\rho \le R$ when $\nu(A') \notin p\Gamma$. So under (b), $\rho > R$ puts us in case 2 with $c \ne 0$ or in case 3, and neither uses density. If $N' = N$, then $N = h(K_0(u, T_\beta))$ by (HF), so $T_\beta$ is a partner. $\square$

This settles part 2 of Theorem 9.124.36 for every $E \in H$ under (b). It does not settle part 3 for $E \notin \mathrm{AS}_a(H)$. The next example shows that, without (b), the density of $\Gamma$ matters in part 4.

**Example 9.128.6 (a discrete group misses the interval).** Let $m = 1$, so $\Gamma = \mathbb Z\nu(x_1)$, and normalize $\nu(x_1) = 1$. Take $p = 2$, $\nu(a) = 0$, $\nu(A') = 1$ and $\delta = -2/5$. Then $\kappa = 0$, and $\nu(A') + p\delta = 1/5 > \kappa$. So $\rho = 1 > R = 1/2 - (-2/5) = 9/10$, and $I = (2/5, 3/5)$. The group $\mathbb Z$ does not meet $I$, so no $\beta$ works. With $\delta = 1/2$ instead, $I = (-1/2, 3/2)$ contains $0$ and $1$. Under (b) the first choice cannot occur: Theorem 9.128.1 forbids $\nu(A') + p\delta > \kappa$.

Status: an example written for this section. It checks only the arithmetic of Theorem 9.128.5, part 4, and it does not claim that a step with these values exists.

This statement is not in Lean.

When the representative takes a value in $\mathrm{AS}_a(H)$ at some point of $H$, a translation of the coordinate brings us back to Theorem 9.124.36.

**Corollary 9.128.7 (translation).** Let $f(X) = AX^p + BX + E$. If $f(c) \in \mathrm{AS}_a(H)$ for some $c \in H$, then Theorem 9.124.36 applies in full, parts 1 to 3, to the coordinate $s' = s - c$. So $N' = h(H(T))$ for an explicit $T$, or (b) fails for $u$. The condition $f(c) \in \mathrm{AS}_a(H)$ is equivalent to $E + A'c^p \in \mathrm{AS}_a(H)$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* The element $s'$ is transcendental over $H$, $h(H(s')) = L'$, and $\delta_{s'} = \delta_s$. Since $X^p$ is additive, $f(s) = f(s' + c) = As'^p + Bs' + f(c)$. So $\psi^p - a\psi = As'^p + Bs' + E'$ with $E' = f(c) \in \mathrm{AS}_a(H)$, which is the hypothesis of Theorem 9.124.36. For the last claim, $A'c^p + E - f(c) = (B/a)^pc^p - Bc = \mathrm{AS}_a((B/a)c)$, and this lies in $\mathrm{AS}_a(H)$. $\square$

If $\nu(A') \notin p\Gamma$, then $f(c) \notin \mathrm{AS}_a(H)$ for every $c \in H$, with or without (b). Indeed, if $f(c) \in \mathrm{AS}_a(H)$, then part 1 of Theorem 9.124.36 for $s - c$, with the same $A'$, gives $\nu(A') \in p\Gamma$. So part 3 of Theorem 9.124.36 stays open exactly when $E \notin \mathrm{AS}_a(H) + A'H^p$, and this includes every case with $\nu(A') \notin p\Gamma$.

### Part C. The shape $As^{p^2}$

In this part we assume (C), that $u$ satisfies (b), and that $\rho_A = \rho(A)$ is finite. If $\rho_A = \infty$, Remark 9.124.43 settles the case: $A = \beta^p$, and Corollary 9.124.39 applies. Section 9.124 found a gap for the other $\rho_A$. We describe the gap by two moves. The first move subtracts $q_1s^p$ from $\psi$ to reduce the top coefficient $A$. It creates a middle term $aq_1s^p$. The second move subtracts $q_0s$ to reduce the middle term. Each move has a test, as in Theorem 9.124.36, part 3, and Lemma 9.128.4 decides each test. The result is that the two moves fail together only on a hypersurface in the space of values.

The numbers. Put $\delta = \delta_s$ and $\xi = \delta - \nu(s) > 0$. By Corollary 9.128.2, $\Theta - \delta \ge 0$. We use $V' = \nu(a) + \nu(A)/p - p(p - 1)\nu(s)$ as in Part A, so $V' > \nu(A)$ because $\nu(s) < \Theta$. We put
$$R_1 = \nu(a) + \frac{\nu(a)}{p} + \frac{\nu(A)}{p^2} - (p - 1)\delta, \qquad R_2' = R_1 - p(p - 1)\delta, \qquad V_1 = \nu(a) + \frac{V'}{p}.$$
Direct arithmetic from the definitions gives these identities:
$$V_1 = R_1 + (p - 1)\xi, \qquad \nu(a) + \frac{\nu(A)}{p} = R_1 - (p - 1)(\Theta - \delta),$$
$$V' - R_2' = p(p - 1)\xi - (p - 1)(\Theta - \delta), \qquad R_1 + p\delta = \kappa - (\Theta - \delta).$$
For example, $\kappa - (R_1 + p\delta) = \nu(a)/(p - 1) - \nu(a)/p - \nu(A)/p^2 - \delta = \Theta - \delta$.

The two moves. Let $Q_1 = \{q_1 \in H : \nu(A - q_1^p) \ge V'\}$. By Lemma 9.128.4, $\rho_A \ge V'$, and $\rho_A$ is attained if $\rho_A = V'$. So $Q_1$ is not empty. Since $V' > \nu(A)$, each $q_1 \in Q_1$ has $\nu(q_1^p) = \nu(A)$. For $q_1 \in Q_1$ put $D_2 = A - q_1^p$, $D_1 = aq_1$ and $T_1 = \psi - q_1s^p$. For $q_0 \in H$ put $T_2 = T_1 - q_0s$, $D_1' = D_1 - q_0^p$ and $D_0 = aq_0$. Then
$$\mathrm{AS}_a(T_1) = D_2s^{p^2} + D_1s^p, \qquad \mathrm{AS}_a(T_2) = D_2s^{p^2} + D_1's^p + D_0s.$$
Here $\nu(D_1) = \nu(a) + \nu(A)/p$. Put $\rho_1 = \rho(D_1)$. It may depend on $q_1$. The next lemma says how much.

**Lemma 9.128.8 (the middle radius).** Let $q_1, q_1' \in Q_1$. Then $\nu(aq_1 - aq_1') \ge V_1$.

1. $\min(\rho(aq_1), V_1)$ does not depend on the choice of $q_1 \in Q_1$.
2. If $\rho(aq_1) < V_1$ for one $q_1 \in Q_1$, then $\rho(aq_1') = \rho(aq_1)$ for every $q_1' \in Q_1$, and $\rho(aq_1')$ is attained if and only if $\rho(aq_1)$ is attained.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct. Part 2 is the observation of the repair R4 of the report.

This statement is not in Lean.

*Proof.* $q_1^p - q_1'^p = (A - q_1'^p) - (A - q_1^p)$ has a value of at least $V'$. So $p\nu(q_1 - q_1') \ge V'$, and $\nu(aq_1 - aq_1') \ge \nu(a) + V'/p = V_1$. Let $h, h' \in H$ with $\nu(h - h') \ge V_1$. For each $c \in H$, $\nu(h' - c^p) \ge \min(\nu(h - c^p), V_1)$. So $\min(\rho(h'), V_1) \ge \min(\rho(h), V_1)$, and by symmetry the two are equal. This is part 1. For part 2, let $\rho(aq_1) < V_1$. Part 1 gives $\rho(aq_1') = \rho(aq_1)$. If $c$ attains $\rho(aq_1)$, then $aq_1' - c^p = (aq_1 - c^p) + a(q_1' - q_1)$, and the second term has a value of at least $V_1 > \rho(aq_1)$. So $c$ also attains $\rho(aq_1')$. $\square$

So the numbers
$$\varepsilon_2 = \rho_A - R_2', \qquad \varepsilon_1' = \min(\rho_1, V_1) - R_1 = \min(\rho_1 - R_1, (p - 1)\xi)$$
do not depend on $q_1$. When $\rho_1 < V_1$, also $\varepsilon_1 = \rho_1 - R_1$ does not depend on $q_1$, and then $\varepsilon_1' = \varepsilon_1$. Lemma 9.128.4 gives $\rho_A \ge V'$, so $\varepsilon_2 \ge p(p - 1)\xi - (p - 1)(\Theta - \delta)$. Also $\rho_1 \ge \nu(D_1)$ (take $c = 0$), so $\varepsilon_1' \ge -(p - 1)(\Theta - \delta)$. By Lemma 9.124.31, $p\nu(T) = \nu(\mathrm{AS}_a(T))$ for $T = T_1$ and $T = T_2$, since both lie in $\psi + L'$.

**Theorem 9.128.9 (the regions of the shape $As^{p^2}$).** Assume (C), that $u$ satisfies (b), and that $\rho_A$ is finite.

1. (Partner region.) If $\varepsilon_2 > 0$ and $\varepsilon_1' > 0$, there are $q_1 \in Q_1$ and $q_0 \in H$ such that $T_2 = \psi - q_1s^p - q_0s$ satisfies $N = h(H(T_2))$. So $T_2$ is a partner of $u$.
2. (Region E1.) The case $\varepsilon_1' < (p - 1)\xi$ and $\varepsilon_2 > \varepsilon_1' + p(p - 1)\xi$ does not occur. In terms of the radii, this case is $\rho_1 < V_1$ and $\rho_A > \rho_1 - p(p - 1)\nu(s)$.
3. (Region E2.) The case $\varepsilon_2 < (p^2 - 1)\xi$ and $\varepsilon_2 < \varepsilon_1' + p(p - 1)\xi$ does not occur.
4. (The boundary.) If the data lie outside the region of part 1, then $\varepsilon_1' = \varepsilon_1 \le 0$ and $\varepsilon_2 = \varepsilon_1 + p(p - 1)\xi$. In terms of the radii: $\rho_1 = \rho_A + p(p - 1)\nu(s)$ and $\rho_1 \le R_1$. Here $\rho_1 < V_1$, so $\rho_1$ depends only on $a$, $A$ and $s$.

So, for a witness of $X^{\rm b}$ with (C) and $\rho_A$ finite, $\rho_1 = \rho_A + p(p - 1)\nu(s) \le R_1$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct. The value arithmetic was also checked by computer (see the Status at the end).

This statement is not in Lean.

*Proof.* (1) Since $\varepsilon_2 > 0$, $\rho_A > R_2'$. Choose $q_1 \in Q_1$ with $\nu(D_2) > R_2'$. If $\rho_A > V'$, take $\nu(A - q_1^p) > \max(V', R_2')$. If $\rho_A = V'$, then $\rho_A$ is attained, and we take $q_1$ with $\nu(D_2) = \rho_A > R_2'$. Since $\varepsilon_1' > 0$, Lemma 9.128.8 gives $\min(\rho(D_1), V_1) > R_1$, so $\rho(D_1) > R_1 \ge \nu(D_1)$. Choose $q_0 \in H$ with $\nu(D_1 - q_0^p) > R_1$. Then $\nu(D_1') > \nu(D_1)$, so $\nu(q_0^p) = \nu(D_1)$ and $\nu(D_0) = \nu(a) + \nu(D_1)/p = R_1 + (p - 1)\delta$. The weights of the additive representative $D_2X^{p^2} + D_1'X^p + D_0X$ are
$$\omega_0 = \nu(D_0) + \delta = R_1 + p\delta, \quad \omega_1 = \nu(D_1') + p\delta > R_1 + p\delta, \quad \omega_2 = \nu(D_2) + p^2\delta > R_2' + p^2\delta = R_1 + p\delta.$$
So $i = 0$ is the only index with the least weight. Theorem 9.128.3 with $T = T_2$ and $E = 0$ gives $N = h(H(T_2))$. By (HF), $T_2$ is a partner.

(2) Here $\rho_1 < V_1$, so $\rho_1 = \rho(D_1)$ for every $q_1 \in Q_1$ (Lemma 9.128.8). Choose $q_1 \in Q_1$ with $\nu(D_2) + p(p - 1)\nu(s) > \rho_1$. This is possible: $\rho_A > \rho_1 - p(p - 1)\nu(s)$, and $\rho_A \ge V'$ with attainment in the case of equality. Put $y_1 = T_1/s \in N$. From $T_1^p = aT_1 + D_2s^{p^2} + D_1s^p$ we get
$$y_1^p - D_1 = \frac{aT_1 + D_2s^{p^2}}{s^p}.$$
Since $p\nu(T_1) \ge \min(\nu(D_2) + p^2\nu(s), \nu(D_1) + p\nu(s))$, the value of the right side is at least the least of three numbers:

- $\nu(a) + \nu(D_1)/p - (p - 1)\nu(s) = V_1 > \rho_1$;
- $\nu(a) + \nu(D_2)/p \ge \nu(a) + V'/p = V_1 > \rho_1$;
- $\nu(D_2) + p(p - 1)\nu(s) > \rho_1$, by the choice of $q_1$.

So $\nu(y_1^p - D_1) > \rho(D_1)$, and $\rho(D_1)$ is finite. This contradicts Lemma 9.128.4, part 2. For the form in the radii, $R_2' = R_1 - p(p - 1)\delta$ turns $\varepsilon_2 > \varepsilon_1 + p(p - 1)\xi$ into $\rho_A > \rho_1 - p(p - 1)\nu(s)$.

(3) First, $\varepsilon_1' > \varepsilon_2 - p(p - 1)\xi \ge -(p - 1)(\Theta - \delta)$, so $\min(\rho_1, V_1) > \nu(D_1)$. Let $\eta > 0$ be small. Fix $q_1 \in Q_1$ with $\nu(D_2) \ge \rho_A - \eta$, and with $\nu(D_2) = \rho_A$ if $\rho_A$ is attained. This is possible, and if $\rho_A = V'$, then $\rho_A$ is attained. Then $\rho(D_1) \ge \min(\rho_1, V_1) > \nu(D_1)$, so we can choose $q_0 \in H$ with $\nu(D_1') > \nu(D_1)$ and $\nu(D_1') \ge R_1 + \varepsilon_1' - \eta$. Then $\nu(q_0^p) = \nu(D_1)$. Put $y_2 = (\psi - q_0s)/s^p = T_2/s^p + q_1 \in N$. From $T_2^p = aT_2 + D_2s^{p^2} + D_1's^p + D_0s$ and $D_2 + q_1^p = A$ we get
$$y_2^p - A = \frac{aT_2 + D_1's^p + D_0s}{s^{p^2}}.$$
We bound the value of each term minus $\rho_A = R_2' + \varepsilon_2$. We first compute at $\nu(D_2) = \rho_A$ and $\nu(D_1') = R_1 + \varepsilon_1'$. Each bound below is nondecreasing in $\nu(D_2)$ and in $\nu(D_1')$, and each margin is strictly positive. So for $\eta$ small enough all margins stay positive.

- The term $D_0s/s^{p^2}$: $\nu(D_0) - (p^2 - 1)\nu(s) - \rho_A = (p^2 - 1)\xi - \varepsilon_2 > 0$.
- The term $D_1's^p/s^{p^2}$: $\nu(D_1') - p(p - 1)\nu(s) - \rho_A = \varepsilon_1' + p(p - 1)\xi - \varepsilon_2 > 0$.
- The term $aT_2/s^{p^2}$. Here $p\nu(T_2) \ge \min(w_2, w_1, w_0)$ with $w_2 = \nu(D_2) + p^2\nu(s)$, $w_1 = \nu(D_1') + p\nu(s)$ and $w_0 = \nu(D_0) + \nu(s)$. The number $\nu(a) + w/p - p^2\nu(s) - \rho_A$ has these margins.
  - For $w_2$: $\frac{p - 1}{p}(\Theta - \delta + p^2\xi - \varepsilon_2) \ge p(p - 1)\xi - \frac{p - 1}{p}\varepsilon_2 > 0$, since $\varepsilon_2 < (p^2 - 1)\xi < p^2\xi$.
  - For $w_1$: $\frac{\nu(D_1') - \nu(D_1)}{p} + (p^2 - 1)\xi - \varepsilon_2 > 0$, since $\nu(D_1') > \nu(D_1)$.
  - For $w_0$: $\frac{p - 1}{p}(\Theta - \delta) + \left(p^2 - \frac1p\right)\xi - \varepsilon_2 > 0$.

The margin for $w_2$ comes from the identity $\nu(a) - \frac{p - 1}{p}R_2' = \frac{p - 1}{p}(\Theta + (p^2 - 1)\delta)$, which holds because $\nu(a)/p^2 - (p - 1)\nu(A)/p^3 = \frac{p - 1}{p}\Theta$. The other margins follow from the same substitution, with $\nu(D_0) = R_1 + (p - 1)\delta$. So $\nu(y_2^p - A) > \rho_A$, against Lemma 9.128.4, part 2.

(4) Suppose that the data lie outside the region of part 1. By parts 2 and 3 they also lie outside E1 and E2. If $\varepsilon_1' > 0$, then $\varepsilon_2 \le 0$, since part 1 does not apply. Then $\varepsilon_2 \le 0 < \min((p^2 - 1)\xi, \varepsilon_1' + p(p - 1)\xi)$, so the data lie in E2, a contradiction. So $\varepsilon_1' \le 0 < (p - 1)\xi$, hence $\rho_1 < V_1$ and $\varepsilon_1' = \varepsilon_1 \le 0$. Since E1 does not apply, $\varepsilon_2 \le \varepsilon_1 + p(p - 1)\xi$. Since E2 does not apply, $\varepsilon_2 \ge (p^2 - 1)\xi$ or $\varepsilon_2 \ge \varepsilon_1 + p(p - 1)\xi$. The first gives $\varepsilon_2 \ge (p^2 - 1)\xi > p(p - 1)\xi \ge \varepsilon_1 + p(p - 1)\xi$, which is impossible. So $\varepsilon_2 = \varepsilon_1 + p(p - 1)\xi$. With $R_2' = R_1 - p(p - 1)\delta$ this is $\rho_A = \rho_1 - p(p - 1)\nu(s)$. Also $\rho_1 \le R_1 < V_1$, and Lemma 9.128.8 shows that $\rho_1$ does not depend on $q_1$.

For a witness of $X^{\rm b}$, $u$ has no partner (Theorem 9.124.15, part 1), so part 1 does not apply, and part 4 gives the last claim. $\square$

The gap of Remark 9.124.43 contained, besides the boundary, all of the regions E1 and E2 and the boundary points with mixed attainment. These are nonempty sets of values. So the boundary is strictly smaller than the gap, as a set of values. Whether any of these value configurations is realized by a field is a separate question, and we do not claim it.

**Example 9.128.10 (the regions at $p = 2$).** Take $p = 2$, $\nu(a) = 2$, $\nu(A) = 0$, $\nu(s) = 0$ and $\delta = 1/2$. Then $\kappa = 4$, $\Theta = 1 \ge \delta$, $\xi = 1/2$, $V' = 2$, $R_1 = 5/2$, $R_2' = 3/2$, $V_1 = 3$ and $\nu(D_1) = 2$. By Lemma 9.128.4, $\rho_A \ge 2$, and $\rho_1 \ge 2$. The four cases of Theorem 9.128.9 read as follows.

- Partner region: $\rho_1 > 5/2$.
- E1: $\rho_1 < 3$ and $\rho_A > \rho_1$.
- E2: $\rho_A < \min(\rho_1, 3)$.
- Boundary: $\rho_A = \rho_1 \le 5/2$.

So with $p(p - 1)\nu(s) = 0$ the boundary is the diagonal segment $2 \le \rho_A = \rho_1 \le 5/2$.

Status: an example written for this section. It checks only the arithmetic of Theorem 9.128.9.

This statement is not in Lean.

On the boundary both tests are tied. The next two results say what the first-order terms still give. The attainment of the two radii must match, and when both are attained a residue is fixed.

**Proposition 9.128.11 (mixed attainment on the boundary).** Assume (C), that $u$ satisfies (b), that $\rho_A$ is finite, and that the data lie on the boundary of Theorem 9.128.9, part 4.

1. If $\rho_A$ is attained, then $\rho_1$ is attained.
2. If $\rho_1$ is attained, then $\rho_A$ is attained.

So $\rho_1$ and $\rho_A$ are both attained or both not attained.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct, with its repair R4, which we apply: the attainment of $\rho_1$ does not depend on $q_1$, and in part 2 we choose $q_1$ first and $c$ second.

This statement is not in Lean.

*Proof.* On the boundary $\rho_1 < V_1$, so by Lemma 9.128.8, part 2, both the value $\rho_1 = \rho(aq_1)$ and its attainment do not depend on $q_1 \in Q_1$.

(1) Suppose that $\rho_A = \nu(A - q^p)$ is attained and $\rho_1$ is not. Since $\rho_A \ge V'$, $q \in Q_1$, and we take $q_1 = q$, so $\nu(D_2) = \rho_A$. In the proof of Theorem 9.128.9, part 2, the three numbers are now $V_1 > \rho_1$, a number of at least $V_1 > \rho_1$, and $\rho_A + p(p - 1)\nu(s) = \rho_1$. So $\nu(y_1^p - D_1) \ge \rho_1 = \rho(D_1)$, and $\rho(D_1)$ is not attained. This contradicts Lemma 9.128.4, part 2.

(2) Suppose that $\rho_1$ is attained and $\rho_A$ is not. By Lemma 9.128.4, $\rho_A > V'$. So $\rho_1 = \rho_A + p(p - 1)\nu(s) > V' + p(p - 1)\nu(s) = \nu(D_1)$. Let $\eta > 0$ be small. First choose $q_1 \in Q_1$ with $\nu(D_2) \ge \rho_A - \eta$. Then $\rho(D_1) = \rho_1$ is attained for this $q_1$, by Lemma 9.128.8, part 2. Second, choose $c \in H$ with $\nu(D_1 - c^p) = \rho_1$, and put $q_0 = c$. Then $\nu(c^p) = \nu(D_1)$, since $\rho_1 > \nu(D_1)$, and $\nu(D_1') = \rho_1 = R_1 + \varepsilon_1$. In the proof of Theorem 9.128.9, part 3, the margin of the term $D_1's^p/s^{p^2}$ is now $\varepsilon_1 + p(p - 1)\xi - \varepsilon_2 = 0$, so this term has the value $\rho_A$. The other margins are $(p^2 - 1)\xi - \varepsilon_2$, $\frac{p - 1}{p}(\Theta - \delta + p^2\xi - \varepsilon_2)$, $\frac{\nu(D_1') - \nu(D_1)}{p} + (p^2 - 1)\xi - \varepsilon_2$ and $\frac{p - 1}{p}(\Theta - \delta) + (p^2 - \frac1p)\xi - \varepsilon_2$. They are positive, because $\varepsilon_2 = \varepsilon_1 + p(p - 1)\xi \le p(p - 1)\xi < (p^2 - 1)\xi$ and $\nu(D_1') > \nu(D_1)$. They stay positive for $\eta$ small. So $\nu(y_2^p - A) \ge \rho_A$, and $\rho_A$ is not attained. This contradicts Lemma 9.128.4, part 2. $\square$

**Proposition 9.128.12 (the first-order constraint).** In the situation of Proposition 9.128.11, let $\rho_1$ and $\rho_A$ both be attained. Take $q_1 \in Q_1$ with $\nu(D_2) = \rho_A$, and $c \in H$ with $\nu(D_1 - c^p) = \rho_1$. Then
$$\nu(D_1 - c^p + D_2s^{p(p-1)}) > \rho_1,$$
although each of the two summands has the value $\rho_1$. So $-D_2s^{p(p-1)}/(D_1 - c^p)$ is a unit with the residue $1$. For $g \in H$ with $\nu(g) = \nu(s)$, this fixes the residue of $(s/g)^{p(p-1)}$ in terms of $a$, $A$, $q_1$, $c$ and $g$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct. The report notes that this is a constraint on the data, not a contradiction, since $k$ is algebraically closed.

This statement is not in Lean.

*Proof.* As in Proposition 9.128.11, part 1, $y_1^p - D_1 = D_2s^{p(p-1)} + aT_1/s^p$ with $\nu(aT_1/s^p) \ge V_1 > \rho_1$. So
$$y_1^p - c^p = (D_1 - c^p + D_2s^{p(p-1)}) + aT_1/s^p.$$
The element $y_1 - c$ is not $0$, since $y_1 = c$ would give $T_1 = cs \in L'$. So the left side has the value $p\nu(y_1 - c) \in p\Gamma$, by (I). By Lemma 9.128.4, part 1, the attained value $\rho_1$ is not in $p\Gamma$. If the bracket had the value $\rho_1$, the left side would have the value $\rho_1$ too. So the bracket has a value greater than $\rho_1$. Both summands have the value $\rho_1$: the first by the choice of $c$, the second because $\nu(D_2) + p(p - 1)\nu(s) = \rho_A + p(p - 1)\nu(s) = \rho_1$. $\square$

**Remark 9.128.13 (both radii not attained).** When $\rho_1$ and $\rho_A$ are both not attained, the test elements $y_1$ and $y_2$ of the proofs come as close as we like to the radii $\rho_1$ and $\rho_A$, as $q_1$ and $q_0$ vary. Lemma 9.128.4 only says that they never reach the radii. So the first-order test does not decide this subcase. If $D(H)$ is empty, every finite $\rho(h)$ with $h \in H$ is attained: by Corollary 9.124.11 a finite radius that is not attained makes $h^{1/p}$ a defect center of $H$. So when $D(H) = \emptyset$, only the subcase with both radii attained is left, and Proposition 9.128.12 applies to it.

Status: a remark of this project from the mg2g research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

### Part D. General representatives

We now leave the special shapes. Let $u$ satisfy (b), and let $N'/L'$ be a separable step of degree $p$ in $N$. By Proposition 9.124.30 and Lemma 9.124.32, $N' = L'(\psi)$ with a representative $f$: $\mathrm{AS}_a(T) = f(s)$ for some $T \in \psi + L'$ and $f \in H[X]$. For a Galois step we can take $a = 1$, and then the frame theory of Sections 9.32 and 9.75 applies. It gives an exact criterion for a generator in the coset $\psi + L'$. We write $\wp = \mathrm{AS}_1$.

**Proposition 9.128.14 (Galois steps: generators in the coset).** Assume that $u$ satisfies (b). Let $N' = L'(\psi)$ be a step with $\wp(\psi) = g \in L'$. Then $(H, L', s)$ is a frame (Definition 9.32.1), $[g]_{L'}$ is a defect class with $D = D_H(g) \le 0$, and the following are equivalent.

1. There is $T \in \psi + L'$ with $N' = h(H(T))$.
2. $[g]_{L'}$ contains a t-coordinate of $L'$ over $H$.
3. (C-step) of Theorem 9.75.2 holds for $[g]_{L'}$: $D$ is attained, $D - \delta \in \Gamma$, and, if $D < 0$, every polynomial maximizer satisfies (P-all).

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct, relative to Theorem 9.75.2.

This statement is not in Lean.

*Proof.* The frame. $H$ is henselian, contains $h(K_0)$, and has the value group $\Gamma$ and the residue field $k$, by (I). $L'$ is henselian and immediate over $H$. The element $s$ is a t-element over $H$ by (TT), and $L' = h(H(s))$, so $s$ is a t-coordinate of $L'$ over $H$. The step $N'/L'$ is immediate of degree $p$, so $\wp(\psi) = g$ is a defect step and $[g]_{L'}$ is a defect class. Theorem 9.128.1 with $a = 1$ gives $\operatorname{dist}(e, H) \le 0$ for each $e \in [g]_{L'}$, so $D \le 0$.

(2) implies (1). Let $e = \wp(T) \in [g]_{L'}$ be a t-coordinate of $L'$ over $H$, with $T = \psi + c$ and $c \in L'$. Then $h(H(T))$ contains $h(H(e)) = L'$ and $T$, so it contains $L'(T) = N'$. It lies in $N'$.

(1) implies (2). Let $T = \psi + c$ with $c \in L'$ and $h(H(T)) = N'$, and put $e = \wp(T)$. Then $e \in [g]_{L'}$ and $e \in L'$. The field $h(H(e))(T)$ is finite over a henselian field, so it is henselian, and it contains $H(T)$. Also $e \in H(T)$. So $h(H(T)) = h(H(e))(T)$, which has degree at most $p$ over $h(H(e))$. Now $h(H(e)) \subseteq L'$ and $[N' : L'] = p$, so $h(H(e)) = L'$. Then $e$ is transcendental over $H$, since $L'$ contains $s$, which is transcendental over $H$. By (TT), $e$ is a t-element over $H$. So $e$ is a t-coordinate of $L'$ over $H$.

(2) is equivalent to (3) by Theorem 9.75.2, which holds in every frame for a defect class with $D < \infty$. $\square$

When $D(H)$ is empty, $H$ is algebraically maximal (Theorem 9.124.28), and Theorem 9.75.8 applies to the frame $(H, L', s)$. It gives the three ways in which (C-step) can fail: (F-u), $D$ is not attained; (F-0), $D = 0$ is attained and $\delta \notin \Gamma$; (F-P), $D < 0$ is attained and some polynomial maximizer $F$ has an index $j \ge 2$ in $M(F)$ with $\beta_j(F) \notin p\Gamma$.

Proposition 9.128.14 concerns the generators in the coset $\psi + L'$, and their multiples $j\psi$ with $j \in \mathbb F_p^\times$, which give the same criterion. A partner of $u$ need not lie in such a coset. So a failure of (C-step) at the step $N/L'$ excludes only the partners of this form.

The twisted steps with $a \ne 1$ are the non-Galois ones, up to a rescaling.

**Lemma 9.128.15 (when a twisted step is Galois).** Let $N' = L'(\psi)$ be a step with $\psi^p - a\psi = b$, $a \in K_0^\times$ and $b \in L'$. Then $N'/L'$ is Galois if and only if $\nu(a) \in (p - 1)\Gamma$. In that case $a = \lambda^{p-1}$ with $\lambda \in H$, and $\varphi = \psi/\lambda$ satisfies $\wp(\varphi) = b/\lambda^p$. Also $h(H(\lambda\varphi')) = h(H(\varphi'))$ for each $\varphi' \in \varphi + L'$. So Proposition 9.128.14 applies to the step, with the class $[b/\lambda^p]_{L'}$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Let $\lambda$ be a root of $X^{p-1} = a$ in an algebraic closure. For $l \in \mathbb F_p$, $(\psi + l\lambda)^p - a(\psi + l\lambda) = b + l\lambda(\lambda^{p-1} - a) = b$. So the roots of $X^p - aX - b$ are the $p$ distinct elements $\psi + l\lambda$. Hence $N'/L'$ is Galois if and only if $\lambda \in N'$. If $\lambda \in N'$, then $\nu(\lambda) = \nu(a)/(p - 1)$ lies in $\Gamma$ by (I), so $\nu(a) \in (p - 1)\Gamma$. Conversely, let $\nu(a) = (p - 1)\gamma$ with $\gamma \in \Gamma$, and take $d \in K_0$ with $\nu(d) = \gamma$. Then $a/d^{p-1}$ is a unit of $H$. Its residue has a $(p - 1)$-th root in $k$, since $k$ is algebraically closed. Since $p - 1$ is prime to $p$, this root is a simple root of the reduced polynomial, and Hensel's lemma in the henselian field $H$ gives a $(p - 1)$-th root of $a/d^{p-1}$ in $H$. So $\lambda \in H$. Then $\lambda^p\varphi^p - a\lambda\varphi = b$, and $a\lambda = \lambda^p$, so $\lambda^p(\varphi^p - \varphi) = b$. The last claim holds because $\lambda \in H^\times$. $\square$

So the twisted theory of Section 9.124 with $a \ne 1$ matters exactly for the non-Galois steps, where $\nu(a) \notin (p - 1)\Gamma$. There $H(\lambda)/H$ is tame and totally ramified, of degree the order of $\nu(a)/(p - 1)$ modulo $\Gamma$, with the value group $\Gamma + \mathbb Z\nu(a)/(p - 1)$. The frame results of Sections 9.32 and 9.75 would apply over $H(\lambda)$, read with the larger value group, as Section 9.75 allows for frames over $k(y)$. Whether $s$ stays a t-coordinate over $H(\lambda)$, and how a generator descends from $N'(\lambda)$ to $N'$, are open. Theorems 9.128.1 and 9.128.3 and Lemma 9.128.4 are the twisted forms of the sufficient directions, and they need no base change.

For an additive representative with $n + 1$ terms the two moves of Part C generalize. The move reduces the top coefficient. The test asks whether the top coefficient is close to $H^p$.

**Proposition 9.128.16 (additive moves and the level-$n$ test).** Let $N'$ be a step, and let $T \in N' \setminus L'$ with $N' = L'(T)$ and
$$\mathrm{AS}_a(T) = \sum_{i=0}^nD_is^{p^i} + E, \qquad D_i, E \in H,\ D_n \ne 0,\ n \ge 1.$$
Put $\omega_i = \nu(D_i) + p^i\delta$, with $\omega_i = \infty$ if $D_i = 0$.

1. If $u$ satisfies (b), then $\min_i\omega_i \le \kappa$.
2. (The move.) For $q \in H$, the element $T' = T - qs^{p^{n-1}}$ satisfies $\mathrm{AS}_a(T') = (D_n - q^p)s^{p^n} + (D_{n-1} + aq)s^{p^{n-1}} + \sum_{i < n-1}D_is^{p^i} + E$. If $\nu(q^p) = \nu(D_n)$, the new term $aqs^{p^{n-1}}$ has the weight $\nu(a) + \omega_n/p$. If $\omega_n \le \kappa$, this weight is at least $\omega_n$, with equality if and only if $\omega_n = \kappa$.
3. (The test.) Put $y_n = T/s^{p^{n-1}}$ and $\rho_n = \rho(D_n)$, and let $\rho_n$ be finite. Then
$$y_n^p - D_n = \frac{aT + E + \sum_{l < n}D_ls^{p^l}}{s^{p^n}}.$$
If $u$ satisfies (b), its value is at most $\rho_n$, with equality only if $\rho_n$ is attained. So if each of the numbers $\nu(a) + \nu(T) - p^n\nu(s)$, $\nu(E) - p^n\nu(s)$ and $\nu(D_l) + (p^l - p^n)\nu(s)$ for $l < n$ exceeds $\rho_n$, then (b) fails for $u$.
4. If $u$ satisfies (b), the least weight of any representative, additive or not, is attained only at indices that are powers of $p$ (Proposition 9.26.18, part 2). The index $i = 0$ of the additive numbering is the Hasse index $1$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* (1) The polynomial $f = \sum_iD_iX^{p^i} + E$ is a representative of the step $L'(T)$, and its weights are the $\omega_i$ (Part A). Theorem 9.128.1 gives $\mu_f = \min_i\omega_i \le \kappa$. (2) $\mathrm{AS}_a(qs^{p^{n-1}}) = q^ps^{p^n} - aqs^{p^{n-1}}$, and $\mathrm{AS}_a$ is additive. With $\nu(q) = \nu(D_n)/p$ the new weight is $\nu(a) + \nu(D_n)/p + p^{n-1}\delta = \nu(a) + \omega_n/p$. The inequality $\nu(a) + \omega_n/p \ge \omega_n$ means $(p - 1)\omega_n/p \le \nu(a)$, that is, $\omega_n \le \kappa$, with equality in the same case. (3) Divide $T^p = aT + \mathrm{AS}_a(T)$ by $s^{p^n}$, and apply Lemma 9.128.4, part 2, to $y_n \in N$ and $h = D_n$. (4) This is Proposition 9.26.18, part 2, with $B = H$ and $W = s$, which is a t-element by (TT). $\square$

For $n = 1$ and $E \in \mathrm{AS}_a(H)$, part 2 is the choice of $\beta$ in Theorem 9.124.36, and part 3 is its part 3. Theorem 9.128.9 is the case $n = 2$, $D_1 = 0$ and $E = 0$, carried out in full.

### Part E. Empty $D(H)$ and the questions of Section 9.59

Section 9.124 left open whether $D(H)$ is empty for a first entry with (b) of a field of $X^{\rm b}$. Section 9.59 studied first coordinates $s_1$ whose first level $E_{s_1} = h(k(x, s_1))$ is separable-algebraically maximal. The two questions meet. For $s_1 = u$ we have $E_{s_1} = H$, and the field $N_2$ of Section 9.59 is our $N$.

**Proposition 9.128.17 (empty $D(H)$ and Section 9.59).** Let $F$ lie in cell 4 with $\tau(F) = 2$, let $u \in N$ be transcendental over $K_0$, and put $s_1 = u$.

1. $D(H)$ is empty if and only if $u$ satisfies condition (i) of Section 9.59, if and only if $H$ is algebraically maximal (Theorem 9.124.28). Also $u$ satisfies (FD) (Theorem 9.59.4, part 2).
2. In Case I of Proposition 9.124.24, $N/H$ is separable.
3. Let $F \in X_x$, let $u$ be in Case I, and let $D(H)$ be empty. Then $u$ satisfies (b), and $u$ gives a positive answer to Question 9.59.28 at $F$. Condition (ii) of Section 9.59 fails for $u$. So (DEG-p) fails for every tower of Theorem 9.59.22, part 1, built on $s_1 = u$, and Question 9.59.26 has a negative answer.
4. Equivalently: if Question 9.59.26 has a positive answer, then every first entry $u$ of Case I of a witness of $X^{\rm b}$ has $D(H) \ne \emptyset$. Then $H$ has defect centers, and $N$ meets none of their defect balls.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct, relative to Theorem 9.59.22 (and so to Theorem 2.6.8 [ER2] and Proposition 9.59.20) and to Corollary 9.70.4. We apply the repair R6 of the report: the answer to Question 9.59.28 is positive at the field $F$, and $F$ lies in cell 4 by Lemma 9.118.4, part 3.

This statement is not in Lean.

*Proof.* (1) Condition (i) for $s_1 = u$ says that $E_u = H$ is separable-algebraically maximal. Theorem 9.124.28 gives the equivalences. Since $\tau(F) = 2$, $u$ satisfies (FD) by Theorem 9.59.4, part 2.

(2) By Proposition 9.124.24, $N/h(H(t_v))$ is separable. The extension $h(H(t_v))/H$ is separable, since $H(t_v)/H$ is purely transcendental and a henselization is a separable algebraic extension. Separability is transitive.

(3) $F$ lies in cell 4 by Lemma 9.118.4, part 3. $D(H) = \emptyset$ gives (b) by Corollary 9.124.9, so $F \in X^{\rm b}$. By parts 1 and 2, $s_1 = u$ is transcendental over $K_0$ and satisfies (FD) and (i), and $N/E_{s_1}$ is separable. This is a positive answer to Question 9.59.28 at $F$. Condition (ii) for $s_1 = u$ says that $N = h(H(s))$ for some $s \in N$. By (HF) this means that $s$ is a partner of $u$, and Theorem 9.124.15, part 1, says that $u$ has none. The hypotheses of Theorem 9.59.22 hold: (FD), (i), and $N_2/E_{s_1}$ separable. Its part 1 gives a tower. (AM-tame) holds by Theorem 9.70.3. If (DEG-p) held for a tower, part 2 of Theorem 9.59.22 would give (ii). So (DEG-p) fails for each such tower. Fix one, and put $B' = E_u(y) = h(k(y, u))$. By Corollary 9.70.4, part 2, $B'$ is algebraically maximal. At a step $i$ where (DEG-p) fails, $L_i$ has a t-coordinate $W$ over $B'$, so $(B', L_i, W)$ is a frame over $k(y)$, and $[g_i]_{L_i}$ has no representative of degree $p$ form with a $B'$-point in any frame $(B', L_i, W')$. This is a negative answer to Question 9.59.26. By the Status of Theorem 9.59.22, (C-step) of Theorem 9.75.2 fails at that step. (4) is the contrapositive of part 3, and the last sentence is Theorem 9.124.5 with (b). $\square$

This is the analogue on $X^{\rm b}$ of Corollary 9.59.23 on (O2). The frame of part 3 is $(B', L_i, W)$ over $k(y)$, with the base $E_u(y)$. It is not the frame $(H, L', s)$ of Proposition 9.128.14. So the failure of (C-step) in part 3 and the question at the end of Part D are related, but they are not the same question.

### Part F. Case II

Case II of Proposition 9.124.24 is $u \in N^p(x)$. By (PB), $(x, t_1, t_2)$ is a $p$-basis of $N$, so $x$ is $p$-independent in $N$. So the monomials $x^i$ with $i \in \{0, \dots, p - 1\}^m$ form a basis of $N^p(x)$ over $N^p$, and $u = \sum_ix^iw_i^p$ with unique $w_i \in N$. Section 9.124 showed that such a $u$ has no partner. Here we show that the steps over a second level are never all separable, and that (b) forces a tie in the expansion.

**Proposition 9.128.18 (Case II is inseparable over every second level).** Let $u$ be in Case II. For every $s \in N$ transcendental over $H$, the extension $N/h(H(s))$ is finite and not separable. Also $N/H$ is not separable.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Put $L_s = h(H(s))$. The field $L_s(t_1, t_2)$ is finite over the henselian field $L_s$, so it is henselian, and it contains $F$. So $N = L_s(t_1, t_2)$ is finite over $L_s$. The field $k(x, u, s)$ is purely transcendental over the perfect field $k$, so $(x, u, s)$ is a $p$-basis of it. By Lemma 3.60.3, part 3, it is also a $p$-basis of the separable algebraic extension $L_s$. If $N/L_s$ were separable, then $N = N^pL_s = N^p(x, u, s) = N^p(x, s)$, since $u \in N^p(x)$. Then $[N : N^p] \le p^{m+1}$. But $[N : N^p] = p^{m+2}$ by (PB).

If $N/H$ were separable, the finitely generated subextension $H(t_1, t_2)/H$ would be separably generated. It has transcendence degree $1$, so it has a separating transcendence basis $\{s\}$ with $s \in H(t_1, t_2)$. Then $t_1$ and $t_2$ are separable algebraic over $H(s)$. Now $F \subseteq H(t_1, t_2) \subseteq N$, so $N = h(H(t_1, t_2)) = L_s(t_1, t_2)$, which is separable over $L_s$. This contradicts the first part. $\square$

So in Case II, between a second level $L'$ and $N$ there is always a purely inseparable immediate step. Theorem 9.124.36, Theorem 9.128.5 and Proposition 9.128.14 do not reach such steps.

**Theorem 9.128.19 (Case II with (b) forces a tie).** Let $u$ be in Case II with $u = \sum_ix^iw_i^p$. Put $\delta_i = \operatorname{dist}(w_i, H)$, with $\delta_i = \infty$ if $w_i \in H$, put $m_0 = \min_i(\nu(x^i) + p\delta_i)$, and put $r = \operatorname{dist}(u, H^p(x))$.

1. $r$ is finite. If $u$ satisfies (b), then $r = m_0$ and $r$ is not attained.
2. If $u$ satisfies (b), the minimum $m_0$ is attained at two or more indices $i$. Equivalently, if it is attained at exactly one index, then (b) fails for $u$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Orthogonality. The values $\nu(x^i)$ with $i \in \{0, \dots, p - 1\}^m$ lie in distinct cosets of $p\Gamma$, because $\nu(x_1), \dots, \nu(x_m)$ is a basis of $\Gamma$. By (I), every nonzero $z \in N$ has $\nu(z) \in \Gamma$, so $\nu(x^iz^p) \in \nu(x^i) + p\Gamma$. So for $z_i \in N$, not all $0$,
$$\nu\left(\sum_ix^iz_i^p\right) = \min_i(\nu(x^i) + p\nu(z_i)).$$

(1) The field $H^p(x)$ is the sum $\sum_ix^iH^p$. By Corollary 9.124.20 the closure of $H^p$ is $\hat H^p$. The space $\sum_ix^i\hat H^p$ is finite dimensional over the complete field $\hat H^p$, so it is closed, and it contains the closure of $H^p(x)$. By Theorem 9.124.18, part 2, $\hat H/H$ is separable and $[\hat H : \hat H^p] = p^{m+1}$, so $(x, u)$ is $p$-independent in $\hat H$, and $u \notin \sum_ix^i\hat H^p$. So $u$ is not in the closure of $H^p(x)$, and $r$ is finite.

Assume (b). Not all $w_i$ lie in $H$, since $u \notin H^p(x)$. If $w_i \notin H$, then $w_i$ is transcendental over $H$ by (AC), and $\delta_i$ is finite and not attained by (TT). Let $c_i \in H$. Then $u - \sum_ix^ic_i^p = \sum_ix^i(w_i - c_i)^p$, and by orthogonality its value is $\min_i(\nu(x^i) + p\nu(w_i - c_i))$. Choosing $c_i$ close to $w_i$, and $c_i = w_i$ when $w_i \in H$, makes this value tend to $m_0$. So $r \ge m_0$. Let $i_*$ be an index with $\nu(x^{i_*}) + p\delta_{i_*} = m_0$. Then $w_{i_*} \notin H$, and $\nu(x^{i_*}) + p\nu(w_{i_*} - c_{i_*}) < m_0$ for every $c_{i_*} \in H$. So every value is less than $m_0$. Hence $r = m_0$, and $r$ is not attained.

(2) Assume (b), and suppose that the minimum is attained only at $i_0$. For $i \ne i_0$ choose $c_i \in H$ with $\nu(x^i) + p\nu(w_i - c_i) > m_0$. This is possible: take $c_i = w_i$ if $w_i \in H$, and otherwise use $\nu(x^i) + p\delta_i > m_0$. Put
$$h' = \frac{u - \sum_{i \ne i_0}x^ic_i^p}{x^{i_0}} \in H.$$
Then $w_{i_0}^p - h' = \sum_{i \ne i_0}x^i(c_i^p - w_i^p)/x^{i_0}$, whose value is greater than $m_0 - \nu(x^{i_0}) = p\delta_{i_0}$. For $c \in H$, $h' - c^p = (u - \sum_{i \ne i_0}x^ic_i^p - x^{i_0}c^p)/x^{i_0}$. The numerator is $u$ minus an element of $H^p(x)$, so its value is at most $r$. So $\rho(h') \le r - \nu(x^{i_0}) = p\delta_{i_0}$, which is finite. Hence $\nu(w_{i_0}^p - h') > \rho(h')$, against Lemma 9.128.4, part 2. $\square$

In the tie case, two indices $i \ne j$ have $\nu(x^i) + p\delta_i = \nu(x^j) + p\delta_j$. Then $p(\delta_i - \delta_j) = \nu(x^j) - \nu(x^i)$ lies in $\Gamma \setminus p\Gamma$, so $\delta_i - \delta_j \in \frac1p\Gamma \setminus \Gamma$. The numbers $\delta_i$ themselves need not lie in $\frac1p\Gamma$. For example, with $m = 1$ and $p = 2$, $u = w_0^2 + x_1w_1^2$ satisfies (b) only if $\delta_0 = \delta_1 + \nu(x_1)/2$.

The tie has a second reading over a larger base.

**Proposition 9.128.20 (a defect center over $H(x^{1/p})$).** Let $u$ be in Case II and satisfy (b). Then $\eta = u^{1/p} = \sum_ix^{i/p}w_i$ lies in $N(x^{1/p})$, and $\operatorname{dist}(\eta, H(x^{1/p})) = r/p$ is finite and not attained. So $\eta$ is a defect center of the henselian field $H(x^{1/p})$ that lies in $N(x^{1/p})$.

Status: a result of this project from the mg2g research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The field $H(x^{1/p})$ is the sum $\sum_ix^{i/p}H$, and it is henselian as a finite extension of $H$. For $c_i \in H$, $(\eta - \sum_ix^{i/p}c_i)^p = u - \sum_ix^ic_i^p$. So $\operatorname{dist}(\eta, H(x^{1/p})) = r/p$, and it is finite and not attained by Theorem 9.128.19, part 1. The element $\eta$ is algebraic over $H(x^{1/p})$. So $\eta$ is a defect center in the sense of Definition 9.124.1. $\square$

This is a statement over the base $H(x^{1/p})$, not over $H$. So Theorem 9.124.5 does not apply to it, and it does not by itself make (b) fail.

### What stays open

M2 (Definition 9.113.1, part 2) is not proved. HR-NG2 is not proved. Target T5 is not proved, and the open problem of this volume, $\mathrm{Res}(p, 4)$ (Definition 2.2.1, Conjecture 2.2.2), is not proved. These items stay open.

1. The boundary of the shape $As^{p^2}$ (Theorem 9.128.9, part 4): under (b), with $\rho_A$ finite, $\rho_1 = \rho_A + p(p - 1)\nu(s) \le R_1$, with
   - (a) $\rho_1$ and $\rho_A$ both attained, and then the constraint of Proposition 9.128.12 holds; this is the only subcase when $D(H)$ is empty (Remark 9.128.13);
   - (b) both not attained.
   It is open whether either subcase occurs in a field of $X^{\rm b}$. No field that realizes it has been constructed.
2. The tie at both levels. On the boundary both tests of Part C are tied. The test at the top level, with $y_2$, is tied through the lower cross term $D_1's^p/s^{p^2}$, whose margin is $0$ (the proof of Proposition 9.128.11, part 2). The test at the middle level, with $y_1$, is tied through the upper cross term $D_2s^{p(p-1)}$, whose value is $\rho_A + p(p - 1)\nu(s) = \rho_1$ (the proof of Proposition 9.128.11, part 1). So the boundary is where each test is tied by the term of the other level. This suggests that in the level-$n$ test of Proposition 9.128.16 a cross term $D_ls^{p^l}/s^{p^n}$ with $l < n$, and a higher term at the lower level, can each reach exactly the radius, and that neither the move nor the test then decides the case. This is a heuristic for $n = 2$ only. Nothing is claimed for $n \ge 3$.
3. Part 3 of Theorem 9.124.36 when $E \notin \mathrm{AS}_a(H) + A'H^p$ (Corollary 9.128.7 covers the other $E$). This includes every case with $\nu(A') \notin p\Gamma$.
4. (PQ$_{\rm b}$) for general representatives:
   - (a) additive representatives with $n \ge 2$, beyond the shape (C);
   - (b) representatives that are not additive (by Proposition 9.26.18, part 2, the least weight still sits at powers of $p$);
   - (c) for Galois steps, whether (C-step) can fail at a step $N'/L'$ of a witness of $X^{\rm b}$ (Proposition 9.128.14). At a first entry of Case I with $D(H)$ empty, (C-step) does fail at some step of a tower of Theorem 9.59.22 over $E_u(y)$ (Proposition 9.128.17, part 3). That is a different frame, so the two questions are related but not the same;
   - (d) partners outside the cosets $\psi + L'$;
   - (e) non-Galois twisted steps, where $\nu(a) \notin (p - 1)\Gamma$: the frame theory over $H(\lambda)$ and the descent to $H$;
   - (f) steps of degree $p^e$ with $e \ge 2$ that do not split over $L$ (item 3(c) of Section 9.124).
5. Whether $D(H)$ is empty for some first entry of Case I of a witness of $X^{\rm b}$. If it is, then, relative to Theorem 9.59.22, Question 9.59.28 has a positive answer at that field and Question 9.59.26 has a negative answer (Proposition 9.128.17).
6. Case II: whether (b) can hold with a tie in the expansion $u = \sum_ix^iw_i^p$ (Theorem 9.128.19). The steps above a second level are then never all separable (Proposition 9.128.18), so Theorem 9.124.36 does not reach them.
7. (NB): whether $X^{\rm nb}$ is empty.
8. (MG)$_2$ itself, through Corollary 9.124.17.

Item 3(b) of "What stays open" in Section 9.124 is settled for part 2 of Theorem 9.124.36 by Theorem 9.128.5. Item 5 there, the gap of Remark 9.124.43, is reduced to item 1 above.

### Exercises

1. Show that $p$ divides $\binom{p^l}{j}$ for $0 < j < p^l$. Conclude that an additive polynomial $\sum_iD_iX^{p^i}$ has $f^{[p^i]} = D_i$ and no other nonzero Hasse derivatives of positive order. *Hint:* $(1 + X)^{p^l} = 1 + X^{p^l}$ in characteristic $p$, and $f^{[j]}(X)$ is the coefficient of $Y^j$ in $f(X + Y)$.
2. Check the four identities before Lemma 9.128.8: $V_1 = R_1 + (p - 1)\xi$, $\nu(a) + \nu(A)/p = R_1 - (p - 1)(\Theta - \delta)$, $V' - R_2' = p(p - 1)\xi - (p - 1)(\Theta - \delta)$ and $R_1 + p\delta = \kappa - (\Theta - \delta)$. *Hint:* write everything in $\nu(a)$, $\nu(A)$, $\delta$ and $\nu(s)$.
3. Let $h \in H$ with $\nu(h) \notin p\Gamma$. Show that $\rho(h) = \nu(h)$ and that it is attained. Check that this agrees with Lemma 9.128.4, part 1. *Hint:* $\nu(h - c^p) = \min(\nu(h), p\nu(c))$.
4. In Theorem 9.128.5, part 4, show that $I$ is nonempty if and only if $\nu(A') + p\delta > \kappa$. Then work out Example 9.128.6 with $p = 3$, $\nu(a) = 0$, $\nu(A') = 1$ and $\Gamma = \mathbb Z$, and find the $\delta$ for which $\Gamma$ misses $I$. *Hint:* the length of $I$ is $\nu(A') + p\delta - \kappa$.
5. In Example 9.128.10, take $\rho_A = 9/4$. For which $\rho_1$ is the data in each of the four cases? *Hint:* compare $\rho_1$ with $9/4$, $5/2$ and $3$.
6. Let $p = 3$ and $a = x_1^2$. Show that the step $\psi^3 - a\psi = b$ is Galois, and find $\lambda$. For $a = x_1$, show that it is not. *Hint:* Lemma 9.128.15 and $\nu(x_1) \notin 2\Gamma$.
7. In the proof of Proposition 9.128.18, show that $N^pL_s = N$ when $N/L_s$ is finite and separable. *Hint:* $N^pL_s$ lies between $L_s$ and $N$, and $N$ is purely inseparable over it.

### What this section does not prove

1. It does not prove M2 (Definition 9.113.1, part 2). It does not prove (MG)$_2$, HR-NG2 or Target T5.
2. It does not prove $\mathrm{Res}(p, 4)$. The open problem of this volume (Definition 2.2.1, Conjecture 2.2.2) stays open.
3. It does not prove (NB) or (PQ$_{\rm b}$).
4. It does not close the boundary of Theorem 9.128.9, part 4, and it constructs no field that realizes the shape (C).
5. It does not prove part 3 of Theorem 9.124.36 when $E \notin \mathrm{AS}_a(H) + A'H^p$.
6. It does not claim that $N' \ne h(H(T_\beta))$ when $\beta$ does not work in Theorem 9.128.5.
7. It does not decide whether $D(H)$ is empty for a first entry with (b), and it does not answer Question 9.59.26 or Question 9.59.28 outright.
8. It does not decide whether (b) can hold in Case II.
9. The tie at both levels in item 2 of "What stays open" is a heuristic. It is not a proved statement for any $n \ge 3$.
10. It does not change the earlier sections. It does not formalize any statement in Lean.

### The next step

The tests come in this order.

1. The boundary of the shape $As^{p^2}$ with both radii attained. This is the only subcase when $D(H)$ is empty, and Proposition 9.128.12 fixes a residue there. Look for a second-order term, or for a field that realizes it.
2. Whether $D(H)$ can be empty on $X^{\rm b}$. A field with this property would give the answers of Proposition 9.128.17.
3. The tie case of Case II, through the defect center of Proposition 9.128.20 over $H(x^{1/p})$.
4. Part 3 of Theorem 9.124.36 for $E \notin \mathrm{AS}_a(H) + A'H^p$.

### Status

- Theorem 9.128.1, Corollary 9.128.2, Theorem 9.128.3, Lemma 9.128.4, Theorem 9.128.5, Corollary 9.128.7, Lemma 9.128.8, Theorem 9.128.9, Propositions 9.128.11 and 9.128.12, Remark 9.128.13, Proposition 9.128.14, Lemma 9.128.15 and Propositions 9.128.16 to 9.128.20 come from the safe list of the referee report on the mg2g research notes. The report found no false claim and no gap. Its repairs, which we apply: the consequence of Lemma 9.128.4 for (C) is equivalent to the last two sentences of Proposition 9.124.42, part 2, and is not a new case (R1); the paragraph after Theorem 9.128.3 says "under (b)" and cites Proposition 9.26.18, part 3, and the weights $\nu(A) + n\nu(s) + j(\delta - \nu(s))$ (R2); in Theorem 9.128.5, part 4, "$\beta$ works" means $\omega_0 < \omega_1$ (R3); in Proposition 9.128.11, part 2, the attainment of $\rho_1$ does not depend on $q_1$ (Lemma 9.128.8, part 2), $q_1$ is chosen first and $c$ second (R4); the obstruction after the level-$n$ test is a heuristic, both levels tie on the boundary, and nothing is claimed for $n \ge 3$, so it appears in item 2 of "What stays open" (R5); Proposition 9.128.17 gives a positive answer to Question 9.59.28 at $F$ only, and cites Lemma 9.118.4, part 3 (R6). We also add, from the report, the observation after Corollary 9.128.7 that $\nu(A') \notin p\Gamma$ excludes $f(H) \cap \mathrm{AS}_a(H)$ without (b), and the remark after Proposition 9.128.17 on the two frames.
- The notes restate Proposition 9.26.6 as their first theorem. We cite Proposition 9.26.6 and do not restate it.
- Computation: the value arithmetic of Theorem 9.128.9 and Proposition 9.128.11 was checked with exact rationals by a python3 script of the mg2g research notes (server1, `~/t5-mg2g/regions.py`, 200000 samples with $p \in \{2, 3, 5\}$) and, independently, by a script of the referee report (server1, `~/t5-mg2gref/check.py`, 150000 samples with $p \in \{2, 3, 5, 7\}$, together with the arithmetic of Theorem 9.128.5, part 4). Both passed all their assertions. They cover only the arithmetic of values, not the field theory, and no proof here depends on them.
- Written for this section: the motivation of each part, Examples 9.128.6 and 9.128.10, the exercises, and the list in "What stays open".
- Relativity: the results rest on the cited handbook statements, each with its own status. Proposition 9.128.14 is relative to Theorem 9.75.2. Proposition 9.128.17 is relative to Theorem 9.59.22, hence to Theorem 2.6.8 [ER2] and Proposition 9.59.20, and to Corollary 9.70.4. Everything uses Section 9.124, which uses Sections 9.8, 9.24, 9.44, 9.85, 9.93, 9.113 and 9.118.
- No proof uses SecondLevelExchange, AlgebraicTypeTermination, Remark 9.86.16, (LOC*), Lemma 9.8.13 or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one theme. Condition (b) makes the first level $H$ a hard wall for every element of a step. The twisted bound says that no element of the class of a step comes closer to $H$ than $\kappa$, and the Frobenius test says that no $p$-th power in $N$ comes closer to an element of $H$ than $H^p$ does. Both are forms of (AC) and of the defect-ball criterion of Section 9.124. For $a = 1$ the first is the familiar bound $D \le 0$ for Artin-Schreier defect, as in Kuhlmann's distance theory of Artin-Schreier defect extensions. The two moves of Part C are the first two digits of the Frobenius reduction of Section 4.3, carried out over $H$, which has no valued $p$-basis. The walls leave only a hypersurface of values open.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma (Chapter 4), in Lemmas 9.128.4 and 9.128.15.
- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Theorem 2.6.8, through Theorem 9.59.22, in Proposition 9.128.17.

Cross-references: Section 2.2 (Definition 2.2.1, Conjecture 2.2.2), Section 2.6 (Theorem 2.6.8), Section 3.60 (Lemma 3.60.3), Section 4.3, Section 9.26 (Definition 9.26.2, Propositions 9.26.6 and 9.26.18), Section 9.32 (Definition 9.32.1, Proposition 9.32.3), Section 9.59 (conditions (i), (ii) and (FD), Theorem 9.59.4, Proposition 9.59.20, Theorem 9.59.22, Corollary 9.59.23, Questions 9.59.26 and 9.59.28), Section 9.70 (Theorem 9.70.3, Corollary 9.70.4), Section 9.75 (Theorems 9.75.2 and 9.75.8), Section 9.113 (Definition 9.113.1), Section 9.118 (Lemma 9.118.4), Section 9.124 (Definition 9.124.1, Theorem 9.124.5, Corollaries 9.124.9, 9.124.11, 9.124.17, 9.124.19 and 9.124.20, Theorems 9.124.15, 9.124.18 and 9.124.28, Propositions 9.124.24, 9.124.27, 9.124.30, 9.124.41 and 9.124.42, Lemmas 9.124.31, 9.124.32 and 9.124.33, Corollaries 9.124.35 and 9.124.39, Theorem 9.124.36, Remark 9.124.43).
