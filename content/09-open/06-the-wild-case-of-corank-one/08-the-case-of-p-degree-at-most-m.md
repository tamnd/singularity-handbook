---
title: The case of p-degree at most m, and the form of the open case
nodes: []
sources: [Kuh-book, Mat, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The case of p-degree at most m, and the form of the open case

This section proves HR($F$) for each field $F$ of the Setting with $d \le m$, where $[\hat F : \hat F^p] = p^d$ as in Lemma 6.1.3 (Theorem 6.8.3). This extends Theorem 6.6.7 from $d = s$ to each $d \le m$. The section also proves a converse: if $F \subseteq C_z$ for some $z \in F^m$, then $d \le m$ (Corollary 6.8.10). So a good $x$ with $F \subseteq C_x$ exists exactly when $d \le m$, and this is the case exactly when $\hat F$ is not separable over $F$ (Corollary 6.8.14). In the other case, $d = m + 1$, each transcendence basis of the henselization $F^h$ is analytically bounded in the sense of Section 3.52 (Theorem 6.8.12), and HR($F$) depends only on the henselian field $F^h$ (Corollary 6.8.13). The section states the open case in this form (Problem 6.8.16), and it answers two questions of Section 6.6.

All statements of this section are claims with a written proof, or known facts with a proof, apart from the open problem and one quoted remark. This section does not solve Problem 6.1.2. It does not prove HR($F$) when $d = m + 1$. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The idea

Section 6.6 needs $d = s$ only in Lemma 6.6.6. There the condition gives a $p$-basis of $\hat F$ that consists of elements of $F$ with values that are linearly independent over $\mathbb{Q}$. When $d \le m$ such a $p$-basis exists for another reason. A $p$-basis stays a $p$-basis when we multiply its elements by $p$-th powers, and this moves their values freely in their classes modulo $p\Gamma_F$. Each class is large, because $p\Gamma_F$ has the rational rank $m$ (Lemma 6.8.1). Then Proposition 6.6.5 and Theorem 6.6.3 apply as before.

For the converse, assume that $F \subseteq C_z$ with $z \in F^m$. Let $H$ be the henselization of $F$, and let $M$ be the set of the elements of $H$ that are algebraic over $k(z)$. A Galois argument with an almost trace shows that each element of $H$ is a limit of elements of the perfect closure of $M$ (Proposition 6.8.8). This is a form of the theorem of Ax, Sen and Tate. The field $M$ has the $p$-degree at most $p^m$. A complete field between $\hat M$ and the completion of the perfect closure of $\hat M$ has a $p$-degree at most that of $\hat M$ (Theorem 6.8.6). So $d \le m$. The proof of Theorem 6.8.6 uses the equivalence of norms on a vector space of finite dimension over a complete field (Lemma 6.8.4).

For $d = m + 1$ the converse gives finite distances $\Lambda_i$ in Lemma 3.52.9, and so a bound in the sense of Definition 3.52.3. Conversely, an analytically bounded system of generators is $p$-independent in the completion, by the perturbation theorem 3.52.6 (Proposition 6.8.11).

### The setting of this section

We use the notation of Section 6.1, the facts (F1) to (F5), and the setting of Section 6.6 with the fact (F6). So $\Omega$ is the completion of an algebraic closure of $\hat F$, for a subfield $L \subseteq \Omega$ we write $\tilde L$ for the algebraic closure of $L$ in $\Omega$, and closures are taken in $\Omega$. For each $z \in F^m$ we write $C_z$ for the closure of $\widetilde{k(z)}$, also when the values of $z$ are not linearly independent over $\mathbb{Q}$. By (F6), $C_z$ is algebraically closed. We write $F^h = h_\Omega(F)$ for the henselization of $F$ in $\Omega$. The field $\hat F$ is henselian by (F5), so $F^h \subseteq \hat F$ by Lemma 3.52.1, part 1, and $F$ is dense in $F^h$.

For a subset $A$ of a valued field and an element $c$ we put $\operatorname{dist}(c, A) = \sup_{a \in A}\nu(c - a) \in \mathbb{R} \cup \{\infty\}$. A finite family $(b_1, \dots, b_e)$ in a field $L$ of characteristic $p$ is $p$-independent in $L$ if the $p^e$ monomials $b^\alpha = \prod_ib_i^{\alpha_i}$ with $\alpha \in \{0, \dots, p - 1\}^e$ are linearly independent over $L^p$. If $L = L^p(b)$, then these monomials span $L$ over $L^p$. So a maximal $p$-independent subfamily of $b$ is a $p$-basis of $L$, and a family of $e$ elements that generates $L$ over $L^p$ is a $p$-basis if $[L : L^p] = p^e$.

### The case d at most m

**Lemma 6.8.1 (a $p$-basis of the completion with independent values).** Let $(F, \nu)$ be in the Setting with $d \le m$. Then there are $b_1, \dots, b_d \in F$ that are a $p$-basis of $\hat F$, such that $\nu(b_1), \dots, \nu(b_d)$ are linearly independent over $\mathbb{Q}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* If $d = 0$, the empty family is a $p$-basis of $\hat F$. Let $d \ge 1$. By (F3) the field $F$ has a $p$-basis $z = (z_1, \dots, z_{m+1})$, so $F = F^p(z)$. The field $\hat F^p$ is complete, and it is closed in $\hat F$ (proof of Lemma 6.1.3). The field $\hat F^p(z)$ is finite over $\hat F^p$, so it is closed in $\hat F$ by (F1). It contains $F^p$ and $z$, so it contains $F$, and so it is $\hat F$. So a maximal subfamily of $z$ that is $p$-independent in $\hat F$ is a $p$-basis of $\hat F$. It has $d$ elements. We call them $c_1, \dots, c_d$.

Let $w_1, \dots, w_d \in F^\times$. Then $\hat F^p(c_1w_1^p, \dots, c_dw_d^p) = \hat F^p(c_1, \dots, c_d) = \hat F$, because each $w_i^p$ is a nonzero element of $\hat F^p$. This family has $d$ elements, and $[\hat F : \hat F^p] = p^d$. So it is again a $p$-basis of $\hat F$. The value of $c_iw_i^p$ is $\nu(c_i) + p\nu(w_i)$, and $\nu(w_i)$ can be each element of $\Gamma_F$.

We choose $\gamma_i \in \nu(c_i) + p\Gamma_F$ for $i = 1, \dots, d$ by induction on $i$, such that $\gamma_1, \dots, \gamma_i$ are linearly independent over $\mathbb{Q}$. Let $i \le d$, and let $V$ be the $\mathbb{Q}$-subspace of $\mathbb{R}$ that $\gamma_1, \dots, \gamma_{i-1}$ span. Its dimension is $i - 1 \le d - 1 < m$. Assume that the class $\nu(c_i) + p\Gamma_F$ is a subset of $V$. Then the differences of its elements lie in $V$, and these differences are the elements of $p\Gamma_F$. But $p\Gamma_F$ is isomorphic to $\Gamma_F$, so it has the rational rank $m > \dim V$. This is a contradiction. So the class has an element $\gamma_i \notin V$, and $\gamma_1, \dots, \gamma_i$ are linearly independent over $\mathbb{Q}$. Take $w_i \in F^\times$ with $\nu(w_i) = (\gamma_i - \nu(c_i))/p \in \Gamma_F$, and put $b_i = c_iw_i^p$. Then $\nu(b_i) = \gamma_i$, and $(b_1, \dots, b_d)$ is a $p$-basis of $\hat F$. $\square$

**Lemma 6.8.2 (a good $x$ when $d \le m$).** Let $(F, \nu)$ be in the Setting with $d \le m$. Then there is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, such that $\{x_1, \dots, x_d\}$ is a $p$-basis of $\hat F$.

Status: a claim with a written proof. It follows the second part of the proof of Lemma 6.6.6, with $d$ in place of $s$. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* In this proof we write $\mathrm{d}$ for the differential, and we keep the letter $d$ for the integer. Let $b$ be as in Lemma 6.8.1, and put $y_i = b_i$ and $\gamma_i = \nu(b_i)$ for $i \le d$. The group $\Gamma_F$ has the rational rank $m$, so we can extend $\gamma_1, \dots, \gamma_d$ to $\gamma_1, \dots, \gamma_m \in \Gamma_F$ that are linearly independent over $\mathbb{Q}$. For $d < i \le m$ take $y_i \in F$ with $\nu(y_i) = \gamma_i$. The family $(y_1, \dots, y_d)$ is a $p$-basis of $\hat F$, so it is $p$-independent in $\hat F$. Since $F^p \subseteq \hat F^p$, it is $p$-independent in $F$. By Lemma 3.55.5, part 3, it is a part of a $p$-basis $(y_1, \dots, y_d, z_{d+1}, \dots, z_{m+1})$ of $F$. For $d < i \le m$ take $w_i \in F^\times$ with $\nu(z_i) + p\nu(w_i) > \gamma_i$, and replace $z_i$ by $z_iw_i^p$. This does not change $F^p(y_1, \dots, y_d, z)$, so we still have a $p$-basis of $F$, and now $\nu(z_i) > \gamma_i$. For $\lambda = (\lambda_{d+1}, \dots, \lambda_m) \in k^{m - d}$ put $x_i = y_i$ for $i \le d$ and $x_i = y_i + \lambda_iz_i$ for $d < i \le m$. Then $\nu(x_i) = \gamma_i$ for each $i$ and each $\lambda$. So the values of $x$ are linearly independent over $\mathbb{Q}$, and $\{x_1, \dots, x_d\} = \{y_1, \dots, y_d\}$ is a $p$-basis of $\hat F$.

It stays to choose $\lambda$ such that $x$ is $p$-independent in $F$. An element $y_i$ with $i > d$ is not a member of the $p$-basis, so $\mathrm{d}y_i$ can have each coordinate, and this is why we need $\lambda$. By the proof of Lemma 3.55.5, Steps 2 and 3, the differentials of a $p$-basis of $F$ are a basis of the $F$-vector space $\Omega_{F/k}$ of Kähler differentials, and $\mathrm{d}$ is $0$ on $F^p$. So $\mathrm{d}y_1, \dots, \mathrm{d}y_d, \mathrm{d}z_{d+1}, \dots, \mathrm{d}z_{m+1}$ is a basis of $\Omega_{F/k}$, and the $m$-fold exterior products of distinct elements of this basis are a basis of $\bigwedge^m\Omega_{F/k}$. We have $\mathrm{d}x_i = \mathrm{d}y_i + \lambda_i\,\mathrm{d}z_i$ for $i > d$, because $\lambda_i \in k$. Expand $\mathrm{d}x_1 \wedge \dots \wedge \mathrm{d}x_m$ by choosing $\mathrm{d}y_i$ or $\lambda_i\,\mathrm{d}z_i$ in each factor with $i > d$, and take its coordinate $P(\lambda)$ at the basis vector $\mathrm{d}y_1 \wedge \dots \wedge \mathrm{d}y_d \wedge \mathrm{d}z_{d+1} \wedge \dots \wedge \mathrm{d}z_m$. Then $P$ is a polynomial over $F$ in $\lambda_{d+1}, \dots, \lambda_m$, of degree at most $1$ in each $\lambda_i$. Only the choice of $\lambda_i\,\mathrm{d}z_i$ for each $i > d$ gives the monomial $\lambda_{d+1}\cdots\lambda_m$, and this term is $\lambda_{d+1}\cdots\lambda_m$ times the basis vector. So the coefficient of this monomial in $P$ is $1$, and $P \ne 0$. The field $k$ is infinite, so there is $\lambda \in k^{m - d}$ with $P(\lambda) \ne 0$. We fix this $\lambda$. Then $\mathrm{d}x_1 \wedge \dots \wedge \mathrm{d}x_m \ne 0$. If $d = m$, there is no $\lambda$, and the product is the basis vector. If $x$ were not $p$-independent in $F$, then some $x_i$ would lie in $F^p(x_1, \dots, x_{i-1})$, as in the proof of Lemma 3.55.5, part 3. Then $x_i$ is a polynomial in $x_1, \dots, x_{i-1}$ with coefficients in $F^p$, so $\mathrm{d}x_i$ lies in the span of $\mathrm{d}x_1, \dots, \mathrm{d}x_{i-1}$, and the product is $0$. So $x$ is $p$-independent in $F$. $\square$

**Theorem 6.8.3 (the case $d \le m$).** Let $(F, \nu)$ be in the Setting with $d \le m$, that is, $[\hat F : \hat F^p] \le p^m$. Then there is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, with $F \subseteq C_x$. For this $x$ the conclusions of Theorem 6.6.3 hold: there is $t' \in F$ such that $F | k(x, t')$ is finite and separable, $k(x, t')$ is dense in $F$, and there is an embedding of $F$ in $k(x, t')^h$ over $k(x, t')$ that respects the valuations. So HR($F$) holds, and M($F$) holds by Corollary 6.6.8.

Status: a claim with a written proof. The part on M($F$) has the quoted input of Corollary 6.6.8: Proposition 3.50.7 and, through it, Theorem 3.47.2 in case (a) and Lemma 3.45.8. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Lemma 6.8.2 gives $x$ such that $B = \{x_1, \dots, x_d\}$ is a $p$-basis of $\hat F$. If $d = 0$, then $\hat F$ is perfect and $B = \emptyset$. Proposition 6.6.5 gives $\hat F \subseteq C_x$, so $F \subseteq C_x$. Theorem 6.6.3 applies to this $x$, and Corollary 6.6.8 gives M($F$). $\square$

Theorem 6.6.7 is the case $d = s$ of Theorem 6.8.3, because $s \le m$ by Lemma 3.55.6, part 1. The proof does not use $d = s$ in a hidden way. Proposition 6.6.5 asks only that the values of $x$ are linearly independent over $\mathbb{Q}$ and that a subset $B$ of the $x_i$ is a $p$-basis of $\hat F$. Its proof does not use the classes of the values of the elements of $B$ modulo $p\Gamma_F$. Step 1 uses that $B$ lies in the closure $D$ of $k(x, u)$, that $B$ is a $p$-basis of $\hat F$ and that $\hat F | D$ is finite. Steps 2 to 4 use that $\tilde K$ has the value group $\mathbb{Q}\Gamma_F$ and the residue field $k$. Theorem 6.6.3 does not use $d$. In Section 6.6 the condition $d = s$ is used only in Lemma 6.6.6, where the $p$-basis comes from values that are linearly independent modulo $p\Gamma_F$.

### The p-degree in the completed perfect closure

In Lemmas 6.8.4 and 6.8.5 and in Theorem 6.8.6 a valued field has characteristic $p$ and rank one: its values are real numbers, and its valuation is not trivial. It need not be in the Setting.

**Lemma 6.8.4 (the distances to the $p$-th powers are comparable).** Let $M \subseteq N$ be valued fields, with $N$ complete, and let $b = (b_1, \dots, b_e)$ be a finite family in $M$ with $M = M^p(b)$. Assume that $b$ is $p$-independent in $N$. Then there is a real number $C$ such that for each $c \in M$ and each $y \in N$

$$\nu(c - y^p) \le \operatorname{dist}(c, M^p) + C.$$

Status: a claim with a written proof. The equivalence of norms is quoted. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $N^p$ is the image of $N$ under the Frobenius map, which multiplies the values by $p$. So $N^p$ is complete, and its valuation is not trivial. Let $V = N^p(b)$. By the hypothesis the $p^e$ monomials $b^\alpha$ with $\alpha \in \{0, \dots, p - 1\}^e$ are a basis of the $N^p$-vector space $V$. Fix a real number $\rho > 1$, and give $N^p$ the absolute value $\rho^{-\nu}$. Then $v \mapsto \rho^{-\nu(v)}$ is a norm on the $N^p$-vector space $V$, and so is $\sum_\alpha n_\alpha b^\alpha \mapsto \max_\alpha\rho^{-\nu(n_\alpha)}$. Two norms on a vector space of finite dimension over a complete field with a nontrivial absolute value are equivalent (quoted: N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2; S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Section 2.3.3). So there is a real number $C_1$ with

$$\min_\alpha\nu(n_\alpha) \ge \nu\Bigl(\sum_\alpha n_\alpha b^\alpha\Bigr) - C_1 \quad \text{for all } n_\alpha \in N^p.$$

Let $c \in M$ and $y \in N$. Write $c = \sum_\alpha m_\alpha^pb^\alpha$ with $m_\alpha \in M$. This is possible because $M = M^p(b)$ and $b_i^p \in M^p$. Then $c - y^p = (m_0^p - y^p) + \sum_{\alpha \ne 0}m_\alpha^pb^\alpha$ is the expansion of $c - y^p \in V$ in the basis, with coefficients in $N^p$. So $\nu(m_\alpha^p) \ge \nu(c - y^p) - C_1$ for each $\alpha \ne 0$. Let $C_2 = \max_\alpha(-\nu(b^\alpha))$. Then

$$\nu(c - m_0^p) = \nu\Bigl(\sum_{\alpha \ne 0}m_\alpha^pb^\alpha\Bigr) \ge \nu(c - y^p) - C_1 - C_2.$$

Since $m_0^p \in M^p$, we get $\operatorname{dist}(c, M^p) \ge \nu(c - y^p) - C_1 - C_2$. So $C = C_1 + C_2$ has the property. $\square$

**Lemma 6.8.5 (an element of the completed perfect closure).** Let $M$ be a complete valued field with $M = M^p(b)$ for a finite family $b$. Let $M^{1/p^\infty}$ be the perfect closure of $M$, with the unique extension of the valuation, and let $P$ be its completion. Let $u \in P$ with $u \notin M^{1/p^n}$ for each $n \ge 0$. Let $N$ be a complete field with $M(u) \subseteq N \subseteq P$. Then $b$ is not $p$-independent in $N$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $M^{1/p^n}$ is isomorphic to $M$ by the $n$-th power of the Frobenius map, which multiplies the values by $p^n$. So it is complete, and it is closed in $P$. So $D_n = \operatorname{dist}(u, M^{1/p^n})$ is a real number. The sequence $(D_n)$ is increasing, not necessarily strictly. Also $D_n \to \infty$, because $u$ lies in the closure of the union of the fields $M^{1/p^n}$.

Let $B$ be a real number. Assume that $p^{j+1}(D_{j+1} - D_j) \le 2B$ for each $j \ge 0$. Then $D_n \le D_0 + 2B\sum_{j \ge 0}p^{-j-1}$ for each $n$, so $(D_n)$ is bounded. This is false. So there is $j$ with $p^{j+1}(D_{j+1} - D_j) > 2B$. Fix this $j$, and put $\eta = (D_{j+1} - D_j)/2 > 0$. Take $a \in M^{1/p^{j+1}}$ with $\nu(u - a) > D_j + \eta$. Put $c = a^{p^{j+1}} \in M$ and $y = u^{p^j} \in N$. Then $c - y^p = (a - u)^{p^{j+1}}$, so

$$\nu(c - y^p) > p^{j+1}(D_j + \eta).$$

For $m \in M$ put $m' = m^{1/p^j} \in M^{1/p^j}$. Then $c - m^p = (a - m')^{p^{j+1}}$, and each element of $M^{1/p^j}$ is such an $m'$. We have $\nu(u - m') \le D_j < \nu(u - a)$, so $\nu(a - m') = \nu(u - m')$. So $\operatorname{dist}(c, M^p) = p^{j+1}\operatorname{dist}(u, M^{1/p^j}) = p^{j+1}D_j$. So

