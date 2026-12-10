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

This section starts with the second ingredient, because the others use it. It proves [Tem13, Proposition 3.1.7] by a trace estimate and again by a Sylow argument (Proposition 7.13.5), and so the quoted Theorem 7.4.37 is now a theorem with a proof in this handbook. It proves the split criterion (Corollary 7.13.9) and the theorem of Ax and Sen in the form that Temkin uses (Theorem 7.13.10). Then it proves the first ingredient, Theorem A (Theorem 7.13.29). For this it needs tame-closed bases, fields of type 4, a Gauss function at a point, the equations $T^p - aT + b$ of the steps of degree $p$, a normal form of such equations, and a perturbation lemma. Last it proves the assembly. Theorem B (Theorem 7.13.35) passes from the closure of the tame closure of $k$ down to $k$, with an averaging projection and Theorem 7.4.41. Theorem C (Theorem 7.13.36) is the field form of [Tem13, Theorem 3.2.3] for a base with an algebraically closed residue field.

The section is item C26 of tamnd/singularity-handbook#715. Its Lean form is boxes K3 and K4 of tamnd/singularity-lean#673, and both are done: `Singularity.T3Main.temkinTypeFourSplit_holds` (tamnd/singularity-lean#1065) proves Theorem 7.13.36 in Lean with no named hypothesis. Section 7.14 uses Theorem 7.13.36 to prove Target T3.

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

