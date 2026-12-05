---
title: A tower family with an irrational distance
nodes: []
sources: [Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A tower family with an irrational distance

This section gives base fields of rational rank one in the open class with an irrational distance to the $p$-th powers, so it gives a positive answer to Problem 6.19.26 (Theorem 6.20.15). Let $g = (g_i)_{i \ge 0}$ be a sequence of positive integers, put $n_r = g_0 + \dots + g_{r-1}$, and let $t = \sum_{l \ge 1}x^{q_l}$ with $q_l = \sum_{r=1}^lp^{-n_r}$, an element of the Hahn field $H$ of Section 6.10. Let $\mathbb{F}_0$ be the closure of $F = k(x, t)$ in $H$. The tails of $t$ satisfy one relation, the tower relation $y_i^{p^{g_i}} = x(1 + y_{i+1})$ (Lemma 6.20.1). If $g$ is eventually periodic, then $\mathbb{F}_0$ is a field of Laurent series and has the $p$-degree $p$ (Proposition 6.20.4). If $g$ is not eventually periodic, then $\mathbb{F}_0$ has the value group $\mathbb{Z}[1/p]$, it is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(t, x)$ (Corollary 6.20.14), and $d_0(t) \le \alpha = \sum_{r \ge 1}p^{-n_r}$, an irrational number (Proposition 6.20.7). Under a condition (R) on $g$ we get $d_0(t) = \alpha$ (Theorem 6.20.10). The sequence $g_0 = 1$, $g_l = 1 + v_2(l)$ has (R) (Example 6.20.11). The section also gives a mixed tie over these base fields, and the element with the tie lies in $\mathcal{S}$ (Proposition 6.20.17).

The section does not prove (UP) for any $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. It gives no element that is not decided: each tie that it gives is a tie of an element of $\mathcal{S}$. It does not compute $d_0(x)$. So it does not decide whether a pure tie exists over these base fields (Corollary 6.20.16). The positive answer to Problem 6.19.26 rests on one line by line check inside the project, as the status lines say.

### The setting and the notation

We use the conventions of Section 6.10. So $k$ is algebraically closed of characteristic $p > 0$, $H = k((x^{\mathbb{Q}}))$ with $\nu(w) = \min\operatorname{supp}(w)$, and $\Omega_H$ is a completion of an algebraic closure of $H$ (Lemma 6.10.1, part 5). For a subfield $F \subseteq H$, $\hat F$ is its closure in $H$. We compute algebraic closures, the fields $C_K$ and distances in $\Omega_H$. For a subfield $K$, $\tilde K$ is the algebraic closure of $K$ in $\Omega_H$, $C_K$ is the closure of $\tilde K$, and $C_t = C_{k(t)}$. The distance to a set equals the distance to its closure, and $u \in C_K$ if and only if $\operatorname{dist}(u, \tilde K) = \infty$ (Section 6.10, after Lemma 6.10.1). The field $k((x))$ is the closure of $k(x)$, and its value group is $\mathbb{Z}$.

We use the facts (F1) and (F4) of Section 6.1: a finite extension of a complete field of rank one is complete, and the valuation has exactly one extension to it; the fundamental inequality $[L : K] \ge e(L | K)f(L | K)$ for a finite extension $L | K$ of valued fields; a dense subfield has the same value group and the same residue field. For a valued field $L$ of characteristic $p$ with real values and $h \in L$ we put $d_L(h) = \operatorname{dist}(h, L^p)$, as in Section 6.16. We use the facts (E1) and (E2) and Lemma 6.16.17, parts 1 and 2, of Section 6.16, and the fact (E4) of Section 6.19, for such fields $L$.

Let $g = (g_i)_{i \ge 0}$ be a sequence of integers $g_i \ge 1$. Put $n_0 = 0$, $n_i = g_0 + \dots + g_{i-1}$ and $P_i = p^{g_i}$. For $l \ge 0$ put $s_i(l) = g_i + \dots + g_{i+l-1}$, so $s_i(0) = 0$, $s_i(l) \ge l$ and $n_{i+l} - n_i = s_i(l)$. The letter $s$ in $s_i(l)$ is not the invariant $s$ of Section 6.1. Put
$$E_i(l) = \sum_{r=1}^lp^{-s_i(r)}, \qquad \alpha_i = \lim_{l \to \infty}E_i(l), \qquad q_l = \sum_{r=1}^lp^{-n_r}, \qquad \alpha = \sum_{r \ge 1}p^{-n_r},$$
so $E_i(0) = 0$ and $q_0 = 0$. Put
$$y_i = \sum_{l \ge 1}x^{E_i(l)}, \qquad u_i = 1 + y_i, \qquad t = y_0, \qquad F = k(x, t), \qquad \mathbb{F}_0 = \hat F.$$
The support of $y_i$ is an increasing sequence, so it is well ordered, and $y_i \in H$. For $j \ge 0$ put $t_j = \sum_{l=1}^jx^{q_l}$, so $t_0 = 0$, and $N_j = p^{n_j}q_j$. We write $d_0(h) = d_{\mathbb{F}_0}(h) = \operatorname{dist}(h, \mathbb{F}_0^p)$ for $h \in \mathbb{F}_0$, and $\Gamma_0$ for the value group of $\mathbb{F}_0$. For an integer $l \ge 1$, $v_2(l)$ is the exponent of $2$ in $l$.

The tail of $g$ at $i$ is the sequence $(g_{i+r})_{r \ge 0}$. The numbers $s_i(l)$, $E_i(l)$ and $\alpha_i$ and the series $y_i$ depend only on the tail at $i$. The sequence $g$ is *eventually periodic* if there are $i_0 \ge 0$ and $c \ge 1$ with $g_{i+c} = g_i$ for each $i \ge i_0$. An eventually periodic sequence is bounded.

For the spectator coordinates of Section 6.16 we write $z$, and Section 6.16 writes $y$. We change the letter because $y_i$ has another meaning here. So for a finite set $J$ and weights $w$ the field $\mathbb{F}_0\langle z\rangle$ is the field $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2, with $z$ in place of $y$. The coefficients $g_a$ and the numbers $e_a$ are those of Section 6.16, before Lemma 6.16.7, and $D_0 = \{d_0(h) : h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p\}$, as in Section 6.16.

### The tower

**Lemma 6.20.1 (the tower relation).** Let $i \ge 0$.

1. $P_iE_i(l) = 1 + E_{i+1}(l - 1)$ for each $l \ge 1$. Also $E_i(l) < \alpha_i \le 1/(p - 1)$, $\alpha_i = p^{-g_i}(1 + \alpha_{i+1})$ and $\alpha_i = p^{n_i}(\alpha - q_i)$. In particular $\alpha_0 = \alpha$, $E_0(l) = q_l$ and $t = \sum_{l \ge 1}x^{q_l}$.
2. $y_i^{P_i} = xu_{i+1}$, $\nu(y_i) = p^{-g_i}$ and $\nu(u_i) = 0$.
3. Let $j \ge 0$. Then $N_j$ is an integer, $t_j^{p^{n_j}} \in k[x]$, and $(t - t_j)^{p^{n_j}} = t^{p^{n_j}} - t_j^{p^{n_j}} = x^{N_j}y_j$. So $y_j \in F$, and $F \subseteq H_{\mathbb{Z}[1/p]}$.

Status: elementary. It is new in this text. It had no separate check: the line by line check inside the project by a reader of the project who did not write it read it as a step of the proofs that use it, and no false step was found. The identity of part 1 and the relation of part 2 on the exponents were also computed inside the project with exact arithmetic, for $p = 2$ and $p = 3$, for $i = 0$ to $11$ and the sequence of Example 6.20.11, part 2; this computation is not a proof.

This statement is not in Lean.

*Proof.* (1) We have $s_i(1) = g_i$, and $s_i(r) - g_i = s_{i+1}(r - 1)$ for $r \ge 2$. So $P_iE_i(l) = \sum_{r=1}^lp^{g_i - s_i(r)} = 1 + \sum_{r=2}^lp^{-s_{i+1}(r-1)} = 1 + E_{i+1}(l - 1)$. Each term of $E_i(l)$ is positive, so $E_i(l) < E_i(l + 1) \le \alpha_i$. Since $s_i(r) \ge r$, we get $\alpha_i \le \sum_{r \ge 1}p^{-r} = 1/(p - 1)$. The limit of the identity for $l \to \infty$ gives $P_i\alpha_i = 1 + \alpha_{i+1}$. Next, $\alpha - q_i = \sum_{r > i}p^{-n_r}$ and $n_r - n_i = s_i(r - i)$, so $p^{n_i}(\alpha - q_i) = \sum_{r' \ge 1}p^{-s_i(r')} = \alpha_i$. For $i = 0$ we have $n_0 = 0$, $q_0 = 0$ and $s_0(r) = n_r$, so $\alpha_0 = \alpha$ and $E_0(l) = q_l$.

(2) By Lemma 6.10.1, part 3, applied $g_i$ times, $y_i^{P_i} = \sum_{l \ge 1}x^{P_iE_i(l)}$, because all coefficients are $1$. By part 1 this is $\sum_{l \ge 1}x^{1 + E_{i+1}(l-1)} = x(1 + \sum_{l \ge 2}x^{E_{i+1}(l-1)}) = x(1 + y_{i+1})$, since $E_{i+1}(0) = 0$. The least exponent of $y_i$ is $E_i(1) = p^{-g_i}$. So $\nu(y_i) = p^{-g_i} > 0$ and $\nu(u_i) = 0$.

(3) For $r \le j$ we have $n_r \le n_j$, so $p^{n_j}q_l = \sum_{r=1}^lp^{n_j - n_r}$ is a positive integer for $1 \le l \le j$. So $N_j$ is an integer, and $t_j^{p^{n_j}} = \sum_{l=1}^jx^{p^{n_j}q_l} \in k[x]$ by Lemma 6.10.1, part 3. For $l > j$ we have $p^{n_j}q_l = N_j + \sum_{r=j+1}^lp^{-(n_r - n_j)} = N_j + E_j(l - j)$, because $n_r - n_j = s_j(r - j)$. So $t^{p^{n_j}} - t_j^{p^{n_j}} = \sum_{l > j}x^{N_j + E_j(l-j)} = x^{N_j}y_j$. The first equality holds because the characteristic is $p$. So $y_j = x^{-N_j}(t^{p^{n_j}} - t_j^{p^{n_j}}) \in F$. The exponents of $t$ lie in $\mathbb{Z}[1/p]$, so $x, t \in H_{\mathbb{Z}[1/p]}$, and this set is a subfield by Lemma 6.10.1, part 1. $\square$