$$\nu(c - y^p) - \operatorname{dist}(c, M^p) > p^{j+1}\eta > B.$$

This holds for each $B$, with suitable $c \in M$ and $y \in N$. If $b$ were $p$-independent in $N$, then Lemma 6.8.4 would give a constant $C$, and the case $B = C$ would contradict it. So $b$ is not $p$-independent in $N$. $\square$

**Theorem 6.8.6 (the $p$-degree in the completed perfect closure).** Let $M$ be a complete valued field of characteristic $p$ and rank one with $[M : M^p] = p^e < \infty$. Let $P$ be the completion of the perfect closure $M^{1/p^\infty}$, and let $N$ be a complete field with $M \subseteq N \subseteq P$. Then $[N : N^p] \le p^e$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $\mathcal{S}$ be the set of the complete fields $M'$ with $M \subseteq M' \subseteq N$ and $[M' : M'^p] \le p^e$. It contains $M$. Let $(M_i)$ be a chain in $\mathcal{S}$, let $U$ be its union, and let $\hat U$ be the closure of $U$ in $N$. It is complete. Each $e + 1$ elements of $U$ lie in one $M_i$, so they are not $p$-independent in $M_i$. Since $M_i^p \subseteq U^p$, they are not $p$-independent in $U$. So a maximal $p$-independent finite family $c$ in $U$ has at most $e$ elements, and $U = U^p(c)$. The field $\hat U^p(c)$ is finite over the complete field $\hat U^p$, so it is closed by (F1), and it contains $U$. So $\hat U = \hat U^p(c)$, and $\hat U \in \mathcal{S}$. By Zorn's lemma $\mathcal{S}$ has a maximal element $M^*$. Let $p^{e^*}$ be its $p$-degree, with $e^* \le e$, and let $b^*$ be a $p$-basis of $M^*$.

