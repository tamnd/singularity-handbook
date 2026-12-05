---
title: The immediate case over the toric base
nodes: []
sources: [Kuh-book, Kap42, Lan02, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The immediate case over the toric base

This section studies one family of complete fields of rational rank $m \ge 2$ over a perfect field $k$. The base is the toric base $K$: the closure of $k(x_1, \dots, x_m)$ in a Hahn field, for a monomial valuation with values $w_1, \dots, w_m$ that are linearly independent over $\mathbb{Q}$. First we prove that $K$ is algebraically maximal (Theorem 6.23.8). So each pseudo Cauchy sequence in $K$ with no limit in $K$ is of transcendental type (Corollary 6.23.10). Then we take a series $\tau = \sum_lc_lx^{a_l}$ in the Hahn field whose exponents have strictly increasing levels with a finite supremum. It is a limit of such a sequence (Corollary 6.23.10, part 2). We let $\mathbb{F}$ be the closure of $K(\tau)$. The field $\mathbb{F}$ is an immediate extension of $K$ with the $p$-degree $p^{m+1}$. We give a $p$-basis of $\mathbb{F}$, bounds for the norm of Section 6.19 on its differentials, and a formula for each distance $d_{\mathbb{F}}(s)$ to the $p$-th powers (Theorem 6.23.15).

Problem 6.11.13 asks for (UP) on the rational complete fields of the analytic regime. By Lemma 6.11.12, the elements that are not known to give a rational step have distances that are not attained. Section 6.19 turns these distances into the norm of a differential. The fields $\mathbb{F}$ of this section are the simplest immediate extensions of the toric base, so they are a test case for this norm. We find two kinds (Definition 6.23.17). In the kind (A) the differentials have an orthogonal basis, as for the base field of Proposition 6.19.22. In the fields of Example 6.23.20, which are of the kind (A), some distances are not attained. In the kind (NA) the differentials have no orthogonal basis, each distance in $\mathbb{F}$ is the distance in the Hahn field, and each distance is attained (Theorem 6.23.18). For exponents with a growth condition, the kind depends only on the classes of the exponents modulo $p$ (Theorem 6.23.24). Example 6.23.26 gives both kinds with numbers.

The section does not prove (UP) for any $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. The value group of each field $\mathbb{F}$ of this section is the group $\Gamma_0 = \langle w, \mathbb{Z}^m\rangle$, which is free of rank $m$. So for an algebraically closed field $k$ these fields are in the case of Proposition 6.12.1, part 2, which gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ for them with the status given there, and they are not in the open class. They give no new case of (UP) (Remark 6.23.27). For the other perfect fields $k$ the section gives only statements on distances and norms.

### The setting and the notation

Let $k$ be a perfect field of characteristic $p > 0$, let $m \ge 2$, and let $w = (w_1, \dots, w_m) \in \mathbb{R}^m$ with $w_1, \dots, w_m$ linearly independent over $\mathbb{Q}$. For $a \in \mathbb{Q}^m$ the *level* of $a$ is $\langle w, a\rangle = \sum_iw_ia_i$. By the independence, the map $a \mapsto \langle w, a\rangle$ is injective on $\mathbb{Q}^m$. We call this fact (Q). Put $\Gamma_0 = \langle w, \mathbb{Z}^m\rangle$. It is a free abelian group of rank $m \ge 2$ in $\mathbb{R}$. A subgroup of $\mathbb{R}$ that is not cyclic is dense in $\mathbb{R}$, so $\Gamma_0$ and $p\Gamma_0$ are dense in $\mathbb{R}$, and so is each coset $\langle w, e\rangle + p\Gamma_0$ with $e \in \mathbb{Z}^m$. For $a \in \mathbb{Z}^m$ we put $\|a\| = \max_i|a_i|$.

Let $H$ be the set of the formal series $h = \sum_{a \in \mathbb{Z}^m}c_ax^a$ with $c_a \in k$ such that the set of the levels of the support $\operatorname{supp}(h) = \{a : c_a \ne 0\}$ is well ordered. Put $\nu(h) = \min\{\langle w, a\rangle : a \in \operatorname{supp}(h)\}$ and $\nu(0) = \infty$. We write $[h]_a = c_a$ for the coefficient of $x^a$. By (Q), the map $x^a \mapsto y^{\langle w, a\rangle}$ identifies $H$ with the Hahn field $k((y^{\Gamma_0}))$ of Lemma 6.10.1 for $G = \Gamma_0$, and $x_i$ with $y^{w_i}$. So $H$ is a complete field, and $\nu$ is a valuation of rank one, trivial on $k$, with the value group $\Gamma_0$ and the residue field $k$ (Lemma 6.10.1, parts 1 and 2). In a product of two series, the coefficient at each exponent is a finite sum (Lemma 6.10.1, part 1). The same holds for a product of finitely many series, by induction.

The *toric base* is the set $K$ of the series $h \in H$ with finitely many elements of the support below each level: for each real $r$ the set of the $a \in \operatorname{supp}(h)$ with $\langle w, a\rangle < r$ is finite. For $h = \sum_ac_ax^a \in H$ we put $h^\circ = \sum_{a \notin p\mathbb{Z}^m}c_ax^a$, the part of $h$ off $p\mathbb{Z}^m$.

For a valued field $L$ we write $\Gamma_L$ for its value group. For a valued field $L$ of characteristic $p$ with real values and $s \in L$ we write $d_L(s) = \sup_{b \in L}\nu(s - b^p)$, the distance of $s$ to $L^p$, as in Sections 6.16 and 6.19. The distance is *attained* at $b$ if $d_L(s) = \nu(s - b^p)$. For a finite extension $L | L_0$ of valued fields, $e(L | L_0)$ is the index of the value groups and $f(L | L_0)$ is the degree of the residue fields. The extension is *immediate* if both are $1$. A valued field is *algebraically maximal* if it has no proper immediate algebraic extension. We fix an algebraic closure $\bar K$ of $K$.

The field $k$ is perfect in all of this section. Sections 6.11 and 6.12 take $k$ algebraically closed, and they define rational complete fields (Definition 6.11.7) and the set $\mathcal{S}$ for such $k$. So we use that $k$ is algebraically closed only where we say so: in the last claim of Proposition 6.23.13, in the last claim of Theorem 6.23.18, part 3, and in Remark 6.23.27. All other statements hold for each perfect field $k$.

### Standard facts

We use these facts.

- (V1) Facts (F1) and (F4) of Section 6.1: a finite extension of a complete field of rank one is complete, and the valuation has exactly one extension to it; the fundamental inequality $[L : L_0] \ge e(L | L_0)f(L | L_0)$ for a finite extension $L | L_0$ of valued fields; a dense subfield has the same value group and the same residue field.
- (V2) Fact (b) of Section 3.45: a complete valued field of rank one is henselian, a finite extension of a henselian field is henselian, and the valuation of a henselian field has exactly one extension to an algebraic closure [Kuh-book]. We use Hensel's lemma in this form: if $L$ is henselian, $g$ is a monic polynomial with coefficients of value $\ge 0$, and the reduction of $g$ has a simple root $\bar z$ in the residue field, then $g$ has a root of value $\ge 0$ with the residue $\bar z$ [Kuh-book]. In particular $\nu$ has exactly one extension to $\bar K$, and we call it $\nu$ again. Its values are real.
- (V3) The theorem of Ostrowski (Volume 3, Theorem 3.1.4): if $L_0$ is henselian, $L | L_0$ is finite, and the residue field has the characteristic $p$, then $[L : L_0] = p^\delta e(L | L_0)f(L | L_0)$ with an integer $\delta \ge 0$. So $e(L | L_0)$ and $f(L | L_0)$ divide $[L : L_0]$.
- (V4) The theorem of Artin and Schreier [Lan02, Chapter VI, Section 6], as in Volume 5, Section 4.7: a Galois extension of degree $p$ of a field $L_0$ of characteristic $p$ is $L_0(\vartheta)$ with $\vartheta^p - \vartheta \in L_0$. Also, if $\vartheta^p - \vartheta = z \in L_0$, then the roots of $X^p - X - z$ are the elements $\vartheta + i$ with $i \in \mathbb{F}_p$, and this polynomial is irreducible over $L_0$ if $\vartheta \notin L_0$.
- (V5) The theorems of Sylow on finite groups, and this fact on $p$-groups: if $P$ is a finite $p$-group and $Q \subsetneq P$ is a maximal proper subgroup, then $Q$ is normal in $P$ and $[P : Q] = p$.
- (V6) Let $L$ be a valued field, let $k_0 \subseteq L$ be a subfield on which $\nu$ is trivial, and let $u \in L$ be algebraic over $k_0$ with $u \ne 0$. Then $\nu(u) = 0$. So $\nu$ is trivial on $k_0(u)$, and the residue map is an injective homomorphism of fields on $k_0(u)$.
- (V7) Pseudo Cauchy sequences, limits and the types of Section 3.23 (after Kaplansky [Kap42]). A sequence $(d_n)_{n \ge 0}$ in a valued field $L$ is *pseudo Cauchy* if $\nu(d_l - d_m) > \nu(d_m - d_n)$ for $n < m < l$. An element $y$ of a valued extension of $L$ is a *limit* of it if $\nu(y - d_n)$ is strictly increasing. The sequence is of *transcendental type* if for each $g \in L[X]$ the value $\nu(g(d_n))$ is constant for large $n$, and of *algebraic type* otherwise (Definition 3.23.12).
- (V8) For a complete field of characteristic $p$ with a valuation of rank one: (P1) of Section 6.11 ($L^p$ is complete and closed in $L$); (D1) of Section 6.15 (the distance of $s \notin L^p$ is a real number); (E1) and (E2) of Section 6.16; and, when $[L : L^p]$ is finite and not $1$, the facts (K1) to (K4) and (E4) of Section 6.19, the norm $|\cdot|$ of Definition 6.19.2 and Proposition 6.19.3. For an additive map $D$ we use $|D| = \inf_{h \ne 0}(\nu(D(h)) - \nu(h))$, as in Section 6.19.

Status: standard. The places are given in each item. Facts (F1), (F4), (P1), (D1), (E1), (E2), (K1) to (K4), (E4) and Proposition 6.19.3 are facts of the chapter with their own status. The second claim of (V4), the fact on $p$-groups in (V5), and (V6) are elementary, and we give the short proofs.

This statement is not in Lean.

*Proof of the second claim of (V4).* We have $(\vartheta + i)^p - (\vartheta + i) = \vartheta^p - \vartheta + i^p - i = z$, so the $p$ elements $\vartheta + i$ are the roots. Let $g$ be a monic factor of $X^p - X - z$ over $L_0$ of degree $d$ with $1 \le d < p$. Its roots are $\vartheta + i$ for $i$ in a set $I$ with $d$ elements. The coefficient of $X^{d-1}$ in $g$ is $-(d\vartheta + \sum_{i \in I}i)$, and it lies in $L_0$. Since $d$ is not $0$ in $\mathbb{F}_p$, we get $\vartheta \in L_0$. $\square$

*Proof of the fact in (V5).* The group $Q$ acts on the set $P/Q$ of the left cosets by left multiplication. A coset $gQ$ is fixed if and only if $g^{-1}Qg \subseteq Q$, that is, $g$ lies in the normalizer $N_P(Q)$. Each orbit has a power of $p$ as its size. So the number of the fixed points is congruent to $[P : Q]$ modulo $p$, and $[P : Q]$ is a power of $p$ larger than $1$. The coset $Q$ is fixed, so there are at least $p$ fixed points, and $Q \subsetneq N_P(Q)$. Since $Q$ is maximal, $N_P(Q) = P$, and $Q$ is normal. The group $P/Q$ is a nontrivial $p$-group with no proper nontrivial subgroup. It has an element of order $p$: take $g \ne 1$ of order $p^r$, and then $g^{p^{r-1}}$. The subgroup that this element generates is all of $P/Q$, so $[P : Q] = p$. $\square$

*Proof of (V6).* Let $u^d + c_{d-1}u^{d-1} + \dots + c_0 = 0$ be the minimal equation of $u$ over $k_0$, so $c_0 \ne 0$, and $\nu(c_j) \in \{0, \infty\}$. If $\nu(u) > 0$, then $c_0 = -(u^d + \dots + c_1u)$ has a positive value, which is false. If $\nu(u) < 0$, then $\nu(u^d) < \nu(c_ju^j)$ for each $j < d$, so the sum is not $0$, which is false. So $\nu(u) = 0$. The elements of $k_0(u)$ are algebraic over $k_0$, so $\nu$ is trivial on $k_0(u)$. A ring homomorphism from a field is injective. $\square$

### The toric base

**Lemma 6.23.1 (the toric base and the Hahn derivations).**

1. The set $K$ is a subfield of $H$. It is closed in $H$, it is complete, and it is the closure of $k(x) = k(x_1, \dots, x_m)$ in $H$. Its value group is $\Gamma_0$ and its residue field is $k$. Under the identification of $H$ with $k((y^{\Gamma_0}))$, $K$ is the field $\Sigma_\emptyset$ of Lemma 6.10.1, part 4, for $G = \Gamma_0$ and $\gamma_i = w_i$.
2. $H^p$ is the set of the $h \in H$ with $h^\circ = 0$. For each $h \in H$ we have $d_H(h) = \nu(h^\circ)$, and the distance is attained at the element $b$ with $b^p = h - h^\circ$. If $h \in K$, then $h^\circ \in K$ and $b \in K$, so $d_K(h) = d_H(h)$.
3. For $i = 1, \dots, m$ define $D_i \colon H \to H$ by $D_i(\sum_ac_ax^a) = \sum_aa_ic_ax^a$, where the integer $a_i$ acts through its image in $\mathbb{F}_p \subseteq k$. Then $D_i$ is a $k$-linear derivation of $H$, $D_i(x_l) = x_l$ for $l = i$ and $D_i(x_l) = 0$ for $l \ne i$, $\nu(D_ih) \ge \nu(h)$, $D_i(K) \subseteq K$, and $D_i = 0$ on $H^p$. For each $h \in H$ we have $\min_i\nu(D_ih) = d_H(h)$. On $K$ the map $D_i$ is $x_i\partial_i$, with $\partial_i$ of Lemma 6.10.4, part 4.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The identification of $K$ with $\Sigma_\emptyset$ in part 1 is new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* (1) For $S = \emptyset$ the group $\Gamma_\emptyset$ of Section 6.2 is $\bigoplus_i\mathbb{Z}w_i = \Gamma_0$, and the field $K_\emptyset$ of Section 6.2 is $k(x)$. Under the identification, a series of $H$ with finitely many elements of the support below each level is an element of $\Sigma_\emptyset$, and conversely. By Lemma 6.10.1, part 4, $K$ is a subfield of $H$, closed in $H$, and the closure of $k(x)$. A closed subset of the complete field $H$ (Lemma 6.10.1, part 2) is complete. The values $\nu(x^a) = \langle w, a\rangle$ give all of $\Gamma_0$. The residue field lies between $k \subseteq K$ and the residue field $k$ of $H$.

(2) By Lemma 6.10.1, part 3, $(\sum_ac_ax^a)^p = \sum_ac_a^px^{pa}$. So each $p$-th power has its support in $p\mathbb{Z}^m$. Conversely, if $h$ has its support in $p\mathbb{Z}^m$, put $b = \sum_{a \in p\mathbb{Z}^m}c_a^{1/p}x^{a/p}$, with the $p$-th roots in the perfect field $k$. The levels of the support of $b$ are those of $h$ divided by $p$, so they are well ordered, $b \in H$, and $b^p = h$. Let $h \in H$ and $b \in H$. The series $h - b^p$ has the same coefficients as $h$ at each $a \notin p\mathbb{Z}^m$. So if $h^\circ \ne 0$, the least term of $h^\circ$ is a term of $h - b^p$, and $\nu(h - b^p) \le \nu(h^\circ)$. For the $b$ with $b^p = h - h^\circ$ we get $h - b^p = h^\circ$. So $d_H(h) = \nu(h^\circ)$, attained at this $b$. If $h \in K$, then $h^\circ$ and $h - h^\circ$ have their supports in that of $h$, so they lie in $K$, and the root $b$ has finitely many elements of the support below each level, so $b \in K$. Then $d_H(h) \ge d_K(h) \ge \nu(h - b^p) = d_H(h)$.

(3) The support of $D_ih$ lies in that of $h$, so $D_ih \in H$, $\nu(D_ih) \ge \nu(h)$, and $D_i(K) \subseteq K$. The map is additive and $k$-linear. For the product rule, let $g, h \in H$. By the finite sums of Lemma 6.10.1, part 1, $[D_i(gh)]_a = a_i\sum_{b + b' = a}[g]_b[h]_{b'} = \sum_{b + b' = a}(b_i + b'_i)[g]_b[h]_{b'} = [gD_ih + hD_ig]_a$. The values on $x_l$ are clear. If $a \in p\mathbb{Z}^m$, then $a_i = 0$ in $k$, so $D_i = 0$ on $H^p$ by part 2, and $D_ih = D_ih^\circ$. So $\nu(D_ih) \ge \nu(h^\circ)$. If $h^\circ \ne 0$, let $a$ be the element of its support of the least level. Then $a \notin p\mathbb{Z}^m$, so $a_i \ne 0$ in $k$ for some $i$, and $D_ih$ has the term $a_ic_ax^a \ne 0$, and all other terms have larger levels. So $\nu(D_ih) = \nu(h^\circ)$ for this $i$. If $h^\circ = 0$, all $D_ih$ are $0$ and $d_H(h) = \infty$. With part 2, $\min_i\nu(D_ih) = d_H(h)$. In the notation of Lemma 6.10.4, part 4, an element $y^\gamma$ with $\gamma = \sum_jn_jw_j$ is $x^n$, and $x_i\partial_i(x^n) = n_ix^n = D_i(x^n)$. Both maps act on each term, so $D_i = x_i\partial_i$ on $K$. $\square$

### Pseudo Cauchy sequences

**Lemma 6.23.2 (pseudo Cauchy sequences).** Let $L$ be a valued field with real values, let $(d_n)_{n \ge 0}$ be a pseudo Cauchy sequence in $L$, and put $\gamma_n = \nu(d_{n+1} - d_n)$.

1. Each $\gamma_n$ is a real number, the sequence $(\gamma_n)$ is strictly increasing, $\nu(d_l - d_n) = \gamma_n$ for $n < l$, and the $d_n$ are pairwise different.
2. Let $M$ be a valued field extension of $L$ with real values, and let $y \in M$. Then $y$ is a limit of $(d_n)$ if and only if $\nu(y - d_n) = \gamma_n$ for each $n$. If $y$ is not a limit, then there is $n_0$ with $\nu(y - d_n) = \nu(y - d_{n_0}) < \gamma_{n_0}$ for each $n \ge n_0$. If $y$ and $y'$ are limits in $M$, then $\nu(y - y') > \gamma_n$ for each $n$.
3. Let $g \in L[X]$ with $g \ne 0$, and write $g(Y + Z) = \sum_{i \ge 0}g_i(Y)Z^i$ with $g_i \in L[Y]$. Assume that for each $i$ the value $\nu(g_i(d_n))$ is constant for large $n$, and call it $\beta_i$. Then $\beta_i < \infty$ if and only if $g_i \ne 0$. Put $\mu_n = \min_{i \ge 1}(\beta_i + i\gamma_n)$. Then $\mu_n > \beta_0$ for large $n$. For each limit $y$ of $(d_n)$ in a field $M$ as in part 2 we have $\nu(g(y)) = \beta_0$ and $\nu(g(y) - g(d_n)) \ge \mu_n > \beta_0$ for large $n$.

Status: standard (Kaplansky [Kap42], as quoted in Section 3.23). We give the proof. The form for an arbitrary pseudo Cauchy sequence is new in this text. The proof in this form had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* (1) Let $n < l$. If $l = n + 1$, the claim is the definition. If $l > n + 1$, then $\nu(d_l - d_{n+1}) > \nu(d_{n+1} - d_n) = \gamma_n$, so $\nu(d_l - d_n) = \gamma_n$. With $n < n + 1 < n + 2$ we get $\gamma_{n+1} > \gamma_n$. So $\gamma_n < \gamma_{n+1} \le \infty$, and $\gamma_n$ is real. Since $\nu(d_l - d_n) < \infty$, $d_l \ne d_n$.

(2) If $\nu(y - d_n) = \gamma_n$ for each $n$, these values increase strictly, and $y$ is a limit. Now let $\nu(y - d_{n_1}) \ne \gamma_{n_1}$ for some $n_1$. If $\nu(y - d_{n_1}) > \gamma_{n_1}$, then $\nu(y - d_{n_1+1}) = \nu((y - d_{n_1}) - (d_{n_1+1} - d_{n_1})) = \gamma_{n_1} < \gamma_{n_1+1}$. So there is $n_0$ with $\beta = \nu(y - d_{n_0}) < \gamma_{n_0}$. For $n > n_0$ we have $\nu(d_n - d_{n_0}) = \gamma_{n_0} > \beta$ by part 1, so $\nu(y - d_n) = \beta$. These values are constant, so $y$ is not a limit. For two limits, $\nu(y - y') \ge \min(\nu(y - d_{n+1}), \nu(y' - d_{n+1})) = \gamma_{n+1} > \gamma_n$.