**Lemma 6.20.2 (the digits of $\alpha$).** The number $\alpha$ is rational if and only if $g$ is eventually periodic.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after one repair. The repair is in the proof of the converse: the case with finitely many digits $0$ was added. The count of the digits $1$ in a window of length $\kappa$ in that proof is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* Put $a_N = 1$ if $N = n_i$ for some $i \ge 1$, and $a_N = 0$ for the other integers $N \ge 1$. The numbers $n_i$ with $i \ge 1$ are pairwise different positive integers, because $g_i \ge 1$. So $\alpha = \sum_{N \ge 1}a_Np^{-N}$ is an expansion of $\alpha$ in base $p$.

Let $g$ be eventually periodic, with $i_0$ and $c$. Put $\kappa = s_{i_0}(c)$. For $i \ge i_0$ the number $s_i(c)$ is the sum of $c$ consecutive terms of a sequence of period $c$, so $n_{i+c} - n_i = s_i(c) = \kappa$. The map $i \mapsto i + c$ is a bijection from the set of the $i \ge i_0$ to the set of the $i \ge i_0 + c$. So for $N \ge n_{i_0}$ we have $a_{N+\kappa} = a_N$. An expansion in base $p$ that is eventually periodic gives a rational number, by the sum of a geometric series. So $\alpha \in \mathbb{Q}$.

Conversely, let $\alpha \in \mathbb{Q}$. Case 1: $a_N = 0$ for only finitely many $N$. Then each integer $N$ larger than some $N_0$ is some $n_i$, so $g_i = n_{i+1} - n_i = 1$ for each large $i$, and $g$ is eventually periodic with $c = 1$. Case 2: $a_N = 0$ for infinitely many $N$. Then the expansion does not end with the digit $p - 1$ repeated: for $p = 2$ it has infinitely many digits $0$, and for $p \ge 3$ the digit $p - 1$ does not occur. A real number has at most one expansion in base $p$ that does not end with the digit $p - 1$ repeated, and for a rational number this expansion is eventually periodic, by long division. So there are $N_0$ and $\kappa \ge 1$ with $a_{N+\kappa} = a_N$ for each $N \ge N_0$. Let $c$ be the number of the digits $1$ among $a_N, \dots, a_{N+\kappa-1}$ for $N \ge N_0$. This number does not depend on $N$, because a move of the window by one changes it by $a_{N+\kappa} - a_N = 0$. It is at least $1$, because there are infinitely many digits $1$. Let $i \ge 1$ with $n_i \ge N_0$. The digits $1$ in the window $\{n_i, \dots, n_i + \kappa - 1\}$ are at $n_i, \dots, n_{i+c-1}$, and $a_{n_i + \kappa} = a_{n_i} = 1$. So $n_{i+c} = n_i + \kappa$. This holds for $i$ and for $i + 1$, so $g_{i+c} = n_{i+c+1} - n_{i+c} = n_{i+1} - n_i = g_i$. So $g$ is eventually periodic. $\square$

**Lemma 6.20.3 (differences of the $y_i$).** Let $i, j \ge 0$, and assume that the tails of $g$ at $i$ and at $j$ are not equal. Let $\mu \ge 0$ be the least integer with $g_{i+\mu} \ne g_{j+\mu}$, and put $S = \max(s_i(\mu + 1), s_j(\mu + 1))$.

1. $\nu(y_i - y_j) = E_i(\mu) + p^{-S}$, and $S \ge \mu + 1$. This number has the denominator $p^S$ exactly: it is $a/p^S$ with an integer $a$ not divisible by $p$.
2. $\nu(y_i - y_j) < \min(\alpha_i, \alpha_j)$.
3. Let $g$ be not eventually periodic. Then no two tails of $g$ at different places are equal, and the numbers $S$ for the pairs $(i, j)$ with $i \ne j$ are not bounded.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* (1) For $l \le \mu$ we have $s_i(l) = s_j(l)$, so $E_i(l) = E_j(l)$, and $E_i(\mu) = E_j(\mu)$. Also $s_i(\mu + 1) - s_j(\mu + 1) = g_{i+\mu} - g_{j+\mu} \ne 0$. By symmetry let $s_i(\mu + 1) > s_j(\mu + 1)$, so $S = s_i(\mu + 1)$ and $E_i(\mu + 1) = E_i(\mu) + p^{-S} < E_j(\mu + 1)$. The first $\mu$ terms of $y_i$ and of $y_j$ are equal, and they cancel in $y_i - y_j$. The other exponents of $y_j$ are at least $E_j(\mu + 1)$, and the other exponents of $y_i$ are larger than $E_i(\mu + 1)$. So the term $x^{E_i(\mu+1)}$ does not cancel, and $\nu(y_i - y_j) = E_i(\mu + 1) = E_i(\mu) + p^{-S}$. We have $S = s_i(\mu + 1) \ge \mu + 1$. The number $E_i(\mu)$ is an integer divided by $p^{s_i(\mu)}$, and $s_i(\mu) < s_i(\mu + 1) = S$. So $E_i(\mu) + p^{-S} = (bp^{S - s_i(\mu)} + 1)/p^S$ with an integer $b$, and the numerator is not divisible by $p$.

(2) In the case of part 1, $\nu(y_i - y_j) = E_i(\mu + 1) < \alpha_i$, and $\nu(y_i - y_j) < E_j(\mu + 1) < \alpha_j$, by Lemma 6.20.1, part 1. The other case is symmetric.

(3) If the tails at $i < j$ are equal, then $g_{r + (j - i)} = g_r$ for each $r \ge i$, and $g$ is eventually periodic. If $g$ is not bounded, take $j$ with $g_j > g_0$. Then $\mu = 0$ for the pair $(0, j)$, and $S = \max(g_0, g_j) = g_j$. These numbers are not bounded. If $g_i \le B$ for each $i$, let $M \ge 1$. The $B^M + 1$ words $(g_i, \dots, g_{i+M-1})$ with $0 \le i \le B^M$ take at most $B^M$ values. So two of them, at $i \ne j$, are equal. Then $\mu \ge M$ for the pair $(i, j)$, and $S \ge \mu + 1 > M$. $\square$

**Proposition 6.20.4 (the dichotomy).**

1. Let $g$ be eventually periodic. Then $t$ is algebraic over $k(x)$, $\Gamma_F$ is cyclic, $\mathbb{F}_0$ is isomorphic to the field $k((T))$ of Laurent series over $k$, $[\mathbb{F}_0 : \mathbb{F}_0^p] = p$ and $\Gamma_0 \ne p\Gamma_0$. So $\mathbb{F}_0$ is not of the analytic regime.
2. Let $g$ be not eventually periodic. Then $t$ is transcendental over $k(x)$, $\Gamma_F = \Gamma_0 = \mathbb{Z}[1/p] = p\Gamma_0$, the residue field of $F$ and of $\mathbb{F}_0$ is $k$, and $F$ is in the Setting with $m = 1$ and $s = 0$. Also $\alpha \notin \mathbb{Q}$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repairs of that check did not touch this statement. It uses Lemmas 6.20.1 to 6.20.3, Lemma 6.10.1, parts 1 and 3, Lemma 6.10.2, part 1, and (F4). Part 1 uses the proof of Lemma 6.10.3, and not its statement, because there $F$ is not in the Setting.

This statement is not in Lean.

*Proof.* (1) Let $g_{i+c} = g_i$ for each $i \ge i_0$. Then the tails at $i_0$ and at $i_0 + c$ are equal, so $y_{i_0+c} = y_{i_0}$. By Lemma 6.20.1, part 2, $y_{i+1} = y_i^{P_i}/x - 1$ for each $i$. So $y_{i_0+c} = R(y_{i_0})$ for a polynomial $R \in k(x)[Y]$ of the degree $P_{i_0}\cdots P_{i_0+c-1} = p^{s_{i_0}(c)} \ge p$. The polynomial $R(Y) - Y$ is not $0$, and $y_{i_0}$ is a root of it. So $y_{i_0}$ is algebraic over $k(x)$. By Lemma 6.20.1, part 3, $t^{p^{n_{i_0}}} = t_{i_0}^{p^{n_{i_0}}} + x^{N_{i_0}}y_{i_0} \in k(x, y_{i_0})$. So $t$ is algebraic over $k(x)$, and $F$ is a finite extension of $k(x)$, of a degree $n$. The value group of $k(x)$ is $\mathbb{Z}$, because $\nu(x) = 1$ and $k(x) \subseteq k((x))$. By the fundamental inequality (F4) the index $e$ of $\mathbb{Z}$ in $\Gamma_F$ is at most $n$, so $\Gamma_F \subseteq (1/e)\mathbb{Z}$, and $\Gamma_F = \mathbb{Z}\gamma$ with some $\gamma > 0$. The residue field of $H$ is $k$ (Lemma 6.10.1, part 1), and $k \subseteq F$, so the residue field of $F$ is $k$. By (F4), $\mathbb{F}_0$ has the value group $\mathbb{Z}\gamma$ and the residue field $k$, and it is complete. The proof of Lemma 6.10.3 uses only these facts and an element $\pi \in F$ with $\nu(\pi) = \gamma$. So it gives an isomorphism $k((T)) \to \mathbb{F}_0$ with $T \mapsto \pi$, and $\{\pi\}$ is a $p$-basis of $\mathbb{F}_0$. So $[\mathbb{F}_0 : \mathbb{F}_0^p] = p$, and $\Gamma_0 = \mathbb{Z}\gamma \ne p\mathbb{Z}\gamma$. A field of rational rank one of the analytic regime has the $p$-degree $p^2$ (Definition 6.11.7).

(2) By Lemma 6.20.1, part 3, and Lemma 6.10.1, part 1, $\Gamma_F \subseteq \mathbb{Z}[1/p]$, and $1 = \nu(x) \in \Gamma_F$. By Lemma 6.20.1, part 3, each $y_i$ lies in $F$. By Lemma 6.20.3, parts 1 and 3, $\Gamma_F$ contains numbers $a/p^S$ with $p \nmid a$ for $S$ as large as we want. For such a number take integers $b, c$ with $ab + cp^S = 1$. Then $b(a/p^S) + c = 1/p^S \in \Gamma_F$. So $1/p^S \in \Gamma_F$ for each $S$, because $\Gamma_F$ is a group, and $\Gamma_F = \mathbb{Z}[1/p]$. By (F4), $\Gamma_0 = \Gamma_F$, and $\Gamma_0 = p\Gamma_0$ by Lemma 6.10.2, part 1. If $t$ were algebraic over $k(x)$, then the proof of part 1 would give that $\mathbb{Z}$ has a finite index in $\Gamma_F$. But $\mathbb{Z}[1/p]/\mathbb{Z}$ is infinite. So $t$ is transcendental over $k(x)$, and $F$ has the transcendence degree $2$ over $k$. The residue fields are $k$ as in part 1. So $F$ is a valued function field over $k$ of transcendence degree $2$, with a valuation of rank one, a value group of rational rank one and the residue field $k$. This is the Setting with $m = 1$, and $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 0$. By Lemma 6.20.2, $\alpha \notin \mathbb{Q}$. $\square$