The field $P$ is perfect. Indeed, $P^p$ is complete, so it is closed in $P$, and it contains the dense subfield $(M^{1/p^\infty})^p = M^{1/p^\infty}$. So $P^p = P$. The field $P$ is perfect and complete, and it contains $M^*$. So it contains $M^{*1/p^\infty}$ and its closure. This closure contains $M^{1/p^\infty}$, which is dense in $P$. So $P$ is also the completion of $M^{*1/p^\infty}$.

Assume that $N \ne M^*$, and take $u \in N \setminus M^*$.

Case 1: $u \in M^{*1/p^n}$ for some $n$. Then $M^*(u)$ is finite over $M^*$, so it is complete by (F1), and it has the $p$-degree $p^{e^*}$ by Lemma 6.2.1. So $M^*(u) \in \mathcal{S}$. This contradicts the maximality of $M^*$.

Case 2: $u \notin M^{*1/p^n}$ for each $n$. If $e^* = 0$, then $M^*$ is perfect and complete, and it contains $M$. So it contains $M^{1/p^\infty}$ and its closure $P$. Then $M^* = N = P$, and there is no $u$. So $e^* \ge 1$ in this case. Let $N'$ be the closure of $M^*(u)$ in $N$. It is complete, and $M^*(u) \subseteq N' \subseteq P$. By Lemma 6.8.5 for $M^*$, the family $b^*$ is not $p$-independent in $N'$. So $[N'^p(b^*) : N'^p] \le p^{e^* - 1}$, and $[N'^p(b^*, u) : N'^p] \le p^{e^*}$. The field $N'^p(b^*, u)$ is finite over the complete field $N'^p$, so it is closed. It contains $M^{*p}(b^*) = M^*$ and $u$. So it contains $M^*(u)$ and its closure $N'$, and so it is $N'$. So $[N' : N'^p] \le p^{e^*} \le p^e$, and $N' \in \mathcal{S}$. Since $u \in N' \setminus M^*$, this contradicts the maximality of $M^*$.

