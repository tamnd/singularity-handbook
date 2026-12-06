---
title: "The degree reduction and the types of failure at F_ex"
nodes: []
sources: [EP, Lan02, Har, EGA4, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The degree reduction and the types of failure at $F_{ex}$

Section 9.86 reduced M($F_{ex}$) to a descent of states from the levels $G_n = F(r_n)$. Its main tool is Theorem 9.86.15. A problem of $F_{ex}$ of degree at most $D$ is solved by a special state of $G_n$ for every level $n \ge n_0(D)$. The level depends on the problem only through its degree. The degree of a problem is not bounded, so no single level serves all problems. This section asks two questions about this picture.

The first question is whether the degree can be bounded after all. Suppose that there is a number $d_0$ with this property: each problem $\Pi$ of $F_{ex}$ can be replaced by a problem $\Pi'$ of degree at most $d_0$, such that every state that solves $\Pi'$ also solves $\Pi$. Then all problems are served by the one level $n_0(d_0)$, and the descent from this one field $G_{n_0(d_0)}$ would give M($F_{ex}$). This is the hope that Remark 9.86.16 recorded and called open. We show that this hope fails in the form in which Remark 9.86.16 states it. The reason is simple. A special state of $G_n$ is centered at the element $b_n$, which approximates $t_1$. In such a state an element $f(t_1)$, with $f$ a polynomial over $U$, is a monomial only if $f(b_n) \ne 0$. So the element $\Phi_n(t_1)$, with $\Phi_n$ the minimal polynomial of $b_n$, is never a monomial of a state centered at $b_n$. The special states that solve the problems of low degree therefore cannot solve the problem with $\Phi_n(t_1)$. The form of the reduction that the argument of Remark 9.86.16 needs uses only the states of $F_{ex}$. That form is open, and we state what is known about it.

The second question is what a failure of M($F_{ex}$) would look like. Section 9.86 splits the possible failures into two types. A failure is of Type I if some field $G \in \operatorname{Ext}(F_{ex})$ has M, and of Type II otherwise (Definition 9.86.17). We show that the candidates for a witness of Type I are exactly the fields of $\operatorname{Ext}(F_{ex})$ that are not purely transcendental over $E = K_0(t_1)$, that such fields exist, and that they all have M$^h$. We also show that no descent tool of the handbook reaches them.

We prove the following results.

1. A polynomial that vanishes at the center of a special state does not give a monomial (Lemma 9.89.1). So the degree reduction of Remark 9.86.16 is false for every bound $d_0$ (Theorem 9.89.2). It stays false if we use only the levels $G_n$, only the special or the fine special states, or only one level.
2. The degree reduction over the states of $F_{ex}$ is defined in Definition 9.89.4. Proposition 9.89.5 gives the exact one-level statements: the descent from one level, or (H1b) and (H1c) at one level, solve the problems of bounded degree, and M($F_{ex}$) needs this degree reduction in addition.
3. Under a failure of M($F_{ex}$), a field of $\operatorname{Ext}(F_{ex})$ with M is not purely transcendental over $E$ (Lemma 9.89.6), and it lies in no field $B(\eta)$ with $\eta$ at finite distance from $B^{ac}$ (Proposition 9.89.7).
4. An Artin-Schreier extension of $F_{ex}$ of degree $p$ inside $F^h$ is not purely transcendental over $E$ (Example 9.89.8). The fields $U'(t_1)$, with $U'$ finite over $U$ inside $F^h$, all have M$^h$, and $U'(t_1)$ is purely transcendental over $E$ exactly when $U'$ is purely transcendental over $K_0$ (Proposition 9.89.10).
5. At the smallest choice of Example 9.84.12 we compute all of this explicitly (Example 9.89.13).

Part A treats the degree reduction. Part B treats the types of a failure. Part C gives the example, two questions and the exercises. Remark 9.89.12 lists the corrections that this section makes in Sections 9.86 and 9.87.

This section does not decide M($F_{ex}$), and it does not decide the type of a failure. Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5). So for $m = 2$ there is no failure, and the results below that assume a failure have no case there.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the valued function fields of Definition 3.45.1, the states of Definition 3.45.2 with the rules (U), (C) and (D), and the property M of Definition 3.45.3, as in the Setting of Section 9.86.

States and problems. A monomial of a state $(A, D)$ is an element $v\,y^a$ with $v \in A^\times$, $y$ the family of the elements of $D$, and $a$ an integer vector. For $a, b \in F^\times$ we say that $a$ divides $b$ in $A$ if $b/a \in A$. A problem of a valued function field $F$ is a triple $(A_0, D_0, \Sigma)$ with $(A_0, D_0)$ a state of $F$ and $\Sigma \subseteq F^\times$ finite. A state $(R, D)$ of a field $G \in \operatorname{Ext}(F)$ solves it if $A_0 \subseteq R$, each element of $D_0$ and of $\Sigma$ is a monomial of $(R, D)$, and $\Sigma$ is totally ordered by divisibility in $R$. Here $F^h$ is the henselization of $F$ and $\operatorname{Ext}(F)$ is the set of the fields $G$ with $F \subseteq G \subseteq F^h$ and $G/F$ finite, each with the restriction of the valuation of $F^h$ (the Setting of Section 9.86). For $G \in \operatorname{Ext}(F)$ we have $G^h = F^h$ and $\operatorname{Ext}(G) \subseteq \operatorname{Ext}(F)$ (Corollary 14.15.4). We use the property M$^h$ of Definition 9.85.13 and the descent statement SD($G/F$) of Definition 14.17.13. SD($G/F$) says that each problem of $F$ that is solved by a state of $G$ is also solved by a state of $F$.

The field $F_{ex}$. We fix an admissible choice of Setting 9.71.6 and use the notation of the Setting of Section 9.86: $K_0 = k(x)$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $F = F_{ex} = U(t_1) = K_0(t_1, t_2)$; the number $\zeta$ and the numbers $q_j$, $Q_j$, $\theta_j$ and $\sigma_j$; the polynomial $P = P_n$, the group $W_n$, and the elements $r_n$ and $b_n \in V_n$; the fields $V_n = U(r_n)$ and $G_n = F(r_n) = E(r_n)$; and the facts (T1) to (T7). The field $\mathbb{M}$ is the big field of Setting 9.71.6, with its valuation $\nu$. Henselizations and algebraic closures are taken in $\mathbb{M}$. For a subfield $B$ of $\mathbb{M}$ we write $B^{ac}$ for the algebraic closure of $B$ in $\mathbb{M}$, and $N(U) = h(U)$. For $n \ge 2$, $\Phi_n \in U[X]$ is the minimal polynomial of $b_n$ over $U$. By Proposition 9.86.9, parts 1 and 2,
$$\Phi_n = \prod_{w \in W_n}(X - b_n - P(w)), \qquad \deg\Phi_n = [V_n : U] = [G_n : F] = Q_n/q_1.$$
The numbers $\chi_j$ are those of Theorem 9.87.9. For $w \in W_n \setminus \{0\}$ the value $\nu(P(w))$ is one of $\chi_1, \dots, \chi_{n-1}$, and the largest of these values is $\chi_{n-1}$. The bound $\delta_d$ is that of Definition 9.86.12. For $d = 2$ it is $\delta_2 = \sup_{c \in U}\nu(t_1 - c)$.

Degree and levels. The degree of a problem of $F_{ex}$ is that of Definition 9.86.14. For $D \ge 1$ we write M$_{\le D}$($F_{ex}$) for the statement: each problem of $F_{ex}$ of degree at most $D$ is solved by a state of $F_{ex}$. We fix $\pi_1 \in K_0$ with $\gamma_1 = \nu(\pi_1) > 0$, and we let $n_0(D)$ be an integer as in Theorem 9.86.15: $n_0(D) \ge 2$ and $n_0(D)\zeta \ge \delta_{D+1} + \gamma_1$. The letter $d_0$ always denotes a bound on the degree. The letter $D_0$ always denotes the parameter set of a problem $(A_0, D_0, \Sigma)$.

Special states. Let $n \ge 2$. A special state of level $n$ is a pair $(T, D_V)$ as in Corollary 9.86.4: $(R_V, D_V)$ is a state of $V_n$ with maximal ideal $\mathfrak m$, and
$$T = R_V[\omega]_{(\mathfrak m, \omega)}, \qquad \omega = \frac{t_1 - b}{\pi}, \qquad b \in V_n,\ \pi \in V_n^\times,\ \nu(\omega) > 0.$$
We say that it is centered at $b$. Its parameter set is $D_V$. The element $\omega$ is not a parameter. Theorem 9.86.15 gives special states centered at $b_n$ with $\pi \in U$. A fine special state is one as in Definition 9.87.13. The conditions (H1b) and (H1c) on a fine special state are those of Corollary 9.87.23.

