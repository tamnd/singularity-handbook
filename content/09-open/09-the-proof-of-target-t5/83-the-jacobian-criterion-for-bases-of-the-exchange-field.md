---
title: "The Jacobian criterion for bases of the exchange field"
nodes: []
sources: [Kap42, BGR, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Jacobian criterion for bases of the exchange field

Section 9.79 shows that the field $F_{ex}$ of Section 9.71 lies in cell 4, and it closes the oblique route over the base $E' = k(x_2, \dots, x_m, t_1, t_2)$ when a certain derivative $\mathfrak d$ is not zero (Theorem 9.79.20). The proof there is a Jacobian argument with two variables. This section makes the argument general. We ask two questions. Which subfields $B \subseteq F_{ex}$ of transcendence degree $m + 1$ have $F_{ex}$ in the closure of their algebraic closure? And what does this property give for M($F_{ex}$)?

We call such a field $B$ a *base*, and we call it *closed* when $F_{ex}$ lies in the closure of $B^{ac}$. Over a closed base no datum of Theorem 9.4.6 exists, and no element of $F^h$ has transcendental type with finite distance. The answer has three parts.

- The Jacobian criterion (Theorem 9.83.5). A base $B$ with $F/B$ separable gives a derivation $\partial_B$, unique up to a factor in $F^\times$. Put $d_B = \partial_B(t_1) - \sum_i\mathfrak d^{(i)}\partial_B(x_i)$, where $\mathfrak d^{(i)}$ is the derivative series of Section 9.79 for the coordinate $x_i$. If $d_B \ne 0$, then $B$ is closed. The criterion gives Theorem 9.79.20 again, it shows that $U = K_0(t_2)$ is closed, and it is sharp at $E = K_0(t_1)$, where $d_E = 0$.
- The derivative $\mathfrak d$ of Section 9.79 is never zero (Theorem 9.83.10). The coefficient of $x_1\mathfrak d$ at $t^{\zeta + \varepsilon_2/Q_1}$ is $-\varsigma = \mp 1$ for every choice of Setting 9.71.6. So Theorem 9.79.20 holds for every choice, and a monomial oblique base $E'_i$ is closed unless a simple condition modulo $p$ holds (Corollary 9.83.11).
- Every datum of Theorem 9.4.6 for $F_{ex}$ needs a base that is not closed. Relative to Corollary 9.65.7, so do every step of transcendental type into $F_{ex}$ and every use of the conditions H1 and H2 of Section 3.59 (Theorem 9.83.19, Propositions 9.83.21 and 9.83.22). Let $\tilde B$ be the relative algebraic closure of $B$ in $F_{ex}$. A base that is not closed lies in $E$, or it is transverse with $F/\tilde B$ inseparable, or it is transverse with $d_{\tilde B} = 0$. For $m \ge 3$ there are transverse bases that are not closed (Proposition 9.83.15).

This section does not decide M($F_{ex}$). The base $E$ is never closed, and $(E, t_2)$ is a datum exactly when M($F_{ex}$) holds (Proposition 9.83.2). So closing bases can close routes to M($F_{ex}$), but it cannot show that M($F_{ex}$) fails. Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5), so $(E, t_2)$ is then a datum.

### Setting

We use Setting 9.71.6, the notation of Theorem 9.71.8 and of Step 8 of its proof, and the Setting of Section 9.79. So $m \ge 2$, $k$ is algebraically closed of characteristic $p$, $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, $x_i = t^{\gamma_i}$, $K_0 = k(x)$, and $\mathbb{M} = k((t^{\mathbb{Q}\Gamma}))$. Let $O$ be the valuation ring of $\mathbb{M}$. All closures, algebraic closures and henselizations are taken in $\mathbb{M}$. We write $F = F_{ex} = K_0(t_1, t_2)$, $E = K_0(t_1)$ and $U = K_0(t_2)$. The letter $H$ denotes the field $k((t^\Gamma))$ of Setting 9.71.6, so we write the kernel of a map $\lambda : \Gamma \to \mathbb{Z}$ as $H_\lambda$. For a subfield $L \subseteq \mathbb{M}$ we write $\hat L$ for its closure in $\mathbb{M}$.

We use $z = x_1^\varsigma$ with $\varsigma = \pm 1$, $\zeta = \nu(z)$, $q_n$, $Q_n$, $A_n = X^{q_n} - zX$, $\kappa_n = \zeta/(q_n - 1)$, $\varepsilon_j$, $g_n$, $\sigma_n = \varepsilon_n/Q_n$, $c_n = t^{\varepsilon_{n-1}/Q_{n-1}}$, $s_n$, $\theta_n$, $m_n$, $a_n$ and $t_2$ as there. From Step 8 we use $A^{(j,n)}$, $S_{n,j}$, $R_n = \sum_{j=1}^nm_{j-1}S_{n,j}$, $D_n$, $e_n$, $v_n$, $r_n = s_n + v_n$ and $b_n = S_{n,0}(r_n)$. So $S_{n,n} = X$, $S_{n,j-1} = A_j(S_{n,j}) + c_j$, $R_n(r_n + X) = t_2 + D_n(X)$, $S_{n,0}(r_n + X) = b_n + A^{(0,n)}(X)$, the linear coefficient of $A^{(0,n)}$ is $(-z)^n$, and the linear coefficient of $D_n$ is $e_n$. Also $\nu(e_n) = \nu(m_{n-1}) < \zeta/4$, $\nu(A^{(j,n)}(v_n)) = (n - j)\zeta + \nu(v_n)$, and
$$\beta_n := \nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}.$$

The coefficients. Each coefficient of $S_{n,j}$ and of $R_n$ is a $\mathbb{Z}$-linear combination of monomials $t^\gamma$, where $\gamma$ is a sum with nonnegative integer coefficients of $\zeta$, of the numbers $\varepsilon_{j-1}/Q_{j-1}$ and of the $\theta_j$. Indeed the coefficients are polynomials over $\mathbb{Z}$ in $z$, the $c_j$ and the $m_j$ (Setting of Section 9.79). So $\gamma \in \Gamma$ and $\gamma \ge 0$, and each coefficient lies in $\mathbb{Z}[x^{\pm1}] \cap O$. A coefficient need not be a single monomial. For example, for $p = 2$ the constant term of $S_{2,0}$ is $zc_2 + c_1 + c_2^{16}$ (Exercise 1 of Section 9.79). Also $\nu(r_n) > 0$, because $\nu(s_n) = \sigma_n > 0$ (Theorem 9.71.8, part 1) and $\nu(v_n) > \kappa_n > 0$.

Coordinates. Put $u = (u_1, \dots, u_{m+2}) = (x_1, \dots, x_m, t_1, t_2)$, and let $P \in \mathbb{M}^{m+2}$ be the point with these coordinates. By Theorem 9.71.8, part 4, $\operatorname{trdeg}_kF = m + 2$, so $u$ is algebraically independent over $k$, and $F = k(u)$ is a field of rational functions in $u$. We write $\partial_{x_i}$, $\partial_{t_1}$ and $\partial_{t_2}$ for the partial derivatives of $F$ with respect to $u$. They are $k$-derivations of $F$, and each $k$-derivation $\partial$ of $F$ is $\sum_l\partial(u_l)\partial_{u_l}$. For $f = (f_1, \dots, f_{m+1}) \in F^{m+1}$ let $Df = (\partial f_j/\partial u_l) \in F^{(m+1) \times (m+2)}$, and let $w(f) \in F^{m+2}$ be the vector with the entries
$$w_l = (-1)^l\det(Df \text{ without the column } l).$$
We write $w_{x_i} = w_i$, $w_{t_1} = w_{m+1}$ and $w_{t_2} = w_{m+2}$.

The derivative series. Let $\operatorname{pr}_i : \Gamma \to \mathbb{Z}$ be the $\gamma_i$-coordinate, and let $\mathcal D_{x_i} = \partial/\partial x_i$ act on $K_0$. On a monomial, $\mathcal D_{x_i}(t^\gamma) = \operatorname{pr}_i(\gamma)t^\gamma/x_i$. Put $\gamma_i^+ = \max(\gamma_i, 0)$ and $\gamma^- = \max_i\max(-\gamma_i, 0)$. On a finite sum of monomials of value at least $v$, the derivation $\mathcal D_{x_i}$ gives a sum of monomials of value at least $v - \gamma_i^+$. We say that $\mathcal D_{x_i}$ lowers values by at most $\gamma_i^+$. Also $\mathcal D_{x_i}(z) = 0$ for $i \ge 2$, and $\mathcal D_{x_1}(z) = \varsigma z/x_1$, of value $\zeta - \gamma_1 \ge 0$. Define
$$\mathfrak d^{(i)} = \sum_{j \ge 1}(-z)^{j-1}\big(\mathcal D_{x_i}(c_j) - \mathcal D_{x_i}(z)s_j\big) \in \mathbb{M}.$$
The $j$-th term has value at least $(j - 1)\zeta - \gamma_i^+$, so the series converges. The series $\mathfrak d^{(1)}$ is the series $\mathfrak d$ of Section 9.79, Part E, since $\mathcal D_{x_1}$ is the derivation $\mathcal D$ there. For a polynomial $f$ over $K_0$ let $f^{\mathcal D_{x_i}}$ be $f$ with $\mathcal D_{x_i}$ applied to its coefficients. Put
$$S^{(i)}_n = S^{\mathcal D_{x_i}}_{n,0}(r_n), \quad R^{(i)}_n = R^{\mathcal D_{x_i}}_n(r_n), \quad T^{(i)}_n = S^{(i)}_n - \frac{(-z)^n}{e_n}R^{(i)}_n.$$
For $i = 1$, $T^{(1)}_n$ is the element $T_n$ of Section 9.79. Finally put
$$\omega = dt_1 - \sum_{i=1}^m\mathfrak d^{(i)}dx_i, \qquad \omega(\partial) = \partial(t_1) - \sum_{i=1}^m\mathfrak d^{(i)}\partial(x_i) \in \mathbb{M}$$
for a $k$-derivation $\partial$ of $F$. As a heuristic, $\omega$ says that in the completion $t_1$ is a function of $x$ alone, with the partial derivatives $\mathfrak d^{(i)}$. Compare $t_1 \in \hat F^p(x)$ (Theorem 9.71.9, part 7).

Bases. A *base* is a field $B$ with $k \subseteq B \subseteq F$ and $\operatorname{trdeg}_kB = m + 1$. We write $B^{ac}$ for the algebraic closure of $B$ in $\mathbb{M}$, $\bar B$ for the closure of $B^{ac}$ in $\mathbb{M}$, and $\tilde B = B^{ac} \cap F$ for the relative algebraic closure of $B$ in $F$. When $K_0 \subseteq B^{ac}$, we have $\bar B = \operatorname{cl}(B)$ in the notation of Definition 9.8.1. The base $B$ is *closed* if $F \subseteq \bar B$. It is *transverse* if $x$ is not algebraic over $B$.

### Part A. Closed bases

**Lemma 9.83.1 (closed bases).** Let $B$ be a base.

1. $\bar B$ is complete and algebraically closed. If some $y \in F$ is transcendental over $B$ and lies in $\bar B$, then $B$ is closed, and then $F^h \subseteq \bar B$.
2. Let $B$ be closed. Then $\operatorname{dist}(\eta, B^{ac}) = \infty$ for each $\eta \in F^h$. So no datum $(B_1, \eta)$ of Theorem 9.4.6 for $F$ has $B_1^{ac} = B^{ac}$. No $\eta \in F^h$ has transcendental type over $B$ with $\operatorname{dist}(\eta, B) < \infty$.
3. Let $x$ be algebraic over $B$. Then $B$ is closed if and only if $B \not\subseteq E$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) The field $\bar B$ is closed in the complete field $\mathbb{M}$, so it is complete. It is the completion of the algebraically closed field $B^{ac}$, so it is algebraically closed [BGR, Proposition 3.4.1/3]. This is the argument of Lemma 9.8.2, part 1, and it does not use $K_0 \subseteq B$. Let $y \in F \cap \bar B$ be transcendental over $B$. Then $B(y) \subseteq \bar B$ and $\operatorname{trdeg}_kB(y) = m + 2$. So $F$ is algebraic over $B(y)$, and $F \subseteq \bar B$, since $\bar B$ is algebraically closed. The field $F^h$ is algebraic over $F$, so $F^h \subseteq \bar B$.

(2) Let $\eta \in F^h$. By part 1, $\eta \in \bar B$, so $\operatorname{dist}(\eta, B^{ac}) = \infty$. Theorem 9.4.6 asks $\operatorname{dist}(\eta, B_1^{ac}) < \infty$, and $B_1^{ac} = B^{ac}$. Next let $\eta$ have transcendental type over $B$ with $\lambda = \operatorname{dist}(\eta, B) < \infty$. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$ and $L = B$, gives $\nu(\eta - a) < \lambda$ for each $a \in B^{ac}$. So $\operatorname{dist}(\eta, B^{ac}) \le \lambda < \infty$, which is false.

