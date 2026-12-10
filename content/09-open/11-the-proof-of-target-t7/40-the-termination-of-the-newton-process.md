---
title: The termination of the Newton process
nodes: []
sources: [Mat, Ful93, Abh56s, Kuh-book, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The termination of the Newton process

Problem 11.38.13, part 1, asks for $m = 2$ if the Newton process of Definition 11.38.10 stops. Remark 11.38.12 says that no invariant is known that drops at each degenerate step, not even for $m = 1$. This section answers the same question for $m = 1$, and it proves a part of it for each $m$. It also shows, for $p = 2$, that no function of the finite data $(F, \nu(x), \nu(t), c)$ of a pair can drop at each step, and it states the smallest open case for $m = 2$. Problem 11.38.13 stays open for $m = 2$.

The plan has four parts. First, a simple invariant, the height of the leading line, never grows, and it drops at each step whose kernel vector has a last coordinate of absolute value at least $2$ (Lemma 11.40.3). So in a process that does not stop, all steps from some point on have a kernel vector of the form $(-n, 1)$. Second, if also $n \in \mathbb{N}^m$, the step is a *chain step*: the parameters $x$ stay the same and only $t$ changes (Definition 11.40.1). A sequence of chain steps that never stops defines a power series $\psi \in k[[x]]$, and the valuation $\nu$ on $k(x, t)$ is the order of $g(x, \psi)$ (Lemma 11.40.5). Third, we split into two cases. If $f(x, \psi)$ is not a series in $x^p$, a derivative bounds the number of steps (Lemma 11.40.6). If it is, a second invariant, the defect $D$, drops until the leading lines become very simple (Lemma 11.40.7), and then a rigidity lemma shows that $\psi$ is algebraic over $k(x)$ (Lemma 11.40.8). This contradicts the transcendence of $\psi$. So there is no infinite chain process, for each $m$ (Theorem 11.40.9), and each Newton process with $m = 1$ that uses chain steps stops (Theorem 11.40.10). Fourth, an explicit algebraic series $\sigma$ in characteristic $2$ gives a formal process that never stops (Example 11.40.13). Small changes of $\sigma$ give valuations whose processes stop, but only after as many steps as we like (Proposition 11.40.14). So in characteristic $2$ no function of the data $(F, \nu(x), \nu(t), c)$ of a pair with $m = 1$, with values in a well-ordered set, drops at each chain step. A proof of termination must use that $\nu$ is a valuation of $k(x, t)$, that is, that the arc is transcendental, and our proof does so in the last step.

For $m = 1$ local uniformization is Abhyankar's theorem [Abh56s], and each step with $m = 1$ is unobstructed by Theorem 11.35.6, which uses the monomial Jacobian statement in dimension two (Theorem 11.11.9). For $m = 2$ local uniformization is also known (Volume 3, Theorem 4.1.5). So all results of this section are about the method of Section 11.38, and none of them gives a new case of local uniformization.

### The setting

We use the Setting of Section 11.8 and the notation of Sections 11.35 and 11.38. So $k$ is an algebraically closed field of characteristic $p > 0$, $(E, \nu)$ is in the Setting with $m \ge 1$, and $a \in E \setminus E^p$. A good ring $R$ of $E$ (Definition 3.50.1) has parameters $(x, t) = (x_1, \dots, x_m, t)$, and $w(A) = \sum_iA_i\nu(x_i)$ for $A \in \mathbb{Z}^m$. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, so $w$ is injective on $\mathbb{Z}^m$. A *pair* is a pair $((x, t), f)$ of the parameters of a good ring $R$ and an element $f \in E^p(a) \cap k[x, t] \setminus E^p$, with its polynomial expansion $f = \sum_{\alpha\in F}u_\alpha x^{\alpha_x}t^{\alpha_t}$, where $\alpha = (\alpha_x, \alpha_t) \in \mathbb{N}^m \times \mathbb{N}$ and $u_\alpha \in k^\times$. As in Theorem 11.38.8, $F' = F \setminus p\mathbb{Z}^{m+1}$ and $f'$ is the sum of the terms of $f$ with exponents in $F'$. The set $F'$ is not empty, because $f \notin E^p$ (proof of Theorem 11.38.8, part 3). The weight is $w_1(\alpha) = w(\alpha_x) + \alpha_t\nu(t)$, and $\ker w_1 = \mathbb{Z}r_0$.

The pair *stops* (Definition 11.38.10) if the leading line of $f'$ is nondegenerate or if $w_1$ is constant on $F'$. If it stops, the step is unobstructed (Theorem 11.38.8). We write $g$ for the smallest value of $w_1$ on $F'$, $F'_0$ for the leading line of $f'$, $\alpha_0$, $q$ and $K = \deg q$ as in Definition 11.38.7, and $a(r_0) = |r_{0,m+1}|$ for the absolute value of the last coordinate of $r_0$. If $r_{0,m+1} = 0$, then $w(r_{0,x}) = 0$, so $r_0 = 0$. So $a(r_0) \ge 1$.

For a series $\phi = \sum_A\phi_Ax^A \in k[[x]]$ with $\phi \ne 0$, we put $w(\phi) = \min\{w(A) : \phi_A \ne 0\}$. The minimum exists, because for each $C$ only finitely many $A \in \mathbb{N}^m$ have $w(A) \le C$. It is reached at one exponent, because $w$ is injective. We call this exponent the *initial exponent* of $\phi$ and the term the *initial term*. The initial term of a product is the product of the initial terms. So $w$ is a valuation of $k[[x]]$, and it extends to the fraction field $\mathcal{K} = \operatorname{Frac}k[[x]]$. Each element of $\mathcal{K}^\times$ has an initial term $\lambda x^A$ with $A \in \mathbb{Z}^m$, the quotient of the initial terms of a numerator and a denominator. We write $\partial_i$ for the derivative $\partial/\partial x_i$ on $k[[x]]$ and on $\mathcal{K}$. A series $\phi \in k[[x]]$ lies in $k[[x^p]] = k[[x_1^p, \dots, x_m^p]]$ if and only if $\partial_i\phi = 0$ for each $i$.

### The chain step

**Definition 11.40.1 (chain steps and formal chain processes).** Let $((x, t), f)$ be a pair on a good ring $R$ that does not stop.

1. Let $\nu(t) = w(n)$ with $n \in \mathbb{N}^m \setminus \{0\}$. Then $r_0 = (-n, 1)$ and $\zeta = t/x^n$. Let $c \in k^\times$ be the residue of $\zeta$, let $t' = \zeta - c$ and $N \in \mathbb{N}$. The *chain step* gives the new pair $((x, t'), f_1)$ with $f_1 = \zeta^{pN}f'$, written as a polynomial in $(x, t')$ by $t = x^n(c + t')$.
2. An *extended Newton process* is a finite or infinite sequence of pairs in which each pair does not stop and is followed by the result of a Newton step (Definition 11.38.10) or of a chain step. A *chain process* is one in which all steps are chain steps.
3. Let $\sigma = \sum_{i\ge0}c_ix^{M_{i+1}} \in k[[x]]$ with $c_i \in k^\times$, $M_0 = 0$, and $n_i = M_{i+1} - M_i \in \mathbb{N}^m \setminus \{0\}$ for each $i \ge 0$. We say that $\sigma$ has *chain support*. Put $\tau_j = \sum_{i\ge j}c_ix^{M_{i+1} - M_j}$, so $\tau_0 = \sigma$ and $\tau_j = x^{n_j}(c_j + \tau_{j+1})$. Let $F_0 \in k[x, t] \setminus k[x^p, t^p]$. The *formal chain process* of $(\sigma, F_0)$ is the sequence of polynomials $F_j \in k[x, t_j]$ with $F_{j+1} = \zeta_j^{pN_j}F_j'$, $\zeta_j = c_j + t_{j+1}$, written by $t_j = x^{n_j}(c_j + t_{j+1})$, for choices $N_j \in \mathbb{N}$. Here $F_j'$, the leading line and the condition to stop are those of Definition 11.38.10 for the weight $w_{1,j}(\alpha) = w(\alpha_x + \alpha_tn_j)$ and the residue $c_j$. The sequence ends at the first pair that stops. It also ends at $j$ if $F_j \in k[x^p, t_j^p]$, so that $F_j'$ is empty. Under the hypotheses of Lemmas 11.40.6 and 11.40.7 this does not happen.

This statement is not in Lean.

Status: a definition of this project.

For $m = 1$ each $n \in \mathbb{Z}$ with $w(n) > 0$ lies in $\mathbb{N}$. So for $m = 1$ a chain step is possible exactly when $a(r_0) = 1$. For $m \ge 2$ the condition $n \in \mathbb{N}^m$ is a real restriction, and it is the place where $m = 2$ stays open (Remark 11.40.15).

**Lemma 11.40.2 (the chain chart).** In Definition 11.40.1, part 1, the ring $R' = R[\zeta]_{\mathfrak{p}}$ with $\mathfrak{p} = \mathfrak{m}_\nu \cap R[\zeta]$ is a good ring of $E$ with the parameters $(x, t')$, and $R \subseteq R'$. The element $f_1$ lies in $E^p(a) \cap k[x, t'] \setminus E^p$, so $((x, t'), f_1)$ is a pair. In the notation of Section 11.38 the chain chart has $\beta_i = e_i$ for $i \le m$, and $b(\alpha) = \alpha_x + \alpha_tn$ and $c'(\alpha) = \alpha_t$. It is a monomial chart in the sense of Section 11.38, and so the chain step is a Newton step, if and only if $b(\alpha - \alpha_0) \in \mathbb{N}^m$ for each $\alpha \in F'$. This holds if $m = 1$.

This statement is not in Lean. Good rings are `Singularity.IsGoodRing`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 3.50.3 and Lemma 3.50.2.

*Proof.* We apply Lemma 3.50.3 with $L = E$, $d = m + 1$, $e = 1$, $\xi_1 = \zeta$ and $\lambda_1 = c$. The value $\nu(\zeta) = \nu(t) - w(n) = 0$ is not negative. The ring $C = R[\zeta]$ lies between $R$ and $E$, so $T = C_{\mathfrak{p}}$ has the fraction field $E$. In $P = R[X]_{\mathfrak{n}}$ with $\mathfrak{n} = (x, t, X - c)$ take the one relation $h_1 = t - x^nX$ and the $m + 1$ elements $g = (x_1, \dots, x_m, X - c)$. Then $\pi(h_1) = t - x^n\zeta = 0$, and $t = h_1 + x^nX$ with $x^n \in (x_1, \dots, x_m)$, because $n \ne 0$. So $(h_1, g)$ generates $\mathfrak{n}P$, and $1 + (m + 1) = d + e$. Lemma 3.50.3 says that $R' = T$ is a regular local ring with the regular system of parameters $(x, \zeta - c)$, essentially of finite type over $k$, dominated by $\nu$, with fraction field $E$, and $R \subseteq R'$. The values $\nu(x_i)$ do not change, so $R'$ is a good ring with the parameters $(x, t')$.

For $\alpha \in F'$ we have $x^{\alpha_x}t^{\alpha_t} = x^{\alpha_x + \alpha_tn}\zeta^{\alpha_t}$ with $\alpha_x + \alpha_tn \in \mathbb{N}^m$ and $\alpha_t \ge 0$. So $f_1 \in k[x, \zeta] = k[x, t']$. The difference $f - f'$ is a $p$-th power, as in the proof of Theorem 11.38.8, part 3, and $\zeta^{pN}$ is a $p$-th power. So $f_1 \in E^p(a)$, and $f_1 \notin E^p$ because $f' \notin E^p$.

