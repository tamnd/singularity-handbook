---
title: Cyclic towers in every rank and distances in pairwise different cosets
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Cyclic towers in every rank and distances in pairwise different cosets

This section gives, for each $m \ge 2$ and each prime $p$, a rational complete field $\mathbb{F}_m$ of rational rank $m$ of the analytic regime with $\Gamma = p\Gamma$, and a system $(t, x_1, \dots, x_m)$ of $\mathbb{F}_m$ whose $m + 1$ distances to $\mathbb{F}_m^p$ lie in pairwise different cosets of $\Gamma$ (Theorem 6.32.14). These are special fields. The field $\mathbb{F}_m$ is the closure of $k(x_1, \dots, x_m, t)$ in a Hahn field. The element $t$ is a tower as in Section 6.31, but the base variable of the tower runs through the $m$ letters $x_1, \dots, x_m$ in cyclic order, and the data are fixed by one explicit design, the cyclic design (C$_m$) of Definition 6.32.1. The design needs no condition of the type (G), $(\mathrm{G}_T)$ or (U2) on the data. We compute the distances of the coordinates exactly: $d(x_a) = \sum_{j=0}^{m-1}p^{m-j}w_{a+j}/(p^m - 1)$ (Theorem 6.32.13). So $\mathbb{F}_m$ satisfies the hypotheses of Lemma 6.21.12 and of Theorem 6.21.13, and (UP) holds for $\mathbb{F}_m$ (Theorem 6.32.15). For $m = 2$ the field $\mathbb{F}_2$ is a field of Theorem 6.31.10.

