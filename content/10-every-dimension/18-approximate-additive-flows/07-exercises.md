---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. Throughout, $k$ is a field of characteristic $p$.

**Exercise 18.7.1 (check).** On $k[x]$ let $\tau(g)(t) = g(x + t) = \sum_mD^{(m)}(g)t^m$. Show that $D^{(m)}x^j = \binom jmx^{j-m}$, and deduce that $D^{(l)}D^{(m)} = \binom{m+l}{m}D^{(m+l)}$ on $k[x]$ and on $k(x)$.

*Hint.* Expand $(x + s + t)^j$ as $\sum_m\binom jm(x + s)^{j-m}t^m$ and as $\sum_n\binom jnx^{j-n}(s + t)^n$, and compare the coefficients of $s^lt^m$. For $k(x)$ use that $\tau$ is a ring map and that two ring maps $k(x) \to k(x)[[s, t]]$ that agree on $k[x]$ agree.

**Exercise 18.7.2 (check).** Show that $D^p = 0$ on $k(x)$ for $D = d/dx$, while $D^{(p)} \ne 0$. Show that $D^{(p)}$ is not a derivation, and that $D^{(p)}(x^p) = 1$.

*Hint.* Example 18.1.1. A derivation vanishes on $p$-th powers.

**Exercise 18.7.3 (computation).** Let $k = \mathbb F_p(s)$, $K = k(x)$ and $B = \{s, x\}$. Compute $T_B(s^px + x^{p+1})$, and read off the values of $\partial_s$, $\partial_x$ and of the Hasse derivatives $D_B^{(I)}$ with $|I| = p + 1$ on $s^px + x^{p+1}$.

*Hint.* $T_B(s^p) = s^p + X_s^p$ and $(x + X_x)^{p+1} = (x^p + X_x^p)(x + X_x)$. The result is the polynomial $s^px + x^{p+1} + (s^p + x^p)X_x + xX_s^p + xX_x^p + X_s^pX_x + X_x^{p+1}$.

**Exercise 18.7.4 (check).** Show that over a perfect field $k$ every Hasse-Schmidt map of a field $K \supseteq k$ is $k$-linear. Over $k = \mathbb F_p(s)$ give a Hasse-Schmidt map of $k(x)$ that is not $k$-linear.

*Hint.* Lemma 18.2.3 and Example 18.2.7. For the second part, the translation along $s$ for the $p$-basis $\{s, x\}$.

**Exercise 18.7.5 (computation).** Let $k$ be perfect and $\theta$ the Hasse-Schmidt map of $(k(x), \operatorname{ord}_x)$ with $\theta(x) = x(1 + t)$. Show that $\theta$ maps $k[x]_{(x)}$ into $k[x]_{(x)}[[t]]$, compute $r(\theta)$, and show that (F2) fails at $\Lambda = r(\theta)$ with $m = l = 1$.

*Hint.* $\theta(x^j) = x^j(1 + t)^j$. $\theta_1\theta_1x = x$ while $2\theta_2x = 0$.

**Exercise 18.7.6 (computation).** Let $k$ be complete for a nontrivial absolute value and give $K = k(x)$ the Gauss norm $|\sum_ia_ix^i| = \max_i|a_i|$, extended to quotients. Compute $r(\tau)$ for the translation $\tau(x) = x + t$, and decide whether it is attained.

*Hint.* Test on $x$ and on $(x - c)^{-1}$ for $c \in k$; for the lower bound use multiplicativity of the Gauss norm as in Example 18.5.1. The radius is $1$, attained on $x$.

**Exercise 18.7.7 (check).** Prove that $\binom{pm + pl}{pl} \equiv \binom{m+l}{l} \pmod p$ without Lucas' theorem, and deduce that the Frobenius twist $\theta^{[p]}$ of an iterative Hasse-Schmidt map $\theta$ is iterative.

*Hint.* Compare the coefficients of $X^{pl}$ in $(1 + X)^{p(m+l)} = (1 + X^p)^{m+l}$ in $\mathbb F_p[X]$. For the second part, the case $p \nmid a$ or $p \nmid c$ is in the proof of Lemma 18.3.8(a).

**Exercise 18.7.8 (check).** Let $\theta$ be iterative and $\theta^{(t)}$ the map $g \mapsto \theta(g)(t)$. Show that the $p$-fold composite $\theta^{(t)} \circ \dots \circ \theta^{(t)}$, applied coefficientwise as in Lemma 18.3.7, is the identity.

*Hint.* Iterativity says that $\theta^{(s)} \circ \theta^{(t)} = \theta^{(s+t)}$; so the composite is $\theta^{(pt)} = \theta^{(0)}$.