(3) Since $x$ is algebraic over $B$, we have $K_0 \subseteq B^{ac}$. Pick $b \in B$ transcendental over $K_0$. Then $B$ is algebraic over $K_0(b)$, by a count of transcendence degrees, so $B^{ac} = K_0(b)^{ac}$ and $\bar B = \operatorname{cl}(b)$. Let $B \not\subseteq E$, and pick $b' \in B \setminus E$. By Exercise 2 of Section 9.79, $b'$ is transcendental over $E$, so $b' \notin E^{ac}$. Theorem 9.79.1, part 2, gives $F^h \subseteq \operatorname{cl}(b')$. Since $b' \in B^{ac}$, we have $\operatorname{cl}(b') \subseteq \bar B$, so $B$ is closed. Now let $B \subseteq E$. Then $B^{ac} \subseteq E^{ac}$, and both have the transcendence degree $m + 1$, so $B^{ac} = E^{ac}$ and $\bar B = \operatorname{cl}(t_1)$. By Theorem 9.71.8, part 3, $t_2 \notin \operatorname{cl}(t_1)$. So $B$ is not closed. $\square$

The base of a datum is a base in our sense. Indeed, let $(B, \eta)$ be a datum of Theorem 9.4.6 for $F$. Then $F \subseteq h(B(\eta))$, so $\operatorname{trdeg}_kB \ge m + 1$. If $\operatorname{trdeg}_kB = m + 2$, then $B^{ac} = F^{ac}$ contains $\eta$, and $\operatorname{dist}(\eta, B^{ac}) = \infty$. So $\operatorname{trdeg}_kB = m + 1$.

**Proposition 9.83.2 (what closing bases can give).**

1. $E$ is a base that is not closed. Indeed $\operatorname{dist}(t_2, E^{ac}) = \rho < \infty$. Also $(E, t_2)$ is a datum of Theorem 9.4.6 if and only if M($F$) holds.
2. Whether a base $B$ is closed depends only on the field $\bar B \subseteq \mathbb{M}$. It does not depend on M($F$).
3. Assume that every transverse base is closed. Then each datum $(B, \eta)$ of Theorem 9.4.6 for $F$ has $B \subseteq E$ and $B^{ac} = E^{ac}$, and such a datum exists if and only if M($F$) holds. So the assumption does not decide M($F$).

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) The distance is Theorem 9.71.9, part 5. The equivalence is Corollary 9.71.11, part 2. (2) This is the definition. (3) By the text before the proposition, $B$ is a base. By Lemma 9.83.1, part 2, $B$ is not closed. By the assumption, $B$ is not transverse, so $x$ is algebraic over $B$. Lemma 9.83.1, part 3, gives $B \subseteq E$, and then $B^{ac} = E^{ac}$. By part 1, a datum over $E$ exists exactly when M($F$) holds. Nothing in this chain decides M($F$). $\square$

So the program "close all transverse bases" can close routes to M($F_{ex}$) through transverse bases. It cannot show that $F_{ex}$ lies in (O). Also its premise is false for some choices with $m \ge 3$ (Proposition 9.83.15).

### Part B. The criterion

**Lemma 9.83.3 (the derivative series in each coordinate).** For each $n \ge 1$ and each $i$, the elements $S^{(i)}_n$ and $R^{(i)}_n$ have value at least $-\gamma_i^+$, and
$$\nu(T^{(i)}_n - \mathfrak d^{(i)}) > n\zeta - \gamma_i^+ - \zeta/4.$$

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct. For $i = 1$ it is Lemma 9.79.18, since $\gamma_1^+ \le \zeta$.

This statement is not in Lean.

*Proof.* The derivation $\mathcal D_{x_i}$ extends to a derivation of $K_0[X]$ with $\mathcal D_{x_i}(X) = 0$, and $f \mapsto f^{\mathcal D_{x_i}}$ is this derivation. It kills $q_j$-th powers, since $q_j$ is a power of $p$. So $S_{n,j-1} = A_j(S_{n,j}) + c_j$ gives
$$S^{\mathcal D_{x_i}}_{n,j-1} = -\mathcal D_{x_i}(z)S_{n,j} - zS^{\mathcal D_{x_i}}_{n,j} + \mathcal D_{x_i}(c_j),$$
with $S^{\mathcal D_{x_i}}_{n,n} = 0$. This is Exercise 4 of Section 9.79 for $\mathcal D_{x_i}$. By induction, and since evaluation at $r_n$ is a ring map,
$$S^{(i)}_n = \sum_{j=1}^n(-z)^{j-1}\big(\mathcal D_{x_i}(c_j) - \mathcal D_{x_i}(z)S_{n,j}(r_n)\big),$$
and $S_{n,j}(r_n) = s_j + A^{(j,n)}(v_n)$. Each $S_{n,j}(r_n)$ lies in $O$, because its coefficients lie in $O$ and $\nu(r_n) > 0$. So each term has value at least $-\gamma_i^+$, and so does $S^{(i)}_n$. The same argument for $S^{\mathcal D_{x_i}}_{n,j}(r_n)$, together with
$$R^{(i)}_n = \sum_{j=1}^n\big(\mathcal D_{x_i}(m_{j-1})S_{n,j}(r_n) + m_{j-1}S^{\mathcal D_{x_i}}_{n,j}(r_n)\big),$$
shows $\nu(R^{(i)}_n) \ge -\gamma_i^+$.

The difference $S^{(i)}_n - \mathfrak d^{(i)}$ is the sum of two pieces.

- The piece $-\mathcal D_{x_i}(z)\sum_{j \le n}(-z)^{j-1}A^{(j,n)}(v_n)$. It is $0$ for $i \ge 2$. For $i = 1$ its value is at least $(\zeta - \gamma_1) + (j - 1)\zeta + (n - j)\zeta + \nu(v_n) \ge n\zeta - \gamma_1^+$.
- The tail $-\sum_{j > n}(-z)^{j-1}(\mathcal D_{x_i}(c_j) - \mathcal D_{x_i}(z)s_j)$, of value at least $n\zeta - \gamma_i^+$.

So $\nu(S^{(i)}_n - \mathfrak d^{(i)}) \ge n\zeta - \gamma_i^+$. The second term of $T^{(i)}_n$ has value at least $n\zeta - \gamma_i^+ - \nu(e_n) > n\zeta - \gamma_i^+ - \zeta/4$. $\square$

**Lemma 9.83.4 (Newton in $r$ variables).** Let $r \ge 1$, let $\psi = (\psi_1, \dots, \psi_r)$ with $\psi_j \in O[Z_1, \dots, Z_r]$, and let $J$ be its Jacobian matrix. Assume that $\nu(\psi_j(0)) \ge \beta$ for each $j$, that $\nu(\det J(0)) = \delta$, and that $\beta > 2\delta$. Then $\psi$ has a common zero $Z^* \in O^r$ with each coordinate of value at least $\beta - \delta$.

Status: a standard lemma, written out in the jac research notes and checked by the referee report on them, which found it correct. It is Lemma 9.79.19 for $r$ variables.

This statement is not in Lean.

*Proof.* The proof of Lemma 9.79.19 works word for word. It does not use $r = 2$. The adjugate of $J(a_k)$ has entries in $O$, the Taylor expansion of $\psi$ at $a_k$ has coefficients in $O$, its terms of degree at least $2$ in the step have value at least twice the value of the step, and $\det J$ changes by a quantity of value greater than $\delta$ along each step. $\square$

**Theorem 9.83.5 (the Jacobian criterion).** Let $f = (f_1, \dots, f_{m+1}) \in F^{m+1}$ be algebraically independent over $k$, and put
$$d_f = w_{t_1} - \sum_{i=1}^m\mathfrak d^{(i)}w_{x_i} \in \mathbb{M}, \qquad w = w(f).$$
If $d_f \ne 0$, then the base $k(f)$ is closed, and so is each base $B$ with $B^{ac} = k(f)^{ac}$. More exactly, there is a constant $C$ such that for each large $n$ some $Q^* \in (k(f)^{ac})^{m+2}$ has $\nu(Q^* - P) \ge \beta_n - C$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct. We use its repairs R1 (the coefficients of $S_{n,j}$ and $R_n$ are sums of monomials, see the Setting) and R2 (the scaling element $\chi$).

This statement is not in Lean.

*Proof.* Write $f_j = g_j(u)/h_j(u)$ with polynomials $g_j, h_j$ over $k$ in $m + 2$ variables and $h_j(P) \ne 0$. Put
$$G_j(Q) = g_j(Q)h_j(P) - g_j(P)h_j(Q) \in \mathbb{M}[Q_1, \dots, Q_{m+2}].$$
Then $G_j(P) = 0$, and $\nabla G_j(P) = h_j(P)^2\nabla f_j(P)$, where $\nabla f_j(P)$ is the row $j$ of $Df$. Below, $C_1, C_2, \dots$ are constants that do not depend on $n$.

The map. For a polynomial $g$ over $K_0$ with coefficients in $\mathbb{Z}[x^{\pm1}]$, let $g(X; \xi)$ be $g$ with $x$ replaced by $\xi$ in its coefficients. For $n \ge 1$ put
$$\varphi_n(Y, X) = \big(x_1(1 + Y_1), \dots, x_m(1 + Y_m), S_{n,0}(r_n + X; x(1 + Y)), R_n(r_n + X; x(1 + Y))\big),$$
with variables $Y = (Y_1, \dots, Y_m)$ and $X$. Then $\varphi_n(0) = P_n := (x, b_n, t_2)$, and $P_n - P$ has the single nonzero coordinate $b_n - t_1$, of value $\beta_n$.

The system. Choose $N_n \ge 0$ such that $N_n + a_i \ge 0$ for each $i$ and each monomial $x^a$ in a coefficient of $S_{n,0}$ or $R_n$. Put $\Pi = \prod_i(1 + Y_i)^{N_n}$ and
$$\psi_j = \Pi^{\deg G_j}\,G_j(\varphi_n(Y, X)), \quad j = 1, \dots, m + 1.$$
A monomial $x^a$ becomes $x^a\prod_i(1 + Y_i)^{a_i}$, so $\Pi$ times the last two coordinates of $\varphi_n$ are polynomials in $(Y, X)$, and each $\psi_j$ is a polynomial.

- Coefficients. Each monomial of a coefficient of $S_{n,0}$ or $R_n$ has value at least $0$, and $\nu(r_n) > 0$. So the last two coordinates of $\Pi\varphi_n$ have coefficients in $O$. The first $m$ coordinates have the coefficients $x_i$, of value at least $-\gamma^-$. The coefficients of $G_j$ lie in $k[P]$, and their values are at least $-C_1$. So each coefficient of each $\psi_j$ has value at least $-C_2$, with $C_2 = C_1 + \gamma^-\max_j\deg G_j$. We may take $C_2 \in \Gamma$. Let $\chi \in \mathbb{M}$ have $\nu(\chi) = C_2$, for example $\chi = t^{C_2}$, and put $\psi' = \chi\psi$. Then $\psi' \in O[Y, X]^{m+1}$.
- Value at $0$. We have $\psi_j(0) = G_j(P_n) = G_j(P_n) - G_j(P)$. This is a polynomial in $b_n - t_1$ without constant term, with coefficients of value at least $-C_3$. So $\nu(\psi_j(0)) \ge \beta_n - C_3$ for large $n$.
- Jacobian at $0$. By the product rule, the factor $\Pi^{\deg G_j}$ adds to $\partial\psi_j/\partial Y_i(0)$ an integer multiple of $\psi_j(0)$, of value at least $\beta_n - C_3$. The rest is $\nabla G_j(P_n)$ times the column $\partial\varphi_n(0)$. Here $\nabla G_j(P_n) = h_j(P)^2\nabla f_j(P) + O(\beta_n - C_4)$, where $O(c)$ stands for a quantity of value at least $c$. A monomial gives $\partial/\partial Y_i(x^a\prod_l(1 + Y_l)^{a_l})(0) = a_ix^a = x_i\mathcal D_{x_i}(x^a)$. So $\partial\varphi_n/\partial Y_i(0) = x_i(e_i, S^{(i)}_n, R^{(i)}_n)$, where $e_i$ is the $i$-th unit vector of $\mathbb{M}^m$. Also $\partial\varphi_n/\partial X(0) = (0, (-z)^n, e_n)$, by the additivity of $A^{(0,n)}$ and $D_n$. By Lemma 9.83.3 these entries have value at least $-\gamma^-$. Hence
$$\det J(0) = \prod_jh_j(P)^2 \cdot \prod_ix_i \cdot \det(Df\,M_n) + O(\beta_n - C_5),$$
where $M_n \in \mathbb{M}^{(m+2) \times (m+1)}$ is the matrix with the columns $(e_i, S^{(i)}_n, R^{(i)}_n)$ for $i \le m$ and $(0, (-z)^n, e_n)$.
- Cauchy-Binet. Put $N_l = (-1)^l\det(M_n \text{ without the row } l)$. The Cauchy-Binet formula gives $\det(Df\,M_n) = \sum_lw_lN_l$. The vector $N$ is a left kernel vector of $M_n$: for each column $c$ of $M_n$, $\sum_lN_l(M_n)_{l,c}$ is, up to sign, the determinant of the matrix $M_n$ with the column $c$ added once more, and this is $0$. Directly, $N_{t_2} = (-1)^{m+2}\det\begin{pmatrix}I_m & 0\\ (S^{(i)}_n)_i & (-z)^n\end{pmatrix} = (-1)^m(-z)^n$. The last column gives $N_{t_1}(-z)^n + N_{t_2}e_n = 0$, so $N_{t_1} = (-1)^{m+1}e_n$. The column $i$ gives $N_{x_i} + N_{t_1}S^{(i)}_n + N_{t_2}R^{(i)}_n = 0$, so $N_{x_i} = (-1)^{m+1}(-e_nT^{(i)}_n)$. Hence
$$\det(Df\,M_n) = (-1)^{m+1}e_n(d_f + \mathcal E_n), \qquad \mathcal E_n = \sum_iw_{x_i}(\mathfrak d^{(i)} - T^{(i)}_n) - w_{t_2}\frac{(-z)^n}{e_n}.$$
By Lemma 9.83.3 and $\nu(e_n) < \zeta/4$, we have $\nu(\mathcal E_n) \ge n\zeta - C_6$.
- So for large $n$, $\delta_n := \nu(\det J(0)) = C_7 + \nu(e_n) + \nu(d_f)$, with $C_7 = \sum_j2\nu(h_j(P)) + \sum_i\gamma_i$. Since $0 \le \nu(e_n) < \zeta/4$, $\delta_n$ is bounded, while $\beta_n \ge n\zeta \to \infty$. For $\psi'$ the value at $0$ is at least $\beta' = \beta_n - C_3 + C_2$, and the Jacobian determinant has the value $\delta'_n = \delta_n + (m + 1)C_2$. So $\beta' > 2\delta'_n$ for large $n$.