The identity $\alpha = \sum_i(\alpha_{x,i} + \alpha_tn_i)e_i + \alpha_t(-n, 1)$ gives $b$ and $c'$. The vectors $(e_1, \dots, e_m, r_0)$ form a basis of $\mathbb{Z}^{m+1}$, the values $w_1(e_i) = \nu(x_i)$ are positive and linearly independent, and $b(e_i) = e_i$ and $b(e_{m+1}) = n$ lie in $\mathbb{N}^m$. So properties 1 to 3 of Lemma 3.50.2 hold for $\Sigma = \{e_1, \dots, e_{m+1}\} \cup \{\alpha - \alpha_0 : \alpha \in F'\}$ if and only if $b(\alpha - \alpha_0) \in \mathbb{N}^m$ for each $\alpha \in F'$. For $m = 1$ we have $w_1(\alpha - \alpha_0) = b(\alpha - \alpha_0)\nu(x_1) \ge 0$, so $b(\alpha - \alpha_0) \ge 0$. $\square$

Two facts make the chain step useful. First, it follows the valuation: for $m = 1$ the ring $R'$ is the ring that $n$ quadratic transforms of $R$ along $\nu$ give (Exercise 2). So a chain process is the sequence of the local rings of the centers of $\nu$ on a sequence of point blow-ups, together with one element $f_j$ on each of them. Second, the parameters $x$ do not change. Only $t$ changes, and the changes of $t$ are recorded by one power series. This is the content of Lemma 11.40.5.

### The height of the leading line

Let $((x, t), f)$ be a pair whose leading line $F'_0$ is degenerate. We call $h = \max\{\alpha_t : \alpha \in F'_0\}$ the *height* of the pair, and $l = \min\{\alpha_t : \alpha \in F'_0\}$. The points $\alpha_0 + kr_0$ of the line have $\alpha_t = \alpha_{0,t} \pm ka(r_0)$, and $q$ has terms of degree $0$ and $K$. So $h = l + a(r_0)K$.

**Lemma 11.40.3 (the height does not grow).** Let $((x, t), f)$ be a pair on a good ring that does not stop, so that its leading line is degenerate, and let $((x', t'), f_1)$ be the result of a Newton step or of a chain step. Let $h$ be the height of the first pair, let $a = a(r_0)$, and let $h_1$ be the largest $\alpha_t$ on the leading line of $f_1'$.

1. $K \ge 1$, and so $h \ge 1$.
2. Let $e_0 = b(\alpha_0)$, and let $\mu$ be the order at $c$ of $q$ if the line is of the first kind, and $1$ plus the order at $c$ of the Laurent polynomial $Q'$ if it is of the second kind. Then $Q' \ne 0$ in the second kind, $p \nmid \mu$ in the second kind, $f_1'$ has the term with the exponent $(e_0, \mu)$, and $h_1 \le \mu$.
3. $h_1 \le h$, and $h_1 < h$ if $a \ge 2$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.38.8 and Exercise 1 of Section 11.35.

*Proof.* Part 1. If $K = 0$, the line is one point $\alpha_0 \notin p\mathbb{Z}^{m+1}$, and it is nondegenerate by the remark after Definition 11.38.7. So $K \ge 1$, and $h \ge aK \ge 1$.

Part 2. As in the proof of Theorem 11.38.8, $f_1 = x'^{e_0}\tilde Q(\zeta) + \sum_{\alpha\notin F'_0}u_\alpha x'^{b(\alpha)}\zeta^{pN + c'(\alpha)}$ with $\tilde Q(\zeta) = \zeta^{pN}Q(\zeta)$, a polynomial in $\zeta$. For $\alpha \notin F'_0$ we have $w'(b(\alpha)) = w_1(\alpha) > w_1(\alpha_0) = w'(e_0)$, where $w'$ is the weight of the parameters $x'$. So $b(\alpha) \ne e_0$, and the terms of $f_1$ in the column $x'^{e_0}$ are exactly the terms of $x'^{e_0}\tilde Q(c + t')$. Each point $(b, j)$ of $f_1$ has $w'(b) \ge w'(e_0)$.

First kind. Here $e_0 \notin p\mathbb{Z}^m$, so no term of the column $e_0$ is removed in $f_1'$. The factor $\zeta^{pN + s}$ is a unit of $k[\zeta]$ localized at $\zeta = c$, because $c \ne 0$. So the lowest power of $t'$ in $\tilde Q(c + t')$ is $t'^\mu$ with $\mu = \operatorname{ord}_cq$.

Second kind. Here $e_0 \in p\mathbb{Z}^m$, and a term $x'^{e_0}t'^j$ is removed if and only if $p \mid j$. Each point of the line is $\alpha = (s + k_\alpha)r_0 + p\gamma$. If $p \mid s + k_\alpha$, then $\alpha \in p\mathbb{Z}^{m+1}$, which is false for $\alpha \in F'$. So the coefficients $(s + k_\alpha)u_\alpha$ of $Q' = \sum_\alpha(s + k_\alpha)u_\alpha\zeta^{s + k_\alpha - 1}$ are not $0$, and $Q' \ne 0$. Write $\tilde Q(c + t') = \sum_j\tilde q_jt'^j$. Then $\frac{d}{dt'}\tilde Q(c + t') = \sum_jj\tilde q_jt'^{j-1}$, and it equals $\zeta^{pN}Q'(\zeta)$, because $\zeta^{pN}$ is a $p$-th power. So the smallest $j$ with $p \nmid j$ and $\tilde q_j \ne 0$ is $\mu = 1 + \operatorname{ord}_cQ'$. So $p \nmid \mu$, and $(e_0, \mu)$ is a point of $f_1'$.

In both kinds the point $(e_0, \mu)$ of $f_1'$ has the value $w'(e_0) + \mu\nu(t')$. A point $(b, j)$ of $f_1'$ with $j > \mu$ has the value $w'(b) + j\nu(t') > w'(e_0) + \mu\nu(t')$. So it is not on the leading line, and $h_1 \le \mu$.

Part 3. First kind. The polynomial $q$ has degree $K$ and $q(0) \ne 0$, so $\mu \le K \le aK \le h$. If $a \ge 2$, then $\mu \le K < 2K \le h$.