So $N = M^*$, and $[N : N^p] = p^{e^*} \le p^e$. $\square$

For $M = k((x))$ the theorem says that each complete field between $k((x))$ and the completion of the perfect closure of $k((x))$ has the $p$-degree at most $p$.

### The closure of an algebraic closure

**Lemma 6.8.7 (the almost trace).** Let $M'$ be a perfect henselian valued field of rank one and characteristic $p$, and let $\bar M$ be an algebraic closure of $M'$ with the extension of $\nu$. Let $\alpha \in \bar M$, and let $\Delta = \min_\sigma\nu(\sigma\alpha - \alpha)$, the minimum over $\sigma \in \operatorname{Aut}(\bar M | M')$. Then for each $\varepsilon > 0$ there is $a \in M'$ with $\nu(\alpha - a) \ge \Delta - \varepsilon$.

Status: a known fact. We give the proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* The element $\alpha$ has finitely many conjugates over $M'$, so the minimum exists. If $\alpha \in M'$, take $a = \alpha$. Let $L = M'(\alpha)$. It is finite over $M'$, and separable, because $M'$ is perfect. It is perfect, because it is algebraic over a perfect field. The trace $\operatorname{Tr} = \operatorname{Tr}_{L | M'}$ of a finite separable extension is not the zero map [Lan02, Chapter VI, Section 5], and it is $M'$-linear. So there is $c_1 \in L$ with $\operatorname{Tr}(c_1) = 1$. For $n \ge 0$ let $c = c_1^{1/p^n} \in L$. The trace is the sum $\sum_\sigma\sigma$ over the embeddings $\sigma$ of $L$ in $\bar M$ over $M'$. So $\operatorname{Tr}(c)^{p^n} = (\sum_\sigma\sigma c)^{p^n} = \sum_\sigma\sigma(c_1) = 1$, and $\operatorname{Tr}(c) = 1$, because $\operatorname{Tr}(c) \in M'$ and the Frobenius map is injective. Also $\nu(c) = \nu(c_1)/p^n$. Take $n$ with $\nu(c) \ge -\varepsilon$. Put $a = \operatorname{Tr}(c\alpha) \in M'$. Then

$$a - \alpha = \sum_\sigma\sigma(c)\,\sigma(\alpha) - \alpha\sum_\sigma\sigma(c) = \sum_\sigma\sigma(c)(\sigma\alpha - \alpha).$$

