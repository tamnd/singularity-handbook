---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. In the square root and $p$-th root examples, $k$ is algebraically closed, $\Omega$ contains the Puiseux series over $k$, $|x| = e^{-1}$, and $f \in xk[[x]]$ is transcendental over $k(x)$, as in Examples 15.1.6 and 15.3.8.

**Exercise 15.7.1 (check).** Show that $(n, m) \mapsto \omega n + m$ is an isomorphism of ordered sets from $\mathbb N^2$ with the lexicographic order onto the ordinal $\omega^2$. Show that for every $N$ there is a strictly decreasing chain of length $N$ in $\mathbb N^2$ that starts at $(1, 0)$, and explain why this does not contradict Lemma 15.1.4. Show also that the order on $\mathbb N^2$ that compares the second entries first is again a well-order.

*Hint.* The chain $(1, 0) > (0, N) > (0, N - 1) > \cdots$. Every decreasing chain is finite, but its length is not bounded in terms of its first element. The second order is the lexicographic order after swapping the entries.

**Exercise 15.7.2 (check).** Let $(l, U)$ be a state whose distance $\delta > 0$ is attained at $c \in l$, and suppose that $\delta = |d|$ for some $d \in l^\times$. Show that the residue of $(U - c)/d$ is algebraic over $\kappa_l$ and does not lie in $\kappa_l$. Deduce that if $\kappa_l$ is algebraically closed, an attained distance $\delta > 0$ never lies in $|l^\times|$. Compare with the square root example and with Proposition 15.4.6.

*Hint.* A residue $\bar e$ with $e \in l$ would give $|U - c - de| < \delta$. Algebraicity comes from $s(l(U)) = s(l)$.

**Exercise 15.7.3 (computation).** In the square root example replace $\psi$ by $(Y^2 - x)^2$. Show that $\mu(l, U, \psi) = (4, 8)$, that $(x^{1/2}, 0)$ is still a Krasner pair, and that over $k(x^{1/2})$ the potential is $0$ and the root degree sum is $4$. Using the chart $C$ of Example 15.5.4, show that $\psi(U) = U^{4m + 4}\zeta'^2$.

*Hint.* Zeros are counted with multiplicity: $x^{1/2}$ and $-x^{1/2}$ have multiplicity $2$ and degree $2$ over $l^h$.

**Exercise 15.7.4 (check).** In the $p$-th root example, show that the number of distinct zeros of $\psi = Y^p - x$ in $B_l(U)$ is $1$, while the potential is $p$. Conclude that if the potential counted zeros without multiplicity, it would not always be a multiple of the level $q$ of a Krasner pair, as Corollary 16.3.3 requires.

*Hint.* The pair is $(x, 1)$, so $q = p$.

**Exercise 15.7.5 (computation).** Let $l = k(x)$ and $z = x^{1/p}$, so that $\mathrm{dist}(z, l) = |x|^{1/p}$. Let $\tau$ be the root of $Y^p - x - x^{p+1}$. Show that $\tau = z(1 + x)$, that $[l^h(\tau) : l^h] = p$, and that $|z - \tau| < \mathrm{dist}(z, l)$. Conclude that Corollary 15.3.6(b) fails without the bound on the degree.

*Hint.* $(1 + x)^p = 1 + x^p$ in characteristic $p$.

**Exercise 15.7.6 (check).** Let $a$ be an isolated simple root of $f \in \Omega[Y]$ at radius $\rho$, and let $z \in \Omega$ with $|z - a| < \rho$. Show that $|f(z)| = |f'(a)|\,|z - a|$, that $|f'(z)| = |f'(a)|$, and that $a$ is the only root of $f$ in $D^-(z, \rho)$.

*Hint.* Use the factorization of Definition 15.4.1 for the first claim, and the Hasse bounds for $f'(z) = \sum_{i \ge 1} i f^{[i]}(a)(z - a)^{i-1}$.

**Exercise 15.7.7 (computation).** In the $p$-th root example replace $\psi$ by $Y^{p^2} - x^p$. Compute $\mathrm{pot}(l, U, \psi)$, $\mathrm{rds}(l, \psi)$ and $\mu(l, U, \psi)$, show that $(x, 1)$ is a Krasner pair, and decide its case.

*Hint.* $Y^{p^2} - x^p = (Y^p - x)^p$, so the zero $x^{1/p}$ has multiplicity $p^2$. The answer is $\mu = (2p^2, p^3)$, and the case is W-out because $|U| \notin |l^\times|$.

**Exercise 15.7.8 (computation).** Let $p \notin \{2, 3\}$. Work out Example 15.2.5 with $\psi = Y^3 - x^3$: find $c$, the dominant index, the unit monomial and a resolving chart for $(k(x), U, \psi; k[x], \{x\})$, small for $Y$.

*Hint.* The zero $x$ is approximated by itself, and the other two zeros $\omega x$, $\omega^2 x$ are at distance $|x|$ from $U$. With $u = U - x$ one finds $\psi(U) = u(u^2 + 3xu + 3x^2) = 3x^5\zeta(1 + x^2\zeta + x^4\zeta^2/3)$.

**Exercise 15.7.9 (check).** Let $\psi = \psi_1\psi_2$ with $\psi_1, \psi_2 \in l[Y]$ nonzero. Show that $\mathrm{RC}(l, U, \psi)$ implies $\mathrm{RC}(l, U, \psi_1)$.

