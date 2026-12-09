---
title: The Frobenius map
nodes: [SG0V100301, SG0V100302, SG0V100303, SG0V100304]
sources: [Lan02, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Frobenius map

In characteristic $p$ the map $a \mapsto a^p$ is a ring homomorphism. On a finite field or an algebraically closed field it is a bijection, and nothing new happens. On a field such as $\mathbb F_p(t)$ it is not surjective, and the failure of surjectivity is the source of every phenomenon of this chapter: inseparable extensions, derivations that see the ground field, coefficient fields that cannot contain the ground field. This section sets up the language: perfect rings, the perfection, purely inseparable extensions and their exponent. The measure of the failure, the $p$-degree, comes in Section 3.2.

Throughout, a ring of characteristic $p$ is a commutative ring $A$ with $p \cdot 1 = 0$, where $p$ is a prime. For such a ring and a subset $S \subseteq A$ we write $S^p = \{s^p : s \in S\}$, so that $A^p$ is the image of the Frobenius map defined below.

### Perfect rings

The first question the Frobenius map answers is when every algebraic extension of a field is separable. The answer is Proposition 3.1.4(b): exactly when every element is a $p$-th power.

**Definition 3.1.1 (Frobenius, perfect).** Let $A$ be a ring of characteristic $p$. The *Frobenius* of $A$ is the map $F_A \colon A \to A$, $F_A(a) = a^p$. The ring $A$ is *perfect* if $F_A$ is bijective. For $e \ge 0$ we write $F_A^e$ for the $e$-fold composite, $F_A^e(a) = a^{p^e}$.

Node: SG0V100301 · Lean: none

A field $K$ of characteristic $p$ is perfect if and only if $K = K^p$, since $F_K$ is a ring map out of a field and hence injective. A finite field is perfect, because an injective map from a finite set to itself is bijective. An algebraically closed field is perfect, because $T^p - a$ has a root for every $a$. The perfection of Definition 3.1.2 gives perfect fields that are neither finite nor algebraically closed.

The basic non-example is $K = \mathbb F_p(t)$. Suppose $t = (f/g)^p$ with $f, g \in \mathbb F_p[t]$ and $g \ne 0$. Then $t g^p = f^p$. The degree in $t$ of the left side is $1 + p \deg g$ and that of the right side is $p \deg f$; these are different modulo $p$. So $t \notin K^p$ and $\mathbb F_p(t)$ is not perfect. The same argument shows $K^p = \mathbb F_p(t^p)$, a proper subfield over which $K$ has degree $p$. For a ring that is not reduced the Frobenius is not even injective: in $\mathbb F_p[x]/(x^p)$ the class of $x$ has $p$-th power zero.

### The perfection

Every field of characteristic $p$ embeds in a smallest perfect field. One adjoins all $p$-th roots, then all $p$-th roots of those, and so on.

**Definition 3.1.2 (perfection).** Let $A$ be a reduced ring of characteristic $p$. Its *perfection* is the direct limit
$$A^{\mathrm{perf}} = \varinjlim \big(A \xrightarrow{F_A} A \xrightarrow{F_A} A \xrightarrow{F_A} \cdots\big),$$
with the map $A \to A^{\mathrm{perf}}$ from the first term. For a field $K$ with algebraic closure $\overline K$ we identify $K^{\mathrm{perf}}$ with
$$K^{1/p^\infty} = \{\alpha \in \overline K : \alpha^{p^e} \in K \text{ for some } e \ge 0\} = \bigcup_{e \ge 0} K^{1/p^e},$$
where $K^{1/p^e} = \{\alpha \in \overline K : \alpha^{p^e} \in K\}$.

Node: SG0V100302 · Lean: none

The two descriptions agree for a field: the element $a$ in the $e$-th term of the limit corresponds to the unique $\alpha \in \overline K$ with $\alpha^{p^e} = a$, and the transition maps $a \mapsto a^p$ in the limit match the identity on $\overline K$, since the $p^{e+1}$-th root of $a^p$ is the $p^e$-th root of $a$. Uniqueness of roots holds because $F_{\overline K}$ is injective. Each $K^{1/p^e}$ is a field, being the image of the field $K$ under the inverse of the injective ring map $F^e_{\overline K}$ restricted to its image. For example
$$\mathbb F_p(t)^{\mathrm{perf}} = \bigcup_{e \ge 0} \mathbb F_p(t^{1/p^e}),$$
an increasing union of rational function fields. It is perfect and it is not finitely generated over $\mathbb F_p$.

The reducedness hypothesis is needed for $A \to A^{\mathrm{perf}}$ to be injective. The limit makes sense for every ring of characteristic $p$, but it kills nilpotents: an element $a$ with $a^{p^e} = 0$ goes to zero in the limit. For $A = \mathbb F_p[x]/(x^p)$ the limit is $\mathbb F_p$, and $A$ does not embed in it. For reduced $A$ the map is injective because $F_A$ is.

### Purely inseparable extensions

An algebraic extension is purely inseparable when every element becomes a member of the base field after enough applications of Frobenius. The number of applications needed is a measure of the size of the extension that is different from the degree.

**Definition 3.1.3 (purely inseparable, exponent).** An algebraic extension $L/K$ of fields of characteristic $p$ is *purely inseparable* if for every $\alpha \in L$ there is $e \ge 0$ with $\alpha^{p^e} \in K$. Its *exponent* is the least $e \ge 0$ with $L^{p^e} \subseteq K$, if such an $e$ exists, and is infinite otherwise.

Node: SG0V100303 · Lean: none

For example $\mathbb F_p(t^{1/p^2})/\mathbb F_p(t)$ is purely inseparable of exponent $2$. Every element is a rational function of $s = t^{1/p^2}$, and its $p^2$-th power is the same rational function, with coefficients raised to the $p^2$-th power (which does not change them), evaluated at $s^{p^2} = t$. The exponent is not $1$, since $s^p = t^{1/p} \notin \mathbb F_p(t)$ by the degree argument after Definition 3.1.1 applied to the field $\mathbb F_p(t^{1/p})$. The extension $K^{\mathrm{perf}}/K$ for $K = \mathbb F_p(t)$ is purely inseparable of infinite exponent, since $t^{1/p^e}$ has $(t^{1/p^e})^{p^{e-1}} = t^{1/p} \notin K$. A separable extension of degree greater than $1$, such as $\mathbb F_{p^2}/\mathbb F_p$, is not purely inseparable: a purely inseparable element $\alpha$ is the only root of its minimal polynomial (shown in the proof of Proposition 3.1.4(d)), so a separable one lies in $K$.

**Proposition 3.1.4 (basic properties of Frobenius).** Let $A$ be a ring of characteristic $p$ and $K$ a field of characteristic $p$.

(a) $F_A$ is a ring homomorphism, and it is injective if and only if $A$ is reduced.

(b) $K$ is perfect if and only if every algebraic extension of $K$ is separable. If $a \in K \setminus K^p$, then $T^p - a$ is irreducible over $K$.

(c) $K^{\mathrm{perf}}$ is perfect and purely inseparable over $K$. Every ring homomorphism $\varphi \colon K \to L$ to a perfect field $L$ extends uniquely to a ring homomorphism $K^{\mathrm{perf}} \to L$.

(d) Let $L/K$ be purely inseparable and $\alpha \in L$. The minimal polynomial of $\alpha$ over $K$ is $T^{p^f} - \alpha^{p^f}$, where $f$ is the least integer with $\alpha^{p^f} \in K$. A finite purely inseparable extension has degree a power of $p$. If $L/K$ is finite and purely inseparable of exponent at most $1$, and $\alpha_1, \dots, \alpha_m$ is a generating set of $L/K$ that is minimal for inclusion, then $[L:K] = p^m$.

Node: SG0V100304 · Lean: in parts, below

Lean: in part (a), $F_A$ is the ring homomorphism `frobenius` of Mathlib, and it is injective if and only if $A$ is reduced by `Singularity.Algebra.injective_frobenius_iff_isReduced`. The rest of the proposition but one claim is in Mathlib. In part (b), $K = K^p$ makes every irreducible polynomial separable by `PerfectRing.toPerfectField`, the converse is `PerfectField.toPerfectRing`, every algebraic extension of a perfect field is separable by `Algebra.IsAlgebraic.isSeparable_of_perfectField`, $K$ is perfect if its algebraic closure is separable over $K$ by `perfectField_iff_isSeparable_algebraicClosure`, and $T^p - a$ is irreducible by `X_pow_sub_C_irreducible_of_prime`. In part (c), $K^{\mathrm{perf}}$ is perfect by `perfectClosure.perfectRing` and purely inseparable over $K$ by `perfectClosure.isPurelyInseparable`, and the unique extension is `PerfectRing.liftEquiv`, a bijection whose inverse is restriction to $K$. In part (d), the minimal polynomial is `IsPurelyInseparable.minpoly_eq'`, its constant is $\alpha^{p^f}$ by `IsPurelyInseparable.algebraMap_elemReduct_eq'`, $f$ is the least such integer by `IsPurelyInseparable.elemExponent_le_of_pow_mem'`, and the degree is a power of $p$ by `IsPurelyInseparable.finrank_eq_pow`. The last claim of part (d), $[L:K] = p^m$ for a minimal generating set, is `Singularity.finrank_eq_pow_card_of_minimal`, from `Singularity.finrank_adjoin_finset_eq_pow_card`.

*Proof.* (a) For $a, b \in A$ the binomial theorem gives $(a + b)^p = a^p + b^p + \sum_{0 < i < p}\binom{p}{i}a^ib^{p-i}$, and $p$ divides $\binom{p}{i} = p!/(i!(p-i)!)$ for $0 < i < p$, because $p$ divides the numerator and not the denominator. So $F_A$ is additive; it is multiplicative and sends $1$ to $1$. Its kernel is $\{a : a^p = 0\}$. If $A$ is reduced this is zero. Conversely, if $F_A$ is injective and $a^n = 0$ with $n \ge 1$, choose $e$ with $p^e \ge n$; then $F_A^e(a) = a^{p^e} = 0$, and injectivity of $F_A^e$ gives $a = 0$.

(b) Suppose $K$ is perfect and let $g \in K[T]$ be irreducible and inseparable, that is, with a repeated root in $\overline K$. Then $g$ and $g'$ have a common factor of positive degree, and since $g$ is irreducible, $g$ divides $g'$; as $\deg g' < \deg g$, this forces $g' = 0$. In characteristic $p$ this means $g = \sum_i c_iT^{pi}$. Write $c_i = d_i^p$ with $d_i \in K$, which is possible because $K = K^p$. Then $g = (\sum_i d_iT^i)^p$ by part (a) applied to $K[T]$, so $g$ is not irreducible, a contradiction. Hence every irreducible polynomial over $K$ is separable, and every algebraic extension of $K$ is separable.

Conversely, let $a \in K \setminus K^p$ and let $\alpha \in \overline K$ with $\alpha^p = a$. Then $T^p - a = (T - \alpha)^p$ in $\overline K[T]$. A monic factor of $T^p - a$ in $K[T]$ of degree $j$ with $0 < j < p$ is $(T - \alpha)^j$, whose coefficient of $T^{j-1}$ is $-j\alpha$. Since $j$ is invertible in $K$, this would give $\alpha \in K$ and $a = \alpha^p \in K^p$, which is false. So $T^p - a$ is irreducible, it is the minimal polynomial of $\alpha$, and it has the repeated root $\alpha$. Thus $K(\alpha)/K$ is an algebraic extension that is not separable. This proves both statements of (b).

(c) Let $\alpha \in K^{1/p^\infty}$, say $\alpha^{p^e} \in K$. Its $p$-th root $\beta \in \overline K$ satisfies $\beta^{p^{e+1}} \in K$, so $\beta \in K^{1/p^\infty}$ and $\alpha = \beta^p$. Hence $K^{\mathrm{perf}}$ is perfect, and it is purely inseparable over $K$ by its definition. Let $\varphi \colon K \to L$ be a ring map into a perfect field. Since $F_L$ is bijective, $F_L^e$ is a ring automorphism of $L$ for every $e$. For $\alpha \in K^{1/p^e}$ put $\tilde\varphi(\alpha) = F_L^{-e}(\varphi(\alpha^{p^e}))$. This does not depend on $e$: replacing $e$ by $e + 1$ gives $F_L^{-e-1}(\varphi(\alpha^{p^e})^p) = F_L^{-e}(\varphi(\alpha^{p^e}))$. On the field $K^{1/p^e}$ the map $\tilde\varphi$ is the composite of the ring maps $\alpha \mapsto \alpha^{p^e}$, $\varphi$ and $F_L^{-e}$, so it is a ring map, and these maps are compatible as $e$ grows. Thus $\tilde\varphi$ is a ring map on $K^{\mathrm{perf}}$ extending $\varphi$. If $\psi$ is another extension, then $\psi(\alpha)^{p^e} = \varphi(\alpha^{p^e}) = \tilde\varphi(\alpha)^{p^e}$, and injectivity of $F_L^e$ gives $\psi(\alpha) = \tilde\varphi(\alpha)$.

(d) Let $\alpha \in L$ and let $e$ be such that $a = \alpha^{p^e} \in K$. In $\overline K[T]$ we have $T^{p^e} - a = (T - \alpha)^{p^e}$, and the minimal polynomial $g$ of $\alpha$ divides it, so $g = (T - \alpha)^j$ for some $j \ge 1$. Write $j = p^fm$ with $p \nmid m$. Then $g = (T^{p^f} - \alpha^{p^f})^m$ by (a), and the coefficient of $T^{p^f(m-1)}$ in $g$ is $-m\alpha^{p^f}$. It lies in $K$ and $m$ is invertible, so $\alpha^{p^f} \in K$. Then $T^{p^f} - \alpha^{p^f} \in K[T]$ has $\alpha$ as a root, so $g$ divides it, and comparing degrees gives $m = 1$. So $g = T^{p^f} - \alpha^{p^f}$, and $f$ is the least integer with $\alpha^{p^f} \in K$, because $\deg g = p^f$ is the least degree of a polynomial over $K$ with root $\alpha$. In particular $\alpha$ is the only root of $g$.

If $L = K(\alpha_1, \dots, \alpha_r)$ is finite and purely inseparable, then each $\alpha_i$ is purely inseparable over $K_{i-1} = K(\alpha_1, \dots, \alpha_{i-1})$, so $[K_i : K_{i-1}]$ is a power of $p$ by what we have shown, and so is the product $[L:K]$.

Finally let $L^p \subseteq K$ and let $\alpha_1, \dots, \alpha_m$ be a minimal generating set. For each $i$ we have $\alpha_i \notin K_{i-1}$, since otherwise $\alpha_i$ could be left out. The minimal polynomial of $\alpha_i$ over $K_{i-1}$ has degree a power of $p$ greater than $1$ and divides $T^p - \alpha_i^p \in K_{i-1}[T]$, so it has degree $p$. Hence $[L:K] = \prod_i [K_i : K_{i-1}] = p^m$. $\square$

Part (d) shows that the size of a minimal generating set of an extension of exponent $1$ does not depend on the set, since it is $\log_p[L:K]$. Section 3.2 builds the theory of $p$-bases on this observation.

### An extension with no primitive element

The theorem of the primitive element says that a finite separable extension is generated by one element. In characteristic $p$ this fails as soon as the base field is imperfect enough, and the counterexample is the smallest one can write down.

**Example 3.1.5 (no primitive element).** Let $K = \mathbb F_p(s, t)$ with $s, t$ independent variables, and $L = K(s^{1/p}, t^{1/p})$. Put $u = s^{1/p}$ and $w = t^{1/p}$. Then $L = \mathbb F_p(u, w)$ is a rational function field in two variables and $K = \mathbb F_p(u^p, w^p)$.

*The degree.* We check that $u, w$ is a minimal generating set of $L/K$. First, $u \notin K(w) = \mathbb F_p(u^p, w)$. Suppose $u = f/g$ with $f, g$ polynomials in $u^p$ and $w$ over $\mathbb F_p$, $g \ne 0$. View $ug$ and $f$ as polynomials in $u$ with coefficients in $\mathbb F_p[w]$. Every exponent of $u$ that occurs in $f$ is divisible by $p$, and every exponent that occurs in $ug$ is congruent to $1$ modulo $p$, and $ug \ne 0$. So $ug \ne f$, a contradiction. By symmetry $w \notin K(u)$. Since $L^p = \mathbb F_p(u^p, w^p) = K$, the extension has exponent $1$, and Proposition 3.1.4(d) gives $[L:K] = p^2$.

*No primitive element.* Every $\alpha \in L$ satisfies $\alpha^p \in L^p = K$, so $\alpha$ is a root of $T^p - \alpha^p \in K[T]$ and $[K(\alpha) : K] \le p < p^2$. No single element generates $L$.

*Infinitely many intermediate fields.* For $c \in K$ put $\alpha_c = u + cw$. If $c \ne d$ and $K(\alpha_c) = K(\alpha_d)$, then $(c - d)w = \alpha_c - \alpha_d$ lies in this field, so $w$ and then $u = \alpha_c - cw$ do, and the field is $L$, which has degree $p^2$, a contradiction. So the fields $K(\alpha_c)$, $c \in K$, are pairwise distinct, and there are infinitely many intermediate fields. This is the reason the primitive element theorem fails: [a finite extension has a primitive element if and only if it has finitely many intermediate fields]{.unproved latex-cmd="hbwarn"} [Lan02, Chapter V, Theorem 4.6].

*The perfection.* The field $M = \mathbb F_p(t)^{\mathrm{perf}}$ is perfect, so it has $[M : M^p] = 1$, while $[\mathbb F_p(t) : \mathbb F_p(t)^p] = p$. In the language of Section 3.2, passing to the perfection lowers the $p$-degree from $1$ to $0$. The price is finite generation: $M$ is not finitely generated over $\mathbb F_p$, or over any subfield over which $\mathbb F_p(t)$ is finitely generated. The book never replaces a ground field by its perfection; Example 3.3.9 shows that regularity is not preserved by such a replacement.