The degree reduction of Remark 9.86.16. For $d_0 \ge 1$ let DR($d_0$) be the statement of the last bullet of Remark 9.86.16, before its correction in this section: for each problem $\Pi$ of $F_{ex}$ there is a problem $\Pi'$ of $F_{ex}$ of degree at most $d_0$ such that each state of each field $G \in \operatorname{Ext}(F_{ex})$ that solves $\Pi'$ also solves $\Pi$.

Types. A counterexample to Question 9.85.25 is a valued function field over $k$ of rank one with the residue field $k$, with M$^h$ and without M. It is of Type I if some field of $\operatorname{Ext}(F)$ has M, and of Type II otherwise (Definition 9.86.17). By Proposition 9.86.20, part 1, $F_{ex}$ is a counterexample if and only if M($F_{ex}$) fails.

Distance. For a valued field $L$ of rank one and an element $y$ of a valued field extension we put $\operatorname{dist}(y, L) = \sup_{c \in L}\nu(y - c)$, as in Section 9.4.

### Part A. The degree reduction

The first lemma says which polynomials in $t$ give monomials of a ring of the special form. It holds for any base.

**Lemma 9.89.1 (monomials of a special state).** Let $V \subseteq G$ be valued function fields over $k$, and let $t \in G$ be transcendental over $V$. Let $(R_V, D_V)$ be a state of $V$ with maximal ideal $\mathfrak m$, let $b \in V$ and $\pi \in V^\times$ with $\nu(t - b) > \nu(\pi)$, and put
$$\omega = \frac{t - b}{\pi}, \qquad T = R_V[\omega]_{(\mathfrak m, \omega)}.$$
We use the parameter set $D_V$ for $T$. Let $f \in V[X]$ be nonzero.

1. If $f(b) = 0$, then $f(t)$ is not a monomial of $(T, D_V)$.
2. If $f(b) \ne 0$ and $f(t)$ is a monomial of $(T, D_V)$, then $\nu(f(t)) = \nu(f(b))$.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct. We use its repair R2: the parameter set is $D_V$, and the hypotheses on a base field of $G$ are removed. It is elementary.

This statement is not in Lean.

*Proof.* The element $t$ is transcendental over $V$, so $\omega$ is transcendental over $V$, and $R_V[\omega]$ is a polynomial ring in $\omega$ over $R_V$. Its ideal $(\mathfrak m, \omega)$ is the set of the polynomials $g$ with $g(0) \in \mathfrak m$. So it is a prime ideal, and the units of its localization $T$ are the quotients $g/h$ with $g, h \in R_V[\omega]$ and $g(0), h(0) \in R_V^\times$. Since $R_V \subseteq \mathcal{O}_\nu$ and $\nu(\omega) > 0$, we have $T \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap T$ contains $\mathfrak m$ and $\omega$. So $\nu$ dominates $T$, and each unit of $T$ has the value $0$.

Suppose that $f(t) = (g/h)\,y^a$, with $g(0), h(0) \in R_V^\times$, $y$ the family of the elements of $D_V$, and $a$ an integer vector. Write $a = a^+ - a^-$ with $a^+, a^- \ge 0$. Since $t = b + \pi\omega$, we get the identity
$$f(b + \pi\omega)\,h\,y^{a^-} = g\,y^{a^+}$$
in the polynomial ring $V[\omega]$. We compare the constant terms. On the left it is $f(b)\,h(0)\,y^{a^-}$, and on the right it is $g(0)\,y^{a^+}$. The right one is not zero, because $g(0)$ is a unit and the parameters are not zero. So $f(b) \ne 0$. This proves part 1. For part 2, the comparison gives $f(b) = (g(0)/h(0))\,y^a$. The elements $g(0)$ and $h(0)$ are units of $R_V$, and $\nu$ dominates $R_V$, so $\nu(f(b)) = \nu(y^a)$. Also $\nu(f(t)) = \nu(y^a)$, because $g/h$ is a unit of $T$. $\square$

The parameter set in Lemma 9.89.1 is $D_V$, as in Corollary 9.86.4 and Lemma 9.85.12. It does not contain $\omega$. Part 1 fails if $\omega$ is added to the parameters. Indeed, if $f(b) = 0$, then $f(b + \pi\omega) = \omega\,h(\omega)$ with $h(0) = f'(b)\pi$, and $\omega\,h(\omega)$ can be a monomial of $(T, D_V \cup \{\omega\})$ (Exercise 3). The Lean form of Lemma 9.85.12 takes the parameter set $D_V \cup \{\omega\}$. This does not matter below. To refute a degree reduction we need only one state that solves one problem and not another, and $(T, D_V)$ is a state by Lemma 9.85.12.

**Theorem 9.89.2 (no degree reduction over the states of $\operatorname{Ext}(F_{ex})$).** Let $d_0 \ge 1$ and $n \ge n_0(d_0)$. Let $f \in U[X]$ be nonzero with $f(b_n) = 0$, for example $f = \Phi_n$. Let $(A_0, D_0)$ be a state of $F_{ex}$, and put $\Pi = (A_0, D_0, \{f(t_1)\})$.

1. $\Pi$ is a problem of $F_{ex}$. Each problem $\Pi'$ of $F_{ex}$ of degree at most $d_0$ is solved by a special state of $G_n$ centered at $b_n$, with $\pi \in U$, and this state does not solve $\Pi$.
2. The state in part 1 can be taken fine.
3. So DR($d_0$) is false for every $d_0 \ge 1$. It stays false if in DR($d_0$) we use only the states of the fields $G_n$, or only the special states, or only the fine special states, or only the states of the one level $G_{n_0(d_0)}$.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct after its repairs. It is relative to Theorem 9.86.15, so to Proposition 9.86.13 and Lemma 9.14.9, which has had no outside reading. We use its repair R1. At the smallest choice and for $d_0 = 1$, Example 9.89.13 gives the level $n_0(1) = 2$ without Proposition 9.86.13. In that case the theorem still uses the proof of Theorem 9.86.15 (Steps 2 to 4 of the proof of Theorem 9.85.14 and Lemma 9.86.11), but not Lemma 9.14.9. It rests on Lemma 9.89.1, Theorem 9.86.15, Proposition 9.87.14, Lemma 9.85.12 and Corollary 9.79.15.

This statement is not in Lean.

*Proof.* 1. By (T1), $t_1$ is transcendental over $U$, so $f(t_1) \ne 0$, and $\Pi$ is a problem. Let $\Pi'$ be a problem of degree at most $d_0$. By Theorem 9.86.15 at the level $n \ge n_0(d_0)$, $\Pi'$ is solved by a special state $(T, D_V)$ of $G_n$ centered at $b_n$, with $\pi \in U$. It is a state of $G_n$ by Lemma 9.85.12. Apply Lemma 9.89.1 with $V = V_n$, $G = G_n$, $t = t_1$ and $b = b_n$. The field $V_n$ is algebraic over $U$, so $t_1$ is transcendental over $V_n$, and $\nu(t_1 - b_n) > \nu(\pi)$ because $\nu(\omega) > 0$. Since $f(b_n) = 0$, Lemma 9.89.1, part 1, says that $f(t_1)$ is not a monomial of $(T, D_V)$. So $(T, D_V)$ does not solve $\Pi$.

2. By Proposition 9.87.14, for $n \ge n_0(d_0)$ the problem $\Pi'$ is also solved by a fine special state of level $n$. Its proof takes the center $b_n$ and $\pi \in K_0 \subseteq U$. The argument of part 1 applies to it without change.

3. The field $G_n$ lies in $\operatorname{Ext}(F_{ex})$ by Corollary 9.79.15. Suppose that DR($d_0$) holds. Take $n = n_0(d_0)$, $f = \Phi_n$ and any state $(A_0, D_0)$ of $F_{ex}$, which exists by (T6). DR($d_0$) gives a problem $\Pi'$ of degree at most $d_0$ such that each state of $G_n$ that solves $\Pi'$ also solves $\Pi$. Part 1 gives a state of $G_n$ that solves $\Pi'$ and not $\Pi$. This is a contradiction. The state of part 1 is special, lies in the field $G_{n_0(d_0)}$, and by part 2 can be taken fine. So each of the weaker forms is also false. $\square$