(3) If $g_i = 0$, then $\beta_i = \infty$. If $g_i \ne 0$, it has finitely many roots, and the $d_n$ are pairwise different, so $g_i(d_n) \ne 0$ for large $n$, and $\beta_i < \infty$. Let $e$ be the degree of $g$. If $e = 0$, then $g_i = 0$ for $i \ge 1$, $\mu_n = \infty$, and $g(y) = g(d_n) = g$, so all claims hold. Let $e \ge 1$. For $i \ne i'$ with $\beta_i, \beta_{i'} < \infty$, the equation $\beta_i + i\gamma = \beta_{i'} + i'\gamma$ has exactly one real solution $\gamma$, and the strictly increasing sequence $(\gamma_n)$ takes it at most once. So there is $n_1$ such that for $n \ge n_1$ we have $\nu(g_i(d_n)) = \beta_i$ for each $i$, and the finite numbers $\beta_i + i\gamma_n$ with $i \ge 1$ are pairwise different. Let $n_1 \le n < l$. Then $g(d_l) - g(d_n) = \sum_{i \ge 1}g_i(d_n)(d_l - d_n)^i$, and the nonzero terms have the pairwise different values $\beta_i + i\gamma_n$. So $\nu(g(d_l) - g(d_n)) = \mu_n$. Also $\nu(g(d_l)) = \nu(g(d_n)) = \beta_0$, so $\mu_n \ge \beta_0$. Each function $n \mapsto \beta_i + i\gamma_n$ with $i \ge 1$ and $\beta_i < \infty$ is strictly increasing, so $\mu_{n+1} > \mu_n$. So $\mu_n > \beta_0$ for $n > n_1$. Let $y$ be a limit. By part 2, $\nu(y - d_n) = \gamma_n$. So $\nu(g(y) - g(d_n)) = \nu(\sum_{i \ge 1}g_i(d_n)(y - d_n)^i) \ge \mu_n > \beta_0 = \nu(g(d_n))$ for $n > n_1$, and $\nu(g(y)) = \beta_0$. $\square$

**Lemma 6.23.3 (the step of Kaplansky).** Let $L$ be a henselian valued field with real values, and let $\bar L$ be an algebraic closure of $L$ with the unique extension of $\nu$ (V2). Let $(d_n)$ be a pseudo Cauchy sequence in $L$ of algebraic type with no limit in $L$. Then some $\alpha \in \bar L \setminus L$ is a limit of $(d_n)$, and $L(\alpha) | L$ is immediate. So $L$ is not algebraically maximal.

Status: standard. It is a form of [Kap42, Theorem 3], which Section 3.23 quotes. We write the proof out. The form for an arbitrary pseudo Cauchy sequence in a henselian field with real values is new in this text. The proof in this form had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* The values of $\bar L$ lie in the divisible hull of $\Gamma_L$, so they are real. Let $e$ be the least degree of a polynomial $g \in L[X]$ such that $\nu(g(d_n))$ is not constant for large $n$. It exists, since the sequence is of algebraic type, and $e \ge 1$. Write $g = c\prod_{r=1}^e(X - \alpha_r)$ with $c \in L^\times$ and $\alpha_r \in \bar L$. Then $\nu(g(d_n)) = \nu(c) + \sum_r\nu(d_n - \alpha_r)$. By Lemma 6.23.2, part 2, with $M = \bar L$, each $\nu(d_n - \alpha_r)$ is constant for large $n$ unless $\alpha_r$ is a limit. So some root $\alpha = \alpha_r$ is a limit, and $\alpha \notin L$, because $(d_n)$ has no limit in $L$. We have $[L(\alpha) : L] \le e$, so each element of $L(\alpha)$ is $h(\alpha)$ with $h \in L[X]$ of degree less than $e$. Let $h \ne 0$ be such a polynomial. The polynomials $h_i$ of Lemma 6.23.2, part 3, for $h$ have degree less than $e$, so their values at $d_n$ are constant for large $n$. By Lemma 6.23.2, part 3, $\nu(h(\alpha)) = \nu(h(d_n))$ and $\nu(h(\alpha) - h(d_n)) > \nu(h(\alpha))$ for large $n$. So $\nu(h(\alpha)) \in \Gamma_L$. If $\nu(h(\alpha)) = 0$, then $h(\alpha)$ and $h(d_n) \in L$ have the same residue. So $L(\alpha) | L$ is immediate, and it is a proper algebraic extension. $\square$

### The toric base is algebraically maximal

**Lemma 6.23.4 (purely inseparable extensions).** Let $L \subseteq \bar K$ be a purely inseparable extension of $K$ with $L \ne K$. Then $\Gamma_L \ne \Gamma_0$. So $L | K$ is not immediate.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* Take $u \in L \setminus K$. Some power $u^{p^r}$ lies in $K$. Let $r$ be the least such exponent, so $r \ge 1$, and replace $u$ by $u^{p^{r-1}}$. Then $u \notin K$ and $u^p = \sum_ac_ax^a \in K$. Put $v = \sum_{a \in p\mathbb{Z}^m}c_a^{1/p}x^{a/p}$. It lies in $K$, and $v^p = u^p - (u^p)^\circ$ by Lemma 6.23.1, part 2. So $(u - v)^p = (u^p)^\circ \in K$. If $(u^p)^\circ = 0$, then $u = v \in K$, because the Frobenius map of $\bar K$ is injective; this is false. So $(u^p)^\circ \ne 0$. Let $a$ be the element of its support of the least level. Then $a \notin p\mathbb{Z}^m$, and $\nu(u - v) = \langle w, a\rangle/p = \langle w, a/p\rangle$. If this value were $\langle w, b\rangle$ with $b \in \mathbb{Z}^m$, then $a/p = b$ by (Q), and $a \in p\mathbb{Z}^m$. So $\nu(u - v) \in \Gamma_L \setminus \Gamma_0$. $\square$

Let $N \ge 1$ be an integer with $p \nmid N$, and let $k' \subseteq \bar K$ be a finite separable extension of $k$. By (V6), $\nu$ is trivial on $k'$. The field $k'$ is perfect. Put $\Lambda = N^{-1}\mathbb{Z}^m$. Let $S_{N,k'}$ be the set of the formal series $\sum_{b \in \Lambda}c_bx^b$ with $c_b \in k'$ and with finitely many elements of the support below each level, with $\nu$ the least level of the support. We identify $k'$ with the constant series. Put $x_i^{1/N} = x^{b}$ for $b = \epsilon_i/N$, where $\epsilon_i$ is the $i$-th unit vector.