Each embedding $\sigma$ is the restriction of an element of $\operatorname{Aut}(\bar M | M')$. The field $M'$ is henselian, so the valuation has exactly one extension to $\bar M$, and $\nu \circ \sigma = \nu$. So $\nu(\sigma c) = \nu(c) \ge -\varepsilon$ and $\nu(\sigma\alpha - \alpha) \ge \Delta$. So $\nu(a - \alpha) \ge \Delta - \varepsilon$. $\square$

**Proposition 6.8.8 (the invariants of the closure).** Let $(H, \nu)$ be a henselian valued field of rank one and characteristic $p$. Let $\bar H$ be an algebraic closure of $H$, and let $\Omega_H$ be the completion of $\bar H$. Let $K \subseteq H$ be a subfield, let $\tilde K$ be the algebraic closure of $K$ in $\Omega_H$, and let $C$ be the closure of $\tilde K$ in $\Omega_H$. Put $M = \tilde K \cap H$. If $H \subseteq C$, then $H$ lies in the closure of the perfect closure $M^{1/p^\infty} \subseteq \tilde K$ of $M$.

Status: a claim with a written proof. It is a form in characteristic $p$ of the theorem of Ax, Sen and Tate (see the notes and references). It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

This statement is not in Lean.

*Proof.* The field $\bar H$ is algebraically closed, so each element of $\Omega_H$ that is algebraic over $H$ lies in $\bar H$. So $\tilde K \subseteq \bar H$. An element of $H$ that is algebraic over $M$ is algebraic over $K$, so it lies in $M$. So $M$ is relatively algebraically closed in the henselian field $H$, and so $M$ is henselian (quoted [Kuh-book]). Let $M' = M^{1/p^\infty}$. It is a subfield of $\tilde K$, because $\tilde K$ is perfect. It is perfect. It is henselian, because it is algebraic over $M$: an algebraic closure of $M'$ is an algebraic closure of $M$, and the valuation of $M$ has exactly one extension to it. Let $G_M = \operatorname{Aut}(\tilde K | M)$. Each element of $G_M$ fixes $M'$, because an element of $M'$ is the only root of its minimal polynomial over $M$. So $G_M = \operatorname{Aut}(\tilde K | M')$, and $\tilde K$ is an algebraic closure of $M'$. Each $\sigma \in G_M$ is an isometry, because $M$ is henselian. The field $\tilde K$ is dense in the complete field $C$. So, as in the proof of Lemma 6.6.2, part 2, $\sigma$ has exactly one continuous extension $\hat\sigma \colon C \to C$, and $\hat\sigma$ is an isometry.

Step 1: $\hat\sigma$ fixes $H$ pointwise. Let $M^s$ be the separable closure of $M$ in $\tilde K$. Then $M^s | M$ is a Galois extension, and $\tilde K$ is purely inseparable over $M^s$. We have $M^s \cap H = M$, because an element of $H$ that is algebraic over $K$ lies in $M$. So the restriction map $\operatorname{Gal}(M^sH | H) \to \operatorname{Gal}(M^s | M)$ is an isomorphism [Lan02, Chapter VI, Section 1]. Here $M^sH$ is the compositum in $\bar H$. Let $\tau_0 \in \operatorname{Gal}(M^sH | H)$ be the element that restricts to $\sigma|_{M^s}$, and extend $\tau_0$ to an automorphism $\tau$ of $\bar H$ over $H$. The field $H$ is henselian, so $\tau$ is an isometry. The map $\tau$ fixes $K$, so it maps $\tilde K$ onto $\tilde K$. We have $\tau|_{\tilde K} = \sigma$. Indeed, both agree on $M^s$. For $y \in \tilde K$ there is $e$ with $y^{p^e} \in M^s$, so $\tau(y)^{p^e} = \sigma(y)^{p^e}$, and $\tau(y) = \sigma(y)$. The isometry $\tau$ has a continuous extension $\hat\tau$ to $\Omega_H$, because $\bar H$ is dense in $\Omega_H$. The maps $\hat\tau$ and $\hat\sigma$ are continuous on $C$ and agree on the dense subset $\tilde K$, so they agree on $C$. For $u \in H \subseteq C$ we get $\hat\sigma u = \tau u = u$.

Step 2. Let $u \in H$, and let $B$ be a real number. Take $\alpha \in \tilde K$ with $\nu(u - \alpha) > B$. For $\sigma \in G_M$ we have $\sigma\alpha - \alpha = \hat\sigma(\alpha - u) + (u - \alpha)$ by Step 1. Both terms have a value greater than $B$, because $\hat\sigma$ is an isometry. So $\Delta > B$ in Lemma 6.8.7, for the field $M'$, its algebraic closure $\tilde K$ and the element $\alpha$. The lemma with $\varepsilon = 1$ gives $a \in M'$ with $\nu(\alpha - a) > B - 1$. So $\nu(u - a) > B - 1$. This holds for each $B$, so $u$ lies in the closure of $M'$. $\square$

**Theorem 6.8.9 (the closure bounds the $p$-degree).** Let $k$ be a perfect field of characteristic $p$, let $(H, \nu)$ be a henselian valued field of rank one that contains $k$, and let $z_1, \dots, z_m \in H$. Use the notation of Proposition 6.8.8 for $K = k(z)$, and assume that $H \subseteq C$. Let $\hat H$ be the closure of $H$ in $\Omega_H$, and let $P$ be the closure of $M^{1/p^\infty}$ in $\Omega_H$. Then $\hat M \subseteq \hat H \subseteq P$, and

$$[\hat H : \hat H^p] \le [\hat M : \hat M^p] \le [M : M^p] \le p^m.$$

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. One line of the proof, on the valuation of $K$, is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The valuation is not trivial on $K$. Indeed, otherwise it is trivial on $\tilde K$, because $\tilde K$ is algebraic over $K$. Then $\tilde K$ is closed in $\Omega_H$, so $C = \tilde K$, and $H \subseteq C$ has a trivial valuation. This is false. So $M \supseteq K$ and all fields below have rank one.

The field $M$ is algebraic over $K$. Let $u_0, \dots, u_m \in M$. Let $z'$ be a subfamily of $z$ that is a transcendence basis of $K$ over $k$, with $r \le m$ elements. The field $M_0 = K(u_0, \dots, u_m)$ is finite over $k(z')$. So $[M_0 : M_0^p] = [k(z') : k(z')^p] = p^r \le p^m$ by Lemma 6.2.1, because $k$ is perfect. So $u_0, \dots, u_m$ are not $p$-independent in $M_0$. Since $M_0^p \subseteq M^p$, they are not $p$-independent in $M$. So a $p$-basis $c$ of $M$ has at most $m$ elements, and $[M : M^p] \le p^m$. The field $\hat M^p(c)$ is finite over the complete field $\hat M^p$, so it is closed. It contains $M^p(c) = M$, so $\hat M = \hat M^p(c)$, and $[\hat M : \hat M^p] \le [M : M^p]$.

By Proposition 6.8.8, $H \subseteq P$, so $\hat H \subseteq P$. Also $M \subseteq H$ gives $\hat M \subseteq \hat H$. The field $\Omega_H$ is algebraically closed by (F6), so it is perfect. The inverse of its Frobenius map multiplies the values by $1/p$, so it is continuous. It maps $M^{1/p^\infty}$ onto itself, so it maps $P$ into $P$, and $P$ is perfect. The field $P$ is perfect and closed, and it contains $\hat M$, so it contains $\hat M^{1/p^\infty}$. So $M^{1/p^\infty} \subseteq \hat M^{1/p^\infty} \subseteq P$, and $P$ is the completion of $\hat M^{1/p^\infty}$. Theorem 6.8.6 for $\hat M \subseteq \hat H \subseteq P$ gives $[\hat H : \hat H^p] \le [\hat M : \hat M^p]$. $\square$

**Corollary 6.8.10 (the closure and the $p$-degree).** Let $(F, \nu)$ be in the Setting, and let $z \in F^m$ with $F \subseteq C_z$. Then $d \le m$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $H = F^h = h_\Omega(F)$. It is algebraic over $F$, and $C_z$ is algebraically closed, so $H \subseteq C_z$. Let $\bar H$ be the algebraic closure of $H$ in $\Omega$, and let $\Omega_H$ be the closure of $\bar H$ in $\Omega$. Then $\Omega_H$ is complete, and $\bar H$ is dense in it, so $\Omega_H$ is a completion of an algebraic closure of $H$. The field $\widetilde{k(z)}$ is algebraic over $k(z) \subseteq H$, so it lies in $\bar H$. So it is the algebraic closure of $k(z)$ in $\Omega_H$, and its closure in $\Omega_H$ is $C_z$. The field $F$ is dense in $H$, so the closure of $H$ is $\hat F$. The field $k$ is algebraically closed, so it is perfect. Theorem 6.8.9 with this $\Omega_H$ gives $[\hat F : \hat F^p] \le p^m$. $\square$

The corollary does not ask that the values of $z$ are linearly independent over $\mathbb{Q}$, and it does not ask that $z$ is algebraically independent over $k$.

### Analytically bounded generators

We use the notions of Section 3.52: the Hasse derivatives, a bound (Definition 3.52.3) and the distances $\Lambda_i$ (Lemma 3.52.9).

**Proposition 6.8.11 (bounded generators are $p$-independent in the completion).** Let $k$ be a perfect field of characteristic $p$, let $\zeta = (\zeta_0, \dots, \zeta_n)$ be algebraically independent over $k$, let $E = k(\zeta)$, and let $\nu$ be a valuation of rank one of $E$ such that $(\zeta, \nu)$ is analytically bounded. Then $\zeta$ is $p$-independent in the completion $\hat E$, and $[\hat E : \hat E^p] = p^{n+1}$.

Status: a claim with a written proof, from Theorem 3.52.6. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $\hat E^p$ is the image of the complete field $\hat E$ under the Frobenius map, which multiplies the values by $p$. So $\hat E^p$ is complete. The field $\hat E^p(\zeta)$ is finite over $\hat E^p$, because $\zeta_i^p \in \hat E^p$. So it is closed in $\hat E$ by (F1). It contains $k = k^p$ and $\zeta$, so it contains $E$, and so it is $\hat E$. So the monomials $\zeta^\alpha$ with $0 \le \alpha_i < p$ span $\hat E$ over $\hat E^p$. So $[\hat E : \hat E^p] \le p^{n+1}$, with equality if and only if $\zeta$ is $p$-independent in $\hat E$.

Assume that $\zeta$ is not $p$-independent in $\hat E$. Then some $\zeta_i$ lies in $\hat E^p(\zeta_j : j \ne i)$. Definition 3.52.3 does not change when we renumber the $\zeta_j$, so we can take $i = 0$. Write $\zeta'' = (\zeta_1, \dots, \zeta_n)$ and $\zeta_0 = \sum_\beta b_\beta^p\,\zeta''^\beta$ with $b_\beta \in \hat E$, the sum over $\beta \in \{0, \dots, p - 1\}^n$. Let $C = (C_0, \dots, C_n)$ be a bound. The field $E$ is dense in $\hat E$, so there are $a_\beta \in E$ with $\nu((a_\beta^p - b_\beta^p)\zeta''^\beta) > C_0$ for each $\beta$. Let $\zeta'_0 = \sum_\beta a_\beta^p\,\zeta''^\beta$. Then $\nu(\zeta'_0 - \zeta_0) > C_0$, and $\zeta'_0$ lies in $E_1 = E^p(\zeta'') = k(\zeta_0^p, \zeta_1, \dots, \zeta_n)$, because $E^p = k(\zeta_0^p, \dots, \zeta_n^p)$. Let $L$ be the henselization of $E$ of Section 3.52. Theorem 3.52.6 applies to $\zeta' = (\zeta'_0, \zeta_1, \dots, \zeta_n) \in L^{n+1}$, because $\nu(\zeta'_0 - \zeta_0) > C_0$ and $\zeta'_i = \zeta_i$ for $i \ge 1$. It gives $h_L(k(\zeta')) = L$. We have $k(\zeta') \subseteq E_1 \subseteq L$, so $h_L(E_1) = L$ by Lemma 3.52.1, part 2. So $L$ is a henselization of $E_1$, and so it is separable algebraic over $E_1$ by fact (a) of Section 3.45. So $\zeta_0$ is separable over $E_1$. But $\zeta_0^p \in E_1$ and $\zeta_0 \notin E_1$, so $\zeta_0$ is purely inseparable of degree $p$ over $E_1$. This is a contradiction. $\square$

Remark 3.52.7 uses this argument in a special case.

**Theorem 6.8.12 (the analytic bound and the $p$-degree).** Let $(F, \nu)$ be in the Setting, and let $\zeta = (\zeta_0, \dots, \zeta_m) \in (F^h)^{m+1}$ be algebraically independent over $k$. Give $E = k(\zeta)$ the restriction of $\nu$. Then $(\zeta, \nu)$ is analytically bounded if and only if $d = m + 1$. If $d = m + 1$, then the distances $\Lambda = (\Lambda_0, \dots, \Lambda_m)$ of Lemma 3.52.9 are finite, and $\Lambda$ is a bound.

Status: a claim with a written proof, from Theorem 6.8.9, Lemma 3.52.10 and Proposition 6.8.11. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text. The first paragraph of the proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $F^h$ is algebraic over $E$, because $\zeta$ is a transcendence basis of $F^h$ over $k$. So the valuation of $E$ is not trivial, and it has rank one, as Section 3.52 asks. The field $F_1 = F(\zeta) \subseteq F^h$ is finite over $F$, because $F^h$ is algebraic over $F$. It is finitely generated over $k$ and algebraic over $E$, so it is finite over $E$, say $F_1 = E(y_1, \dots, y_r)$. We have $F \subseteq F_1 \subseteq F^h \subseteq \hat F$, so the closure of $F_1$ is $\hat F$. Let $\hat E$ be the closure of $E$. The field $\hat E(y_1, \dots, y_r)$ is finite over $\hat E$, so it is closed by (F1). It contains $F_1$, so it is $\hat F$. So $\hat F$ is finite over $\hat E$, and $[\hat E : \hat E^p] = [\hat F : \hat F^p] = p^d$ by Lemma 6.2.1.

If $(\zeta, \nu)$ is analytically bounded, then $[\hat E : \hat E^p] = p^{m+1}$ by Proposition 6.8.11. So $d = m + 1$.

Let $d = m + 1$. Fix $i$, and let $K_i = k(\zeta_j : j \ne i)$. Lemma 3.52.9 defines $\Lambda_i$ with an algebraic closure $\bar K_i$ of $K_i$ and a valuation $\tilde\nu$ of $\bar K_i(\zeta_i)$ that extends $\nu$, and Lemmas 3.52.9 and 3.52.10 hold for each such choice. We choose $\tilde\nu$ as follows. The field $\bar K_i(\zeta_i)$ is algebraic over $E$, and $\Omega$ is algebraically closed, so there is an embedding $\varphi$ of $\bar K_i(\zeta_i)$ in $\Omega$ over $E$. Put $\tilde\nu = \nu \circ \varphi$. The image $\varphi(\bar K_i)$ is algebraically closed and algebraic over $K_i$, so it is $\tilde K_i$. So

$$\Lambda_i = \sup_{a \in \tilde K_i}\nu(\zeta_i - a).$$

Assume that $\Lambda_i = \infty$. Then $\zeta_i$ lies in the closure $C$ of $\tilde K_i$. The field $C$ is closed and algebraically closed by (F6), so $E = K_i(\zeta_i) \subseteq C$, and $H = h_\Omega(E) \subseteq C$, because $H$ is algebraic over $E$. Let $\Omega_H$ be the closure of the algebraic closure of $H$ in $\Omega$, as in the proof of Corollary 6.8.10. Then $\tilde K_i$ is the algebraic closure of $K_i$ in $\Omega_H$, and its closure in $\Omega_H$ is $C$. Theorem 6.8.9, for $H$ and the $m$ elements $\zeta_j$ with $j \ne i$, gives $[\hat H : \hat H^p] \le p^m$. The field $\hat E$ is henselian by (F5), so $H \subseteq \hat E$ by Lemma 3.52.1, part 1, and $\hat H = \hat E$. So $[\hat E : \hat E^p] \le p^m$. This contradicts $d = m + 1$. So each $\Lambda_i$ is finite, and Lemma 3.52.10 gives the bound $\Lambda$. $\square$

**Corollary 6.8.13 (the perturbation theorem when $d = m + 1$).** Let $(F, \nu)$ be in the Setting with $d = m + 1$.

1. Assume that there is $\zeta \in (F^h)^{m+1}$, algebraically independent over $k$, with $h_{F^h}(k(\zeta)) = F^h$, such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$. Then HR($F$) and M($F$) hold.
2. Let $F'$ be a field with $F \subseteq F' \subseteq F^h$ and $[F' : F] < \infty$, and assume that HR($F'$) holds. Then HR($F$) holds.
3. HR($F$) holds if and only if there is $\zeta$ as in part 1.

Status: a claim with a written proof. Parts 1 and 2 had one line by line check inside the project by a reader of the project who did not write them. No false step was found in part 1, and the repair of that check is in the proof of part 2. Part 3 is new in this text and had no check by a second person. The part on M($F$) has the quoted input of Theorem 3.52.13 through Proposition 3.50.7. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) By Theorem 6.8.12, $(\zeta, \nu)$ is analytically bounded. So Theorem 3.52.13 applies. It gives M($F$), and HR($F$) follows by Proposition 3.50.7.

