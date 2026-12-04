---
title: Temkin's theorem for complete fields
nodes: []
sources: [Tem13, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Temkin's theorem for complete fields

Section 7.4 uses two results of Temkin's paper [Tem13] on inseparable local uniformization. Theorem 7.4.13 quotes [Tem13, Theorem 3.2.6] on analytic curves, and Theorem 7.4.37 quotes [Tem13, Proposition 3.1.7] on conjugates. The core of [Tem13, Theorem 3.2.6] is [Tem13, Theorem 3.2.3]: a complete field $K$ of transcendence degree one and of type 4 over a deeply ramified complete field $k$ is the closure of $l(T)$, for a field $l \subseteq K$ that is finite over $k$ and one element $T \in K$. The aim of this section is a full proof of the field form of [Tem13, Theorem 3.2.3] when the residue field of $k$ is algebraically closed. It uses no analytic geometry: discs, points and affinoid domains become complete fields, distances and Galois groups.

Temkin's proof has three ingredients. The first is a theorem from an earlier paper [Tem3, Theorem 6.3.1(i)]: over a base whose value group is divisible and whose residue field is algebraically closed, a one-dimensional field of type 4 that is split over the base is the closure of $k(T)$. The second is the split criterion [Tem13, Corollary 3.1.11] and the theorem of Ax and Sen. The third is an assembly. It passes from the closure of the tame closure of $k$ down to $k$ with a theorem of Ducros on tame forms of discs, and Theorem 7.4.41 is the field form of that step.

This section starts with the second ingredient, because the others use it. It proves [Tem13, Proposition 3.1.7] by a Sylow argument (Proposition 7.13.5), and so the quoted Theorem 7.4.37 is now a theorem with a proof in this handbook. It proves the split criterion (Corollary 7.13.9) and the theorem of Ax and Sen in the form that Temkin uses (Theorem 7.13.10). The first ingredient, Theorem A of this section, and the assembly are not yet written in this section. Until they are, Theorem 7.4.13 stays a quoted input of the chapter.

The section is item C26 of tamnd/singularity-handbook#715. Its Lean form is boxes K3 and K4 of tamnd/singularity-lean#673.

### Setting and notation

The letters of this section are local to it. As in the last subsection of Section 7.4, we fix an algebraically closed field $\Omega$ of characteristic $p$, complete for a valuation $\nu$ of rank one with real values. All fields of this section are subfields of $\Omega$. Closures are closures in $\Omega$. For a subfield $L$, $\tilde L$ is the algebraic closure of $L$ in $\Omega$, and $\Gamma_L = \nu(L^\times)$ is the value group of $L$. For $x \in \Omega$ and a subset $A$ of $\Omega$ we use the distance $\operatorname{dist}(x, A) = \sup_{a \in A}\nu(x - a)$ of Section 7.2. It is a value in $\mathbb{R} \cup \{\infty\}$. The distance is *attained* if $\nu(x - a) = \operatorname{dist}(x, A)$ for some $a \in A$. A subfield is *closed* if it contains each limit in $\Omega$ of a sequence of its elements. A subfield of $\Omega$ is closed if and only if it is complete.

**Bases.** A *base* is a closed and perfect subfield $k$ of $\Omega$ on which $\nu$ is not trivial. A field that is algebraic over a perfect field is perfect. So a field that is finite over a base is again a base, by (F1).

Temkin writes the valuation as an absolute value. With $|a| = e^{-\nu(a)}$, an inequality $|a| \le |b|$ of [Tem13] or [Tem3] reads $\nu(a) \ge \nu(b)$ here, and an infimum of absolute values is a supremum of values. In [Tem13, Section 3.1], a complete field $k$ is *deeply ramified* if it is not discretely valued and each element of $k^\circ = \{a : \nu(a) \ge 0\}$ is a $p$-th power modulo $pk^\circ$. We saw after Theorem 7.4.37 that in characteristic $p$ a base is deeply ramified. The converse holds as well: in characteristic $p$ we have $pk^\circ = 0$, so a deeply ramified field is perfect.

We use the ultrametric inequality in the following form many times. Let $x, y \in \Omega$ and let $A \subseteq \Omega$. For $a \in A$ we have $\nu(x - a) \ge \min(\nu(x - y), \nu(y - a))$. We take the supremum over $a \in A$ and get
$$\operatorname{dist}(x, A) \ge \min(\nu(x - y), \operatorname{dist}(y, A)). \qquad (1)$$
If $\nu(x - y) > \operatorname{dist}(x, A)$, then $\nu(y - a) = \nu(x - a)$ for each $a \in A$, because $\nu(x - a) \le \operatorname{dist}(x, A) < \nu(x - y)$. So then $\operatorname{dist}(y, A) = \operatorname{dist}(x, A)$.

**Lemma 7.13.1 (conjugates keep the value).** Let $K$ be a closed subfield of $\Omega$.

1. Let $E$ be a field with $K \subseteq E \subseteq \tilde K$, and let $\tau \colon E \to \Omega$ be a field embedding over $K$. Then $\nu(\tau(a)) = \nu(a)$ for each $a \in E$.
2. Let $\alpha \in \tilde K$, and let $\alpha'$ be a conjugate of $\alpha$ over $K$. Then $\nu(\alpha' - c) = \nu(\alpha - c)$ for each $c \in K$, and $\nu(\alpha - \alpha') \ge \operatorname{dist}(\alpha, K)$.
3. If $x \in \Omega$ and $x \notin K$, then $\operatorname{dist}(x, K)$ is a real number.

Status: standard, with a proof here. The only input is (F1).

Lean: part 1 is `Singularity.T3ClosurePDegree.isHenselianIn_of_isClosed` (tamnd/singularity-lean#811), in the form `Singularity.T3AxSenTate.IsHenselianIn`: conjugates over a closed subfield have the same value. Parts 2 and 3 are part of box K3 of tamnd/singularity-lean#673, not started.

*Proof.* (1) Let $a \in E$. The field $K(a)$ is finite over $K$. Put $w(b) = \nu(\tau(b))$ for $b \in K(a)$. Since $\tau$ is an injective ring homomorphism, $w$ is a valuation on $K(a)$. It agrees with $\nu$ on $K$, because $\tau$ fixes $K$. The field $K$ is complete, so by (F1) the valuation $\nu$ of $K$ has exactly one extension to $K(a)$. So $w = \nu$ on $K(a)$, and $\nu(\tau(a)) = \nu(a)$.

(2) There is an embedding $\tau \colon K(\alpha) \to \Omega$ over $K$ with $\tau(\alpha) = \alpha'$ [Lan02, Chapter V, Theorem 2.8]. For $c \in K$ we have $\tau(\alpha - c) = \alpha' - c$, so part 1 gives $\nu(\alpha' - c) = \nu(\alpha - c)$. Then $\nu(\alpha - \alpha') \ge \min(\nu(\alpha - c), \nu(c - \alpha')) = \nu(\alpha - c)$. We take the supremum over $c \in K$.

(3) If $\operatorname{dist}(x, K) = \infty$, then for each $n \ge 1$ there is $c_n \in K$ with $\nu(x - c_n) > n$. So $c_n \to x$, and $x \in K$, because $K$ is closed. Also $\operatorname{dist}(x, K) \ge \nu(x - 0) > -\infty$. $\square$

Part 2 is the easy half of Temkin's Proposition 3.1.7. The next subsection proves the other half.

### The nearest conjugate

Let $k$ be a base and let $\alpha \in \tilde k$. By Lemma 7.13.1, each conjugate $\alpha'$ of $\alpha$ over $k$ satisfies $\nu(\alpha - \alpha') \ge \operatorname{dist}(\alpha, k)$. So no conjugate is closer to $\alpha$ than the field $k$ is. Temkin's Proposition 3.1.7 says that the nearest conjugate is exactly as far from $\alpha$ as $k$ is. For a field that is not perfect this fails (Example 7.13.6, part 2). The proof treats two kinds of extensions: those of degree prime to $p$, where we can average, and Galois extensions of degree $p$, where we take $p$-th roots. A Sylow argument then reduces the general case to these two.

**Lemma 7.13.2 (degree prime to $p$).** Let $k$ be a closed subfield of $\Omega$, and let $\alpha \in \tilde k$ with $d = [k(\alpha) : k]$ prime to $p$. Let $\alpha_1 = \alpha, \alpha_2, \dots, \alpha_d$ be the conjugates of $\alpha$ over $k$. Then $c = \frac1d(\alpha_1 + \dots + \alpha_d)$ lies in $k$, and
$$\operatorname{dist}(\alpha, k) = \nu(\alpha - c) = \min_{1 \le i \le d}\nu(\alpha - \alpha_i).$$
So the distance is attained at $c$. If $d \ge 2$, the minimum is attained at a conjugate $\alpha_i \ne \alpha$.

Status: standard, with a proof here. In [Tem13] the proof of Proposition 3.1.7 treats this case in two cases, tame steps of prime degree and unramified steps, and the first of them only by "a simple computation". The average treats all extensions of degree prime to $p$ at once.

Lean: box K3 of tamnd/singularity-lean#673, not started.

*Proof.* The degree of inseparability of $k(\alpha) | k$ is a power of $p$ that divides $d$, so it is $1$. So $\alpha$ is separable over $k$, and its minimal polynomial has the $d$ distinct roots $\alpha_1, \dots, \alpha_d$. The sum $\alpha_1 + \dots + \alpha_d$ is minus the coefficient of $X^{d-1}$ of the minimal polynomial, so it lies in $k$. The integer $d$ is not divisible by $p$, so it is a nonzero element of the prime field $\mathbb{F}_p$, and $\nu(d) = 0$. Then
$$\alpha - c = \frac1d\sum_{i=1}^d(\alpha - \alpha_i),$$
and so $\nu(\alpha - c) \ge \min_i\nu(\alpha - \alpha_i)$. By Lemma 7.13.1, part 2, each $\nu(\alpha - \alpha_i)$ is at least $\operatorname{dist}(\alpha, k)$. Also $\operatorname{dist}(\alpha, k) \ge \nu(\alpha - c)$, because $c \in k$. So the three numbers are equal. The term with $i = 1$ is $\nu(0) = \infty$. If $d \ge 2$, the minimum over $i$ is therefore attained at some $i \ge 2$. $\square$

**Lemma 7.13.3 (a Galois step of degree $p$; [Tem13, Lemma 3.1.6]).** Let $k$ be a base, and let $\alpha \in \tilde k$ such that $k(\alpha) | k$ is a Galois extension of degree $p$. Then $\nu(\alpha - \sigma(\alpha)) = \operatorname{dist}(\alpha, k)$ for each $\sigma \ne 1$ in $\operatorname{Gal}(k(\alpha) | k)$.

Status: a known result [Tem13, Lemma 3.1.6], with a proof here. Temkin's proof works in each characteristic, and it approximates a $p$-th root up to an error of size $|pa|$. In characteristic $p$ the $p$-th root is exact, and the proof below is shorter. New in this text in this form. It had no check by a second person.

Lean: box K3 of tamnd/singularity-lean#673, not started.

The idea. If all conjugates were much closer to $\alpha$ than $k$ is, then the norm of $\alpha$ would be close to $\alpha^p$. Its $p$-th root lies in the perfect field $k$, and it would be closer to $\alpha$ than $k$ is.

*Proof.* Put $s = \operatorname{dist}(\alpha, k)$. It is a real number by Lemma 7.13.1, part 3, because $\alpha \notin k$. The group $G = \operatorname{Gal}(k(\alpha) | k)$ has order $p$, so it is cyclic, and each $\sigma \ne 1$ generates it. Each element of $G$ keeps $\nu$ by Lemma 7.13.1, part 1.

Step 1: all conjugates have the same distance to $\alpha$. Let $\sigma \ne 1$, and put $r = \nu(\sigma(\alpha) - \alpha)$. For $j \ge 1$ we have
$$\sigma^j(\alpha) - \alpha = \sum_{i=0}^{j-1}\sigma^i(\sigma(\alpha) - \alpha),$$
and each term has the value $r$. So $\nu(\sigma^j(\alpha) - \alpha) \ge r$. Each $\tau \ne 1$ in $G$ is a power of $\sigma$, and $\sigma$ is a power of $\tau$. So the same argument with $\sigma$ and $\tau$ exchanged gives $\nu(\tau(\alpha) - \alpha) = r$ for each $\tau \ne 1$. By Lemma 7.13.1, part 2, $r \ge s$.

Step 2: $r = s$. Assume that $r > s$. Choose $c \in k$ with $\nu(\alpha - c) = t$ and
$$s - \frac{r - s}{p - 1} < t \le s.$$
This is possible, because $s$ is the supremum of the values $\nu(\alpha - c)$. Put $\beta = \alpha - c$. Then $k(\beta) = k(\alpha)$, the elements of $G$ move $\beta$ as they move $\alpha$, and $\operatorname{dist}(\beta, k) = s$. So $\nu(\beta) = t$, and $\nu(\tau(\beta) - \beta) = r$ for each $\tau \ne 1$. Write $\tau(\beta) = \beta + \delta_\tau$ for $\tau \in G$, with $\delta_1 = 0$ and $\nu(\delta_\tau) = r$ for $\tau \ne 1$. The norm
$$a = \prod_{\tau \in G}\tau(\beta) = \prod_{\tau \in G}(\beta + \delta_\tau)$$
lies in $k$. We expand the product. It is $\beta^p$ plus a sum of terms $\beta^{p - j}\prod_{\tau \in S}\delta_\tau$, where $S$ is a set of $j \ge 1$ elements $\tau \ne 1$. Each such term has the value $(p - j)t + jr \ge (p - 1)t + r$, because $r > s \ge t$. So
$$\nu(a - \beta^p) \ge (p - 1)t + r.$$
The field $k$ is perfect, so $b = a^{1/p}$ lies in $k$. In characteristic $p$ we have $(\beta - b)^p = \beta^p - a$. So
$$\nu(\alpha - (c + b)) = \nu(\beta - b) = \frac1p\nu(\beta^p - a) \ge \frac{(p - 1)t + r}{p}.$$
By the choice of $t$ we have $(p - 1)t > (p - 1)s - (r - s)$, so $(p - 1)t + r > ps$. So $\nu(\alpha - (c + b)) > s$ with $c + b \in k$. This contradicts $s = \operatorname{dist}(\alpha, k)$. So $r = s$. $\square$

The proof of the next lemma is pure group theory.

**Lemma 7.13.4 (a tower of steps of degree $p$).** Let $k$ be a field, and let $M | k$ be a finite Galois extension. Then there are fields
$$k \subseteq E_0 \subseteq E_1 \subseteq \dots \subseteq E_n = M$$
such that $[E_0 : k]$ is prime to $p$ and each $E_i | E_{i-1}$, for $1 \le i \le n$, is a Galois extension of degree $p$.

Status: standard, with a proof here. It uses the theorems of Sylow and the Galois correspondence.

Lean: box K3 of tamnd/singularity-lean#673, not started. Mathlib has the theorems of Sylow and the Galois correspondence for finite extensions.

*Proof.* Let $G = \operatorname{Gal}(M | k)$, and write $|G| = p^nm$ with $m$ prime to $p$. By the theorems of Sylow, $G$ has a subgroup $P$ of order $p^n$ [Lan02, Chapter I, Section 6]. A group of order $p^n$ has a chain of subgroups $\{1\} = G_0 \subseteq G_1 \subseteq \dots \subseteq G_n = P$ such that each $G_j$ is normal in $P$ and $G_{j+1}/G_j$ has order $p$ [Lan02, Chapter I, Section 6]. Put $P_i = G_{n-i}$ and let $E_i$ be the fixed field of $P_i$ in $M$. By the Galois correspondence [Lan02, Chapter VI, Section 1], $[E_0 : k] = [G : P] = m$, and $\operatorname{Gal}(M | E_{i-1}) = P_{i-1}$. The group $P_i$ is normal in $P_{i-1}$ with the quotient of order $p$. So $E_i | E_{i-1}$ is Galois with the group $P_{i-1}/P_i$ of order $p$. Finally $E_n$ is the fixed field of $\{1\}$, which is $M$. $\square$

**Proposition 7.13.5 (the nearest conjugate; [Tem13, Proposition 3.1.7]).** Let $k$ be a base, and let $\alpha \in \tilde k$ with the conjugates $\alpha_1 = \alpha, \alpha_2, \dots, \alpha_d$ over $k$. Then
$$\min_{1 \le i \le d}\nu(\alpha - \alpha_i) = \operatorname{dist}(\alpha, k).$$
So if $\alpha \notin k$, some conjugate $\alpha' \ne \alpha$ of $\alpha$ over $k$ satisfies $\nu(\alpha - \alpha') = \operatorname{dist}(\alpha, k)$.

Status: a known result [Tem13, Proposition 3.1.7], with a proof here. Temkin's proof uses "the theory of valued fields" for a tower of tame and unramified steps and steps of degree $p$, and it sketches the tame step of prime degree. The proof below replaces that tower by the Sylow tower of Lemma 7.13.4 and the average of Lemma 7.13.2. Its last step is Temkin's last step. New in this text in this form. It had no check by a second person.

Lean: box K3 of tamnd/singularity-lean#673, not started.

This is the statement that Section 7.4 quotes as Theorem 7.4.37. A base is deeply ramified, and with $|a| = e^{-\nu(a)}$ the two statements say the same. So Theorem 7.4.37 is now proved, and the proof of Lemma 7.4.38 has no quoted input.

The idea. If a field $E$ between $k$ and $k(\alpha)$ contains an element $\beta$ that is closer to $\alpha$ than $k$ is, then $\beta$ has the same distance to $k$ as $\alpha$. A conjugate $\beta'$ of $\beta$ at this distance gives a conjugate of $\alpha$ at this distance. Lemmas 7.13.2 and 7.13.3 supply such $\beta'$ in the two kinds of steps.

*Proof.* By Lemma 7.13.1, part 2, each $\nu(\alpha - \alpha_i)$ is at least $\operatorname{dist}(\alpha, k)$. If $\alpha \in k$, then $d = 1$ and both sides are $\infty$. So let $\alpha \notin k$. It is enough to find a conjugate $\alpha'$ of $\alpha$ over $k$ with $\nu(\alpha - \alpha') \le \operatorname{dist}(\alpha, k)$.

Step 1: the lifting step. Let $k'$ be a closed subfield with $k \subseteq k' \subseteq \tilde k$, let $r$ be a real number, let $\beta \in \tilde k$ with $\nu(\alpha - \beta) > r$, and let $\beta'$ be a conjugate of $\beta$ over $k'$ with $\nu(\beta - \beta') \le r$. We claim: $\alpha$ has a conjugate $\alpha'$ over $k'$ with $\nu(\alpha - \alpha') = \nu(\beta - \beta')$. Indeed, the embedding of $k'(\beta)$ over $k'$ that maps $\beta$ to $\beta'$ extends to an automorphism $\sigma$ of $\tilde k$ over $k'$ [Lan02, Chapter V, Theorem 2.8]. Put $\alpha' = \sigma(\alpha)$, a conjugate of $\alpha$ over $k'$. By Lemma 7.13.1, part 1, $\nu(\alpha' - \beta') = \nu(\sigma(\alpha - \beta)) = \nu(\alpha - \beta) > r$. Now
$$\alpha - \alpha' = (\alpha - \beta) + (\beta - \beta') + (\beta' - \alpha').$$
The first and the last term have values greater than $r \ge \nu(\beta - \beta')$. So $\nu(\alpha - \alpha') = \nu(\beta - \beta')$.

Step 2: a tower of Galois steps of degree $p$. Let $k'$ be a base with $k \subseteq k' \subseteq \tilde k$, let $k' = E_0 \subseteq E_1 \subseteq \dots \subseteq E_n$ be fields such that each $E_i | E_{i-1}$ is Galois of degree $p$, and let $\alpha \in E_n$. We claim: $\alpha$ has a conjugate $\alpha'$ over $E_0$ with $\nu(\alpha - \alpha') \le \operatorname{dist}(\alpha, E_0)$. We use induction on $n$. If $n = 0$, then $\alpha \in E_0$ and $\alpha' = \alpha$ works. Let $n \ge 1$. The field $E_1$ is finite over $k'$, so it is a base. By the induction hypothesis for the tower $E_1 \subseteq \dots \subseteq E_n$, there is a conjugate $\alpha''$ of $\alpha$ over $E_1$ with $\nu(\alpha - \alpha'') \le \operatorname{dist}(\alpha, E_1)$. A conjugate over $E_1$ is a conjugate over $E_0$, because the minimal polynomial over $E_1$ divides the minimal polynomial over $E_0$. Put $r_0 = \operatorname{dist}(\alpha, E_0)$ and $r_1 = \operatorname{dist}(\alpha, E_1)$, so $r_1 \ge r_0$. If $r_1 = r_0$, then $\alpha' = \alpha''$ works. Let $r_1 > r_0$. Then $r_0$ is a real number, and there is $\beta \in E_1$ with $\nu(\alpha - \beta) > r_0$. By (1), $\operatorname{dist}(\beta, E_0) = r_0$. So $\beta \notin E_0$. The degree $[E_1 : E_0] = p$ is prime, so $E_1 = E_0(\beta)$, and $E_0(\beta) | E_0$ is Galois of degree $p$. Lemma 7.13.3 gives a conjugate $\beta' = \sigma(\beta)$ of $\beta$ over $E_0$ with $\nu(\beta - \beta') = r_0$. Step 1 with $k' = E_0$ and $r = r_0$ gives a conjugate $\alpha'$ of $\alpha$ over $E_0$ with $\nu(\alpha - \alpha') = r_0$.

Step 3: the general case. The field $k$ is perfect, so $k(\alpha) | k$ is separable. Let $M \subseteq \tilde k$ be the normal closure of $k(\alpha)$ over $k$. It is a finite Galois extension of $k$. Lemma 7.13.4 gives fields $k \subseteq E_0 \subseteq \dots \subseteq E_n = M$ with $[E_0 : k]$ prime to $p$ and each step Galois of degree $p$. The field $E_0$ is a base. Put $s = \operatorname{dist}(\alpha, k)$ and $s_0 = \operatorname{dist}(\alpha, E_0) \ge s$. If $s_0 = s$, Step 2 gives a conjugate $\alpha'$ of $\alpha$ over $E_0$, and so over $k$, with $\nu(\alpha - \alpha') \le s_0 = s$. Let $s_0 > s$. Then there is $\beta \in E_0$ with $\nu(\alpha - \beta) > s$. By (1), $\operatorname{dist}(\beta, k) = s$, so $\beta \notin k$. The degree $[k(\beta) : k]$ divides $[E_0 : k]$, so it is prime to $p$. Lemma 7.13.2 gives a conjugate $\beta'$ of $\beta$ over $k$ with $\nu(\beta - \beta') = s$. Step 1 with $k' = k$ and $r = s$ gives a conjugate $\alpha'$ of $\alpha$ over $k$ with $\nu(\alpha - \alpha') = s$. $\square$

**Example 7.13.6 (an Artin-Schreier root, and a base that is not perfect).** Let $k_0 = \bar{\mathbb{F}}_p((t))$ with $\nu(t) = 1$, and let $\Omega$ be the completion of an algebraic closure of $k_0$. It is algebraically closed by (F6). For $N \ge 0$ let $E_N = \bar{\mathbb{F}}_p((t^{1/p^N})) \subseteq \Omega$, a complete field with the value group $p^{-N}\mathbb{Z}$. The union $k_1 = \bigcup_NE_N$ is the perfect hull of $k_0$. Let $k$ be its closure.

1. The field $k$ is a base. Let $\alpha \in \Omega$ be a root of $f = X^p - X - t^{-1}$. Then $\alpha \notin k$, the roots of $f$ are $\alpha + i$ with $i \in \mathbb{F}_p$, $k(\alpha) | k$ is Galois of degree $p$, and $\nu(\alpha - (\alpha + i)) = 0 = \operatorname{dist}(\alpha, k)$ for $i \ne 0$. The distance is not attained.
2. The field $k_0$ is closed, and $\nu$ is not trivial on it, but it is not perfect. Let $\alpha = t^{1/p}$. Its only conjugate over $k_0$ is $\alpha$, so the minimum in Proposition 7.13.5 is $\infty$. But $\operatorname{dist}(\alpha, k_0) = 1/p$. So Proposition 7.13.5 fails over $k_0$.

Status: an example with a written proof. New in this text. It had no check by a second person.

This statement is not in Lean.

*Proof.* (1) The field $k$ is closed, and $\nu(t) = 1$, so $\nu$ is not trivial on $k$. For $a, b \in k_1$ we have $\nu(a^{1/p} - b^{1/p}) = \nu(a - b)/p$. So if $a_n \in k_1$ converge to $a \in k$, the $p$-th roots $a_n^{1/p} \in k_1$ form a Cauchy sequence, and its limit $b \in k$ satisfies $b^p = a$. So $k$ is perfect, and it is a base.

Put $c_N = \sum_{j=1}^Nt^{-1/p^j} \in E_N$ and $\beta_N = \alpha - c_N$. Then
$$\beta_N^p - \beta_N = \alpha^p - \alpha - \sum_{j=1}^Nt^{-1/p^{j-1}} + \sum_{j=1}^Nt^{-1/p^j} = t^{-1} - t^{-1} + t^{-1/p^N} = t^{-1/p^N}.$$
If $\nu(\beta_N) \ge 0$, then $\nu(\beta_N^p - \beta_N) \ge 0$, which is false. So $\nu(\beta_N) < 0$, and $\nu(\beta_N^p - \beta_N) = p\nu(\beta_N)$. Hence $\nu(\alpha - c_N) = \nu(\beta_N) = -1/p^{N+1}$. These values tend to $0$, so $\operatorname{dist}(\alpha, k) \ge 0$.

Next, $\alpha \notin k$. Let $c \in E_N$. The value $\nu(\beta_N) = -1/p^{N+1}$ is not in $p^{-N}\mathbb{Z}$, so it differs from $\nu(c - c_N)$. So $\nu(\alpha - c) = \nu(\beta_N - (c - c_N)) = \min(\nu(\beta_N), \nu(c - c_N)) < 0$. So $\nu(\alpha - c) < 0$ for each $c \in k_1$. If $\alpha$ were in $k$, then by (F5) some $c \in k_1$ would satisfy $\nu(\alpha - c) > 0$, because $k_1$ is dense in $k$. So $\alpha \notin k$. The same argument shows that the distance is not attained: if $c \in k$ had $\nu(\alpha - c) \ge 0$, we take $c' \in k_1$ with $\nu(c - c') > 0$, and then $\nu(\alpha - c') \ge 0$, which is false.

The roots of $f$ are $\alpha + i$ with $i \in \mathbb{F}_p$, since $(\alpha + i)^p - (\alpha + i) = \alpha^p - \alpha$. None of them lies in $k$, because $\alpha \notin k$ and $i \in k$. A polynomial $X^p - X - b$ with no root in $k$ is irreducible over $k$, and $k(\alpha) | k$ is cyclic of degree $p$ [Lan02, Chapter VI, Theorem 6.4]. Finally $\nu(\alpha - (\alpha + i)) = \nu(i) = 0$ for $i \ne 0$. By Lemma 7.13.1, part 2, $\operatorname{dist}(\alpha, k) \le 0$. So $\operatorname{dist}(\alpha, k) = 0$, as Lemma 7.13.3 says.

(2) The field $k_0$ is complete, so it is closed in $\Omega$. The polynomial $X^p - t = (X - \alpha)^p$ has the only root $\alpha$. For $c \in k_0$ the value $\nu(c)$ is an integer or $\infty$, and $\nu(\alpha) = 1/p$ is not an integer. So $\nu(\alpha - c) = \min(1/p, \nu(c)) \le 1/p$, with equality at $c = 0$. So $\operatorname{dist}(\alpha, k_0) = 1/p$. $\square$

Part 1 shows a typical step of degree $p$ over a perfect base. The base $k$ comes as close to $\alpha$ as the conjugates do, but it does not reach them. Lemma 7.13.3 says that this is always the case for an Artin-Schreier step over a base.

### Split fields and the theorem of Ax and Sen

Temkin calls a field $K$ over $k$ split when no algebraic element is closer to an element of $K$ than $k$ is. Section 7.4 used this property for one coordinate (Definition 7.4.35, part 3). Here we need it for all elements.

**Definition 7.13.7 (split fields).** Let $k \subseteq K$ be closed subfields of $\Omega$. The field $K$ is *$k$-split* if $\operatorname{dist}(x, k) = \operatorname{dist}(x, \tilde k)$ for each $x \in K$.

Status: a definition. It is the definition of [Tem13, Section 3.1], with $|a| = e^{-\nu(a)}$: "We say that an analytic k-field K is k-split if $\inf_{c \in k}|T - c| = \inf_{c \in k^a}|T - c|$ for any $T \in K$." Temkin computes the distance to $k^a$ in the completion of $k^aK$. That completion lies in $\Omega$, so the two distances agree.

Lean: `Singularity.T3QuotedInputs.IsSplitOver` (tamnd/singularity-lean#996), box K1 of tamnd/singularity-lean#673.

Since $k \subseteq \tilde k$, we always have $\operatorname{dist}(x, k) \le \operatorname{dist}(x, \tilde k)$. So $K$ is $k$-split if and only if $\operatorname{dist}(x, k) \ge \operatorname{dist}(x, \tilde k)$ for each $x \in K$.

The next lemma is the tool for this subsection. Let $x \in K$ and $\alpha \in \tilde k$. The automorphisms over $K$ fix $x$, so they move $\alpha$ by at most $\nu(x - \alpha)$. The elements of $\tilde k$ that all of them fix therefore come close to $\alpha$, and they lie in $K$. In [Tem13] this is Lemma 3.1.3, a statement on discs. The form below uses a finite Galois group in place of a disc.

**Lemma 7.13.8 (the Galois lemma).** Let $k$ be a base, and let $K \supseteq k$ be a closed subfield of $\Omega$. Let $x \in K$, let $\alpha \in \tilde k$, and let $\delta \in \mathbb{R} \cup \{\infty\}$ with $\delta \le \nu(x - \alpha)$. Let $M \subseteq \tilde k$ be a finite Galois extension of $k$ that contains $\alpha$. Put
$$H = \{\sigma \in \operatorname{Gal}(M | k) : \nu(\sigma(\alpha) - \alpha) \ge \delta\},$$
and let $k'$ be the fixed field of $H$ in $M$.

1. $H$ is a subgroup of $\operatorname{Gal}(M | k)$ that contains $\operatorname{Gal}(M | k(\alpha))$. So $k \subseteq k' \subseteq k(\alpha)$, and $k'$ is a base.
2. $k' \subseteq K$.
3. $\operatorname{dist}(\alpha, k') \ge \delta$.

Status: a claim with a written proof. It is the field form of [Tem13, Lemma 3.1.3(ii)] and of the argument in the proof of [Tem13, Corollary 3.1.11], with a finite Galois group in place of the disc of [Tem13]. New in this text in this form. It had no check by a second person.

Lean: box K3 of tamnd/singularity-lean#673, not started.

*Proof.* Each $\sigma \in \operatorname{Gal}(M | k)$ keeps $\nu$, by Lemma 7.13.1, part 1.

(1) The identity lies in $H$. Let $\sigma, \tau \in H$. Then
$$\sigma\tau(\alpha) - \alpha = \sigma(\tau(\alpha) - \alpha) + (\sigma(\alpha) - \alpha),$$
and both terms have values at least $\delta$. So $\sigma\tau \in H$. A subset of a finite group that contains $1$ and is closed under products is a subgroup. Each $\sigma \in \operatorname{Gal}(M | k(\alpha))$ fixes $\alpha$, so it lies in $H$. By the Galois correspondence, $k' \subseteq k(\alpha)$. The field $k'$ is finite over $k$, so it is a base.

(2) Let $y \in k'$. Let $\tau$ be an automorphism of $\tilde K$ over $K$. It fixes $k$. Since $M | k$ is normal, $\tau$ maps $M$ onto $M$, and its restriction $\tau|_M$ lies in $\operatorname{Gal}(M | k)$. By Lemma 7.13.1, part 1, for the closed field $K$, the map $\tau$ keeps $\nu$. Also $\tau(x) = x$. So
$$\nu(\tau(\alpha) - \alpha) = \nu(\tau(\alpha - x) + (x - \alpha)) \ge \min(\nu(\tau(\alpha - x)), \nu(x - \alpha)) = \nu(x - \alpha) \ge \delta.$$
So $\tau|_M \in H$, and $\tau(y) = y$. The element $y$ is separable over $k$, because $k$ is perfect, and so it is separable over $K$. Each conjugate of $y$ over $K$ has the form $\tau(y)$ for an automorphism $\tau$ of $\tilde K$ over $K$ [Lan02, Chapter V, Theorem 2.8]. So $y$ is the only conjugate of $y$ over $K$. Since $y$ is separable over $K$, its degree over $K$ is the number of its conjugates, which is $1$. So $y \in K$.

(3) By the Galois correspondence, $\operatorname{Gal}(M | k') = H$. So the conjugates of $\alpha$ over $k'$ are the elements $\sigma(\alpha)$ with $\sigma \in H$, and $\nu(\alpha - \sigma(\alpha)) \ge \delta$ for each of them. The field $k'$ is a base. So Proposition 7.13.5 over $k'$ gives $\operatorname{dist}(\alpha, k') = \min_{\sigma \in H}\nu(\alpha - \sigma(\alpha)) \ge \delta$. $\square$

**Corollary 7.13.9 (the split criterion; [Tem13, Corollary 3.1.11]).** Let $k$ be a base, and let $K \supseteq k$ be a closed subfield of $\Omega$. Then $K$ is $k$-split if and only if $k$ is algebraically closed in $K$.

Status: a known result [Tem13, Corollary 3.1.11], with a proof here. The proof in [Tem13] uses discs and Lemma 3.1.3 there. New in this text in this form. It had no check by a second person.

Lean: box K3 of tamnd/singularity-lean#673, not started. The module `T3SplitCriterion` of the plan of box K3 is planned for it.

Lemma 7.4.38, part 1, is the implication from right to left, with another proof: it builds a factor of the minimal polynomial and uses Theorem 7.4.37. Both proofs rest on Proposition 7.13.5.

*Proof.* Assume that $K$ is $k$-split, and let $x \in K$ be algebraic over $k$. Then $\operatorname{dist}(x, \tilde k) = \infty$, so $\operatorname{dist}(x, k) = \infty$, and $x \in k$ by Lemma 7.13.1, part 3. So $k$ is algebraically closed in $K$.

Conversely, assume that $k$ is algebraically closed in $K$, and let $x \in K$. Let $\alpha \in \tilde k$, and let $M$ be the normal closure of $k(\alpha)$ over $k$ in $\tilde k$. We apply Lemma 7.13.8 with $\delta = \nu(x - \alpha)$. The field $k'$ of the lemma lies in $K$ and is algebraic over $k$, so $k' = k$. Part 3 of the lemma gives $\operatorname{dist}(\alpha, k) \ge \nu(x - \alpha)$. By (1),
$$\operatorname{dist}(x, k) \ge \min(\nu(x - \alpha), \operatorname{dist}(\alpha, k)) = \nu(x - \alpha).$$
We take the supremum over $\alpha \in \tilde k$ and get $\operatorname{dist}(x, k) \ge \operatorname{dist}(x, \tilde k)$. $\square$

The theorem of Ax and Sen describes the closed fields that lie in the closure of an algebraic closure. Temkin uses it in the following form [Tem13, Remark 3.1.12(i)]: if $K$ lies in the closure of $\tilde k$, then the algebraic elements of $K$ are dense in $K$. Proposition 7.2.11 is a related statement for a henselian field, with the closure of a perfect closure. Here $k$ is perfect, and the Galois lemma gives the statement with no perfect closure.

**Theorem 7.13.10 (the theorem of Ax and Sen; [Tem13, Remark 3.1.12(i)]).** Let $k$ be a base, and let $K$ be a closed subfield of $\Omega$ with $k \subseteq K \subseteq C$, where $C$ is the closure of $\tilde k$. Then $K \cap \tilde k$ is dense in $K$.

Status: a known result, with a proof here. It is a form of the theorem of Ax, Sen and Tate (J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428), and it is the form of [Tem13, Remark 3.1.12(i)]. The proof by Lemma 7.13.8 is new in this text in this form. It had no check by a second person.

Lean: `Singularity.T3AxSenTate.subset_closure_rootSet` (tamnd/singularity-lean#800) proves Proposition 7.2.11, and with `Singularity.T3ClosurePDegree.isHenselianIn_of_isClosed` (tamnd/singularity-lean#811) it gives that $K$ lies in the closure of the perfect closure of $K \cap \tilde k$. That perfect closure is $K \cap \tilde k$ itself, by the first paragraph of the proof of Corollary 7.13.11. This last step is part of box K3 of tamnd/singularity-lean#673, not started.

*Proof.* Let $x \in K$ and let $B$ be a real number. Since $x \in C$, there is $\alpha \in \tilde k$ with $\nu(x - \alpha) > B$. Let $M$ be the normal closure of $k(\alpha)$ over $k$ in $\tilde k$, and apply Lemma 7.13.8 with $\delta = \nu(x - \alpha)$. It gives a field $k' \subseteq K \cap \tilde k$ with $\operatorname{dist}(\alpha, k') \ge \delta > B$. So there is $c \in k'$ with $\nu(\alpha - c) > B$, and then $\nu(x - c) \ge \min(\nu(x - \alpha), \nu(\alpha - c)) > B$. Since $B$ was arbitrary and $c \in K \cap \tilde k$, the set $K \cap \tilde k$ is dense in $K$. $\square$

The assembly in Temkin's proof meets a field $K$ that contains finite extensions of $k$, so that $k$ is not algebraically closed in $K$. It replaces $k$ by the closure of the algebraic part of $K$. The next corollary says that this new base is algebraically closed in $K$. So $K$ is split over it, by Corollary 7.13.9.

**Corollary 7.13.11 (the closed field of constants).** Let $k$ be a base, let $K \supseteq k$ be a closed subfield of $\Omega$, and let $L$ be the closure of $K \cap \tilde k$.

1. $L$ is a base, and $k \subseteq L \subseteq K$.
2. $L$ is algebraically closed in $K$.
3. $K$ is $L$-split.

Status: a claim with a written proof. Step 2 of the proof of [Tem13, Theorem 3.2.3] states part 2 "by the Ax-Sen theorem", and part 3 "by Corollary 3.1.11". Here part 2 gets a full proof. New in this text in this form. It had no check by a second person.

Lean: box K3 of tamnd/singularity-lean#673, not started. Part 2 follows from `Singularity.T3AxSenTate.subset_closure_rootSet`, with the closed field $L(x)$ in place of $H$, and from `Singularity.T3FiniteConstants.exists_root_near` (tamnd/singularity-lean#907) for the inclusion of $L(x)$ in the closure of $\tilde k$.

*Proof.* (1) The set $K \cap \tilde k$ is a field, and it contains $k$. It is perfect: for $a \in K \cap \tilde k$, the field $k(a)$ is algebraic over the perfect field $k$, so it is perfect, and $a^{1/p} \in k(a) \subseteq K$. The field $K$ is closed, so $L \subseteq K$. The closure of a perfect subfield is perfect, by the argument of Example 7.13.6, part 1: if $a_n \to a$ with $a_n \in K \cap \tilde k$, then $(a_n^{1/p})$ is a Cauchy sequence, since $\nu(a_n^{1/p} - a_m^{1/p}) = \nu(a_n - a_m)/p$, and its limit $b \in L$ satisfies $b^p = a$. Finally $\nu$ is not trivial on $k \subseteq L$. So $L$ is a base.

(2) Let $x \in K$ be algebraic over $L$. Let $C$ be the closure of $\tilde k$. It is algebraically closed by (F6), and it is closed. Since $L \subseteq C$, the element $x$ is a root of a polynomial with coefficients in $C$, so $x \in C$. The field $L(x)$ is finite over $L$, so it is closed by (F1), and $k \subseteq L(x) \subseteq C$. By Theorem 7.13.10, $L(x) \cap \tilde k$ is dense in $L(x)$. But $L(x) \cap \tilde k \subseteq K \cap \tilde k \subseteq L$, and $L$ is closed. So $x \in L$.

(3) This follows from part 2 and Corollary 7.13.9 for the base $L$. $\square$

### Exercises

1. Let $k$ be a base and let $\alpha \in \tilde k \setminus k$ with $[k(\alpha) : k]$ prime to $p$. Show that $\operatorname{dist}(\alpha, k)$ is attained. Show that in Example 7.13.6, part 1, it is not attained. Hint: Lemma 7.13.2.
2. Let $k$ be a closed subfield of $\Omega$, let $\alpha \in \tilde k$, and let $\alpha'$ be a conjugate of $\alpha$ over $k$. Show that $\operatorname{dist}(\alpha', k) = \operatorname{dist}(\alpha, k)$. Hint: Lemma 7.13.1, part 2.
3. Let $k$ be a base, and let $K \supseteq k$ be a closed subfield that is finite over $k$. Show that $K$ is $k$-split if and only if $K = k$. Hint: Corollary 7.13.9.
4. Let $k$ be a base, and let $K$ be a closed subfield of $\Omega$ with $k \subseteq K \subseteq C$, where $C$ is the closure of $\tilde k$. Assume that $k$ is algebraically closed in $K$. Show that $K = k$. Hint: Theorem 7.13.10.
5. In Example 7.13.6, part 1, let $\alpha$ be a root of $X^p - X - t^{-1}$ and let $c \in k$. Show that $\nu(\alpha - c) < 0$. Deduce again that $\operatorname{dist}(\alpha, k)$ is not attained. Hint: the proof of the example and (F5).

### What this section does not prove

- It does not yet prove [Tem3, Theorem 6.3.1(i)] in the type 4 case, Theorem A of the plan, or the assembly of [Tem13, Theorem 3.2.3]. So Theorem 7.4.13 stays a quoted input of the chapter.
- It does not prove that the group $G$ of Lemma 7.4.39, part 4, is abelian. Theorem 7.4.41 still quotes this fact.
- It does not prove Target T3 or the step by a $p$-th root (UP$_m$) for any $m \ge 3$.
- It does not treat mixed characteristic. Every field of this section has characteristic $p$.

### Status

- Lemmas 7.13.1, 7.13.2 and 7.13.4 are standard facts, with proofs.
- Lemma 7.13.3, Proposition 7.13.5, Corollary 7.13.9 and Theorem 7.13.10 are known results of [Tem13], with new proofs in this text. Lemma 7.13.8 and Corollary 7.13.11 are claims with written proofs. Example 7.13.6 is an example with a written proof.
- The proofs of this section are new in this form and had no check by a second person. We compared each step with [Tem13, Section 3.1] and found no error there. Two steps of [Tem13] are only sketched: the tame step of prime degree in the proof of Proposition 3.1.7, and the existence of the tower in the same proof. Lemma 7.13.2 and Lemma 7.13.4 replace them.
- No outside expert has read this section.
- In Lean, part 1 of Lemma 7.13.1 and Proposition 7.2.11 are proved. The rest is box K3 of tamnd/singularity-lean#673, not started.

### Notes and references

Proposition 7.13.5 is the key step. Temkin proves it with a tower of tame steps, unramified steps and steps of degree $p$. We use a Sylow subgroup instead. The steps of degree prime to $p$ then collapse into one step, where the average of the conjugates is an element of $k$ at the right distance. The lifting step is Temkin's. In Temkin's paper the field $k$ is complete and deeply ramified in each characteristic. In characteristic $p$ this means perfect, and the proof of Lemma 7.13.3 is then exact. Corollary 7.13.9 and Theorem 7.13.10 come from one Galois lemma, Lemma 7.13.8. Temkin proves them with discs and their fields of definition.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Lemma 3.1.3, Lemma 3.1.6, Proposition 3.1.7, Corollary 3.1.11 and Remark 3.1.12, which this section proves again, and the definition of a split field in Section 3.1.
- J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Cited for Theorem 7.13.10.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through (F1), (F5) and (F6) of Section 7.2.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter I, Section 6 (the theorems of Sylow and the chains of subgroups of a $p$-group) in Lemma 7.13.4, Chapter V, Theorem 2.8 (the extension of embeddings) in Lemma 7.13.1, Proposition 7.13.5 and Lemma 7.13.8, Chapter VI, Section 1 (the Galois correspondence) in Lemmas 7.13.4 and 7.13.8, and Chapter VI, Theorem 6.4 (Artin-Schreier extensions) in Example 7.13.6.