**Exercise 18.7.9 (extension).** Show that the Gauss norm of Definition 18.3.1 in several variables, $\lVert\sum_Ih_It^I\rVert_\Lambda = \sup_I|h_I|\Lambda^{|I|}$, is multiplicative on series of finite norm.

*Hint.* Argue as in property (ii) after Definition 18.3.1. When both suprema are attained, choose in each factor the lexicographically smallest index among those where the supremum is attained; in the product the coefficient at the sum of these two indices has exactly one term of maximal size. Reduce the general case to this one by passing to a smaller radius.

**Exercise 18.7.10 (computation).** In Example 18.5.3 take $p = 3$, so $h = y/x^4$ and $\delta = t/x^4$. Compute $\Theta_m(z)$ for $m \le 27$, and show that
$$\Theta(z^2) \equiv z^2 + x^{-4}zt + x^{-8}t^2 + x^{-12}zt^3 - x^{-16}t^4 \pmod{t^6}.$$
Which bound on $r(\Theta)$ does $g = z^2$ give?

*Hint.* $\Lambda = -\sum_j\delta^{3^j}$ and $\Theta(z^2) = (z + \Lambda)^2$; reduce the coefficients modulo $3$. The nonzero $\Theta_m(z)$ with $1 \le m \le 27$ are at $m = 1, 3, 9, 27$.

**Exercise 18.7.11 (extension).** Show that a Hasse-Schmidt map $\theta$ of $K$ extends uniquely to every separable algebraic extension $L$ of $K$.

*Hint.* Reduce to a finite extension $L = K(\alpha)$ with minimal polynomial $f$, and then to all of $L$ by uniqueness. Write $f^\theta$ for $f$ with $\theta$ applied to the coefficients; solve $f^\theta(\alpha + \Lambda) = 0$ for $\Lambda \in tL[[t]]$ by Hensel's lemma in $L[[t]]$, using $f'(\alpha) \ne 0$. Proposition 18.5.4 is the case $f = Z^p - Z - h$.

**Exercise 18.7.12 (computation).** Show that the valuation of Example 18.3.9, restricted to $k[x, y]$ and normalized so that $|xy| = e^{-1}$, is a point of the link $\mathcal L(\mathbb A^2, \{xy = 0\})$ of E6, compute its image under the retraction, and show that it is not on the skeleton.

*Hint.* The retraction gives $a = 1/(1 + q_1)$. Compare the value of $y^{\ell_1} - x^{\ell_1 - 1}$ with its value at the monomial point $w_a$; use $y^{\ell_1} = x^{\ell_1 - 1}(1 + \ell_1x^{q_2 - q_1} + \cdots)$ and $p \nmid \ell_1$. The skeleton is described in Section 7.5.

**Exercise 18.7.13 (check).** Show that the identity of $K$ satisfies (F1), (F2), (F4) and (F5) for every $\Lambda > 0$, and fails (F3).

*Hint.* All coefficients $\theta_m$ with $m \ge 1$ vanish. For (F3), Lemma 18.3.3.

**Exercise 18.7.14 (computation).** Let $k = \mathbb F_p(s)$, $K = k(x, y)$ and $v = \operatorname{ord}_x$. Verify Proposition 18.4.5 for $v$ by computing $[\hat K : \hat K^p]$, and show directly that $|\partial_sg| \le |g|$, $|\partial_yg| \le |g|$ and $|\partial_xg| \le |x|^{-1}|g|$ for the $p$-basis $\{s, x, y\}$.

*Hint.* $\hat K = \mathbb F_p(s, y)((x))$, with $p$-basis $\{s, y, x\}$. For the bounds, work on $\mathbb F_p(s, y)[x]$ and use the quotient rule.

**Exercise 18.7.15 (extension).** Let $|\cdot|$ be thick on $K$, with finite $p$-basis $B$, and let $r > 0$. Show that the Gauss extension to $K(T)$, $|\sum_ia_iT^i| = \max_i|a_i|r^i$, is thick.

*Hint.* $B \cup \{T\}$ is a $p$-basis of $K(T)$. Use form (ii) of Proposition 18.4.4: $\partial_b$ acts on coefficients and $T\partial_T$ multiplies $a_iT^i$ by $i$. A derivation bounded on polynomials is bounded on quotients, by the quotient rule.

**Exercise 18.7.16 (check).** Show directly that form (iii) of Proposition 18.4.4 fails for Example 18.4.6.

*Hint.* Use the $p$-basis $B_k \cup \{x, y\}$ and $g_N = y - s_N$. The component of $g_N$ along $y$ is $y$ itself, of absolute value $e^{-1}$, while $|g_N| = e^{-(N+1)!}$.