(2) The field $F'$ is a finite extension of $F$ inside $F^h$, so it is in the Setting. HR($F'$) gives $x' \in F'^m$ with values that are linearly independent over $\mathbb{Q}$ and $t' \in F'$ with $k(x', t') \subseteq F' \subseteq k(x', t')^h$, that is, with an embedding of $F'$ in $k(x', t')^h$ over $k(x', t')$ that respects the valuations. So $F'$ is algebraic over $k(x', t')$, and $x', t'$ are algebraically independent over $k$. Lemma 3.52.1, part 4, with $H = F^h$, $E_1 = k(x', t')$ and $E_2 = F'$, gives $h_{F^h}(k(x', t')) = h_{F^h}(F')$. By Lemma 3.52.1, parts 0 and 2, $h_{F^h}(F') = h_{F^h}(F) = F^h$. So part 1 applies to $\zeta = (t', x')$.

(3) If $\zeta$ exists, part 1 gives HR($F$). Conversely, HR($F$) gives $x \in F^m$ and $t \in F$ as in part 2, with $F$ in place of $F'$. The proof of part 2 gives $h_{F^h}(k(x, t)) = F^h$, and $x, t$ are algebraically independent over $k$. So $\zeta = (t, x)$ is as in part 1. $\square$

So when $d = m + 1$, HR($F$) depends only on the henselian valued field $F^h$ over $k$.

