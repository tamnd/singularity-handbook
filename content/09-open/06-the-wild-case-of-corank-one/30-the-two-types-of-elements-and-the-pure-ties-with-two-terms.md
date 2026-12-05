---
title: "The two types of elements and the pure ties with two terms"
nodes: []
sources: [Kuh-book, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The two types of elements and the pure ties with two terms

Section 6.29 proved the normal form condition (NF) for the elements of $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ with no tie and for the elements with a mixed tie with two terms, over a base with (NF) for the coefficients (Theorem 6.29.17). For the pure ties it proved (NF) only when the coefficients have the directions of distinct members of one system of $\mathbb{F}_0$ and the vectors of the tie are part of a basis (Theorem 6.29.13). Problem 6.29.18, which contains part 2 of Problem 6.27.14, asks for (NF) at each pure tie over a base with (NF). Section 6.16 showed that the distance of an element with a tie is not attained (Proposition 6.16.18, part 4), and Section 6.19 related a distance that is not attained to an immediate extension of degree $p$ (Remark 6.19.13).

This section gives the following results. First we sort the elements outside $\mathbb{F}^p$ into two types. An element has ramified type if its distance is attained, and immediate type if its distance is not attained. We describe the extension $\mathbb{F}^p(g) | \mathbb{F}^p$ for each type (Proposition 6.30.2). At an element $g$ of immediate type each element of $\mathbb{F}^p(g) \setminus \mathbb{F}^p$ has the direction of $g$ (Lemma 6.30.5), so (NF) at $g$ is the same as (DIR) at $g$ (Corollary 6.30.6). For a pure tie $g + g'y^p$ this reduces (NF) to a question on two members $T \parallel g$ and $T' \parallel g'$ that can come from two different systems (Theorem 6.30.9), and it reduces several spectator coordinates to one (Theorem 6.30.10). We call the question whether $T$ and $T'$ can come from one system the two-member question (Q). We show that (Q) gives (NF) (Theorem 6.30.12), and we prove (Q) over each base with $\Gamma_0 = p\Gamma_0$ and a system whose distances lie in pairwise different cosets of $\Gamma_0$ (Theorem 6.30.13). When one coefficient of the tie has an attained distance, we prove (NF) under a condition on the values of a system (Theorem 6.30.16 and Corollary 6.30.17), or under a condition on the distance from the first member to the algebraic elements (Theorem 6.30.18). Then we show that $g$ is a member of a system if, for some $X'$, the field $\mathbb{F}$ is a finite extension of degree prime to $p$ of the closure of $k(g, X')$ (Theorem 6.30.20). We give an obstruction (Proposition 6.30.22), and a form of (NF) by one monomial with a constraint at the elements of immediate type (Proposition 6.30.23 and Corollary 6.30.24). Last, we show what a tie with three or more terms needs from the base (Proposition 6.30.25), and we find no such tie over the bases of the chapter.

The section does not do more than this. It does not decide Problem 6.29.18 or part 2 of Problem 6.27.14 in general. The case of two coefficients whose distances are not attained and for which (Q) is not known stays open. Its theorems are reductions and criteria. It proves no case of (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. It proves no case of local uniformization or of resolution of singularities, and resolution of singularities in characteristic $p$ in dimension $4$ and higher is not solved.

### The setting and the notation

We use the conventions of Sections 6.11, 6.16, 6.19, 6.26, 6.27 and 6.29. So $k$ is algebraically closed of characteristic $p > 0$. A rational complete field $L$ of rational rank $m$ is a field as in Definition 6.11.7: it is complete with a valuation $\nu$ of rank one that is trivial on $k$, its residue field is $k$, its value group $\Gamma_L \subseteq \mathbb{R}$ has the rational rank $m$, and it has a rational coordinate system $(T, X)$ with $X = (X_1, \dots, X_m)$. This means that $T, X_1, \dots, X_m$ are algebraically independent over $k$, that $\nu(X_1), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$, and that $k(T, X)$ is dense in $L$. The field is of the analytic regime if $[L : L^p] = p^{m+1}$. As in Sections 6.26 to 6.29 we say *system* for a rational coordinate system, and *member* for one of its $m + 1$ elements. By Lemma 6.11.9, part 1, a system of a field of the analytic regime is a $p$-basis, so no member lies in $L^p$. For a system $(T, X)$ we put $\Lambda(X) = \bigoplus_i\mathbb{Z}\nu(X_i) \subseteq \Gamma_L$, as in Section 6.29. A vector $v \in \mathbb{Z}^r$ with $v \ne 0$ is *primitive* if the greatest common divisor of its entries is $1$.

For a valued field $L$ of characteristic $p$ with real values and for $s \in L$ we write $d_L(s) = \operatorname{dist}(s, L^p) = \sup_{b \in L}\nu(s - b^p)$. The distance is *attained* if this supremum is a maximum. We write (I) at $s$ for the condition of Section 6.19 that $d_L(s)$ is not attained. We write $\parallel$ for the relation of Definition 6.22.1: $s' \parallel s$ if $d_L(s' - c^ps) > d_L(s')$ for some $c \in L^\times$, and then we say that $s'$ has the direction of $s$. By Lemma 6.22.2, $\parallel$ is an equivalence relation, and $s' \parallel s$ through $c$ gives $d_L(s') = p\nu(c) + d_L(s)$. Let $L$ be a rational complete field of the analytic regime and $s \in L \setminus L^p$. Then (NF) at $s$ is the condition of Definition 6.26.15: the field $L^p(s)$ contains a member of a system of $L$. (DIR) at $s$ is the condition of Definition 6.26.22: $s \parallel \xi$ for a member $\xi$ of a system of $L$. The field $L$ satisfies (NF) if (NF) holds at each $s \in L \setminus L^p$. We write $\mathcal{S}(L)$ for the set of Section 6.11, and (UP) for $L$ is the equality $\mathcal{S}(L) = L \setminus L^p$.

For the fields with spectator coordinates we use the notation of Definition 6.16.2 and of Section 6.29. The base $\mathbb{F}_0$ is a rational complete field of rational rank $m_0 \ge 1$ of the analytic regime, with the value group $\Gamma_0$ and the distance $d_0 = d_{\mathbb{F}_0}$. The set $J$ is finite and not empty, the weights $w = (w_j)_{j \in J}$ are independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and $\mathbb{F} = \mathbb{F}_0\langle y\rangle$, with $d = d_{\mathbb{F}}$ and the value group $\Gamma$. For $s \in \mathbb{F}$ we use the coefficients $g_a = c_a(s)$ with $a \in \mathbb{Z}^J$, the numbers $e_a(s)$, which are $d_0(g_a) + a \cdot w$ for $a \in p\mathbb{Z}^J$ and $\nu(g_a) + a \cdot w$ for $a \notin p\mathbb{Z}^J$, the set $A(s)$ of the indices $a$ with $e_a(s) = d(s)$, and the ties of Definition 6.16.9. A tie is $|A(s)| \ge 2$. It is *pure* if $A(s) \subseteq p\mathbb{Z}^J$, and *mixed* otherwise. By Lemma 6.16.7, part 3, $d(s) = \min_ae_a(s)$, and by part 4 of that lemma, $s \in \mathbb{F}^p$ if and only if $e_a(s) = \infty$ for each $a$. By Proposition 6.16.4, parts 1 to 3, $\mathbb{F}$ is a rational complete field of rational rank $m_0 + |J|$ of the analytic regime, $\Gamma = \Gamma_0 \oplus \bigoplus_j\mathbb{Z}w_j$, and for each system $(T, X)$ of $\mathbb{F}_0$ the family $(T, X, y)$ is a system of $\mathbb{F}$. By Proposition 6.16.19, part 3, for $c \in \mathbb{F}_0^\times$ we have $\mathbb{F} = \mathbb{F}_0\langle cy\rangle$ with the weight $w + \nu(c)$ when $J = \{1\}$. For $J = \{1\}$ we write $w$ for $w_1$ and $y$ for $y_1$.

We use these facts of the chapter. (P1) and (P2) of Section 6.11: for a complete field $L$ of rank one and characteristic $p$, the field $L^p$ is complete and closed in $L$, and for $g \notin L^p$ the valuation has exactly one extension to $L(g^{1/p})$. (P5) of Section 6.13: if $s \in L \setminus L^p$, then $[L^p(s) : L^p] = p$ and $L^p(s') = L^p(s)$ for each $s' \in L^p(s) \setminus L^p$. (E1) and (E2) of Section 6.16: an attained distance $d_L(s)$ with $s \notin L^p$ lies in $\Gamma_L$, and if $\nu(s - b^p) \notin p\Gamma_L$, then $d_L(s)$ is attained at $b$. (E4) of Section 6.19: if the residue field of $L$ is perfect and $\nu(s - b^p) \in p\Gamma_L$ with $s \ne b^p$, then some $b'$ has $\nu(s - b'^p) > \nu(s - b^p)$; so $d_L(s)$ is attained if and only if $\nu(s - b^p) \notin p\Gamma_L$ for some $b$, and no distance is attained if $\Gamma_L = p\Gamma_L$. For a complete field $L$ of rank one and characteristic $p$ with $[L : L^p]$ finite and not $1$ we use (K2) and (K3) of Section 6.19, and Proposition 6.19.3, parts 1 and 3: $|f\omega| = \nu(f) + |\omega|$ and $|ds| = d_L(s)$. Remark 6.19.13: for such $L$ and $g \in L \setminus L^p$, (I) holds at $g$ if and only if $L(g^{1/p}) | L$ is immediate. From Section 6.23 we use (V1) (finite extensions of a complete field of rank one are complete, and $[L : L_0] \ge e(L | L_0)f(L | L_0)$), (V2) (a complete field of rank one is henselian), (V3) (the theorem of Ostrowski: $[L : L_0] = p^\delta e(L | L_0)f(L | L_0)$ for a finite extension of a henselian field $L_0$ with residue characteristic $p$) and (V7) (pseudo Cauchy sequences, their limits and their types, after [Kap42]). We write (R) for Remark 6.12.5, part 2: if $(T, X)$ is a system of $L$, and if $T', X'_1, \dots, X'_m \in L$ satisfy $k(T', X') = k(T, X)$ and have values $\nu(X'_1), \dots, \nu(X'_m)$ that are linearly independent over $\mathbb{Q}$, then $(T', X')$ is a system. We use Proposition 6.27.1, part 1 (if $\operatorname{dist}(r, L^p) > d_L(s)$, then (NF) holds at $s$ if and only if it holds at $s + r$) and part 2 (for $c \ne 0$ and $b$, (NF) holds at $s$ if and only if it holds at $c^ps + b^p$), in the fields $\mathbb{F}_0$ and $\mathbb{F}$. We use Proposition 6.26.17 ((NF) at $s$ gives $s \in \mathcal{S}(L)$) and Lemma 6.26.4 (each member $\xi$ is the first member of a system $(\xi, X')$).

Each statement names the hypotheses that it uses. They are: (I) at an element; the condition (Q) of the text before Theorem 6.30.12; the condition $\Gamma_0 = p\Gamma_0$, which is (B1) of Section 6.21; Setting C before Proposition 6.30.19; and the conditions $m_0 = 1$, $\nu(x) \in \Lambda(X) + p\Gamma_0$ and $\vartheta_T = d_0(T)$ of Theorems 6.30.16 to 6.30.18. No statement uses (G).

### The two types of elements

**Lemma 6.30.1 (the coefficients of a tie).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie, and put $A = A(s)$.

1. At most one index of $A$ lies outside $p\mathbb{Z}^J$. So a mixed tie has exactly one such index.
2. Let the tie be mixed. Then $d_0(g_{pb}) \notin \Gamma_0 \otimes \mathbb{Q}$ for each $pb \in A$, so $d_0(g_{pb})$ is not attained.
3. For $c \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ we have $d(c) = d_0(c)$, and $d(c)$ is attained in $\mathbb{F}$ if and only if $d_0(c)$ is attained in $\mathbb{F}_0$.
4. Let the tie be pure. Then at most one $pb \in A$ has $d_0(g_{pb}) \in \Gamma_0 \otimes \mathbb{Q}$. So at most one coefficient of the tie has an attained distance.
5. There are a base $\mathbb{F}_0$ and a pure tie in $\mathbb{F}_0\langle y\rangle$ with two terms, one coefficient with an attained distance and one coefficient with a distance that is not attained.
6. $d(s)$ is not attained.

Status: parts 1, 2 and 6 are a consequence of Proposition 6.16.18, parts 1, 3 and 4, and of (E1), with their status. Parts 3, 4 and 5 are a result of this project; they are new in this text. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. No outside expert has read them, and they are not in a journal. They depend on Lemma 6.16.7, Proposition 6.16.3, parts 3 and 4, (E1), Propositions 6.19.28 and 6.19.29 and Corollary 6.19.30, with their status.

This statement is not in Lean.

*Proof.* (1) This is Proposition 6.16.18, part 1. A mixed tie has at least one index outside $p\mathbb{Z}^J$ by definition.