Second kind. The Laurent polynomial $Q'$ is $\zeta^{s-1}$ times a polynomial of degree at most $K$, so $\operatorname{ord}_cQ' \le K$ and $\mu \le K + 1$. If $p \nmid a$, then each point of the line has $\alpha_t \equiv (s + k_\alpha)r_{0,m+1} \not\equiv 0$ modulo $p$, so $\alpha_t \ge 1$, $l \ge 1$ and $h \ge 1 + aK \ge 1 + K \ge \mu$. If also $a \ge 2$, then $h \ge 1 + 2K > 1 + K$. If $p \mid a$, then $a \ge 2$ and $h \ge aK \ge 2K \ge K + 1 \ge \mu$. Equality all along would give $a = 2$, so $p = 2$, and $K = 1$ and $\mu = 2$. This is false, because $p \nmid \mu$. So $h_1 \le \mu < h$. $\square$

**Corollary 11.40.4 (the steps with $a \ge 2$).** In an extended Newton process $((x_j, t_j), f_j)_{j\ge0}$, at most $h_0$ steps have $a(r_{0,j}) \ge 2$. If the process is infinite, then $a(r_{0,j}) = 1$ for all large $j$, that is, $\nu(t_j) = w_j(n_j)$ with $n_j \in \mathbb{Z}^m$, where $w_j$ is the weight of $x_j$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It follows from Lemma 11.40.3.

*Proof.* A step starts only at a pair that does not stop. Such a pair has a degenerate leading line, so $h_j \ge 1$ by Lemma 11.40.3, part 1. The heights do not increase, and each step with $a(r_{0,j}) \ge 2$ lowers the height by at least $1$. Let $j_1 < \dots < j_r$ be the pairs at which a step with $a \ge 2$ starts. Then $1 \le h_{j_r} \le h_0 - (r - 1)$, so $r \le h_0$. If $a(r_0) = 1$, then $r_0 = \pm(-n, 1)$ with $w(n) = \nu(t)$. $\square$

The height is close to the invariants of the characteristic polygon that Cossart and Piltant use for purely inseparable equations [CP08, CP09]: it is the height in the last variable of the edge that the valuation sees, after the $p$-th powers are removed. Corollary 11.40.4 shows that this invariant handles all steps except those with $a = 1$. For $a = 1$ it can stay constant, and Example 11.40.13 shows that this happens in an infinite formal process with $h = 1$ at each pair after the first.

### The arc of a chain process

**Lemma 11.40.5 (the arc).** Let $((x, t_j), f_j)_{j\ge0}$ be an infinite chain process on good rings $R_j$, with the data $n_j$, $c_j$ and $N_j$. Put $M_0 = 0$, $M_{j+1} = M_j + n_j$, and $\psi = \sum_{i\ge0}c_ix^{M_{i+1}} \in k[[x]]$.

1. $t = \sum_{i<j}c_ix^{M_{i+1}} + x^{M_j}t_j$ for each $j$.
2. For each $g \in k[x, t]$ with $g \ne 0$ we have $g(x, \psi) \ne 0$ and $\nu(g) = w(g(x, \psi))$. So $\psi$ is transcendental over $k(x)$, the map $\Phi \colon k(x, t) \to \mathcal{K}$ over $k(x)$ with $\Phi(t) = \psi$ is an embedding of fields, and $\nu = w \circ \Phi$ on $E_0 = k(x, t)$.
3. $\Phi(t_j) = \tau_j$, the residue of $\zeta_j = t_j/x^{n_j}$ is $c_j$, and the process is the formal chain process of $(\psi, f_0)$ with the same $N_j$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. By induction on $j$. For $j = 0$ it says $t = t_0$. The chain step gives $t_j = x^{n_j}(c_j + t_{j+1})$, so $x^{M_j}t_j = c_jx^{M_{j+1}} + x^{M_{j+1}}t_{j+1}$.

Part 2. The vectors $M_j$ grow in each step by a nonzero vector of $\mathbb{N}^m$, so $\psi$ is a well defined element of $k[[x]]$ with chain support, and $w(M_j) \ge j\varepsilon$ with $\varepsilon = \min_i\nu(x_i) > 0$. Let $\psi_{<j} = \sum_{i<j}c_ix^{M_{i+1}}$. For two polynomials $A$, $B$ we have $g(x, A + B) = g(x, A) + B\,H(x, A, B)$ with a polynomial $H$. With part 1 this gives
$$g = g(x, \psi_{<j}) + x^{M_j}t_jH_j, \qquad H_j = H(x, \psi_{<j}, x^{M_j}t_j) \in R_j.$$
So $\nu(g - g(x, \psi_{<j})) > w(M_j)$. On $k[x]$ the valuation $\nu$ equals $w$, because the values of distinct monomials are distinct. Let $\gamma = \nu(g)$, and choose $j$ with $w(M_j) > \gamma$. Then $\nu(g(x, \psi_{<j})) = \gamma$, so $w(g(x, \psi_{<j})) = \gamma$. The series $g(x, \psi) - g(x, \psi_{<j})$ lies in $(\psi - \psi_{<j})k[[x]] \subseteq x^{M_j}k[[x]]$, and all its terms have values at least $w(M_j) > \gamma$. So $w(g(x, \psi)) = \gamma$. In particular $g(x, \psi) \ne 0$. The rest follows.

Part 3. By part 1, $\Phi(t_j) = (\psi - \psi_{<j})/x^{M_j} = \tau_j$. The residue of $\zeta_j$ is the coefficient of $x^0$ in $\Phi(\zeta_j) = c_j + \tau_{j+1}$, which is $c_j$. So $\nu(t_j) = w(n_j)$, and the weights and residues of the process are those of the formal chain process. $\square$

So an infinite chain process is a power series in disguise. The valuation $\nu$ restricted to $E_0$ is the order along the formal arc $t = \psi(x)$, and the field $E$ is a finite extension of $E_0$. Each stage $j$ sees one more coefficient of $\psi$. This is the precise sense in which the process follows $\nu$.

In a formal chain process we put $\hat F_j = F_j(x, \tau_j) \in k[[x]]$, and $\hat f = \hat F_0 = F_0(x, \sigma)$. The polynomial $F_j'$ differs from $F_j$ by a $p$-th power $V_j^p$ of a polynomial $V_j \in k[x, t_j]$. Substituting $t_j = x^{n_j}(c_j + t_{j+1})$ and then $t_{j+1} = \tau_{j+1}$ gives $t_j = \tau_j$, so
$$\hat F_{j+1} = (c_j + \tau_{j+1})^{pN_j}\big(\hat F_j - V_j(x, \tau_j)^p\big).$$
By induction $\hat F_j = U_j^p\hat f + W_j^p$ with $U_j = \prod_{i<j}(c_i + \tau_{i+1})^{N_i}$, a unit of $k[[x]]$, and $W_j \in k[[x]]$. Let $g_j$ be the smallest value of $w_{1,j}$ on $F_j'$. Each term $u_\alpha x^{\alpha_x}\tau_j^{\alpha_t}$ of $F_j'(x, \tau_j)$ has only monomials with values at least $w_{1,j}(\alpha) \ge g_j$, because the initial exponent of $\tau_j$ is $n_j$. The values $g_j$ lie in $w(\mathbb{N}^m)$, because $w_{1,j}(\alpha) = w(\alpha_x + \alpha_tn_j)$.

