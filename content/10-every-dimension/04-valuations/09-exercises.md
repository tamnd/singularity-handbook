---
title: Exercises
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Each exercise is followed by a hint. Throughout, $k$ is a field, of characteristic $p$ where this matters.

**Exercise 4.9.1 (check).** Let $\mathcal O$ be a valuation ring of a field $K$ and $B$ a ring with $\mathcal O \subseteq B \subseteq K$. Show that $B$ is a valuation ring and that $B = \mathcal O_{\mathfrak p}$ for the prime ideal $\mathfrak p = \mathfrak m_B$ of $\mathcal O$.

*Hint.* A ring containing a valuation ring of $K$ is a valuation ring of $K$ by Definition 4.1.1. If $a \in \mathfrak m_B \setminus \mathcal O$, then $a^{-1} \in \mathcal O \subseteq B$, so $a$ is a unit of $B$; hence $\mathfrak m_B \subseteq \mathcal O$, and it is a prime ideal of $\mathcal O$. Then $\mathcal O_{\mathfrak p} \subseteq B$, and for $b \notin \mathcal O_{\mathfrak p}$ we have $b^{-1} \in \mathfrak p\mathcal O_{\mathfrak p} = \mathfrak p = \mathfrak m_B$ by Proposition 4.1.4(d), so $b \notin B$.

**Exercise 4.9.2 (computation).** Let $v$ be the monomial valuation of $k(x, y)$ with $v(x) = 1$ and $v(y) = 2/3$: $v\bigl(\sum c_{ij}x^iy^j\bigr) = \min\{i + 2j/3 : c_{ij} \ne 0\}$ on $k[x, y]$. Compute the value group, the rank of $v$, the rational rank, the residue field and $s(v)$, and check that $v$ is an Abhyankar valuation.

*Hint.* The value group is $\mathbb Z + \frac23\mathbb Z = \frac13\mathbb Z$, so the rank of $v$ and the rational rank are $1$. The element $y^3/x^2$ has value $0$, and its residue is transcendental over $k$: group the monomials of a polynomial by their value, and note that within one value they differ by powers of $y^3/x^2$. The residue field is $k(\overline{y^3/x^2})$, $s(v) = 1$, and $1 + 1 = 2 = \operatorname{trdeg}_kk(x, y)$.

**Exercise 4.9.3 (computation).** Determine all valuations of $k(x)$ that are trivial on $k$, and describe $\operatorname{ZR}(k(x)/k)$ with its topology.

*Hint.* A nontrivial valuation ring containing $k$ contains $k[x]$ or $k[x^{-1}]$, and so it is the localization of one of these principal ideal domains at a nonzero prime: $\operatorname{ord}_P$ for a monic irreducible $P \in k[x]$, or $\operatorname{ord}_\infty = -\deg$. Together with the trivial valuation these are the points of $\mathbb P^1_k$, closed points and generic point, and the topology of Definition 4.2.2 is the Zariski topology of $\mathbb P^1_k$: the nonempty open sets are the cofinite sets containing the trivial valuation.

**Exercise 4.9.4 (extension).** Show that the set of valuations of rank one of $k(x, y)$, trivial on $k$ and centred at the origin of $\mathbb A^2_k$, with the topology induced from $\operatorname{ZR}(k(x, y)/k)$, is not quasi-compact.

*Hint.* The open sets $U_m = \{v : x^m/y \in \mathcal O_v\} = \{v : v(y) \le mv(x)\}$ increase with $m$, and they cover the set, because $v(x) > 0$ and the value group of a valuation of rank one is archimedean. The valuation with $v(x) = 1$ and $v(y) = m + 1$ is not in $U_m$, so there is no finite subcover. The valuation of rank two with $v(x) = (0, 1)$ and $v(y) = (1, 0)$ in $\mathbb Z^2$ lies in no $U_m$; such valuations are what Theorem 4.2.6 needs.

**Exercise 4.9.5 (computation).** Let $v$ be the monomial valuation of $k(x, y)$ with $v(x) = 2$ and $v(y) = 3$. Follow its centre through blowups of the centre, starting from the origin of $\mathbb A^2_k$, until the centre is the generic point of an exceptional divisor.

*Hint.* Use Proposition 4.2.4 and the method of Example 4.2.7. The pairs of values of the chart coordinates are $(2, 3)$, then $(2, 1)$ with coordinates $x, y/x$, then $(1, 1)$ with coordinates $y/x, x^2/y$. After the third blowup the chart coordinates $y/x$ and $x^3/y^2$ have values $1$ and $0$, and the residue of $x^3/y^2$ is transcendental over $k$, so the centre is the generic point of the exceptional divisor $\{y/x = 0\}$. The pairs follow the subtractive Euclidean algorithm on $(2, 3)$.

