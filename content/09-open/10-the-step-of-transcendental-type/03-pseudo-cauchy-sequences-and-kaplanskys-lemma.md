---
title: Pseudo Cauchy sequences, approximation types and Kaplansky's lemma
nodes: []
sources: [Kap42, KK09, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Pseudo Cauchy sequences, approximation types and Kaplansky's lemma

This section gives the theory of pseudo Cauchy sequences that the proof of Theorem 10.1.1 needs. The main result is the lemma of Kaplansky in the Hasse form (Lemma 10.3.7). Far out in a pseudo Cauchy sequence of transcendental type, the value of a polynomial at the limit is the value at the elements of the sequence, and in the Taylor expansion at such an element the constant term has the strictly smallest value. Section 10.4 turns this into the Taylor bound. The section also proves that a step of transcendental type is immediate (Lemma 10.3.8), it divides the immediate transcendental steps into two kinds (Lemma 10.3.9), and it compares a field with its henselization (Lemma 10.3.11).

### Setting

In this section $(E, \nu)$ is a valued field, and $\Gamma$ is an ordered abelian group that contains the values of $E$ and of the extensions that we use. Except in Lemma 10.3.11 and Remark 10.3.10, we do not assume that the rank is one. We use one fact on ordered abelian groups and its consequence. If $n \ge 1$ is an integer and $\gamma < \gamma'$, then $n\gamma < n\gamma'$. So an ordered abelian group has no torsion. For an element $t$ of a valued field extension of $E$ we write
$$\nu(t - E) = \{\nu(t - c) : c \in E\},$$
and for $\gamma \in \nu(t - E)$ the *ball* of $\gamma$ is $\{c \in E : \nu(t - c) \ge \gamma\}$. The balls are nested: if $\gamma \le \gamma'$, then the ball of $\gamma'$ lies in the ball of $\gamma$.

### Hasse derivatives and the Taylor formula

The usual derivatives do not give a Taylor formula in characteristic $p$, because the formula $f(b) = \sum_if^{(i)}(a)(b - a)^i/i!$ divides by $i!$. The Hasse derivatives avoid the division.

**Definition 10.3.1 (Hasse derivatives).** Let $R$ be a commutative ring, and let $f \in R[X]$. The *Hasse derivatives* $f^{[i]} \in R[X]$, $i \ge 0$, are the polynomials with
$$f(X + Y) = \sum_{i \ge 0}f^{[i]}(X)\,Y^i \quad \text{in } R[X, Y].$$

This is Definition 3.58.1, part 4.

Status: standard definition.

This statement is not yet in Lean.

**Lemma 10.3.2 (the Hasse derivatives and the Taylor formula).** Let $R$ be a commutative ring, and let $f = \sum_{j=0}^na_jX^j \in R[X]$ with $a_n \ne 0$.

1. The Hasse derivatives exist and are unique, and $f^{[i]} = \sum_{j \ge i}\binom{j}{i}a_jX^{j - i}$.
2. $f^{[0]} = f$, $f^{[n]} = a_n$, $f^{[i]} = 0$ for $i > n$, and $\deg f^{[i]} \le n - i$. The map $f \mapsto f^{[i]}$ is $R$-linear.
3. (Taylor formula) Let $S$ be a commutative $R$-algebra, and let $a, b \in S$. Then $f(b) = \sum_{i \ge 0}f^{[i]}(a)(b - a)^i$.
4. If $R$ contains $\mathbb{Q}$, then $i!\,f^{[i]}$ is the $i$-th derivative of $f$.

This is the paragraph after Definition 3.58.1.

Status: standard.

Lean: part 3 for $f$ over a field $E$ and $a, b$ in an extension field is `Singularity.T9Kaplansky.aeval_eq_sum_hasseDeriv`. It is proved in Lean (PR #694). Section 10.8 describes it.

*Proof.* (1) The ring $R[X, Y]$ is the polynomial ring in $Y$ over $R[X]$. So each element of $R[X, Y]$ has unique coefficients in $R[X]$ with respect to the powers of $Y$. This gives the uniqueness. By the binomial theorem, $(X + Y)^j = \sum_{i=0}^j\binom{j}{i}X^{j - i}Y^i$. So
$$f(X + Y) = \sum_ja_j\sum_{i \le j}\binom{j}{i}X^{j - i}Y^i = \sum_i\Big(\sum_{j \ge i}\binom{j}{i}a_jX^{j - i}\Big)Y^i,$$
and the coefficient of $Y^i$ is the formula of part 1.

(2) For $i = 0$ the formula gives $\sum_ja_jX^j = f$. For $i = n$ it gives $\binom{n}{n}a_n = a_n$. For $i > n$ the sum is empty. Each term of $f^{[i]}$ has degree $j - i \le n - i$. The formula is $R$-linear in the coefficients $a_j$.

(3) Let $\varphi \colon R[X, Y] \to S$ be the homomorphism of $R$-algebras with $X \mapsto a$ and $Y \mapsto b - a$. It maps $f(X + Y)$ to $f(a + (b - a)) = f(b)$, and it maps $\sum_if^{[i]}(X)Y^i$ to $\sum_if^{[i]}(a)(b - a)^i$.

(4) The $i$-th derivative of $X^j$ is $j(j - 1)\cdots(j - i + 1)X^{j - i} = i!\binom{j}{i}X^{j - i}$. $\square$

In characteristic $p$ some $f^{[i]}$ with $0 < i < n$ vanish. For example, for $f = X^p$ we get $f^{[i]} = \binom{p}{i}X^{p - i} = 0$ for $0 < i < p$, and the Taylor formula reads $b^p = a^p + (b - a)^p$. In the proofs below the indices $i$ with $f^{[i]} = 0$ play no role, and we always say "for each $i$ with $f^{[i]} \ne 0$".

### Pseudo Cauchy sequences

**Definition 10.3.3 (pseudo Cauchy sequences and limits).** Let $(E, \nu)$ be a valued field.

1. Let $\Lambda$ be a totally ordered set without a largest element. A *pseudo Cauchy sequence* (pCs) in $E$ is a family $(c_\rho)_{\rho \in \Lambda}$ in $E$ with
$$\nu(c_\sigma - c_\rho) < \nu(c_\tau - c_\sigma) \quad \text{for all } \rho < \sigma < \tau \text{ in } \Lambda.$$
A statement on the indices holds *eventually* if there is $\rho_0 \in \Lambda$ such that it holds for all $\rho \ge \rho_0$.
2. For $\rho < \sigma$ put $\gamma_\rho = \nu(c_\sigma - c_\rho)$. This number does not depend on $\sigma$ (Lemma 10.3.4). An element $t$ of a valued field extension of $E$ is a *limit* of $(c_\rho)$ if $\nu(t - c_\rho) = \gamma_\rho$ for all $\rho \in \Lambda$.

This is Definition 3.58.1, parts 1 and 2.

Status: standard definitions, due to Ostrowski and Kaplansky [Kap42].

Lean: for $\Lambda = \mathbb{N}$, the notions are `Singularity.IsPseudoCauchySeq` and `Singularity.IsPseudoLimit` in the module `Singularity.Valuation.PropertyM`. The Lean limit asks $\nu(t - c_\rho) = \nu(c_\sigma - c_\rho)$ for all $\rho < \sigma$ (Section 10.8, Remark 10.8.2, item 6). For each totally ordered set $\Lambda$, the notions are `Singularity.IsPseudoCauchyFamily` and `Singularity.IsPseudoLimitFamily` in the module `Singularity.Valuation.T9Family` (PR #770), with the same form of the limit. For $\Lambda = \mathbb{N}$ they agree with the first two (Section 10.8, the subsection on `T9Family`).

If finitely many statements each hold eventually, then they hold together eventually: take the largest of the finitely many indices. We use this many times.

**Lemma 10.3.4 (first properties).** Let $(c_\rho)_{\rho \in \Lambda}$ be a pCs in $E$.

1. For $\rho < \sigma < \tau$ we have $\nu(c_\tau - c_\rho) = \nu(c_\sigma - c_\rho)$. So $\gamma_\rho$ does not depend on $\sigma$.
2. The family $(\gamma_\rho)$ is strictly increasing, and each $\gamma_\rho$ is finite. The elements $c_\rho$ are pairwise distinct.
3. For each $\rho_0 \in \Lambda$ the set $\{\rho \in \Lambda : \rho \ge \rho_0\}$ is infinite.
4. Let $\Lambda' \subseteq \Lambda$ be cofinal, that is, for each $\rho \in \Lambda$ there is $\rho' \in \Lambda'$ with $\rho' \ge \rho$. Then $(c_\rho)_{\rho \in \Lambda'}$ is a pCs with the same numbers $\gamma_\rho$, and each limit of $(c_\rho)_{\rho \in \Lambda}$ is a limit of it.
5. Let $t$ be a limit of $(c_\rho)$, and let $t^*$ be an element of the same field with $\nu(t^* - t) > \gamma_\rho$ for all $\rho$. Then $t^*$ is a limit of $(c_\rho)$.

This is the paragraph after Definition 3.58.1, with parts 3 to 5 added.

Status: elementary.

Lean: for $\Lambda = \mathbb{N}$, part 1 is `Singularity.T9Kaplansky.valuation_sub_eq`, and part 2 is `Singularity.IsPseudoCauchySeq.strictAnti` and `Singularity.IsPseudoLimit.strictAnti` (PR #694). For each $\Lambda$, part 2 at a limit is `Singularity.T9Family.strictAnti_valuation_sub`, and part 4 for a strictly increasing map $e : \mathbb{N} \to \Lambda$ is `Singularity.T9Family.isPseudoCauchySeq_comp` and `Singularity.T9Family.isPseudoLimit_comp` (PR #770, Section 10.8, Propositions 10.8.17 and 10.8.19). Parts 3 and 5 are not in Lean.

*Proof.* (1) We have $c_\tau - c_\rho = (c_\tau - c_\sigma) + (c_\sigma - c_\rho)$. The first summand has the larger value by the definition. So the value of the sum is the value of the second summand.

(2) For $\rho < \sigma < \tau$, part 1 gives $\gamma_\rho = \nu(c_\sigma - c_\rho)$ and $\gamma_\sigma = \nu(c_\tau - c_\sigma)$, and $\gamma_\rho < \gamma_\sigma$ by the definition. So each $\gamma_\rho$ is smaller than some other value, and it is not $\infty$. For $\rho < \sigma$ we get $\nu(c_\sigma - c_\rho) = \gamma_\rho < \infty$, so $c_\sigma \ne c_\rho$.

(3) $\Lambda$ has no largest element. So there are $\rho_1 > \rho_0$, $\rho_2 > \rho_1$, and so on, and these indices are pairwise distinct.

(4) The set $\Lambda'$ has no largest element: for $\lambda \in \Lambda'$ take $\rho > \lambda$ in $\Lambda$ and then $\rho' \ge \rho$ in $\Lambda'$. The other claims are the defining conditions for fewer indices.

(5) For each $\rho$, $\nu(t^* - c_\rho) = \nu((t^* - t) + (t - c_\rho)) = \gamma_\rho$, because $\nu(t - c_\rho) = \gamma_\rho < \nu(t^* - t)$. $\square$

Part 5 shows that a limit is not unique in general. In a field of rank one a limit is unique if and only if the values $\gamma_\rho$ are unbounded, that is, if the pCs is a Cauchy sequence.

### Transcendental type and approximation types

**Definition 10.3.5 (transcendental and algebraic type).** A pCs $(c_\rho)$ in $E$ is of *transcendental type* if for each $f \in E[X]$ the value $\nu(f(c_\rho))$ is eventually constant. Otherwise it is of *algebraic type*.

This is Definition 3.58.1, part 3.

Status: the definition of Kaplansky [Kap42].

Lean: the notion is `Singularity.IsTranscendentalType` in the module `Singularity.Valuation.PropertyM`, for a pCs indexed by $\mathbb{N}$. For a pCs indexed by any totally ordered set $\Lambda$ it is `Singularity.IsTranscendentalTypeFamily` in the module `Singularity.Valuation.T9Family` (PR #770). The remark below on a limit in $E$ is `Singularity.T9Family.not_isTranscendentalTypeFamily_of_mem` (Section 10.8, Proposition 10.8.22).

The value can be eventually $\infty$: this happens for $f = 0$. For $f \ne 0$ it does not happen (Lemma 10.3.7, part 1). Each pCs whose limit lies in $E$ is of algebraic type: if $b \in E$ is a limit, then $\nu(c_\rho - b) = \gamma_\rho$ is strictly increasing, so the value of $f = X - b$ is not eventually constant.

**Definition 10.3.6 (approximation type).** Let $t$ be an element of a valued field extension of $E$. The approximation type of $t$ over $E$ *fixes the value* of $f \in E[X]$ if there is $\gamma \in \nu(t - E)$ such that $\nu(f(c))$ is the same for all $c$ in the ball of $\gamma$. The approximation type is *transcendental* if $\nu(t - E)$ has no largest element and the approximation type fixes the value of each $f \in E[X]$. It is *algebraic* if $\nu(t - E)$ has no largest element and the approximation type does not fix the value of some $f \in E[X]$.

This is Definition 3.58.2.

Status: the definition of Kuhlmann and Vlahu [KV, Section 5], in our words. [KV] is F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200.

This statement is not yet in Lean.

The balls are nested. So if the approximation type fixes the values of finitely many polynomials, it fixes them on one common ball, the ball of the largest of the finitely many numbers $\gamma$. A pCs depends on a choice of elements. The approximation type depends only on $t$ and $E$. Lemma 10.3.8 shows that the two notions of transcendental type agree.

### Kaplansky's lemma

**Lemma 10.3.7 (Kaplansky's lemma, Hasse form).** Let $(c_\rho)$ be a pCs in $E$ of transcendental type with a limit $t$, and let $f \in E[X]$ be nonzero of degree $n$. For each $i \ge 0$ with $f^{[i]} \ne 0$ let $\beta_i$ be the eventual value of $\nu(f^{[i]}(c_\rho))$, and put $\beta_i = \infty$ if $f^{[i]} = 0$. Then:

1. Each $\beta_i$ with $f^{[i]} \ne 0$ is finite.
2. If $n \ge 1$, there are $h \in \{1, \dots, n\}$ and $\rho_1 \in \Lambda$ such that $\nu(f(t) - f(c_\rho)) = \beta_h + h\gamma_\rho$ for all $\rho \ge \rho_1$. This value is strictly increasing in $\rho$.
3. $f(t) \ne 0$ and $\nu(f(t)) = \beta_0$. In particular $t$ is transcendental over $E$.
4. There is $\rho_2 = \rho_2(f) \in \Lambda$ such that for all $\rho \ge \rho_2$ we have $\nu(f^{[i]}(c_\rho)) = \beta_i$ for each $i \ge 0$, and
$$\nu(f(c_\rho)) < \nu(f^{[i]}(c_\rho)) + i\gamma_\rho \quad \text{for each } i \ge 1.$$

This is Lemma 3.58.3.

Status: known ([Kap42]). [KV, Lemmas 5.1 and 5.2] state it for approximation types. We give a complete proof.

Lean: for a pCs indexed by $\mathbb{N}$, parts 1 to 4 are `exists_valuation_eval_ne_zero`, `exists_dominant_index`, `exists_valuation_eval_eq_aeval` and `exists_valuation_eval_hasseDeriv_mul_lt` in the namespace `Singularity.T9Kaplansky`. They are proved in Lean (PR #694). Lean proves part 1 from part 3 (Section 10.8, Proposition 10.8.4).

*Proof.* The number $\beta_i$ exists because the pCs is of transcendental type and $f^{[i]} \in E[X]$.

(1) Let $f^{[i]} \ne 0$, and assume that $\beta_i = \infty$. Then there is $\rho'$ with $f^{[i]}(c_\rho) = 0$ for all $\rho \ge \rho'$. By Lemma 10.3.4, parts 2 and 3, these $c_\rho$ are infinitely many pairwise distinct roots of $f^{[i]}$. A nonzero polynomial over a field has only finitely many roots. This is a contradiction.

(2) Let $I$ be the set of the $i \in \{1, \dots, n\}$ with $f^{[i]} \ne 0$. It contains $n$, because $f^{[n]}$ is the leading coefficient of $f$ (Lemma 10.3.2, part 2). The Taylor formula at $c_\rho$ (Lemma 10.3.2, part 3) gives
$$f(t) - f(c_\rho) = \sum_{i \in I}f^{[i]}(c_\rho)\,(t - c_\rho)^i.$$
Eventually $\nu(f^{[i]}(c_\rho)) = \beta_i$ for all $i \in I$. Then the term of index $i$ has the value $\beta_i + i\gamma_\rho$, because $\nu(t - c_\rho) = \gamma_\rho$. These values are finite by part 1.

Let $i \ne j$ in $I$, say $i > j$. Put $\delta(\gamma) = (\beta_i + i\gamma) - (\beta_j + j\gamma) = (\beta_i - \beta_j) + (i - j)\gamma$ for $\gamma \in \Gamma$. Since $i - j \ge 1$, the map $\gamma \mapsto \delta(\gamma)$ is strictly increasing. The family $(\gamma_\rho)$ is strictly increasing (Lemma 10.3.4, part 2). So $\rho \mapsto \delta(\gamma_\rho)$ is strictly increasing on $\Lambda$. Such a map is $0$ for at most one index. If it is positive at some index, it is positive from this index on. If it is never positive, it is negative at each index. In each case it is eventually nonzero with a constant sign. There are finitely many pairs $(i, j)$. So eventually the numbers $\beta_i + i\gamma_\rho$, $i \in I$, are pairwise distinct, and their order does not depend on $\rho$. Let $h \in I$ be the index of the smallest one, and let $\rho_1$ be an index from which all this holds. For $\rho \ge \rho_1$ the term of index $h$ has the strictly smallest value in the sum. By the strict triangle inequality, $\nu(f(t) - f(c_\rho)) = \beta_h + h\gamma_\rho$. This value is strictly increasing in $\rho$, because $h \ge 1$ and $(\gamma_\rho)$ is strictly increasing.

(3) If $n = 0$, then $f$ is a nonzero constant, $f = f(t) = f(c_\rho)$, and the claim is clear. Let $n \ge 1$, and assume that $\nu(f(t)) \ne \beta_0$. Eventually $\nu(f(c_\rho)) = \beta_0$. For such $\rho$ the two summands of $f(t) - f(c_\rho)$ have different values, so $\nu(f(t) - f(c_\rho)) = \min(\nu(f(t)), \beta_0)$. This does not depend on $\rho$, and it contradicts part 2, which says that this value is eventually strictly increasing. So $\nu(f(t)) = \beta_0$. By part 1, $\beta_0$ is finite, so $f(t) \ne 0$. This holds for each nonzero $f \in E[X]$. So $t$ is transcendental over $E$.

(4) If $n = 0$, each $f^{[i]}$ with $i \ge 1$ is $0$, the right side is $\infty$, and $\nu(f(c_\rho)) = \nu(f)$ is finite. Let $n \ge 1$. Let $\rho \ge \rho_1$ be an index with $\nu(f(c_\rho)) = \beta_0$. By part 3, $\nu(f(t)) = \beta_0$ too, so
$$\nu(f(t) - f(c_\rho)) \ge \min(\nu(f(t)), \nu(f(c_\rho))) = \beta_0.$$
By part 2 the left side is $\beta_h + h\gamma_\rho$, and it is strictly increasing in $\rho$. So it equals $\beta_0$ for at most one $\rho$, and eventually $\beta_h + h\gamma_\rho > \beta_0$. Let $\rho_2 \ge \rho_1$ be an index from which this holds, together with $\nu(f^{[i]}(c_\rho)) = \beta_i$ for all $i$. Let $\rho \ge \rho_2$ and $i \ge 1$. If $f^{[i]} = 0$, the right side of the claim is $\infty$, and the claim holds because $\nu(f(c_\rho)) = \beta_0$ is finite. If $f^{[i]} \ne 0$, then $i \in I$, and by the choice of $h$,
$$\nu(f^{[i]}(c_\rho)) + i\gamma_\rho = \beta_i + i\gamma_\rho \ge \beta_h + h\gamma_\rho > \beta_0 = \nu(f(c_\rho)). \qquad \square$$

The lemma has a simple picture. Each term of the Taylor expansion at $c_\rho$ has a value $\beta_i + i\gamma_\rho$ that is a line in the variable $\gamma_\rho$, with the slope $i$. The constant term has the slope $0$. As $\gamma_\rho$ grows, the lines with a positive slope rise. Part 4 says that eventually the constant line lies strictly below all the others. The reason is parts 2 and 3. Eventually $f(t)$ and $f(c_\rho)$ both have the value $\beta_0$. So the lowest rising line, which gives the value of $f(t) - f(c_\rho)$ by part 2, is eventually at least $\beta_0$. It is strictly increasing, so it meets the constant line at most once.

Part 4 is the strict inequality. In the proof of part 4 the inequality $\beta_0 \le \beta_h + h\gamma_\rho$ between the eventual values can be an equality at one index. Proposition 10.7.1, part 5, shows such an equality at $N = 2$ for $i = 1$, and the strict inequality after it. At that index $\nu(f(c_2)) = 4\sqrt2 - 4$ is not yet the eventual value $\beta_0 = 10 - 6\sqrt2$, and $\nu(f(c_2))$ is larger than $\beta_1 + \gamma_2 = \beta_0$. So before $\rho_2(f)$ even the weak form of the inequality of part 4 can fail.

### Transcendental type and immediate extensions

**Lemma 10.3.8 (pseudo Cauchy sequences and approximation types).** Let $t$ be an element of a valued field extension of $E$.

1. Let $t$ be a limit of a pCs $(c_\rho)$ in $E$ of transcendental type. Then $(\gamma_\rho)$ is cofinal in $\nu(t - E)$, the set $\nu(t - E)$ has no largest element, and no $b \in E$ is a limit of $(c_\rho)$. Let $f \in E[X]$ be nonzero, and let $\rho_2(f)$ be as in Lemma 10.3.7, part 4. Then for each $\rho \ge \rho_2(f)$ and each $c \in E$ with $\nu(t - c) \ge \gamma_\rho$ we have
$$\nu(f(t) - f(c)) > \nu(f(t)) = \nu(f(c)).$$
In particular the approximation type of $t$ over $E$ is transcendental.
2. Conversely, let the approximation type of $t$ over $E$ be transcendental. Then there is a pCs in $E$ with the limit $t$ whose family $(\gamma_\rho)$ is cofinal in $\nu(t - E)$, and each such pCs is of transcendental type. If the valuation has rank one, the pCs can be indexed by $\mathbb{N}$.
3. In the situation of part 1 or part 2, $t$ is transcendental over $E$, and $E(t)|E$ is immediate.

This is Lemma 3.58.4, with the last sentence of part 2 added.

Status: known in substance. Part 3 is Theorem 2 of Kaplansky [Kap42], in the form of [KV, Theorem 6.1 and Corollary 6.2]. We give a complete proof.

Lean: part 3 is proved in Lean in the situation of part 1, for a pCs indexed by $\mathbb{N}$. The transcendence of $t$ is `Singularity.IsTranscendentalPseudoLimit.transcendental` (PR #517). The claim that $E(t)|E$ is immediate is `Singularity.T9Immediate.isImmediateWithin_adjoin` (PR #730). The Lean proof uses Lemma 10.4.1 in place of part 1 (Section 10.8, Proposition 10.8.13). For a pCs indexed by any $\Lambda$ with no largest element, part 3 in the situation of part 1 is `Singularity.T9Family.transcendental` and `Singularity.T9Family.isImmediateWithin_adjoin` in rank one (PR #770). Two claims of part 1 are in Lean (PR #770). The ball claim, for a pCs indexed by $\mathbb{N}$, is `Singularity.T9Family.exists_valuation_eval_eq_of_le`: there is $N$ such that each $c \in E$ with $\nu(t - c) \ge \gamma_N$ has $\nu(f(c)) = \nu(f(t))$ (Proposition 10.8.20). The claim that no $b \in E$ is a limit is `Singularity.T9Family.not_isTranscendentalTypeFamily_of_mem` (Proposition 10.8.22). The last sentence of part 2, for a pCs with a limit, is `Singularity.T9Family.exists_cofinal_nat`: in rank one, a pCs indexed by $\Lambda$ with a limit has a strictly increasing cofinal map $e : \mathbb{N} \to \Lambda$ (Proposition 10.8.18). The other claims of parts 1 and 2, on the approximation type, and part 3 in the situation of part 2, are not in Lean.

*Proof.* (1) Let $b \in E$, and assume that $\nu(t - b) \ge \gamma_\rho$ for all $\rho$. Let $\rho \in \Lambda$, and take $\rho' > \rho$. Then $\nu(t - c_\rho) = \gamma_\rho < \gamma_{\rho'} \le \nu(t - b)$, so $\nu(c_\rho - b) = \nu((c_\rho - t) + (t - b)) = \gamma_\rho$. So for $f = X - b$ the value $\nu(f(c_\rho)) = \gamma_\rho$ is strictly increasing, and it is not eventually constant. This contradicts the transcendental type. So for each $b \in E$ there is $\rho$ with $\nu(t - b) < \gamma_\rho$. Since $\gamma_\rho = \nu(t - c_\rho) \in \nu(t - E)$, the family $(\gamma_\rho)$ is cofinal in $\nu(t - E)$, and $\nu(t - E)$ has no largest element. A limit $b \in E$ of $(c_\rho)$ would have $\nu(b - c_\rho) = \gamma_\rho$, so $\nu(t - b) \ge \min(\nu(t - c_\rho), \nu(c_\rho - b)) = \gamma_\rho$ for all $\rho$. We have just excluded this.

Now let $f \ne 0$, $\rho \ge \rho_2(f)$, and $c \in E$ with $\nu(t - c) \ge \gamma_\rho$. Let $\beta_i$ be as in Lemma 10.3.7. For each $i$ with $f^{[i]} \ne 0$, Lemma 10.3.7, part 3, applied to the nonzero polynomial $f^{[i]}$, gives $\nu(f^{[i]}(t)) = \beta_i$. The Taylor formula at $t$ gives
$$f(c) - f(t) = \sum_{i \ge 1}f^{[i]}(t)\,(c - t)^i.$$
Each term with $f^{[i]} \ne 0$ has the value $\beta_i + i\nu(c - t) \ge \beta_i + i\gamma_\rho$, because $i \ge 1$. By Lemma 10.3.7, part 4, at the index $\rho$, each number $\beta_i + i\gamma_\rho$ with $i \ge 1$ is larger than $\beta_0 = \nu(f(t))$. So $\nu(f(c) - f(t)) > \nu(f(t))$, and then $\nu(f(c)) = \nu(f(t))$. Thus the approximation type fixes the value of $f$ on the ball of $\gamma_\rho \in \nu(t - E)$. The value of the zero polynomial is fixed too. With the first paragraph, the approximation type is transcendental.

(2) The set $S = \nu(t - E)$ has no largest element. So $t \notin E$, and $S$ consists of finite values. A totally ordered set has a cofinal well ordered subset (this uses the axiom of choice in general). Let $W$ be such a subset of $S$. It has no largest element, because $S$ has none. In rank one no choice principle beyond countable choice is needed: $S$ is a set of real numbers with no largest element, and a strictly increasing sequence $\gamma_1 < \gamma_2 < \dots$ in $S$ with $\sup_n\gamma_n = \sup S$ is cofinal. For each $\gamma \in W$ choose $c_\gamma \in E$ with $\nu(t - c_\gamma) = \gamma$. For $\gamma < \gamma'$ in $W$ we get
$$\nu(c_{\gamma'} - c_\gamma) = \nu((t - c_\gamma) - (t - c_{\gamma'})) = \gamma,$$
because the two summands have the values $\gamma < \gamma'$. So for $\gamma < \gamma' < \gamma''$ we have $\nu(c_{\gamma'} - c_\gamma) = \gamma < \gamma' = \nu(c_{\gamma''} - c_{\gamma'})$. Thus $(c_\gamma)_{\gamma \in W}$ is a pCs with the limit $t$, and its family of distances is $W$, which is cofinal in $S$.

Let $(c_\rho)$ be any pCs in $E$ with the limit $t$ and with $(\gamma_\rho)$ cofinal in $S$. Let $f \in E[X]$. Its value is fixed on the ball of some $\gamma \in S$. Eventually $\gamma_\rho \ge \gamma$, and then $c_\rho$ lies in this ball, because $\nu(t - c_\rho) = \gamma_\rho$. So $\nu(f(c_\rho))$ is eventually constant, and the pCs is of transcendental type.

(3) By part 2, the situation of part 2 gives a pCs of transcendental type with the limit $t$. So we may assume the situation of part 1. Lemma 10.3.7, part 3, gives that $t$ is transcendental over $E$. Each element of $E(t)^\times$ is $f(t)/g(t)$ with nonzero $f, g \in E[X]$. Take $\rho \ge \rho_2(f), \rho_2(g)$ and $c = c_\rho$. Part 1 gives $\nu(f(t) - f(c)) > \nu(f(t)) = \nu(f(c))$ and the same for $g$. So
$$f(t) = f(c)(1 + \varepsilon_1), \qquad g(t) = g(c)(1 + \varepsilon_2), \qquad \nu(\varepsilon_1), \nu(\varepsilon_2) > 0.$$
So $\nu(f(t)/g(t)) = \nu(f(c)/g(c)) \in \nu(E^\times)$, and the value group of $E(t)$ is the value group of $E$. If $\nu(f(t)/g(t)) = 0$, then $f(t)/g(t) = (f(c)/g(c))(1 + \varepsilon_1)/(1 + \varepsilon_2)$, and the last factor has the residue $1$. So the residue of $f(t)/g(t)$ is the residue of $f(c)/g(c) \in E$. The residue field of $E(t)$ is that of $E$. $\square$

So in Theorem 10.1.1 the claim "$E(t)|E$ is immediate" is a consequence of the hypothesis, not a hypothesis.

**Lemma 10.3.9 (the two kinds of immediate transcendental steps).** Let $t$ be an element of a valued field extension of $E$ with $t \notin E$, and let $E(t)|E$ be immediate. Then $\nu(t - E)$ has no largest element. So the approximation type of $t$ over $E$ is either transcendental or algebraic. It is transcendental if and only if $t$ is a limit of a pCs in $E$ of transcendental type.

This is the step "(i) gives (ii)" of the proof of Remark 3.58.10, for a general base.

Status: known ([Kap42]; [KV, Section 5]). Elementary.

This statement is not yet in Lean.

*Proof.* Assume that $\gamma = \nu(t - c)$, with $c \in E$, is the largest element of $\nu(t - E)$. Since $t \ne c$, $\gamma$ is finite. The value groups of $E$ and $E(t)$ are equal, so there is $d \in E$ with $\nu(d) = \gamma$. The element $(t - c)/d$ has the value $0$. The residue fields are equal, so there is $e \in E$ with the same residue, that is, $\nu((t - c)/d - e) > 0$. Then $\nu(t - (c + ed)) > \gamma$, and $c + ed \in E$. This contradicts the choice of $\gamma$. So $\nu(t - E)$ has no largest element, and Definition 10.3.6 leaves the two cases. The last claim is Lemma 10.3.8, parts 1 and 2. $\square$

### The dense case

**Remark 10.3.10 (the dense case is a special case).** Let $(E(y), \nu)$ be a valued field of rank one, with $y$ transcendental over $E$ and $E$ dense in $E(y)$, that is, for each $z \in E(y)$ and each real number $\Lambda$ there is $c \in E$ with $\nu(z - c) > \Lambda$. Then $y$ is a limit of a pCs $(c_n)_{n \in \mathbb{N}}$ in $E$ of transcendental type.

This is Remark 3.58.8.

Status: elementary. The fact that a dense element has a transcendental approximation type is the second case of [KK09, Lemma 2.17].

This statement is not yet in Lean.

*Proof.* Choose $c_0 \in E$, and then, for each $n$, choose $c_{n+1} \in E$ with $\nu(y - c_{n+1}) > \max(\nu(y - c_n), n)$. This is possible by density. The values $\nu(y - c_n)$ are finite, because $y \notin E$, and they are strictly increasing and unbounded. For $m > n$ we get $\nu(c_m - c_n) = \nu((y - c_n) - (y - c_m)) = \nu(y - c_n)$. So $(c_n)$ is a pCs with the limit $y$. Let $f \in E[X]$ be nonzero. Then $f(y) \ne 0$, because $y$ is transcendental. The Taylor formula at $y$ gives
$$f(c_n) - f(y) = \sum_{i \ge 1}f^{[i]}(y)(c_n - y)^i.$$
The coefficients $f^{[i]}(y)$ do not depend on $n$, and $\nu(c_n - y) \to \infty$. So $\nu(f(c_n) - f(y)) \to \infty$, and for large $n$ it exceeds $\nu(f(y))$. Then $\nu(f(c_n)) = \nu(f(y))$. So $(c_n)$ is of transcendental type. $\square$

So Theorem 10.1.1 contains Proposition 3.45.10 for $s = 1$. A dense step in several variables is a tower of dense steps in one variable (Lemma 3.45.5, part 3), so Corollary 10.7.7 covers it too.

### The henselization

The last claim of Theorem 10.1.1 compares the type over $E$ with the type over the henselization $E^h$. The proof of M($E(t)$) does not use it. We use one fact from Section 10.9: a valued field of rank one is dense in its henselization (Theorem 10.9.5). Section 10.9 proves it through the completion.

**Lemma 10.3.11 (over $E$ and over $E^h$).** Let $(L, \nu)$ be a valued field of rank one, let $E \subseteq L$ be a subfield, let $t \in L$, and let $E^h$ be the henselization of $E$ inside a henselization $L^h$ of $L$ (Definition 10.9.1 with $\Omega = L^h$). Then:

1. If $t \notin E^h$, then $\nu(t - E) = \nu(t - E^h)$.
2. The approximation type of $t$ over $E$ is transcendental if and only if the approximation type of $t$ over $E^h$ is transcendental.
3. A pCs in $E$ with the limit $t$ is of transcendental type over $E$ if and only if it is of transcendental type as a pCs in $E^h$, that is, for all $f \in E^h[X]$.

This is Lemma 3.58.5.

Status: a result of this project. We did not search the literature for it, and we do not claim that it is new. The proof is not yet in a journal.

Lean: part 3, for a pCs indexed by $\mathbb{N}$, is `Singularity.T9Henselization.isTranscendentalType_henselization_iff` (PR #730). In the Lean form, $\Omega$ is an algebraically closed field that is algebraic over a subfield of rank one, and $E^h$ is `Singularity.henselizationOver` inside $\Omega$. For this lemma, the subfield is $L$ and $\Omega$ is an algebraic closure of $L^h$. The Lean proof does not use parts 1 and 2 (Section 10.8, Proposition 10.8.14). Part 3 for a pCs indexed by any $\Lambda$ with no largest element is `Singularity.T9Family.isTranscendentalTypeFamily_henselization_iff` (PR #770, Proposition 10.8.24). Parts 1 and 2 are not in Lean.

*Proof.* (1) The inclusion $\nu(t - E) \subseteq \nu(t - E^h)$ is clear. Let $b \in E^h$. Since $t \ne b$, the value $\nu(t - b)$ is finite. By density (Theorem 10.9.5) take $c \in E$ with $\nu(b - c) > \nu(t - b)$. Then $\nu(t - c) = \nu((t - b) + (b - c)) = \nu(t - b)$.

(2) "If". By Lemma 10.3.8, part 3, over the base $E^h$, the element $t$ is transcendental over $E^h$. So $t \notin E^h$, and part 1 gives $\nu(t - E) = \nu(t - E^h)$. This set has no largest element. Let $f \in E[X]$. Its value is fixed on a ball $\{c \in E^h : \nu(t - c) \ge \gamma\}$ with $\gamma \in \nu(t - E^h) = \nu(t - E)$. The ball of $\gamma$ over $E$ is a subset of it, so the value is fixed over $E$ too.

"Only if". By Lemma 10.3.8, parts 2 and 3, $t$ is transcendental over $E$, so also over the algebraic extension $E^h$. So $t \notin E^h$, and by part 1 the set $S = \nu(t - E^h) = \nu(t - E)$ has no largest element. Assume that the value of some $g \in E^h[X]$ is not fixed over $E^h$, and take such a $g$ of least degree $n$. Then $n \ge 1$, because the values of constants are fixed.

Step (a): the line of least value. The nonzero Hasse derivatives $g^{[i]}$ with $i \ge 1$ have smaller degree. So their values are fixed on one ball $\{c \in E^h : \nu(t - c) \ge \gamma_0\}$, with values $\beta_i$. These values are finite: the ball is infinite, because $S$ has no largest element, and a nonzero polynomial has finitely many roots. For $c$ in this ball put $\gamma = \nu(t - c)$. The Taylor formula $g(t) - g(c) = \sum_{i \ge 1}g^{[i]}(c)(t - c)^i$ has terms of the values $\beta_i + i\gamma$. Two of the lines $\gamma \mapsto \beta_i + i\gamma$ with $i \ne j$ meet in at most one real number. For each meeting point that is smaller than some element of $S$, choose an element of $S$ larger than it. Let $\gamma_1 \in S$ be at least $\gamma_0$ and at least these finitely many elements. Then for $\gamma \in S$ with $\gamma \ge \gamma_1$ the numbers $\beta_i + i\gamma$ are pairwise distinct and their order does not depend on $\gamma$. So there is $h \ge 1$ such that $\beta_h + h\gamma$ is the strict minimum for all such $\gamma$, and
$$\nu(g(t) - g(c)) = \beta_h + h\,\nu(t - c) \quad \text{for each } c \in E^h \text{ with } \nu(t - c) \ge \gamma_1.$$

Step (b): the value at the center is too small. The value $\nu(g(t))$ is finite, because $t$ is transcendental over $E^h$. If $\beta_h + h\gamma' > \nu(g(t))$ for one $\gamma' \ge \gamma_1$ in $S$, then $\nu(g(c)) = \nu(g(t))$ for each $c$ in the ball of $\gamma'$, and the value of $g$ is fixed. This is false. So $\beta_h + h\gamma \le \nu(g(t))$ for all $\gamma \ge \gamma_1$ in $S$. The left side is strictly increasing in $\gamma$, and $S$ has no largest element, so the inequality is strict. Hence
$$\nu(g(c)) = \beta_h + h\,\nu(t - c) < \nu(g(t)) \quad \text{for each } c \in E^h \text{ with } \nu(t - c) \ge \gamma_1.$$

Step (c): from $E^h$ to $E$. For such $c$ we have $\nu(c) \ge \min(\nu(t), \gamma_1) =: \kappa$. Write $g = \sum_{j \le n}a_jX^j$. By density (Theorem 10.9.5) choose $a'_j \in E$ with $\nu(a_j - a'_j) > \nu(g(t)) + j\max(0, -\kappa)$, and put $g' = \sum_ja'_jX^j \in E[X]$. For each $c$ as above,
$$\nu((g - g')(c)) \ge \min_j\big(\nu(a_j - a'_j) + j\nu(c)\big) > \nu(g(t)) + \min_j j\big(\max(0, -\kappa) + \kappa\big) \ge \nu(g(t)).$$
So for each $c \in E$ with $\nu(t - c) \ge \gamma_1$ we get $\nu(g'(c)) = \nu(g(c)) = \beta_h + h\,\nu(t - c)$. In particular $g' \ne 0$. Let $\gamma \in \nu(t - E)$. Since $\nu(t - E) = S$ has no largest element, there are $c_1, c_2 \in E$ with $\max(\gamma, \gamma_1) \le \nu(t - c_1) < \nu(t - c_2)$. Since $h \ge 1$, $\nu(g'(c_1)) < \nu(g'(c_2))$. So the value of $g'$ is not constant on the ball of $\gamma$ over $E$, and the approximation type of $t$ over $E$ does not fix the value of $g' \in E[X]$. This is a contradiction.

(3) The direction "if" is clear, because $E[X] \subseteq E^h[X]$. Let $(c_\rho)$ be of transcendental type over $E$. By Lemma 10.3.7, part 3, $t$ is transcendental over $E$, so $t \notin E^h$, and part 1 gives $\nu(t - E^h) = \nu(t - E)$. By Lemma 10.3.8, part 1, the approximation type of $t$ over $E$ is transcendental, and $(\gamma_\rho)$ is cofinal in $\nu(t - E)$. By part 2 the approximation type over $E^h$ is transcendental. Let $f \in E^h[X]$. Its value is fixed on the ball over $E^h$ of some $\gamma \in \nu(t - E^h) = \nu(t - E)$. Eventually $\gamma_\rho \ge \gamma$, and then $c_\rho$ lies in this ball. So $\nu(f(c_\rho))$ is eventually constant. $\square$

So in rank one, "transcendental type over $E$" and "transcendental type over $E^h$" are the same condition. When the base grows by a transcendental element, the condition can fail: Proposition 10.7.4 gives an element of transcendental type over a field $K_0$ and of algebraic type over $K_0(t_1)$.

### Exercises

1. Show that $(f^{[i]})^{[j]} = \binom{i + j}{i}f^{[i + j]}$ and $(fg)^{[i]} = \sum_{j + l = i}f^{[j]}g^{[l]}$. Hint: expand $f(X + Y + Z)$ in two ways, and expand $(fg)(X + Y)$.
2. Let $p$ be a prime and $f = X^{p^2} + X^p$ over $\mathbb{F}_p$. Compute all Hasse derivatives of $f$. Which of them vanish? Compare with the usual derivatives.
3. Let $K = k(u)$ with the $u$-adic valuation, and $c_n = \sum_{j=0}^nu^j$. Show that $(c_n)$ is a pCs with the limit $1/(1 - u) \in K$, and that it is of algebraic type. Which polynomial has a value that is not eventually constant?
4. Let $K = k(u)$ with the $u$-adic valuation, and let $y \in k((u))$ be transcendental over $K$. Show that the distinct truncations of $y$ form a pCs in $K$ of transcendental type with the limit $y$. Hint: Remark 10.3.10, and $K$ is dense in $k((u))$.
5. In Lemma 10.3.7, show by an example that the index $h$ of part 2 need not be $n$. Hint: in characteristic $2$ take $f = X^2 + aX$ with a suitable $a$, as in Proposition 10.7.1.
6. Show that the strict inequality of Lemma 10.3.7, part 4, implies the equality $\nu(f(t)) = \nu(f(c_\rho))$ for $\rho \ge \rho_2(f)$ directly from the Taylor formula at $c_\rho$, without part 3.

### What this section does not prove

- It does not prove that a valued field of rank one is dense in its henselization. Section 10.9 proves this (Theorem 10.9.5), and Lemma 10.3.11 uses it from there.
- It does not prove that the approximation type of an element of algebraic type has a degree that is a power of $p$ over a henselian field ([KV, Proposition 6.5]). The step of algebraic type is not treated in this chapter.
- In the general case of part 2 of Lemma 10.3.8 it uses the axiom of choice. In rank one countable choice is enough. The proof of M($E(t)$) in Theorem 10.1.1 does not use part 2. The claim on the henselization uses part 2 only through the proof of Lemma 10.3.11, part 2, direction "only if", for the transcendence of $t$ over $E$. When Lemma 10.3.11, part 3, calls part 2, a pCs of transcendental type with the limit $t$ is given, and Lemma 10.3.7, part 3, gives this transcendence directly.

### Status

- Definitions 10.3.1, 10.3.3, 10.3.5 and 10.3.6 are standard ([Kap42], [KV, Section 5]).
- Lemmas 10.3.2 and 10.3.4 and Remark 10.3.10 are elementary. Lemma 10.3.7 is known ([Kap42]). Lemmas 10.3.8 and 10.3.9 are known in substance ([Kap42], [KV]). We prove them in full.
- Lemma 10.3.11 is a result of this project (Lemma 3.58.5). It uses the density of a field of rank one in its henselization, which Theorem 10.9.5 proves.
- The notions of a pCs, of a limit and of a pCs of transcendental type are in Lean for sequences indexed by $\mathbb{N}$ (`Singularity.IsPseudoCauchySeq`, `Singularity.IsPseudoLimit`, `Singularity.IsTranscendentalType`), and for families indexed by any totally ordered set $\Lambda$ (`Singularity.IsPseudoCauchyFamily`, `Singularity.IsPseudoLimitFamily`, `Singularity.IsTranscendentalTypeFamily`, PR #770). Lemma 10.3.2, part 3, and Lemma 10.3.7 are proved in Lean for a pCs indexed by $\mathbb{N}$ (PR #694). Lemma 10.3.8, part 3, in the situation of part 1, and Lemma 10.3.11, part 3, are proved in Lean for a pCs indexed by $\mathbb{N}$ (PR #730), and for a pCs indexed by any $\Lambda$ in rank one (PR #770). Lemma 10.3.4, parts 2 and 4 in the forms of Section 10.8, the ball claim and the claim on a limit in $E$ of Lemma 10.3.8, part 1, and the last sentence of Lemma 10.3.8, part 2, for a pCs with a limit, are proved in Lean (PR #770). Section 10.8 describes the Lean proofs. The other lemmas of this section, and the other parts of Lemmas 10.3.4, 10.3.8 and 10.3.11, are not in Lean.

### Notes and references

The pseudo Cauchy sequences go back to Ostrowski, and Kaplansky [Kap42] used them to study maximal fields. Lemma 10.3.7 is the lemma of Kaplansky on the values of a polynomial along a pCs, written with the Hasse derivatives, so that it holds in each characteristic. The approximation types are due to Kuhlmann. They describe the same thing as a pCs, without the choice of the elements.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Used: pseudo Cauchy sequences, their type, Lemma 10.3.7 and Lemma 10.3.8, part 3. We did not read [Kap42]. We follow the account in [KV].
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Section 5 for the approximation types, Lemmas 5.1 and 5.2, Theorem 6.1 and Corollary 6.2 for comparison.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Lemma 2.17, for comparison in Remark 10.3.10.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the henselization, and the density of a field of rank one in its henselization. Section 10.9 proves the density.