### The distance of t

**Lemma 6.20.5 (algebraic approximations of $t$).** Let $a \in \Omega_H$ with $\nu(t - a) \ge \alpha$. For $j \ge 0$ put $\tilde y_j = x^{-N_j}(a^{p^{n_j}} - t_j^{p^{n_j}})$. Then $\tilde y_j \in k(x, a)$, $\tilde y_0 = a$, and $\nu(\tilde y_j - y_j) \ge \alpha_j$.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* By Lemma 6.20.1, part 3, $t_j^{p^{n_j}} \in k[x]$, so $\tilde y_j \in k(x, a)$, and $x^{N_j}y_j = t^{p^{n_j}} - t_j^{p^{n_j}}$. So $\tilde y_j - y_j = x^{-N_j}(a^{p^{n_j}} - t^{p^{n_j}}) = x^{-N_j}(a - t)^{p^{n_j}}$. Its value is at least $-N_j + p^{n_j}\alpha = p^{n_j}(\alpha - q_j) = \alpha_j$, by Lemma 6.20.1, part 1. For $j = 0$ we have $N_0 = 0$ and $t_0 = 0$, so $\tilde y_0 = a$. $\square$

**Proposition 6.20.6 (the distance of $t$ to the algebraic closure of $k(x)$).** Let $g$ be not eventually periodic. Then $\nu(t - a) < \alpha$ for each $a \in \Omega_H$ that is algebraic over $k((x))$, and
$$\operatorname{dist}(t, \widetilde{k(x)}) = \operatorname{dist}(t, \widetilde{k((x))}) = \alpha.$$
Both suprema are not attained.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repairs of that check did not touch this statement. It uses Lemmas 6.20.1, 6.20.3 and 6.20.5 and (F4).

This statement is not in Lean.

*Proof.* Lower bound. The element $t_j$ lies in $k(x^{1/p^{n_j}})$, so it is algebraic over $k(x)$, and $\nu(t - t_j) = q_{j+1}$, the least exponent of $t - t_j = \sum_{l > j}x^{q_l}$. The numbers $q_{j+1}$ tend to $\alpha$. So $\operatorname{dist}(t, \widetilde{k(x)}) \ge \alpha$, and the distance to $\widetilde{k((x))} \supseteq \widetilde{k(x)}$ is at least as large.

Upper bound. Let $a \in \Omega_H$ be algebraic over $k((x))$, and assume $\nu(t - a) \ge \alpha$. Put $E = k((x))(a)$, a finite extension of $k((x))$ of a degree $n$. The value group of $k((x))$ is $\mathbb{Z}$, so by (F4) the index of $\mathbb{Z}$ in $\Gamma_E$ is at most $n$. Let $\tilde y_j$ be as in Lemma 6.20.5. They lie in $E$. Let $i \ne j$. By Lemma 6.20.3, parts 2 and 3, $\nu(y_i - y_j) < \min(\alpha_i, \alpha_j)$. We have $\tilde y_i - \tilde y_j = (y_i - y_j) + (\tilde y_i - y_i) - (\tilde y_j - y_j)$, and by Lemma 6.20.5 the last two terms have values at least $\alpha_i$ and $\alpha_j$. So $\nu(\tilde y_i - \tilde y_j) = \nu(y_i - y_j)$, and this number lies in $\Gamma_E$. By Lemma 6.20.3, part 1, it is $a'/p^S$ with $p \nmid a'$, so its class in $\Gamma_E/\mathbb{Z}$ has the order $p^S$. So $p^S \le n$. By Lemma 6.20.3, part 3, the numbers $S$ are not bounded. This is a contradiction. So $\nu(t - a) < \alpha$ for each such $a$, and $\operatorname{dist}(t, \widetilde{k((x))}) \le \alpha$. With the lower bound, both distances are $\alpha$, and they are not attained. $\square$

**Proposition 6.20.7 (the derivation along $t$).** Let $g$ be not eventually periodic.

1. There is a continuous derivation $\bar D_t$ of $\mathbb{F}_0$ with $\nu(\bar D_th) \ge \nu(h) - \alpha$ for each $h \in \mathbb{F}_0^\times$, $\bar D_t = 0$ on $\mathbb{F}_0^p$, $\bar D_tx = 0$ and $\bar D_tt = 1$. It is the only continuous derivation $D$ of $\mathbb{F}_0$ with $Dx = 0$ and $Dt = 1$.
2. $\nu(t - w) < \alpha$ for each $w \in \mathbb{F}_0^p(x)$. So $t \notin \mathbb{F}_0^p(x)$, $\nu(t - b^p) < \alpha$ for each $b \in \mathbb{F}_0$, and $d_0(t) \le \alpha$.
3. $\nu(\bar D_th) \ge d_0(h) - \alpha$ for each $h \in \mathbb{F}_0$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repairs of that check did not touch this statement. It uses Proposition 6.20.6, Lemma 6.10.7 for $\Omega = \Omega_H$, which is algebraically closed by Lemma 6.10.1, part 5, Lemma 6.10.6 and Lemma 6.10.4, parts 1 and 2, with their status. Lemma 6.10.1, part 5, had no check by a second person. The uniqueness in part 1 is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) The field $\Omega_H$ is algebraically closed and of rank one (Lemma 6.10.1, part 5). Put $K = k(x)$ and $u = t$. Then $u$ is transcendental over $K$, and $\delta = \operatorname{dist}(t, \widetilde{k(x)}) = \alpha$ is finite, by Propositions 6.20.4, part 2, and 6.20.6. Let $D$ be the $K$-linear derivation of $F = K(t)$ with $Dt = 1$. Lemma 6.10.7 gives $\nu(Dh) \ge \nu(h) - \alpha$ for each $h \in F^\times$. Now apply Lemma 6.10.6 with $N = \mathbb{F}_0$, the dense subfield $E = F$ and $C = \alpha$. It gives a continuous extension $\bar D_t$ of $D$ to $\mathbb{F}_0$. It is a derivation with the bound of part 1, and it is $0$ on $\mathbb{F}_0^p$. Also $\bar D_tx = Dx = 0$ and $\bar D_tt = 1$. Let $D'$ be a continuous derivation of $\mathbb{F}_0$ with $D'x = 0$ and $D't = 1$. Each derivation is $0$ on the $p$-th powers, and $k = k^p$, so $D' = 0$ on $k$. So $D' = 0$ on $k[x]$, and on $k(x)$ by Lemma 6.10.4, part 1. By Lemma 6.10.4, part 2, $D'$ and $\bar D_t$ agree on $k(x)(t) = F$. Both are continuous, and $F$ is dense in $\mathbb{F}_0$. So $D' = \bar D_t$.

(2) The elements on which a derivation is $0$ form a subfield. So $\bar D_t$ is $0$ on $\mathbb{F}_0^p(x)$. Let $w \in \mathbb{F}_0^p(x)$. Then $\bar D_t(t - w) = 1$, so $t - w \ne 0$, and part 1 gives $0 = \nu(1) \ge \nu(t - w) - \alpha$. So $\nu(t - w) \le \alpha$. The value $\nu(t - w)$ lies in $\Gamma_0 \subseteq \mathbb{Q}$, and $\alpha \notin \mathbb{Q}$ by Proposition 6.20.4, part 2. So $\nu(t - w) < \alpha$. The other claims follow with $w = b^p$.

(3) If $h \in \mathbb{F}_0^p$, then $\bar D_th = 0$. Otherwise let $b \in \mathbb{F}_0$. Then $h - b^p \ne 0$, and $\bar D_th = \bar D_t(h - b^p)$ has a value at least $\nu(h - b^p) - \alpha$. Take the supremum over $b$. $\square$

**Proposition 6.20.8 (the distances of $x$ and the $y_j$).** Let $g$ be any sequence, and let $j \ge 1$.

1. Put $c_j = y_{j-1}^{p^{g_{j-1} - 1}}$. Then $c_j \in F$, $c_j^p = xu_j$, $\nu(c_j) = 1/p$ and $x - c_j^p = -xy_j$. So $d_0(x) \ge \nu(xy_j) = 1 + p^{-g_j}$.
2. Let $h \in \mathbb{F}_0$ with $d_0(h) > \nu(h)$. Then $d_0(h^{-1}) = d_0(h) - 2\nu(h)$.
3. $d_0(y_j) = d_0(x) - 1$. Here both sides can be $\infty$, and $x \in \mathbb{F}_0^p$ if and only if $y_j \in \mathbb{F}_0^p$.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.20.1, part 3, $y_{j-1} \in F$, so $c_j \in F$. By Lemma 6.20.1, part 2, $c_j^p = y_{j-1}^{P_{j-1}} = xu_j = x + xy_j$, and $\nu(c_j) = p^{g_{j-1}-1}p^{-g_{j-1}} = 1/p$. So $x - c_j^p = -xy_j$, with the value $1 + p^{-g_j}$, and $c_j \in \mathbb{F}_0$.

(2) The hypothesis gives $h \ne 0$, and there are elements $b$ with $\nu(h - b^p) > \nu(h)$; the supremum $d_0(h)$ is the supremum of $\nu(h - b^p)$ over these $b$. For such $b$ we have $\nu(b^p) = \nu(h)$, so $b \ne 0$, and $h^{-1} - b^{-p} = (b^p - h)/(hb^p)$ has the value $\nu(h - b^p) - 2\nu(h)$. So $d_0(h^{-1}) \ge d_0(h) - 2\nu(h) > -\nu(h) = \nu(h^{-1})$. So $h^{-1}$ satisfies the hypothesis, and the same argument for $h^{-1}$ gives $d_0(h) \ge d_0(h^{-1}) - 2\nu(h^{-1}) = d_0(h^{-1}) + 2\nu(h)$. So equality holds.

(3) By part 1, $y_j = c_j^px^{-1} - 1$, and $-1 = (-1)^p$ is a $p$-th power. A $p$-th power $e^p$ does not change the distance, because $b^p - e^p = (b - e)^p$ runs over $\mathbb{F}_0^p$ with $b$. By Lemma 6.16.17, part 2, for $L = \mathbb{F}_0$, $d_0(y_j) = d_0(c_j^px^{-1}) = d_0(x^{-1}) + p\nu(c_j) = d_0(x^{-1}) + 1$. By part 1, $d_0(x) \ge 1 + p^{-g_j} > 1 = \nu(x)$, so part 2 gives $d_0(x^{-1}) = d_0(x) - 2$. So $d_0(y_j) = d_0(x) - 1$. The field $\mathbb{F}_0^p$ is complete, so it is closed in $\mathbb{F}_0$, and $d_0(h) = \infty$ if and only if $h \in \mathbb{F}_0^p$. This gives the last claim. $\square$