Lemma 9.83.4 with $r = m + 1$ gives a common zero $Z^* = (Y^*, X^*)$ of $\psi'$ with $\nu(Z^*) \ge \beta' - \delta'_n \ge \beta_n - C_8$. Put $Q^* = \varphi_n(Z^*)$. Each $1 + Y^*_i$ is a unit, so $\Pi(Z^*) \ne 0$, and $G_j(Q^*) = 0$ for each $j$. The coordinates of $Q^* - P_n$ are values at $Z^*$ of power series without constant term, with coefficients of value at least $-C_9$. With $P_n - P$ we get $\nu(Q^* - P) \ge \beta_n - C_{10}$. For large $n$ this gives $h_j(Q^*) \ne 0$, since $h_j(P) \ne 0$. Then $G_j(Q^*) = 0$ says $g_j(Q^*)/h_j(Q^*) = g_j(P)/h_j(P) = f_j$.

Algebraicity. Put $x^* = x(1 + Y^*)$ and $r^* = r_n + X^*$. The coefficients of $S_{n,0}$ and $R_n$ lie in $\mathbb{Z}[x^{\pm1}]$, so the coordinates of $Q^*$ lie in $k(x^*, r^*)$, and $\operatorname{trdeg}_kk(Q^*) \le m + 1$. Also $f_j = g_j(Q^*)/h_j(Q^*) \in k(Q^*)$, so $k(f) \subseteq k(Q^*)$, and $\operatorname{trdeg}_kk(f) = m + 1$. So $k(Q^*)$ is algebraic over $k(f)$, and $Q^* \in (k(f)^{ac})^{m+2}$. As $n \to \infty$, $Q^* \to P$. So each coordinate of $P$ lies in the closure of $k(f)^{ac}$, which is a field by Lemma 9.83.1, part 1. So $F = k(P)$ lies in it. $\square$

Three checks. Take $f = (x_2, \dots, x_m, t_1, t_2)$. Only the minor without the column $x_1$ is nonzero, so $w = -e_{x_1}$ and $d_f = \mathfrak d^{(1)} = \mathfrak d$. This is Theorem 9.79.20, part 1. Take $f = (x, t_2)$, which generates $U$. Then $w = (-1)^{m+1}e_{t_1}$ and $d_f = \pm 1 \ne 0$. So $U$ is closed, in accord with $F \subseteq \operatorname{cl}(t_2)$ (Theorem 9.71.8, part 6). Take $f = (x, t_1)$, which generates $E$. Then $w = \pm e_{t_2}$ and $d_f = 0$, and $E$ is not closed (Proposition 9.83.2). So the criterion is sharp at $E$.

The proof does not need the base to be transverse. It also replaces the resultant step of the proof of Theorem 9.79.20 by the count $k(f) \subseteq k(Q^*) \subseteq k(x^*, r^*)$. The gain is brevity and a general base. It is not a weaker hypothesis, since $t_1$ is always transcendental over $U$.

### Part C. The invariant $d_B$

For a field $K \subseteq F$ we write $\operatorname{Der}_K(F)$ for the $F$-vector space of derivations of $F$ that kill $K$. We use three standard facts [Mat, Section 26]. First, for a finitely generated extension $F/K$, $\dim_F\Omega_{F/K} \ge \operatorname{trdeg}_KF$, with equality if and only if $F/K$ is separable. Second, a field that is finitely generated over the perfect field $k$ has a separating transcendence basis over $k$. Third, elements $f_1, \dots, f_r$ of $F$ with linearly independent differentials in $\Omega_{F/k}$ are algebraically independent over $k$, and $F/k(f)$ is then separable when $r = m + 1$, by the first fact. Since $\Omega_{F/k}$ has the basis $du_1, \dots, du_{m+2}$, a $k$-derivation $\partial$ of $F$ kills $k(f)$ if and only if $Df \cdot (\partial(u_l))_l = 0$.

**Proposition 9.83.6 (the invariant $d_B$).** Let $B$ be a base.

1. $\tilde B$ is a base with $\tilde B^{ac} = B^{ac}$. Each base $B' \subseteq F$ with $B'^{ac} = B^{ac}$ lies in $\tilde B$. Whether $B$ is closed depends only on $B^{ac}$.
2. Let $F/B$ be separable. Then $\operatorname{Der}_B(F)$ is a line. Let $\partial_B$ span it, and put $d_B = \omega(\partial_B)$. For each transcendence basis $f$ of $B$ over $k$ with $F/k(f)$ separable, $w(f)$ is a nonzero $F$-multiple of $(\partial_B(u_l))_l$, so $d_f \in F^\times d_B$. Such $f$ exist. So the condition $d_B \ne 0$ does not depend on the choices, and $d_B \ne 0$ implies that $B$ is closed (Theorem 9.83.5).
3. Let $F/B$ be separable. Then $[F : BF^p] = p$, and $\operatorname{Der}_B(F) = \operatorname{Der}_{BF^p}(F)$. The kernel of $\partial_B$ is $BF^p$. So $d_B$ depends only on the field $BF^p$, up to a factor in $F^\times$.
4. If $F/B'$ is separable for one base $B'$ with $B'^{ac} = B^{ac}$, then $F/\tilde B$ is separable, $\operatorname{Der}_{B'}(F) = \operatorname{Der}_{\tilde B}(F)$, and $d_{B'} \in F^\times d_{\tilde B}$. So $d_{\tilde B}$, up to $F^\times$, is an invariant of the class of all bases with the same algebraic closure.
5. If $F/B$ is not separable, then $w(f) = 0$ for every transcendence basis $f$ of $B$, and Theorem 9.83.5 gives nothing for $B$. If $F/\tilde B$ is not separable, then $F/B'$ is not separable for every base $B'$ with $B'^{ac} = B^{ac}$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct. It joins two statements of the notes, one on $d_B$ and one on $\tilde B$.

This statement is not in Lean.

*Proof.* (1) The field $\tilde B = B^{ac} \cap F$ contains $B$ and is algebraic over $B$, so $\tilde B^{ac} = B^{ac}$ and $\operatorname{trdeg}_k\tilde B = m + 1$. A base $B' \subseteq F$ with $B'^{ac} = B^{ac}$ lies in $B^{ac} \cap F = \tilde B$. The field $\bar B$ is the closure of $B^{ac}$, so it depends only on $B^{ac}$.

(2) Since $F/B$ is separable of transcendence degree $1$, $\dim_F\Omega_{F/B} = 1$, and $\operatorname{Der}_B(F) = \operatorname{Hom}_F(\Omega_{F/B}, F)$ is a line. The field $B$ is finitely generated over $k$, as a subfield of a finitely generated field, and $k$ is perfect. So $B$ has a separating transcendence basis $f$ over $k$. Then $\Omega_{B/k(f)} = 0$, so $\Omega_{F/k(f)} = \Omega_{F/B}$ has dimension $1$, and $F/k(f)$ is separable. Now let $f$ be any transcendence basis of $B$ with $F/k(f)$ separable. Then $\dim_F\Omega_{F/k(f)} = 1$. This space is the quotient of $\Omega_{F/k}$, of dimension $m + 2$, by the span of the $df_j$. So the $df_j$ are linearly independent, and $\operatorname{rank}Df = m + 1$. Also $B/k(f)$ is separable algebraic, so a derivation that kills $k(f)$ kills $B$, and $\operatorname{Der}_B(F) = \operatorname{Der}_{k(f)}(F)$. This line is the kernel of $Df$, by the remark before the proposition. The vector $w(f)$ is not $0$, since $\operatorname{rank}Df = m + 1$. Also $Df \cdot w(f) = 0$: the row $j$ of this product is the expansion of the determinant of $Df$ with the row $j$ added once more, and this determinant is $0$. So $w(f) = c(\partial_B(u_l))_l$ with $c \in F^\times$, and $d_f = c\,\omega(\partial_B) = c\,d_B$.

(3) Each derivation kills $F^p$, so $\operatorname{Der}_B(F) = \operatorname{Der}_{BF^p}(F)$, and $\Omega_{F/BF^p} = \Omega_{F/B}$ has dimension $1$. Since $F^p \subseteq BF^p$, a $p$-basis of $F$ over $BF^p$ has one element [Mat, Section 26], so $[F : BF^p] = p$. Lemma 6.7.1, parts 2 and 3, with $L = F$ and $K = BF^p$, shows that the kernel of $\partial_B$ is $BF^p$.

(4) The space $\Omega_{F/\tilde B}$ is the quotient of $\Omega_{F/B'}$ by the span of the $db$ with $b \in \tilde B$. So $\dim_F\Omega_{F/\tilde B} \le \dim_F\Omega_{F/B'} = 1$. Also $\dim_F\Omega_{F/\tilde B} \ge \operatorname{trdeg}_{\tilde B}F = 1$. So equality holds, and $F/\tilde B$ is separable. Then $\operatorname{Der}_{\tilde B}(F) \subseteq \operatorname{Der}_{B'}(F)$ are two lines, so they are equal. Part 2 gives $d_{B'} \in F^\times d_{\tilde B}$.

(5) Let $f$ be a transcendence basis of $B$ with $w(f) \ne 0$. Then $\operatorname{rank}Df = m + 1$, so the $df_j$ are independent, and $F/k(f)$ is separable. Then $\dim_F\Omega_{F/k(f)} = 1$. As in part 4, $\Omega_{F/B}$ is a quotient of $\Omega_{F/k(f)}$, of dimension at least $1$, so $F/B$ is separable. The second claim is part 4 read backwards. $\square$

**Corollary 9.83.7 (closed and not closed bases with $d_B = 0$).** Put $B_1 = k(x, t_1 + t_2^p)$. Then $F/B_1$ and $F/E$ are separable, $B_1F^p = EF^p = k(x, t_1, t_2^p)$, and $d_{B_1} = d_E = 0$. The base $E$ is not closed, and $B_1$ is closed. So whether a base is closed is not a function of $d_B$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* We have $d(t_1 + t_2^p) = dt_1$. So the differentials of the generators of $B_1$ and of $E$ are $dx_1, \dots, dx_m, dt_1$ in both cases, and they are independent. So both extensions are separable (Proposition 9.83.6, part 5, read with part 2). Also $EF^p = k(x, t_1)F^p = k(x, t_1, t_2^p)$, and it contains $t_1 + t_2^p$, so $B_1F^p \subseteq EF^p$. Conversely $t_1 = (t_1 + t_2^p) - t_2^p \in B_1F^p$. The derivation $\partial_{t_2}$ kills both fields, so $d_{B_1} = d_E = \omega(\partial_{t_2}) = 0$ up to $F^\times$. The base $E$ is not closed (Proposition 9.83.2). The element $t_2$ is transcendental over $E$, so $t_2^p \notin E$ and $t_1 + t_2^p \notin E$. So $B_1 \not\subseteq E$, and $B_1$ contains $x$, so $B_1$ is closed by Lemma 9.83.1, part 3. $\square$

**Proposition 9.83.8 (the shape of the degenerate locus).** We call the set of bases $B$ with $F/B$ separable and $d_B = 0$ the *degenerate locus*.

1. For $B$ with $F/B$ separable, $d_B = 0$ is the $F$-linear relation $\partial_B(t_1) - \sum_i\partial_B(x_i)\mathfrak d^{(i)} = 0$ among the elements $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ of $\mathbb{M}$.
2. Let $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ be linearly independent over $F$. Then a base $B$ with $F/B$ separable has $d_B = 0$ if and only if $BF^p = EF^p$.
3. The locus of the bases $B$ with $BF^p = EF^p$ contains transverse bases, for example $B_2 = k(x_1 + t_2^p, x_2, \dots, x_m, t_1)$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) This is the definition of $d_B$. (2) Under the independence, $d_B = 0$ gives $\partial_B(t_1) = \partial_B(x_i) = 0$ for each $i$, so $\partial_B \in F\partial_{t_2}$. The derivation $\partial_{t_2}$ kills $EF^p$, and $[F : EF^p] = p$ (Proposition 9.83.6, part 3, for $E$). So its kernel is $EF^p$ by Lemma 6.7.1, part 3. By Proposition 9.83.6, part 3, $BF^p$ is the kernel of $\partial_B$, so $BF^p = EF^p$. Conversely, if $BF^p = EF^p$, then $\operatorname{Der}_B(F) = \operatorname{Der}_{EF^p}(F) = F\partial_{t_2}$, and $d_B \in F\,\omega(\partial_{t_2}) = 0$. (3) The derivation $\partial_{t_2}$ kills $x_1 + t_2^p$, $x_2, \dots, x_m$ and $t_1$. The differentials of these $m + 1$ elements are $dx_1, \dots, dx_m, dt_1$, which are independent. So $F/B_2$ is separable, $\operatorname{Der}_{B_2}(F) = F\partial_{t_2}$, and $B_2F^p = EF^p$ by part 3 of Proposition 9.83.6 and the kernel of $\partial_{t_2}$. Also $B_2(x_1) = k(x, t_1, t_2^p)$ has the transcendence degree $m + 2$, so $x_1$ is transcendental over $B_2$, and $B_2$ is transverse. $\square$