The last bullet of Remark 9.86.16 refutes itself. It says that Theorem 9.86.15 would then give the level $n_0(d_0)$ for all problems. This sentence uses exactly the states of the proof above. The argument of that bullet needs much less than DR($d_0$): it needs the property only for the states of $F_{ex}$ (Definition 9.89.4). Remark 9.86.16 is corrected in this sense (Remark 9.89.12).

**Remark 9.89.3 (higher levels and other presentations).**

1. The problem $\Pi$ of Theorem 9.89.2 with $f = \Phi_n$ is solved at a higher level, as it must be. Let $e$ be a degree of the problem $(A_0, D_0, \emptyset)$, and put $d = \max(e, Q_n/q_1)$. Then $\Pi$ has degree at most $d$. By Theorem 9.86.15, $\Pi$ is solved by a special state of $G_{n'}$ centered at $b_{n'}$ for each $n' \ge n_0(d)$, and the proof of that theorem gives $\nu(t_1 - b_{n'}) > \delta_{d+1}$. Each root $c$ of $\Phi_n$ has $[U(c) : U] = Q_n/q_1 \le d$, so $\nu(t_1 - c) \le \delta_{d+1}$. So $b_{n'}$ is not a root of $\Phi_n$, and Lemma 9.89.1, part 1, does not apply at the level $n'$. This agrees with the remark after Theorem 9.86.15: the level forces $Q_{n'}/q_1 > d$, so $n' > n$.
2. Let $F_{ex} = B(t)$ be another presentation, with $t$ transcendental over a subfield $B$, a tower of fields $V$ finite over $B$ inside $F^h$, centers $b \in V$, and a level theorem of the shape of Theorem 9.86.15: each problem of degree at most $d_0$ in $t$ is solved by a special state with a center $b$ that depends only on $d_0$. Then the argument of Theorem 9.89.2 refutes the analogue of DR($d_0$) for this presentation. Take for $f$ the minimal polynomial over $B$ of the center that the level theorem uses for the degree $d_0$. So another presentation would not rescue DR($d_0$), if it has such a level theorem. No level theorem of this shape is known for another presentation.

Status: a remark of this project from the h4 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R3 for item 2. Item 1 rests on Theorem 9.86.15 and Definition 9.86.12.

This statement is not in Lean.

So a degree reduction must not quantify over the states of the extensions. We now define the form that quantifies over the states of $F_{ex}$ only.

**Definition 9.89.4 (the degree reduction over the states of $F_{ex}$).** Let $d_0 \ge 1$.

1. DR$_F$($d_0$) is the statement: for each problem $\Pi$ of $F_{ex}$ there is a problem $\Pi'$ of $F_{ex}$ of degree at most $d_0$ such that each state of $F_{ex}$ that solves $\Pi'$ also solves $\Pi$.
2. DR$'$($d_0$) is the statement: M$_{\le d_0}$($F_{ex}$) implies M($F_{ex}$).

Status: a definition of this project from the h4 research notes, checked by the referee report on them, which found it correct. We use its repair R13: the degree bound is written $d_0$.

This statement is not in Lean.

DR($d_0$) implies DR$_F$($d_0$), since $F_{ex} \in \operatorname{Ext}(F_{ex})$. Theorem 9.89.2 does not touch DR$_F$($d_0$): the states of $F_{ex}$ are not centered at $b_n$, and Lemma 9.89.1 says nothing about them. The next proposition collects what is known. Part 5 shows that DR$_F$($d_0$) has content only when M$_{\le d_0}$($F_{ex}$) holds.

**Proposition 9.89.5 (the one-level statements).** Let $d_0 \ge 1$.

1. DR$_F$($d_0$) and M$_{\le d_0}$($F_{ex}$) together give M($F_{ex}$). So DR$_F$($d_0$) implies DR$'$($d_0$).
2. SD($G_{n_0(d_0)}/F_{ex}$) implies M$_{\le d_0}$($F_{ex}$).
3. Assume that every problem of $F_{ex}$ of degree at most $d_0$ is solved by a fine special state of the level $n_0(d_0)$ with (H1b) and (H1c). Then M$_{\le d_0}$($F_{ex}$) holds.
4. M($F_{ex}$) holds if and only if M$_{\le d_0}$($F_{ex}$) and DR$'$($d_0$) both hold.
5. If M$_{\le d_0}$($F_{ex}$) fails, then DR$_F$($d_0$) holds. If M$_{\le d_0}$($F_{ex}$) holds, then DR$_F$($d_0$) implies M($F_{ex}$), and DR$'$($d_0$) is equivalent to M($F_{ex}$).
6. Assume that each problem of $F_{ex}$ is solved by a state $(S, D_S)$ of $F_{ex}$ such that the problem $(S, D_S, \emptyset)$ has degree at most $d_0$. Then DR$_F$($d_0$) holds.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct after its repairs. Parts 5 and 6 are its repair R6. It is relative to Theorem 9.86.15, so to Proposition 9.86.13 and Lemma 9.14.9. It rests on Theorem 9.86.15, Proposition 9.87.14, the proof of Corollary 9.87.23 (Theorem 9.87.18, Proposition 9.87.21 and Proposition 9.86.8, part 3), (T6) and rule (D).

This statement is not in Lean.

*Proof.* 1. Assume DR$_F$($d_0$) and M$_{\le d_0}$($F_{ex}$). Let $\Pi$ be a problem of $F_{ex}$, and take $\Pi'$ as in DR$_F$($d_0$). By M$_{\le d_0}$($F_{ex}$), a state of $F_{ex}$ solves $\Pi'$. By DR$_F$($d_0$), this state solves $\Pi$. The field $F_{ex}$ has a state by (T6). So M($F_{ex}$) holds. The second claim is a restatement of the first.

2. Let $\Pi$ be a problem of degree at most $d_0$. By Theorem 9.86.15, a state of $G_{n_0(d_0)}$ solves $\Pi$. By SD($G_{n_0(d_0)}/F_{ex}$), a state of $F_{ex}$ solves $\Pi$.

3. Let $\Pi$ be a problem of degree at most $d_0$, and let $(T, D_V)$ be a fine special state of the level $n_0(d_0)$ that solves $\Pi$ and has (H1b) and (H1c). The proof of Corollary 9.87.23 works for one problem. By Theorem 9.87.18, (H1b) makes $T$ isolated. By Proposition 9.87.21, (H1c) gives $D_V \subseteq T^\times \cdot F$. By Proposition 9.86.8, part 3, a state of $F_{ex}$ solves $\Pi$. Fine special states of this level that solve $\Pi$ exist by Proposition 9.87.14, so the hypothesis concerns only (H1b) and (H1c).

4. If M($F_{ex}$) holds, then M$_{\le d_0}$($F_{ex}$) holds, and DR$'$($d_0$) holds because its conclusion holds. Conversely, if M$_{\le d_0}$($F_{ex}$) and DR$'$($d_0$) hold, then DR$'$($d_0$) gives M($F_{ex}$).

5. Assume that M$_{\le d_0}$($F_{ex}$) fails. Then there is a problem $\Pi_0$ of degree at most $d_0$ that no state of $F_{ex}$ solves. For each problem $\Pi$ take $\Pi' = \Pi_0$. The condition of DR$_F$($d_0$) is then a statement about the states of $F_{ex}$ that solve $\Pi_0$, and there are none. So DR$_F$($d_0$) holds. Now assume that M$_{\le d_0}$($F_{ex}$) holds. Then part 1 says that DR$_F$($d_0$) implies M($F_{ex}$), and DR$'$($d_0$) is equivalent to M($F_{ex}$) by its definition.

6. Let $\Pi = (A_0, D_0, \Sigma)$ be a problem, and let $(S, D_S)$ be a state of $F_{ex}$ that solves $\Pi$ such that $\Pi' = (S, D_S, \emptyset)$ has degree at most $d_0$. Let $(R, D)$ be a state of $F_{ex}$ that solves $\Pi'$. Then $S \subseteq R$, and each element of $D_S$ is a monomial of $(R, D)$. By rule (D), $S^\times \subseteq R^\times$. Each element of $D_0$ and of $\Sigma$ is a monomial $v\,z^a$ of $(S, D_S)$, with $v \in S^\times$ and $z$ the family of the elements of $D_S$. A product of monomials of $(R, D)$ and of their inverses is a monomial of $(R, D)$, so $v\,z^a$ is a monomial of $(R, D)$. Also $A_0 \subseteq S \subseteq R$. For $a, b \in \Sigma$, one of $b/a$ and $a/b$ lies in $S$, so it lies in $R$. So $(R, D)$ solves $\Pi$. $\square$

It is not known whether M($F_{ex}$) implies DR$_F$($d_0$) for some $d_0$. Under M($F_{ex}$), the obvious choice for $\Pi'$ is the problem $(S, D_S, \emptyset)$ given by a state $(S, D_S)$ of $F_{ex}$ that solves $\Pi$, as in part 6. But its degree can be larger than $d_0$. By part 4, DR$'$($d_0$) is a reformulation of M($F_{ex}$) once M$_{\le d_0}$($F_{ex}$) is known. It is not a reduction of M($F_{ex}$) to a smaller statement.

### Part B. The types of a failure

In this part we assume nothing about M($F_{ex}$) unless we say so. Proposition 9.86.20 describes the possible witnesses of Type I at $F_{ex}$ as the fields $G \in \operatorname{Ext}(F_{ex})$ that lie in no field $E(\eta)$ with $\eta \in F^h$. The first lemma turns this condition into a property of $G$ alone.

**Lemma 9.89.6 (the Lüroth form).** Let $G \in \operatorname{Ext}(F_{ex})$. Then $G \subseteq E(\eta)$ for some $\eta \in F^h$ if and only if $G = E(\zeta)$ for some $\zeta$ transcendental over $E$.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct. It rests on Lüroth's theorem.

This statement is not in Lean.

*Proof.* If $G = E(\zeta)$, then $\zeta \in G \subseteq F^h$, and we take $\eta = \zeta$. Conversely, let $G \subseteq E(\eta)$ with $\eta \in F^h$. We have $E \subseteq F \subseteq G$, $\operatorname{trdeg}_kG = \operatorname{trdeg}_kF = m + 2$ and $\operatorname{trdeg}_kE = m + 1$. So $E \ne G$, and $\eta$ is transcendental over $E$. Lüroth's theorem holds over any base field: each field $L$ with $E \subsetneq L \subseteq E(\eta)$ is $L = E(\zeta)$ for some $\zeta$ transcendental over $E$. Apply it to $L = G$. $\square$

So the two conditions in Proposition 9.86.20, part 2, are the same: $G$ lies in no field $E(\eta)$ with $\eta \in F^h$ if and only if $G$ is not purely transcendental over $E$. Parts 2 and 3 of Proposition 9.86.20 then read as follows. Assume that M($F_{ex}$) fails. Then a field $G \in \operatorname{Ext}(F_{ex})$ with M($G$) is not purely transcendental over $E$. And $F_{ex}$ is of Type I if and only if some $G \in \operatorname{Ext}(F_{ex})$ that is not purely transcendental over $E$ has M($G$).

The proof of Proposition 9.86.20, part 2, uses the base $E$ and Theorem 9.4.6 in the form of Theorem 9.79.14. The same proof works for every base inside $F_{ex}$.

**Proposition 9.89.7 (the distance obstruction over any base).** Assume that M($F_{ex}$) fails, and let $G \in \operatorname{Ext}(F_{ex})$ have M($G$). Let $B$ be a field with $k \subseteq B \subseteq F_{ex}$, and let $\eta \in F^h$ with $G \subseteq B(\eta)$. Then $\operatorname{dist}(\eta, B^{ac}) = \infty$.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct. We use its remark that the hypothesis "$\eta$ transcendental over $B$" is not needed. It is relative to Theorem 9.4.6, which has had no outside reading. It rests on Theorem 9.4.6, Lemma 3.45.8 and Corollary 14.15.4.

This statement is not in Lean.

*Proof.* The field $B$ is finitely generated over $k$, as a subfield of the finitely generated field $F_{ex}$. So $B(\eta)$ is finitely generated over $k$, and it is a valued function field over $k$. We have $F \subseteq G \subseteq B(\eta) \subseteq F^h$. The field $F^h$ is algebraic over $F$, so $B(\eta)$ is algebraic and finitely generated over $G$, hence finite over $G$. Since $G^h = F^h$, Lemma 3.45.8 with $K = G$ gives M($B(\eta)$). The field $B(\eta)$ lies in $\operatorname{Ext}(F)$, so $h(B(\eta)) = F^h \supseteq F$ (Corollary 14.15.4). The field $F_{ex}$ has rank one. If $\operatorname{dist}(\eta, B^{ac}) < \infty$, then $(B, \eta)$ is a datum of Theorem 9.4.6, and Theorem 9.4.6 gives M($F_{ex}$). This contradicts the assumption. $\square$

Two cases show the range of Proposition 9.89.7.

- For $B = E$, Theorem 9.79.14 says that $\operatorname{dist}(\eta, E^{ac}) < \infty$ whenever $F \subseteq E(\eta)$. So Proposition 9.89.7 gives Proposition 9.86.20, part 2, again.
- For $B = U$ and $\eta = t_1$ the distance is infinite: $b_n \in U^{ac}$ and $\nu(t_1 - b_n) \to \infty$ by (T4). So the condition of Proposition 9.89.7 is not empty.

The next example is the simplest field of $\operatorname{Ext}(F_{ex})$ that is not purely transcendental over $E$.

**Example 9.89.8 (an Artin-Schreier member of $\operatorname{Ext}(F_{ex})$ that is not rational over $E$).** The value group of $F_{ex}$ is $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, and $\nu(x_i) = \gamma_i$. So $\nu(t_2) = \nu(x^a)$ for an integer vector $a$. The residue field of $F_{ex}$ is $k$, so $t_2x^{-a}$ has a residue $c_2 \in k^\times$. Put
$$y_2 = t_2x^{-a} - c_2, \qquad \alpha = y_2^{p+1}.$$
Then $\nu(y_2) > 0$, $U = K_0(y_2)$ and $F_{ex} = E(y_2)$, with $y_2$ transcendental over $E$. The polynomial $X^p - X - \alpha$ has coefficients in $\mathcal{O}_{F^h}$, and its reduction $X^p - X$ has the simple root $0$. Since $F^h$ is henselian, there is exactly one root $s \in F^h$ with $\nu(s) > 0$. In the completion it is the series $s = -(\alpha + \alpha^p + \alpha^{p^2} + \cdots)$. Put $G = F(s)$. Then:

1. $[G : F] = p$, and $G \in \operatorname{Ext}(F_{ex})$.
2. $G$ is not purely transcendental over $E$. So $G$ lies in no field $E(\eta)$ with $\eta \in F^h$ (Lemma 9.89.6), and Proposition 9.86.20 does not exclude $G$ as a witness of Type I.
3. $G = U'(t_1)$ with $U' = U(s) = K_0(y_2, s)$, and $[U' : U] = p$.
4. For $p = 2$, the equation is $s^2 + s = y_2^3$. It defines an elliptic curve over $E$ and over $K_0$.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R9: the name $\alpha$, the argument that $G \otimes_E E^{ac}$ is a domain, and the point at infinity for $p = 2$. It rests on Hensel's lemma, Lemma 9.89.6 and the Hasse genus formula for Artin-Schreier extensions (Stichtenoth, Proposition 3.7.8, see the Notes).

This statement is not in Lean.

*Proof.* 1. Let $L$ be a field, and let $v_\infty$ be the valuation of $L(y_2)$ at $y_2 = \infty$, with $v_\infty(y_2) = -1$ and $v_\infty$ trivial on $L$. Then $v_\infty(\alpha) = -(p + 1)$. Suppose that $X^p - X - \alpha$ has a root $g \in L(y_2)$. If $v_\infty(g) \ge 0$, then $v_\infty(g^p - g) \ge 0$, which is false. So $v_\infty(g) < 0$, and then $v_\infty(g^p) = p\,v_\infty(g) < v_\infty(g)$, so $p\,v_\infty(g) = v_\infty(\alpha) = -(p + 1)$. This is impossible, because $p$ does not divide $p + 1$. So the polynomial has no root in $L(y_2)$. An Artin-Schreier polynomial $X^p - X - \alpha$ without a root in a field of characteristic $p$ is irreducible over it. Indeed, its roots are $g + i$ with $i \in \mathbb{F}_p$, and a monic factor of degree $e$ with $0 < e < p$ has the coefficient $-(eg + i')$ at $X^{e-1}$ for some $i' \in \mathbb{F}_p$, which would put $g$ in the field. With $L = E$ we get $[G : F] = p$. The extension $G/F$ is separable, and $G \subseteq F^h$. So $G \in \operatorname{Ext}(F_{ex})$.

2. Take $L = E^{ac}$ in the argument of part 1. The element $y_2$ is transcendental over $E^{ac}$, and $X^p - X - \alpha$ is irreducible over $E^{ac}(y_2)$. The ring $E(y_2) \otimes_E E^{ac}$ is a localization of $E[y_2] \otimes_E E^{ac} = E^{ac}[y_2]$. So it is a domain with the fraction field $E^{ac}(y_2)$. Then
$$G \otimes_E E^{ac} = (E(y_2) \otimes_E E^{ac})[X]/(X^p - X - \alpha)$$
is a domain, because the monic polynomial is irreducible over the fraction field $E^{ac}(y_2)$. Its fraction field is the field $E^{ac}(y_2, s)$, an Artin-Schreier extension of degree $p$ of the rational function field $E^{ac}(y_2)$ over the algebraically closed field $E^{ac}$. The element $\alpha$ has one pole, at $y_2 = \infty$, of order $p + 1$, which is prime to $p$. So by the Hasse genus formula this place is totally ramified with the different exponent $(p - 1)(p + 2)$, the other places are unramified, and the genus is
$$g = \frac{p - 1}{2}\bigl(-2 + (p + 2)\bigr) = \frac{p(p - 1)}{2} \ge 1.$$
Now suppose that $G = E(\zeta)$. The ring $E(\zeta) \otimes_E E^{ac}$ is a localization of $E^{ac}[\zeta]$, so its fraction field is $E^{ac}(\zeta)$, of genus $0$. But it is also $E^{ac}(y_2, s)$, of genus at least $1$. This is a contradiction.

3. $U(s)(t_1) = U(t_1)(s) = F(s) = G$, and $U(s) = K_0(y_2, s)$ since $U = K_0(y_2)$. Part 1 with $L = K_0$ gives $[U(s) : U] = p$.

4. For $p = 2$, $-X = X$, so the equation is $s^2 + s = y_2^3$. The affine curve $s^2 + s = y^3$ is smooth, since the derivative in $s$ is $2s + 1 = 1$. Its projective closure is $s^2z + sz^2 = y^3$ in the coordinates $(y : s : z)$. Its only point at infinity is $(0 : 1 : 0)$, and the derivative in $z$ there is $s^2 + 2sz = 1$. So the plane cubic is smooth, and it has the genus $1$ over every field of characteristic $2$. $\square$

**Lemma 9.89.9 (the type is inherited inside $\operatorname{Ext}$).** Let $(F, \nu)$ be a counterexample to Question 9.85.25, and let $F' \in \operatorname{Ext}(F)$. Then $\operatorname{Ext}(F') \subseteq \operatorname{Ext}(F)$. If $F'$ is also a counterexample, then it has the same type as $F$.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct. It rests on Corollary 14.15.4 and Proposition 9.86.18, part 2.

This statement is not in Lean.

*Proof.* By Corollary 14.15.4, $F'^h = F^h$. A field $G \in \operatorname{Ext}(F')$ is finite over $F'$, so it is finite over $F$, and it lies in $F^h$. So $G \in \operatorname{Ext}(F)$. If $F'$ is of Type I with a witness $G \in \operatorname{Ext}(F')$, then $G \in \operatorname{Ext}(F)$ has M, and $F$ is of Type I. If $F$ is of Type I with a witness $G \in \operatorname{Ext}(F)$, then the compositum $GF'$ is finite over $F'$ and lies in $F^h$, so $GF' \in \operatorname{Ext}(F')$. Proposition 9.86.18, part 2, applied to $G \subseteq GF'$ in $\operatorname{Ext}(F)$, gives M($GF'$). So $F'$ is of Type I. A counterexample that is not of Type I is of Type II, so the types agree. $\square$

The fields $U'(t_1)$ below contain the fields $G_n$ and the field $G$ of Example 9.89.8. They all have M$^h$ by the same mechanism as $F_{ex}$.

**Proposition 9.89.10 (M$^h$ for the fields $U'(t_1)$).** Let $U'$ be a field with $U \subseteq U' \subseteq F^h$ and $[U' : U] < \infty$, and put $G' = U'(t_1)$.

1. $G' \in \operatorname{Ext}(F_{ex})$, and M$^h$($G'$) holds. So, if M($F_{ex}$) fails, then either M($G'$) holds and $F_{ex}$ is of Type I, or $G'$ is a counterexample to Question 9.85.25 of the same type as $F_{ex}$.
2. $G'$ is purely transcendental over $E$ if and only if $U'$ is purely transcendental over $K_0$.

Status: a result of this project from the h4 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R7 for part 2. Part 1 is relative to Theorem 9.85.14 and Theorem 4.1.1, which has had no outside reading. It rests on Setting 9.85.11, Theorem 9.85.14, Theorem 4.1.1, Lemma 9.89.9, and for part 2 on the invariance of the genus under a separable base change and the criterion for rational function fields (Stichtenoth, Proposition 1.6.3, see the Notes).

This statement is not in Lean.

*Proof.* 1. The field $G' = U'F$ is finite over $F$, and it lies in $F^h$. So $G' \in \operatorname{Ext}(F_{ex})$, and $G'^h = F^h$. It has rank one and the residue field $k$, since $F^h/F$ is immediate. We check Setting 9.85.11 for $G'$ with $B = U'$, $t = t_1$ and the tower $V'_j = U'V_j = U'(r_1, \dots, r_j)$, $j \ge 0$.

- $U'$ is algebraic over $U$, and $t_1$ is transcendental over $U$ by (T1). So $t_1$ is transcendental over $U'$, and $G' = U'(t_1)$.
- Each $V'_j$ is finite over $U'$ and lies in $F^h$, by Step 8 of the proof of Theorem 9.71.8. It is a valued function field over $k$ of transcendence degree $m + 1$. From $K_0 \subseteq V'_j \subseteq F^h$ we get $\Gamma \subseteq \Gamma_{V'_j} \subseteq \Gamma$, so its value group is $\Gamma \cong \mathbb{Z}^m$, and its residue field is $k$. It has rank one. So Theorem 4.1.1 (a value group of corank one) with $n = m + 1$ gives M($V'_j$). The case $j = 0$ is M($U'$).
- The element $b_j$ lies in $V_j \subseteq V'_j$, and $\nu(t_1 - b_j) \to \infty$ by (T4). So $t_1$ lies in the closure of $\bigcup_jV'_j$.

Theorem 9.85.14 gives M$^h$($G'$). Now assume that M($F_{ex}$) fails. Then $F_{ex}$ is a counterexample (Proposition 9.86.20, part 1). If M($G'$) holds, $G'$ is a witness of Type I. Otherwise $G'$ is a counterexample, and Lemma 9.89.9 gives the same type.

2. If $U' = K_0(u)$, then $G' = U'(t_1) = K_0(t_1, u) = E(u)$, and $u$ is transcendental over $E$ by the transcendence degrees. Conversely, let $G' = E(\zeta)$ with $\zeta$ transcendental over $E$.

- $K_0$ is algebraically closed in $U'$. Let $K'_0$ be the algebraic closure of $K_0$ in $U'$. Then $K'_0(t_1) \subseteq G'$ is algebraic over $E$. The field $E$ is algebraically closed in the purely transcendental extension $E(\zeta)$. So $K'_0 \subseteq E = K_0(t_1)$, and $K_0$ is algebraically closed in $K_0(t_1)$. So $K'_0 = K_0$.
- $U'/K_0$ is separable. Let $u \in U'$, and let $\mu$ be its minimal polynomial over $U$. The field $U$ is algebraically closed in $U(t_1)$. The coefficients of a monic factor of $\mu$ over $U(t_1)$ are algebraic over $U$, so they lie in $U$. So $\mu$ is also the minimal polynomial of $u$ over $F = U(t_1)$. The element $u$ lies in $F^h$, which is separable over $F$, so $\mu$ is separable. So $U'/U$ is separable algebraic, and $U = K_0(t_2)$ is separable over $K_0$.
- So $U'$ is a function field of one variable over $K_0$ with the full constant field $K_0$, and it is separable over $K_0$. Let $C$ be its regular projective curve over $K_0$. The field $E = K_0(t_1)$ is a separable extension of $K_0$. So the base change $C_E$ is a regular projective curve over $E$ [EGA4, Section 6.7]. It is integral with the function field $G' = U'E$, because $U' \otimes_{K_0} E$ is a domain. By flat base change, $H^1(C_E, \mathcal{O}) = H^1(C, \mathcal{O}) \otimes_{K_0} E$ [Har, Proposition III.9.3]. So the genus of $G'/E$ equals the genus of $U'/K_0$. The field $G' = E(\zeta)$ has the genus $0$. So $U'$ has the genus $0$.
- The curve $C_E \cong \mathbb{P}^1_E$ has an $E$-point. It is a $K_0$-morphism $\operatorname{Spec}K_0(t_1) \to C$. This is a rational map from the affine line over $K_0$ to the projective curve $C$, and it extends to a morphism on the regular curve $\mathbb{A}^1_{K_0}$. Its value at $t_1 = 0$ is a $K_0$-point of $C$, that is, a place of $U'$ of degree one. A function field over $K_0$ of genus $0$ with a place of degree one is rational (Stichtenoth, Proposition 1.6.3, see the Notes). So $U' = K_0(u)$. $\square$

Examples. $U' = V_n$ gives $G' = G_n$, which is purely transcendental over $E$ (T7). $U' = K_0(y_2, s)$ of Example 9.89.8 gives the field $G$ of that example, which is not. For a field $U'$ of positive genus over $K_0$, the descent tools of the handbook do not apply to $G'$. Theorem 9.4.6 with the base $U'$ and $\eta = t_1$ needs $\operatorname{dist}(t_1, U'^{ac}) < \infty$, and this distance is $\infty$ since $b_n \in U'^{ac}$. Theorem 9.79.14 needs $G' \subseteq E(\eta)$, which fails by part 2 and Lemma 9.89.6.

**Remark 9.89.11 (the shape of a failure).**

1. The per-problem reading. Every problem of $F_{ex}$ is solved by a state of some field of $\operatorname{Ext}(F_{ex})$, by Corollary 9.85.15, and explicitly by a special state of $G_n$ for every $n \ge n_0(D)$, where $D$ is its degree (Theorem 9.86.15). So a failure of M($F_{ex}$) never comes from a problem without solving states in $\operatorname{Ext}(F_{ex})$. It means that solving states exist and none of them comes down to $F_{ex}$. This is Proposition 9.86.6, part 2, again.
2. Let $\Pi$ be a problem of $F_{ex}$ that no state of $F_{ex}$ solves, and let $D$ be its degree. Then:
   - $\Pi$ is solved by special states, and by fine special states, of $G_n$ for every $n \ge n_0(D)$ (Theorem 9.86.15 and Proposition 9.87.14);
   - no state of any $G \in \operatorname{Ext}(F_{ex})$ that solves $\Pi$ is $F_{ex}$-descendable (Theorem 9.86.3, part 1);
   - no state of any $G \in \operatorname{Ext}(F_{ex})$ that solves $\Pi$ has a regular system of parameters $y \subset F_{ex}$ that contains its parameter set, since Proposition 9.88.27 would make it descendable;
   - every fine special state that solves $\Pi$ fails (H1b) or (H1c), by the proof of Proposition 9.89.5, part 3;
   - for every $n \ge n_0(D)$, some special state of $G_n$ is not $F_{ex}$-descendable, by the first two items.
3. Two known hypotheses exclude a counterexample of Type I at $F_{ex}$. The field $F_{ex} = k(x, t_1, t_2)$ is a purely transcendental field of $\mathcal{P}_m$ (Theorem 9.88.13, part 2). Replace each $x_i$ by $x_i$ or $x_i^{-1}$ so that its value is positive, and replace $t_j$ by $y_j = t_jx^{-a_j} - c_j$ as in Example 9.89.8. Then $F_{ex} = k(y)$ for a transcendence basis $y \subset \mathfrak{m}_{F_{ex}}$. So $F_{ex}$ is an instance base of row E3 of Remark 9.88.23. By Proposition 9.86.18, part 1, the instances $F_{ex} \subseteq G$, $G \in \operatorname{Ext}(F_{ex})$, of row E3 exclude Type I at $F_{ex}$. RAT($m$) (Question 9.88.15) gives M($F_{ex}$) (Theorem 9.88.13, part 2), so it excludes every counterexample at $F_{ex}$. With Theorem 9.88.13, parts 1 and 4, it excludes every counterexample in $\mathcal{P}_m$.
4. The hypothesis of Corollary 9.87.23, (H1b) and (H1c) for all problems, gives M($F_{ex}$). Then $F_{ex}$ is no counterexample (Proposition 9.86.20, part 1), and the question of the type is empty. A witness of Type I does not help to prove M($F_{ex}$). It is a way for M($F_{ex}$) to fail, and the step from it down to $F_{ex}$ is a negative instance of Question 3.59.15 (Proposition 9.86.18, part 1). The fields $G_n$, where (H1b) and (H1c) live, are purely transcendental over $E$, and under a failure of M($F_{ex}$) they lack M (Corollary 9.79.15 and Proposition 9.86.20, part 2). It is not known whether M($F_{ex}$) implies the hypothesis of Corollary 9.87.23. Under M($F_{ex}$) every special state is descendable (Corollary 9.86.4, statement 4), but the coarse special states are not isolated (Theorem 9.87.8). So descendable does not mean isolated. For $m = 2$ the hypothesis of Corollary 9.87.23 holds for all problems (Theorem 9.92.5), so M($F_{ex}$) holds and the question of the type is empty.

Status: a remark of this project from the h4 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R10 for item 3. Item 2 rests on Theorem 9.86.15, Proposition 9.87.14, Theorem 9.86.3, Proposition 9.88.27 and the proof of Corollary 9.87.23.

This statement is not in Lean.

**Remark 9.89.12 (corrections to Sections 9.86 and 9.87).** This section corrects four places that called a false statement open, and it adds three pointers.

1. (C1) The last bullet of Remark 9.86.16 now states the degree reduction over the states of $F_{ex}$, says that it is open, and says that the form over the states of all $G \in \operatorname{Ext}(F_{ex})$ is false (Theorem 9.89.2). Its status line records the change.
2. (C2) Section 9.86, What stays open, item 4, now states the degree reduction over the states of $F_{ex}$ without the undefined word "dominated", and it says that the form over $\operatorname{Ext}(F_{ex})$ is false.
3. (C3) Section 9.86, What stays open, item 6, now says that the candidate witnesses of Type I are the fields that are not purely transcendental over $E$ (Lemma 9.89.6), and that such fields exist (Example 9.89.8).
4. (C4) A bullet in the Status of Section 9.86 records the corrections C1 and C2.
5. (C5) The paragraph after Corollary 9.87.23 now says that (H1b) and (H1c) at one level give the problems of bounded degree only, and that M($F_{ex}$) needs the open degree reduction over the states of $F_{ex}$ in addition (Proposition 9.89.5).
6. (C6) Section 9.87, What stays open, item 5, now names the degree reduction over the states of $F_{ex}$, and it says that the form over $\operatorname{Ext}(F_{ex})$ is false.
7. (C7) A bullet in the Status of Section 9.87 records the corrections C5 and C6.

Status: a remark of this project from the h4 research notes, checked by the referee report on them, which gives the texts of the corrections. We use its repairs R11 and R12.

This statement is not in Lean.

### Part C. The smallest choice, two questions and the exercises

We now compute everything at the smallest choice of Example 9.84.12. All the numbers below come from Proposition 9.87.11, part 1.

**Example 9.89.13 (the smallest choice).** Take $m = 2$, $p = 2$, $q_1 = 16$, $\gamma = (1, \sqrt2)$ and $\zeta = 1$, so $q_2 = 256$, $\theta_1 \in (1/15, 1/15 + 1/16)$ and $\theta_2 \in (1/255, 1/255 + 1/256)$. Take the level $n = 2$.

1. The numbers. $[V_2 : U] = [G_2 : F] = |W_2| = 256$, and $\deg\Phi_2 = 256$. For each of the $255$ elements $w \ne 0$ of $W_2$,
$$\nu(P(w)) = \chi_1 = 1 + \frac{256\,\theta_1}{255} \in (1.0669, 1.1297),$$
and $\nu(t_1 - b_2) = 2 + \theta_2 + \sigma_3$.
2. The bound $\delta_2 \le \chi_1$. Let $c \in U$ with $\nu(t_1 - c) > \chi_1$. Since $\nu(t_1 - b_2) = 2 + \theta_2 + \sigma_3 > \chi_1$, we get $\nu(b_2 - c) \ge \min(\nu(t_1 - b_2), \nu(t_1 - c)) > \chi_1$. Let $N(U)$ be the henselization of $U$ inside $\mathbb{M}$. By Proposition 9.86.9, parts 1, 2 and 5, the element $b_2$ is separable over $N(U)$, and its conjugates over $N(U)$ are the elements $b_2 + P(w)$, $w \in W_2$. So the largest distance from $b_2$ to another conjugate is $\max_{w \ne 0}\nu(P(w)) = \chi_1 < \nu(b_2 - c)$. Krasner's lemma gives $b_2 \in N(U)(c) = N(U)$. But $r_2 \in U(b_2) = V_2$ by Proposition 9.86.9, part 2, so $N(U)(r_2) = N(U)$. This contradicts $[N(U)(r_2) : N(U)] = 256$ (Proposition 9.86.9, part 5). So $\nu(t_1 - c) \le \chi_1$ for every $c \in U$, and $\delta_2 = \sup_{c \in U}\nu(t_1 - c) \le \chi_1 < 1.1297$.
3. The level $n_0(1) = 2$. Take $\pi_1 = x_1^2x_2^{-1} \in K_0$. Its value is $\gamma_1 = 2 - \sqrt2 \approx 0.586 > 0$. Then $\delta_2 + \gamma_1 < 1.1297 + 0.5858 < 2 = 2\zeta$. So $n_0(1) = 2$ satisfies the condition of Theorem 9.86.15 for $D = 1$.
4. The windows. For a problem $\Pi'$ of degree $1$, the proof of Theorem 9.86.15 takes $\pi = \pi_1^N$ with $\lambda \le \nu(\pi) < \lambda + \gamma_1$ and $\lambda \le \delta_2$. So $\nu(\pi) < \delta_2 + \gamma_1 < 1.72 < 2 < \nu(t_1 - b_2)$, and $\nu(\omega) > 0$. For example, the problems $(A_0, \emptyset, \{t_1\})$ and $(A_0, \emptyset, \{t_1 - c\})$ with $c \in U$ have degree $1$ when $A_0$ is generated by elements of degree at most $1$ in $t_1$ over $U$.
5. The value of $\Phi_2(t_1)$. By Proposition 9.86.9, part 3,
$$\nu(\Phi_2(t_1)) = (2 + \theta_2 + \sigma_3) + 255\,\chi_1 = 257 + 256\,\theta_1 + \theta_2 + \sigma_3,$$
while $\Phi_2(b_2) = 0$.
6. The failure of DR($1$). Let $(A_0, D_0)$ be a state of $F_{ex}$, and put $\Pi = (A_0, D_0, \{\Phi_2(t_1)\})$. Each problem of degree $1$ is solved by a special state of $G_2$ centered at $b_2$, and by Lemma 9.89.1, part 1, $\Phi_2(t_1)$ is not a monomial of this state. So DR($1$) is false, as Theorem 9.89.2 says. Here the level $n_0(1) = 2$ comes from item 2, and not from Proposition 9.86.13.
7. The level of $\Pi$ itself. $\Phi_2(t_1)$ has degree $256$ in $t_1$, so $\Pi$ has no degree below $256$. Theorem 9.86.15 needs a level $n$ with $n\zeta \ge \delta_{D+1} + \gamma_1$ for a degree $D \ge 256$ of $\Pi$. Since $[U(b_2) : U] = 256 < D + 1$, $\delta_{D+1} \ge \nu(t_1 - b_2) > 2$. So $n \ge 3$.
8. A check of Lemma 9.89.1, part 2. Let $f = X - c$ with $c \in U$, and $b = b_2$. By item 2, $\nu(t_1 - c) \le \chi_1 < \nu(t_1 - b_2)$, so $\nu(b_2 - c) = \nu(t_1 - c)$. This is the necessary condition of Lemma 9.89.1, part 2. So part 2 never stops a problem of degree $1$ at the level $2$, as Theorem 9.86.15 requires.
9. The Artin-Schreier field. Example 9.89.8 with $p = 2$ gives $G = F(s)$ with $s^2 + s = y_2^3$ and $s = \sum_{i \ge 0}(y_2^3)^{2^i} \in F^h$. Here $[G : F] = 2$, and $G$ is not purely transcendental over $E$. Also $G = U'(t_1)$ with the elliptic function field $U' = K_0(y_2, s)$ over $K_0$, so M$^h$($G$) holds by Proposition 9.89.10.
10. The compositum. The element $s$ does not lie in $G_2$. Otherwise $G \subseteq G_2 = E(r_2)$ with $r_2 \in F^h$, and Lemma 9.89.6 would make $G$ purely transcendental over $E$. So $X^2 + X - y_2^3$ has no root in $G_2$, it is irreducible over $G_2$, and $[G_2G : F] = 2 \cdot 256 = 512$. The field $G_2G = F(r_2, s) = V_2(s)(t_1)$ is not purely transcendental over $E$, by Lemma 9.89.6, since it contains $G$. The field $V_2(s)$ is finite over $U$ inside $F^h$. So M$^h$($G_2G$) holds by Proposition 9.89.10.

Since $m = 2$ here, M($F_{ex}$) holds for this choice (Theorem 9.92.5). So $F_{ex}$ is not a counterexample, and the fields $G$ and $G_2G$ of items 9 and 10 are not needed as witnesses of Type I. Items 1 to 8 stay correct, and item 6 still shows that DR($1$) is false.

Status: an example of this project from the h4 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R4 for item 2. Items 1 to 8 do not use Proposition 9.86.13. They still use the proof of Theorem 9.86.15. It rests on Proposition 9.86.9, Theorem 9.87.9, Proposition 9.87.11, Theorem 9.86.15, Lemma 9.89.1, Krasner's lemma [EP], Example 9.89.8 and Proposition 9.89.10.

This statement is not in Lean.

The fields $G$ and $G_2G$ of items 9 and 10 are the smallest explicit candidates for a witness of Type I. Whether M($G$) or M($G_2G$) holds is open. The next two questions make the open points of Parts A and B precise.

**Question 9.89.14 (the degree reduction over the states of $F_{ex}$).** Is there a number $d_0 \ge 1$ such that DR$_F$($d_0$) holds?

Status: a question of this project from the h4 research notes, checked by the referee report on them.

This statement is not in Lean.

By Proposition 9.89.5, part 5, the question has content only when M$_{\le d_0}$($F_{ex}$) holds, and then a positive answer gives M($F_{ex}$). By Proposition 9.89.5, part 3, a positive answer together with (H1b) and (H1c) at the one level $n_0(d_0)$ for the problems of degree at most $d_0$ gives M($F_{ex}$).

For $m = 2$, Theorem 9.92.5 proves M($F_{ex}$) without this question. The question stays open.

**Question 9.89.15 (M off the rational fields).** Let $U' = K_0(y_2, s)$ be the field of Example 9.89.8. Does M($U'(t_1)$) hold?

Status: a question of this project from the h4 research notes, checked by the referee report on them.

This statement is not in Lean.

A positive answer together with a failure of M($F_{ex}$) makes $F_{ex}$ a counterexample of Type I (Proposition 9.89.10, part 1). A negative answer makes $U'(t_1)$ a counterexample to Question 9.85.25, since it has M$^h$. So either answer settles something about Question 9.85.25. For $m = 2$, M($F_{ex}$) holds (Theorem 9.92.5), so the first case does not arise there. The question stays open.

### Exercises

1. Check that $\nu(\Phi_2(t_1)) = 257 + 256\theta_1 + \theta_2 + \sigma_3$ in Example 9.89.13. *Hint:* use Proposition 9.86.9, part 3, and Theorem 9.87.9, part 1, at $n = 2$: all $255$ elements $w \ne 0$ lie in $W_2^{(1)}$. Then $255\chi_1 = 255 + 256\theta_1$.
2. Show that $[G_2G : F] = 512$ in Example 9.89.13. *Hint:* if $s \in G_2$, then $E \subsetneq G \subseteq E(r_2)$. Use Lemma 9.89.6 and Example 9.89.8, part 2. An Artin-Schreier polynomial without a root in a field is irreducible over it.
3. Show that Lemma 9.89.1, part 1, fails if $\omega$ is added to the parameter set. Give a condition on $f'(b)\pi$ under which $f(t)$ is a monomial of $(T, D_V \cup \{\omega\})$ when $f(b) = 0$. *Hint:* write $f(t) = \sum_{i \ge 1}f^{[i]}(b)\pi^i\omega^i = \omega\,h(\omega)$ with the Hasse derivatives $f^{[i]}$. If $f'(b)\pi \in R_V^\times$ and $f^{[i]}(b)\pi^i \in R_V$ for all $i \ge 2$, then $h(\omega)$ is a unit of $T$. The case $f = X - b$ gives $f(t) = \pi\omega$.
4. Show that $\Phi_2(X) = L(X) - L(b_2)$, where $L$ is the additive polynomial with the roots $P(w)$, $w \in W_2$. *Hint:* $P$ is additive, so $P(W_2)$ is a group, and the polynomial $L(X) = \prod_{w \in W_2}(X - P(w))$ is additive. Then $\Phi_2(X) = L(X - b_2) = L(X) - L(b_2)$.
5. Show that the hypothesis of Proposition 9.89.5, part 6, implies M($F_{ex}$). Deduce that part 6 does not answer Question 9.89.14 without M($F_{ex}$). *Hint:* $F_{ex}$ has a state by (T6). Compare the hypothesis with Definition 3.45.3. For the second claim, use Proposition 9.89.5, part 5.

### What stays open

1. M($F_{ex}$). For $m = 2$ it holds (Theorem 9.92.5). For $m \ge 3$ it holds for the paddings of fields with $m = 2$, and it is conditional otherwise (Remark 9.92.12).
2. Type I or Type II at $F_{ex}$, if M($F_{ex}$) fails. The smallest candidates for a witness of Type I were the fields $G$ and $G_2G$ of Example 9.89.13. For $m = 2$ there is no failure (Corollary 9.92.7, part 7), so the question is left only for $m \ge 3$.
3. M($U'(t_1)$) for a field $U'$ of positive genus over $K_0$, such as $U' = K_0(y_2, s)$ (Question 9.89.15). This needs a descent tool for an immediate extension with $\operatorname{dist}(t_1, U'^{ac}) = \infty$ and a base that is not rational.
4. DR$_F$($d_0$) for some $d_0$ (Question 9.89.14). Heuristic, not a proof: assume M$_{\le d_0}$($F_{ex}$). We expect that the problem $\Pi$ of Theorem 9.89.2 has no problem $\Pi'$ as in DR$_F$($d_0$). This would give a failure of M($F_{ex}$) only if DR$_F$ were also necessary for M($F_{ex}$), and this is not known. So the expectation is about DR$_F$, not about M.
5. Whether SD($G_n/F_{ex}$) for one $n$ gives M($F_{ex}$). Theorem 9.89.2 shows that the special states of one level that are centered at $b_n$ do not serve all problems. A special state of $G_n$ can have any center $b \in V_n$, and Lemma 9.89.1 does not exclude a center that is not a root of $\Phi_n$. So a proof would need other states of $G_n$.
6. Whether M($F_{ex}$) implies the hypothesis of Corollary 9.87.23 (Remark 9.89.11, item 4). For $m = 2$ both hold (Theorem 9.92.5).
7. The oblique presentation of an Artin-Schreier field. Heuristic, not checked: take $\alpha = x_1y_2^{p+1}$ in place of $y_2^{p+1}$ in Example 9.89.8, and let $s$ be the root of $X^p - X - \alpha$ with $\nu(s) > 0$. Then $x_1 = (s^p - s)/y_2^{p+1}$, so $G = F(s) = B'(s)$ with $B' = k(x_2, \dots, x_m, t_1, y_2)$. This looks like an oblique base of Part E of Section 9.79, but this needs a check against Proposition 9.79.17. If M($G$) holds and M($F_{ex}$) fails, Proposition 9.89.7 gives $\operatorname{dist}(s, B'^{ac}) = \infty$. We have not computed this distance. If it is finite, this field $G$ is not a witness of Type I.

### What this section does not prove

1. It does not prove M($F_{ex}$), and it does not prove that M($F_{ex}$) fails. Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5).
2. It does not decide the type of a failure of M($F_{ex}$). It does not prove M for any field of $\operatorname{Ext}(F_{ex})$ that is not purely transcendental over $E$.
3. It does not prove or refute DR$_F$($d_0$) for any $d_0$ with M$_{\le d_0}$($F_{ex}$).
4. It does not prove that the special states of one level cannot serve all problems. It proves this only for the special states centered at $b_n$.
5. It does not formalize any of its statements in Lean.

### The next step

Take the smallest choice and the field $G = F(s)$ with $s^2 + s = y_2^3$ of Example 9.89.13. Decide whether M($G$) holds, or at least whether a problem of $F_{ex}$ that no state of $F_{ex}$ solves can be solved by a state of $G$. The base $U' = K_0(y_2, s)$ is an elliptic function field over $K_0$, and $t_1$ is at infinite distance from $U'^{ac}$. So a new descent tool is needed. In parallel, decide whether the problem $\Pi = (A_0, D_0, \{\Phi_2(t_1)\})$ of Example 9.89.13 has a problem $\Pi'$ of degree $1$ as in DR$_F$($1$), under the hypothesis M$_{\le 1}$($F_{ex}$).

### Status

- Lemmas 9.89.1, 9.89.6 and 9.89.9, Theorem 9.89.2, Propositions 9.89.5, 9.89.7 and 9.89.10, Definition 9.89.4, Examples 9.89.8 and 9.89.13, Remarks 9.89.3, 9.89.11 and 9.89.12, and Questions 9.89.14 and 9.89.15 are results, definitions, examples, remarks and questions of this project from the h4 research notes, checked by the referee report on them, which found them correct after its repairs. The heuristics are only in What stays open, items 4 and 7.
- Repairs used: R1 in the Status of Theorem 9.89.2; R2 after Lemma 9.89.1; R3 in Remark 9.89.3, item 2; R4 in Example 9.89.13, item 2, and Exercise 4; R5 by leaving out the third test of the research notes; R6 in Proposition 9.89.5, parts 5 and 6, and in What stays open, item 4; R7 in Proposition 9.89.10, part 2; R8 by leaving out an opinion on (H1b), (H1c) and DR$_F$; R9 in Example 9.89.8; R10 in Remark 9.89.11, item 3; R11 and R12 in the corrections to Sections 9.86 and 9.87 (Remark 9.89.12); R13 throughout, with $d_0$ for the degree bound.
- Left out: the names "Type A-I" and "Type A-II", whose content is Remark 9.89.11, item 1, because they clash with Definition 9.86.17; the conditional corollary on row E3 as a corollary, which is now Remark 9.89.11, item 3; all citations of unwritten notes; the third test of the research notes (repair R5); the oblique remark after their Example 3.5 as a statement, which is now What stays open, item 7; a bullet on Theorem 3.58.7, which was not checked; an opinion that neither (H1b) nor (H1c) implies DR$_F$ (repair R8); a sentence on Theorem 9.88.10, part 3 (repair R10); the heuristic against DR$_F$ without the qualification of repair R6; and the summary in Section 1 and the plan in Section 6 of the research notes, which the referee report replaces.
- Relativity: Theorem 9.89.2 and Proposition 9.89.5 are relative to Theorem 9.86.15, so to Proposition 9.86.13 and Lemma 9.14.9. Proposition 9.89.7 is relative to Theorem 9.4.6. Proposition 9.89.10, part 1, is relative to Theorem 9.85.14 and Theorem 4.1.1. Lemma 9.89.9 uses Lemma 3.45.8 through Proposition 9.86.18, part 2. Example 9.89.13, items 1 to 8, does not use Proposition 9.86.13.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation and one classical fact. The observation is Lemma 9.89.1: a ring of the special form $R_V[\omega]_{(\mathfrak m, \omega)}$ cannot make a polynomial in $t$ that vanishes at its center into a monomial, because $\omega$ is not a parameter. This is why the level theorem of Section 9.86, which is uniform in the degree, cannot be combined with a degree reduction over the states of the extensions. The classical fact is Lüroth's theorem, which turns the condition of Proposition 9.86.20 into the question whether a field is rational over $E$, and the genus of an Artin-Schreier curve, which answers this question for the simplest fields.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma for the root $s$ in Example 9.89.8, and Krasner's lemma in Example 9.89.13, item 2.
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Chapter VI, Theorem 6.4 (an Artin-Schreier polynomial is irreducible if it has no root), in Example 9.89.8 and Example 9.89.13.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter III, Proposition 9.3 (flat base change for cohomology), for the genus in Proposition 9.89.10, part 2, and Chapter IV, Section 4 (plane cubics), in Example 9.89.8, part 4.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: Section 6.7 (regularity and separable base change), in Proposition 9.89.10, part 2.
- [Stacks] The Stacks project. Used: a separable field extension is a regular ring map, for the base change in Proposition 9.89.10, part 2.

Two further standard references are used for classical facts. H. Stichtenoth, Algebraic Function Fields and Codes, second edition, Springer, 2009: Proposition 1.6.3 (a function field of genus $0$ with a place of degree one is rational), in Proposition 9.89.10, part 2, and Proposition 3.7.8 (the genus of an Artin-Schreier extension), in Example 9.89.8. B. L. van der Waerden, Algebra, Volume I, Chapter 10: Lüroth's theorem, in Lemma 9.89.6.

Cross-references: Theorem 9.86.15, Remark 9.86.16, Definition 9.86.17, Proposition 9.86.18, Proposition 9.86.20, Proposition 9.87.14, Corollary 9.87.23, Theorem 9.85.14, Theorem 9.79.14, Theorem 9.4.6, Remark 9.88.23 and Theorem 9.88.13.