**Exercise 4.9.6 (check).** Let $X$ be the affine line with the origin doubled, obtained by gluing two copies of $\mathbb A^1_k$ along $\mathbb A^1_k \setminus \{0\}$, and let $v = \operatorname{ord}_x$ on $k(x)$. Show that $v$ has two centres on $X$, so that the separatedness hypothesis in Proposition 4.2.4 and the uniqueness part of Theorem 4.2.3 cannot be dropped.

*Hint.* Each of the two open embeddings $\mathbb A^1_k \to X$ composed with $\operatorname{Spec}\mathcal O_v \to \mathbb A^1_k$, given by $k[x] \subseteq \mathcal O_v$, sends the closed point to one of the two origins, and both agree with the generic point of $X$.

**Exercise 4.9.7 (check).** Let $K/k$ be a finitely generated field extension, $L/K$ a finite extension, $v$ a valuation of $K$ trivial on $k$ and $w$ a valuation of $L$ extending $v$. Show that $w$ is an Abhyankar valuation if and only if $v$ is.

*Hint.* By Theorem 4.4.3, $\Gamma_w/\Gamma_v$ is finite, so $\operatorname{rr}(w) = \operatorname{rr}(v)$; the residue field extension $\kappa_w/\kappa_v$ is finite, so $s(w) = s(v)$; and $\operatorname{trdeg}_kL = \operatorname{trdeg}_kK$.

**Exercise 4.9.8 (computation).** Let $X$ be a normal model of $K/k$ and $E \subseteq X$ a prime divisor, with $\operatorname{ord}_E$ the valuation of the discrete valuation ring $\mathcal O_{X, E}$. Show that $\operatorname{ord}_E$ is an Abhyankar valuation.

*Hint.* The value group is $\mathbb Z$, so $\operatorname{rr} = 1$. The residue field is the function field of $E$, so $s = \dim E = \operatorname{trdeg}_kK - 1$.

**Exercise 4.9.9 (computation).** Compute $e$, $f$ and $d$ for $k((x))(x^{1/p})/k((x))$, and for $\mathbb F_p(t)((x))(t^{1/p})/\mathbb F_p(t)((x))$, with the $x$-adic valuations.

*Hint.* In the first, $w(x^{1/p}) = 1/p$, so $e = p$, $f = d = 1$. In the second, $t^{1/p}$ is a unit whose residue $t^{1/p}$ has degree $p$ over $\mathbb F_p(t)$, so the residue field grows: $f = p$, $e = d = 1$. Both extensions are purely inseparable of degree $p$, so the extension of the valuation is unique.

**Exercise 4.9.10 (check).** Show that $k(x)$ with the $x$-adic valuation is not henselian, for every characteristic.

*Hint.* The polynomial $T^2 - T - x$ reduces to $T(T - 1)$, which has the simple root $0$, so by Definition 4.5.1 it would have a root in $k(x)$. Such a root is integral over $k[x]$, so it lies in $k[x]$, and $f^2 - f = x$ is impossible for $f \in k[x]$ by comparing degrees.

**Exercise 4.9.11 (computation).** Let $p \ne 2$ and $K = k((x))$. Compute $G^Z$, $G^T$ and $G^V$ for $K(\sqrt u)/K$ with $u \in k$ not a square in $k$, and for $M = K(\sqrt x, \vartheta)/K$ with $\vartheta^p - \vartheta = x^{-1}$.

*Hint.* In the first, the residue field grows to $k(\sqrt u)$ and the value group does not: $G^Z = G$, $G^T = G^V = 1$ by Theorem 4.5.3(a). In the second, $G \cong \mathbb Z/2 \times \mathbb Z/p$, the value group is $\frac1{2p}\mathbb Z$ and the residue field is $k$, so $e = 2p$ and $G^Z = G^T = G$. By Theorem 4.5.3(b), $G^V$ is the Sylow $p$-subgroup, the group of $\operatorname{Gal}(M/K(\sqrt x))$, of order $p$. Compare Example 4.5.6 and the Kummer extension after it.

**Exercise 4.9.12 (computation).** Embed $L$ of E3 in the Hahn field $k((x^{\mathbb Q}))$ and let $\vartheta_H = \sum_{i \ge 1}x^{-1/p^i}$. Show that the limits of the E3 sequence $(a_m)$ in $k((x^{\mathbb Q}))$ are exactly the elements $\vartheta_H + z$ with $v(z) \ge 0$, and that exactly $p$ of them are roots of $T^p - T - x^{-1}$.

*Hint.* $v(\vartheta_H - a_m) = -1/p^{m+1} = \gamma_m$, so $\vartheta_H$ is a limit. By fact (iii) after Definition 4.6.1, $b$ is a limit if and only if $v(b - \vartheta_H) > -1/p^{m+1}$ for all $m$, that is, $v(b - \vartheta_H) \ge 0$. By Example 5.1.7, $\vartheta_H + z$ is a root if and only if $z^p = z$, that is, $z \in \mathbb F_p$.