It is open whether $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ are linearly independent over $F$. They are not when (G2) of Corollary 9.79.24 fails (Proposition 9.83.12).

### Part D. The derivative $\mathfrak d$ is never zero

Let $\Gamma' \subseteq \mathbb{R}$ be a subgroup that contains $\zeta$ and all $\varepsilon_{j-1}/Q_{j-1}$, and let $\lambda : \Gamma' \to \mathbb{Z}$ be additive. Put
$$\Phi_\lambda = \sum_{j \ge 1}(-z)^{j-1}\big(\lambda(\varepsilon_{j-1}/Q_{j-1})c_j - \lambda(\zeta)zs_j\big) \in \mathbb{M},$$
with the integer coefficients read in $k$. Since $x_i\mathcal D_{x_i}(t^\gamma) = \operatorname{pr}_i(\gamma)t^\gamma$, we have $x_i\mathfrak d^{(i)} = \Phi_{\operatorname{pr}_i}$. In particular $x_1\mathfrak d = \Phi_{\operatorname{pr}_1}$, and $\operatorname{pr}_1(\zeta) = \varsigma$. For a monomial basis $y = x^A$ of $K_0$, Proposition 9.79.23 gives $y_i\mathfrak d_i = \Phi_{\lambda_i}$. We also put $\pi = (\zeta + \sigma_1)/q_1$ and
$$\varpi = \zeta + \varepsilon_2/Q_1.$$

**Lemma 9.83.9 (the first root).** For $j \ge 1$, $\nu(s_j) = \sigma_j > 0$. Every root of $Y^{q_1} - zY - zg_1$ has the value $\pi$, and $s_1 = g_1 + \Delta_1$ with $\nu(\Delta_1) = \pi$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct. We use its repair R5: the first claim is Theorem 9.71.8, part 1.

This statement is not in Lean.

*Proof.* The first claim is Theorem 9.71.8, part 1. For the second, we follow the proof of Proposition 9.79.21, part 2, which does not use its hypothesis there. Since $Q_1 = q_1$, $g_1^{q_1} = \sum_{j \ge 1}t^{\varepsilon_j}$, so $A_1(g_1) = \sum_{j \ge 1}t^{\varepsilon_j} - zg_1$. Also $A_1(s_1) = s_0 - c_1 = \sum_{j \ge 1}t^{\varepsilon_j}$. The map $A_1$ is additive, so $\Delta_1 = s_1 - g_1$ is a root of $Y^{q_1} - zY - zg_1$, and $\nu(zg_1) = \zeta + \sigma_1$. The Newton polygon has the points $(0, \zeta + \sigma_1)$, $(1, \zeta)$ and $(q_1, 0)$. The middle point lies strictly above the line through the outer two, because $(q_1 - 1)\sigma_1 < \zeta$. This holds since $\sigma_1 = \varepsilon_1/q_1 < \zeta/q_1$. So the polygon has one segment, and every root has the value $\pi$. $\square$

**Theorem 9.83.10 ($\mathfrak d \ne 0$ for every choice).** For every choice in Setting 9.71.6 and every $\lambda$ as above, the coefficient of $t^\varpi$ in $\Phi_\lambda$ is $-\lambda(\zeta)$, read in $k$. So:

1. the coefficient of $t^\varpi$ in $x_1\mathfrak d$ is $-\varsigma \ne 0$, and $\mathfrak d \ne 0$ for every choice. This includes the base of Remark 9.79.28 with $p \mid \alpha_1$ and $\zeta + \sigma_1 \in q_1\Gamma$, where Proposition 9.79.21 does not apply;
2. for a monomial basis $y$ of $K_0$ and an index $i$ with $p \nmid \lambda_i(\zeta)$, we have $\mathfrak d_i \ne 0$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct and checked it by hand.

This statement is not in Lean.

*Proof.* We have $0 < \varepsilon_2 < \zeta$ and $q_1 \ge 16$, so $\zeta < \varpi < \zeta + \zeta/q_1 < 2\zeta$. Also $\varpi < \zeta + \pi$, because $\varepsilon_2/q_1 < \zeta/q_1 < (\zeta + \sigma_1)/q_1 = \pi$. An element of value greater than $\varpi$ has the coefficient $0$ at $t^\varpi$. We split $\Phi_\lambda$ into three parts.

- The terms $\lambda(\varepsilon_{j-1}/Q_{j-1})(-z)^{j-1}c_j$. Here $z$ and $c_j$ are monomials with the coefficient $1$, so each term is an integer multiple of $t^{(j-1)\zeta + \varepsilon_{j-1}/Q_{j-1}}$. For $j = 1$ the exponent is $\varepsilon_0 < \zeta < \varpi$. For $j = 2$ it is $\zeta + \sigma_1$, and $\sigma_1 = \varepsilon_1/Q_1 < \varepsilon_2/Q_1$, so it is not $\varpi$. For $j \ge 3$ it is at least $2\zeta > \varpi$. So these terms give $0$ at $t^\varpi$.
- The terms $-\lambda(\zeta)(-z)^{j-1}zs_j$ with $j \ge 2$. They have value at least $j\zeta + \sigma_j > 2\zeta > \varpi$ (Lemma 9.83.9). They give $0$.
- The term $-\lambda(\zeta)zs_1 = -\lambda(\zeta)zg_1 - \lambda(\zeta)z\Delta_1$. The second summand has the value $\zeta + \pi > \varpi$ (Lemma 9.83.9). The first is $-\lambda(\zeta)\sum_{l \ge 1}t^{\zeta + \varepsilon_l/Q_1}$. Its exponents are distinct, since the $\varepsilon_l$ increase strictly, and the exponent for $l = 2$ is $\varpi$. So it gives $-\lambda(\zeta)$.

So the coefficient is $-\lambda(\zeta)$. For part 1 take $\lambda = \operatorname{pr}_1$, with $\operatorname{pr}_1(\zeta) = \varsigma = \pm 1$. For part 2 take $\lambda = \lambda_i$. $\square$

The proof needs no hypothesis on $\alpha_1$ or on $\zeta + \sigma_1$, and it holds for every root $s_1$ and for all later choices. Proposition 9.79.21, part 2, uses the monomial $t^{\zeta + \pi}$, which is the leading term of $z\Delta_1$. That witness survives only when $\zeta + \pi \notin \Gamma$, since other terms of $\Phi_\lambda$ can have the exponent $\zeta + \pi$ when it lies in $\Gamma$. Theorem 9.83.10 uses the second term of $zg_1$, which lies below $\zeta + \pi$. In the interval $(\zeta, 2\zeta)$ the only term of the first kind is the $j = 2$ term at $\zeta + \sigma_1$, so the only possible partner of a cancellation is the first term of $zg_1$, at the same exponent. The second term of $zg_1$ has no partner.

Section 9.79 leaves this base undecided in four places: item 1 of the list "These are left" in Remark 9.79.28, the sentence "Its first test case" in The next step of Section 9.79, item 3 of What this section does not prove there ("It does not prove $\mathfrak d \ne 0$ for every choice"), and item 4 of What stays open there ("and what happens when $\mathfrak d = 0$"). Theorem 9.83.10 settles the question in all four places.

An example, checked by hand. Let $p = 2$, $q_1 = 16$, $m = 2$, $\gamma = (1, \sqrt 2)$ and $z = x_1$, so $\zeta = 1$ and $\varsigma = 1$. Take $\varepsilon_0 = 3\sqrt 2 - 4 \approx 0.2426$, so $\alpha_1 = \operatorname{pr}_1(\varepsilon_0) = -4$ is even, and Proposition 9.79.21, part 1, does not apply. Take $\varepsilon_1 = 34032 - 24064\sqrt 2 \approx 0.3648$. It lies in $16\Gamma$ and in $(\varepsilon_0, 1)$. Then $\sigma_1 = 2127 - 1504\sqrt 2 \approx 0.0228$, and $\zeta + \sigma_1 = 16(133 - 94\sqrt 2) \in q_1\Gamma$, so Proposition 9.79.21, part 2, does not apply either. Here $\pi = 133 - 94\sqrt 2 \approx 0.0639$. At the exponent $\zeta + \sigma_1$, the series $x_1\mathfrak d = \Phi_{\operatorname{pr}_1}$ gets $-\operatorname{pr}_1(\sigma_1) = -2127$ from the $j = 2$ term of the first kind and $-1$ from the first term of $zg_1$. The sum $-2128$ is $0$ in $k$. So the first two witnesses both fail. Now take any $\varepsilon_2 \in 4096\Gamma \cap (1/2, 1)$, as Setting 9.71.6 (d) allows. Then $\varpi = 1 + \varepsilon_2/16 \in (1.03125, 1.0625)$, so $\varpi < \zeta + \pi \approx 1.0639$, and the coefficient of $t^\varpi$ in $x_1\mathfrak d$ is $-1$, which is $1$ in $k$. We make no claim about the coefficient at $\zeta + \pi$.

**Corollary 9.83.11 (monomial oblique bases).** Let $y = x^A$ with $A \in \operatorname{GL}_m(\mathbb Z)$, fix $i$, and let $W \subseteq \Gamma/p\Gamma$ be the $\mathbb{F}_p$-span of the classes of $\zeta$ and of all $\varepsilon_{j-1}/Q_{j-1}$ with $j \ge 1$.

1. $\mathfrak d_i \ne 0$ if and only if $\lambda_i$ modulo $p$ does not vanish on $W$.
2. Condition (G2) of Corollary 9.79.24 alone gives $\mathfrak d_i \ne 0$ for all $y$ and $i$. Condition (G1) is not needed.
3. We have $y_i\mathfrak d_i = \sum_l\lambda_i(\gamma_l)x_l\mathfrak d^{(l)}$. For $f = (y_j\ (j \ne i), t_1, t_2)$, $d_f \in F^\times\mathfrak d_i$. So if $\mathfrak d_i \ne 0$, the base $E'_i$ is closed.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) If $p \nmid \lambda_i(\zeta)$, then $\mathfrak d_i \ne 0$ by Theorem 9.83.10, part 2, and $\lambda_i$ modulo $p$ is not $0$ on the class of $\zeta$. If $p \mid \lambda_i(\zeta)$, Proposition 9.79.23, part 3, says that $\mathfrak d_i \ne 0$ if and only if $p \nmid \lambda_i(\varepsilon_{j-1}/Q_{j-1})$ for some $j$. In both cases the condition is that $\lambda_i$ modulo $p$ is not $0$ on some generator of $W$.