We also need the leading part. Let $F'_{0,j}$ be the leading line of $F_j'$, with the lowest point $\alpha_0 = (E_j - \alpha_{0,t}n_j, \alpha_{0,t})$, where $E_j = b(\alpha_0)$ and $w(E_j) = g_j$. Put $P_j(\zeta) = \sum_{\alpha\in F'_{0,j}}u_\alpha\zeta^{\alpha_t}$. This is $\zeta^{\alpha_{0,t}}q(\zeta)$, and it equals the Laurent polynomial $Q$ of Definition 11.38.7 in the second kind, because $s = c'(\alpha_0) = \alpha_{0,t}$. On the line $x^{\alpha_x}t_j^{\alpha_t} = x^{E_j}\zeta_j^{\alpha_t}$. So the line contributes $x^{E_j}P_j(c_j + \tau_{j+1})$ to $F_j'(x, \tau_j)$, and the other terms have only monomials of value larger than $g_j$.

**Lemma 11.40.6 (case A: a derivative bounds the process).** Let $(F_j)$ be a formal chain process of $(\sigma, F_0)$, and assume that $\partial_i\hat f \ne 0$ for some $i$. Then $g_0 < g_1 < \dots$, and each $g_j$ is at most $w(\partial_i\hat f) + \nu(x_i)$. So the process has at most $\#\{A \in \mathbb{N}^m : w(A) \le w(\partial_i\hat f) + \nu(x_i)\}$ pairs, and it stops.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The values grow. Every point of $F_{j+1}$ is $(b(\alpha), j')$ for a point $\alpha$ of $F_j'$ and some $j' \ge 0$. If $\alpha$ is not on the line, then $w(b(\alpha)) = w_{1,j}(\alpha) > g_j$. If $\alpha$ is on the line, then $b(\alpha) = E_j$, and the column $x^{E_j}$ of $F_{j+1}$ is $x^{E_j}(c_j + t_{j+1})^{pN_j}P_j(c_j + t_{j+1})$. Its term without $t_{j+1}$ is $c_j^{pN_j}P_j(c_j)x^{E_j}$. In the first kind $P_j(c_j) = 0$, because the line is degenerate. In the second kind $E_j \in p\mathbb{Z}^m$, so this term is removed in $F_{j+1}'$. So each point of $F_{j+1}'$ has a value larger than $g_j$, and $g_{j+1} > g_j$.

The bound. The derivative $\partial_i$ kills $p$-th powers, so $\partial_i\hat F_j = U_j^p\partial_i\hat f \ne 0$ and $w(\partial_i\hat F_j) = w(\partial_i\hat f)$. In particular $\hat F_j \notin k[[x^p]]$, so $F_j \notin k[x^p, t_j^p]$ and $F_j'$ is not empty. Also $\partial_i\hat F_j = \partial_i(F_j'(x, \tau_j))$, because $\hat F_j - F_j'(x, \tau_j)$ is a $p$-th power. All monomials of $F_j'(x, \tau_j)$ have values at least $g_j$, and $\partial_i$ maps $x^A$ to $A_ix^{A - e_i}$. So $w(\partial_i\hat f) \ge g_j - \nu(x_i)$. The $g_j$ are distinct elements of $w(\mathbb{N}^m)$, and $w$ is injective. $\square$

**Lemma 11.40.7 (case B: the defect).** Let $(F_j)$ be a formal chain process of $(\sigma, F_0)$ with $\hat f \in k[[x^p]]$. Let $G_j = \partial F_j/\partial t_j$, assume $G_0(x, \sigma) \ne 0$, and let $\eta_j = w(G_j(x, \tau_j))$ with the initial exponent $\hat\eta_j$. Put $D_j = \eta_j - g_j + w(n_j)$, the *defect* of the pair $j$.

1. $G_{j+1} = \zeta_j^{pN_j}x^{n_j}G_j$. So $G_j(x, \tau_j) \ne 0$, $\hat\eta_{j+1} = \hat\eta_j + n_j$ and $\eta_{j+1} = \eta_j + w(n_j)$.
2. $D_j \ge 0$, and $D_j = 0$ if and only if $P_j'(c_j) \ne 0$.
3. $\hat F_j \in k[[x^p]]$ for each $j$. Each leading line of the first kind is degenerate. A leading line of the second kind is nondegenerate if and only if $D_j = 0$. Each pair has a height $h_j \ge 1$, where $h_j$ is the largest $\alpha_t$ on the leading line also when the line is nondegenerate.
4. If the pair $j$ does not stop, then $g_{j+1} \ge g_j + h_{j+1}w(n_{j+1})$ and $D_{j+1} \le D_j - (h_{j+1} - 1)w(n_{j+1})$.
5. If $h_j = 1$ and the pair $j$ does not stop, then the leading line is $\{(E_j, 0), (E_j - n_j, 1)\}$ with $E_j \notin p\mathbb{Z}^m$, it is of the first kind, and $D_j = 0$.
6. If $D_j = 0$ and the pairs $j$ and $j + 1$ do not stop, then $D_{j+1} = 0$, $h_{j+1} = 1$ and $E_{j+1} = E_j + n_{j+1}$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Write $F_j = F_j' + P^p$ with a polynomial $P$. Then $G_j = \partial F_j'/\partial t_j$. By the chain rule for $t_j = x^{n_j}(c_j + t_{j+1})$,
$$\frac{\partial F_{j+1}}{\partial t_{j+1}} = \zeta_j^{pN_j}\frac{\partial}{\partial t_{j+1}}F_j'(x, x^{n_j}\zeta_j) = \zeta_j^{pN_j}x^{n_j}G_j,$$
because $\zeta_j^{pN_j}$ is a $p$-th power. Substituting $\tau_{j+1}$ gives $G_{j+1}(x, \tau_{j+1}) = (c_j + \tau_{j+1})^{pN_j}x^{n_j}G_j(x, \tau_j)$. The first factor is a unit with constant term $c_j^{pN_j}$. So $G_j(x, \tau_j) \ne 0$ for each $j$ by induction. Then $G_j \ne 0$, so $F_j \notin k[x^p, t_j^p]$ and $F_j'$ is not empty.