**Lemma 6.20.9 (lower bounds from the tower).** Let $i, j \ge 0$ with $g_j > g_i$, and put $w = y_j^{p^{g_j - g_i}}$. Then $w \in F^p$, $(y_i - w)^{P_i} = x(y_{i+1} - y_{j+1})$, and
$$d_0(y_i) \ge p^{-g_i}\bigl(1 + \nu(y_{i+1} - y_{j+1})\bigr).$$

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* We have $g_j - g_i \ge 1$ and $y_j \in F$, so $w \in F^p \subseteq \mathbb{F}_0^p$. By Lemma 6.20.1, part 2, $w^{P_i} = y_j^{P_j} = xu_{j+1}$ and $y_i^{P_i} = xu_{i+1}$. So $(y_i - w)^{P_i} = y_i^{P_i} - w^{P_i} = x(y_{i+1} - y_{j+1})$. So $\nu(y_i - w) = p^{-g_i}(1 + \nu(y_{i+1} - y_{j+1}))$, and $d_0(y_i) \ge \nu(y_i - w)$. $\square$

We say that $g$ has the property (R) if for each $M \ge 1$ there is $j \ge 1$ with $g_j > g_0$ and $g_{j+l} = g_l$ for $1 \le l \le M$. The sequence $1, 2, 2, 2, \dots$ has (R), and it is periodic from $i = 1$ on. So (R) does not exclude eventually periodic sequences, and the next theorem assumes both conditions.

**Theorem 6.20.10 (an irrational distance).** Let $g$ be not eventually periodic and have (R). Then $t \notin \mathbb{F}_0^p$, and $d_0(t) = \alpha$. This number is not rational, and the distance is not attained.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repair of Lemma 6.20.2 touches it through that lemma. It uses Lemmas 6.20.1, 6.20.2, 6.20.3 and 6.20.9, Proposition 6.20.4, part 2, and Proposition 6.20.7, part 2, with their dependences, among them Lemmas 6.10.6 and 6.10.7 and Lemma 6.10.1, part 5.

This statement is not in Lean.

*Proof.* Let $M \ge 1$, and take $j$ as in (R). By Lemma 6.20.9 with $i = 0$, $d_0(t) \ge p^{-g_0}(1 + \nu(y_1 - y_{j+1}))$. The tails at $1$ and at $j + 1$ agree in the first $M$ places, because $g_{1+r} = g_{j+1+r}$ for $0 \le r \le M - 1$. They are not equal by Lemma 6.20.3, part 3. So $\mu \ge M$ for this pair, and Lemma 6.20.3, part 1, gives $\nu(y_1 - y_{j+1}) = E_1(\mu) + p^{-S} > E_1(M)$. By Lemma 6.20.1, part 1, $p^{-g_0}(1 + E_1(M)) = E_0(M + 1) = q_{M+1}$. So $d_0(t) > q_{M+1}$ for each $M$, and $d_0(t) \ge \alpha$. By Proposition 6.20.7, part 2, $\nu(t - b^p) < \alpha$ for each $b$. So $d_0(t) = \alpha$, and it is not attained. In particular $d_0(t) < \infty$, so $t \notin \mathbb{F}_0^p$. By Proposition 6.20.4, part 2, $\alpha \notin \mathbb{Q}$. $\square$

This agrees with (E4) of Section 6.19: the residue field $k$ is perfect and $\Gamma_0 = p\Gamma_0$, so no distance $d_0(h)$ with $h \notin \mathbb{F}_0^p$ is attained.

**Example 6.20.11 (sequences with (R)).** Each sequence that is not bounded is not eventually periodic.

1. Let $g_0 = 1$ and $g_l = 2 + v_2(l)$ for $l \ge 1$. Then $g$ is not bounded, and it has (R).
2. Let $g_0 = 1$ and $g_l = 1 + v_2(l)$ for $l \ge 1$. Then $g$ is not bounded, and it has (R). Here $n_1, \dots, n_{10} = 1, 2, 4, 5, 8, 9, 11, 12, 16, 17$, and $\alpha \approx 0.8503677$ for $p = 2$ and $\alpha \approx 0.4611161$ for $p = 3$.
3. Let $g_i = i + 1$. Then $n_i = i(i + 1)/2$, and $g$ is not bounded. It does not have (R): the condition fails for $M = 1$.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The decimal values of $\alpha$ were computed inside the project with exact arithmetic from partial sums; they are not proved in this text.

This statement is not in Lean.

*Proof.* An eventually periodic sequence takes only the values $g_0, \dots, g_{i_0+c-1}$, so it is bounded.

(1) We have $g_{2^K} = 2 + K$, so $g$ is not bounded. Let $M \ge 1$, and take $K$ with $2^K > M$ and $j = 2^K$. Then $g_j = 2 + K > 1 = g_0$. For $1 \le l \le M$ we have $l < 2^K$, so $v_2(2^K + l) = v_2(l)$ and $g_{j+l} = g_l$.

(2) The same argument works, with $g_j = 1 + K > 1 = g_0$, because $2^K > M \ge 1$ gives $K \ge 1$. The values $g_0, \dots, g_9$ are $1, 1, 2, 1, 3, 1, 2, 1, 4, 1$, and their partial sums give the $n_i$.

(3) $n_i = 1 + 2 + \dots + i = i(i + 1)/2$, and $g_i = i + 1$ is not bounded. For $M = 1$ the property needs $j \ge 1$ with $g_{j+1} = g_1$, so $j + 2 = 2$ and $j = 0$. This is not allowed. $\square$

### The coordinates, the p-degree and the analytic regime

**Proposition 6.20.12 (the coordinates and the $p$-degree).** Let $g$ be not eventually periodic.

1. $\mathbb{F}_0$ is complete, $\nu$ has rank one and is trivial on $k$, the residue field is $k$, the value group $\mathbb{Z}[1/p]$ has the rational rank one, $t$ and $x$ are algebraically independent over $k$, $\nu(x) = 1 \ne 0$, and $k(t, x)$ is dense in $\mathbb{F}_0$. So $\mathbb{F}_0$ satisfies Definition 6.11.7 for $m = 1$ with $(T, X) = (t, x)$, apart from the condition on the $p$-degree for the analytic regime.
2. $\mathbb{F}_0 = \mathbb{F}_0^p(x, t)$, and $[\mathbb{F}_0 : \mathbb{F}_0^p]$ is $p$ or $p^2$. It is $p^2$ if and only if $x \notin \mathbb{F}_0^p$, and then $(t, x)$ is a $p$-basis of $\mathbb{F}_0$.
3. $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2$ if and only if $x \notin C_t$, and this holds if and only if $\operatorname{dist}(x, \widetilde{k(t)}) < \infty$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repair of that check is in part 3: the proof that $x \in C_t$ gives the $p$-degree $p$ was missing, and it was added through Corollary 6.8.10. Part 1 uses Proposition 6.20.4, part 2. Part 2 uses Lemma 6.10.5 and Proposition 6.20.7, part 2; the argument of part 2 is new in this text and had no check by a second person. Part 3 uses Lemmas 6.10.6 and 6.10.7, Corollary 6.8.10 and Lemma 6.10.1, part 5, with their status. Lemma 6.10.1, part 5, had no check by a second person.

This statement is not in Lean.

*Proof.* (1) The field $H$ is complete (Lemma 6.10.1, part 2), so the closed subfield $\mathbb{F}_0$ is complete. The valuation $\nu$ of $H$ has rank one and is trivial on $k$. The residue field and the value group are those of Proposition 6.20.4, part 2. By that part, $t$ is transcendental over $k(x)$, so $t$ and $x$ are algebraically independent over $k$. The field $k(t, x) = F$ is dense in $\mathbb{F}_0$ by the definition of $\mathbb{F}_0$.

(2) The field $k$ is perfect, so $k \subseteq F^p$ and $F = F^p(x, t)$. Lemma 6.10.5 with $N = \mathbb{F}_0$, $E = F$ and $B = \{x, t\}$ gives $\mathbb{F}_0 = \mathbb{F}_0^p(x, t)$. Look at the tower $\mathbb{F}_0^p \subseteq \mathbb{F}_0^p(x) \subseteq \mathbb{F}_0^p(x, t)$. An element $h$ with $h^p$ in a field $L$ of characteristic $p$ has the degree $1$ or $p$ over $L$, because its minimal polynomial divides $Y^p - h^p = (Y - h)^p$, so it is $(Y - h)^r$ with $r \le p$, and the coefficient $-rh$ of $Y^{r-1}$ lies in $L$; for $1 \le r < p$ this gives $h \in L$. By Proposition 6.20.7, part 2, $t \notin \mathbb{F}_0^p(x)$, so the second step has the degree $p$. The first step has the degree $p$ if $x \notin \mathbb{F}_0^p$ and the degree $1$ otherwise. If the degree is $p^2$, then $(t, x)$ generates $\mathbb{F}_0$ over $\mathbb{F}_0^p$ with $p^2$ monomials, so it is a $p$-basis.

(3) The second equivalence is the fact of Section 6.10 that $u \in C_K$ if and only if $\operatorname{dist}(u, \tilde K) = \infty$. Let $x \notin C_t$. Then $\delta = \operatorname{dist}(x, \widetilde{k(t)})$ is finite, and $x$ is transcendental over $k(t)$ by part 1. Lemma 6.10.7 with $K = k(t)$ and $u = x$ gives the $k(t)$-linear derivation $D$ of $F$ with $Dx = 1$ and $\nu(Dh) \ge \nu(h) - \delta$. Lemma 6.10.6 with $N = \mathbb{F}_0$, $E = F$ and $C = \delta$ gives its continuous extension $\bar D$, which is $0$ on $\mathbb{F}_0^p$, and $\bar Dx = 1 \ne 0$. By Lemma 6.10.6, part 3, with $A = \{t\}$, $x \notin \mathbb{F}_0^p(t)$, so $x \notin \mathbb{F}_0^p$, and the degree is $p^2$ by part 2. Conversely, let $x \in C_t$. The set $C_t$ is a field, because it is the closure of a field, and it contains $k$, $t$ and $x$. So $F \subseteq C_t$. The field $F$ is in the Setting with $m = 1$ (Proposition 6.20.4, part 2), and $t \in F$. By Lemma 6.10.1, part 5, the field $C_t$ computed in $\Omega_H$ is the field $C_t$ of Section 6.8 for $F$. So Corollary 6.8.10 with $m = 1$ and $z = t$ gives $d \le 1$, that is, $[\mathbb{F}_0 : \mathbb{F}_0^p] \le p$. $\square$