(2) Under (G2), $W = \Gamma/p\Gamma$. Since $\lambda_i(\nu(y_i)) = 1$, the form $\lambda_i$ modulo $p$ is not $0$ on $W$.

(3) On a monomial, $y_i\,\partial/\partial y_i(t^\gamma) = \lambda_i(\gamma)t^\gamma = \sum_l\lambda_i(\gamma_l)\operatorname{pr}_l(\gamma)t^\gamma$. So $y_i\,\partial/\partial y_i = \sum_l\lambda_i(\gamma_l)x_l\mathcal D_{x_l}$ on $K_0$. The series $\mathfrak d^{(\mathcal D)} = \sum_j(-z)^{j-1}(\mathcal D(c_j) - \mathcal D(z)s_j)$ is $K_0$-linear in the derivation $\mathcal D$, which gives the relation. Now $F = k(y, t_1, t_2)$, and the derivation $\partial = \partial/\partial y_i$ of $F$ with $y_j$ ($j \ne i$), $t_1$ and $t_2$ fixed spans $\operatorname{Der}_{k(f)}(F)$. It has $\partial(t_1) = 0$ and $\partial(x_l) = \lambda_i(\gamma_l)x_l/y_i$, since $x_l = \prod_ry_r^{\lambda_r(\gamma_l)}$. So $\omega(\partial) = -\sum_l\lambda_i(\gamma_l)(x_l/y_i)\mathfrak d^{(l)} = -\mathfrak d_i$. The differentials of $f$ are independent, so $F/k(f)$ is separable, and Proposition 9.83.6, part 2, gives $d_f \in F^\times\mathfrak d_i$. Theorem 9.83.5 gives the last claim. $\square$

So for $m = 2$ the condition of part 1 is easy to test. When it fails, Theorem 9.83.5 says nothing about $E'_i$ by itself. Part E treats this case.

### Part E. The degenerate monomial bases

Let $y = x^A$ with $A \in \operatorname{GL}_m(\mathbb Z)$, fix $i$, and put $\lambda = \lambda_i$. We call $(y, i)$ *degenerate* if $\mathfrak d_i = 0$. By Corollary 9.83.11 this holds if and only if $p$ divides $\lambda(\zeta)$ and every $\lambda(\varepsilon_{j-1}/Q_{j-1})$. Since $\lambda(\nu(y_i)) = 1$, this needs $W \ne \Gamma/p\Gamma$, so (G2) fails. Degenerate pairs exist. Take $p = 2$, $m = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$, $z = x_1$, $y = x$, $i = 2$ and $\lambda = \operatorname{pr}_2$, and take $\varepsilon_0$ and all $\varepsilon_{j-1}/Q_{j-1}$ in the dense subgroup $\mathbb{Z} + 2\mathbb{Z}\sqrt 2$. The sets $Q_j(\mathbb{Z} + 2\mathbb{Z}\sqrt 2) \cap (\max(\varepsilon_{j-1}, \zeta - 1/j), \zeta)$ are not empty by density, and they lie in $Q_j\Gamma$, as Setting 9.71.6 (d) asks. Then $\lambda(\zeta) = 0$ and each $\lambda(\varepsilon_{j-1}/Q_{j-1})$ is even.

We split the degenerate pairs into three sub-cases.

- (a) Not kernel, with (Θ$_h$). Some of the integers $\lambda(\zeta)$ and $\lambda(\varepsilon_{j-1}/Q_{j-1})$ is not $0$. Let $p^h$, with $h \ge 1$, be the largest power of $p$ that divides all of them. Condition (Θ$_h$) says that $p^h \mid \lambda(\theta_n)$ for each $n$.
- (b) Not kernel, and (Θ$_h$) fails.
- (c) The kernel case: $\lambda(\zeta) = 0$ and $\lambda(\varepsilon_{j-1}/Q_{j-1}) = 0$ for each $j$, as integers. This is the kernel case of Section 9.84.

The number $h$ depends only on the choices (a) to (d) of Setting 9.71.6. Condition (Θ$_h$) is a condition on the choice (f), and it can always be met. Indeed $\lambda^{-1}(p^h\mathbb{Z})$ has finite index in $\Gamma$, so it has the rank $m \ge 2$ and is dense in $\mathbb{R}$, and it meets each interval $(\kappa_n, \kappa_n + \zeta/q_n)$. The example above is not in the kernel case, since $\mathbb{Z} \cap (0, 1)$ is empty.

**Proposition 9.83.12 (a linear relation when (G2) fails).** If (G2) of Corollary 9.79.24 fails, then there are a monomial basis $y$ and an index $i$ with $\mathfrak d_i = 0$, and $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ are linearly dependent over $F$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Let $\phi$ be a nonzero $\mathbb{F}_p$-linear form on $\Gamma/p\Gamma$ that vanishes on $W$. Some $\phi(\gamma_{l_0})$ is not $0$. Choose an integer $a_{l_0} \equiv \phi(\gamma_{l_0})$ modulo $p$, so $p \nmid a_{l_0}$. By the Chinese remainder theorem, choose integers $a_l \equiv \phi(\gamma_l)$ modulo $p$ and $a_l \equiv 1$ modulo $a_{l_0}$ for $l \ne l_0$. Since $m \ge 2$, $\gcd(a_1, \dots, a_m) = 1$. So $\lambda = \sum_la_l\operatorname{pr}_l$ is a primitive element of $\operatorname{Hom}(\Gamma, \mathbb{Z})$, and it is part of a basis of this group. The dual basis of $\Gamma$ gives a monomial basis $y = x^A$ with $\lambda = \lambda_i$ for some $i$. The form $\lambda$ modulo $p$ is $\phi$, which vanishes on $W$, so $\mathfrak d_i = 0$ by Corollary 9.83.11, part 1. Part 3 of that corollary gives $\sum_la_lx_l\mathfrak d^{(l)} = 0$. The coefficient $a_{l_0}x_{l_0}$ is not $0$ in $F$, so this is a nontrivial relation. $\square$

It is open whether $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ are linearly independent over $F$ when (G2) holds.

