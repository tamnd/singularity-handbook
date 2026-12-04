---
title: A new surface for inseparable subfields
nodes: []
sources: [Mat, Abh56, Kuh-book, CP08, CP09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A new surface for inseparable subfields

Section 11.20 proves the conclusion of $\mathrm{MJ}$ for the field $M = F$ for each pair $(F, \nu)$ of Proposition 11.19.11 (Theorem 11.20.6), and for the Frobenius images $k(x^q, y^q, z^{qq'})$ (Corollary 11.20.8). Problem 11.20.11, part 1, asks for all the fields $M$ with $F^q \subseteq M \subseteq F$, and it names the first test case, the field $M_1 = k(x^p, y^p, z)$. Proposition 11.20.9 shows that the proof of Theorem 11.20.6 fails for $M_1$ with the surface field $K^p$: over $K^p$ the transversal parameter $z$ has a bounded contact. This section proves the statement of Definition 11.6.1 for $M_1$ for each odd $p$, and for $p = 2$ when $y^N\psi \in k[[y^2]]$ (Corollary 11.21.11). More generally it proves the statement for the fields $M = k(x^{q_1}, y^{q_2}, z)$ when $q_1$ is odd and $\gcd(N, q_2) = 1$ (Theorem 11.21.9), and for their Frobenius images (Corollary 11.21.10).

The idea is to change the surface. The obstruction of Proposition 11.20.9 lives in the surface field $K^p$. But $M_1$ has other surface fields. Choose integers $a, b$ with $aN + bq_2 = 1$, and put $s = z^aY^b$ with $Y = y^{q_2}$. In the completion $\hat K$ we get $s = y\psi^a$. This is a uniformizer of $k[[y]]$, so each series in $y$ is a series in $s$. In particular the second generator $\zeta = Y^Nz^{-q_2} = \psi^{-q_2}$ is a series in $s$, and it can be approximated by polynomials in $s$ as well as we like. So $\zeta$ is a transversal parameter that can be refined, as $z$ in Lemma 11.20.3. The surface field is $L = k(x^{q_1}, s)$. Its valuation is not the valuation of Section 11.18, but it is a perturbation of it. We build elements $\sigma_j, \tau_j$ of $L$ and compute their values and the quadratic sequence of $L$ by explicit formulas (Lemma 11.21.4, Proposition 11.21.5). The Frobenius map controls the perturbation, because $A^{q_1} - 1 = (A - 1)^{q_1}$. Then a bound of the kind of Lemma 11.20.5 holds, with a constant $C_{q_1}$ in place of $9$ (Lemma 11.21.6), and the proof of Theorem 11.20.6 goes through.

Three approaches to Problem 11.20.11, part 1, suggest themselves: a new surface field with a transversal parameter that can be refined, a direct computation with the derivations $\partial_x$ and $\partial_y$, and a reduction to finitely many types of fields. The first approach works for the fields above, and this section carries it out. The second approach is not needed, and Proposition 11.23.10 shows that the derivations of $F$ alone miss elements of $M \setminus M^p$. The third approach fails in its simplest form: there are infinitely many fields $M$ with $F^p \subseteq M \subseteq F$ and $[F : M] = p^2$, for example the fields $F^p(z + cx)$ with $c \in k$ (Exercise 5), and most of them are not of the form above.

We are honest about the value of the result. The section does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$: the fields between $F^q$ and $F$ that are not of the form above stay open (Problem 11.21.13). Local uniformization for the pairs of Proposition 11.19.11 is already known: it follows at once from Lemma 11.20.3 (Corollary 11.20.7, part 1), and for $n = 3$ it is known in general [CP08], [CP09]. So the section gives no new case of local uniformization or of Target T7. Its value is the method: a surface field that is not contained in $K^p$ and that removes the obstruction of Proposition 11.20.9.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the statement of Definition 11.6.1, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2 with Lemmas 11.4.1 and 11.4.3, the quadratic sequence of Lemma 11.11.1, the sequence with divisors of Definition 11.11.2, and the surface charts, adapted elements and good stages of Section 11.19 with its chain rule. We use the elements $u_j$ of Section 11.18 in the field $K = k(x, y)$, with $u_0 = y$, $u_1 = x/y^2$, $u_j = u_{j+1}^2(1 + u_{j+2})$ and $\nu(u_j) = 2^{1-j}$ (Lemma 11.18.5, Proposition 11.18.6). We use the pairs of Proposition 11.19.11 and the notation of Definition 11.20.1, part 1. As in Section 11.20, the rings of the sequence of Definition 11.11.2 for a surface chart are called $Q_m$. The letters $q, q_1, q_2, q', q''$ always denote powers of $p$, and $q = 1$ is allowed.

**Definition 11.21.1 (the fields and the surface field).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$. Let $q_1$ and $q_2$ be powers of $p$ with $q_1$ odd and $\gcd(N, q_2) = 1$. So $q_1 = 1$ or $p$ is odd, and $q_2 = 1$ or $p \nmid N$. Put
$$X = x^{q_1}, \qquad Y = y^{q_2}, \qquad M = k(X, Y, z).$$
Fix integers $a, b$ with $aN + bq_2 = 1$, and put
$$s = z^aY^b, \qquad \zeta = Y^Nz^{-q_2}, \qquad L = k(X, s), \qquad e_1 = (q_1 - 1)/2.$$
Define elements of $L$ by
$$\sigma_0 = s, \qquad \tau_0 = \frac{X}{s^{2q_1}}, \qquad \sigma_{j+1} = \tau_j\sigma_j^{-e_1}, \qquad \tau_{j+1} = \frac{\sigma_j}{\sigma_{j+1}^2} - 1 \quad (j \ge 0).$$
Lemma 11.21.4 shows that they are well defined and nonzero. Define the local rings
$$R_{(i)} = k[s, X/s^i]_{(s, X/s^i)} \quad (0 \le i \le 2q_1), \qquad P_{j,i} = k[\sigma_j, \tau_j/\sigma_j^i]_{(\sigma_j, \tau_j/\sigma_j^i)} \quad (j \ge 0,\ 0 \le i \le e_1),$$
$$P'_j = k[\sigma_{j+1}, \sigma_j/\sigma_{j+1}]_{(\sigma_{j+1}, \sigma_j/\sigma_{j+1})} \quad (j \ge 0).$$

This statement is not in Lean.

For $q_1 = q_2 = 1$ the field is $M = F$. For $q_1 = q_2 = p$ it is the field $M_1$ of Proposition 11.20.9. For $q_2 = 1$ one may take $a = 0$ and $b = 1$, so $s = y$. The rings $P_{j,i}$ with $i < e_1$ occur only for $q_1 \ge 3$. Since $\tau_j/\sigma_j^{e_1} = \sigma_{j+1}$, we have $P_{j,e_1} = k[\sigma_j, \sigma_{j+1}]_{(\sigma_j, \sigma_{j+1})}$, and $R_{(2q_1)} = k[\sigma_0, \tau_0]_{(\sigma_0, \tau_0)} = P_{0,0}$.

**Lemma 11.21.2 (a second set of generators).** In the setting of Definition 11.21.1:

1. $z = s^N\zeta^{-b}$ and $Y = s^{q_2}\zeta^a$. So $M = k(X, s, \zeta)$, the elements $X, s, \zeta$ are algebraically independent over $k$, and $\zeta$ is transcendental over $L$.
2. Let $q = \max(q_1, q_2)$. Then $F^q \subseteq M \subseteq F$ and $[F : M] = q_1q_2$. The pair $(M, \nu|_M)$ lies in $\mathcal{C}(3, k)$, and $\Gamma_M \subseteq \mathbb{Z}[1/2]$ has the rational rank one.
3. Under the embedding of $F$ into $\hat K$ we have $s = y\theta$ with $\theta = \psi^a \in k[[y]]$ and $\theta(0) = 1$, and $\zeta = \psi^{-q_2}$. So $\nu(s) = 2$, $\nu(X) = 5q_1$, $\nu(\zeta) = 0$ and $\nu(\theta - 1) \ge 2$.
4. There is a series $\phi = \sum_i\phi_iS^i \in k[[S]]$ with $\phi_0 = 1$ and $\zeta = \phi(s)$ in $\hat K$. For $d \ge 0$ put $\phi_{\le d} = \sum_{i \le d}\phi_iS^i$ and $\zeta_d = \zeta - \phi_{\le d}(s) \in M$. Then $\nu(\zeta_d) \ge 2(d + 1)$, and for $d' \ge d$ we have $\zeta_d - \zeta_{d'} = s^{d+1}h(s)$ with $h \in k[S]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary.

*Proof.* Part 1. We have $s^N\zeta^{-b} = z^{aN}Y^{bN}Y^{-bN}z^{bq_2} = z^{aN + bq_2} = z$ and $s^{q_2}\zeta^a = z^{aq_2}Y^{bq_2}Y^{aN}z^{-aq_2} = Y^{aN + bq_2} = Y$. So $k(z, Y) = k(s, \zeta)$, and $M = k(X, s, \zeta)$. The elements $X, Y, z$ are algebraically independent, because $x, y, z$ are, so $M$ has the transcendence degree 3. So $X, s, \zeta$ are algebraically independent, $L$ has the transcendence degree 2, and $\zeta$ is transcendental over $L$.

Part 2. We have $x^q = X^{q/q_1}$, $y^q = Y^{q/q_2}$ and $z^q \in M$, so $F^q = k(x^q, y^q, z^q) \subseteq M$. For a field $E$ and a variable $t$, the extension $E(t)/E(t^{q'})$ has the degree $q'$, because $t$ is a root of $T^{q'} - t^{q'}$, and this polynomial is irreducible over $E(t^{q'})$ by the lemma of Gauss: it is of degree 1 in the variable $t^{q'}$. Apply this to $k(y, z)(x)/k(y, z)(X)$ and to $k(X, z)(y)/k(X, z)(Y)$. So $[F : M] = [F : k(X, y, z)] \cdot [k(X, y, z) : M] = q_1q_2$. The field $M$ has the transcendence degree 3. The value group $\Gamma_M$ is a nonzero subgroup of $\Gamma_F = \mathbb{Z}[1/2]$, so $\nu|_M$ has rank one and $\operatorname{rr}\Gamma_M = 1$. The residue field lies between $k$ and $F\nu = k$. So $(M, \nu|_M) \in \mathcal{C}(3, k)$.

Part 3. In $\hat K$ we have $z = y^N\psi$ and $Y = y^{q_2}$. So $s = y^{aN + bq_2}\psi^a = y\psi^a$ and $\zeta = y^{Nq_2}y^{-Nq_2}\psi^{-q_2} = \psi^{-q_2}$. The series $\psi$ is a unit of $k[[y]]$ with $\psi(0) = 1$, so $\theta = \psi^a$ lies in $1 + yk[[y]]$ also for $a < 0$. By Proposition 11.19.11, part 1, $\nu = 2\operatorname{ord}_y$ on $k((y))$. This gives $\nu(s) = 2$, $\nu(\zeta) = 0$ and $\nu(\theta - 1) \ge 2$. Finally $\nu(X) = q_1\nu(x) = 5q_1$.

Part 4. The series $\rho(T) = T\theta(T) \in k[[T]]$ has no constant term and the linear coefficient $1$. So it has an inverse $\rho^{-1} \in Sk[[S]]$ for the composition of series. The element $s$ has $\operatorname{ord}_ys = 1$, so $g \mapsto g(s)$ is a homomorphism $k[[S]] \to k[[y]]$, and $\rho^{-1}(s) = \rho^{-1}(\rho(y)) = y$. Put $\phi = (\psi \circ \rho^{-1})^{-q_2}$. Then $\phi(s) = \psi(y)^{-q_2} = \zeta$ and $\phi_0 = \psi(0)^{-q_2} = 1$. Now $\zeta_d = \sum_{i > d}\phi_is^i = s^{d+1}g(s)$ with $g \in k[[S]]$, so $\operatorname{ord}_y\zeta_d \ge d + 1$ and $\nu(\zeta_d) \ge 2(d + 1)$. Finally $\zeta_d - \zeta_{d'} = \sum_{d < i \le d'}\phi_is^i$. $\square$

The series $\phi$ is a $q_2$-th power in $k[[S]]$, so it is a series in $S^{q_2}$. We use this only in Example 11.21.12. Compare part 3 with Proposition 11.20.9, part 3. There, for $p$ odd and $p \nmid N$, the element $z$ has a bounded distance to $K^p$: $\nu(z - c) \le 2N$ for each $c \in K^p$. The closure of $k(s)$ in $\hat K$ is all of $k((y))$, because $s$ is a uniformizer of $k[[y]]$. For $p$ odd the element $s$ does not lie in $K^p$, because $\nu(s) = 2 \notin p\mathbb{Z}[1/2]$. So $L \not\subseteq K^p$, and part 5 of Proposition 11.20.9 does not apply to $L$.

### The surface field

**Lemma 11.21.3 (one quadratic transform).** Let $(M_0, \nu_0) \in \mathcal{C}(2, k)$, and let $a, b \in M_0$ be algebraically independent over $k$ with $0 < \nu_0(a) \le \nu_0(b)$. Let $c \in k$ be the residue of $b/a$, and put $z = b/a - c$. Then $a, z$ are algebraically independent, $\nu_0(z) > 0$, and the quadratic transform of $T = k[a, b]_{(a, b)}$ along $\nu_0$ (Volume 5, Definition 1.1.2, with the parameters $a, b$) is $T_1 = k[a, z]_{(a, z)}$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* The residue field of $\nu_0$ is $k$, and $\nu_0(b/a) \ge 0$, so the residue $c$ exists, and $\nu_0(z) > 0$. We have $k(a, z) = k(a, b)$, which has the transcendence degree 2, so $a, z$ are algebraically independent. Since $b = a(z + c)$, we have $k[a, b] \subseteq k[a, z]$, and the ideal $(a, z) \cap k[a, b]$ is proper and contains $a$ and $b$, so it is $(a, b)$. So $T \subseteq T_1$. Let $B = T[b/a]$, with the center $\mathfrak{n} = \mathfrak{m}_{\nu_0} \cap B$. Then $k[a, z] \subseteq B \subseteq T_1$, because $b/a = z + c$. The ideal $\mathfrak{n} \cap k[a, z]$ is proper and contains $a$ and $z$, because both have a positive value. So it is $(a, z)$, and each element of $k[a, z] \setminus (a, z)$ is a unit of $B_\mathfrak{n}$. So $T_1 \subseteq B_\mathfrak{n}$. Conversely, an element of $B \setminus \mathfrak{n}$ is an element of $T_1$ with the value $0$. The valuation $\nu_0$ dominates $T_1$, because $a$ and $z$ have positive values, so this element is a unit of $T_1$. So $B_\mathfrak{n} \subseteq T_1$. $\square$

This is the argument of the proof of Proposition 11.18.6, part 4, with a residue $c$ that need not be $0$.

**Lemma 11.21.4 (the values on the surface field).** In the setting of Definition 11.21.1:

1. For each $j \ge 0$ the elements $\sigma_j$ and $\tau_j$ are defined and nonzero, $k(\sigma_j, \tau_j) = L$, and
$$\sigma_j = \sigma_{j+1}^2(1 + \tau_{j+1}), \qquad \tau_j = \sigma_{j+1}\sigma_j^{e_1}.$$
2. In $\hat K$ write $\sigma_j = u_jA_j$ and $\tau_j = u_{j+1}^{q_1}B_j$. Then $\nu(A_j - 1) \ge 2^{-j}$ and $\nu(B_j - 1) \ge q_12^{-j}$. In particular
$$\nu(\sigma_j) = 2^{1-j}, \qquad \nu(\tau_j) = q_12^{-j}.$$
3. $\Gamma_L = \mathbb{Z}[1/2]$, and $(L, \nu|_L) \in \mathcal{C}(2, k)$ with the rational rank one.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. We use induction on $j$, as in the proof of Lemma 11.18.5, part 1. For $j = 0$, $k(s, X/s^{2q_1}) = k(X, s) = L$. Assume that $k(\sigma_j, \tau_j) = L$. Then $\sigma_j, \tau_j$ are algebraically independent, because $L$ has the transcendence degree 2 (Lemma 11.21.2, part 1). So both are nonzero, $\sigma_{j+1}$ is defined and nonzero, and $\tau_{j+1}$ is defined. The two formulas are the definitions of $\sigma_{j+1}$ and $\tau_{j+1}$, read backwards. They show that $k(\sigma_{j+1}, \tau_{j+1})$ contains $\sigma_j$ and then $\tau_j$, so it contains $L$, and it lies in $L$. So $k(\sigma_{j+1}, \tau_{j+1}) = L$, and $\tau_{j+1} \ne 0$.

Part 2. *The recursion.* By Lemma 11.21.2, part 3, $\sigma_0 = y\theta = u_0A_0$ with $A_0 = \theta$, and
$$\tau_0 = \frac{x^{q_1}}{y^{2q_1}\theta^{2q_1}} = u_1^{q_1}B_0, \qquad B_0 = \theta^{-2q_1}.$$
Now let $j \ge 0$. Since $u_j = u_{j+1}^2(1 + u_{j+2})$ and $2e_1 = q_1 - 1$,
$$\sigma_{j+1} = \frac{u_{j+1}^{q_1}B_j}{u_j^{e_1}A_j^{e_1}} = u_{j+1}A_{j+1}, \qquad A_{j+1} = (1 + u_{j+2})^{-e_1}B_jA_j^{-e_1}.$$
Next $\sigma_j/\sigma_{j+1}^2 = \sigma_j^{1 + 2e_1}/\tau_j^2 = \sigma_j^{q_1}/\tau_j^2$, and $(1 + u_{j+2})^{q_1} = 1 + u_{j+2}^{q_1}$, because $q_1$ is a power of $p$. So
$$\frac{\sigma_j}{\sigma_{j+1}^2} = \frac{u_j^{q_1}A_j^{q_1}}{u_{j+1}^{2q_1}B_j^2} = (1 + u_{j+2}^{q_1})(1 + \varepsilon_j), \qquad \varepsilon_j = A_j^{q_1}B_j^{-2} - 1,$$
and
$$\tau_{j+1} = u_{j+2}^{q_1} + \varepsilon_j(1 + u_{j+2}^{q_1}) = u_{j+2}^{q_1}B_{j+1}, \qquad B_{j+1} = 1 + \frac{\varepsilon_j(1 + u_{j+2}^{q_1})}{u_{j+2}^{q_1}}.$$
*The bounds.* For $j = 0$: $\nu(A_0 - 1) = \nu(\theta - 1) \ge 2 \ge 1$, and $B_0 - 1 = (\theta^{-2} - 1)^{q_1}$, so $\nu(B_0 - 1) \ge 2q_1 \ge q_1$. Assume the bounds for $j$. Then $A_j$ and $B_j$ are units of the valuation ring of $\hat K$. We have $A_j^{q_1} - 1 = (A_j - 1)^{q_1}$, with a value at least $q_12^{-j}$, and $B_j^{-2} - 1 = -(B_j - 1)(B_j + 1)B_j^{-2}$, with a value at least $q_12^{-j}$. So $\nu(\varepsilon_j) \ge q_12^{-j}$. Since $\nu(u_{j+2}^{q_1}) = q_12^{-j-1}$,
$$\nu(B_{j+1} - 1) \ge q_12^{-j} - q_12^{-j-1} = q_12^{-j-1}.$$
The three factors of $A_{j+1}$ are $1$ plus elements of values at least $\nu(u_{j+2}) = 2^{-j-1}$, $q_12^{-j}$ and $2^{-j}$. So $\nu(A_{j+1} - 1) \ge 2^{-j-1}$. This proves the bounds. They give $\nu(A_j) = \nu(B_j) = 0$, so $\nu(\sigma_j) = \nu(u_j) = 2^{1-j}$ and $\nu(\tau_j) = q_1\nu(u_{j+1}) = q_12^{-j}$.

Part 3. The group $\Gamma_L$ lies in $\Gamma_F = \mathbb{Z}[1/2]$, and by part 2 it contains $2^{1-j}$ for each $j$. So $\Gamma_L = \mathbb{Z}[1/2]$. The field $L$ has the transcendence degree 2, $\nu|_L$ has rank one, and its residue field lies between $k$ and $F\nu = k$. $\square$

The Frobenius map enters in three places: in $B_0 - 1 = (\theta^{-2} - 1)^{q_1}$, in $(1 + u_{j+2})^{q_1} = 1 + u_{j+2}^{q_1}$, which gives the main term $u_{j+2}^{q_1}$ of $\tau_{j+1}$, and in the bound for $\varepsilon_j$. These identities hold for each power $q_1$ of $p$, also for $p = 2$. The hypothesis that $q_1$ is odd is not needed for them. It is needed so that $e_1 = (q_1 - 1)/2$ is an integer, and so that the values in Lemma 11.21.6 are not integer multiples of the least value. The perturbation $A_j - 1$ can have a value as small as $2^{-j}$. Without the identity $A_j^{q_1} - 1 = (A_j - 1)^{q_1}$ we would only get $\nu(\varepsilon_j) \ge 2^{-j}$, and for $q_1 \ge 3$ this is below $\nu(u_{j+2}^{q_1}) = q_12^{-j-1}$. Then $\tau_{j+1}$ would not have the value $q_12^{-j-1}$, and the sequence below would change.

**Proposition 11.21.5 (the quadratic sequence of the surface field).** In the setting of Definition 11.21.1:

1. The rings $R_{(i)}$, $P_{j,i}$ and $P'_j$ are regular local rings of dimension 2 with residue field $k$ and fraction field $L$, and $\nu$ dominates them. Their two generators have the values $(2, 5q_1 - 2i)$, $(2^{1-j}, (q_1 - 2i)2^{-j})$ and $(2^{-j}, 2^{-j})$.
2. The quadratic sequence of $R_{(0)} = k[X, s]_{(X, s)}$ along $\nu$ is
$$R_{(0)}, R_{(1)}, \dots, R_{(2q_1)} = P_{0,0}, P_{0,1}, \dots, P_{0,e_1}, P'_0, P_{1,0}, \dots, P_{1,e_1}, P'_1, P_{2,0}, \dots$$
For each $J \ge 0$, the quadratic sequence of $P_{J,0}$ is the part of this sequence that starts at $P_{J,0}$.
3. The least value on the maximal ideal is $2$ on $R_{(i)}$ for $i < 2q_1$, it is $2^{1-j}$ on $P_{j,i}$ for $i < e_1$, and it is $2^{-j}$ on $P_{j,e_1}$ and on $P'_j$.
4. In the sequence of Definition 11.11.2 for $R_{(0)}$ with $D_0 = \{s\}$, the divisor on $P_{J,0}$ is $\{\sigma_J\}$, for each $J \ge 0$. So for each $0 \ne h \in R_{(0)}$ there is $J_0$ such that for each $J \ge J_0$, $h = \sigma_J^c\varepsilon$ with $c \in \mathbb{N}$ and $\varepsilon \in P_{J,0}^\times$.
5. Let $J \ge 0$. For each $i \le J$ there is $\eta_i \in P_{J,0}^\times$ with $\sigma_i = \sigma_J^{2^{J-i}}\eta_i$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Each pair of generators generates the field $L$: $k(s, X/s^i) = k(X, s)$, $k(\sigma_j, \tau_j/\sigma_j^i) = k(\sigma_j, \tau_j)$, and $k(\sigma_{j+1}, \sigma_j/\sigma_{j+1}) = k(\sigma_j, \sigma_{j+1})$, which contains $\tau_j = \sigma_{j+1}\sigma_j^{e_1}$. So each pair is algebraically independent (Lemma 11.21.4, part 1), and each ring is the localization of a polynomial ring in two variables at the origin. By Lemma 11.21.4, part 2, $\nu(X/s^i) = 5q_1 - 2i \ge q_1$, $\nu(\tau_j/\sigma_j^i) = (q_1 - 2i)2^{-j} \ge (q_1 - 2e_1)2^{-j} = 2^{-j}$ and $\nu(\sigma_j/\sigma_{j+1}) = 2^{1-j} - 2^{-j} = 2^{-j}$. All the generators have positive values, so $\nu$ dominates the rings.

Part 2. We apply Lemma 11.21.3 to $(L, \nu|_L)$, which lies in $\mathcal{C}(2, k)$ by Lemma 11.21.4, part 3. There are four kinds of steps.

- $R_{(i)}$ with $i < 2q_1$: take $a = s$ and $b = X/s^i$. Here $\nu(b) = 5q_1 - 2i \ge q_1 + 2 > 2 = \nu(a)$, so $c = 0$, and the transform is $k[s, X/s^{i+1}]_{\mathrm{loc}} = R_{(i+1)}$.
- $P_{j,i}$ with $i < e_1$: take $a = \sigma_j$ and $b = \tau_j/\sigma_j^i$. Here $\nu(b) = (q_1 - 2i)2^{-j} \ge 3 \cdot 2^{-j} > \nu(a)$, so $c = 0$, and the transform is $P_{j,i+1}$.
- $P_{j,e_1} = k[\sigma_j, \sigma_{j+1}]_{\mathrm{loc}}$: take $a = \sigma_{j+1}$ and $b = \sigma_j$, with $\nu(a) = 2^{-j} < 2^{1-j} = \nu(b)$. So $c = 0$, and the transform is $P'_j$.
- $P'_j$: take $a = \sigma_{j+1}$ and $b = \sigma_j/\sigma_{j+1}$, with equal values. Here $b/a = \sigma_j/\sigma_{j+1}^2 = 1 + \tau_{j+1}$ and $\nu(\tau_{j+1}) > 0$, so $c = 1$ and $z = \tau_{j+1}$. The transform is $k[\sigma_{j+1}, \tau_{j+1}]_{\mathrm{loc}} = P_{j+1,0}$.

The quadratic transform of a ring along $\nu$ does not depend on the choice of the parameters (Lemma 11.11.1). So this is the quadratic sequence, and its part that starts at $P_{J,0}$ is the quadratic sequence of $P_{J,0}$.

Part 3. The least value on the maximal ideal of a regular local ring with two generators of the maximal ideal is the smaller of their two values (proof of Lemma 11.18.3, part 1). Part 1 gives the values: $\min(2, 5q_1 - 2i) = 2$ for $i < 2q_1$, $\min(2^{1-j}, (q_1 - 2i)2^{-j}) = 2^{1-j}$ for $i < e_1$, $\min(2^{1-j}, 2^{-j}) = 2^{-j}$ on $P_{j,e_1}$, and $2^{-j}$ on $P'_j$.

Part 4. We claim that Definition 11.11.2 gives the following parameters $(x, y)$ and divisors $D$.

- On $R_{(i)}$ with $i < 2q_1$: $(s, X/s^i)$ and $D = \{s\}$.
- On $P_{j,i}$ with $i < e_1$: $(\sigma_j, \tau_j/\sigma_j^i)$ and $D = \{\sigma_j\}$.
- On $P_{j,e_1}$: $(\sigma_{j+1}, \sigma_j)$ and $D = \{\sigma_j\}$.
- On $P'_j$: $(\sigma_{j+1}, \sigma_j/\sigma_{j+1})$ and $D = \{\sigma_{j+1}, \sigma_j/\sigma_{j+1}\}$.

In each case the divisor on $P_{J,0}$ is $\{\sigma_J\}$: for $e_1 \ge 1$ this is the second line with $i = 0$, and for $e_1 = 0$ it is the third line, since then $P_{J,0} = P_{J,e_1}$. We check the claim step by step, with the residues $c$ of part 2. On $R_{(0)}$ the divisor $\{s\}$ has the least value $2$, so part 1 of Definition 11.11.2 takes $x_0 = s$. On $R_{(i)}$ and on $P_{j,i}$ with $i < e_1$ we have $c = 0$ and $y \notin D$, so the next divisor is $\{x\}$. The next pair is $(x, z)$ when $\nu(z) \ge \nu(x)$, and $(z, x)$ otherwise. For $R_{(i)}$ with $i + 1 < 2q_1$ we have $\nu(z) = 5q_1 - 2i - 2 \ge q_1 + 2 > 2$. For $i + 1 = 2q_1$ we have $z = \tau_0$ with the value $q_1$: if $q_1 \ge 3$ the pair is $(\sigma_0, \tau_0)$ on $P_{0,0}$, and if $q_1 = 1$ it is $(\tau_0, \sigma_0) = (\sigma_1, \sigma_0)$ on $P_{0,0} = P_{0,e_1}$. For $P_{j,i}$ with $i + 1 < e_1$ we have $\nu(z) \ge 3 \cdot 2^{-j} > 2^{1-j}$. For $i + 1 = e_1$ we have $z = \sigma_{j+1}$ with $\nu(z) = 2^{-j} < 2^{1-j}$, so the pair is $(\sigma_{j+1}, \sigma_j)$, and $D = \{\sigma_j\}$. On $P_{j,e_1}$ we have $c = 0$ and $y = \sigma_j \in D$, so the next divisor is $\{x, z\} = \{\sigma_{j+1}, \sigma_j/\sigma_{j+1}\}$, and $\nu(z) = \nu(x)$ keeps the order. On $P'_j$ we have $c = 1 \ne 0$, so the next divisor is $\{x\} = \{\sigma_{j+1}\}$ with $z = \tau_{j+1}$ of the value $q_12^{-j-1}$. If $q_1 \ge 3$ this is larger than $\nu(\sigma_{j+1}) = 2^{-j}$, and the pair on $P_{j+1,0}$ is $(\sigma_{j+1}, \tau_{j+1})$. If $q_1 = 1$, then $\tau_{j+1} = \sigma_{j+2}$ has a smaller value, and the pair on $P_{j+1,0} = P_{j+1,e_1}$ is $(\sigma_{j+2}, \sigma_{j+1})$. This proves the claim. Now let $0 \ne h \in R_{(0)}$. Lemma 11.11.5 gives $m$ such that $h$ is a unit times a monomial in the divisor on each ring of the sequence after the $m$-th one. Choose $J_0$ such that $P_{J_0,0}$ comes after it.

Part 5. We use descending induction on $i$. For $i = J$ put $\eta_J = 1$. Let $i < J$. By Lemma 11.21.4, part 1, $\sigma_i = \sigma_{i+1}^2(1 + \tau_{i+1})$. The element $\tau_{i+1}$ lies in the maximal ideal of $P_{i+1,0}$, and the inclusions of the quadratic sequence are local, so it lies in the maximal ideal of $P_{J,0}$. So $\eta_i = \eta_{i+1}^2(1 + \tau_{i+1})$ works. $\square$

For $q_1 = 1$ and $\theta = 1$ the elements are $\sigma_j = u_j$ and $\tau_j = u_{j+1}$, and the proposition is Proposition 11.18.6, part 4 (Exercise 2). For $q_1 \ge 3$ the sequence has the new rings $P_{j,i}$ with $0 \le i < e_1$, in which $\sigma_j$ is divided by itself $e_1$ times before the next element $\sigma_{j+1}$ appears.

### A bound on the surface

**Lemma 11.21.6 (a uniform bound on the surface of $L$).** In the setting of Definition 11.21.1 let $J \ge 0$, $u = \sigma_J$, $v = \tau_J$ and $S = P_{J,0}$, with the derivations $\partial_u$ and $\partial_v$ of $S$. Let $f_0 \in S \setminus L^p$, and put
$$\lambda_0 = \min\big(\nu(\partial_uf_0), \nu(\partial_vf_0)\big).$$
Let $D_0$ be a normal crossings divisor of $S$, and let $(Q_i, D_i)$ be the sequence of Definition 11.11.2 with $Q_0 = S$. Let $m \ge 0$ with $D_m \ne \emptyset$ and $J_{D_m}(f_0) = w^\alpha Q_m$, where $w^\alpha$ is a monomial in the elements of $D_m$. Then $\lambda_0 < \infty$ and
$$\nu(w^\alpha) \le \lambda_0 + C_{q_1}, \qquad C_{q_1} = \max(2q_1, q_1 + 4) + 2q_1 + 2.$$

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The proof is the proof of Lemma 11.20.5, with two new estimates. *Finiteness* is as there, by Lemma 11.4.3, part 4.

*The parameters of $Q_m$.* By Proposition 11.21.5, part 2, $Q_m$ is a ring $P_{j,i}$ or $P'_j$ with $j \ge J \ge 0$. We apply Lemma 11.18.3 to $(L, \nu|_L) \in \mathcal{C}(2, k)$ with a regular system $u', v'$ of $Q_m$ in which $u'$ has the least value $a'$ and $\nu(v')$ is not an integer multiple of $a'$. Then part 3 of that lemma gives $b = \nu(v')$, and part 2 gives $\nu(z) \le b$ for each $z \in \mathfrak{m} \setminus \mathfrak{m}^2$. Recall that $q_1$ is odd.

- On $P_{j,i}$ with $i < e_1$ take $u' = \sigma_j$ and $v' = \tau_j/\sigma_j^i$. Then $a' = 2^{1-j}$ and $\nu(v') = \frac{q_1 - 2i}{2}a'$, with $q_1 - 2i$ odd. So $b = (q_1 - 2i)2^{-j} \le q_1$.
- On $P_{j,e_1}$ take $u' = \sigma_{j+1}$ and $v' = \sigma_j - \sigma_{j+1}^2 = \sigma_{j+1}^2\tau_{j+1}$. These generate the maximal ideal. Then $a' = 2^{-j}$ and $\nu(v') = 2^{1-j} + q_12^{-j-1} = \frac{q_1 + 4}{2}a'$. So $b = (q_1 + 4)2^{-j-1} \le (q_1 + 4)/2$.
- On $P'_j$ take $u' = \sigma_{j+1}$ and $v' = \sigma_j/\sigma_{j+1} - \sigma_{j+1} = \sigma_{j+1}\tau_{j+1}$. Then $a' = 2^{-j}$ and $\nu(v') = \frac{q_1 + 2}{2}a'$. So $b = (q_1 + 2)2^{-j-1} \le (q_1 + 2)/2$.

With $\{w_1, w_2\} = \{x_m, y_m\}$ we get $\nu(w_1w_2) \le 2\max(q_1, (q_1 + 4)/2) = \max(2q_1, q_1 + 4)$.

*The determinant.* As in the proof of Lemma 11.20.5, the determinant $\Delta$ of the matrix that writes $du, dv$ in the basis $dw_1, dw_2$ is $\varepsilon x_0x_1 \cdots x_{m-1}$ with a unit $\varepsilon$ of $Q_m$, and $\nu(x_i)$ is the least value on the maximal ideal of $Q_i$. By Proposition 11.21.5, parts 2 and 3, for each $j \ge J$ the rings $P_{j,0}, \dots, P_{j,e_1-1}$ contribute $e_1 \cdot 2^{1-j}$ and the rings $P_{j,e_1}$ and $P'_j$ contribute $2 \cdot 2^{-j}$. So
$$\nu(\Delta) \le \sum_{j \ge J}(2e_1 + 2)2^{-j} = (q_1 + 1)2^{1-J} \le 2q_1 + 2.$$

*The comparison* is word for word as in the proof of Lemma 11.20.5: one of $w_1w_2\Delta\,\partial_uf_0$ and $w_1w_2\Delta\,\partial_vf_0$ lies in $w^\alpha Q_m$ and has the value $\nu(w_1w_2) + \nu(\Delta) + \lambda_0 \le \lambda_0 + C_{q_1}$. $\square$

For $q_1 = 1$ we get $C_1 = 5 + 4 = 9$, the constant of Lemma 11.20.5. For $q_1 = 3$ we get $C_3 = 7 + 8 = 15$, and for $q_1 \ge 5$ we get $C_{q_1} = 4q_1 + 2$. As in Section 11.20, only the fact matters that the bound does not depend on the transversal parameter.

### Charts above each model

**Lemma 11.21.7 (surface charts above each model).** In the setting of Definition 11.21.1 let $G \subseteq \mathcal{O}_\nu \cap M$ be a finite set. There are integers $J \ge 0$, $e \ge 0$ and $d \ge 0$ with the following properties. Put $u = \sigma_J$, $v = \tau_J$, $S = P_{J,0} = k[u, v]_{(u, v)}$, and for $d' \ge d$ put $t_{d'} = \zeta_{d'}/u^e$.

1. $\nu(t_{d'}) \ge 2(d' + 1) - e\nu(u) > 0$ for each $d' \ge d$. So $\nu(t_{d'}) \to \infty$ as $d' \to \infty$.
2. For each $d' \ge d$ the elements $u, v, t_{d'}$ are algebraically independent over $k$, and the ring $T = k[u, v, t_{d'}]_{(u, v, t_{d'})}$ does not depend on $d'$. It is a regular local ring of dimension 3 with residue field $k$, fraction field $M$ and the regular system of parameters $u, v, t_{d'}$, and $\nu$ dominates it.
3. $G \subseteq T$.
4. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ that is generated by $G$, and let $d' \ge d$. There is an affine model $A_1$ of $M/k$ with $A \subseteq A_1 \subseteq T$ whose local ring at the center of $\nu$ is $T$. With $u, v$ and $y_1 = t_{d'}$ it is a surface chart for $(M, \nu|_M)$ in the sense of Definition 11.19.1. Its surface field is $L$, its surface ring is $S$, each element of $T$ is adapted to it, and $\eta = \nu(t_{d'})$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The proof follows the proof of Lemma 11.20.3, with $k[X, s, \zeta]$ in place of $k[x, y, z]$ and Proposition 11.21.5 in place of Lemma 11.18.5. By Lemma 11.21.2, part 1, $M = k(X, s, \zeta)$. Write each $g \in G$ as $g = P_g/Q_g$ with $P_g, Q_g \in k[X, s, \zeta]$ and $Q_g \ne 0$. Then $\nu(P_g) \ge \nu(Q_g)$. Choose $d$ with $2(d + 1) > \nu(Q_g)$ for each $g \in G$.

*The constant terms.* Since $\zeta = \zeta_d + \phi_{\le d}(s)$, we have $k[X, s, \zeta] = k[X, s, \zeta_d]$. Write $P_g = P_{g,0} + \zeta_dP'_g$ and $Q_g = Q_{g,0} + \zeta_dQ'_g$ with $P_{g,0}, Q_{g,0} \in k[X, s]$ and $P'_g, Q'_g \in k[X, s, \zeta_d]$. The elements $X, s, \zeta_d$ have nonnegative values, so $\nu(Q_g - Q_{g,0}) \ge \nu(\zeta_d) \ge 2(d + 1) > \nu(Q_g)$ by Lemma 11.21.2, part 4. Hence $\nu(Q_{g,0}) = \nu(Q_g)$ and $Q_{g,0} \ne 0$. In the same way $P_{g,0} = 0$ or $\nu(P_{g,0}) \ge \nu(Q_g)$.

*Monomials on the surface.* The nonzero elements $P_{g,0}$ and $Q_{g,0}$ lie in $k[X, s] \subseteq R_{(0)}$. Proposition 11.21.5, part 4, gives one $J$ for all of them, with $Q_{g,0} = u^{a_g}\varepsilon_g$ and $P_{g,0} = u^{b_g}\varepsilon'_g$ (or $P_{g,0} = 0$), where $\varepsilon_g, \varepsilon'_g \in S^\times$ and $a_g, b_g \in \mathbb{N}$. Comparing values, $a_g\nu(u) = \nu(Q_g)$ and $b_g\nu(u) \ge \nu(Q_g)$, so $b_g \ge a_g$. Let $e = \max_ga_g$. Then $e\nu(u) = \max_g\nu(Q_g) < 2(d + 1)$.

Part 1. For $d' \ge d$, $\nu(t_{d'}) = \nu(\zeta_{d'}) - e\nu(u) \ge 2(d' + 1) - e\nu(u) \ge 2(d + 1) - e\nu(u) > 0$.

Part 2. By Lemma 11.21.4, part 1, $k(u, v) = L$. The element $t_{d'}$ is transcendental over $L$, because $\zeta$ is (Lemma 11.21.2, part 1) and $\zeta = u^et_{d'} + \phi_{\le d'}(s)$ with $u^e, s \in L$. So $u, v, t_{d'}$ are algebraically independent, $k(u, v, t_{d'}) = L(\zeta) = M$, and $T$ is the localization of a polynomial ring in three variables at the origin. It is regular of dimension 3 with residue field $k$, and $\nu$ dominates it by part 1. Now let $d' \ge d$. By Lemma 11.21.2, part 4,
$$t_d - t_{d'} = \frac{s^{d+1}h(s)}{u^e}, \qquad h \in k[S].$$
By Proposition 11.21.5, part 5, $s = \sigma_0 = u^{2^J}\eta_0$ with $\eta_0 \in S^\times$, so $t_d - t_{d'} = u^{2^J(d+1) - e}\eta_0^{d+1}h(s)$. Here $2^J\nu(u) = \nu(s) = 2$, so the exponent is $(2(d + 1) - e\nu(u))/\nu(u) > 0$, and $h(s) \in S$. So $t_d - t_{d'} \in uS \subseteq \mathfrak{m}_S$. Hence $S[t_d] = S[t_{d'}]$, the ideals $(\mathfrak{m}_S, t_d)$ and $(\mathfrak{m}_S, t_{d'})$ of this ring are equal, and $T$ does not depend on $d'$.

Part 3. Put $t = t_d$, so $\zeta_d = u^et$. The elements $X$ and $s$ lie in $R_{(0)} \subseteq S$, because the inclusions of the quadratic sequence are local. So $P'_g, Q'_g \in S[t]$, and
$$g = \frac{u^{b_g}\varepsilon'_g + u^etP'_g}{u^{a_g}\varepsilon_g + u^etQ'_g} = \frac{u^{b_g - a_g}\varepsilon'_g + u^{e - a_g}tP'_g}{\varepsilon_g + u^{e - a_g}tQ'_g},$$
with $\varepsilon'_g = 0$ if $P_{g,0} = 0$. The denominator lies in $\varepsilon_g + tS[t]$, so it is a unit of $T$, and $g \in T$.

Part 4. This is word for word the proof of Lemma 11.20.3, part 4, with $M$ in place of $F$ and $L$ in place of $K$. $\square$

**Lemma 11.21.8 (the derivations on a chart).** In Lemma 11.21.7, part 4, let $\partial_u$, $\partial_v$ and $\partial_t$ be the derivations of $T$ for the regular system of parameters $u, v, t = t_{d'}$, extended to $M$. Let $D_u$, $D_v$ and $D_\zeta$ be the derivations of $M = k(u, v, \zeta)$ dual to the basis $du, dv, d\zeta$ of $\Omega_{M/k}$. Put $Z = \phi_{\le d'}(s) \in L$. Then for each $g \in M$,
$$\partial_ug = D_ug + \big(D_uZ + eu^{e-1}t\big)D_\zeta g, \qquad \partial_vg = D_vg + (D_vZ)\,D_\zeta g, \qquad \partial_tg = u^eD_\zeta g.$$
In particular, if $D_\zeta g = 0$, then $\partial_ug = D_ug$, $\partial_vg = D_vg$ and $\partial_tg = 0$, and these do not depend on $d'$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* The field $M = L(\zeta) = k(u, v, \zeta)$ is purely transcendental over $k$ (Lemma 11.21.2, part 1, and Lemma 11.21.4, part 1). The rest is the proof of Lemma 11.20.4, with $\zeta = Z + u^et$ in place of $z = Z + u^et$. $\square$

The derivation $D_\zeta$ is the derivation of $M$ over $L$ with $D_\zeta\zeta = 1$. It does not depend on $J$ or on $d'$, because $L = k(\sigma_J, \tau_J)$ for each $J$.

### The main theorem

**Theorem 11.21.9 (MJ for the fields $k(x^{q_1}, y^{q_2}, z)$).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$. Let $q_1$ and $q_2$ be powers of $p$ with $q_1$ odd and $\gcd(N, q_2) = 1$, and let $M = k(x^{q_1}, y^{q_2}, z)$. Then the statement of Definition 11.6.1 holds for $M$, each $A$ and each $f$. More exactly, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$, and let $f \in A \setminus M^p$. Let $J$, $e$, $d$, $u$, $v$, $S$ and $T$ be as in Lemma 11.21.7 for a finite set $G$ of generators of $A$. Then there are $d' \ge d$, the surface chart $A_1 \supseteq A$ of Lemma 11.21.7, part 4, a normal crossings divisor $D_0$ of $S$, a good stage $m$ for $f$ and $\gamma$ that satisfy the assumptions of Theorem 11.19.7, part 2. So Theorem 11.19.7 gives an affine model $A''$ of $M/k$ with $A \subseteq A'' \subseteq \mathcal{O}_\nu$ whose local ring $R''$ at the center of $\nu$ is regular, and
$$J_{D_m}(f) = w^\mu R''.$$
In the case $D_\zeta f \ne 0$ we can take $D_m = \{w\}$ with one element. In the case $D_\zeta f = 0$ we can take $\gamma = \mu = \alpha$, where $J_{D_m}(f_0) = w^\alpha Q_m$, and each good stage $m$ works.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.19.7, Corollary 11.19.9 and Lemma 11.19.6, which are results of this project, and through Lemma 11.19.6 on Theorem 11.11.9, which is a result of this project.

*Proof.* For each $d' \ge d$ let $A_1$, with $u, v$ and $t = t_{d'}$, be the surface chart of Lemma 11.21.7, part 4. Then $A \subseteq A_1$, and $f \in T$ is adapted: $f - f_0 - f_1t \in t^2T$ with $f_0, f_1 \in S$. As in the proof of Theorem 11.20.6, $S \cap tT = 0$, and
$$\partial_tf \equiv f_1, \qquad \partial_uf \equiv \partial_uf_0, \qquad \partial_vf \equiv \partial_vf_0 \pmod{tT}. \qquad (1)$$
Each element of $tT$ has a value at least $\nu(t) = \eta$.

*Case $D_\zeta f \ne 0$.* By Lemma 11.21.8, $\partial_tf = u^eD_\zeta f$. This is a nonzero element of $T$, and it does not depend on $d'$. Let $\lambda_1 = \nu(u^eD_\zeta f) < \infty$. By Lemma 11.21.7, part 1, there is $d' \ge d$ with $\nu(t_{d'}) > \lambda_1$. Then (1) gives $f_1 \ne 0$ and $\nu(f_1) = \lambda_1 < \eta$. The value group of $L$ has the rational rank one (Lemma 11.21.4, part 3). Corollary 11.19.9, for this chart and each normal crossings divisor $D_0$ of $S$, gives a good stage $m$ with $D_m = \{w\}$, the integer $\gamma = b$ and $J_{\{w\}}(f) = w^{\min(a, 2b)}R''$. Here $a$ and $b$ are the exponents of Corollary 11.19.8, not the integers of Definition 11.21.1. These are the assumptions and the conclusion of Theorem 11.19.7, part 2, with $\mu = \min(a, 2b)$.

*Case $D_\zeta f = 0$.* By Lemma 11.21.8, $\partial_tf = 0$, and $\partial_uf = D_uf$ and $\partial_vf = D_vf$ do not depend on $d'$. By Lemma 11.4.3, part 4, for the ring $T$, the ideal $(\partial_uf, \partial_vf, \partial_tf)T$ is not $0$, because $f \notin M^p$. So
$$\lambda = \min\big(\nu(D_uf), \nu(D_vf)\big) < \infty,$$
and $\lambda$ depends only on $f$ and on $J$. By Lemma 11.21.7, part 1, choose $d' \ge d$ with $\nu(t_{d'}) > \lambda + C_{q_1}$, and fix the chart for this $d'$. As in the proof of Theorem 11.20.6, (1) gives $f_1 \in S \cap tT = 0$, and $\min(\nu(\partial_uf_0), \nu(\partial_vf_0)) = \lambda$. In particular $f_0 \notin L^p$. Take any normal crossings divisor $D_0$ of $S$. Lemma 11.19.6, part 1, gives $m_0$ such that each $m \ge m_0$ is a good stage for $f$. For such a stage, $J_{D_m}(f_0) = w^\alpha Q_m$, and Lemma 11.21.6 with $\lambda_0 = \lambda$ gives
$$\nu(w^\alpha) \le \lambda + C_{q_1} < \nu(t_{d'}) = \eta.$$
Take $\gamma = \alpha$. Since $f_1 = 0$, the set $E$ of Theorem 11.19.7, part 2, is $\{\alpha\}$, its least element is $\mu = \alpha \le 2\gamma$, and Theorem 11.19.7, part 2, gives $J_{D_m}(f) = w^\alpha R''$.

*The data.* In both cases Theorem 11.19.7, part 1, gives $A \subseteq A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$ with a regular local ring $R''$. If the local ring of $A$ at the center of $\nu$ is regular, Theorem 11.19.7, part 3, says that these are the data of Definition 11.6.1 for $M$, $A$ and $f$. If it is not regular, Definition 11.6.1 asks nothing for $A$. $\square$

For $q_1 = q_2 = 1$, $a = 0$ and $b = 1$ the theorem is Theorem 11.20.6 again, with the transversal parameter $\zeta_d$, an approximation of $y^N/z = \psi^{-1}$, in place of $z_d$. The hypothesis that $q_1$ is odd enters through the integer $e_1$ in Lemma 11.21.4 and Proposition 11.21.5, and through the odd numerators $q_1 - 2i$, $q_1 + 4$ and $q_1 + 2$ in Lemma 11.21.6. The hypothesis $\gcd(N, q_2) = 1$ enters through the integers $a, b$ in Lemma 11.21.2.

**Corollary 11.21.10 (Frobenius images).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$. Let $q_1, q_2, q', q''$ be powers of $p$ with $q_1$ odd, and assume that $q_2 = 1$, or that $q' = 1$ and $p \nmid N$. Let $M = k(x^{q_1q''}, y^{q_2q''}, z^{q'q''})$. Then $F^{q_0} \subseteq M$ for $q_0 = \max(q_1, q_2, q')q''$, and the statement of Definition 11.6.1 holds for $M$, each $A$ and each $f$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* As in the proof of Corollary 11.20.8, $F' = k(x, y, z^{q'})$ with the restriction of $\nu$ is the pair of Proposition 11.19.11 for $Nq'$ and $\psi^{q'}$, with $z^{q'}$ in place of $z$. Under each of the two assumptions $\gcd(Nq', q_2) = 1$. So Theorem 11.21.9 for $F'$ gives the statement for the field $M' = k(x^{q_1}, y^{q_2}, z^{q'})$. The map $a \mapsto a^{q''}$ is a ring isomorphism from $M'$ onto $M$ that maps $k$ onto $k$ and multiplies $\nu$ by $q''$. The transport argument of the proof of Corollary 11.20.8 carries the data for $M'$ to data for $M$. The inclusion $F^{q_0} \subseteq M$ is clear. $\square$

**Corollary 11.21.11 (the field $M_1$).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$, with $N$ arbitrary. Assume that $p$ is odd, or that $y^N\psi \in k[[y^p]]$. Let $M_1 = k(x^p, y^p, z)$, and let $q''$ be a power of $p$. Then the statement of Definition 11.6.1 holds for $M_1$ and for $M_1^{q''} = k(x^{pq''}, y^{pq''}, z^{q''})$, each $A$ and each $f$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The statement for a field depends only on the field and on the restriction of $\nu$ to it (Section 11.20, after Definition 11.20.1). Write $y^N\psi = \sum_{n \ge N}c_ny^n$ in $k[[y]]$, with $c_N = 1$, and let $K^p = k(x^p, y^p)$.

*Case 1: some $n$ with $c_n \ne 0$ has $p \nmid n$.* Then $y^N\psi \notin k[[y^p]]$, so $p$ is odd by the assumption. Let $n_1$ be the least such $n$. Put $g = \sum_{N \le n < n_1}c_ny^n$. Each $n$ in this sum with $c_n \ne 0$ is divisible by $p$, so $g \in k[y^p] \subseteq K^p$. Put $z_1 = (z - g)/c_{n_1}$. Then $z_1 \mapsto y^{n_1}\psi_1$ in $\hat K$ with $\psi_1 = \sum_{n \ge n_1}(c_n/c_{n_1})y^{n - n_1}$ and $\psi_1(0) = 1$. Since $z = c_{n_1}z_1 + g$, the element $z_1$ is transcendental over $K$, so $\psi_1$ is transcendental over $K$, $F = K(z_1)$ and $M_1 = K^p(z_1)$. So $(F, \nu)$, with the generator $z_1$ in place of $z$, is the pair of Proposition 11.19.11 for $n_1$ and $\psi_1$, and $p \nmid n_1$. Theorem 11.21.9 with $q_1 = q_2 = p$ for this pair gives the statement for $k(x^p, y^p, z_1) = M_1$, and Corollary 11.21.10 with $q' = 1$ gives it for $M_1^{q''}$.

*Case 2: each $n$ with $c_n \ne 0$ is divisible by $p$.* This case does not use that $p$ is odd. Then $p \mid N$, and $y^N\psi = (y^{N/p}\tilde\psi)^p$ with $\tilde\psi = \sum_nc_n^{1/p}y^{(n - N)/p}$ and $\tilde\psi(0) = 1$, because $k$ is perfect. So $\tilde\psi^p = \psi$, and $\tilde\psi$ is transcendental over $K$, because $\psi$ is. Let $\tilde z = y^{N/p}\tilde\psi \in \hat K$ and $\tilde F = K(\tilde z) \subseteq \hat K$, with the restriction of $\hat\nu$. This is the pair of Proposition 11.19.11 for $N/p$ and $\tilde\psi$. In $\hat K$ we have $z = \tilde z^p$, so $M_1 = k(x^p, y^p, \tilde z^p) = \tilde F^p$, with the same valuation. Corollary 11.20.8 for the pair $\tilde F$, with $q = pq''$ and $q' = 1$, gives the statement for $\tilde F^{pq''} = M_1^{q''}$, and for $q'' = 1$ for $M_1$. $\square$

So part 1 of Problem 11.20.11 is solved for the field $M_1$ that it names, for each odd $p$. For $p = 2$ it is solved only when $y^N\psi \in k[[y^2]]$. The case $p = 2$ with $y^N\psi \notin k[[y^2]]$ stays open, because Case 1 needs Theorem 11.21.9 with $q_1 = 2$, and Definition 11.21.1 needs $q_1$ odd. Part 1 as a whole stays open (Problem 11.21.13).

Case 1 of the proof uses only that $g \in k[y^p]$. So the same change of generator works for the field $k(x^{q_1}, y^p, z)$ for each odd power $q_1$ of $p$, also for $p = 2$ and $q_1 = 1$. If $y^N\psi \notin k[[y^p]]$, then $k(x^{q_1}, y^p, z) = k(x^{q_1}, y^p, z_1)$, and Theorem 11.21.9 for the pair for $n_1$ and $\psi_1$, with $q_2 = p$ and $p \nmid n_1$, gives the statement of Definition 11.6.1 for this field, also when $p \mid N$.

### Worked example

**Example 11.21.12 (the field $k(x^3, y^3, z)$ for $N = 1$).** Let $p = 3$, let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N = 1$ and $\psi$, and let $M = M_1 = k(X, Y, z)$ with $X = x^3$ and $Y = y^3$. So $q_1 = q_2 = 3$, $e_1 = 1$ and $C_3 = 15$. Let $A = k[X, Y, z]$. Its local ring at the center is regular.

1. *The generators.* Take $a = 1$ and $b = 0$. Then $s = z$ and $\zeta = Y/z^3$. In $\hat K$, $s = y\psi$, $\theta = \psi$ and $\zeta = \psi^{-3}$. The series $\phi$ is a cube in $k[[S]]$, so each $\phi_{\le d}$ is a polynomial in $S^3$, and it is the cube of a polynomial, because $k$ is perfect.
2. *The surface.* $L = k(X, z)$, and $\sigma_0 = z$, $\tau_0 = X/z^6$, $\sigma_1 = X/z^7$, $\tau_1 = z^{15}/X^2 - 1$, with the values $2$, $3$, $1$ and $3/2$. The quadratic sequence of $R_{(0)} = k[X, z]_{(X, z)}$ is $R_{(i)} = k[z, X/z^i]_{\mathrm{loc}}$ for $i \le 6$, then $P_{0,0} = R_{(6)}$, $P_{0,1} = k[z, X/z^7]_{\mathrm{loc}}$, $P'_0 = k[X/z^7, z^8/X]_{\mathrm{loc}}$ and $P_{1,0} = k[\sigma_1, \tau_1]_{\mathrm{loc}}$. In $\hat K$, $\sigma_1 = u_1(1 + u_2)^{-1}\psi^{-7}$ and $\tau_1 = (1 + u_2^3)\psi^{15} - 1$, where $\psi^{15} - 1 = (\psi^5 - 1)^3$ has a value at least $6$. This confirms $\nu(\tau_1) = \nu(u_2^3) = 3/2$.
3. *The chart.* Take $G = \{X, Y, z\}$. As in Example 11.20.10 we check the conclusions of Lemma 11.21.7 directly, for $J = 0$, $e = 0$ and each $d \ge 0$. Then $u = z$, $v = X/z^6$, $S = P_{0,0}$ and $t = \zeta_d$. The model $A_1 = k[u, v, t]$ contains $A$, because
$$X = u^6v, \qquad Y = \zeta z^3 = u^3\big(\phi_{\le d}(u) + t\big), \qquad z = u.$$
Its local ring at the origin is $T$, and $\nu(t) \ge 2(d + 1)$.
4. *An element with $D_\zeta f \ne 0$.* Let $f = Y$. Then $D_\zeta f = u^3 \ne 0$, so $f \notin M^3$. Here $f_0 = u^3\phi_{\le d}(u)$ and $f_1 = u^3$. Take $D_0 = \{u\}$. Definition 11.11.2 takes $x_0 = u$, because $\nu(u) = 2 < 3 = \nu(v)$. The element $f_0$ is a cube, so $J_{\{u\}}(f_0) = 0$ and $a = \infty$, and $f_1 = u^3$ gives $b = 3$. So the stage $0$ is good, and Corollary 11.19.8 with $c = 3$ needs $3\nu(u) = 6 < \eta$, which holds for $d \ge 3$. Then $A'' = A_1[t']$ with $t' = t/u^3$, and $J_{\{u\}}(f) = u^6R''$. Check by hand: $f = u^3\phi_{\le d}(u) + u^6t'$. Each exponent of $u$ in $f$ is divisible by $3$, so $u\partial_uf = 0$. Also $\partial_vf = 0$ and $\partial_{t'}f = u^6$. So $J_{\{u\}}(f) = u^6R''$.
5. *An element with $D_\zeta f = 0$.* Let $f = XY^3 = u^{15}v\zeta^3$. Then $D_\zeta f = 0$, $D_uf = 15u^{14}v\zeta^3 = 0$ and $D_vf = u^{15}\zeta^3 \ne 0$. So $f \notin M^3$ and $\lambda = 30$. Since $\zeta^3 = \phi_{\le d}(u)^3 + t^3$, we get $f_0 = u^{15}v\phi_{\le d}(u)^3$ and $f_1 = 0$. Take $D_0 = \{u, v\}$. Then $u\partial_uf_0 = 0$ and $v\partial_vf_0 = f_0$, and $\phi_{\le d}(u)$ is a unit, so $J_{D_0}(f_0) = u^{15}vS$, $\alpha = (15, 1)$ and $\nu(w^\alpha) = 33 \le \lambda + C_3 = 45$, as Lemma 11.21.6 says. The division needs only $\nu(w^\alpha) = 33 < \eta$, which holds for $d \ge 16$. Then $A'' = A_1[t']$ with $t' = t/(u^{15}v)$, and $J_{\{u, v\}}(f) = u^{15}vR''$. Check by hand: $f = u^{15}v\big(\phi_{\le d}(u) + u^{15}vt'\big)^3$, and the cube is a unit of $R''$. So $u\partial_uf = 15f = 0$, $v\partial_vf = f$ and $\partial_{t'}f = 0$, and $J_{\{u, v\}}(f) = fR'' = u^{15}vR''$.

This statement is not in Lean.

The element $f = Y$ is a cube in $F$ but not in $M$. Over the surface field $K^3$ of Proposition 11.20.9 it would be a monomial on the surface itself, and the obstruction there concerns the elements that involve $z$. In the example both $X$ and $z$ lie on the new surface, and the transversal parameter is the refinement $\zeta_d$ of $Y/z^3$.

### The open questions

**Problem 11.21.13 (the remaining fields between $F^q$ and $F$).** Let $(F, \nu)$ be a pair of Proposition 11.19.11.

1. Let $p = 2$ and $y^N\psi \notin k[[y^2]]$. Prove the statement of Definition 11.6.1 for $M_1 = k(x^2, y^2, z)$.
2. Prove it for the fields $k(x^{q_1}, y^{q_2}, z^{q_3})$ that Theorem 11.21.9, Corollaries 11.21.10 and 11.21.11 and the remark after Corollary 11.21.11 do not cover, for example $k(x, y^p, z^p)$, and $k(x, y^p, z)$ when $y^N\psi \in k[[y^p]]$.
3. Prove it for the fields that are not generated by monomials in $x, y, z$, for example $F^p(z + cx) = k(x^p, y^p, z + cx)$ with $c \in k^\times$. Equivalently, prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$.
4. Find a finite list of pairs $(M, \nu|_M)$, up to isomorphism of valued fields over $k$, such that each field $M$ with $F^q \subseteq M \subseteq F$ is isomorphic to one of them, or show that no such list exists.

This statement is not in Lean.

Status: open in this handbook. Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11 prove the cases that they state. For odd $p$, Section 11.23 solves part 3 for the fields $F^p(z + cx)$ and part 2 for the monomial fields $M$ with $F^p \subseteq M \subseteq F$, for example $k(x, y^p, z^p)$, by the surface system of Definition 11.23.1 (Corollaries 11.23.8 and 11.23.9). Part 1, the monomial fields of part 2 with $p = 2$ or with no $F^p$ in them, and the fields of part 3 with no known surface system, for example $F^p(x + x^pz)$ for $N \ge 2$, stay open (Problems 11.23.12 and 11.24.6). For odd $p$, Section 11.24 solves part 3 for $F^p(x + x^py)$ (Corollary 11.24.3). The fields $F^p(z + cx)$ with $c \in k$ are pairwise distinct (Exercise 5), so a reduction to finitely many fields fails, and part 4 asks for the weaker reduction up to isomorphism. Part 2 of Problem 11.20.11, the fields that contain no $F^q$, stays open as well. By Lemma 11.20.2, part 3 is enough for local uniformization of $\nu$, but local uniformization of $\nu$ is already known (Corollary 11.20.7, part 1, [CP08], [CP09]).

For part 3 a proof along the lines of this section needs, for the field $F^p(z + cx)$, a surface field $L'$ with a transversal parameter that is a series in a uniformizer of $L'$, and a surface sequence of $L'$ with bounded parameter values and least values of finite sum. In $\hat K$ the element $z + cx$ is not a series in $y$, because $x = y^2u_1$ is not, so the choice of $s$ above has no direct analogue. Section 11.23 answers this for odd $p$: it keeps $s = Y$ as the uniformizer and repairs the gap with a residual series $\Phi$ (Lemma 11.23.5), so that $z + cx$ gives a surface system after all. For the field $F^p(x + x^py)$ the residual series does not help (Problem 11.23.12, part 3). Section 11.24 answers it for odd $p$ with a twisted curve element in place of $Y$ (Lemma 11.24.1, Corollary 11.24.3).

### Exercises

1. Let $p = 3$, $N = 2$ and $q_1 = q_2 = 3$. Find integers $a, b$ with $2a + 3b = 1$. Compute $s$ and $\zeta$ in $\hat K$, and check the formulas $z = s^N\zeta^{-b}$ and $Y = s^{q_2}\zeta^a$ of Lemma 11.21.2.
2. Let $q_1 = q_2 = 1$, $a = 0$ and $b = 1$. Show that $\sigma_j = u_j$ and $\tau_j = u_{j+1}$ for each $j$, that $R_{(0)} = S_0$, $R_{(1)} = S'_0$, $P_{j,0} = S_{j+1}$ and $P'_j = S'_{j+1}$ in the notation of Section 11.18, and that Lemma 11.21.6 is Lemma 11.20.5 in this case.
3. In Example 11.21.12, write $\sigma_2$ as an element of $k(X, z)$, and show that $\nu(\sigma_2) = 1/2$ and $\nu(\tau_2) = 3/4$.
4. Show that the sum of the least values on the maximal ideals along the quadratic sequence of $R_{(0)}$ is $6q_1 + 2$. Compute $C_{q_1}$ for $q_1 = 1, 3, 5, 25$.
5. Let $c, c' \in k$ with $c \ne c'$. Show that $z + cx \notin F^p$, that $[F : F^p(z + cx)] = p^2$, and that $F^p(z + cx) \ne F^p(z + c'x)$. Deduce that there are infinitely many fields $M$ with $F^p \subseteq M \subseteq F$ and $[F : M] = p^2$.

### What this section does not prove

- It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ or $\mathrm{MJ}(F, \nu)$ for any pair of $\mathcal{C}(3, k)$ with $s \ge 1$ and a value group that is not finitely generated. It proves the statement of Definition 11.6.1 for the fields of Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11. The fields $F^p(z + cx)$ with odd $p$ are reached in Section 11.23, and the other fields between $F^q$ and $F$ stay open (Problems 11.21.13 and 11.23.12).
- It does not treat the field $k(x^2, y^2, z)$ for $p = 2$ and $y^N\psi \notin k[[y^2]]$.
- So Lemma 11.20.2 and Proposition 11.6.2 give nothing new for these pairs.
- It gives no new case of local uniformization or of Target T7. For the pairs of Proposition 11.19.11 local uniformization is elementary (Corollary 11.20.7, part 1), and for $n = 3$ it is known [CP08], [CP09].
- It does not use the direct computation with $\partial_x$ and $\partial_y$, and it does not reduce the problem to finitely many types of fields. Exercise 5 shows that a reduction to finitely many fields is impossible.
- It treats no pair of $\mathcal{C}(3, k)$ other than the pairs of Proposition 11.19.11. Lemma 11.21.4 uses the explicit surface of Section 11.18, and Lemma 11.21.2 uses the explicit series $y^N\psi$.
- It does not prove Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6, Theorem 11.11.9, Lemma 11.11.5, Lemma 11.18.3, Lemma 11.18.5, Proposition 11.18.6 or Corollary 11.20.8. It uses them.

### Status

- Lemmas 11.21.2, 11.21.4, 11.21.6 and 11.21.7, Proposition 11.21.5, Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof. Lemmas 11.21.3 and 11.21.8 are elementary.
- Theorem 11.21.9 rests on Theorem 11.19.7, Corollary 11.19.9 and Lemma 11.19.6, which are results of this project, and through Lemma 11.19.6 on Theorem 11.11.9, which is a result of this project, and on Lemma 11.11.5. Lemmas 11.21.4 and 11.21.6 rest on Lemmas 11.18.3 and 11.18.5 and on Proposition 11.18.6, which are results of this project. Corollary 11.21.11 also rests on Corollary 11.20.8 and Theorem 11.20.6.
- The recursion and the bounds of Lemma 11.21.4 were checked by a computer for $q_1 = 3$ and $q_1 = 5$, several series $\theta$ and $j \le 4$, with truncated power series over $\mathbb{F}_p$. This check is part of this project. It is not an outside referee.
- Example 11.21.12 is an elementary computation, checked twice by hand: through Corollary 11.19.8 and Theorem 11.19.7, and by the direct computation in the coordinates $u, v, t'$. This check is part of this project. It is not an outside referee.
- Problem 11.21.13 is open in this handbook.
- A referee check of this section read each proof, the example and the solutions of the exercises again, and recomputed by hand the generators of Lemma 11.21.2, the recursion and the bounds of Lemma 11.21.4, the quadratic sequence and the divisors of Proposition 11.21.5, the constant $C_{q_1}$ and the three cases of Corollary 11.21.11. It checked that the models are models of $M$ and that the derivations are the $k$-derivations of these models, as Definition 11.6.1 asks. It found no error in Lemmas 11.21.2 to 11.21.8, Theorem 11.21.9 or Corollary 11.21.10. It replaced an unproved remark on the closure of $K^p$ after Lemma 11.21.2 by Proposition 11.20.9, part 3, corrected the remark on the role of the Frobenius map and of the odd $q_1$ after Lemma 11.21.4, extended Corollary 11.21.11 to $p = 2$ when $y^N\psi \in k[[y^2]]$, because Case 2 of its proof does not use that $p$ is odd, noted that Case 1 also covers the fields $k(x^{q_1}, y^p, z)$ with $y^N\psi \notin k[[y^p]]$, and narrowed parts 1 and 2 of Problem 11.21.13 to match. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, the log Jacobian ideal is `Singularity.derivationIdeal`, and the Lean form of Proposition 11.6.2 is `Singularity.hasLocalUniformization_of_monomialJacobian`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, through Lemma 11.4.1 and in Proposition 11.21.5 and Lemma 11.21.7.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through the quadratic sequence of Lemma 11.11.1 and Lemma 11.11.5, in Proposition 11.21.5 and Lemma 11.21.6.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through Proposition 11.19.11, the completion of $(K, \nu)$ and the series $\psi$.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Mentioned: through Lemma 11.20.2 and Proposition 11.6.2, in Problem 11.21.13.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, in the introduction, Problem 11.21.13 and the list of what the section does not prove.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned: as for [CP08].
- The choice of a surface parameter that is a uniformizer of the completion of a curve, so that a transversal parameter becomes a series in it, is a common device in the theory of local uniformization. We do not cite a source for the form used here, and we do not claim that the idea is new.