**Theorem 6.20.13 (the distance of $x$ to the algebraic closure of $k(t)$).** Let $g$ be not eventually periodic. Then $\nu(x - \rho) < p/(p - 1)$ for each $\rho \in \Omega_H$ that is algebraic over $k(t)$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repairs of that check did not touch this statement. It uses Lemmas 6.20.1 and 6.20.3 and (F4).

This statement is not in Lean.

*Proof.* Assume that $\rho$ is algebraic over $k(t)$ and $\nu(x - \rho) \ge p/(p - 1)$. Then $\nu(\rho) = \nu(x) = 1$, so $\rho \ne 0$. Put $\beta = (\rho - x)/x$ and $\lambda = \nu(\beta) \ge p/(p - 1) - 1 = 1/(p - 1)$. So $\rho = x(1 + \beta)$ and $\nu(1 + \beta) = 0$. Put $L = k(t, \rho)$, $\eta_0 = t$ and $\eta_{i+1} = \eta_i^{P_i}/\rho - 1$. Then each $\eta_i$ lies in $L$. Put $\varepsilon_i = \eta_i - y_i$, so $\varepsilon_0 = 0$.

Step 1. By Lemma 6.20.1, part 2, $y_i^{P_i} = xu_{i+1}$ and $y_{i+1} = u_{i+1} - 1$. So $\eta_i^{P_i} = y_i^{P_i} + \varepsilon_i^{P_i} = xu_{i+1} + \varepsilon_i^{P_i}$, and
$$\varepsilon_{i+1} = \frac{xu_{i+1} + \varepsilon_i^{P_i}}{x(1 + \beta)} - u_{i+1} = \frac{\varepsilon_i^{P_i}/x - \beta u_{i+1}}{1 + \beta}.$$

Step 2. We show $\nu(\varepsilon_i) \ge \lambda$ for each $i$, by induction. This holds for $i = 0$. If it holds for $i$, then $\nu(\varepsilon_i^{P_i}/x) \ge p\lambda - 1 = \lambda + ((p - 1)\lambda - 1) \ge \lambda$, and $\nu(\beta u_{i+1}) = \lambda$, because $\nu(u_{i+1}) = 0$. With $\nu(1 + \beta) = 0$ we get $\nu(\varepsilon_{i+1}) \ge \lambda$.

Step 3. Let $i \ne j$. By Lemma 6.20.3, parts 2 and 3, and Lemma 6.20.1, part 1, $\nu(y_i - y_j) < \min(\alpha_i, \alpha_j) \le 1/(p - 1) \le \lambda$. We have $\eta_i - \eta_j = (y_i - y_j) + (\varepsilon_i - \varepsilon_j)$, and $\nu(\varepsilon_i - \varepsilon_j) \ge \lambda$ by Step 2. So $\nu(\eta_i - \eta_j) = \nu(y_i - y_j)$, and this number lies in $\Gamma_L$.

Step 4. We have $\nu(t) = p^{-g_0} > 0$ and $\nu = 0$ on $k^\times$. So the terms of a nonzero polynomial $\sum_na_nt^n$ with $a_n \in k$ have pairwise different values $np^{-g_0}$, and its value is $p^{-g_0}$ times the least $n$ with $a_n \ne 0$. So the value group of $k(t)$ is $p^{-g_0}\mathbb{Z}$. The field $L$ is a finite extension of $k(t)$, of a degree $n$, because $\rho$ is algebraic over $k(t)$. By (F4), the index of $p^{-g_0}\mathbb{Z}$ in $\Gamma_L$ is at most $n$. By Step 3 and Lemma 6.20.3, part 1, $\Gamma_L$ contains numbers $a/p^S$ with $p \nmid a$, and by Lemma 6.20.3, part 3, with $S$ as large as we want. For $S > g_0$ the class of $a/p^S$ in $\Gamma_L/p^{-g_0}\mathbb{Z}$ has the order $p^{S - g_0}$. So $p^{S - g_0} \le n$ for these $S$, a contradiction. $\square$

If $g$ is eventually periodic, then $x$ is algebraic over $k(t)$, by Proposition 6.20.4, part 1, so $\rho = x$ is allowed. Then the proof fails at Step 4, because Lemma 6.20.3, part 3, does not apply.

**Corollary 6.20.14 (the analytic regime).** Let $g$ be not eventually periodic, and put $\delta_x = \operatorname{dist}(x, \widetilde{k(t)})$.

1. $\delta_x \le p/(p - 1)$.
2. There is a continuous derivation $\bar D_x$ of $\mathbb{F}_0$ with $\nu(\bar D_xh) \ge \nu(h) - \delta_x \ge \nu(h) - p/(p - 1)$ for each $h \in \mathbb{F}_0^\times$, $\bar D_x = 0$ on $\mathbb{F}_0^p$, $\bar D_xt = 0$ and $\bar D_xx = 1$.
3. $x \notin \mathbb{F}_0^p(t)$, $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2$, and $(t, x)$ is a $p$-basis of $\mathbb{F}_0$. So $\mathbb{F}_0$ is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(t, x)$, and $x \notin C_t$. For $F$ this gives $s = 0$ and $d = 2$.
4. $1 + p^{-g_j} \le d_0(x) \le \delta_x \le p/(p - 1)$ and $p^{-g_j} \le d_0(y_j) \le 1/(p - 1)$ for each $j \ge 1$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repair of that check is in part 2: Lemma 6.10.7 is applied with $\delta = \delta_x$, the distance itself, and not with the bound $p/(p - 1)$; the bound then follows from part 1. It uses Theorem 6.20.13, Propositions 6.20.8 and 6.20.12, parts 1 and 2, Lemmas 6.10.6 and 6.10.7 and Lemma 6.10.1, part 5, with their status. It does not use Corollary 6.8.10.

This statement is not in Lean.

*Proof.* (1) This is Theorem 6.20.13.

(2) By part 1, $\delta_x$ is finite, and $x$ is transcendental over $k(t)$ by Proposition 6.20.12, part 1. The field $\Omega_H$ is algebraically closed and of rank one. Lemma 6.10.7 with $K = k(t)$, $u = x$ and $\delta = \delta_x$ gives $\nu(Dh) \ge \nu(h) - \delta_x \ge \nu(h) - p/(p - 1)$ for the $k(t)$-linear derivation $D$ of $F$ with $Dx = 1$. Lemma 6.10.6 with $N = \mathbb{F}_0$, $E = F$ and the real number $C = \delta_x$ gives $\bar D_x$, with the bound of part 2, and $\bar D_x = 0$ on $\mathbb{F}_0^p$. We have $\bar D_xt = Dt = 0$ and $\bar D_xx = 1$.

(3) Lemma 6.10.6, part 3, with $A = \{t\}$ and $u = x$ gives $x \notin \mathbb{F}_0^p(t)$. So $x \notin \mathbb{F}_0^p$, and Proposition 6.20.12, part 2, gives the degree $p^2$ and the $p$-basis. With Proposition 6.20.12, part 1, $\mathbb{F}_0$ satisfies Definition 6.11.7 for $m = 1$, and $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^{m+1}$. Since $\delta_x < \infty$, $x \notin C_t$. For $F$ we have $s = 0$ by Proposition 6.20.4, part 2, and $[\hat F : \hat F^p] = p^2$, so $d = 2$.

(4) The lower bound for $d_0(x)$ is Proposition 6.20.8, part 1. Let $b \in \mathbb{F}_0$. Then $\bar D_x(x - b^p) = 1$ by part 2, so $x - b^p \ne 0$, and part 2 gives $0 = \nu(1) \ge \nu(x - b^p) - \delta_x$. So $\nu(x - b^p) \le \delta_x$ for each $b$, and $d_0(x) \le \delta_x \le p/(p - 1)$. By Proposition 6.20.8, part 3, $d_0(y_j) = d_0(x) - 1$, and this gives the bounds for $y_j$, because $p/(p - 1) - 1 = 1/(p - 1)$. $\square$

### The answer to Problem 6.19.26 and the ties

**Theorem 6.20.15 (a positive answer to Problem 6.19.26).** Let $g$ be not eventually periodic and have (R), for example $g_0 = 1$ and $g_l = 1 + v_2(l)$ for $l \ge 1$, for each prime $p$. Then $\mathbb{F}_0$ is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(t, x)$ and $\Gamma_0 = \mathbb{Z}[1/p] = p\Gamma_0$. So $\mathbb{F}_0$ is in the open class, and $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$. The element $t \notin \mathbb{F}_0^p$ has $d_0(t) = \alpha \notin \Gamma_0 \otimes \mathbb{Q}$, and this distance is not attained. So Problem 6.19.26 has a positive answer.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The positive answer to Problem 6.19.26 rests on this one check: one reader of the project who did not write the proofs read them line by line, and no other person read them. The repairs of that check that touch its proof are in Lemma 6.20.2 and Corollary 6.20.14. It uses Lemmas 6.20.1 to 6.20.3, Proposition 6.20.4, Lemma 6.20.5, Propositions 6.20.6 and 6.20.7, part 2, Lemma 6.20.9, Theorem 6.20.10, Example 6.20.11, Proposition 6.20.12, parts 1 and 2, Theorem 6.20.13 and Corollary 6.20.14. Through them it uses Lemma 6.10.1, part 5, which had no check by a second person, Lemmas 6.10.5, 6.10.6 and 6.10.7, Lemma 6.10.4, part 2, through Lemma 6.10.7, Lemma 6.10.2, part 1, and (F1) and (F4). It also uses the arguments that the status lines of Lemma 6.20.2 and Proposition 6.20.12 name as new and without a check by a second person. It does not use Proposition 6.6.5, Corollary 6.8.10 or the statements on the norm of Section 6.19.

This statement is not in Lean.

*Proof.* By Proposition 6.20.12, part 1, and Corollary 6.20.14, part 3, $\mathbb{F}_0$ is a rational complete field of rational rank one of the analytic regime with $(t, x)$. By Proposition 6.20.4, part 2, $\Gamma_0 = \mathbb{Z}[1/p] = p\Gamma_0$. So $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 = 0 < 1$, and $\mathbb{F}_0$ is in the open class of Section 6.12. The $\mathbb{Q}$-linear span of $\mathbb{Z}[1/p]$ is $\mathbb{Q}$. By Theorem 6.20.10, $t \notin \mathbb{F}_0^p$, $d_0(t) = \alpha \notin \mathbb{Q}$, and the distance is not attained. By Example 6.20.11, part 2, the sequence $g_0 = 1$, $g_l = 1 + v_2(l)$ is not eventually periodic and has (R), and this does not depend on $p$. $\square$

**Corollary 6.20.16 (the norm and the cosets).** Let $g$ be as in Theorem 6.20.15, and let $|\cdot|$ be the norm on $\Omega_{\mathbb{F}_0}$ of Definition 6.19.2. Let $\bar D_t$ and $\bar D_x$ be as in Proposition 6.20.7 and Corollary 6.20.14.

