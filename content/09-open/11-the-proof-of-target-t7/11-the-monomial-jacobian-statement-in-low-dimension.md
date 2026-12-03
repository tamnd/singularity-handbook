---
title: The monomial Jacobian statement in low dimension
nodes: []
sources: [Abh56, Abh56s, Spi90, Tem13, CP08, CP09, CJS20, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement in low dimension

Section 11.6 states the monomial Jacobian statement $\mathrm{MJ}(n, k)$ and proves it for $n = 1$. This section proves $\mathrm{MJ}(2, k)$. We follow the valuation through its sequence of quadratic transforms, as in the proof of the theorem of Abhyankar (Volume 5, Theorem 1.2.6). On each ring we choose a divisor by a fixed rule, and we compute how the log Jacobian ideal changes. To the ideal we attach a nonnegative integer, the residual colength: we divide the ideal by the greatest common divisor of its elements and take the length of the quotient. This integer does not go up. It stays the same only at special steps where the divisor has one component. An infinite chain of such steps is impossible, because two derivations of the coordinates commute. So the ideal becomes principal, and then a monomial. We then show what carries over to dimension $n$: the rule for the blow-up of a point holds in each dimension, and $\mathrm{MJ}$ reduces to two statements. The proof breaks at three places in dimension 3, and we state the missing part as a problem. $\mathrm{MJ}(2, k)$ gives local uniformization and Target T7 for $n = 2$, but these conclusions are already known (Theorem 11.7.3). The new content is the statement $\mathrm{MJ}(2, k)$ and its proof.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2 and the statement $\mathrm{MJ}$ of Definition 11.6.1. A *monomial in $D$* is a product of powers of the elements of a normal crossings divisor $D$. We use Volume 5, Sections 1.1 and 1.2: the quadratic transform (Definition 1.1.2), the strict transform $f'$ of an element $f$ with $f = x^{\operatorname{ord}(f)}f'$ (Definition 1.1.4), and the intersection number $i_R(f, g) = \lambda_R(R/(f, g))$ (Definition 1.2.1). A regular local ring is a unique factorization domain [Mat, Theorem 20.3]. For a regular local ring $R$ of dimension 2 we write $\operatorname{ord}(f)$ for the order of $f$ and use the initial form of $f$ in $\operatorname{gr}_\mathfrak{m}(R) = k[X, Y]$, as in Volume 5, Section 1.1.

Let $(M, \nu) \in \mathcal{C}(2, k)$, with value group $\Gamma$ and valuation ring $\mathcal{O} = \mathcal{O}_\nu \cap M$. Let $A \subseteq \mathcal{O}$ be an affine model of $M/k$ whose local ring $R_0$ at the center of $\nu$ is regular. For a regular local ring $R$ that is essentially of finite type over $k$ and has the residue field $k$, Lemma 11.4.1 applies with $\tau = 0$: a regular system of parameters is a family of coordinates, and the derivations $\partial$ of this family are a basis of $\operatorname{Der}_k(R)$.

### The quadratic sequence with divisors

**Lemma 11.11.1 (the quadratic sequence along $\nu$).** Let $(R_j)_{j \ge 0}$ be the quadratic sequence of $R_0$ along $\nu$ (Volume 5, Section 1.2).

1. Each $R_j$ is a regular local ring of dimension 2 with residue field $k$, and $\nu$ dominates it. The sequence does not stop.
2. Let $x, y$ be the regular system of parameters of $R_j$ in Definition 1.1.2, with $\nu(x) \le \nu(y)$, and let $B = R_j[y/x]$. Then case 2 of Volume 5, Proposition 1.1.3, holds with $h = Y - c$, where $c \in k$ is the residue of $y/x$. We have $c = 0$ if and only if $\nu(y) > \nu(x)$. The elements $x$ and $z = y/x - c$ are a regular system of parameters of $R_{j+1}$.
3. Each $R_j$ is the local ring at the center of $\nu$ of an affine model $A_j$ of $M/k$ with $A = A_0 \subseteq A_1 \subseteq \dots \subseteq \mathcal{O}$.
4. $\mathcal{O} = \bigcup_jR_j$.

This statement is not in Lean.

Status: classical. It collects Volume 5, Proposition 1.1.3, Theorem 1.2.6 and the proof of Corollary 1.2.7, for the pairs of $\mathcal{C}(2, k)$. We give the proof.

*Proof.* The ring $R_0$ is a local domain, essentially of finite type over $k$, with fraction field $M$, and $\nu$ dominates it. By Proposition 11.2.5, part 4, applied to the pair $(M, \nu)$, its residue field is $k$ and $\dim R_0 = 2$. Let $R_j$ be regular of dimension 2 with residue field $k$, and let $\mathfrak{n}$ be the center of $\nu$ on $B$. In case 1 of Proposition 1.1.3 we get $R_{j+1} = \mathcal{O}$ with the residue field $k(Y)$. This is impossible, because the residue field of $\nu$ is $k$. So case 2 holds, and $R_{j+1}$ is regular of dimension 2. Its residue field $B/\mathfrak{n}$ contains $k$ and lies in $\mathcal{O}/\mathfrak{m}_\nu = k$, so it is $k$. The image of $y/x$ in $B/\mathfrak{n}$ is its residue $c$. So the monic irreducible polynomial $h$ of Proposition 1.1.3 is $Y - c$, and we can take $\tilde{h} = y/x - c = z$. Then $x, z$ is a regular system of parameters of $R_{j+1}$ by Proposition 1.1.3. The residue $c$ is $0$ if and only if $y/x \in \mathfrak{m}_\nu$, that is, $\nu(y) > \nu(x)$. This proves parts 1 and 2 by induction. Part 3 is the induction in the proof of Volume 5, Corollary 1.2.7, with $A_{j+1} = A_j[w'/w]$, where $w, w'$ is a regular system of parameters of $R_j$ in $A_j$ with $\nu(w) \le \nu(w')$. Such a system exists after multiplication by units of $R_j$. By the remark after Volume 5, Definition 1.1.2, the ring $R_{j+1}$ does not depend on this choice. So the parameters of Definition 11.11.2 below need not lie in $A_j$. Part 4 is Volume 5, Theorem 1.2.6, for the valuation $\nu$ of $M$ and the ring $R_0$. $\square$

So $R_{j+1}$ is the local ring at the center of $\nu$ of the blow-up of the closed point of $\operatorname{Spec}R_j$. We now fix the parameters and a divisor on each $R_j$.

**Definition 11.11.2 (the sequence with divisors).** Let $D_0$ be a normal crossings divisor of $R_0$. We define $x_j, y_j, c_j, z_j$ and $D_{j+1}$ by induction on $j$.

1. *Start.* Choose a regular system of parameters $x_0, y_0$ of $R_0$ that contains $D_0$, with $\nu(x_0) \le \nu(y_0)$. If $D_0 = \{w\}$ and $\nu(w) = \nu(\mathfrak{m}_0)$, where $\nu(\mathfrak{m}_0)$ is the least value on the maximal ideal $\mathfrak{m}_0$ of $R_0$, we take $x_0 = w$.
2. *Step.* Let $c_j \in k$ be the residue of $y_j/x_j$, and let $z_j = y_j/x_j - c_j$. By Lemma 11.11.1, part 2, $x_j, z_j$ is a regular system of parameters of $R_{j+1}$.
3. *Divisor.* $D_{j+1} = \{x_j, z_j\}$ if $c_j = 0$ and $y_j \in D_j$. Otherwise $D_{j+1} = \{x_j\}$.
4. *Next parameters.* $(x_{j+1}, y_{j+1}) = (x_j, z_j)$ if $\nu(x_j) \le \nu(z_j)$, and $(x_{j+1}, y_{j+1}) = (z_j, x_j)$ otherwise.

This statement is not in Lean.

Such a choice exists in part 1. Let $D_0 \subseteq \{w, w'\}$ for a regular system of parameters $w, w'$. Then $\nu(\mathfrak{m}_0) = \min(\nu(w), \nu(w'))$. We order $w, w'$ by their values, and if $D_0 = \{w\}$ with $\nu(w) = \nu(\mathfrak{m}_0)$, we put $w$ first. In each step $D_{j+1}$ is a subset of the regular system of parameters $x_{j+1}, y_{j+1}$. So it is a normal crossings divisor of $R_{j+1}$, and the parameters $x_j, y_j$ are the parameters of Lemma 11.11.1, part 2. The sequence has the following property.

(P) If $D_j = \{y_j\}$, then $\nu(x_j) < \nu(y_j)$. So $c_j = 0$, and $D_{j+1} = \{x_j, z_j\}$ has two elements.

For $j = 0$ this holds by the rule of part 1. For $j \ge 1$, the set $D_j$ contains $x_{j-1}$. If $D_j = \{y_j\}$, then $y_j = x_{j-1}$, so part 4 exchanged the parameters, and $\nu(x_j) = \nu(z_{j-1}) < \nu(x_{j-1}) = \nu(y_j)$. Then $c_j = 0$ by Lemma 11.11.1, part 2, and $y_j \in D_j$, so part 3 gives two elements.

### One quadratic transform

In this subsection and in the next we fix $j$ and write $R = R_j$, $R_1 = R_{j+1}$, $x = x_j$, $y = y_j$, $c = c_j$, $z = z_j$, $D = D_j$, $D_1 = D_{j+1}$ and $y_1 = y/x = z + c$. Let $\partial_x, \partial_y$ be the derivations of $R$ for the coordinates $x, y$, and let $\partial'_x, \partial'_z$ be the derivations of $R_1$ for the coordinates $x, z$ (Lemma 11.4.1, part 2). For $f \in R$ we put
$$\delta_x = \begin{cases} x\partial_x & \text{if } x \in D, \\ \partial_x & \text{if } x \notin D, \end{cases} \qquad e_x = \begin{cases} 0 & \text{if } x \in D, \\ 1 & \text{if } x \notin D, \end{cases}$$
and we define $\delta_y$ and $e_y$ in the same way. Let $\phi = \delta_xf$ and $\psi = \delta_yf$. On $R_1$ let $\delta'_x = x\partial'_x$, since $x \in D_1$, and let $\delta'_z = z\partial'_z$ if $z \in D_1$ and $\delta'_z = \partial'_z$ otherwise.

**Lemma 11.11.3 (one quadratic transform).** Let $f \in R$.

1. $J_D(f) = (\phi, \psi)R$, and $x\partial_xf = x^{e_x}\phi$, $y\partial_yf = y^{e_y}\psi$.
2. $\delta'_xf = x^{e_x}\phi + y^{e_y}\psi$ and $\delta'_zf = u\,x^{e_y}\psi$, where $u = y_1^{-1}$ if $y \in D$ and $c \ne 0$, and $u = 1$ otherwise. The element $u$ is a unit of $R_1$, and
$$J_{D_1}(f) = (x^{e_x}\phi,\ x^{e_y}\psi)R_1.$$
3. $J_D(f)R_1 \supseteq J_{D_1}(f) \supseteq x\,J_D(f)R_1$.
4. If $h \in R$ is a unit times a monomial in $D$, then $h$ is a unit of $R_1$ times a monomial in $D_1$.
5. If $J_D(f) = gR$, then $J_{D_1}(f) = g\,x^\varepsilon R_1$ with $\varepsilon \in \{0, 1\}$. If $J_D(f)$ is generated by a monomial in $D$, then $J_{D_1}(f)$ is generated by a monomial in $D_1$.

This statement is not in Lean.

Status: proved in this handbook. It refines Volume 5, Corollary 4.4.19, for one quadratic transform. We do not claim that it is new.

*Proof.* Part 1 is Lemma 11.4.3, part 2, and the definition of $e_x$ and $e_y$.

Part 2. In $R_1$ we have $y = x(z + c)$ with $c \in k$, so $dy = y_1\,dx + x\,dz$ in $\Omega_{R_1/k}$. For $f \in R$ the formula of Lemma 11.4.1, part 2, gives in $\Omega_{R_1/k}$
$$df = \partial_xf\,dx + \partial_yf\,dy = (\partial_xf + y_1\partial_yf)\,dx + x\,\partial_yf\,dz.$$
The same formula for $R_1$ gives $df = \partial'_xf\,dx + \partial'_zf\,dz$. By Lemma 11.4.1, part 1, $dx$ and $dz$ are a basis of $\Omega_{R_1/k}$. So $\partial'_xf = \partial_xf + y_1\partial_yf$ and $\partial'_zf = x\,\partial_yf$. Thus $\delta'_xf = x\partial_xf + y\partial_yf = x^{e_x}\phi + y^{e_y}\psi$ by part 1. For $\delta'_zf$ there are three cases. If $y \notin D$, then $z \notin D_1$, $\psi = \partial_yf$ and $e_y = 1$, so $\delta'_zf = x\psi$. If $y \in D$ and $c = 0$, then $z = y_1 \in D_1$, $\psi = y\partial_yf$ and $e_y = 0$, so $\delta'_zf = y_1x\,\partial_yf = \psi$. If $y \in D$ and $c \ne 0$, then $z \notin D_1$ and $\delta'_zf = x\,\partial_yf = y_1^{-1}\psi$. Here $y_1 = z + c$ is a unit of $R_1$, because $z \in \mathfrak{m}_{R_1}$ and $c \ne 0$. By Lemma 11.4.3, part 2, $J_{D_1}(f) = (\delta'_xf, \delta'_zf)R_1$. Since $y^{e_y}\psi = y_1^{e_y}x^{e_y}\psi$ lies in the ideal generated by $u\,x^{e_y}\psi$, this ideal is $(x^{e_x}\phi, x^{e_y}\psi)R_1$.

Part 3 follows from part 2, because $e_x, e_y \in \{0, 1\}$.

Part 4. Let $h = w\,x^ay^b$ with a unit $w$ of $R$, where $a = 0$ if $x \notin D$ and $b = 0$ if $y \notin D$. Then $h = w\,x^{a+b}y_1^b$. The element $x$ lies in $D_1$. If $b > 0$, then $y \in D$. If also $c = 0$, then $y_1 = z \in D_1$. If $c \ne 0$, then $y_1$ is a unit of $R_1$.

Part 5. Let $J_D(f) = gR$. If $g = 0$, both sides are 0. Otherwise $\phi = ga$ and $\psi = gb$ with $(a, b)R = R$, so $a$ or $b$ is a unit of $R$. By part 2, $J_{D_1}(f) = g\,(x^{e_x}a, x^{e_y}b)R_1$. In $R_1$ we have $\mathfrak{m}R_1 = xR_1$, because $y = xy_1$. So each of $a$ and $b$ is a unit of $R_1$ or lies in $xR_1$. If $a$ is a unit and $e_x = 0$, or if $b$ is a unit and $e_y = 0$, the ideal $(x^{e_x}a, x^{e_y}b)R_1$ is $R_1$. Otherwise both generators lie in $xR_1$, and one of them is $x$ times a unit, so the ideal is $xR_1$. This proves the first claim. If $g$ is a unit times a monomial in $D$, then $g\,x^\varepsilon$ is a unit times a monomial in $D_1$ by part 4. $\square$

### Monomials along the sequence

**Lemma 11.11.4 (a curve leaves the center).** Let $j \ge 0$, and let $\pi \in \mathfrak{m}_j$ be a prime element of $R_j$. Put $\pi_j = \pi$. If $\pi_i \in \mathfrak{m}_i$ is defined, let $\pi_{i+1} \in R_{i+1}$ be the strict transform of $\pi_i$ with respect to $x_i$, so $\pi_i = x_i^{\operatorname{ord}(\pi_i)}\pi_{i+1}$. Then there is $i > j$ such that $\pi_i$ is a unit of $R_i$.

This statement is not in Lean.

Status: proved in this handbook. It is a standard consequence of the theorem of Abhyankar [Abh56]. We do not claim that it is new.

*Proof.* Assume that $\pi_i \in \mathfrak{m}_i$ for each $i \ge j$. Then no $\pi_i$ is associate to $x_i$: otherwise $\operatorname{ord}(\pi_i) = 1$ and $\pi_{i+1}$ is a unit. Let $K$ be the fraction field of the domain $R_j/\pi R_j$. We build ring homomorphisms $\varphi_i : R_i \to K$ for $i \ge j$, each extending the one before, with kernel $\pi_iR_i$.

Let $\varphi_j$ be the map $R_j \to R_j/\pi R_j \subseteq K$. Let $\varphi_i$ be built, and let $B = R_i[y_i/x_i]$, with the center $\mathfrak{n}$ of $\nu$ on $B$, so that $R_{i+1} = B_\mathfrak{n}$. The element $x_i$ is prime, because $R_i/x_iR_i$ is a discrete valuation ring. It is not associate to $\pi_i$, so $x_i \notin \pi_iR_i$ and $\varphi_i(x_i) \ne 0$. So $\varphi_i$ extends to the localization $(R_i)_{x_i}$, with kernel $\pi_i(R_i)_{x_i}$, and we restrict it to $B \subseteq (R_i)_{x_i}$. Since $B_{x_i} = (R_i)_{x_i}$ and $\pi_i = x_i^{\operatorname{ord}(\pi_i)}\pi'_i$ with the strict transform $\pi'_i \in B$, the kernel on $B$ is $\pi'_iB_{x_i} \cap B$. The proof of Volume 5, Lemma 1.2.4, shows that $\pi'_iB_{x_i} \cap B = \pi'_iB$: the ideal $x_iB$ is prime, and $\pi'_i \notin x_iB$ by Volume 5, Lemma 1.1.5, part 1, so $x_i$ is a nonzerodivisor on $B/\pi'_iB$. The image of $\pi'_i$ in $R_{i+1}$ is $\pi_{i+1} \in \mathfrak{m}_{i+1}$, so $\pi'_i \in \mathfrak{n}$. Thus the kernel $\pi'_iB$ lies in $\mathfrak{n}$, each element of $B \setminus \mathfrak{n}$ has a nonzero image, and the map extends to $\varphi_{i+1} : R_{i+1} = B_\mathfrak{n} \to K$ with kernel $\pi'_iB_\mathfrak{n} = \pi_{i+1}R_{i+1}$.

By Lemma 11.11.1, part 4, each element of $\mathcal{O}$ lies in some $R_i$ with $i \ge j$. The maps $\varphi_i$ agree on the smaller rings, so they define a ring homomorphism $\varphi : \mathcal{O} \to K$. Its kernel $P$ is a prime ideal, because $K$ is a field, and $P \cap R_j = \pi R_j$. Since $\pi \ne 0$, $P \ne 0$. The valuation $\nu$ has rank one, so $\mathcal{O}$ has Krull dimension one (Definition 11.1.1 and Volume 3, Section 1.2). Its only nonzero prime is its maximal ideal, so $P = \mathfrak{m}_\nu \cap M$ contains $\mathfrak{m}_j$. Then $\mathfrak{m}_j \subseteq P \cap R_j = \pi R_j$. This is impossible: $\pi R_j$ has height 1 by the principal ideal theorem [Mat, Section 13], and $\mathfrak{m}_j$ has height 2. $\square$

**Lemma 11.11.5 (monomialization of one element).** Let $j \ge 0$, and let $h \in R_j$ with $h \ne 0$. There is $m \ge j$ such that for each $i \ge m$ the element $h$ is a unit of $R_i$ times a monomial in $D_i$.

This statement is not in Lean.

Status: proved in this handbook. It is a standard consequence of the theorem of Abhyankar [Abh56]. We do not claim that it is new.

*Proof.* If $h$ is a unit times a monomial in $D_m$, then the same holds in each $R_i$ with $i \ge m$, by Lemma 11.11.3, part 4. A product of such elements is again such an element. Since $R_j$ is a unique factorization domain, it is enough to treat a prime element $\pi \in \mathfrak{m}_j$. Let $\pi_i$ be as in Lemma 11.11.4. We show by induction that $\pi = w_i\mu_i\pi_i$ in $R_i$, with a unit $w_i$ of $R_i$ and a monomial $\mu_i$ in $D_i$, as long as $\pi_i$ is defined. For $i = j$ take $w_j = \mu_j = 1$. If $\pi_i \in \mathfrak{m}_i$, then $\pi_i = x_i^{a}\pi_{i+1}$ with $a = \operatorname{ord}(\pi_i)$. By Lemma 11.11.3, part 4, $w_i\mu_i$ is a unit of $R_{i+1}$ times a monomial in $D_{i+1}$. Also $x_i \in D_{i+1}$. This gives $w_{i+1}$ and $\mu_{i+1}$. By Lemma 11.11.4 some $\pi_m$ is a unit of $R_m$, and then $\pi = (w_m\pi_m)\mu_m$ is a unit times a monomial in $D_m$. $\square$

### The residual colength

**Definition 11.11.6 (the residual colength).** Let $R$ be a regular local ring of dimension 2, and let $J \ne 0$ be an ideal of $R$. Let $g$ be a greatest common divisor of the elements of $J$, and let $I = g^{-1}J = \{h/g : h \in J\}$. The *residual colength* of $J$ is $\lambda(J) = \lambda_R(R/I)$.

This statement is not in Lean.

The element $g$ exists: it is a greatest common divisor of a finite family of generators of $J$, and it divides each element of $J$. It is unique up to a unit, so $I$ and $\lambda(J)$ depend only on $J$. The elements of $I$ have no common prime factor: if a prime $\pi$ divided all of them, then $g\pi$ would divide each element of $J$. A prime ideal $Q \ne \mathfrak{m}$ that contains $I$ has height 1, so it is principal, and its generator divides all elements of $I$. So no such $Q$ exists, $I$ is $R$ or $\mathfrak{m}$-primary, and $\lambda(J)$ is a finite integer. We have $\lambda(J) = 0$ if and only if $I = R$, that is, if and only if $J$ is principal. If $J = (\phi, \psi)$ with $\phi = ga$ and $\psi = gb$, where $a, b \ne 0$ have no common prime factor, then $I = (a, b)$ and $\lambda(J) = i_R(a, b)$.

In the sequence of Definition 11.11.2, let $f \in R_0$ with $f \notin M^p$, and let $J_j = J_{D_j}(f)$. By Lemma 11.4.3, part 4, $J_j \ne 0$. We write $\lambda_j = \lambda(J_j)$. This is the invariant that drops. It plays the part of the intersection number in the proof of Volume 5, Theorem 1.2.6.

**Lemma 11.11.7 (the residual colength does not go up).** In the notation of Lemma 11.11.3, let $f \in R$ with $J_D(f) \ne 0$. Let $\lambda = \lambda(J_D(f))$ and $\lambda_1 = \lambda(J_{D_1}(f))$.

1. If $\lambda = 0$, then $\lambda_1 = 0$.
2. $\lambda_1 \le \lambda$.
3. Let $\lambda > 0$. Then $\phi \ne 0$ and $\psi \ne 0$. Let $g$ be a greatest common divisor of $\phi$ and $\psi$, let $a = \phi/g$ and $b = \psi/g$, and let $a'$ and $b'$ be their strict transforms with respect to $x$. If $\lambda_1 = \lambda$, then one of the following holds.
   - (a) $D = \{x\}$, $\operatorname{ord}(a) = 1$ and $i_{R_1}(x, a') = 1$. Also $gx$ is a greatest common divisor of $\delta'_xf$ and $\delta'_zf$, and $\delta'_zf = x\psi$.
   - (b) $D = \{y\}$, $\operatorname{ord}(b) = 1$ and $i_{R_1}(x, b') = 1$.

In particular, if $\lambda > 0$ and $D = \emptyset$ or $D = \{x, y\}$, then $\lambda_1 < \lambda$.

This statement is not in Lean.

Status: a result of this project. The proof is new, and it is not yet in a journal.

*Proof.* Part 1 follows from Lemma 11.11.3, part 5, since $\lambda = 0$ means that $J_D(f)$ is principal.

Let $\lambda > 0$. If $\phi = 0$ or $\psi = 0$, then $J_D(f)$ is principal and $\lambda = 0$. So $\phi, \psi \ne 0$, and $a, b$ have no common prime factor. Also $(a, b) \ne R$, so $a, b \in \mathfrak{m}$, and $\alpha = \operatorname{ord}(a) \ge 1$ and $\beta = \operatorname{ord}(b) \ge 1$. We have $a = x^\alpha a'$ and $b = x^\beta b'$ in $R_1$. By Volume 5, Lemma 1.1.6, $a'$ and $b'$ have no common prime factor in $R_1$, and by Volume 5, Lemma 1.1.5, part 1, $x$ divides neither of them. Put $s = \alpha + e_x$ and $t = \beta + e_y$. By Lemma 11.11.3, part 2,
$$J_{D_1}(f) = g\,(x^sa',\ x^tb')R_1.$$

Let $s \le t$. Then $J_{D_1}(f) = g\,x^s(a', x^{t-s}b')R_1$, and $a'$ and $x^{t-s}b'$ have no common prime factor. So $\lambda_1 = i_{R_1}(a', x^{t-s}b')$. By Volume 5, Lemma 1.2.2, part 2, Lemma 1.1.5, part 3, and Proposition 1.2.5,
$$\lambda_1 = (t - s)\,i_{R_1}(a', x) + i_{R_1}(a', b') \le (t - s)\,\alpha + \lambda - \alpha\beta = \lambda - \alpha^2 + (e_y - e_x)\,\alpha.$$
If $e_y \le e_x$, then $\lambda_1 \le \lambda - \alpha^2 < \lambda$. If $e_y > e_x$, then $D = \{x\}$ and $\lambda_1 \le \lambda - \alpha(\alpha - 1) \le \lambda$. Equality forces $\alpha = 1$. Then $t - s = \beta \ge 1$, and equality also forces $i_{R_1}(a', x) = \alpha = 1$. This is case (a). In this case $s = 1$, so $gx$ is a greatest common divisor of the elements of $J_{D_1}(f)$, hence of its generators $\delta'_xf$ and $\delta'_zf$. Since $y \notin D$, Lemma 11.11.3, part 2, gives $\delta'_zf = x\psi$.

Let $t < s$. In the same way
$$\lambda_1 = (s - t)\,i_{R_1}(x, b') + i_{R_1}(a', b') \le (s - t)\,\beta + \lambda - \alpha\beta = \lambda - \beta^2 + (e_x - e_y)\,\beta.$$
If $e_x \le e_y$, then $\lambda_1 < \lambda$. If $e_x > e_y$, then $D = \{y\}$, and equality forces $\beta = 1$ and $i_{R_1}(x, b') = 1$. This is case (b).

So $\lambda_1 \le \lambda$ in all cases, and $\lambda_1 < \lambda$ when $e_x = e_y$, that is, when $D = \emptyset$ or $D = \{x, y\}$. $\square$

The steps where $\lambda$ stays the same are steps of tangency. In case (a), $\operatorname{ord}(a) = 1$, and $i_{R_1}(x, a') = 1$ says by Volume 5, Lemma 1.1.5, part 3, that $Y - c$ divides the linear polynomial $F(1, Y)$, where $F$ is the initial form of $a$. So the curve $a = 0$ is regular, and its tangent is the line $y - cx = 0$ that the valuation follows. The next lemma shows that the derivatives of $f$ do not allow this tangency for long.

**Lemma 11.11.8 (commuting derivations force tangency).** Let $R$ be a regular local ring of dimension 2, essentially of finite type over $k$, with residue field $k$. Let $x, z$ be a regular system of parameters, with derivations $\partial_x, \partial_z$, and let $f \in R$. Assume that
$$x\,\partial_xf = g\,a, \qquad \partial_zf = g\,b, \qquad g = v\,x^m, \qquad b = u\,x^E,$$
with units $u, v$ of $R$, integers $m \ge 0$ and $E \ge 1$, and an element $a \in R$ that $x$ does not divide. Then $p$ divides $i_R(a, x)$. In particular, if $\operatorname{ord}(a) = 1$, then the initial form of $a$ is $\alpha X$ with $\alpha \in k^\times$, and $i_R(a, x) \ge 2$.

This statement is not in Lean.

Status: a result of this project. The proof is new, and it is not yet in a journal.

*Proof.* The element $x\,\partial_xf = v\,x^ma$ lies in $xR$. The element $x$ is prime and divides neither $v$ nor $a$, so $m \ge 1$, and $\partial_xf = v\,x^{m-1}a$. By Lemma 11.4.1, part 3, $\partial_z\partial_xf = \partial_x\partial_zf$. Since $\partial_zx = 0$,
$$x^{m-1}\,\partial_z(va) = \partial_x(uv\,x^{m+E}) = x^{m+E-1}\big((m + E)\,uv + x\,\partial_x(uv)\big).$$
So $\partial_z(va) \in x^ER \subseteq xR$, because $R$ is a domain. The derivation $\partial_z$ maps $xR$ into $xR$, since $\partial_z(xr) = x\,\partial_zr$. So it induces a $k$-derivation $\bar\partial$ of $\bar{R} = R/xR$ with $\bar\partial\bar{z} = 1$, and $\bar\partial(\bar{v}\bar{a}) = 0$. The ring $\bar{R}$ is a discrete valuation ring with uniformizer $\bar{z}$, and $\bar{v}\bar{a} \ne 0$. Write $\bar{v}\bar{a} = w\,\bar{z}^q$ with a unit $w$ of $\bar{R}$. Then $q = \lambda(\bar{R}/\bar{a}\bar{R}) = i_R(a, x)$. If $q \ge 1$ and $p \nmid q$, then
$$0 = \bar\partial(w\,\bar{z}^q) = \bar{z}^{q-1}\big(q\,w + \bar{z}\,\bar\partial w\big).$$
Here $q\,w$ is a unit and $\bar{z}\,\bar\partial w$ lies in the maximal ideal, so the bracket is a unit. This is a contradiction. So $p$ divides $q$.

Let $\operatorname{ord}(a) = 1$, with the initial form $\alpha X + \beta Z$. The image of $a$ in $\bar{R}$ is $\beta\bar{z}$ modulo $\bar{z}^2\bar{R}$. If $\beta \ne 0$, then $q = 1$, and $p \nmid 1$. So $\beta = 0$, and $\alpha \ne 0$. Then $\bar{a} \in \bar{z}^2\bar{R}$, so $q \ge 2$. $\square$

### The theorem

**Theorem 11.11.9 (MJ in dimension 2).** Let $(F, \nu) \in \mathcal{C}(2, k)$. Let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ whose local ring $R_0$ at the center of $\nu$ is regular, and let $f \in A \setminus M^p$. Let $D_0$ be a normal crossings divisor of $R_0$, and let $(R_j, D_j)$ be the sequence of Definition 11.11.2. There is $m \ge 0$ such that for each $i \ge m$ the ideal $J_{D_i}(f)$ is generated by a monomial in $D_i$. In particular $\mathrm{MJ}(F, \nu)$ holds with $A' = A_m$, $R' = R_m$ and $D = D_m$, and $\mathrm{MJ}(2, k)$ holds.

This statement is not in Lean.

Status: a result of this project. The proof is new, and it is not yet in a journal. No outside referee has read the proof. It solves Problem 11.6.5 for $n = 2$. We do not know if the statement is in the literature.

*Proof.* By Proposition 11.2.5, part 1, $(M, \nu) \in \mathcal{C}(2, k)$. So the setting of this section holds for $(M, \nu)$ and $A$, and Lemmas 11.11.1 to 11.11.8 apply. Let $J_j = J_{D_j}(f) \ne 0$ and $\lambda_j = \lambda(J_j)$, as after Definition 11.11.6. For each $j$ we write $\phi_j = \delta_{x_j}f$ and $\psi_j = \delta_{y_j}f$ for the generators of Lemma 11.11.3, part 1, on $R_j$.

*Step 1: a chain of equal values.* By Lemma 11.11.7, part 2, the sequence $(\lambda_j)$ does not increase. It consists of nonnegative integers, so there are $j_0$ and $\lambda_\infty$ with $\lambda_j = \lambda_\infty$ for each $j \ge j_0$. Assume that $\lambda_\infty > 0$. By Lemma 11.11.7, part 3, each $D_j$ with $j \ge j_0$ has one element. If $D_j = \{y_j\}$ for some $j \ge j_0$, then $D_{j+1}$ has two elements by (P), a contradiction. So $D_j = \{x_j\}$ for each $j \ge j_0$. Then case (a) of Lemma 11.11.7, part 3, holds at each step $j \ge j_0$. By Definition 11.11.2, part 3, $D_{j+1} = \{x_j\}$. Since also $D_{j+1} = \{x_{j+1}\}$, part 4 did not exchange the parameters, so $x_{j+1} = x_j$ and $y_{j+1} = z_j$. Thus $x_j = x_{j_0}$ for each $j \ge j_0$, and we write $x$ for this element.

Choose a greatest common divisor $g_{j_0}$ of $\phi_{j_0}$ and $\psi_{j_0}$, and put $g_j = x^{j-j_0}g_{j_0}$, $a_j = \phi_j/g_j$ and $b_j = \psi_j/g_j$ for $j \ge j_0$. By case (a), with $\delta'_x = \delta_{x_{j+1}}$ and $\delta'_z = \delta_{y_{j+1}}$, the element $g_{j+1} = x\,g_j$ is a greatest common divisor of $\phi_{j+1}$ and $\psi_{j+1}$, and $\psi_{j+1} = x\,\psi_j$. So $b_{j+1} = b_j$, and $b_j = b_{j_0}$ for each $j \ge j_0$. Also $\operatorname{ord}(a_j) = 1$ and $i_{R_{j+1}}(x, a'_j) = 1$ for each $j \ge j_0$.

*Step 2: the chain ends.* Apply Lemma 11.11.5 to the elements $b_{j_0}$ and $g_{j_0}$ of $R_{j_0}$. Since $D_j = \{x\}$ for $j \ge j_0$, there is $j_1 \ge j_0$ with $b_{j_0} = u\,x^E$ and $g_{j_0} = v_0\,x^{m_0}$ in $R_{j_1}$, for units $u, v_0$. Then $b_{j_1} = u\,x^E$ and $g_{j_1} = v_0\,x^{m_0 + j_1 - j_0}$. Since $\lambda_{j_1} > 0$, the element $b_{j_1}$ is not a unit, so $E \ge 1$. The elements $a_{j_1}$ and $b_{j_1}$ have no common prime factor, and $x$ divides $b_{j_1}$, so $x$ does not divide $a_{j_1}$. On $R_{j_1}$ we have $\phi_{j_1} = x\,\partial_xf$ and $\psi_{j_1} = \partial_{y_{j_1}}f$ for the coordinates $x, y_{j_1}$, because $x \in D_{j_1}$ and $y_{j_1} \notin D_{j_1}$. So Lemma 11.11.8 applies with $z = y_{j_1}$, $a = a_{j_1}$ and $b = b_{j_1}$. Since $\operatorname{ord}(a_{j_1}) = 1$, the initial form of $a_{j_1}$ is $\alpha X$ with $\alpha \ne 0$. Then $F(1, Y) = \alpha$, and Volume 5, Lemma 1.1.5, part 3, gives $i_{R_{j_1+1}}(x, a'_{j_1}) = 0$, since $Y - c_{j_1}$ does not divide a nonzero constant. This contradicts $i_{R_{j_1+1}}(x, a'_{j_1}) = 1$. So $\lambda_\infty = 0$.

*Step 3: from principal to monomial.* Let $j_2$ be an index with $\lambda_{j_2} = 0$. Then $J_{j_2} = gR_{j_2}$ for some $g \ne 0$. By Lemma 11.11.3, part 5, for each $i \ge j_2$,
$$J_i = g\,x_{j_2}^{\varepsilon_{j_2}}x_{j_2+1}^{\varepsilon_{j_2+1}} \cdots x_{i-1}^{\varepsilon_{i-1}}R_i, \qquad \varepsilon_l \in \{0, 1\}.$$
By Lemma 11.11.5 there is $m \ge j_2$ such that $g$ is a unit times a monomial in $D_i$ for each $i \ge m$. Each $x_l$ lies in $D_{l+1}$, so by Lemma 11.11.3, part 4, it is a unit of $R_i$ times a monomial in $D_i$ for each $i > l$. So for $i \ge m$ the ideal $J_i$ is generated by a monomial in $D_i$.

By Lemma 11.11.1, part 3, $A_m$ is an affine model of $M/k$ with $A \subseteq A_m \subseteq \mathcal{O}_\nu$, and its local ring $R_m$ at the center of $\nu$ is regular. So $\mathrm{MJ}(F, \nu)$ holds. Since $(F, \nu)$ is an arbitrary pair of $\mathcal{C}(2, k)$, $\mathrm{MJ}(2, k)$ holds. $\square$

The proof gives the stronger form of Definition 11.6.1 with blow-ups: $R_m$ arises from $R_0$ by $m$ blow-ups of closed points along $\nu$, and the divisor $D_m$ consists of components of the exceptional divisor, together with the strict transform of a component of $D_0$ in some cases. The proof uses no property of the step $M(f^{1/p})/M$. It works in case R and in case D of Section 11.3 alike, and for each transcendence defect $s \in \{0, 1\}$. By Proposition 11.4.7, on $R_m$ the element $f$ has the form (A) or (B): it is monomial modulo $p$-th powers.

**Corollary 11.11.10 (local uniformization and T7 for surfaces again).** Each pair of $\mathcal{C}(2, k)$ has local uniformization, and T7$^{\mathrm{rc}}$($2, k$) and T7($2, k$) hold.

This statement is not in Lean.

Status: a result of this project, and the conclusions are known. They are Theorem 11.7.3 for $n = 2$. The proof here is a second proof, and it is not yet in a journal.

*Proof.* By Theorem 11.11.9, $\mathrm{MJ}$ holds in the cell 1 for $n = 2$, which is all of $\mathcal{C}(2, k)$ (Definition 11.1.4). Corollary 11.6.4, part 2, gives the claims. $\square$

The proof of Theorem 11.7.3 for $n = 2$ rests on the theorem of Abhyankar [Abh56s]. This proof rests on Theorem 11.1.5 [Tem13], through Proposition 11.6.2, and on Volume 5, Theorem 1.2.6 [Abh56]. It gives no new case of local uniformization or of Target T7.

### What carries to dimension n

The rule of Lemma 11.11.3 holds for the blow-up of a closed point in each dimension. Let $R$ be a regular local ring of dimension $n$, essentially of finite type over $k$, with residue field $k$ and fraction field $M$, and let $\nu$ be a valuation of $M/k$ with residue field $k$ that dominates $R$. Let $x_1, \dots, x_n$ be a regular system of parameters with $\nu(x_1) \le \nu(x_i)$ for each $i$, and let $D \subseteq \{x_1, \dots, x_n\}$. Let $B = R[x_2/x_1, \dots, x_n/x_1] \subseteq \mathcal{O}_\nu$, and let $R_1$ be the local ring of $B$ at the center of $\nu$. For $i \ge 2$ let $c_i \in k$ be the residue of $x_i/x_1$, and let $z_i = x_i/x_1 - c_i$. We quote the standard fact that $x_1, z_2, \dots, z_n$ is a regular system of parameters of $R_1$, as Section 11.6 quotes a similar fact. For $n = 2$ it is Lemma 11.11.1, part 2. Put
$$D_1 = \{x_1\} \cup \{z_i : i \ge 2,\ x_i \in D,\ c_i = 0\}.$$
For $f \in R$ let $\delta_i = x_i\partial_{x_i}$ and $e_i = 0$ if $x_i \in D$, and $\delta_i = \partial_{x_i}$ and $e_i = 1$ otherwise, and let $\phi_i = \delta_if$.

**Proposition 11.11.11 (the blow-up of a point in dimension $n$).** In this situation, let $f \in R$.

1. $J_{D_1}(f) = (x_1^{e_1}\phi_1, x_1^{e_2}\phi_2, \dots, x_1^{e_n}\phi_n)R_1$.
2. $J_D(f)R_1 \supseteq J_{D_1}(f) \supseteq x_1J_D(f)R_1$.
3. If $h \in R$ is a unit times a monomial in $D$, then $h$ is a unit of $R_1$ times a monomial in $D_1$.
4. If $J_D(f) = gR$, then $J_{D_1}(f) = g\,x_1^\varepsilon R_1$ with $\varepsilon \in \{0, 1\}$. If $J_D(f)$ is generated by a monomial in $D$, then $J_{D_1}(f)$ is generated by a monomial in $D_1$.

This statement is not in Lean.

Status: proved in this handbook from a quoted standard fact. It refines Volume 5, Corollary 4.4.19, and Lemma 11.6.6, part 3, for the blow-up of a point. We do not claim that it is new.

*Proof.* Put $y_i = x_i/x_1 = z_i + c_i$ for $i \ge 2$. Then $dx_i = y_i\,dx_1 + x_1\,dz_i$ in $\Omega_{R_1/k}$. As in the proof of Lemma 11.11.3, part 2, the derivations of $R_1$ for the coordinates $x_1, z_2, \dots, z_n$ satisfy $\partial'_{x_1}f = \partial_{x_1}f + \sum_{i \ge 2}y_i\,\partial_{x_i}f$ and $\partial'_{z_i}f = x_1\,\partial_{x_i}f$. Since $x_1 \in D_1$, the generator of $J_{D_1}(f)$ for $x_1$ is
$$x_1\partial'_{x_1}f = \sum_{i=1}^nx_i\,\partial_{x_i}f = \sum_{i=1}^nx_i^{e_i}\phi_i.$$
For $i \ge 2$ the generator for $z_i$ is $u_i\,x_1^{e_i}\phi_i$ with a unit $u_i$, by the three cases of the proof of Lemma 11.11.3, part 2. For $i \ge 2$, $x_i^{e_i}\phi_i = y_i^{e_i}x_1^{e_i}\phi_i$ lies in the ideal generated by $u_i\,x_1^{e_i}\phi_i$. So we may replace the first generator by $x_1^{e_1}\phi_1$, and Lemma 11.4.3, part 2, gives part 1. Part 2 follows. Part 3: $x^\beta = x_1^{|\beta|}\prod_{i \ge 2}y_i^{\beta_i}$, and each $y_i$ with $\beta_i > 0$ lies in $D_1$ if $c_i = 0$ and is a unit if $c_i \ne 0$. Part 4: $\mathfrak{m}R_1 = x_1R_1$, and the argument of Lemma 11.11.3, part 5, applies to the $n$ generators. $\square$

So the blow-up of a point keeps a principal ideal principal and a monomial ideal monomial, in each dimension. This gives a reduction of $\mathrm{MJ}$ to two statements. In the next statement a *permitted blow-up* of a regular local ring $S$ with a normal crossings divisor $E$ along $\nu$ is either the ring $R_1$ with the divisor $D_1$ above, or the ring $R_1$ with the divisor $D'$ of Section 11.6 for the blow-up of a stratum of $E$, where $P$ is the center of $\nu$.

**Proposition 11.11.12 (a reduction of MJ).** Let $n \ge 1$, and let $(F, \nu) \in \mathcal{C}(n, k)$. Assume that for each $M$, $A$ and $f$ as in Definition 11.6.1 the following hold.

1. There are an affine model $A'$ of $M/k$ with $A \subseteq A' \subseteq \mathcal{O}_\nu$ whose local ring $R'$ at the center of $\nu$ is regular, and a normal crossings divisor $D$ of $R'$, such that $J_D(f)$ is principal.
2. For each such $A'$, $R'$ and $D$ and each $g \in R'$ with $g \ne 0$, there is a finite sequence $R' = S_0 \subseteq S_1 \subseteq \dots \subseteq S_l$ of regular local rings with normal crossings divisors $D = E_0, E_1, \dots, E_l$, such that each $(S_{i+1}, E_{i+1})$ is a permitted blow-up of $(S_i, E_i)$ along $\nu$, the ring $S_l$ is the local ring at the center of $\nu$ of an affine model $A''$ of $M/k$ with $A' \subseteq A'' \subseteq \mathcal{O}_\nu$, and $g$ is a unit of $S_l$ times a monomial in $E_l$.

Then $\mathrm{MJ}(F, \nu)$ holds.

This statement is not in Lean.

Status: a result of this project. The proof is new, and it is not yet in a journal. It is bookkeeping of Proposition 11.11.11 and Lemma 11.6.6.

*Proof.* Take $A'$, $R'$ and $D$ from part 1, with $J_D(f) = gR'$. Since $f \notin M^p$, $g \ne 0$ by Lemma 11.4.3, part 4. Take the sequence of part 2 for $g$. We show by induction on $i$ that $J_{E_i}(f) = g\,\mu_iS_i$, where $\mu_i$ is a unit times a monomial in $E_i$. For $i = 0$ take $\mu_0 = 1$. If $S_{i+1}$ is the blow-up of a point, Proposition 11.11.11, part 4, gives $J_{E_{i+1}}(f) = g\,\mu_ix_1^\varepsilon S_{i+1}$. Here $x_1 \in E_{i+1}$, and $\mu_i$ is a unit times a monomial in $E_{i+1}$ by part 3. If $S_{i+1}$ is the blow-up of a stratum, Lemma 11.6.6, part 1, gives $J_{E_{i+1}}(f) = g\,\mu_iS_{i+1}$. Each element of $E_i$ is a unit times a monomial in $E_{i+1}$, by the proof of Lemma 11.6.6, part 2, so $\mu_i$ is one too. At the end $g$ is a unit times a monomial in $E_l$, so $J_{E_l}(f)$ is generated by a monomial in $E_l$. This is $\mathrm{MJ}(F, \nu)$ with the model $A''$. $\square$

For $n = 2$ the proof of Theorem 11.11.9 shows parts 1 and 2 with blow-ups of points only: Steps 1 and 2 give part 1, and Lemma 11.11.5 gives part 2.

### Where the proof breaks in dimension 3

Let $n = 3$. The proof of Theorem 11.11.9 uses dimension 2 at three places.

1. *The union of the quadratic sequence.* Lemma 11.11.4, and so Lemma 11.11.5, uses $\mathcal{O} = \bigcup_jR_j$ (Volume 5, Theorem 1.2.6). The remark after that theorem gives a valuation of rank 2 on a regular local ring of dimension 3 for which the union of the sequence of blow-ups of points is smaller than the valuation ring. Our valuations have rank one. For them this section does not prove that the union is the valuation ring, and it does not use such a statement.
2. *The invariant.* In dimension 3 the ideal $J_D(f)$ has three generators. After division by their greatest common divisor, the residual ideal has no common prime factor, but it can have height 2. Then its colength is infinite, and Definition 11.11.6 gives no integer. Example 11.11.13 shows such an ideal.
3. *Commuting derivations.* Lemma 11.11.8 uses that $R/xR$ is a discrete valuation ring, so that the derivative of an element controls its order. In dimension 3 the ring $R/xR$ has dimension 2, and the same computation gives a condition on one derivative only.

There is a fourth problem. To make the generator $g$ of a principal ideal a monomial, one would use embedded resolution. By Volume 4, Theorem 3.1.4 [CJS20], the reduced surface $g = 0$ in a regular scheme of dimension 3 has an embedded resolution by blow-ups in permissible centers, and these centers include regular curves. We do not check here that this resolution gives part 2 of Proposition 11.11.12 with the divisors of this section. A regular curve is a stratum of $D$ only if it is the intersection of two components of $D$. The blow-up of another curve can make a principal ideal not principal.

**Example 11.11.13 (a blow-up of a curve in dimension 3).** Let $p \ne 2$, $R = k[y, u, v]_{(y, u, v)}$, $D = \emptyset$ and $f = y + v^2$. Then $J_\emptyset(f) = (\partial_yf, \partial_uf, \partial_vf) = (1, 0, 2v) = R$, a principal ideal. Blow up the curve $Z = (y, u)$. It has normal crossings with $D$, and it is not a stratum of $D$. In the chart $C_u = R[y']$ with $y' = y/u$ the divisor is $D'_u = \{u\}$. Let $P$ be the point $(u, y', v)$ of this chart, and let $R_1 = (C_u)_P = k[u, y', v]_{(u, y', v)}$, with the divisor $D' = \{u\}$. Then $f = uy' + v^2$, and by Lemma 11.4.3, part 2,
$$J_{D'}(f) = (u\,\partial_uf,\ \partial_{y'}f,\ \partial_vf)R_1 = (uy', u, 2v)R_1 = (u, v)R_1.$$
The quotient $R_1/(u, v)R_1$ is the discrete valuation ring $k[y']_{(y')}$, so $(u, v)R_1$ is a prime ideal. The chain $0 \subsetneq (u) \subsetneq (u, v)$ shows that it has height at least 2. A principal prime has height at most 1 by the principal ideal theorem [Mat, Section 13]. So $J_{D'}(f)$ is not principal. The greatest common divisor of its elements is 1, and its residual ideal $(u, v)R_1$ has infinite colength.

This statement is not in Lean.

This is the dimension 3 form of Example 11.6.7. For example, the monomial valuation in $u, y', v$ with the values $1, \sqrt{2}, \sqrt{3}$ lies in $\mathcal{C}(3, k)$, and its center on $C_u$ is $P$. Along this valuation the blow-up of $Z$ turns the principal ideal $J_\emptyset(f)$ into an ideal that is not principal. By Proposition 11.11.11 the blow-up of the point would keep $J_\emptyset(f) = R$ principal. So the blow-ups of points and of strata are the safe ones, and the open question is whether they are enough.

**Problem 11.11.14 (MJ in dimension 3).** Prove parts 1 and 2 of Proposition 11.11.12 for $n = 3$ and each pair of $\mathcal{C}(3, k)$.

Status: open. This statement is not in Lean.

By Proposition 11.11.12 a solution gives $\mathrm{MJ}(3, k)$, the case $n = 3$ of Problem 11.6.5. Part 1 alone would give local uniformization in $\mathcal{C}(3, k)$ by the remark after Proposition 11.6.2. This conclusion is known [CP08], [CP09]. The open question is part 1 itself. We do not know whether part 2 holds with blow-ups of points and strata only.

### Worked examples

**Example 11.11.15 (the cusp, $p \ge 5$).** Let $p \ge 5$, $F = M = k(x, y)$, and let $\nu$ be the monomial valuation with $\nu(x) = 1$ and $\nu(y) = \sqrt{2}$. Its value group is $\mathbb{Z} + \mathbb{Z}\sqrt{2}$, its rank is one and its residue field is $k$, so $(F, \nu) \in \mathcal{C}(2, k)$. Let $A = k[x, y]$, $f = y^2 + x^3$ and $D_0 = \emptyset$. Then $df = 3x^2\,dx + 2y\,dy \ne 0$, so $f \notin F^p$.

*Step 0.* $x_0 = x$ and $y_0 = y$. $J_0 = (3x^2, 2y)$, $g = 1$ and $\lambda_0 = i(x^2, y) = 2$. Since $\nu(y) > \nu(x)$, $c_0 = 0$, and $z_0 = u = y/x$ with $\nu(u) = \sqrt{2} - 1 < 1$. So $D_1 = \{x\}$, and the parameters are exchanged: $(x_1, y_1) = (u, x)$.

*Step 1.* By Lemma 11.11.3, part 2, $J_1 = (x \cdot 3x^2, x \cdot 2y)R_1 = x^2(3x, 2u)R_1$, so $\lambda_1 = i(x, u) = 1$. Here $D_1 = \{y_1\}$, and by (P), $c_1 = 0$ and $D_2 = \{u, t\}$ with $t = x/u$. Since $\nu(t) = 2 - \sqrt{2} > \nu(u)$, $(x_2, y_2) = (u, t)$. In $R_1$, $f = x^2u^2 + x^3$, $\phi_1 = \partial_uf = 2x^2u$ and $\psi_1 = x\,\partial_xf = 2x^2u^2 + 3x^3$. By Lemma 11.11.3, part 2, with $x = ut$,
$$J_2 = (u \cdot 2x^2u,\ 2x^2u^2 + 3x^3)R_2 = u^3t^2\,(2u,\ 2u + 3t)R_2 = u^3t^2\,(u, t)R_2.$$
So $\lambda_2 = 1 = \lambda_1$. This is case (b) of Lemma 11.11.7, part 3: $D_1 = \{y_1\}$, $b = 2u^2 + 3x$ has order 1, and its strict transform $2u + 3t$ meets $u$ with intersection number 1.

*Step 2.* $D_2 = \{u, t\}$, $c_2 = 0$, and $w = t/u$ has $\nu(w) = 3 - 2\sqrt{2} < \nu(u)$. So $D_3 = \{u, w\}$ and $(x_3, y_3) = (w, u)$. By Lemma 11.11.3, part 2, with $e_x = e_y = 0$, $J_3 = J_2R_3 = u^5w^2(u, uw)R_3 = u^6w^2R_3$. So $\lambda_3 = 0$, and $J_3$ is a monomial in $D_3$.

The model is $A_3 = k[u, w] = k[y/x, x^3/y^2]$, with $x = u^2w$ and $y = u^3w$. Directly, $f = u^6w^2(1 + w)$, and $1 + w$ is a unit, so $f$ has the form (A) of Proposition 11.4.7 with $\alpha = (6, 2)$. The values of $\lambda$ are $2, 1, 1, 0$. The equal pair is a step of case (b), and by (P) the next step has two components, so $\lambda$ drops.

This statement is not in Lean.

**Example 11.11.16 (the curve $x^3 + y^3$ again).** Let $p = 2$, and let $F$, $\nu$, $A$ and $f = x^3 + y^3$ be as in Example 11.6.9, with $\nu(x) = 1$ and $\nu(s) = \sqrt{2}$ for $s = y/x - 1$. Let $D_0 = \emptyset$. Then $\nu(y) = \nu(x) = 1$, so $x_0 = x$ and $y_0 = y$. Since $3 = 1$ in $k$, $J_0 = (x^2, y^2)$, and $\lambda_0 = i(x^2, y^2) = 4$. The residue of $y/x$ is $c_0 = 1$, so $z_0 = s$ and $D_1 = \{x\}$. By Lemma 11.11.3, part 2, $J_1 = (x \cdot x^2, x \cdot y^2)R_1 = x^3(1, y_1^2)R_1 = x^3R_1$. So $\lambda_1 = 0$, and the drop $4 = \min(\alpha, \beta)^2$ is the bound of Lemma 11.11.7. The ring $R_1$ is the ring $R'$ of Example 11.6.9.

This statement is not in Lean.

**Example 11.11.17 (a step of case D where MJ holds at once).** Let $t$, $u$, $F = k(t, u)$ and $\nu$ be as in Example 11.2.11, so $u = \sum_{i \ge 0}c_it^{pi}$ is transcendental over $k(t)$, and $(F, \nu) \in \mathcal{C}(2, k)$ with $\Gamma = \mathbb{Z}$ and $s = 1$. Let $M = F$, $A = k[t, u]$ and $f = u$. The center of $\nu$ on $A$ is $(t, u - c_0)$, because $\nu(u - c_0) \ge p$. So $R_0 = A_{(t, u - c_0)}$ has the coordinates $t, u - c_0$, and $J_\emptyset(u) = (\partial_tu, \partial_{u - c_0}u) = (0, 1) = R_0$. Thus $\mathrm{MJ}(F, \nu)$ holds for this $f$ with $A' = A$, $D = \emptyset$ and $m = 0$ in Theorem 11.11.9. This is the form (B) of Proposition 11.4.7 with $r = 0$, because $u = (c_0^{1/p})^p + (u - c_0)$. The parameter that (B) calls $t$ is here $u - c_0$ (Corollary 11.4.8, part 2). The step $F(u^{1/p})/F$ is in case D. Indeed, for $h \in F \subseteq k((t))$ we have $h^p \in k((t^p))$, because $k$ is perfect. So $u - h^p \in k((t^p))$, and $u - h^p \ne 0$, because $u \notin F^p$. Thus $\nu(u - h^p) \in p\mathbb{Z} = p\Gamma$, and $A(u) \subseteq p\Gamma$. By Lemma 11.3.3, part 3, the step is in case D. So a defect step does not stop $\mathrm{MJ}$ in dimension 2. This agrees with Lemma 11.6.8, part 2: here $\nu(u - c_0) \in p\Gamma$.

This statement is not in Lean.

### Exercises

1. Let $p = 2$, let $\nu$ be as in Example 11.11.16, and let $D_0 = \{x, y\}$ and $f = x^3 + y^3$. Show that $J_{D_0}(f) = (x^3, y^3)$ and that $D_1 = \{x\}$. Compute $J_{D_1}(f)$ directly in the coordinates $x, s$ of $R_1$, with $y = x(1 + s)$, and check the formula of Lemma 11.11.3, part 2, in the case $y \in D$ and $c \ne 0$, where $u = y_1^{-1}$. Hint: $J_{D_1}(f) = x^3R_1$.
2. Let $F = k(x, y)$ with the monomial valuation $\nu(x) = 1$, $\nu(y) = \sqrt{2}$, and let $f = xy$. Show that $\lambda(J_\emptyset(f)) = 1$ and that $J_{D_1}(f) = x^2R_1$ for $D_0 = \emptyset$. Show that $J_{\{x, y\}}(f) = xyR_0$ is already a monomial. Hint: $J_\emptyset(f) = (y, x)$, and $y = x\,y_1$ in $R_1$.
3. Let $R$ be a regular local ring of dimension 2, and let $J \ne 0$ be an ideal of $R$. Show that $\lambda(hJ) = \lambda(J)$ for each $h \ne 0$, and that $\lambda(J) = 0$ if and only if $J$ is principal. For a regular system of parameters $x, y$ compute $\lambda(J)$ for $J = (x^2, xy^2)$. Hint: the greatest common divisor is $x$, and $\lambda(J) = i_R(x, y^2) = 2$.
4. Redo Example 11.11.15 with $D_0 = \{x, y\}$. Show that the values of $\lambda$ are $6, 2, 1, 0$, with $J_0 = (3x^3, 2y^2)$, $J_1 = x^2(3x, 2u^2)R_1$, $J_2 = u^3t^2(3t, 2u)R_2$ with $t = x/u$ and $J_3 = u^6w^2R_3$. Explain with Lemma 11.11.7 why no step of this sequence keeps $\lambda$.
5. Show that the hypothesis $E \ge 1$ in Lemma 11.11.8 is needed. Hint: take $f = xz$ and the divisor $\{x\}$. Then $x\,\partial_xf = xz$ and $\partial_zf = x$, so $g = x$, $a = z$ and $b = 1$, and $i_R(a, x) = 1$.

### What this section does not prove

- It does not prove $\mathrm{MJ}(3, k)$. Problem 11.11.14 states the missing part. $\mathrm{MJ}(n, k)$ for $n \ge 4$ stays open (Problem 11.6.5).
- It does not prove the weaker principal form for $n = 3$, part 1 of Proposition 11.11.12. It does not prove that a valuation of rank one of $\mathcal{C}(3, k)$ is the union of its sequence of blow-ups of points.
- It does not give a new case of local uniformization or of Target T7. Corollary 11.11.10 reproves Theorem 11.7.3 for $n = 2$.
- It does not prove the standard fact that $x_1, z_2, \dots, z_n$ is a regular system of parameters after the blow-up of a point in dimension $n$. We quote it for Proposition 11.11.11. It does not check the deduction of part 2 of Proposition 11.11.12 from Volume 4, Theorem 3.1.4.
- It does not prove Volume 5, Theorem 1.2.6, or Theorem 11.1.5. It uses both.

### Status

- Lemma 11.11.1 collects classical results of Volume 5, Sections 1.1 and 1.2. Definition 11.11.2 and Definition 11.11.6 are definitions of this section. Lemmas 11.11.3, 11.11.4 and 11.11.5 are proved in full, and we do not claim that they are new.
- Lemmas 11.11.7 and 11.11.8, Theorem 11.11.9, Corollary 11.11.10 and Proposition 11.11.12 are results of this project, proved here in full. They are not yet in a journal. Theorem 11.11.9 solves Problem 11.6.5 for $n = 2$. No outside referee has read these proofs.
- Proposition 11.11.11 is proved from a quoted standard fact.
- Problem 11.11.14 is open.
- Examples 11.11.13, 11.11.15, 11.11.16 and 11.11.17 are elementary computations. Example 11.11.17 uses the existence fact quoted in Example 11.2.11.
- Nothing in this section is in Lean.

### Notes and references

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through Volume 5, Theorem 1.2.6, in Lemmas 11.11.1 and 11.11.4.
- [Abh56s] S. S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956). Mentioned: the first proof of the conclusions of Corollary 11.11.10.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Used: through Theorem 11.1.5 and Proposition 11.6.2, in Corollary 11.11.10.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, after Problem 11.11.14.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned with [CP08].
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Mentioned: embedded resolution of surfaces, through Volume 4, Theorem 3.1.4, in the discussion of dimension 3.
- [Spi90] M. Spivakovsky, Valuations in function fields of surfaces, Amer. J. Math. 112 (1990). Background: the sequence of blow-ups of points along a valuation of a surface. We do not use it in the proofs.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: regular local rings are factorial (Theorem 20.3), and the principal ideal theorem (Section 13).
- The residual colength of Definition 11.11.6 plays the part of the intersection number in the proof of Volume 5, Theorem 1.2.6. The new point is that it can stay the same. Lemma 11.11.8 shows, with the commutation of $\partial_x$ and $\partial_z$, that a chain of such steps is finite.
