---
title: The one-generator fields
nodes: []
sources: [Mat, Abh56, Kuh-book, CP08, CP09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The one-generator fields

Section 11.23 proves the statement of Definition 11.6.1 for each field $F^p(xP + Q)$ with $p$ odd, $P, Q \in k(y, z)$ and $P \ne 0$ (Corollary 11.23.8). Problem 11.23.12, part 3, names the first field of index $p^2$ that this misses, $F^p(x + x^py)$, and the first field of index $p$, $F^p(x + x^py, z)$. This section attacks the fields $M = F^p(h)$ with $h \in F \setminus F^p$, which all have the index $p^2$. We start with $F^p(x + x^py)$ and then treat more general $h$.

The obstacle in Section 11.23 was this. For $h = x + x^py$ the field $k(h, Y, \zeta)$ of Lemma 11.23.4 is smaller than $M$, because $X$ is algebraic of degree $p$ over it. The new idea is to replace the curve element $Y$ by a twisted curve element $W \in M$ that absorbs $X$. For $h = x + Xy$ the Frobenius relation $h^p = X + X^pY$ gives $Y = (h^p - X)/X^p$, so $M = k(h, X, Z)$ is purely transcendental. Put $W = (h^p - X)/h^{p^2} = YX^p/h^{p^2}$. Then $X = h^p - Wh^{p^2}$, so $k(h, X) = k(h, W)$, and in $\hat K$ the element $W = (y\Theta^{-p})^p$ is $y^p$ times a unit close to $1$. So Lemma 11.23.4 works with $W$ in place of $Y$ (Lemma 11.24.1), with the surface field $L = k(h, W) = K^p(h)$ and the uniformizer $s = Y$, which is $W$ times a unit of the local ring of $k[h, W]$.

We try three routes. Route (a) builds a surface system (Definition 11.23.1). It proves the statement for a family of fields $F^p(x + A(X)R)$ that contains $F^p(x + x^py)$ for each pair and each odd $p$ (Theorem 11.24.2, Corollary 11.24.3). Route (b) is a tower: $M$ is a separable extension of degree $p$ of the field $k(h, Y, Z)$ of Section 11.23. Route (c) uses normal forms of $h$. Routes (b) and (c) give no new field, and we say exactly where they stop (Proposition 11.24.5). Several fields stay open (Problem 11.24.6), among them $F^p(x + x^pz)$ for $N \ge 2$ and, for most pairs, the field $F^p(x + x^py, z)$ of index $p$. So the section does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$, not even at the level $q = p$. Local uniformization for these pairs is already known (Corollary 11.20.7, part 1, [CP08], [CP09]). So the section gives no new case of local uniformization or of Target T7. Its value is a test of the method of surface systems on fields that have no generator $xP + Q$. Section 11.25 takes route (b) further: Theorem 11.25.5 carries the statement along such towers under a hypothesis (BD) on $M_0$, and Section 11.26 proves (BD) for the surface charts of $M_0$. So route (b) gives the fields $F^p(x + G)$ of Corollary 11.26.5, among them $F^p(x + x^pz)$ for each $N$ and $F^p(x + x^py + x^{2p}z)$.

### The setting

We use the setting of Section 11.23. So $k$ is an algebraically closed field of characteristic $p > 0$, $(F, \nu)$ is the pair of Proposition 11.19.11 for $N$ and $\psi$, with $F = k(x, y, z)$, $K = k(x, y)$ and $z \mapsto y^N\psi$ in $\hat K$, and $X = x^p$, $Y = y^p$, $Z = z^p$. We use the elements $u_j$ of Section 11.18, with $x = u_1^5(1 + u_2)^2$, $y = u_1^2(1 + u_2)$ and $\nu(u_j) = 2^{1-j}$, the surface system of Definition 11.23.1, Lemma 11.23.2 and Theorem 11.23.3. The closure of $k(y)$ in $\hat K$ is $k((y))$ (Proposition 11.19.11), and $\nu$ is $2\operatorname{ord}_y$ on it. The letters $q, q_1$ denote powers of $p$. The letter $\Theta$, with an index, denotes a unit of the valuation ring of $\hat K$.

### The twisted curve element

**Lemma 11.24.1 (Lemma A with a twisted curve element).** Let $q$ be an odd power of $p$, let $m \in \mathbb{Z}$ with $n = 2m + 5 \ge 1$, and let $h, W \in F$ with
$$h = xy^m\Theta_h, \qquad W = y^q\Theta_W \qquad \text{in } \hat K, \qquad \nu(\Theta_h - 1) \ge 1, \qquad \nu(\Theta_W - 1) \ge q.$$
Let $\eta$ be a unit of $k[h, W]_{(h, W)}$ and $s = W\eta$. Let $\zeta \in F$ with $\zeta = \phi(s)$ in $\hat K$ for a series $\phi \in k[[S]]$, and assume that $M := k(h, W, \zeta)$ has $\operatorname{trdeg}_kM = 3$.

1. (Level 1) If $p \nmid n$, choose $a', b'$ with $a'n + 2qb' = 1$, and put $\sigma = h^{a'}W^{b'}$ and $\tau = W^n/h^{2q} - 1$. Then $\sigma = u_1A$ and $\tau = u_2^qB$ with $\nu(A - 1) \ge 1/2$ and $\nu(B - 1) \ge q/2$, and $h = \sigma^n(1 + \tau)^{-b'}$ and $W = \sigma^{2q}(1 + \tau)^{a'}$. The data $q_1 = q$, $j_0 = 1$, $r = 2q$ and $\varepsilon = (1 + \tau)^{a'}\eta$ form a surface system for $M$, with $s = \sigma^{2q}\varepsilon$.
2. (Level 2) If $q \mid n$, put $n' = n/q$, choose $\alpha, \beta$ with $\alpha n' + 2\beta = 1$, put $\kappa = \alpha(m + 2) + q\beta$, and put
$$\sigma = \frac{W^{n'}}{h^2} - 1, \qquad \rho = h^\alpha W^\beta, \qquad \mu = \rho(1 + \sigma)^{-\kappa}, \qquad \tau = \frac{\mu}{\sigma^{2q}} - 1.$$
Then $\sigma = u_2A$ and $\tau = u_3^qB$ with $\nu(A - 1) \ge 1/2$ and $\nu(B - 1) \ge q/4$, and $W = \sigma^{4q}(1 + \tau)^2(1 + \sigma)^q$ and $h = \sigma^{2qn'}(1 + \tau)^{n'}(1 + \sigma)^{\kappa n' - \beta}$. The data $q_1 = q$, $j_0 = 2$, $r = 4q$ and $\varepsilon = (1 + \tau)^2(1 + \sigma)^q\eta$ form a surface system for $M$, with $s = \sigma^{4q}\varepsilon$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* In $\hat K$ we have $h = u_1^n(1 + u_2)^{m+2}\Theta_h$ and $W = u_1^{2q}(1 + u_2)^q\Theta_W$, as in the proof of Lemma 11.23.4. Two facts on units are used. First, for a unit $\Theta$ with $\nu(\Theta - 1) \ge c > 0$ and an integer $e$, $\nu(\Theta^e - 1) \ge c$. Second, by the Frobenius map, $\Theta^{eq} - 1 = (\Theta^e - 1)^q$, so $\nu(\Theta^{eq} - 1) \ge qc$.

Part 1. As in Lemma 11.23.4, part 1, $\gcd(n, 2q) = 1$ and $\sigma = u_1(1 + u_2)^\ell\Theta_h^{a'}\Theta_W^{b'}$ with $\ell = a'(m + 2) + qb'$. So $\sigma = u_1A$ with $A = (1 + u_2)^\ell\Theta_h^{a'}\Theta_W^{b'}$ and $\nu(A - 1) \ge \min(\nu(u_2), 1, q) = 1/2$. Next $W^nh^{-2q} = (1 + u_2)^{qn - 2q(m+2)}\Theta_W^n\Theta_h^{-2q} = (1 + u_2^q)(1 + E)$ with $E = \Theta_W^n\Theta_h^{-2q} - 1$. Here $\nu(\Theta_W^n - 1) \ge q$ and $\nu(\Theta_h^{-2q} - 1) \ge q$ by the second fact, so $\nu(E) \ge q$. So $\tau = u_2^q + (1 + u_2^q)E = u_2^qB$ with $\nu(B - 1) \ge q - q\nu(u_2) = q/2$. These are the bounds of Definition 11.23.1, part 3, for $j_0 = 1$. The exponents of $(h, W)$ in $(\sigma, 1 + \tau)$ form a matrix of determinant $a'n + 2qb' = 1$, which gives $h = \sigma^n(1 + \tau)^{-b'}$, $W = \sigma^{2q}(1 + \tau)^{a'}$ and $L := k(\sigma, \tau) = k(h, W)$. So $\sigma, \tau$ are algebraically independent, and $M = L(\zeta)$ with $\zeta$ transcendental over $L$, because $\operatorname{trdeg}_kM = 3$.

*The unit.* Let $P = k[\sigma, \tau]_{(\sigma, \tau)}$. Since $n \ge 1$ and $1 + \tau$ is a unit of $P$, the elements $h$ and $W$ lie in the maximal ideal of $P$. So $k[h, W] \subseteq P$, and the maximal ideal of $P$ meets the polynomial ring $k[h, W]$ in a maximal ideal that contains $h$ and $W$, that is, in $(h, W)$. So $k[h, W]_{(h, W)} \subseteq P$ is a local inclusion, and $\eta$ is a unit of $P$. So $\varepsilon = (1 + \tau)^{a'}\eta$ is a unit of $P$ and $s = W\eta = \sigma^{2q}\varepsilon$. With $\zeta = \phi(s)$ this is a surface system.

Part 2. Here $n'$ is odd, so $\alpha, \beta$ exist, and $2\kappa + \alpha = \alpha n + 2q\beta = q$. We have $W^{n'}h^{-2} = (1 + u_2)^{qn' - 2(m+2)}\Theta' = (1 + u_2)\Theta'$ with $\Theta' = \Theta_W^{n'}\Theta_h^{-2}$ and $\nu(\Theta' - 1) \ge 1$. So $\sigma = (1 + u_2)\Theta' - 1 = u_2A$ with $A - 1 = (1 + u_2)(\Theta' - 1)u_2^{-1}$ and $\nu(A - 1) \ge 1 - 1/2 = 1/2$. Next $\rho = u_1^{\alpha n + 2q\beta}(1 + u_2)^\kappa\Theta_h^\alpha\Theta_W^\beta = u_1^q(1 + u_2)^\kappa\Theta_h^\alpha\Theta_W^\beta$, and $(1 + \sigma)^{-\kappa} = (1 + u_2)^{-\kappa}\Theta_W^{-\kappa n'}\Theta_h^{2\kappa}$. So
$$\mu = u_1^q\,\Theta_h^{\alpha + 2\kappa}\,\Theta_W^{\beta - \kappa n'} = u_1^q\,\Theta_h^q\,\Theta_W^{\beta - \kappa n'}.$$
Since $u_1^q = u_2^{2q}(1 + u_3^q)$ and $\sigma^{2q} = u_2^{2q}A^{2q}$, we get $\mu\sigma^{-2q} = (1 + u_3^q)(1 + E')$ with $E' = (\Theta_hA^{-2})^q\Theta_W^{\beta - \kappa n'} - 1$. Here $\nu((\Theta_hA^{-2})^q - 1) = q\nu(\Theta_hA^{-2} - 1) \ge q/2$ and $\nu(\Theta_W^{\beta - \kappa n'} - 1) \ge q$, so $\nu(E') \ge q/2$. So $\tau = u_3^q + (1 + u_3^q)E' = u_3^qB$ with $\nu(B - 1) \ge q/2 - q\nu(u_3) = q/4$. These are the bounds of Definition 11.23.1, part 3, for $j_0 = 2$. As in Lemma 11.23.4, part 2, the determinant $\alpha n' + 2\beta = 1$ gives $h = \rho^{n'}(1 + \sigma)^{-\beta}$ and $W = \rho^2(1 + \sigma)^\alpha$, and $\rho = \mu(1 + \sigma)^\kappa = \sigma^{2q}(1 + \tau)(1 + \sigma)^\kappa$. This gives the two formulas for $W$ and $h$, and $k(\sigma, \tau) = k(\rho, \sigma) = k(h, W) = L$. Since $n' \ge 1$, the elements $h$ and $W$ lie in the maximal ideal of $P = k[\sigma, \tau]_{(\sigma, \tau)}$, and $\eta$ is a unit of $P$ as in part 1. So $\varepsilon$ is a unit of $P$, $s = \sigma^{4q}\varepsilon$, and $\zeta = \phi(s)$. This is a surface system. $\square$

For $W = Y$, $\Theta_W = 1$ and $\eta = 1$ this is Lemma 11.23.4. The new freedom is the unit $\Theta_W$, which needs only $\nu(\Theta_W - 1) \ge q$, and the unit $\eta$ between $W$ and the uniformizer $s$. The bound $q$ is what the Frobenius map gives when $W$ is a $q$-th power $(y\Theta)^q$ with $\nu(\Theta - 1) \ge 1$, and this is the case in all the applications below.

### The fields with a twisted curve element

**Theorem 11.24.2 (one-generator fields with a twisted curve element).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$, and let $p$ be odd.

1. Let $A \in k(T)$ with $A = T^ia(T)$, where $i \ge 1$, $a$ is regular at $0$ and $a(0) \ne 0$. Let $R \in k(y, z)$ with $R \mapsto \lambda y\theta$ in $\hat K$, where $\lambda \in k^\times$, $\theta \in k[[y]]$ and $\theta(0) = 1$, and assume that $k(y, z) = k(R, g)$ for some $g \in k(y, z)$. Put $h = x + A(X)R$. Then $[F : F^p(h)] = p^2$, and the statement of Definition 11.6.1 holds for $M = F^p(h)$, each affine model $B$ of $M/k$ and each $f \in B \setminus M^p$.
2. Let $i, e \ge 1$ with $e \mid ip - 1$, and put $h = x + x^{ip}y^e$. Then $[F : F^p(h)] = p^2$, and the statement of Definition 11.6.1 holds for $M = F^p(h)$.
3. Let $A$ be as in part 1, put $h = x + A(X)y$, and assume that $y^N\psi \in k[[y^p]]$. Then $[F : F^p(h, z)] = p$, and the statement of Definition 11.6.1 holds for $M = F^p(h, z)$.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.23.3, which is a result of this project.

*Proof.* Part 1. *The field.* By the Frobenius map $h^p = X + A(X)^pR^p$. The element $A(h^p) \in k(h)$ is defined and nonzero, because $h^p$ is transcendental over $k$. Put
$$W = \frac{h^p - X}{\lambda^pA(h^p)^p} = \Big(\frac{R\,A(X)}{\lambda A(h^p)}\Big)^p.$$
Then $X = h^p - \lambda^pA(h^p)^pW$, so $k(h, X) = k(h, W)$, and $R^p = (h^p - X)/A(X)^p \in k(h, X)$. The Frobenius map takes $k(y, z) = k(R, g)$ onto $k(Y, Z) = k(R^p, g^p)$, because $k$ is perfect. So
$$M = F^p(h) = k(h, X, Y, Z) = k(h, X, R^p, g^p) = k(h, W, g^p).$$
Let $\partial_x$ be the derivation of $F$ over $k(y, z)$ with $\partial_xx = 1$. It kills $F^p$ and $A(X)$, and $\partial_xh = 1$, so $h \notin F^p$. Since $h^p \in F^p$, we get $[M : F^p] = p$, and $[F : M] = p^3/p = p^2$, because $[F : F^p] = p^3$ [Mat, Section 26].

*The values.* The element $a(X)$ has the value $0$, because $a$ is regular at $0$, $a(0) \ne 0$ and $\nu(X) > 0$. So $\nu(A(X)R) = 5pi + 2 > 5 = \nu(x)$, and $h = x\Theta_h$ with $\Theta_h = 1 + A(X)R/x$ and $\nu(\Theta_h - 1) = 5pi - 3 \ge 1$. This is the form of Lemma 11.24.1 with $m = 0$ and $n = 5$. Next $W = (yV)^p$ with $V = \theta A(X)/A(h^p)$. Here $A(X)/A(h^p) = (X/h^p)^ia(X)/a(h^p)$, $X/h^p = \Theta_h^{-p}$, and $a(X)/a(h^p) - 1$ has a value at least $\nu(X) = 5p$, because $a(T) = a(0) + Tb(T)$ with $b$ regular at $0$. Also $\nu(\theta - 1) \ge 2$. So $\nu(V - 1) \ge 1$, and $W = y^p\Theta_W$ with $\Theta_W = V^p$ and $\nu(\Theta_W - 1) = p\nu(V - 1) \ge p$.

*The uniformizer.* Write $X = h^p\eta_1$ with $\eta_1 = 1 - \lambda^ph^{p(pi - 1)}a(h^p)^pW$. Since $i \ge 1$, $p(pi - 1) \ge 0$, and $a(h^p)$ is a unit of $k[h, W]_{(h, W)}$, because $a(0) \ne 0$. So $\eta_1$ is a unit of $k[h, W]_{(h, W)}$, and so is
$$\frac{A(h^p)}{A(X)} = \frac{h^{pi}a(h^p)}{h^{pi}\eta_1^ia(h^p\eta_1)} = \frac{a(h^p)}{\eta_1^ia(h^p\eta_1)}.$$
Put $s = R^p$. Then $s = \lambda^pW(A(h^p)/A(X))^p = W\eta$ with $\eta = \lambda^p(A(h^p)/A(X))^p$, a unit of $k[h, W]_{(h, W)}$.

*The transversal.* The image $\lambda y\theta$ of $R$ is a uniformizer of $k[[y]]$, so $k((y)) = k((R))$, and the image of $g$ is a Laurent series $\sum_{j \ge -c}g_jR^j$ with $c \ge 0$. By the Frobenius map $g^p = \sum_jg_j^ps^j$. Put $\zeta = s^cg^p \in M$. Then $\zeta = \phi(s)$ with $\phi(S) = \sum_jg_j^pS^{j+c} \in k[[S]]$. Since $s \in k(h, W)$, we get $M = k(h, W, g^p) = k(h, W, \zeta)$, which has transcendence degree $3$.

So Lemma 11.24.1 applies with $q = p$, $m = 0$ and $n = 5$: level 1 if $p \ne 5$, and level 2 if $p = 5$, because then $q = 5 \mid n$. It gives a surface system for $M$, and Theorem 11.23.3 gives the statement.

Part 2. By the Frobenius map $h^p = X + X^{ip}Y^e$. Put $c = (ip - 1)/e$, $t = X/h^p$ and $W = Yt^c$. Then
$$W^eh^{p(ip-1)} = Y^e\Big(\frac{X}{h^p}\Big)^{ip-1}h^{p(ip-1)} = Y^eX^{ip-1} = \frac{h^p - X}{X} = t^{-1} - 1.$$
So $t = (1 + W^eh^{p(ip-1)})^{-1} \in k(h, W)$, $X = h^pt$ and $Y = Wt^{-c} = W(1 + W^eh^{p(ip-1)})^c$. Conversely $W \in k(h, X, Y)$. So $M = k(h, X, Y, Z) = k(h, W, Z) = k(h, W, \zeta)$ with $\zeta = Z/Y^N$. The index is $p^2$ as in part 1, because $\partial_xh = 1$. In $\hat K$, $h = x\Theta_h$ with $\Theta_h = 1 + x^{ip-1}y^e$ and $\nu(\Theta_h - 1) = 5(ip - 1) + 2e \ge 1$, and $t = \Theta_h^{-p}$, so $W = y^p\Theta_W$ with $\Theta_W = (\Theta_h^{-c})^p$ and $\nu(\Theta_W - 1) \ge p$. Put $s = Y = W\eta$ with $\eta = (1 + W^eh^{p(ip-1)})^c$. Since $e \ge 1$, $\eta$ is a unit of $k[h, W]_{(h, W)}$. Finally $\zeta = Z/Y^N = \psi^p = \phi(s)$ with $\phi(S) = \sum_j\psi_j^pS^j$, as in the proof of Corollary 11.23.8. Lemma 11.24.1 with $q = p$, $m = 0$ and $n = 5$ and Theorem 11.23.3 give the statement.

Part 3. Apply the proof of part 1 with $R = y$, $\lambda = 1$, $\theta = 1$ and $g = z$. It gives $W$ with $F^p(h) = k(h, W, Z)$ and $s = Y = W\eta$ with a unit $\eta$ of $k[h, W]_{(h, W)}$. So $M = F^p(h, z) = k(h, W, Z, z) = k(h, W, z)$. Write $y^N\psi = \sum_nc_ny^n$. By the hypothesis $c_n = 0$ for $p \nmid n$, so $z \mapsto \phi(Y)$ with $\phi(S) = \sum_jc_{pj}S^j \in k[[S]]$, and $z = \phi(s)$. Lemma 11.24.1 with $\zeta = z$ and Theorem 11.23.3 give the statement. For the index, $z \notin F^p(h)$, because $\partial_z$ kills $F^p$ and $h$ but $\partial_zz = 1$. So $[M : F^p] = p^2$, because $M = F^p(h)(z)$ and $z^p \in F^p$. Hence $[F : M] = p$. $\square$

Part 2 with $e = 1$ is part 1 with $A = T^i$ and $R = y$. Part 2 adds the exponents $e \ge 2$ that divide $ip - 1$, for which $R = y^e$ is not a uniformizer of $k[[y]]$. In part 1 the surface field is $L = k(h, W) = k(h, X)$, and for $h \in K$ it is $K^p(h)$, as in the introduction. Part 3 needs $p \mid N$ and $\psi \in k[[y^p]]$, because $\psi(0) = 1$. Since $k$ is perfect, $\psi \in k[[y^p]]$ means $\psi = \theta^p$ with $\theta \in k[[y]]$, and $\psi$ is transcendental over $K$ if and only if $\theta$ is. So the pairs of part 3 exist for each odd $p$.

**Corollary 11.24.3 (the field $F^p(x + x^py)$ and its neighbours).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$, and let $p$ be odd. Then the statement of Definition 11.6.1 holds for these fields:

1. $F^p(x + x^py)$, for each pair;
2. $F^p(x + x^{ip}y)$ for $i \ge 1$, and $F^p(x + x^py^e)$ for each $e \mid p - 1$, for example $F^p(x + x^py^2)$, for each pair;
3. $F^p(x + x^pz)$, for the pairs with $N = 1$;
4. $F^p(x + x^py, z)$, of index $p$, for the pairs with $p \mid N$ and $\psi \in k[[y^p]]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1 is Theorem 11.24.2, part 1, with $A = T$, $R = y$, $\lambda = 1$, $\theta = 1$ and $g = z$. Part 2 is Theorem 11.24.2, part 1 with $A = T^i$ and part 2 with $i = 1$. For part 3 let $N = 1$. Then $z \mapsto y\psi$ with $\psi(0) = 1$, so $R = z$ has $\lambda = 1$ and $\theta = \psi$, and $k(y, z) = k(z, y)$ with $g = y$. Theorem 11.24.2, part 1, with $A = T$ applies. Part 4 is Theorem 11.24.2, part 3, with $A = T$, because $\psi(0) = 1$ and $\psi \in k[[y^p]]$ with $p \mid N$ give $y^N\psi \in k[[y^p]]$. $\square$

So the test field $F^p(x + x^py)$ of Problem 11.23.12, part 3, is settled for odd $p$. The field $F^p(x + x^py, z)$ of the same part is settled only for the pairs of part 4.

### Worked example

**Example 11.24.4 (the field $F^3(x + x^3y)$ for $N = 1$).** Let $p = 3$, let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N = 1$ and $\psi$, let $h = x + x^3y$ and $M = F^3(h)$. So $[F : M] = 9$, $q = 3$, $m = 0$, $n = 5$, and level 1 of Lemma 11.24.1 applies, with $q_1 = 3$ and $e_1 = 1$.

1. *The generators.* We have $h^3 = X + X^3Y$. Put $W = (h^3 - X)/h^9 = YX^3/h^9$. Then $X = h^3 - Wh^9$ and $Y = Wh^9/X^3 = W(1 - Wh^6)^{-3}$. In $\hat K$, $h = x\Theta$ with $\Theta = 1 + x^2y$ and $\nu(\Theta - 1) = 12$, and $W = y^3\Theta^{-9}$. Take $a' = -1$ and $b' = 1$, so $a'n + 2qb' = 1$. Then $\sigma = W/h = u_1(1 + u_2)\Theta^{-10}$ and $\tau = W^5/h^6 - 1 = u_2^3 + (1 + u_2^3)(\Theta^{-51} - 1)$, where $\Theta^{-51} - 1 = (\Theta^{-17} - 1)^3$ has the value $36$. So $\nu(\sigma) = 1$ and $\nu(\tau) = 3/2$.
2. *The back substitution.* We have $h = \sigma^5/(1 + \tau)$, $W = \sigma^6/(1 + \tau)$ and $Wh^6 = \sigma^{36}(1 + \tau)^{-7}$. So $s = Y = \sigma^6\varepsilon$ with
$$\varepsilon = \frac{(1 + \tau)^{20}}{((1 + \tau)^7 - \sigma^{36})^3},$$
a unit of $P_{1, 0} = k[\sigma, \tau]_{(\sigma, \tau)}$. So $r = 6$, $j_0 = 1$ and $\nu(s) = 6 = r2^{1 - j_0}$.
3. *The transversal and the chart.* The transversal is $\zeta = Z/Y = \psi^3 = \phi(Y)$ with $\phi(S) = \sum_i\psi_i^3S^i$, and $M = k(h, W, \zeta) = k(h, W, Z)$. Let $A = k[h, W, Z]$, a polynomial ring and an affine model of $M$ with center at the origin, since $\nu(h) = 5$, $\nu(W) = 6$ and $\nu(Z) = 6$. Take $J = 1$, $u = \sigma$, $v = \tau$ and $t = \zeta_d$. The model $A_1 = k[u, v, t][1/((1 + v)((1 + v)^7 - u^{36}))]$ contains $A$, because
$$h = \frac{u^5}{1 + v}, \qquad W = \frac{u^6}{1 + v}, \qquad Z = s(\phi_{\le d}(s) + t), \qquad s = u^6\frac{(1 + v)^{20}}{((1 + v)^7 - u^{36})^3}.$$
Let $T = k[u, v, t]_{(u, v, t)}$ be its local ring at the origin.
4. *An element with $D_\zeta f \ne 0$.* Let $f = Z$ and $G = \phi_{\le d}$, so $f = s(G(s) + t)$ with $G(0) = 1$. Then $D_\zeta f = Y = s \ne 0$, so $f \notin M^3$. Write $s = u^6\varepsilon$. Since $p = 3$, $\partial_u(u^6) = 0$, so $\partial_us = u^6\partial_u\varepsilon$ and $\partial_vs = u^6\partial_v\varepsilon$. So $\partial_uf = \partial_us\,(G(s) + sG'(s) + t)$ and $\partial_vf$ lie in $u^6T$, and $\partial_tf = s = u^6\varepsilon$ with $\varepsilon \in T^\times$. So $J_{\{u\}}(f) = (u\partial_uf, \partial_vf, \partial_tf)T = u^6T$, and the chart $A_1$ gives the statement for $f$ with no division of $t$.
5. *An element with $D_\zeta f = 0$.* Let $f = X$. The only cube root of $X$ in $F$ is $x$, and $x \notin M$, because the derivation $\partial_y - X\partial_x$ of $F$ kills $M$ but not $x$. So $f \notin M^3$. On the chart, $f = h^3 - Wh^9 = u^{15}(1 + v)^{-3} - u^{51}(1 + v)^{-10}$. Since $3 \mid 15$ and $3 \mid 51$, $\partial_uf = 0$. Since $-3 \equiv 0$ and $10 \equiv 1$ modulo $3$, $\partial_vf = u^{51}(1 + v)^{-11}$. Also $\partial_tf = 0$. So $J_{\{u\}}(f) = u^{51}T$, a monomial ideal, while $\nu(f) = 15$.

This statement is not in Lean.

The element $x$ does not lie on the new surface: the surface field is $k(h, W) = K^3(h)$, which does not contain $x$. So $f = X$ is not a cube in $M$, and its log Jacobian ideal on the chart is generated by $u^{51}$, an element of a much larger value than $f$. The element $Z$ behaves as in Example 11.23.11.

### Where the three routes stop

**Proposition 11.24.5 (where the routes stop).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$.

1. (Rationality) If a field $M$ has a surface system, then $M$ is purely transcendental over $k$. For $h \in K \setminus K^p$, $F^p(h) = L(\zeta)$ with $L = K^p(h)$, $[K : L] = p$, and $\zeta = Z/Y^N$ transcendental over $L$.
2. (The tower) Let $h = x + x^py$, $M = F^p(h)$ and $M_0 = k(h, Y, Z)$. Then $M = M_0(X)$, $[M : M_0] = p$, and $X$ is a root of the separable polynomial $f_0(T) = YT^p + T - h^p$. It is the only root $T$ of $f_0$ in $\hat K$ with $\nu(T - h^p) > 0$.
3. (The field $F^p(x + x^pz)$) Let $h = x + x^pz$, $M = F^p(h)$ and $L_0 = k(h, X)$. Then $Z \in L_0$, $M = L_0(Y)$, and in $\hat K$ we have $L_0 \cap k((y)) = k(Z)$. If $N \ge 2$, then $\phi(s) \ne Y$ for each $s \in L_0 \cap k((y))$ with $\nu(s) > 0$ and each $\phi \in k[[S]]$.
4. (The field $F^p(x + x^py, z)$) Let $h = x + x^py$, $W = (h^p - X)/h^{p^2}$ and $L = k(h, W)$. Then $Y \in L$, $F^p(h, z) = L(z)$, and in $\hat K$ we have $L \cap k((y)) = k(Y)$. If $z = \phi(s)$ for some $s \in L \cap k((y))$ with $\nu(s) > 0$ and some $\phi \in k[[S]]$, then $y^N\psi \in k[[y^p]]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 1 is elementary. Section 11.25 uses part 2: Lemma 11.25.1 shows that $M$ lies in the henselization of $M_0$, Example 11.25.10 shows that $X$ lies in the étale chart over $k[h, Y, Z]_{(h, Y, Z)}$, and Theorem 11.25.5 carries the statement from $M_0$ to $M$ under the hypothesis (BD), which is not proved.

*Proof.* Part 1. By Definition 11.23.1, $M = k(\sigma, \tau, \zeta)$, where $\sigma, \tau$ are algebraically independent and $\zeta$ is transcendental over $k(\sigma, \tau)$. So $\sigma, \tau, \zeta$ are algebraically independent and $M$ is purely transcendental. For $h \in K \setminus K^p$, $F^p(h) = k(X, Y, h)(Z) = L(Z) = L(\zeta)$, and $Z$ is transcendental over $L \subseteq K$. Also $[L : K^p] = p$, because $h \notin K^p$ and $h^p \in K^p$, so $[K : L] = p^2/p = p$.

Part 2. The relation $h^p = X + X^pY$ gives $f_0(X) = 0$, and the discussion after Problem 11.23.12 shows that $f_0$ is irreducible over $M_0$, that $h, Y, Z$ are algebraically independent, and that $[M : M_0] = p$. The derivative of $f_0$ is $pYT^{p-1} + 1 = 1$, so $f_0$ is separable. We have $\nu(X - h^p) = \nu(X^pY) > 0$. If $T_1, T_2 \in \hat K$ are roots with $\nu(T_i - h^p) > 0$, then $d = T_1 - T_2$ has $\nu(d) > 0$ and $0 = f_0(T_1) - f_0(T_2) = d(1 + Yd^{p-1})$. Since $\nu(Yd^{p-1}) > 0$, the second factor is not $0$, so $d = 0$.

Part 3. The relation $h^p = X + X^pZ$ gives $Z = (h^p - X)/X^p \in L_0$, so $M = k(h, X, Y, Z) = L_0(Y)$. First, $x$ is transcendental over $k((y))$ in $\hat K$. Otherwise $k((y))(x)$ is a finite extension of $k((y))$, and its value group contains the value group $2\mathbb{Z}$ of $k((y))$ with a finite index. But $k((y))(x)$ contains $K$, whose value group is $\mathbb{Z}[1/2]$. Next, $k(z)(x) \cap k((y)) = k(z)$. Indeed, let $w = P(x)/Q(x)$ with $P, Q \in k(z)[x]$ and $Q \ne 0$, and assume $w \in k((y))$. Then $P(x) - wQ(x) = 0$ is a polynomial relation for $x$ over $k((y))$, so each coefficient vanishes, $P_j = wQ_j$ for each $j$, and $w = P_j/Q_j \in k(z)$ for a $j$ with $Q_j \ne 0$. Since $L_0 \subseteq k(x, z)$, we get $L_0 \cap k((y)) \subseteq L_0 \cap k(z)$. The derivation $X\partial_x - \partial_z$ of $F$ kills $F^p$ and $h$, so it kills $M$, but it does not kill $z$. So $z \notin M$, and $k(Z) \subseteq L_0 \cap k(z) \subsetneq k(z)$. Since $[k(z) : k(Z)] = p$ is prime, $L_0 \cap k(z) = k(Z)$, and so $L_0 \cap k((y)) = k(Z)$. Now let $s \in k(Z)$ with $\nu(s) > 0$. The order $\operatorname{ord}_y(Z) = pN$, so $\operatorname{ord}_y(s)$ is a positive multiple of $pN$, and each nonzero $\phi(s)$ has an order that is a multiple of $pN$. But $\operatorname{ord}_y(Y) = p$, and $pN \nmid p$ for $N \ge 2$. So $\phi(s) \ne Y$.

Part 4. The formula $W = YX^p/h^{p^2}$ and $X = h^p - Wh^{p^2}$ give $X \in L$ and $Y = Wh^{p^2}/X^p \in L$, so $F^p(h, z) = k(h, X, Y, Z, z) = L(z)$. As in part 3, $L \cap k((y)) \subseteq k(x, y) \cap k((y)) = k(y)$, with $k(x)$ in place of $k(z)(x)$ and $k(y)$ in place of $k(z)$. The derivation $\partial_y - X\partial_x$ kills $F^p$, $h$ and $z$, so it kills $F^p(h, z) \supseteq L$, but not $y$. So $y \notin L$, and $L \cap k(y) = k(Y)$, because $[k(y) : k(Y)] = p$ and $Y \in L$. Now let $s \in k(Y)$ with $\nu(s) > 0$. Then $s \in Yk[[Y]]$, so $\phi(s) \in k[[Y]] = k[[y^p]]$, and $z = \phi(s)$ gives $y^N\psi \in k[[y^p]]$. $\square$

We read the four parts as follows.

Route (a), the surface system, needs a purely transcendental $M$ by part 1. For $h \in K$ the field $F^p(h)$ is $L(\zeta)$ with $L = K^p(h)$, and by the map $a \mapsto a^{1/p}$ the field $L$ is isomorphic to $K(h^{1/p})$, the function field of the surface $w^p = h(x, y)$. The field $L$ lies between $K^p$ and $K$, so this surface is unirational. In characteristic $p$ a unirational surface need not be rational. So we expect that $F^p(h)$ is not purely transcendental over $k$ for some $h$. This handbook does not prove it either way, and it cites no source for it. If $F^p(h)$ is not purely transcendental for some $h$, then no surface system exists for it, and route (a) cannot reach it. In that case route (a) alone cannot give $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$, not even at the level $q = p$, for any pair.

Route (b), the tower, starts from the field $M_0 = k(h, Y, Z)$, which has a surface system by Lemma 11.23.4. By part 2, $M$ is a separable extension of degree $p$ of $M_0$, generated by a simple root that Hensel's lemma gives. So $X$ lies in the henselization of $(M_0, \nu|_{M_0})$ in $\hat K$, because $\nu$ has rank one [Kuh-book], and $M$ and $M_0$ have the same henselization. A chart of $M_0$ does not contain $X$, and a model of $M$ needs new charts. Theorem 11.25.5 carries the statement of Definition 11.6.1 from $M_0$ to each finite separable extension inside its henselization, on the étale charts of Lemma 11.25.2, but only under the bounded depth hypothesis (BD) of Definition 11.25.3 for $M_0$. This hypothesis is not proved for $M_0 = k(h, Y, Z)$ (Problem 11.25.12). So route (b) gives no field. Route (a) succeeds for $F^p(x + x^py)$ because it does not use $M_0$: it changes the surface from $k(h, Y)$ to $k(h, W)$.

Route (c) asks for a normal form of $h$. The moves $h \mapsto ah + b$ with $a, b \in F^p$ and $a \ne 0$ keep $F^p(h)$, and so does each replacement of $h$ by an element of $F^p[h] \setminus F^p$. Write $h = \sum_{j < p}x^jG_j$ with $G_j \in k(X, y, z)$. The fields of Corollary 11.23.8 have the normal form $j \le 1$ with $G_1, G_0 \in k(y, z)$, and those of Theorem 11.24.2 have $G_1 = 1$ and $G_0 = A(X)R$ or $G_0 = X^iy^e$. The moves divide out $G_1$ when $G_1 \in F^p$, for example $G_1 = 1 + X$. We do not know moves that bring the general form $xG_1 + G_0$ with $G_1, G_0 \in k(X, y, z)$ to one of these forms, and we do not claim that no such moves exist. Part 3 shows an obstruction for the natural surface $k(h, X)$ already for the simplest such $G_0 = Xz$ when $N \ge 2$: the curve element $Y$ is not a series in an element of the surface that lies in $k((y))$, because the surface meets $k((y))$ only in $k(Z)$. Definition 11.23.1 does not ask that the uniformizer $s$ lies in $k((y))$, and it allows another transversal generator than $Y$. So part 3 does not exclude a surface system with the surface $k(h, X)$. So route (c) gives no field beyond those of Theorem 11.24.2. For $N = 1$ the field $F^p(x + x^pz)$ is in Corollary 11.24.3, part 3, because $z$ is then a uniformizer of $k[[y]]$.

For the fields of index $p$, part 4 shows the conflict for $F^p(x + x^py, z)$. The surface $k(h, W)$ needs the twisted element $W$ to absorb $X$, and then it meets $k((y))$ only in $k(Y)$. So the transversal generator $z$ is a series in an element of the surface that lies in $k((y))$ only if $y^N\psi \in k[[y^p]]$, the case of Theorem 11.24.2, part 3. As for part 3, this does not exclude a surface system with another uniformizer or another transversal generator. We do not know a surface system for $F^p(x + x^py, z)$ when $y^N\psi \notin k[[y^p]]$.

### The open questions

**Problem 11.24.6 (the one-generator fields that stay open).** Let $(F, \nu)$ be a pair of Proposition 11.19.11 and let $p$ be odd.

1. Prove the statement of Definition 11.6.1 for $F^p(x + x^pz)$ when $N \ge 2$, and more generally for $F^p(x + A(X)R)$ with $A$ as in Theorem 11.24.2 and $R \mapsto \lambda y^e\theta$ with $e \ge 2$, outside part 2 of that theorem.
2. Prove it for $F^p(xG_1 + G_0)$ with $G_1, G_0 \in k(X, y, z)$ and $G_1 \ne 0$ outside Corollary 11.23.8 and Theorem 11.24.2, for example $F^p(x + x^py + x^{2p}z)$, for the generators $h$ of $x$-degree at least $2$ outside the remark after Problem 11.23.12, and for the generators in $k(X, y, z)$, for example $F^p(y + x^pz)$.
3. Prove it for the fields $F^p(h_1, h_2)$ of index $p$ that Sections 11.20, 11.21 and 11.23 and Theorem 11.24.2, part 3, do not reach, for example $F^p(x + x^py, z)$ when $y^N\psi \notin k[[y^p]]$.
4. Decide whether $F^p(h)$ is purely transcendental over $k$ for each $h \in F \setminus F^p$. A negative answer for some $h$ shows that no surface system exists for $F^p(h)$ (Proposition 11.24.5, part 1). We expect a negative answer for some $h$ (the discussion after Proposition 11.24.5).

This statement is not in Lean.

Status: open in this handbook. Theorem 11.24.2 and Corollary 11.24.3 prove the cases that they state. The statement $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ at the level $q = p$ asks for all the fields $M$ with $F^p \subseteq M \subseteq F$, so it needs parts 1, 2 and 3. So $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ is not proved, not even at the level $q = p$, for any pair. If part 4 has a negative answer, then surface systems alone cannot prove it. Corollary 11.25.11 reduces the field $F^p(x + x^pz)$ of part 1 and the field $F^p(x + x^py + x^{2p}z)$ of part 2 to the bounded depth hypothesis (BD) for $M_0 = k(h, Y, Z)$, which has a surface system. Theorem 11.26.3 proves this hypothesis, and Corollary 11.26.5 proves the statement for these two fields and for the fields $F^p(x + G)$ with $G \in k[X, y, z]_{(X, y, z)}$ and $\nu(G) \ge 6$. The other fields of parts 1, 2 and 3 stay open (Problem 11.26.7). By Lemma 11.20.2 it would give local uniformization of $\nu$ [Tem13], but local uniformization of $\nu$ is already known (Corollary 11.20.7, part 1, [CP08], [CP09]). So a solution would be a further test of the method, and not a new case of local uniformization or of Target T7.

### Exercises

1. Let $h = x + x^py$ and $y' = yX/h^p$. Show that $K = k(h, y')$, that $x = h - h^py'$, that $W = (h^p - X)/h^{p^2}$ equals $y'^p$, and that $k(h, W) = K^p(h)$. Show that $y' = y\Theta^{-p}$ in $\hat K$ with $\Theta = 1 + x^{p-1}y$.
2. Let $p = 3$ and $h = x + x^3y^2$, so $i = 1$, $e = 2$ and $c = 1$ in Theorem 11.24.2, part 2. Show that $W = XY/h^3$, that $X/h^3 = 1/(1 + W^2h^6)$ and $Y = W(1 + W^2h^6)$, and that with $\sigma = W/h$ and $\tau = W^5/h^6 - 1$ we have $h = \sigma^5/(1 + \tau)$, $W = \sigma^6/(1 + \tau)$, $\nu(\sigma) = 1$, $\nu(\tau) = 3/2$ and $Y = \sigma^6(1 + \tau)^{-1}(1 + \sigma^{42}(1 + \tau)^{-8})$.
3. Let $p = 5$ and $h = x + x^5y$, where $5 \mid n = 5$ forces level 2 of Lemma 11.24.1. Take $n' = 1$, $\alpha = 1$, $\beta = 0$, so $\kappa = 2$. Show that $\sigma = W/h^2 - 1$ has $\nu(\sigma) = 1/2$, that $\mu = h(1 + \sigma)^{-2} = u_1^5\Theta^{55}$ with $\Theta = 1 + x^4y$, that $W = \sigma^{20}(1 + \tau)^2(1 + \sigma)^5$ and $h = \sigma^{10}(1 + \tau)(1 + \sigma)^2$, and that $Y = W(1 - Wh^{20})^{-5}$.
4. Let $h = x + x^pz$ and $M = F^p(h)$. Show that $Z = (h^p - X)/X^p$, that the derivation $X\partial_x - \partial_z$ kills $M$, that $z \notin M$, and that $M \cap k(z) = k(Z)$.
5. Let $h = x + x^py$. Show that $f_0(T) = YT^p + T - h^p$ has the derivative $1$, that $\nu(X - h^p) = 5p^2 + 2p$, and that two roots $T_1, T_2$ of $f_0$ in $\hat K$ with $\nu(T_i - h^p) > 0$ are equal.

### What this section does not prove

- It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ or $\mathrm{MJ}(F, \nu)$ for any pair of $\mathcal{C}(3, k)$ with $s \ge 1$ and a value group that is not finitely generated, not even $\mathrm{MJ}_{\mathrm{ins}}$ at the level $q = p$. It proves the statement of Definition 11.6.1 for the fields of Theorem 11.24.2 and Corollary 11.24.3 only.
- It does not prove the statement for $F^p(x + x^pz)$ with $N \ge 2$, for the general generator $xG_1 + G_0$, for the generators of $x$-degree at least $2$ or $0$ outside the known cases, or for the fields of index $p$ that Sections 11.20, 11.21 and 11.23 and Theorem 11.24.2, part 3, do not reach, for example $F^p(x + x^py, z)$ for most pairs (Problem 11.24.6). Corollary 11.26.5 later proves the statement for $F^p(x + x^pz)$ with $N \ge 2$ and for some generators $xG_1 + G_0$ with $G_1 = 1$.
- It does not show that the open fields have no surface system. Proposition 11.24.5, parts 3 and 4, shows only that, with the natural surfaces $k(h, X)$ and $k(h, W)$, the elements $Y$ and $z$ are not series in an element of the surface that lies in $k((y))$. It does not decide whether each $F^p(h)$ is purely transcendental over $k$.
- It does not carry the statement of Definition 11.6.1 along a finite separable extension, so the tower of Proposition 11.24.5, part 2, gives no field. Section 11.25 carries it under the hypothesis (BD) (Theorem 11.25.5), and Section 11.26 proves (BD) for $M_0 = k(h, Y, Z)$ (Theorem 11.26.3, Corollary 11.26.5).
- It treats only odd $p$. For $p = 2$ Lemma 11.24.1 does not apply, because Definition 11.23.1 needs an odd $q_1$.
- So Lemma 11.20.2 and Proposition 11.6.2 give nothing new for these pairs, and this section gives no new case of local uniformization or of Target T7. Local uniformization for the pairs is elementary (Corollary 11.20.7, part 1), and for $n = 3$ it is known [CP08], [CP09].
- It does not prove Theorem 11.23.3, Lemma 11.23.2 or the results of Sections 11.18 to 11.21 that they use. It uses them.

### Status

- Lemma 11.24.1, Theorem 11.24.2, Corollary 11.24.3 and Proposition 11.24.5 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof. Part 1 of Proposition 11.24.5 is elementary.
- Theorem 11.24.2 rests on Theorem 11.23.3 and through it on Theorem 11.21.9, Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6 and Theorem 11.11.9, which are results of this project.
- The identities of Lemma 11.24.1 and Theorem 11.24.2, the back substitutions, the value bounds of Lemma 11.24.1 with a unit $\Theta_W$ that is not a $q$-th power, the computations of Example 11.24.4 and the identities of Exercises 1 to 5 were checked by a computer. The identities were evaluated at random points of $\mathbb{F}_{p^9}$ for $p \in \{3, 5, 7, 11\}$, the value bounds with truncated power series in $u_2, u_3$ over $\mathbb{F}_p$, and the derivatives of Example 11.24.4 over $\mathbb{F}_3$. This check is part of this project. It is not an outside referee.
- Problem 11.24.6 is open in this handbook. Corollary 11.25.11 reduces two of its fields to the hypothesis (BD) of Problem 11.25.12, and Corollary 11.26.5 proves the statement for these two fields and for the other fields $F^p(x + G)$ that it states. The other fields of the problem stay open (Problem 11.26.7).
- Nothing in this section is in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26, the equality $[F : F^p] = p^3$, in Theorem 11.24.2.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through the quadratic sequence of the surface in Lemma 11.23.2, which Theorem 11.23.3 uses.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through Proposition 11.19.11, the completion $\hat K$ and the series $\psi$. Mentioned: the henselization of a valued field of rank one inside its completion, in the discussion of route (b).
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Mentioned: through Lemma 11.20.2, in Problem 11.24.6.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, in the introduction, Problem 11.24.6 and the list of what the section does not prove.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned: as for [CP08].
- The twisted curve element $W = (h^p - X)/h^{p^2}$ is the device of this section. It replaces the curve element $Y$ of Section 11.23 by an element of $M$ that absorbs the generator $X$ and stays a $p$-th power of $y$ times a unit close to $1$. We do not cite a source for it, and we do not claim that the idea is new.