1. $|dt| = \alpha$, and $|a\,dt + b\,dx| = \min(\nu(a) + \alpha, \nu(b) + d_0(x))$ for all $a, b \in \mathbb{F}_0$. So $D_0 \subseteq (\alpha + \Gamma_0) \cup (d_0(x) + \Gamma_0)$.
2. $\bar D_t$ and $\bar D_x$ are the derivations $\partial_t$ and $\partial_x$ of (K1) of Section 6.19 for the $p$-basis $(t, x)$, and
$$d_0(h) = \min\bigl(\nu(\bar D_th) + \alpha, \nu(\bar D_xh) + d_0(x)\bigr) \quad \text{for each } h \in \mathbb{F}_0.$$
3. There are a finite set $J$, weights $w$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$ and an element of $\mathbb{F}_0\langle z\rangle$ with a pure tie if and only if $d_0(x) \notin \alpha + \mathbb{Q}$. We do not know which case holds.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. The repairs of that check did not touch this statement. It depends on Proposition 6.19.3, part 3, Lemma 6.19.6, part 2, and Lemma 6.19.27, part 3, with their status, and that check did not read the proofs of these three statements. It also uses (K1) to (K3) of Section 6.19, Remark 6.16.11, part 2, and the text after Proposition 6.16.19, with their status. Parts 2 and 3 are new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) By Corollary 6.20.14, part 3, $(t, x)$ is a $p$-basis of $\mathbb{F}_0$, and $\mathbb{F}_0$ is a complete field of rank one with $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2$. So Section 6.19 applies with $N = 2$. By Proposition 6.19.3, part 3, $|dt| = d_0(t) = \alpha$ (Theorem 6.20.10) and $|dx| = d_0(x)$. Put $\delta = \sup_{f \in \mathbb{F}_0}|dt + f\,dx|$. By Proposition 6.20.7, part 1, $\nu(\bar D_th) - \nu(h) \ge -\alpha$ for each $h \ne 0$, so $|\bar D_t| \ge -\alpha$. Lemma 6.19.27, part 3, with $(T, X) = (t, x)$, $g = t$ and $D = \bar D_t$ gives $\delta \le -|\bar D_t| \le \alpha$. Also $\delta \ge |dt| = \alpha$. So $\delta = \alpha$, attained at $f = 0$. Lemma 6.19.6, part 2, with $e_1 = dt$, $e_2 = dx$ and $f_0 = 0$ gives the formula, and the norms of the nonzero forms lie in $(\alpha + \Gamma_0) \cup (d_0(x) + \Gamma_0)$. For $h \notin \mathbb{F}_0^p$ we have $dh \ne 0$ by (K3), and $d_0(h) = |dh|$ by Proposition 6.19.3, part 3. This gives the claim on $D_0$.

(2) By (K1), each derivation $D$ of $\mathbb{F}_0$ is $D(t)\partial_t + D(x)\partial_x$. For $\bar D_t$ this is $\partial_t$, and for $\bar D_x$ it is $\partial_x$. By (K2), $dh = \bar D_t(h)\,dt + \bar D_x(h)\,dx$. Part 1 with $a = \bar D_th$ and $b = \bar D_xh$, and Proposition 6.19.3, part 3, give the formula. For $h \in \mathbb{F}_0^p$ both sides are $\infty$.

(3) Let $s \in \mathbb{F}_0\langle z\rangle$ have a pure tie, with two indices $a \ne a'$ in $p\mathbb{Z}^J$ with $e_a(s) = e_{a'}(s) < \infty$. Then $g_a$ and $g_{a'}$ lie in $\mathbb{F}_0 \setminus \mathbb{F}_0^p$, because their distances are finite. By Remark 6.16.11, part 2, $d_0(g_{a'}) - d_0(g_a) = (a - a') \cdot w$, and this number is not rational, because $a - a' \ne 0$ and $w$ is independent modulo $\mathbb{Q}$. If $d_0(x) \in \alpha + \mathbb{Q}$, then part 1 gives $D_0 \subseteq \alpha + \mathbb{Q}$, because $\Gamma_0 \subseteq \mathbb{Q}$, and each difference of two distances is rational. So $d_0(x) \notin \alpha + \mathbb{Q}$. Conversely, let $d_0(x) \notin \alpha + \mathbb{Q}$. The elements $t$ and $x$ are not in $\mathbb{F}_0^p$ (Corollary 6.20.14, part 3), and $d_0(t) - d_0(x) = \alpha - d_0(x) \notin \Gamma_0 \otimes \mathbb{Q}$. By the text after Proposition 6.16.19, with $g = t$, $g' = x$, $J = \{1\}$ and $w = (\alpha - d_0(x))/p$, the element $t + xz^p$ has the pure tie $\{0, p\}$. $\square$

**Proposition 6.20.17 (a mixed tie that is decided).** Let $g$ be as in Theorem 6.20.15.

1. Let $J = \{1\}$ and $w = \alpha$. Then $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$. The field $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ is a rational complete field of rational rank $2$ of the analytic regime with the rational coordinate system $(t, x, z)$, and it is in the open class.
2. The element $t + z$ has the mixed tie $A(t + z) = \{0, 1\}$. It is an element of the form of Problem 6.16.16, with $g = t$, $g' = 1$ and $n = 1$, and the hypothesis $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$ of that problem holds.
3. $t + z \in \mathcal{S}(\mathbb{F})$.
4. Let $J = \{1, 2\}$ and $w = (\alpha, w_2)$ with $w_2 \notin \mathbb{Q}\alpha + \mathbb{Q}$. Then $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$. The field $\mathbb{F}' = \mathbb{F}_0\langle z_1, z_2\rangle$ is a rational complete field of rational rank $3$ of the analytic regime in the open class. The element $t + z_1$ has a mixed tie, and $t + z_1 \in \mathcal{S}(\mathbb{F}')$.
5. Let $J$ be finite and not empty, let $w$ be independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and let $s \in \mathbb{F}_0\langle z\rangle$ with $s \notin \mathbb{F}_0\langle z\rangle^p$ and $s \notin \mathcal{S}(\mathbb{F}_0\langle z\rangle)$. Then $|J| \ge 2$, and $s$ has a tie.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. Two repairs of that check are in this statement: the spectator coordinate is written $z$, so that it does not clash with the elements $y_i$, and the rational coordinate system $(t, x, z)$ is taken from Proposition 6.16.4, part 1. It uses Theorem 6.20.15, Proposition 6.16.4, parts 1, 3 and 5, Proposition 6.16.19, part 2, Lemma 6.16.7, Remark 6.12.5, part 2, Proposition 6.11.11, parts 3 and 4, Remark 6.11.14, part 2, and Theorem 6.16.10, with their status. The second proof of part 3 uses Proposition 6.17.18, and for $p \ge 3$ the third proof uses Remark 6.17.17, part 1, and Corollary 6.17.16, with their status. The proof of the independence in part 4 is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$, and $\alpha \notin \mathbb{Q}$. So $n\alpha \in \mathbb{Q}$ with $n \in \mathbb{Z}$ gives $n = 0$. By Theorem 6.20.15, $\mathbb{F}_0$ is a base field as in Definition 6.16.2 with $m_0 = 1$ and $(T, X) = (t, x)$. Proposition 6.16.4, part 1, gives the rational rank $2$ and the rational coordinate system $(t, x, z)$, part 3 gives the analytic regime, and part 5 gives the open class, because $\mathbb{F}_0$ is in the open class.

(2) By Theorem 6.20.10, $t \notin \mathbb{F}_0^p$ and $d_0(t) = \alpha = w$. Proposition 6.16.19, part 2, with $g = t$ gives that $t + z$ has a mixed tie, with $e_0 = d_0(t) = \alpha$ and $e_1 = \nu(1) + w = \alpha$. So $A(t + z) = \{0, 1\}$. The equation $d_0(t) = \nu(1) + 1 \cdot w$ is the condition of Problem 6.16.16 with $g' = 1$ and $n = 1$. The field $\mathbb{F}_0$ has the rational rank one and is of the analytic regime, so (UP) for $m = 1$ (Remark 6.11.14, part 2) gives $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$.

(3) The family $(t + z, x, z)$ generates the field $k(t, x, z)$, and the values $\nu(x) = 1$ and $\nu(z) = \alpha$ are linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, applied to the rational coordinate system $(t, x, z)$ of part 1, $(t + z, x, z)$ is a rational coordinate system of $\mathbb{F}$. By Proposition 6.11.11, part 4, $t + z \in \mathcal{S}(\mathbb{F})$. A second proof: Proposition 6.17.18 with $g = t$, $c = 1$, $b = 0$ and $\zeta = t$, a member of $(t, x)$, gives $t + z \in \mathcal{S}(\mathbb{F})$. For $p \ge 3$ a third proof is Remark 6.17.17, part 1, with Corollary 6.17.16, because $t + z$ has the degree $1$ in $T_0 = t$.

(4) Let $c_1\alpha + c_2w_2 \in \mathbb{Q}$ with integers $c_1, c_2$. If $c_2 \ne 0$, then $w_2 \in \mathbb{Q}\alpha + \mathbb{Q}$, which is false. So $c_2 = 0$, and then $c_1 = 0$ because $\alpha \notin \mathbb{Q}$. So $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and also $1, \alpha, w_2$ are linearly independent over $\mathbb{Q}$. Proposition 6.16.4, parts 1, 3 and 5, gives the rational rank $3$, the analytic regime, the rational coordinate system $(t, x, z_1, z_2)$, and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 0 + 2 < 3$, so the open class. The coefficients of $s = t + z_1$ are $g_{(0,0)} = t$ and $g_{(1,0)} = 1$, and the others are $0$. So $e_{(0,0)}(s) = d_0(t) = \alpha$, $e_{(1,0)}(s) = \nu(1) + \alpha = \alpha$, and $e_a(s) = \infty$ for the other $a$. By Lemma 6.16.7, $d(s) = \alpha$ and $A(s) = \{(0,0), (1,0)\}$, a mixed tie, because $(1, 0) \notin p\mathbb{Z}^J$. As in part 3, $(t + z_1, x, z_1, z_2)$ is a rational coordinate system of $\mathbb{F}'$ by Remark 6.12.5, part 2, so $t + z_1 \in \mathcal{S}(\mathbb{F}')$ by Proposition 6.11.11, part 4.

(5) If $|J| = 1$, then $\mathbb{F}_0\langle z\rangle$ has the rational rank $2$, and (UP) for $m = 2$ (Remark 6.11.14, part 2) gives $s \in \mathcal{S}$. If $s$ has no tie, then Theorem 6.16.10 with (UP) for $\mathbb{F}_0$, which holds by Remark 6.11.14, part 2, for $m = 1$, gives $s \in \mathcal{S}$. $\square$