*Hint.* Choose $c_1, c_2 \in l^\times$ such that $c_i\psi_i$ has coefficients of absolute value at most $1$, and add $c_i$ and the coefficients to $\Psi$. Then $c_1\psi_1(U)$ is a factor in $R$ of the monomial $c_1c_2\psi(U)$; use Lemma 13.1.8(d).

**Exercise 15.7.10 (extension).** Let $p \ne 2$, let $l = k(x, w)$ carry the valuation $\mathrm{ord}_x$, Gauss in $w$, so that $|w| = 1$ and $\bar w$ is transcendental over $k$, and let $U = w^{1/(2p)} + xg$ with $g \in k[[x]]$ transcendental over $k(x)$, $g(0) \ne 0$. Show that $(l, U)$ is a state with $|U| = 1$, that $\bar U$ is neither separable nor purely inseparable over $\kappa_l = k(\bar w)$, and that $(w^{1/2}, 1)$ is a Krasner pair. In which case is it?

*Hint.* $\bar U^p = \bar w^{1/2}$ is separable of degree $2$. For (K3) note that the residue field of $l(w^{1/2})$ does not contain $\bar w^{1/(2p)}$; for (K4) apply Krasner's lemma to $\tau'^p$. By Proposition 15.4.6(b) the case is W-in.

**Exercise 15.7.11 (check).** Show that in Theorem 15.5.3 the first measure entry drops whenever $|U| = 1$, and that in Examples 15.5.4 and 15.5.5 it drops in the first and only in the second entry, respectively.

*Hint.* For $|U| = 1$ the entry $n$ is odd and $n_1$ is even.

**Exercise 15.7.12 (computation).** Let $p \ne 2$, let $l = k(x, w)$ be as in Exercise 15.7.10, and let $U = w^{1/2} + xg$. Find the Krasner pair of Proposition 15.4.6(a), compute $\mu(l, U, Y^2 - w)$ and the measure of the new state, and write down a resolving chart over $l(w^{1/2})$.

*Hint.* $P = Y^2 - w$ reduces to the minimal polynomial of $\bar U = \bar w^{1/2}$, and $a = w^{1/2}$ is its root with residue $\bar U$. The measure goes from $(3, 4)$ to $(0, 2)$.

**Exercise 15.7.13 (extension).** In the proof of Theorem 15.4.5, show that an $E_0$-automorphism of the algebraic closure of $E_0$ in $\Omega$ fixes $E'$ if and only if it moves $\tau$ by less than $\delta$. In this sense $E'$ is the decomposition field of the disc $D^-(\tau, \delta)$.

*Hint.* Step 1 of the proof, and $|\tilde\sigma\tau - \tau|^r = |\sigma t - t|$.

**Exercise 15.7.14 (extension).** This exercise is outside the setting of the book, for comparison. Let $E \subseteq F$ be valued fields of residue characteristic $0$, $F$ algebraically closed, $U \in F$, and $\rho = \mathrm{dist}(U, E) > 0$. Show that no monic $g \in E[Y]$ has all its roots in $D^-(U, \rho)$. Conclude that in residue characteristic $0$ the analogue of a Krasner pair always has level $0$.

*Hint.* The barycentre $e_1(\tau)/m$ lies in $E$, and $|m| = 1$.

**Exercise 15.7.15 (computation).** Let $l = k(x)$, $g = Y^p - Y - x^{-1}$, let $\vartheta$ be a root of $g$ and $U = \vartheta + z$ with $|z| < 1$. Compute the Frobenius barycentre $b$ of Proposition 15.3.4 for $c = 0$, compare $|U^p - b|$ with the bound of the proposition, and explain the result by the identity $\vartheta^p = \vartheta + x^{-1}$.

*Hint.* The roots are $\vartheta + i$, $i \in \mathbb F_p$, all at distance at most $1$ from $U$; $e_p$ is their product, and $b = x^{-1}$. One finds $U^p - b = \vartheta + z^p$, of absolute value $|x|^{-1/p}$.

**Exercise 15.7.16 (extension).** Let $l = k(x, y)$ with $|x| = e^{-1}$ and $|y| = e^{-\sqrt 2}$, embedded in the Hahn field $k((t^{\mathbb R})) \subseteq \Omega$ as in Example 14.1.9. Choose integers $a_n, b_n$ such that the numbers $\gamma_n = a_n + \sqrt 2\,b_n$ are positive and increase strictly to $3$, and put $U = \sum_n t^{\gamma_n}$. Show that $\mathrm{dist}(U, l) = e^{-3}$ and that this distance is not attained, so that $B_l(U)$ is a closed disc if $(l, U)$ is a state.

*Hint.* The support of an element of $l$ has only finitely many elements below any bound, while the support of $U$ has infinitely many below $3$. The partial sums of $U$ lie in $l$.

**Exercise 15.7.17 (computation).** In Example 15.5.4 show that $\zeta' \equiv -2\zeta$ modulo the maximal ideal of $R_{C'}$, and that $R_{C'}$ is the local ring at the centre of $R_C[t/U]$, and that the local ring of $R_C[t]$ at its centre is not regular. Conclude that the two charts have the same henselization.

*Hint.* $\eta - 1 = -2f + O(f^2)$. Work with $t/U$: it is a root of $Y^2 - (1 + U^{2m}\zeta')$ with residue $1$, so $R_C[t/U]$ is étale over $R_C$ at the centre, while $R_C[t] = R_C[T]/(T^2 - U^2(1 + U^{2m}\zeta'))$ has its equation in the square of the maximal ideal, and $U - t = -U^{2m+1}\zeta'/(1 + t/U)$.
