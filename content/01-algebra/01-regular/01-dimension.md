---
title: Dimension and the cotangent space
nodes: []
sources: [AM69, Mat, Stacks, Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension and the cotangent space

Let $(R, \mathfrak{m}, \kappa)$ be a Noetherian local ring. There are two numbers that measure the size of $R$ near its closed point. The first number is the Krull dimension $\dim R$. It is defined by chains of prime ideals, so it is a global property of the ring. The second number is the least number of generators of $\mathfrak{m}$. It is defined by linear algebra over $\kappa$, so it is easy to compute. A regular local ring is a ring where the two numbers are equal. In this section we compare them.

*Why two numbers.* A resolution replaces a variety by a variety whose local rings are regular (Volume 0, Definition 2.1.5). So we need a test of regularity at a point that we can compute. The dimension of the local ring is hard to compute from its definition, because it uses all chains of prime ideals. The embedding dimension is a dimension of a vector space, and we compute it from the equations of the variety. The dimension theorem below gives the inequality $\dim R \le \operatorname{edim} R$, and Section 1.2 calls $R$ regular when equality holds. The difference $\operatorname{edim} R - \dim R$ is the first measure of how far a point is from being regular. Section 1.7 computes it with the Jacobian matrix, Chapter 3 refines it with the Hilbert-Samuel function, and Lemma 1.1.5 is the tool that Sections 1.2 and 1.5 use for hypersurfaces and for induction on the dimension.

### The cotangent space

The $R$-module $\mathfrak{m}/\mathfrak{m}^2$ is killed by $\mathfrak{m}$, so it is a vector space over $\kappa$. It is the *cotangent space* of $R$. Its dimension is the *embedding dimension* of $R$, and we write $\operatorname{edim} R = \dim_\kappa \mathfrak{m}/\mathfrak{m}^2$. When $R$ is the local ring of a point $x$ of a variety over an algebraically closed field $k = \kappa$, the dual vector space $(\mathfrak{m}/\mathfrak{m}^2)^\vee$ is the Zariski tangent space of the variety at $x$.

**Lemma 1.1.1 (Nakayama).** Let $(R, \mathfrak{m}, \kappa)$ be a Noetherian local ring, and let $x_1, \dots, x_n \in \mathfrak{m}$. Then $x_1, \dots, x_n$ generate $\mathfrak{m}$ if and only if their classes span $\mathfrak{m}/\mathfrak{m}^2$. In particular, $\mu(\mathfrak{m}) = \operatorname{edim} R$.

Lean: `IsLocalRing.spanFinrank_maximalIdeal_eq_finrank_cotangentSpace` (in Mathlib)

*Proof.* If the $x_i$ generate $\mathfrak{m}$, then their classes span $\mathfrak{m}/\mathfrak{m}^2$. Conversely, assume that the classes span $\mathfrak{m}/\mathfrak{m}^2$, and let $N = (x_1, \dots, x_n)$. Then $N + \mathfrak{m}^2 = \mathfrak{m}$, so the finitely generated module $M = \mathfrak{m}/N$ satisfies $\mathfrak{m} M = M$. By Nakayama's lemma [AM69, Proposition 2.6], $M = 0$, that is, $N = \mathfrak{m}$. This is [AM69, Proposition 2.8] for the module $\mathfrak{m}$.

For the last claim, a basis of $\mathfrak{m}/\mathfrak{m}^2$ lifts to a set of $\operatorname{edim} R$ generators of $\mathfrak{m}$, so $\mu(\mathfrak{m}) \le \operatorname{edim} R$. A set of generators of $\mathfrak{m}$ spans $\mathfrak{m}/\mathfrak{m}^2$, so $\operatorname{edim} R \le \mu(\mathfrak{m})$. $\square$

### The dimension theorem

The main theorem of the dimension theory of Noetherian local rings compares $\dim R$ with the number of generators of an ideal that is primary to $\mathfrak{m}$. Recall that an ideal $I$ is $\mathfrak{m}$-primary when $\mathfrak{m}^n \subseteq I \subseteq \mathfrak{m}$ for some $n$, or, in an equivalent form, when $\mathfrak{m}$ is the only prime ideal that contains $I$.

**Theorem 1.1.2 (dimension theorem).** Let $(R, \mathfrak{m})$ be a Noetherian local ring. Then $\dim R$ is finite, and it is equal to the least number $\delta(R)$ of generators of an $\mathfrak{m}$-primary ideal of $R$.

Lean: `Singularity.Algebra.dimension_theorem`

We do not prove this theorem here. The proof compares $\dim R$ and $\delta(R)$ with the degree of the Hilbert-Samuel polynomial of $R$. See [AM69, Theorem 11.14] or [Mat, Theorem 13.4]. Chapter 3 of this volume treats the Hilbert-Samuel polynomial. Mathlib has the two inequalities that we use below, and we give their Lean names.

**Corollary 1.1.3.** Let $(R, \mathfrak{m}, \kappa)$ be a Noetherian local ring. Then $\dim R \le \mu(\mathfrak{m}) = \operatorname{edim} R$.

Lean: `ringKrullDim_le_spanFinrank_maximalIdeal` (in Mathlib)

*Proof.* The ideal $\mathfrak{m}$ is $\mathfrak{m}$-primary. Thus $\dim R = \delta(R) \le \mu(\mathfrak{m})$, and $\mu(\mathfrak{m}) = \operatorname{edim} R$ by Lemma 1.1.1. $\square$

This is [AM69, Corollary 11.15]. The inequality can be strict. Section 1.2 has examples.

**Lemma 1.1.4.** Let $(R, \mathfrak{m})$ be a Noetherian local ring and let $x \in \mathfrak{m}$. Then $\dim R \le \dim R/(x) + 1$.

Lean: `ringKrullDim_le_ringKrullDim_quotient_add_spanFinrank` (in Mathlib)

*Proof.* The ring $\bar{R} = R/(x)$ is a Noetherian local ring with the maximal ideal $\bar{\mathfrak{m}} = \mathfrak{m}/(x)$. Let $d = \dim \bar{R}$. By Theorem 1.1.2 there are $y_1, \dots, y_d \in \mathfrak{m}$ whose classes generate an $\bar{\mathfrak{m}}$-primary ideal of $\bar{R}$. Let $I = (x, y_1, \dots, y_d) \subseteq R$. A prime ideal $\mathfrak{p}$ of $R$ that contains $I$ contains $x$, so $\mathfrak{p}/(x)$ is a prime ideal of $\bar{R}$ that contains the classes of the $y_i$. Thus $\mathfrak{p}/(x) = \bar{\mathfrak{m}}$ and $\mathfrak{p} = \mathfrak{m}$. So $I$ is $\mathfrak{m}$-primary, and it has $d + 1$ generators. By Theorem 1.1.2, $\dim R = \delta(R) \le d + 1$. $\square$

The Mathlib lemma is more general: for an ideal $I$ in the Jacobson radical of a Noetherian ring $R$, it gives $\dim R \le \dim R/I + \mu(I)$. Lemma 1.1.4 is the case $I = (x)$. When $x$ is not a zero divisor, the inequality is an equality [AM69, Corollary 11.18]. Mathlib has this equality as `ringKrullDim_quotient_span_singleton_succ_eq_ringKrullDim_of_mem_nonZeroDivisors`.

### The embedding dimension of a quotient

The embedding dimension behaves more simply than the dimension under the quotient by one element. The behaviour depends only on whether the element is in $\mathfrak{m}^2$.

**Lemma 1.1.5.** Let $(R, \mathfrak{m}, \kappa)$ be a Noetherian local ring, let $x \in \mathfrak{m}$, and let $\bar{R} = R/(x)$. Then
$$\operatorname{edim} \bar{R} = \begin{cases} \operatorname{edim} R - 1 & \text{if } x \notin \mathfrak{m}^2, \\ \operatorname{edim} R & \text{if } x \in \mathfrak{m}^2. \end{cases}$$

Lean: `Singularity.Algebra.spanFinrank_maximalIdeal_quotient_add_one_le`, `Singularity.Algebra.spanFinrank_maximalIdeal_le_spanFinrank_maximalIdeal_quotient_add_one`

*Proof.* The maximal ideal of $\bar{R}$ is $\bar{\mathfrak{m}} = \mathfrak{m}/(x)$, and its square is $\bar{\mathfrak{m}}^2 = (\mathfrak{m}^2 + (x))/(x)$. Thus
$$\bar{\mathfrak{m}}/\bar{\mathfrak{m}}^2 \cong \mathfrak{m}/(\mathfrak{m}^2 + (x)).$$
This is the quotient of the vector space $\mathfrak{m}/\mathfrak{m}^2$ by the subspace that the class $\bar{x}$ of $x$ spans. That subspace has dimension 1 if $\bar{x} \ne 0$, that is, if $x \notin \mathfrak{m}^2$, and dimension 0 otherwise. $\square$

The Lean proof does not use the cotangent spaces. It proves the two inequalities $\mu(\bar{\mathfrak{m}}) + 1 \le \mu(\mathfrak{m})$ for $x \in \mathfrak{m} \setminus \mathfrak{m}^2$ and $\mu(\mathfrak{m}) \le \mu(\bar{\mathfrak{m}}) + 1$ for each $x \in \mathfrak{m}$ with sets of generators. For the first inequality, write $\mathfrak{m} = (s_1, \dots, s_n)$ with $n = \mu(\mathfrak{m})$, and $x = \sum f_i s_i$. Not all $f_i$ are in $\mathfrak{m}$, since $x \notin \mathfrak{m}^2$. If $f_{i_0}$ is a unit, then $x$ can replace $s_{i_0}$, and the images of the other $n - 1$ elements generate $\bar{\mathfrak{m}}$. For the second inequality, lift a set of generators of $\bar{\mathfrak{m}}$ to $\mathfrak{m}$ and add $x$. Together, the two inequalities give the case $x \notin \mathfrak{m}^2$ of Lemma 1.1.5. For $x \in \mathfrak{m}^2$, the Lean result `Singularity.Algebra.spanFinrank_maximalIdeal_le_of_le_sq`, with $I = (x)$, gives $\mu(\mathfrak{m}) \le \mu(\bar{\mathfrak{m}})$. The reverse inequality holds because the images of a set of generators of $\mathfrak{m}$ generate $\bar{\mathfrak{m}}$.

### The Lean proof

The file `Singularity/Algebra/Regular.lean` of `tamnd/singularity-lean` has the two inequalities of Lemma 1.1.5. Mathlib writes $\mu(I)$ as `I.spanFinrank` and $\dim R$ as `ringKrullDim R`. The dimension is an element of $\mathbb{N} \cup \{\pm\infty\}$, so that the dimension of the zero ring is $-\infty$ and the dimension of a ring with infinite chains is $+\infty$. For a Noetherian local ring the dimension is a natural number. The lemma `Singularity.Algebra.exists_ringKrullDim_eq_natCast` gives this number, and the proofs then work in $\mathbb{N}$ with the tactic `omega`.

The proofs of this section and of Sections 1.2 and 1.3 are adapted from the file `Hironaka/Algebra/Local/Regular.lean` of the Lean proof of Hironaka's theorem [HirLean], under its Apache 2.0 licence. The header of the Lean file gives the attribution.

### Notes and references

The dimension theorem is due to Krull and Chevalley. Atiyah and Macdonald [AM69, Chapter 11] prove it with the Hilbert-Samuel polynomial, and Matsumura [Mat, Section 13] proves it with systems of parameters. Theorem 1.1.2 contains Krull's principal ideal theorem: a minimal prime over a principal ideal has height at most 1. To see this, apply the theorem to the localization at the prime. The Stacks project has the same results in the chapter on commutative algebra. Nakayama's lemma is [Stacks, Tag 00DV], and the dimension theorem, with the degree of the Hilbert function as a third number, is [Stacks, Tag 00KQ].

### Worked examples

The next two examples compute the two numbers of this section for some rings of plane curves. In each case $k$ is a field, $A = k[x, y]$, $\mathfrak{n} = (x, y)$ and $S = A_\mathfrak{n}$ is the local ring of the plane at the origin, with maximal ideal $\mathfrak{m} = \mathfrak{n}S$. Each element $s \in A \setminus \mathfrak{n}$ is a unit in $A/\mathfrak{n}^2$, because $A/\mathfrak{n}^2$ is a local ring with maximal ideal $\mathfrak{n}/\mathfrak{n}^2$. Thus $S/\mathfrak{m}^2 = A/\mathfrak{n}^2$, and for an ideal $J \subseteq \mathfrak{n}$ of $A$ the cotangent space of $S/JS$ is
$$\mathfrak{n}/(\mathfrak{n}^2 + J).$$
The classes of $x$ and $y$ are a basis of $\mathfrak{n}/\mathfrak{n}^2$, because $\mathfrak{n}^2$ is spanned over $k$ by the monomials of degree at least 2.

**Example 1.1.6 (dimension and embedding dimension of three plane curves).** We compute $\dim$ and $\operatorname{edim}$ for three quotients $R = S/(f)$.

*The plane itself.* By the formula above with $J = 0$, $\operatorname{edim} S = 2$. The chain $0 \subsetneq (x) \subsetneq (x, y)$ of prime ideals of $S$ gives $\dim S \ge 2$, and Corollary 1.1.3 gives $\dim S \le 2$. Thus $\dim S = \operatorname{edim} S = 2$.

*The cusp* $f = y^2 - x^3$. The polynomial $f$ is in $\mathfrak{n}^2$, so $\mathfrak{n}^2 + (f) = \mathfrak{n}^2$ and $\operatorname{edim} R = 2$. This is also Lemma 1.1.5, case $f \in \mathfrak{m}^2$. The ring $S$ is a domain and $f \ne 0$, so $f$ is not a zero divisor, and $\dim R = \dim S - 1 = 1$ [AM69, Corollary 11.18]. Thus $\dim R = 1 < 2 = \operatorname{edim} R$.

*The parabola* $f = y - x^2$. Here $f \equiv y$ modulo $\mathfrak{n}^2$, so $\mathfrak{n}/(\mathfrak{n}^2 + (f))$ is spanned by the class of $x$, and it is not $0$ because $x \notin \mathfrak{n}^2 + (f)$: each element of $\mathfrak{n}^2 + (f)$ is $g + h(y - x^2)$ with $g \in \mathfrak{n}^2$, and its coefficient of $x$ is $0$. Thus $\operatorname{edim} R = 1$, as Lemma 1.1.5 says for $f \notin \mathfrak{m}^2$. As for the cusp, $\dim R = 1$. In fact $R \cong k[x]_{(x)}$, by the map $y \mapsto x^2$.

**Example 1.1.7 (the inequality of Lemma 1.1.4).** Let $R = S/(xy)$, the local ring of the two coordinate axes at the origin, and write $x, y$ for the classes in $R$. The minimal prime ideals of $R$ are $(x)$ and $(y)$, because a prime ideal that contains $xy$ contains $x$ or $y$. The quotients are $R/(x) \cong k[y]_{(y)}$ and $R/(y) \cong k[x]_{(x)}$, and each of them has dimension 1. Each chain of prime ideals of $R$ starts at a prime that contains $(x)$ or $(y)$, so $\dim R = 1$. Also $xy \in \mathfrak{n}^2$, so $\operatorname{edim} R = 2$.

Now we take quotients by one element. For the element $x$, the ring $R/(x) \cong k[y]_{(y)}$ has dimension 1, so $\dim R = 1 < \dim R/(x) + 1 = 2$. The inequality of Lemma 1.1.4 is strict here, and $x$ is a zero divisor of $R$, since $x \cdot y = 0$ and $y \ne 0$. For the element $x + y$, we have
$$R/(x + y) \cong k[x]_{(x)}/(x \cdot (-x)) = k[x]_{(x)}/(x^2),$$
with the substitution $y = -x$. This ring has only the prime ideal $(x)$, so its dimension is $0$, and $\dim R = 1 = \dim R/(x + y) + 1$. The element $x + y$ is not a zero divisor of $R$. Indeed, $S$ is a unique factorization domain and $x$, $y$ are prime elements that do not divide each other, so $(x) \cap (y) = (xy)$ in $S$. Thus the map $R \to S/(x) \times S/(y) \cong k[y]_{(y)} \times k[x]_{(x)}$ is injective. It sends $x + y$ to $(y, x)$, and both entries are nonzero elements of domains. So $(x + y) r = 0$ forces both entries of the image of $r$ to be $0$, and $r = 0$. In both cases $x, x + y \notin \mathfrak{m}^2$, and Lemma 1.1.5 gives $\operatorname{edim} R/(x) = \operatorname{edim} R/(x + y) = 1$. Thus $R/(x)$ is regular and $R/(x+y)$ is not, in the sense of Section 1.2.

### Exercises

1. Let $(R, \mathfrak{m}, \kappa)$ be a Noetherian local ring. Show that $\operatorname{edim} R = 0$ if and only if $R$ is a field. Hint: use Lemma 1.1.1 to show that $\mathfrak{m} = 0$.
2. Let $k$ be a field and let $R$ be the local ring of $A = k[x, y, z]/(xy - z^2)$ at the ideal $(x, y, z)$. Show that $\operatorname{edim} R = 3$ and $\dim R = 2$. Hint: follow Example 1.1.6 with three variables. The polynomial $xy - z^2$ is in $(x, y, z)^2$, and it is not a zero divisor in the local ring of $\mathbb{A}^3_k$ at the origin.
3. Let $k$ be a field, let $A = k[t^3, t^4, t^5] \subseteq k[t]$ and let $\mathfrak{p} = (t^3, t^4, t^5)A$. Show that $\operatorname{edim} A_\mathfrak{p} = 3$ and $\dim A_\mathfrak{p} = 1$. Hint: $A$ contains $t^b$ for each $b \ge 3$, so $\mathfrak{p}^2$ is spanned by the monomials $t^b$ with $b \ge 6$. For the dimension, $k[t]$ is integral over $A$, so $\dim A = \dim k[t] = 1$ [AM69, Corollary 5.9 and Theorem 5.11].
4. Let $(R, \mathfrak{m})$ be a Noetherian local ring of dimension $d \ge 1$, and let $x_1, \dots, x_d$ generate an $\mathfrak{m}$-primary ideal. Show that $\dim R/(x_1) = d - 1$. Hint: Lemma 1.1.4 gives $\dim R/(x_1) \ge d - 1$. The classes of $x_2, \dots, x_d$ generate an ideal of $R/(x_1)$ that is primary to the maximal ideal, so Theorem 1.1.2 gives $\dim R/(x_1) \le d - 1$.