So with this section an element that is not decided would need $|J| \ge 2$ and a tie that no change of coordinates of the kind in parts 3 and 4 removes. The section gives no such element. For $|J| = 1$ the field has the rational rank $2$, and (UP) is known for it; so the tie of part 2 decides no new element.

### Examples

**Example 6.20.18 (periodic sequences and $g_i = i + 1$).**

1. Let $g_i = 1$ for each $i$. Then $t^p = x(1 + t)$, $F = k(t)$, $\nu(t) = 1/p$, and $\mathbb{F}_0 = k((t))$, the field of the series $\sum_{n \ge n_0}a_nt^n$. For such a series $h \notin \mathbb{F}_0^p$, $d_0(h) = \min\{n/p : a_n \ne 0, p \nmid n\}$, and this distance is attained. So $d_0(t) = 1/p$, and $x = \sum_{r \ge 0}(-1)^rt^{p+r}$ gives $d_0(x) = 1 + 1/p$.
2. Let $g_i = 2$ for each $i$. Then $t^{p^2} = x(1 + t)$, $\nu(t) = p^{-2}$, $d_0(t) = p^{-2}$ and $d_0(x) = 1 + p^{-2}$. In both periodic cases $[\mathbb{F}_0 : \mathbb{F}_0^p] = p$.
3. Let $g_i = i + 1$. Then $p^{-1} + p^{-4} \le d_0(t) \le \alpha$ and $1 + p^{-2} + p^{-6} \le d_0(x) \le p/(p - 1)$. Here $\alpha \approx 0.6416326$ for $p = 2$ and $\alpha \approx 0.3717591$ for $p = 3$. This sequence does not have (R), and we do not know whether $d_0(t) = \alpha$.

Status: elementary. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The decimal values of $\alpha$ were computed inside the project with exact arithmetic from partial sums; they are not proved in this text.

This statement is not in Lean.

*Proof.* (1) The tails of $g$ are all equal, so $y_1 = y_0 = t$, and Lemma 6.20.1, part 2, gives $t^p = xu_1 = x(1 + t)$. So $x = t^p/(1 + t) \in k(t)$, and $F = k(t)$. By Lemma 6.20.1, part 2, $\nu(t) = 1/p$. As in Step 4 of the proof of Theorem 6.20.13, $\nu = (1/p)\operatorname{ord}_t$ on $k(t)$, so $\Gamma_F = (1/p)\mathbb{Z}$, and by the proof of Proposition 6.20.4, part 1, with $\pi = t$, $\mathbb{F}_0$ is the field of the series in $t$. Since $k$ is perfect, $\mathbb{F}_0^p$ is the set of the series $\sum_nb_nt^{pn}$. Let $h = \sum_na_nt^n$ and $b \in \mathbb{F}_0$. The series $h - b^p$ has the coefficient $a_n$ at each $n$ with $p \nmid n$. So $\nu(h - b^p) \le n/p$ for each such $n$ with $a_n \ne 0$. For $b^p = \sum_{p \mid n}a_nt^n$ we get $h - b^p = \sum_{p \nmid n}a_nt^n$, with the value $\min\{n/p : a_n \ne 0, p \nmid n\}$. So this is $d_0(h)$, and it is attained. For $h = t$ it is $1/p$. We have $x = t^p(1 + t)^{-1} = \sum_{r \ge 0}(-1)^rt^{p+r}$, and the least $n = p + r$ with $p \nmid n$ is $p + 1$, with the coefficient $-1 \ne 0$. So $d_0(x) = (p + 1)/p$.

(2) The same argument with $P_0 = p^2$ gives $t^{p^2} = x(1 + t)$, $x = \sum_{r \ge 0}(-1)^rt^{p^2+r}$, $\nu(t) = p^{-2}$ and $d_0(h) = \min\{np^{-2} : a_n \ne 0, p \nmid n\}$. So $d_0(t) = p^{-2}$ and $d_0(x) = (p^2 + 1)p^{-2}$. In both cases $\mathbb{F}_0^p = k((t^p))$, and $[\mathbb{F}_0 : \mathbb{F}_0^p] = p$, as in Proposition 6.20.4, part 1.

(3) The sequence is not bounded, so it is not eventually periodic, and Proposition 6.20.7, part 2, and Corollary 6.20.14, part 4, give the upper bounds. Lemma 6.20.9 with $i = 0$ and $j = 1$ applies, because $g_1 = 2 > 1 = g_0$. The tails at $1$ and at $2$ are $(2, 3, \dots)$ and $(3, 4, \dots)$, so $\mu = 0$ and $S = 3$, and $\nu(y_1 - y_2) = p^{-3}$ by Lemma 6.20.3, part 1. So $d_0(t) \ge p^{-1}(1 + p^{-3})$. Lemma 6.20.9 with $i = 1$ and $j = 2$ applies, because $g_2 = 3 > 2$. The tails at $2$ and at $3$ give $\mu = 0$ and $S = 4$, so $\nu(y_2 - y_3) = p^{-4}$, and $d_0(y_1) \ge p^{-2}(1 + p^{-4})$. By Proposition 6.20.8, part 3, $d_0(x) = d_0(y_1) + 1 \ge 1 + p^{-2} + p^{-6}$. Example 6.20.11, part 3, shows that (R) fails. $\square$

**Example 6.20.19 (numbers for $g_0 = 1$ and $g_l = 1 + v_2(l)$).** Let $g$ be the sequence of Example 6.20.11, part 2, so $g_0, \dots, g_8 = 1, 1, 2, 1, 3, 1, 2, 1, 4$.

1. $\nu(y_2 - y_3) = p^{-2}$, and $d_0(x) \ge 1 + p^{-1} + p^{-3}$. This lower bound is $13/8$ for $p = 2$ and $37/27$ for $p = 3$. The upper bound $p/(p - 1)$ of Corollary 6.20.14 is $2$ for $p = 2$ and $3/2$ for $p = 3$.
2. Let $p = 2$ and $b = t + y_2y_3$. Then $b^2 = x + x(y_1 + y_2^2 + y_2^2y_4)$, and $\nu(x - b^2) = 217/128 > 13/8$. So the lower bound of part 1 is not sharp.
3. For $p = 2$ and $b = t + y_2y_3 + x^{-1}(t - y_1)(t - y_7)(y_1 - y_5)$ the value $\nu(x - b^2)$ is $55729/32768 \approx 1.7007141$. For $p = 3$ and $b = t/(1 + y_2) + y_2(t - y_3)$ the value $\nu(x - b^3)$ is $3025/2187 \approx 1.3831733$. These values were found by a machine search inside the project, with exact arithmetic. They are not proved in this text. If they are correct, then $d_0(x) \ge 55729/32768$ for $p = 2$ and $d_0(x) \ge 3025/2187$ for $p = 3$.

Status: parts 1 and 2 are elementary. They are new in this text. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. Part 2 is a direct computation; it came from that check, and the writer of this section repeated it by hand. Part 3 gives values computed inside the project with exact arithmetic; they are not proved in this text. We do not know the exact value of $d_0(x)$ for this sequence and any $p$.

This statement is not in Lean.

*Proof.* (1) The tails at $2$ and at $3$ start with $g_2 = 2$ and $g_3 = 1$, so $\mu = 0$ and $S = 2$, and $\nu(y_2 - y_3) = p^{-2}$ by Lemma 6.20.3, part 1. Lemma 6.20.9 with $i = 1$ and $j = 2$ applies, because $g_2 = 2 > 1 = g_1$. It gives $d_0(y_1) \ge p^{-1}(1 + p^{-2})$. By Proposition 6.20.8, part 3, $d_0(x) = d_0(y_1) + 1 \ge 1 + p^{-1} + p^{-3}$. For $p = 2$ this is $13/8$, and for $p = 3$ it is $37/27$.

(2) This is a direct computation. By Lemma 6.20.1, part 2, with $g_0 = g_3 = 1$, $t^2 = x(1 + y_1)$ and $y_3^2 = x(1 + y_4)$. So $b^2 = t^2 + y_2^2y_3^2 = x + x(y_1 + y_2^2 + y_2^2y_4)$, and $x - b^2 = x(y_1 + y_2^2 + y_2^2y_4)$, because the characteristic is $2$. The sums $s_1(r)$ for $r = 1, \dots, 5$ are $1, 3, 4, 7, 8$, so the first exponents of $y_1$ are $1/2, 5/8, 11/16, 89/128, 179/256$. The sums $s_2(r)$ for $r = 1, \dots, 4$ are $2, 3, 6, 7$, so the first exponents of $y_2$ are $1/4, 3/8, 25/64, 51/128$, and the first exponents of $y_2^2$ are $1/2, 3/4, 25/32, 51/64$. The sums $s_4(r)$ for $r = 1, \dots, 4$ are $3, 4, 6, 7$, so the first exponents of $y_4$ are $1/8, 3/16, 13/64, 27/128$. The product $y_2^2y_4$ has the exponents $1/2 + 1/8 = 5/8$, $1/2 + 3/16 = 11/16$, $1/2 + 13/64 = 45/64$ and $1/2 + 27/128 = 91/128$, each with the coefficient $1$, and all its other exponents are larger than $91/128$. In the sum $y_1 + y_2^2 + y_2^2y_4$ the exponents $1/2$, $5/8$ and $11/16$ each occur two times with the coefficient $1$, so they cancel, because $1 + 1 = 0$. All the other exponents are at least $89/128$, and $89/128$ occurs only in $y_1$, because $45/64 = 90/128$ and $3/4$ are larger. So $\nu(y_1 + y_2^2 + y_2^2y_4) = 89/128$, and $\nu(x - b^2) = 1 + 89/128 = 217/128$. We have $217/128 > 208/128 = 13/8$.

(3) We give no proof of these values. $\square$

### The translation by the spectator coordinate

**Proposition 6.20.20 (the translation $t \mapsto t + z$).** Let $g$ be as in Theorem 6.20.15, and let $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ with $J = \{1\}$ and the weight $w = \alpha$, as in Proposition 6.20.17, part 1. Let $\delta_t$ be the number $\delta_T$ of Section 6.16, before Lemma 6.16.21, for the rational coordinate system $(T, X) = (t, x)$ of $\mathbb{F}_0$.