Part 2. The element $t_jG_j$ is $\sum_{\alpha\in F_j'}\alpha_tu_\alpha x^{\alpha_x}t_j^{\alpha_t}$. Substitute $t_j = \tau_j$. The terms off the line have only monomials of value larger than $g_j$. The terms on the line give $x^{E_j}\zeta_jP_j'(\zeta_j)$ at $\zeta_j = c_j + \tau_{j+1}$, because $\zeta\frac{d}{d\zeta}\zeta^{\alpha_t} = \alpha_t\zeta^{\alpha_t}$. If $P_j'(c_j) \ne 0$, this has the initial term $c_jP_j'(c_j)x^{E_j}$ of value $g_j$. If $P_j'(c_j) = 0$, all its monomials have values larger than $g_j$. So $w(\tau_jG_j(x, \tau_j)) = w(n_j) + \eta_j$ is equal to $g_j$ if $P_j'(c_j) \ne 0$, and it is larger than $g_j$ otherwise.

Part 3. We have $\hat F_j = U_j^p\hat f + W_j^p$, and $U_j^p$, $W_j^p$ and $\hat f$ lie in $k[[x^p]]$. So $F_j'(x, \tau_j) = \hat F_j - V_j(x, \tau_j)^p$ lies in $k[[x^p]]$ too. Let the line be of the first kind, so $E_j \notin p\mathbb{Z}^m$. If $q(c_j) \ne 0$, then $P_j(c_j) \ne 0$, and $F_j'(x, \tau_j)$ has the initial term $P_j(c_j)x^{E_j}$, which is not in $k[[x^p]]$. So $q(c_j) = 0$. In the second kind $Q = P_j$, so the line is nondegenerate if and only if $P_j'(c_j) \ne 0$, that is, $D_j = 0$ by part 2. Heights: in the first kind the line is degenerate, so $h_j \ge 1$ by Lemma 11.40.3, part 1. In the second kind each point has $\alpha_t \equiv s + k_\alpha \not\equiv 0$ modulo $p$, as in the proof of Lemma 11.40.3, so $\alpha_t \ge 1$.

Part 4. Let $(b, h_{j+1})$ be the point of the leading line of $F_{j+1}'$ with the largest $\alpha_t$. As in the proof of Lemma 11.40.6, $w(b) \ge g_j$. So $g_{j+1} = w(b) + h_{j+1}w(n_{j+1}) \ge g_j + h_{j+1}w(n_{j+1})$. With part 1,
$$D_{j+1} = \eta_j + w(n_j) - g_{j+1} + w(n_{j+1}) = D_j + g_j - g_{j+1} + w(n_{j+1}) \le D_j - (h_{j+1} - 1)w(n_{j+1}).$$

Part 5. Here $a(r_0) = 1$ and $h_j = l + K = 1$. The pair does not stop, so its line is degenerate. If it were of the second kind, then $l \ge 1$ by part 3, so $K = 0$, and a line of one point outside $p\mathbb{Z}^{m+1}$ is nondegenerate. So it is of the first kind, and $K \ge 1$. So $l = 0$ and $K = 1$, the line is $\{(E_j, 0), (E_j - n_j, 1)\}$, and $E_j = b(\alpha_0) \notin p\mathbb{Z}^m$. Then $P_j(\zeta) = u_0 + u_1\zeta$ with $u_1 \ne 0$, so $P_j'(c_j) = u_1 \ne 0$ and $D_j = 0$.

Part 6. By part 4 and part 2, $0 \le D_{j+1} \le -(h_{j+1} - 1)w(n_{j+1}) \le 0$, so $D_{j+1} = 0$, $h_{j+1} = 1$ and $g_{j+1} = g_j + w(n_{j+1})$. The point $(b, 1)$ of the new line has $w(b) = g_{j+1} - w(n_{j+1}) = g_j$. By part 5 for $j + 1$ the new line is $\{(E_{j+1}, 0), (E_{j+1} - n_{j+1}, 1)\}$. So $w(E_{j+1} - n_{j+1}) = g_j = w(E_j)$, and $E_{j+1} = E_j + n_{j+1}$, because $w$ is injective. $\square$

The defect $D_j$ compares two derivatives along the arc: $t_j\partial_{t_j}f_j$ and the leading part of $f_j$. It is $0$ exactly when the leading part has a simple behavior in $t_j$. Part 4 is a decreasing invariant, but it decreases only while the height is at least $2$. When $h_j = 1$ the invariants $h$ and $D$ both stay constant, and we need a new idea.

### The rigidity lemma

The idea is that in the last regime the arc is rigid. The function $\hat F_j$ is a series in $x^p$, the derivative $\partial_tF_j$ along the arc has a known initial exponent, and the exponents of the arc avoid one class modulo $p$. These three facts force the arc to be algebraic.

**Lemma 11.40.8 (rigidity).** Let $F \in k[x, t]$, let $\phi \in k[[x]]$, and let $\hat\eta \in \mathbb{N}^m$. Assume:

1. $F(x, \phi) \in k[[x^p]]$;
2. $(\partial F/\partial t)(x, \phi)$ is not $0$, and its initial exponent is $\hat\eta$;
3. each exponent $A$ of $\phi$ satisfies $A + \hat\eta \notin p\mathbb{Z}^m$.

Then $\phi$ is algebraic over $k(x)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses the theory of derivations of field extensions [Mat, Section 26].

*Proof.* Let $\mathcal{K}_p = \operatorname{Frac}k[[x^p]]$. Each element of $k[[x]]$ is uniquely $\sum_\rho x^\rho\phi_\rho$ with $\rho \in \{0, \dots, p - 1\}^m$ and $\phi_\rho \in k[[x^p]]$, and so $\mathcal{K} = \bigoplus_\rho x^\rho\mathcal{K}_p$. Write $\phi = \sum_\rho x^\rho\phi_\rho$ in this way. Let $K = k(x_1^p, \dots, x_m^p) \subseteq \mathcal{K}_p$ and $L = K(\phi_\rho : \rho) \subseteq \mathcal{K}_p$. Then $L$ is finitely generated over $K$. The field $L(x) = L[x] = \bigoplus_\rho x^\rho L$ contains $\phi$ and $F(x, \phi)$. Its component in $\mathcal{K}_p$ is $L$, so $F(x, \phi) \in L$ by condition 1.

Let $D$ be a derivation of $L$ over $K$. The map $\tilde D(\sum_\rho x^\rho l_\rho) = \sum_\rho x^\rho D(l_\rho)$ is the derivation $D \otimes 1$ of $L \otimes_KK(x) = L(x)$. It extends $D$, and $\tilde D(x_i) = 0$. So
$$D(F(x, \phi)) = \tilde D(F(x, \phi)) = (\partial F/\partial t)(x, \phi)\cdot\tilde D(\phi).$$
Assume $\tilde D(\phi) = \sum_\rho x^\rho D(\phi_\rho) \ne 0$. Each nonzero $D(\phi_\rho)$ lies in $\mathcal{K}_p$, so its initial exponent lies in $p\mathbb{Z}^m$. The terms $x^\rho D(\phi_\rho)$ have initial exponents in distinct classes modulo $p$. So the initial exponent of $\tilde D(\phi)$ is congruent modulo $p$ to some $\rho^*$ with $\phi_{\rho^*} \ne 0$, and $\rho^*$ is congruent to an exponent $A$ of $\phi$. The right side is a product of two nonzero elements, and its initial exponent is congruent to $\hat\eta + A$, which is not in $p\mathbb{Z}^m$ by condition 3. The left side lies in $L \subseteq \mathcal{K}_p$, so its initial exponent lies in $p\mathbb{Z}^m$. This is a contradiction. So $\tilde D(\phi) = 0$, so $D(\phi_\rho) = 0$ for each $\rho$, and $D = 0$, because the $\phi_\rho$ generate $L$ over $K$.

So $\operatorname{Der}_K(L) = 0$. The module $\Omega_{L/K}$ is a finite dimensional vector space over $L$ with dual $\operatorname{Der}_K(L)$, so $\Omega_{L/K} = 0$. For a finitely generated extension the dimension of $\Omega_{L/K}$ is at least the transcendence degree [Mat, Section 26]. So $L$ is algebraic over $K$. Then $L(x)$ is algebraic over $K(x) = k(x)$, and $\phi \in L(x)$. $\square$

Condition 3 cannot be dropped (Exercise 4).

### No infinite chain process

**Theorem 11.40.9 (chain processes stop).** Let $(E, \nu)$ be in the Setting with any $m \ge 1$, let $a \in E \setminus E^p$, and let $((x, t), f)$ be a pair on a good ring. Then there is no infinite chain process that starts at $((x, t), f)$. So each sequence of chain steps from this pair, with any choices of $N_j$, reaches after finitely many steps a pair that stops or a pair with $\nu(t_j) \notin w(\mathbb{N}^m)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemmas 11.40.2 and 11.40.5 to 11.40.8.

*Proof.* Assume that an infinite chain process exists. By Lemma 11.40.5 it is the formal chain process of $(\psi, f)$, where $\psi$ is transcendental over $k(x)$. Let $\hat f = f(x, \psi)$.

Case A: $\partial_i\hat f \ne 0$ for some $i$. Then the process stops by Lemma 11.40.6. This is a contradiction.

Case B: $\hat f \in k[[x^p]]$. We first show $G_0(x, \psi) \ne 0$. If not, then $\partial f/\partial t = 0$, because $\psi$ is transcendental. Then the chain rule gives $0 = \partial_i\hat f = (\partial f/\partial x_i)(x, \psi)$, so $\partial f/\partial x_i = 0$ for each $i$, and $f \in k[x^p, t^p] \subseteq E^p$. This is false. So Lemma 11.40.7 applies. By part 4 the defect $D_j \ge 0$ does not increase, and it decreases by at least $\varepsilon = \min_i\nu(x_i)$ at each $j$ with $h_{j+1} \ge 2$. So there is $J$ with $h_j = 1$ for each $j \ge J$. By part 5 each line with $j \ge J$ is $\{(E_j, 0), (E_j - n_j, 1)\}$ with $E_j \notin p\mathbb{Z}^m$, and $D_j = 0$. By part 6, $E_i = E_J + n_{J+1} + \dots + n_i$ for $i \ge J$.

We apply Lemma 11.40.8 to $F = F_J$, $\phi = \tau_J$ and $\hat\eta = \hat\eta_J$. Condition 1 holds by Lemma 11.40.7, part 3, and condition 2 holds by part 1. From $D_J = 0$ we get $w(\hat\eta_J) = \eta_J = g_J - w(n_J) = w(E_J - n_J)$, so $\hat\eta_J = E_J - n_J$. The exponents of $\tau_J$ are $M_{i+1} - M_J = n_J + n_{J+1} + \dots + n_i = E_i - \hat\eta_J$ for $i \ge J$. So each exponent $A$ of $\tau_J$ has $A + \hat\eta_J = E_i \notin p\mathbb{Z}^m$, and condition 3 holds. So $\tau_J$ is algebraic over $k(x)$. Then $\psi = \sum_{i<J}c_ix^{M_{i+1}} + x^{M_J}\tau_J$ is algebraic over $k(x)$, which contradicts Lemma 11.40.5. $\square$

The proof of case B is not effective. It gives no bound on the number of steps, and Proposition 11.40.14 shows that no bound in terms of the first pair exists. In case A, Lemma 11.40.6 gives an explicit bound.

For $m = 1$ the theorem says that the valuation itself stops the process: if all chain steps were possible forever, then $\nu$ on $k(x, t)$ would be the order along a transcendental arc, and the rigidity lemma says that a degenerate leading line cannot persist along such an arc. The distinction between cases A and B is the distinction between an element that is far from the $p$-th powers and an element that is a limit of $p$-th powers. For $m = 1$ the completion of $(E_0, \nu)$ is $k((x))$, and case B says that $f$ lies in the closure $k((x^p))$ of $E_0^p$. This is the situation that Kuhlmann's distance of an element to a subfield measures [Kuh-book]. We do not use this theory.

### The case $m = 1$

**Theorem 11.40.10 (the Newton process for $m = 1$).** Let $(E, \nu)$ be in the Setting with $m = 1$, let $a \in E \setminus E^p$, and let $((x, t), f)$ be a pair on a good ring of $E$. Consider a Newton process that starts at this pair, with any choice of the monomial chart at each step with $a(r_0) \ge 2$, the chain step at each step with $a(r_0) = 1$, and any choice of $N$ at each step. Then this process stops. So it gives a generator of type M or of type T on a good ring, as in Theorem 11.38.8, and the step $E(a^{1/p})/E$ is unobstructed.

This statement is not in Lean. Types M and T and unobstructed steps are `Singularity.T7UnobstructedStep.IsTypeM`, `Singularity.T7UnobstructedStep.IsTypeT` and `Singularity.T7UnobstructedStep.IsUnobstructedStep`. The chart of Lemma 11.35.2, which Theorem 11.38.8 uses at a pair that stops, is the related Lean statement `Singularity.T7ObstructedCharts.exists_chart_of_isFullMonomial`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Corollary 11.40.4, Lemma 11.40.2 and Theorem 11.40.9.

*Proof.* For $m = 1$ each chain step is a Newton step by Lemma 11.40.2, so the process is well defined. Assume that it does not stop. By Corollary 11.40.4 there is $J$ with $a(r_{0,j}) = 1$ for each $j \ge J$. For $m = 1$ this means $\nu(t_j) = n_j\nu(x_j)$ with $n_j \in \mathbb{N} \setminus \{0\}$, and the steps with $j \ge J$ are chain steps. They do not change $x_J$. So the pairs with $j \ge J$ form an infinite chain process that starts at the pair $J$. This contradicts Theorem 11.40.9. $\square$

This answers the question of Problem 11.38.13, part 1, with $m = 1$ in place of $m = 2$, which Remark 11.38.12 left open. For $m = 1$ each regular local ring $R_0$ of $E$ along $\nu$ with a regular system of parameters $(y_1, y_2)$ is a good ring with the parameters $(y_1; y_2)$, because $\nu(y_1) \ne 0$. So the theorem covers all the pairs of that question. The answer was not needed for the step itself: each step with $m = 1$ is unobstructed by Theorem 11.35.6. The new information is that the Newton process of Section 11.38 is a complete method for $m = 1$, and that its termination is a property of the valuation and not of the generator.

At a step with $a(r_0) = 1$ and $m = 1$, each monomial chart of Section 11.38 has the same ring as the chain chart, with $x' = x\zeta^k$ for some $k \in \mathbb{Z}$. The theorem uses $k = 0$. We do not know if the process stops for every choice of $k$, because $x$ then changes by a unit, and the arc of Lemma 11.40.5 changes with it.

**Corollary 11.40.11 (arcs with chain support).** Let $(E, \nu)$ be in the Setting, let $R$ be a good ring with the parameters $(x, t)$, and assume that $\nu(g) = w(g(x, \psi))$ for each $g \in k[x, t]$, for a series $\psi \in k[[x]]$ with chain support. Then for each pair $((x, t), f)$ the chain steps can be repeated until a pair stops, and this happens after finitely many steps. So each step $E(a^{1/p})/E$ with a generator in $k[x, t]$ is unobstructed.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.40.9.

*Proof.* The series $\psi$ is not a polynomial, because $g \mapsto w(g(x, \psi))$ is finite on $k[x, t] \setminus \{0\}$. At the pair $j$ of a chain process the element $t_j$ maps to $\tau_j$, as in Lemma 11.40.5, part 3, and $\nu(t_j) = w(\tau_j) = w(n_j)$ with $n_j = M_{j+1} - M_j \in \mathbb{N}^m \setminus \{0\}$. So the chain step is possible at each pair that does not stop. By Theorem 11.40.9 the process cannot go on forever. So it reaches a pair that stops, and Theorem 11.38.8 gives a generator of type M or of type T. $\square$

The valuations of Example 11.35.5 and Example 11.38.11 have this form: in Example 11.38.11 the arc is $\psi = x_1x_2\varphi(x_1)$, whose exponents $(1 + i, 1)$ form a chain. So the chain process stops for each polynomial generator in these examples. Example 11.38.11, part 3, uses the chart with $\zeta = x_1x_2/t$, which is the inverse of the $\zeta$ of the chain step. The two charts give the same ring, but different parameters $t'$, so the later steps can differ.

### An infinite formal process

The next lemma gives a way to check that a formal chain process never stops. It is the converse of the last part of the proof of Theorem 11.40.9.

**Lemma 11.40.12 (a formal process that never stops).** Let $\sigma \in k[[x]]$ have chain support, let $F_0 \in k[x, t] \setminus k[x^p, t^p]$ with $F_0(x, \sigma) \in k[[x^p]]$ and $G_0(x, \sigma) \ne 0$, and consider a formal chain process of $(\sigma, F_0)$. Let $J \ge 0$, assume that the pairs $0, \dots, J - 1$ do not stop, and assume that the leading line of $F_J'$ is $\{(E_J, 0), (E_J - n_J, 1)\}$ with $E_J + A \notin p\mathbb{Z}^m$ for $A = 0$ and for each exponent $A$ of $\tau_{J+1}$. Then no pair of the process stops, and the process is infinite.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.40.7.

*Proof.* We show by induction on $j \ge J$: the leading line of $F_j'$ is $\{(E_j, 0), (E_j - n_j, 1)\}$ with $E_j = E_J + M_{j+1} - M_{J+1}$, and the pair $j$ does not stop.

The exponents of $\tau_{j+1}$ are $M_{i+1} - M_{j+1}$ with $i \ge j + 1$. So the vectors $E_j$ and $E_j + A$ for exponents $A$ of $\tau_{j+1}$ are all of the form $E_J + A'$ with $A' = 0$ or $A'$ an exponent of $\tau_{J+1}$. So none of them lies in $p\mathbb{Z}^m$.

The pair $j$ does not stop. The line is of the first kind, because $E_j \notin p\mathbb{Z}^m$, so it is degenerate by Lemma 11.40.7, part 3. Write $P_j = u_0 + u_1\zeta$, so $u_0 + u_1c_j = 0$. If $F_j'$ had no point off the line, then
$$F_j'(x, \tau_j) = u_0x^{E_j} + u_1x^{E_j - n_j}\tau_j = u_1x^{E_j - n_j}(\tau_j - c_jx^{n_j}) = u_1x^{E_j}\tau_{j+1}.$$
This series is not $0$, and its exponents $E_j + A$ are not in $p\mathbb{Z}^m$. But it lies in $k[[x^p]]$, as in the proof of Lemma 11.40.7, part 3. This is false. So $w_{1,j}$ is not constant on $F_j'$, and the pair does not stop.

The next line. We have $P_j'(c_j) = u_1 \ne 0$, so $D_j = 0$. By Lemma 11.40.7, part 4, and $D_{j+1} \ge 0$, we get $h_{j+1} = 1$ and $g_{j+1} = g_j + w(n_{j+1})$, as in the proof of part 6. The point $(b, 1)$ of the new line has $w(b) = g_j$, so $b = E_j$. If the new line were of the second kind, then it would be the one point $(E_j, 1)$, by Lemma 11.40.7, part 3, and $(E_j, 1) - lr_0 = (E_j + ln_{j+1}, 1 - l)$ would lie in $p\mathbb{Z}^{m+1}$ for some $l$. Then $l \equiv 1$ modulo $p$, and $E_j + n_{j+1} \in p\mathbb{Z}^m$. But $E_j + n_{j+1} = E_J + M_{j+2} - M_{J+1}$ is not in $p\mathbb{Z}^m$. So the new line is of the first kind, it is degenerate by part 3, and it has $K = 1$. So it is $\{(E_j + n_{j+1}, 0), (E_j, 1)\}$, and $E_{j+1} = E_j + n_{j+1} = E_J + M_{j+2} - M_{J+1}$. $\square$

**Example 11.40.13 (an infinite formal process in characteristic $2$).** Let $p = 2$ and $m = 1$, with $w(x) = 1$. Let $\phi \in k[[u]]$ be the root of $\phi^3 + u\phi + 1 = 0$ with $\phi(0) = 1$. It exists and is unique by Hensel's lemma, because the derivative $\phi^2 + u$ at $(u, \phi) = (0, 1)$ is $1$. It is not a polynomial: if it had degree $d \ge 1$, the term of degree $3d$ in $\phi^3$ could not cancel, and $\phi = 1$ is not a root. Put
$$\sigma = x\phi(x^2) = x + x^3 + x^7 + x^9 + x^{15} + x^{19} + x^{25} + \dots,$$
so all exponents of $\sigma$ are odd and $\sigma$ is algebraic: $g(x, \sigma) = 0$ for $g = t^3 + x^4t + x^3$, because $g(x, \sigma) = x^3(\phi^3 + x^2\phi + 1)$. Let
$$F_0 = f = t^3 + x^3 + x^3t + x^4t = g + x^3t.$$
Then $f(x, \sigma) = x^3\sigma = x^4\phi(x^2) \in k[[x^2]]$, and $G_0 = \partial f/\partial t = t^2 + x^3 + x^4$, so $G_0(x, \sigma) = x^2 + \dots \ne 0$ and $\eta_0 = 2$.

1. The pair $0$. Here $n_0 = 1$ and $c_0 = 1$. No exponent of $f$ lies in $2\mathbb{Z}^2$, so $F_0' = f$. The values of $t^3$, $x^3$, $x^3t$ and $x^4t$ are $3$, $3$, $4$ and $5$. The leading line is $\{(3, 0), (0, 3)\}$ with $\alpha_0 = (3, 0)$, $r_0 = (-1, 1)$, $q(\zeta) = 1 + \zeta^3$ and $b(\alpha_0) = 3$, so it is of the first kind with $q(1) = 0$. It is degenerate, and $w_1$ is not constant. So the pair does not stop, with $g_0 = 3$, $h_0 = 3$, $P_0'(1) = 3 = 1$ and $D_0 = 2 - 3 + 1 = 0$.
2. The pair $1$. With $t = x(1 + t_1)$ and $N_0 = 0$ we get $(1 + t_1)^3 + 1 = t_1 + t_1^2 + t_1^3$ in characteristic $2$, and
$$F_1 = x^3t_1 + x^3t_1^2 + x^3t_1^3 + x^4 + x^4t_1 + x^5 + x^5t_1.$$
The term $x^4$ is removed in $F_1'$. Here $\tau_1 = \phi(x^2) - 1 = x^2 + \dots$, so $n_1 = 2$, $c_1 = 1$, and the values of the six terms of $F_1'$ are $5$, $7$, $9$, $6$, $5$ and $7$. The leading line is $\{(5, 0), (3, 1)\}$, with $E_1 = 5$ and $g_1 = 5$.
3. All pairs. The exponents of $\tau_2$ are $M_{i+1} - M_2 = M_{i+1} - 3$, which are even. So $E_1 + A$ is odd for $A = 0$ and for each exponent $A$ of $\tau_2$. Lemma 11.40.12 with $J = 1$ shows that no pair stops. The same holds for each choice of the $N_j$, because $N_0$ does not change the leading line of $F_1'$ (Exercise 1).

The first stages $(j, n_j, g_j, \eta_j)$ are $(0, 1, 3, 2)$, $(1, 2, 5, 3)$, $(2, 4, 9, 5)$, $(3, 2, 11, 9)$ and $(4, 6, 17, 11)$. For $j \ge 1$ each pair has height $1$ and defect $0$, its leading line is of the first kind, $g_{j+1} = g_j + n_{j+1}$, and $E_j - M_{j+1} = 2$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The computations are checked by hand and by the script (see the notes).

The arc $\sigma$ is algebraic, so $w(g(x, \sigma))$ is not a valuation of $k(x, t)$: it is infinite on the multiples of $g$. This is why the formal process can go on forever without contradicting Theorem 11.40.9. Case B holds, the defect is $0$ from the start, and the rigidity lemma does not lead to a contradiction, because its conclusion is true.

**Proposition 11.40.14 (no invariant of the data of a pair).** Let $p$, $\sigma$ and $f$ be as in Example 11.40.13. Let $\theta \in k[[x]]$ be transcendental over $k(x)$, as in Example 11.35.5, and for $N \ge 2$ let $\psi_N = \sigma + x^N\theta$ and $\nu_N(g) = w(g(x, \psi_N))$ on $E = k(x, t)$.

1. $(E, \nu_N)$ is in the Setting with $m = 1$, $R = k[x, t]_{(x, t)}$ is a good ring with the parameters $(x, t)$, and $((x, t), f)$ is a pair for $a = f$.
2. The Newton process of Theorem 11.40.10 for $\nu_N$ stops, but it has at least $J(N) = \#\{j : M_{j+1} < N\}$ steps, where $M_{j+1}$ are the exponents of $\sigma$. So the number of steps is not bounded in terms of the first pair, whose data $(f, \nu(x), \nu(t), c_0) = (f, 1, 1, 1)$ is the same for all $N$.
3. Let $k$ have characteristic $2$. There is no map $I$ from the set of the data $(F, \nu(x), \nu(t), c)$ of the pairs with $m = 1$ over $k$ to a well-ordered set such that $I$ drops at each chain step from a pair that does not stop. Here $F$ is the polynomial of the pair in its parameters $(x, t)$, and $c$ is the residue of $t/x^n$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.40.10 and Example 11.40.13.

*Proof.* Part 1. The series $\psi_N$ is transcendental over $k(x)$, because $\sigma$ is algebraic and $\theta$ is not. So $g \mapsto g(x, \psi_N)$ is injective on $k[x, t]$, and $\nu_N$ is the restriction of the valuation $w$ of $\mathcal{K} = k((x))$. Its value group is $\mathbb{Z}$, its residue field is $k$, and $E$ has transcendence degree $2$. The ring $R$ is regular with parameters $(x, t)$ of values $1$ and $1$, and it is dominated by $\nu_N$. The element $f$ is not in $E^2$, because its exponents are not in $2\mathbb{Z}^2$.

Part 2. The coefficient of $x$ in $\psi_N$ is $1$, because $N \ge 2$. So $\nu_N(t) = 1$ and $c_0 = 1$ for each $N$. At each pair of the $\nu_N$-process $\nu_N(t_j) \in \mathbb{Z}$, so $a(r_0) = 1$, and all steps are chain steps. By the identity of Lemma 11.40.5, part 1, the element $t_j$ maps to the tail $\tau_j^{(N)} = (\psi_N - \sum_{i<j}c_ix^{M_{i+1}})/x^{M_j}$ of $\psi_N$. The series $\psi_N$ and $\sigma$ agree up to the exponent $N - 1$. So for $j$ with $M_{j+1} < N$ the data $n_i$ and $c_i$ with $i \le j$ of the two processes agree, and so do the pairs $0, \dots, j$ for the same choices $N_i$. These pairs do not stop by Example 11.40.13. So the $\nu_N$-process has at least $J(N)$ steps. It stops by Theorem 11.40.10. The number $J(N)$ tends to infinity, because $\sigma$ is not a polynomial.

Part 3. Let $I$ be such a map. Let $(F_j, n_j, c_j)$ be the pairs of the formal process of Example 11.40.13 with $N_j = 0$. For each $j$ choose $N$ with $M_{j+2} < N$. Then the pairs $j$ and $j + 1$ are pairs of the $\nu_N$-process with $N_i = 0$, by the proof of part 2, with the data $(F_j, 1, n_j, c_j)$ and $(F_{j+1}, 1, n_{j+1}, c_{j+1})$. The pair $j$ does not stop, and the pair $j + 1$ comes from it by a chain step. So $I(F_{j+1}, 1, n_{j+1}, c_{j+1}) < I(F_j, 1, n_j, c_j)$ for each $j$. This is an infinite decreasing sequence in a well-ordered set, which does not exist. $\square$

So the question of Remark 11.38.12, part 1, has a negative answer in its literal form, at least for $p = 2$: no function of the finite data $(F, \nu(x), \nu(t), c)$ of a pair drops at each degenerate step. We do not prove this for $p \ne 2$, and we do not exclude invariants that use more information about $\nu$ than these data. The termination of Theorem 11.40.10 needs information about the whole valuation, and our proof gets it from the transcendence of the arc.

### What fails for $m = 2$

**Remark 11.40.15 (the steps outside the monoid).** Let $m = 2$, and let $((x_j, t_j), f_j)_{j\ge0}$ be an extended Newton process that does not stop. By Corollary 11.40.4, $a(r_{0,j}) = 1$ for all large $j$, so $\nu(t_j) = w_j(n_j)$ with $n_j \in \mathbb{Z}^2$. If from some $j$ on $n_j \in \mathbb{N}^2$ and the steps are chain steps, then the process is a chain process from that $j$ on, and Theorem 11.40.9 gives a contradiction. So a process that does not stop and that uses the chain step at each pair with $n_j \in \mathbb{N}^2$ has infinitely many $j$ with $n_j \notin \mathbb{N}^2$, that is, with one positive and one negative coordinate. A process that uses other Newton steps at pairs with $n_j \in \mathbb{N}^2$ is not covered by Theorem 11.40.9. At such a pair the chain step is not defined. A Newton step changes $x$: it uses vectors $\beta_1, \beta_2$ of Lemma 3.50.2 with $x'_i = x^{\beta_{i,x}}t^{\beta_{i,t}}$, and the values $\nu(x'_i)$ can be smaller than the values $\nu(x_i)$, as in the algorithm of Euclid for the continued fraction of $\nu(x_1)/\nu(x_2)$. Three parts of our proof fail then.