**Exercise 4.9.13 (computation).** Show that $q = T^p - T - x^{-1}$ has the least degree among the polynomials $g \in L^h[T]$ for which $v(g(a_m))$ is eventually strictly increasing, where $(a_m)$ is the E3 sequence.

*Hint.* Let $g$ have least degree $r$. Then $r \le p$, and $r = 1$ would give a limit of $(a_m)$ in $L^h$, which Example 4.6.6 excludes. By Theorem 4.6.4(d) over $L^h$, a root of $g$ generates an immediate extension of $L^h$ of degree $r$; $g$ is irreducible by the remark after Theorem 4.6.4, and $L^h$ is henselian, so the degree $r$ equals the defect of this extension, which is a power of $p$ by Theorem 4.4.4. Hence $r = p$.

**Exercise 4.9.14 (check).** Give a proof of Proposition 4.7.4 that uses only Theorem 4.7.3(a) and the cut lemma in the proof of Theorem 4.7.3(b).

*Hint.* Let $\delta = \operatorname{dist}(\vartheta, K)$. Since $\vartheta^p - c = \vartheta - (c - \vartheta^p + \vartheta)$ and $c - \vartheta^p + \vartheta \in K$, we have $\operatorname{dist}(\vartheta^p, K) = \delta$. Since $K = K^p$, $w(\vartheta^p - K) = w(\vartheta^p - K^p) = p\,w(\vartheta - K)$, so $\operatorname{dist}(\vartheta^p, K) = p\delta$. Hence $p\delta = \delta$, and $\delta = H^-$ for a convex subgroup $H$.

**Exercise 4.9.15 (extension).** Show that a henselian field $K$ of characteristic $p$ with value group $\mathbb Z$ has no Artin-Schreier defect extension, although it may have a purely inseparable extension with defect (E3').

*Hint.* A henselian field of rank one is separably algebraically closed in its completion $\hat K$ (use Krasner's lemma). So for $K(\vartheta)/K$ separable of degree $p$, $\hat K(\vartheta)/\hat K$ has degree $p$, and the valuation of $\hat K(\vartheta)$ has the same value group and residue field as that of $K(\vartheta)$. For a complete discretely valued field and a separable extension, $[L : K] = ef$ by Theorem 4.4.3. For E3', see Exercise 4.9.17.

**Exercise 4.9.16 (extension).** Let $k$ be perfect. Show that the field $F = \bigcup_mk((x^{1/p^m}))$ with its valuation is henselian but not algebraically maximal.

*Hint.* A union of a chain of henselian fields is henselian, because Hensel's lemma involves finitely many coefficients. The proof of Proposition 4.7.5(a) works for $c \in k((x^{1/p^m}))$, whose values lie in $\frac1{p^m}\mathbb Z$, so $w(\vartheta - c) < 0$ for all $c \in F$ and the values $w(\vartheta - a_m)$ tend to $0$. As in Proposition 4.7.5(c), $F(\vartheta)/F$ is immediate of degree $p$.

**Exercise 4.9.17 (check).** Let $k$ be perfect. Show that the henselization $K^h$ of the field $K$ of E3' (Example 4.4.6) is a henselian discretely valued field with perfect residue field that is not defectless, while its completion $k((x))$ is defectless.

*Hint.* $K^h/K$ is immediate, so the value group is $\mathbb Z$ and the residue field is $k$. Since $K^h/K$ is separable and $\eta$ is purely inseparable over $K$ with $\eta \notin K$, we have $\eta \notin K^h$, and $K^h(\eta)$ embeds into $k((x))$ by $\eta \mapsto \psi$. So $K^h(\eta)/K^h$ is immediate of degree $p$. For $k((x))$, use the equality case of Theorem 4.4.3: the integral closure of the complete discrete valuation ring $k[[x]]$ in a finite extension of $k((x))$ is a finite $k[[x]]$-module.

**Exercise 4.9.18 (computation).** In Example 4.7.7, show that $b = 1$ violates the hypothesis of Theorem 4.7.3(c), and that $T^p - T - \eta^p$ splits over $K$. For $b = t^n$ with $n \ge 1$, compute $w(\vartheta)$ and $\operatorname{dist}(\vartheta, K^h)$.

*Hint.* With $b = 1$, $(p - 1)v(b) + w(\eta) = -1/p$ lies below $0^-$, and $\eta^p = t^{-1} = a_1^p - a_1$. For $b = t^n$, $(p - 1)n - 1/p > 0$, $w(\vartheta) = -n - 1/p$ and $\operatorname{dist}(\vartheta, K^h) = (-n)^-$.