1. $\delta_t = \alpha$.
2. There is exactly one automorphism $\Psi$ of the valued field $\mathbb{F}$ over $k$ with $\Psi(t) = t + z$, $\Psi(x) = x$ and $\Psi(z) = z$.
3. $A(t) = \{0\}$, so $t$ has no tie. $A(\Psi(t)) = A(t + z) = \{0, 1\}$, a mixed tie.
4. There is no real number $\varepsilon > 0$ with $\nu(\Psi(h) - h) \ge \nu(h) + \varepsilon$ for each $h \in \mathbb{F}$. More exactly, for each $b \in \mathbb{F}_0$ the element $h = t - b^p$ has $\nu(\Psi(h) - h) \le \alpha$, and $\sup_{b \in \mathbb{F}_0}\nu(t - b^p) = \alpha$.
5. $\Psi$ is not one of the automorphisms $\varphi_\delta$ of Theorem 6.11.5, for any finite $p$-basis of $\mathbb{F}$.
6. Let $w'$ be a real number that is not rational, and let $\mathbb{F}_0\langle z\rangle$ have the weight $w'$. If $w' > \alpha$, then there is an automorphism of this valued field over $k$ that maps $t$ to $t + z$ and fixes $x$ and $z$. If $w' < \alpha$, then there is no such automorphism.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. The repairs are in the text: the isomorphism between the two algebraic closures in the proof of part 1, and the condition on $w'$ in part 6. No outside expert has read it, and it is not in a journal. It uses Theorem 6.20.15, Proposition 6.20.6, Theorem 6.20.10, Proposition 6.20.17, Lemma 6.10.1, part 5, Proposition 6.16.3 and Propositions 6.16.20 and 6.16.22, with their status.

This statement is not in Lean.

*Proof.* (1) The field $\mathbb{F}_0$ lies in $H$, and $\Omega_H$ is algebraically closed (Lemma 6.10.1, part 5). So the algebraic closure of $\mathbb{F}_0$ in $\Omega_H$ is an algebraic closure of $\mathbb{F}_0$ with an extension of the valuation. By the text before Lemma 6.16.21, the number $\delta_t$ can be computed in it. It contains $\widetilde{k(x)}$, the algebraic closure of $k(x)$ in $\Omega_H$, because $k(x) \subseteq \mathbb{F}_0$. So $\delta_t = \sup\{\nu(t - a) : a \in \widetilde{k(x)}\} = \operatorname{dist}(t, \widetilde{k(x)})$, and this is $\alpha$ by Proposition 6.20.6.

(2) This is Proposition 6.16.22 with $w_0 = \alpha = \delta_t$.

(3) The coefficients of $t$ in the series description are $c_0(t) = t$ and $c_a(t) = 0$ for $a \ne 0$. So $e_0(t) = d_0(t) = \alpha$ (Theorem 6.20.10), $e_a(t) = \infty$ for $a \ne 0$, and $A(t) = \{0\}$ by Lemma 6.16.7. The set $A(t + z)$ is $\{0, 1\}$ by Proposition 6.20.17, part 2.

(4) Let $b \in \mathbb{F}_0$ and $h = t - b^p$. Then $\Psi(h) - h = z - (\Psi(b) - b)^p$. The coefficient of a $p$-th power at the index $1$ is $0$ (Proposition 6.16.3, part 4), and the coefficient maps are additive. So the coefficient of $\Psi(h) - h$ at the index $1$ is $1$, and $\nu(\Psi(h) - h) \le \nu(1) + w = \alpha$ by Proposition 6.16.3, part 3. By Theorem 6.20.10, $\sup_b\nu(t - b^p) = d_0(t) = \alpha$. So for each $\varepsilon > 0$ there is $b$ with $\nu(h) > \alpha - \varepsilon$, and then $\nu(\Psi(h) - h) \le \alpha < \nu(h) + \varepsilon$.

(5) Each $\varphi_\delta$ satisfies the inequality of Theorem 6.11.5 with a real number $\varepsilon > 0$, and by part 4 the map $\Psi$ does not. This follows also from part 3 and Proposition 6.16.20, part 3.

(6) The number $\delta_t = \alpha$ does not depend on the weight (the text before Lemma 6.16.21). So this is Proposition 6.16.22 for the weight $w'$. $\square$

**Remark 6.20.21 (the tie depends on the series description).** Let $\mathbb{F}$ and $\Psi$ be as in Proposition 6.20.20.

1. The field $\Psi(\mathbb{F}_0)$ is the closure of $k(t + z, x)$ in $\mathbb{F}$, and $\Psi$ carries the series description $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ to a second series description of the same field, with the base field $\Psi(\mathbb{F}_0)$, the rational coordinate system $(t + z, x)$ of the base field, the same spectator coordinate $z$ and the same weight. In the second description the coefficient maps are $\Psi \circ c_a \circ \Psi^{-1}$, and the element $t + z = \Psi(t)$ has the one coefficient $t + z$ at the index $0$. So it has no tie there, as $t$ has no tie in the first description.
2. Theorem 6.16.10 decides an element if the element has no tie in one series description of the field over a base field with (UP). Part 1 shows that the set of the elements with a tie depends on the series description. So for an element with a tie there is a question: does the same field have a series description, over a base field with (UP), in which the element has no tie? For $t + z$ the answer is yes. This gives a fourth proof of $t + z \in \mathcal{S}(\mathbb{F})$, after the proofs of Proposition 6.20.17, part 3: $t \in \mathcal{S}(\mathbb{F})$ by Proposition 6.11.11, part 4, for the rational coordinate system $(t, x, z)$, and $\Psi$ maps $\mathcal{S}(\mathbb{F})$ onto $\mathcal{S}(\mathbb{F})$ by Proposition 6.11.11, part 1.
3. A series description that comes from the first one by a bijective map $\varphi$ with a number $\varepsilon$ as in Proposition 6.16.20 does not help: by parts 2 and 5 of that proposition, an element has a tie in the one if and only if it has a tie in the other.

Status: elementary, with Propositions 6.20.20, 6.16.20 and 6.11.11. It is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The first sentence of part 1 is new in the text and had no check by a second person.

This statement is not in Lean.

### What this section does not prove

- It does not prove (UP) for any $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 and Problem 6.1.2 by another route. It does not prove local uniformization or resolution of singularities in any new case. The fields $F = k(x, t)$ of this section have HR($F$) trivially, as the fields of Section 6.10.
- It gives no element that is not decided. The mixed ties of Proposition 6.20.17 are ties of elements of $\mathcal{S}$. Whether a field $\mathbb{F}_0\langle z\rangle$ over a base field of Theorem 6.20.15 with $|J| \ge 2$ has an element with a tie that is not in $\mathcal{S}$ is not known.
- It does not compute $d_0(x)$, for any sequence that is not eventually periodic. It gives only bounds (Corollary 6.20.14 and Example 6.20.19). So it does not decide whether $d_0(x) \in \alpha + \mathbb{Q}$, and it does not decide whether a pure tie exists over these base fields (Corollary 6.20.16, part 3).
- It does not compute $d_0(t)$ for a sequence without (R), for example $g_i = i + 1$ (Example 6.20.18, part 3).
- It does not prove the values of Example 6.20.19, part 3.
- Corollary 6.20.16 depends on Proposition 6.19.3, part 3, Lemma 6.19.6, part 2, and Lemma 6.19.27, part 3, whose proofs the check of this section did not read.
- It does not describe the set $D_0$ of the distances of these base fields beyond Corollary 6.20.16, part 1, and it does not give the distances of the elements of $\mathbb{F}_0$ in a closed form.

### Status

- Lemmas 6.20.1, 6.20.2, 6.20.3, 6.20.5 and 6.20.9, Proposition 6.20.8, Example 6.20.11, Example 6.20.18 and Example 6.20.19, parts 1 and 2, are elementary. They are new in this text. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found, after one repair in Lemma 6.20.2. Lemma 6.20.1 had this check only as a step of the proofs that use it. The window argument in the proof of Lemma 6.20.2 had no check by a second person.
- Propositions 6.20.4, 6.20.6, 6.20.7, 6.20.12 and 6.20.17, Theorems 6.20.10, 6.20.13 and 6.20.15 and Corollaries 6.20.14 and 6.20.16 are results of this project. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found after the repairs. No outside expert has read them, and they are not in a journal. There was one such reader and no other.
- The repairs of that check: in Lemma 6.20.2, the case with finitely many digits $0$; in Proposition 6.20.12, part 3, the proof that $x \in C_t$ gives the $p$-degree $p$, through Corollary 6.8.10; in Corollary 6.20.14, the use of Lemma 6.10.7 with the distance $\delta_x$ itself; in Proposition 6.20.17, the letter $z$ for the spectator coordinate and the citation of Proposition 6.16.4, part 1. The same check led to the changes in Remark 6.17.17, part 4, and in the closing text of Section 6.19.
- New in this text and without a check by a second person: the window argument of Lemma 6.20.2, the uniqueness in Proposition 6.20.7, part 1, the argument of Proposition 6.20.12, part 2, Corollary 6.20.16, parts 2 and 3, and the independence in Proposition 6.20.17, part 4.
- The positive answer to Problem 6.19.26 (Theorem 6.20.15) rests on the one check above. It uses Lemma 6.10.1, part 5, which had no check by a second person, and Lemmas 6.10.5, 6.10.6 and 6.10.7. It does not use Proposition 6.6.5, Corollary 6.8.10 or Section 6.19.
- The check took these statements of other sections as given, with their status, and did not read their proofs again: Corollary 6.8.10, Proposition 6.11.11, part 4, Remark 6.11.14, part 2, Proposition 6.16.4, Lemma 6.16.7, Theorem 6.16.10, Remark 6.16.11, Proposition 6.16.19, part 2, Proposition 6.19.3, Lemma 6.19.6 and Lemma 6.19.27, part 3. It read Lemmas 6.10.5, 6.10.6 and 6.10.7 and Definition 6.11.7.
- Example 6.20.19, part 3, gives values computed inside the project with exact arithmetic; they are not proved in this text.
- Proposition 6.20.20 and Remark 6.20.21 are results of this project. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found after the repairs, which are in the text. This check was not the check of the other statements of this section. It took the statements of this section and of Sections 6.10, 6.11 and 6.16 that it uses as given, with their status.
- No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The family is new in this text as far as the project knows; the project did not find it in the literature. The idea is that the tails of $t$ are almost $p$-th powers in $F$ through the tower relation of Lemma 6.20.1, and not through the roots $x^{1/\ell^n}$ of Section 6.19. These $p$-th powers give the lower bounds for $d_0(t)$ and $d_0(x)$ (Lemma 6.20.9). The upper bounds come from the derivations of Section 6.10 (Lemmas 6.10.6 and 6.10.7). The argument by denominators in Proposition 6.20.6 and Theorem 6.20.13 is the argument of the proof of Proposition 6.10.16, part 1: an algebraic element near $t$ or near $x$ would give values with denominators $p^S$ with $S$ not bounded in a finite extension.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the unique extension of the valuation and the fundamental inequality, through (F1) and (F4), and the fact that a complete field of rank one is henselian, through Lemma 6.10.1, part 5.