### Five equivalent conditions

**Corollary 6.8.14 (the case $d \le m$).** Let $(F, \nu)$ be in the Setting. These conditions are equivalent.

1. $d \le m$.
2. There is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ and $F \subseteq C_x$.
3. There is $z \in F^m$ with $F \subseteq C_z$.
4. For some transcendence basis $\zeta$ of $F^h$ over $k$, $(\zeta, \nu)$ is not analytically bounded. Equivalently, this holds for each transcendence basis.
5. The completion $\hat F$ is not separable over $F$.

If they hold, then HR($F$) and M($F$) hold.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it. Items 1 to 4 were found correct. A second form of item 5 was found false and is not stated (Remark 6.8.15). No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Item 1 gives item 2 by Theorem 6.8.3. Item 2 gives item 3. Item 3 gives item 1 by Corollary 6.8.10. A transcendence basis of $F^h$ over $k$ has $m + 1$ elements, so items 1 and 4, in both forms, are equivalent by Theorem 6.8.12.

Items 1 and 5. Let $z$ be a $p$-basis of $F$. It has $m + 1$ elements by (F3), and it generates $\hat F$ over $\hat F^p$, by the proof of Lemma 6.8.1. So $d = m + 1$ if and only if $z$ is $p$-independent in $\hat F$. The monomials $z^\alpha$ with exponents less than $p$ are a basis of $F$ over $F^p$. So $z$ is $p$-independent in $\hat F$ if and only if $F$ and $\hat F^p$ are linearly disjoint over $F^p$. The Frobenius map is an isomorphism of $\hat F$ onto $\hat F^p$, and it maps $F^{1/p}$ onto $F$ and $F$ onto $F^p$. So this holds if and only if $\hat F$ and $F^{1/p}$ are linearly disjoint over $F$. By the criterion of MacLane [Mat, Section 26], this holds if and only if $\hat F$ is separable over $F$.

The last claim is Theorem 6.8.3. $\square$

**Remark 6.8.15 (a condition that is stronger).** If $F \cap \hat F^p \ne F^p$, then $d \le m$. Indeed, take $u \in F \cap \hat F^p$ with $u \notin F^p$. By Lemma 3.55.5, part 3, $u$ is a part of a $p$-basis $(u, c_1, \dots, c_m)$ of $F$. This $p$-basis generates $\hat F$ over $\hat F^p$, by the proof of Lemma 6.8.1, and $u \in \hat F^p$. So $\hat F = \hat F^p(c_1, \dots, c_m)$, and $d \le m$.

The converse is false. Let $p = 2$ and $m = 1$. Let $e_0, e_1 \in k[[x]]$ be such that $x, e_0, e_1$ are algebraically independent over $k$. Put $t = e_0^2 + xe_1^2$ and $F = k(x, t) \subseteq k((x))$, with the valuation $\nu$ of $k((x))$ by the order in $x$. Then $F$ is in the Setting with $m = 1$, and $\hat F = k((x))$, because $k(x) \subseteq F$ is dense in $k((x))$. So $d = 1 = m$. We show that $F \cap \hat F^2 = F^2$.

The field $k$ is perfect, so $\hat F^2 = k((x^2))$, and $k((x)) = k((x^2)) \oplus x\,k((x^2))$. Let $u \in F$. The elements $1, x, t, xt$ are a basis of $F$ over $F^2$, because $(x, t)$ is a $p$-basis of $F$ by (F3). So $u = a + bx + ct + gxt$ with $a, b, c, g \in F^2 \subseteq k((x^2))$. Also $e_0^2, e_1^2 \in k((x^2))$. So

$$u = (a + ce_0^2 + gx^2e_1^2) + x(b + ce_1^2 + ge_0^2),$$

and the first summand lies in $k((x^2))$. So $u \in \hat F^2$ if and only if $b + ce_1^2 + ge_0^2 = 0$. Let $\beta, \gamma, \delta \in F$ be the square roots of $b, c, g$. Then this condition is $(\beta + \gamma e_1 + \delta e_0)^2 = 0$, that is, $\beta + \gamma e_1 + \delta e_0 = 0$. The element $e_1^2 = (t + e_0^2)/x$ lies in $k(x, t, e_0)$, so $k(x, t, e_0)$ has the transcendence degree 3 over $k$, and $e_0$ is transcendental over $F$.

Assume that $\gamma \ne 0$. Then $e_1 = (\beta + \delta e_0)/\gamma$, so $e_1^2 = (\beta^2 + \delta^2e_0^2)/\gamma^2$. Also $e_1^2 = (t + e_0^2)/x$. Both sides are polynomials in $e_0$ over $F$, and $e_0$ is transcendental over $F$. The coefficients of $e_0^2$ give $\delta^2/\gamma^2 = 1/x$. So $\delta \ne 0$ and $x = (\gamma/\delta)^2 \in F^2$. This is false, because $\nu(x) = 1$ is odd. So $\gamma = 0$. Then $\beta + \delta e_0 = 0$, and so $\delta = 0$ and $\beta = 0$, because $e_0$ is transcendental over $F$. So $b = c = g = 0$, and $u = a \in F^2$. So $F \cap \hat F^2 = F^2$, although $d \le m$.

Status: a claim with a written proof. The example was found in the line by line check of this section. The writer of this text repeated its computation, and it had no other check by a second person. The proof of the first claim is new in this text and had no check by a second person.

This statement is not in Lean.

### The open case

By Corollary 6.8.14 and Theorem 6.8.3, HR($F$) can fail only when $d = m + 1$, that is, when $\hat F$ is separable over $F$. Then no $m$ elements $z$ of $F$ have $F \subseteq C_z$.

**Problem 6.8.16 (HR-an, the open case in henselian form).** Let $(F, \nu)$ be in the Setting, and assume that $\hat F$ is separable over $F$. Show that there is $\zeta \in (F^h)^{m+1}$ such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$ and $F^h$ is the henselization of $k(\zeta)$, that is, $h_{F^h}(k(\zeta)) = F^h$.

Status: open.

This statement is not in Lean.

Consider the statement that HR($F$) holds for each $(F, \nu)$ in the Setting. For $s = m$, Theorem 5.1.1 gives M($F$), and so HR($F$) by Proposition 3.50.7. For $s < m$ and $m \ge 3$, HR($F$) is Problem 6.1.2 in the form of Proposition 3.50.7. By this section, the statement for all fields of the Setting is equivalent to the statement of Problem 6.8.16. Indeed, a field with $d \le m$ has HR($F$) by Theorem 6.8.3. A field with $d = m + 1$ is a field with $\hat F$ separable over $F$ by Corollary 6.8.14, and for it HR($F$) is equivalent to the existence of $\zeta$ by Corollary 6.8.13, part 3. If $h_{F^h}(k(\zeta)) = F^h$, then $F^h$ is algebraic over $k(\zeta)$, so $\zeta$ is algebraically independent over $k$.