The section proves the following. Definition 6.32.1 and Lemma 6.32.2 give the design and its properties. Lemma 6.32.3 to Proposition 6.32.7 show that $\mathbb{F}_m$ is a rational complete field of rational rank $m$ of the analytic regime in the open class, with $\Gamma = p\Gamma$, $s = 0$ and essential rank $m$. Proposition 6.32.8 computes $d(t)$ and shows $d(t) \notin \Gamma \otimes \mathbb{Q}$. Lemmas 6.32.9 to 6.32.12 and Theorem 6.32.13 compute $d(x_1), \dots, d(x_m)$. Theorem 6.32.14 shows that the $m + 1$ distances lie in pairwise different cosets of $\Gamma$. Theorem 6.32.15 gives the distance formula, (DIR), (NF) and (UP) for $\mathbb{F}_m$, and Remark 6.32.16 gives a second proof of (UP) by Theorem 6.22.11, with orthogonal differentials. Remark 6.32.17 relates the fields to Section 6.31. Lemma 6.32.18 to Corollary 6.32.22 count and decide the ties of $\mathbb{F}_0\langle y\rangle$ over a base $\mathbb{F}_0$ under three named conditions (B1), (C) and (Q2'), and show that $\mathbb{F}_m$ is such a base. Example 6.32.23 gives pure ties over $\mathbb{F}_m$, and Remark 6.32.24 says what is old and what is new.

We state what is not new. Theorem 6.22.18 already gives (UP) for special fields of every rational rank $m \ge 2$, under the condition $(\mathrm{G}_T)$ on the data, and data with $(\mathrm{G}_T)$ exist by Lemma 6.22.13, part 3. Example 6.26.10, parts 2 and 3, with Proposition 6.26.9, already gives fields with (UP) for every pair $(m', e)$ of rational rank $m'$ and essential rank $e$ with $2 \le e \le m'$. So the fields $\mathbb{F}_m$ are not the first fields with (UP) in rational rank $m \ge 3$, and the list of pairs in Corollary 6.32.22 is not new. What is new is this. The data need no condition of the type (G), $(\mathrm{G}_T)$ or (U2); the only condition is (H3$_m$) on the weights, which can be met in each interval (Lemma 6.32.2, part 3). The coordinate distances lie in pairwise different cosets of $\Gamma$, while in Theorem 6.22.18 all coordinate distances are $0$. Before this section the text gives no field with $m \ge 2$ that satisfies the hypotheses of Theorem 6.21.13; the fields $\mathbb{F}_m$ give one for each $m \ge 2$. The ties over these fields are counted and decided under (B1), (C) and (Q2'). The section does not do more than this. It proves no case of (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. It does not touch the hard cases: orthogonal systems in general (Problem 6.22.23), two coordinate distances in one coset of $\Gamma$ (Problem 6.22.24), and ties with three or more terms (Problem 6.30.30). It proves no case of local uniformization or of resolution of singularities, and resolution of singularities in characteristic $p$ in dimension $4$ and higher is not solved.

### The setting and the notation

We use the conventions of Sections 6.10, 6.11, 6.16, 6.21, 6.26 and 6.31. So $k$ is algebraically closed of characteristic $p > 0$. For a set $S$ in a valued field and an element $c$ we put $\operatorname{dist}(c, S) = \sup_{a \in S}\nu(c - a)$. For a valued field $L$ of characteristic $p$ with real values we write $d_L(h) = d(h) = \operatorname{dist}(h, L^p)$, $\Gamma_L$ for the value group and $s_L = \dim_{\mathbb{F}_p}\Gamma_L/p\Gamma_L$. For a subgroup $\Gamma \subseteq \mathbb{R}$ we identify $\Gamma \otimes \mathbb{Q}$ with the subgroup $\mathbb{Q}\Gamma$ of $\mathbb{R}$. We use the same letter $\nu$ for the valuation on all fields of the section.

We recall Definition 6.11.7, as Section 6.31 does. A *rational complete field of rational rank $m$* is a valued field $(\mathbb{F}, \nu)$ with $k \subseteq \mathbb{F}$ such that $\mathbb{F}$ is complete, $\nu$ has rank one and is trivial on $k$, the residue field is $k$, the value group has the rational rank $m$, and there are $T, X_1, \dots, X_m \in \mathbb{F}$, algebraically independent over $k$, such that $\nu(X_1), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$ and $k(T, X)$ is dense in $\mathbb{F}$. Then $(T, X)$ is a *system* of $\mathbb{F}$, and its elements are its *members*. The field is *of the analytic regime* if $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$, and it is in the *open class* if $s_{\mathbb{F}} < m$. The essential rank $\operatorname{er}(\mathbb{F})$ is the number of Definition 6.26.5. By Lemma 6.11.9, part 1, a system of a field of the analytic regime is a $p$-basis, so no member of a system lies in $\mathbb{F}^p$. The set $\mathcal{S}(\mathbb{F})$ is the set of Section 6.11 of the elements $s \in \mathbb{F} \setminus \mathbb{F}^p$ for which $\mathbb{F}(s^{1/p})$ is a rational complete field of rational rank $m$, and (UP) for $\mathbb{F}$ means $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. Two elements $s, s' \in \mathbb{F} \setminus \mathbb{F}^p$ have the same direction, $s' \parallel s$, if $d(s' - c^ps) > d(s')$ for some $c \in \mathbb{F}^\times$ (Definition 6.22.1). (NF) holds for $s \in \mathbb{F} \setminus \mathbb{F}^p$ if $\mathbb{F}^p(s)$ contains a member of a system (Definition 6.26.15), and $\mathbb{F}$ has (DIR) if each $g \in \mathbb{F} \setminus \mathbb{F}^p$ has the direction of a member of a system (Definition 6.26.22).

We use these facts of other sections. (F4) of Section 6.1: if $L | K$ is a finite extension of valued fields, then $[L : K] \ge e(L | K)f(L | K)$, and a dense subfield has the same value group and the same residue field. So $[L : K]!\,\Gamma_L \subseteq \Gamma_K$. Lemma 6.10.1, with the variable of the Hahn field written $\varpi$: for a perfect field $k$ and a subgroup $G \subseteq \mathbb{R}$ the Hahn field $H = k((\varpi^G))$, with $\nu$ the least exponent of the support, is a field with a valuation of rank one, trivial on $k$, with the value group $G$ and the residue field $k$ (part 1); $H$ is complete (part 2); $(\sum_\gamma a_\gamma\varpi^\gamma)^p = \sum_\gamma a_\gamma^p\varpi^{p\gamma}$ (part 3); and for $k$ algebraically closed a completion $\Omega_H$ of an algebraic closure of $H$ is algebraically closed, and $\nu$ has exactly one extension to it (part 5). (K1) of Section 6.19: for a $p$-basis $\zeta = (\zeta_0, \dots, \zeta_m)$ of $\mathbb{F}$ there are derivations $\partial_0, \dots, \partial_m$ of $\mathbb{F}$ with $\partial_i\zeta_j = 1$ for $j = i$ and $\partial_i\zeta_j = 0$ for $j \ne i$, and each derivation $D$ of $\mathbb{F}$ is $D = \sum_iD(\zeta_i)\partial_i$. Lemma 6.16.17, parts 1 and 2: for a valued field $L$ of characteristic $p$ with real values, $d_L(h + h') \ge \min(d_L(h), d_L(h'))$ with equality if $d_L(h) \ne d_L(h')$, $d_L(c^ph) = d_L(h) + p\nu(c)$ for $c \in L^\times$, and $d_L(h + c^p) = d_L(h)$. The other statements that the proofs use are quoted in the proofs, with the hypotheses that we check.

In the first part of the section, the letter $y$ with an index, $y_i$, denotes a tail of the tower, and $g_i$ is an integer of the data. In the part on ties we use the notation of Section 6.16, where $y = (y_j)_{j \in J}$ are spectator coordinates and $g_a = c_a(s)$ are coefficients. The letter $s$ in $s_i(l)$ is not the invariant $s_L$.

### The data and the hypotheses

Fix a prime $p$, an algebraically closed field $k$ of characteristic $p$, and an integer $m \ge 2$. Let $w_1 = 1, w_2, \dots, w_m$ be positive real numbers that are linearly independent over $\mathbb{Q}$. Put $W = \max_aw_a$, $\lambda = W/(p - 1)$, and
$$G = \bigoplus_{a=1}^m\mathbb{Z}[1/p]w_a, \qquad \Lambda = \bigoplus_{a=1}^m\mathbb{Z}w_a.$$
The sums are direct because the $w_a$ are linearly independent over $\mathbb{Q}$. Let $H = k((\varpi^G))$ be the Hahn field of Lemma 6.10.1, let $\Omega = \Omega_H$ be as in Lemma 6.10.1, part 5, and put $x_a = \varpi^{w_a}$, so $\nu(x_a) = w_a$. The indices of $w$ and of $x$ are read modulo $m$ in $\{1, \dots, m\}$: so $w_{m+1} = w_1$ and $x_{m+1} = x_1$. The *data* are integers $g_i \ge 1$ and letters $z_i \in \{x_1, \dots, x_m\}$ for $i \ge 0$. Put $c_i = w_a$ if $z_i = x_a$, so $\nu(z_i) = c_i$.

As in Section 6.31, put $n_0 = 0$, $n_r = g_0 + \dots + g_{r-1}$ for $r \ge 1$, and $s_i(l) = g_i + \dots + g_{i+l-1}$ for $l \ge 0$, so $s_i(0) = 0$ and $s_i(l) \ge l$. For $i \ge 0$ and $r \ge 0$ put
$$e_i(r) = \sum_{l=0}^{r-1}p^{-s_i(l+1)}c_{i+l}, \qquad \delta_i = \lim_{r \to \infty}e_i(r), \qquad y_i = \sum_{r \ge 1}\varpi^{e_i(r)}.$$
Put $t = y_0$, $\delta = \delta_0$ and $K = k(x_1, \dots, x_m)$, and let $\mathbb{F}$ be the closure of $k(x_1, \dots, x_m, t)$ in $H$. Since $s_0(l + 1) = n_{l+1}$, we have $\delta = \sum_aA_aw_a$ with
$$A_a = \sum_{l \ge 0,\ z_l = x_a}p^{-n_{l+1}}.$$
The numbers $A_a$ depend only on the sequences $(g_i)$ and $(z_i)$, and not on the weights $w_a$.

Let $\Sigma = \mathbb{Z}_{\ge 1} \times \{x_1, \dots, x_m\}$ be the set of *letters*. For an infinite sequence $\tau = (h_l, u_l)_{l \ge 0}$ in $\Sigma$ put $V(\tau) = \sum_{l \ge 0}p^{-(h_0 + \dots + h_l)}c(u_l)$, where $c(x_a) = w_a$. The series converges, because $h_0 + \dots + h_l \ge l + 1$ and $c(u_l) \le W$. So $\delta_i = V((g_{i+l}, z_{i+l})_{l \ge 0})$, the value of the *tail* of the data at $i$. Let $\sigma$ be the cyclic shift of the letters: $\sigma(x_a) = x_{a+1}$, so $\sigma(x_m) = x_1$.

We name three hypotheses on the data. Each statement names the hypotheses that it uses. A statement that names none of them uses none of them.

- (H1$_m$) For each $a$ the set $\{g_i : z_i = x_a\}$ is unbounded.
- (H2$_m$) For each $M \ge 1$ there is $j \ge 1$ with $z_j = z_0$, $g_j > g_0$, and $(g_{j+l}, z_{j+l}) = (g_l, z_l)$ for $1 \le l \le M$.
- (H3$_m$) Some $A_a$ is not in $\mathbb{Q}$, and $1, w_2, \dots, w_m$ are linearly independent over the field $\mathbb{Q}(A_1, \dots, A_m)$.

For $m = 2$ these are, word for word, the hypotheses (AB1), (AB2) and (AB3) of Section 6.31, with $A = A_1$ and $B = A_2$: the condition that $1, w_2$ are linearly independent over $\mathbb{Q}(A, B)$ says $w_2 \notin \mathbb{Q}(A, B)$. For $m = 2$ the data above are the data of Section 6.31.

**Definition 6.32.1 (the cyclic design (C$_m$)).** A finite or infinite sequence $(h_l, u_l)$ of letters is *cyclic* if $u_{l+1} = \sigma(u_l)$ for each $l$ for which both letters exist. Let $\mathcal{W}_1, \mathcal{W}_2, \dots$ be an enumeration of all cyclic finite sequences of length at least $1$, the *cyclic words*. This set is countable. Build the sequence $(g_i, z_i)_{i \ge 0}$ in steps. Start with the one letter $(1, x_1)$. For $n = 1, 2, \dots$, let $x_a$ be the last letter of the sequence built so far, and let $x_b$ be the first letter of $\mathcal{W}_n$. Append the connecting letters $(1, x_{a+1}), (1, x_{a+2}), \dots, (1, x_{b-1})$, with the indices modulo $m$, and then append $\mathcal{W}_n$. If $b = a + 1$ modulo $m$, there are no connecting letters. If $b = a$, there are $m - 1$ connecting letters, from $x_{a+1}$ to $x_{a-1}$. In general there are $r - 1$ connecting letters, where $r \in \{1, \dots, m\}$ and $b \equiv a + r$ modulo $m$. The *cyclic design* (C$_m$) is this sequence $(g_i, z_i)$ together with weights $w_2, \dots, w_m$ such that (H3$_m$) holds. We write $\mathbb{F}_m$ for the field $\mathbb{F}$ of the cyclic design. For $a \in \{1, \dots, m\}$ let $\pi_a$ be the periodic cyclic sequence $(1, x_a)(1, x_{a+1})(1, x_{a+2})\cdots$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on no other statement.

This statement is not in Lean.

The enumeration is a fixed choice. Each choice gives a design, and the results below hold for each choice.

**Lemma 6.32.2 (the cyclic design satisfies the hypotheses).** Let $(g_i, z_i)$ be the sequence of Definition 6.32.1.

1. The sequence is cyclic, so $z_i = x_{i+1}$, with the index modulo $m$, for each $i \ge 0$. Each cyclic word occurs in it at some position $j \ge 1$, that is, as $(g_j, z_j), \dots, (g_{j+L-1}, z_{j+L-1})$ for a word of length $L$.
2. The sequence satisfies (H1$_m$) and (H2$_m$).
3. The sum $\sum_aA_a$ is not in $\mathbb{Q}$, so some $A_a$ is not in $\mathbb{Q}$. For each open interval $I$ of positive real numbers there are $w_2, \dots, w_m \in I$ such that (H3$_m$) holds. In particular the design (C$_m$) exists.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Definition 6.32.1, with its status.

This statement is not in Lean.

*Proof.* (1) Each $\mathcal{W}_n$ is cyclic. If the sequence built so far ends with $x_a$ and $\mathcal{W}_n$ starts with $x_b$, then the connecting letters continue the cycle from $\sigma(x_a) = x_{a+1}$ to $x_{b-1}$, and the next letter $x_b$ is $\sigma(x_{b-1})$. If there are no connecting letters, then $x_b = x_{a+1} = \sigma(x_a)$. So the whole sequence is cyclic. Since $z_0 = x_1$, we get $z_i = \sigma^i(x_1) = x_{i+1}$. Each cyclic word is some $\mathcal{W}_n$, and $\mathcal{W}_n$ is appended after at least the first letter, so it starts at a position $j \ge 1$.

(2) (H1$_m$): for each $h \ge 1$ and each $a$ the one letter word $(h, x_a)$ is cyclic, so by part 1 it occurs at a position $i$, with $g_i = h$ and $z_i = x_a$. (H2$_m$): let $M \ge 1$. The word $(g_1, z_1)\cdots(g_M, z_M)$ is cyclic by part 1, and $z_1 = x_2 = \sigma(x_1)$. So the word $(2, x_1)(g_1, z_1)\cdots(g_M, z_M)$ is cyclic. By part 1 it occurs at a position $j \ge 1$. Then $z_j = x_1 = z_0$, $g_j = 2 > 1 = g_0$, and $(g_{j+l}, z_{j+l}) = (g_l, z_l)$ for $1 \le l \le M$.

(3) We have $\sum_aA_a = \sum_{l \ge 0}p^{-n_{l+1}}$. Since $n_1 < n_2 < \dots$, this is the number in base $p$ whose digits after the point are $1$ exactly at the positions $n_1, n_2, \dots$ and $0$ at the other positions. The gaps $n_{l+1} - n_l = g_l$ between the digits $1$ are unbounded by (H1$_m$). A rational number has an eventually periodic sequence of digits. An eventually periodic sequence of digits with infinitely many digits $1$ has bounded gaps between its digits $1$. So $\sum_aA_a \notin \mathbb{Q}$, and some $A_a$ is not in $\mathbb{Q}$. The field $E = \mathbb{Q}(A_1, \dots, A_m)$ is countable, and $I$ is not countable. Choose $w_2 \in I$ outside $E$. For $c = 3, \dots, m$ choose $w_c \in I$ outside the countable set $E + Ew_2 + \dots + Ew_{c-1}$. Then $1, w_2, \dots, w_m$ are linearly independent over $E$: in a relation $e_1 + e_2w_2 + \dots + e_cw_c = 0$ with $e_i \in E$ and $e_c \ne 0$, $w_c$ would lie in $E + Ew_2 + \dots + Ew_{c-1}$. They are positive, and linearly independent over $\mathbb{Q} \subseteq E$. So (H3$_m$) holds, and the sequence with these weights is the design (C$_m$). $\square$

### The tower and its value group

**Lemma 6.32.3 (the series and the Frobenius relation).** Let the data be as above. No hypothesis (H1$_m$) to (H3$_m$) is used.

1. $e_i(r)$ is strictly increasing in $r$, $e_i(r) < \delta_i \le \lambda$, $y_i \in H$, and $\nu(y_i) = e_i(1) = p^{-g_i}c_i < \delta_i$. Also $\nu(y_i) \le W/p < \lambda$.
2. $p^{g_i}e_i(r) = c_i + e_{i+1}(r - 1)$ for $r \ge 1$. So $y_i^{p^{g_i}} = z_i(1 + y_{i+1})$ and $\delta_i = p^{-g_i}(c_i + \delta_{i+1})$.
3. $e_0(r) = e_0(j) + p^{-n_j}e_j(r - j)$ for $r > j$, and $\delta = e_0(j) + p^{-n_j}\delta_j$.
4. Put $t_j = \sum_{r=1}^{j}\varpi^{e_0(r)}$ and $m_j = \prod_{l < j}z_l^{p^{n_j - n_{l+1}}}$. Then $t_j^{p^{n_j}} \in k[x_1, \dots, x_m]$, $\nu(m_j) = p^{n_j}e_0(j)$, $(t - t_j)^{p^{n_j}} = m_jy_j$ and $\nu(t - t_j) = e_0(j + 1)$. So $y_j \in k(x_1, \dots, x_m, t)$ for each $j \ge 0$.
5. If $(g_{i+l}, z_{i+l}) = (g_{i'+l}, z_{i'+l})$ for $0 \le l \le M - 1$, then $\nu(y_i - y_{i'}) > e_i(M)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is Lemma 6.31.1 for $m$ letters. It depends on Lemma 6.10.1, parts 1 and 3, with its status.

This statement is not in Lean.

*Proof.* (1) The step from $e_i(r)$ to $e_i(r + 1)$ adds $p^{-s_i(r+1)}c_{i+r} > 0$. Since $s_i(l + 1) \ge l + 1$ and $c_{i+l} \le W$, we get $e_i(r) \le W\sum_{l \ge 0}p^{-(l+1)} = W/(p - 1) = \lambda$, and so $\delta_i \le \lambda$. A strictly increasing sequence lies below its limit. The exponents $e_i(r)$, $r \ge 1$, lie in $G$ and form a strictly increasing sequence, so the support of $y_i$ is well ordered and $y_i \in H$. All coefficients are $1$, so $\nu(y_i)$ is the least exponent $e_i(1) = p^{-g_i}c_i$. Since $g_i \ge 1$, $\nu(y_i) \le W/p < W/(p - 1)$.

(2) We have $s_i(1) = g_i$ and $s_i(l + 1) - g_i = s_{i+1}(l)$. So $p^{g_i}e_i(r) = c_i + \sum_{l=1}^{r-1}p^{-s_{i+1}(l)}c_{i+l} = c_i + e_{i+1}(r - 1)$. By Lemma 6.10.1, part 3, applied $g_i$ times, $y_i^{p^{g_i}} = \sum_{r \ge 1}\varpi^{c_i + e_{i+1}(r-1)} = \varpi^{c_i}(1 + y_{i+1}) = z_i(1 + y_{i+1})$, since $e_{i+1}(0) = 0$. Let $r \to \infty$ for $\delta_i$.

(3) For $l \ge j$ we have $n_{l+1} = n_j + s_j(l - j + 1)$. Split the sum that defines $e_0(r)$ at $l = j$. Let $r \to \infty$ for $\delta$.

(4) For $r \le j$ we have $p^{n_j}e_0(r) = \sum_{l < r}p^{n_j - n_{l+1}}c_l$ with $n_j - n_{l+1} \ge 0$. So $\varpi^{p^{n_j}e_0(r)} = \prod_{l < r}z_l^{p^{n_j - n_{l+1}}}$ is a monomial in $x_1, \dots, x_m$. By Lemma 6.10.1, part 3, $t_j^{p^{n_j}}$ is the sum of these monomials, and the case $r = j$ gives $\nu(m_j)$. By part 3, $t - t_j = \sum_{r > j}\varpi^{e_0(r)} = \varpi^{e_0(j)}\sum_{r' \ge 1}\varpi^{p^{-n_j}e_j(r')}$, with the least exponent $e_0(j + 1)$, and by Lemma 6.10.1, part 3, its $p^{n_j}$-th power is $\varpi^{p^{n_j}e_0(j)}y_j = m_jy_j$. In characteristic $p$, $(t - t_j)^{p^{n_j}} = t^{p^{n_j}} - t_j^{p^{n_j}}$. So $y_j = m_j^{-1}(t^{p^{n_j}} - t_j^{p^{n_j}}) \in k(x_1, \dots, x_m, t)$.

(5) The number $e_i(r)$ depends only on $(g_{i+l}, c_{i+l})$ for $l < r$. So the terms of $y_i$ and of $y_{i'}$ with $r \le M$ agree and cancel in $y_i - y_{i'}$. The other exponents are at least $e_i(M + 1)$ or $e_{i'}(M + 1)$, and both are larger than $e_i(M) = e_{i'}(M)$ by part 1. $\square$

**Proposition 6.32.4 (the distance of $t$ to the algebraic closure of the base).** Assume that the set of the $g_i$ is unbounded. Let $\tilde K$ be the algebraic closure of $K$ in $\Omega$.

1. $\Gamma_K = \Lambda$, and $x_1, \dots, x_m$ are algebraically independent over $k$.
2. $\nu(t - \rho) < \delta$ for each $\rho \in \tilde K$.
3. $\operatorname{dist}(t, \tilde K) = \delta$, and the distance is not attained. The elements $x_1, \dots, x_m, t$ are algebraically independent over $k$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is Proposition 6.31.2 for $m$ letters. It depends on Lemma 6.32.3, Lemma 6.10.1, parts 1 and 5, and (F4), with their status.

This statement is not in Lean.

*Proof.* (1) The monomials $x^j = \prod_ax_a^{j_a}$ with $j \in \mathbb{Z}^m$ have the values $\sum_aj_aw_a$. These values are pairwise different, because the $w_a$ are linearly independent over $\mathbb{Q}$. So a nonzero polynomial in $x_1, \dots, x_m$ has the least value of its monomials, and this value is finite. So the polynomial is not $0$, and $x_1, \dots, x_m$ are algebraically independent. The value of a quotient of polynomials lies in $\Lambda$, and each element of $\Lambda$ is the value of a monomial. So $\Gamma_K = \Lambda$.

(2) Let $\rho \in \tilde K$ with $\nu(t - \rho) \ge \delta$, and put $n = [K(\rho) : K]$. For $j \ge 0$ put $\tilde y_j = m_j^{-1}(\rho^{p^{n_j}} - t_j^{p^{n_j}}) \in K(\rho)$, with $t_j$ and $m_j$ as in Lemma 6.32.3, part 4. Then $\tilde y_j - y_j = m_j^{-1}(\rho - t)^{p^{n_j}}$ has a value at least $p^{n_j}\delta - p^{n_j}e_0(j) = \delta_j$, by Lemma 6.32.3, parts 3 and 4. By Lemma 6.32.3, part 1, $\nu(y_j) < \delta_j$, so $\nu(\tilde y_j) = \nu(y_j) = p^{-g_j}c_j$. By (F4), $n!\,\Gamma_{K(\rho)} \subseteq \Gamma_K = \Lambda$, so $n!\,p^{-g_j}c_j \in \Lambda$. The number $c_j$ is one of the basis elements $w_a$ of the free group $\Lambda$. So $n!\,p^{-g_j}$ is an integer, and $p^{g_j}$ divides $n!$. This holds for each $j$, and the $g_j$ are unbounded. This is false. So $\nu(t - \rho) < \delta$.

(3) We have $t_j \in \tilde K$, since $t_j^{p^{n_j}} \in K$, and $\nu(t - t_j) = e_0(j + 1)$ tends to $\delta$ by Lemma 6.32.3, part 4. With part 2, $\operatorname{dist}(t, \tilde K) = \delta$, and the distance is not attained. If $t$ were algebraic over $K$, then $\rho = t$ would give $\nu(t - \rho) = \infty \ge \delta$, against part 2. So $t$ is transcendental over $K$, and with part 1 the elements $x_1, \dots, x_m, t$ are algebraically independent. $\square$

**Proposition 6.32.5 (the value group).** Assume (H1$_m$). Then $\mathbb{F}$ is complete, $\nu$ has rank one on $\mathbb{F}$ and is trivial on $k$, and the residue field of $\mathbb{F}$ is $k$. The value group is $\Gamma_{\mathbb{F}} = G$. So $\Gamma_{\mathbb{F}} = p\Gamma_{\mathbb{F}}$, the rational rank of $\Gamma_{\mathbb{F}}$ is $m$, and $s_{\mathbb{F}} = 0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is Proposition 6.31.3 for $m$ letters. It depends on Lemma 6.32.3, Lemma 6.10.1, parts 1 and 2, and (F4), with their status.

This statement is not in Lean.

*Proof.* The field $H$ is complete (Lemma 6.10.1, part 2), and $\mathbb{F}$ is closed in $H$, so $\mathbb{F}$ is complete. The valuation of $H$ has rank one and is trivial on $k$ (Lemma 6.10.1, part 1). The residue field of $\mathbb{F}$ contains $k$ and lies in the residue field $k$ of $H$, so it is $k$. By (F4), $\Gamma_{\mathbb{F}}$ is the value group of the dense subfield $k(x, t)$, so it lies in $G$. By Lemma 6.32.3, part 4, $y_j \in k(x, t)$, so $\nu(y_j) = p^{-g_j}c_j \in \Gamma_{\mathbb{F}}$ for each $j$. Let $a \in \{1, \dots, m\}$ and $N \ge 0$. By (H1$_m$) there is $j$ with $z_j = x_a$ and $g_j \ge N$. Then $p^{-N}w_a = p^{g_j - N}\,p^{-g_j}w_a \in \Gamma_{\mathbb{F}}$. So $G \subseteq \Gamma_{\mathbb{F}}$, and $\Gamma_{\mathbb{F}} = G$. The group $G$ is $p$-divisible, so $\Gamma_{\mathbb{F}} = p\Gamma_{\mathbb{F}}$ and $s_{\mathbb{F}} = 0$. Since $G \otimes \mathbb{Q} = \bigoplus_a\mathbb{Q}w_a$, the rational rank is $m$. $\square$

### The analytic regime and the essential rank

For $a \in \{1, \dots, m\}$ put $L_a = k(t, x_b : b \ne a)$, let $\tilde L_a$ be the algebraic closure of $L_a$ in $\Omega$, and put
$$\beta_a^+ = \sup\{\delta_{i+1} : z_i = x_a\}.$$
Under (H1$_m$) the set is not empty, and $0 < \beta_a^+ \le \lambda$ by Lemma 6.32.3, part 1.

**Proposition 6.32.6 (the distance of a coordinate to the algebraic closure of the others).** Assume (H1$_m$), and let $a \in \{1, \dots, m\}$. Then $\nu(x_a - \rho) < w_a + \beta_a^+$ for each $\rho \in \tilde L_a$. So $\delta'_a = \operatorname{dist}(x_a, \tilde L_a) \le w_a + \beta_a^+ \le w_a + \lambda$ is finite. The element $x_a$ is transcendental over $L_a$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is Proposition 6.31.4 for $m$ letters, with the sharper bound $\beta_a^+$ in place of $\lambda$. It depends on Lemma 6.32.3, Proposition 6.32.4, Lemma 6.10.1, parts 1 and 5, (F4), and Volume 3, Definition 2.2.3 and Corollary 2.2.4, with their status.

This statement is not in Lean.

*Proof.* By Proposition 6.32.4, part 3, the elements $x_1, \dots, x_m, t$ are algebraically independent over $k$. So $x_a$ is transcendental over $L_a$, and $L_a$ has the transcendence degree $m$ over $k$.

Step 1: the value group of $L_a$. The group $\Gamma_{L_a}$ lies in $G$, so its rational rank is at most $m$. It contains the $m - 1$ values $w_b$, $b \ne a$, which are linearly independent over $\mathbb{Q}$. So its rational rank is $m - 1$ or $m$. The residue field of $L_a$ contains $k$ and lies in the residue field $k$ of $H$, so it is $k$. We use Volume 3, Definition 2.2.3: a valuation $v$ of a function field $L/k$ is an Abhyankar valuation if $\operatorname{rr}\Gamma_v + \operatorname{trdeg}(Lv/k) = \operatorname{trdeg}(L/k)$. We use Volume 3, Corollary 2.2.4: if $v$ is an Abhyankar valuation of a function field $L/k$ with the rational rank $r$, then $\Gamma_v \cong \mathbb{Z}^r$ as a group. The field $L_a$ is finitely generated over $k$, and $\nu$ is trivial on $k$.

- Case R$_m$: the rational rank of $\Gamma_{L_a}$ is $m$. Then $m + \operatorname{trdeg}(k/k) = m = \operatorname{trdeg}(L_a/k)$. So $\nu$ is an Abhyankar valuation of $L_a/k$, and Corollary 2.2.4 gives $\Gamma_{L_a} \cong \mathbb{Z}^m$. So $\Gamma_{L_a}$ is generated by $m$ elements of $G$. Each element of $G$ lies in $p^{-N}\Lambda$ for some $N$. So there is $N \ge 0$ with $\Gamma_{L_a} \subseteq p^{-N}\Lambda$.
- Case R$_{m-1}$: the rational rank of $\Gamma_{L_a}$ is $m - 1$. For $\gamma \in \Gamma_{L_a}$ the $m$ elements $\gamma$ and $w_b$, $b \ne a$, are linearly dependent over $\mathbb{Q}$, and the $w_b$ are linearly independent. So $\Gamma_{L_a} \subseteq Q_a = \sum_{b \ne a}\mathbb{Q}w_b$. Since the $w_c$ are linearly independent over $\mathbb{Q}$, $\mathbb{Q}w_a \cap Q_a = 0$.

Step 2: the recursion. Let $\rho \in \tilde L_a$, and assume $\nu(x_a - \rho) \ge w_a + \beta_a^+$. Put $\beta = (\rho - x_a)/x_a$. Then $\rho = x_a(1 + \beta)$ and $\nu(\beta) \ge \beta_a^+ > 0$. So $\nu(1 + \beta) = 0$, $\rho \ne 0$ and $\nu(\rho) = w_a$. For $i \ge 0$ put $\rho_i = \rho$ if $z_i = x_a$, and $\rho_i = z_i$ if $z_i \ne x_a$. Put $\eta_0 = t$ and $\eta_{i+1} = \eta_i^{p^{g_i}}/\rho_i - 1$. If $z_i \ne x_a$, then $z_i \in L_a$. So by induction each $\eta_i$ lies in $L_a(\rho)$. Put $\varepsilon_i = \eta_i - y_i$. We show $\nu(\varepsilon_i) \ge \delta_i$ by induction on $i$. For $i = 0$ we have $\varepsilon_0 = 0$. Assume $\nu(\varepsilon_i) \ge \delta_i$. In characteristic $p$ and by Lemma 6.32.3, part 2,
$$\eta_i^{p^{g_i}} = y_i^{p^{g_i}} + \varepsilon_i^{p^{g_i}} = z_i(1 + y_{i+1}) + \varepsilon_i^{p^{g_i}}.$$
By Lemma 6.32.3, part 2, $p^{g_i}\delta_i - c_i = \delta_{i+1}$.

- If $z_i \ne x_a$, then $\rho_i = z_i$, so $\eta_{i+1} = y_{i+1} + \varepsilon_i^{p^{g_i}}/z_i$ and $\varepsilon_{i+1} = \varepsilon_i^{p^{g_i}}/z_i$. Its value is at least $p^{g_i}\delta_i - c_i = \delta_{i+1}$.
- If $z_i = x_a$, then $\rho_i = \rho = x_a(1 + \beta)$ and $c_i = w_a$, so $\eta_{i+1} = (1 + y_{i+1})/(1 + \beta) + \varepsilon_i^{p^{g_i}}/\rho - 1$. So
$$\varepsilon_{i+1} = \frac{1 + y_{i+1}}{1 + \beta} - (1 + y_{i+1}) + \frac{\varepsilon_i^{p^{g_i}}}{\rho} = -\frac{(1 + y_{i+1})\beta}{1 + \beta} + \frac{\varepsilon_i^{p^{g_i}}}{\rho}.$$
The first term has the value $\nu(\beta)$, because $\nu(1 + y_{i+1}) = 0$ and $\nu(1 + \beta) = 0$, and $\nu(\beta) \ge \beta_a^+ \ge \delta_{i+1}$ by the definition of $\beta_a^+$, since $z_i = x_a$. The second term has a value at least $p^{g_i}\delta_i - w_a = \delta_{i+1}$. So $\nu(\varepsilon_{i+1}) \ge \delta_{i+1}$.

By Lemma 6.32.3, part 1, $\nu(y_i) < \delta_i \le \nu(\varepsilon_i)$. So $\nu(\eta_i) = \nu(y_i) = p^{-g_i}c_i$ for each $i \ge 0$, and these values lie in $\Gamma_{L_a(\rho)}$.

Step 3: the contradiction. The element $\rho$ is algebraic over $L_a$, so $n = [L_a(\rho) : L_a]$ is finite. By (F4), $n!\,\Gamma_{L_a(\rho)} \subseteq \Gamma_{L_a}$. In Case R$_m$, take $N$ as in Step 1. Then $n!\,p^{-g_i}c_i \in p^{-N}\Lambda$ for each $i$. Since $c_i$ is one of the basis elements $w_c$ of the free group $\Lambda$, the number $n!\,p^{N - g_i}$ is an integer. So $p^{g_i - N}$ divides $n!$ for each $i$ with $g_i > N$. By (H1$_m$) the $g_i$ are unbounded, and this is false for large $g_i$. In Case R$_{m-1}$, by (H1$_m$) there is $i$ with $z_i = x_a$. Then $n!\,p^{-g_i}w_a \in \Gamma_{L_a} \subseteq Q_a$, and this element of $\mathbb{Q}w_a$ is not $0$. This is false, since $\mathbb{Q}w_a \cap Q_a = 0$. In both cases we have a contradiction. So $\nu(x_a - \rho) < w_a + \beta_a^+$ for each $\rho \in \tilde L_a$, and $\delta'_a \le w_a + \beta_a^+ \le w_a + \lambda$. $\square$

**Proposition 6.32.7 (the coordinates, the $p$-degree and the essential rank).** Assume (H1$_m$).

1. $\mathbb{F}$ is a rational complete field of rational rank $m$ (Definition 6.11.7), and $(T, X_1, \dots, X_m) = (t, x_1, \dots, x_m)$ is a system of $\mathbb{F}$.
2. There are continuous derivations $\bar D_t, \bar D_1, \dots, \bar D_m$ of $\mathbb{F}$, all zero on $\mathbb{F}^p$, with $\bar D_tt = 1$, $\bar D_tx_b = 0$ for each $b$, and $\bar D_ax_a = 1$, $\bar D_ax_b = 0$ for $b \ne a$, $\bar D_at = 0$. They satisfy $\nu(\bar D_th) \ge \nu(h) - \delta$ and $\nu(\bar D_ah) \ge \nu(h) - \delta'_a$ for each $h \in \mathbb{F}^\times$, with $\delta'_a$ as in Proposition 6.32.6.
3. $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$. So $\mathbb{F}$ is of the analytic regime, and $(t, x_1, \dots, x_m)$ is a $p$-basis of $\mathbb{F}$.
4. $\operatorname{er}(\mathbb{F}) = m$, and $\mathbb{F}$ is in the open class, with $s_{\mathbb{F}} = 0 < m$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is Propositions 6.31.5 and 6.31.6 for $m$ letters. It depends on Propositions 6.32.4 to 6.32.6, Definition 6.11.7, Lemmas 6.10.4, part 2, 6.10.5, 6.10.6 and 6.10.7, Lemma 6.11.9, part 1, and Proposition 6.26.8, part 2, with their status.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.32.5, $\mathbb{F}$ is complete, $\nu$ has rank one and is trivial on $k$, the residue field is $k$, and the value group has the rational rank $m$. By Proposition 6.32.4, part 3, $t, x_1, \dots, x_m$ are algebraically independent over $k$. The values $w_1, \dots, w_m$ of $x_1, \dots, x_m$ are linearly independent over $\mathbb{Q}$. The field $k(t, x_1, \dots, x_m)$ is dense in $\mathbb{F}$, because $\mathbb{F}$ is its closure. These are the conditions of Definition 6.11.7.

(2) Let $E = k(x_1, \dots, x_m, t)$, a dense subfield of the complete field $\mathbb{F}$ of rank one. We quote three lemmas, as Section 6.31 does. Lemma 6.10.4, part 2: if $K' \subseteq N$ is a subfield, $D \colon K' \to N$ is a derivation, $u \in N$ is transcendental over $K'$ and $c \in N$, then $D$ has exactly one extension to a derivation $D' \colon K'(u) \to N$ with $D'u = c$. Lemma 6.10.7: if $\Omega$ is an algebraically closed valued field of rank one, $K' \subseteq \Omega$ is a subfield, $u \in \Omega$ is transcendental over $K'$, and $\operatorname{dist}(u, \tilde K')$ is a finite number $\delta''$, where $\tilde K'$ is the algebraic closure of $K'$ in $\Omega$, then the $K'$-linear derivation $D$ of $K'(u)$ with $Du = 1$ satisfies $\nu(Dh) \ge \nu(h) - \delta''$ for each $h \in K'(u)^\times$. Lemma 6.10.6: if $N$ is a complete valued field of rank one, $E \subseteq N$ is a dense subfield, $C$ is a real number and $D \colon E \to N$ is a derivation with $\nu(Dh) \ge \nu(h) - C$ for each $h \in E^\times$, then $D$ has exactly one continuous extension $\bar D \colon N \to N$, it is a derivation with $\nu(\bar Dh) \ge \nu(h) - C$ for each $h \in N^\times$ (part 1), $\bar D$ is zero on $N^p$ (part 2), and if $A \subseteq N$ with $\bar D(A) = 0$ and $u \in N$ with $\bar Du \ne 0$, then $u \notin N^p(A)$ (part 3).

The field $\Omega$ is algebraically closed, and $\nu$ has rank one on it (Lemma 6.10.1, part 5). Its valuation extends the valuation of $H$. By Proposition 6.32.4, part 3, $t$ is transcendental over $K$, $E = K(t)$, and $\operatorname{dist}(t, \tilde K) = \delta$ is finite. Lemma 6.10.4, part 2, with $N = E$, $K' = K$, $D = 0$, $u = t$ and $c = 1$, gives the $K$-linear derivation $D_t$ of $E$ with $D_tt = 1$. Lemma 6.10.7 with $K' = K$ and $u = t$ gives $\nu(D_th) \ge \nu(h) - \delta$ for each $h \in E^\times$. Lemma 6.10.6, parts 1 and 2, with $N = \mathbb{F}$ and $C = \delta$, gives $\bar D_t$. Since $D_t$ is $K$-linear, $\bar D_tx_b = 0$ for each $b$. In the same way, for each $a$ the element $x_a$ is transcendental over $L_a$, $E = L_a(x_a)$, and $\delta'_a$ is finite (Proposition 6.32.6). Lemma 6.10.4, part 2, gives the $L_a$-linear derivation $D_a$ of $E$ with $D_ax_a = 1$. Lemma 6.10.7 with $K' = L_a$ and $u = x_a$ gives $\nu(D_ah) \ge \nu(h) - \delta'_a$, and Lemma 6.10.6, parts 1 and 2, gives $\bar D_a$. Since $D_a$ is $L_a$-linear, $\bar D_at = 0$ and $\bar D_ax_b = 0$ for $b \ne a$.

(3) The field $k$ is perfect, so $k \subseteq E^p$, and $E = E^p(x_1, \dots, x_m, t)$. Lemma 6.10.5 says: if $N$ is a complete valued field of rank one, $E \subseteq N$ is a dense subfield and $B \subseteq E$ is finite with $E = E^p(B)$, then $N = N^p(B)$. With $N = \mathbb{F}$ and $B = \{x_1, \dots, x_m, t\}$ it gives $\mathbb{F} = \mathbb{F}^p(x_1, \dots, x_m, t)$. Consider the chain $P_0 \subseteq P_1 \subseteq \dots \subseteq P_m \subseteq P_{m+1} = \mathbb{F}$ with $P_a = \mathbb{F}^p(x_1, \dots, x_a)$ for $0 \le a \le m$. For $1 \le a \le m$ the derivation $\bar D_a$ is zero on $x_1, \dots, x_{a-1}$, and $\bar D_ax_a = 1$. So $x_a \notin P_{a-1}$ by Lemma 6.10.6, part 3. The derivation $\bar D_t$ is zero on $x_1, \dots, x_m$, and $\bar D_tt = 1$, so $t \notin P_m$. Let $L$ be a field with $\mathbb{F}^p \subseteq L \subseteq \mathbb{F}$, and let $u \in \mathbb{F} \setminus L$. Then $[L(u) : L] = p$. Indeed, $u^p \in L$, so the minimal polynomial $f$ of $u$ over $L$ divides $X^p - u^p = (X - u)^p$. So $f = (X - u)^r$ with $1 \le r \le p$. The coefficient of $X^{r-1}$ in $f$ is $-ru$, and it lies in $L$. If $r < p$, then $r$ is invertible in $\mathbb{F}_p \subseteq L$, so $u \in L$, which is false. So $r = p$. So each step of the chain has the degree $p$, and $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$. By Lemma 6.11.9, part 1, the system $(t, x_1, \dots, x_m)$ is a $p$-basis.

(4) By part 1, part 3 and Proposition 6.32.5, $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime with $\Gamma_{\mathbb{F}} = p\Gamma_{\mathbb{F}}$. This is the setting of Section 6.26, and Proposition 6.26.8, part 2, says: if $\Gamma = p\Gamma$, then $\operatorname{er}(\mathbb{F}) = m$. Part 2 has no further hypothesis. So $\operatorname{er}(\mathbb{F}) = m$. By Proposition 6.32.5, $s_{\mathbb{F}} = 0 < m$, so $\mathbb{F}$ is in the open class. $\square$

### The distance of $t$

**Proposition 6.32.8 (the distance of $t$).** Assume (H1$_m$) and (H2$_m$). Then $d(t) = \delta = \sum_aA_aw_a$. If also (H3$_m$) holds, then $\delta \notin \Gamma_{\mathbb{F}} \otimes \mathbb{Q} = \bigoplus_a\mathbb{Q}w_a$, and the distance $d(t)$ is not attained.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is Proposition 6.31.7 and Lemma 6.31.9 for $m$ letters. It depends on Lemma 6.32.3, Propositions 6.32.5 and 6.32.7, with their status.

This statement is not in Lean.

*Proof.* Upper bound. Let $b \in \mathbb{F}$. Since $\bar D_t$ is zero on $\mathbb{F}^p$, $\bar D_t(t - b^p) = 1$. By Proposition 6.32.7, part 2, $0 = \nu(1) \ge \nu(t - b^p) - \delta$. So $d(t) \le \delta$.

Lower bound. Let $M \ge 1$, and take $j \ge 1$ as in (H2$_m$). By Lemma 6.32.3, part 4, $y_j \in \mathbb{F}$, and $g_j - g_0 \ge 1$. Put $b = y_j^{p^{g_j - g_0 - 1}} \in \mathbb{F}$. Then $b^{p \cdot p^{g_0}} = y_j^{p^{g_j}}$. By Lemma 6.32.3, part 2, and $z_j = z_0$,
$$(t - b^p)^{p^{g_0}} = y_0^{p^{g_0}} - y_j^{p^{g_j}} = z_0(1 + y_1) - z_0(1 + y_{j+1}) = z_0(y_1 - y_{j+1}).$$
By (H2$_m$) the letters $(g_{1+l}, z_{1+l})$ and $(g_{j+1+l}, z_{j+1+l})$ agree for $0 \le l \le M - 1$, so Lemma 6.32.3, part 5, gives $\nu(y_1 - y_{j+1}) > e_1(M)$. So $\nu(t - b^p) > p^{-g_0}(c_0 + e_1(M)) = e_0(M + 1)$, by Lemma 6.32.3, part 2. As $M \to \infty$, $e_0(M + 1) \to \delta$. So $d(t) \ge \delta$.

The value group. By Proposition 6.32.5, $\Gamma_{\mathbb{F}} = G$, so $\Gamma_{\mathbb{F}} \otimes \mathbb{Q} = \bigoplus_a\mathbb{Q}w_a$. Assume (H3$_m$), and let $\delta = \sum_aq_aw_a$ with $q_a \in \mathbb{Q}$. Then $\sum_a(A_a - q_a)w_a = 0$, with $w_1 = 1$ and the coefficients in $E = \mathbb{Q}(A_1, \dots, A_m)$. By (H3$_m$), $1, w_2, \dots, w_m$ are linearly independent over $E$, so $A_a = q_a \in \mathbb{Q}$ for each $a$. This contradicts (H3$_m$). So $\delta \notin \Gamma_{\mathbb{F}} \otimes \mathbb{Q}$. Each $\nu(t - b^p)$ with $b \in \mathbb{F}$ lies in $\Gamma_{\mathbb{F}}$, because $t \notin \mathbb{F}^p$ (Proposition 6.32.7, part 3). So the supremum $\delta$ is not attained. $\square$

### The exact distances of the letters

**Lemma 6.32.9 (the distance of an inverse).** Let $L$ be a valued field of characteristic $p$ with real values, and let $u \in L$ with $\nu(u) = 0$ and $d_L(u) > 0$. Then $d_L(u^{-1}) = d_L(u)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on no other statement.

This statement is not in Lean.

*Proof.* Let $b \in L$ with $\nu(u - b^p) > 0$. Then $\nu(b^p) = \nu(u) = 0$, so $b \ne 0$, and
$$u^{-1} - (b^{-1})^p = \frac{b^p - u}{ub^p}$$
has the value $\nu(u - b^p)$, also if this value is $\infty$. So $d_L(u^{-1}) \ge \nu(u - b^p)$. Since $d_L(u) > 0$, the supremum $d_L(u)$ of the numbers $\nu(u - b^p)$ is the supremum over the $b$ with $\nu(u - b^p) > 0$. So $d_L(u^{-1}) \ge d_L(u)$. Now $\nu(u^{-1}) = 0$ and $d_L(u^{-1}) \ge d_L(u) > 0$, so the same argument for $u^{-1}$ in place of $u$ gives $d_L(u) \ge d_L(u^{-1})$. $\square$

**Lemma 6.32.10 (a letter and the next tail).** Let $i \ge 0$ with $z_i = x_a$. Then $d(x_a) = w_a + d(y_{i+1})$, where $d = d_{\mathbb{F}}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.3, Lemma 6.32.9 and Lemma 6.16.17, part 2, with their status.

This statement is not in Lean.

*Proof.* By Lemma 6.32.3, part 4, $y_i \in \mathbb{F}$. Put $c = y_i^{p^{g_i - 1}} \in \mathbb{F}^\times$. By Lemma 6.32.3, part 2, $c^p = y_i^{p^{g_i}} = x_a(1 + y_{i+1})$. Since $\nu(y_{i+1}) > 0$, $\nu(1 + y_{i+1}) = 0$, and $p\nu(c) = w_a$. So $x_a = c^p(1 + y_{i+1})^{-1}$, and Lemma 6.16.17, part 2, gives $d(x_a) = w_a + d((1 + y_{i+1})^{-1})$. By Lemma 6.16.17, part 2, with $1 = 1^p$, $d(1 + y_{i+1}) = d(y_{i+1})$, and $d(y_{i+1}) \ge \nu(y_{i+1} - 0) > 0$. So Lemma 6.32.9 with $u = 1 + y_{i+1}$ gives $d((1 + y_{i+1})^{-1}) = d(1 + y_{i+1}) = d(y_{i+1})$. $\square$

**Lemma 6.32.11 (a lower bound by a repeated tail).** Let $j, j' \ge 0$ and $M \ge 1$ with $z_{j'} = z_j$, $g_{j'} > g_j$, and $(g_{j+1+l}, z_{j+1+l}) = (g_{j'+1+l}, z_{j'+1+l})$ for $0 \le l \le M - 1$. Then $d(y_j) > e_j(M + 1)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.3, with its status.

This statement is not in Lean.

*Proof.* By Lemma 6.32.3, part 4, $y_{j'} \in \mathbb{F}$. Put $b = y_{j'}^{p^{g_{j'} - g_j - 1}} \in \mathbb{F}$, so $b^{p \cdot p^{g_j}} = y_{j'}^{p^{g_{j'}}}$. By Lemma 6.32.3, part 2, and $z_{j'} = z_j$,
$$(y_j - b^p)^{p^{g_j}} = z_j(1 + y_{j+1}) - z_j(1 + y_{j'+1}) = z_j(y_{j+1} - y_{j'+1}).$$
By Lemma 6.32.3, part 5, with $i = j + 1$ and $i' = j' + 1$, this element has a value larger than $c_j + e_{j+1}(M)$, and $c_j + e_{j+1}(M) = p^{g_j}e_j(M + 1)$ by Lemma 6.32.3, part 2. So $\nu(y_j - b^p) > e_j(M + 1)$, and $d(y_j) > e_j(M + 1)$. $\square$

**Lemma 6.32.12 (the largest value of a cyclic tail).** Let $b \in \{1, \dots, m\}$, and let $\tau = (h_l, u_l)_{l \ge 0}$ be a cyclic infinite sequence of letters with $u_0 = x_b$. Then $V(\tau) \le V(\pi_b)$, with equality only for $\tau = \pi_b$, and
$$V(\pi_b) = \frac{1}{p^m - 1}\sum_{j=0}^{m-1}p^{m-1-j}w_{b+j}.$$

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on no other statement.

This statement is not in Lean.

*Proof.* Since $\tau$ is cyclic, $u_l = x_{b+l}$ for each $l$. So $V(\tau) = \sum_{l \ge 0}p^{-(h_0 + \dots + h_l)}w_{b+l}$. Since each $h_i \ge 1$, the term with the index $l$ is at most $p^{-(l+1)}w_{b+l}$, which is the term of $V(\pi_b)$, and it is equal to it for each $l$ only if all $h_l = 1$. So $V(\tau) \le V(\pi_b)$, with equality only for $\tau = \pi_b$. Write $l = j + qm$ with $0 \le j \le m - 1$ and $q \ge 0$. Then $w_{b+l} = w_{b+j}$, and
$$V(\pi_b) = \sum_{j=0}^{m-1}w_{b+j}\sum_{q \ge 0}p^{-(j+1+qm)} = \sum_{j=0}^{m-1}w_{b+j}\,\frac{p^{-(j+1)}}{1 - p^{-m}} = \sum_{j=0}^{m-1}w_{b+j}\,\frac{p^{m-1-j}}{p^m - 1}. \qquad \square$$

**Theorem 6.32.13 (the exact distances of the letters).** Let $\mathbb{F} = \mathbb{F}_m$ be the field of the cyclic design (C$_m$), and let $a \in \{1, \dots, m\}$. Then
$$d(x_a) = \delta'_a = w_a + V(\pi_{a+1}) = pV(\pi_a) = \frac{1}{p^m - 1}\sum_{j=0}^{m-1}p^{m-j}w_{a+j}.$$
Also $d(y_{i+1}) = V(\pi_{a+1})$ for each $i$ with $z_i = x_a$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.2, Propositions 6.32.6 and 6.32.7, and Lemmas 6.32.10 to 6.32.12, with their status.

This statement is not in Lean.

*Proof.* By Lemma 6.32.2 the design satisfies (H1$_m$), so Propositions 6.32.6 and 6.32.7 apply.

Upper bound. Let $i$ be an index with $z_i = x_a$. By Lemma 6.32.2, part 1, the tail $(g_{i+1+l}, z_{i+1+l})_{l \ge 0}$ is cyclic, and its first letter is $z_{i+1} = \sigma(x_a) = x_{a+1}$. So $\delta_{i+1} \le V(\pi_{a+1})$ by Lemma 6.32.12. So $\beta_a^+ \le V(\pi_{a+1})$, and Proposition 6.32.6 gives $\delta'_a \le w_a + V(\pi_{a+1})$. Let $b \in \mathbb{F}$. Since $\bar D_a$ is zero on $\mathbb{F}^p$, $\bar D_a(x_a - b^p) = 1$, and Proposition 6.32.7, part 2, gives $0 \ge \nu(x_a - b^p) - \delta'_a$. So $d(x_a) \le \delta'_a \le w_a + V(\pi_{a+1})$.

Lower bound. Let $N \ge 1$. Let $U$ be the cyclic word $(1, x_a)(1, x_{a+1})(1, x_{a+2})\cdots(1, x_{a+mN+1})$ of length $mN + 2$, and let $U'$ be the cyclic word $(2, x_{a+1})(1, x_{a+2})\cdots(1, x_{a+mN+1})$ of length $mN + 1$. By Lemma 6.32.2, part 1, $U$ occurs at some position $i$ and $U'$ occurs at some position $j'$. Put $j = i + 1$. Then $z_i = x_a$, $z_j = x_{a+1} = z_{j'}$, and $g_{j'} = 2 > 1 = g_j$. For $0 \le l \le mN - 1$ we have $(g_{j+1+l}, z_{j+1+l}) = (1, x_{a+l+2})$, from the letter of $U$ with the index $l + 2 \le mN + 1$, and $(g_{j'+1+l}, z_{j'+1+l}) = (1, x_{a+l+2})$, from the letter of $U'$ with the index $l + 1 \le mN$. So Lemma 6.32.11 with $M = mN$ gives $d(y_j) > e_j(mN + 1)$. The letters at the positions $j, \dots, j + mN$ are $(1, x_{a+1}), \dots, (1, x_{a+1+mN})$, so $s_j(l + 1) = l + 1$ for $l \le mN$, and
$$e_j(mN + 1) = \sum_{l=0}^{mN}p^{-(l+1)}w_{a+1+l}$$
is a partial sum of the series $V(\pi_{a+1})$. As $N \to \infty$ it tends to $V(\pi_{a+1})$. Lemma 6.32.10 with $z_i = x_a$ gives $d(x_a) = w_a + d(y_j) > w_a + e_j(mN + 1)$ for each $N$. So $d(x_a) \ge w_a + V(\pi_{a+1})$.

So $d(x_a) = \delta'_a = w_a + V(\pi_{a+1})$, and by Lemma 6.32.10, $d(y_{i+1}) = V(\pi_{a+1})$ for each $i$ with $z_i = x_a$. It remains to compute. By Lemma 6.32.12, with $q = j + 1$,
$$V(\pi_{a+1}) = \frac{1}{p^m - 1}\sum_{q=1}^{m}p^{m-q}w_{a+q}.$$
The term $q = m$ is $w_{a+m}/(p^m - 1) = w_a/(p^m - 1)$, and $w_a + w_a/(p^m - 1) = p^mw_a/(p^m - 1)$. So
$$w_a + V(\pi_{a+1}) = \frac{1}{p^m - 1}\Bigl(p^mw_a + \sum_{q=1}^{m-1}p^{m-q}w_{a+q}\Bigr) = \frac{1}{p^m - 1}\sum_{q=0}^{m-1}p^{m-q}w_{a+q},$$
and this is $p$ times the sum $V(\pi_a) = \sum_{q=0}^{m-1}p^{m-1-q}w_{a+q}/(p^m - 1)$ of Lemma 6.32.12. $\square$

For $m = 2$ this gives $d(x_1) = p(p + w_2)/(p^2 - 1)$ and $d(x_2) = p(1 + pw_2)/(p^2 - 1)$. For $m = 3$ and $p = 2$ it gives $d(x_1) = (8 + 4w_2 + 2w_3)/7$. In the cyclic design the comparison of the tails in Lemma 6.32.12 is term by term, because the letters of a cyclic sequence are fixed by its first letter. So no condition on the weights is needed.

**Theorem 6.32.14 (the $m + 1$ distances lie in pairwise different cosets).** Let $\mathbb{F} = \mathbb{F}_m$ be the field of the cyclic design (C$_m$), with $m \ge 2$ and any prime $p$, and put $\Gamma = \Gamma_{\mathbb{F}}$.

1. $d(x_a) \in (\Gamma \otimes \mathbb{Q}) \setminus \Gamma$ for each $a$.
2. $d(x_a) - d(x_b) \notin \Gamma$ for $a \ne b$.
3. $d(t) - d(x_a) \notin \Gamma \otimes \mathbb{Q}$ for each $a$.
4. So the $m + 1$ distances $d(t), d(x_1), \dots, d(x_m)$ lie in pairwise different cosets of $\Gamma$ in $\mathbb{R}$. Modulo $\Gamma \otimes \mathbb{Q}$ they lie in exactly two classes: all $d(x_a)$ lie in the class of $0$, and $d(t)$ lies in another class.
5. None of the distances $d(t), d(x_1), \dots, d(x_m)$ is attained.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.2, Propositions 6.32.5, 6.32.7 and 6.32.8, and Theorem 6.32.13, with their status.

This statement is not in Lean.

*Proof.* Put $P = p^m - 1$. Since $p \ge 2$ and $m \ge 2$, $P \ge 3$, and $P$ is prime to $p$. By Proposition 6.32.5, $\Gamma = G = \bigoplus_c\mathbb{Z}[1/p]w_c$. Since the $w_c$ are linearly independent over $\mathbb{Q}$, an element $\sum_cq_cw_c$ with $q_c \in \mathbb{Q}$ lies in $\Gamma$ if and only if $q_c \in \mathbb{Z}[1/p]$ for each $c$. A rational number $u/P$ with $u \in \mathbb{Z}$ lies in $\mathbb{Z}[1/p]$ if and only if $P$ divides $u$: if $u/P = v/p^e$ with $v \in \mathbb{Z}$, then $up^e = vP$, and $P$ is prime to $p$. In the formula of Theorem 6.32.13 the indices $a, a + 1, \dots, a + m - 1$ are pairwise different modulo $m$. So each $w_c$ occurs in $d(x_a)$ exactly once: $w_{a+j}$ has the coefficient $p^{m-j}/P$ for $0 \le j \le m - 1$.

(1) Clearly $d(x_a) \in \bigoplus_c\mathbb{Q}w_c = \Gamma \otimes \mathbb{Q}$. The coefficient of $w_a$ in $d(x_a)$ is $p^m/P$, and $P$ does not divide $p^m$, because $P > 1$ is prime to $p$. So $d(x_a) \notin \Gamma$.

(2) Let $a \ne b$, and let $r \in \{1, \dots, m - 1\}$ with $a \equiv b + r$ modulo $m$. The coefficient of $w_a$ in $d(x_a)$ is $p^m/P$. In $d(x_b)$ the weight $w_a = w_{b+r}$ has the index $j = r$, with the coefficient $p^{m-r}/P$. So the coefficient of $w_a$ in $d(x_a) - d(x_b)$ is $p^{m-r}(p^r - 1)/P$. If it were in $\mathbb{Z}[1/p]$, then $P$ would divide $p^{m-r}(p^r - 1)$, and so $P$ would divide $p^r - 1$, since $P$ is prime to $p$. But $0 < p^r - 1 < p^m - 1 = P$. So $d(x_a) - d(x_b) \notin \Gamma$.

(3) By Lemma 6.32.2 the design satisfies (H1$_m$), (H2$_m$) and (H3$_m$). So $d(t) = \delta \notin \Gamma \otimes \mathbb{Q}$ by Proposition 6.32.8, while $d(x_a) \in \Gamma \otimes \mathbb{Q}$ by part 1.

(4) Two numbers lie in the same coset of $\Gamma$ if and only if their difference lies in $\Gamma$. Parts 2 and 3 show that no two of the $m + 1$ distances do. The classes modulo $\Gamma \otimes \mathbb{Q}$ follow from parts 1 and 3.

(5) The members $t, x_1, \dots, x_m$ do not lie in $\mathbb{F}^p$ (Proposition 6.32.7, part 3). So each number $\nu(x_a - b^p)$ or $\nu(t - b^p)$ with $b \in \mathbb{F}$ lies in $\Gamma$. By part 1, $d(x_a) \notin \Gamma$, and by part 3, $d(t) \notin \Gamma$. So no distance is attained. $\square$

So for the cyclic design the cosets are pairwise different for each $m \ge 2$ and each prime $p$, also for $p = 2$ and $m = 2$, where $P = 3$.

### The distance formula and (UP)

**Theorem 6.32.15 (the distance formula, (DIR) and (UP) for $\mathbb{F}_m$).** Let $\mathbb{F} = \mathbb{F}_m$ be the field of the cyclic design (C$_m$), $m \ge 2$, and put $\zeta = (\zeta_0, \zeta_1, \dots, \zeta_m) = (t, x_1, \dots, x_m)$.

1. $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, with $\Gamma = G = p\Gamma$, the residue field $k$, $s_{\mathbb{F}} = 0$ and $\operatorname{er}(\mathbb{F}) = m$. It is in the open class.
2. $d(t) = \delta \notin \Gamma \otimes \mathbb{Q}$, and $d(x_a) = \frac{1}{p^m - 1}\sum_{j=0}^{m-1}p^{m-j}w_{a+j}$ for each $a$.
3. For each $h \in \mathbb{F}$,
$$d(h) = \min\Bigl(\nu(\bar D_th) + \delta,\ \min_{1 \le a \le m}\bigl(\nu(\bar D_ah) + d(x_a)\bigr)\Bigr),$$
and for $h \notin \mathbb{F}^p$ exactly one of the $m + 1$ terms is minimal. Its index $i$ is the *type* of $h$, and $d(h) \in d(\zeta_i) + \Gamma$.
4. If $h \in \mathbb{F} \setminus \mathbb{F}^p$ has the type $i$, then $h = c^p\zeta_i + h'$ with $c \in \mathbb{F}^\times$, $h' \in \mathbb{F}$, $d(h) = p\nu(c) + d(\zeta_i)$ and $d(h') > d(h)$. So $h \parallel \zeta_i$, and $\mathbb{F}$ has (DIR) and satisfies (NF).
5. $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$, that is, (UP) holds for $\mathbb{F}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.2, Propositions 6.32.5 to 6.32.8, Theorems 6.32.13 and 6.32.14, Lemma 6.11.9, part 1, (K1) of Section 6.19, Lemma 6.21.12, Theorem 6.21.13, Definitions 6.22.1 and 6.26.22, and Corollary 6.27.2, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.32.2 the design satisfies (H1$_m$), and part 1 is Propositions 6.32.5 and 6.32.7. (2) is Proposition 6.32.8 and Theorem 6.32.13, with (H1$_m$) to (H3$_m$) from Lemma 6.32.2.

We check the hypotheses of Lemma 6.21.12, in the setting of Section 6.21, where $k$ is algebraically closed. The field $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime (part 1). The family $\zeta$ is a system with $\zeta_0 = t$ (Proposition 6.32.7, part 1). By Lemma 6.11.9, part 1, $\zeta$ is a $p$-basis, so (K1) of Section 6.19 gives the derivations $\partial_0, \dots, \partial_m$ for $\zeta$. The distances $d(\zeta_0) = \delta$ and $d(\zeta_a) = d(x_a)$ lie in pairwise different cosets of $\Gamma$ (Theorem 6.32.14, part 4). So Lemma 6.21.12 applies. We identify the derivations. By (K1), $\bar D_t = \sum_i\bar D_t(\zeta_i)\partial_i$. By Proposition 6.32.7, part 2, $\bar D_t(\zeta_0) = 1$ and $\bar D_t(\zeta_a) = 0$ for $a \ge 1$. So $\bar D_t = \partial_0$. In the same way $\bar D_a = \partial_a$ for $1 \le a \le m$.

(3) Lemma 6.21.12, part 1, gives $d(h) = \min_i(\nu(\partial_ih) + d(\zeta_i))$, and for $h \notin \mathbb{F}^p$ exactly one index attains the minimum. With $\partial_0 = \bar D_t$ and $\partial_a = \bar D_a$ this is the formula of part 3. For $h \notin \mathbb{F}^p$ the minimum $d(h)$ is finite, so $\partial_ih \ne 0$ for the minimizing index $i$, and $\nu(\partial_ih) \in \Gamma$. So $d(h) \in d(\zeta_i) + \Gamma$.

(4) Since $\Gamma = p\Gamma$ (part 1), Lemma 6.21.12, part 2, gives $c$ and $h'$ with $h = c^p\zeta_i + h'$, $d(h) = p\nu(c) + d(\zeta_i)$ and $d(h') > d(h)$. So $d(h - c^p\zeta_i) > d(h)$, and $h \parallel \zeta_i$ by Definition 6.22.1. The element $\zeta_i$ is a member of the system $\zeta$. So each $h \in \mathbb{F} \setminus \mathbb{F}^p$ has the direction of a member of a system, and $\mathbb{F}$ has (DIR) (Definition 6.26.22). Corollary 6.27.2, part 1, says that a field with (DIR) satisfies (NF). The setting of Section 6.27 is a rational complete field of the analytic regime, as here.

(5) Theorem 6.21.13 assumes $\mathbb{F}$ and $\zeta$ as in Lemma 6.21.12, which we checked above, and $\Gamma = p\Gamma$, which is part 1. It gives $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. $\square$

The proof of (UP) needs no hypothesis (G), $(\mathrm{G}_T)$ or (U2). The only inputs are the cyclic design, which exists by Lemma 6.32.2, and the statements of the handbook named in the status paragraph.

**Remark 6.32.16 (a second proof by Theorem 6.22.11, and a distance basis).** Let $\mathbb{F} = \mathbb{F}_m$ and $\zeta$ be as in Theorem 6.32.15.

1. The system $\zeta$ satisfies the conditions (a), (b) and (c) of Lemma 6.22.10. In particular the differentials $dt, dx_1, \dots, dx_m$ are orthogonal in $\Omega_{\mathbb{F}}$.
2. Theorem 6.22.11 applies to $\mathbb{F}$ and $\zeta$. So it gives a second proof of (UP) for $\mathbb{F}$.
3. By Remark 6.22.12, part 2, $\zeta$ is a distance basis with $m + 1$ classes of one element each. Each $h \in \mathbb{F} \setminus \mathbb{F}^p$ has the direction of exactly one member $\zeta_i$, and $i$ is the type of $h$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.32.7, Theorems 6.32.13 to 6.32.15, Lemma 6.22.10, Theorem 6.22.11, Remark 6.22.12, part 2, and Lemma 6.16.17, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.32.7, part 2, the derivations $D_0 = \bar D_t$ and $D_a = \bar D_a$ are the derivations dual to $\zeta$, and they satisfy $\nu(\bar D_th) \ge \nu(h) - \delta$ and $\nu(\bar D_ah) \ge \nu(h) - \delta'_a$ for each $h \in \mathbb{F}^\times$. By Proposition 6.32.8 and Theorem 6.32.13, $\delta = d(t) = d(\zeta_0)$ and $\delta'_a = d(x_a) = d(\zeta_a)$. So condition (c) of Lemma 6.22.10 holds: $\nu(D_ih) \ge \nu(h) - d(\zeta_i)$ for each $i$ and each $h \in \mathbb{F}^\times$. By Lemma 6.22.10 the three conditions are equivalent, so (a) and (b) hold too. Condition (a) says that the differentials $d\zeta_i$ are orthogonal.

(2) Theorem 6.22.11 assumes: $k$ algebraically closed; $\mathbb{F}$ a rational complete field of rational rank $m$ of the analytic regime with $\Gamma = p\Gamma$; a system $\zeta$ that satisfies the conditions of Lemma 6.22.10; and $d(\zeta_i) = d(\zeta_j)$ whenever $d(\zeta_i) - d(\zeta_j) \in \Gamma$. The first two hold by Theorem 6.32.15, part 1, the third by part 1 of this remark. By Theorem 6.32.14, part 4, $d(\zeta_i) - d(\zeta_j) \notin \Gamma$ for $i \ne j$, so the last condition holds. Theorem 6.22.11, part 2, gives $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$.

(3) The hypotheses of Remark 6.22.12, part 2, are the conditions of Lemma 6.22.10 and the assumption of Theorem 6.22.11, which we checked in parts 1 and 2. So $\zeta$ is a distance basis. Its classes are the sets of the indices with the same distance, and these sets have one element each by Theorem 6.32.14, part 4. By Theorem 6.32.15, part 4, each $h \in \mathbb{F} \setminus \mathbb{F}^p$ has the direction of the member $\zeta_i$, where $i$ is its type. Assume $h \parallel \zeta_j$, so $d(h - c^p\zeta_j) > d(h)$ for some $c \in \mathbb{F}^\times$. Then $c^p\zeta_j = h - (h - c^p\zeta_j)$, and Lemma 6.16.17, part 1, gives $d(c^p\zeta_j) = d(h)$. So $d(h) = p\nu(c) + d(\zeta_j) \in d(\zeta_j) + \Gamma$. Since also $d(h) \in d(\zeta_i) + \Gamma$, and the cosets are pairwise different, $j = i$. $\square$

Part 1 answers, for these fields, the question whether the system has orthogonal differentials. Part 1 also follows from Remark 6.22.12, part 1, which uses only the pairwise different cosets and Lemma 6.19.4. The proof above uses the bounds of the derivations instead.

**Remark 6.32.17 (the relation to Section 6.31).**

1. For $m = 2$ the data of the cyclic design (C$_2$) are data of Section 6.31, and by Lemma 6.32.2 they satisfy (AB1), (AB2) and (AB3). So $\mathbb{F}_2$ is a field of Theorem 6.31.10, with the system $(t, x_1, x_2)$. The derivations of Proposition 6.31.5 are the derivations $\bar D_t, \bar D_1, \bar D_2$ of Proposition 6.32.7, by the same construction.
2. For $\mathbb{F}_2$, Theorem 6.32.13 gives $d(x_1) = p(p + w_2)/(p^2 - 1)$ and $d(x_2) = p(1 + pw_2)/(p^2 - 1)$, and both lie in $\Gamma \otimes \mathbb{Q}$. Problem 6.31.15 asks this for the dyadic data. The dyadic data are not cyclic, since $z_0 = z_1 = x_1$. So Problem 6.31.15 stays open.
3. Problem 6.31.16 asks three questions for a field of Theorem 6.31.10. For $\mathbb{F}_2$ the answer to each of them is yes: the distance formula holds (Theorem 6.32.15, part 3), the differentials of $t, x_1, x_2$ are orthogonal (Remark 6.32.16, part 1), and $\mathbb{F}_2$ has (DIR) (Theorem 6.32.15, part 4).
4. The first question of Problem 6.31.17 asks for (UP) without (U2). For $\mathbb{F}_2$ the answer is yes (Theorem 6.32.15, part 5). The other questions of Problem 6.31.17 are treated in Example 6.32.23, part 4, and in Remark 6.32.24.
5. By Theorem 6.32.15 each $\mathbb{F}_m$ with $m \ge 2$ is a field with the hypotheses of Theorem 6.21.13. Before this section the text gave no such field with $m \ge 2$ (Remark 6.21.14, part 2).

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.2, Proposition 6.32.7, Theorems 6.32.13 and 6.32.15, Remark 6.32.16, and the text of Section 6.31 and of Remark 6.21.14, with their status.

This statement is not in Lean.

For the dyadic data all three questions of Problem 6.31.16 and the questions of Problem 6.31.17 stay open. We do not claim more than parts 1 to 4 say.

### The ties over a base with distances in different cosets

In this subsection we use the setting of Sections 6.16 and 6.29. So $\mathbb{F}_0$ is a rational complete field of rational rank $m_0 \ge 1$ of the analytic regime, with the value group $\Gamma_0$ and the distance $d_0 = d_{\mathbb{F}_0}$. The set $J$ is finite and not empty, the weights $w = (w_j)_{j \in J}$ are independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ (Definition 6.16.2), with $d = d_{\mathbb{F}}$. For $s \in \mathbb{F}$ we use the coefficients $g_a = c_a(s)$, the numbers $e_a(s)$, which are $d_0(g_a) + a \cdot w$ for $a \in p\mathbb{Z}^J$ and $\nu(g_a) + a \cdot w$ for $a \notin p\mathbb{Z}^J$, the set $A(s)$ of the indices $a$ with $e_a(s) = d(s)$, the set $A_p = A(s) \cap p\mathbb{Z}^J$, and the ties of Definition 6.16.9. A tie is pure if $A(s) \subseteq p\mathbb{Z}^J$, and mixed otherwise. By Lemma 6.16.7, part 3, $d(s) = \min_ae_a(s)$. Here $\mathbb{F}$ is not the field of the data of the first part, and $w$ is not the family of weights of the first part. We name four conditions on $\mathbb{F}_0$.

- (B1) $\Gamma_0 = p\Gamma_0$. This is (B1) of Section 6.21.
- (C) $\mathbb{F}_0$ has a system $\zeta = (\zeta_0, \dots, \zeta_{m_0})$, with $\zeta_0 = T$, whose distances $\delta_l = d_0(\zeta_l)$ lie in pairwise different cosets of $\Gamma_0$ in $\mathbb{R}$.

Under (C) let $\mathcal{C}$ be the set of the classes of $\delta_0, \dots, \delta_{m_0}$ in $\mathbb{R}/(\Gamma_0 \otimes \mathbb{Q})$, and let $[0]$ be the class of $0$.

- (Q2) $|\mathcal{C}| \le 2$ and $[0] \in \mathcal{C}$. So at least one $\delta_l$ lies in $\Gamma_0 \otimes \mathbb{Q}$, and all $\delta_l$ outside $\Gamma_0 \otimes \mathbb{Q}$ lie in one class modulo $\Gamma_0 \otimes \mathbb{Q}$.
- (Q2') $|\mathcal{C} \setminus \{[0]\}| \le 1$. So all $\delta_l$ outside $\Gamma_0 \otimes \mathbb{Q}$ lie in one class. This condition also allows that no $\delta_l$ lies in $\Gamma_0 \otimes \mathbb{Q}$.

The condition (Q2) implies (Q2'). If (Q2') holds and (Q2) does not, then $[0] \notin \mathcal{C}$. For $m_0 = 1$, (C) is (B2) of Section 6.21, $\delta_0 - \delta_1 \notin \Gamma_0$, and (Q2) is (N1) of Corollary 6.21.17, $\delta_0 \in \Gamma_0 \otimes \mathbb{Q}$ or $\delta_1 \in \Gamma_0 \otimes \mathbb{Q}$. In this subsection $\delta_l$ always means $d_0(\zeta_l)$.

**Lemma 6.32.18 (the types in the base).** Assume (C).

1. Each $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has a type $\tau(h) \in \{0, \dots, m_0\}$ in the sense of Lemma 6.21.12, and $d_0(h) \in \delta_{\tau(h)} + \Gamma_0$. So the set of the classes modulo $\Gamma_0 \otimes \mathbb{Q}$ of the distances $d_0(h)$, $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$, is exactly $\mathcal{C}$.
2. Assume also (B1). Then each $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ is $h = c^p\zeta_{\tau(h)} + h'$ with $c \in \mathbb{F}_0^\times$, $d_0(h) = p\nu(c) + \delta_{\tau(h)}$ and $d_0(h') > d_0(h)$. So $h \parallel \zeta_{\tau(h)}$, $\mathbb{F}_0$ has (DIR) and satisfies (NF), and $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.11.9, part 1, (K1) of Section 6.19, Lemma 6.21.12, Theorem 6.21.13, Definitions 6.22.1 and 6.26.22, and Corollary 6.27.2, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.11.9, part 1, $\zeta$ is a $p$-basis, and (K1) gives the derivations $\partial_0, \dots, \partial_{m_0}$. So (C) gives the hypotheses of Lemma 6.21.12 for $\mathbb{F}_0$ and $\zeta$. Let $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$. By Lemma 6.21.12, part 1, $d_0(h) = \nu(\partial_ih) + \delta_i$ for exactly one minimizing index $i = \tau(h)$. Since $d_0(h)$ is finite, $\partial_ih \ne 0$ and $\nu(\partial_ih) \in \Gamma_0$. So $d_0(h) \in \delta_i + \Gamma_0$, and its class modulo $\Gamma_0 \otimes \mathbb{Q}$ lies in $\mathcal{C}$. Each $\delta_l$ is itself the distance of $\zeta_l \notin \mathbb{F}_0^p$, so each class of $\mathcal{C}$ occurs.

(2) Lemma 6.21.12, part 2, with $\Gamma_0 = p\Gamma_0$ gives $c$ and $h'$. Then $d_0(h - c^p\zeta_{\tau(h)}) > d_0(h)$, so $h \parallel \zeta_{\tau(h)}$ (Definition 6.22.1), and $\zeta_{\tau(h)}$ is a member of a system. So $\mathbb{F}_0$ has (DIR) (Definition 6.26.22), Corollary 6.27.2, part 1, gives (NF), and Theorem 6.21.13 gives $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$. $\square$

**Proposition 6.32.19 (each tie has exactly two terms).** Assume (C) and (Q2'). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie.

1. If the tie is pure, then $A(s) = \{pb_0, pb_1\}$ with $d_0(g_{pb_0}) \notin \Gamma_0 \otimes \mathbb{Q}$ and $d_0(g_{pb_1}) \in \Gamma_0 \otimes \mathbb{Q}$, after a change of the labels. In particular $\tau(g_{pb_0}) \ne \tau(g_{pb_1})$. If (Q2) does not hold, then no element of $\mathbb{F}$ has a pure tie.
2. If the tie is mixed, then $A(s) = \{pb, a_1\}$ with $a_1 \notin p\mathbb{Z}^J$ and $d_0(g_{pb}) \notin \Gamma_0 \otimes \mathbb{Q}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.18, part 1, Proposition 6.19.14, part 1, and Proposition 6.16.18, part 1, with their status. The count is not new: it also follows from Proposition 6.30.25 and Lemma 6.32.18, part 1.

This statement is not in Lean.

*Proof.* By Proposition 6.19.14, part 1, the numbers $d_0(g_a)$ with $a \in A_p$ are real, and they lie in pairwise different cosets of $\Gamma_0 \otimes \mathbb{Q}$. By Lemma 6.32.18, part 1, their classes lie in $\mathcal{C}$. By (Q2'), $\mathcal{C}$ has at most one class different from $[0]$. So $|A_p| \le 2$, and if $|A_p| = 2$, then one of the two distances lies in $[0]$ and the other in the class different from $[0]$. By Proposition 6.16.18, part 1, at most one index of $A(s)$ lies outside $p\mathbb{Z}^J$, and at least one lies in $p\mathbb{Z}^J$.

(1) For a pure tie, $A(s) = A_p$ has at least two elements, so exactly two, and their distances lie in two different classes, one of them $[0]$. Since $d_0(h) \in \delta_{\tau(h)} + \Gamma_0$, different classes give different types. If (Q2) does not hold, then $[0] \notin \mathcal{C}$, so $\mathcal{C}$ has at most one class, and two different classes are not available. So there is no pure tie.

(2) For a mixed tie, let $a_1 \in A(s) \setminus p\mathbb{Z}^J$, and let $pb \in A_p$. Then $g_{a_1} \ne 0$, and $e_{pb}(s) = e_{a_1}(s)$ gives $d_0(g_{pb}) - \nu(g_{a_1}) = (a_1 - pb) \cdot w$, with $\nu(g_{a_1}) \in \Gamma_0$. Since $a_1 - pb \ne 0$ and $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, the right side is not in $\Gamma_0 \otimes \mathbb{Q}$. So $d_0(g_{pb}) \notin \Gamma_0 \otimes \mathbb{Q}$, for each $pb \in A_p$. These distances lie in pairwise different classes different from $[0]$, and by (Q2') there is at most one such class. So $A_p = \{pb\}$ and $A(s) = \{pb, a_1\}$. $\square$

**Theorem 6.32.20 (the pure ties with two terms, for any vector).** Assume (B1) and (C). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a pure tie with two terms, $A(s) = \{pb_0, pb_1\}$ with $b_0 \ne b_1$ in $\mathbb{Z}^J$. Then (NF) holds for $s$, and $s \in \mathcal{S}(\mathbb{F})$. There is no condition on the vector $u = b_1 - b_0$.

Status: it is new in this text for $m_0 \ge 2$. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. For $m_0 = 1$ it is not new: Theorem 6.25.9, part 2, with Proposition 6.29.16, item 9, gives (NF) at each tie with two terms for each vector, as the text after Theorem 6.30.13 explains. For a vector $u$ that is part of a basis of $\mathbb{Z}^J$ it is Theorem 6.30.13, part 2. It depends on Lemma 6.32.18, Proposition 6.19.14, part 1, Lemma 6.26.4, Proposition 6.16.18, part 2, Proposition 6.27.1, parts 1 and 2, Lemma 6.16.7, parts 3 and 4, Lemma 6.16.17, parts 1 and 2, Lemmas 6.29.2 and 6.29.3, Proposition 6.16.19, part 3, Proposition 6.16.4, part 1, Remark 6.12.5, part 2, Definitions 6.11.7 and 6.26.15, and Proposition 6.26.17, with their status.

This statement is not in Lean.

*Proof.* Put $g_i = g_{pb_i}$ and $D_i = d_0(g_i)$ for $i = 0, 1$. Since $s \notin \mathbb{F}^p$ and $e_{pb_i}(s) = d(s)$ is finite, $g_i \notin \mathbb{F}_0^p$. By Proposition 6.19.14, part 1, $D_0$ and $D_1$ lie in different cosets of $\Gamma_0 \otimes \mathbb{Q}$. By Lemma 6.32.18, part 1, $D_i \in \delta_{\tau(g_i)} + \Gamma_0$. So $\tau(g_0) \ne \tau(g_1)$. Put $\xi_i = \zeta_{\tau(g_i)}$. Then $\xi_0 \ne \xi_1$. By Lemma 6.32.18, part 2, $g_i = c_i^p\xi_i + h_i$ with $c_i \in \mathbb{F}_0^\times$, $D_i = p\nu(c_i) + d_0(\xi_i)$ and $d_0(h_i) > D_i$.

Step 0 (the first member). We find a system $(T^*, X^*)$ of $\mathbb{F}_0$ with $T^* = \xi_0$ and $\xi_1 = X^*_l$ for some index $l$. If $\xi_0 = T$, we take $\zeta$. If $\xi_1 = T$, we exchange the labels $0$ and $1$. This changes $u$ into $-u$, and nothing below depends on the sign of $u$. If neither $\xi_0$ nor $\xi_1$ is $T$, then $\xi_0 = \zeta_\alpha$ and $\xi_1 = \zeta_l$ with $\alpha, l \ge 1$ and $l \ne \alpha$. Lemma 6.26.4 gives an integer $N_0$ such that $(\zeta_\alpha, X')$, with $X'_\alpha = T\zeta_\alpha^{N_0}$ and $X'_j = \zeta_j$ for $j \ne \alpha$, is a system of $\mathbb{F}_0$. Then $\xi_1 = X'_l$. The relations $g_i = c_i^p\xi_i + h_i$ do not depend on the system, and the field $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ and the numbers $e_a$ do not depend on it either. From now on we write $(T, X)$ for this new system. So $g_0 = c_0^pT + h_0$ and $g_1 = c_1^pX_l + h_1$. Put $\Lambda_X = \Lambda(T, X) = \bigoplus_j\mathbb{Z}\nu(X_j)$.

Step 1 (the reduction to two terms). Put $\delta^* = d(s)$. By Proposition 6.16.18, part 2, there is $b \in \mathbb{F}$ with $s - b^p = s_A + r'$, where $s_A = g_0y^{pb_0} + g_1y^{pb_1}$, $s_A \notin \mathbb{F}^p$, $d(s_A) = \delta^*$ and $\nu(r') > \delta^*$. Since $\operatorname{dist}(r', \mathbb{F}^p) \ge \nu(r') > d(s_A)$, Proposition 6.27.1, parts 1 and 2, show that (NF) holds for $s$ if and only if it holds for $s_A$. Put $s_1 = (y^{-b_0})^ps_A = g_0 + g_1y^{pu}$. By Proposition 6.27.1, part 2, $s_1 \notin \mathbb{F}^p$, and (NF) holds for $s_A$ if and only if it holds for $s_1$. The coefficients of $s_1$ are $g_0$ at the index $0$ and $g_1$ at the index $pu$, and all other coefficients are $0$. The equalities $e_{pb_i}(s_A) = \delta^*$ give $e_0(s_1) = D_0 = \delta^* - pb_0 \cdot w$ and $e_{pu}(s_1) = D_1 + pu \cdot w = \delta^* - pb_0 \cdot w$. Put $\Delta = \delta^* - pb_0 \cdot w$. By Lemma 6.16.7, part 3, $d(s_1) = \Delta$.

Step 2 (the directions). Put $\Delta' = \Delta - p\nu(c_0)$, $s' = c_0^{-p}s_1$, $M_1 = T + (c_1/c_0)^pX_ly^{pu}$ and $r_0 = c_0^{-p}(h_0 + h_1y^{pu})$. Then $s' = M_1 + r_0$. By Lemma 6.16.17, part 2, $d(s') = \Delta'$. The element $r_0$ has at most two coefficients that are not $0$, at the indices $0$ and $pu$. If $h_0 \ne 0$, then Lemma 6.16.17, part 2, gives $e_0(r_0) = d_0(h_0) - p\nu(c_0) > D_0 - p\nu(c_0) = \Delta'$. If $h_1 \ne 0$, it gives $e_{pu}(r_0) = d_0(h_1) - p\nu(c_0) + pu \cdot w > D_1 - p\nu(c_0) + pu \cdot w = \Delta'$. A zero coefficient gives $e = \infty$. By Lemma 6.16.7, parts 3 and 4, $\operatorname{dist}(r_0, \mathbb{F}^p) > \Delta'$, also if $r_0 \in \mathbb{F}^p$. By Proposition 6.27.1, parts 1 and 2, $M_1 = s' - r_0 \notin \mathbb{F}^p$, and (NF) holds for $s_1$ if and only if it holds for $s'$, if and only if it holds for $M_1$. By Lemma 6.16.17, part 1, $d(M_1) = \Delta'$.

Step 3 (a root in the value group). Put $\gamma = \nu(c_1/c_0) \in \Gamma_0$. Write $u = nv$ with an integer $n \ge 1$ and a primitive vector $v \in \mathbb{Z}^J$, and write $n = p^qn'$ with $q \ge 0$ and $p \nmid n'$. Lemma 6.29.3, for $L = \mathbb{F}_0$, the system $(T, X)$ and the integer $n'$, gives $\beta', \alpha \in \Gamma_0$ and an integer $N \ge 1$ with $p \nmid N$, such that $\gamma = n'\beta' + \alpha$ and $N\alpha \in \Lambda_X$. The group $\Lambda_1 = \Lambda_X + \mathbb{Z}\alpha$ satisfies the hypothesis of Lemma 6.29.2. By (B1), applied $q$ times, $\beta' = p^q\beta$ with $\beta \in \Gamma_0$. So $\gamma = n\beta + \alpha$. If $q = 0$, (B1) is not used here. Lemma 6.29.2 gives $\eta_1, \dots, \eta_{m_0} \in \mathbb{F}_0$ such that $(T, \eta)$ is a system of $\mathbb{F}_0$, $\Lambda(T, \eta) = \Lambda_1$, and $X_j \in k(\eta)$ for each $j$. Since $\alpha \in \Lambda_1 = \bigoplus_i\mathbb{Z}\nu(\eta_i)$, there is a Laurent monomial $\theta$ in $\eta$ with $\nu(\theta) = \alpha$.

Step 4 (new spectator coordinates). Since $v$ is primitive, there is $f \in \mathbb{Z}^J$ with $v \cdot f = 1$. Put $\chi = \beta f \in \Gamma_0^J$. Then $u \cdot \chi = n\beta(v \cdot f) = n\beta$. For each $j \in J$ choose $\psi_j \in \mathbb{F}_0^\times$ with $\nu(\psi_j) = \chi_j$, and put $Z_j = \psi_jy_j$. By Proposition 6.16.19, part 3, $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$ with the weights $w + \chi$, these weights are independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and the numbers $e_a$ in the coordinates $Z$ are the numbers $e_a$ in the coordinates $y$. Now $y^{pu} = \psi^{-pu}Z^{pu}$, with $\psi^{-pu} = \prod_j\psi_j^{-pu_j}$. Put $\kappa = (c_1/c_0)\psi^{-u}$. Then $\nu(\kappa) = \gamma - u \cdot \chi = \gamma - n\beta = \alpha$, and $(c_1/c_0)^py^{pu} = \kappa^pZ^{pu}$. The element $\kappa/\theta$ has the value $0$. The residue field is $k$, and $k \subseteq \mathbb{F}_0$. So $\kappa/\theta = \rho(1 + \omega)$ with $\rho \in k^\times$ and either $\omega = 0$ or $\nu(\omega) > 0$. Since $(1 + \omega)^p = 1 + \omega^p$, we get $M_1 = \mu + r_1$ with
$$\mu = T + \rho^p\theta^pX_lZ^{pu}, \qquad r_1 = (\rho\theta\omega)^pX_lZ^{pu}.$$

Step 5 (the error). If $\omega = 0$, then $r_1 = 0$. Let $\omega \ne 0$. In the coordinates $Z$, $r_1$ has one coefficient that is not $0$, the coefficient $(\rho\theta\omega)^pX_l$ at the index $pu \in p\mathbb{Z}^J$. By Lemma 6.16.17, part 2, its distance is $p\alpha + p\nu(\omega) + d_0(X_l)$. So
$$e_{pu}(r_1) = p\alpha + p\nu(\omega) + d_0(X_l) + pu \cdot (w + \chi) = p\gamma + d_0(X_l) + pu \cdot w + p\nu(\omega).$$
Since $D_1 = p\nu(c_1) + d_0(X_l)$, we have $p\gamma + d_0(X_l) = D_1 - p\nu(c_0)$. So $e_{pu}(r_1) = \Delta' + p\nu(\omega) > \Delta'$. In both cases Lemma 6.16.7, parts 3 and 4, give $\operatorname{dist}(r_1, \mathbb{F}^p) > \Delta' = d(M_1)$. By Proposition 6.27.1, part 1, $\mu = M_1 - r_1 \notin \mathbb{F}^p$, and (NF) holds for $M_1$ if and only if it holds for $\mu$.

Step 6 ($\mu$ is a first member). The field $k(T, \eta)$ is dense in $\mathbb{F}_0$, since $(T, \eta)$ is a system. By Proposition 6.16.4, part 1, with the dense subfield $E = k(T, \eta)$, applied with the system $(T, \eta)$ of $\mathbb{F}_0$ and the coordinates $Z$, the family $(T, \eta, Z)$ is a rational coordinate system of $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$. The element $\mu - T = \rho^p\theta^pX_lZ^{pu}$ lies in $k(\eta, Z)$, because $\rho \in k$, $\theta$ is a Laurent monomial in $\eta$, $X_l \in k(\eta)$ by Step 3, and $Z^{pu}$ is a Laurent monomial in $Z$. So $k(\mu, \eta, Z) = k(T, \eta, Z)$. The values of $\eta$ and $Z$ are linearly independent over $\mathbb{Q}$, since they are the values of the last members of the system $(T, \eta, Z)$ (Definition 6.11.7). By Remark 6.12.5, part 2, $(\mu, \eta, Z)$ is a rational coordinate system of $\mathbb{F}$. So $\mathbb{F}^p(\mu)$ contains the member $\mu$, and (NF) holds for $\mu$ (Definition 6.26.15). By Steps 5, 2 and 1, (NF) holds for $M_1$, for $s_1$, for $s_A$ and for $s$. Proposition 6.26.17 gives $s \in \mathcal{S}(\mathbb{F})$. $\square$

In Step 3 the statement of Lemma 6.29.2 gives $X_j \in k(\eta)$, and Step 6 needs exactly this. The inclusion $k(T, X) \subseteq k(T, \eta)$ alone is not enough, since $T$ is replaced by $\mu$.

**Theorem 6.32.21 (the ties over a base with (B1), (C) and (Q2')).** Let $\mathbb{F}_0$ be a rational complete field of rational rank $m_0 \ge 1$ of the analytic regime that satisfies (B1), (C) and (Q2'). Let $J$ be finite and not empty, let the weights $w$ be independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and put $\mathbb{F} = \mathbb{F}_0\langle y\rangle$. Then:

1. each tie in $\mathbb{F}$ has exactly two terms, and if (Q2) does not hold, then no element of $\mathbb{F}$ has a pure tie;
2. (NF) holds for each $s \in \mathbb{F} \setminus \mathbb{F}^p$;
3. $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$, that is, (UP) holds for $\mathbb{F}$.

There is no hypothesis of the kind (G) or (U2) on $\mathbb{F}_0$, and no analog of (B3).

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.18, Proposition 6.32.19, Theorem 6.32.20, Corollary 6.29.6, Theorem 6.29.7, Definition 6.26.15 and Proposition 6.26.17, with their status.

This statement is not in Lean.

*Proof.* (1) is Proposition 6.32.19. By Lemma 6.32.18, part 2, $\mathbb{F}_0$ satisfies (NF). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$. If $s$ has no tie, then Corollary 6.29.6 gives (NF) for $s$. If $s$ has a mixed tie, then by Proposition 6.32.19, part 2, $A(s) = \{pb, a_1\}$ with $a_1 \notin p\mathbb{Z}^J$. Put $g = g_{pb}$. Since $e_{pb}(s) = d(s)$ is finite, $d_0(g)$ is finite, so $g \notin \mathbb{F}_0^p$. Then $\mathbb{F}_0^p(g)$ has degree $p$ over $\mathbb{F}_0^p$, so it contains a member of a system of $\mathbb{F}_0$, because $\mathbb{F}_0$ satisfies (NF). So (NF) holds for $g$ in $\mathbb{F}_0$ (Definition 6.26.15). Theorem 6.29.7, which has no condition on the vector, gives (NF) for $s$. If $s$ has a pure tie, then by Proposition 6.32.19, part 1, it has two terms, and Theorem 6.32.20 gives (NF) for $s$. This proves (2), and Proposition 6.26.17 gives (3). $\square$

For $m_0 = 1$ and under (Q2), which is then (N1), the conclusion (3) is the conclusion of Corollary 6.25.12, with (B3$^\circ$) arranged as in the text after Theorem 6.30.13, and of Corollary 6.21.17 under (B3). We make no claim of novelty for $m_0 = 1$. For $m_0 \ge 2$ the statement is new, and the fields $\mathbb{F}_m$ of the first part of this section are bases for it.

**Corollary 6.32.22 (the fields $\mathbb{F}_m$ as bases).** Let $m \ge 2$, and let $\mathbb{F}_m$ be the field of the cyclic design (C$_m$), with $\Gamma = \Gamma_{\mathbb{F}_m}$, $\delta = d(t)$ and the system $\zeta = (t, x_1, \dots, x_m)$.

1. $\mathbb{F}_m$ satisfies (B1), (C) and (Q2), with $m_0 = m$, and $\mathcal{C} = \{[0], [\delta]\}$.
2. Let $J$ be finite with $|J| = j \ge 1$, let $w$ be independent modulo $\Gamma \otimes \mathbb{Q}$, and put $\mathbb{E} = \mathbb{F}_m\langle y\rangle$. Then $\mathbb{E}$ is a rational complete field of rational rank $m + j$ of the analytic regime, $s_{\mathbb{E}} = j < m + j$, so $\mathbb{E}$ is in the open class, $\operatorname{er}(\mathbb{E}) = m$, and (UP) holds for $\mathbb{E}$. Each tie in $\mathbb{E}$ has exactly two terms. Such weights exist, since $\Gamma \otimes \mathbb{Q}$ is countable.
3. So the fields $\mathbb{F}_m$ and $\mathbb{F}_m\langle y\rangle$ give (UP) in each pair $(m', e)$ of rational rank $m'$ and essential rank $e$ with $2 \le e \le m'$: take $m = e$ and $j = m' - e$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.32.5, Proposition 6.32.7, Theorem 6.32.14, Theorem 6.32.15, Theorem 6.32.21, Proposition 6.16.4, parts 1, 3 and 5, Proposition 6.26.7, part 6, and Proposition 6.26.8, part 1, with their status. The list of pairs in part 3 is not new: Example 6.26.10, parts 2 and 3, with Proposition 6.26.9, already gives each pair $(m', e)$ with $2 \le e \le m'$ with (UP), by the fields of Theorem 6.22.18 under the condition (G$_T$) on the data and their fields with spectator coordinates. What is new in part 3 is that the fields need no condition of the type (G), (G$_T$) or (U2) on the data, only (H3$_m$) on the weights, that their coordinate distances lie in pairwise different cosets, and that they have ties.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.32.7, parts 1 and 3, $\mathbb{F}_m$ is a rational complete field of rational rank $m$ of the analytic regime, and $\zeta$ is a system with $\zeta_0 = t$. By Proposition 6.32.5, $\Gamma = p\Gamma$, which is (B1). By Theorem 6.32.14, part 4, the distances $d(t), d(x_1), \dots, d(x_m)$ lie in pairwise different cosets of $\Gamma$, which is (C), and modulo $\Gamma \otimes \mathbb{Q}$ they lie in exactly two classes, $[0]$ and $[\delta]$. So $\mathcal{C} = \{[0], [\delta]\}$, and (Q2) holds.

(2) By Proposition 6.16.4, parts 1 and 3, $\mathbb{E}$ is a rational complete field of rational rank $m + j$ of the analytic regime. By Proposition 6.16.4, part 5, and $s_{\mathbb{F}_m} = 0$ (Proposition 6.32.5), $s_{\mathbb{E}} = 0 + j = j < m + j$. By Proposition 6.26.7, part 6, $\operatorname{er}(\mathbb{E}) \le \operatorname{er}(\mathbb{F}_m) = m$ (Theorem 6.32.15, part 1). By Proposition 6.26.8, part 1, $\operatorname{er}(\mathbb{E}) \ge (m + j) - s_{\mathbb{E}} = m$. So $\operatorname{er}(\mathbb{E}) = m$. By part 1, Theorem 6.32.21 applies to $\mathbb{F}_0 = \mathbb{F}_m$. It gives (UP) for $\mathbb{E}$ and the count of the terms. The set $\Gamma \otimes \mathbb{Q}$ is countable and $\mathbb{R}$ is not, so we can choose $w_1, \dots, w_j$ one after the other, each outside the countable $\mathbb{Q}$-span of $\Gamma$ and of the weights chosen before.

(3) For $e = m'$ take $\mathbb{F}_{m'}$: by Theorem 6.32.15, part 1, it has the rational rank $m'$, the essential rank $m'$ and (UP). For $2 \le e < m'$ take $\mathbb{F}_e\langle y\rangle$ with $|J| = m' - e$, and use part 2. $\square$

**Example 6.32.23 (pure and mixed ties over $\mathbb{F}_m$).** Let $m \ge 2$, $\mathbb{F}_0 = \mathbb{F}_m$, $J = \{1\}$, and $\delta = d(t)$.

1. Let $n \ge 1$ be an integer, put $w = (d(x_1) - \delta)/(pn)$, and let $s = x_1 + ty^{pn} \in \mathbb{F}_m\langle y\rangle$. Then $w \notin \Gamma \otimes \mathbb{Q}$, so $w$ is independent modulo $\Gamma \otimes \mathbb{Q}$. The element $s$ has the pure tie $A(s) = \{0, pn\}$, with $d(s) = d(x_1)$, and (NF) holds for $s$.
2. For $n \ge 2$ the tie of part 1 satisfies condition (b) of Theorem 6.29.13, with the members $x_1$ and $t$ of $\zeta$ and $c_0 = c_1 = 1$, and it does not satisfy condition (a), since $n$ is not part of a basis of $\mathbb{Z}$. So it is a tie of the kind of Problem 6.29.24, and Theorem 6.32.20 decides it: (NF) holds.
3. For each pure tie $s = g + g'y^p$ in $\mathbb{F}_m\langle y\rangle$, with $A(s) = \{0, p\}$, exactly one of $d_0(g)$ and $d_0(g')$ lies outside $\Gamma \otimes \mathbb{Q}$. So over the bases $\mathbb{F}_m$, which satisfy $\Gamma = p\Gamma$, the answer to the question of Problem 6.29.22 is: not both. Part 1 with $n = 1$ shows that such ties exist.
4. Let $w = \delta$. Then $w \notin \Gamma \otimes \mathbb{Q}$, and $t + y$ has the mixed tie $A(t + y) = \{0, 1\}$. For $m = 2$, $\mathbb{F}_2\langle y\rangle$ with this weight is the field $\mathbb{F}\langle Y\rangle$ of Corollary 6.31.13 for the field $\mathbb{F} = \mathbb{F}_2$ of Theorem 6.31.10 (Remark 6.32.17, part 1). By Corollary 6.32.22, part 2, (UP) holds for it.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.32.14, Proposition 6.32.19, Theorem 6.32.20, Corollary 6.32.22, Lemma 6.16.7, part 3, Proposition 6.16.19, part 2, Theorem 6.29.13 and Remark 6.32.17, with their status.

This statement is not in Lean.

*Proof.* (1) By Theorem 6.32.14, part 4, $d(x_1) \in \Gamma \otimes \mathbb{Q}$ and $\delta \notin \Gamma \otimes \mathbb{Q}$. So $d(x_1) - \delta \notin \Gamma \otimes \mathbb{Q}$, and $w \notin \Gamma \otimes \mathbb{Q}$. For $J = \{1\}$ this is the independence of $w$ modulo $\Gamma \otimes \mathbb{Q}$. The element $s$ has two coefficients that are not $0$: $x_1$ at the index $0$ and $t$ at the index $pn$, both in $p\mathbb{Z}$. So $e_0(s) = d(x_1)$, $e_{pn}(s) = \delta + pnw = d(x_1)$, and $e_a(s) = \infty$ for all other $a$. By Lemma 6.16.7, part 3, $d(s) = d(x_1)$ and $A(s) = \{0, pn\}$. This is a pure tie with two terms, and $s \notin \mathbb{F}^p$ since $d(s)$ is finite. By Corollary 6.32.22, part 1, Theorem 6.32.20 applies, and (NF) holds for $s$.

(2) Here $g_0 = x_1$ and $g_{pn} = t$, so $d_0(g_i - c_i^p\xi_i) = d_0(0) = \infty > d_0(g_i)$ with $\xi_0 = x_1$, $\xi_1 = t$ and $c_0 = c_1 = 1$. This is condition (b). Condition (a) asks that $b_1 - b_0 = n$ is part of a basis of $\mathbb{Z}$, that is, $n = \pm 1$. For $n \ge 2$ it fails.

(3) By Corollary 6.32.22, part 1, $\mathbb{F}_m$ satisfies (C) and (Q2). Proposition 6.32.19, part 1, gives exactly one coefficient distance outside $\Gamma \otimes \mathbb{Q}$.

(4) $w = \delta \notin \Gamma \otimes \mathbb{Q}$ by Theorem 6.32.14, part 4. The coefficients of $t + y$ are $t$ at $0$ and $1$ at $1$, so $e_0 = \delta$ and $e_1 = \nu(1) + w = \delta$. By Lemma 6.16.7, part 3, $A(t + y) = \{0, 1\}$, and $1 \notin p\mathbb{Z}$, so the tie is mixed, as in Proposition 6.16.19, part 2. The rest is Remark 6.32.17, part 1, Corollary 6.31.13 and Corollary 6.32.22, part 2. $\square$

**Remark 6.32.24 (what is old and what is new in the ties).**

1. The count of Proposition 6.32.19 is not new: it is Proposition 6.30.25 together with Lemma 6.32.18, part 1. Corollary 6.29.6 decides the elements with no tie, and Theorem 6.29.7 decides the mixed ties with two terms, both over any base with (NF). For a vector that is part of a basis of $\mathbb{Z}^J$, Theorem 6.30.13, part 2, decides the pure ties under (B1) and (C). The first member step of Theorem 6.32.20 uses Lemma 6.26.4, and its Step 6 uses $X_j \in k(\eta)$ from Lemma 6.29.2.
2. New are Theorem 6.32.20 for any vector when $m_0 \ge 2$ (for $m_0 = 1$ it follows from Theorem 6.25.9, part 2, and Proposition 6.29.16, item 9; see the text after Theorem 6.30.13), with the case $p \mid n$ done by Lemma 6.29.3 and (B1), and Theorem 6.32.21 as one statement for each $m_0$ with the extra hypothesis (Q2'). The condition (Q2') is weaker than (Q2). For $m_0 = 1$, (Q2') also allows $\delta_0 \notin \Gamma_0 \otimes \mathbb{Q}$, $\delta_1 \notin \Gamma_0 \otimes \mathbb{Q}$ and $\delta_0 - \delta_1 \in \Gamma_0 \otimes \mathbb{Q}$; this is neither (N1) nor (N2) of Corollary 6.21.17. We make no claim for $m_0 = 1$ beyond this remark. For $m_0 \ge 2$ the statement needs bases, and the fields $\mathbb{F}_m$ of Corollary 6.32.22 are such bases.
3. For the field $\mathbb{F}_2$ of the cyclic design, which is a field of Theorem 6.31.10 (Remark 6.32.17, part 1), Theorem 6.32.21 and Corollary 6.32.22 answer the second and third questions of Problem 6.31.17: (UP) holds for $\mathbb{F}_2\langle Y\rangle$ of Corollary 6.31.13 (Example 6.32.23, part 4), and each pure tie over $\mathbb{F}_2$ has two terms and satisfies (NF). The last question of Problem 6.31.17, a variant with $s = 1$, is not answered. For the dyadic data none of these questions is answered.
4. Without (Q2'), but with (B1) and (C), the proof of Proposition 6.32.19 still shows that the coefficient distances at the indices of $A_p$ lie in pairwise different classes of $\mathcal{C}$. Theorem 6.32.20 decides the pure ties with two terms, and Theorem 6.29.7 with Lemma 6.32.18, part 2, decides the mixed ties with two terms. The ties with three or more terms are not decided in this section. By Proposition 6.30.25 they need two classes of $\mathcal{C}$ different from $[0]$, and whether such ties exist over some base is Problem 6.30.30.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.32.18, Proposition 6.32.19, Theorems 6.32.20 and 6.32.21, Corollary 6.32.22, Example 6.32.23, Remark 6.32.17, Corollary 6.21.17, Lemma 6.26.4, Corollary 6.29.6, Lemmas 6.29.2 and 6.29.3, Theorem 6.29.7, Theorem 6.30.13, part 2, and Proposition 6.30.25, with their status.

This statement is not in Lean.

### Problems

**Problem 6.32.25 (other designs and the dyadic data).** Compute the distances $d(x_a)$ for data that do not follow the cyclic design (C$_m$) but satisfy (H1$_m$), (H2$_m$) and (H3$_m$), for example the dyadic data of Section 6.31 with $m = 2$. Decide in which cosets of $\Gamma$ they lie, and decide whether the hypotheses of Theorem 6.21.13 hold. For the dyadic data this is Problem 6.31.15.

Status: open.

This statement is not in Lean.

**Problem 6.32.26 (two distances in one coset).** Find data of the kind of this section for which $d(x_a) - d(x_b) \in \Gamma \setminus \{0\}$ for some $a \ne b$, and decide (UP) for the field. This is an instance of Problem 6.22.24.

Status: open for the first part, the search for such data. The second part has the answer yes for each such field: Theorem 7.14.1, part 2, proves (UP$_m$) for each rational complete field of rational rank $m$ of the analytic regime, for each $m \ge 1$. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it.

This statement is not in Lean.

**Problem 6.32.27 (a base with two classes outside $[0]$).** Find a variant of the design whose field satisfies (B1) and (C), and whose coordinate distances meet two classes of $\mathbb{R}/(\Gamma \otimes \mathbb{Q})$ different from $[0]$. Decide whether a field $\mathbb{F}_0\langle y\rangle$ over such a base has a tie with three or more terms, and decide (NF) for such ties. This is an instance of Problem 6.30.30.

Status: open.

This statement is not in Lean.

**Problem 6.32.28 (a variant with $s = 1$).** Find a variant of the cyclic design whose value group is not $p$-divisible, for example with $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 1$, and whose coordinate distances lie in pairwise different cosets of $\Gamma$. Decide (UP) for its field. This is the last question of Problem 6.31.17 for this design.

Status: open for the first part, the search for such a variant. The second part has the answer yes for each such field: Theorem 7.14.1, part 2, proves (UP$_m$) for each rational complete field of rational rank $m$ of the analytic regime, for each $m \ge 1$. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it.

This statement is not in Lean.

### What this section does not prove

The fields $\mathbb{F}_m$ and $\mathbb{F}_m\langle y\rangle$ are special fields. This section proves no case of (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. It does not touch orthogonal systems in general (Problem 6.22.23), two coordinate distances in one coset of $\Gamma$ (Problem 6.22.24), or ties with three or more terms (Problem 6.30.30). It does not compute the distances for the dyadic data of Section 6.31, so Problem 6.31.15 stays open, and it answers Problems 6.31.16 and 6.31.17 only for the cyclic data with $m = 2$, not for the dyadic data. It does not answer the last question of Problem 6.31.17. It answers Problems 6.29.22 and 6.29.24 only in part: for Problem 6.29.22 over the bases $\mathbb{F}_m$, and for Problem 6.29.24 over bases with (B1) and (C) and for pure ties with two terms. It does not decide the ties with three or more terms over bases with (B1) and (C) without (Q2'). The list of pairs (rational rank, essential rank) in Corollary 6.32.22 is not new. This section proves no local uniformization and no resolution of singularities. Resolution of singularities in characteristic $p$ in dimension $4$ and higher is not solved.

### Status

Each statement of this section is new in this text, except where its status paragraph says that it is not new. The numbered statements had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. The check made the claim of novelty of Theorem 6.32.20 narrower, it corrected two comparisons with earlier statements, and it added one sentence to Step 6 of the proof of Theorem 6.32.20. No expert outside the project has read the statements, and they are not in a journal. Definition 6.32.1, Lemma 6.32.2, Lemma 6.32.3 and Lemmas 6.32.9 to 6.32.12 use none of (H1$_m$) to (H3$_m$). Proposition 6.32.4 uses only that the $g_i$ are unbounded, a consequence of (H1$_m$). Propositions 6.32.5 to 6.32.7 use (H1$_m$). Proposition 6.32.8 uses (H1$_m$) and (H2$_m$) for $d(t) = \delta$, and (H3$_m$) for $\delta \notin \Gamma \otimes \mathbb{Q}$. Theorems 6.32.13 to 6.32.15, Remark 6.32.16, Corollary 6.32.22 and Example 6.32.23 use the cyclic design (C$_m$), which gives (H1$_m$) to (H3$_m$) by Lemma 6.32.2. Lemma 6.32.18 uses (C), and its part 2 uses (B1). Proposition 6.32.19 uses (C) and (Q2'). Theorem 6.32.20 uses (B1) and (C). Theorem 6.32.21 uses (B1), (C) and (Q2'). No statement of this section uses (U2) or a condition of the kind (G) or (G$_T$).

The proofs take as given the following statements of the handbook, with their status: (F4) and (K1); Lemma 6.10.1, parts 1, 2, 3 and 5; Lemmas 6.10.4, part 2, 6.10.5, 6.10.6 and 6.10.7; Definition 6.11.7 and Lemma 6.11.9, part 1; Remark 6.12.5, part 2; Definitions 6.16.2 and 6.16.9, Proposition 6.16.4, parts 1, 3 and 5, Lemma 6.16.7, parts 3 and 4, Lemma 6.16.17, parts 1 and 2, Proposition 6.16.18, parts 1 and 2, and Proposition 6.16.19, parts 2 and 3; Lemma 6.19.4 and Proposition 6.19.14, part 1; Lemma 6.21.12 and Theorem 6.21.13; Definition 6.22.1, Lemma 6.22.10, Theorem 6.22.11 and Remark 6.22.12; Lemma 6.26.4, Definitions 6.26.5, 6.26.15 and 6.26.22, Propositions 6.26.7, part 6, 6.26.8, parts 1 and 2, and 6.26.17; Proposition 6.27.1, parts 1 and 2, and Corollary 6.27.2, part 1; Lemmas 6.29.2 and 6.29.3, Corollary 6.29.6, Theorems 6.29.7 and 6.29.13; Theorem 6.30.13, part 2, and Proposition 6.30.25; and Volume 3, Definition 2.2.3 and Corollary 2.2.4. Remark 6.32.17 also uses the text of Section 6.31. The comparisons with earlier statements also cite Corollary 6.21.17, Theorem 6.25.9, part 2, Corollary 6.25.12, Proposition 6.29.16, item 9, and the text after Theorem 6.30.13.

With this section, the text of Remark 6.21.14, part 2, of the end of Section 6.21, of the paragraph after Theorem 6.30.13, and of the status of Problems 6.29.22, 6.29.24, 6.31.16 and 6.31.17 refers to this section. Theorem 6.32.15 gives fields with the hypotheses of Theorem 6.21.13 for each $m \ge 2$, and Theorems 6.32.15 and 6.32.20 and Example 6.32.23 answer parts of these problems.

No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The idea of the section is to let the Frobenius relation of the tower of Section 6.20 run through $m$ coordinates of independent values in a fixed cyclic order, with every word of letters as a pattern. The value group is then $p$-divisible of rational rank $m$, and the distance of $t$ is a sum that lies outside the rational span of the value group. Each letter $x_a$ is a $p$-th power times a unit that depends on the next tail of the sequence. In the cyclic design these tails come as close as we want to the periodic sequence with all exponents $1$, and the geometric sum with the ratio $p^{-m}$ gives the distances $d(x_a)$ with the denominator $p^m - 1$. These distances lie in pairwise different cosets of $\Gamma$, so Lemma 6.21.12 and Theorem 6.21.13 apply. Over such a base each tie of a field with spectator coordinates has two terms under (Q2'), and a change of the system with Lemmas 6.29.2 and 6.29.3 decides the pure ties for any vector.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the theorem of Hahn that a Hahn field is a field, through Lemma 6.10.1, part 1, for the field $H = k((\varpi^G))$ of this section.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the unique extension of the valuation and the fundamental inequality, through (F4) and Lemma 6.10.1, parts 2 and 5.