Lean: part 1 is `Singularity.T3ClosurePDegree.isHenselianIn_of_isClosed` (tamnd/singularity-lean#811), in the form `Singularity.T3AxSenTate.IsHenselianIn`: conjugates over a closed subfield have the same value. Part 2 is `Singularity.T3SplitCriterion.valuation_sub_le_of_isConjRoot` (tamnd/singularity-lean#1004). Part 3 is not in Lean as a separate statement, and the Lean proof of box K3 of tamnd/singularity-lean#673 does not use it (`T3TameClosedField`, tamnd/singularity-lean#1030).

*Proof.* (1) Let $a \in E$. The field $K(a)$ is finite over $K$. Put $w(b) = \nu(\tau(b))$ for $b \in K(a)$. Since $\tau$ is an injective ring homomorphism, $w$ is a valuation on $K(a)$. It agrees with $\nu$ on $K$, because $\tau$ fixes $K$. The field $K$ is complete, so by (F1) the valuation $\nu$ of $K$ has exactly one extension to $K(a)$. So $w = \nu$ on $K(a)$, and $\nu(\tau(a)) = \nu(a)$.

(2) There is an embedding $\tau \colon K(\alpha) \to \Omega$ over $K$ with $\tau(\alpha) = \alpha'$ [Lan02, Chapter V, Theorem 2.8]. For $c \in K$ we have $\tau(\alpha - c) = \alpha' - c$, so part 1 gives $\nu(\alpha' - c) = \nu(\alpha - c)$. Then $\nu(\alpha - \alpha') \ge \min(\nu(\alpha - c), \nu(c - \alpha')) = \nu(\alpha - c)$. We take the supremum over $c \in K$.

(3) If $\operatorname{dist}(x, K) = \infty$, then for each $n \ge 1$ there is $c_n \in K$ with $\nu(x - c_n) > n$. So $c_n \to x$, and $x \in K$, because $K$ is closed. Also $\operatorname{dist}(x, K) \ge \nu(x - 0) > -\infty$. $\square$

Part 2 is the easy half of Temkin's Proposition 3.1.7. The next subsection proves the other half.

### The nearest conjugate

Let $k$ be a base and let $\alpha \in \tilde k$. By Lemma 7.13.1, each conjugate $\alpha'$ of $\alpha$ over $k$ satisfies $\nu(\alpha - \alpha') \ge \operatorname{dist}(\alpha, k)$. So no conjugate is closer to $\alpha$ than the field $k$ is. Temkin's Proposition 3.1.7 says that the nearest conjugate is exactly as far from $\alpha$ as $k$ is. For a field that is not perfect this fails (Example 7.13.6, part 2). The first proof below is one trace estimate, the almost trace of Lemma 7.2.10, and it works in each degree. We also give a second proof, by a Sylow argument. It treats two kinds of extensions: those of degree prime to $p$, where we can average, and Galois extensions of degree $p$, where we take $p$-th roots. The later parts of this section use Lemma 7.13.2 and Lemma 7.13.3 again.

**Lemma 7.13.2 (degree prime to $p$).** Let $k$ be a closed subfield of $\Omega$, and let $\alpha \in \tilde k$ with $d = [k(\alpha) : k]$ prime to $p$. Let $\alpha_1 = \alpha, \alpha_2, \dots, \alpha_d$ be the conjugates of $\alpha$ over $k$. Then $c = \frac1d(\alpha_1 + \dots + \alpha_d)$ lies in $k$, and
$$\operatorname{dist}(\alpha, k) = \nu(\alpha - c) = \min_{1 \le i \le d}\nu(\alpha - \alpha_i).$$
So the distance is attained at $c$. If $d \ge 2$, the minimum is attained at a conjugate $\alpha_i \ne \alpha$.

Status: standard, with a proof here. In [Tem13] the proof of Proposition 3.1.7 treats this case in two cases, tame steps of prime degree and unramified steps, and the first of them only by "a simple computation". The average treats all extensions of degree prime to $p$ at once.

Lean: `Singularity.T3TameClosedField.exists_isConjRoot_valuation_sub_le` and `Singularity.T3TameClosedField.exists_mem_forall_valuation_sub_le` (tamnd/singularity-lean#1030), box K3 of tamnd/singularity-lean#673.

*Proof.* The degree of inseparability of $k(\alpha) | k$ is a power of $p$ that divides $d$, so it is $1$. So $\alpha$ is separable over $k$, and its minimal polynomial has the $d$ distinct roots $\alpha_1, \dots, \alpha_d$. The sum $\alpha_1 + \dots + \alpha_d$ is minus the coefficient of $X^{d-1}$ of the minimal polynomial, so it lies in $k$. The integer $d$ is not divisible by $p$, so it is a nonzero element of the prime field $\mathbb{F}_p$, and $\nu(d) = 0$. Then
$$\alpha - c = \frac1d\sum_{i=1}^d(\alpha - \alpha_i),$$
and so $\nu(\alpha - c) \ge \min_i\nu(\alpha - \alpha_i)$. By Lemma 7.13.1, part 2, each $\nu(\alpha - \alpha_i)$ is at least $\operatorname{dist}(\alpha, k)$. Also $\operatorname{dist}(\alpha, k) \ge \nu(\alpha - c)$, because $c \in k$. So the three numbers are equal. The term with $i = 1$ is $\nu(0) = \infty$. If $d \ge 2$, the minimum over $i$ is therefore attained at some $i \ge 2$. $\square$

**Lemma 7.13.3 (a Galois step of degree $p$; [Tem13, Lemma 3.1.6]).** Let $k$ be a base, and let $\alpha \in \tilde k$ such that $k(\alpha) | k$ is a Galois extension of degree $p$. Then $\nu(\alpha - \sigma(\alpha)) = \operatorname{dist}(\alpha, k)$ for each $\sigma \ne 1$ in $\operatorname{Gal}(k(\alpha) | k)$.

Status: a known result [Tem13, Lemma 3.1.6], with a proof here. Temkin's proof works in each characteristic, and it approximates a $p$-th root up to an error of size $|pa|$. In characteristic $p$ the $p$-th root is exact, and the proof below is shorter. New in this text in this form. It had no check by a second person.

Lean: `Singularity.T3SplitCriterion.dist_eq_of_isGalois_of_finrank_prime` (tamnd/singularity-lean#1004), box K3 of tamnd/singularity-lean#673, for a Galois extension of each prime degree. The Lean proof uses Step 1 below and then Proposition 7.13.5 in place of Step 2.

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

Status: standard, with a proof here. It uses the theorems of Sylow and the Galois correspondence. Only the second proof of Proposition 7.13.5 uses it.

Lean: not in Lean as a separate statement. Box K3 of tamnd/singularity-lean#673 proves Corollary 7.13.15 in `T3TameClosedField` (tamnd/singularity-lean#1030), with the theorems of Sylow and the Galois correspondence of Mathlib.

*Proof.* Let $G = \operatorname{Gal}(M | k)$, and write $|G| = p^nm$ with $m$ prime to $p$. By the theorems of Sylow, $G$ has a subgroup $P$ of order $p^n$ [Lan02, Chapter I, Section 6]. A group of order $p^n$ has a chain of subgroups $\{1\} = G_0 \subseteq G_1 \subseteq \dots \subseteq G_n = P$ such that each $G_j$ is normal in $P$ and $G_{j+1}/G_j$ has order $p$ [Lan02, Chapter I, Section 6]. Put $P_i = G_{n-i}$ and let $E_i$ be the fixed field of $P_i$ in $M$. By the Galois correspondence [Lan02, Chapter VI, Section 1], $[E_0 : k] = [G : P] = m$, and $\operatorname{Gal}(M | E_{i-1}) = P_{i-1}$. The group $P_i$ is normal in $P_{i-1}$ with the quotient of order $p$. So $E_i | E_{i-1}$ is Galois with the group $P_{i-1}/P_i$ of order $p$. Finally $E_n$ is the fixed field of $\{1\}$, which is $M$. $\square$

**Proposition 7.13.5 (the nearest conjugate; [Tem13, Proposition 3.1.7]).** Let $k$ be a base, and let $\alpha \in \tilde k$ with the conjugates $\alpha_1 = \alpha, \alpha_2, \dots, \alpha_d$ over $k$. Then
$$\min_{1 \le i \le d}\nu(\alpha - \alpha_i) = \operatorname{dist}(\alpha, k).$$
So if $\alpha \notin k$, some conjugate $\alpha' \ne \alpha$ of $\alpha$ over $k$ satisfies $\nu(\alpha - \alpha') = \operatorname{dist}(\alpha, k)$.

Status: a known result [Tem13, Proposition 3.1.7], with two proofs here. Temkin's proof uses "the theory of valued fields" for a tower of tame and unramified steps and steps of degree $p$, and it sketches the tame step of prime degree. The first proof below is one trace estimate in each degree, the almost trace of Ax (Lemma 7.2.10). The second proof replaces Temkin's tower by the Sylow tower of Lemma 7.13.4 and the average of Lemma 7.13.2, and its last step is Temkin's last step. New in this text in this form. It had no check by a second person.

Lean: `Singularity.T3SplitCriterion.exists_isConjRoot_dist_eq` (tamnd/singularity-lean#1004), box K3 of tamnd/singularity-lean#673, by the first proof. The almost trace with a factor close to $1$ is `Singularity.T3SplitCriterion.exists_valuation_sub_le_mul`.

This is the statement that Section 7.4 quotes as Theorem 7.4.37. A base is deeply ramified, and with $|a| = e^{-\nu(a)}$ the two statements say the same. So Theorem 7.4.37 is now proved, and the proof of Lemma 7.4.38 has no quoted input.

The idea. Let $c$ be an element of $k(\alpha)$ with the trace $1$. Then $\operatorname{Tr}(c\alpha) - \alpha$ is the sum of the terms $\sigma(c)(\sigma(\alpha) - \alpha)$ over the embeddings $\sigma$ of $k(\alpha)$ over $k$. Since $k$ is perfect, we may take $c$ with a value close to $0$. Then the element $\operatorname{Tr}(c\alpha)$ of $k$ is almost as close to $\alpha$ as the nearest conjugate.

*Proof.* By Lemma 7.13.1, part 2, each $\nu(\alpha - \alpha_i)$ is at least $\operatorname{dist}(\alpha, k)$. If $\alpha \in k$, then $d = 1$ and both sides are $\infty$. So let $\alpha \notin k$, and put $\Delta = \min_i\nu(\alpha - \alpha_i)$. The field $k$ is complete, so it is henselian by (F2), and it is perfect. The automorphisms $\sigma$ of $\tilde k$ over $k$ map $\alpha$ to its conjugates, and each conjugate $\alpha_i$ is $\sigma(\alpha)$ for some $\sigma$ [Lan02, Chapter V, Theorem 2.8]. So $\Delta$ is the number $\Delta$ of Lemma 7.2.10 for the field $M' = k$, its algebraic closure $\tilde k$ and the element $\alpha$. The lemma gives, for each $\varepsilon > 0$, an element $a \in k$ with $\nu(\alpha - a) \ge \Delta - \varepsilon$. So $\operatorname{dist}(\alpha, k) \ge \Delta$, and the two numbers are equal. By Lemma 7.13.1, part 3, they are real numbers. The term with $i = 1$ is $\nu(0) = \infty$, so the minimum is attained at a conjugate $\alpha_i \ne \alpha$. $\square$

*A second proof, by a Sylow argument.* The idea is the following. If a field $E$ between $k$ and $k(\alpha)$ contains an element $\beta$ that is closer to $\alpha$ than $k$ is, then $\beta$ has the same distance to $k$ as $\alpha$. A conjugate $\beta'$ of $\beta$ at this distance gives a conjugate of $\alpha$ at this distance. Lemmas 7.13.2 and 7.13.3 supply such $\beta'$ in the two kinds of steps.

As in the first proof, we may assume that $\alpha \notin k$, and it is enough to find a conjugate $\alpha'$ of $\alpha$ over $k$ with $\nu(\alpha - \alpha') \le \operatorname{dist}(\alpha, k)$.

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

Lean: `Singularity.T3SplitCriterion.fixedField_distSubgroup_le` (part 1) and `Singularity.T3SplitCriterion.exists_mem_fixedField_valuation_sub_lt` (part 3) (tamnd/singularity-lean#1004), box K3 of tamnd/singularity-lean#673. They use the group of all automorphisms of $\tilde k$ over $k$ in place of $\operatorname{Gal}(M | k)$. Part 2 is not yet in Lean.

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

Lean: `Singularity.T3SplitCriterion.isSplitOver_iff` (tamnd/singularity-lean#1004), box K3 of tamnd/singularity-lean#673. The implication from left to right is also `Singularity.T3SplitCriterion.mem_of_isSplitOver`. The Lean proof of the other implication uses the theorem of Ax and Sen at one point in place of Lemma 7.13.8, part 2.

Lemma 7.4.38, part 1, is the implication from right to left, with another proof: it builds a factor of the minimal polynomial and uses Theorem 7.4.37. Both proofs rest on Proposition 7.13.5.

*Proof.* Assume that $K$ is $k$-split, and let $x \in K$ be algebraic over $k$. Then $\operatorname{dist}(x, \tilde k) = \infty$, so $\operatorname{dist}(x, k) = \infty$, and $x \in k$ by Lemma 7.13.1, part 3. So $k$ is algebraically closed in $K$.

Conversely, assume that $k$ is algebraically closed in $K$, and let $x \in K$. Let $\alpha \in \tilde k$, and let $M$ be the normal closure of $k(\alpha)$ over $k$ in $\tilde k$. We apply Lemma 7.13.8 with $\delta = \nu(x - \alpha)$. The field $k'$ of the lemma lies in $K$ and is algebraic over $k$, so $k' = k$. Part 3 of the lemma gives $\operatorname{dist}(\alpha, k) \ge \nu(x - \alpha)$. By (1),
$$\operatorname{dist}(x, k) \ge \min(\nu(x - \alpha), \operatorname{dist}(\alpha, k)) = \nu(x - \alpha).$$
We take the supremum over $\alpha \in \tilde k$ and get $\operatorname{dist}(x, k) \ge \operatorname{dist}(x, \tilde k)$. $\square$

The theorem of Ax and Sen describes the closed fields that lie in the closure of an algebraic closure. Temkin uses it in the following form [Tem13, Remark 3.1.12(i)]: if $K$ lies in the closure of $\tilde k$, then the algebraic elements of $K$ are dense in $K$. Proposition 7.2.11 is a related statement for a henselian field, with the closure of a perfect closure. Here $k$ is perfect, and the Galois lemma gives the statement with no perfect closure.

**Theorem 7.13.10 (the theorem of Ax and Sen; [Tem13, Remark 3.1.12(i)]).** Let $k$ be a base, and let $K$ be a closed subfield of $\Omega$ with $k \subseteq K \subseteq C$, where $C$ is the closure of $\tilde k$. Then $K \cap \tilde k$ is dense in $K$.

Status: a known result, with a proof here. It is a form of the theorem of Ax, Sen and Tate (J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428), and it is the form of [Tem13, Remark 3.1.12(i)]. The proof by Lemma 7.13.8 is new in this text in this form. It had no check by a second person.

Lean: `Singularity.T3SplitCriterion.isLimit_inf_algClosure` (tamnd/singularity-lean#1004), box K3 of tamnd/singularity-lean#673. It rests on `Singularity.T3AxSenTate.subset_closure_rootSet` (tamnd/singularity-lean#800), which proves Proposition 7.2.11.

*Proof.* Let $x \in K$ and let $B$ be a real number. Since $x \in C$, there is $\alpha \in \tilde k$ with $\nu(x - \alpha) > B$. Let $M$ be the normal closure of $k(\alpha)$ over $k$ in $\tilde k$, and apply Lemma 7.13.8 with $\delta = \nu(x - \alpha)$. It gives a field $k' \subseteq K \cap \tilde k$ with $\operatorname{dist}(\alpha, k') \ge \delta > B$. So there is $c \in k'$ with $\nu(\alpha - c) > B$, and then $\nu(x - c) \ge \min(\nu(x - \alpha), \nu(\alpha - c)) > B$. Since $B$ was arbitrary and $c \in K \cap \tilde k$, the set $K \cap \tilde k$ is dense in $K$. $\square$

The assembly in Temkin's proof meets a field $K$ that contains finite extensions of $k$, so that $k$ is not algebraically closed in $K$. It replaces $k$ by the closure of the algebraic part of $K$. The next corollary says that this new base is algebraically closed in $K$. So $K$ is split over it, by Corollary 7.13.9.

**Corollary 7.13.11 (the closed field of constants).** Let $k$ be a base, let $K \supseteq k$ be a closed subfield of $\Omega$, and let $L$ be the closure of $K \cap \tilde k$.

1. $L$ is a base, and $k \subseteq L \subseteq K$.
2. $L$ is algebraically closed in $K$.
3. $K$ is $L$-split.

Status: a claim with a written proof. Step 2 of the proof of [Tem13, Theorem 3.2.3] states part 2 "by the Ax-Sen theorem", and part 3 "by Corollary 3.1.11". Here part 2 gets a full proof. New in this text in this form. It had no check by a second person.

Lean: part 2 is `Singularity.T3SplitCriterion.mem_limitField_of_isAlgebraic` (tamnd/singularity-lean#1004), and part 3 follows from it and `Singularity.T3SplitCriterion.isSplitOver_iff`, box K3 of tamnd/singularity-lean#673. Part 1 is not yet in Lean as a separate statement.

*Proof.* (1) The set $K \cap \tilde k$ is a field, and it contains $k$. It is perfect: for $a \in K \cap \tilde k$, the field $k(a)$ is algebraic over the perfect field $k$, so it is perfect, and $a^{1/p} \in k(a) \subseteq K$. The field $K$ is closed, so $L \subseteq K$. The closure of a perfect subfield is perfect, by the argument of Example 7.13.6, part 1: if $a_n \to a$ with $a_n \in K \cap \tilde k$, then $(a_n^{1/p})$ is a Cauchy sequence, since $\nu(a_n^{1/p} - a_m^{1/p}) = \nu(a_n - a_m)/p$, and its limit $b \in L$ satisfies $b^p = a$. Finally $\nu$ is not trivial on $k \subseteq L$. So $L$ is a base.

(2) Let $x \in K$ be algebraic over $L$. Let $C$ be the closure of $\tilde k$. It is algebraically closed by (F6), and it is closed. Since $L \subseteq C$, the element $x$ is a root of a polynomial with coefficients in $C$, so $x \in C$. The field $L(x)$ is finite over $L$, so it is closed by (F1), and $k \subseteq L(x) \subseteq C$. By Theorem 7.13.10, $L(x) \cap \tilde k$ is dense in $L(x)$. But $L(x) \cap \tilde k \subseteq K \cap \tilde k \subseteq L$, and $L$ is closed. So $x \in L$.

(3) This follows from part 2 and Corollary 7.13.9 for the base $L$. $\square$

### Tame-closed bases and fields of type 4

Temkin sorts the complete fields $L$ of transcendence degree one over a complete field $k$ into four types. A field of type 1 lies in the closure of $\tilde k$. A field of type 2 has a residue field that is transcendental over the residue field of $k$. A field of type 3 has a value group $\Gamma_L$ such that $\Gamma_L/\Gamma_k$ is not a torsion group. A field of type 4 has none of these three properties. Theorem A is about fields of type 4 over a base with a divisible value group and an algebraically closed residue field. Over such a base, a field of type 4 has the value group and the residue field of the base. So the base comes arbitrarily close to each element of the field, but it never reaches the distance (Lemma 7.13.13).

**Definition 7.13.12 (tame-closed fields, immediate extensions, and one-dimensional fields of type 4).**

1. A closed subfield $K$ of $\Omega$ is *tame-closed* if $\nu$ is not trivial on $K$, the residue field of $K$ is algebraically closed, and the value group $\Gamma_K$ is divisible. A *tame-closed base* is a base that is tame-closed.
2. Let $F \subseteq E$ be closed subfields of $\Omega$. The field $E$ is *immediate* over $F$ if $\Gamma_E = \Gamma_F$ and the residue field of $E$ is the residue field of $F$.
3. Let $k$ be a base. A closed subfield $L \supseteq k$ of $\Omega$ is *one-dimensional of type 4 over $k$* if $L$ is of type 4 over $k$ in the sense of Definition 7.4.35, part 1, and there is $z \in L$ such that $L$ is finite over the closure of $k(z)$.

Status: definitions. Part 3 is the definition of [Tem13, Section 3.2] in field form. There, $L$ is one-dimensional over $k$ if $L$ is finite over the closure of $k(x)$ for some $x \in L$ outside the closure of $\tilde k$, and $L$ is of type 4 if $\Gamma_L/\Gamma_k$ is a torsion group and the residue field of $L$ is algebraic over that of $k$. Remark (R1) below shows that the element $z$ of part 3 lies outside the closure of $\tilde k$. By [Tem3, Remark 6.2.2], a base that satisfies [Tem3, Assumption 6.2.1(ii)] in characteristic $p$ is a tame-closed base.

Lean: `Singularity.T3QuotedInputs.IsTameClosed` and `Singularity.T3QuotedInputs.IsOneDimTypeFour` (tamnd/singularity-lean#996), box K1 of tamnd/singularity-lean#673. In Lean a field $k$ is tame-closed if each nonzero $x \in \tilde k$ has some $c \in k$ with $\nu(x - c) > \nu(x)$. By (F6) the value group of $\tilde k$ is $\mathbb{Q}\Gamma_k$ and its residue field is an algebraic closure of the residue field of $k$. So for a closed field $k$ with $\nu$ not trivial on $k$ the two definitions agree.

We use two remarks on part 3. Let $k$ be a base, and let $L$ be one-dimensional of type 4 over $k$, with $z$ as in part 3. Let $C$ be the closure of $\tilde k$.

- (R1) The element $z$ does not lie in $C$, and $\operatorname{dist}(z, \tilde k)$ is a real number. Indeed, $C$ is closed, and it is algebraically closed by (F6). If $z \in C$, then the closure of $k(z)$ lies in $C$. The field $L$ is finite over this closure, so $L$ is algebraic over $C$, and $L \subseteq C$. This contradicts Definition 7.4.35, part 1. So $z \notin C$. The set $\tilde k$ is dense in $C$, so $\operatorname{dist}(z, \tilde k) = \operatorname{dist}(z, C)$, and this is a real number by Lemma 7.13.1, part 3.
- (R2) If $k$ is tame-closed, then $L$ is immediate over $k$. Indeed, let $\gamma \in \Gamma_L$. Since $\Gamma_L/\Gamma_k$ is a torsion group, there is $n \ge 1$ with $n\gamma \in \Gamma_k$. The group $\Gamma_k$ is divisible, so $n\gamma = n\gamma'$ for some $\gamma' \in \Gamma_k$. Then $\gamma = \gamma'$, because $\mathbb{R}$ has no torsion. So $\Gamma_L = \Gamma_k$. The residue field of $L$ is algebraic over the residue field of $k$, which is algebraically closed, so the two residue fields are equal. It follows that each closed field $E$ with $k \subseteq E \subseteq L$ is immediate over $k$, and so it is tame-closed.

**Lemma 7.13.13 (immediate extensions).** Let $F \subseteq E$ be closed subfields of $\Omega$ with $E$ immediate over $F$, and let $x \in E$ with $x \notin F$. Then $\operatorname{dist}(x, F)$ is a real number, and $\nu(x - c) < \operatorname{dist}(x, F)$ for each $c \in F$.

Status: standard, with a proof here.

Lean: `Singularity.T3TameClosedField.exists_valuation_sub_lt_of_isAlgApprox` (tamnd/singularity-lean#1030), box K3 of tamnd/singularity-lean#673, for a field $E$ that is approximated by the algebraic closure of $F$. `Singularity.T3CriticalCoset.exists_dist` (tamnd/singularity-lean#1059) is the form that the proof of Proposition 7.13.21 uses.

*Proof.* Put $s = \operatorname{dist}(x, F)$. It is a real number by Lemma 7.13.1, part 3. Assume that $\nu(x - c) = s$ for some $c \in F$. Then $s \in \Gamma_E = \Gamma_F$, so there is $d \in F$ with $\nu(d) = s$. The element $(x - c)/d$ of $E$ has the value $0$. Its residue lies in the residue field of $E$, which is the residue field of $F$. So there is $e \in F$ with $\nu((x - c)/d - e) > 0$. Then $\nu(x - (c + de)) > \nu(d) = s$, and $c + de \in F$. This contradicts the definition of $s$. $\square$

**Lemma 7.13.14 (finite extensions of a tame-closed field).** Let $K$ be a tame-closed field.

1. Let $E \supseteq K$ be a closed subfield of $\Omega$ such that $\Gamma_E/\Gamma_K$ is a torsion group and the residue field of $E$ is algebraic over the residue field of $K$. Then $E$ is immediate over $K$, and $E$ is tame-closed. This applies to each subfield $E \supseteq K$ of $\Omega$ that is finite over $K$.
2. Let $x \in \Omega$ be algebraic over $K$ with $[K(x) : K]$ prime to $p$. Then $x \in K$.
3. Each polynomial with coefficients in $K$ of degree $d$ with $1 \le d \le p - 1$ is a product of linear factors over $K$.

Status: standard, with a proof here. Part 2 is the reason why only steps of degree $p$ occur in the proof of Theorem A.

Lean: in `Singularity.T3TameClosedField` (tamnd/singularity-lean#1030), box K3 of tamnd/singularity-lean#673. Part 1 is `isTameClosed_of_isAlgApprox`, for a field that is approximated by the algebraic closure of $K$, in the form that the proofs use. Part 2 is `mem_of_not_dvd_natDegree`. Part 3 is `mem_of_aeval_eq_zero_of_natDegree_lt` and `splits_of_natDegree_lt`.

*Proof.* (1) The argument of (R2) with $K$ in place of $k$ shows that $E$ is immediate over $K$. Then $\nu$ is not trivial on $E$, the residue field of $E$ is algebraically closed, and $\Gamma_E = \Gamma_K$ is divisible. So $E$ is tame-closed. If $E$ is finite over $K$, then $E$ is closed by (F1). By (F4), $\Gamma_E/\Gamma_K$ is finite and the residue field of $E$ is finite over that of $K$. So the hypotheses hold.

(2) The field $K(x)$ is finite over $K$, so by part 1 it is closed and immediate over $K$. Assume that $x \notin K$. By Lemma 7.13.13, $\nu(x - c) < \operatorname{dist}(x, K)$ for each $c \in K$. But by Lemma 7.13.2, $\nu(x - c) = \operatorname{dist}(x, K)$ for the average $c \in K$ of the conjugates of $x$. This is a contradiction. So $x \in K$.

(3) Each root $x \in \Omega$ of the polynomial satisfies $1 \le [K(x) : K] \le d < p$. So this degree is prime to $p$, and $x \in K$ by part 2. $\square$

**Corollary 7.13.15 (towers of steps of degree $p$).** Let $K$ be a tame-closed field, and let $E \supseteq K$ be a subfield of $\Omega$ that is finite over $K$. Then there are fields
$$K = E_0 \subseteq E_1 \subseteq \dots \subseteq E_n = E$$
with $[E_i : E_{i-1}] = p$ for $1 \le i \le n$. Each $E_i$ is closed, immediate over $K$ and tame-closed. In particular $[E : K] = p^n$.

Status: standard, with a proof here.

Lean: `Singularity.T3TameClosedField.exists_le_relfinrank_eq` and `Singularity.T3TameClosedField.exists_relfinrank_eq_pow` (tamnd/singularity-lean#1030), box K3 of tamnd/singularity-lean#673. The proof uses the theorems of Sylow and the Galois correspondence of Mathlib.

*Proof.* Step 1: the separable part. Let $E_{\mathrm{sep}}$ be the set of elements of $E$ that are separable over $K$. It is a field, and $E | E_{\mathrm{sep}}$ is purely inseparable. Let $M \subseteq \Omega$ be the normal closure of $E_{\mathrm{sep}}$ over $K$, and let $G = \operatorname{Gal}(M | K)$. Let $P$ be a Sylow $p$-subgroup of $G$, and let $F$ be its fixed field. Then $[F : K] = [G : P]$ is prime to $p$. For $y \in F$ the degree $[K(y) : K]$ divides $[F : K]$, so it is prime to $p$, and $y \in K$ by Lemma 7.13.14, part 2. So $F = K$ and $G = P$ is a $p$-group. Put $H_0 = \operatorname{Gal}(M | E_{\mathrm{sep}})$. If $H_{j-1}$ is a proper subgroup of the $p$-group $G$, then $H_{j-1}$ is a proper subgroup of its normalizer $N$ in $G$ [Lan02, Chapter I, Section 6]. The group $N/H_{j-1}$ is a $p$-group with more than one element, so it has a subgroup of order $p$, and its preimage $H_j$ in $N$ contains $H_{j-1}$ with index $p$. This gives a chain $H_0 \subseteq H_1 \subseteq \dots \subseteq H_q = G$ in which each index is $p$. By the Galois correspondence [Lan02, Chapter VI, Section 1], the fixed fields form a chain from $E_{\mathrm{sep}}$ down to $K$, and each step has degree $p$.

Step 2: the inseparable part. Let $F'$ be a field with $E_{\mathrm{sep}} \subseteq F' \subseteq E$ and $F' \ne E$. Choose $x \in E$ with $x \notin F'$. Since $E | E_{\mathrm{sep}}$ is purely inseparable, $x^{p^e} \in F'$ for some $e \ge 1$. Take the least such $e$, and put $y = x^{p^{e-1}}$. Then $y \notin F'$ and $y^p \in F'$. The minimal polynomial of $y$ over $F'$ divides $X^p - y^p = (X - y)^p$, so it is $(X - y)^j$ for some $j$ with $1 \le j \le p$. If $j < p$, its coefficient of $X^{j-1}$ is $-jy$, and $j$ is a unit, so $y \in F'$. This is false. So $[F'(y) : F'] = p$. We repeat this with $F'(y)$ in place of $F'$ until we reach $E$.

Step 3. Each field of the two chains is finite over $K$. By Lemma 7.13.14, part 1, it is closed, immediate over $K$ and tame-closed. $\square$

### The Gauss function at a point

Temkin compares the field generated by an element $z$ of type 4 with a ring of power series on a disc. The only thing that his proof takes from this comparison is a bound: the coefficients of a polynomial, expanded in powers of $X - z$, are bounded by its value at $z$. We state the bound with a function on polynomials, the Gauss function at $z$.

**Definition 7.13.16 (the Gauss function at a point).** For $P \in \Omega[X]$ the Hasse derivatives $P^{[i]}$ are defined by $P(X + Y) = \sum_{i \ge 0}P^{[i]}(X)Y^i$, as in Proposition 7.4.40. So $P = \sum_iP^{[i]}(z)(X - z)^i$ for each $z \in \Omega$. For $z \in \Omega$ and a real number $\rho$ the *Gauss function* at $z$ with radius $\rho$ is
$$w_{z,\rho}(P) = \min_{i \ge 0}\big(\nu(P^{[i]}(z)) + i\rho\big), \qquad w_{z,\rho}(0) = \infty.$$

Status: a definition. It is the valuation of the Gauss norm of $P$ on the disc with centre $z$ and radius $\rho$, in additive form.

This statement is not in Lean.

We use four simple properties. Write $w = w_{z,\rho}$ and $W = X - z$.

- (G1) $w(P + Q) \ge \min(w(P), w(Q))$, because the coefficients of $W^i$ add.
- (G2) $w(PQ) \ge w(P) + w(Q)$. Indeed, write $P = \sum_ip_iW^i$ and $Q = \sum_jq_jW^j$. The coefficient of $W^n$ in $PQ$ is $\sum_{i+j=n}p_iq_j$, and $\nu(p_iq_j) + n\rho = (\nu(p_i) + i\rho) + (\nu(q_j) + j\rho) \ge w(P) + w(Q)$.
- (G3) $w(P) \le \nu(P(z))$, because $P^{[0]}(z) = P(z)$.
- (G4) $w(\lambda) = \nu(\lambda)$ for a constant $\lambda$, and $w(X - \gamma) = \min(\nu(z - \gamma), \rho)$ for $\gamma \in \Omega$, because $X - \gamma = (z - \gamma) + W$.

In fact $w(PQ) = w(P) + w(Q)$ (Exercise 7), but we do not need this.

**Lemma 7.13.17 (the Gauss bound; [Tem3, Lemma 6.2.7]).** Let $k$ be a subfield of $\Omega$, and let $z \in \Omega$ such that $\rho = \operatorname{dist}(z, \tilde k)$ is a real number. Write $w = w_{z,\rho}$.

1. For each $P \in \tilde k[X]$ we have $w(P) = \nu(P(z))$. So $\nu(P^{[i]}(z)) + i\rho \ge \nu(P(z))$ for each $i \ge 0$.
2. Let $P \in \tilde k[X]$ be nonzero of degree $m$ with the leading coefficient $b_m$. Then $\nu(P(z)) \le \nu(b_m) + m\rho$. If $m \ge 1$ and $\nu(z - c) < \rho$ for each $c \in \tilde k$, the inequality is strict.

Status: standard, with a proof here. Part 2 is [Tem3, Lemma 6.2.7]. Part 1 takes the place of the isomorphism between a completed tensor product and a ring of power series in the proof of [Tem3, Lemma 6.2.9].

Lean: part 1 is `Singularity.T3OneVariableBound.valuation_hasseDeriv_eval_mul_le_of_coeff_mem` (tamnd/singularity-lean#870), the case of one variable of Lemma 3.52.9, with the algebraic closure $\tilde k$ in place of $K$. Part 2 is `Singularity.T3GaussPoint.leadingCoeff_mul_pow_le_valuation_aeval` and `Singularity.T3GaussPoint.leadingCoeff_mul_pow_lt_valuation_aeval` (tamnd/singularity-lean#1031), box K3 of tamnd/singularity-lean#673, and `Singularity.T3GaussPoint.valuation_hasseDeriv_mul_le` gives part 1 again in this setting.

*Proof.* The field $\tilde k$ is algebraically closed, because $\Omega$ is algebraically closed. Let $P \in \tilde k[X]$ be nonzero, and write $P = b_m\prod_{j=1}^m(X - \gamma_j)$ with $\gamma_j \in \tilde k$. Each $\nu(z - \gamma_j)$ is at most $\rho$.

(1) By (G4), $w(X - \gamma_j) = \min(\nu(z - \gamma_j), \rho) = \nu(z - \gamma_j)$. By (G2) and (G4),
$$w(P) \ge \nu(b_m) + \sum_{j=1}^m\nu(z - \gamma_j) = \nu(P(z)).$$
By (G3), $w(P) \le \nu(P(z))$. For $P = 0$ both sides are $\infty$.

(2) We have $\nu(P(z)) = \nu(b_m) + \sum_j\nu(z - \gamma_j) \le \nu(b_m) + m\rho$. If $m \ge 1$ and each $\nu(z - \gamma_j)$ is less than $\rho$, the inequality is strict. $\square$

**Example 7.13.18 (the Gauss function).** Let $k$, $z$ and $\rho$ be as in Lemma 7.13.17, and write $w = w_{z,\rho}$.

1. Let $c \in \tilde k$ and $P = (X - c)^p$. In characteristic $p$ we have $P = ((X - z) + (z - c))^p = (X - z)^p + (z - c)^p$. So $w(P) = \min(p\nu(z - c), p\rho) = p\nu(z - c) = \nu(P(z))$, as part 1 says.
2. Let $Q = X - z$. Then $Q(z) = 0$, but $w(Q) = \rho$. So part 1 fails for polynomials with coefficients outside $\tilde k$.

Status: an example with a written proof.

This statement is not in Lean.

The proof is the computation in the statement, with (G4) and $\nu(z - c) \le \rho$. $\square$

**Lemma 7.13.19 (density).** Let $k$ be a subfield of $\Omega$, and let $z \in \Omega$ such that $\rho = \operatorname{dist}(z, k) = \operatorname{dist}(z, \tilde k)$ is a real number and $\nu(z - c) < \rho$ for each $c \in \tilde k$. Then $z$ is transcendental over $k$, and $k[z]$ is dense in the closure of $k(z)$.

Status: standard, with a proof here. [Tem3, Section 6.2] states it before Lemma 6.2.7, with a sequence of discs.

Lean: the density claim is `Singularity.T3GaussPoint.isLimit_polynomial` (tamnd/singularity-lean#1031), box K3 of tamnd/singularity-lean#673, for a split coordinate $z$.

*Proof.* If $z$ were algebraic over $k$, then $z \in \tilde k$ and $\operatorname{dist}(z, \tilde k) = \infty$. So $z$ is transcendental. The field $k(z)$ is dense in its closure, so it is enough to show that each element $P(z)/Q(z)$ of $k(z)$, with $P, Q \in k[X]$ and $Q \ne 0$, is a limit of elements of $k[z]$. Since multiplication by $P(z)$ is continuous, it is enough to treat $1/Q(z)$. Write $Q = \lambda\prod_j(X - \gamma_j)$ with $\gamma_j \in \tilde k$. Each $\nu(z - \gamma_j)$ is less than $\rho = \operatorname{dist}(z, k)$. So there is $c \in k$ with $\nu(z - c) > \nu(z - \gamma_j)$ for each $j$. Then $\nu(c - \gamma_j) = \nu(z - \gamma_j)$, so $Q(c) \ne 0$, and
$$\frac{Q(z)}{Q(c)} = \prod_j\Big(1 + \frac{z - c}{c - \gamma_j}\Big)$$
with each fraction of value greater than $0$. So $h = Q(z)/Q(c) - 1$ lies in $k[z]$ and $\nu(h) > 0$. Then
$$\frac1{Q(z)} = \frac1{Q(c)}\cdot\frac1{1 + h} = \frac1{Q(c)}\sum_{n \ge 0}(-h)^n,$$
and the partial sums of this series lie in $k[z]$. $\square$

**Lemma 7.13.20 (no $p$-th root nearby; [Tem3, Lemma 6.2.8]).** Let $k$ be a subfield of $\Omega$, and let $z \in \Omega$ such that $\rho = \operatorname{dist}(z, \tilde k)$ is a real number. Then $\nu(x^p - z) \le \rho$ for each $x$ in the closure of $k(z)$. In particular, $z$ has no $p$-th root in the closure of $k(z)$.

Status: a known result, with a proof here. [Tem3, Lemma 6.2.8] is the last sentence. The bound is new in this text in this form. It had no check by a second person.

Lean: `Singularity.T3GaussPoint.le_valuation_pow_sub` and `Singularity.T3GaussPoint.pow_ne_of_isLimit` (tamnd/singularity-lean#1031), box K3 of tamnd/singularity-lean#673.

The idea. A $p$-th power has no linear term in $X - z$. So the linear term of $P^p - XQ^p$ is $-Q(z)^p$, and the Gauss bound turns this into a bound on the value at $z$.

*Proof.* As in Lemma 7.13.19, $z$ is transcendental over $k$. First let $x = P(z)/Q(z)$ with $P, Q \in k[X]$ and $Q \ne 0$. Put $F = P^p - XQ^p \in k[X]$ and $W = X - z$. Write $P = \sum_ip_iW^i$ and $Q = \sum_iq_iW^i$ with $p_i, q_i \in \Omega$. In characteristic $p$,
$$F = \sum_ip_i^pW^{pi} - (z + W)\sum_iq_i^pW^{pi}.$$
No index $pi$ equals $1$. So the coefficient of $W^1$ in $F$ is $F^{[1]}(z) = -q_0^p = -Q(z)^p$. By Lemma 7.13.17, part 1,
$$\nu(F(z)) \le \nu(F^{[1]}(z)) + \rho = p\nu(Q(z)) + \rho.$$
Now $F(z) = P(z)^p - zQ(z)^p = Q(z)^p(x^p - z)$. So $\nu(x^p - z) \le \rho$.

Let $x$ be in the closure of $k(z)$, and assume that $\nu(x^p - z) > \rho$. Choose $x' \in k(z)$ with $p\nu(x' - x) > \rho$. Then $\nu(x'^p - x^p) = p\nu(x' - x) > \rho$, so $\nu(x'^p - z) > \rho$. This contradicts the first case. A $p$-th root $x$ of $z$ would have $\nu(x^p - z) = \infty$. $\square$

### Equations of degree $p$

By Corollary 7.13.15, a finite extension of a tame-closed field is a tower of steps of degree $p$. Temkin describes a step $K \subseteq L$ of degree $p$ by an equation $T^p - aT + b = 0$ with $a \in \{0, 1\}$ and $b \in K$. For $a = 1$ it is an Artin-Schreier equation, and for $a = 0$ it asks for a $p$-th root of $-b$. The equation has no solution in $K$, but it nearly has one: the values $\nu(g(c))$ for $c \in K$ come arbitrarily close to a bound $\sigma$ and stay below it. An element of $L$ goes beyond $\sigma$. In [Tem3] this is a special coset $b + S_{a,s}(K)$. In characteristic $p$ the coset is the set of the elements $g(c) + d$ with $c \in K$ and $\nu(d) > \sigma$, and conditions (C1) and (C2) below are what the proof uses.

**Proposition 7.13.21 (the equation of a step of degree $p$; [Tem3, Proposition 6.1.4]).** Let $K$ be a tame-closed field, and let $L \supseteq K$ be a subfield of $\Omega$ with $[L : K] = p$. Then there are $a \in \{0, 1\}$, $b \in K$ and a real number $\sigma$, with $\sigma = 0$ if $a = 1$, such that the polynomial $g(T) = T^p - aT + b$ has the two properties

- (C1) $\nu(g(c)) < \sigma$ for each $c \in K$, and $\sup_{c \in K}\nu(g(c)) = \sigma$;
- (C2) $\nu(g(\alpha)) > \sigma$ for some $\alpha \in L$.

Status: a known result [Tem3, Proposition 6.1.4, parts (i) and (ii)], for a tame-closed field in characteristic $p$, with a proof here. Temkin's proof uses discs in two places: to show that the derivatives of the minimal polynomial have no zero near $\alpha$, and to find a zero of $g$ near $\alpha$. The proof below uses the factorization of the derivatives over $K$ (Lemma 7.13.14, part 3) and the product of the values $\nu(\alpha - \beta_j)$ over the roots $\beta_j$ of $g$. In the tame-closed case the tame base change of [Tem3, Proposition 6.1.4(ii)] is not needed. New in this text in this form. It had no check by a second person.

Lean: `Singularity.T3CriticalCoset.exists_isCriticalCoset_of_natDegree_eq` and `Singularity.T3CriticalCoset.exists_isCriticalCoset` (tamnd/singularity-lean#1059), box K3, chain A, of tamnd/singularity-lean#673. Lean writes the values multiplicatively, so the number $\sigma$ becomes a real number $s > 0$, with $s = 1$ if $a = 1$.

The idea. If $L | K$ is inseparable, it is generated by a $p$-th root. If it is separable, we expand the minimal polynomial of an element $\alpha$ of $L$ around a good centre $c' \in K$. The terms of degree $2$ to $p - 1$ are then small at $\alpha - c'$, and we drop them. What is left is $T^p - aT + b$.

*Proof.* The field $L$ is closed and immediate over $K$, by Lemma 7.13.14, part 1. So by Lemma 7.13.13, for each $x \in L$ with $x \notin K$ the distance $\operatorname{dist}(x, K)$ is a real number, and $\nu(x - c) < \operatorname{dist}(x, K)$ for each $c \in K$.

Case 1: $L | K$ is not separable. The separable degree of $L | K$ divides $p$ and is less than $p$, so it is $1$, and $L | K$ is purely inseparable. Choose $\beta \in L$ with $\beta \notin K$. Its minimal polynomial over $K$ has the form $X^{p^e} - \beta^{p^e}$ [Lan02, Chapter V, Section 6], and its degree is $[K(\beta) : K] = p$. So $\beta^p \in K$. Put $a = 0$, $b = -\beta^p$, $r = \operatorname{dist}(\beta, K)$ and $\sigma = pr$. For $c \in K$ we have $g(c) = c^p - \beta^p = (c - \beta)^p$, so $\nu(g(c)) = p\nu(c - \beta) < pr = \sigma$, and the supremum of these values is $pr = \sigma$. This is (C1). Also $g(\beta) = 0$, so (C2) holds with $\alpha = \beta$.

Case 2: $L | K$ is separable. Choose $\alpha \in L$ with $\alpha \notin K$. Then $L = K(\alpha)$, because $p$ is prime. Put $r = \operatorname{dist}(\alpha, K)$, and let $f$ be the minimal polynomial of $\alpha$ over $K$. It has degree $p$, and it is separable, so $f' \ne 0$.

Step 1: the roots of the Hasse derivatives. For $1 \le i \le p - 1$ the polynomial $f^{[i]} \in K[X]$ has degree less than $p$. Let $R$ be the set of the roots in $\Omega$ of the nonzero polynomials among $f^{[1]}, \dots, f^{[p-1]}$. It is finite, and $R \subseteq K$ by Lemma 7.13.14, part 3. So $\nu(\alpha - \gamma) < r$ for each $\gamma \in R$. Fix a real number $\mu < r$ with $\mu > \nu(\alpha - \gamma)$ for each $\gamma \in R$. We call $c' \in K$ *admissible* if $\nu(\alpha - c') \ge \mu$. Since $r$ is the supremum of the values $\nu(\alpha - c')$, there are admissible $c'$ with $\nu(\alpha - c')$ as close to $r$ as we want. For admissible $c'$ and $\gamma \in R$ we have $\nu(\alpha - c') > \nu(\alpha - \gamma)$, and so
$$\nu(c' - \gamma) = \nu(\alpha - \gamma). \qquad (2)$$

Step 2: the values of the coefficients. For $c' \in K$ the polynomial $f(T + c') = \sum_{i=0}^pf^{[i]}(c')T^i$ is the minimal polynomial of $\alpha - c'$, and $f^{[p]} = 1$. For $1 \le i \le p - 1$ the value $e_i = \nu(f^{[i]}(c'))$ is the same for all admissible $c'$. Indeed, if $f^{[i]} = 0$ then $e_i = \infty$. Otherwise $f^{[i]} = \lambda_i\prod_\gamma(X - \gamma)$ with roots $\gamma \in R$, and by (2), $\nu(f^{[i]}(c')) = \nu(\lambda_i) + \sum_\gamma\nu(\alpha - \gamma)$. The value $e_1$ is a real number, because $f' = f^{[1]} \ne 0$ has no root at an admissible $c'$, by (2).

Claim A: $e_1 \ge (p - 1)r$. Let $c'$ be admissible. The roots of $f(T + c')$ are the conjugates of $\alpha - c'$ over $K$. By Lemma 7.13.1, part 1, each of them has the value $\nu(\alpha - c')$. Up to a sign, the coefficient $f^{[1]}(c')$ of $T$ is the sum of the products of $p - 1$ of the $p$ roots. So $e_1 \ge (p - 1)\nu(\alpha - c')$. We let $\nu(\alpha - c')$ tend to $r$.

Claim B: $e_i + ir > pr$ for $2 \le i \le p - 1$. Fix an admissible $c'$. We take the derivative of $f(c' + Y) = \sum_if^{[i]}(c')Y^i$ with respect to $Y$:
$$f'(c' + Y) = \sum_{i \ge 1}if^{[i]}(c')Y^{i-1}.$$
On the other hand $f' = \lambda_1\prod_\gamma(X - \gamma)$ with $\gamma \in R$. So $f'(c' + Y) = f'(c')\prod_\gamma(1 + u_\gamma Y)$ with $u_\gamma = (c' - \gamma)^{-1}$, and $\nu(u_\gamma) = -\nu(\alpha - \gamma) > -\mu$ by (2). Expand $\prod_\gamma(1 + u_\gamma Y) = \sum_js_jY^j$. Each $s_j$ is a sum of products of $j$ of the $u_\gamma$, so $\nu(s_j) > -j\mu$ for $j \ge 1$. We compare the coefficients of $Y^{i-1}$ and get $if^{[i]}(c') = f'(c')s_{i-1}$. For $2 \le i \le p - 1$ the integer $i$ is a nonzero element of $\mathbb{F}_p$, so $\nu(i) = 0$, and
$$e_i = e_1 + \nu(s_{i-1}) > e_1 - (i - 1)\mu > e_1 - (i - 1)r.$$
With Claim A, $e_i + ir > e_1 + r \ge pr$.

Step 3: the choice of the centre. The finitely many strict inequalities $e_i + ir > pr$ for $2 \le i \le p - 1$, and the inequality $e_1 + r > pr$ in the case $e_1 > (p - 1)r$, stay true if we replace the term $ir$ by $ir_0$ for a number $r_0 < r$ close enough to $r$, and keep the right side $pr$. That is, $e_i + ir_0 > pr$ for these $i$. Here the values $e_i$ do not depend on the admissible centre, by Step 2. Choose an admissible $c'$ such that $r_0 = \nu(\alpha - c')$ is this close to $r$. Put $\alpha_1 = \alpha - c'$. Then $L = K(\alpha_1)$, $\operatorname{dist}(\alpha_1, K) = r$ and $\nu(\alpha_1) = r_0$. The minimal polynomial of $\alpha_1$ is
$$f_1(T) = f(T + c') = T^p + \sum_{i=1}^{p-1}a_iT^i + a_0, \qquad a_i = f^{[i]}(c'),$$
with $\nu(a_i) = e_i$ for $1 \le i \le p - 1$.

Step 4: the truncation. Put $\sigma = pr$ and $b = a_0$. If $e_1 = (p - 1)r$, put $a = -a_1$. If $e_1 > (p - 1)r$, put $a = 0$. Let $g(T) = T^p - aT + b$. Then $f_1 - g$ is the sum of the terms $a_iT^i$ with $2 \le i \le p - 1$, and also of the term $a_1T$ if $a = 0$. Each of these terms has at $\alpha_1$ a value $e_i + ir_0 > pr$, by Step 3. Since $f_1(\alpha_1) = 0$, we get $\nu(g(\alpha_1)) > \sigma$. This is (C2) for $\alpha_1$.

Step 5: a root of $g$ near $\alpha_1$. Write $g = \prod_{j=1}^p(T - \beta_j)$ over $\Omega$. Then $\sum_j\nu(\alpha_1 - \beta_j) = \nu(g(\alpha_1)) > pr$. So some root $\beta$ of $g$ has $\nu(\alpha_1 - \beta) > r$.

Step 6: (C1). Let $c \in K$. Then $\nu(c - \alpha_1) < r < \nu(\alpha_1 - \beta)$, so $\nu(c - \beta) = \nu(c - \alpha_1) < r$. In characteristic $p$ we have $g(\beta + \theta) = g(\beta) + \theta^p - a\theta$. So the roots of $g$ are the elements $\beta + \theta$ with $\theta^p = a\theta$. If $a = 0$, then $\theta = 0$. If $a \ne 0$, then $\nu(a) = e_1 = (p - 1)r$, and each $\theta \ne 0$ satisfies $\theta^{p-1} = a$, so $\nu(\theta) = r$. In both cases $\nu(c - (\beta + \theta)) = \nu(c - \beta)$ for each root $\beta + \theta$, because $\nu(c - \beta) < r \le \nu(\theta)$. So
$$\nu(g(c)) = p\nu(c - \beta) = p\nu(c - \alpha_1) < pr = \sigma.$$
The supremum of $\nu(c - \alpha_1)$ over $c \in K$ is $r$, so the supremum of $\nu(g(c))$ is $\sigma$. This is (C1).

Step 7: the case $a \ne 0$. The polynomial $T^{p-1} - a$ has a root $u \in K$, by Lemma 7.13.14, part 3, and $\nu(u) = \nu(a)/(p - 1) = r$. Since $au = u^p$, we have $g(uT) = u^p(T^p - T + u^{-p}b)$. Put $g_1(T) = T^p - T + u^{-p}b$. For $c \in K$, $\nu(g_1(c)) = \nu(g(uc)) - pr$, and $c \mapsto uc$ is a bijection of $K$. So $g_1$ satisfies (C1) with $\sigma = 0$. Also $\nu(g_1(\alpha_1/u)) = \nu(g(\alpha_1)) - pr > 0$, which is (C2). We replace $(a, b, \sigma, \alpha)$ by $(1, u^{-p}b, 0, \alpha_1/u)$. $\square$

**Lemma 7.13.22 (the Artin-Schreier root; [Tem3, Proposition 6.1.4(iii)]).** Let $K \subseteq L$ be closed subfields of $\Omega$, let $b \in K$, and assume that $g(T) = T^p - T + b$ has no root in $K$. Let $\alpha \in L$ with $\nu(g(\alpha)) > 0$. Then $L$ contains a root $\beta$ of $g$ with $\nu(\alpha - \beta) > 0$, and $\beta \notin K$.

Status: a known result [Tem3, Proposition 6.1.4(iii)], with a proof here. It is a case of Krasner's lemma, and the proof uses Lemma 7.13.1 in its place.

Lean: `Singularity.T3CriticalCoset.exists_artinSchreier_root` and `Singularity.T3CriticalCoset.exists_artinSchreier_root_not_mem` (tamnd/singularity-lean#1059), box K3, chain A, of tamnd/singularity-lean#673.

*Proof.* Let $\beta_0$ be a root of $g$ in $\Omega$. The roots of $g$ are the elements $\beta_0 + i$ with $i \in \mathbb{F}_p$, because $(\beta_0 + i)^p - (\beta_0 + i) = \beta_0^p - \beta_0$. So $\sum_{i \in \mathbb{F}_p}\nu(\alpha - \beta_0 - i) = \nu(g(\alpha)) > 0$, and some root $\beta$ has $\nu(\alpha - \beta) > 0$. For $i \ne 0$ we have $\nu(i) = 0 < \nu(\beta - \alpha)$, so $\nu(\alpha - (\beta + i)) = 0$.

Assume that $\beta \notin L$. The roots of $g$ are distinct, so $\beta$ is separable over $L$, and it has a conjugate $\beta' \ne \beta$ over $L$. It is a root of $g$, so $\beta' = \beta + i$ with $i \ne 0$. By Lemma 7.13.1, part 2, for the closed field $L$ and the element $\alpha \in L$, we get $\nu(\beta' - \alpha) = \nu(\beta - \alpha) > 0$. But $\nu(\beta + i - \alpha) = 0$. This is a contradiction. So $\beta \in L$. Since $g$ has no root in $K$, $\beta \notin K$. $\square$

**Example 7.13.23 (a step by a $p$-th root).** Let $k$ be a tame-closed base, and let $K$ be one-dimensional of type 4 over $k$ and $k$-split, with $K$ the closure of $k(z)$. Put $\rho = \operatorname{dist}(z, k)$, let $y = z^{1/p} \in \Omega$, and let $L = K(y)$.

1. $\rho = \operatorname{dist}(z, \tilde k)$ is a real number, and $L | K$ is purely inseparable of degree $p$.
2. $\operatorname{dist}(y, K) = \rho/p$. So Case 1 of the proof of Proposition 7.13.21, with $\beta = y$, gives $a = 0$, $b = -z$ and $\sigma = \rho$. In particular the bound of Lemma 7.13.20 is sharp: $\sup_{x \in K}\nu(x^p - z) = \rho$.
3. $L$ is the closure of $k(y)$.

Status: an example with a written proof. New in this text. It had no check by a second person.

This statement is not in Lean.

*Proof.* (1) $\rho$ is real by (R1), and equal to $\operatorname{dist}(z, \tilde k)$ because $K$ is $k$-split. By Lemma 7.13.20, $y \notin K$. Since $y^p = z \in K$, the argument of Step 2 of the proof of Corollary 7.13.15 shows that $[L : K] = p$, and $L | K$ is purely inseparable.

(2) For $x \in K$, Lemma 7.13.20 gives $p\nu(x - y) = \nu(x^p - z) \le \rho$. So $\operatorname{dist}(y, K) \le \rho/p$. For $c \in k$ the element $c^{1/p}$ lies in $k$, because $k$ is perfect, and $\nu(c^{1/p} - y) = \nu(c - z)/p$. The supremum over $c \in k$ is $\rho/p$. So $\operatorname{dist}(y, K) = \rho/p$, and $\sigma = p \cdot \rho/p = \rho$.

(3) The field $L$ is closed by (F1). Since $z = y^p \in k(y)$, the closure of $k(y)$ contains $K$ and $y$, so it contains $L$. It lies in $L$, because $y \in L$. $\square$

### The normal form

In this subsection we fix the following data.

- (N) $k$ is a base, $z \in \Omega$, $\rho = \operatorname{dist}(z, k) = \operatorname{dist}(z, \tilde k)$ is a real number, $\nu(z - c) < \rho$ for each $c \in \tilde k$, and $K$ is the closure of $k(z)$.

By Lemma 7.13.19, $z$ is transcendental over $k$ and $k[z]$ is dense in $K$. For $B \in k[X]$ the degree of $B(z)$ in $z$ is the degree of $B$.

The equation of Proposition 7.13.21 has a coefficient $b \in K$. We may change $b$ a little without losing (C1) and (C2). Temkin shows that a suitable change makes $b$ an element of $k$ or a generator of $K$. In the proof of Theorem A, a generator $b$ of $K$ leads to a generator of $L$. The key is a bound on the leading coefficient.

**Lemma 7.13.24 (the leading coefficient; [Tem3, Lemma 6.2.9]).** Assume (N). Let $a \in \{0, 1\}$ and let $\sigma$ be a real number, with $\sigma = 0$ if $a = 1$. Let $B \in k[X]$ have degree $m \ge 1$, with $p \nmid m$ and the leading coefficient $b_m$, and put $b = B(z)$. Assume that $\sup_{c \in K}\nu(c^p - ac + b) \ge \sigma$. Then $\nu(b_m) + m\rho \ge \sigma$, and the inequality is strict if $m \ge 2$.

Status: a known result [Tem3, Lemma 6.2.9], in characteristic $p$, with a proof here. Temkin's estimates "up to small terms" are exact identities in characteristic $p$, and the Gauss bound (Lemma 7.13.17) replaces the completed tensor product. New in this text in this form. It had no check by a second person.

Lean: `Singularity.T3CosetNormalForm.leadingCoeff_mul_pow_le` (tamnd/singularity-lean#1062), box K3, chain A, of tamnd/singularity-lean#673.

The idea. Approximate $c$ by a polynomial $C(z)$. Then $F = B + C^p - aC$ has a large value at $z$, so by the Gauss bound all its coefficients in powers of $X - z$ are small. A $p$-th power has no linear term, so for $a = 0$ the linear coefficient of $F$ is $B'(z)$. For $a = 1$ an Artin-Schreier reduction moves the coefficients of $B$ at the powers $p^n$ to the linear term.

*Proof.* Write $W = X - z$, and for a polynomial $F \in \Omega[X]$ call $F^{[i]}(z)$ its coefficient of $W^i$.

Step 0: a polynomial $F$. Let $\eta > 0$. Choose $c \in K$ with $\nu(c^p - ac + b) > \sigma - \eta$. By Lemma 7.13.19 there is $C \in k[X]$ such that $\delta = C(z) - c$ has a value so large that $\nu(\delta^p - a\delta) > \sigma - \eta$. Put $F = B + C^p - aC \in k[X]$. Then $F(z) = (c^p - ac + b) + (\delta^p - a\delta)$, so $\nu(F(z)) > \sigma - \eta$. By Lemma 7.13.17, part 1,
$$\nu(F^{[i]}(z)) + i\rho > \sigma - \eta \quad \text{for each } i \ge 0. \qquad (3)$$

Case $a = 0$. In characteristic $p$, $C^p = \sum_iC^{[i]}(z)^pW^{pi}$ has no term in $W^1$. So $F^{[1]}(z) = B^{[1]}(z) = B'(z)$. By (3), $\nu(B'(z)) + \rho > \sigma - \eta$ for each $\eta > 0$, so $\nu(B'(z)) + \rho \ge \sigma$. The polynomial $B' \in k[X]$ has degree $m - 1$ and the leading coefficient $mb_m$, and $\nu(m) = 0$ because $p \nmid m$. By Lemma 7.13.17, part 2, $\nu(B'(z)) \le \nu(b_m) + (m - 1)\rho$, with strict inequality if $m \ge 2$. So $\nu(b_m) + m\rho \ge \nu(B'(z)) + \rho \ge \sigma$, with strict inequality if $m \ge 2$.

Case $a = 1$ and $\sigma = 0$. Step 1: the Artin-Schreier reduction. Write $B = \sum_{i=0}^mB_iW^i$ with $B_i = B^{[i]}(z)$. Let $i = p^nj$ with $n \ge 1$ and $p \nmid j$. Put $y_t = B_i^{1/p^t}W^{p^{n-t}j}$ for $0 \le t \le n$. Then $y_{t+1}^p = y_t$, so
$$B_iW^i - B_i^{1/p^n}W^j = y_0 - y_n = \sum_{t=0}^{n-1}(y_{t+1}^p - y_{t+1}).$$
Also $B_0 = \gamma_0^p - \gamma_0$ for some $\gamma_0 \in \Omega$, because $\Omega$ is algebraically closed. We sum these identities. We get $\Gamma \in \Omega[W]$ with $B = B^* + \Gamma^p - \Gamma$, where $B^*$ has nonzero coefficients only at the powers $W^j$ with $j \ge 1$ and $p \nmid j$. Its coefficient of $W^1$ is
$$\beta = \sum_{n \ge 0,\ p^n \le m}B_{p^n}^{1/p^n}.$$

Step 2: $\nu(\beta) + \rho \ge 0$. Assume that $\tau = \nu(\beta) + \rho < 0$. Choose $\eta$ with $0 < \eta < -\tau$, and take $C$ and $F$ as in Step 0. Put $E = C + \Gamma = \sum_ie_iW^i$. In characteristic $p$, $F = B + C^p - C = B^* + E^p - E$. The coefficient of $W^1$ in $F$ is $\beta - e_1$, because $E^p$ has only powers $W^{pi}$. By (3), $\nu(\beta - e_1) + \rho > -\eta > \tau = \nu(\beta) + \rho$. So $\nu(e_1) = \nu(\beta)$, and $\nu(e_1) + \rho = \tau$. Let $i \ge 1$ be the largest index with $\nu(e_i) + i\rho \le \tau$. The coefficient of $W^{pi}$ in $F$ is $e_i^p - e_{pi}$, because $B^*$ has no term at an index divisible by $p$. Here $\nu(e_i^p) + pi\rho = p(\nu(e_i) + i\rho) \le p\tau < \tau$, since $\tau < 0$. Also $\nu(e_{pi}) + pi\rho > \tau$ by the choice of $i$, since $pi > i$. So the coefficient of $W^{pi}$ in $F$ has $\nu(e_i^p - e_{pi}) + pi\rho \le p\tau < \tau < -\eta$. This contradicts (3).

Step 3: $\nu(\beta) \le \nu(b_m) + (m - 1)\rho$, with strict inequality if $m \ge 2$. Write $B = \sum_jb_jX^j$. Then $B_{p^n} = \sum_j\binom{j}{p^n}b_jz^{j-p^n}$. In characteristic $p$ the map $x \mapsto x^{1/p^n}$ of $\Omega$ is a ring homomorphism, and it fixes the elements of $\mathbb{F}_p$. Let $N$ be the largest integer with $p^N \le m$, and put $y = z^{1/p^N}$. Then
$$B_{p^n}^{1/p^n} = \sum_j\binom{j}{p^n}b_j^{1/p^n}y^{p^{N-n}(j - p^n)},$$
with $b_j^{1/p^n} \in k$ because $k$ is perfect. So $\beta = Q(y)$ for a polynomial $Q \in k[Y]$. The exponent $p^{N-n}(j - p^n) = p^N(j/p^n - 1)$ is largest for $n = 0$ and $j = m$, where it is $p^N(m - 1)$ with the coefficient $mb_m$. Every other pair $(n, j)$ gives a smaller exponent, since $j/p^n < m$ for $n = 0$ and $j < m$, and $j/p^n \le m/p < m$ for $n \ge 1$. So $Q$ has degree $M = p^N(m - 1)$ and its leading coefficient has the value $\nu(b_m)$. For $c \in \tilde k$ we have $(y - c)^{p^N} = z - c^{p^N}$. The map $c \mapsto c^{p^N}$ is a bijection of $\tilde k$. So $\operatorname{dist}(y, \tilde k) = \rho/p^N$, and $\nu(y - c) < \rho/p^N$ for each $c \in \tilde k$. By Lemma 7.13.17, part 2, for $y$,
$$\nu(\beta) = \nu(Q(y)) \le \nu(b_m) + M\rho/p^N = \nu(b_m) + (m - 1)\rho,$$
with strict inequality if $M \ge 1$, that is, if $m \ge 2$.

Steps 2 and 3 give $0 \le \nu(\beta) + \rho \le \nu(b_m) + m\rho$, with strict inequality if $m \ge 2$. $\square$

**Proposition 7.13.25 (the normal form; [Tem3, Proposition 6.2.4], type 4).** Assume (N). Let $a \in \{0, 1\}$ and let $\sigma$ be a real number, with $\sigma = 0$ if $a = 1$. Let $b \in K$ such that $g(T) = T^p - aT + b$ satisfies (C1). Then there are $c_0 \in K$ and $d \in K$ with $\nu(d) > \sigma$ such that $b^* = b + c_0^p - ac_0 + d$ has one of two properties: $b^* \in k$, or $K$ is the closure of $k(b^*)$. The polynomial $g^*(T) = T^p - aT + b^*$ satisfies (C1), and $g^*(x) = g(x + c_0) + d$ for each $x \in \Omega$.

Status: a known result, the type 4 case of [Tem3, Proposition 6.2.4], in characteristic $p$, with a proof here. Temkin's proof recentres $z$ in the case $p \mid m$. In characteristic $p$ this is not needed. New in this text in this form. It had no check by a second person.

Lean: `Singularity.T3CosetNormalForm.exists_normalForm` (tamnd/singularity-lean#1062), box K3, chain A, of tamnd/singularity-lean#673, with the move of the first paragraph of the proof as `Singularity.T3CosetNormalForm.isCriticalCoset_move`.

*Proof.* We call the passage from $b$ to $b + c^p - ac + d$, with $c, d \in K$ and $\nu(d) > \sigma$, a *move*. Two moves in a row form one move. After a move by $(c, d)$ the new polynomial is $x \mapsto g(x + c) + d$, as a direct computation shows. It satisfies (C1): for $x \in K$ we have $\nu(g(x + c)) < \sigma < \nu(d)$, so $\nu(g(x + c) + d) = \nu(g(x + c))$, and $x \mapsto x + c$ is a bijection of $K$.

First we move $b$ into $k[z]$. By Lemma 7.13.19 there is $B \in k[X]$ with $\nu(B(z) - b) > \sigma$. The move by $(0, B(z) - b)$ replaces $b$ by $B(z)$. Now let $b = B(z)$ with $B \in k[X]$ of degree $m$ and the leading coefficient $b_m$. While $m \ge 2$ we lower $m$ by a move that keeps $b$ in $k[z]$.

- If $p \mid m$, put $c = (-b_m)^{1/p}z^{m/p}$. It lies in $k[z]$, because $k$ is perfect. Then $b + c^p - ac = B(z) - b_mz^m - ac$ is a polynomial in $z$ of degree less than $m$, because $m/p < m$. This is a move by $(c, 0)$.
- If $p \nmid m$, condition (C1) gives $\sup_{c \in K}\nu(c^p - ac + b) = \sigma$. By Lemma 7.13.24, $\nu(b_m) + m\rho > \sigma$. Since $\rho = \operatorname{dist}(z, k)$, there is $z_0 \in k$ with $\nu(b_m) + m\nu(z - z_0) > \sigma$. Put $d = -b_m(z - z_0)^m$. Then $\nu(d) > \sigma$, and $b + d$ is a polynomial in $z$ of degree less than $m$. This is a move by $(0, d)$.

After finitely many moves $m \le 1$, so $b^* = b_0 + b_1z$ with $b_0, b_1 \in k$. If $b_1 = 0$, then $b^* \in k$. If $b_1 \ne 0$, then $k(b^*) = k(z)$, and $K$ is the closure of $k(b^*)$. $\square$

### Perturbation and degrees

The last step of the proof of Theorem A meets an element $b'$ of $L$ that is close to a generator $b$ of $K$, but $b'$ lies outside $K$. Lemma 7.4.16 moves a coordinate only inside the field that it generates, so it does not apply. The next three lemmas compare the closures of $k(b)$ and $k(b')$ directly. They are Temkin's Lemmas 6.3.2 and 6.3.3, and they use bases that are almost orthogonal, a standard tool of non-archimedean analysis [BGR, Chapter 2].

**Lemma 7.13.26 (subspaces of finite dimension).** Let $A$ be a closed subfield of $\Omega$, and let $V \subseteq \Omega$ be an $A$-vector subspace of finite dimension $n$.

1. For each real number $\varepsilon > 0$, $V$ has an $A$-basis $v_1, \dots, v_n$ such that $\nu(\sum_ia_iv_i) \le \min_i\nu(a_iv_i) + \varepsilon$ for all $a_1, \dots, a_n \in A$.
2. $V$ is closed in $\Omega$.

Status: standard [BGR, Chapter 2], with a proof here.

Lean: part 1 is `Singularity.T3OrthogonalPerturb.exists_orthogonal_basis` and part 2 is `Singularity.T3OrthogonalPerturb.isClosed_submodule` (tamnd/singularity-lean#1028), box K3 of tamnd/singularity-lean#673.

*Proof.* We use induction on $n$. For $n = 0$, $V = \{0\}$, and both claims hold. Let $n \ge 1$, and assume both claims for dimension $n - 1$. Choose a basis $x_1, \dots, x_n$ of $V$, and let $V'$ be the span of $x_1, \dots, x_{n-1}$.

(1) Let $\varepsilon > 0$. By the induction hypothesis, $V'$ is closed, and it has a basis $v_1, \dots, v_{n-1}$ with the property of part 1 for $\varepsilon/2$. Since $x_n \notin V'$ and $V'$ is closed, $s = \operatorname{dist}(x_n, V')$ is a real number. Choose $u \in V'$ with $\nu(x_n - u) > s - \varepsilon/2$, and put $v_n = x_n - u$. Then $\operatorname{dist}(v_n, V') = s$ and $\nu(v_n) > s - \varepsilon/2$. Let $x = y + a_nv_n$ with $y = \sum_{i<n}a_iv_i$. If $a_n = 0$, the claim holds by the choice of $v_1, \dots, v_{n-1}$. Let $a_n \ne 0$. Then $-y/a_n \in V'$, so
$$\nu(x) = \nu(a_n) + \nu(v_n + y/a_n) \le \nu(a_n) + s < \nu(a_nv_n) + \varepsilon/2.$$
If $\nu(x) \le \nu(y)$, then $\nu(x) \le \min_{i<n}\nu(a_iv_i) + \varepsilon/2$. If $\nu(x) > \nu(y)$, then $\nu(a_nv_n) = \nu(x - y) = \nu(y)$, and so $\nu(x) < \nu(y) + \varepsilon/2 \le \min_{i<n}\nu(a_iv_i) + \varepsilon$. In both cases $\nu(x) \le \min_{i \le n}\nu(a_iv_i) + \varepsilon$.

(2) Take a basis as in part 1 with $\varepsilon = 1$. Let $x^{(l)} = \sum_ia_i^{(l)}v_i$ be elements of $V$ that converge to $x \in \Omega$. By part 1, $\nu((a_i^{(l)} - a_i^{(l')})v_i) \ge \nu(x^{(l)} - x^{(l')}) - 1$ for each $i$. So each sequence $(a_i^{(l)})_l$ is a Cauchy sequence in $A$, and it converges to some $a_i \in A$, because $A$ is closed. Then $x = \sum_ia_iv_i \in V$. $\square$

**Lemma 7.13.27 (perturbation; [Tem3, Lemma 6.3.2]).** Let $F$ be a subfield of $\Omega$, let $z \in \Omega$ such that $\rho = \operatorname{dist}(z, \tilde F)$ is a real number, and let $z' \in \Omega$ and a real number $\varepsilon > 0$ with $\nu(z' - z) \ge \rho + \varepsilon$. Then $\operatorname{dist}(z', \tilde F) = \rho$, and there is a field isomorphism $\varphi$ from the closure of $F(z)$ onto the closure of $F(z')$ over $F$ with $\varphi(z) = z'$ and
$$\nu(\varphi(x)) = \nu(x), \qquad \nu(\varphi(x) - x) \ge \nu(x) + \varepsilon$$
for each $x$ in the closure of $F(z)$.

Status: a known result [Tem3, Lemma 6.3.2], with a proof here. Temkin writes $|x - \varphi(x)| < \varepsilon|x|$. After a passage to limits only the weak inequality is clear, and the form above uses the weak inequality from the start.

Lean: `Singularity.T3OrthogonalPerturb.exists_isometry_of_lt_dist`, and on the closures `Singularity.T3OrthogonalPerturb.exists_near_of_lt_dist` (tamnd/singularity-lean#1028), box K3 of tamnd/singularity-lean#673. `Singularity.T3PerturbRigid.valuation_div_sub_le` (tamnd/singularity-lean#934) proves the same kind of bound for rational functions in several variables, with an analytic bound in place of $\rho$.

*Proof.* Let $U$ be the set of the elements $1 + u$ of $\Omega$ with $\nu(u) \ge \varepsilon$. It is a subgroup of $\Omega^\times$: $(1 + u)(1 + u') = 1 + (u + u' + uu')$, and $(1 + u)^{-1} = 1 - u/(1 + u)$ with $\nu(1 + u) = 0$.

Since $\nu(z' - z) > \rho$, (1) gives $\operatorname{dist}(z', \tilde F) = \rho$. So $z$ and $z'$ are not in $\tilde F$, and they are transcendental over $F$. Let $\gamma \in \tilde F$. Then $\nu(z - \gamma) \le \rho$, so $\nu(z' - z) \ge \nu(z - \gamma) + \varepsilon$, and $(z' - \gamma)/(z - \gamma) = 1 + (z' - z)/(z - \gamma) \in U$. Let $R = P/Q \in F(X)$ be nonzero. We factor $P$ and $Q$ over the algebraically closed field $\tilde F$ and get $R(z')/R(z) \in U$. The map $\varphi_0 \colon F(z) \to F(z')$, $R(z) \mapsto R(z')$, is a field isomorphism over $F$, because $z$ and $z'$ are transcendental. For each $x \in F(z)$ we have $\varphi_0(x) = x(1 + u)$ with $\nu(u) \ge \varepsilon$. So $\nu(\varphi_0(x)) = \nu(x)$ and $\nu(\varphi_0(x) - x) \ge \nu(x) + \varepsilon$.

The map $\varphi_0$ keeps $\nu$, and it is additive, so $\nu(\varphi_0(x) - \varphi_0(x')) = \nu(x - x')$. So it maps Cauchy sequences to Cauchy sequences. For $x$ in the closure of $F(z)$ choose $x_n \in F(z)$ with $x_n \to x$, and put $\varphi(x) = \lim\varphi_0(x_n)$. This limit does not depend on the choice of the sequence, and it lies in the closure of $F(z')$. The map $\varphi$ is a field homomorphism, and $\nu(\varphi(x)) = \nu(x)$. Let $x \ne 0$, and choose $n$ with $\nu(x_n - x) \ge \nu(x) + \varepsilon$. Then $\nu(x_n) = \nu(x)$, and $\varphi(x) - x$ is the sum of $\varphi(x - x_n)$, $\varphi_0(x_n) - x_n$ and $x_n - x$. Each term has a value at least $\nu(x) + \varepsilon$. The same construction with $z$ and $z'$ exchanged gives a map $\psi$ from the closure of $F(z')$ to the closure of $F(z)$. Here we use $\operatorname{dist}(z', \tilde F) = \rho$. The maps $\psi \circ \varphi$ and $\varphi \circ \psi$ are the identity on $F(z)$ and on $F(z')$, so by continuity they are the identity on the closures. So $\varphi$ is onto. $\square$

**Lemma 7.13.28 (degrees under a perturbation; [Tem3, Lemma 6.3.3]).** Let $L$ be a closed subfield of $\Omega$, and let $A, B \subseteq L$ be closed subfields. Let $\varepsilon > 0$ be a real number, and let $\varphi \colon A \to B$ be a field isomorphism with $\nu(\varphi(a) - a) \ge \nu(a) + \varepsilon$ for each $a \in A$. If $[L : A]$ is finite, then $[L : B] = [L : A]$.

Status: a known result [Tem3, Lemma 6.3.3], with a proof here.

Lean: `Singularity.T3OrthogonalPerturb.finrank_le_of_near` and `Singularity.T3OrthogonalPerturb.finrank_eq_of_near` (tamnd/singularity-lean#1028), box K3 of tamnd/singularity-lean#673. `Singularity.T3OrthogonalPerturb.finrank_adjoinClosure_eq_of_lt_dist` joins it with Lemma 7.13.27.

*Proof.* Put $n = [L : A]$. By Lemma 7.13.26, part 1, with $\varepsilon/2$, the $A$-space $L$ has a basis $x_1, \dots, x_n$ with $\nu(\sum_ia_ix_i) \le \min_i\nu(a_ix_i) + \varepsilon/2$. Let $V$ be the $B$-span of $x_1, \dots, x_n$. It is closed by Lemma 7.13.26, part 2, and $V \subseteq L$. For $x = \sum_ia_ix_i \in L$ put $x' = \sum_i\varphi(a_i)x_i \in V$. Then
$$\nu(x - x') \ge \min_i\big(\nu(a_i) + \varepsilon + \nu(x_i)\big) \ge \nu(x) - \varepsilon/2 + \varepsilon = \nu(x) + \varepsilon/2.$$
Now let $x \in L$. Put $u_0 = x$ and $u_{j+1} = u_j - u_j'$. Then $u_j \in L$ and $\nu(u_j) \ge \nu(x) + j\varepsilon/2$. The sums $u_0' + \dots + u_{j-1}' = x - u_j$ lie in $V$, and they converge to $x$. Since $V$ is closed, $x \in V$. So $L = V$, and $[L : B] \le n$.

For each $a \in A$ we have $\nu(\varphi(a) - a) > \nu(a)$, so $\nu(\varphi(a)) = \nu(a)$. So the inverse map $\varphi^{-1} \colon B \to A$ satisfies $\nu(\varphi^{-1}(b) - b) \ge \nu(b) + \varepsilon$. The argument above with $A$ and $B$ exchanged gives $[L : A] \le [L : B]$. $\square$

### Theorem A

**Theorem 7.13.29 (Theorem A: a generator of a split field of type 4; [Tem3, Theorem 6.3.1(i)], type 4).** Let $k$ be a tame-closed base, and let $L \supseteq k$ be a closed subfield of $\Omega$ that is one-dimensional of type 4 over $k$ and $k$-split. Then there is $T \in L$ such that $L$ is the closure of $k(T)$. For each such $T$, $\operatorname{dist}(T, k) = \operatorname{dist}(T, \tilde k)$ is a real number, and $\nu(T - c) < \operatorname{dist}(T, k)$ for each $c \in \tilde k$.

Status: a known result, with a proof here. It is the type 4 case of [Tem3, Theorem 6.3.1(i)] under [Tem3, Assumption 6.2.1(ii)], in characteristic $p$. By [Tem3, Remark 6.2.2] the base there is a tame-closed base. Temkin's conclusion is an unramified generator $T$. Here $L$ is immediate over the closure of $k(T)$, so an unramified generator is a topological generator. The proof follows Temkin's proof of the type 4 case. It replaces discs by distances, the completed tensor product by the Gauss bound, and the zeros of functions on discs by factorizations of polynomials. We compared each step with [Tem3, Section 6] and found no error there. New in this text in this form. It had no check by a second person.

Lean: `Singularity.T3TypeFourGenerator.exists_generator_of_isSplitOver`, and in the form of the named statement `Singularity.T3TypeFourSplit.TypeFourGeneratorStatement p` (tamnd/singularity-lean#1043), `Singularity.T3TypeFourGenerator.typeFourGeneratorStatement_holds` (tamnd/singularity-lean#1063), with no named hypothesis. Steps 0 and 1 of the proof are in `Singularity.T3TypeFourTower` (tamnd/singularity-lean#1060): `exists_isSplitAt_of_mem_adjoinClosure` is Step 0, which gives the second claim, and `exists_eq_adjoinClosure_of_step` is Step 1. That module takes the claim (*) as the named statement `Singularity.T3TypeFourTower.GeneratorStepStatement p Ω`. `Singularity.T3TypeFourGenerator.generatorStepStatement_holds` (tamnd/singularity-lean#1063) proves it, by Steps 2 to 6. This is box K3, chain A, of tamnd/singularity-lean#673.

The idea. The field $L$ is a tower of steps of degree $p$ over the closure of $k(z)$. In a step $K \subseteq L$ with $K$ the closure of $k(t)$, Proposition 7.13.21 gives an equation $T^p - aT + b$, and the normal form makes $b$ a generator of $K$. If $a = 1$, a root of the Artin-Schreier equation generates $L$. If $a = 0$, then $-\alpha^p$ is close to $b$. Perturbation shows that the closure of $k(\alpha^p)$ has degree $p$ under $L$, and Lemma 7.13.20 shows that $\alpha$ is not in it. So $\alpha$ generates $L$.

*Proof.* Step 0: the last claim. Let $T \in L$ with $L$ the closure of $k(T)$. Then $T$ is a coordinate of $L$ over $k$ in the sense of Definition 7.4.35, part 2. By Lemma 7.4.36, $\operatorname{dist}(T, \tilde k)$ is a real number and $\nu(T - c) < \operatorname{dist}(T, \tilde k)$ for each $c \in \tilde k$. Since $L$ is $k$-split, $\operatorname{dist}(T, k) = \operatorname{dist}(T, \tilde k)$.

Step 1: the tower. Choose $z$ as in Definition 7.13.12, part 3, and let $K_0$ be the closure of $k(z)$. By (R2), $L$ is immediate over $k$, and $K_0$ is tame-closed. By Corollary 7.13.15 there are fields $K_0 = E_0 \subseteq E_1 \subseteq \dots \subseteq E_n = L$ with $[E_i : E_{i-1}] = p$. Each $E_i$ satisfies the hypotheses of the theorem: it is closed, it is immediate over $k$ because $\Gamma_k \subseteq \Gamma_{E_i} \subseteq \Gamma_L = \Gamma_k$ and the same holds for the residue fields, it is not contained in the closure of $\tilde k$ because it contains $z$ (R1), it is finite over $K_0$, and it is $k$-split because $E_i \subseteq L$. So by induction on $i$ it is enough to prove the following claim.

(*) Let $K \subseteq L$ be two fields that satisfy the hypotheses of the theorem, with $[L : K] = p$ and $K$ the closure of $k(t)$ for some $t \in K$. Then $L$ is the closure of $k(T)$ for some $T \in L$.

We prove (*) in Steps 2 to 6. By Step 0 for $K$ and $t$, the data $k$, $t$ and $K$ satisfy (N) with $\rho = \operatorname{dist}(t, k)$. By (R2), $K$ is tame-closed.

Step 2: the equation. Proposition 7.13.21 for $K \subseteq L$ gives $a$, $b$, $\sigma$ and $g(T) = T^p - aT + b$ with (C1), and $\alpha \in L$ with (C2).

Step 3: the normal form. Proposition 7.13.25 gives $c_0$, $d$ and $b^*$. The polynomial $g^*$ satisfies (C1), and $\nu(g^*(\alpha - c_0)) = \nu(g(\alpha) + d) > \sigma$, so $\alpha - c_0 \in L$ satisfies (C2) for $g^*$. We replace $b$ by $b^*$ and $\alpha$ by $\alpha - c_0$. Now $b \in k$, or $K$ is the closure of $k(b)$.

Step 4: $b \notin k$. Assume that $b \in k$. If $a = 0$, then $e = (-b)^{1/p}$ lies in $k$, because $k$ is perfect, and $g(e) = 0$. This contradicts (C1). If $a = 1$, then $\sigma = 0$ and $g \in k[T]$. Its roots lie in $\tilde k$, and as in the proof of Lemma 7.13.22 some root $\beta$ has $\nu(\alpha - \beta) > 0$. So $\operatorname{dist}(\alpha, \tilde k) > 0$. Since $L$ is $k$-split, $\operatorname{dist}(\alpha, k) > 0$, and there is $c \in k$ with $\nu(\alpha - c) > 0$. Then $g(c) = g(\alpha) + (c - \alpha)^p - (c - \alpha)$ has a value greater than $0 = \sigma$. This contradicts (C1). So $b \notin k$, and $K$ is the closure of $k(b)$.

Step 5: the case $a = 1$. By (C1), $g$ has no root in $K$. Lemma 7.13.22 gives a root $\beta \in L$ of $g$ with $\beta \notin K$. Then $b = \beta - \beta^p \in k(\beta)$, so $K$ lies in the closure of $k(\beta)$. Since $[L : K] = p$ is prime and $\beta \notin K$, $L = K(\beta)$. So $L$ lies in the closure of $k(\beta)$, and $L$ is this closure, because $L$ is closed and $\beta \in L$. We take $T = \beta$.

Step 6: the case $a = 0$. Put $b' = -\alpha^p \in L$. Then $\nu(b - b') = \nu(\alpha^p + b) = \nu(g(\alpha)) > \sigma$. Next, $\operatorname{dist}(b, k) \le \sigma$. Indeed, let $c \in k$. Since $k$ is perfect, $c = -e^p$ with $e = (-c)^{1/p} \in k$, and $\nu(b - c) = \nu(e^p + b) = \nu(g(e)) < \sigma$ by (C1). Since $K$ is $k$-split, $\rho_b = \operatorname{dist}(b, \tilde k) = \operatorname{dist}(b, k) \le \sigma$, and $\rho_b$ is a real number by Step 0 for $K$ and $b$. Choose a real number $\varepsilon > 0$ with $\nu(b' - b) \ge \rho_b + \varepsilon$. Let $K'$ be the closure of $k(b')$. It lies in $L$, because $L$ is closed. Lemma 7.13.27, with $F = k$, $z = b$ and $z' = b'$, gives an isomorphism $\varphi \colon K \to K'$ with $\nu(\varphi(x) - x) \ge \nu(x) + \varepsilon$, and $\operatorname{dist}(b', \tilde k) = \rho_b$. By Lemma 7.13.28, $[L : K'] = [L : K] = p$. In characteristic $p$ we have $(-\alpha)^p = -\alpha^p = b'$. By Lemma 7.13.20 for $k$ and $b'$, each $x \in K'$ has $\nu(x^p - b') \le \rho_b < \infty$. So $-\alpha \notin K'$, and $\alpha \notin K'$. Since $[L : K'] = p$ is prime, $L = K'(\alpha)$. Since $b' = -\alpha^p \in k(\alpha)$, the closure of $k(\alpha)$ contains $K'$ and $\alpha$, so it contains $L$. So $L$ is the closure of $k(\alpha)$, and we take $T = \alpha$. $\square$

The proof gives a little more. In each step of degree $p$, the new generator is a root of $T^p - T + b$ or a $p$-th root of $-b'$, where $b$ is a generator of the smaller field and $b'$ is close to such a generator.

### The descent from the tame closure

Theorem A needs a tame-closed base. A base $k$ with an algebraically closed residue field is tame-closed if and only if its value group is divisible. In general the value group is not divisible: $\Gamma_k$ is divisible by $p$, because $k$ is perfect, but it need not be divisible by the integers prime to $p$. So we first pass to a larger base where these roots exist, and then we come back to $k$. The way up is a union of finite extensions of degree prime to $p$, and its closure is a tame-closed base. The way down has two steps. An averaging projection brings a generator down to one finite extension $M$ of $k$, and the tame descent of Theorem 7.4.41 brings it from $M$ to $k$.

In this subsection we fix the following data.

- (D) $k$ is a base, and its residue field is algebraically closed. $K \supseteq k$ is a closed subfield of $\Omega$ that is one-dimensional of type 4 over $k$ (Definition 7.13.12, part 3), and $k$ is algebraically closed in $K$.

**Definition 7.13.30 (Kummer fields and the tame closure).** Let $k$ be a base with an algebraically closed residue field.

1. A *Kummer field over $k$* is a subfield $M = k(\alpha_1, \dots, \alpha_r)$ of $\Omega$, with $r \ge 0$, such that $\alpha_i^N \in k^\times$ for each $i$ and for one integer $N \ge 1$ prime to $p$. Let $\mathcal{M}$ be the set of the Kummer fields over $k$.
2. The *tame closure* of $k$ is the union $k_t$ of all $M \in \mathcal{M}$. Let $k_m$ be the closure of $k_t$.
3. For a closed subfield $K \supseteq k$ of $\Omega$ and $M \in \mathcal{M}$, put $K_M = KM$, the smallest subfield of $\Omega$ that contains $K$ and $M$. Let $K_m$ be the closure of the smallest subfield $Kk_t$ of $\Omega$ that contains $K$ and $k_t$.

Status: definitions. In [Tem13] the field $k_t$ is the maximal tamely ramified extension $k^{tr}$ of $k$, and $k_m$ and $K_m$ have the same names. When the residue field of $k$ is algebraically closed, the two definitions of $k_t$ agree, but we do not need this fact.

This statement is not in Lean.

**Lemma 7.13.31 (Kummer fields).** Let $k$ be a base with an algebraically closed residue field.

1. For each integer $N \ge 1$ prime to $p$, the field $k$ contains $N$ distinct roots of $X^N - 1$.
2. Each $M \in \mathcal{M}$ is a finite Galois extension of $k$, and $\operatorname{Gal}(M | k)$ is abelian of order prime to $p$. The field $M$ is a base, and its residue field is the residue field of $k$.
3. If $M, M' \in \mathcal{M}$, then $MM' \in \mathcal{M}$. So $k_t$ is a subfield of $\tilde k$.
4. Let $M \subseteq M'$ be fields in $\mathcal{M}$. Then $M' | M$ is Galois, its group is abelian, and $[M' : M]$ is prime to $p$.

Status: standard, with a proof here.

Lean: in `Singularity.T3TameClosureDescent` (tamnd/singularity-lean#1036), box K3 of tamnd/singularity-lean#673. Part 1 is `Singularity.T3TameBaseChange.roots_mem_of_isClosed`. Part 3 is `Singularity.T3TameClosureDescent.IsKummerField.sup`. The degree claims of parts 2 and 4 are `natDegree_minpoly_dvd`, `relfinrank_closure_dvd` and `finiteDimensional_of_isKummerField`. The claims that the groups are abelian are not in Lean as separate statements.

*Proof.* (1) The argument is the one in the proof of Lemma 7.4.39, part 4. The polynomial $X^N - 1$ has $N$ distinct simple roots in the algebraically closed residue field, because $p \nmid N$. The field $k$ is henselian by (F2), so they lift to $N$ distinct roots in $k$.

(2) Let $M = k(\alpha_1, \dots, \alpha_r)$ with $a_i = \alpha_i^N \in k^\times$. Let $\mu_N \subseteq k$ be the group of the roots of $X^N - 1$, from part 1. The roots of $X^N - a_i$ in $\Omega$ are the elements $\zeta\alpha_i$ with $\zeta \in \mu_N$, and they are $N$ distinct elements of $M$. So each polynomial $X^N - a_i$ is separable, and $M$ is the splitting field over $k$ of these $r$ polynomials. So $M | k$ is finite and Galois [Lan02, Chapter VI, Section 1]. Let $G = \operatorname{Gal}(M | k)$ and $\sigma \in G$. Then $\sigma(\alpha_i)$ is a root of $X^N - a_i$, so $\sigma(\alpha_i) = \chi_i(\sigma)\alpha_i$ with $\chi_i(\sigma) \in \mu_N$. Each $\sigma \in G$ fixes $\mu_N \subseteq k$, so for $\sigma, \tau \in G$ we get $\sigma\tau(\alpha_i) = \sigma(\chi_i(\tau)\alpha_i) = \chi_i(\tau)\chi_i(\sigma)\alpha_i$. So $\sigma \mapsto (\chi_1(\sigma), \dots, \chi_r(\sigma))$ is a group homomorphism from $G$ to $\mu_N^r$. It is injective, because $\sigma$ is fixed by its values on the generators $\alpha_i$. So $G$ is abelian, and its order divides $N^r$, which is prime to $p$. The field $M$ is finite over $k$, so it is a base (see the paragraph on bases). By (F4) the residue field of $M$ is finite over the residue field of $k$, which is algebraically closed. So the two residue fields are equal.

(3) Let $M = k(\alpha_1, \dots, \alpha_r)$ with the exponent $N$, and $M' = k(\beta_1, \dots, \beta_s)$ with the exponent $N'$. Then $\alpha_i^{NN'} = (\alpha_i^N)^{N'} \in k^\times$ and $\beta_j^{NN'} \in k^\times$, and $NN'$ is prime to $p$. So $MM' = k(\alpha_1, \dots, \alpha_r, \beta_1, \dots, \beta_s) \in \mathcal{M}$. Any two fields of $\mathcal{M}$ thus lie in a third one. So the union $k_t$ is a field. It lies in $\tilde k$ by part 2.

(4) The extension $M' | k$ is Galois with an abelian group, by part 2. So $M' | M$ is Galois, and $\operatorname{Gal}(M' | M)$ is a subgroup of $\operatorname{Gal}(M' | k)$. So it is abelian, and its order $[M' : M]$ divides $[M' : k]$, which is prime to $p$. $\square$

**Lemma 7.13.32 (the closure of the tame closure).** Let $k$ be a base with an algebraically closed residue field, and let $C$ be the closure of $\tilde k$.

1. $k_m$ is a tame-closed base. Its value group is $\mathbb{Q}\Gamma_k$, and its residue field is the residue field of $k$.
2. $k \subseteq k_m \subseteq C$, the closure of $\tilde k_m$ is $C$, and $\operatorname{dist}(x, \tilde k_m) = \operatorname{dist}(x, \tilde k)$ for each $x \in \Omega$.

Status: standard, with a proof here.

Lean: part 1 is `Singularity.T3TameClosureType.isTameClosed_closure` (tamnd/singularity-lean#1048), with the perfectness `Singularity.T3TameClosureDescent.exists_pow_eq_closure` (tamnd/singularity-lean#1036) and the value group `Singularity.T3TameClosureType.exists_mem_tameClosure_valuation_eq`. In the form of the named statement `Singularity.T3TypeFourSplit.TameClosedStatement p` it is `Singularity.T3TameClosureType.tameClosedStatement_holds`. Part 2 is `Singularity.T3TameClosureDescent.isLimit_of_isAlgebraic_closure` (tamnd/singularity-lean#1036).

*Proof.* (1) The field $k_m$ is closed, and $\nu$ is not trivial on $k \subseteq k_m$. Each $M \in \mathcal{M}$ is perfect, so the union $k_t$ is perfect. The closure of a perfect subfield is perfect, by the argument in the proof of Corollary 7.13.11, part 1. So $k_m$ is a base. Next we compute the value group of $k_t$. Each $M \in \mathcal{M}$ is finite over $k$, so $\Gamma_M/\Gamma_k$ is finite by (F4), and $\Gamma_M \subseteq \mathbb{Q}\Gamma_k$. Conversely, let $\gamma \in \Gamma_k$ and let $m = p^eN \ge 1$ with $p \nmid N$. Take $a \in k$ with $\nu(a) = \gamma$. The element $b = a^{1/p^e}$ lies in $k$, because $k$ is perfect, and $\nu(b) = \gamma/p^e$. A root $\beta$ of $X^N - b$ generates the field $k(\beta) \in \mathcal{M}$, and $\nu(\beta) = \gamma/m$. So $\Gamma_{k_t} = \mathbb{Q}\Gamma_k$. The residue field of $k_t$ is the union of the residue fields of the fields $M \in \mathcal{M}$, and by Lemma 7.13.31, part 2, each of them is the residue field of $k$. The field $k_t$ is dense in $k_m$, so by (F4) the field $k_m$ has the value group $\mathbb{Q}\Gamma_k$, which is divisible, and the residue field of $k$, which is algebraically closed. So $k_m$ is tame-closed.

(2) The field $C$ is closed, and it is algebraically closed by (F6). It contains $k_t \subseteq \tilde k$, so it contains $k_m$ and each element of $\Omega$ that is algebraic over $k_m$. So $\tilde k \subseteq \tilde k_m \subseteq C$. Since $\tilde k$ is dense in $C$, the closure of $\tilde k_m$ is $C$. For $x \in \Omega$ we get $\operatorname{dist}(x, \tilde k) \le \operatorname{dist}(x, \tilde k_m) \le \operatorname{dist}(x, C)$. Let $c \in C$ and let $B$ be a real number. There is $a \in \tilde k$ with $\nu(c - a) > B$, and then $\operatorname{dist}(x, \tilde k) \ge \nu(x - a) \ge \min(\nu(x - c), B)$. Since $B$ is arbitrary, $\operatorname{dist}(x, \tilde k) \ge \nu(x - c)$. So $\operatorname{dist}(x, \tilde k) \ge \operatorname{dist}(x, C)$, and the three distances are equal. $\square$

The next lemma is Temkin's first reduction. Step 1 of the proof of [Tem13, Theorem 3.2.3] says that $K_m$ is split over $k_m$ by Corollary 3.1.11 there. That corollary needs that $k_m$ is algebraically closed in $K_m$, and we did not find a proof of this in [Tem13]. Part 3 below proves the split property directly, from the split property of the finite steps $K_M$.

**Lemma 7.13.33 (the base change to the tame closure).** Assume (D), and let $z$ be as in Definition 7.13.12, part 3, for $K$ over $k$.

1. Let $M \in \mathcal{M}$. Then $K_M$ is closed and Galois over $K$, and restriction to $M$ is an isomorphism $\operatorname{Gal}(K_M | K) \to \operatorname{Gal}(M | k)$. The field $M$ is algebraically closed in $K_M$, the field $K_M$ is of type 4 over $M$, and $K_M$ is $M$-split.
2. $Kk_t$ is the union of the fields $K_M$ with $M \in \mathcal{M}$, and it is dense in $K_m$.
3. $K_m$ is immediate over $k_m$. The field $K_m$ is finite over the closure of $k_m(z)$, and $K_m$ is one-dimensional of type 4 over $k_m$.
4. $K_m$ is $k_m$-split.

Status: a claim with a written proof. Part 4 fills the step of [Tem13] described above. New in this text in this form. It had no check by a second person.

Lean: part 1 is the named statement `Singularity.T3TypeFourSplit.KummerRegularStatement p`, which `Singularity.T3TameKummer.kummerRegularStatement_holds` (tamnd/singularity-lean#1050) proves, with `Singularity.T3TameClosureDescent.isClosed_sup` (tamnd/singularity-lean#1036). Part 2 is `Singularity.T3TameClosureDescent.exists_mem_sup` (tamnd/singularity-lean#1036). Part 3 is `Singularity.T3TameClosureType.isOneDimTypeFour_closure` (tamnd/singularity-lean#1048), and in the form of the named statement `TameTypeFourStatement p` it is `Singularity.T3TameClosureType.tameTypeFourStatement_holds`. Part 4 is `Singularity.T3TameClosureDescent.isSplitOver_closure` (tamnd/singularity-lean#1036).

*Proof.* (1) We apply Lemma 7.4.39 with $\kappa = k$, $\mathbb{M} = K$ and $l = M$. Its hypotheses hold: $k$ is closed and perfect, $\nu$ is not trivial on $k$, and its residue field is algebraically closed. The field $K$ is closed, of type 4 over $k$ in the sense of Definition 7.4.35, part 1, by Definition 7.13.12, part 3, and $k$ is algebraically closed in $K$. By Lemma 7.13.31, part 2, $M | k$ is finite and Galois of degree prime to $p$. Part 1 of Lemma 7.4.39 gives the first two claims, and part 2 gives that $M$ is algebraically closed in $K_M$ and that $K_M$ is of type 4 over $M$. The field $M$ is a base, so $K_M$ is $M$-split by Corollary 7.13.9.

(2) Each $K_M$ lies in $Kk_t$. By Lemma 7.13.31, part 3, two fields $K_M$ and $K_{M'}$ lie in $K_{MM'}$. So the union of the fields $K_M$ is a field. It contains $K$ and $k_t$, so it is $Kk_t$. By definition, $Kk_t$ is dense in $K_m$.

(3) Let $M \in \mathcal{M}$. The field $K_M$ is finite over $K$, so by (F4) $\Gamma_{K_M}/\Gamma_K$ is finite, and the residue field of $K_M$ is finite over that of $K$. The group $\Gamma_K/\Gamma_k$ is a torsion group, and the residue field of $K$ is algebraic over that of $k$, because $K$ is of type 4 over $k$. So $\Gamma_{K_M} \subseteq \mathbb{Q}\Gamma_k$, and the residue field of $K_M$ is algebraic over the algebraically closed residue field of $k$, so it is equal to it. By part 2 and (F4) for the dense subfield $Kk_t$ of $K_m$, the value group of $K_m$ lies in $\mathbb{Q}\Gamma_k$, and the residue field of $K_m$ is the residue field of $k$. By Lemma 7.13.32, part 1, these are the value group and the residue field of $k_m \subseteq K_m$. So $K_m$ is immediate over $k_m$.

Now let $K_0$ be the closure of $k(z)$, and write $K = K_0(\theta_1, \dots, \theta_s)$, which is possible because $K$ is finite over $K_0$. Let $E_0$ be the closure of $k_m(z)$, and put $E = E_0(\theta_1, \dots, \theta_s)$. The field $E$ is finite over the closed field $E_0$, so it is closed by (F1). It contains $K_0 \subseteq E_0$ and the elements $\theta_i$, so it contains $K$. It contains $k_t \subseteq E_0$. So it contains $Kk_t$ and its closure $K_m$. Conversely, $K_m$ is closed and contains $k_m$, $z$ and the elements $\theta_i$, so $E \subseteq K_m$. So $K_m = E$, and $K_m$ is finite over the closure of $k_m(z)$.

By (R1), $z$ does not lie in $C$, the closure of $\tilde k$. By Lemma 7.13.32, part 2, $C$ is the closure of $\tilde k_m$. So $K_m$ is not contained in the closure of $\tilde k_m$. With the immediate property, $K_m$ is of type 4 over $k_m$ in the sense of Definition 7.4.35, part 1. With the finite degree over the closure of $k_m(z)$, it is one-dimensional of type 4 over $k_m$.

(4) Let $x \in K_m$. By Lemma 7.13.32, part 2, we must show that $\operatorname{dist}(x, k_m) \ge \operatorname{dist}(x, \tilde k)$. By part 2 there are $x_n \in Kk_t$ with $x_n \to x$, and each $x_n$ lies in some $K_{M_n}$ with $M_n \in \mathcal{M}$. By part 1, $K_{M_n}$ is $M_n$-split, and $\tilde M_n = \tilde k$. So
$$\operatorname{dist}(x_n, k_m) \ge \operatorname{dist}(x_n, M_n) \ge \operatorname{dist}(x_n, \tilde k) \ge \min(\nu(x_n - x), \operatorname{dist}(x, \tilde k)),$$
where the last step is (1). By (1) again,
$$\operatorname{dist}(x, k_m) \ge \min(\nu(x - x_n), \operatorname{dist}(x_n, k_m)) \ge \min(\nu(x - x_n), \operatorname{dist}(x, \tilde k)).$$
We let $n$ tend to infinity. Then $\nu(x - x_n)$ tends to $\infty$, and $\operatorname{dist}(x, k_m) \ge \operatorname{dist}(x, \tilde k)$. $\square$

With Corollary 7.13.9, part 4 shows that $k_m$ is algebraically closed in $K_m$ (Exercise 12). This is the statement that [Tem13] uses.

The next lemma is the tool for the way down. An average over a Galois group of order prime to $p$ is a projection that does not decrease values. It moves an element of a larger field into a smaller field and keeps the elements of the smaller field.

**Lemma 7.13.34 (the averaging projection).** Assume (D). Let $M \subseteq M'$ be fields in $\mathcal{M}$, put $n = [M' : M]$, and let $H = \operatorname{Gal}(K_{M'} | K_M)$.

1. Restriction to $M'$ is an isomorphism $H \to \operatorname{Gal}(M' | M)$. So $|H| = n$, and $n$ is prime to $p$. Each $\sigma \in H$ keeps $\nu$, and the fixed field of $H$ is $K_M$.
2. For $x \in K_{M'}$ put
$$\pi(x) = \frac1n\sum_{\sigma \in H}\sigma(x).$$
Then $\pi(x) \in K_M$ and $\nu(\pi(x)) \ge \nu(x)$. The map $\pi \colon K_{M'} \to K_M$ is $K_M$-linear, and $\pi(\theta) = \theta$ for each $\theta \in K_M$.
3. Let $N$ be a field with $M \subseteq N \subseteq K_M$, and let $NM'$ be the smallest subfield of $\Omega$ that contains $N$ and $M'$. Then $\pi(y) \in N$ for each $y \in NM'$.

Status: a claim with a written proof. In [Tem13] this step is the descent from $k_m$ to a finite extension $l$ in Step 1 of the proof of Theorem 3.2.3, which uses that an affinoid domain is defined over a finite extension of the base. The averaging projection replaces this. New in this text in this form. It had no check by a second person.

Lean: the degree claim of part 1 is `Singularity.T3TameClosureDescent.finiteDimensional_of_isKummerField`, and parts 2 and 3 are `proj_eq_self`, `valuation_proj_le`, `proj_mem_of_isAlgebraic` and `proj_mem_closure_insert` in `Singularity.T3TameClosureDescent` (tamnd/singularity-lean#1036), box K3 of tamnd/singularity-lean#673.

*Proof.* (1) We apply Lemma 7.4.39 with $\kappa = M$, $\mathbb{M} = K_M$ and $l = M'$. Its hypotheses hold: $M$ is a base with an algebraically closed residue field by Lemma 7.13.31, part 2. The field $K_M$ is closed, of type 4 over $M$, and $M$ is algebraically closed in $K_M$, by Lemma 7.13.33, part 1. The extension $M' | M$ is finite and Galois of degree $n$ prime to $p$, by Lemma 7.13.31, part 4. Here $\mathbb{M}_l = K_MM' = KM' = K_{M'}$. Lemma 7.4.39, parts 1 and 3, gives the claims.

(2) For $\tau \in H$ we have $\tau(\pi(x)) = \frac1n\sum_{\sigma \in H}\tau\sigma(x) = \pi(x)$, because $\sigma \mapsto \tau\sigma$ is a bijection of $H$. So $\pi(x)$ lies in the fixed field $K_M$ of $H$. The integer $n$ is prime to $p$, so it is a nonzero element of $\mathbb{F}_p$, and $\nu(n) = 0$. Each $\sigma \in H$ keeps $\nu$. So $\nu(\pi(x)) \ge \min_\sigma\nu(\sigma(x)) = \nu(x)$. Each $\sigma \in H$ is additive and fixes $K_M$, so $\sigma(\theta x) = \theta\sigma(x)$ for $\theta \in K_M$, and $\pi$ is $K_M$-linear. For $\theta \in K_M$ each term of the sum is $\theta$, so $\pi(\theta) = \theta$.

(3) The field $M'$ is algebraic over $M \subseteq N$, so $NM'$ is spanned over $N$ by $M'$, and a basis of $M'$ over $M$ spans $NM'$ over $N$. So $[NM' : N] \le n$. Write $M' = k(\beta_1, \dots, \beta_s)$ with $b_j = \beta_j^{N'} \in k^\times$ and $p \nmid N'$. Then $NM' = N(\beta_1, \dots, \beta_s)$, and as in the proof of Lemma 7.13.31, part 2, it is the splitting field over $N$ of the separable polynomials $X^{N'} - b_j$. So $NM' | N$ is Galois. Let $\sigma \in H$. It fixes $N \subseteq K_M$, and it maps $M'$ onto $M'$, because $M' | M$ is normal and $\sigma$ fixes $M$. So $\sigma(NM') = NM'$, and the restriction of $\sigma$ lies in $\operatorname{Gal}(NM' | N)$. This gives a group homomorphism $r \colon H \to \operatorname{Gal}(NM' | N)$. If $r(\sigma)$ is the identity, then $\sigma$ fixes $M'$, and $\sigma = 1$ by part 1. So $r$ is injective. Since $|\operatorname{Gal}(NM' | N)| = [NM' : N] \le n = |H|$, the map $r$ is a bijection. Let $y \in NM'$. Then
$$\pi(y) = \frac1n\sum_{\rho \in \operatorname{Gal}(NM' | N)}\rho(y),$$
and as in part 2 this element is fixed by $\operatorname{Gal}(NM' | N)$. By the Galois correspondence it lies in $N$. $\square$

**Theorem 7.13.35 (Theorem B: the descent from the tame closure).** Assume (D). Then there is $T \in K$ such that $K$ is the closure of $k(T)$.

Status: a claim with a written proof, with no quoted input. It is Step 1 of the proof of [Tem13, Theorem 3.2.3], in field form, for a base with an algebraically closed residue field. Temkin's proof descends from $k_m$ to a finite extension $l$ with a field of definition of an affinoid domain, and from $l$ to $k$ with a theorem of Ducros on tame forms of discs [Duc13, Corollaire 3.6]. Here the first descent is the averaging projection (Lemma 7.13.34), and the second descent is Theorem 7.4.41. New in this text in this form. It had no check by a second person.

Lean: Steps 1 to 3 are `Singularity.T3TameClosureDescent.exists_kummer_generator` (tamnd/singularity-lean#1036), with Theorem 7.13.29 as a hypothesis. `Singularity.T3TameClosureDescent.exists_generator` adds Step 4, with the Kummer case of Theorem 7.4.41 as the hypotheses `hreg` and `hdesc`. `Singularity.T3TameClosureDescent.exists_generator'` (tamnd/singularity-lean#1050) proves these two hypotheses, through `Singularity.T3TameKummer.kummerRegularStatement_holds` and `Singularity.T3TameKummer.tameKummerDescentStatement_holds`. It keeps Theorem 7.13.29 as the hypothesis `hA`, and `Singularity.T3TypeFourGenerator.typeFourGeneratorStatement_holds` (tamnd/singularity-lean#1063) proves it.

The idea. Over $k_m$, Theorem A gives a generator $T'$ of $K_m$. An element $Y$ of some $K_M$ close to $T'$ is again a generator of $K_m$ (Lemma 7.4.16). The averaging projection shows that $Y$ already generates $K_M$ over $M$. Then the tame descent finds a generator of $K$ over $k$.

*Proof.* Step 1: a generator over $k_m$. By Lemma 7.13.32, part 1, $k_m$ is a tame-closed base. By Lemma 7.13.33, parts 3 and 4, $K_m$ is one-dimensional of type 4 over $k_m$ and $k_m$-split. Theorem 7.13.29 gives $T' \in K_m$ such that $K_m$ is the closure of $k_m(T')$, and $\rho = \operatorname{dist}(T', \tilde k_m)$ is a real number.

Step 2: a generator in a finite step. The field $Kk_t$ is dense in $K_m$, by Lemma 7.13.33, part 2. So there is $Y \in Kk_t$ with $\nu(Y - T') > \rho$, and there is $M \in \mathcal{M}$ with $Y \in K_M$. By Lemma 7.4.16, with $l = k_m$, $T = T'$ and $L = K_m$, the field $K_m$ is the closure of $k_m(Y)$.

Step 3: $K_M$ is the closure of $M(Y)$. Let $N$ be the closure of $M(Y)$. The field $K_M$ is closed by Lemma 7.13.33, part 1, and it contains $M$ and $Y$, so $N \subseteq K_M$. Conversely, let $\theta \in K_M$ and let $B$ be a real number. The closure of $k_t(Y)$ is closed and contains $k_t$, so it contains $k_m$ and $Y$, and so it contains $K_m$. So $k_t(Y)$ is dense in $K_m$, and there is $y \in k_t(Y)$ with $\nu(\theta - y) > B$. The finitely many coefficients of $y$ as a rational function of $Y$ lie in one field $M'' \in \mathcal{M}$, by Lemma 7.13.31, part 3. Put $M' = MM'' \in \mathcal{M}$. Then $M \subseteq M'$, and $y \in M'(Y) \subseteq NM' \subseteq K_{M'}$. Let $\pi$ be the averaging projection of Lemma 7.13.34 for $M \subseteq M'$. By part 3 of that lemma, $\pi(y) \in N$. By part 2, $\pi(\theta) = \theta$, and
$$\nu(\theta - \pi(y)) = \nu(\pi(\theta - y)) \ge \nu(\theta - y) > B.$$
So $\theta$ lies in the closure of $N$, which is $N$. Hence $K_M = N$.

Step 4: the tame descent. We apply Theorem 7.4.41, part 1, with $\kappa = k$, $\mathbb{M} = K$ and $l = M$. The hypotheses are those of Lemma 7.4.39, and we checked them in the proof of Lemma 7.13.33, part 1. Here $\mathbb{M}_l = K_M$ is the closure of $l(Y)$ by Step 3. So there is $T \in K$ such that $K$ is the closure of $k(T)$.

The proof of Theorem 7.4.41 used two quoted inputs, and both are now proved. Theorem 7.4.37 is Proposition 7.13.5. The fact that $G = \operatorname{Gal}(M | k)$ is abelian (Lemma 7.4.39, part 4) holds here by Lemma 7.13.31, part 2, because $M$ is a Kummer field. So no quoted input is left. $\square$

### The assembly

Now we drop the hypothesis that $k$ is algebraically closed in $K$. Temkin replaces $k$ by the closure $L$ of the algebraic part of $K$, applies Step 1 over $L$, and then comes back to a finite extension of $k$ inside $L$. For the last step Temkin uses the finiteness theorem [Tem3, Corollary 6.3.4]. Here a perturbation of the element $z$ of Definition 7.13.12 and a minimal degree replace it.

**Theorem 7.13.36 (Theorem C: Temkin's theorem; [Tem13, Theorem 3.2.3], field form).** Let $k$ be a base with an algebraically closed residue field, and let $K \supseteq k$ be a closed subfield of $\Omega$ that is one-dimensional of type 4 over $k$. Then there are a field $l$ with $k \subseteq l \subseteq K$ and $[l : k]$ finite, and an element $T \in K$, such that $K$ is the closure of $l(T)$. If $k$ is algebraically closed in $K$, we can take $l = k$.

Status: a claim with a written proof, with no quoted input. It is the field form of [Tem13, Theorem 3.2.3] for a base with an algebraically closed residue field. A base is a deeply ramified field (see the subsection on the setting), and with this translation $K = l(T)$ in [Tem13] means that $K$ is the closure of $l(T)$. Temkin's theorem holds for each deeply ramified $k$, and this text does not prove the case of a residue field that is not algebraically closed. The proof follows Temkin's proof, with the changes of Lemmas 7.13.33 and 7.13.34 and of Step 3 below. New in this text in this form. It had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3QuotedInputs.TemkinTypeFourSplit` (tamnd/singularity-lean#996) states it, with a finite set $B$ of elements of $K$ that are algebraic over $k$ in place of $l = k(B)$. Box K4 of tamnd/singularity-lean#673 (tamnd/singularity-lean#1043) proves it from five named statements by `Singularity.T3TypeFourSplit.temkinTypeFourSplit_of_parts`. `Singularity.T3TameKummer.temkinTypeFourSplit_of_generator` (tamnd/singularity-lean#1050) proves it from Theorem 7.13.29 alone. `Singularity.T3Main.temkinTypeFourSplit_holds` (tamnd/singularity-lean#1065) proves it with no named hypothesis. Both sentences of the theorem, including $l = k$ when $k$ is algebraically closed in $K$, are the statement `Singularity.T3TypeFourSplit.TypeFourSplitStatement` (tamnd/singularity-lean#2958), and `Singularity.T3Main.typeFourSplitStatement_holds` proves it for each $p$ with no named hypothesis. Section 7.14 gives the table of the five statements.

The idea. The closure $L$ of $K \cap \tilde k$ is a new base, algebraically closed in $K$. Theorem B over $L$ gives a generator $T$. Then $K$ is the closure of $L(T)$, and a finite part $l$ of $K \cap \tilde k$ is enough, because the degrees $[K : \text{closure of } l(T)]$ are finite and must become stable.

*Proof.* Step 1: the case where $k$ is algebraically closed in $K$. Then (D) holds, and Theorem 7.13.35 gives $T$ with $l = k$.

Step 2: the closed field of constants. Let $A = K \cap \tilde k$, and let $L$ be its closure. By Corollary 7.13.11, $L$ is a base, $k \subseteq L \subseteq K$, and $L$ is algebraically closed in $K$. We check (D) for $L$ and $K$. The residue field of $L$ contains the residue field of $k$, and it lies in the residue field of $K$, which is algebraic over the algebraically closed residue field of $k$. So the three residue fields are equal, and the residue field of $L$ is algebraically closed. The group $\Gamma_K/\Gamma_L$ is a quotient of the torsion group $\Gamma_K/\Gamma_k$. Let $C$ be the closure of $\tilde k$. The field $C$ is closed and algebraically closed by (F6), and $L \subseteq C$, so $\tilde k \subseteq \tilde L \subseteq C$, and the closure of $\tilde L$ is $C$. The field $K$ does not lie in $C$, because $K$ is of type 4 over $k$. So $K$ is of type 4 over $L$ in the sense of Definition 7.4.35, part 1. Let $z$ be as in Definition 7.13.12, part 3, for $K$ over $k$. The closure of $L(z)$ contains the closure of $k(z)$ and lies in $K$, so $K$ is finite over it. So $K$ is one-dimensional of type 4 over $L$. By Step 1 for $L$ and $K$, there is $T \in K$ such that $K$ is the closure of $L(T)$.

Step 3: the stabilisation. For a field $l$ with $k \subseteq l \subseteq A$ and $[l : k]$ finite, let $N_l$ be the closure of $l(T)$. It lies in $K$. The closure of $A(T)$ contains $A$, so it contains $L$ and $L(T)$, and so it is $K$. So $A(T)$ is dense in $K$. By (R1), $\rho_z = \operatorname{dist}(z, \tilde k)$ is a real number. So there is $z' \in A(T)$ with $\nu(z' - z) \ge \rho_z + 1$. The finitely many coefficients of $z'$ as a rational function of $T$ generate a field $l_0$ with $k \subseteq l_0 \subseteq A$ and $[l_0 : k]$ finite, and $z' \in N_{l_0}$. Lemma 7.13.27, with $F = k$ and $\varepsilon = 1$, gives a field isomorphism $\varphi$ from the closure of $k(z)$ onto the closure of $k(z')$ with $\nu(\varphi(x) - x) \ge \nu(x) + 1$. Both closures lie in $K$. By Lemma 7.13.28 for these fields in $K$,
$$[K : \text{closure of } k(z')] = [K : \text{closure of } k(z)],$$
and this degree is finite. The closure of $k(z')$ lies in $N_{l_0}$. So $[K : N_{l_0}]$ is finite, and so is $[K : N_l]$ for each $l \supseteq l_0$.

Among the fields $l$ with $l_0 \subseteq l \subseteq A$ and $[l : k]$ finite, choose $l_1$ with $[K : N_{l_1}]$ as small as possible. Let $a \in A$, and put $l_2 = l_1(a)$. It is finite over $k$, because $a$ is algebraic over $k$, and $N_{l_1} \subseteq N_{l_2}$. So $[K : N_{l_1}] = [K : N_{l_2}][N_{l_2} : N_{l_1}]$, and the choice of $l_1$ gives $[N_{l_2} : N_{l_1}] = 1$. So $a \in N_{l_2} = N_{l_1}$. Hence $A \subseteq N_{l_1}$. The field $N_{l_1}$ is closed and contains $T$, so it contains $L$ and $L(T)$, and so it contains $K$. So $K = N_{l_1}$, and we take $l = l_1$. $\square$

The proof gives a little more. The element $T$ is any generator of $K$ over the closure of $K \cap \tilde k$, and the field $l$ can be any finite extension of $k$ in $K \cap \tilde k$ that contains $l_1$, because $N_l$ lies between $N_{l_1}$ and $K$.

With Theorem C, the core of [Tem13, Theorem 3.2.6] has a proof in this handbook for a base with an algebraically closed residue field. Theorem 7.4.13 quotes [Tem13, Theorem 3.2.6] in the language of analytic curves. Theorem 7.4.47 passes from Theorem C to the form that Proposition 7.4.15 uses. In the Setting of Definition 7.1.1 the residue field is the algebraically closed field $k$, so the hypothesis of Theorem C on the residue field holds for the bases that come from the Setting.

### Exercises

1. Let $k$ be a base and let $\alpha \in \tilde k \setminus k$ with $[k(\alpha) : k]$ prime to $p$. Show that $\operatorname{dist}(\alpha, k)$ is attained. Show that in Example 7.13.6, part 1, it is not attained. Hint: Lemma 7.13.2.
2. Let $k$ be a closed subfield of $\Omega$, let $\alpha \in \tilde k$, and let $\alpha'$ be a conjugate of $\alpha$ over $k$. Show that $\operatorname{dist}(\alpha', k) = \operatorname{dist}(\alpha, k)$. Hint: Lemma 7.13.1, part 2.
3. Let $k$ be a base, and let $K \supseteq k$ be a closed subfield that is finite over $k$. Show that $K$ is $k$-split if and only if $K = k$. Hint: Corollary 7.13.9.
4. Let $k$ be a base, and let $K$ be a closed subfield of $\Omega$ with $k \subseteq K \subseteq C$, where $C$ is the closure of $\tilde k$. Assume that $k$ is algebraically closed in $K$. Show that $K = k$. Hint: Theorem 7.13.10.
5. In Example 7.13.6, part 1, let $\alpha$ be a root of $X^p - X - t^{-1}$ and let $c \in k$. Show that $\nu(\alpha - c) < 0$. Deduce again that $\operatorname{dist}(\alpha, k)$ is not attained. Hint: the proof of the example and (F5).
6. Let $K$ be a tame-closed field and let $c \in K$ be nonzero. Show directly that $X^{p-1} - c$ has a root in $K$. Hint: a root $u \in \Omega$ generates an extension of degree prime to $p$; use Lemma 7.13.14, part 2.
7. Let $z \in \Omega$ and let $\rho$ be a real number. Show that $w_{z,\rho}(PQ) = w_{z,\rho}(P) + w_{z,\rho}(Q)$ for all $P, Q \in \Omega[X]$. Hint: look at the smallest index $i$ with $\nu(p_i) + i\rho = w(P)$ and the smallest index $j$ with $\nu(q_j) + j\rho = w(Q)$, and at the coefficient of $W^{i+j}$.
8. In Example 7.13.23, show that the closure of $k(y)$ is $k$-split. Hint: the map $x \mapsto x^{1/p}$ of $\Omega$ keeps $k$ and $\tilde k$, and it maps the closure of $k(z)$ onto the closure of $k(y)$.
9. In Example 7.13.23, show directly that $\sup_{x \in k}\nu(x^p - z) = \rho$. Deduce that the bound of Lemma 7.13.20 cannot be improved.
10. Let $t \in \Omega$ with $\nu(t) = 1$, and let $k$ be the closure of the perfect closure of $\bar{\mathbb{F}}_p(t)$ in $\Omega$. Show that $k$ is a base with the residue field $\bar{\mathbb{F}}_p$ and the value group $\mathbb{Z}[1/p]$. Let $N \ge 2$ be prime to $p$. Show that $t^{1/N} \in k_m$ and $t^{1/N} \notin k$. Hint: Lemma 7.13.32, part 1, and (F4).
11. In Lemma 7.13.34, show that $\pi$ maps $K_{M'}$ onto $K_M$ and that $\pi(\pi(x)) = \pi(x)$ for each $x \in K_{M'}$. Hint: part 2.
12. Assume (D). Show that $k_m$ is algebraically closed in $K_m$. Hint: Lemma 7.13.33, part 4, and Corollary 7.13.9.
13. Let $k$ and $K$ be as in Theorem 7.13.36, and let $k' \subseteq K$ be a field that is finite over $k$. Show that $K$ is one-dimensional of type 4 over $k'$. Hint: Step 2 of the proof of Theorem 7.13.36.

### What this section does not prove

- It proves [Tem13, Theorem 3.2.3] only for a base with an algebraically closed residue field (Theorem 7.13.36). For a deeply ramified base with another residue field, Temkin's proof also passes through unramified extensions, whose degrees can be divisible by $p$, and the averaging projection of Lemma 7.13.34 does not apply to them. The Setting of Definition 7.1.1 does not need this case.
- It does not derive Proposition 7.4.15 from Theorem 7.13.36. Theorem 7.4.47 does this, and after it Section 7.4 no longer needs the quoted Theorem 7.4.13.
- Theorem 7.13.29 covers only fields of type 4 over a tame-closed base. It is the only case of [Tem3, Theorem 6.3.1] that the assembly needs. The section does not prove the finiteness statement [Tem3, Corollary 6.3.4], and the assembly does not use it (Step 3 of the proof of Theorem 7.13.36).
- It does not prove that the group $G$ of Lemma 7.4.39, part 4, is abelian for each tame extension. Theorem 7.4.41 quotes this fact. In the application in Theorem 7.13.35 the field $l$ is a Kummer field, and there the group is abelian by Lemma 7.13.31, part 2.
- It does not prove Target T3 or the step by a $p$-th root (UP$_m$) for any $m \ge 3$. Section 7.14 does this, with Theorem 7.13.36 as one input.
- It does not treat mixed characteristic. Every field of this section has characteristic $p$.

### Status

- Lemmas 7.13.1, 7.13.2, 7.13.4, 7.13.13, 7.13.14, 7.13.19, 7.13.26, 7.13.31 and 7.13.32 and Corollary 7.13.15 are standard facts, with proofs.
- Lemma 7.13.3, Proposition 7.13.5, Corollary 7.13.9 and Theorem 7.13.10 are known results of [Tem13], with new proofs in this text. Lemma 7.13.8 and Corollary 7.13.11 are claims with written proofs. Examples 7.13.6, 7.13.18 and 7.13.23 are examples with written proofs.
- Lemmas 7.13.33 and 7.13.34 and Theorems 7.13.35 and 7.13.36 are claims with written proofs. Theorem 7.13.36 is the field form of [Tem13, Theorem 3.2.3] for a base with an algebraically closed residue field. Its proof uses Theorem 7.4.41 of Section 7.4, and it has no quoted input: the two inputs that Theorem 7.4.41 quotes are Proposition 7.13.5 and, for a Kummer field, Lemma 7.13.31, part 2.
- Lemmas 7.13.17, 7.13.20, 7.13.22, 7.13.24, 7.13.27 and 7.13.28, Propositions 7.13.21 and 7.13.25, and Theorem 7.13.29 are known results of [Tem3], with proofs in this text. The proofs replace discs by distances and the completed tensor products of [Tem3] by the Gauss bound.
- The proofs of this section are new in this form and had no check by a second person. We compared each step with [Tem13, Sections 3.1 and 3.2] and [Tem3, Section 6] and found no false step there. One step of the proof of [Tem13, Theorem 3.2.3] has no proof in [Tem13]: that $K_m$ is split over $k_m$. Lemma 7.13.33, part 4, proves it. Two steps of [Tem13] are only sketched: the tame step of prime degree in the proof of Proposition 3.1.7, and the existence of the tower in the same proof. The trace proof of Proposition 7.13.5 does not need them.
- No outside expert has read this section.
- In Lean, Lemma 7.13.1, parts 1 and 2, Lemma 7.13.3, Proposition 7.13.5, Lemma 7.13.8, parts 1 and 3, Corollary 7.13.9, Theorem 7.13.10 and Corollary 7.13.11, part 2, are proved (tamnd/singularity-lean#1004), and so is Lemma 7.13.17, part 1 (tamnd/singularity-lean#870). The definitions of Definition 7.13.12 are in box K1. Box K3 of tamnd/singularity-lean#673 proves Lemma 7.13.2, Lemma 7.13.13, Lemma 7.13.14, Corollary 7.13.15, Lemma 7.13.17, part 2, Lemmas 7.13.19 and 7.13.20, Proposition 7.13.21, Lemma 7.13.22, Lemma 7.13.24, Proposition 7.13.25, Lemmas 7.13.26 to 7.13.28, Theorem 7.13.29, Lemmas 7.13.31 to 7.13.34 and Theorem 7.13.35, in the forms that their Lean lines give (tamnd/singularity-lean#1028, tamnd/singularity-lean#1030, tamnd/singularity-lean#1031, tamnd/singularity-lean#1036, tamnd/singularity-lean#1048, tamnd/singularity-lean#1050, tamnd/singularity-lean#1059, tamnd/singularity-lean#1060, tamnd/singularity-lean#1062 and tamnd/singularity-lean#1063). Theorem 7.13.36 is stated as `Singularity.T3QuotedInputs.TemkinTypeFourSplit` (box K1). Box K4 (tamnd/singularity-lean#1043) proves it from five named statements, and `Singularity.T3Main.temkinTypeFourSplit_holds` (tamnd/singularity-lean#1065) proves it with no named hypothesis. Lemma 7.13.1, part 3, and Lemma 7.13.4 are not in Lean as separate statements. The Lean proofs were read on `main` at commit 6fe8ca8. We did not run Lean.

### Notes and references

Proposition 7.13.5 is the key step. Temkin proves it with a tower of tame steps, unramified steps and steps of degree $p$. The first proof here uses the almost trace in one step. The second proof uses a Sylow subgroup in place of Temkin's tower. The steps of degree prime to $p$ then collapse into one step, where the average of the conjugates is an element of $k$ at the right distance. The lifting step is Temkin's. In Temkin's paper the field $k$ is complete and deeply ramified in each characteristic. In characteristic $p$ this means perfect, and the proof of Lemma 7.13.3 is then exact. Corollary 7.13.9 and Theorem 7.13.10 come from one Galois lemma, Lemma 7.13.8. Temkin proves them with discs and their fields of definition. The trace proof of Proposition 7.13.5 is the one of the Lean module of tamnd/singularity-lean#1004. It is shorter than the Sylow proof, and it works in each degree.

Theorem 7.13.29 follows Temkin's proof of the type 4 case of [Tem3, Theorem 6.3.1(i)], with five changes. First, Temkin works with special cosets of the form $b + S_{a,s}(K)$. In characteristic $p$ the conditions (C1) and (C2) say all that the proof uses about them. Second, Temkin proves a lemma on critical cosets with Hensel's lemma [Tem3, Lemma 6.1.2]. In characteristic $p$, Proposition 7.13.21 gets (C1) directly from the factorization of $g$, and the lemma is not needed. Third, the zeros of functions on discs and the Weierstrass domains of [Tem3] become the product of the values $\nu(\alpha - \beta_j)$ over the roots $\beta_j$ of a polynomial. Fourth, in the case $a = 0$ the last step uses Lemma 7.13.20 and needs no lemma of Krasner. Fifth, Temkin's perturbation bound is strict, and we use the weak bound of Lemma 7.13.27, which survives a passage to limits. In Lemma 7.13.24 only the inequality $w(PQ) \ge w(P) + w(Q)$ of the Gauss function is needed. We found no error in [Tem3, Section 6].

Theorems 7.13.35 and 7.13.36 follow Temkin's proof of [Tem13, Theorem 3.2.3], with four changes. First, Temkin says that $K_m$ is split over $k_m$ by [Tem13, Corollary 3.1.11], but that corollary needs that $k_m$ is algebraically closed in $K_m$, and this is not shown. Lemma 7.13.33, part 4, gets the split property from the finite steps $K_M$, and then Corollary 7.13.9 gives the algebraic closedness (Exercise 12). Second, Temkin descends from $k_m$ to a finite extension with a field of definition of an affinoid domain. Here the averaging projection of Lemma 7.13.34 does this, and Lemma 7.4.16 moves the generator into a finite step. Third, the descent from a finite tame extension to $k$ is the theorem of Ducros [Duc13, Corollaire 3.6] in [Tem13]. Here it is Theorem 7.4.41, and the extension is a Kummer field, so its group is abelian with no quoted input. Fourth, the last sentence of Step 2 of Temkin's proof uses the finiteness theorem [Tem3, Corollary 6.3.4]. Here a perturbation of $z$ (Lemmas 7.13.27 and 7.13.28) shows that the degrees are finite, and a field $l$ with the least degree works. We found no false step in Temkin's proof.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Lemma 3.1.3, Lemma 3.1.6, Proposition 3.1.7, Corollary 3.1.11, Remark 3.1.12 and Theorem 3.2.3, which this section proves again, the definition of a split field in Section 3.1, and the definition of a one-dimensional field of type 4 in Section 3.2.
- J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Cited for Theorem 7.13.10.
- [Tem3] M. Temkin, Stable modification of relative curves, J. Algebraic Geom. 19 (2010), 603-677, arXiv 0707.3953. Used: Section 6, with Proposition 6.1.4, Assumption 6.2.1, Remark 6.2.2, Proposition 6.2.4, Lemmas 6.2.7, 6.2.8 and 6.2.9, Theorem 6.3.1(i) and Lemmas 6.3.2 and 6.3.3, which this section proves again in the type 4 case.
- [Duc13] A. Ducros, Toute forme modérément ramifiée d'un polydisque ouvert est triviale, arXiv 1106.0135. Not used here. Cited for Theorem 7.13.35, where Theorem 7.4.41 takes its place.
- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: Chapter 2, for the bases that are almost orthogonal of Lemma 7.13.26.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through (F1), (F5) and (F6) of Section 7.2.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter I, Section 6 (the theorems of Sylow and the chains of subgroups of a $p$-group) in Lemma 7.13.4 and Corollary 7.13.15, Chapter V, Section 6 (purely inseparable extensions) in Proposition 7.13.21, Chapter V, Theorem 2.8 (the extension of embeddings) in Lemma 7.13.1, Proposition 7.13.5 and Lemma 7.13.8, Chapter VI, Section 1 (the Galois correspondence and splitting fields) in Lemmas 7.13.4, 7.13.8, 7.13.31 and 7.13.34 and Corollary 7.13.15, Chapter VI, Section 5 (the trace) through Lemma 7.2.10, and Chapter VI, Theorem 6.4 (Artin-Schreier extensions) in Example 7.13.6.
