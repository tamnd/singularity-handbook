---
title: Exercises
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Hints and solutions are in Appendix C.

**Exercise 3.8.1 (check).** Show that a finite field is perfect, and more generally that every algebraic extension of $\mathbb F_p$ is perfect.

*Hint.* Frobenius is injective, and an injective map from a finite set to itself is bijective. An element of an algebraic extension of $\mathbb F_p$ lies in a finite subfield.

**Exercise 3.8.2 (computation).** Let $K = \mathbb F_p(s, t)$ and $L = K(s^{1/p}, t^{1/p^2})$. Show that $L/K$ is purely inseparable, and compute its exponent and its degree.

*Hint.* With $u = s^{1/p}$ and $w = t^{1/p^2}$, the field $L = \mathbb F_p(u, w)$ is a rational function field in two variables and $K = \mathbb F_p(u^p, w^{p^2})$. Use Theorem 3.2.3(c) for the degree. The exponent is $2$ and the degree is $p^3$.

**Exercise 3.8.3 (check).** Let $K$ be a field of characteristic $p$, let $E$ be a field with $K^p \subseteq E \subseteq K$, and let $a, b \in K$. Show that if $a \in E(b) \setminus E$, then $b \in E(a)$. Deduce that $S \mapsto K^p(S)$ has the exchange property: if $a \in K^p(S \cup \{b\}) \setminus K^p(S)$, then $b \in K^p(S \cup \{a\})$.

*Hint.* The degree $[E(c) : E]$ is $1$ or $p$ for every $c \in K$, by Step 1 of the proof of Theorem 3.2.3.

**Exercise 3.8.4 (computation).** Let $p = 2$, $k = \mathbb F_2(t)$ and let $K$ be the function field of $y^2 = x^3 + t$ over $k$. Show that $\{x, y\}$ and $\{t, y\}$ are $2$-bases of $K$ and that $\{t, x\}$ is not. Is $K/k$ separable?

*Hint.* As in Example 3.2.8, $K = \mathbb F_2(x, y)$ with $t = y^2 + x^3$. Compute $K^2(t, y)$ and $K^2(t, x) = K^2(x)$. Separability follows from Theorem 3.2.7, since $\{t\}$ extends to the $2$-basis $\{t, y\}$.

**Exercise 3.8.5 (check).** Show that $\mathbb F_p(t_1, t_2, \dots)$, in countably many variables, is not F-finite.

*Hint.* By Theorem 3.2.4(a), each finite set $\{t_1, \dots, t_r\}$ is $p$-independent, so $[K : K^p] \ge p^r$ for every $r$.

**Exercise 3.8.6 (computation).** Let $k = \mathbb F_p(t)$. Show that $y^p - x^p - t$ is irreducible in $k[x, y]$ and that the fraction field $K$ of $k[x, y]/(y^p - x^p - t)$ is not separable over $k$.

*Hint.* With $z = y - x$ the polynomial is $z^p - t \in k(x)[z]$, and $t \notin k(x)^p$ by Theorem 3.2.4(a); use Proposition 3.1.4(b). In $K$, $t = z^p$ lies in $K^p$; use Theorem 3.2.7.

**Exercise 3.8.7 (check).** Let $K$ be a field of characteristic $p$. Show that every additive derivation $D \colon K \to M$ vanishes on $K^p$, that every derivation of a perfect field is zero, and that $\Omega_K = 0$ when $K$ is perfect.

*Hint.* $D(a^p) = pa^{p-1}Da$.

**Exercise 3.8.8 (computation).** On $K = \mathbb F_p(t)$ with $p$-basis $\{t\}$, compute $T(t^{-p-1})$ and show that $D^{(m)}(t^{-p-1}) = (-1)^m(\lfloor m/p\rfloor + 1)\,t^{-p-1-m}$ for $m \ge 0$. Verify the group law $D^{(1)}D^{(p)} = (p + 1)D^{(p+1)}$ of Theorem 3.3.5(b) on $t^{-p-1}$ and on $t^{p+1}$.