1. The arc. Lemma 11.40.5 needs fixed parameters $x$. After a change of $x$ the series $\psi$ is replaced by a series in new variables, and over infinitely many changes it becomes a series with exponents in $\mathbb{Z}^2$ in a sequence of shrinking cones, not an element of $k[[x]]$.
2. Case A. The values $g_j$ still grow, by the proof of Lemma 11.40.6, but they lie in $w_j(\mathbb{N}^2)$ for changing weights $w_j$, and the union of these sets need not be discrete. So a bound $g_j \le C$ no longer bounds the number of steps.
3. Case B. The decrease of $D$ in Lemma 11.40.7, part 4, is at least $w_j(n_{j+1})$, and these values can tend to $0$. So the height need not reach $1$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

We do not know an example with $m = 2$ and a valuation $\nu$ of $E$ in which an extended Newton process does not stop.

### The open problem

**Problem 11.40.16 (the Newton process for $m = 2$ outside the monoid).** Let $(E, \nu)$ be in the Setting with $m = 2$, let $a \in E \setminus E^p$, and let $((x, t), f)$ be a pair on a good ring of $E$.

1. Does each extended Newton process that starts at $((x, t), f)$ and uses the chain step at each pair with $\nu(t_j) \in w_j(\mathbb{N}^2)$ stop?
2. Weaker: is there an extended Newton process that starts at $((x, t), f)$ and stops?