(2) Proposition 6.16.18, part 3, gives $d_0(g_{pb}) \notin \Gamma_0 \otimes \mathbb{Q}$. Directly: let $a_1 \in A \setminus p\mathbb{Z}^J$. From $e_{pb}(s) = e_{a_1}(s)$ we get $d_0(g_{pb}) = \nu(g_{a_1}) + (a_1 - pb) \cdot w$, with $\nu(g_{a_1}) \in \Gamma_0$ and $(a_1 - pb) \cdot w \notin \Gamma_0 \otimes \mathbb{Q}$, since $a_1 \ne pb$ and $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$. So $d_0(g_{pb}) \notin \Gamma_0$, and by (E1) it is not attained.

(3) The only coefficient of $c$ is $c$ at the index $0$, so $d(c) = e_0(c) = d_0(c)$ by Lemma 6.16.7, part 3. If $d_0(c)$ is attained at $b_0 \in \mathbb{F}_0$, then $\nu(c - b_0^p) = d(c)$, and $d(c)$ is attained in $\mathbb{F}$. Conversely let $b \in \mathbb{F}$ with $\nu(c - b^p) = d(c)$. The coefficient of $c - b^p$ at the index $0$ is $c - c_0(b)^p$, and $\nu(c - b^p) \le \nu(c - c_0(b)^p)$ by Proposition 6.16.3, parts 3 and 4. The same step is in the proof of Proposition 6.27.8, part 5. So $\nu(c - c_0(b)^p) \ge d_0(c)$, and $d_0(c)$ is attained at $c_0(b) \in \mathbb{F}_0$.

(4) For $pb \ne pb'$ in $A$ we have $d_0(g_{pb}) + pb \cdot w = d_0(g_{pb'}) + pb' \cdot w$, so $d_0(g_{pb}) - d_0(g_{pb'}) = p(b' - b) \cdot w \notin \Gamma_0 \otimes \mathbb{Q}$. So at most one of these numbers lies in $\Gamma_0 \otimes \mathbb{Q}$. An attained distance lies in $\Gamma_0$ by (E1).

(5) Let $\ell \ne p$ be a prime, let $\alpha \in (0, 1)$ be irrational, and let $(r_i)$ be a strictly increasing sequence in $p\mathbb{Z}[1/\ell]$ with the limit $\alpha$. Such a sequence exists by Corollary 6.19.30, part 1. Let $\mathbb{F}_0$ be the field of Proposition 6.19.28 with $u = \sum_ix^{r_i}$. By Proposition 6.19.28, part 2, $(u, x)$ is a system of $\mathbb{F}_0$, of rational rank one and of the analytic regime. By Proposition 6.19.29, part 1, $\Gamma_0 = \mathbb{Z}[1/\ell]$, so $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$. By Proposition 6.19.28, part 4, $d_0(x) = 1$, attained at $0$. By Proposition 6.19.29, part 6, and Corollary 6.19.30, part 1, $d_0(u) = \alpha$, and it is not attained. Put $J = \{1\}$ and $w = (1 - \alpha)/p \notin \mathbb{Q}$. For $s = x + uy^p$ we get $e_0(s) = 1$, $e_p(s) = \alpha + pw = 1$, and $e_a(s) = \infty$ for the other $a$. So $A(s) = \{0, p\}$ is a pure tie, the coefficient $x$ has an attained distance and $u$ does not.

(6) This is Proposition 6.16.18, part 4. $\square$

In the rest of the section, *the field of Lemma 6.30.1, part 5*, is the field $\mathbb{F}_0$ of that proof, with its system $(u, x)$ and with $\Gamma_0 = \mathbb{Z}[1/\ell]$. By Proposition 6.19.29, part 2, the group $\Gamma_0/p\Gamma_0$ has $p$ elements, and $1 \notin p\Gamma_0$ because $1/p \notin \mathbb{Z}[1/\ell]$. So $\Gamma_0 = \mathbb{Z} + p\Gamma_0$. By Corollary 6.19.30, part 4, (UP) holds for this field, so it gives no new element of the open class. By part 5, the statement of part 2 fails for pure ties, and part 4 is its correct form.

Let $L$ be a complete field of characteristic $p$ with a valuation of rank one and a perfect residue field, and let $g \in L \setminus L^p$. We say that $g$ has *ramified type* if $d_L(g)$ is attained, and that $g$ has *immediate type* if $d_L(g)$ is not attained, that is, if (I) holds at $g$. Put $K = L^p$ and $E = L^p(g)$. Since $g \notin K$ and $g^p \in K$, we have $[E : K] = p$. Proposition 6.30.2 explains the names.

**Proposition 6.30.2 (the two types).** Let $L$, $g$, $K$ and $E$ be as above.

1. The residue field of $E$ is the residue field of $L$, and $e(E | K) \in \{1, p\}$.
2. The element $g$ has ramified type if and only if $e(E | K) = p$. In this case $\Gamma_E = p\Gamma_L + \mathbb{Z}d_L(g)$, and $\delta = 0$ in (V3) for $E | K$.
3. Let $g$ have immediate type. Then $E | K$ is immediate, and $\delta = 1$ in (V3) for $E | K$. Let $b_n \in L$ be such that $\gamma_n = \nu(g - b_n^p)$ is strictly increasing with the limit $d_L(g)$. Then $(b_n^p)$ is a pseudo Cauchy sequence in $K$ with the limit $g$. It has no limit in $K$, and it is of algebraic type: for the polynomial $Z^p - g^p \in K[Z]$ the values at $b_n^p$ are strictly increasing.
4. If $g$ has immediate type, then $L(g^{1/p}) | L$ is immediate. If $g$ has ramified type, then $L(g^{1/p})$ has the value group $\Gamma_L + \mathbb{Z}d_L(g)/p$ and the residue field of $L$.
5. The type depends only on the field $E$: each $h \in E \setminus K$ has the type of $g$. An isomorphism of valued fields keeps the type.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on (P1) and (P2), (E1), (E2), (E4), (V1), (V2), (V3) and (V7), with their status.

This statement is not in Lean.

*Proof.* (1) By (P1), $K$ is complete, and by (V2) it is henselian. The residue field of $K$ is the set of the $p$-th powers of the residue field of $L$, and this is the residue field of $L$, because it is perfect. The residue field of $E$ lies between these two fields, so $f(E | K) = 1$. Since $E^p \subseteq K$, we have $p\Gamma_E \subseteq \Gamma_K = p\Gamma_L$. By (V1), $e(E | K) \le [E : K] = p$. The group $\Gamma_E/\Gamma_K$ is killed by $p$ and has at most $p$ elements, so it has $1$ or $p$ elements.

(2) Let $e(E | K) = p$, and choose $\eta \in E$ with $\nu(\eta) \notin \Gamma_K = p\Gamma_L$. Since $p\nu(\eta) \in \Gamma_K$, the values $i\nu(\eta)$ with $0 \le i \le p - 1$ lie in pairwise different cosets of $\Gamma_K$. So for $c_i \in K$ the values $\nu(c_i\eta^i)$ with $c_i \ne 0$ are pairwise different, the elements $1, \eta, \dots, \eta^{p-1}$ are a basis of $E$ over $K$, and $\nu(\sum_ic_i\eta^i) = \min_i\nu(c_i\eta^i)$. Write $g = \sum_ic_i\eta^i$ with $c_i \in K$ and $c_0 = b^p$. Then $g - b^p = \sum_{i \ge 1}c_i\eta^i \ne 0$, because $g \notin K$. Its value lies in $i\nu(\eta) + p\Gamma_L$ for some $i$ with $1 \le i \le p - 1$, so it is not in $p\Gamma_L$. By (E2), $d_L(g)$ is attained. Conversely, let $d_L(g)$ be attained. By (E4) there is $b$ with $\gamma = \nu(g - b^p) \notin p\Gamma_L$. Then $\gamma \in \Gamma_E \setminus \Gamma_K$, so $e(E | K) = p$. For each $b' \in L$ the value $\nu(b'^p - b^p)$ lies in $p\Gamma_L \cup \{\infty\}$, so $\nu(g - b'^p) = \min(\gamma, \nu(b'^p - b^p)) \le \gamma$. So $d_L(g) = \gamma$. The group $p\Gamma_L + \mathbb{Z}\gamma$ lies in $\Gamma_E$ and has the index $p$ over $\Gamma_K$, so it is $\Gamma_E$. Now $e(E | K)f(E | K) = p = [E : K]$, so $\delta = 0$.

(3) By parts 1 and 2, $e(E | K) = f(E | K) = 1$, so $E | K$ is immediate, and (V3) gives $p = p^\delta$, so $\delta = 1$. Since $d_L(g)$ is not attained, the elements $b_n$ exist. Since $\gamma_{n+1} > \gamma_n$, we have $\nu(b_{n+1}^p - b_n^p) = \gamma_n$, and more generally $\nu(b_l^p - b_n^p) = \gamma_n$ for $l > n$. So for $n < l' < l$ we get $\nu(b_l^p - b_{l'}^p) = \gamma_{l'} > \gamma_n = \nu(b_{l'}^p - b_n^p)$, and the sequence is pseudo Cauchy. The values $\nu(g - b_n^p) = \gamma_n$ are strictly increasing, so $g$ is a limit. Let $c = b^p \in K$ be a limit, and put $\delta_n = \nu(c - b_n^p)$, which is strictly increasing. From $c - b_n^p = (c - b_{n+1}^p) + (b_{n+1}^p - b_n^p)$ we get $\delta_n = \gamma_n$: if $\gamma_n \ne \delta_{n+1}$, then $\delta_n = \min(\delta_{n+1}, \gamma_n) = \gamma_n$, because $\delta_n < \delta_{n+1}$; and $\gamma_n = \delta_{n+1}$ would give $\delta_n \ge \delta_{n+1}$. So $\nu(g - b^p) \ge \min(\gamma_n, \delta_n) = \gamma_n$ for each $n$, so $\nu(g - b^p) \ge d_L(g)$, and $d_L(g)$ is attained at $b$. This is false, so the sequence has no limit in $K$. Last, $g^p \in K$, and $(b_n^p)^p - g^p = (b_n^p - g)^p$ has the value $p\gamma_n$, which is strictly increasing. So the sequence is not of transcendental type, and by (V7) it is of algebraic type.

(4) By (P2), $\nu$ has exactly one extension to $L(g^{1/p})$. The map $x \mapsto x^p$ is an isomorphism of fields from $L(g^{1/p})$ onto $E$ that maps $L$ onto $K$ and multiplies the values by $p$. So the ramification index and the degree of the residue extension of $L(g^{1/p}) | L$ are those of $E | K$, and the value group of $L(g^{1/p})$ is $\frac{1}{p}\Gamma_E$. Parts 1 to 3 give the claims.

(5) If $h \in E \setminus K$, then $K(h) = E$, since $[E : K] = p$ is prime. By parts 2 and 3, applied to $h$ and to $g$, both types are determined by $e(E | K)$. An isomorphism of valued fields $\sigma \colon L \to L'$ maps $E | K$ onto $L'^p(\sigma(g)) | L'^p$ with the same ramification index. $\square$

**Corollary 6.30.3 (the type of a member in $\mathbb{F}^p(s)$).** Let $L$ be a rational complete field of the analytic regime, and let $s \in L \setminus L^p$. If a member $\xi$ of a system of $L$ lies in $L^p(s)$, then $\xi$ has the type of $s$. So (NF) at an element of immediate type needs a member of immediate type in $L^p(s)$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.11.9, part 1, and Proposition 6.30.2, with their status.

This statement is not in Lean.

*Proof.* The residue field $k$ of $L$ is perfect. By Lemma 6.11.9, part 1, $\xi \notin L^p$, so $\xi \in L^p(s) \setminus L^p$, and Proposition 6.30.2, part 5, applies. $\square$

**Proposition 6.30.4 (the types of members).** Let $L$ be a rational complete field of rational rank $m$ of the analytic regime, with the value group $\Gamma_L$.

1. Each $g \in L \setminus L^p$ with $\nu(g) \notin p\Gamma_L$ has ramified type. In particular each member with a value outside $p\Gamma_L$ has ramified type.
2. If $\Gamma_L = p\Gamma_L$, then each element of $L \setminus L^p$ has immediate type.
3. Let $L = \mathbb{F}_0\langle y\rangle$, and let $(T, X)$ be a system of $\mathbb{F}_0$. Each spectator coordinate $y_j$ of the system $(T, X, y)$ has ramified type.
4. A member with a value in $p\Gamma_L$ can have each of the two types. Let $\mathbb{F}_0$ be the field of Proposition 6.19.28 with $r_1 \in p\Gamma_0$ and $r_2 \notin p\Gamma_0$. Then $\nu(u) \in p\Gamma_0$, and $u$ has ramified type.
5. Let $(T, X)$ be a system of $L$, let $M$ be the closure of $k(X)$ in $L$, and let $a, b, c, d \in M$ with $ad - bc \ne 0$. Then $((aT + b)/(cT + d), X)$ is a system of $L$.
6. $L$ has a system with a member of immediate type if and only if (NF) holds at some element of immediate type.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on (E2), (E4), Proposition 6.16.4, parts 1 and 2, Propositions 6.19.28 and 6.19.29, Proposition 6.27.10, part 3, Definition 6.11.7 and Corollary 6.30.3, with their status.