*Hint.* $T(t^{-p-1}) = (t^p + X^p)^{-1}(t + X)^{-1}$; expand both factors as geometric series, as in Example 3.3.10, and use that $(-1)^{p-1} = 1$ in $\mathbb F_p$ for every $p$.

**Exercise 3.8.9 (check).** Let $K$ be a field of characteristic $p$ with finite $p$-basis, and let $\theta \colon K \to K[[T]]$ be a ring map with $\theta(f) \equiv f \pmod T$ for all $f$. Show that $\theta(c) = c$ for every $c$ in the subfield $\bigcap_{e \ge 1}K^{p^e}$, which is the largest perfect subfield of $K$. For $K = \mathbb F_p(t)$, give a $\theta$ with $\theta(t) \ne t$, and conclude that Theorem 3.3.5(d) fails for the imperfect subfield $k = K$.

*Hint.* For $c = d^{p^e}$ we get $\theta(c) \equiv c \pmod{T^{p^e}}$. For the second part use Theorem 3.3.5(c) with $P_t = t + T$.

**Exercise 3.8.10 (computation).** Let $p$ be odd, $k = \mathbb F_p(t)$ and $A = k[x, y]/(x^p - ty^2)$. Show that $x^p - ty^2$ is irreducible, and use the absolute Jacobian criterion to show that the singular locus of $\operatorname{Spec}A$ is the single closed point $x = y = 0$.

*Hint.* The monomial $ty^2$ is a basis vector other than $1$ for the $p$-basis $\{t, y\}$ of $\mathbb F_p(t, y)$. The columns $\partial/\partial x$, $\partial/\partial y$, $\partial_t$ give $(0, -2ty, -y^2)$.

**Exercise 3.8.11 (computation).** Let $k$ be a perfect field of characteristic $p$, $A = k[x, y]/(xy)$ and $R = A_{(x, y)}$. Show that $R$ needs $2p - 1$ generators as a module over $R^p$, while its rank at each minimal prime is $p$. Conclude that $F_R$ is not flat.

*Hint.* By Nakayama's lemma the number of generators is $\dim_kR/(x^p, y^p)R$, and $k[x, y]/(xy, x^p, y^p)$ has basis $1, x, \dots, x^{p-1}, y, \dots, y^{p-1}$. Localizing at the prime $(y)$ gives $k(x)$ over $k(x^p)$. Compare with Example 3.4.6.

**Exercise 3.8.12 (check).** Let $k$ be an F-finite field with $\operatorname{pdeg}k = \delta$ and $A$ a domain of finite type over $k$ of dimension $d$. Show that $F_*A$ has rank $p^{d + \delta}$ at the generic point. If $\mathfrak m$ is a maximal ideal with $A_{\mathfrak m}$ regular, show that this agrees with the rank $p^{N + \varepsilon}$ of Theorem 3.4.4, where $N = \dim A_{\mathfrak m}$ and $\varepsilon = \operatorname{pdeg}A/\mathfrak m$.

*Hint.* The rank at the generic point is $[K : K^p]$ for $K = \operatorname{Frac}A$. Use Theorem 3.2.4(c) and (d).

**Exercise 3.8.13 (computation).** Let $A = \mathbb F_p(t)[[x, y]]$. Describe the coefficient field $C(\beta)$ for the lift $\beta(t) = t + xy$, show that it does not contain $t$, and write down the automorphism of Theorem 3.5.3(d) that carries the constants $\mathbb F_p(t)$ onto $C(\beta)$.

*Hint.* As in Example 3.5.5, $C(\beta)$ is the image of $f(t) \mapsto f(t + xy)$. The automorphism is $\sum c_{ab}(t)x^ay^b \mapsto \sum c_{ab}(t + xy)x^ay^b$.