By Corollary 11.40.4 and Theorem 11.40.9 a process as in part 1 that does not stop has $a(r_{0,j}) = 1$ for all large $j$ and infinitely many $j$ with $\nu(t_j) \notin w_j(\mathbb{N}^2)$. So both questions are about these steps only.

Status: open. This statement is not in Lean. Section 11.42 answers it in part: part 2 for the pairs at which $t$ lies in the closure of $k(x)$, and part 1 for these pairs and the processes whose steps outside the monoid are toric steps (Corollary 11.42.8). The rest for toric steps reduces to Problem 11.42.14.

A positive answer to part 2 for all pairs answers Problem 11.38.13, part 1, for extended Newton processes, and it proves that each step with $m = 2$ that has a polynomial generator in the parameters of some good ring is unobstructed. For $m = 2$ local uniformization is known (Volume 3, Theorem 4.1.5), so this is a question about the method. A natural first case is rational rank $2$ with a valuation given by an arc $t = \psi(x_1, x_2)$ whose support lies in a strictly convex cone of $\mathbb{Z}^2$ that is not $\mathbb{N}^2$. The proof of Lemma 11.40.8 uses only initial exponents and the classes of exponents modulo $p$, so it may extend to series with exponents in such a cone, but we have not checked this. The missing piece is an analogue of Lemma 11.40.5 for the changes of $x$.