For a field $(F, \nu)$ of Problem 6.8.16 these facts hold.

- Each transcendence basis $\zeta$ of $F^h$ over $k$ has finite distances $\Lambda_0, \dots, \Lambda_m$ in Lemma 3.52.9, with the choice of $\tilde\nu$ of the proof of Theorem 6.8.12. The Hasse derivatives of $k(\zeta)$ satisfy the bound of Definition 3.52.3 with $C = \Lambda$. Let $L = h_{F^h}(k(\zeta))$. Then each $\zeta' \in L^{m+1}$ with $\nu(\zeta'_i - \zeta_i) > \Lambda_i$ for each $i$ has $h_L(k(\zeta')) = L$ (Theorem 6.8.12 and Theorem 3.52.6).
- HR($F$) is equivalent to: $h_{F^h}(k(\zeta)) = F^h$ for some $\zeta \in (F^h)^{m+1}$ such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$ (Corollary 6.8.13, part 3).
- A finite extension inside $F^h$ does not change the question. Let $F \subseteq F' \subseteq F^h$ with $[F' : F] < \infty$. Then $F'$ is in the Setting, its completion is $\hat F$, and $h_{F^h}(F') = F^h$ (Lemma 3.52.1, parts 0 and 2). So Corollary 6.8.13, part 3, for $F$ and for $F'$ shows that HR($F$) holds if and only if HR($F'$) holds.

**Remark 6.8.17 (a result after a finite extension of the base).** In a related setting, F.-V. Kuhlmann proves henselian rationality after a finite extension of the base: for $K = k(x)$ there is a finite extension $L$ of $K$ such that $F.L | L$ is henselian rational (F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508). We quote the statement only in this form. We did not check it line by line, and we did not compare its hypotheses with the Setting. Corollary 6.8.13, part 2, lets HR($F$) come down from a finite extension of $F$ inside $F^h$. A field $F.L$ of this kind need not lie in $F^h$, and this section does not treat that case.

Status: quoted. It was not checked line by line, and it is not used in the proofs.

This statement is not in Lean.

### Answers to the questions of Section 6.6

- Question 6.6.13, second part: yes. If $F \subseteq C_x$ for some $x \in F^m$, then $d \le m$ (Corollary 6.8.10). The corollary does not need that the values of $x$ are linearly independent over $\mathbb{Q}$.
- Question 6.6.15: yes. The condition $F \subseteq C_x$ gives $d \le m$ by Corollary 6.8.10, and then Theorem 6.8.3 gives $x' \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, with $F \subseteq C_{x'}$.
- Question 6.6.13, first part: by Theorem 6.8.3 the answer is no as soon as there is a field in the Setting with $s < d \le m$. For such a field Theorem 6.8.3 gives $x$ with $F \subseteq C_x$, and $d \ne s$. This section gives no such field. Theorem 6.10.20 gives one with $m = 1$, $s = 0$, $d = 1$ and $F \subseteq C_x$, so the answer is no.
- Question 6.6.14: this section does not treat it.

Theorem 6.8.3 also gives M($F$) for the fields of Question 6.5.5 with $d \le m$. So that question stays open only for the fields with $d = m + 1$.

### What this section does not prove

- It does not prove HR($F$) when $d = m + 1$, and so it does not prove HR($F$) for each field of the Setting. Problem 6.8.16 is open.
- It does not solve Problem 6.1.2. It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not prove M($F$) without the input of Corollary 6.6.8 and of Theorem 3.52.13: Proposition 3.50.7, Theorem 3.47.2 in case (a) and Lemma 3.45.8. When $\Gamma_F$ is not finitely generated, case (a) of that theorem has no literature support known to the project.
- It gives no field in the Setting with $s < d \le m$. So it does not answer the first part of Question 6.6.13, and it gives no field for which Theorem 6.8.3 gives HR($F$) and Theorem 6.6.7 does not.
- It does not answer Question 6.6.14, and it does not compute $d$ for a given field, apart from the field of Remark 6.8.15.

### Status

- Lemmas 6.8.1, 6.8.2, 6.8.4 and 6.8.5, Theorems 6.8.3, 6.8.6, 6.8.9 and 6.8.12, Propositions 6.8.8 and 6.8.11, Corollaries 6.8.10 and 6.8.13 and items 1 to 4 of Corollary 6.8.14 are claims with a written proof. Lemma 6.8.7 is a known fact with a proof. They had a line by line check by a reader of the project who did not write them, and the repairs of that check are in the text. No outside expert has read them, and they are not in a journal.
- The repairs of that check are these. In the proof of Corollary 6.8.10, $\Omega_H$ is the closure in $\Omega$ of the algebraic closure of $H$, so that it contains $C_z$. In the proof of Theorem 6.8.12, $\tilde\nu$ is chosen through an embedding in $\Omega$, so that no conjugacy of the extensions of $\nu$ is needed. Corollary 6.8.13, part 2, has a new proof through Lemma 3.52.1. A second form of item 5 of Corollary 6.8.14, $F \cap \hat F^p \ne F^p$, was false, and Remark 6.8.15 gives the counterexample.
- These parts are new in this text and had no check by a second person: the line on the valuation of $K$ in the proof of Theorem 6.8.9, the first paragraph of the proof of Theorem 6.8.12, part 3 of Corollary 6.8.13, the proof of item 5 of Corollary 6.8.14 as written here, the first claim of Remark 6.8.15, and the three facts after Problem 6.8.16.
- The quoted facts are the equivalence of norms on a vector space of finite dimension over a complete field of rank one, the fact that a relatively algebraically closed subfield of a henselian field is henselian, the restriction isomorphism of Galois groups, the trace of a finite separable extension, and the criterion of MacLane. Remark 6.8.17 is quoted and not checked.
- M($F$) in Theorem 6.8.3 and in Corollary 6.8.13 depends on Proposition 3.50.7, on Theorem 3.47.2 in case (a), and on Lemma 3.45.8.
- Problem 6.8.16 is open. Section 6.10 answers the first part of Question 6.6.13 and Question 6.6.14.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

Proposition 6.8.8 is a form in characteristic $p$ of the theorem of Ax, Sen and Tate on the invariants of the Galois group in the completion of an algebraic closure. Ax proves the theorem in J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417 to 428. The proof here with an almost trace works because a perfect field of characteristic $p$ has elements of trace $1$ with a value near $0$. We did not compare the proof with the paper. Lemma 6.8.7 is a known fact. We know no source for Theorems 6.8.3, 6.8.6 and 6.8.12 in this form. This was not checked against the literature in full, and it does not show that they are new.

- N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2. Used: the equivalence of norms in Lemma 6.8.4.
- S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984, Section 2.3.3. Used: the equivalence of norms in Lemma 6.8.4, as a second source.
- J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417 to 428. Not used. Cited for Proposition 6.8.8.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Not used in the proofs. Quoted in Remark 6.8.17, and not checked line by line.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and algebraic closures, through (F1), (F5) and (F6), and the fact that a relatively algebraically closed subfield of a henselian field is henselian, in Proposition 6.8.8.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter VI, Section 1 (the restriction isomorphism of Galois groups) in Proposition 6.8.8, and Chapter VI, Section 5 (the trace) in Lemma 6.8.7.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases and the criterion of MacLane for separability), through (F3), Lemma 3.55.5 and Corollary 6.8.14.