**Exercise 3.8.14 (check).** Let $k$ be any field of characteristic $p$, let $a \in k \setminus k^p$, $\pi = y^p - a$ and $R = k[y]_{(\pi)}$. Show that $R$ is a discrete valuation ring and that no coefficient field of $\hat R$ contains $k$.

*Hint.* Follow the proof of Proposition 3.5.4: a coefficient field containing $k$ contains a $p$-th root $c$ of $a$, and then $\pi = (y - c)^p$ has value divisible by $p$.

**Exercise 3.8.15 (extension).** Let $k$ be a field and $\pi \in k[y]$ a monic irreducible polynomial that is separable, and let $R = k[y]_{(\pi)}$. Show that some coefficient field of $\hat R$ contains $k$, in contrast with Exercise 3.8.14.

*Hint.* The residue $\bar y$ is a simple root of $\pi$ in $\kappa = k[y]/(\pi)$. Hensel's lemma in the complete ring $\hat R$ gives a root $c \in \hat R$ of $\pi$ reducing to $\bar y$, and $k[c] \cong k[y]/(\pi)$ is a field.

**Exercise 3.8.16 (computation).** Show that $T^p - T - 1$ is irreducible over $\mathbb F_p$. More generally, let $q = p^r$ and $c \in \mathbb F_q$; show that $T^p - T - c$ is irreducible over $\mathbb F_q$ if and only if $\operatorname{Tr}_{\mathbb F_q/\mathbb F_p}(c) \ne 0$. Decide whether $T^2 + T + \omega$ is irreducible over $\mathbb F_4 = \mathbb F_2(\omega)$, $\omega^2 + \omega + 1 = 0$.

*Hint.* By Theorem 3.6.2(a), irreducibility means $c \notin \wp(\mathbb F_q)$. The kernel of $\wp$ on $\mathbb F_q$ is $\mathbb F_p$, so $\wp(\mathbb F_q)$ has index $p$; it lies in the kernel of the trace, which also has index $p$. Over $\mathbb F_4$, $\operatorname{Tr}(\omega) = \omega + \omega^2 = 1$.

**Exercise 3.8.17 (computation).** Let $k$ be a perfect field and $K = k((x))$. Reduce $a = x^{-2p} + x^{-p-1}$ modulo $\wp(K)$ as in Proposition 3.6.4(b), and describe the extension $K(\vartheta)$, $\wp(\vartheta) = a$.

*Hint.* Subtract $\wp(x^{-2}) = x^{-2p} - x^{-2}$. For $p$ odd the result $x^{-p-1} + x^{-2}$ has value $-p - 1$, prime to $p$. For $p = 2$, subtract also $\wp(x^{-1})$ to get $x^{-3} + x^{-1}$. In both cases Proposition 3.6.4(a) gives a totally ramified extension of degree $p$.

**Exercise 3.8.18 (extension).** Let $k \subseteq K \subseteq L$ be fields of characteristic $p$ with $K/k$ and $L/K$ separable. Prove, using Theorem 3.2.7, that $L/k$ is separable.

*Hint.* A $p$-basis $B$ of $k$ is $p$-independent in $K$, so it extends to a $p$-basis $B'$ of $K$. Then $B'$ is $p$-independent in $L$, and so is its subset $B$.

**Exercise 3.8.19 (extension).** Show that $\mathbb F_p((t))$ is F-finite with $p$-basis $\{t\}$, that its largest perfect subfield is $\mathbb F_p$, and that it is not finitely generated over any perfect subfield.

*Hint.* Every $f \in \mathbb F_p((t))$ is $\sum_{i=0}^{p-1}f_i^pt^i$, sorting the exponents by their residue modulo $p$. An element of $\bigcap_eK^{p^e}$ has only exponents divisible by every $p^e$. A field finitely generated over $\mathbb F_p$ is countable, while $\mathbb F_p((t))$ is not.