### Exercises

1. Let $((x', t'), f_1)$ be the result of a Newton step or a chain step, and let $u \in k[x', t']$. Show that $(u^pg)' = u^pg'$ for each $g \in k[x', t']$, where $'$ removes the terms with exponents in $p\mathbb{Z}^{m+1}$. Deduce that the leading line of $f_1'$, its kind and its nondegeneracy do not depend on $N$. Show by an example that the condition that $w_1$ is constant on $F_1'$ can depend on $N$.
2. Let $m = 1$, let $R$ be a good ring with parameters $(x, t)$, and let $\nu(t) = n\nu(x)$ with $n \ge 1$. Show that the chain chart $R'$ of Lemma 11.40.2 is obtained from $R$ by $n$ quadratic transforms along $\nu$, that is, by blowing up the maximal ideal $n$ times and taking each time the local ring of the center of $\nu$.
3. Check the formula for $F_1$ in Example 11.40.13, part 2, by hand, and check that the leading line of $F_1'$ has the height $1$ and the defect $D_1 = 0$.
4. Let $m = 1$ and $F = t$, and let $\phi = \theta^p$ with $\theta \in k[[x]]$ transcendental over $k(x)$. Show that conditions 1 and 2 of Lemma 11.40.8 hold with $\hat\eta = 0$, and that the conclusion fails. Which condition fails?
5. Let $m = 1$, $p = 5$, $\nu(x) = 2$, $\nu(t) = 3$, and let the residue of $t^2/x^3$ be $-1$. Let $f = t^2 + x^3 + x^2t^2$. Show that the pair $((x, t), f)$ does not stop and that $a(r_0) = 2$ and $h = 2$. Use the chart with $x' = t/x$ and $\zeta = t^2/x^3$, and $N = 1$. Compute $f_1$, and show that the new pair stops, as Lemma 11.40.3 predicts.
6. Let $m = 1$ and assume that the value group $\Gamma_E$ is not discrete. Show without Lemma 11.40.8 that there is no infinite chain process in $E$. Hint: use Lemma 11.40.5 and the inequality $[\Gamma_E : \Gamma_{E_0}] \le [E : E_0]$.

### What this section does not prove

- It does not answer Problem 11.38.13, part 1, for $m = 2$. It proves that an extended Newton process with $m = 2$ that does not stop and that uses the chain step at each pair with $\nu(t_j) \in w_j(\mathbb{N}^2)$ must have infinitely many steps with $\nu(t_j) \notin w_j(\mathbb{N}^2)$ (Remark 11.40.15), and it states the remaining case as Problem 11.40.16. It says nothing about processes that use other Newton steps at the pairs with $\nu(t_j) \in w_j(\mathbb{N}^2)$.
- It does not prove that the Newton process for $m = 1$ stops when the charts at the steps with $a(r_0) = 1$ are chosen with $x' = x\zeta^k$ and $k \ne 0$.
- It does not give a bound on the number of steps in case B. Proposition 11.40.14 shows that for $p = 2$ no bound in terms of the data of the first pair exists. It does not prove Proposition 11.40.14, part 3, for $p \ne 2$, and it does not exclude invariants that use more of $\nu$ than the data of a pair.
- It does not give an infinite Newton process for a valuation. Example 11.40.13 is a formal process along an algebraic arc, and Theorem 11.40.9 shows that it cannot come from a valuation.
- It does not solve Problem 11.38.13, parts 2 and 3, Problem 11.35.11, Problem 11.33.12 or Problem 11.29.17. The first three stay open. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17). Problem 11.9.9 is solved by Theorem 7.14.1, part 1 (see Problem 11.9.9).
- It gives no new case of local uniformization, of the property M or of $\mathrm{MJ}(E, \nu)$. For $m \le 2$ local uniformization is known ([Abh56s] for $m = 1$, Volume 3, Theorem 4.1.5 for $m = 2$), and each step with $m = 1$ is unobstructed by Theorem 11.35.6. The results here are about the method of Section 11.38.

### Status

Definition 11.40.1 is a definition of this project. Lemma 11.40.2, Lemma 11.40.3, Corollary 11.40.4, Lemmas 11.40.5 to 11.40.8, Theorem 11.40.9, Theorem 11.40.10, Corollary 11.40.11, Lemma 11.40.12, Example 11.40.13, Proposition 11.40.14 and Remark 11.40.15 are results of this project, not in a journal. No outside referee has read these proofs. Lemma 11.40.2 uses Lemma 3.50.3 and Lemma 3.50.2, with input from [Ful93, Section 2.6]. Lemma 11.40.8 uses the theory of derivations of field extensions [Mat, Section 26]. Problem 11.40.16 is open. None of these statements is in Lean. Good rings are in Lean as `Singularity.IsGoodRing`, and types M and T and unobstructed steps as `Singularity.T7UnobstructedStep.IsTypeM`, `Singularity.T7UnobstructedStep.IsTypeT` and `Singularity.T7UnobstructedStep.IsUnobstructedStep`. The chart of a full monomial (Lemma 11.35.2), which Theorem 11.38.8 uses at a pair that stops, is the related Lean statement `Singularity.T7ObstructedCharts.exists_chart_of_isFullMonomial`. A referee check corrected the bound of Corollary 11.40.4 from $h_0 - 1$ to $h_0$, restricted Remark 11.40.15 to processes that use the chain step whenever it is defined, made Proposition 11.40.14 assume $N \ge 2$ and state part 3 for $p = 2$ only, and added the missing example to the solution of Exercise 11.40.1.

### Notes and references

The chain step is the classical Newton polygon step for a plane curve along a branch, and Exercise 2 shows that for $m = 1$ it is a sequence of quadratic transforms along $\nu$. Local uniformization for $m = 1$ is Abhyankar's theorem [Abh56s]. The charts are those of Lemma 3.50.3 and of Step 5 of the proof of Lemma 3.50.6, with the cone lemma from [Ful93, Section 2.6]. The height of Lemma 11.40.3 is close to the invariants of the characteristic polygon that Cossart and Piltant use for purely inseparable equations [CP08, CP09], but we do not use their results. The distinction between the cases A and B is related to Kuhlmann's distance of an element to a subfield [Kuh-book]. The facts on derivations and differentials of field extensions are in [Mat, Section 26]. The rigidity lemma and the use of the transcendence of the arc are new in this project.

The script `scratch/the-termination-of-the-newton-process_check.py` of the project checks: the equation of $\phi$ and $g(x, \sigma) = 0$ to order $1200$, with a sympy check to order $60$; the oddness of the exponents of $\sigma$, its first exponents and the sequence $n_j$; the identity $f(x, \sigma) = x^4\phi(x^2)$, the series $G_0(x, \sigma)$ and $\eta_0 = 2$; the data of the pairs $0$ and $1$ and the polynomial $F_1$, also with sympy; $50$ steps of the formal process of Example 11.40.13, with $D_j = 0$, $h_j = 1$, the first kind, case B, the recursions for $g_j$ and $\eta_j$ and a point off the line at each pair; the agreement of the processes for $\psi_N$ with the formal process for $N \in \{8, 16, 26, 40, 64, 100\}$ and random $\theta$, and the fact that they stop after at least $J(N)$ steps; random tests of Lemma 11.40.7 for $p \in \{2, 3, 5\}$ and random $N_j$; random tests of Lemma 11.40.3 for monomial charts with $m = 1$ and $a(r_0) \ge 1$, with degenerate lines; the identity and the example of Exercise 1; and the computation of Exercise 5.