This statement is not in Lean.

*Proof.* (1) By (E2) with $b = 0$, $d_L(g)$ is attained.

(2) By (E4), no distance is attained.

(3) By Proposition 6.16.4, part 1, $(T, X, y)$ is a system of $L$, and by part 2, $\Gamma_L = \Gamma_0 \oplus \bigoplus_j\mathbb{Z}w_j$. So $\nu(y_j) = w_j \notin p\Gamma_L$, and part 1 applies.

(4) By Proposition 6.19.28, part 2, $u$ is a member of the system $(u, x)$. The values $\nu(x^{r_i}) = r_i$ are strictly increasing, so $\nu(u) = r_1 \in p\Gamma_0$. By Proposition 6.19.29, part 1, $x^{r_1/p} \in \mathbb{F}_0$, and $u - (x^{r_1/p})^p = \sum_{i \ge 2}x^{r_i}$ has the value $r_2 \notin p\Gamma_0$. By (E2), $d_0(u)$ is attained. The other type occurs in the field of Lemma 6.30.1, part 5, where the member $u$ has $\nu(u) = r_1 \in p\Gamma_0$ and immediate type.

(5) Put $T' = (aT + b)/(cT + d)$. By Proposition 6.27.10, part 3, $T$ is transcendental over $M$. So $cT + d \ne 0$, $T'$ is transcendental over $M$, and $T = (dT' - b)/(a - cT')$ with $a - cT' \ne 0$, because $a = c = 0$ would give $ad - bc = 0$. So $T', X_1, \dots, X_m$ are algebraically independent over $k$. The closure of $k(T', X)$ in $L$ is a field that contains $M$, so it contains $a, b, c, d$ and $T$. So it contains the dense field $k(T, X)$, and it is $L$. The values of $X$ do not change. Definition 6.11.7 applies.

(6) If $\xi$ is a member of immediate type, then (NF) holds at $\xi$, since $\xi \in L^p(\xi)$. The converse is Corollary 6.30.3. $\square$

The types in the families of the chapter are as follows.

- Let $\mathbb{F}_0$ be a base of Corollary 6.21.20, with the system $(t, x)$ and $\Gamma_0 = \mathbb{Z}[1/p] = p\Gamma_0$. By part 2 each element of $\mathbb{F}_0 \setminus \mathbb{F}_0^p$ has immediate type. Let $J = \{1\}$ and $w = \alpha$. By (R), $(t + z_1, x, z_1)$ is a system of $\mathbb{F}_0\langle z\rangle$, since $k(t + z_1, x, z_1) = k(t, x, z_1)$ and the values of $x$ and $z_1$ do not change. The member $t + z_1$ has a mixed tie (Corollary 6.21.20, part 3), so it has immediate type by Lemma 6.30.1, part 6. The member $t$ has immediate type by Lemma 6.30.1, part 3, and the member $z_1$ has ramified type by part 3.
- In the field of Proposition 6.19.28 we have $\Gamma_0 = \mathbb{Z}[1/\ell]$ (Proposition 6.19.29, part 1), and $x$ has ramified type, since $\nu(x) = 1 \notin p\Gamma_0$. If some $r_i \notin p\Gamma_0$, let $i$ be the least such index. Then $u - \sum_{j < i}(x^{r_j/p})^p$ has the value $r_i \notin p\Gamma_0$, so $u$ has ramified type by (E2). If all $r_i$ lie in $p\Gamma_0$, then $u$ has immediate type (Proposition 6.19.29, part 6). If only finitely many $r_i$ lie outside $p\Gamma_0$, let $u'$ be $u$ minus these terms. The subsequence is strictly increasing in $\mathbb{Z}[1/\ell]$ with the limit $\alpha$, so by Proposition 6.19.28, part 2, and Proposition 6.19.29, part 1, for the subsequence, the closure $\mathbb{F}'_0$ of $k(x, u')$ has the system $(u', x)$ and contains $x^r$ for each $r \in \mathbb{Z}[1/\ell]$. So $u \in \mathbb{F}'_0$, and $\mathbb{F}'_0 = \mathbb{F}_0$. So $(u', x)$ is a system of $\mathbb{F}_0$, and $u'$ has immediate type by Proposition 6.19.29, part 6. If infinitely many $r_i$ lie outside $p\Gamma_0$, we do not know whether $\mathbb{F}_0$ has elements of immediate type (Problem 6.30.32).
- For the fields of Theorem 6.22.18 we have $\Gamma = p\Gamma$, so each member has immediate type by part 2, and these fields satisfy (NF) by Corollary 6.27.2.
- For the fields of kind (NA) of Section 6.23 each distance is attained (Theorem 6.23.18, part 3), so no element has immediate type.
- In Example 6.23.20 the element $\theta = x^{-e}\tau$ has a distance that is not attained, so it has immediate type. Since $x^{-e} \in k(x)^\times$, we have $k(\theta, x) = k(\tau, x)$, and $(\theta, x)$ is a system by (R). This is part 5 with $a = x^{-e}$, $b = c = 0$ and $d = 1$.
- For the fields of Theorem 6.28.4 with the system $(T, x_1, x_2)$, the member $x_2$ has ramified type by part 1. We do not know the types of $x_1$ and $T$ (Problem 6.30.32).

The negative question asks for a field of the analytic regime that has elements of immediate type and no system with a member of immediate type. By part 6, such a field does not satisfy (NF). It does not exist when $\Gamma = p\Gamma$ (part 2), for $m = 1$ under (G) (Proposition 6.26.21), or when the field satisfies (NF). The question is Problem 6.30.27.

**Lemma 6.30.5 (directions inside $L^p(g)$).** Let $L$ be a complete field of rank one and characteristic $p$ with $[L : L^p]$ finite, let $g \in L \setminus L^p$, and assume (I) at $g$. Let $u \in L^p(g) \setminus L^p$. Then there is $c \in L^\times$ with $d_L(u - c^pg) > d_L(u)$. So each element of $L^p(g) \setminus L^p$ has the direction of $g$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on (P2), (K2), Proposition 6.19.3, parts 1 and 3, and Remark 6.19.13, with their status.

This statement is not in Lean.

*Proof.* Put $\gamma = g^{1/p}$ and $M_0 = L(\gamma)$, with the unique extension of $\nu$ of (P2). Since $[L^p(g) : L^p] = p$, we can write $u = \sum_{i < p}a_i^pg^i$ with $a_i \in L$. Put $H = \sum_ia_iZ^i$ and $h = H(\gamma) \in M_0$. Then $h^p = u$, and $h \notin L$ because $u \notin L^p$. So $a_i \ne 0$ for some $i$ with $1 \le i \le p - 1$. Put $\varphi = H'(\gamma) = \sum_iia_i\gamma^{i-1}$. Since $1, \gamma, \dots, \gamma^{p-1}$ is a basis of $M_0$ over $L$ and $i \ne 0$ in $k$ for $1 \le i \le p - 1$, we have $\varphi \ne 0$. By (K2), $du = (\sum_iia_i^pg^{i-1})\,dg = \varphi^p\,dg$, and $\varphi^p \in L$. By (I) and Remark 6.19.13, $M_0 | L$ is immediate. So there is $c_1 \in L$ with $\nu(c_1) = \nu(\varphi)$. The element $\varphi/c_1$ has the value $0$, and its residue lies in the residue field of $L$, so there is $a \in L$ with $\nu(\varphi/c_1 - a) > 0$. Then $\nu(a) = 0$. Put $c = ac_1$. Then $\nu(\varphi - c) > \nu(\varphi) = \nu(c)$. By Proposition 6.19.3, part 3, $d_L(u - c^pg) = |du - c^p\,dg| = |(\varphi^p - c^p)\,dg|$, with $\varphi^p - c^p = (\varphi - c)^p \in L$. If $\varphi = c$, this is $\infty$. Otherwise part 1 of that proposition gives $d_L(u - c^pg) = p\nu(\varphi - c) + d_L(g) > p\nu(\varphi) + d_L(g) = |\varphi^p\,dg| = |du| = d_L(u)$. $\square$

**Corollary 6.30.6 ((NF) and (DIR) under (I)).** Let $L$ be a rational complete field of the analytic regime, let $g \in L \setminus L^p$, and assume (I) at $g$. Then (NF) holds at $g$ if and only if (DIR) holds at $g$. More precisely, each member of a system that lies in $L^p(g)$ has the direction of $g$, and $g$ has its direction.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Corollary 6.27.2, part 1, Lemma 6.11.9, part 1, Lemma 6.22.2 and Lemma 6.30.5, with their status.

This statement is not in Lean.

*Proof.* (DIR) gives (NF) by Corollary 6.27.2, part 1. Conversely let $\xi \in L^p(g)$ be a member of a system. Then $\xi \notin L^p$ by Lemma 6.11.9, part 1. The field $L$ has the finite $p$-degree $p^{m+1}$, so Lemma 6.30.5 gives $\xi \parallel g$, and $g \parallel \xi$ by Lemma 6.22.2. $\square$

By Lemma 6.30.1, part 6, Corollary 6.30.6 applies at each element of $\mathbb{F}_0\langle y\rangle$ with a tie: (NF) at a tie $\sigma$ holds if and only if $\sigma$ has the direction of a member of a system of $\mathbb{F}$. Corollary 6.27.2, part 3, gives the same equivalence for each element when $\Gamma = p\Gamma$. Corollary 6.30.6 needs (I) only at the one element $g$.

**Example 6.30.7 (Lemma 6.30.5 needs (I)).** Let $p \ge 3$, let $\mathbb{F}_2$ be the field of Example 6.26.11, with the value group $\Gamma_2 = \mathbb{Z}w_1 \oplus \mathbb{Z}w_2$ and $\nu(x_1) = w_1$, and put $u = x_1^2$. Then $u \in \mathbb{F}_2^p(x_1) \setminus \mathbb{F}_2^p$, and $u$ does not have the direction of $x_1$. For $p = 2$, each element of $L^2(g) \setminus L^2$ has the direction of $g$, for each field $L$ of characteristic $2$ with real values in which $L^2$ is closed, such as a complete field of rank one, and each $g \in L \setminus L^2$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Example 6.26.11, (E2), (K2), (K3), Proposition 6.19.3, parts 1 and 3, and Lemma 6.22.2, with their status.

This statement is not in Lean.

*Proof.* Since $w_1 \notin p\Gamma_2$, (E2) with $b = 0$ shows that $d_2(x_1) = w_1$ is attained. So (I) fails at $x_1$. By (K2), $du = 2x_1\,dx_1$, and $\nu(2) = 0$ since $p \ge 3$. By Proposition 6.19.3, parts 1 and 3, $d_2(u) = |du| = \nu(2x_1) + d_2(x_1) = 2w_1$. This is finite, so $u \notin \mathbb{F}_2^p$. If $u \parallel x_1$ through $c$, then Lemma 6.22.2 gives $2w_1 = p\nu(c) + w_1$, so $w_1 \in p\Gamma_2$, which is false. For $p = 2$ we have $L^2(g) = \{a^2g + b^2 : a, b \in L\}$, and an element $a^2g + b^2$ with $a \ne 0$ satisfies $d_L((a^2g + b^2) - a^2g) = \infty$. $\square$

In Example 6.30.7, (NF) at $u$ holds, because $\mathbb{F}_2^p(u) = \mathbb{F}_2^p(x_1)$ by (P5) and $x_1$ is a member. We do not know whether $u$ has the direction of some other member.

### Pure ties with two terms

In this subsection $J = \{1\}$ unless we say otherwise. A *pure tie* $g + g'y^p$ is an element $s = g + g'y^p$ with $g, g' \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and $d_0(g) = d_0(g') + pw$. Then $A(s) = \{0, p\}$ and $d(s) = d_0(g)$. By Step 1 of the proof of Theorem 6.29.13, each pure tie with two terms $A(s) = \{pb_0, pb_1\}$ with $|b_1 - b_0| = 1$ reduces to this form for (NF), after an exchange of the two indices if $b_1 - b_0 = -1$. The case $|b_1 - b_0| \ge 2$ is Problem 6.29.24, and this subsection does not treat it.

**Proposition 6.30.8 (only the directions of the coefficients matter).** Let $s = g + g'y^p$ be a pure tie. Let $g_1, g'_1 \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and $c, c' \in \mathbb{F}_0^\times$ with $d_0(g - c^pg_1) > d_0(g)$ and $d_0(g' - c'^pg'_1) > d_0(g')$. Put $y_1 = (c'/c)y$, with the weight $w_1 = w + \nu(c') - \nu(c)$. Then $\mathbb{F} = \mathbb{F}_0\langle y_1\rangle$, $s_1 = g_1 + g'_1y_1^p$ is a pure tie, and (NF) holds at $s$ if and only if it holds at $s_1$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Proposition 6.16.19, part 3, Lemma 6.16.7, Lemma 6.22.2 and Proposition 6.27.1, parts 1 and 2, with their status.

This statement is not in Lean.

*Proof.* Proposition 6.16.19, part 3, gives $\mathbb{F} = \mathbb{F}_0\langle y_1\rangle$ with the weight $w_1$, which is not in $\Gamma_0 \otimes \mathbb{Q}$. By Lemma 6.22.2, $d_0(g_1) = d_0(g) - p\nu(c)$ and $d_0(g'_1) = d_0(g') - p\nu(c')$. So $d_0(g'_1) + pw_1 = d_0(g') + pw - p\nu(c) = d_0(g_1)$, and $s_1$ is a pure tie. Put $r = (g - c^pg_1) + (g' - c'^pg'_1)y^p$. By Lemma 6.16.7, part 3, $d(r) = \min(d_0(g - c^pg_1), d_0(g' - c'^pg'_1) + pw) > d_0(g) = d(s)$, also when $r \in \mathbb{F}^p$. Now $c^ps_1 = c^pg_1 + c'^pg'_1y^p$, so $s = c^ps_1 + r$. Proposition 6.27.1, parts 1 and 2, give the claim. $\square$

**Theorem 6.30.9 (the reduction to members).** Let $s = g + g'y^p$ be a pure tie.

1. Assume (I) and (NF) at $g$ in $\mathbb{F}_0$. Let $T \in \mathbb{F}_0^p(g)$ be a member, and let $(T, X)$ be a system of $\mathbb{F}_0$ (Lemma 6.26.4). Then there is $c \in \mathbb{F}_0^\times$ such that, with $u = cy$, the element $T + g'u^p$ is a pure tie in $\mathbb{F} = \mathbb{F}_0\langle u\rangle$, and (NF) holds at $s$ if and only if it holds at $T + g'u^p$.
2. Assume (I) and (NF) at $g'$ in $\mathbb{F}_0$, and let $T' \in \mathbb{F}_0^p(g')$ be a member. Then there is $c \in \mathbb{F}_0^\times$ such that, with $u = cy^{-1}$, the element $T' + gu^p$ is a pure tie in $\mathbb{F} = \mathbb{F}_0\langle u\rangle$, and (NF) holds at $s$ if and only if it holds at $T' + gu^p$.
3. Assume (I) and (NF) at $g$ and at $g'$ in $\mathbb{F}_0$, and let $T \in \mathbb{F}_0^p(g)$ and $T' \in \mathbb{F}_0^p(g')$ be members. Then there is $c \in \mathbb{F}_0^\times$ such that, with $u = cy$, the element $T + T'u^p$ is a pure tie, and (NF) holds at $s$ if and only if it holds at $T + T'u^p$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.30.5, Lemma 6.22.2, Proposition 6.30.8, Proposition 6.27.1, part 2, and Step 2 of the proof of Corollary 6.27.5, with their status.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.30.5 with $L = \mathbb{F}_0$, $T \parallel g$, so $g \parallel T$ by Lemma 6.22.2: there is $c_1 \in \mathbb{F}_0^\times$ with $d_0(g - c_1^pT) > d_0(g)$. Proposition 6.30.8 with $g_1 = T$, $c = c_1$, $g'_1 = g'$ and $c' = 1$ gives the claim with $u = c_1^{-1}y$.

(2) We have $y^{-p}s = g' + g(y^{-1})^p$. By Step 2 of the proof of Corollary 6.27.5, with the basis $-1$ of $\mathbb{Z}$, $\mathbb{F} = \mathbb{F}_0\langle y^{-1}\rangle$ with the weight $-w$. Since $d_0(g') = d_0(g) + p(-w)$, the element $y^{-p}s$ is a pure tie in these coordinates. By Proposition 6.27.1, part 2, (NF) holds at $s$ if and only if it holds at $y^{-p}s$. Part 1 for $y^{-p}s$ gives the claim.

(3) By Lemma 6.30.5 and Lemma 6.22.2, there are $c_1, c'_1 \in \mathbb{F}_0^\times$ with $d_0(g - c_1^pT) > d_0(g)$ and $d_0(g' - c_1'^pT') > d_0(g')$. Proposition 6.30.8 with $g_1 = T$ and $g'_1 = T'$ gives the claim with $u = (c'_1/c_1)y$. $\square$

In part 3 the members $T$ and $T'$ come from two systems of $\mathbb{F}_0$, and these systems may be different. If they can be taken in one system, as two distinct members, then Theorem 6.29.13 applies. This is the two-member question (Q) below. As an example, let $\mathbb{F}_0$ be a base of Corollary 6.21.20 and $s = t + xz_1^p$ with $w = (\alpha - p/(p - 1))/p$. Then $\Gamma_0 = p\Gamma_0$, so (I) holds at $t$ and at $x$ by (E4), and (NF) holds at $t$ and at $x$ since they are members.

**Theorem 6.30.10 (several spectator coordinates).** Let $n = |J| \ge 1$. Let $s \in \mathbb{F} = \mathbb{F}_0\langle y\rangle$ have the pure tie $A(s) = \{pb_0, pb_1\}$, put $g_0 = g_{pb_0}$ and $g_1 = g_{pb_1}$, and assume that $v = b_1 - b_0$ is primitive. Choose a basis $v_1 = v, v_2, \dots, v_n$ of $\mathbb{Z}^J$, put $y'_i = y^{v_i}$ and $w'_i = v_i \cdot w$, and let $\mathbb{F}_1$ be the closure of $\mathbb{F}_0(y'_1)$ in $\mathbb{F}$. Then $\mathbb{F}_1 = \mathbb{F}_0\langle y'_1\rangle$ with the weight $v \cdot w$, the element $s_* = g_0 + g_1y_1'^p$ is a pure tie in $\mathbb{F}_1$, and (NF) at $s_*$ in $\mathbb{F}_1$ gives (NF) at $s$ in $\mathbb{F}$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Step 1 of the proof of Theorem 6.29.13, Steps 2 to 4 of the proof of Corollary 6.27.5, Proposition 6.16.4, parts 1 to 3, Lemma 6.16.1, part 4, Lemma 6.16.7 and Lemma 6.26.1, part 1, with their status.

This statement is not in Lean.

*Proof.* A primitive vector is part of a basis of $\mathbb{Z}^J$, so the basis exists. By Step 1 of the proof of Theorem 6.29.13 with $r = 1$, which uses Proposition 6.16.18, part 2, and Proposition 6.27.1, parts 1 and 2, (NF) holds at $s$ if and only if it holds at $s_1 = g_0 + g_1y^{pv}$. By Step 2 of the proof of Corollary 6.27.5, we identify $\mathbb{F}$ with $\mathbb{F}_0\langle y'\rangle$ with the weights $w'$, which are independent modulo $\Gamma_0 \otimes \mathbb{Q}$. Then $s_1 = s_*$. If $n = 1$, then $\mathbb{F}_1 = \mathbb{F}$ and the claim follows. Let $n \ge 2$. As in Step 3 of that proof, Proposition 6.16.4, parts 1 to 3, identifies $\mathbb{F}_1$ with $\mathbb{F}_0\langle y'_1\rangle$, a rational complete field of rational rank $m_0 + 1$ of the analytic regime with the value group $\Gamma_{\mathbb{F}_1} = \Gamma_0 \oplus \mathbb{Z}w'_1$. The weights $w'_2, \dots, w'_n$ are independent modulo $\Gamma_{\mathbb{F}_1} \otimes \mathbb{Q}$: if $\sum_{i \ge 2}n_iw'_i = \gamma + qw'_1$ with integers $n_i$, $\gamma \in \Gamma_0 \otimes \mathbb{Q}$ and $q \in \mathbb{Q}$, then a multiple of this equation is a relation with integer coefficients among $w'_1, \dots, w'_n$ modulo $\Gamma_0 \otimes \mathbb{Q}$, so all $n_i$ are $0$. So Lemma 6.16.1, part 4, with the base $\mathbb{F}_1$, and the density argument of Step 4 of the proof of Corollary 6.27.5 identify $\mathbb{F}$ with $\mathbb{F}_1\langle y'_2, \dots, y'_n\rangle$. In $\mathbb{F}_1$ we have $e_0(s_*) = d_0(g_0)$ and $e_p(s_*) = d_0(g_1) + pv \cdot w = d_0(g_0)$, because $d_0(g_0) + pb_0 \cdot w = d_0(g_1) + pb_1 \cdot w$. By Lemma 6.16.7, part 3, $s_*$ is a pure tie in $\mathbb{F}_1$. Let $\xi \in \mathbb{F}_1^p(s_*)$ be a member of a system $(\xi, \Xi)$ of $\mathbb{F}_1$. By Proposition 6.16.4, part 1, for the base $\mathbb{F}_1$, the family $(\xi, \Xi, y'_2, \dots, y'_n)$ is a system of $\mathbb{F}$, and $\xi \in \mathbb{F}^p(s_*)$. The identifications are isomorphisms of valued fields over $k$, and they keep systems by Lemma 6.26.1, part 1. So (NF) holds at $s_*$ in $\mathbb{F}$, and so at $s$. $\square$

The hypotheses at $g_0$ and $g_1$ are hypotheses in $\mathbb{F}_0$, and the reduction does not change them. As an example, let $\mathbb{F}_0$ be a base of Corollary 6.21.20, let $J = \{1, 2\}$, choose $w_2$ such that $1, \alpha, w_2$ are linearly independent over $\mathbb{Q}$, and put $w_1 = (\alpha - p/(p - 1))/p - w_2$. Then $w_1, w_2$ are independent modulo $\mathbb{Q}$, and $t + xy_1^py_2^p$ has the pure tie $\{0, (p, p)\}$ with the primitive vector $(1, 1)$. The case of a vector that is not primitive is Problem 6.29.24.

**Proposition 6.30.11 (pure ties and the condition $\Gamma_0 = p\Gamma_0$).** Let $J$ be finite, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a pure tie.

1. If the distance $d_0(g_a)$ of a coefficient with $a \in A(s)$ is attained, then $\Gamma_0 \ne p\Gamma_0$.
2. If $\Gamma_0 = p\Gamma_0$, then (I) holds in $\mathbb{F}_0$ at each coefficient $g_a$ with $a \in A(s)$, and (NF) at $g_a$ in $\mathbb{F}_0$ holds if and only if (DIR) at $g_a$ in $\mathbb{F}_0$ holds.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on (E4) and Corollary 6.30.6, with their status.

This statement is not in Lean.

*Proof.* (1) If $\Gamma_0 = p\Gamma_0$, then no distance is attained, by (E4). (2) By (E4), no distance in $\mathbb{F}_0$ is attained, and Corollary 6.30.6 with $L = \mathbb{F}_0$ applies. $\square$

The field of Lemma 6.30.1, part 5, has $\Gamma_0 \ne p\Gamma_0$, as part 1 needs. The bases of Corollary 6.21.20 have $\Gamma_0 = p\Gamma_0$, so part 2 applies to them. Lemma 6.30.1, part 4, says that at most one coefficient of a pure tie has an attained distance.

For $h, h' \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ we write (Q) at $(h, h')$ for this condition: there are a system of $\mathbb{F}_0$ and two distinct members $\xi$, $\xi'$ of this system with $h \parallel \xi$ and $h' \parallel \xi'$. Since $\parallel$ is an equivalence relation, (Q) at $(h, h')$ depends only on the directions of $h$ and $h'$. For a pure tie $g + g'y^p$, condition (b) of Theorem 6.29.13 is (Q) at $(g, g')$.

**Theorem 6.30.12 ((Q) gives (NF)).** Let $s = g + g'y^p$ be a pure tie, and assume (Q) at $(g, g')$. Then (NF) holds at $s$, and $s \in \mathcal{S}(\mathbb{F})$. If (I) and (NF) hold at $g$ and at $g'$ in $\mathbb{F}_0$, and if $T$ and $T'$ are as in Theorem 6.30.9, part 3, then (Q) at $(g, g')$ is the same as (Q) at $(T, T')$.

Status: the first two claims are a consequence of Theorem 6.29.13 and Proposition 6.26.17, with their status. The last claim is a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.30.5 and Lemma 6.22.2, with their status.

This statement is not in Lean.

*Proof.* Theorem 6.29.13 with $r = 1$ and $b_1 - b_0 = 1$, which is a basis of $\mathbb{Z}$, gives (NF) at $s$ and $s \in \mathcal{S}(\mathbb{F})$. For the last claim, Lemma 6.30.5 gives $T \parallel g$ and $T' \parallel g'$, and (Q) depends only on the directions. $\square$

As an example, over a base of Corollary 6.21.20 the pure tie $t + xz_1^p$ of Corollary 6.21.20, part 3, has (Q) at $(t, x)$, since $t$ and $x$ are distinct members of the system $(t, x)$. Corollary 6.29.14 gives a pure tie over the field $\mathbb{F}_2$ of Example 6.26.11 with (Q). We do not know whether (NF) at $s$ gives (Q) at $(g, g')$ (Problem 6.30.26). A member $\sigma \in \mathbb{F}^p(s)$ has $\sigma \parallel s$ by Corollary 6.30.6, but we know no way from a system of $\mathbb{F}$ through $\sigma$ back to one system of $\mathbb{F}_0$ with members in both directions.

**Theorem 6.30.13 (a class of bases with (Q)).** Assume $\Gamma_0 = p\Gamma_0$, and assume that $\mathbb{F}_0$ has a system $\zeta = (\zeta_0, \dots, \zeta_{m_0})$ whose distances $\delta_i = d_0(\zeta_i)$ lie in pairwise different cosets of $\Gamma_0$ in $\mathbb{R}$.

1. Each $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has the direction of exactly one $\zeta_i$.
2. Let $J$ be finite. Each $s \in \mathbb{F}_0\langle y\rangle \setminus (\mathbb{F}_0\langle y\rangle)^p$ with a pure tie $A(s) = \{pb_0, \dots, pb_r\}$, for which the vectors $b_1 - b_0, \dots, b_r - b_0$ are part of a basis of $\mathbb{Z}^J$, satisfies (NF), and $s \in \mathcal{S}(\mathbb{F}_0\langle y\rangle)$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.21.12, part 2, Lemma 6.22.2 and Theorem 6.29.13, with their status. For $m_0 = 1$ part 2 also follows from Theorem 6.25.9, part 2, as the text after the proof explains.

This statement is not in Lean.

*Proof.* (1) Let $i$ be the type of $h$ in the sense of Lemma 6.21.12, part 1. Part 2 of that lemma gives $c \in \mathbb{F}_0^\times$ and $h'$ with $h = c^p\zeta_i + h'$ and $d_0(h') > d_0(h)$. So $d_0(h - c^p\zeta_i) > d_0(h)$, and $h \parallel \zeta_i$. If also $h \parallel \zeta_j$, then $\zeta_i \parallel \zeta_j$, and Lemma 6.22.2 gives $\delta_i - \delta_j \in p\Gamma_0 \subseteq \Gamma_0$. So $i = j$.

(2) Put $g_i = g_{pb_i}$. For $i \ne i'$ we have $d_0(g_i) - d_0(g_{i'}) = p(b_{i'} - b_i) \cdot w \notin \Gamma_0 \otimes \mathbb{Q}$. By part 1, $g_i \parallel \zeta_{l(i)}$ for one index $l(i)$, and Lemma 6.22.2 gives $d_0(g_i) \in \delta_{l(i)} + p\Gamma_0$. If $l(i) = l(i')$, then $d_0(g_i) - d_0(g_{i'}) \in \Gamma_0$, so $i = i'$. So the members $\zeta_{l(0)}, \dots, \zeta_{l(r)}$ are distinct, and conditions (a) and (b) of Theorem 6.29.13 hold. $\square$

The bases of Corollary 6.21.20 satisfy the hypotheses with $m_0 = 1$: there $\Gamma_0 = \mathbb{Z}[1/p] = p\Gamma_0$, $\delta_0 = \alpha \notin \mathbb{Q}$ and $\delta_1 = p/(p - 1) \in \mathbb{Q}$. For $m_0 \ge 2$ the sections before this one give no base that satisfies the hypotheses. The fields $\mathbb{F}_m$ of Section 6.32 satisfy them for each $m_0 = m \ge 2$ (Corollary 6.32.22, part 1). For $m_0 = 1$ the hypotheses are (B1) and (B2) of Section 6.21, and part 2 is not new there. The condition $\nu(\zeta_0) \ne 0$, which is (B3$^\circ$) of Section 6.25 for the system $\zeta$, holds after we replace $\zeta_0$ by $\zeta_0 + \zeta_1^{pN}$ for a suitable integer $N$: this keeps the distance, and the result is a system by (R). So Theorem 6.25.9, part 2, applies, and by Proposition 6.29.16, item 9, it gives (NF) at each element with a tie with two terms, for each vector. So for $m_0 = 1$ Theorem 6.30.13 gives no new case of (NF). What it adds is the proof through directions and the statement for $m_0 \ge 2$.

**Proposition 6.30.14 (rational rank one and $\Gamma_0 = p\Gamma_0$).** Let $m_0 = 1$, assume $\Gamma_0 = p\Gamma_0$, and let $J$ be finite. If some system $(T, X)$ of $\mathbb{F}_0$ has $d_0(T) - d_0(X) \notin \Gamma_0$, then each $s \in \mathbb{F}_0\langle y\rangle$ with a pure tie with two terms and a primitive vector satisfies (NF). So, for $m_0 = 1$ and $\Gamma_0 = p\Gamma_0$, (NF) can fail at such a pure tie only over a base on which each system $(T, X)$ has $d_0(T) - d_0(X) \in \Gamma_0$ and whose distances meet two cosets of $\Gamma_0 \otimes \mathbb{Q}$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Theorem 6.30.13, with its status. Its first claim also follows from Theorem 6.25.9, part 2.

This statement is not in Lean.

*Proof.* A primitive vector is part of a basis of $\mathbb{Z}^J$, so Theorem 6.30.13 with $\zeta = (T, X)$ applies. For the last claim, the two coefficients of a pure tie have distances whose difference lies outside $\Gamma_0 \otimes \mathbb{Q}$, as in the proof of Lemma 6.30.1, part 4. $\square$

The bases of Corollary 6.21.20 satisfy the hypothesis. The hypothesis of the first claim is (B1) and (B2) of Section 6.21. So the first claim, also without the condition on the vector, follows from Theorem 6.25.9, part 2, as the text after Theorem 6.30.13 explains, and it is not new. We know no base of the kind in the last sentence.

**Theorem 6.30.15 (the attained case: the normal form of $s$).** Let $s = g + g'y^p$ be a pure tie, and assume that $d_0(g')$ is attained.

1. $d_0(g) \notin \Gamma_0 \otimes \mathbb{Q}$, so $d_0(g)$ is not attained, and $\Gamma_0 \ne p\Gamma_0$.
2. There is $b \in \mathbb{F}_0$ such that $x = g' - b^p$ satisfies $\nu(x) = d_0(x) = d_0(g') \notin p\Gamma_0$, and $s - (by)^p = g + xy^p$ is a pure tie.
3. Let $(T, X)$ be a system of $\mathbb{F}_0$ with $T \parallel g$. Then $d_0(T) \notin \Gamma_0 \otimes \mathbb{Q}$ and $\nu(T) \in p\Gamma_0$. There is $c \in \mathbb{F}_0^\times$ such that, with $u = cy$, the element $T + xu^p$ is a pure tie in $\mathbb{F} = \mathbb{F}_0\langle u\rangle$, and (NF) holds at $s$ if and only if it holds at $T + xu^p$.
4. A system as in part 3 exists if and only if (NF) holds at $g$ in $\mathbb{F}_0$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on (E1), (E2), (E4), Lemma 6.22.2, Proposition 6.27.1, part 2, Proposition 6.30.8, Corollary 6.30.6, Corollary 6.27.2, part 1, and Lemma 6.26.4, with their status.

This statement is not in Lean.

*Proof.* (1) By (E1), $d_0(g') \in \Gamma_0$. So $d_0(g) = d_0(g') + pw \notin \Gamma_0 \otimes \mathbb{Q}$, and by (E1), $d_0(g)$ is not attained. Since $d_0(g')$ is attained, (E4) gives $\Gamma_0 \ne p\Gamma_0$.

(2) Let $b$ attain $d_0(g')$, and put $x = g' - b^p$. Since $\nu(x) = d_0(g')$ is a maximum, (E4) gives $\nu(x) \notin p\Gamma_0$. For each $e \in \mathbb{F}_0$ we have $x - e^p = g' - (b + e)^p$, so $d_0(x) = d_0(g') = \nu(x)$. The element $s - (by)^p = g + xy^p$ has the same numbers $e_0$ and $e_p$ as $s$, so it is a pure tie.

(3) By Lemma 6.22.2, $d_0(T) - d_0(g) \in p\Gamma_0$, so $d_0(T) \notin \Gamma_0 \otimes \mathbb{Q}$ by part 1. If $\nu(T) \notin p\Gamma_0$, then (E2) with $b = 0$ shows that $d_0(T)$ is attained, and (E1) gives $d_0(T) \in \Gamma_0$, which is false. So $\nu(T) \in p\Gamma_0$. By Lemma 6.22.2, $g \parallel T$, so there is $c_1 \in \mathbb{F}_0^\times$ with $d_0(g - c_1^pT) > d_0(g)$. By Proposition 6.27.1, part 2, (NF) holds at $s$ if and only if it holds at $g + xy^p$. Proposition 6.30.8 with $g_1 = T$, $c = c_1$, $g'_1 = x$ and $c' = 1$ gives the claim with $u = c_1^{-1}y$.

(4) If (NF) holds at $g$, then (I) holds at $g$ by part 1, and Corollary 6.30.6 gives a member $T$ with $g \parallel T$, so $T \parallel g$. Lemma 6.26.4 gives a system $(T, X)$. Conversely, if $T \parallel g$ for a member $T$, then $g \parallel T$, which is (DIR) at $g$, and Corollary 6.27.2, part 1, gives (NF) at $g$. $\square$

The case where $d_0(g)$ is attained is the same after the change $y \mapsto y^{-1}$ of Theorem 6.30.9, part 2. By Lemma 6.30.1, part 4, the two coefficients are not both attained.

**Theorem 6.30.16 (the lattice criterion).** Let $s$, $x$ and $(T, X)$ be as in Theorem 6.30.15, part 3, and assume $\nu(x) \in \Lambda(X) + p\Gamma_0$. Then (NF) holds at $s$. More precisely, there are $n_0 \in \{0, \dots, p - 1\}^{m_0}$ and $v \in \mathbb{F}_0^\times y$ such that (NF) at $s$ is (NF) at $\sigma_0 = T + X^{n_0}v^p$, and $(\sigma_0, X, v)$ is a system of $\mathbb{F}$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Theorem 6.30.15, Proposition 6.16.19, part 3, Proposition 6.16.4, part 1, Proposition 6.27.1, part 1, and (R), with their status.

This statement is not in Lean.

*Proof.* Let $u = cy$ be as in Theorem 6.30.15, part 3, so that $\nu(x) + p\nu(u) = d_0(x) + p\nu(u) = d_0(T)$ by the tie. Write $\nu(x) = n \cdot \nu(X) + p\nu(e)$ with $n \in \mathbb{Z}^{m_0}$ and $e \in \mathbb{F}_0^\times$. The element $x/(X^ne^p)$ has the value $0$, and the residue field is $k$, so $x = \rho X^ne^p(1 + \sigma)$ with $\rho \in k^\times$ and $\nu(\sigma) > 0$. Write $n = n_0 + pq$ with $n_0 \in \{0, \dots, p - 1\}^{m_0}$ and $q \in \mathbb{Z}^{m_0}$, and put $v = \rho^{1/p}X^qeu$, which is possible since $k$ is perfect. By Proposition 6.16.19, part 3, $\mathbb{F} = \mathbb{F}_0\langle v\rangle$. Now $xu^p = X^{n_0}v^p + X^{n_0}v^p\sigma$. The second term has a distance to $\mathbb{F}^p$ of at least its value $\nu(x) + p\nu(u) + \nu(\sigma) = d_0(T) + \nu(\sigma) > d(T + xu^p)$. By Proposition 6.27.1, part 1, (NF) at $T + xu^p$ is (NF) at $\sigma_0 = T + X^{n_0}v^p$. With Theorem 6.30.15, part 3, this is (NF) at $s$. By Proposition 6.16.4, part 1, for the coordinate $v$, $(T, X, v)$ is a system of $\mathbb{F}$. Since $k(\sigma_0, X, v) = k(T, X, v)$, the family $(\sigma_0, X, v)$ is a system by (R). It has the member $\sigma_0 \in \mathbb{F}^p(\sigma_0)$. $\square$

Only $\Lambda(X)$ modulo $p\Gamma_0$ matters here. Two fields where Theorem 6.30.16 applies are these. Over the field $\mathbb{F}_2$ of Example 6.26.11 with the system $(\tau, x_1, x_2)$ we have $\Lambda(x_1, x_2) = \Gamma_2$, so (NF) holds at each pure tie $g + g'y^p$ over $\mathbb{F}_2$ with $g \parallel \tau$ and $d_2(g')$ attained. For $g = \tau$ and $g' = x_1$ this is Corollary 6.29.14. Over the field of Lemma 6.30.1, part 5, with the system $(u, x)$, we have $\Lambda(x) = \mathbb{Z}$ and $\Gamma_0 = \mathbb{Z} + p\Gamma_0$, so (NF) holds at each pure tie $g + g'y^p$ with $g \parallel u$ and $d_0(g')$ attained. An example is $u + xy^p$ with $w = (\alpha - 1)/p$. At this element (NF) is also direct: $k(u + xy^p, x, y) = k(u, x, y)$, so $(u + xy^p, x, y)$ is a system of $\mathbb{F}$ by Proposition 6.16.4, part 1, and (R). So this example is not a new case of (NF).

**Corollary 6.30.17 (rational rank one).** Let $m_0 = 1$, let $s$ be as in Theorem 6.30.15, and let $(T, X)$ be a system of $\mathbb{F}_0$ with $T \parallel g$ and $\nu(X) \notin p\Gamma_0$. Then (NF) holds at $s$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Theorem 6.30.16, with its status.

This statement is not in Lean.

*Proof.* The group $\Gamma_0$ is torsion free of rational rank one. For $\gamma, \gamma' \in \Gamma_0 \setminus \{0\}$ there are coprime integers $a, a'$ with $a\gamma = a'\gamma'$, and one of them, say $a$, is prime to $p$. Then the class of $\gamma$ in $\Gamma_0/p\Gamma_0$ is a multiple of the class of $\gamma'$. So $\Gamma_0/p\Gamma_0$ has the dimension at most $1$ over $\mathbb{F}_p$, and the class of $\nu(X) \notin p\Gamma_0$ spans it. So $\nu(x) \in \mathbb{Z}\nu(X) + p\Gamma_0 = \Lambda(X) + p\Gamma_0$, and Theorem 6.30.16 applies. $\square$

By Theorem 6.30.15, part 3, each system $(T, X)$ with $T \parallel g$ has $\nu(T) \in p\Gamma_0$, so for $m_0 = 1$ the condition on $\nu(X)$ is the only condition on the values of the system. The field of Lemma 6.30.1, part 5, with the system $(u, x)$ and $\nu(x) = 1 \notin p\Gamma_0$, is an example. The case where each such system has $\nu(X) \in p\Gamma_0$ is Problem 6.30.31.

**Theorem 6.30.18 (the criterion of the algebraic elements).** Let $s$, $x$ and $(T, X)$ be as in Theorem 6.30.15, part 3. Let $\vartheta_T = \sup\nu(T - \omega)$, where $\omega$ runs over the elements algebraic over $k(X)$, as in Remark 6.21.3 with $j = 0$. By Remark 6.21.3, part 2, $d_0(T) \le \vartheta_T$. Assume $\vartheta_T = d_0(T)$. Then (NF) holds at $s$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Theorem 6.30.15, Remark 6.21.3, Lemma 6.21.1, (V1), Proposition 6.16.4, part 1, and Proposition 6.27.1, part 1, with their status.

This statement is not in Lean.

*Proof.* Let $u = cy$ be as in Theorem 6.30.15, part 3. Let $\omega$ be algebraic over $k(X)$. Then $T - \omega \ne 0$ is algebraic over $\mathbb{F}_0$, so it lies in a finite extension of $\mathbb{F}_0$, and by (V1) the ramification index of this extension is finite. So $\nu(T - \omega) \in \Gamma_0 \otimes \mathbb{Q}$. By Theorem 6.30.15, part 3, $d_0(T) \notin \Gamma_0 \otimes \mathbb{Q}$, so $\nu(T - \omega) \ne d_0(T)$, and $\nu(T - \omega) < \vartheta_T = d_0(T)$. Since $k(T, X)$ is dense in $\mathbb{F}_0$, there is $R \in k(T, X)$ with $\nu(x - R) > \nu(x)$, so $\nu(R) = \nu(x)$. The element $(x - R)u^p$ has a distance to $\mathbb{F}^p$ of at least $\nu(x - R) + p\nu(u) > \nu(x) + p\nu(u) = d_0(T) = d(T + xu^p)$. By Proposition 6.27.1, part 1, (NF) at $T + xu^p$ is (NF) at $\sigma_0 = T + R(T, X)u^p$. By Proposition 6.16.4, part 1, $(T, X, u)$ is a system of $\mathbb{F}$. Apply Lemma 6.21.1 in $\mathbb{F}$ to this system with $j = 0$, $K_0 = k(X, u)$ and $H(U) = R(U, X)u^p \in K_0(U)$. The zeros and poles of $H$ are the zeros and poles of $R(U, X)$, and they are algebraic over $k(X)$. They are finitely many, so $c_H < d_0(T)$. Also $h = H(T) = R(T, X)u^p$ has $\nu(h) = \nu(x) + p\nu(u) = d_0(T) > c_H$. Since $j = 0$, there is no other hypothesis. So $(\sigma_0, X, u)$ is a system of $\mathbb{F}$, and (NF) holds at $\sigma_0$, so at $s$ by Theorem 6.30.15, part 3. $\square$

In the field of Lemma 6.30.1, part 5, we have $\vartheta_u = \alpha$ by Proposition 6.19.28, part 1, and $d_0(u) = \alpha$, so Theorem 6.30.18 applies with $T = u$. In this example, and in each example that we know, Theorem 6.30.16 also applies.

Over the bases of Corollary 6.21.20 and of the other families of Section 6.20, Theorems 6.30.15 to 6.30.18 do not apply, since $\Gamma_0 = p\Gamma_0$ and no distance is attained. Over the fields of Theorem 6.22.18 no element has a tie, because each distance lies in $\Gamma$ (Theorem 6.22.18, part 2), and a tie needs a distance of a coefficient outside $\Gamma_0 \otimes \mathbb{Q}$ (Proposition 6.16.18, part 3). Over the fields of kind (NA) of Section 6.23 each distance is attained (Theorem 6.23.18, part 3), so no element has a tie, by Proposition 6.16.18, part 4.

### The tame ascent

**Setting C.** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, with the value group $\Gamma$. Let $g \in \mathbb{F}$ and $X' = (X'_1, \dots, X'_m)$ in $\mathbb{F}$ be such that $(g, X')$ is a $p$-basis of $\mathbb{F}$ and $\nu(X'_1), \dots, \nu(X'_m)$ are linearly independent over $\mathbb{Q}$. Let $\mathbb{F}'$ be the closure of $k(g, X')$ in $\mathbb{F}$, with the value group $\Gamma'$, and put $\Lambda = \bigoplus_i\mathbb{Z}\nu(X'_i) \subseteq \Gamma'$.

**Proposition 6.30.19 (the closure of $k(g, X')$).** In Setting C:

1. The elements $g, X'_1, \dots, X'_m$ are algebraically independent over $k$.
2. $\mathbb{F}'$ is a rational complete field of rational rank $m$ of the analytic regime, with the system $(g, X')$.
3. $\mathbb{F} = \mathbb{F}^p\mathbb{F}'$, and $\Gamma/\Gamma'$ and $\Gamma/\Lambda$ are torsion groups.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 3.55.5, Definition 6.11.7, (P1) and (V1), with their status.

This statement is not in Lean.

*Proof.* (1) Put $K_0 = k(g, X')$. Since $k$ is perfect, $K_0^p = k(g^p, X'^p)$, and $K_0 = K_0^p(g, X')$. A linear relation over $K_0^p$ among the monomials $g^iX'^j$ with exponents less than $p$ is a linear relation over $\mathbb{F}^p$, so it is trivial, because $(g, X')$ is a $p$-basis of $\mathbb{F}$. So $[K_0 : K_0^p] = p^{m+1}$. By Lemma 3.55.5, a field that is finitely generated over the perfect field $k$ with the transcendence degree $n$ has $[K_0 : K_0^p] = p^n$. So $n = m + 1$, and the $m + 1$ generators are algebraically independent.

(2) $\mathbb{F}'$ is closed in the complete field $\mathbb{F}$, so it is complete. The valuation has rank one and is trivial on $k$, and the residue field lies between $k$ and $k$. The group $\Gamma'$ lies in $\Gamma$ and contains the independent values $\nu(X')$, so it has the rational rank $m$. The field $k(g, X')$ is dense in $\mathbb{F}'$. With part 1, Definition 6.11.7 shows that $(g, X')$ is a system of $\mathbb{F}'$. By (P1) and (V1), $\mathbb{F}'^p(g, X')$ is a finite extension of the complete field $\mathbb{F}'^p$, so it is complete and closed in $\mathbb{F}'$. It contains $k(g, X')$, so it is $\mathbb{F}'$. So $[\mathbb{F}' : \mathbb{F}'^p] \le p^{m+1}$. Equality holds, because $(g, X')$ is $p$-independent over $\mathbb{F}^p \supseteq \mathbb{F}'^p$.

(3) The field $\mathbb{F}^p\mathbb{F}'$ contains $\mathbb{F}^p(g, X') = \mathbb{F}$. The groups $\Gamma$, $\Gamma'$ and $\Lambda$ have the rational rank $m$. $\square$

By MacLane's criterion, $\mathbb{F} | \mathbb{F}'$ is separable: the $p$-basis $(g, X')$ of $\mathbb{F}'$ stays $p$-independent in $\mathbb{F}$. We do not know whether $\mathbb{F} | \mathbb{F}'$ is always algebraic (Problem 6.30.28). For $X' = X$ of a fixed system $(T, X)$ and $g$ as in Proposition 6.27.8, this is the field $E$ of Proposition 6.27.8, part 6, and Problem 6.27.15 asks a related question in the case $\mathbb{F}' \ne \mathbb{F}$ there. The question whether $\mathbb{F}^p(g)$ contains a member of a system of $\mathbb{F}$ is about the step from $\mathbb{F}'$ to $\mathbb{F}$ only, since $g$ is a member of a system of $\mathbb{F}'$.

**Theorem 6.30.20 (the tame ascent).** In Setting C, assume that $\mathbb{F} | \mathbb{F}'$ is finite of a degree prime to $p$. Then there are $\eta_1, \dots, \eta_m \in \mathbb{F}$ such that $(g, \eta)$ is a system of $\mathbb{F}$. So $g$ is a member of a system of $\mathbb{F}$, and (NF) holds at each $s \in \mathbb{F} \setminus \mathbb{F}^p$ with $\mathbb{F}^p(s) = \mathbb{F}^p(g)$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Proposition 6.30.19, Lemma 6.29.1, Step 1 of the proof of Lemma 6.29.2, Definition 6.11.7, (V1), (V2) and (V3), with their status.

This statement is not in Lean.

*Proof.* Step 1 (the degree). The field $\mathbb{F}'$ is complete, so it is henselian by (V2). Both residue fields are $k$, so $f(\mathbb{F} | \mathbb{F}') = 1$. By (V3), $[\mathbb{F} : \mathbb{F}'] = p^\delta e(\mathbb{F} | \mathbb{F}')$. The degree is prime to $p$, so $\delta = 0$, and $N = (\Gamma : \Gamma') = [\mathbb{F} : \mathbb{F}']$ is prime to $p$.

Step 2 (a lattice). Let $\gamma \in \Gamma$. By Proposition 6.30.19, part 3, there is $E \ge 1$ with $E\gamma \in \Lambda$. Write $E = p^an$ with $p \nmid n$. Since $p \nmid N$, there is an integer $q \ge 1$ with $qp^a \equiv 1$ modulo $N$. Put $\gamma' = qp^a\gamma$. Then $\gamma - \gamma' \in N\Gamma \subseteq \Gamma'$, because $N$ kills $\Gamma/\Gamma'$, and $n\gamma' = qE\gamma \in \Lambda$. So each class of $\Gamma/\Gamma'$ contains an element $\lambda$ with $n_\lambda\lambda \in \Lambda$ for an integer $n_\lambda \ge 1$ prime to $p$. Choose such elements $\lambda_1, \dots, \lambda_N$ for the $N$ classes, and put $\Lambda_1 = \Lambda + \sum_i\mathbb{Z}\lambda_i$. Then $\Gamma = \Gamma' + \Lambda_1$. The group $\Lambda_1/\Lambda$ is a quotient of $\bigoplus_i\mathbb{Z}/n_{\lambda_i}\mathbb{Z}$, so it is finite of an order $N_1$ prime to $p$. So $N_1\Lambda_1 \subseteq \Lambda$, and as in Step 1 of the proof of Lemma 6.29.2, $\Lambda_1$ is free of rank $m$, with a basis $\mu_1, \dots, \mu_m$ that is linearly independent over $\mathbb{Q}$.

Step 3 (the roots). For each $j$ we have $N_1\mu_j \in \Lambda$, so $N_1\mu_j = \nu(X'^{c_j})$ with $c_j \in \mathbb{Z}^m$. Since $\mu_j \in \Gamma$, $\nu(X'^{c_j}) \in N_1\Gamma$. Lemma 6.29.1, part 1, in $\mathbb{F}$ gives $\eta_j \in \mathbb{F}$ with $\eta_j^{N_1} = X'^{c_j}$ and $\nu(\eta_j) = \mu_j$. Let $1 \le l \le m$, write $\nu(X'_l) = \sum_ja_{lj}\mu_j$ with $a_{lj} \in \mathbb{Z}$, and put $\pi_l = \prod_j\eta_j^{a_{lj}}$. Then $\pi_l^{N_1} = X'^{e_l}$ with $e_l = \sum_ja_{lj}c_j$, and $\nu(X'^{e_l}) = N_1\nu(X'_l)$. Since the values $\nu(X'_i)$ are linearly independent over $\mathbb{Q}$, $e_l$ is $N_1$ times the $l$-th unit vector, so $\pi_l^{N_1} = X_l'^{N_1}$. By Lemma 6.29.1, part 2, $\pi_l/X'_l \in k^\times$. So $X'_l \in k(\eta)$.

Step 4 (density). Let $\mathbb{F}''$ be the closure of $k(g, \eta)$ in $\mathbb{F}$. It contains $k(g, X')$, so $\mathbb{F}' \subseteq \mathbb{F}'' \subseteq \mathbb{F}$. Its value group contains $\Gamma'$ and $\Lambda_1$, so it is $\Gamma$. By (V1), $[\mathbb{F}'' : \mathbb{F}'] \ge e(\mathbb{F}'' | \mathbb{F}') = (\Gamma : \Gamma') = N = [\mathbb{F} : \mathbb{F}']$. So $\mathbb{F}'' = \mathbb{F}$, and $k(g, \eta)$ is dense in $\mathbb{F}$.

Step 5 (the system). Each $\eta_j$ is a root of $t^{N_1} - X'^{c_j}$, so it is algebraic over $k(X')$, and $X' \subseteq k(\eta)$ by Step 3. So $k(g, \eta)$ is algebraic over $k(g, X')$, and it has the transcendence degree $m + 1$ by Proposition 6.30.19, part 1. It is generated by $m + 1$ elements, so they are algebraically independent over $k$. The values $\nu(\eta_j) = \mu_j$ are linearly independent over $\mathbb{Q}$. By Definition 6.11.7, $(g, \eta)$ is a system of $\mathbb{F}$. If $\mathbb{F}^p(s) = \mathbb{F}^p(g)$, then the member $g$ lies in $\mathbb{F}^p(s)$. $\square$

**Corollary 6.30.21 (a criterion for members).** Let $\mathbb{F}$ be a rational complete field of the analytic regime, and let $g \in \mathbb{F} \setminus \mathbb{F}^p$. Then $g$ is a member of a system of $\mathbb{F}$ if and only if there is $X'$ as in Setting C for which $\mathbb{F} | \mathbb{F}'$ is finite of a degree prime to $p$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.26.4, Lemma 6.11.9, part 1, and Theorem 6.30.20, with their status.

This statement is not in Lean.

*Proof.* If $g$ is a member, then Lemma 6.26.4 gives a system $(g, X')$. By Lemma 6.11.9, part 1, it is a $p$-basis, and $\mathbb{F}' = \mathbb{F}$, since $k(g, X')$ is dense. The converse is Theorem 6.30.20. $\square$

Two fields where Theorem 6.30.20 applies are these. First, let $\mathbb{F}$ be a rational complete field of the analytic regime with a system $(T, X)$, let $N \ge 1$ with $p \nmid N$, and put $g = T^N$. Choose integers $a, b$ with $aN + bp = 1$. Then $T = (T^N)^a(T^b)^p \in \mathbb{F}^p(g)$, so $\mathbb{F}^p(g, X) = \mathbb{F}^p(T, X) = \mathbb{F}$, and $(g, X)$ is a $p$-basis. So Setting C holds with $X' = X$. The field $\mathbb{F}'(T)$ is finite over $\mathbb{F}'$, since $T^N = g$, so it is complete and closed by (V1). It contains $k(T, X)$, so $\mathbb{F} = \mathbb{F}'(T)$. The field $\mathbb{F}'$ contains the $N$-th roots of unity, which lie in $k$, so $\mathbb{F} | \mathbb{F}'$ is a Kummer extension, and its degree divides $N$. By Theorem 6.30.20, $T^N$ is a member of a system of $\mathbb{F}$. Here (NF) at $T^N$ was clear before, since $T \in \mathbb{F}^p(T^N)$. Second, let $\mathbb{F}_0$ be a base of Corollary 6.21.20, with the system $(t, x)$, $\Gamma_0 = \mathbb{Z}[1/p]$ and $\nu(x) = 1$, and let $g = t^N$ with $p \nmid N$. By the first example, $[\mathbb{F}_0 : \mathbb{F}'_0]$ is prime to $p$, and by Step 1 of the proof of Theorem 6.30.20 it is $(\Gamma_0 : \Gamma'_0)$. This group index is the order of a quotient of $\Gamma_0/\mathbb{Z} = \mathbb{Z}[1/p]/\mathbb{Z}$, whose elements have orders that are powers of $p$. So $\Gamma'_0 = \Gamma_0$, $\mathbb{F}'_0 = \mathbb{F}_0$, and $(t^N, x)$ is itself a system of $\mathbb{F}_0$.

The second example is typical. In Setting C the index $(\Gamma : \Gamma')$ is the order of a quotient of $\Gamma/\Lambda$, and by Step 1 of the proof of Theorem 6.30.20 it is the degree when the degree is prime to $p$. For the systems of these families of the chapter, the group $\Gamma/\Lambda$ is divisible or its elements have orders that are powers of $p$: it is $\mathbb{Z}[1/\ell]/\mathbb{Z}$, which is divisible, for the fields of Proposition 6.19.28 with the system $(u, x)$; it is $\mathbb{Z}[1/p]/\mathbb{Z}$ for the bases of Corollary 6.21.20 with the system $(t, x)$, also after spectator coordinates, which add the same free summand to $\Gamma$ and to $\Lambda$; and it is $0$ for the field $\mathbb{F}_2$ of Example 6.26.11 with the system $(\tau, x_1, x_2)$. We did not check the other families of the chapter. A finite quotient of a divisible group is $0$, and a quotient of order prime to $p$ of a group whose elements have orders that are powers of $p$ is $0$. So, with $X'$ from such a system, the hypothesis of Theorem 6.30.20 forces $\mathbb{F}' = \mathbb{F}$, and $(g, X')$ was a system already. The theorem gives new members, such as $T^N$, but we know no element at which it gives (NF) and at which (NF) was not known before.

**Proposition 6.30.22 (an obstruction).** In Setting C, assume that $\mathbb{F} | \mathbb{F}'$ is algebraic of infinite degree. Then $g$ is not a member of any system of $\mathbb{F}$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.26.4 and (V1), with their status.

This statement is not in Lean.

*Proof.* Assume that $g$ is a member. Lemma 6.26.4 gives a system $(g, \eta)$ of $\mathbb{F}$. Each $\eta_j$ is algebraic over $\mathbb{F}'$, so $\mathbb{F}'(\eta)$ is finite over $\mathbb{F}'$, and by (V1) it is complete and closed in $\mathbb{F}$. It contains the dense field $k(g, \eta)$, so it is $\mathbb{F}$. So $[\mathbb{F} : \mathbb{F}']$ is finite, which is false. $\square$

Proposition 6.30.22 does not exclude (NF) at $g$, because (NF) can come from another element of $\mathbb{F}^p(g)$. We know no field and no $g$ for which its hypothesis holds.

The proof of Theorem 6.30.20 fails in two separate ways when $p$ divides the degree. If $p$ divides $e(\mathbb{F} | \mathbb{F}')$, Lemma 6.29.1 gives no roots of order $p$: a unit with the residue $\lambda$ is a $p$-th power only up to a factor $1 + \varepsilon$ with $\nu(\varepsilon) > 0$, and $1 + \varepsilon$ need not be a $p$-th power. So Step 3 cannot put $X'$ into $k(\eta)$. If $\delta \ge 1$ in (V3), then Step 4 gives only $[\mathbb{F}'' : \mathbb{F}'] \ge e(\mathbb{F} | \mathbb{F}')$, which is less than $[\mathbb{F} : \mathbb{F}']$. A defect is natural here: in the analytic regime $\mathbb{F} | \mathbb{F}^p$ always has a defect, because $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$, while $(\Gamma : p\Gamma) \le p^m$, because $\Gamma$ is a torsion free group of rational rank $m$, and the residue fields agree. We do not know whether the case where $p$ divides $e(\mathbb{F} | \mathbb{F}')$ occurs in Setting C (Problem 6.30.29).

**Proposition 6.30.23 ((NF) by one monomial).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. These conditions are equivalent.

1. (NF) holds at $s$.
2. There are a regular local ring $R$ of dimension $m + 1$ as in Lemma 6.26.18, a regular system of parameters $z = (z_0, \dots, z_m)$ of $R$ whose values span a $\mathbb{Q}$-space of dimension $m$, $c \in \mathbb{F}^\times$, $u \in R^\times$ and $v \in \mathbb{Z}^{m+1} \setminus p\mathbb{Z}^{m+1}$ with $c^puz^v \in \mathbb{F}^p(s)$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.26.4, Lemma 6.26.18, Proposition 6.26.20, (R) and (P5), with their status.

This statement is not in Lean.

*Proof.* Condition 2 gives condition 1 by Proposition 6.26.20. Conversely let $Y_0 \in \mathbb{F}^p(s)$ be a member. Lemma 6.26.4 gives a system $(Y_0, X')$. Replace each $X'_i$ by $X_i'^{\pm 1}$ so that its value is positive. The value is not $0$, since the values of $X'$ are linearly independent. Put $Z_0 = Y_0$ if $\nu(Y_0) > 0$, $Z_0 = Y_0^{-1}$ if $\nu(Y_0) < 0$, and $Z_0 = Y_0 - \lambda$ if $\nu(Y_0) = 0$, where $\lambda \in k^\times$ is the residue of $Y_0$. Then $\nu(Z_0) > 0$, and the field generated over $k$ does not change, so $(Z_0, X')$ is a system by (R). Since $Z_0 \in \mathbb{F}^p(Y_0) \setminus \mathbb{F}^p$ and $\mathbb{F}^p(Y_0) = \mathbb{F}^p(s)$, (P5) gives $Z_0 \in \mathbb{F}^p(s)$. Let $R$ be the localization of $k[Z_0, X']$ at the ideal generated by $Z_0, X'_1, \dots, X'_m$. It is a regular local ring of dimension $m + 1$ with the residue field $k$. All generators have positive values, so $\nu \ge 0$ on $R$ and $\nu > 0$ on the maximal ideal. Its field of fractions $k(Z_0, X')$ is dense in $\mathbb{F}$, and the values of the parameters span $\Gamma \otimes \mathbb{Q}$, of dimension $m$. Take $c = 1$, $u = 1$ and $v = (1, 0, \dots, 0)$. $\square$

**Corollary 6.30.24 (a constraint at the elements of immediate type).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have immediate type, and let $R$, $z$, $c$, $u$ and $v$ be as in Proposition 6.30.23, part 2. Then $\langle v, \nu(z)\rangle = \sum_iv_i\nu(z_i) \in p\Gamma$. So the classes of $\nu(z_0), \dots, \nu(z_m)$ in the $\mathbb{F}_p$-space $\Gamma/p\Gamma$ satisfy the relation with the coefficients $v$ modulo $p$, and this relation is not zero.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Proposition 6.26.20, Proposition 6.30.2, part 5, and (E2), with their status.

This statement is not in Lean.

*Proof.* Put $h = c^puz^v$. Then $h \in \mathbb{F}^p(s)$, and $h \notin \mathbb{F}^p$ by Proposition 6.26.20. By Proposition 6.30.2, part 5, $h$ has immediate type. If $\nu(h) \notin p\Gamma$, then (E2) with $b = 0$ shows that $d(h)$ is attained, which is false. So $\nu(h) \in p\Gamma$. Since $\nu \ge 0$ on $R$ and $u^{-1} \in R$, we have $\nu(u) = 0$. So $\nu(h) = p\nu(c) + \langle v, \nu(z)\rangle$, and $\langle v, \nu(z)\rangle \in p\Gamma$. $\square$

The content of Corollary 6.30.24 is the relation $v$ modulo $p$, and not the dependence. Since $\Gamma$ is torsion free of rational rank $m$, the $m + 1$ values $\nu(z_i)$ always satisfy a relation with integer coefficients that are not all divisible by $p$: take any relation that is not trivial, and divide it by $p$ as long as all coefficients are divisible by $p$. So their classes in $\Gamma/p\Gamma$ are always linearly dependent over $\mathbb{F}_p$. In a field with $\Gamma = p\Gamma$, such as the fields of Theorem 6.22.18, the conclusion holds for each $s$, since each value lies in $p\Gamma$.

### Ties with three or more terms

**Proposition 6.30.25 (what a tie with three or more terms needs).** Let $J$ be finite, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with $|A(s)| \ge 3$. Then there are $pb \ne pb'$ in $A(s)$ with $d_0(g_{pb}) \notin \Gamma_0 \otimes \mathbb{Q}$, $d_0(g_{pb'}) \notin \Gamma_0 \otimes \mathbb{Q}$ and $d_0(g_{pb}) - d_0(g_{pb'}) \notin \Gamma_0 \otimes \mathbb{Q}$. So the distances of $\mathbb{F}_0$ meet at least two cosets of $\Gamma_0 \otimes \mathbb{Q}$ in $\mathbb{R}$ that are different from $\Gamma_0 \otimes \mathbb{Q}$.

Status: a result of this project; it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.30.1, with its status.

This statement is not in Lean.

*Proof.* If the tie is mixed, then by Lemma 6.30.1, part 1, at most one index of $A(s)$ lies outside $p\mathbb{Z}^J$, so at least two indices $pb \ne pb'$ lie in $p\mathbb{Z}^J$, and by part 2 their distances lie outside $\Gamma_0 \otimes \mathbb{Q}$. If the tie is pure, then by Lemma 6.30.1, part 4, at most one of the at least three distances $d_0(g_{pb})$ with $pb \in A(s)$ lies in $\Gamma_0 \otimes \mathbb{Q}$, so at least two lie outside. In both cases $d_0(g_{pb}) - d_0(g_{pb'}) = p(b' - b) \cdot w \notin \Gamma_0 \otimes \mathbb{Q}$, as in the proof of Lemma 6.30.1, part 4. $\square$

We know no example of a tie with three or more terms. For the bases of the chapter, Proposition 6.30.25 gives the following.

- For the fields of Theorem 6.22.18 each distance lies in $\Gamma$ (part 2 of that theorem), so no coset outside $\Gamma \otimes \mathbb{Q}$ is met.
- For the fields of kind (NA) of Section 6.23 each distance is attained (Theorem 6.23.18, part 3), so it lies in $\Gamma$ by (E1).
- For the fields of kind (A) of Section 6.23 over the toric base, Theorem 6.23.15 gives each distance as $\nu(s^\circ)$ or $\nu(\partial_Ts) + \rho_\infty$, so the distances meet at most one coset outside $\Gamma \otimes \mathbb{Q}$. The field $\mathbb{F}_2$ of Example 6.26.11 is of this kind, and over it only ties with two terms occur.
- For the base field of Section 6.19, $D_0 = \Gamma_0$ (Corollary 6.19.21), and there is no tie (Corollary 6.19.24, part 1).
- For the fields of Proposition 6.19.28 the distances lie in $\Gamma_0$ and in at most one other coset of $\Gamma_0$ (Proposition 6.19.28, part 5).
- For the bases of Section 6.20, Corollary 6.20.16, part 1, puts the distances in $(\alpha + \Gamma_0) \cup (d_0(x) + \Gamma_0)$, and we do not know $d_0(x)$ in general. For the bases of Corollary 6.21.20, $d_0(x) = p/(p - 1) \in \mathbb{Q}$, so one coset outside $\mathbb{Q}$ is met. Remark 6.21.19 states that we know no base with (B1), (B2) and (B3) with a tie of three terms on one line.
- For the bases of Sections 6.24 and 6.25 we know no base with a tie of three terms. For the ties whose vectors are linearly independent, Proposition 6.25.13 shows that such a tie needs (N2), and we know no base with (B1), (B2), (B3$^\circ$) and (N2) (the text after Proposition 6.25.13).
- Over the fields of Theorem 6.28.4 there is no tie (Proposition 6.28.7).
- Let $\mathbb{F}_0 = \mathbb{F}_{00}\langle y'\rangle$ be itself a field with spectator coordinates over a base $\mathbb{F}_{00}$ with the value group $\Gamma_{00}$. Each distance of $\mathbb{F}_0$ is a number $e_a$, which is $\nu(g_a) + a \cdot w' \in \Gamma_0$ or $d_{00}(g_a) + a \cdot w'$, and $a \cdot w' \in \Gamma_0 \otimes \mathbb{Q}$. So each coset of $\Gamma_0 \otimes \mathbb{Q}$ outside $\Gamma_0 \otimes \mathbb{Q}$ that the distances of $\mathbb{F}_0$ meet contains a distance of $\mathbb{F}_{00}$ outside $\Gamma_{00} \otimes \mathbb{Q}$, and the number of these cosets does not grow.

So over no base of the chapter do we know a tie with three or more terms, and we do not know whether such a tie exists (Problem 6.30.30). Remark 6.29.15 bounds the number of terms of a pure tie by $m_0 + 1$.

### Problems

**Problem 6.30.26 (the two-member question).** Let $\mathbb{F}_0$ satisfy (NF), and let $s = g + g'y^p$ be a pure tie whose two coefficients have distances that are not attained. Decide whether (Q) holds at $(g, g')$. Decide whether (NF) at $s$ gives (Q) at $(g, g')$. Decide whether (NF) holds at $s$ when (Q) does not hold. By Theorem 6.30.9, part 3, the last question is the question for $T + T'u^p$ with members $T$, $T'$ of two systems that cannot be taken equal. Problems 6.29.18 and 6.29.23 contain these questions, and Problem 6.29.24 asks the same for vectors that are not part of a basis.

Status: open.

This statement is not in Lean.

**Problem 6.30.27 (the negative question).** Decide whether there is a rational complete field of the analytic regime that has elements of immediate type and no system with a member of immediate type. By Proposition 6.30.4, part 6, such a field does not satisfy (NF).

Status: open.

This statement is not in Lean.

**Problem 6.30.28 (the closure of $k(g, X')$).** In Setting C, decide whether $\mathbb{F} | \mathbb{F}'$ is always algebraic.

Status: open.

This statement is not in Lean.

**Problem 6.30.29 (the wild ascent).** In Setting C, let $\mathbb{F} | \mathbb{F}'$ be finite of a degree divisible by $p$. Decide whether $g$ is a member of a system of $\mathbb{F}$. Decide whether there is a field in Setting C for which $p$ divides $e(\mathbb{F} | \mathbb{F}')$. In the case of a defect, a method would need a family $\eta$ with independent values whose closure contains $\mathbb{F}'$ and a limit of a pseudo Cauchy sequence of algebraic type over $\mathbb{F}'$ without a limit in $\mathbb{F}'$, in the sense of [Kap42].

Status: open.

This statement is not in Lean.

**Problem 6.30.30 (ties with three or more terms).** Decide whether there is a base $\mathbb{F}_0$ and an element of $\mathbb{F}_0\langle y\rangle$ with a tie with three or more terms. By Proposition 6.30.25, the distances of such a base meet two cosets of $\Gamma_0 \otimes \mathbb{Q}$ other than $\Gamma_0 \otimes \mathbb{Q}$.

Status: open.

This statement is not in Lean.

**Problem 6.30.31 (the attained case with values in $p\Gamma_0$).** Let $m_0 = 1$, and let $s = g + g'y^p$ be a pure tie with $d_0(g')$ attained and (NF) at $g$. Assume that each system $(T, X)$ of $\mathbb{F}_0$ with $T \parallel g$ has $\nu(X) \in p\Gamma_0$ and $\vartheta_T > d_0(T)$. Decide whether (NF) holds at $s$.

Status: open.

This statement is not in Lean.

**Problem 6.30.32 (the types in two families).** In the field of Proposition 6.19.28 with infinitely many $r_i \notin p\Gamma_0$, decide whether there are elements of immediate type, and whether there is a system with a member of immediate type. In the fields of Theorem 6.28.4, decide the types of the members $x_1$ and $T$.

Status: open.

This statement is not in Lean.

### What this section does not prove

- It does not decide Problem 6.29.18 or part 2 of Problem 6.27.14. For a pure tie whose coefficients have distances that are not attained, it reduces (NF) to (Q) and proves (Q) only for the bases of Theorem 6.30.13. For an attained coefficient it proves (NF) only under the hypotheses of Theorems 6.30.16 and 6.30.18 and Corollary 6.30.17.
- It does not decide Problems 6.29.22, 6.29.23 and 6.29.24, part 3 of Problem 6.27.14, or Problem 6.27.12. Theorem 6.30.20 changes $X'$, so it does not decide Problem 6.27.15, which fixes $X$.
- It proves no case of (UP) for a general field of rational rank $m \ge 3$, and it does not decide Problems 6.11.13, 6.26.27, 6.26.28 and 6.26.30.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in any new case. Resolution of singularities in characteristic $p$ in dimension $4$ or more is not solved.
- It does not show that $\mathbb{F} | \mathbb{F}'$ is algebraic in Setting C, and it does not treat the wild case or the case with a defect of Theorem 6.30.20.
- It does not show that ties with three or more terms exist, and it does not show that they do not exist.
- It does not decide the negative question of Problem 6.30.27.

### Status

- The numbered statements of this section, except the problems, are results of this project, with two exceptions: parts 1, 2 and 6 of Lemma 6.30.1 and the first two claims of Theorem 6.30.12 are consequences of statements of other sections, as their status paragraphs say. The results of this project are new in this text. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found in a proof. The check found faults in the text between the statements, and they are repaired. The sentence on the reduction of a pure tie with two terms to the form $g + g'y^p$ now names the condition on the vector. The last sentence of Example 6.30.7 now assumes that $L^2$ is closed. The texts after Theorem 6.30.13, Proposition 6.30.14 and Theorem 6.30.16 now say which cases were known before. The citations of Proposition 6.25.13 and Problem 6.27.15 are corrected. No outside expert has read the results, and they are not in a journal. The problems are open.
- (I) is a hypothesis of Lemma 6.30.5, Corollary 6.30.6 and Theorem 6.30.9, and Example 6.30.7 shows that Lemma 6.30.5 needs it. (Q) is a hypothesis of Theorem 6.30.12. The condition $\Gamma_0 = p\Gamma_0$ is a hypothesis of Theorem 6.30.13, Proposition 6.30.14 and Proposition 6.30.11, part 2. Setting C is the setting of Propositions 6.30.19 and 6.30.22, Theorem 6.30.20 and Corollary 6.30.21. The condition $m_0 = 1$ is a hypothesis of Proposition 6.30.14 and Corollary 6.30.17. The condition $\nu(x) \in \Lambda(X) + p\Gamma_0$ is a hypothesis of Theorem 6.30.16, and $\vartheta_T = d_0(T)$ is a hypothesis of Theorem 6.30.18. No statement uses (G).
- The proofs take these statements of other sections as given, with their status, and do not prove them again: Lemma 3.55.5, Definition 6.11.7, Lemma 6.11.9, part 1, the facts (P1) and (P2) of Section 6.11, Remark 6.12.5, part 2, the fact (P5) of Section 6.13, Lemma 6.16.1, part 4, Proposition 6.16.3, parts 3 and 4, Proposition 6.16.4, parts 1 to 3, Lemma 6.16.7, Definition 6.16.9, Propositions 6.16.18 and 6.16.19, the facts (E1) and (E2) of Section 6.16, the facts (K2), (K3) and (E4) of Section 6.19, Proposition 6.19.3, parts 1 and 3, Remark 6.19.13, Corollaries 6.19.21 and 6.19.24, Propositions 6.19.28 and 6.19.29, Corollary 6.19.30, Corollary 6.20.16, part 1, Lemma 6.21.1, Remark 6.21.3, Lemma 6.21.12, Remarks 6.21.14 and 6.21.19, Corollary 6.21.20, Definition 6.22.1, Lemma 6.22.2, Theorem 6.22.18, the facts (V1), (V2), (V3) and (V7) of Section 6.23, Theorems 6.23.15 and 6.23.18, Example 6.23.20, Theorem 6.25.9, part 2, Proposition 6.25.13, Lemma 6.26.1, part 1, Lemma 6.26.4, Example 6.26.11, Definition 6.26.15, Proposition 6.26.17, Lemma 6.26.18, Proposition 6.26.20, Proposition 6.26.21, Definition 6.26.22, Proposition 6.27.1, Corollary 6.27.2, Steps 2 to 4 of the proof of Corollary 6.27.5, Proposition 6.27.8, part 6, Proposition 6.27.10, part 3, Theorem 6.28.4, Proposition 6.28.7, Lemma 6.29.1, Step 1 of the proof of Lemma 6.29.2, Theorem 6.29.13 and Step 1 of its proof, Corollary 6.29.14, Remark 6.29.15 and Proposition 6.29.16, item 9.
- No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The section has three ideas. First, a distance that is not attained means that $\mathbb{F}^p(g) | \mathbb{F}^p$ is immediate of degree $p$, and then the differential of each element of $\mathbb{F}^p(g)$ is a $p$-th power times $dg$ up to a smaller term, so the whole field $\mathbb{F}^p(g)$ lies in one direction. This turns (NF) into a statement on directions, and for a pure tie it leaves the question whether two directions meet one system. Second, when one coefficient of a pure tie has an attained distance, its value lies outside $p\Gamma_0$, and a monomial in the other members times a $p$-th power absorbs it, or the coordinate lemma of Section 6.21 absorbs it. Third, roots of order prime to $p$ of monomials, as in Section 6.29, enlarge the value group of the closure of $k(g, X')$ until it is the whole value group, and the theorem of Ostrowski then shows that this closure is the whole field when the degree is prime to $p$. We do not claim that these statements are new in the literature.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the completeness of finite extensions of a complete field of rank one, the uniqueness of the extension of the valuation and the fundamental inequality, through (V1), in Propositions 6.30.2, 6.30.19 and 6.30.22 and in Theorems 6.30.18 and 6.30.20; the fact that a complete field of rank one is henselian, through (V2), in Proposition 6.30.2 and Theorem 6.30.20; the theorem of Ostrowski, through (V3), in Proposition 6.30.2 and Theorem 6.30.20; and the lemma of Hensel in the form of Lemma 6.17.1, through Lemma 6.29.1, in Theorem 6.30.20.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences, their limits and their algebraic type, through (V7), in Proposition 6.30.2, part 3, and in Problem 6.30.29.

MacLane's criterion of separability, which we use in the text after Proposition 6.30.19, is cited as in the proof of Corollary 7.2.18 (Corollary 6.8.14), which cites [Mat, Section 26]. If a field contains the $N$-th roots of unity with $p \nmid N$, then the extension generated by an $N$-th root of one of its elements has a degree that divides $N$; this is Kummer theory, and we use it in the first example after Corollary 6.30.21. A primitive vector of $\mathbb{Z}^r$ is part of a basis of $\mathbb{Z}^r$, as in the proof of Lemma 6.12.6 and in Step 2 of the proof of Corollary 6.27.5; we use this in Theorem 6.30.10 and Proposition 6.30.14.