**Lemma 6.23.5 (the fields $S_{N,k'}$).**

1. $S_{N,k'}$ is a complete valued field with the value group $\langle w, \Lambda\rangle = N^{-1}\Gamma_0$ and the residue field $k'$, and $K$ is a valued subfield of $S_{N,k'}$.
2. Let $\beta_1, \dots, \beta_f$ be a basis of $k'$ over $k$, and let $R \subseteq \Lambda$ be a set of representatives of $\Lambda/\mathbb{Z}^m$. Then the elements $\beta_rx^b$ with $1 \le r \le f$ and $b \in R$ are a basis of $S_{N,k'}$ over $K$. So $[S_{N,k'} : K] = N^mf = e(S_{N,k'} | K)f(S_{N,k'} | K)$.
3. Let $\xi_1, \dots, \xi_m \in \bar K$ with $\xi_i^N = x_i$. There is a homomorphism of fields $\psi \colon S_{N,k'} \to \bar K$ over $K$ with $\psi(c) = c$ for $c \in k'$ and $\psi(x_i^{1/N}) = \xi_i$. It preserves the valuation, and its image is the field $K(k', \xi_1, \dots, \xi_m)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The proof of part 1 through Lemma 6.10.1, part 4, and the step by step proof of part 3 are new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* (1) The numbers $w_i/N$ are linearly independent over $\mathbb{Q}$, and $\langle w, b\rangle = \langle w/N, Nb\rangle$. By (Q), the map $x^b \mapsto y^{\langle w, b\rangle}$ identifies $S_{N,k'}$ with the field $\Sigma_\emptyset$ of Lemma 6.10.1, part 4, for the perfect field $k'$, the group $G = N^{-1}\Gamma_0$ and $\gamma_i = w_i/N$. So $S_{N,k'}$ is a field, closed in the complete field $k'((y^G))$ (Lemma 6.10.1, part 2), so complete. The value group is $\langle w, \Lambda\rangle = N^{-1}\Gamma_0$, and the residue field is $k'$. A series of $K$ is a series of $S_{N,k'}$ with the same least level.

(2) Let $s \in S_{N,k'}$. For $b \in R$ put $s_b = \sum_{a \in \mathbb{Z}^m}[s]_{a+b}x^a$. Then $s = \sum_{b \in R}x^bs_b$, a finite sum, because $R$ is finite. Let $\lambda_1, \dots, \lambda_f \colon k' \to k$ be the coordinate maps for the basis $(\beta_r)$, and put $s_{b,r} = \sum_a\lambda_r([s]_{a+b})x^a$. The support of $s_{b,r}$ lies in that of $s_b$, so $s_{b,r} \in K$, and $s_b = \sum_r\beta_rs_{b,r}$. So the elements $\beta_rx^b$ span. Let $\sum_{r,b}\beta_rx^bh_{r,b} = 0$ with $h_{r,b} \in K$. The series $x^b\sum_r\beta_rh_{r,b}$ have their supports in the pairwise disjoint cosets $b + \mathbb{Z}^m$, so each $\sum_r\beta_rh_{r,b}$ is $0$. At each exponent $a$ this gives $\sum_r\beta_r[h_{r,b}]_a = 0$ in $k'$, so all $[h_{r,b}]_a$ are $0$. So the family is a basis, and $[S_{N,k'} : K] = |R|f = N^mf$. By part 1 and since $\Gamma_0$ is free of rank $m$, $e(S_{N,k'} | K) = [N^{-1}\Gamma_0 : \Gamma_0] = N^m$, and $f(S_{N,k'} | K) = [k' : k] = f$.

(3) Since $k'$ is finite and separable over $k$, $k' = k(\beta)$ for some $\beta$, with the minimal polynomial $g$ of degree $f$ over $k$. By part 2 with $N = 1$, the field $S_{1,k'} \subseteq S_{N,k'}$ is the $K$-span of $k'$, so $S_{1,k'} = K[\beta]$, and $[K(\beta) : K] = f$. So $g$ is the minimal polynomial of $\beta$ over $K$. The element $\beta$ of $\bar K$ is a root of $g$. So there is a homomorphism $\psi_0 \colon S_{1,k'} \to \bar K$ over $K$ with $\psi_0(\beta) = \beta$, and it is the identity on $k' = k[\beta]$. For $0 \le i \le m$ let $S^{(i)}$ be the subfield of $S_{N,k'}$ generated by $S_{1,k'}$ and $x_1^{1/N}, \dots, x_i^{1/N}$. Each $x^b$ with $b \in \Lambda$ is a product of powers of the $x_i^{1/N}$, so $S^{(m)} = S_{N,k'}$ by part 2. By part 2, $[S^{(m)} : S^{(0)}] = N^mf/f = N^m$. Each step $S^{(i)} | S^{(i-1)}$ has the degree at most $N$, because $x_i^{1/N}$ is a root of $Y^N - x_i$. So each step has the degree $N$, and $Y^N - x_i$ is the minimal polynomial of $x_i^{1/N}$ over $S^{(i-1)}$. Its coefficients lie in $K$, and $\xi_i$ is a root of it. So step by step $\psi_0$ extends to $\psi \colon S_{N,k'} \to \bar K$ with $\psi(x_i^{1/N}) = \xi_i$. The image is generated over $K$ by $k'$ and the $\xi_i$, and it is a field, since it is algebraic over $K$. The maps $\nu \circ \psi$ and the valuation of $S_{N,k'}$ are two extensions of $\nu$ from $K$ to the finite extension $S_{N,k'}$. By (V1) they are equal. $\square$

**Lemma 6.23.6 (Artin-Schreier extensions of $S_{N,k'}$).** Let $S = S_{N,k'}$, let $\bar S$ be an algebraic closure of $S$ with the unique extension of $\nu$ (V2), and let $\vartheta \in \bar S \setminus S$ with $\vartheta^p - \vartheta \in S$. Then $S(\vartheta) | S$ is not immediate.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* Put $z = \vartheta^p - \vartheta$ and $\wp(u) = u^p - u$. If we replace $\vartheta$ by $\vartheta - u$ with $u \in S$, then $z$ becomes $z - \wp(u)$, and $S(\vartheta)$ and the condition $\vartheta \notin S$ do not change. Write $z = z_- + c_0 + z_+$, where $z_-$ is the sum of the terms of negative level, $c_0 = [z]_0 \in k'$, and $z_+$ is the sum of the terms of positive level. The sum $z_-$ is finite.

Step 1. Put $u_+ = -\sum_{n \ge 0}z_+^{p^n}$. The series converges in the complete field $S$, because $\nu(z_+^{p^n}) = p^n\nu(z_+)$ and $\nu(z_+) > 0$. The Frobenius map is additive and continuous, so $\wp(u_+) = -\sum_{n \ge 1}z_+^{p^n} + \sum_{n \ge 0}z_+^{p^n} = z_+$. After the change by $u_+$ we have $z_+ = 0$.

Step 2. For $0 \ne a \in \Lambda$ let $h(a)$ be the largest integer $n$ with $a \in p^n\Lambda$; it exists because $a \ne 0$. Put $M(z) = \sum_{a \in \operatorname{supp}(z_-)}p^{h(a)}$, a positive integer or $0$. Let $cx^a$ be a term of $z_-$ with $a \in p\Lambda$. Put $u = c^{1/p}x^{a/p}$, with $c^{1/p} \in k'$. Then $a/p \in \Lambda$, and $cx^a - \wp(u) = c^{1/p}x^{a/p}$. So the change by $u$ removes the term at $a$ and changes only the coefficient at $a/p$. The level $\langle w, a\rangle/p$ is negative, and $h(a/p) = h(a) - 1$. So $M(z)$ decreases strictly. After finitely many such changes, no element of $\operatorname{supp}(z_-)$ lies in $p\Lambda$, and still $z_+ = 0$.

Step 3. Let $z_- \ne 0$, and let $a$ be the element of $\operatorname{supp}(z_-)$ of the least level. Then $\nu(z) = \langle w, a\rangle < 0$. If $\nu(\vartheta) \ge 0$, then $\nu(\vartheta^p - \vartheta) \ge 0$; so $\nu(\vartheta) < 0$, $\nu(\vartheta^p) < \nu(\vartheta)$, and $\nu(\vartheta) = \langle w, a\rangle/p = \langle w, a/p\rangle$. If this value lay in $\langle w, \Lambda\rangle$, then $a/p \in \Lambda$ by (Q), and $a \in p\Lambda$, which is false. So the value group of $S(\vartheta)$ is larger than that of $S$. Let $z_- = 0$, so $z = c_0 \in k'$. Then $\vartheta$ is algebraic over $k'$, and $\vartheta \notin k'$, because $\vartheta \notin S$. By (V6), $\nu$ is trivial on $k'(\vartheta)$, and the residue map is injective on $k'(\vartheta)$. It maps $k'$ onto the residue field $k'$ of $S$, and $k'(\vartheta) \ne k'$. So the residue field of $S(\vartheta)$ is larger than that of $S$. $\square$

**Lemma 6.23.7 (extensions of degree prime to $p$).** Let $F' \subseteq \bar K$ be a finite extension of $K$ with $p \nmid [F' : K]$. There are an integer $N \ge 1$ with $p \nmid N$, a finite separable extension $k' \subseteq \bar K$ of $k$, and a homomorphism $\psi$ as in Lemma 6.23.5, part 3, with $F' \subseteq \psi(S_{N,k'})$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The choice of $k'$ without a Galois condition is new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* The field $K$ is henselian by (V2). By (V3), $[F' : K] = p^\delta ef$ with $e = e(F' | K)$ and $f = f(F' | K)$, and $\delta = 0$ because $p \nmid [F' : K]$. So $[F' : K] = ef$, and $p \nmid e$. The field $F'$ is complete by (V1), so henselian by (V2).

The residue field $k_{F'}$ is finite over the perfect field $k$, so it is separable, and $k_{F'} = k(\bar z)$ for some $\bar z$. Let $g \in k[X]$ be the minimal polynomial of $\bar z$ over $k$. It is separable, so $\bar z$ is a simple root. By Hensel's lemma (V2), $g$ has a root $z \in F'$ with the residue $\bar z$. Put $k_1 = k(z)$. By (V6), $\nu$ is trivial on $k_1$ and the residue map is injective on $k_1$, with the image $k(\bar z) = k_{F'}$. So the residue map is a bijection of $k_1$ onto $k_{F'}$.

Put $N = e$. The group $\Gamma_{F'}/\Gamma_0$ has the order $e$, so $e\Gamma_{F'} \subseteq \Gamma_0$, and $\Gamma_{F'} = \langle w, \Lambda'\rangle$ for the group $\Lambda' = \{b \in N^{-1}\mathbb{Z}^m : \langle w, b\rangle \in \Gamma_{F'}\}$. We have $\mathbb{Z}^m \subseteq \Lambda' \subseteq N^{-1}\mathbb{Z}^m$, so $\Lambda'$ is free of rank $m$. Let $b_1, \dots, b_m$ be a basis of $\Lambda'$, and choose $y_i \in F'$ with $\nu(y_i) = \langle w, b_i\rangle$. Then $Nb_i \in \mathbb{Z}^m$, and $y_i^N/x^{Nb_i}$ has the value $0$. Let $\lambda_i \in k_1$ be the element with the same residue. Then $y_i^N = \lambda_ix^{Nb_i}(1 + \varepsilon_i)$ with $\nu(\varepsilon_i) > 0$. The polynomial $X^N - (1 + \varepsilon_i)$ has the reduction $X^N - 1$, and $1$ is a simple root of it, because $p \nmid N$. By Hensel's lemma there is $\eta_i \in F'$ with $\eta_i^N = 1 + \varepsilon_i$. Put $y'_i = y_i/\eta_i$. Then $y_i'^N = \lambda_ix^{Nb_i}$ and $\nu(y'_i) = \langle w, b_i\rangle$.

Let $F_0 = K(z, y'_1, \dots, y'_m) \subseteq F'$. Its residue field contains $k(\bar z) = k_{F'}$, and its value group contains $\Gamma_0$ and the $\langle w, b_i\rangle$, so it contains $\Gamma_{F'}$. By (V1), $[F_0 : K] \ge e(F_0 | K)f(F_0 | K) \ge ef = [F' : K]$. So $F_0 = F'$.

Choose $\xi_i \in \bar K$ with $\xi_i^N = x_i$, a root $\mu_i \in \bar K$ of $X^N - \lambda_i$, and a primitive $N$-th root of unity $\zeta \in \bar K$; it exists because $p \nmid N$. Put $k' = k(z, \mu_1, \dots, \mu_m, \zeta)$. The elements $z$, $\mu_i$ and $\zeta$ are roots of separable polynomials over $k$ or over $k_1$, so $k'$ is a finite separable extension of $k$. Write $b_i = (b_{i1}, \dots, b_{im})$. The element $y'_i/(\mu_i\prod_j\xi_j^{Nb_{ij}})$ has the $N$-th power $\lambda_ix^{Nb_i}/(\lambda_ix^{Nb_i}) = 1$, so it is $\zeta^{c_i}$ for some integer $c_i$. So $y'_i \in K(k', \xi_1, \dots, \xi_m)$, and $z \in k'$. With $\psi$ of Lemma 6.23.5, part 3, for these $\xi_i$, we get $F' = F_0 \subseteq K(k', \xi) = \psi(S_{N,k'})$. $\square$

**Theorem 6.23.8 (the toric base is algebraically maximal).** The field $K$ is algebraically maximal: it has no proper immediate algebraic extension.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The statement is expected to be known, and we do not claim it as new; only the proof is new in this text. We did not find the statement in this form, and we give a direct proof. See Remark 6.23.9.

This statement is not in Lean.

*Proof.* Let $L$ be an immediate algebraic extension of $K$. By (V2) we may take $L \subseteq \bar K$ with the restriction of $\nu$. For each $u \in L$ the extension $K(u) | K$ is finite, and it is immediate, because its value group and its residue field lie between those of $K$ and $L$. So it suffices to show that each finite immediate extension $L \subseteq \bar K$ of $K$ is $K$.

Step 1: the separable case. Let $L | K$ be finite, separable and immediate, and assume $L \ne K$. By (V3), $[L : K] = p^\delta$ with $\delta \ge 1$. Let $\tilde L \subseteq \bar K$ be the normal closure of $L$ over $K$, let $G$ be the Galois group of $\tilde L | K$, and let $G_L \subseteq G$ be the group of $\tilde L | L$. By the theorems of Sylow, choose a Sylow $p$-subgroup $P_1$ of $G_L$ and a Sylow $p$-subgroup $P$ of $G$ with $P_1 \subseteq P$. Then $P \cap G_L$ is a $p$-subgroup of $G_L$ that contains $P_1$, so $P \cap G_L = P_1$. Let $F_1$ and $L_1$ be the fixed fields of $P$ and $P_1$. Then $L_1 = LF_1$, $[F_1 : K] = [G : P]$ and $[L_1 : L] = [G_L : P_1]$ are prime to $p$. Since $|G| = p^\delta|G_L|$, we get $|P| = p^\delta|P_1|$, so $[L_1 : F_1] = [P : P_1] = p^\delta \ge p$.

(a) The extension $L_1 | F_1$ is immediate. Indeed, $e(L_1 | F_1)e(F_1 | K) = e(L_1 | K) = e(L_1 | L)e(L | K) = e(L_1 | L)$. The fields $L$ and $F_1$ are henselian by (V2). By (V3), $e(L_1 | L)$ divides $[L_1 : L]$, which is prime to $p$, and $e(L_1 | F_1)$ divides $[L_1 : F_1] = p^\delta$. Since $e(L_1 | F_1)$ divides $e(L_1 | L)$, it is $1$. The same argument gives $f(L_1 | F_1) = 1$.

(b) Since $P_1 \ne P$, there is a maximal proper subgroup $Q$ of $P$ with $P_1 \subseteq Q$. By (V5), $Q$ is normal in $P$ and $[P : Q] = p$. Let $M$ be the fixed field of $Q$. Then $F_1 \subseteq M \subseteq L_1$, and $M | F_1$ is a Galois extension of degree $p$. By (V4), $M = F_1(\vartheta)$ with $z = \vartheta^p - \vartheta \in F_1$. By (a), $M | F_1$ is immediate.

(c) By Lemma 6.23.7 there are $N$, $k'$ and $\psi$ with $F_1 \subseteq E = \psi(S_{N,k'})$. The map $\psi$ preserves the valuation, so $[E : K] = e(E | K)f(E | K)$ by Lemma 6.23.5, part 2. By (V3), $[F_1 : K] = e(F_1 | K)f(F_1 | K)$, because $p \nmid [F_1 : K]$. If $\vartheta \in E$, then $M \subseteq E$, and with (V1) for $E | M$ we get $[E : K] = e(E | M)f(E | M)e(F_1 | K)f(F_1 | K) \le [E : M][F_1 : K] = [E : K]/p$, which is false. So $\vartheta \notin E$. A basis of $E$ over $F_1$ spans $EM$ over $M$, so $[EM : M] \le [E : F_1]$. With (V1),
$$e(EM | K)f(EM | K) = e(EM | M)f(EM | M)e(F_1 | K)f(F_1 | K) \le [E : F_1][F_1 : K] = [E : K] = e(E | K)f(E | K).$$
The left side is $e(EM | E)f(EM | E)e(E | K)f(E | K)$, so $EM | E$ is immediate. Here $EM = E(\vartheta)$. The map $\psi$ is an isomorphism of valued fields of $S_{N,k'}$ onto $E$. It extends to an isomorphism of an algebraic closure $\bar S$ of $S_{N,k'}$ onto $\bar K$, and by (V2) the extension preserves the valuations. Let $\vartheta_0 \in \bar S$ be the preimage of $\vartheta$. Then $\vartheta_0 \notin S_{N,k'}$, $\vartheta_0^p - \vartheta_0 \in S_{N,k'}$, and $S_{N,k'}(\vartheta_0) | S_{N,k'}$ is immediate. This contradicts Lemma 6.23.6. So $L = K$.

Step 2: the general case. Let $L | K$ be finite and immediate, and let $L_s$ be the separable closure of $K$ in $L$. Then $L_s | K$ is finite, separable and immediate, so $L_s = K$ by Step 1. So $L | K$ is purely inseparable and immediate, and $L = K$ by Lemma 6.23.4. $\square$

**Remark 6.23.9 (the literature and the fields $S_{N,k'}$).**

1. Volume 5, Section 4.5, takes $k$ algebraically closed, and it says that its proofs use this hypothesis only through two facts: $k$ is perfect, and the valuation is trivial on $k$. There $K_0 = k(u_1, \dots, u_m)$ has a monomial valuation with values that are linearly independent over $\mathbb{Q}$, and Volume 5, Corollary 4.5.6, states: "The field $K = K_0^h$ is henselian, defectless and algebraically maximal. Each pseudo Cauchy sequence in $K$ with no limit in $K$ is of transcendental type." Its proof uses the generalized stability theorem [Kuh10, Theorem 1.1]. By Volume 5, Lemma 4.5.1, with $u_i = x_i$, the henselization $K_0^h$ lies in the field of the admissible series, which is our toric base $K$. The field $k(x)$ is dense in $K$, so $K$ is the completion of $K_0^h$. Corollary 4.5.6 is a statement on the henselization, and Theorem 6.23.8 is a statement on the completion. We do not deduce one from the other in this text.
2. The same statement holds for each field $S_{N,k'}$. Put $y_i = x_i^{1/N}$. The map $b \mapsto Nb$ identifies $\Lambda$ with $\mathbb{Z}^m$, and $\langle w, b\rangle = \langle w/N, Nb\rangle$. So $S_{N,k'}$ is the toric base for the perfect field $k'$, the variables $y_i$ and the weights $w/N$, which are linearly independent over $\mathbb{Q}$. So Theorem 6.23.8 holds for $S_{N,k'}$, and Lemma 6.23.6 is a special case of it.

Status: part 1 compares statements, and the quotation is from Volume 5. Part 2 is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

**Corollary 6.23.10 (transcendental type).**

1. Each pseudo Cauchy sequence in $K$ with no limit in $K$ is of transcendental type.
2. Let $(c_l)_{l \ge 0}$ be a sequence in $k^\times$, and let $(a_l)_{l \ge 0}$ be a sequence in $\mathbb{Z}^m$ whose levels $\rho_l = \langle w, a_l\rangle$ increase strictly, with $\rho_\infty = \sup_l\rho_l < \infty$. Put $t_j = \sum_{l < j}c_lx^{a_l} \in K$ and $\tau = \sum_{l \ge 0}c_lx^{a_l}$. Then $\tau \in H \setminus K$, and $(t_j)_{j \ge 0}$ is a pseudo Cauchy sequence with $\nu(t_{j+1} - t_j) = \rho_j$. Its limits in $H$ are the elements $y$ with $\nu(y - \tau) \ge \rho_\infty$; in particular $\tau$ is a limit. It has no limit in $K$, so it is of transcendental type.
3. For each real $r$ and each sequence $(\kappa_l)$ of classes in $\mathbb{Z}^m/p\mathbb{Z}^m$ there are $a_l \in \kappa_l$ with $\rho_l \in (r - 2^{-l}, r - 2^{-l-1})$ for each $l$. They satisfy the conditions of part 2 with $\rho_\infty = r$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. Part 1 for an arbitrary pseudo Cauchy sequence is new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* (1) The field $K$ is complete of rank one, so henselian (V2), and its values are real. If a pseudo Cauchy sequence in $K$ with no limit in $K$ were of algebraic type, Lemma 6.23.3 would give a proper immediate algebraic extension of $K$. This contradicts Theorem 6.23.8.

(2) The levels of the support of $\tau$ are the strictly increasing $\rho_l$, so they are well ordered and $\tau \in H$. They are infinitely many below $\rho_\infty$, so $\tau \notin K$. The exponents $a_l$ are pairwise different. For $m' < l$ we get $\nu(t_l - t_{m'}) = \nu(\sum_{m' \le i < l}c_ix^{a_i}) = \rho_{m'}$. So for $n < m' < l$ we have $\nu(t_l - t_{m'}) = \rho_{m'} > \rho_n = \nu(t_{m'} - t_n)$, and $\nu(t_{j+1} - t_j) = \rho_j$. Let $y \in H$. If $\nu(y - \tau) \ge \rho_\infty$, then $\nu(y - t_j) = \nu((y - \tau) + (\tau - t_j)) = \rho_j$, since $\nu(\tau - t_j) = \rho_j < \rho_\infty$. So $y$ is a limit by Lemma 6.23.2, part 2. Conversely, if $y$ is a limit, then $\nu(y - t_j) = \rho_j$ for each $j$, so $\nu(y - \tau) \ge \min(\rho_j, \rho_j) = \rho_j$ for each $j$, and $\nu(y - \tau) \ge \rho_\infty$. Let $y \in K$ be a limit. Then $y$ and $\tau$ have the same coefficients at each exponent of level less than $\rho_\infty$. The series $\tau$ has infinitely many such terms, and $y \in K$ has finitely many. This is false. So there is no limit in $K$, and part 1 applies.

(3) The levels of the class $\kappa_l$ are a coset of $p\Gamma_0$, so they are dense in $\mathbb{R}$. Choose $a_l \in \kappa_l$ with its level in the open interval $(r - 2^{-l}, r - 2^{-l-1})$. These intervals are disjoint and increase with $l$, so the $\rho_l$ increase strictly, and their supremum is $r$. $\square$

### The immediate extension

For the rest of the section we fix $(c_l)$, $(a_l)$, $\rho_l$, $\rho_\infty$, $t_j$ and $\tau$ as in Corollary 6.23.10, part 2. Let $\mathbb{F}$ be the closure of $K(\tau)$ in $H$. It is a closed subfield of the complete field $H$, so it is complete. For $\mathbb{F}$ we write $d(s) = d_{\mathbb{F}}(s)$.

**Lemma 6.23.11 (values along the sequence).**

1. Let $P \in K[T]$ with $P \ne 0$. There are $\beta \in \Gamma_0$ and $j_0$ such that $\nu(P(t_j)) = \beta$ and $\nu(P(\tau) - P(t_j)) > \beta$ for each $j \ge j_0$. So $\nu(P(\tau)) = \beta$, and $\tau$ is transcendental over $K$. If $P' \ne 0$, then $\nu(P'(\tau)) > \nu(P(\tau)) - \rho_j$ for each $j \ge j_0$, so $\nu(P'(\tau)) > \nu(P(\tau)) - \rho_\infty$.
2. The extension $\mathbb{F} | K$ is immediate: $\Gamma_{\mathbb{F}} = \Gamma_0$, and the residue field of $\mathbb{F}$ is $k$. The ring $K[\tau]$ is dense in $\mathbb{F}$.
3. There is exactly one derivation $\partial_T$ of $\mathbb{F}$ with $\partial_T = 0$ on $K$, $\partial_T(\tau) = 1$ and $\nu(\partial_Th) \ge \nu(h) - \rho_\infty$ for each $h \in \mathbb{F}$. For $h \in K(\tau)$ with $h \ne 0$ the inequality is strict. Also $|\partial_T| = -\rho_\infty$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* (1) The polynomials $P_i$ with $P(Y + Z) = \sum_iP_i(Y)Z^i$ lie in $K[Y]$. By Corollary 6.23.10, $(t_j)$ is of transcendental type, so each $\nu(P_i(t_j))$ is constant for large $j$. Lemma 6.23.2, part 3, with $\gamma_j = \rho_j$ and the limit $\tau$, gives $j_0$ with $\nu(P(t_j)) = \beta_0$ and $\nu(P(\tau) - P(t_j)) \ge \mu_j > \beta_0$ for $j \ge j_0$, and $\nu(P(\tau)) = \beta_0$. Put $\beta = \beta_0$. It is the value of the nonzero element $P(t_j)$ of $K$, so $\beta \in \Gamma_0$, and $P(\tau) \ne 0$. Here $P_1 = P'$. If $P' \ne 0$, the same lemma for $P'$ gives $\nu(P'(\tau)) = \beta_1$, and $\beta_1 + \rho_j \ge \mu_j > \beta_0$ for $j \ge j_0$, after we enlarge $j_0$. Since $\rho_j < \rho_\infty$, we get $\beta_1 > \beta_0 - \rho_j > \beta_0 - \rho_\infty$.

(2) Let $h = P(\tau)/Q(\tau) \in K(\tau)$ with $h \ne 0$. By part 1, $\nu(h) = \nu(P(t_j)) - \nu(Q(t_j)) \in \Gamma_0$, and $h = (P(t_j)/Q(t_j))(1 + \varepsilon)$ with $\nu(\varepsilon) > 0$ for large $j$. If $\nu(h) = 0$, then $h$ and $P(t_j)/Q(t_j) \in K$ have the same residue. So $K(\tau) | K$ is immediate, and so is $\mathbb{F} | K$ by (V1), because $K(\tau)$ is dense in $\mathbb{F}$. For the density of $K[\tau]$, let $Q \ne 0$, and put $q = Q(t_j)$ for a large $j$. Then $u = 1 - Q(\tau)/q \in K[\tau]$ has $\nu(u) > 0$ by part 1, and $1/Q(\tau) = q^{-1}\sum_{n \ge 0}u^n$. The partial sums lie in $K[\tau]$. So $1/Q(\tau)$ lies in the closure of $K[\tau]$, which is a ring. So $K(\tau)$ and $\mathbb{F}$ lie in the closure of $K[\tau]$.

(3) By Lemma 6.10.4, part 2, with the zero derivation of $K$ and $c = 1$, there is exactly one derivation $\partial_T$ of $K(\tau)$ with $\partial_T = 0$ on $K$ and $\partial_T(\tau) = 1$; it has $\partial_T(P(\tau)) = P'(\tau)$. By part 1, $\nu(\partial_Th) > \nu(h) - \rho_\infty$ for $h = P(\tau) \ne 0$. For $h = P(\tau)/Q(\tau)$ we have $\partial_Th = (P'(\tau)Q(\tau) - P(\tau)Q'(\tau))/Q(\tau)^2$, and the value of the numerator is larger than $\nu(P(\tau)) + \nu(Q(\tau)) - \rho_\infty$. So $\nu(\partial_Th) > \nu(h) - \rho_\infty$ on $K(\tau)$. So $\partial_T$ maps Cauchy sequences to Cauchy sequences, and it extends by continuity to an additive map of the closure $\mathbb{F}$ into $\mathbb{F}$, with $\nu(\partial_Th) \ge \nu(h) - \rho_\infty$. The product rule holds on $K(\tau)$, so it holds on $\mathbb{F}$ by continuity. A derivation with the bound is continuous, and it is fixed on $K(\tau)$, so it is unique. Finally $\nu(\partial_Th) - \nu(h) \ge -\rho_\infty$ for $h \ne 0$, and for $h = \tau - t_j$ we get $\nu(1) - \rho_j = -\rho_j$, which tends to $-\rho_\infty$. So $|\partial_T| = -\rho_\infty$. $\square$

### Derivations and the p-basis

For $i = 1, \dots, m$ and $j \ge 0$ put $D_i^{(j)} = D_i - D_i(\tau - t_j)\partial_T$, with $D_i$ of Lemma 6.23.1, part 3. It is a derivation of $\mathbb{F}$ into $H$.

**Lemma 6.23.12 (the derivations $D_i^{(j)}$).**

1. $D_i^{(j)}$ maps $\mathbb{F}$ into $\mathbb{F}$, so it is a derivation of $\mathbb{F}$. It is $D_i$ on $K$, $D_i^{(j)}(\tau) = D_i(t_j)$, $D_i^{(j)}(\tau - t_j) = 0$, $D_i^{(j)}(x_l) = x_l$ for $l = i$ and $D_i^{(j)}(x_l) = 0$ for $l \ne i$.
2. $\nu(D_i^{(j)}h) \ge \nu(h) + \rho_j - \rho_\infty$ for each $h \in \mathbb{F}$. So $|D_i^{(j)}| \ge \rho_j - \rho_\infty$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* (2) We have $\nu(D_i(\tau - t_j)) \ge \nu(\tau - t_j) = \rho_j$ by Lemma 6.23.1, part 3. With Lemma 6.23.11, part 3, $\nu(D_i^{(j)}h) \ge \min(\nu(h), \rho_j + \nu(h) - \rho_\infty) = \nu(h) + \rho_j - \rho_\infty$, since $\rho_j < \rho_\infty$.

(1) On $K$ we have $\partial_T = 0$, so $D_i^{(j)} = D_i$, and $D_i(K) \subseteq K$. Also $D_i^{(j)}(\tau) = D_i(\tau) - D_i(\tau - t_j) = D_i(t_j) \in K$, and $D_i^{(j)}(t_j) = D_i(t_j)$, so $D_i^{(j)}(\tau - t_j) = 0$. So $D_i^{(j)}(\sum_np_n\tau^n) = \sum_nD_i(p_n)\tau^n + \sum_nnp_n\tau^{n-1}D_i(t_j)$ lies in $K[\tau]$. By part 2 the map $D_i^{(j)}$ is continuous. So it maps the closure $\mathbb{F}$ of $K[\tau]$ (Lemma 6.23.11, part 2) into the closed set $\mathbb{F}$. The values on $x_l$ come from Lemma 6.23.1, part 3. $\square$

We write $\operatorname{dlog}x_i = x_i^{-1}dx_i$ in $\Omega_{\mathbb{F}}$ (Section 6.19, (K2)), and $V = \bigoplus_i\mathbb{F}\operatorname{dlog}x_i$.

**Proposition 6.23.13 (the $p$-basis and the coordinates).**

1. The field $k(\tau, x)$ is dense in $\mathbb{F}$.
2. $\mathbb{F} = \mathbb{F}^p(\tau, x_1, \dots, x_m)$ and $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$. For each $j$, the families $(\tau, x_1, \dots, x_m)$ and $(\tau - t_j, x_1, \dots, x_m)$ are $p$-bases of $\mathbb{F}$.
3. For each $j$, the derivations $\partial_T, D_1^{(j)}, \dots, D_m^{(j)}$ are a basis of $\operatorname{Der}(\mathbb{F})$, the forms $d(\tau - t_j), \operatorname{dlog}x_1, \dots, \operatorname{dlog}x_m$ are a basis of $\Omega_{\mathbb{F}}$, and the two bases are dual. For each $s \in \mathbb{F}$
$$ds = \partial_T(s)\,d(\tau - t_j) + \sum_iD_i^{(j)}(s)\operatorname{dlog}x_i.$$
4. The field $\mathbb{F}$ is complete, its valuation has rank one and is trivial on $k$, its residue field is $k$, and its value group $\Gamma_0$ has the rational rank $m$. The elements $\tau, x_1, \dots, x_m$ are algebraically independent over $k$, and the values $\nu(x_i) = w_i$ are linearly independent over $\mathbb{Q}$. So $\mathbb{F}$ has the properties of Definition 6.11.7 and of the analytic regime, with our perfect field $k$ in place of the field of the chapter. If $k$ is algebraically closed, then $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, with the rational coordinate system $(\tau, x)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* (1) The field $k(x)$ is dense in $K$ by Lemma 6.23.1, part 1. Let $P = \sum_np_nT^n \in K[T]$ and let $p'_n \in k(x)$. Then $\nu(P(\tau) - \sum_np'_n\tau^n) \ge \min_n(\nu(p_n - p'_n) + n\nu(\tau))$, and this is as large as we like. So $k(x)[\tau]$ is dense in $K[\tau]$, which is dense in $\mathbb{F}$ by Lemma 6.23.11, part 2.

(2) The field $\mathbb{F}^p$ is closed in $\mathbb{F}$ by (P1). The field $\mathbb{F}^p(\tau, x)$ is finite over $\mathbb{F}^p$, so it is complete by (V1) and closed in $\mathbb{F}$. It contains $k = k^p$, $\tau$ and $x$, so it contains the dense subfield $k(\tau, x)$, and it is $\mathbb{F}$. So $[\mathbb{F} : \mathbb{F}^p] \le p^{m+1}$. Put $\zeta = (\tau - t_j, x_1, \dots, x_m)$. Since $t_j \in k[x^{\pm 1}] \subseteq \mathbb{F}^p(x)$, we have $\mathbb{F}^p(\zeta) = \mathbb{F}^p(\tau, x) = \mathbb{F}$. We show that $\zeta$ is $p$-independent, as in the proof of (K4). Each derivation is $0$ on $\mathbb{F}^p$. If some $\zeta_r$ lies in $\mathbb{F}^p(\zeta_{r'} : r' \ne r) = \mathbb{F}^p[\zeta_{r'} : r' \ne r]$, write it as a polynomial in the other $\zeta_{r'}$ with coefficients in $\mathbb{F}^p$. For $\zeta_0 = \tau - t_j$ apply $\partial_T$: it gives $1$ on the left and $0$ on the right. For $\zeta_i = x_i$ apply $D_i^{(j)}$: it gives $x_i \ne 0$ on the left and $0$ on the right, by Lemma 6.23.12, part 1. So $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$, and $\zeta$ is a $p$-basis. So is $(\tau, x)$, since it generates $\mathbb{F}$ over $\mathbb{F}^p$ and has $m + 1$ elements.

(3) Now Section 6.19 applies to $\mathbb{F}$ with $N = m + 1$ and the $p$-basis $\zeta$. By (K1), $\operatorname{Der}(\mathbb{F})$ has the dimension $m + 1$, and by (K2) the forms $d\zeta_0, \dots, d\zeta_m$ are a basis of $\Omega_{\mathbb{F}}$. So $d(\tau - t_j)$ and the $\operatorname{dlog}x_i$ are a basis. By Lemmas 6.23.11 and 6.23.12, $\partial_T(\tau - t_j) = 1$, $\partial_T(\operatorname{dlog}x_i) = x_i^{-1}\partial_T(x_i) = 0$, $D_i^{(j)}(\tau - t_j) = 0$ and $D_i^{(j)}(\operatorname{dlog}x_l) = x_l^{-1}D_i^{(j)}(x_l)$, which is $1$ for $l = i$ and $0$ otherwise. So the $m + 1$ derivations are dual to a basis of $\Omega_{\mathbb{F}}$, they are linearly independent, and they are a basis of $\operatorname{Der}(\mathbb{F})$. A form is a linear map on $\operatorname{Der}(\mathbb{F})$, so it is fixed by its values on this basis. Both sides of the formula take the value $\partial_T(s)$ at $\partial_T$ and the value $D_i^{(j)}(s)$ at $D_i^{(j)}$.

(4) Completeness and the residue field and the value group come from Lemma 6.23.11, part 2, and from $H$. The rational rank of $\Gamma_0$ is $m$ by (Q). The monomials $x^a$ are pairwise different elements of $H$, so they are linearly independent over $k$, and $x_1, \dots, x_m$ are algebraically independent over $k$. The element $\tau$ is transcendental over $K \supseteq k(x)$ by Lemma 6.23.11, part 1. Density is part 1, and the analytic regime is part 2. $\square$

### The norm and the distances

**Proposition 6.23.14 (bounds for the norm).** Let $|\cdot|$ be the norm of Definition 6.19.2 on $\Omega_{\mathbb{F}}$.

1. $|\sum_ig_i\operatorname{dlog}x_i| = \min_i\nu(g_i)$ for all $g_1, \dots, g_m \in \mathbb{F}$.
2. $|d(\tau - t_j)| \ge \rho_j$ for each $j$.
3. $|\omega| \le \nu(\partial_T(\omega)) + \rho_\infty$ for each $\omega \in \Omega_{\mathbb{F}}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. It uses Proposition 6.19.3 with its status.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.19.3, parts 1 and 3, $|\operatorname{dlog}x_i| = -w_i + d(x_i) \ge -w_i + \nu(x_i - 0^p) = 0$. So $|\sum_ig_i\operatorname{dlog}x_i| \ge \min_i(\nu(g_i) + |\operatorname{dlog}x_i|) \ge \min_i\nu(g_i)$. Let $\omega = \sum_ig_i\operatorname{dlog}x_i$ and fix $l$. The derivation $D_l^{(j)}$ is not $0$, and $D_l^{(j)}(\omega) = g_l$. By Definition 6.19.2 and Lemma 6.23.12, part 2, $|\omega| \le \nu(g_l) - |D_l^{(j)}| \le \nu(g_l) + \rho_\infty - \rho_j$ for each $j$. Let $j$ tend to infinity. Then $|\omega| \le \nu(g_l)$.

(2) By Proposition 6.19.3, part 3, $|d(\tau - t_j)| = d(\tau - t_j) \ge \nu(\tau - t_j) = \rho_j$.

(3) By Definition 6.19.2 with $D = \partial_T$ and Lemma 6.23.11, part 3, $|\omega| \le \nu(\partial_T(\omega)) - |\partial_T| = \nu(\partial_T(\omega)) + \rho_\infty$. $\square$

**Theorem 6.23.15 (the distance formula).** For each $s \in \mathbb{F}$
$$d_{\mathbb{F}}(s) = \min\bigl(d_H(s), \nu(\partial_Ts) + \rho_\infty\bigr) = \min\bigl(\nu(s^\circ), \nu(\partial_Ts) + \rho_\infty\bigr).$$

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. It uses Proposition 6.19.3, part 3, with its status.

This statement is not in Lean.

*Proof.* The second equality is Lemma 6.23.1, part 2. Since $\mathbb{F} \subseteq H$, $d_{\mathbb{F}}(s) \le d_H(s)$. By Proposition 6.19.3, part 3, and Proposition 6.23.14, part 3, $d_{\mathbb{F}}(s) = |ds| \le \nu(\partial_T(ds)) + \rho_\infty = \nu(\partial_Ts) + \rho_\infty$. For the other inequality fix $j$. By Proposition 6.23.13, part 3, and Proposition 6.23.14, parts 1 and 2,
$$|ds| \ge \min\bigl(\nu(\partial_Ts) + \rho_j, \min_i\nu(D_i^{(j)}s)\bigr).$$
Here $D_i^{(j)}s = D_is - D_i(\tau - t_j)\partial_Ts$, and $\nu(D_i(\tau - t_j)\partial_Ts) \ge \rho_j + \nu(\partial_Ts)$. By Lemma 6.23.1, part 3, $\min_i\nu(D_is) = d_H(s)$. So $d_{\mathbb{F}}(s) \ge \min(d_H(s), \nu(\partial_Ts) + \rho_j)$ for each $j$. Let $j$ tend to infinity. $\square$

**Proposition 6.23.16 (the distance from $d\tau$ to $V$).**

1. For $g_1, \dots, g_m \in \mathbb{F}$ and $v = \sum_ig_i\operatorname{dlog}x_i$ we have $|d\tau - v| = \min(\rho_\infty, \min_i\nu(D_i\tau - g_i))$, where $D_i\tau - g_i \in H$.
2. $\sup_{v \in V}|d\tau - v| = \rho_\infty$. The supremum is attained at $v = \sum_ig_i\operatorname{dlog}x_i$ if and only if $\nu(D_i\tau - g_i) \ge \rho_\infty$ for each $i$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The exact formula of part 1 is new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* (1) Put $\alpha_i = \nu(D_i\tau - g_i)$ and $\alpha = \min_i\alpha_i$. Fix $j$. By Proposition 6.23.13, part 3, with $s = \tau$, and $D_i^{(j)}(\tau) = D_i(t_j)$, we get $d\tau = d(\tau - t_j) + \sum_iD_i(t_j)\operatorname{dlog}x_i$. So $d\tau - v = d(\tau - t_j) + \sum_i(D_i(t_j) - g_i)\operatorname{dlog}x_i$. Here $D_i(t_j) - g_i = (D_i\tau - g_i) - D_i(\tau - t_j)$, and $\nu(D_i(\tau - t_j)) \ge \rho_j$. So $\nu(D_i(t_j) - g_i) \ge \min(\alpha, \rho_j)$, and by Proposition 6.23.14, parts 1 and 2, $|d\tau - v| \ge \min(\rho_j, \alpha)$. Let $j$ tend to infinity: $|d\tau - v| \ge \min(\rho_\infty, \alpha)$. For the upper bound, $\partial_T(d\tau - v) = 1$, so $|d\tau - v| \le \rho_\infty$ by Proposition 6.23.14, part 3. Let $\alpha_l < \rho_\infty$ for some $l$. For large $j$ we have $\rho_j > \alpha_l$, so $\nu(D_l(t_j) - g_l) = \alpha_l$. Then $D_l^{(j)}(d\tau - v) = D_l(t_j) - g_l$, and by Definition 6.19.2 and Lemma 6.23.12, part 2, $|d\tau - v| \le \alpha_l + \rho_\infty - \rho_j$. Let $j$ tend to infinity: $|d\tau - v| \le \alpha_l$. So $|d\tau - v| \le \min(\rho_\infty, \alpha)$.

(2) By part 1 each $|d\tau - v|$ is at most $\rho_\infty$, with equality if and only if $\alpha \ge \rho_\infty$. For $v_j = \sum_iD_i(t_j)\operatorname{dlog}x_i \in V$ we have $\nu(D_i\tau - D_i(t_j)) \ge \rho_j$, so $|d\tau - v_j| \ge \rho_j$. These numbers tend to $\rho_\infty$. $\square$

### Two kinds

**Definition 6.23.17 (the kinds (A) and (NA)).** The field $\mathbb{F}$, with the element $\tau$, is *of the kind (A)* if there are $g_1, \dots, g_m \in \mathbb{F}$ with $\nu(D_i\tau - g_i) \ge \rho_\infty$ for each $i$. Otherwise it is *of the kind (NA)*. By Proposition 6.23.16, part 2, $\mathbb{F}$ is of the kind (A) if and only if the supremum $\sup_{v \in V}|d\tau - v| = \rho_\infty$ is attained. A basis $\omega_0, \dots, \omega_m$ of $\Omega_{\mathbb{F}}$ is *orthogonal* if $|\sum_if_i\omega_i| = \min_i(\nu(f_i) + |\omega_i|)$ for all $f_0, \dots, f_m \in \mathbb{F}$, as for the basis $(dt, dx)$ of Proposition 6.19.22, part 2. By Proposition 6.23.19, part 4, the kind depends only on the valued field $\mathbb{F}$.

This statement is not in Lean.

**Theorem 6.23.18 (the kind (NA)).** Let $\mathbb{F}$ be of the kind (NA).

1. $|\omega| \in \Gamma_0$ for each $\omega \in \Omega_{\mathbb{F}}$ with $\omega \ne 0$. For each $\omega \notin V$ there is $v \in V$ with $|\omega - v| > |\omega|$. The space $\Omega_{\mathbb{F}}$ has no orthogonal basis.
2. For each $s \in \mathbb{F} \setminus \mathbb{F}^p$ we have $d_H(s) < \nu(\partial_Ts) + \rho_\infty$ and $d_{\mathbb{F}}(s) = d_H(s) = \nu(s^\circ)$. So $\mathbb{F} \cap H^p = \mathbb{F}^p$.
3. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, let $q$ be the element of the support of $s^\circ$ of the least level, and put $\mu = [s]_q$. There is $b \in \mathbb{F}$ with $\nu(s - b^p - \mu x^q) > \langle w, q\rangle$. Then $\nu(s - b^p) = \langle w, q\rangle \notin p\Gamma_0$, and $d_{\mathbb{F}}(s) = \langle w, q\rangle$ is attained at $b$. If $k$ is algebraically closed, then $s \in \mathcal{S}$, so $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. It uses Definition 6.19.2 and Proposition 6.19.3 with their status. The last claim of part 3 uses Lemma 6.11.12, part 2, and so Proposition 6.11.11, part 5, with its status; that part depends on Proposition 3.50.7, Lemma 3.50.10 and Theorem 3.47.2. The group $\Gamma_0$ is finitely generated, so case (a) of Theorem 3.47.2 is not used.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.23.13, part 3, $d\tau = d(\tau - t_j) + v_j$ with $v_j \in V$, so $(d\tau, \operatorname{dlog}x_1, \dots, \operatorname{dlog}x_m)$ is a basis of $\Omega_{\mathbb{F}}$. For $0 \ne \omega \in V$ the norm is $\min_i\nu(g_i) \in \Gamma_0$ by Proposition 6.23.14, part 1. Let $\omega \notin V$. Then $\omega = a(d\tau - v_0)$ with $a \in \mathbb{F}^\times$ and $v_0 \in V$. By the kind (NA) and Proposition 6.23.16, part 1, $|d\tau - v_0| = \min_i\nu(D_i\tau - g_i) < \rho_\infty$, where $v_0 = \sum_ig_i\operatorname{dlog}x_i$. This is the value of a nonzero element of $H$, so it lies in $\Gamma_0$, and $|\omega| = \nu(a) + |d\tau - v_0| \in \Gamma_0$ by Proposition 6.19.3, part 1. By Proposition 6.23.16, part 2, there is $v' \in V$ with $|d\tau - v'| > |d\tau - v_0|$. Put $v = a(v' - v_0) \in V$. Then $\omega - v = a(d\tau - v')$, and $|\omega - v| > |\omega|$.

Now let $\omega_0, \dots, \omega_m$ be an orthogonal basis. Each $|\omega_i|$ lies in $\Gamma_0 = \Gamma_{\mathbb{F}}$, so we can replace $\omega_i$ by $c_i\omega_i$ with $\nu(c_i) = -|\omega_i|$. The new basis is orthogonal, and $|\sum_if_i\omega_i| = \min_i\nu(f_i)$. From Proposition 6.19.3, part 1, we get the usual rule $|\omega + \omega'| = \min(|\omega|, |\omega'|)$ if $|\omega| \ne |\omega'|$. Let $A_0 = \{\omega : |\omega| \ge 0\}$ and $A_+ = \{\omega : |\omega| > 0\}$. Then $A_0 = \bigoplus_i\mathcal{O}\omega_i$ and $A_+ = \bigoplus_i\mathfrak{m}\omega_i$, where $\mathcal{O}$ and $\mathfrak{m}$ are the valuation ring and its maximal ideal. So $A_0/A_+$ is a vector space of dimension $m + 1$ over the residue field $k$. Let $W$ be the image of $V \cap A_0$. By Proposition 6.23.14, part 1, $V \cap A_0$ is the set of the $\sum_ig_i\operatorname{dlog}x_i$ with $\nu(g_i) \ge 0$. Each such $g_i$ is $\lambda_i + \varepsilon_i$ with $\lambda_i \in k$ and $\nu(\varepsilon_i) > 0$, and $\sum_i\varepsilon_i\operatorname{dlog}x_i \in A_+$. So $W$ is spanned by the images of the $m$ forms $\operatorname{dlog}x_i$, and $\dim W \le m$. Choose $\omega \in A_0$ whose image is not in $W$. Then $\omega \notin A_+$, so $|\omega| = 0$, and $\omega \notin V$. Let $v \in V$. If $|v| < 0$, then $|\omega - v| = |v| < 0$. If $|v| \ge 0$, then $v \in V \cap A_0$, and $\omega - v \in A_0$ has an image that is not $0$, so $|\omega - v| = 0$. In both cases $|\omega - v| \le |\omega|$. This contradicts the second claim. So there is no orthogonal basis.

(2) Let $s \notin \mathbb{F}^p$. If $\partial_Ts = 0$, then Theorem 6.23.15 gives $d_{\mathbb{F}}(s) = d_H(s)$, and $d_{\mathbb{F}}(s)$ is real by (D1). So $d_H(s) < \infty = \nu(\partial_Ts) + \rho_\infty$. Let $\partial_Ts \ne 0$. By Proposition 6.23.13, part 3, $ds = \partial_T(s)(d\tau - v_0)$ for some $v_0 \in V$. In the kind (NA), $|d\tau - v_0| < \rho_\infty$, so $d_{\mathbb{F}}(s) = |ds| < \nu(\partial_Ts) + \rho_\infty$. By Theorem 6.23.15 the minimum is then $d_H(s)$, so $d_{\mathbb{F}}(s) = d_H(s) < \nu(\partial_Ts) + \rho_\infty$. If $s \in \mathbb{F} \cap H^p$ and $s \notin \mathbb{F}^p$, then $d_{\mathbb{F}}(s) = d_H(s) = \infty$, against (D1). So $\mathbb{F} \cap H^p = \mathbb{F}^p$.

(3) By part 2, $s^\circ \ne 0$, so $q$ exists and $\mu \ne 0$. Put $s_1 = s - \mu x^q \in \mathbb{F}$. If $s_1 \in \mathbb{F}^p$, take $b$ with $b^p = s_1$. Otherwise $s_1^\circ = s^\circ - \mu x^q$ has only terms of level larger than $\langle w, q\rangle$, so by part 2, $d_{\mathbb{F}}(s_1) = \nu(s_1^\circ) > \langle w, q\rangle$, and there is $b \in \mathbb{F}$ with $\nu(s_1 - b^p) > \langle w, q\rangle$. In both cases $\nu(s - b^p - \mu x^q) > \langle w, q\rangle = \nu(\mu x^q)$, so $\nu(s - b^p) = \langle w, q\rangle$. If $\langle w, q\rangle = \langle w, pa\rangle$ with $a \in \mathbb{Z}^m$, then $q = pa$ by (Q), which is false since $q \notin p\mathbb{Z}^m$. So $\langle w, q\rangle \notin p\Gamma_0$, and by (E2) of Section 6.16, $d_{\mathbb{F}}(s)$ is attained at $b$. If $k$ is algebraically closed, then $\mathbb{F}$ is a rational complete field by Proposition 6.23.13, part 4, and Lemma 6.11.12, part 2, gives $s \in \mathcal{S}$. $\square$

**Proposition 6.23.19 (the kind (A)).** Let $\mathbb{F}$ be of the kind (A), with $g_1, \dots, g_m \in \mathbb{F}$ and $\nu(D_i\tau - g_i) \ge \rho_\infty$. Put $\tilde D_i = D_i^{(j)} + (g_i - D_i(t_j))\partial_T$ and $\omega_0 = d\tau - \sum_ig_i\operatorname{dlog}x_i$.

1. $\tilde D_i$ does not depend on $j$. On $\mathbb{F}$ it is $D_i - (D_i\tau - g_i)\partial_T$. It is a derivation of $\mathbb{F}$, and $|\tilde D_i| \ge 0$.
2. The basis $(\omega_0, \operatorname{dlog}x_1, \dots, \operatorname{dlog}x_m)$ of $\Omega_{\mathbb{F}}$ is dual to $(\partial_T, \tilde D_1, \dots, \tilde D_m)$, and it is orthogonal: $|a\omega_0 + \sum_if_i\operatorname{dlog}x_i| = \min(\nu(a) + \rho_\infty, \min_i\nu(f_i))$ for all $a, f_i \in \mathbb{F}$. In particular $|\omega_0| = \rho_\infty$.
3. $d_{\mathbb{F}}(s) = \min(\nu(\partial_Ts) + \rho_\infty, \min_i\nu(\tilde D_is))$ for each $s \in \mathbb{F}$.
4. So $\mathbb{F}$ is of the kind (A) if and only if $\Omega_{\mathbb{F}}$ has an orthogonal basis. The kind depends only on the valued field $\mathbb{F}$, and not on the choice of $\tau$.

Status: parts 1 to 3 are new in this text. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found after the repairs. Part 4 is new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* (1) $D_i^{(j)} + (g_i - D_i(t_j))\partial_T = D_i - D_i(\tau - t_j)\partial_T + (g_i - D_i(t_j))\partial_T = D_i - (D_i\tau - g_i)\partial_T$. The left side is a derivation of $\mathbb{F}$ by Lemmas 6.23.11 and 6.23.12. For $h \in \mathbb{F}$, $\nu(\tilde D_ih) \ge \min(\nu(D_ih), \nu(D_i\tau - g_i) + \nu(\partial_Th)) \ge \min(\nu(h), \rho_\infty + \nu(h) - \rho_\infty) = \nu(h)$.

(2) We have $\partial_T(\omega_0) = 1$ and $\partial_T(\operatorname{dlog}x_i) = 0$. By part 1, $\tilde D_i(\tau) = D_i\tau - (D_i\tau - g_i) = g_i$ and $\tilde D_i(x_l) = D_i(x_l)$. So $\tilde D_i(\operatorname{dlog}x_l)$ is $1$ for $l = i$ and $0$ otherwise, and $\tilde D_i(\omega_0) = g_i - g_i = 0$. So the bases are dual. Let $\omega = a\omega_0 + \sum_if_i\operatorname{dlog}x_i$. By Definition 6.19.2 with $\partial_T$ and with $\tilde D_i \ne 0$, $|\omega| \le \nu(a) - |\partial_T| = \nu(a) + \rho_\infty$ and $|\omega| \le \nu(f_i) - |\tilde D_i| \le \nu(f_i)$. By Proposition 6.23.16, part 1, $|\omega_0| = \rho_\infty$. With Proposition 6.19.3, part 1, and Proposition 6.23.14, part 1, $|\omega| \ge \min(\nu(a) + \rho_\infty, \min_i\nu(f_i))$.

(3) By the duality, $ds = \partial_T(s)\omega_0 + \sum_i\tilde D_i(s)\operatorname{dlog}x_i$: both sides take the same values on the basis $(\partial_T, \tilde D_i)$. Then use part 2 and Proposition 6.19.3, part 3.

(4) Part 2 gives an orthogonal basis in the kind (A), and Theorem 6.23.18, part 1, excludes it in the kind (NA). The norm of Definition 6.19.2 is defined from the derivations of $\mathbb{F}$ and from $\nu$ only. $\square$

**Example 6.23.20 (a field of the kind (A)).** Let $e \in \mathbb{Z}^m$, and let $a_l \in e + p\mathbb{Z}^m$ for each $l$; such sequences exist by Corollary 6.23.10, part 3. Then $D_i\tau = e_i\tau$, so $\mathbb{F}$ is of the kind (A) with $g_i = e_i\tau$ and $\nu(D_i\tau - g_i) = \infty$. Put $\theta = x^{-e}\tau = \sum_lc_lx^{a_l - e}$. Then $\theta \in \mathbb{F} \cap H^p$, $x^e\,d\theta = \omega_0$, $\theta \notin \mathbb{F}^p$, and $d_{\mathbb{F}}(\theta) = \rho_\infty - \langle w, e\rangle$. This distance is not attained.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* Each $a_{l,i}$ is $e_i$ in $\mathbb{F}_p$, so $D_i\tau = \sum_la_{l,i}c_lx^{a_l} = e_i\tau$. The support of $\theta$ lies in $p\mathbb{Z}^m$, so $\theta \in H^p$ by Lemma 6.23.1, part 2. By (K2), $d\theta = x^{-e}d\tau + \tau\,d(x^{-e}) = x^{-e}(d\tau - \sum_ie_i\tau\operatorname{dlog}x_i) = x^{-e}\omega_0$. So $d\theta \ne 0$, and $\theta \notin \mathbb{F}^p$ by (K3). By Proposition 6.19.3, parts 1 and 3, and Proposition 6.23.19, part 2, $d_{\mathbb{F}}(\theta) = |d\theta| = -\langle w, e\rangle + \rho_\infty$. Let $b \in \mathbb{F}$. Then $\theta - b^p \in H^p$ is not $0$, so it is $c^p$ with $c \in H$, and $\nu(\theta - b^p) = p\nu(c) \in p\Gamma_0 = p\Gamma_{\mathbb{F}}$. The residue field $k$ is perfect. By (E4) of Section 6.19 there is $b' \in \mathbb{F}$ with $\nu(\theta - b'^p) > \nu(\theta - b^p)$. So no $b$ attains the distance. $\square$

### Dissociated exponents

We say that the sequence $(a_l)$ is *dissociated*, or has (D), if $\|a_l\| \ge l(1 + \max_{l' < l}\|a_{l'}\|)$ for each $l \ge 1$.

**Lemma 6.23.21 (dissociated sequences exist).** Let $r$ be real, let $(\kappa_l)$ be a sequence of classes in $\mathbb{Z}^m/p\mathbb{Z}^m$, and put $I_l = (r - 2^{-l}, r - 2^{-l-1})$. Let $n \ge 0$, and let $a_0, \dots, a_{n-1} \in \mathbb{Z}^m$ with $a_l \in \kappa_l$ and $\langle w, a_l\rangle \in I_l$ for $l < n$, and with the inequality of (D) for $1 \le l < n$. Then the sequence extends to a sequence $(a_l)_{l \ge 0}$ with these properties for each $l$. For $n = 0$ this gives sequences with (D) and $\rho_\infty = r$ in any given classes.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The form with a given beginning is new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* Let $l \ge n$, and assume $a_0, \dots, a_{l-1}$ are chosen. The levels of $\kappa_l$ are dense in $\mathbb{R}$, so infinitely many levels of elements of $\kappa_l$ lie in $I_l$, and by (Q) they belong to infinitely many elements of $\kappa_l$. Only finitely many $a \in \mathbb{Z}^m$ have $\|a\|$ below a given bound. So there is $a_l \in \kappa_l$ with $\langle w, a_l\rangle \in I_l$ and $\|a_l\| \ge l(1 + \max_{l' < l}\|a_{l'}\|)$. As in Corollary 6.23.10, part 3, the levels increase strictly to $r$. $\square$

**Lemma 6.23.22 (short relations).** Assume (D). Let $S \ge 1$ be an integer, let $(n_l)_{l \ge 0}$ be integers, finitely many not $0$, with $\sum_l|n_l| \le S$, and let $\sum_ln_la_l = b$ with $b \in \mathbb{Z}^m$. Then $n_l = 0$ for each $l \ge \max(S, \|b\| + 1)$.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* Assume the contrary, and let $L$ be the largest index with $n_L \ne 0$. Then $L \ge \max(S, \|b\| + 1) \ge 1$. Put $M_L = \max_{l < L}\|a_l\|$. From $n_La_L = b - \sum_{l < L}n_la_l$ and $|n_L| \ge 1$ we get $\|a_L\| \le |n_L|\|a_L\| \le \|b\| + (S - |n_L|)M_L \le \|b\| + (S - 1)M_L$. By (D), $\|a_L\| \ge L + LM_L$. Since $L > \|b\|$, $L > S - 1$ and $M_L \ge 0$, we get $L + LM_L > \|b\| + (S - 1)M_L$. This is a contradiction. $\square$

**Lemma 6.23.23 (coefficients at the exponents $a_l$).** Assume (D).

1. Let $i \ge 1$ and $b \in \mathbb{Z}^m$. For each $l \ge \max(i + 1, \|b\| + 1)$ we have $[\tau^i]_{a_l - b} = ic_l[\tau^{i-1}]_{-b}$. Here $\tau^0 = 1$.
2. Let $P \in K[T]$. Then $[P(\tau)]_{a_l} = [P'(\tau)]_0\,c_l$ for each large $l$.
3. Let $h \in \mathbb{F}$. Then $[h]_{a_l} = [\partial_Th]_0\,c_l$ for each large $l$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The form $[\partial_Th]_0$ of the constant in part 3 is new in this text and had a check of the same kind, and no false step was found.

This statement is not in Lean.

*Proof.* (1) By the finite sums of Lemma 6.10.1, part 1, $[\tau^i]_{a_l - b}$ is the sum of $c_{l_1}\cdots c_{l_i}$ over the tuples $(l_1, \dots, l_i)$ with $a_{l_1} + \dots + a_{l_i} = a_l - b$. For such a tuple put $n_{l'} = |\{r : l_r = l'\}| - \delta_{l'l}$. Then $\sum_{l'}n_{l'}a_{l'} = -b$ and $\sum_{l'}|n_{l'}| \le i + 1$. By Lemma 6.23.22 with $S = i + 1$, $n_{l'} = 0$ for $l' \ge \max(i + 1, \|b\| + 1)$. Since $l$ is such an index, $l$ occurs exactly once in the tuple, and the other entries are less than $\max(i + 1, \|b\| + 1) \le l$. The other $i - 1$ entries form a tuple with the sum $-b$. Conversely, each position $r$ and each $(i - 1)$-tuple with the sum $-b$ give such a tuple, with $l$ at the position $r$. An $(i - 1)$-tuple with the sum $-b$ does not contain $l$: for $i = 1$ it is empty, and for $i \ge 2$ Lemma 6.23.22 with $S = i - 1$ shows that its entries are less than $\max(i - 1, \|b\| + 1) \le l$. So the sum is $ic_l[\tau^{i-1}]_{-b}$.

(2) Write $P = \sum_{i=0}^np_iT^i$. The support of $\tau^i$ has its levels in $[i\rho_0, i\rho_\infty)$. For $i \ge 1$ let $B_i$ be the finite set of the $b \in \operatorname{supp}(p_i)$ with $\langle w, b\rangle < \rho_\infty - i\rho_0$. If $[\tau^i]_{a_l - b} \ne 0$, then $\langle w, a_l - b\rangle \ge i\rho_0$, so $\langle w, b\rangle \le \rho_l - i\rho_0$, and $b \in B_i$. If $[\tau^{i-1}]_{-b} \ne 0$, then $\langle w, b\rangle \le -(i - 1)\rho_0 < \rho_\infty - i\rho_0$, so again $b \in B_i$. So for each large $l$, by part 1 for the finitely many $b \in B_i$, $[p_i\tau^i]_{a_l} = \sum_{b \in B_i}[p_i]_b[\tau^i]_{a_l - b} = ic_l\sum_{b \in B_i}[p_i]_b[\tau^{i-1}]_{-b} = c_l[ip_i\tau^{i-1}]_0$. The element $p_0 \in K$ has finitely many terms of level below $\rho_\infty$, and the $a_l$ are pairwise different with levels below $\rho_\infty$, so $[p_0]_{a_l} = 0$ for large $l$. The sum over $i$ gives the claim.

(3) By Lemma 6.23.11, part 2, there is $P \in K[T]$ with $\nu(h - P(\tau)) > \rho_\infty$. Then $h$ and $P(\tau)$ have the same coefficients at the $a_l$, whose levels are less than $\rho_\infty$. By Lemma 6.23.11, part 3, $\nu(\partial_Th - P'(\tau)) \ge \nu(h - P(\tau)) - \rho_\infty > 0$, so $[\partial_Th]_0 = [P'(\tau)]_0$. Now use part 2. $\square$

**Theorem 6.23.24 (the kind for dissociated exponents).** If the classes of the $a_l$ modulo $p\mathbb{Z}^m$ are constant for large $l$, then $\mathbb{F}$ is of the kind (A). Assume (D). Then $\mathbb{F}$ is of the kind (A) if and only if the classes of the $a_l$ modulo $p\mathbb{Z}^m$ are constant for large $l$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* Let $a_l \in e + p\mathbb{Z}^m$ for $l \ge l_0$. Then $D_i\tau = e_i\tau + \sum_{l < l_0}(a_{l,i} - e_i)c_lx^{a_l}$, and this lies in $\mathbb{F}$. Take $g_i = D_i\tau$; then $\nu(D_i\tau - g_i) = \infty$. Conversely, assume (D) and the kind (A), with $g_i \in \mathbb{F}$ and $\nu(D_i\tau - g_i) \ge \rho_\infty$. The levels of the $a_l$ are less than $\rho_\infty$, so $[g_i]_{a_l} = [D_i\tau]_{a_l} = a_{l,i}c_l$, with $a_{l,i}$ taken in $\mathbb{F}_p$. By Lemma 6.23.23, part 3, there is $\lambda_i \in k$ with $[g_i]_{a_l} = \lambda_ic_l$ for large $l$. Since $c_l \ne 0$, the image of $a_{l,i}$ in $\mathbb{F}_p$ is $\lambda_i$ for large $l$. This holds for each $i$, so the class of $a_l$ is constant for large $l$. $\square$

**Corollary 6.23.25 (fields of the kind (NA)).** Let $r$ be real, and let $\kappa \ne \kappa'$ be two classes in $\mathbb{Z}^m/p\mathbb{Z}^m$. By Lemma 6.23.21 there is a sequence $(a_l)$ with (D), with $\rho_\infty = r$, with $a_l \in \kappa$ for even $l$ and $a_l \in \kappa'$ for odd $l$. For each choice of the $c_l \in k^\times$ the field $\mathbb{F}$ is of the kind (NA). So $\Omega_{\mathbb{F}}$ has no orthogonal basis, $\mathbb{F} \cap H^p = \mathbb{F}^p$, and for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ the distance $d_{\mathbb{F}}(s) = d_H(s)$ is attained. Together with Example 6.23.20, both kinds occur for each perfect field $k$, each $m \ge 2$ and each $w$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* The classes are not constant for large $l$, so Theorem 6.23.24 gives the kind (NA). The rest is Theorem 6.23.18. $\square$

### An example with numbers

**Example 6.23.26 (numbers for $p = 3$ and $m = 2$).** Let $p = 3$, $m = 2$, $w = (1, \sqrt 2)$, $c_l = 1$ for each $l$, and $r = 0$. So the level of $a = (a_1, a_2)$ is $a_1 + a_2\sqrt 2$, and $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt 2$. We give each level to eight decimal places, with $\sqrt 2 = 1.41421356\ldots$. The intervals of Lemma 6.23.21 are $I_0 = (-1, -1/2)$, $I_1 = (-1/2, -1/4)$, $I_2 = (-1/4, -1/8)$, $I_3 = (-1/8, -1/16)$ and $I_4 = (-1/16, -1/32)$.

1. A field of the kind (NA). Take $a_0 = (-5, 3)$ with the level $-0.75735931$ and the class $(1, 0)$ modulo $3$; $a_1 = (-6, 4)$ with the level $-0.34314575$ and the class $(0, 1)$; $a_2 = (55, -39)$ with the level $-0.15432893$ and the class $(1, 0)$; $a_3 = (270, -191)$ with the level $-0.11479041$ and the class $(0, 1)$; $a_4 = (1120, -792)$ with the level $-0.05714140$ and the class $(1, 0)$. Each level lies in its interval $I_l$. The inequalities of (D) are $\|a_1\| = 6 \ge 1 \cdot (1 + 5) = 6$, $\|a_2\| = 55 \ge 2 \cdot (1 + 6) = 14$, $\|a_3\| = 270 \ge 3 \cdot (1 + 55) = 168$ and $\|a_4\| = 1120 \ge 4 \cdot (1 + 270) = 1084$. For $l \ge 5$ choose $a_l$ by Lemma 6.23.21, with the class $(1, 0)$ for even $l$ and $(0, 1)$ for odd $l$. Then $\tau = \sum_lx^{a_l}$, and $D_1\tau = \sum_{l\text{ even}}x^{a_l}$ and $D_2\tau = \sum_{l\text{ odd}}x^{a_l}$. By Corollary 6.23.25, $\mathbb{F}$ is of the kind (NA): $\Omega_{\mathbb{F}}$ has no orthogonal basis, $\mathbb{F} \cap H^3 = \mathbb{F}^3$, and each distance is attained. The proof of Theorem 6.23.24, applied to the index $i = 1$ alone, gives more: no $g \in \mathbb{F}$ has $\nu(g - D_1\tau) \ge 0$, because the first coordinates of the $a_l$ are alternately $1$ and $0$ modulo $3$.
2. Two distances in this field. No $a_l$ lies in $3\mathbb{Z}^2$, so $\tau^\circ = \tau$, and Theorem 6.23.15 gives $d_{\mathbb{F}}(\tau) = \min(\rho_0, \nu(1) + 0) = \rho_0 = -5 + 3\sqrt 2$, attained at $b = 0$. The least term of $\tau^2$ is $x^{2a_0} = x^{(-10, 6)}$ with the coefficient $1$, and $(-10, 6) \notin 3\mathbb{Z}^2$. So $d_H(\tau^2) = 2\rho_0$, and $\nu(\partial_T\tau^2) = \nu(2\tau) = \rho_0$. So $d_{\mathbb{F}}(\tau^2) = \min(2\rho_0, \rho_0) = 2\rho_0 = -10 + 6\sqrt 2$, since $\rho_0 < 0$.
3. A coefficient. Let $h = x_1^5x_2^{-3}\tau^2 = x^{-a_0}\tau^2$. Then $[h]_{a_l} = [\tau^2]_{a_l - b}$ with $b = (5, -3)$ and $\|b\| = 5$. By Lemma 6.23.23, part 1, with $i = 2$, for $l \ge \max(3, 6) = 6$ we get $[h]_{a_l} = 2[\tau]_{a_0} = 2$. This agrees with Lemma 6.23.23, part 3: $\partial_Th = 2x^{-a_0}\tau$, and $[\partial_Th]_0 = 2[\tau]_{a_0} = 2$.
4. A field of the kind (A). Take all $a_l$ in the class $(1, 0)$: $a_0 = (-5, 3)$; $a_1 = (25, -18)$ with the level $-0.45584412$; $a_2 = (55, -39)$; $a_3 = (-191, 135)$ with the level $-0.08116908$; $a_4 = (-1031, 729)$ with the level $-0.03831303$; and for $l \ge 5$ further $a_l$ in this class with the level in $I_l$. These five vectors also satisfy the inequalities of (D): $25 \ge 6$, $55 \ge 52$, $191 \ge 168$ and $1031 \ge 768$. Example 6.23.20 with $e = (1, 0)$ gives $D_1\tau = \tau$ and $D_2\tau = 0$, so $\mathbb{F}$ is of the kind (A) with $g_1 = \tau$ and $g_2 = 0$. The element $\theta = x_1^{-1}\tau$ has the exponents $(-6, 3)$, $(24, -18)$, $(54, -39)$, $(-192, 135)$, $(-1032, 729)$ and so on, all in $3\mathbb{Z}^2$. So $\theta \in \mathbb{F} \cap H^3$, $\theta \notin \mathbb{F}^3$, and $d_{\mathbb{F}}(\theta) = \rho_\infty - \langle w, (1, 0)\rangle = -1$. This distance is not attained, although $-1 \in \Gamma_0$. Also $d_{\mathbb{F}}(\tau) = \min(\rho_0, 0) = \rho_0$ by Theorem 6.23.15.

Status: the numbers are new in this text. The levels were computed with 45 significant digits; the classes and the inequalities of (D) are integer arithmetic. They had one check inside the project by a reader of the project who did not write them, with exact arithmetic for each comparison, and the numbers agree. The conclusions follow from the statements above.

This statement is not in Lean.

### What this gives for (UP)

**Remark 6.23.27 (what this gives for (UP)).** Let $k$ be algebraically closed. By Proposition 6.23.13, part 4, each field $\mathbb{F}$ of this section is a rational complete field of rational rank $m$ of the analytic regime. Its value group is $\Gamma_0$, which is free of rank $m$, so $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 = m$. By Proposition 6.12.1, part 2, $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$, so (UP) holds for each such field. The field is not in the open class, and by Corollary 6.12.2, part 2, no field with a finitely generated value group is. So the fields of this section give no new case of (UP). Proposition 6.12.1, part 2, depends on Theorem 5.1.1, with the status given there. For the kind (NA), Theorem 6.23.18, part 3, gives $s \in \mathcal{S}$ by a direct argument through Lemma 6.11.12, part 2, because each distance is attained at an element $b$ with $\nu(s - b^p) \notin p\Gamma_0$. For the kind (A), the element $\theta$ of Example 6.23.20 lies in $\mathcal{S}$ by Proposition 6.12.1, part 2, although its distance is not attained. So in these fields a distance that is not attained does not mark an element outside $\mathcal{S}$. For a perfect field $k$ that is not algebraically closed, the chapter does not define rational complete fields or the set $\mathcal{S}$, and the section gives only the statements on distances and norms.

Status: the remark combines Proposition 6.12.1, Corollary 6.12.2 and Lemma 6.11.12, part 2, with the statements of this section. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

### What this section does not prove

- It does not prove (UP) for any $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 and Problem 6.1.2 by another route. It does not prove local uniformization or resolution of singularities in any new case.
- The fields of this section have the value group $\Gamma_0$, which is finitely generated. For an algebraically closed $k$ they are not in the open class (Remark 6.23.27). The section says nothing on immediate extensions of the toric base with a value group that is not finitely generated, and nothing on the fields of the open class.
- It does not decide the kind of $\mathbb{F}$ for sequences without (D), except in the case of Theorem 6.23.24 where the classes are constant for large $l$.
- It does not deduce Theorem 6.23.8 from Volume 5, Corollary 4.5.6, or conversely, and it does not compare Theorem 6.23.8 with the literature beyond Remark 6.23.9.
- It does not describe the key polynomials of $\tau$ over the toric base.
- For a perfect field $k$ that is not algebraically closed, it gives no statement on rational complete fields or on the set $\mathcal{S}$.

### Status

- Lemmas 6.23.1, 6.23.4 to 6.23.7, 6.23.11, 6.23.12 and 6.23.21 to 6.23.23, Theorems 6.23.8, 6.23.15, 6.23.18 and 6.23.24, Corollaries 6.23.10 and 6.23.25, Propositions 6.23.13, 6.23.14, 6.23.16 and 6.23.19 and Example 6.23.20 are new in this text. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found after the repairs, which are in the text. No outside expert has read them, and they are not in a journal. The check was in the form of this text.
- The repairs of that check: the scope of the field $k$ (the statements on rational complete fields and on $\mathcal{S}$ need an algebraically closed $k$); the proof through (E4) that the distance of Example 6.23.20 is not attained; the places of the standard facts; the extension of Theorem 6.23.8 to the fields $S_{N,k'}$ in Remark 6.23.9, part 2; the comparison with Volume 5, Corollary 4.5.6; the reason for the claim on $D_1\tau$ in Example 6.23.26, part 1; the sentences of the introduction on the kind (A), on the series $\tau$ and on Proposition 6.12.1, part 2; the dependencies of the last claim of Theorem 6.23.18, part 3; the wording on Theorem 6.23.8.
- The check covered also these parts, which are new in this text: the form of Lemmas 6.23.2 and 6.23.3 and of Corollary 6.23.10, part 1, for an arbitrary pseudo Cauchy sequence; the proofs of the second claim of (V4), of the fact in (V5), and of (V6); the identification of $K$ and of $S_{N,k'}$ with fields of Lemma 6.10.1, part 4; the step by step proof of Lemma 6.23.5, part 3; the field $k'$ without a Galois condition in Lemma 6.23.7; the exact formula of Proposition 6.23.16, part 1; Proposition 6.23.19, part 4; the constant $[\partial_Th]_0$ in Lemma 6.23.23, part 3; the form of Lemma 6.23.21 with a given beginning; Remarks 6.23.9, part 2, and 6.23.27; the numbers of Example 6.23.26, which were computed again with exact arithmetic for each comparison.
- Theorem 6.23.8 is expected to be known, and we do not claim it as new. In the first item, new in this text refers to its proof. We did not find it in this form, and we give a direct proof.
- The statements on the norm take Definition 6.19.2, Proposition 6.19.3 and the facts (K1) to (K4) and (E4) of Section 6.19 as given, with their status. Proposition 6.19.3, part 3, depends on Proposition 6.15.10. Remark 6.23.27 and the last claim of Theorem 6.23.18, part 3, take Proposition 6.12.1, Corollary 6.12.2 and Lemma 6.11.12, part 2, as given, with their status. Proposition 6.12.1, part 2, depends on Theorem 5.1.1, and Lemma 6.11.12, part 2, depends on Proposition 6.11.11, part 5.
- No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The toric base is the completion of the field $k(x_1, \dots, x_m)$ for a monomial valuation of rational rank $m$. Its henselization is algebraically maximal by Volume 5, Corollary 4.5.6, which rests on the generalized stability theorem [Kuh10]. Theorem 6.23.8 is the same property for the completion, with a direct proof: a Sylow argument reduces the separable case to an Artin-Schreier extension of a field $S_{N,k'}$ of series, and the support of the series shows that such an extension is not immediate. The step from algebraic maximality to the transcendental type is the theorem of Kaplansky [Kap42, Theorem 3], as quoted in Section 3.23; we wrote out its proof in Lemmas 6.23.2 and 6.23.3. The study of the fields $\mathbb{F}$ uses the norm of Section 6.19 and the two derivations $D_i$ and $\partial_T$, in the same way as Section 6.19 uses the derivations of Section 6.10 for its base field. The two kinds show that the orthogonal basis of Proposition 6.19.22 is not a general feature of rational complete fields: in the kind (NA) the norm has no orthogonal basis, and still each distance is attained.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the unique extension of the valuation and the fundamental inequality, through (F1) and (F4) of Section 6.1; henselian fields and Hensel's lemma, through fact (b) of Section 3.45.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their types, through Section 3.23, and Theorem 3, as quoted in Section 3.23, whose proof we write out in Lemmas 6.23.2 and 6.23.3. We did not compare the statements with the paper.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter VI, Section 6 (the theorem of Artin and Schreier), as cited in Volume 5, Section 4.7.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6, only in Remark 6.23.9.