**Lemma 9.83.13 (the criterion in other monomial coordinates).** Let $\Gamma' \subseteq \Gamma$ be a subgroup of rank $m$ that contains $\zeta$, all $\varepsilon_{j-1}/Q_{j-1}$ and all $\theta_n$. Let $\gamma'_1, \dots, \gamma'_m$ be a basis of $\Gamma'$. Put $x'_l = t^{\gamma'_l}$, $K'_0 = k(x')$, $F' = K'_0(t_1, t_2) \subseteq F$ and $u' = (x', t_1, t_2)$. Define the derivations $\mathcal D_{x'_l} = \partial/\partial x'_l$ on $K'_0$, the series $\mathfrak d'^{(l)}$, the vectors $w'(f)$ and the numbers $d'_f$ as in the Setting, with $x'$ and $u'$ in place of $x$ and $u$. Then Lemma 9.83.3 and Theorem 9.83.5 hold for $F'$ in these coordinates. So if $f \in F'^{m+1}$ is algebraically independent over $k$ and $d'_f \ne 0$, then $F'$ lies in the closure of $k(f)^{ac}$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct after its repair R1: the coefficients of $S_{n,j}$ and $R_n$ are sums of monomials, not single monomials.

This statement is not in Lean.

*Proof.* The proofs of Lemma 9.83.3 and Theorem 9.83.5 use only the following facts.

- Each coefficient of $S_{n,j}$ and of $R_n$ is a $\mathbb{Z}$-linear combination of monomials $t^\gamma$ with $\gamma \ge 0$ in the monoid generated by $\zeta$, the $\varepsilon_{j-1}/Q_{j-1}$ and the $\theta_j$ (the Setting). This monoid lies in $\Gamma'$, so these monomials are Laurent monomials in $x'$.
- $\mathcal D_{x'_l}(t^\gamma) = \mu_l(\gamma)t^\gamma/x'_l$, where $\mu_l$ is the $l$-th coordinate in the basis $\gamma'$. So $\mathcal D_{x'_l}$ lowers values by at most $\max(\gamma'_l, 0)$, and it kills $X$ and $q$-th powers.
- The identities $S_{n,0}(r_n) = b_n$, $R_n(r_n) = t_2$, $S_{n,0}(r_n + X) = b_n + A^{(0,n)}(X)$ and $R_n(r_n + X) = t_2 + D_n(X)$, and the values $\nu(e_n) < \zeta/4$, $\beta_n \to \infty$ and $\nu(A^{(j,n)}(v_n)) = (n - j)\zeta + \nu(v_n)$. These are statements about elements of $\mathbb{M}$, and they do not depend on the coordinates.
- The count $k(Q^*) \subseteq k(x'^*, r^*)$, which uses the first fact.
- $F' = k(u')$ with $u'$ algebraically independent over $k$. Since $\Gamma/\Gamma'$ is finite, some power of each $x_l$ lies in $K'_0$, so $F/F'$ is algebraic and $\operatorname{trdeg}_kF' = m + 2$.

Nothing else is used. $\square$

**Proposition 9.83.14 (sub-case (a) is closed).** In sub-case (a), the base $E'_i = k(y_j\ (j \ne i), t_1, t_2)$ is closed. So no datum of Theorem 9.4.6 for $F$ has a base $B$ with $B^{ac} = E_i'^{ac}$, and no element of $F^h$ has transcendental type over $E'_i$ with finite distance (Lemma 9.83.1, part 2).

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Put $\eta = y_i^{p^h}$ and $\Gamma' = \lambda^{-1}(p^h\mathbb{Z})$. This group has the basis $\nu(y_j)$ ($j \ne i$) and $p^h\nu(y_i)$, since $\lambda$ is the $i$-th coordinate in the basis $\nu(y)$. By the choice of $h$ and by (Θ$_h$), $\Gamma'$ contains $\zeta$, all $\varepsilon_{j-1}/Q_{j-1}$ and all $\theta_n$. We apply Lemma 9.83.13 with $x' = (y_j\ (j \ne i), \eta)$, $F' = k(x', t_1, t_2)$ and $f = (y_j\ (j \ne i), t_1, t_2) \in F'^{m+1}$. In the coordinates $u'$, the matrix $Df$ is the identity matrix without the column of $\eta$. So $w'(f) = \pm e_\eta$ and $d'_f = \mp\mathfrak d'^{(\eta)}$. Here $\mathcal D_\eta(t^\gamma) = \lambda'(\gamma)t^\gamma/\eta$ with $\lambda' = \lambda/p^h$ on $\Gamma'$, so $\eta\,\mathfrak d'^{(\eta)} = \Phi_{\lambda'}$. By the choice of $h$, $\lambda'$ is prime to $p$ on $\zeta$ or on some $\varepsilon_{j-1}/Q_{j-1}$. If $p \nmid \lambda'(\zeta)$, then Theorem 9.83.10, for $\lambda'$ on $\Gamma'$, gives the coefficient $-\lambda'(\zeta) \ne 0$ at $t^\varpi$. If $p \mid \lambda'(\zeta)$, the terms with $zs_j$ vanish in $k$, and $\Phi_{\lambda'} = \sum_j\lambda'(\varepsilon_{j-1}/Q_{j-1})(-z)^{j-1}c_j$. This is a sum of monomials with strictly increasing exponents (proof of Proposition 9.79.21), and one of its coefficients is not $0$ in $k$. In both cases $d'_f \ne 0$, and Lemma 9.83.13 gives $F' \subseteq \bar B$ for $B = k(f) = E'_i$. Now $y_i$ is a root of $X^{p^h} - \eta$ with $\eta \in \bar B$, and $\bar B$ is algebraically closed (Lemma 9.83.1, part 1). So $y_i \in \bar B$, and $F = F'(y_i) \subseteq \bar B$. $\square$

In sub-case (b), some coefficient of $R_n$ involves a monomial $t^\gamma$ with $p^h \nmid \lambda(\gamma)$, so it is not a Laurent monomial in $\eta$, and Lemma 9.83.13 does not apply with $\Gamma' = \lambda^{-1}(p^h\mathbb{Z})$. Sub-case (b) is open.

The kernel case is treated in Section 9.84. We use its notation: $H_\lambda = \ker\lambda$ and $\mathbb{M}_\lambda = k((t^{\mathbb{Q}H_\lambda}))$. We write $H_\lambda$ and not $H$, because $H$ is the field $k((t^\Gamma))$.

**Proposition 9.83.15 (the kernel case gives bases that are not closed).** Let $(y, i)$ be in sub-case (c).

1. Then $m \ge 3$. For each $m \ge 3$ there are choices of Setting 9.71.6 in sub-case (c) with $\theta_n \in H_\lambda$ for each $n$ and $t_2 \in \mathbb{M}_\lambda$.
2. Assume $\theta_n \in H_\lambda$ for each $n$ and $t_2 \in \mathbb{M}_\lambda$. Then $E'_i \subseteq \mathbb{M}_\lambda$, and $\nu(y_i - c) \le \nu(y_i)$ for every $c$ in the closure of $E_i'^{ac}$. So $\operatorname{dist}(y_i, E_i'^{ac}) \le \nu(y_i) < \infty$, and $E'_i$ is a transverse base that is not closed.
3. Under the assumption of part 2, $y_i$ is value-transcendental over $E'_i$, and $\nu(y_i - E'_i)$ has the largest element $\nu(y_i)$, attained at $0$. So $y_i$ has neither type of Definition 3.58.2 over $E'_i$.
4. Under the assumption of part 2, $(E'_i, y_i)$ is a datum of Theorem 9.4.6 if and only if M($F$) holds. So this base gives no route to M($F$) that is not circular.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct after its repairs R6 (the choices exist) and R7 (the letter $H_\lambda$). Part 1 is Corollary 9.84.7, parts 1 and 5.

This statement is not in Lean.

*Proof.* (1) This is Corollary 9.84.7, parts 1 and 5, with $y' = y$.

(2) By Corollary 9.84.7, part 2, each $\varepsilon_j$ lies in $Q_jH_\lambda$, so $t_1 = g_0$ has support in $H_\lambda$ and lies in $\mathbb{M}_\lambda$. The elements $y_j$ with $j \ne i$ are monomials with values in $H_\lambda$, and $t_2 \in \mathbb{M}_\lambda$ by assumption. So $E'_i \subseteq \mathbb{M}_\lambda$. The field $\mathbb{M}_\lambda$ is a Hahn field with a divisible value group and the algebraically closed residue field $k$, so it is algebraically closed [Kap42]. It is closed in $\mathbb{M}$, since a limit of series with support in $\mathbb{Q}H_\lambda$ has support in $\mathbb{Q}H_\lambda$. So the closure of $E_i'^{ac}$ lies in $\mathbb{M}_\lambda$. The real numbers $\gamma_1, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$, and $\lambda \otimes \mathbb{Q}$ is $1$ on $\nu(y_i)$ and $0$ on $\mathbb{Q}H_\lambda$. So $\nu(y_i) \notin \mathbb{Q}H_\lambda$. For $c \in \mathbb{M}_\lambda$ the series $y_i - c$ has the coefficient $1$ at $t^{\nu(y_i)}$, so $\nu(y_i - c) \le \nu(y_i)$. So $y_i$ is not in the closure of $E_i'^{ac}$, and $E'_i$ is not closed. Also $F = E'_i(y_i)$ has the transcendence degree $m + 2$, so $y_i$ is transcendental over $E'_i$. Since $K_0 = k(y)$, the family $x$ is not algebraic over $E'_i$, and $E'_i$ is transverse.

(3) We have $\nu(E_i'^\times) \subseteq \mathbb{Q}H_\lambda$, and $\nu(y_i) \notin \mathbb{Q}H_\lambda$. So $y_i$ is value-transcendental over $E'_i$. For $c \in E'_i$, $\nu(c) \ne \nu(y_i)$, so $\nu(y_i - c) = \min(\nu(y_i), \nu(c)) \le \nu(y_i)$, with equality at $c = 0$. So neither type of Definition 3.58.2 applies, as in the last case of Theorem 9.79.20, part 2.

(4) We have $F \subseteq h(E'_i(y_i))$ and $\operatorname{dist}(y_i, E_i'^{ac}) < \infty$ by part 2. Theorem 9.4.6 also asks M($E'_i(y_i)$), which is M($F$). $\square$

**Corollary 9.83.16 (monomial oblique bases for $m = 2$).** For $m = 2$, every monomial oblique base $E'_i$ is closed, except possibly in sub-case (b). For each $m \ge 3$ there are choices of Setting 9.71.6 with transverse bases that are not closed.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct after its repair R6.

This statement is not in Lean.

*Proof.* Let $m = 2$. If $\mathfrak d_i \ne 0$, then $E'_i$ is closed (Corollary 9.83.11, part 3). In sub-case (a) it is closed (Proposition 9.83.14). Sub-case (c) does not occur (Proposition 9.83.15, part 1). This leaves sub-case (b). The second claim is Proposition 9.83.15, parts 1 and 2. $\square$

For the choices of Proposition 9.83.15, part 2, Section 9.84 settles the step from $E'_i$ to $F$. The field $E'_i$ is the field $F_{ex}$ for $(H_\lambda, \gamma_1)$, of dimension $m - 1$, and $F = E'_i(y_i)$ is its padding (Corollary 9.84.7, part 3). Since $y_i$ is value-transcendental over $E'_i$, M($E'_i$) implies M($F$) (Corollary 9.84.7, part 4, by Theorem 9.84.1). So for these choices the base $E'_i$ is not closed, and still it gives no obstruction to M($F$): M($F_{ex}$) in dimension $m$ follows from M($F_{ex}$) in dimension $m - 1$. The induction on $m$ stops at $m = 2$, where the kernel case does not occur (Proposition 9.84.8). For the other choices of the kernel case, where some $\theta_n$ is not in $H_\lambda$ or $t_2$ is not in $\mathbb{M}_\lambda$, it is open whether $E'_i$ is closed (see the text after Corollary 9.84.7).

### Part F. Transverse bases that are not monomial

**Proposition 9.83.17 (transverse bases).** Let $B$ be a transverse base with $F/\tilde B$ separable, and let $\partial_B$ span $\operatorname{Der}_{\tilde B}(F)$.

1. If $d_{\tilde B} \ne 0$, then $B$ is closed. So for every base $B'$ with $B'^{ac} = B^{ac}$ there is no datum $(B', \eta)$ of Theorem 9.4.6, and no $\eta \in F^h$ has transcendental type over $B'$ with $\operatorname{dist}(\eta, B') < \infty$.
2. Relative to Corollary 9.65.7, part 1: for every base $B'$, there is no $\eta \in F^h$ with $F \subseteq h(B'(\eta))$ and $\eta \in \hat B'$. This part does not need $d_{\tilde B} \ne 0$.
3. If $d_{\tilde B} = 0$, then either (α) $\tilde BF^p = EF^p = k(x, t_1, t_2^p)$, or (β) the elements $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ satisfy the nontrivial $F$-linear relation $\partial_B(t_1) - \sum_i\partial_B(x_i)\mathfrak d^{(i)} = 0$ with $\partial_B(x) \ne 0$.

Status: a result of this project from the jac research notes, checked by the referee report on them. The report found a gap in a side clause of part 1 on density, and we use its repair R8, which gives part 2. Part 2 is relative to Corollary 9.65.7.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.83.6, parts 2 and 4, $d_{\tilde B} \ne 0$ gives that $\tilde B$ is closed, and $\bar B = \overline{\tilde B}$. Lemma 9.83.1, part 2, gives the rest.

(2) Let $\eta \in \hat B'$. The henselization of $B'(\eta)$ lies in its completion (Theorem 4.2.11, part 3), and this completion is $\hat B'$. So $F \subseteq \hat B'$, and $B'$ is a dense subfield of $F$ of transcendence degree $m + 1$. The field $F$ has the data of T5-R (Theorem 9.71.8, part 4), and (C) fails for it (Theorem 9.71.9, part 4). This contradicts Corollary 9.65.7, part 1.

(3) If $\partial_B(x) = 0$, then $d_{\tilde B} = 0$ gives $\partial_B(t_1) = 0$, so $\partial_B \in F\partial_{t_2}$. The kernel of $\partial_{t_2}$ is $EF^p$, and the kernel of $\partial_B$ is $\tilde BF^p$ (Proposition 9.83.6, part 3). So $\tilde BF^p = EF^p$. If $\partial_B(x) \ne 0$, the relation $d_{\tilde B} = 0$ is nontrivial. $\square$

So the transverse bases fall into four classes. Bases with $d_{\tilde B} \ne 0$ are closed. The bases of class (α) have $\tilde BF^p = EF^p$, and $B_2$ of Proposition 9.83.8 is one of them. The bases of class (β) lie on an $F$-linear relation among $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ with $\partial_B(x) \ne 0$, and they exist exactly when such a relation exists. The degenerate monomial bases of Part E are of class (β): for $f = (y_j\ (j \ne i), t_1, t_2)$ the derivation $\partial/\partial y_i$ has $\partial(x_l) = \lambda_i(\gamma_l)x_l/y_i$, which is not $0$ in $k$ for some $l$, since $\sum_l\operatorname{pr}_l(\nu(y_i))\lambda_i(\gamma_l) = \lambda_i(\nu(y_i)) = 1$. So class (β) contains transverse bases that are not closed, for $m \ge 3$ and suitable choices (Proposition 9.83.15). The last class is the class of bases with $F/\tilde B$ inseparable, where Theorem 9.83.5 says nothing (Proposition 9.83.6, part 5). It is open whether class (α) contains a transverse base that is not closed.

Put $E^{[1]} = EF^p = k(x, t_1, t_2^p)$. A base $B$ of class (α) lies in $E^{[1]}$. Since $F/E^{[1]}$ is purely inseparable and $\bar B$ is algebraically closed, $B$ is closed if and only if $E^{[1]} \subseteq \bar B$. A base of class (α) that is not transverse is closed exactly when $B \not\subseteq E$ (Lemma 9.83.1, part 3). For example $B_1$ is closed and $E$ is not (Corollary 9.83.7).

**Remark 9.83.18 (the base $B_2$, a heuristic).** We expect that $B_2 = k(x_1 + t_2^p, x_2, \dots, x_m, t_1)$ is closed. This is a heuristic, and it is not proved. Look for $Q^* = (x_1(1 + Y), x', S_{n,0}(r_n + X; \cdot), R_n(r_n + X; \cdot))$ with the same $B_2$-coordinates as $P$, where $x' = (x_2, \dots, x_m)$ and only $x_1$ is changed in the coefficients. The equation for $x_1 + t_2^p$ reads $x_1Y = -(R_n(r_n + X; x_1(1 + Y)) - t_2)^p$. To leading order this gives $Y \approx -(e_nX)^p/x_1$. In the equation for $t_1$, the term in $Y$ is $x_1S^{(1)}_nY \approx -S^{(1)}_ne_n^pX^p$. By Lemma 9.83.3, $S^{(1)}_n$ is $\mathfrak d$ up to terms of value at least $n\zeta - C$, and $\mathfrak d \ne 0$ by Theorem 9.83.10. So to leading order the equation for $t_1$ is
$$g(X) \approx (b_n - t_1) + (-z)^nX - \mathfrak d\,e_n^pX^p.$$
Its Newton polygon has the points $(0, \beta_n)$, $(1, n\zeta)$ and $(p, C)$ with $C = \nu(\mathfrak d) + p\nu(e_n)$ bounded. The middle point lies above the segment through the outer two when $\beta_n(1 - 1/p) + C/p < n\zeta$. This holds for large $n$, since $\beta_n - n\zeta = \theta_n + \sigma_{n+1}$ is bounded. So every root has a value close to $(\beta_n - C)/p$, which tends to $\infty$. Then $Q^* \to P$, and $Q^*$ is algebraic over $B_2$ by the count of Theorem 9.83.5. This would show that $B_2$ is closed. A proof needs these steps.

- Solve the first equation as $Y = \Psi(X)$, a power series over $\mathbb{M}$ that converges near $0$. This is the implicit function theorem over the complete field $\mathbb{M}$, with $\partial/\partial Y = x_1 + O(\beta_n)$.
- Control the mixed and higher terms: the terms $X^q$ of $A^{(0,n)}$ with $q \ge q_1$, and the terms of degree at least $2$ in $Y$.
- Control the dependence on $Y$ of $e_n$ and of the other coefficients through $x_1(1 + Y)$. It changes the coefficients of $X$ and of $X^p$ by quantities of value at least $p\nu(e_nX) + O(1)$. This is harmless, but it must be written out.
- Apply the Newton polygon of a convergent power series over $\mathbb{M}$, by Weierstrass preparation, to $g(X) = $ the equation for $t_1$ at $(X, \Psi(X))$.

Lemma 9.83.4 cannot replace this argument (Remark 9.83.25, D4). We expect a similar argument of second order for the other transverse bases of class (α), but we have not checked any base other than $B_2$.

Status: a heuristic of this project from the jac research notes, checked by the referee report on them, which rechecked the leading order and added the third item of the list.

This statement is not in Lean.

### Part G. Consequences for data, steps, H1 and H2

**Theorem 9.83.19 (data and steps on $F_{ex}$).** For every choice of Setting 9.71.6:

1. Every datum $(B, \eta)$ of Theorem 9.4.6 for $F$ has a base $B$ that is not closed. So does every $\eta \in F^h$ of transcendental type over a base $B$ with $\operatorname{dist}(\eta, B) < \infty$. Relative to Corollary 9.65.7, the same holds for every step of transcendental type $B \subseteq B(\eta)$ with $\eta \in F^h$ and $F \subseteq h(B(\eta))$, as in Theorem 3.58.7.
2. A base that is not transverse and not closed lies in $E$. A datum $(B, \eta)$ with $x$ algebraic over $B$ has $B \subseteq E$ (Proposition 9.79.16).
3. A transverse base $B$ that is not closed has $F/\tilde B$ inseparable or $d_{\tilde B} = 0$. So it lies in class (α), in class (β), or in the inseparable class of Part F.
4. The oblique base $E' = k(x_2, \dots, x_m, t_1, t_2)$ is closed. So is every monomial oblique base $E'_i$ such that $\lambda_i$ modulo $p$ does not vanish on $W$, in particular each $E'_i$ with $p \nmid \lambda_i(\zeta)$. Theorem 9.79.20 holds with no condition on the choice.
5. For each $m \ge 3$ there are choices with transverse bases that are not closed.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct. We use its repair R3: the clause on steps of transcendental type in part 1 is relative to Corollary 9.65.7. The clause on data does not need it.

This statement is not in Lean.

*Proof.* (1) The base of a datum is a base in our sense (the text after Lemma 9.83.1). A datum has $\operatorname{dist}(\eta, B^{ac}) < \infty$, and a closed base excludes this (Lemma 9.83.1, part 2). The second sentence is also Lemma 9.83.1, part 2. Now let $B \subseteq B(\eta)$ be a step of transcendental type with $\eta \in F^h$ and $F \subseteq h(B(\eta))$. By Lemma 3.58.4, parts 1 and 3, the approximation type of $\eta$ over $B$ is transcendental, and $\eta$ is transcendental over $B$. So $\operatorname{trdeg}_kB = m + 1$, and $B$ is a base. By Proposition 9.83.17, part 2, $\eta \notin \hat B$, so $\operatorname{dist}(\eta, B) < \infty$. The second sentence applies.

(2) Lemma 9.83.1, part 3, and Proposition 9.79.16.

(3) If $F/\tilde B$ is separable and $d_{\tilde B} \ne 0$, then $B$ is closed (Proposition 9.83.17, part 1). Part 3 of that proposition gives the classes.

(4) Theorem 9.83.10, part 1, gives $\mathfrak d \ne 0$, so Theorem 9.79.20 applies. Corollary 9.83.11 gives the claim on $E'_i$.

(5) Corollary 9.83.16, which rests on Proposition 9.83.15, parts 1 and 2. $\square$

**Proposition 9.83.20 (the Frobenius ladder).** Let $j \ge 1$, $\tau = t_1^{p^j}$ and $P^{(j)} = K_0(\tau, t_2)$, as in Proposition 9.79.11. Let $B \subseteq P^{(j)}$ be a base.

1. $B$ is closed if and only if $P^{(j)} \subseteq \bar B$.
2. Let $f$ be a transcendence basis of $B$, and let $w^{(j)}(f)$ be its vector of maximal minors in the coordinates $(x, \tau, t_2)$ of $P^{(j)}$. Then $F/k(f)$ is separable if and only if $w^{(j)}_\tau(f) \ne 0$.
3. If $F/B$ is separable, then $\operatorname{Der}_B(F) = F\partial_{t_1}$ and $d_B = \omega(\partial_{t_1}) = 1$. So $B$ is closed.
4. Run Theorem 9.83.5 inside $P^{(j)}$, with the map $(x(1 + Y), S_{n,0}(r_n + X)^{p^j}, R_n(r_n + X))$. This criterion applies exactly when $w^{(j)}_\tau(f) \ne 0$, that is, in the case of part 3, and then it shows that $B$ is closed. When $F/B$ is not separable, neither criterion says anything.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) The extension $F/P^{(j)}$ is purely inseparable, and $\bar B$ is algebraically closed (Lemma 9.83.1, part 1).

(2) The space $\Omega_{F/k}$ has the basis $dx_1, \dots, dx_m, dt_1, dt_2$, and $d\tau = p^jt_1^{p^j - 1}dt_1 = 0$. Write $f_l = g_l(x, \tau, t_2)$ with rational functions $g_l$. Then $df_l = \sum_i(\partial g_l/\partial x_i)dx_i + (\partial g_l/\partial t_2)dt_2$. So the $df_l$ are linearly independent if and only if the square matrix of the partial derivatives in $(x, t_2)$ is invertible. Its determinant is $\pm w^{(j)}_\tau(f)$. Over the perfect field $k$, $F/k(f)$ is separable if and only if the $df_l$ are linearly independent (the facts before Proposition 9.83.6).

(3) The derivation $\partial_{t_1}$ kills $x$, $t_2$ and $\tau$, so it kills $P^{(j)} \supseteq B$. Since $\operatorname{Der}_B(F)$ is a line, it is $F\partial_{t_1}$, and $\omega(\partial_{t_1}) = 1$. Proposition 9.83.6, part 2, with Theorem 9.83.5 gives that $B$ is closed.

(4) The second coordinate of the map is a $p^j$-th power, so all its partial derivatives vanish, and its value at $0$ differs from $\tau$ by $(b_n - t_1)^{p^j}$, of value $p^j\beta_n$. The matrix $M_n$ now has a zero row at $\tau$. By the Cauchy-Binet formula only the minor without the row of $\tau$ survives, and this minor is $\det\begin{pmatrix}I_m & 0\\ (R^{(i)}_n)_i & e_n\end{pmatrix} = e_n$. The rest is the proof of Theorem 9.83.5, now with $\delta_n = C + \nu(e_n) + \nu(w^{(j)}_\tau)$, which is bounded. The hypothesis $w^{(j)}_\tau \ne 0$ is the condition of part 2, and then part 3 applies. $\square$

So the ladder gives no closed bases beyond Theorem 9.83.5. With Proposition 9.79.11 (the ladder fields lie in cell 4) and Proposition 9.80.10 (Frobenius roots give no new case), the ladder gives nothing new for closed bases.

In the next two propositions we use Setting S of Definition 3.59.1 for the field $F = F_{ex}$. We write $E_S$ for the field called $E$ there, so that M($E_S$) holds and $F = E_S(t)$.

**Proposition 9.83.21 (H1 on $F_{ex}$).** Let Setting S hold for $F = F_{ex}$, and let $E_S = E_0(b)$ with $k \subseteq E_0$ and $b$ transcendental over $E_0$, as in Theorem 3.59.13. Put $B = E_0(t)$.

1. $B$ is a base. Relative to Corollary 9.65.7, $b$ does not lie in the closure of $B$. So the first alternative of (H1b) never holds.
2. Relative to Corollary 9.65.7: if $b$ is a limit of a pCs in $B$ of transcendental type, then $\operatorname{dist}(b, B^{ac}) < \infty$, so $B$ is not closed. Hence Theorem 3.59.13 can be used on $F$ only over a base $E_0(t)$ that is not closed. Such a base lies in $E$, or it is a transverse base as in Theorem 9.83.19, part 3.
3. In the main case, with $E_S = E$, $E_0 = K_0$ and $b = t_1$, the base is $B = U$, and $U$ is closed. So H1 fails there.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct. Parts 1 and 2 are relative to Corollary 9.65.7 (repair R3 of the report).

This statement is not in Lean.

*Proof.* The field $F = E_S(t)$ has the transcendence degree $m + 2$, and $t$ is transcendental over $E_S$. So $\operatorname{trdeg}_kE_S = m + 1$, $\operatorname{trdeg}_kE_0 = m$, $t$ is transcendental over $E_0$, and $B \subseteq F$ has the transcendence degree $m + 1$.

(1) If $b \in \hat B$, then $F = B(b) \subseteq \hat B$, and $B$ is a dense subfield of $F$ of transcendence degree $m + 1$. This contradicts Corollary 9.65.7, part 1, which applies since $F$ has the data of T5-R (Theorem 9.71.8, part 4) and (C) fails for $F$ (Theorem 9.71.9, part 4).

(2) By Lemma 3.58.4, part 1, the approximation type of $b$ over $B$ is transcendental. By part 1, $\lambda = \operatorname{dist}(b, B) < \infty$. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$ and $L = B$, gives $\nu(b - a) < \lambda$ for each $a \in B^{ac}$. So $\operatorname{dist}(b, B^{ac}) \le \lambda < \infty$, and $B$ is not closed by Lemma 9.83.1, part 2. The last claim is Lemma 9.83.1, part 3, and Theorem 9.83.19, part 3.

(3) The base $U$ is closed by the second check after Theorem 9.83.5, or by Theorem 9.71.8, part 6. If (H1b) held, then part 1 or part 2 would apply. Part 1 excludes the first alternative, and part 2 shows that the second makes $U$ not closed. $\square$

**Proposition 9.83.22 (H2 on $F_{ex}$).** Let Setting S hold for $F = F_{ex}$, with $g$ separable and with (K), as in Theorem 3.59.14. Put $E'' = E_S(\eta)$.

1. Relative to Corollary 9.65.7: $t$ does not lie in the closure of $E''$. So the alternative of Theorem 3.59.14, part 2, where $t$ is transcendental over $E''$ and lies in its closure, never holds.
2. Relative to Corollary 9.65.7: if $t$ is a limit of a pCs in $E''$ of transcendental type, then $\operatorname{dist}(t, E_S^{ac}) < \infty$, so $E_S$ is a base that is not closed.

So Theorem 3.59.14, part 2, never applies over a closed base $E_S$. Over a base $E_S$ that is not closed, it gives at most M($F'$) with $F' = F(\eta) \subseteq F^h$, and the descent to $F$ is Question 3.59.15, or Theorem 9.79.14 when $E_S = E$ and $F \subseteq E(\eta)$.

Status: a result of this project from the jac research notes, checked by the referee report on them, which found it correct. It is relative to Corollary 9.65.7 (repair R3 of the report).

This statement is not in Lean.

*Proof.* The element $\eta$ is a root of $g \in E_S[X]$, so $E''^{ac} = E_S^{ac}$, and $\eta \in F^h$ by Theorem 3.59.14, part 1. The field $E_S$ is a function field over $k$ (Definition 3.59.1, item 1), so $E''$ is finitely generated over $k$, of transcendence degree $m + 1$. Also $E'' \subseteq F^h \subseteq \hat F$ (Theorem 4.2.11, part 3). So $E_S$ is a base.

(1) If $t$ lies in the closure of $E''$, then so does $F = E_S(t)$. This contradicts Corollary 9.65.7, part 2, which applies as in the proof of Proposition 9.83.21.

(2) By Lemma 3.58.4, part 1, the approximation type of $t$ over $E''$ is transcendental. By part 1, $\operatorname{dist}(t, E'') < \infty$. Lemma 9.6.1, part 1, gives $\operatorname{dist}(t, E''^{ac}) < \infty$, and $E''^{ac} = E_S^{ac}$. So $E_S$ is not closed (Lemma 9.83.1, part 2). $\square$

Remark 9.79.25 leaves the splittings with $E_0 \not\supseteq k(x')$ untreated. Propositions 9.83.21 and 9.83.22 treat all splittings and all fields $E_S$ at once, since their proofs do not use the shape of $E_0$. On $F_{ex}$, H1 and H2 need a base that is not closed, so they live on the same bases as the data.

**Remark 9.83.23 (Question 3.45.16 on $F_{ex}$).** Question 3.45.16 needs a dense subfield $E_D \subseteq F$ with M($E_D$) and $F = E_D(z)$, $z^p \in E_D$ and $z \notin E_D$. Relative to Corollary 9.65.7, part 1, a dense subfield of transcendence degree at most $m + 1$ does not exist. So $E_D$ has the transcendence degree $m + 2$. It is not a base, and the Jacobian criterion says nothing about it. The instance in Remark 9.71.17, item 3, is $(P^{(1)}, t_1)$. It needs M($P^{(1)}$), and $P^{(1)}$ lies in cell 4 with the data of T5-R (Proposition 9.79.11). So this route is as hard as M($F_{ex}$) for another field of the same kind. It stays open.

Status: a remark of this project from the jac research notes, checked by the referee report on them. It is relative to Corollary 9.65.7.

This statement is not in Lean.

**Remark 9.83.24 (what closing bases gives).** The chain that would refute a target is this. If M($F_{ex}$) fails, then $F_{ex}$ lies in (O1-K) (Corollary 9.71.11, part 3). Then T5-R fails, since T5-R at $F_{ex}$ is M($F_{ex}$) (Definition 9.1.4 and Corollary 9.71.11, part 4). Also (N1), (EX-O) and the statement that the data of each field of (O1-K) are bi-closed fail (Corollary 9.71.11, part 4, and Section 9.69). This section does not reach the premise of the chain, and closing bases cannot reach it (Proposition 9.83.2). Even if every transverse base were closed, we would get only the form "M($F_{ex}$) holds if and only if some $(E, \eta)$ is a datum", which is Theorem 9.79.14 and Remark 9.79.28. By Theorem 9.83.19, part 5, not every transverse base is closed when $m \ge 3$. So this section does not show that $F_{ex}$ lies in (O1-K), and it refutes no target. Nothing is refuted. What the section does is this. It closes every route to M($F_{ex}$) through a closed base, and it shows which bases are closed: all bases with $d_{\tilde B} \ne 0$, all bases of the ladder fields with $F/B$ separable, all monomial oblique bases outside the degenerate monomial locus, and the degenerate monomial bases of sub-case (a). Two results on main point the same way. Proposition 9.84.9 shows that the conclusions of Theorem 9.77.2 hold at $F_{ex}$ for the value basis $x$ without M, so they give no obstruction there. Remark 9.84.11 lists what a proof that M($F_{ex}$) fails must survive. Theorem 9.81.13 shows that $F_{ex}$ has no first coordinate with condition (i), and this adds no implication for M($F_{ex}$).

Status: a remark of this project from the jac research notes, checked by the referee report on them, which found the scope correct.

This statement is not in Lean.

**Remark 9.83.25 (routes that do not work).** Each item names the step that fails.

- D1. "Every transverse base is closed, so M($F_{ex}$) fails." The base $E$ is never closed, and $(E, t_2)$ is a datum exactly when M($F$) holds (Proposition 9.83.2). Also the premise is false for some choices with $m \ge 3$ (Proposition 9.83.15).
- D2. The witness exponents of Proposition 9.79.21. The witnesses $\varepsilon_0$ and $\zeta + \sigma_1$ can both fail, but $\varpi$ always works (Theorem 9.83.10). No higher Hasse derivatives are needed. This route is superseded, not dead.
- D3. Sub-case (b). (i) Pass to $\eta = y_i^{p^{h_0}}$, where $p^{h_0}$ is the largest power of $p$ that divides all $\lambda(\theta_n)$. Since (Θ$_h$) fails, $h_0 < h$. The coefficients become Laurent monomials in $(y_j\ (j \ne i), \eta)$, but $\lambda/p^{h_0}$ is still $0$ modulo $p$ on $\zeta$ and on each $\varepsilon_{j-1}/Q_{j-1}$, so the new series is $0$ again (Corollary 9.83.11 for $\lambda/p^{h_0}$). (ii) Pass to $\eta = y_i^{p^h}$. The new series is not $0$, but the coefficients $m_n$ contain powers $y_i^{\lambda(\theta)}$ with $p^h \nmid \lambda(\theta)$, so the map $\varphi_n$ is not a polynomial in the new variable, and Lemma 9.83.4 needs polynomials. A scheme that writes $y_i = \eta^{1/p^h}(1 + V)$ and corrects $\eta$ and $V$ in turn seems to fail: a change $\delta$ in $\eta$ needs a change of order $\delta^{1/p^h}$ in $y_i$, so each round improves the value of the residual only by a factor $1/p^h$. This last point is a heuristic estimate.
- D4. Lemma 9.83.4 applied directly to $B_2$, or to any base of class (α), in the coordinates of Theorem 9.83.5. The Jacobian determinant is $\pm e_n(d_f + \mathcal E_n)$ with $d_f = 0$, so its value is about $n\zeta$, while the value at $0$ is $\beta_n = n\zeta + O(1)$. So $\beta > 2\delta$ fails. The same happens inside $E^{[1]}$ with the map $(x(1 + Y), S_{n,0}(r_n + X), R_n(r_n + X)^p)$: the surviving minor is $(-z)^n$, of value $n\zeta$. A second-order argument is needed (Remark 9.83.18).
- D5. Theorem 9.83.5 over $F(x_1^{1/p})$ with the coordinate $x_1^{1/p}$. The new exponent map is $p\operatorname{pr}_1$, so every coefficient of the new series is divisible by $p$, and the series is $0$.
- D6. The ladder as a source of closed bases. Its criterion needs $w^{(j)}_\tau \ne 0$, which is equivalent to $F/B$ separable, and then $d_B = 1$ already (Proposition 9.83.20). Bases of $P^{(j)}$ with $F/B$ inseparable, for example bases that contain $\tau$, are blind for both criteria.
- D7. The closure alternatives of H1 and H2 on $F_{ex}$. They never hold (Propositions 9.83.21 and 9.83.22, relative to Corollary 9.65.7). The alternatives of transcendental type fail over every closed base.
- D8. Question 3.45.16 with a dense subfield of transcendence degree at most $m + 1$. None exists (Corollary 9.65.7, part 1). This is relative to Corollary 9.65.7.
- D9. The kernel base $E'_i$ as a datum with $\eta = y_i$. This is circular, since $F = E'_i(y_i)$ (Proposition 9.83.15, part 4). This route is now superseded by Corollary 9.84.7, part 4, which gives M($F$) from M($E'_i$) for the choices of Proposition 9.83.15, part 2.

Status: a remark of this project from the jac research notes, checked by the referee report on them. Items D1, D2, D4, D5, D6 and D9 are proved. Item D3, part (ii), is a heuristic. Items D7 and D8 are relative to Corollary 9.65.7.

This statement is not in Lean.

### What stays open

1. Sub-case (b) of Part E: the degenerate monomial bases where (Θ$_h$) fails and the kernel case does not hold. Route D3 of Remark 9.83.25 does not work there.
2. Class (α): is every transverse base $B$ with $\tilde BF^p = EF^p$ closed? The first test case is $B_2 = k(x_1 + t_2^p, x_2, \dots, x_m, t_1)$ (Remark 9.83.18).
3. Class (β) beyond the monomial bases. In particular: does (G2) of Corollary 9.79.24 make $1, \mathfrak d^{(1)}, \dots, \mathfrak d^{(m)}$ linearly independent over $F$? If so, class (β) is empty under (G2) (Proposition 9.83.8, part 2).
4. The inseparable class: the transverse bases $B$ with $F/\tilde B$ inseparable, where Theorem 9.83.5 says nothing.
5. The kernel case. Kernel choices exist only for $m \ge 3$ (Proposition 9.83.15, part 1). For $\theta_n \in H_\lambda$ and $t_2 \in \mathbb{M}_\lambda$, Corollary 9.84.7 reduces M($F$) to M($E'_i$) in dimension $m - 1$. For the other kernel choices it is open whether $E'_i$ is closed.
6. Bases of the fields $F(r_n)$ and of $F^h$. The criterion is stated for bases of $F$ only.
7. M($F_{ex}$) itself, Question 3.59.15 over a base $E_S$ that is not closed, and M($P^{(1)}$) for the instance of Question 3.45.16 (Remark 9.83.23).

The splittings of Remark 9.79.25 with $E_0 \not\supseteq k(x')$ and item 3 of Remark 9.79.28 are not new open items. They now reduce to bases that are not closed (Propositions 9.83.21 and 9.83.22).

### Exercises

1. Let $M$ be an $(m + 2) \times (m + 1)$ matrix of rank $m + 1$, and let $N_l = (-1)^l\det(M \text{ without the row } l)$. Show that $N$ is not zero and that $NM = 0$. *Hint:* expand the determinant of $M$ with one column repeated, along that column.
2. In the example after Theorem 9.83.10, with $p = 2$, compute $\varpi = \zeta + \varepsilon_2/Q_1$ for one choice of $\varepsilon_2$ with $\varepsilon_2 \in Q_2\Gamma$ and $\varepsilon_1 < \varepsilon_2 < \zeta$, and check that $\varpi$ lies in $(1.03125, 1.0625)$. *Hint:* $Q_1 = 16$ and $\varepsilon_1 \approx 0.3648$.
3. Show that $d_U = \pm 1$ and $d_E = 0$ directly from the definition of $d_B$, without Theorem 9.83.5. *Hint:* $\operatorname{Der}_U(F) = F\partial_{t_1}$ and $\operatorname{Der}_E(F) = F\partial_{t_2}$.
4. Let $F_1 = F(x_1^{1/p})$ with the value basis $(x_1^{1/p}, x_2, \dots, x_m)$. Show that every coefficient of the series $\mathfrak d$ for $F_1$ in this basis is divisible by $p$, so that this series is $0$ (route D5). *Hint:* the new coordinate map is $p\operatorname{pr}_1$.

### What this section does not prove

1. It does not decide M($F_{ex}$). So it does not decide whether $F_{ex}$ lies in (O1-K), and it does not refute T5-R, (N1), (EX-O) or (N1-K). Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5).
2. It does not treat the inseparable class of transverse bases.
3. It does not prove that $B_2$ is closed. Remark 9.83.18 is a heuristic.
4. It does not treat sub-case (b) of Part E, or the kernel choices outside Corollary 9.84.7.
5. It does not formalize any of its statements in Lean.

### The next step

The first task is class (α), and its first case is $B_2$. Theorem 9.83.5 fails there, since the Jacobian determinant has the value $n\zeta + O(1)$, about the same as the value at $0$ (route D4). A second-order criterion is needed. It must use the term $S^{(1)}_ne_n^pX^p$ of Remark 9.83.18 and control the $Y$-dependence of the coefficients. For a base $B$ with $F/B$ separable, $\operatorname{Der}_B(F)$ is a line, and the derivation in the direction of $y$ with $B$ fixed spans it. The series that must be nonzero is $\omega(\partial_B) = \partial_B(t_1) - \sum_i\mathfrak d^{(i)}\partial_B(x_i)$. It uses $\partial_B(t_1)$ and all the $\mathfrak d^{(i)}$, and no boundedness condition is needed. The second task is the kernel choices outside Corollary 9.84.7, where some $\theta_n$ is not in $H_\lambda$ or $t_2$ is not in $\mathbb{M}_\lambda$.

### Status

- Lemmas 9.83.1, 9.83.3, 9.83.4, 9.83.9 and 9.83.13, Theorems 9.83.5, 9.83.10 and 9.83.19, Propositions 9.83.2, 9.83.6, 9.83.8, 9.83.12, 9.83.14, 9.83.15, 9.83.17, 9.83.20, 9.83.21 and 9.83.22, and Corollaries 9.83.7, 9.83.11 and 9.83.16 are results of this project from the jac research notes, checked by the referee report on them, which found them correct with its repairs.
- Repairs applied: R1 (the coefficients are $\mathbb{Z}$-linear combinations of monomials, in the Setting), R2 (the element $\chi$ with $\nu(\chi) = C_2$ in the proof of Theorem 9.83.5), R3 (the relative labels), R4 (the wording on Section 9.79, in the pointers added to that section), R5 (Lemma 9.83.9 cites Theorem 9.71.8, part 1), R6 (the kernel choices exist, Proposition 9.83.15, part 1), R7 (the letter $H_\lambda$), R8 (Proposition 9.83.17, part 2), R9 (The next step), R10 (the inseparable class, after Proposition 9.83.17 and in Theorem 9.83.19, part 3) and R11 (What stays open). The report uses another number for this section, and we renumber its references.
- Relativity: Theorem 9.83.19, part 1 (the clause on steps), Proposition 9.83.17, part 2, Propositions 9.83.21 and 9.83.22, Remark 9.83.23 and the routes D7 and D8 of Remark 9.83.25 are relative to Corollary 9.65.7, which rests on Theorem 4.1.2, part 1 ([Kuh10]), and on Section 9.10. The other statements are not relative to it.
- Part 1 of Proposition 9.83.15 is Corollary 9.84.7, parts 1 and 5. Route D9 is superseded by Corollary 9.84.7, part 4.
- Remark 9.83.18 and route D3, part (ii), are heuristics. They are not proved.
- Left out: a computer script of the research notes that checks the support of a series. No proof rests on it. The example after Theorem 9.83.10 is checked by hand.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. The proof of Theorem 9.79.20 is the inverse function theorem in $\mathbb{M}$, applied to a map that moves the coordinates $x$ and $r_n$. The only input from $F_{ex}$ is the expansion of $t_1$ and $t_2$ in the approximations $r_n$, and the Jacobian of this map tends to the form $\omega$. So a base is closed as soon as $\omega$ does not vanish on its derivation.

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: the completion of an algebraically closed valued field is algebraically closed (Proposition 3.4.1/3), in Lemma 9.83.1.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: a Hahn field with a divisible value group and an algebraically closed residue field is algebraically closed, in Proposition 9.83.15.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986, Section 26. Used: differentials and separability, separating transcendence bases and the criterion of MacLane, in Part C and Proposition 9.83.20.
- Newton's method in several variables over a complete valued field (Lemma 9.83.4) is standard. Its proof is the proof of Lemma 9.79.19. For the kernel of a derivation of a step of degree $p$ we use Lemma 6.7.1 in place of an outside reference.
