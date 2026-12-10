---
title: "Separable steps on cell 2: presentations and minimal steps"
nodes: []
sources: [EP, Kuh10, Mat86]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Separable steps on cell 2: presentations and minimal steps

Section 9.99 reduced the case $\tau = 2$ of T5-HR to two statements: (SEP-NG)$_{\tau=2}$ and (SEP) on cell 2 (Theorem 9.99.7). Section 9.112 closed the case $\tau = 1$ by a descent to one coordinate, and Proposition 9.112.14 showed that this descent gives nothing at $\tau = 2$. This section studies (SEP) on cell 2 directly. Its subject is the finite separable immediate extensions $L$ of $N_2 = h(k(x, t_1, t_2))$, and by Theorem 9.99.7 only the minimal ones matter.

The section does not prove (SEP). It does five things. First, it replaces HR by a density condition of the right size: at $\tau = 2$ the field $L$ is HR if and only if some subfield $k(x, a, b)$ is dense in $L$. This is a reformulation, not a proof, but it makes clear where the difficulty is. The first order (Jacobian) condition always holds, so the difficulty is in the approximation. Second, it sorts the minimal steps. A minimal step is an Artin-Schreier step exactly when it is Galois. The other minimal steps exist, and we give their exact form: one twisted equation $cX^q - X = u$ over $N_2$. Third, it collects the known sufficient conditions for an Artin-Schreier step and shows that they all reduce to one: the class of the step meets the first level of some presentation of $N_2$. Fourth, it gives a family of steps in the failure mode (F-P) that are HR all the same, and a set of tools (a root location lemma, a finite precision criterion, a reduced odd part on the Hahn field) for the classes that the known conditions do not reach. Fifth, it settles two test families. The class of $r_1t_1^p + r_2t_2^p$ is never a defect class for monomial coefficients outside $p\Gamma$, and it is HR in two regions and, for $p$ odd under a $p$-adic condition, on the data of Theorem 9.28.23. For the non-Galois steps of degree $p$ it proves the twisted form of Theorem 9.28.27 directly over $N_2$, with no tame descent.

We prove these things.

- The density criterion (Theorem 9.116.2). For $L$ finite over $N_2$ and $a, b \in L$, $L = h(k(x, a, b))$ if and only if $k(x, a, b)$ is dense in $L$. Example 9.116.3 shows that the closure must be the topological one.
- The first order condition (Proposition 9.116.5). Every Artin-Schreier class contains an element $w$ with a nonzero Jacobian against $t_1$ or $t_2$. A tame descent with generators inside $L$ is free (Lemma 9.116.6).
- The minimal steps (Lemma 9.116.7, Theorem 9.116.9). A minimal step has degree $p^a$. It is an Artin-Schreier step if and only if it is Galois. For such a step $L = N_2(\theta)$, HR is a statement about the finitely generated field $G = k(x, t_1, t_2, \theta)$.
- The descent question (Proposition 9.116.10). For an Artin-Schreier step, Question 9.102.36 has a positive answer if and only if (Alt1') holds for some presentation of $N_2$. Then the step is HR, relative to Theorem 4.1.2.
- The alternatives collapse (Propositions 9.116.11 to 9.116.13, Theorem 9.116.14). Every known sufficient condition for an Artin-Schreier step gives (Alt1') for some presentation, or is a tame descent. The open case of the Galois minimal steps is exactly: (Alt1') fails for every presentation, and no tame descent applies.
- The non-Galois minimal steps (Theorems 9.116.15 and 9.116.17). Each one is $N_2(X)$ with $cX^q - X = u$, $q = p^a$, $c$ a monomial of $K_0$ and $u \in F$. The group of the Galois closure is $\mathbb{F}_q \rtimes \mu_d$. Such steps exist for each $q \ge 3$ at $\tau = 2$.
- The descent tools for these steps (Lemma 9.116.18, Propositions 9.116.19 to 9.116.22, Question 9.116.23). Twisted forms of (a), (Alt3) and (Alt1') give HR. After the tame base change the class is an eigenclass with a nontrivial character, so Lemma 9.26.15 applies at no step.
- An (F-P) family that is HR (Theorem 9.116.25). Over the data of Theorem 9.28.23 there are defect steps for which (C-step) fails in the mode (F-P) and (Alt1') fails for $(t_1, t_2)$, but (Alt1') holds for another presentation.
- Tools for the residual classes (Lemma 9.116.27 to Proposition 9.116.40): a root location test for generators, a frame form of (C-step) over any first level, a finite precision form of HR, the reduced odd part $R_H$ on the Hahn field, the shape of an infinite peeling, and the grading after a tame base change. Question 9.116.41 states the open case in one line.
- The additive class (Lemma 9.116.42 to Remark 9.116.50). For $g = r_1t_1^p + r_2t_2^p$ with $r_i \in K_0$, the class contains $f_1(t_1) + f_2(t_2)$ with $f_i = a_iT + r'_iT^p$. If $a_1 = a_2 = 0$, it is not a defect class. If $a_i \ne 0$ and $r'_i$ is small, the step is HR. On the data of Theorem 9.28.23 with $p$ odd, every such defect step is HR under the condition (ZG) on the exponents of $t_2$.
- The twisted Theorem 9.28.27 in degree $p$ (Theorem 9.116.51 to Proposition 9.116.55). For $cX^p - X = u$ not Galois, twisted (a), twisted (Alt3) and twisted (Alt1') are equivalent, twisted (Alt2') implies them, and each gives HR with no tame descent. A homogeneous t-coordinate at a negative frame supremum gives twisted (a).

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No proof uses (TERM) or (PURE).

### Setting

We keep the setting of Section 9.99. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ has values that form a basis of $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ (condition (C1)), and $K_0 = k(x)$. The valuation $\nu$ has rank one. The field $\tilde\Omega$ is an algebraic closure of $\hat F$ with the unique extension of $\nu$, and $\mathbb{M}$ is its completion, the big field of Section 9.8.

The data. The data $(x, t_1, t_2)$ are data of T5-R in cell 2 with $\lambda_1 < \infty$: the element $t_2$ has the transcendental approximation type over $N_1$ (Definition 9.24.17, part 5). We put $F = k(x, t_1, t_2)$, $N_1 = h(k(x, t_1))$, $E_2 = h(k(x, t_2))$ and $N_2 = h(F)$. By (T2) of Section 9.99, $\tau(F) = 2$. So $[\hat F : \hat F^p] = p^{m+2}$, and the two coordinate derivations are continuous (Theorem 9.93.7). By Corollary 9.60.6, part 1, both distances $\lambda_1$ and $\lambda_2$ are finite.

Words. A field $L$ with $K_0 \subseteq L \subseteq \tilde\Omega$ is *HR* if $L = h(k(x, a, b))$ for some $a, b \in L$ (Definition 9.99.1, part 1). A *presentation* of $N_2$ is a pair $(a, b)$ of elements of $N_2$ with $N_2 = h(k(x, a, b))$. Its *first level* is $E_a = h(k(x, a))$. A *minimal step* is a finite separable immediate extension $L \ne N_2$ of $N_2$ with no field strictly between $N_2$ and $L$ (Definition 9.99.1, part 4). We write $\wp(X) = X^p - X$, and $[g]_B = g + \wp(B)$ for the Artin-Schreier class of $g$ over a field $B$. The words *trivial*, *ramified* and *defect class* are those of Lemma 9.28.1. The sets $\mathrm{Gen}(N_2)$ and $\mathrm{Gen}_y(L_i)$, the alternatives (Alt1'), (Alt2'), (Alt3), and the conditions (a), (b), (c) are those of Definition 9.28.26 and Theorem 9.28.27.

Closures. For a subfield $A \subseteq \mathbb{M}$ we write $\hat A$ for its topological closure in $\mathbb{M}$, and we say that $A$ is *dense* in a field $L \supseteq A$ if $L \subseteq \hat A$. This closure is not the field $\operatorname{cl}(A)$ of Definition 9.8.1, which is the closure of the algebraic closure of $K_0(A)$. Example 9.116.3 shows that the difference matters. In this section $\operatorname{cl}$ appears only in that example.

The derivations. Let $\partial_1, \partial_2$ be the derivations of $\hat F$ over $\hat F^p(x)$ with $\partial_i(t_j) = \delta_{ij}$. They exist because $(x, t_1, t_2)$ is a $p$-basis of $\hat F$ (Lemma 9.116.1), and a derivation over $K^p$ can be given freely on a $p$-basis of $K$ [Mat86, Theorem 26.5]. For $L/N_2$ finite separable they extend uniquely to $\hat L$, because $\hat L/\hat F$ is then finite separable. For $a, b \in \hat L$ we put $J(a, b) = \partial_1a\,\partial_2b - \partial_2a\,\partial_1b$.

### Part A. Density and $p$-bases at $\tau = 2$

**Lemma 9.116.1 ($p$-degree and $p$-basis of $\hat L$).** Let $L$ be a finite extension of $N_2$ in $\tilde\Omega$.
1. $\hat L = \hat F(L)$, the extension $\hat L/\hat F$ is finite, and $[\hat L : \hat L^p] = p^{m+2}$.
2. $(x, t_1, t_2)$ is a $p$-basis of $\hat F$. If $L/N_2$ is separable, it is a $p$-basis of $\hat L$.
3. $[L : L^p] = p^{m+2}$.

Status: proved here, relative to Theorem 9.93.7 through (T2) of Section 9.99. The rest is standard.

This statement is not in Lean.

*Proof.* (1) Write $L = N_2(\theta_1, \dots, \theta_r)$. Since $\nu$ has rank one, $N_2 \subseteq \hat F$ (Theorem 4.2.11, part 3). The field $\hat F(\theta_1, \dots, \theta_r)$ is finite over the complete field $\hat F$, so it is complete. It contains $L$ and lies in $\hat L$, so it is $\hat L$. By (T2), $\tau(F) = 2$, so $[\hat F : \hat F^p] = p^{m+2}$ (Theorem 9.93.7). Lemma 3.60.3, part 1, gives $[\hat L : \hat L^p] = p^{m+2}$.

(2) Let $\mathcal M$ be the set of the $p^{m+2}$ monomials $x^et_1^it_2^j$ with all exponents in $\{0, \dots, p - 1\}$, and put $V = \sum_{\mu \in \mathcal M}\hat F^p\mu$. The Frobenius map is a field isomorphism $\hat F \to \hat F^p$ with $\nu(u^p) = p\nu(u)$. It maps Cauchy sequences to Cauchy sequences in both directions, so $\hat F^p$ is complete. A finite-dimensional normed space over a complete valued field is complete, so $V$ is closed in $\hat F$. The field $k$ is perfect, so $F = F^p(x, t_1, t_2) = \sum_\mu F^p\mu \subseteq V$. So $V$ contains the dense subfield $F$ of $\hat F$, and $V = \hat F$. Since $\dim_{\hat F^p}\hat F = p^{m+2} = |\mathcal M|$, the set $\mathcal M$ is a basis, and $(x, t_1, t_2)$ is a $p$-basis of $\hat F$. If $L/N_2$ is separable, each $\theta_i$ is separable over $N_2$, so over $\hat F$. Then $\hat L = \hat F(\theta_1, \dots, \theta_r)$ is separable algebraic over $\hat F$, and Lemma 3.60.3, part 3, gives the claim.

(3) The family $(x, t_1, t_2)$ is a $p$-basis of $F$, because $F$ is purely transcendental over the perfect field $k$. The field $N_2$ is separable algebraic over $F$, so $(x, t_1, t_2)$ is a $p$-basis of $N_2$ (Lemma 3.60.3, part 3), and $[N_2 : N_2^p] = p^{m+2}$. Lemma 3.60.3, part 1, gives $[L : L^p] = p^{m+2}$. $\square$

**Theorem 9.116.2 (the density criterion at $\tau = 2$).** Let $L$ be a finite extension of $N_2$ in $\tilde\Omega$, separable or not, and let $a, b \in L$. Put $A = k(x, a, b)$. The following are equivalent.
- (i) $L = h(A)$.
- (ii) $A$ is dense in $L$, that is, $L \subseteq \hat A$.

If they hold, then $x, a, b$ are algebraically independent over $k$, and $(x, a, b)$ is a $p$-basis of $A$, of $L$ and of $\hat L$.

Status: proved here, relative to Theorem 9.93.7 through Lemma 9.116.1. Full $p$-degree enters only in Step 1 of the proof.

This statement is not in Lean.

*Proof.* (i) implies (ii). Since $\nu$ has rank one, $h(A) \subseteq \hat A$ (Theorem 4.2.11, part 3). So $L \subseteq \hat A$.

(ii) implies (i). Step 1: $(x, a, b)$ is a $p$-basis of $\hat L$. Since $A \subseteq L \subseteq \hat A$, we have $\hat A = \hat L$. Let $\mathcal M$ be the set of the $p^{m+2}$ monomials $x^ea^ib^j$ with all exponents in $\{0, \dots, p - 1\}$, and put $V = \sum_{\mu \in \mathcal M}\hat L^p\mu$. As in the proof of Lemma 9.116.1, part 2, the field $\hat L^p$ is complete, so $V$ is closed in $\hat L$. The field $k$ is perfect, so $A = A^p(x, a, b) = \sum_\mu A^p\mu \subseteq V$. So $V$ contains the dense subfield $A$, and $V = \hat L$. By Lemma 9.116.1, part 1, $\dim_{\hat L^p}\hat L = p^{m+2} = |\mathcal M|$. So $\mathcal M$ is a basis of $\hat L$ over $\hat L^p$.

Step 2: independence. A $p$-dependence of $(x, a, b)$ in $A$ or in $L$ is a linear dependence of $\mathcal M$ over $A^p$ or over $L^p$, so over $\hat L^p$. By Step 1 there is none. So $(x, a, b)$ is $p$-independent in $A$ and in $L$. By Lemma 3.60.3, part 2, applied to $A$, the elements $x, a, b$ are algebraically independent over $k$. So $\operatorname{trdeg}_kA = m + 2 = \operatorname{trdeg}_kL$, and $L/A$ is algebraic. The field $A$ is purely transcendental over the perfect field $k$, so $(x, a, b)$ is a $p$-basis of $A$. By Lemma 9.116.1, part 3, $[L : L^p] = p^{m+2}$, so the $p$-independent family $(x, a, b)$ of $m + 2$ elements is a $p$-basis of $L$.

Step 3: $L/h(A)$ is separable. The field $L$ is finite over the henselian field $N_2$, so it is henselian (Theorem 4.2.11, part 4). So $M = h(A)$ lies in $L$ (Lemma 3.52.1, part 1). Let $M_s$ be the separable closure of $M$ in $L$. The field $M_s$ is separable algebraic over $A$, so $(x, a, b)$ is a $p$-basis of $M_s$ (Lemma 3.60.3, part 3). Assume that $M_s \ne L$. The extension $L/M_s$ is purely inseparable, so there is $c \in L \setminus M_s$ with $c^p \in M_s$. Write $c^p = \sum_{\mu \in \mathcal M}e_\mu^p\mu$ with $e_\mu \in M_s$. In $L$ the monomials $\mu$ are linearly independent over $L^p$ (Step 2), and $c^p = c^p \cdot 1$. So $e_1^p = c^p$, and $e_\mu = 0$ for $\mu \ne 1$. Then $c = e_1 \in M_s$, a contradiction. So $L/M$ is separable algebraic.

Step 4. We have $A \subseteq M \subseteq L \subseteq \hat L$, and $A$ is dense in $\hat L$, so $\hat M = \hat L$. Each element of $L$ is separable algebraic over the henselian field $M$ (Step 3) and lies in $\hat M$. By Fact A of Section 9.16 it lies in $M$. So $L = M = h(A)$. $\square$

At $\tau = 1$ Step 1 fails, because $[\hat F : \hat F^p] < p^{m+2}$ there (Theorem 9.93.7). At $\tau = 2$ the dense field of the criterion has transcendence degree $m + 2$. This does not contradict Theorem 9.102.28, which forbids dense subfields of transcendence degree at most $m + 1$.

**Example 9.116.3 (the closure must be topological).** Let $L = N_2$, $a = t_1$ and $b = t_2^p$, and put $A = k(x, t_1, t_2^p)$. Then $N_2 \subseteq \operatorname{cl}(A)$, with $\operatorname{cl}$ as in Definition 9.8.1, but $N_2 \ne h(A)$. So Theorem 9.116.2 is false if $\hat A$ is replaced by $\operatorname{cl}(A)$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* The algebraic closure of $K_0(A)$ contains $t_2$, so it contains $F$, and its closure $\operatorname{cl}(A)$ contains $N_2$, because $N_2 \subseteq \hat F$ (Theorem 4.2.11, part 3). The elements $x, t_1, t_2$ are algebraically independent over $k$, so $t_2 \notin A$, and $t_2$ is purely inseparable of degree $p$ over $A$. The extension $h(A)/A$ is separable algebraic, so $t_2$ is purely inseparable of degree $p$ over $h(A)$ too. So $t_2 \notin h(A)$, and $N_2 \ne h(A)$. $\square$

With the field $\operatorname{cl}$, condition (ii) says only that $x, a, b$ are algebraically independent over $k$. Theorem 9.116.9 would then prove (SEP) for every step with $a = t_1$ and $b = t_2$. So the distinction is necessary.

**Corollary 9.116.4 (generators as dense fields).** Let $w, z \in N_2$.
1. $w \in \mathrm{Gen}(N_2)$ with the partner $z$ if and only if $t_1, t_2 \in \widehat{k(x, w, z)}$.
2. Let $\wp(\theta) = g$ be a defect step over $N_2$. Form (b) of Theorem 9.28.27 holds with $(\theta', z)$ if and only if $\theta' - \theta \in N_2$, $z \in N_2$, and $t_1, t_2, \theta \in \widehat{k(x, \theta', z)}$.

Status: proved here, from Theorem 9.116.2.

This statement is not in Lean.

*Proof.* (1) Apply Theorem 9.116.2 with $L = N_2$. The closed field $C = \widehat{k(x, w, z)}$ contains $N_2$ if and only if it contains $F$, because $F$ is dense in $N_2$. (2) Apply Theorem 9.116.2 with $L = N_2(\theta)$, $a = \theta'$ and $b = z$. The field $L$ is henselian and contains $F(\theta)$, and $F(\theta)$ is dense in $h(F(\theta)) = L$. So $C$ contains $L$ if and only if it contains $t_1$, $t_2$ and $\theta$. $\square$

**Proposition 9.116.5 (the first order condition).** Let $L$ be a finite separable extension of $N_2$.
1. For $a, b \in \hat L$, the family $(x, a, b)$ is a $p$-basis of $\hat L$ if and only if $J(a, b) \ne 0$.
2. If $L = h(k(x, a, b))$, then $J(a, b) \ne 0$.
3. Let $g \in N_2$. There are $w \in [g]_{N_2}$ and $z \in \{t_1, t_2\}$ with $J(w, z) \ne 0$.
4. If $J(a, b) \ne 0$, then $\hat L = \hat L^{p^n}(x, a, b)$ for each $n \ge 1$. So, for $a, b \in L$, the field $k(x, a, b)$ is dense in $L$ if and only if $\widehat{k(x, a, b)} \supseteq \hat L^{p^n}$ for some $n \ge 1$.

Status: proved here, relative to Theorem 9.93.7 through Lemma 9.116.1, with the cited input [Mat86, Theorem 26.5].

This statement is not in Lean.

*Proof.* (1) Let $\mathcal D$ be the $\hat L$-space of the derivations of $\hat L$ that vanish on $\hat L^p(x)$. By Lemma 9.116.1, part 2, $(x, t_1, t_2)$ is a $p$-basis of $\hat L$. A derivation over $\hat L^p$ can be given freely on a $p$-basis [Mat86, Theorem 26.5], so $\mathcal D$ has the basis $\partial_1, \partial_2$. Assume that $(x, a, b)$ is a $p$-basis. Then there are $D_a, D_b \in \mathcal D$ with $D_a(a) = D_b(b) = 1$ and $D_a(b) = D_b(a) = 0$. Write $D_a = \alpha_1\partial_1 + \alpha_2\partial_2$ and $D_b = \beta_1\partial_1 + \beta_2\partial_2$. Then the identity matrix is the product of the matrix with the rows $(\alpha_1, \alpha_2)$ and $(\beta_1, \beta_2)$ and the matrix with the columns $(\partial_1a, \partial_2a)$ and $(\partial_1b, \partial_2b)$. So $J(a, b) \ne 0$. Conversely, assume that $(x, a, b)$ is not a $p$-basis. It has $m + 2$ elements and $[\hat L : \hat L^p] = p^{m+2}$, so it is $p$-dependent, and $K' = \hat L^p(x, a, b) \ne \hat L$. The extension $\hat L/K'$ is purely inseparable of exponent one. So there is a nonzero derivation $D$ of $\hat L$ over $K'$ [Mat86, Theorem 26.5], applied to a $p$-basis of $\hat L$ over $K'$. Then $D \in \mathcal D$, so $D = \gamma_1\partial_1 + \gamma_2\partial_2$ with $(\gamma_1, \gamma_2) \ne (0, 0)$, and $D(a) = D(b) = 0$. So the matrix of the derivatives of $a$ and $b$ has a nonzero kernel vector, and $J(a, b) = 0$.

(2) Theorem 9.116.2 and part 1.

(3) For $c \in \hat L$ we have $\partial_i(\wp(c)) = \partial_i(c^p) - \partial_ic = -\partial_ic$. If $\partial_1g \ne 0$, take $w = g$ and $z = t_2$. Then $J(w, z) = \partial_1g \ne 0$. If $\partial_1g = 0$ and $\partial_2g \ne 0$, take $w = g$ and $z = t_1$. Then $J(w, z) = -\partial_2g \ne 0$. If $\partial_1g = \partial_2g = 0$, take $w = g - \wp(-t_1) = g + t_1^p - t_1$, which lies in $[g]_{N_2}$, and $z = t_2$. Then $\partial_1w = -1$, $\partial_2w = 0$ and $J(w, z) = -1$.

(4) By part 1, $\hat L = \hat L^p(x, a, b)$. The Frobenius map gives $\hat L^p = \hat L^{p^2}(x^p, a^p, b^p)$. So $\hat L = \hat L^{p^2}(x, a, b)$, and by induction $\hat L = \hat L^{p^n}(x, a, b)$. If $C = \widehat{k(x, a, b)}$ contains $\hat L^{p^n}$, then $C$ contains $\hat L^{p^n}(x, a, b) = \hat L$, and $k(x, a, b)$ is dense in $L$. The converse is clear. $\square$

So no first order condition separates the HR steps from the others. By part 3, a proof that some class misses $\mathrm{Gen}(N_2)$ must use approximation, not derivations. A naive inverse function argument does not close the gap either: in the expansion of an element in the $p$-basis $(x, a, b)$, the bounded coordinate maps lose a constant at each level, and the sum of the losses over the levels does not converge. We do not make this precise.

**Lemma 9.116.6 (tame descent with generators in $L$).** Let $L$ be a finite separable immediate extension of $N_2$, let $n_0 \ge 1$ be prime to $p$, and let $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$. Let $a, b \in L$. Then $L(y) = h(k(y, a, b))$ if and only if $L = h(k(x, a, b))$.

Status: proved here, relative to Theorem 9.93.7 through Theorem 9.116.2. The converse direction is Lemma 9.26.12.

This statement is not in Lean.

*Proof.* If $L = h(k(x, a, b))$, then $L(y) = h(k(y, a, b))$ by Lemma 9.26.12. Conversely, assume that $L(y) = h(k(y, a, b))$. Put $C = \widehat{k(x, a, b)}$. Then $C \subseteq \hat L$, and $C$ has the value group $\Gamma$, because $K_0 \subseteq C \subseteq \hat L$. Each $y_i$ is algebraic of degree at most $n_0$ over $C$, so $C(y) = \sum_eCy^e$, with $e \in \{0, \dots, n_0 - 1\}^m$. This field is finite over the complete field $C$, so it is complete. It contains $k(y, a, b)$, so it contains $h(k(y, a, b)) = L(y)$ (Theorem 4.2.11, part 3). We have $\nu(y_i) = \nu(x_i)/n_0$, so the values $\nu(y^e)$ lie in pairwise different cosets of $\Gamma$. The value group of $\hat L$ is $\Gamma$. So for $c_e \in \hat L$ we have $\nu(\sum_ec_ey^e) = \min_e\nu(c_ey^e)$, and the $y^e$ are linearly independent over $\hat L$. Let $u \in L$. Then $u \in C(y)$, so $u = \sum_ec_ey^e$ with $c_e \in C \subseteq \hat L$. Also $u = u \cdot y^0$ with $u \in \hat L$. By the independence, $u = c_0 \in C$. So $L \subseteq C$, and Theorem 9.116.2 gives $L = h(k(x, a, b))$. $\square$

So at $\tau = 2$ a tame descent is free when the last generating pair of $L(y)$ lies in $L$. In Lemma 9.28.31 the partner $z$ lies in $L_{n-1}$ and the element $\theta'$ lies in $L(y)$, and in general neither lies in $L$. This is the role of the conditions (G), (D) and (t) of Proposition 9.28.32. Lemma 9.116.6 does not remove them. It isolates the condition: find a generating pair of $L(y)$ inside $L$.

### Part B. Minimal steps

**Lemma 9.116.7 (minimal steps).** Let $L$ be a minimal step over $N_2$.
1. $[L : N_2] = p^a$ for some $a \ge 1$. For $n_0$ and $y$ as in Proposition 9.6.7 for $L$, we have $[L(y) : N_2(y)] = p^a$, and $L(y)/N_2(y)$ is a tower of $a$ Artin-Schreier defect steps.
2. If $L/N_2$ is Galois, then $a = 1$, and $L = N_2(\theta)$ with $\wp(\theta) = g \in N_2$ a defect step.
3. If $a = 1$ and $p = 2$, then $L/N_2$ is Galois.
4. Each Artin-Schreier defect step $N_2(\theta)/N_2$ is a minimal step.

Status: proved here. Part 1 is relative to Proposition 9.6.7 for the tower, with the cited input of the theorem of Ostrowski. Parts 2 to 4 are elementary.

This statement is not in Lean.

*Proof.* (1) The extension $L/N_2$ is immediate and $N_2$ is henselian, so $[L : N_2]$ is the defect of $L/N_2$, a power of $p$ by the theorem of Ostrowski (Volume 3, Theorem 3.1.4). It is not $1$, because $L \ne N_2$. The field $L$ is separable over $N_2$, so $L_s = L$ in Lemma 9.6.6. The fields $L(y)$ and $N_2(y)$ have the value group $\Gamma' = \bigoplus_i\mathbb{Z}\nu(y_i)$ with $[\Gamma' : \Gamma] = n_0^m$ (Proposition 9.6.7, part 2). Each of $L(y)/L$ and $N_2(y)/N_2$ has degree at most $n_0^m$ and ramification index at least $n_0^m$. So both degrees are $n_0^m$, and $[L(y) : N_2(y)] = [L : N_2]$. By Proposition 9.6.7, part 1, $L(y)/N_2(y)$ is a tower of defect steps of degree $p$, so there are $a$ of them.

(2) Let $L/N_2$ be Galois with the group $G_1$. By part 1, $|G_1| = p^a$, so $G_1$ is a $p$-group. A $p$-group of order $p^a$ has a normal subgroup of index $p$. Its fixed field has degree $p$ over $N_2$, so it lies strictly between $N_2$ and $L$ unless $a = 1$. So $a = 1$, and $G_1$ is cyclic of order $p$. By the Artin-Schreier theorem, $L = N_2(\theta)$ with $\wp(\theta) = g \in N_2$. The extension is immediate, so $[g]_{N_2}$ is a defect class, and the step is a defect step (Lemma 9.28.2).

(3) A separable extension of degree $2$ is Galois. (4) The degree $p$ is prime. $\square$

So the reduction "(SEP)$^{\min}$ is (SEP) for one Artin-Schreier defect step over $N_2$" is exact only for the Galois minimal steps. Part D treats the other minimal steps.

**Lemma 9.116.8 (the class is open).** Let $\wp(\theta) = g$ be a defect step over $N_2$.
1. $g + \mathcal O_{N_2} \subseteq [g]_{N_2}$, where $\mathcal O_{N_2}$ is the valuation ring of $N_2$.
2. There is $g' \in [g]_{N_2} \cap F$. For $\theta' = \theta - c$ with $\wp(\theta') = g'$ and $c \in N_2$, we have $N_2(\theta) = N_2(\theta') = h(G)$ with $G = F(\theta')$, and $[G : F] = p$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) Lemma 9.28.1, part 1, with $B = N_2$: each element of $N_2$ with value at least $0$ lies in $\wp(N_2)$. (2) The field $F$ is dense in $N_2$ (Theorem 4.2.11, part 3), so there is $g' \in F$ with $\nu(g - g') \ge 0$. By part 1, $g' \in [g]_{N_2}$, so $g' = g - \wp(c)$ with $c \in N_2$, and $\theta' = \theta - c$ is a root of $X^p - X - g'$. The field $h(F(\theta'))$ contains $F$, so it contains $N_2$, and it contains $\theta'$. The field $N_2(\theta')$ is henselian and contains $F(\theta')$. So $h(G) = N_2(\theta') = N_2(\theta)$. The polynomial $X^p - X - g'$ is irreducible over $N_2$, so over $F$, and $[G : F] = p$. $\square$

**Theorem 9.116.9 (the form of (SEP) for an Artin-Schreier step).** Let $\wp(\theta) = g$ with $g \in F$ be a defect step over $N_2$. Put $L = N_2(\theta)$ and $G = F(\theta) = k(x, t_1, t_2, \theta)$. The following are equivalent.
- (i) $L$ is HR.
- (ii) There are $a, b \in L$ with $t_1, t_2, \theta \in \widehat{k(x, a, b)}$.
- (iii) There are $a, b \in G$ with $t_1, t_2, \theta \in \widehat{k(x, a, b)}$.
- (iv) There are $a, b \in G$ with $G \subseteq h(k(x, a, b))$.

Status: proved here, relative to Theorem 9.93.7 through Theorem 9.116.2, and, for (i) implies (iv), relative to Theorem 9.60.4 with its status.

This statement is not in Lean.

*Proof.* A closed field $C \supseteq k(x)$ contains $L$ if and only if it contains $G$, because $G$ is dense in $L = h(G)$ (Lemma 9.116.8 and Theorem 4.2.11, part 3). So (ii) says that $k(x, a, b)$ is dense in $L$, and Theorem 9.116.2 gives (i) if and only if (ii). For $a, b \in G \subseteq L$, Theorem 9.116.2 says that $k(x, a, b)$ is dense in $L$ if and only if $L = h(k(x, a, b))$. If $L = h(k(x, a, b))$, then $G \subseteq h(k(x, a, b))$. If $G \subseteq h(k(x, a, b)) \subseteq L$, then $L = h(G) \subseteq h(k(x, a, b))$, so $L = h(k(x, a, b))$. This gives (iii) if and only if (iv). (iii) implies (ii) is clear.

(i) implies (iv). The field $G$ is algebraic over $F$, so $G$ is in Setting G with the same $x$, and $\tau_x(G) = \tau_x(F) = 2$ by Lemma 9.60.1. Its henselization is $G^h = L$ (Lemma 9.116.8). Let $L = h(K_0(t'_1, t'_2))$ with $t'_1, t'_2 \in L$. Theorem 9.60.4, part 2, applied to $G$, gives $s_1, s_2 \in G$ with $h(K_0(s_1, s_2)) = G^h = L$. So $G \subseteq h(k(x, s_1, s_2))$, which is (iv) with $a = s_1$ and $b = s_2$. $\square$

So (SEP) for an Artin-Schreier step is a statement about one finitely generated field $G = k(x, t_1, t_2, \theta)$ with $\theta^p - \theta = g \in k(x, t_1, t_2)$: two elements $a, b$ of $G$ must generate a dense subfield of $L$.

**Proposition 9.116.10 (the descent question and (Alt1')).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and put $L = N_2(\theta)$. For a presentation $(a, b)$ of $N_2$ let $A_a$ be the set of the elements of $N_2$ that are algebraic over $K_0(a)$. It is a field.
1. $L = N_2(\beta)$ for some $\beta \in L$ algebraic over $K_0(a)$ if and only if $[g]_{N_2} \cap A_a \ne \emptyset$.
2. If this holds, then $L$ is HR.
3. $[g]_{N_2}$ meets $A_a$ for some presentation $(a, b)$ if and only if (Alt1') holds for some presentation.
4. (a) of Theorem 9.28.27 implies (Alt1') for some presentation. In Setting H, (Alt1') for some presentation implies (a).
5. So Question 9.102.36 has a positive answer for $L$ if and only if (Alt1') holds for some presentation of $N_2$. Then $L$ is HR. In Setting H this is equivalent to (a), and so to (Alt3).

Status: proved here. Part 1 and the first claim of part 4 are elementary. Parts 2 and 3 are relative to Theorem 4.1.2, through Corollary 9.24.27 and Proposition 9.24.26. The second claim of part 4 is relative to Theorem 9.28.27, part 2, so to Theorem 4.4.4. Part 5 has the status of parts 1 to 4: its direction from (Alt1') to a positive answer is elementary, and the other direction uses part 3.

This statement is not in Lean.

*Proof.* (1) Assume that $a' = g - \wp(c) \in A_a$ with $c \in N_2$. Then $\theta' = \theta - c$ is a root of $X^p - X - a'$, so it is algebraic over $K_0(a)$, and $L = N_2(\theta')$. Conversely, let $L = N_2(\beta)$ with $\beta$ algebraic over $K_0(a)$. The extension $L/N_2$ is Galois of degree $p$. The conjugates of $\beta$ over $N_2$ lie in $L$ and are algebraic over $K_0(a)$. The coefficients of the minimal polynomial $Q$ of $\beta$ over $N_2$ are symmetric functions of the conjugates, so they lie in $N_2$ and are algebraic over $K_0(a)$. That is, they lie in $A_a$. The polynomial $Q$ has degree $p$ and is irreducible over $N_2$, so over $A_a$, and it is separable. Let $W$ be the field generated over $A_a$ by the roots of $Q$. Then $W/A_a$ is Galois, and $W \subseteq L$. Each $\sigma \in \mathrm{Gal}(L/N_2)$ permutes the roots, so it maps $W$ onto $W$. The restriction map $\mathrm{Gal}(L/N_2) \to \mathrm{Gal}(W/A_a)$ is injective, because $L = N_2(\beta)$ and $\beta \in W$. The elements of $W$ that its image fixes lie in $W \cap N_2$. Each element of $W$ is algebraic over $K_0(a)$, so $W \cap N_2 = A_a$. By Galois theory the image is all of $\mathrm{Gal}(W/A_a)$, and $W/A_a$ is cyclic of degree $p$. By the Artin-Schreier theorem, $W = A_a(\eta)$ with $\wp(\eta) = a'' \in A_a$. Then $\eta \notin N_2$, because $\eta \notin A_a$ and $\eta$ is algebraic over $K_0(a)$. So $L = N_2(\eta)$. Let $\sigma$ generate $\mathrm{Gal}(L/N_2)$ with $\sigma(\theta) = \theta + 1$. Then $\sigma(\eta) = \eta + i$ with $i \in \mathbb{F}_p^\times$. So $\sigma$ fixes $\eta - i\theta$, and $\eta = i\theta + c$ with $c \in N_2$. Then $a'' = \wp(\eta) = ig + \wp(c)$, and $i^{-1}a'' = g + \wp(i^{-1}c)$ lies in $[g]_{N_2} \cap A_a$, because $A_a$ is a field that contains $\mathbb{F}_p$.

(2) By Lemma 9.24.16 and Corollary 9.60.6, part 1, $(x, a, b)$ are data of T5-R with $\tau = 2$ and both distances finite. In particular $\operatorname{dist}(a, K_0) < \infty$. For these data the first level is $E_a$ and the second level is $N_2$. The field $L' = E_a(\beta)$ is finite over $E_a$, and $N_2L' = L$ is immediate over $N_2$. Corollary 9.24.27 gives $L = h(k(x, V, b))$ for each $V$ as in Proposition 9.24.26, part 2.

(3) If (Alt1') holds for $(a, b)$, then $[g]_{N_2}$ meets $E_a \subseteq A_a$. Conversely, let $a' \in [g]_{N_2} \cap A_a$. The element $a$ is transcendental over $K_0$, the extension $K_0(a)/K_0$ is immediate because $K_0(a) \subseteq N_2$, and $\operatorname{dist}(a, K_0) < \infty$ (Corollary 9.60.6, part 1). The field $E_a(a') \subseteq N_2$ is finite and immediate over $E_a$. By (C1) and Proposition 9.24.26, part 2, with $s_0 = a$, there is $V$ with $E_a(a') = h(k(x, V))$. Then $h(k(x, V, b)) \subseteq N_2$, and it contains $h(k(x, V)) \ni a$ and $b$, so it contains $h(k(x, a, b)) = N_2$. So $(V, b)$ is a presentation of $N_2$, and $a' \in E_V \cap [g]_{N_2}$. This is (Alt1') for $(V, b)$.

(4) Let $w \in [g]_{N_2} \cap \mathrm{Gen}(N_2)$ with the partner $z$. Then $(w, z)$ is a presentation, and $w \in h(k(x, w)) = E_w$. This is (Alt1') for $(w, z)$. In Setting H, let (Alt1') hold for a presentation $(t'_1, t'_2)$. Then $\lambda'_1 = \operatorname{dist}(t'_1, K_0) < \infty$ by Corollary 9.60.6, part 1, and Theorem 9.28.27, part 2, gives (a).

(5) Question 9.102.36 for $L$ asks for a presentation $(s''_1, s''_2)$, an index $i$ and an element $\beta$ algebraic over $K_0(s''_i)$ with $L = N_2(\beta)$. Every presentation gives data of Target T5 with the same henselization (Corollary 9.60.6, part 1), so we may swap the order and take $i = 1$. Then this is part 1 with $a = s''_1$. Parts 1 to 4 finish the proof, and Theorem 9.28.27 gives (a) if and only if (Alt3). $\square$

The finiteness clause "if also $\operatorname{dist}(s''_i, K_0) < \infty$" in the status of Question 9.102.36 holds on cell 2 for every presentation, by Corollary 9.60.6, part 1. For Artin-Schreier steps in Setting H, three of the open questions over $N_2$ are one question: (a) of Theorem 9.28.27, (Alt1') for some presentation, and Question 9.102.36.

### Part C. The alternatives over $N_2$

**Proposition 9.116.11 (a maximal first level).** Let $N_1$ be separable-algebraically maximal. Then $N_1$ is algebraically maximal (Corollary 9.76.4, part 1). Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $(N_1, N_2, W)$ be a frame (Definition 9.32.1) with $D = D_{N_1}(g) < \infty$.
1. If (C-step) holds for $[g]_{N_2}$, then $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$ with the partner $t_1$, and $N_2(\theta) = h(k(x, t_1, \theta'))$ for some $\theta'$ with $\theta' - \theta \in N_2$.
2. If (C-step) fails, then exactly one of (F-u), (F-0) and (F-P) holds (Theorem 9.75.8), and $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $N_1$.

Only the $N_1$ half of Proposition 9.28.29 is void; Proposition 9.28.17, Corollary 9.28.28 and the $h(k(x, t_2))$ half of Proposition 9.28.29 (Corollary 9.28.30) stay available, and each gives (a).

Status: proved here, relative to Theorems 9.75.2 and 9.75.8 and Corollary 9.76.4, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) Theorem 9.75.2 gives a t-coordinate $W' \in [g]_{N_2}$ of $N_2$ over $N_1$, so $N_2 = N_1(W')^h$ (Definition 9.26.2, part 2). The field $h(k(x, t_1, W'))$ contains $N_1$ and $W'$, so it contains $N_1(W')^h = N_2$. So $W' \in \mathrm{Gen}(N_2)$ with the partner $t_1$, and Theorem 9.28.27, (a) implies (b), gives the claim.

(2) The first claim is Theorem 9.75.8, and the second is Theorem 9.75.2. For the last sentence: an algebraically maximal field has no proper immediate algebraic extension, so $N_1$ has no defect class, and the $N_1$ half of Proposition 9.28.29 says nothing. Proposition 9.28.17 and Corollary 9.28.28 do not use defect classes of $N_1$, and the field $h(k(x, t_2))$ need not be algebraically maximal. Each of these results gives an element of $[g]_{N_2} \cap \mathrm{Gen}(N_2)$, which is (a). $\square$

Part 1 is the one-step case of Corollary 9.76.4, part 3. It needs no tame descent, because one Galois step needs none.

**Proposition 9.116.12 (peeling).** Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = D + E$, $D \in N_1$ and $E \in E_2$. Assume that $[D]_{N_1}$ and $[E]_{E_2}$ are both ramified, with the suprema $s_D$ and $s_E$.
1. $s_D = s_E =: v$. Let $D_0 \in [D]_{N_1}$ and $E_0 \in [E]_{E_2}$ attain these suprema. Then $\nu(D_0 + E_0) > v$.
2. Write $x^v = \prod_ix_i^{n_i}$ for $v = \sum_in_i\nu(x_i)$, and let $c \in k^\times$ be the residue of $D_0/x^v$. Put $D_1 = D_0 - cx^v \in N_1$ and $E_1 = E_0 + cx^v \in E_2$. Then $D_1 + E_1 = D_0 + E_0 \in [g]_{N_2}$, $\nu(D_1) > v$ and $\nu(E_1) > v$.
3. Repeat while both classes are ramified. This gives $v = v_0 < v_1 < v_2 < \dots < 0$ in $\Gamma \setminus p\Gamma$, $c_j \in k^\times$ and $P_n = \sum_{j < n}c_jx^{v_j} \in K_0$ such that $[D - P_n]_{N_1}$ and $[E + P_n]_{E_2}$ are ramified with the supremum $v_n$.
4. In Setting H, with $t_2$ a t-element over $N_1$: if the process stops, that is, if for some $n$ one of $[D - P_n]_{N_1}$ and $[E + P_n]_{E_2}$ is trivial or a defect class, then $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$, and $N_2(\theta)$ is HR in the form (b) of Theorem 9.28.27.

Status: proved here. Parts 1 to 3 are elementary and hold without Setting H. Part 4 needs Setting H and is relative to Corollary 9.28.30.

This statement is not in Lean.

*Proof.* The fields $N_1$, $E_2$ and $N_2$ are henselian, contain $K_0$, and have the value group $\Gamma$ and the residue field $k$. So Lemma 9.28.1 applies to each of them.

First, $[g]_{N_2}$ is a defect class. It is not trivial, because $\theta \notin N_2$. Assume that it is ramified, with the supremum attained at $a' = g - \wp(c)$. Then $\nu(a') < 0$ and $\nu(a') \notin p\Gamma$. The element $\theta - c$ is a root of $X^p - X - a'$, so $\nu(\theta - c) < 0$ and $p\nu(\theta - c) = \nu(a')$. Then $\nu(\theta - c) \notin \Gamma$, against the immediacy of $N_2(\theta)/N_2$.

(1) By Lemma 9.28.1, part 3, the elements $D_0$ and $E_0$ exist, with $\nu(D_0) = s_D < 0$ and $\nu(E_0) = s_E < 0$, both outside $p\Gamma$. Write $D_0 = D - \wp(c_1)$ and $E_0 = E - \wp(c_2)$. Then $D_0 + E_0 = g - \wp(c_1 + c_2) \in [g]_{N_2}$. If $s_D \ne s_E$, then $\nu(D_0 + E_0) = \min(s_D, s_E)$ is negative and not in $p\Gamma$. By Lemma 9.28.1, part 2, no element of $[g]_{N_2}$ has a larger value. So the supremum of $[g]_{N_2}$ is attained, and the class is ramified (Lemma 9.28.1, part 3). This is false. So $s_D = s_E = v$. If $\nu(D_0 + E_0) = v$, the same argument applies. So $\nu(D_0 + E_0) > v$.

(2) We have $v \in \Gamma$, and the $\nu(x_i)$ are a basis of $\Gamma$, so $x^v \in K_0$. The element $D_0/x^v$ has the value $0$, so its residue $c$ lies in $k^\times$. Since $\nu(D_0 + E_0) > v$, the residue of $E_0/x^v$ is $-c$. So $\nu(D_0 - cx^v) > v$ and $\nu(E_0 + cx^v) > v$.

(3) The element $D_1$ lies in $[D - c_0x^v]_{N_1}$ with $c_0 = c$, and $E_1$ lies in $[E + c_0x^v]_{E_2}$. If $[D_1]_{N_1}$ is ramified, its supremum is at least $\nu(D_1) > v$, and it is negative (Lemma 9.28.1, part 3). The same holds for $E_1$. The element $D_1 + E_1$ lies in the defect class $[g]_{N_2}$, so part 1 applies to it: the two suprema agree, and we get $v_1 > v_0$ and $c_1$. By induction, the $n$-th pair lies in $[D - P_n]_{N_1}$ and $[E + P_n]_{E_2}$.

(4) The element $P_n$ lies in $K_0$, so $D - P_n \in N_1$ and $E + P_n \in E_2$. If the process stops at $n$, then $g = (D - P_n) + (E + P_n)$ is a separated form of the same $g$, with one part trivial or a defect class. Corollary 9.28.30 applies to it. $\square$

What stays open is the infinite peeling: a sequence $v_0 < v_1 < \dots < 0$ in $\Gamma \setminus p\Gamma$ and $c_j \in k^\times$ such that the process never stops. Each term $c_jx^{v_j}$ has a value $v_j < 0$, so the terms do not tend to $0$, and the formal sum $\sum_jc_jx^{v_j}$ does not converge in $\hat K_0$. It is a Hahn series. Proposition 9.116.34 describes its shape.

**Proposition 9.116.13 (the alternatives give (Alt1')).** Let $\wp(\theta) = g$ be a defect step over $N_2$.
1. (Alt2') implies (a) of Theorem 9.28.27.
2. (Alt3) is equivalent to (a).
3. If $N_1$ is separable-algebraically maximal and $(N_1, N_2, W)$ is a frame with $D_{N_1}(g) < \infty$, then (C-step) implies (a).
4. In Setting H with $t_2$ a t-element over $N_1$, a separated form $g = D + E$ whose peeling stops gives (a).
5. (a) implies (Alt1') for some presentation of $N_2$.

So each of the conditions in parts 1 to 4 gives (Alt1') for some presentation. In particular the steps of Proposition 9.28.17 and Theorem 9.28.23 have (Alt1') for some presentation.

Status: proved here, from the cited results with their status: part 1 is Theorem 9.28.27, part 1; part 2 is Theorem 9.28.27; part 3 is Proposition 9.116.11, part 1; part 4 is Proposition 9.116.12, part 4, so Corollary 9.28.30; part 5 is Proposition 9.116.10, part 4, and is elementary.

This statement is not in Lean.

*Proof.* Parts 1 to 5 are the cited results. If parts 1 to 4 each give (a), part 5 gives (Alt1') for some presentation. A step of Proposition 9.28.17 has (Alt3) with $(t'_1, t'_2) = (t_1, t_2)$. The step of Theorem 9.28.23 is one of them, by part 4 of that theorem. $\square$

For the step of Theorem 9.28.23 the presentation is explicit. With $g = t_1 + \kappa_0t_2^p$ we have $k(x, g, t_2) = k(x, t_1, t_2)$, so $(g, t_2)$ is a presentation of $N_2$, and $g \in E_g$. So the step has (Alt1') for $(g, t_2)$, and it descends in the sense of Question 9.102.36.

**Theorem 9.116.14 (the Galois minimal steps).** Let $L$ be a minimal step over $N_2$ that is Galois. By Lemmas 9.116.7 and 9.116.8, $L = N_2(\theta)$ with $\wp(\theta) = g$, $g \in F$, a defect step. Put $G = k(x, t_1, t_2, \theta)$.
1. $L$ is HR if and only if $k(x, a, b)$ is dense in $L$ for some $a, b \in L$, and then $a, b$ can be taken in $G$.
2. The first order condition holds for every such step: some $w \in [g]_{N_2}$ and some $z \in \{t_1, t_2\}$ have $J(w, z) \ne 0$.
3. $L$ is HR if (Alt1') holds for some presentation of $N_2$, or if a tame descent applies to $L$: the hypotheses of Proposition 9.28.32, or of Corollary 9.50.11, part 1 or 2, or $L(y) = h(k(y, a, b))$ with $a, b \in L$ (Lemma 9.116.6).
4. So $L$ is HR unless both of the following hold: (Alt1') fails for every presentation of $N_2$, and no tame descent of part 3 applies. In the two structured cases this open case reads:
   - a separated step $g = D + E$ in Setting H, with $t_2$ a t-element over $N_1$: an infinite peeling (Proposition 9.116.12) and no (Alt1') for any presentation;
   - $N_1$ algebraically maximal, with a frame as in Proposition 9.116.11: (F-u), (F-0) or (F-P) for the class, and no (Alt1') for any presentation.

Status: proved here. Part 1 is relative to Theorem 9.93.7 and Theorem 9.60.4. Part 2 is relative to Theorem 9.93.7. Part 3 is relative to Theorem 4.1.2 for (Alt1'), and to the status of Proposition 9.28.32 and Corollary 9.50.11 for the tame descents. Part 4 adds Theorem 9.75.8.

This statement is not in Lean.

*Proof.* (1) Theorem 9.116.2 and Theorem 9.116.9. (2) Proposition 9.116.5, part 3. (3) Proposition 9.116.10, parts 2 and 3; Proposition 9.28.32; Corollary 9.50.11; Lemma 9.116.6. (4) The first sentence is part 3. For a separated step, a peeling that stops gives (Alt1') for some presentation (Proposition 9.116.13, parts 4 and 5). So in the open case the peeling is infinite. Over an algebraically maximal $N_1$, (C-step) gives (Alt1') for some presentation (Proposition 9.116.13, parts 3 and 5). So in the open case (C-step) fails, and Theorem 9.75.8 gives exactly one of (F-u), (F-0) and (F-P). $\square$

An infinite peeling alone does not make a step open: the step can still have (Alt1') for another presentation. The same holds for (F-u), (F-0) and (F-P). Theorem 9.116.25 gives an (F-P) family where this happens.

### Part D. The minimal steps that are not Galois

Two standard facts on $N_2$, which is henselian of rank one with the residue field $k$.
- (U) Each unit of $N_2$ has an $n$-th root in $N_2$ for each $n$ prime to $p$: the polynomial $V^n - \bar\epsilon$ has simple roots in $k$, and Hensel's lemma lifts them. Each element of $N_2^\times$ is $x^\gamma$ times a unit, with $\gamma \in \mathbb{Z}^m$. So $N_2^\times/(N_2^\times)^n \cong \Gamma/n\Gamma$, and $\mu_n \subseteq k \subseteq N_2$.
- (R) Let $M$ be a finite Galois extension of $N_2$ with the group $H$. Then $H$ has a normal $p$-Sylow subgroup $P$, and $H/P$ is abelian of order prime to $p$ (Lemma 4.5.16, part 3, with $N_0 = N_2$).

For $q = p^a$ and $c \in N_2^\times$ put $\wp_{c,q}(v) = cv^q - v$ and $\wp_q = \wp_{1,q}$. These maps are $\mathbb{F}_q$-linear, because $\mathbb{F}_q \subseteq k$ and $i^q = i$ for $i \in \mathbb{F}_q$. The *twisted class* of $u \in N_2$ is $[u]_c = u + \wp_{c,q}(N_2)$. For $c = 1$ and $q = p$ it is the class $[u]_{N_2}$.

**Theorem 9.116.15 (the structure of a minimal step).** Let $L$ be a minimal step over $N_2$ of degree $q = p^a$. Let $M$ be the Galois closure of $L$ over $N_2$, $H = \mathrm{Gal}(M/N_2)$ and $H_L = \mathrm{Gal}(M/L)$.
1. (The group.) $H$ has a unique minimal normal subgroup $V$. It is the $p$-Sylow subgroup of $H$, it is elementary abelian of order $q$, and it acts regularly on $H/H_L$. Also $H = V \rtimes H_L$, and $H_L$ is cyclic of order $d$ prime to $p$. There is an identification $V \cong (\mathbb{F}_q, +)$ such that $H_L$ acts on $V$ by multiplication through an isomorphism $H_L \cong \mu_d \subseteq \mathbb{F}_q^\times$, and $\mathbb{F}_p[\mu_d] = \mathbb{F}_q$. So $H \cong \mathbb{F}_q \rtimes \mu_d \subseteq \mathrm{AGL}(1, q)$, $|H| = qd$, and $d = [M : L]$. The step is Galois if and only if $d = 1$, and then $a = 1$.
2. (The equation.) Put $T = M^V$. Then $T = N_2(z)$ with $z^d = c_0 \in N_2$ and $[T : N_2] = d$. There are $j$ prime to $d$, $X \in L$ and $c, u \in N_2$ with $L = N_2(X)$, $cX^q - X = u$ and $c = c_0^{j(q-1)/d}$. The roots of $cX^q - X - u$ are the $X + vw_0$ with $v \in \mathbb{F}_q$, where $w_0 = z^{-j}$ and $w_0^{q-1} = 1/c$.
3. (The normal form.) One can take $c = x^\nu$, a monomial of $K_0$, with $\nu(c) > 0$, and $u \in F$. Then $d$ is the least $d' \ge 1$ with $d'\nu(c) \in (q - 1)\Gamma$, and the step is not Galois if and only if $\nu(c) \notin (q - 1)\Gamma$. A change $X = \lambda Y$ with $\lambda \in N_2^\times$ replaces $(c, u)$ by $(c\lambda^{q-1}, u/\lambda)$. A change $X \mapsto X + v$ with $v \in N_2$ replaces $u$ by $u + \wp_{c,q}(v)$.
4. (The converse.) Let $c, u \in N_2$ with $c \ne 0$, let $X$ be a root of $cX^q - X - u$, let $w_0^{q-1} = 1/c$, and put $d = [N_2(w_0) : N_2]$. Assume that $[N_2(X) : N_2] = q$ and that $\mathbb{F}_p[\mu_d] = \mathbb{F}_q$. Then the Galois closure of $N_2(X)$ has the group $\mathbb{F}_q \rtimes \mu_d$ of part 1, and no field lies strictly between $N_2$ and $N_2(X)$. For $a = 1$ the condition on $d$ is empty, and $[N_2(X) : N_2] = p$ if and only if the polynomial has no root in $N_2$.
5. (Immediacy.) In part 4, let $c$ be in the normal form of part 3, so that $w_0$ is a monomial in the roots $x_i^{1/(q-1)}$, and put $T = N_2(w_0)$ and $\Theta = X/w_0$. Then $\Theta^q - \Theta = u/w_0$, and $N_2(X)/N_2$ is immediate if and only if $T(\Theta)/T$ is immediate. For $a = 1$ this holds if and only if $[u/w_0]_T$ is a defect class. This is Lemma 9.28.2 over $T$, with $\Gamma_T = \Gamma + \mathbb{Z}\nu(w_0)$ in place of $\Gamma$ and the monomial base $K_0(w_0)$ (Lemma 4.4.11) in place of $K_0$.

Status: proved here. It uses only (U), (R), Galois theory and group theory, and the elementary Lemma 9.28.2.

This statement is not in Lean.

*Proof.* (1) Minimality means that $H_L$ is a maximal subgroup of $H$, so $H$ acts primitively on the $q$ cosets of $H_L$. By (R), $H$ has a normal $p$-Sylow subgroup $P$, and $H/P$ is abelian of order prime to $p$. The number $q$ divides $|H|$, so $P \ne 1$. Let $V \subseteq P$ be a minimal normal subgroup of $H$. It is a characteristically simple $p$-group, so it is elementary abelian. In a primitive group a nontrivial normal subgroup is transitive, and an abelian transitive group is regular. So $|V| = q$, $V \cap H_L = 1$ and $H = VH_L$. An element of $H_L$ that centralizes $V$ fixes every point, because the points are the $V$-translates of the base point. So $H_L$ acts faithfully on $V$ by conjugation. An $H_L$-stable subgroup $U$ of $V$ with $1 \ne U \ne V$ would give the subgroup $UH_L$ strictly between $H_L$ and $H$. So $V$ is an irreducible $\mathbb{F}_pH_L$-module. The group $P \cap H_L$ is a normal $p$-subgroup of $H_L$. Its fixed space in $V$ is not $0$, because a $p$-group that acts on a nonzero $\mathbb{F}_p$-space fixes a nonzero vector. This fixed space is $H_L$-stable, so it is $V$, and faithfulness gives $P \cap H_L = 1$. By Dedekind's rule, $P = V(P \cap H_L) = V$. So $H_L \cong H/V = H/P$ is abelian of order prime to $p$. By Schur's lemma, $E = \mathrm{End}_{H_L}(V)$ is a finite division ring, so a field. The $\mathbb{F}_p$-algebra $A$ that $H_L$ generates in $\mathrm{End}(V)$ is commutative, so $A \subseteq E$, and $A$ is a field. Each $A$-subspace of $V$ is $H_L$-stable, so $\dim_AV = 1$. So $A \cong \mathbb{F}_q$, $V \cong A$ as an $A$-module, and $H_L \subseteq A^\times$ is cyclic of some order $d$ with $A = \mathbb{F}_p[H_L]$. A second minimal normal subgroup $V'$ would meet $V$ trivially, so it would centralize $V$. But the centralizer of $V$ is $V$, by faithfulness. So $V' \subseteq V$, and $V' = V$. If $d = 1$, then $H = V$ is abelian, $L = M$ is Galois, and $a = 1$ by Lemma 9.116.7, part 2. If $L/N_2$ is Galois, then $H_L = 1$.

(2) The extension $T/N_2$ is Galois with the cyclic group $H/V \cong \mu_d$ of order $d$ prime to $p$, and $\mu_d \subseteq N_2$ by (U). Kummer theory gives $T = N_2(z)$ with $z^d = c_0 \in N_2$. Let $s \in H_L$ be the generator that acts on $V \cong \mathbb{F}_q$ by the multiplication by $\zeta \in \mathbb{F}_q^\times$ of order $d$. Write $\sigma_v$ for the element of $V$ that corresponds to $v \in \mathbb{F}_q$. Then $s\sigma_vs^{-1} = \sigma_{\zeta v}$, and $s(z) = \omega z$ for a primitive $d$-th root of unity $\omega \in k$. The map $\sigma_v \mapsto v$ is a homomorphism $V \to M$, so a $1$-cocycle. By the additive form of Hilbert's Theorem 90 it is a coboundary: there is $\Theta_1 \in M$ with $\sigma_v(\Theta_1) = \Theta_1 + v$ for each $v$. We have $\sigma_vs^i = s^i\sigma_{\zeta^{-i}v}$, and $s$ fixes $k$, so $\sigma_v(s^i\Theta_1) = s^i\Theta_1 + \zeta^{-i}v$. Put
$$\Theta = \frac1d\sum_{i=0}^{d-1}\zeta^is^i(\Theta_1).$$
Then $\sigma_v(\Theta) = \Theta + v$ and $s(\Theta) = \zeta^{-1}\Theta$. So $g = \Theta^q - \Theta$ is fixed by $V$, because $v^q = v$, and $g \in T$. Also $s(g) = \zeta^{-1}g$, because $\zeta^q = \zeta$. The eigenspaces of $s$ on $T = \bigoplus_{e < d}N_2z^e$ are the lines $N_2z^e$, with the eigenvalues $\omega^e$. Let $j$ be the exponent with $\omega^j = \zeta^{-1}$. It is prime to $d$, because $\omega$ and $\zeta^{-1}$ both have the order $d$. So $g = uz^j$ with $u \in N_2$. Put $X = \Theta z^{-j}$. Then $s(X) = \zeta^{-1}\omega^{-j}X = X$, so $X \in M^{H_L} = L$. The equation $z^{jq}X^q - z^jX = uz^j$ gives $cX^q - X = u$ with $c = z^{j(q-1)} = c_0^{j(q-1)/d} \in N_2$, because $d$ divides $q - 1$. The conjugates $\sigma_v(X) = X + vz^{-j}$ are $q$ different elements, so $[N_2(X) : N_2] \ge q = [L : N_2]$, and $L = N_2(X)$. With $w_0 = z^{-j}$ we have $w_0^{q-1} = 1/c$.

(3) By (U), $c = x^\nu\epsilon$ with a unit $\epsilon$, and $\epsilon = \epsilon_1^{q-1}$ with $\epsilon_1 \in N_2$. The change $X = \lambda Y$ turns $cX^q - X = u$ into $c\lambda^{q-1}Y^q - Y = u/\lambda$. With $\lambda = \epsilon_1^{-1}$ this removes $\epsilon$. With $\lambda = x^\gamma$, $\gamma \in \mathbb{Z}^m$, it replaces $\nu$ by $\nu + (q - 1)\gamma$, so we can make $\nu(c) > 0$. Now let $\epsilon \in N_2$ with $\nu(\epsilon) \ge 0$. The polynomial $cV^q - V - \epsilon$ has the reduction $-V - \bar\epsilon$, which has a simple root. By Hensel's lemma it has a root $v$ in the valuation ring of $N_2$. So $u + \epsilon = u + \wp_{c,q}(v) \in [u]_c$, and $u + \mathcal O_{N_2} \subseteq [u]_c$. The field $F$ is dense in $N_2$ (Theorem 4.2.11, part 3), so there is $u' \in F$ with $\nu(u - u') \ge 0$, and $u' \in [u]_c$. The change $X \mapsto X + v$ gives $c(X + v)^q - (X + v) = u + \wp_{c,q}(v)$. For the formula for $d$: $d = [T : N_2] = [N_2(w_0) : N_2]$, because $w_0 = z^{-j}$ with $j$ prime to $d$. The value $\nu(w_0) = -\nu(c)/(q - 1)$ has the order $d'$ modulo $\Gamma$, the least $d' \ge 1$ with $d'\nu(c) \in (q - 1)\Gamma$. So the ramification index of $N_2(w_0)/N_2$ is at least $d'$. Write $d'\nu = (q - 1)\gamma$ with $\gamma \in \mathbb{Z}^m$. Then $(w_0^{d'}x^\gamma)^{q-1} = 1$, so $w_0^{d'} = \xi x^{-\gamma}$ with $\xi \in \mu_{q-1} \subseteq N_2$, and $[N_2(w_0) : N_2] \le d'$. So $d = d'$.

(4) Let $M'$ be the Galois closure of $N_2(X)$ and $H' = \mathrm{Gal}(M'/N_2)$. The roots of the polynomial are the $X + vw_0$ with $v \in \mathbb{F}_q$, and there are $q > 1$ of them in $M'$, so $w_0 \in M'$. Each $\sigma \in H'$ maps $X$ to $X + bw_0$ and $w_0$ to $\zeta w_0$, with $b \in \mathbb{F}_q$ and $\zeta^{q-1} = 1$. So $\sigma(X + vw_0) = X + (\zeta v + b)w_0$. This embeds $H'$ into $\mathrm{AGL}(1, q)$, faithfully on the roots. The map $\sigma \mapsto \zeta$ has the image $\mathrm{Gal}(N_2(w_0)/N_2) \cong \mu_d$. Its kernel $W$ is a subgroup of the translations $\mathbb{F}_q$, and conjugation by an element with the linear part $\zeta$ maps the translation by $b$ to the translation by $\zeta b$. So $W$ is stable under $\mu_d$, and it is an $\mathbb{F}_p[\mu_d] = \mathbb{F}_q$-subspace. So $W = 0$ or $W = \mathbb{F}_q$. If $W = 0$, then $|H'|$ divides $q - 1$, and so does $[N_2(X) : N_2] = q$, which is false. So $H' = \mathbb{F}_q \rtimes \mu_d$, and the stabilizer of the root $X$ is the group $\mu_d$ of the maps $v \mapsto \zeta v$. The module $\mathbb{F}_q$ is irreducible under $\mu_d$, so the affine action is primitive, and the stabilizer of $X$ is a maximal subgroup. So no field lies strictly between $N_2$ and $N_2(X)$. For $a = 1$: let $Q$ be an irreducible factor of degree $e$ with $1 \le e < p$, with the roots $X + iw_0$ for $i$ in a set $I \subseteq \mathbb{F}_p$ with $|I| = e$. The sum of the roots, $eX + (\sum I)w_0$, lies in $N_2$. So $X + ((\sum I)/e)w_0$ is a root in $N_2$. So if there is no root in $N_2$, the polynomial is irreducible of degree $p$. The converse is clear.

(5) We have $\Theta^q - \Theta = w_0^{-q}X^q - w_0^{-1}X = w_0^{-1}(cX^q - X) = u/w_0$. Put $M' = T(X) = N_2(X, w_0)$. The extension $T/N_2$ has degree $d$ prime to $p$, and $M'/N_2(X)$ is a Kummer extension, because $\mu_{q-1} \subseteq N_2$, of degree dividing $q - 1$. The defect of a finite extension of a henselian field is a power of $p$ that divides the degree, so both have defect $1$. The defect is multiplicative in towers. So the defect of $N_2(X)/N_2$ is the defect of $M'/N_2$, which is the defect of $M'/T$. Also $[M' : T] = q$: it is at most $q$, and $q$ divides $[M' : N_2] = [M' : T]d$ with $\gcd(q, d) = 1$. So $N_2(X)/N_2$ is immediate if and only if its defect is $q$, if and only if the defect of $M'/T$ is $q = [M' : T]$, if and only if $M'/T$ is immediate. Here $M' = T(\Theta)$. For $a = 1$ we have $\wp(\Theta) = u/w_0$. The field $T$ is henselian with the residue field $k$ and the value group $\Gamma_T$, and it contains the monomial base $K_0(w_0)$ (Lemma 4.4.11). The proof of Lemma 9.28.2 uses only these properties, so it applies over $T$ with $\Gamma_T$ in place of $\Gamma$. $\square$

**Remark 9.116.16 (examples of the groups).** Theorem 9.116.15 lists all the groups. Some cases:
- $p$ odd and $a = 1$: the point stabilizer is cyclic of order $d$ dividing $p - 1$, and $H = C_p \rtimes C_d$ is a subgroup of $\mathrm{AGL}(1, p)$, all of it when $d = p - 1$.
- $p = 2$ and $a = 1$: no minimal step is non-Galois (Lemma 9.116.7, part 3).
- $p = 2$ and $a = 2$: $d = 3$, and $H = \mathbb{F}_4 \rtimes \mu_3 \cong A_4$. The group $S_4$ does not occur, because $S_4/V \cong S_3$ is not abelian of odd order.
- $p = 3$ and $a = 2$: $d$ divides $8$ and $\mu_d \not\subseteq \mathbb{F}_3$, so $d = 4$ or $d = 8$, and the point stabilizer is cyclic of order $4$ or $8$ in $\mathrm{GL}(2, 3)$.

**Theorem 9.116.17 (minimal steps that are not Galois exist).** Take the common data of the worked examples of Section 4.4: $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $K = K_0 = k(x)$, and the element $s \in H$ with $\operatorname{acc}(s) = 1$ and all coefficients $1$. Let $q = p^a \ge 3$. Put
$$\eta = x_1^{-2}s, \qquad c = x_1, \qquad t_1 = c\eta^q - \eta \in H.$$
Let $\lambda_2 = 1/2$, let $\zeta_i \in \Gamma$ increase to $1/2$, and let $t_2 = t_\kappa$ be as in Lemma 9.28.22, part 2. Then:
1. $(x, t_1, t_2)$ are data of Target T5 in cell 2 with $\lambda_1 = 1 - q$ and $\lambda_2 = 1/2$. So they are data of T5-R with $\tau = 2$, and the hypothesis of (SEP) holds.
2. $L = N_2(\eta)$ is a minimal step over $N_2$ of degree $q$. It is not Galois, and its Galois closure has the group $\mathrm{AGL}(1, q)$, with $d = q - 1$.
3. $L = h(k(x, \eta, t_2))$, so $L$ is HR.

Status: proved here, with the cited input of Proposition 4.4.5 and its method (Lemmas 4.2.15, 4.2.26 and 4.2.29, Corollary 4.2.24, so [Kuh10, Theorem 1.1] through Theorem 4.2.5), Lemmas 9.28.3 and 9.28.22, Theorem 4.2.9 and Theorem 9.116.15.

This statement is not in Lean.

*Proof.* The data. By Lemma 4.2.15, part 3, $\operatorname{acc}(\eta) = -2 + 1 = -1$ and $\operatorname{acc}(c\eta^q) = 1 - q$. Since $1 - q < -1$, Lemma 4.2.15, parts 2 and 4, give $\lambda_1 = \operatorname{dist}(t_1, K) = 1 - q$, and the supremum is not attained. So $(K, t_1)$ is admissible, and $t_1$ is transcendental over $K_0$ (Corollary 4.2.24). The coefficients of $t_1$ lie in $\mathbb{F}_p$, so Lemma 9.28.22, part 2, applies, and $t_2$ has the properties (E): it is transcendental over $N_1$, it is a t-element over $N_1$, and $\operatorname{dist}(t_2, N_1) = 1/2$. A t-element has the transcendental approximation type (Definition 9.26.2, part 1), so the data lie in cell 2. The field $H$ is henselian and complete, so it contains $N_1$, $N_2$ and $\hat F$. Each subfield of $H$ that contains $K_0$ has the value group $\Gamma$ and the residue field $k$, so all the extensions here are immediate, as in the proof of Theorem 9.28.23. This gives part 1, and $\tau = 2$ by (T2) of Section 9.99.

$\eta \notin N_1$. We follow the proof of Proposition 4.4.5, with a twist. Assume that $\eta \in N_1 = K(t_1)^h$. By Lemma 4.2.29 there is $f \in K[T]$ with $\nu(\eta - f(t_1)) > 0$. Then $\operatorname{dist}(f(t_1) - \eta, K) \ge \nu(f(t_1) - \eta) > 0 > -1$, so $\operatorname{dist}(f(t_1), K) = \operatorname{dist}(\eta, K) = -1$ by Lemma 4.2.15, parts 2 and 4. So $f$ is not constant. Put $h = cf^q - f - T \in K[T]$. It is not constant. We have
$$h(t_1) = cf(t_1)^q - f(t_1) - (c\eta^q - \eta) = c(f(t_1) - \eta)^q - (f(t_1) - \eta),$$
and this has a positive value. So $\operatorname{dist}(h(t_1), K) > 0$. The first Hasse derivative of $f^q$ is $0$, so $h^{[1]} = -f^{[1]} - 1$. Lemma 4.2.26 for $h$ gives $\nu(f^{[1]}(t_1) + 1) + \lambda_1 > 0$, that is, $\nu(f^{[1]}(t_1) + 1) > q - 1 > 0$. So $\beta_1(f) = \nu(f^{[1]}(t_1)) = 0$. Lemma 4.2.26 for $f$ gives $-1 = \operatorname{dist}(f(t_1), K) \le \beta_1(f) + \lambda_1 = 1 - q$. This is false for $q \ge 3$. So $\eta \notin N_1$.

$\eta \notin N_2$. The polynomial $cX^q - X - t_1$ has the derivative $-1$, so $\eta$ is separable over $N_1$. If $\operatorname{dist}(\eta, N_1) = \infty$, Krasner's lemma (Theorem 4.2.9) over the henselian field $N_1$ puts $\eta$ in $N_1$. So the distance is finite. The element $t_2$ is a t-element over $N_1$, so Lemma 9.28.3, part 2, applies and gives $\eta \notin N_2$.

The degree and the group. Let $w_0 = x_1^{-1/(q-1)}$, so $w_0^{q-1} = 1/c$. The value $\nu(w_0) = -1/(q - 1)$ has the order $q - 1$ modulo $\Gamma$, so $[N_2(w_0) : N_2] = q - 1 = d$, as in the proof of Theorem 9.116.15, part 3. Also $\mathbb{F}_p[\mu_{q-1}] = \mathbb{F}_q$. The field $N_2(\eta)$ lies in $H$, so it is immediate over $N_2$. Its degree is a power of $p$ (Ostrowski), and it is not $1$, because $\eta \notin N_2$. The argument of Theorem 9.116.15, part 4, applies with this information in place of the hypothesis on the degree. A second root of the polynomial exists in the Galois closure, so $w_0$ lies there. The translation part $W$ is $0$ or $\mathbb{F}_q$, and $W = 0$ would make the degree prime to $p$. So $W = \mathbb{F}_q$, the group is $\mathrm{AGL}(1, q)$ of order $q(q - 1)$, the stabilizer of $\eta$ has order $q - 1$, and $[N_2(\eta) : N_2] = q$. By Theorem 9.116.15, parts 1 and 4, the step is minimal and not Galois, because $d = q - 1 > 1$. It is separable, because $\eta$ is separable over $N_2$.

HR. We have $t_1 = c\eta^q - \eta \in k(x, \eta)$. So $h(k(x, \eta, t_2))$ contains $F$, so $N_2$, and $\eta$, so $L$. It lies in $L$. $\square$

The step of Theorem 9.116.17 is a twisted step whose twisted class contains $t_1 \in N_1$. Such steps are HR in general, relative to Theorem 4.1.2, by Corollary 9.24.27 with $L' = N_1(\eta)$. Here HR is even elementary. So existence is settled, and the open part moves to the HR property, as for the Galois steps.

**Lemma 9.116.18 (the tame base change).** Let $L = N_2(X)$ with $cX^q - X = u$ be a minimal step that is not Galois, in the normal form of Theorem 9.116.15, part 3, so $c = x^\nu$ with $\nu \in \mathbb{Z}^m$. Let $d$ be as there. Take $n_0 = d$ and $y = (y_1, \dots, y_m)$ with $y_i^d = x_i$, and put $b = d\nu/(q - 1) \in \mathbb{Z}^m$ and $\Theta = y^bX$.
1. $\Theta^q - \Theta = y^bu$. So $L(y) = N_2(y)(\Theta)$, and $L(y)/N_2(y)$ is Galois with the group $\mathbb{F}_q$ of the translations $\tau_v : \Theta \mapsto \Theta + v$. For $a = 1$ it is an Artin-Schreier defect step. The data $(y, t_1, t_2)$ are data of Target T5 in cell 2 with the same $\lambda_1 < \infty$ and $\lambda_2$, so $N_2(y)$ is a cell-2 base with $\tau = 2$.
2. (The grading.) $N_2(y) = \bigoplus_eN_2y^e$, with $e \in \{0, \dots, d - 1\}^m$, and $N_2y^e$ depends only on $e$ modulo $d$. The group $G = \mathrm{Gal}(N_2(y)/N_2) \cong \mu_d^m$, with $\sigma(y_i) = \zeta_iy_i$, acts on $N_2y^e$ by the character $\chi_e(\sigma) = \prod_i\zeta_i^{e_i}$. The map $\wp_q$ maps each $N_2y^e$ into itself, and $\wp_q(y^ev) = y^e\wp_{c_e,q}(v)$ with $c_e = x^{(q-1)e/d}$.
3. (The intersection formula.) $\big(y^bu + \wp_q(N_2(y))\big) \cap N_2y^b = y^b[u]_c$.
4. (No invariance.) The character $\chi_b$ is not trivial, and no $\sigma \in G$ with $\chi_b(\sigma) \ne 1$ maps the class $y^bu + \wp_q(N_2(y))$ to itself.

Status: proved here, relative to Proposition 9.6.7, parts 2 and 3, for the data $(y, t_1, t_2)$. The rest is elementary.

This statement is not in Lean.

*Proof.* (1) We have $y^{(q-1)b} = x^\nu = c$, so $\Theta^q - \Theta = y^{qb}X^q - y^bX = y^b(cX^q - X) = y^bu$. The roots of $Z^q - Z - y^bu$ are the $\Theta + v$ with $v \in \mathbb{F}_q \subseteq k$, so the extension is Galois with the group of the translations. As in the proof of Lemma 9.116.7, part 1, $[L(y) : N_2(y)] = [L : N_2] = q$. The extension $L(y)/N_2(y)$ is immediate, because $L/N_2$ is (Lemma 4.5.4, as used in Definition 9.26.28). The claims on the data are Proposition 9.6.7, parts 2 and 3, and Corollary 9.60.6, part 1.

(2) The field $N_2(y)$ has degree $d^m$ over $N_2$ and contains the $d^m$ elements $y^e$, whose values lie in pairwise different cosets of $\Gamma$. So they are a basis. If $e \equiv e'$ modulo $d$, then $y^{e'} = y^ex^{(e'-e)/d}$, so $N_2y^{e'} = N_2y^e$. The action of $G$ is clear. Since $d$ divides $q - 1$, we have $y^{(q-1)e} = x^{(q-1)e/d}$, so $\wp_q(y^ev) = y^{qe}v^q - y^ev = y^e(c_ev^q - v)$.

(3) For $e = b$ we have $c_b = x^\nu = c$. If $y^bu + \wp_q(w) \in N_2y^b$, write $w = \sum_ew_e$ with $w_e \in N_2y^e$. Then $\wp_q(w) = \sum_e\wp_q(w_e)$ with $\wp_q(w_e) \in N_2y^e$, so all the components of degree $e \ne b$ vanish, and $y^bu + \wp_q(w) = y^bu + \wp_q(w_b)$. With $w_b = y^bv$ this is $y^b(u + \wp_{c,q}(v)) \in y^b[u]_c$. The other inclusion is clear.

(4) The character $\chi_b$ is trivial if and only if $d$ divides each $b_i$, that is, if and only if $\nu/(q - 1) \in \mathbb{Z}^m$, that is, if and only if $d = 1$ (Theorem 9.116.15, part 3). Here $d > 1$. Let $\sigma \in G$ with $\zeta = \chi_b(\sigma) \ne 1$, and assume that $\sigma$ maps the class to itself. Then $\sigma(y^bu) - y^bu = (\zeta - 1)y^bu = \wp_q(w)$ for some $w \in N_2(y)$. Since $\zeta - 1 \in \mathbb{F}_q$ and $\wp_q$ is $\mathbb{F}_q$-linear, $\wp_q((\zeta - 1)\Theta - w) = 0$. So $(\zeta - 1)\Theta - w \in \mathbb{F}_q$, and $\Theta \in N_2(y)$. This is false, because $[L(y) : N_2(y)] = q > 1$. $\square$

So Lemma 9.26.15, which needs a $G$-fixed class, does not apply at the first step. Proposition 9.116.22 shows that it applies at no step.

**Proposition 9.116.19 (the twisted conditions).** Let $L = N_2(X)$ with $cX^q - X = u$ be a minimal step that is not Galois, in the normal form of Theorem 9.116.15, part 3. Let $b$, $y$ and $\Theta$ be as in Lemma 9.116.18. Define:
- twisted (a): $[u]_c$ meets $\mathrm{Gen}(N_2)$;
- twisted (Alt3): for some presentation $(t'_1, t'_2)$ of $N_2$, $[u]_c$ contains $\alpha t'_1 + \beta$ with $\alpha, \beta \in h(k(x, t'_2))$ and $\alpha \ne 0$;
- twisted (Alt1'): for some presentation $(t'_1, t'_2)$ of $N_2$, $[u]_c$ meets $h(k(x, t'_1))$.

Then:
1. Twisted (a) implies HR. If $u' = u + \wp_{c,q}(v) \in \mathrm{Gen}(N_2)$ with the partner $z$, then $L = h(k(x, X + v, z))$.
2. Twisted (Alt3) implies twisted (a).
3. Twisted (Alt1') implies HR.
4. Twisted (a) holds if and only if the class $y^bu + \wp_q(N_2(y))$ contains an element $y^bu'$ with $u' \in N_2$ that lies in $\mathrm{Gen}_y(N_2(y))$ with a partner $y^ez'$, $e \in \mathbb{Z}^m$, $z' \in N_2$.
5. If $L(y) = h(k(y, y^{a_1}t'_1, y^{a_2}t'_2))$ with $t'_1, t'_2 \in L$ and $a_1, a_2 \in \mathbb{Z}^m$, then $L = h(k(x, t'_1, t'_2))$ (Lemma 9.26.12). If $\mathrm{HR}^t(L)$ holds (Definition 9.26.28), then $L$ is HR (Proposition 9.26.29). If $L(y) = h(k(y, t_1, T))$ with $T$ a t-element over $N_1(y)$, then $L = N_1(V)^h$ for some $V \in L$ (Corollary 9.26.13).
6. Let $a = 1$, so the chain of Proposition 9.6.7 for $L$ with $n_0 = d$ is $N_2(y) \subseteq L(y)$, with $g_0 = y^bu$. Assume that $[y^bu]_{N_2(y)}$ meets $\mathrm{Gen}_y(N_2(y))$, write $L(y) = h(k(y, \theta', z))$ as in Lemma 9.28.31, and assume (G$^*$) for $z$ and (t) for $\theta'$ over $h(k(y, z))$. Then $\mathrm{HR}^{tt}(L)$ holds, and $L$ is HR. Condition (G$^*$) holds if $z = y^ez'$ with $z' \in N_2$.

Status: proved here. Parts 1, 2 and 4 are elementary, with Lemma 9.26.12 for the converse of part 4. Part 3 is relative to Theorem 4.1.2, through Corollary 9.24.27. Part 5 has the status of the cited results. Part 6 is relative to Theorem 4.1.2 and Theorems 2.6.7 and 4.2.5, through Corollary 9.50.11, part 2.

This statement is not in Lean.

*Proof.* (1) We have $c(X + v)^q - (X + v) = u + \wp_{c,q}(v) = u'$. Since $c \in K_0$, $u' \in k(x, X + v)$. So $h(k(x, X + v, z)) \supseteq h(k(x, u', z)) = N_2$, and it contains $X$, so it contains $L$. It lies in $L$.

(2) Let $u' = \alpha t'_1 + \beta \in [u]_c$. Then $t'_1 = (u' - \beta)/\alpha \in h(k(x, u', t'_2))$. So $h(k(x, u', t'_2)) \supseteq h(k(x, t'_1, t'_2)) = N_2$, and $u' \in \mathrm{Gen}(N_2)$ with the partner $t'_2$.

(3) Let $u' = u + \wp_{c,q}(v) \in N'_1 = h(k(x, t'_1))$, and put $X' = X + v$. By Lemma 9.24.16 and Corollary 9.60.6, part 1, $(x, t'_1, t'_2)$ are data of T5-R with both distances finite. The field $L' = N'_1(X')$ is finite over $N'_1$, because $cX'^q - X' = u'$ with $c, u' \in N'_1$, and $N_2L' = L$ is immediate over $N_2$. Corollary 9.24.27 for the data $(x, t'_1, t'_2)$ gives $L = h(k(x, V, t'_2))$. It needs only that $L'$ is finite over $N'_1$ and that $N_2L'$ is immediate.

(4) Let $u' \in [u]_c \cap \mathrm{Gen}(N_2)$ with the partner $z'$. Then $y^bu'$ lies in the class, by Lemma 9.116.18, part 3. The field $h(k(y, y^bu', z'))$ contains $y$, $u'$ and $z'$, so it contains $h(k(x, u', z)) = N_2$ and $y$. So it is $N_2(y)$, and $y^bu' \in \mathrm{Gen}_y(N_2(y))$ with the partner $z' = y^0z'$. Conversely, let $N_2(y) = h(k(y, y^bu', y^ez'))$ with $u', z' \in N_2$. Lemma 9.26.12, applied to the field $N_2$ itself, gives $N_2 = h(k(x, u', z'))$. By Lemma 9.116.18, part 3, $u' \in [u]_c$. So $u' \in [u]_c \cap \mathrm{Gen}(N_2)$.

(5) These are the cited results. Their hypothesis is that $L$ is as in Definition 9.1.5, which holds.

(6) The chain is as stated, because $L(y)/N_2(y)$ is one Artin-Schreier step with $\wp(\Theta) = y^bu$ (Lemma 9.116.18, part 1). Lemma 9.28.31 gives $\theta'$ and $z$, and Corollary 9.50.11, part 2, gives $\mathrm{HR}^{tt}(L)$, which gives T5-HR for $L$ as in part 1 of that corollary. If $z = y^ez'$ with $z' \in N_2$, then $\sigma(z) = \chi_e(\sigma)z \in k(y, z)$ for each $\sigma$, which is (G$^*$). $\square$

**Proposition 9.116.20 (no stable intermediate field).** In Lemma 9.116.18, let $a \ge 2$, and put $G_L = \mathrm{Gal}(L(y)/L)$. For $\sigma \in G_L$ let $\chi_b(\sigma)$ be the character of Lemma 9.116.18, part 2, applied to the restriction of $\sigma$ to $N_2(y)$. Then $\sigma\tau_v\sigma^{-1} = \tau_{\chi_b(\sigma)^{-1}v}$, and the image of $\chi_b$ is $\mu_d$. The fields between $N_2(y)$ and $L(y)$ are the fixed fields $L_U$ of the subgroups $U \subseteq \mathbb{F}_q$, and $\sigma(L_U) = L_{\chi_b(\sigma)^{-1}U}$. No field strictly between $N_2(y)$ and $L(y)$ is stable under $G_L$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* Let $\sigma \in G_L$ and write $\zeta = \chi_b(\sigma)$. Then $\sigma$ fixes $X$ and maps $y^b$ to $\zeta y^b$, so $\sigma(\Theta) = \zeta\Theta$. For $v \in \mathbb{F}_q$ we get $\sigma\tau_v\sigma^{-1}(\Theta) = \sigma(\zeta^{-1}\Theta + v) = \Theta + \zeta^{-1}v$, so $\sigma\tau_v\sigma^{-1} = \tau_{\zeta^{-1}v}$. The restriction map $G_L \to G$ is onto, because $L$ and $N_2(y)$ are linearly disjoint over $N_2$ (the degrees $q$ and $d^m$ are coprime). We have $\chi_b(\sigma) = \prod_i\zeta_i^{b_i}$, so the image of $\chi_b$ is $\mu_{d/g}$ with $g = \gcd(d, b_1, \dots, b_m)$. If $g > 1$, then $(d/g)\nu = (q - 1)b/g \in (q - 1)\mathbb{Z}^m$, against the minimality of $d$ (Theorem 9.116.15, part 3). So $g = 1$, and the image is $\mu_d$. By Galois theory, $\sigma(L_U) = L_{\sigma U\sigma^{-1}} = L_{\zeta^{-1}U}$. A subgroup $U$ that is stable under $\mu_d$ is an $\mathbb{F}_p[\mu_d]$-subspace, and $\mathbb{F}_p[\mu_d] = \mathbb{F}_q$. So $U = 0$ or $U = \mathbb{F}_q$. $\square$

**Proposition 9.116.21 (the form of the chain).** Let $L$ be a minimal step that is not Galois, let $n_0$ and $y$ be as in Proposition 9.6.7 for $L$, put $G_L = \mathrm{Gal}(L(y)/L)$, and let $N_2(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = L(y)$ be a chain of defect steps as in Proposition 9.6.7, part 1. If some $L_i$ is stable under $G_L$, then $L_i = B_i(y)$ with $B_i = L_i \cap L$, and $B_i = N_2$ or $B_i = L$.

Status: proved here. It is elementary, with the argument of Lemma 9.26.15, part 1.

This statement is not in Lean.

*Proof.* The field $L_i$ contains $y$. The group $G_L$ acts on $L_i$, and its fixed field there is $L_i \cap L = B_i$. An element of $G_L$ that is trivial on $L_i$ fixes $y$ and $L$, so it is trivial. So $L_i/B_i$ is Galois with the group $G_L$. An element of $G_L$ that fixes $B_i(y)$ fixes $y$, so it is trivial, and $L_i = B_i(y)$. The field $B_i$ lies between $N_2$ and $L$, so $B_i = N_2$ or $B_i = L$ by minimality. $\square$

**Proposition 9.116.22 (Lemma 9.26.15 applies at no step).** In Proposition 9.116.21, the hypotheses of Lemma 9.26.15 hold at no step $L_i \subseteq L_{i+1}$ of the chain.

Status: proved here. It is elementary, given Lemma 9.26.15 with its status.

This statement is not in Lean.

*Proof.* Lemma 9.26.15 needs a $G_L$-stable $L_i$. By Proposition 9.116.21, $L_i = N_2(y) = L_0$ or $L_i = L(y) = L_n$. There is no step from $L_n$. Assume that Lemma 9.26.15 applies at the step from $L_0$. Its part 3, with $B_0 = N_2$, gives $\tilde\theta \in L \cap L_1$ such that $N_2(\tilde\theta) = L_1 \cap L$ is a defect step of degree $p$ over $N_2$ inside $L$. If $a = 1$, then $L = N_2(\tilde\theta)$ is an Artin-Schreier extension, so $L/N_2$ is Galois, which is false. If $a \ge 2$, then $N_2(\tilde\theta)$ lies strictly between $N_2$ and $L$, against minimality. $\square$

For $a \ge 2$ Proposition 9.116.20 gives a second proof for the chains with $n_0 = d$: no middle term of the chain is $G_L$-stable.

**Question 9.116.23 (equivariant generators, Q-EG).** Let $B = N_2(y)$ with the grading of Lemma 9.116.18, part 2, let $e \notin d\mathbb{Z}^m$, and let $g \in N_2y^e$ be such that $\wp_q(\Theta) = g$ defines an immediate extension of $B$ of degree $q$. Assume that the class $g + \wp_q(B)$ meets $\mathrm{Gen}_y(B)$. Does it meet $\mathrm{Gen}_y(B)$ at an element of $N_2y^e$ with a partner in some $N_2y^{e'}$?

Status: open for partners or frame coordinates that are not homogeneous. A question of this project. For homogeneous partners and homogeneous frame coordinates, Corollary 9.120.13 settles the frame line of the question at each $D < \infty$, relative to Corollary 9.68.2 and Theorem 9.49.6, part 1: Proposition 9.116.55 treats $D < 0$, and Proposition 9.120.12 treats $D = 0$.

**Remark 9.116.24 (what Q-EG would give).** Let $L$ be a minimal step that is not Galois.
1. For $a = 1$, Proposition 9.116.19, parts 4 and 1, shows: if the class $[y^bu]_{N_2(y)}$ has (a) of Theorem 9.28.27 over $k(y)$, and Q-EG has a positive answer for it, then $L$ is HR. But this is close to circular. By Proposition 9.116.19, part 4, Q-EG for this class is the statement "(a) for $L(y)$ over $N_2(y)$ implies twisted (a) for $L$", and twisted (a) is stronger than HR of $L$. So Q-EG moves no part of the difficulty to the Galois case, except form (a) over $N_2(y)$.
2. For $a \ge 2$, the same route needs form (a) for the $\mathbb{F}_q$-class $y^bu + \wp_q(N_2(y))$: an element $\Theta'$ with $\Theta' - \Theta \in N_2(y)$, $\wp_q(\Theta') \in \mathrm{Gen}_y(N_2(y))$, and a partner in $N_2(y)$. This is an $\mathbb{F}_q$-form of (a). It is not a case of (SEP)$^{\min}$, which concerns steps of degree $p$. The use of the Galois case step by step along a chain gives partners in the fields $L_i$, not one partner in $N_2(y)$.
3. The tame descent statement of Remark 9.26.16 for $L$ is, given HR of $L(y)$, equivalent to HR of $L$. So it is a reformulation, not a reduction. Also HR of $L(y)$ is itself open: it needs the Galois case of (SEP)$^{\min}$ over $N_2(y)$, and for $a \ge 2$ also HR on the intermediate bases of the induction of Theorem 9.99.7, so (SEP-NG)$^{\min}$.

The first level methods (Theorem 4.4.4, Proposition 4.5.12) work over monomial bases and keep the grading by the $y$-degree. This suggests that Q-EG has a positive answer, but we have no proof. Part E records which of the new tools keep the grading.

### Part E. An (F-P) family and tools for the residual classes

**Theorem 9.116.25 (an (F-P) family that is HR).** Take the data of Theorem 9.28.23: $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $t_1 = \wp(x_1^{-2}s)$ with $\lambda_1 = -p$, and $t_2 = t_\kappa$ of Lemma 9.28.22, part 2, with $\zeta_1 = 0$ and $\lambda_2 = 1/2$. Let $\kappa_0$ and $\beta = \nu(\kappa_0)$ be as there. The weights are those of the frame $(N_1, N_2, t_2)$. Let $w \in h(K_0)[S]$ be nonconstant, put $\mu_w = \min_{i \ge 1}w_i(w)$, $\mu_0 = \beta + p\mu_w$ and $g = t_1 + \kappa_0w(t_2)^p$, and assume that $\mu_0 < 0$ and $\nu(\kappa_0w(t_2)^p) > -p$.
1. $\wp(\theta) = g$ is a defect step over $N_2$.
2. $D_{N_1}(g) = \mu_0 < 0$, and it is attained by the polynomial maximizer $f_0 = t_1 + \kappa_0w^p$, with $M(f_0) = pM(w)$. For each $i \in M(w)$, $\beta_{pi}(f_0) = \beta + p\nu(w^{[i]}(t_2)) \notin p\Gamma$. So (P-all) fails at $f_0$, (C-step) fails, and $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $N_1$. No element of $[g]_{N_2}$ lies in $N_1$, so (Alt1') fails for the presentation $(t_1, t_2)$.
3. $(g, t_2)$ is a presentation of $N_2$, and (Alt1') holds for it. Also $N_2(\theta) = h(k(x, \theta, t_2))$, and $x, \theta, t_2$ are algebraically independent over $k$. So the step is HR.
4. For $w = S^j$ with $j \ge 1$ and $p \nmid j$ the hypotheses hold, with $\mu_w = 1/2$, $M(w) = \{1\}$, $M(f_0) = \{p\}$ and $\mu_0 = \beta + p/2$.

Status: proved here, relative to Propositions 9.28.16 and 9.28.17, Theorem 9.28.19, part 1, Proposition 9.32.3, part 1, and Theorem 9.75.2, with their status.

This statement is not in Lean.

*Proof.* By the properties (E), $t_2$ is a t-element over $N_1$ with $\operatorname{dist}(t_2, N_1) = 1/2$ and $\nu(t_2) = 0$. So $(N_1, N_2, t_2)$ is a frame with $\lambda = 1/2$, and its set of polynomial representatives of $[g]_{N_2}$ is the set $R$ of Definition 9.26.17 (the text after Definition 9.32.1).

(1) Put $P = \kappa_0w^p \in N_1[S]$. Then $\nu(P(t_2)) > -p = \lambda_1$, and Proposition 9.28.16 applies.

(2) Theorem 9.28.19, part 1, with $D = t_1$, $\kappa = \kappa_0$ and the given $w$, applies, because $\beta \notin p\Gamma$, $w \in N_1[S]$ is nonconstant and $\mu_0 < 0$. It gives: each $f \in R$ has $\mu_f \le \mu_0$, $f_0 \in R$ with $\mu_{f_0} = \mu_0$ and $M(f_0) = pM(w)$, and no element of $[g]_{N_2}$ lies in $N_1$. By Proposition 9.32.3, part 1, $D_{N_1}(g) = \mu_0$, and $f_0$ is a polynomial maximizer. In characteristic $p$ we have $w(S + T)^p = \sum_iw^{[i]}(S)^pT^{pi}$, so $(w^p)^{[pi]} = (w^{[i]})^p$, and $(w^p)^{[l]} = 0$ for $p \nmid l$. So $f_0^{[pi]} = \kappa_0(w^{[i]})^p$. For $i \in M(w)$ the element $w^{[i]}(t_2)$ is not $0$, because its weight is finite, and $\beta_{pi}(f_0) = \beta + p\nu(w^{[i]}(t_2))$ lies in $\beta + p\Gamma$, which does not meet $p\Gamma$. Here $pi \ge 2$ and $pi \in M(f_0)$. So $f_0$ fails (P-all). If (C-step) held, every polynomial maximizer would satisfy (P-all) (Theorem 9.75.2). So (C-step) fails, and Theorem 9.75.2 gives that $[g]_{N_2}$ contains no t-coordinate over $N_1$. The last claim is the definition of (Alt1') for $(t_1, t_2)$ (Definition 9.28.26).

(3) We have $t_1 = g - \kappa_0w(t_2)^p$ with $\kappa_0w(t_2)^p \in h(k(x, t_2))$. So $h(k(x, g, t_2))$ contains $k(x, t_1, t_2)$. It is henselian, so it contains $N_2$, and it lies in $N_2$. So $(g, t_2)$ is a presentation, and $g \in E_g \cap [g]_{N_2}$. The class contains $1 \cdot t_1 + v$ with $v = \kappa_0w(t_2)^p \in h(k(x, t_2))$. Proposition 9.28.17 with $u = 1$ gives the rest.

(4) Here $w^{[i]} = \binom{j}{i}S^{j-i}$ for $i \le j$, and $\nu(t_2) = 0$. So $w_i(w) = i/2$ when $\binom ji \ne 0$ in $k$. Since $p \nmid j$, $w^{[1]} = jS^{j-1} \ne 0$ and $w_1(w) = 1/2$. So $\mu_w = 1/2$ and $M(w) = \{1\}$. For $p$ odd, $\mu_0 = 1 - p + p/2 = 1 - p/2 < 0$. For $p = 2$, $\mu_0 = 1 - 2\sqrt2 + 1 = 2 - 2\sqrt2 < 0$. Also $\nu(\kappa_0t_2^{jp}) = \beta > -p$, by the proof of Theorem 9.28.23. $\square$

**Remark 9.116.26 (what the family shows).**
1. The case $j = 1$ is Theorem 9.28.23. For $j \ge 2$ the term $\kappa_0t_2^{jp}$ has the shape $aW^{jp}$ with $a \notin N_1^p$ that Remark 9.76.8, part 2, names, and still the step is HR. The case $p = 2$, $j = 2$ is excluded: there $w^{[1]} = 0$, $\mu_w = 1$ and $\mu_0 = 3 - 2\sqrt2 > 0$.
2. The field $N_1$ is not algebraically maximal on these data, because $[t_1]_{N_1}$ is a defect class (Lemma 9.28.14). So the label (F-P) of Theorem 9.75.8 applies here only in form: (C-step) fails for the reason that (F-P) names. The setting of Remark 9.76.8, part 2, has an algebraically maximal base, and the family does not test it. The link is an analogy.
3. For this family, the failure of (C-step) over $N_1$ is a failure of the partner $t_1$, that is, of (Alt1') for the presentation $(t_1, t_2)$. It is not a failure of (Alt1') for every presentation. The proof uses only the form $g = ut_1 + v$ with $u, v \in h(k(x, t_2))$ and $u \ne 0$, together with the hypotheses of Proposition 9.28.16 and Theorem 9.28.19. So every class of this pattern that has a representative of that form is HR.

**Lemma 9.116.27 (a root location lemma).** Let $M$ be a henselian valued field inside an algebraically closed field $\Omega'$, with the unique extension of the valuation. Let $t \in \Omega'$, let $P \in M[T]$ with $P(t) = 0$, and let $T_0 \in M$ with $\delta = \nu(t - T_0) \in \nu(M^\times)$. Assume that
$$\nu(P'(T_0)) + \delta < \nu(P^{[i]}(T_0)) + i\delta \quad \text{for each } i \ge 2.$$
Then $t \in M$.

Status: proved here. It is a standard lemma (Hensel's lemma and the count of integral roots).

This statement is not in Lean.

*Proof.* The left side of the inequality is finite: otherwise the strict inequality fails. So $P'(T_0) \ne 0$. Take $a \in M$ with $\nu(a) = \delta$, and put $Q(S) = P(T_0 + aS)/(aP'(T_0)) = \sum_iq_iS^i$. Then $q_i = a^{i-1}P^{[i]}(T_0)/P'(T_0)$, so $q_1 = 1$ and $\nu(q_i) = \nu(P^{[i]}(T_0)) + i\delta - \nu(P'(T_0)) - \delta > 0$ for $i \ge 2$. Put $s_1 = (t - T_0)/a$. Then $\nu(s_1) = 0$ and $Q(s_1) = 0$. So $q_0 = -s_1 - \sum_{i \ge 2}q_is_1^i$ has $\nu(q_0) \ge 0$ and the residue $-\bar s_1 \ne 0$. So $Q$ has integral coefficients, it is primitive because $q_1 = 1$, and its reduction is $\bar Q = \bar q_0 + S$. This reduction has the simple root $-\bar q_0$, so Hensel's lemma in $M$ gives a root $s_* \in M$ of $Q$ with $\nu(s_*) = 0$.

Now we count the roots of $Q$ in the valuation ring $\mathcal O'$ of $\Omega'$. Write $Q = q_n\prod_r(S - r)$ over its roots $r$ in $\Omega'$, with multiplicity. For the roots with $\nu(r) < 0$ write $S - r = -r(1 - S/r)$. Then $Q = c\prod_{\nu(r) < 0}(1 - S/r)\prod_{\nu(r) \ge 0}(S - r)$ with $c = q_n\prod_{\nu(r) < 0}(-r)$. Both products have integral coefficients and are primitive. By the lemma of Gauss the content is multiplicative, and $Q$ is primitive, so $\nu(c) = 0$. The reduction of the first product is $1$, and the reduction of the second is monic of degree equal to the number of roots in $\mathcal O'$. So this number is $\deg\bar Q = 1$. Both $s_1$ and $s_*$ are roots in $\mathcal O'$, so $s_1 = s_*$, and $t = T_0 + as_* \in M$. $\square$

**Corollary 9.116.28 (a one-inequality test for generators).** Let $u = t_1 + K(t_1)c$ with $K \in K_0[T]$ and $c \in E_2$. Assume that there is $T_0 \in K_0$ with $\delta = \nu(t_1 - T_0)$ and
$$\nu(1 + K'(T_0)c) + \delta < \nu(K^{[i]}(T_0)c) + i\delta \quad \text{for each } i \ge 2.$$
1. $N_2 = h(k(x, u, t_2))$, so $u \in \mathrm{Gen}(N_2)$ with the partner $t_2$.
2. If $u \in [g]_{N_2}$ for a defect step $\wp(\theta) = g$, then $N_2(\theta) = h(k(x, \theta', t_2))$ for each $\theta'$ with $\wp(\theta') = u$ and $\theta' - \theta \in N_2$, and (Alt1') holds for the presentation $(u, t_2)$.
3. If $u \in [u_0]_c$ for a minimal step $cX^q - X = u_0$ as in Theorem 9.116.15, then twisted (a) holds, and the step is HR.

The same holds with $t_1$ and $t_2$ exchanged and $c \in N_1$.

Status: proved here, from Lemma 9.116.27, Theorem 9.28.27 and Proposition 9.116.19, part 1.

This statement is not in Lean.

*Proof.* (1) Put $M = h(k(x, u, t_2)) \subseteq N_2$. It contains $E_2$, so $c \in M$, and $P(T) = T + K(T)c - u$ lies in $M[T]$ with $P(t_1) = 0$, $P' = 1 + K'c$ and $P^{[i]} = K^{[i]}c$ for $i \ge 2$. The element $t_1$ is transcendental over $K_0$, so $\delta$ is finite, and $\delta \in \Gamma = \nu(M^\times)$ because $N_2/K_0$ is immediate. Lemma 9.116.27 gives $t_1 \in M$. So $M \supseteq k(x, t_1, t_2)$, and $M = N_2$. (2) This is Theorem 9.28.27, (a) implies (b), with the explicit $\theta'$ of its proof: $h(k(x, \theta', t_2))$ contains $u$ and $t_2$, so $N_2$, and $\theta = \theta' - (\theta' - \theta)$. And $u \in E_u$. (3) This is Proposition 9.116.19, part 1. $\square$

For a constant $K$ the inequality is empty, and part 2 is Proposition 9.28.17 with $u = 1$. The same lemma tests the hypothesis of Corollary 9.28.28: if $D - \wp(c) = \Phi(t_1)$ with $\Phi \in K_0[T]$, and $T_0 \in K_0$ satisfies the inequality of Lemma 9.116.27 for $P = \Phi - (D - \wp(c))$ over $M = h(k(x, D - \wp(c)))$, then $N_1 = h(k(x, D - \wp(c)))$.

**Proposition 9.116.29 (frames over any first level).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $(a, b)$ be a presentation of $N_2$.
1. Assume that $(E_a, N_2, W)$ is a frame with $D_{E_a}(g) < \infty$, and that (C-step) holds for $[g]_{N_2}$ in this frame. Then $[g]_{N_2}$ contains some $W' \in \mathrm{Gen}(N_2)$ with the partner $a$, (Alt1') holds for the presentation $(W', a)$, and $N_2(\theta) = h(k(x, \theta', a))$ with $\wp(\theta') = W'$ and $\theta' - \theta \in N_2$.
2. Conversely, let $w \in [g]_{N_2} \cap \mathrm{Gen}(N_2)$ with the partner $z$. If $(E_z, N_2, w)$ is a frame and $D_{E_z}(g) < \infty$, then (C-step) holds in this frame.
3. So if $L = N_2(\theta)$ is not HR, then (C-step) fails in every frame $(E_a, N_2, W)$ with $D_{E_a}(g) < \infty$, over every presentation $(a, b)$.

Status: proved here, relative to Theorem 9.75.2 with its status. Part 3 adds Theorem 9.28.27.

This statement is not in Lean.

*Proof.* The field $E_a$ is henselian, contains $h(K_0)$, and has the value group $\Gamma$ and the residue field $k$, because it lies in $N_2$. So it can be the base of a frame. (1) Theorem 9.75.2 gives a t-coordinate $W' \in [g]_{N_2}$ of $N_2$ over $E_a$. So $N_2 = E_a(W')^h$ (Definition 9.26.2, part 2), which lies in $h(k(x, a, W'))$. So $W' \in \mathrm{Gen}(N_2)$ with the partner $a$, and $W' \in E_{W'}$. Theorem 9.28.27, (a) implies (b), gives the last claim. (2) By Definition 9.32.1, part 1, $w$ is a t-coordinate of $N_2$ over $E_z$, and it lies in the class. Theorem 9.75.2 gives (C-step). (3) Part 1 and Theorem 9.28.27. $\square$

Theorem 9.116.25 shows that (C-step) can fail over $N_1$ while (a) holds with the generator $g$ and the partner $t_2$. Part 3 is empty for a first level over which no frame exists.

**Proposition 9.116.30 (the finite precision form of HR).** Let $L = N_2(\theta)$ be a finite separable immediate extension of $N_2$. Let $a, b \in L$ and $A = k(x, a, b)$. For $u \in L$ separable algebraic over $A$ put $\kappa_A(u) = \max\nu(u - u')$, over the roots $u' \ne u$ of the minimal polynomial of $u$ over $A$, with $\kappa_A(u) = -\infty$ if $u \in A$. Then $L = h(A)$ if and only if:
- (i) $J(a, b) \ne 0$, and
- (ii) $\operatorname{dist}(u, A) > \kappa_A(u)$ for $u = t_1, t_2, \theta$.

Under (i), each element of $L$ is separable algebraic over $A$, so (ii) makes sense.

Status: proved here, relative to Theorem 9.93.7 through Theorem 9.116.2 and Proposition 9.116.5. It holds for every finite separable immediate extension, Galois or not.

This statement is not in Lean.

*Proof.* Assume (i). By Proposition 9.116.5, part 1, $(x, a, b)$ is a $p$-basis of $\hat L$. This is the conclusion of Step 1 of the proof of Theorem 9.116.2, and Steps 2 and 3 of that proof use nothing else. They give that $L/A$ is algebraic and that $L/h(A)$ is separable. The extension $h(A)/A$ is separable algebraic. So $L/A$ is separable algebraic.

If. Let $u \in \{t_1, t_2, \theta\}$. By (ii) there is $c \in A$ with $\nu(u - c) > \kappa_A(u)$. The minimal polynomial of $u$ over $h(A)$ divides that over $A$, so the conjugates of $u$ over $h(A)$ are among those over $A$. Krasner's lemma (Theorem 4.2.9) in the henselian field $h(A)$ gives $u \in h(A)(c) = h(A)$. So the henselian field $h(A) \subseteq L$ contains $k(x, t_1, t_2)$ and $\theta$. So it contains $N_2$ and $L$.

Only if. Proposition 9.116.5, part 2, gives (i). Since $\nu$ has rank one, $h(A) \subseteq \hat A$ (Theorem 4.2.11, part 3). So $\operatorname{dist}(u, A) = \infty > \kappa_A(u)$ for each $u \in L$. $\square$

**Remark 9.116.31 (how to read Proposition 9.116.30).**
1. For $u$ separable algebraic over $A$, rank one and Krasner's lemma give: $u \in h(A)$ if and only if $\operatorname{dist}(u, A) = \infty$ if and only if $\operatorname{dist}(u, A) > \kappa_A(u)$. So Proposition 9.116.30 says: $L = h(A)$ if and only if $J(a, b) \ne 0$ and $t_1, t_2, \theta \in h(A)$. This is close to the definition.
2. Its use is the finite precision. For a given pair $(a, b)$, one element $c_u \in A$ per $u$ with $\nu(u - c_u) > \kappa_A(u)$ decides HR. Since $K_0 \subseteq A$, a sufficient condition is $\operatorname{dist}(u, K_0) > \kappa_A(u)$ for $u = t_1, t_2, \theta$. But $\kappa_A(u)$ needs the conjugates of $u$ over $A$, and these are as hard to know as $h(A)$. So the condition is finite, not effective. Lemma 9.116.27 gives a test with no conjugates: if $u$ is a root of $P \in A[T]$ and some $T_0 \in A$ satisfies its inequality, then $u \in h(A)$.
3. Proposition 9.116.30 does not use the Artin-Schreier form. So it decides HR for the minimal steps of Part D over $k(x)$, with no tame base change.

**Definition 9.116.32 (the reduced odd part).** Work in Setting H, so $H = k((x^\Gamma))$. For $h = \sum_\gamma a_\gamma x^\gamma \in H$ put
$$R_H(h) = \sum_{\gamma' < 0,\ \gamma' \notin p\Gamma}\Big(\sum_{e \ge 0}a_{p^e\gamma'}^{p^{-e}}\Big)x^{\gamma'}.$$
The group $\Gamma$ is free, so each $\gamma < 0$ in $\Gamma$ is $p^e\gamma'$ for exactly one $e \ge 0$ and one $\gamma' \notin p\Gamma$. The inner sum is finite, because $p^e\gamma' \to -\infty$ and the support of $h$ is bounded below. The field $k$ is perfect, so the roots $a^{p^{-e}}$ exist. The support of $R_H(h)$ lies in $\{p^{-e}\gamma : \gamma \in \operatorname{supp}h, \gamma < 0, e \ge 0\}$, which is well ordered by the proof of Lemma 9.116.33, part 1.

**Lemma 9.116.33 (the reduced odd part).** In Setting H:
1. $h - R_H(h) \in \wp(H)$ for each $h \in H$.
2. $R_H(\wp(c)) = 0$ for each $c \in H$. So $R_H$ is constant on the classes modulo $\wp(H)$, and $R_H(h) = 0$ if and only if $h \in \wp(H)$.
3. If $\nu(h) < 0$ and $\nu(h) \notin p\Gamma$, then the least exponent of $R_H(h)$ is $\nu(h)$, with the coefficient $a_{\nu(h)}$.
4. $R_H$ is additive, and $R_H(P) = P$ for each finite sum $P$ of terms $cx^v$ with $c \in k$, $v < 0$ and $v \notin p\Gamma$.

Status: proved here. It is the standard computation of $H/\wp(H)$ for a Hahn field over a free group of finite rank.

This statement is not in Lean.

*Proof.* (1) Write $h = h_+ + a_0 + h_-$, where $h_+$ has its support in $(0, \infty)$ and $h_-$ in $(-\infty, 0)$. The field $H$ is henselian and $\nu(h_+) > 0$, so $h_+ \in \wp(H)$ (Lemma 9.28.1, part 1, over $H$). The field $k$ is algebraically closed, so $a_0 = \wp(b_0)$ with $b_0 \in k$. For $a \in k$, $e \ge 1$ and $\gamma' \notin p\Gamma$ the telescoping identity
$$\wp\Big(\sum_{i=1}^{e}a^{p^{-i}}x^{p^{e-i}\gamma'}\Big) = ax^{p^e\gamma'} - a^{p^{-e}}x^{\gamma'}$$
holds, because the $i$-th term gives $a^{p^{-i+1}}x^{p^{e-i+1}\gamma'} - a^{p^{-i}}x^{p^{e-i}\gamma'}$. Let $c = \sum_\gamma\sum_{i=1}^{e(\gamma)}a_\gamma^{p^{-i}}x^{p^{-i}\gamma}$, with the outer sum over $\gamma \in \operatorname{supp}h_-$ and $\gamma = p^{e(\gamma)}\gamma'$. This family is summable. Let $m_0 = \min\operatorname{supp}h$. If $\delta = p^{-i}\gamma \le \delta_0 < 0$, then $p^i|\delta_0| \le |\gamma| \le |m_0|$, so $i$ is bounded. So each $\delta$ has finitely many representations. A strictly decreasing sequence of such $\delta$ would give, after passing to a subsequence with a constant $i$, a strictly decreasing sequence $p^i\delta$ in $\operatorname{supp}h$, which is impossible. The Frobenius map acts termwise on summable families of $H$. So $\wp(c) = \sum_\gamma(a_\gamma x^\gamma - a_\gamma^{p^{-e(\gamma)}}x^{\gamma'})$, over the $\gamma$ with $e(\gamma) \ge 1$. So $h_- - \wp(c) = R_H(h)$, and $h - R_H(h) \in \wp(H)$.

(2) Let $c = \sum_\delta c_\delta x^\delta$. Then $\wp(c) = \sum_\delta(c_\delta^px^{p\delta} - c_\delta x^\delta)$. At $\gamma' < 0$ with $\gamma' \notin p\Gamma$, the coefficient of $R_H(\wp(c))$ is $\sum_{e \ge 0}\big(c_{p^{e-1}\gamma'}^{p^{-(e-1)}} - c_{p^e\gamma'}^{p^{-e}}\big)$, where $c_{p^{-1}\gamma'} = 0$ because $p^{-1}\gamma' \notin \Gamma$. This sum telescopes to $-c_{p^E\gamma'}^{p^{-E}}$ for large $E$, which is $0$ because the support of $c$ is bounded below. With part 1, $R_H(h) = 0$ implies $h \in \wp(H)$.

(3) A term of $h$ at $p^e\gamma' \ge \nu(h)$ goes to $\gamma' \ge p^{-e}\nu(h) \ge \nu(h)$, with equality only for $e = 0$ and $\gamma' = \nu(h)$. (4) This is clear from the definition. $\square$

**Proposition 9.116.34 (the shape of an infinite peeling).** Work in Setting H. Let $g = D + E$ be as in Proposition 9.116.12, and assume that its peeling never stops, with $v_n \uparrow v^* \le 0$. Then
$$R_H(D) = \sum_{j \ge 0}c_jx^{v_j} + r_D, \qquad R_H(E) = -\sum_{j \ge 0}c_jx^{v_j} + r_E,$$
where $r_D$ and $r_E$ have their supports in $[v^*, 0)$. So $\operatorname{supp}R_H(g) \subseteq [v^*, 0)$, and the series $\sum_jc_jx^{v_j}$ has infinite support.

Status: proved here, from Proposition 9.116.12 and Lemma 9.116.33.

This statement is not in Lean.

*Proof.* In Setting H the fields $N_1$ and $E_2$ lie in $H$. Let $D_n \in [D - P_n]_{N_1}$ attain the supremum $v_n$ (Lemma 9.28.1, part 3). Then $\nu(D_n) = v_n < 0$, $v_n \notin p\Gamma$, and the coefficient of $D_n$ at $x^{v_n}$, which is the residue of $D_n/x^{v_n}$, is $c_n$ (Proposition 9.116.12, part 2). This does not depend on the choice of $D_n$: two elements of the class with the value $v_n$ differ by some $\wp(z)$, and $\nu(\wp(z)) > v_n$, because $\nu(\wp(z))$ is in $p\Gamma$ or not negative (Lemma 9.28.1, part 4). Also $D_n \equiv D - P_n$ modulo $\wp(N_1) \subseteq \wp(H)$. By Lemma 9.116.33, parts 2 and 4, $R_H(D) - P_n = R_H(D_n)$, and by part 3 this has the least exponent $v_n$, with the coefficient $c_n$. So $R_H(D) - P_{n+1}$ has no term at an exponent at most $v_n$, for every $n$. This gives the claim for $D$. The same argument with $E_n \in [E + P_n]_{E_2}$, whose coefficient at $x^{v_n}$ is $-c_n$, gives the claim for $E$. Then $R_H(g) = R_H(D) + R_H(E) = r_D + r_E$. The $v_j$ are pairwise different, so the series has infinite support. $\square$

**Corollary 9.116.35 (finite support stops the peeling).** In Proposition 9.116.34, if $R_H(D)$ or $R_H(E)$ has finite support, the peeling stops. This holds if $D$ or $E$ is congruent modulo $\wp(H)$ to an element of $\hat K_0$. If also $t_2$ is a t-element over $N_1$, then $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$, and the step is HR.

Status: proved here, from Proposition 9.116.34 and Lemma 9.116.33. The last claim is relative to Corollary 9.28.30, through Proposition 9.116.12, part 4.

This statement is not in Lean.

*Proof.* An infinite peeling gives infinitely many points of $\operatorname{supp}R_H(D)$ below $v^*$, and the same for $E$ (Proposition 9.116.34). Let $c \in \hat K_0$, which lies in $H$ because $H$ is complete. Take $r \in K_0$ with $\nu(c - r) > 0$. Then $c$ and $r$ have the same terms at negative exponents, and $R_H$ sees only those, so $R_H(c) = R_H(r)$. Write $r = A/B$ with $A, B \in k[x]$. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, so $B$ has a unique term $bx^\beta$ of least value, and $B = bx^\beta(1 + \varepsilon)$ with $\nu(\varepsilon) > 0$. Then $1/(1 + \varepsilon) = \sum_n(-\varepsilon)^n$, and the support of $r$ lies in a finite set plus the monoid generated by the finitely many exponents of $\varepsilon$. These exponents are positive, so the monoid has only finitely many elements below any bound. So $r$ has finitely many terms at negative exponents, and $R_H(r)$ has finite support. By Lemma 9.116.33, part 2, the same holds for each element congruent to $c$ modulo $\wp(H)$. The last claim is Proposition 9.116.12, part 4. $\square$

**Proposition 9.116.36 (linear parts).** Let $\wp(\theta) = g$ be a defect step over $N_2$. If $[g]_{N_2}$ contains $D + E$ with $D \in N_1$ and $E = ut_2 + v$, where $u, v \in N_1$ and $u \ne 0$, then $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$ and the step is HR in the form (b) of Theorem 9.28.27. The same holds for $D = ut_1 + v$ with $u, v \in E_2$, $u \ne 0$, and $E \in E_2$. No condition on the peeling is needed.

Status: proved here, from Theorem 9.28.27.

This statement is not in Lean.

*Proof.* We have $D + E = ut_2 + (v + D)$ with $u, v + D \in N_1 = h(k(x, t_1))$. This is (Alt3) for the pair $(t'_1, t'_2) = (t_2, t_1)$, which is a presentation of $N_2$. Theorem 9.28.27, (c) implies (a) and (b), gives the claim. The second case is (Alt3) for $(t_1, t_2)$. $\square$

**Example 9.116.37 (one side can peel without end).** Take the data of Theorem 9.28.23, with $\zeta_1 = 0$ and $\zeta_i \in p\Gamma$ for $i \ge 2$. Lemma 9.28.22 allows any strictly increasing $\zeta_i \in \Gamma$ with the limit $\lambda_2$, and $p\Gamma = p\mathbb{Z} + p\mathbb{Z}\sqrt2$ is dense in $\mathbb{R}$, so this choice is possible. Let $\rho = x_1^{-1}$, so $\gamma = \nu(\rho) = -1 \notin p\Gamma$, and let $E = \rho t_2 \in E_2$. Let $a_n = \sum_{i \le n}\kappa_ix^{\zeta_i} \in K_0$ be the partial sums of $t_2$. Then for each $n$ the class $[E - \rho a_n]_{E_2}$ is ramified, with the supremum $\gamma + \zeta_{n+1}$. So the $E$ side of a peeling, with $P_n = -\rho a_n$, $c_j = -\kappa_{j+1}$ and $v_j = \gamma + \zeta_{j+1}$, never stops.

Status: proved here, from Lemma 9.28.22 and Lemma 9.28.1.

This statement is not in Lean.

*Proof.* By the properties (E), $\nu(t_2 - a_n) = \zeta_{n+1}$. So $E - \rho a_n = \rho(t_2 - a_n)$ has the value $\gamma + \zeta_{n+1}$. This value is negative, because $\zeta_{n+1} < 1/2$, and it lies in $\gamma + p\Gamma$, so it is not in $p\Gamma$. By Lemma 9.28.1, part 2, no element of the class has a larger value, so the supremum is attained, and the class is ramified (Lemma 9.28.1, part 3). The terms $c_jx^{v_j}$ are those of $\rho t_2$. $\square$

This is not an infinite peeling of a defect step. A peeling needs both sides, and we give no $D$. By Proposition 9.116.34 an infinite joint peeling needs $D \in N_1$ with $R_H(D) = -R_H(\rho t_2)$ below $\gamma + 1/2$, and we do not know whether such a $D$ exists. Also every defect step with a separated form $D + \rho t_2$ is HR, by Proposition 9.116.36 with $u = \rho \in K_0$ and $v = 0$, whatever the peeling does.

**Proposition 9.116.38 (what a bad separated step must satisfy).** Work in Setting H with $t_2$ a t-element over $N_1$. Let $\wp(\theta) = g$ be a defect step over $N_2$ with a separated form, and assume that $N_2(\theta)$ is not HR. Then for every separated form $D + E \in [g]_{N_2}$, with $D \in N_1$ and $E \in E_2$:
1. $E$ is not of the form $ut_2 + v$ with $u, v \in N_1$, $u \ne 0$, and $D$ is not of the form $ut_1 + v$ with $u, v \in E_2$, $u \ne 0$;
2. no $D - \wp(c)$ with $c \in N_1$ generates $N_1$, and no $E - \wp(c)$ with $c \in E_2$ generates $E_2$;
3. both $[D]_{N_1}$ and $[E]_{E_2}$ are ramified, and the peeling never stops;
4. $R_H(D)$ and $R_H(E)$ have infinite support, with the opposite initial parts $\pm\sum_jc_jx^{v_j}$, and neither $D$ nor $E$ is congruent modulo $\wp(H)$ to an element of $\hat K_0$.

Also (Alt1') fails for every presentation of $N_2$.

Status: proved here. Items 1 to 4 are relative to Corollaries 9.28.28 and 9.28.30 through the results cited in the proof. The last claim is relative to Theorem 4.1.2, through Proposition 9.116.10.

This statement is not in Lean.

*Proof.* (1) Proposition 9.116.36. (2) Corollary 9.28.28. (3) Corollary 9.28.30 and Lemma 9.28.1, and Proposition 9.116.12, part 4. (4) Proposition 9.116.34 and Corollary 9.116.35. The last claim is Proposition 9.116.10, parts 2 and 3. $\square$

A natural test case is $g = r_1t_1^p + r_2t_2^p$ with $r_1, r_2 \in K_0$. Proposition 9.28.16 does not apply to it, because $g$ is not of the form $t_1 + P(t_2)$. Part F treats it. For monomials $r_i$ with $\nu(r_i) \notin p\Gamma$ its class is never a defect class (Corollary 9.116.44). For general $r_i$ it has a separated form, and Proposition 9.116.46 and Theorem 9.116.49 control it.

**Lemma 9.116.39 (the grading after the tame base change).** Let $d \ge 1$ divide $q - 1$, let $y_i^d = x_i$, put $B = N_2(y)$, and let $\pi_e$ be the projection of $B = \bigoplus_eN_2y^e$ onto $N_2y^e$, for $e \in \{0, \dots, d - 1\}^m$ (Lemma 9.116.18, part 2).
1. The values $\nu(y^e)$ lie in pairwise different cosets of $\Gamma$. So $\nu(\sum_ey^ez_e) = \min_e\nu(y^ez_e)$ for $z_e \in N_2$, and $\nu(\pi_e(z)) \ge \nu(z)$ for $z \in B$.
2. $\pi_e \circ \wp_q = \wp_q \circ \pi_e$. So $\pi_b(C) \subseteq C$ for each class $C = y^bu + \wp_q(B)$ with $u \in N_2$.
3. Let $M \subseteq N_2$ be a henselian field with $K_0 \subseteq M$. Then $M(y) = \bigoplus_eMy^e$, $[M(y) : M] = d^m$, and $\pi_e(M(y)) = My^e$.
4. Let $q = p$, so $d$ divides $p - 1$, and let $H' = k((y^{\Gamma'}))$ with $\Gamma' = \frac1d\Gamma$. Then $R_{H'}$, defined as in Definition 9.116.32 with $\Gamma'$ in place of $\Gamma$, maps the terms of each $y$-degree to terms of the same $y$-degree.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) We have $\nu(y^e) = \sum_ie_i\nu(x_i)/d$, and the $\nu(x_i)$ are a basis of $\Gamma$. So $\nu(y^e) - \nu(y^{e'}) \in \Gamma$ if and only if $d$ divides $e - e'$. Terms with pairwise different values have the minimum value. (2) Lemma 9.116.18, part 2: $\wp_q$ maps each $N_2y^e$ into itself, and $\wp_q$ is additive. (3) The value group of $M$ is $\Gamma$, because $K_0 \subseteq M \subseteq N_2$. By part 1 the ramification index of $M(y)/M$ is at least $d^m$, and the degree is at most $d^m$. So the $y^e$ are a basis of $M(y)$ over $M$. (4) The map moves a term at $p^e\gamma'$ to $\gamma'$, and $p^e\gamma' - \gamma' = (p^e - 1)\gamma'$. Here $d$ divides $p - 1$, so it divides $p^e - 1$, and $d\gamma' \in \Gamma$. So the difference lies in $\Gamma$. $\square$

**Proposition 9.116.40 (which routes keep the grading).** Let $L = N_2(X)$ with $cX^q - X = u$ be a minimal step that is not Galois, in the normal form of Theorem 9.116.15, part 3, and let $b$, $y$ and $B = N_2(y)$ be as in Lemma 9.116.18. Put $C = y^bu + \wp_q(B)$.
1. ((Alt3) route.) Assume that $C$ contains $\alpha t_1 + \beta$ with $\alpha, \beta \in E_2(y)$. Then $\pi_b(\alpha t_1 + \beta) = y^b(\alpha't_1 + \beta')$ with $\alpha', \beta' \in E_2$, and $\alpha't_1 + \beta' \in [u]_c$. If $\alpha' \ne 0$, twisted (Alt3) holds, and $L$ is HR. If $\alpha' = 0$, twisted (Alt1') holds for the presentation $(t_2, t_1)$, and $L$ is HR relative to Theorem 4.1.2.
2. ((Alt1') route for a homogeneous presentation.) Let $a', b' \in N_2$ and $e_1, e_2 \in \mathbb{Z}^m$ with $B = h(k(y, y^{e_1}a', y^{e_2}b'))$, and assume that $C$ meets $h(k(y, y^{e_1}a'))$. Then $N_2 = h(k(x, a', b'))$, and $[u]_c$ meets $h(k(x, a'))$. So twisted (Alt1') holds, and $L$ is HR relative to Theorem 4.1.2.
3. (Lemma 9.116.27 and Proposition 9.116.30.) These need no grading: Corollary 9.116.28, part 3, and Proposition 9.116.30 apply to $L$ over $k(x)$ directly.
4. (Frames, for $q = p$.) Let $(B', B, W)$ be a frame over $k(y)$ with $B' = M(y)$ for a henselian $M \subseteq N_2$ that contains $K_0$, and with $W = y^{e_W}W_0$, $W_0 \in N_2$. Let $C$ be a defect class with $D = D_{B'}(y^bu) < \infty$. For $F = \sum_ic_iS^i \in B'[S]$ put $F_b = \sum_i\pi_{b - ie_W}(c_i)S^i$. Then $F_b \in B'[S]$, $F_b(W) = \pi_b(F(W))$ and $F_b^{[j]}(W) = \pi_{b - je_W}(F^{[j]}(W))$, so $w_j(F_b) \ge w_j(F)$ for each $j$. If $F$ is a polynomial maximizer of $C$, then $F_b$ is a polynomial maximizer of $C$, and $F_b(W)$ is homogeneous of degree $b$.

Status: proved here. Parts 1 and 2 are elementary up to the final HR claims, which have the status of Proposition 9.116.19, parts 1 to 3. Part 4 is elementary, with Proposition 9.32.3, parts 1 and 2.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.116.39, part 3, with $M = E_2$, the field $E_2(y)$ is $\bigoplus_eE_2y^e$, and it is $h(k(y, t_2))$, because it is henselian, finite over $E_2$, and generated over $E_2$ by $y$. The map $\pi_b$ is $N_2$-linear, and $t_1$ has the degree $0$. So $\pi_b(\alpha t_1 + \beta) = \pi_b(\alpha)t_1 + \pi_b(\beta) = y^b(\alpha't_1 + \beta')$ with $\alpha', \beta' \in E_2$. It lies in $C$ by Lemma 9.116.39, part 2, so $\alpha't_1 + \beta' \in [u]_c$ by Lemma 9.116.18, part 3. If $\alpha' \ne 0$, this is twisted (Alt3) for $(t_1, t_2)$, and Proposition 9.116.19, parts 2 and 1, gives HR. If $\alpha' = 0$, then $\beta' \in E_2 \cap [u]_c$, which is twisted (Alt1') for $(t_2, t_1)$, and Proposition 9.116.19, part 3, gives HR.

(2) Put $M = h(k(x, a'))$. The field $M(y)$ is henselian and contains $y$ and $y^{e_1}a'$. The field $h(k(y, y^{e_1}a'))$ contains $x$, $y$ and $a'$, so it contains $M$. So $h(k(y, y^{e_1}a')) = M(y)$. Let $z \in C \cap M(y)$. By Lemma 9.116.39, parts 2 and 3, $\pi_b(z) \in C \cap My^b$, so $\pi_b(z) = y^bu'$ with $u' \in M$, and $u' \in [u]_c$ by Lemma 9.116.18, part 3. Put $N' = h(k(x, a', b')) \subseteq N_2$. The field $N'(y)$ is henselian and contains $y$, $y^{e_1}a'$ and $y^{e_2}b'$, so $N'(y) = B = N_2(y)$. By Lemma 9.116.39, part 3, $[N'(y) : N'] = d^m = [N_2(y) : N_2]$. So $[N_2 : N'] = 1$, and $N_2 = N'$. So $(a', b')$ is a presentation of $N_2$, and $u' \in h(k(x, a')) \cap [u]_c$. Proposition 9.116.19, part 3, gives HR.

(3) Corollary 9.116.28 and Proposition 9.116.30 use no Artin-Schreier form.

(4) By Lemma 9.116.39, part 3, $\pi_e(B') = My^e \subseteq B'$, so $F_b \in B'[S]$. Write $c_iW^i = \sum_e\pi_e(c_i)y^{ie_W}W_0^i$. The term with $e = b - ie_W$, read modulo $d$, is the part of $c_iW^i$ of degree $b$. Summing over $i$ gives $F_b(W) = \pi_b(F(W))$. In the same way, $F^{[j]}(W) = \sum_i\binom ijc_iW^{i-j}$, and its part of degree $b - je_W$ is $\sum_i\binom ij\pi_{b - ie_W}(c_i)W^{i-j} = F_b^{[j]}(W)$. Lemma 9.116.39, part 1, gives $\nu(F_b^{[j]}(W)) \ge \nu(F^{[j]}(W))$, so $w_j(F_b) \ge w_j(F)$. Let $F$ be a polynomial maximizer. Then $F_b(W) = \pi_b(F(W)) \in C$ (Lemma 9.116.39, part 2), so $F_b$ is a polynomial representative. If $F_b$ were constant, then $F_b(W) \in B' \cap C$, and $D = \infty$ by Proposition 9.32.3, part 2, against $D < \infty$. So $F_b$ is not constant, $\mu_{F_b} \ge \mu_F = D$, and $\mu_{F_b} \le D$ by Proposition 9.32.3, part 1. So $F_b$ is a polynomial maximizer. $\square$

Part 4 is the first step of Proposition 9.116.55, which shows that at $D < 0$ the t-coordinate that Corollary 9.68.2 builds from a homogeneous polynomial maximizer is homogeneous. This gives a homogeneous generator, so twisted (a), whenever (C-step) holds in a homogeneous frame at $D < 0$. For a presentation that is not homogeneous, part 2 says nothing. The map $R_{H'}$ keeps the $y$-degree (Lemma 9.116.39, part 4), but a peeling over $B$ is not defined in this section, and $R_{H'}$ produces no generator. So the peeling does not answer Q-EG.

**Question 9.116.41 ((SEP2-min)).** Let $\wp(\theta) = g$ be a defect step over a cell-2 base $N_2$. Is there a presentation $(a, b)$ of $N_2$ such that $[g]_{N_2}$ meets $h(k(x, a))$?

Status: open. A question of this project.

A positive answer for every Galois minimal step gives (SEP) for these steps, relative to Theorem 4.1.2 (Proposition 9.116.10). The converse is the open question whether HR implies (Alt1') for some presentation. A counterexample must fail, for every presentation $(a, b)$: the form $\alpha a + \beta$ with $\alpha, \beta \in h(k(x, b))$ and $\alpha \ne 0$ (Theorem 9.28.27); the inequality of Corollary 9.116.28 with $a$ in place of $t_1$; and (C-step) in every frame over $h(k(x, a))$ with a finite frame supremum (Proposition 9.116.29). If it has a separated form, it must also satisfy Proposition 9.116.38. By Proposition 9.116.30 a positive answer is a finite precision statement for each candidate pair. For the minimal steps that are not Galois and have degree $p$, Corollary 9.116.54 shows that the twisted form of the question has the same shape, and that it needs no tame descent.


### Part F. The additive class and the twisted Theorem 9.28.27 in degree $p$

This part does two things. First, it treats the class of $g = r_1t_1^p + r_2t_2^p$ with $r_1, r_2 \in K_0$. Second, it proves the twisted form of Theorem 9.28.27 for the minimal steps $cX^p - X = u$ that are not Galois, directly over $N_2$ and with no tame descent of HR. We write $\mathcal{E} = \{0, \dots, p - 1\}^m$ and $x^e = \prod_ix_i^{e_i}$ for $e \in \mathcal{E}$. The monomials $x^e$, $e \in \mathcal{E}$, are a basis of $K_0$ over $K_0^p = k(x_1^p, \dots, x_m^p)$, because $k$ is perfect. So each $r \in K_0$ has a unique form $r = \sum_{e \in \mathcal{E}}x^er_e^p$ with $r_e \in K_0$.

**Lemma 9.116.42 (the graded value).** Let $F'$ be a field with $K_0 \subseteq F' \subseteq \tilde\Omega$ and the value group $\Gamma$.
1. The values $\nu(x^e)$, $e \in \mathcal{E}$, lie in pairwise different cosets of $p\Gamma$.
2. Let $z_e \in F'$ for $e \in \mathcal{E}$, not all $0$. Then $\nu(\sum_ex^ez_e^p) = \min_e(\nu(x^e) + p\nu(z_e))$, and the minimum is attained at one $e$ only.
3. If $z_0 = 0$ and some $z_e \ne 0$, then $\nu(\sum_ex^ez_e^p) \notin p\Gamma$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) $\nu(x^e) - \nu(x^{e'}) = \sum_i(e_i - e'_i)\nu(x_i)$. The $\nu(x_i)$ are a basis of $\Gamma$, so this lies in $p\Gamma$ if and only if $p$ divides each $e_i - e'_i$, that is, if and only if $e = e'$. (2) A nonzero term $x^ez_e^p$ has its value in $\nu(x^e) + p\Gamma$, because $F'$ has the value group $\Gamma$. By part 1 the nonzero terms have pairwise different values. So the value of the sum is the least of them, and it is attained once. (3) By part 2 the minimum is at some $e \ne 0$, and $\nu(x^e) + p\Gamma$ does not meet $p\Gamma$ by part 1. $\square$

**Proposition 9.116.43 (the additive form).** Let $r_1, r_2 \in K_0$, not both $0$, and put $g = r_1t_1^p + r_2t_2^p$. Write $r_i = \sum_ex^er_{i,e}^p$, and put $a_i = r_{i,0}$, $r'_i = r_i - a_i^p$ and $f_i(T) = a_iT + r'_iT^p \in K_0[T]$.
1. $g = \sum_{e \in \mathcal{E}}x^ez_e^p$ with $z_e = r_{1,e}t_1 + r_{2,e}t_2$.
2. $g - \wp(z_0) = f_1(t_1) + f_2(t_2)$. So $g$ has the separated form $D + E$ with $D = f_1(t_1) \in N_1$ and $E = f_2(t_2) \in E_2$.
3. If $a_1 = a_2 = 0$, then $[g]_{N_2}$ is trivial (if $\nu(g) > 0$) or ramified (if $\nu(g) < 0$). It is not a defect class.

Status: proved here. It is elementary, with Lemma 9.28.1. It holds for all the data of the Setting. Setting H is not needed.

This statement is not in Lean.

*Proof.* (1) $r_it_i^p = \sum_ex^e(r_{i,e}t_i)^p$. Sum over $i$. In characteristic $p$, $(r_{1,e}t_1)^p + (r_{2,e}t_2)^p = z_e^p$.

(2) $g - \wp(z_0) = g - z_0^p + z_0 = z_0 + \sum_{e \ne 0}x^ez_e^p$. Here $z_0 = a_1t_1 + a_2t_2$, and $\sum_{e \ne 0}x^ez_e^p = \sum_i\sum_{e \ne 0}x^er_{i,e}^pt_i^p = r'_1t_1^p + r'_2t_2^p$. The sum is $f_1(t_1) + f_2(t_2)$.

(3) Now $z_0 = 0$. Some $r_{i,e}$ with $e \ne 0$ is not $0$, because $r_i \ne 0$ for some $i$ and $r_{i,0} = 0$. Then $z_e \ne 0$, because $1, t_1, t_2$ are linearly independent over $K_0$ (the elements $x, t_1, t_2$ are algebraically independent). The field $N_2$ contains $K_0$ and has the value group $\Gamma$. By Lemma 9.116.42, part 3, $g \ne 0$ and $\nu(g) \notin p\Gamma$, so $\nu(g) \ne 0$. If $\nu(g) > 0$, then $g \in \wp(N_2)$ (Lemma 9.28.1, part 1), and the class is trivial. If $\nu(g) < 0$, no element of the class has a larger value (Lemma 9.28.1, part 2). So the supremum of the class is attained, and the class is ramified (Lemma 9.28.1, part 3). $\square$

**Corollary 9.116.44 (monomial coefficients).** Let $r_i = c_ix^{\beta_i}$ with $c_i \in k$ and $\beta_i \in \mathbb{Z}^m$, not both $c_i$ equal to $0$, and assume that $\nu(x^{\beta_i}) \notin p\Gamma$ when $c_i \ne 0$. Then $[r_1t_1^p + r_2t_2^p]_{N_2}$ is not a defect class.

Status: proved here, from Proposition 9.116.43.

This statement is not in Lean.

*Proof.* Let $c_i \ne 0$. Write $\beta_i = e + p\beta'$ with $e \in \mathcal{E}$ and $\beta' \in \mathbb{Z}^m$. Then $e \ne 0$, because $\nu(x^{\beta_i}) \notin p\Gamma$. So $r_i = x^e(c_i^{1/p}x^{\beta'})^p$ with $c_i^{1/p} \in k$, and $a_i = r_{i,0} = 0$. If $c_i = 0$, then $a_i = 0$ too. Proposition 9.116.43, part 3, gives the claim. $\square$

So the test case of the paragraph after Proposition 9.116.38, with monomial coefficients outside $p\Gamma$, gives no defect step at all.

**Remark 9.116.45 (three consequences).**
1. The proof of Proposition 9.116.43, part 3, shows more: no nonzero element of $\sum_{e \ne 0}x^eN_2^p$ has a defect class over $N_2$.
2. Let $g \in \sum_ex^eN_2^p$. The derivations $\partial_1, \partial_2$ of the Setting vanish on $x$ and on $p$-th powers, so $\partial_1g = \partial_2g = 0$, and $J(g, b) = 0$ for each $b$. By Proposition 9.116.5, part 2, $(g, b)$ is never a presentation of $N_2$. For $c \in N_2$, $\partial_i(\wp(c)) = -\partial_ic$, so $J(g - \wp(c), b) = J(g, b) + J(c, b)$. For the class of Proposition 9.116.43 and $w = f_1(t_1) + f_2(t_2) = g - \wp(z_0)$ this gives $J(w, t_2) = a_1$ and $J(w, t_1) = -a_2$.
3. For $r = cx^\beta$ with $\nu(x^\beta) \notin p\Gamma$, the element $r^{1/p}$ has the value $\nu(r)/p \notin \Gamma$, so $r^{1/p} \notin H$ in Setting H. A change of class by $\wp(r^{1/p}t_i)$ is not available inside $N_2$.

Status: proved here. It is elementary.

**Proposition 9.116.46 (two regions with a generator).** Let $g$, $a_i$, $r'_i$ and $f_i$ be as in Proposition 9.116.43, and let $\wp(\theta) = g$ be a defect step over $N_2$. Put $w = f_1(t_1) + f_2(t_2) = g - \wp(z_0)$. Assume one of the following:
- (N1) $a_1 \ne 0$, and $r'_1 = 0$ or $\nu(a_1) - \nu(r'_1) < (p - 1)\lambda_1$;
- (N2) $a_2 \ne 0$, and $r'_2 = 0$ or $\nu(a_2) - \nu(r'_2) < (p - 1)\lambda_2$.

Then $w \in [g]_{N_2} \cap \mathrm{Gen}(N_2)$, with the partner $t_2$ under (N1) and $t_1$ under (N2). So $N_2(\theta) = h(k(x, \theta - z_0, t_2))$ under (N1), and $N_2(\theta) = h(k(x, \theta - z_0, t_1))$ under (N2), and the step is HR.

Status: proved here, from Lemma 9.116.27, Lemma 3.57.3, part 2, and Theorem 9.28.27. Setting H is not needed.

This statement is not in Lean.

*Proof.* The group $\Gamma$ is dense in $\mathbb{R}$. Indeed, $\lambda_1 < \infty$ forces $m \ge 2$ (Lemma 3.57.3, part 2), and $\nu(x_1), \nu(x_2)$ are linearly independent over $\mathbb{Q}$.

(N1). Put $M = h(k(x, w, t_2)) \subseteq N_2$. Then $f_1(t_1) = w - f_2(t_2) \in M$. If $r'_1 = 0$, then $t_1 = f_1(t_1)/a_1 \in M$. Otherwise $t_1$ is a root of $P(T) = f_1(T) - f_1(t_1) \in M[T]$. The Hasse derivatives of positive order of $P$ are $P^{[1]} = a_1$, $P^{[p]} = r'_1$, and $0$ at the other indices, because $(T + S)^p = T^p + S^p$. Choose $\delta \in \Gamma$ with $(\nu(a_1) - \nu(r'_1))/(p - 1) < \delta < \lambda_1$. This is possible by (N1) and the density of $\Gamma$. Since $\delta < \lambda_1 = \operatorname{dist}(t_1, K_0)$, there is $c \in K_0$ with $\nu(t_1 - c) > \delta$. Put $T_0 = c - x^\delta \in K_0$. Then $\nu(t_1 - T_0) = \delta$, and
$$\nu(P'(T_0)) + \delta = \nu(a_1) + \delta < \nu(r'_1) + p\delta = \nu(P^{[p]}(T_0)) + p\delta.$$
Lemma 9.116.27 gives $t_1 \in M$. So $M \supseteq k(x, t_1, t_2)$, and $M = N_2$. So $w \in \mathrm{Gen}(N_2)$ with the partner $t_2$. Theorem 9.28.27, (a) implies (b), with $\theta' = \theta - z_0$ gives the rest.

(N2). The same, with $M = h(k(x, w, t_1)) \supseteq N_1$, $P(T) = f_2(T) - f_2(t_2)$, $\delta \in \Gamma$ with $(\nu(a_2) - \nu(r'_2))/(p - 1) < \delta < \lambda_2$, $c \in N_1$ with $\nu(t_2 - c) > \delta$ and $T_0 = c - x^\delta \in N_1 \subseteq M$. $\square$

In Setting H, for $h \in H$ let $L(h)$ be the set of the limits of the strictly increasing sequences in $\operatorname{supp}h$.

**Lemma 9.116.47 (limit sets).** Work in Setting H.
1. For $a \in K_0$, the set $\operatorname{supp}a$ has only finitely many elements below each bound.
2. $L(h_1 + h_2) \subseteq L(h_1) \cup L(h_2)$, and $L(h^p) = pL(h)$, for $h, h_1, h_2 \in H$.
3. $L(ah) \subseteq \operatorname{supp}a + L(h)$ for $a \in K_0$ and $h \in H$.
4. On the data of Theorem 9.28.23, $L(t_1) \subseteq \{-p, -1\}$ and $L(t_2) \subseteq \{1/2\}$.
5. On the data of Theorem 9.28.23, $L(D) \subseteq \Gamma$ for each $D \in K_0[t_1]$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) This is shown in the proof of Corollary 9.116.35: the support of $a \in K_0$ lies in a finite set plus the monoid that finitely many positive elements generate.

(2) $\operatorname{supp}(h_1 + h_2) \subseteq \operatorname{supp}h_1 \cup \operatorname{supp}h_2$, and an infinite strictly increasing sequence in the union has an infinite subsequence in one of the two sets. The Frobenius map acts termwise on $H$, so $\operatorname{supp}h^p = p\operatorname{supp}h$.

(3) $\operatorname{supp}(ah) \subseteq \operatorname{supp}a + \operatorname{supp}h$. Let $\gamma_n = \alpha_n + \tau_n$ increase strictly to $\gamma$, with $\alpha_n \in \operatorname{supp}a$ and $\tau_n \in \operatorname{supp}h$. Then $\alpha_n \le \gamma - \min\operatorname{supp}h$, so by part 1 the $\alpha_n$ take finitely many values. On a subsequence $\alpha_n = \alpha$ is constant, and $\tau_n$ increases strictly to $\gamma - \alpha$. So $\gamma \in \alpha + L(h)$.

(4) By the common data of the worked examples of Section 4.4, $t_1 = \wp(\sigma)$ with $\sigma = x_1^{-2}s$, and $\operatorname{supp}\sigma$ is a strictly increasing sequence in $[-\sqrt2, -1)$ with the limit $-1$. So $L(\sigma) = \{-1\}$ and $L(\sigma^p) = \{-p\}$ by part 2, and $L(t_1) \subseteq \{-p, -1\}$ by part 2. The support of $t_2 = t_\kappa$ is the sequence $\zeta_1 < \zeta_2 < \dots$ with the limit $1/2$ (Lemma 9.28.22), so $L(t_2) \subseteq \{1/2\}$.

(5) By parts 2 and 3 it suffices to show $L(t_1^n) \subseteq \Gamma$ for $n \ge 1$. The support of $t_1^n$ lies in the set of the sums of $n$ elements of $\operatorname{supp}t_1$. Let $s_k = a_{1,k} + \dots + a_{n,k}$ increase strictly to $\gamma$, with $a_{j,k} \in \operatorname{supp}t_1$. The set $\operatorname{supp}t_1$ is well ordered, so each sequence in it has a nondecreasing subsequence. Pass $n$ times to a subsequence, so that each sequence $(a_{j,k})_k$ is nondecreasing. Each one is bounded above by $\gamma - (n - 1)\min\operatorname{supp}t_1$. So each one converges. Its limit is a value that it takes from some index on, which lies in $\Gamma$, or the limit of a strictly increasing subsequence, which lies in $L(t_1) \subseteq \Gamma$ by part 4. So $\gamma$, the sum of the limits, lies in $\Gamma$. $\square$

**Lemma 9.116.48 (the condition (ZG)).** Take the data of Theorem 9.28.23, and identify $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ with $\mathbb{Z}^2$. Give $\Gamma$ and $\Gamma \otimes \mathbb{Z}_p \cong \mathbb{Z}_p^2$ the $p$-adic topology. We say that the sequence $(\zeta_i)$ satisfies (ZG) if there is $\omega \in (\Gamma \otimes \mathbb{Z}_p) \setminus \Gamma$ such that $\zeta_i \to \omega$ in the $p$-adic topology. For each prime $p$ there are data of Theorem 9.28.23 that satisfy (ZG).

Status: proved here, from Lemma 9.28.22, part 2.

This statement is not in Lean.

*Proof.* The group $\Gamma \otimes \mathbb{Z}_p$ is not countable and $\Gamma$ is countable, so there is $\omega \in (\Gamma \otimes \mathbb{Z}_p) \setminus \Gamma$. For $i \ge 1$ choose $\omega_i \in \Gamma$ with $\omega - \omega_i \in p^i(\Gamma \otimes \mathbb{Z}_p)$. This is possible, because $\Gamma/p^i\Gamma \to (\Gamma \otimes \mathbb{Z}_p)/p^i(\Gamma \otimes \mathbb{Z}_p)$ is onto. The group $p^i\Gamma = p^i\mathbb{Z} + p^i\sqrt2\mathbb{Z}$ is dense in $\mathbb{R}$, so each coset $\omega_i + p^i\Gamma$ is dense. Put $\zeta_1 = 0$, and for $i \ge 2$ choose $\zeta_i \in \omega_i + p^i\Gamma$ in the open interval $(\max(\zeta_{i-1}, 1/2 - 1/i), 1/2)$, which is not empty. Then $0 = \zeta_1 < \zeta_2 < \dots$ in $\Gamma$, with the limit $1/2$, and $\zeta_i - \omega \in p^i(\Gamma \otimes \mathbb{Z}_p)$. Lemma 9.28.22, part 2, allows any strictly increasing sequence in $\Gamma$ with the limit $\lambda_2$, and Theorem 9.28.23 asks only $\zeta_1 = 0$ in addition. $\square$

**Theorem 9.116.49 (the additive class on the data of Theorem 9.28.23).** Take the data of Theorem 9.28.23 with $p$ odd. Let $r_1, r_2 \in K_0$, not both $0$, $g = r_1t_1^p + r_2t_2^p$, and let $\wp(\theta) = g$ be a defect step over $N_2$. Let $f_i$ and $z_0$ be as in Proposition 9.116.43, and put $D = f_1(t_1) \in N_1$ and $E = f_2(t_2) \in E_2$, so that $\wp(\theta - z_0) = D + E$.
1. Assume that $[D]_{N_1}$ and $[E]_{E_2}$ are both ramified, and that the peeling of Proposition 9.116.12 for $D + E$ never stops, with $v_n \uparrow v^*$. Then $v^* = 0$.
2. Assume (ZG). Then the peeling stops, $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$, and $N_2(\theta)$ is HR in the form (b) of Theorem 9.28.27.
3. Part 1 holds for each defect step $\wp(\theta) = D + E$ over $N_2$ with $D \in K_0[t_1]$ and $E = at_2 + rt_2^p$, $a, r \in K_0$.

Status: proved here, relative to Corollary 9.28.30, through Proposition 9.116.12, part 4. It uses Propositions 9.116.12 and 9.116.34 and Lemma 9.116.47.

This statement is not in Lean.

*Proof.* The data of Theorem 9.28.23 lie in Setting H, and $t_2$ is a t-element over $N_1$ by the properties (E) of Lemma 9.28.22. Put $\Gamma_{1/2} = \Gamma + 1/2$. We have $\Gamma \cap \mathbb{Q} = \mathbb{Z}$, because $\sqrt2$ is irrational. So $1/2 \notin \Gamma$, and $\Gamma$ and $\Gamma_{1/2}$ are disjoint.

The limit sets. By Lemma 9.116.47, part 5, $L(D) \subseteq \Gamma$. By parts 2 to 4 of the same lemma, $L(E) \subseteq (\operatorname{supp}a + L(t_2)) \cup (\operatorname{supp}r + pL(t_2)) \subseteq (\Gamma + 1/2) \cup (\Gamma + p/2)$, with $a = a_2$ and $r = r'_2$ in parts 1 and 2. Since $p$ is odd, $p/2 = 1/2 + (p - 1)/2$ with $(p - 1)/2 \in \mathbb{Z}$, so $L(E) \subseteq \Gamma_{1/2}$. This also covers part 3.

The choice of exponents. Let the peeling be infinite. By Proposition 9.116.12, part 3, $v_n < 0$ and $v_n \notin p\Gamma$, and the $v_n$ increase strictly, so $v^* \le 0$. By Proposition 9.116.34, each $v_n$ lies in $\operatorname{supp}R_H(D)$ and in $\operatorname{supp}R_H(E)$. By Definition 9.116.32 there are $\gamma_n \in \operatorname{supp}D$ and $e_n \ge 0$ with $v_n = p^{-e_n}\gamma_n$, and $\eta_n \in \operatorname{supp}E$ and $f_n \ge 0$ with $v_n = p^{-f_n}\eta_n$. Several elements of $\operatorname{supp}D$ may lie over the same $v_n$; we choose one. Since $v_n \notin p\Gamma$, the number $e_n$ is the exponent of the largest power of $p$ that divides $\gamma_n$ in $\Gamma$, so $\gamma_n$ determines $v_n$. So distinct $v_n$ give distinct $\gamma_n$, and in the same way distinct $\eta_n$. All of them are negative.

(1) Let $v^* < 0$. Then $|v_n| > |v^*|$ and $\gamma_n \ge \min\operatorname{supp}D$, so $p^{e_n} = |\gamma_n|/|v_n| \le |\min\operatorname{supp}D|/|v^*|$. So $e_n$ is bounded, and so is $f_n$. Pass to a subsequence with $e_n = e$ and $f_n = f$. Then $\gamma_n = p^ev_n$ increases strictly to $p^ev^*$, and $\eta_n$ to $p^fv^*$. So $p^ev^* \in L(D) \subseteq \Gamma$ and $p^fv^* \in L(E) \subseteq \Gamma_{1/2}$. If $e \ge f$, write $p^fv^* = \gamma + 1/2$ with $\gamma \in \Gamma$. Then $p^ev^* = p^{e-f}\gamma + p^{e-f}/2$, and $p^{e-f}/2 \notin \mathbb{Z} = \Gamma \cap \mathbb{Q}$, because $p^{e-f}$ is odd. So $p^ev^* \notin \Gamma$, which is false. If $f > e$, then $p^fv^* = p^{f-e}(p^ev^*) \in \Gamma$, which contradicts $p^fv^* \in \Gamma_{1/2}$. So $v^* = 0$.

(2) Assume (ZG), and let the peeling be infinite. By part 1, $v^* = 0$. First, $f_n \to \infty$. Otherwise a subsequence has a constant $f_n = f$, and then $\eta_n = p^fv_n$ increases strictly to $0$, so $0 \in L(E) \subseteq \Gamma_{1/2}$, which is false. Next, each $\eta_n$ has the form $\alpha + \zeta_i$ with $\alpha \in \operatorname{supp}a_2$, or $\alpha + p\zeta_i$ with $\alpha \in \operatorname{supp}r'_2$, because $\operatorname{supp}t_2 = \{\zeta_i\}$ and $\operatorname{supp}t_2^p = \{p\zeta_i\}$. Since $\zeta_i \ge \zeta_1 = 0$ and $\eta_n < 0$, we have $\alpha < 0$. By Lemma 9.116.47, part 1, only finitely many such $\alpha$ occur. Pass to a subsequence with one $\alpha$, one form and indices $i_n$. The $\eta_n$ are distinct, so the $i_n$ are distinct, and on a further subsequence $i_n \to \infty$. In the first form, $\alpha + \zeta_{i_n} = p^{f_n}v_n \in p^{f_n}\Gamma$, so $\zeta_{i_n} \to -\alpha$ $p$-adically. In the second form, $\alpha + p\zeta_{i_n} \in p^{f_n}\Gamma$ with $f_n \ge 1$, so $\alpha = p\alpha'$ with $\alpha' \in \Gamma$, and $\alpha' + \zeta_{i_n} \in p^{f_n-1}\Gamma$, because $\Gamma$ is free. So $\zeta_{i_n} \to -\alpha' \in \Gamma$ $p$-adically. But $\zeta_{i_n} \to \omega \notin \Gamma$ by (ZG), and $p$-adic limits are unique. This is a contradiction. So the peeling stops.

Now the conclusion. The class $[D + E]_{N_2}$ is $[g]_{N_2}$, and $N_2(\theta - z_0) = N_2(\theta)$. If $[D]_{N_1}$ or $[E]_{E_2}$ is trivial or a defect class, Corollary 9.28.30 applies to $D + E$. Otherwise both are ramified (Lemma 9.28.1, part 3), the peeling stops, and Proposition 9.116.12, part 4, applies. Each gives (a) and the form (b) of Theorem 9.28.27.

(3) The proof of part 1 uses only $L(D) \subseteq \Gamma$, $L(E) \subseteq \Gamma_{1/2}$ and Proposition 9.116.34, and the first paragraph proves both inclusions in this case. $\square$

**Remark 9.116.50 (what Part F leaves open for the additive class).**
1. For $p = 2$, $L(r'_2t_2^2) \subseteq \operatorname{supp}r'_2 + 1 \subseteq \Gamma$. So the $D$ side and the $E$ side both have their limit points in $\Gamma$, and the argument of Theorem 9.116.49, part 1, fails. Proposition 9.116.46 still applies in its two regions. Outside them the case $p = 2$ is open.
2. For $p$ odd without (ZG), the case $v^* = 0$ needs a subsequence of $(\zeta_i)$ that converges $p$-adically to an element of $\Gamma$, and an exact match of the coefficients of $R_H(D)$ and $R_H(E)$. We do not know whether it occurs.

So no step of the form $r_1t_1^p + r_2t_2^p$ is known that is not HR. For monomial coefficients outside $p\Gamma$ there is no defect step at all, and on the data of Theorem 9.28.23 with $p$ odd and (ZG) every such defect step is HR.

We now turn to the minimal steps that are not Galois, in degree $p$. Let $L = N_2(X)$ with $cX^p - X = u$ be a minimal step that is not Galois, in the normal form of Theorem 9.116.15, part 3, with $q = p$. So $c = x^\nu$ with $\nu(c) > 0$, $[L : N_2] = p$, and $L/N_2$ is separable and immediate. For a presentation $(t'_1, t'_2)$ of $N_2$ we put $N'_1 = h(k(x, t'_1))$, $\lambda'_1 = \operatorname{dist}(t'_1, K_0)$ and $\lambda'_2 = \operatorname{dist}(t'_2, N'_1)$. Besides the twisted conditions of Proposition 9.116.19 we use:
- (b$_c$) there are $X'$ with $X' - X \in N_2$ and $z \in N_2$ with $L = h(k(x, X', z))$;
- twisted (Alt2'): for some presentation $(t'_1, t'_2)$ with $\lambda'_2 < \infty$, $[u]_c$ contains $f_1(t'_2)$ with $f_1 \in N'_1[S]$ and $M(f_1) = \{1\}$, where the weights are taken at $t'_2$ with $\lambda'_2$.

**Theorem 9.116.51 (the twisted Theorem 9.28.27 in degree $p$).** Let $L = N_2(X)$ with $cX^p - X = u$ be as above.
1. Twisted (a), (b$_c$) and twisted (Alt3) are equivalent. Under (b$_c$), the elements $x, X', z$ are algebraically independent over $k$.
2. Twisted (Alt2') implies twisted (a).
3. Each of these conditions gives HR for $L$.
4. For each presentation, $\lambda'_1 < \infty$. So twisted (Alt1') with $\lambda'_1 = \infty$ does not occur.

Status: proved here. Parts 1 and 3 are elementary. Part 2 has the status of Proposition 9.6.10, part 2. Part 4 is Corollary 9.60.6, part 1.

This statement is not in Lean.

*Proof.* (1) Twisted (a) implies (b$_c$): this is Proposition 9.116.19, part 1, with $X' = X + v$. (b$_c$) implies twisted (a): put $u' = cX'^p - X'$. Since $X' = X + v$ with $v \in N_2$, $u' = u + \wp_{c,p}(v) \in [u]_c$, and $u' \in N_2$. Put $M = h(k(x, u', z)) \subseteq N_2$. The field $M(X')$ is henselian and contains $k(x, X', z)$, so it contains $L$. It lies in $L$, because $X' \in L$. So $M(X') = L$. The element $X'$ is a root of $cT^p - T - u' \in M[T]$, because $c \in K_0 \subseteq M$. So
$$p \ge [M(X') : M] = [L : M] = [L : N_2][N_2 : M] = p\,[N_2 : M].$$
So $M = N_2$, and $u' \in \mathrm{Gen}(N_2)$ with the partner $z$. Twisted (Alt3) implies twisted (a): Proposition 9.116.19, part 2. Twisted (a) implies twisted (Alt3): let $u' \in [u]_c \cap \mathrm{Gen}(N_2)$ with the partner $z$. Then $(u', z)$ is a presentation, and $u' = 1 \cdot u' + 0$. The field $L$ has the transcendence degree $m + 2$ over $k$ and is algebraic over $k(x, X', z)$, so $x, X', z$ are algebraically independent.

(2) Let $u' = f_1(t'_2) \in [u]_c$, say $u' = u + \wp_{c,p}(v)$, and put $X' = X + v$, so $cX'^p - X' = u'$. Put $M' = h(k(x, t'_1, X'))$. It contains $N'_1$ and $u' = f_1(t'_2)$. The proof of Proposition 9.6.10, part 2, as it is used in the proof of Theorem 9.28.27, part 1, uses only these facts: the base $N'_1$ is henselian and lies in the field; $f_1(t'_2)$ lies in the field; $\lambda'_2$ is a finite supremum; $M(f_1) = \{1\}$; and Krasner's lemma. It does not use the equation of $X'$. The element $t'_2$ is transcendental over $N'_1$ by the transcendence degree, so $f_1^{[1]}(t'_2) \ne 0$. So the proof gives $t'_2 \in M'$. Then $M' \supseteq N_2$ and $X = X' - v \in M'$, so $M' = L$. This is (b$_c$) with $z = t'_1$, and part 1 gives twisted (a).

(3) Under (b$_c$), $L = h(k(x, X', z))$ is HR. By parts 1 and 2 the other conditions give (b$_c$).

(4) Corollary 9.60.6, part 1, for the presentation $(t'_1, t'_2)$ of $N_2 = F^h$, with $\tau(F) = 2$ by (T2) of Section 9.99. $\square$

So the four items of Theorem 9.28.27 have twisted forms over $N_2$ in degree $p$. Item 2 is Theorem 9.116.53 below. It needs the frame theory over the monomial base $k(y)$.

**Lemma 9.116.52 (frames over $k(y)$).** Let $d \ge 1$ be prime to $p$, let $y = (y_1, \dots, y_m)$ with $y_i^d = x_i$, put $\Gamma' = \frac1d\Gamma$ and $K' = h(k(y))$. A *frame over $k(y)$* is a triple $(B, L', W)$ as in Definition 9.32.1, with $K'$ in the place of $h(K_0)$ and $\Gamma'$ in the place of $\Gamma$. For each frame over $k(y)$, Lemma 9.26.10, Lemmas 9.28.1 and 9.28.2 for $B$ and $L'$, Proposition 9.32.3, Proposition 9.42.1, Theorem 9.68.1 and Corollary 9.68.2 hold, with $\Gamma'$ in the place of $\Gamma$. In particular (P) and (P-all) read with $p\Gamma'$.

Status: proved here, relative to Theorem 9.49.6, part 1, and its proof, with Remark 9.49.7.

This statement is not in Lean.

*Proof.* We have $K' = h(K_0)(y)$ (Lemma 4.5.4), so $B \supseteq h(K_0)$ has the value group $\Gamma'$. Theorem 9.49.6, part 1 (tier (a)), lists Lemma 9.26.10, Lemmas 9.28.1 and 9.28.2, Proposition 9.32.3 and Proposition 9.42.1 for the frames over $k(y)$ with such a base, and Remark 9.49.7 lists Proposition 9.42.1, parts 1 and 2, as a statement with no $\Gamma$ in it. The proof of tier (a) uses the second field of the frame only as a henselian immediate extension of the base. So it covers each frame over $k(y)$, and not only the fields $L_i$ of the chain of Proposition 9.6.7.

Theorem 9.68.1 and Corollary 9.68.2 are stated for an arbitrary frame. Their proofs use: Proposition 9.42.1; Lemma 9.26.10, parts 1 to 3; Lemma 4.2.19; Proposition 9.26.6; Proposition 9.26.18, part 2; Proposition 9.32.3, parts 1, 2 and 4; Remark 9.52.6; and the facts (HD1), (W3) and (Luc) of Section 9.68. The first and the sixth are tier (a). Lemma 4.2.19, Proposition 9.26.6, Proposition 9.26.18, part 2, and the three facts are stated over an arbitrary base. The group enters only through $p\Gamma$ in (P), in (P-all) and in Remark 9.52.6. Remark 9.52.6 and Proposition 9.32.3, part 4, need an element of $B$ with a given value in the value group of $B$, and a $p$-th root of a residue in $k$. The field $K' \subseteq B$ has the monomials $y^\gamma$ of each value $\gamma \in \Gamma'$, and $k$ is algebraically closed. So these results hold with $\Gamma'$ in the place of $\Gamma$. $\square$

**Theorem 9.116.53 (twisted (Alt1') gives twisted (a)).** Work in Setting H. Let $L = N_2(X)$ with $cX^p - X = u$ be as above, and let $(t'_1, t'_2)$ be a presentation of $N_2$ such that $[u]_c$ meets $N'_1$. Then there is $u'' \in [u]_c$ with $N'_1 = h(k(x, u''))$. So $u'' \in \mathrm{Gen}(N_2)$ with the partner $t'_2$, twisted (a) holds, and $L = h(k(x, X'', t'_2))$ for some $X''$ with $X'' - X \in N_2$.

Status: proved here, relative to Theorem 4.2.5 ([Kuh10]), Proposition 4.5.12 and Theorem 9.49.6, part 1, through Lemma 9.116.52. It uses no tame descent of HR.

This statement is not in Lean.

*Proof.* By Theorem 9.116.51, part 4, $\lambda'_1 < \infty$. Let $u' = u + \wp_{c,p}(v) \in N'_1$ with $v \in N_2$, and put $X' = X + v$, so $cX'^p - X' = u'$. Let $d$, $y$ and $b = d\nu/(p - 1)$ be as in Lemma 9.116.18, and let $\pi_e$ be the projections of Lemma 9.116.39 with $q = p$. Put $K' = h(k(y))$ and $\Theta' = y^bX'$.

Step 1 (a defect step over $N'_1(y)$). The element $X'$ is not in $N'_1$: otherwise $X = X' - v \in N_2$. The field $N'_1(X')$ lies in $L$, and $L/K_0$ is immediate, so $N'_1(X')/N'_1$ is immediate. Its degree is a power of $p$ by the theorem of Ostrowski (Volume 3, Theorem 3.1.4), it is at most $p$, and it is not $1$. So it is $p$. As in Lemma 9.116.18, part 1, $\wp(\Theta') = y^bu'$. Lemma 4.5.4, with $B_1 = N'_1$ and with $B_1 = N'_1(X')$, gives that $N'_1(y)$ and $N'_1(X')(y)$ have the value group $\Gamma'$ and the residue field $k$, and that $[N'_1(y) : N'_1] = d^m$. This is prime to $p$, so $[N'_1(y, X') : N'_1(y)] = p$. So $\wp(\Theta') = y^bu'$ is a defect step over $N'_1(y)$, and $C = [y^bu']_{N'_1(y)}$ is a defect class (Lemma 9.28.2, through Lemma 9.116.52).

Step 2 (the frame). The element $t'_1$ is a t-element over $h(K_0)$. Indeed, by Lemma 3.57.3, part 2, there are $a_r \in K_0$ such that $(a_r)$ is a pseudo Cauchy sequence with the limit $t'_1$, with $\nu(a_{r+1} - a_r) = \nu(t'_1 - a_r)$ increasing strictly to $\lambda'_1$, and with no limit in $h(K_0)$. If $(a_r)$ were of algebraic type over $h(K_0)$, Theorem 4.2.6 would give a proper immediate algebraic extension of $h(K_0)$, against Theorem 4.2.5. So it is of transcendental type, and Lemma 9.26.3, part 2, gives that $t'_1$ is a t-element over $h(K_0)$ with the distance $\lambda'_1$. By Proposition 9.26.5, part 2, it is a t-element over the algebraic extension $K'$, with the same distance $\lambda'_1$. The field $N'_1(y)$ is henselian and contains $K'$ and $t'_1$, and the field $K'(t'_1)^h$ contains $N'_1$ and $y$. So $N'_1(y) = K'(t'_1)^h$. It is immediate over $K'$, because both have the value group $\Gamma'$ and the residue field $k$. So $(K', N'_1(y), t'_1)$ is a frame over $k(y)$ with $\lambda = \lambda'_1$.

Step 3 (a polynomial with $M = \{1\}$). The field $K'$ is a henselian monomial base, and $t'_1$ is a coordinate of $N'_1(y)$ over $K'$ (Definition 9.26.2). Proposition 4.5.12 gives $c'' \in N'_1(y)$ and $f \in K'[T]$ with $y^bu' - \wp(c'') = f(t'_1)$ and $J(f) = 1$, so $M(f) = \{1\}$ in the frame of Step 2.

Step 4 (the projection). By Lemma 4.5.4 with $B_1 = h(K_0)$, $K' = \bigoplus_eh(K_0)y^e$. So $f = \sum_ey^ef^{(e)}$ with $f^{(e)} \in h(K_0)[T]$, over $e \in \{0, \dots, d - 1\}^m$. Let $P \in h(K_0)[T]$ be the polynomial with $y^bP = y^ef^{(e)}$ for the $e$ with $e \equiv b$ modulo $d$. By Lemma 9.116.39, part 3, with $M = N'_1$, $N'_1(y) = \bigoplus_eN'_1y^e$, and $t'_1$ has the degree $0$. So $\pi_b(f^{[i]}(t'_1)) = y^bP^{[i]}(t'_1)$ for each $i \ge 0$. By Lemma 9.116.39, part 2, $\pi_b(f(t'_1)) = y^bu' - \wp(\pi_bc'')$. Write $\pi_bc'' = y^bv''$ with $v'' \in N'_1$. By Lemma 9.116.18, part 2, $\wp(y^bv'') = y^b\wp_{c,p}(v'')$. So
$$u'' = P(t'_1) = u' - \wp_{c,p}(v'') = u + \wp_{c,p}(v - v'') \in [u]_c.$$

Step 5 (the weights). By Lemma 9.116.39, part 1, $\nu(y^bP^{[i]}(t'_1)) \ge \nu(f^{[i]}(t'_1))$, so $w_i(y^bP) \ge w_i(f)$ for each $i \ge 1$, in the frame of Step 2.

Step 6 ($D < \infty$). Put $D = D_{K'}(y^bu')$. Assume $D = \infty$. Then $C$ meets $K'$ (Proposition 9.32.3, part 2, through Lemma 9.116.52), say at $z' = y^bu' - \wp(w')$. Then $\pi_b(z') = y^bu' - \wp(\pi_bw')$ lies in $\pi_b(K') = h(K_0)y^b$. Write $\pi_b(z') = y^br$ with $r \in h(K_0)$ and $\pi_bw' = y^bv'''$ with $v''' \in N'_1$. Then $r = u' - \wp_{c,p}(v''')$, so $X' - v'''$ is a root of $cT^p - T - r \in h(K_0)[T]$. It does not lie in $h(K_0)$, because $X' \notin N'_1$. So $h(K_0)(X' - v''')$ is a proper finite extension of $h(K_0)$ inside $L$, and it is immediate. This contradicts Theorem 4.2.5. So $D < \infty$.

Step 7 (attainment). By Lemma 9.26.10, part 2, and Lemma 4.5.10, $f(t'_1)$ is a t-coordinate of $N'_1(y)$ over $K'$ with the distance $w_1(f) = \mu_f$. It lies in $C$. By Proposition 9.42.1, parts 1 and 2, through Lemma 9.116.52, $D = w_1(f)$.

Step 8 ($M(P) = \{1\}$). The polynomial $y^bP$ is a polynomial representative of $C$, because $y^bP(t'_1) = \pi_b(f(t'_1)) \in C$ (Lemma 9.116.39, part 2). It is not constant: otherwise $C$ meets $K'$, and $D = \infty$. So $\mu_{y^bP} \le D$ by Proposition 9.32.3, part 1. By Step 5, $w_i(y^bP) \ge w_i(f) > D$ for $i \ge 2$, and $w_1(y^bP) \ge w_1(f) = D$. So $w_1(y^bP) = D$ and $M(y^bP) = \{1\}$. The distance of $t'_1$ to $h(K_0)$ is also $\lambda'_1$, so the weights of $P$ over $h(K_0)$ at $t'_1$ are those of $y^bP$ minus the constant $\nu(y^b)$. So $\beta_1(P) + \lambda'_1 < \beta_i(P) + i\lambda'_1$ for each $i \ge 2$ with $P^{[i]} \ne 0$.

Step 9 (the swap). The element $t'_1$ is a coordinate of $N'_1$ over $h(K_0)$, with the distance $\lambda'_1$. Lemma 4.5.10 with $B = h(K_0)$, $W = t'_1$ and $P$ gives $N'_1 = h(K_0)(u'')^h = h(k(x, u''))$, as in the proof of Proposition 9.28.29. Then $h(k(x, u'', t'_2))$ contains $N'_1$, so it contains $t'_1$, and it is $N_2$. So $u'' \in \mathrm{Gen}(N_2)$ with the partner $t'_2$. Proposition 9.116.19, part 1, gives $L = h(k(x, X'', t'_2))$ with $X'' = X + v - v''$. $\square$

**Corollary 9.116.54 (the non-Galois steps of degree $p$).** Work in Setting H, and let $L = N_2(X)$ with $cX^p - X = u$ be a minimal step that is not Galois, in the normal form of Theorem 9.116.15, part 3. The following are equivalent: twisted (a); (b$_c$); twisted (Alt3); twisted (Alt1'). Twisted (Alt2') implies them. Each of them gives HR for $L$, with no tame descent.

Status: proved here, from Theorems 9.116.51 and 9.116.53, with their status.

This statement is not in Lean.

*Proof.* The first three are equivalent by Theorem 9.116.51, part 1. Twisted (a) implies twisted (Alt1'): if $u' \in [u]_c \cap \mathrm{Gen}(N_2)$ with the partner $z$, then $(u', z)$ is a presentation and $u' \in h(k(x, u'))$. Twisted (Alt1') implies twisted (a) by Theorem 9.116.53. Twisted (Alt2') is Theorem 9.116.51, part 2, and HR is part 3. $\square$

So, in Setting H and in degree $p$, Proposition 9.116.19, part 3, no longer needs Theorem 4.1.2: twisted (Alt1') gives HR through Theorem 4.2.5 and Proposition 4.5.12. The non-Galois part of degree $p$ of Question 9.116.41 has the same form as the Galois part: is there a presentation $(a, b)$ such that $[u]_c$ meets $h(k(x, a))$?

**Proposition 9.116.55 (homogeneous t-coordinates).** Let $L = N_2(X)$ with $cX^p - X = u$ be as in Corollary 9.116.54, let $b$, $y$ and $B = N_2(y)$ be as in Lemma 9.116.18, and put $C = y^bu + \wp(B)$. Let $a \in N_2$, put $B' = E_a(y)$, and let $(B', B, W)$ be a frame over $k(y)$ (Lemma 9.116.52) with $W = y^{e_W}W_0$, $e_W \in \mathbb{Z}^m$ and $W_0 \in N_2$. Assume that $D = D_{B'}(y^bu) < 0$ and that $C$ contains a t-coordinate of $B$ over $B'$. Then $C$ contains a t-coordinate $y^bu''$ of $B$ over $B'$ with $u'' \in [u]_c$. Also $B = h(k(y, a, y^bu''))$, and $u'' \in \mathrm{Gen}(N_2)$ with the partner $a$. So twisted (a) holds, and $L$ is HR.

Status: proved here, relative to Corollary 9.68.2 and Theorem 9.49.6, part 1, through Lemma 9.116.52.

This statement is not in Lean.

*Proof.* By Lemma 9.116.18, part 1, $B(\Theta)/B$ is a defect step of degree $p$ with $\wp(\Theta) = y^bu$, so $C$ is a defect class (Lemma 9.28.2, through Lemma 9.116.52). Call $F = \sum_ic_iS^i \in B'[S]$ *homogeneous* if $c_i \in E_ay^{b - ie_W}$ for each $i$, with the degree read modulo $d$. Then $F^{[j]}(W)$ lies in $N_2y^{b - je_W}$ for each $j \ge 0$, and $F(W) \in N_2y^b$.

By Corollary 9.68.2, from 1 to 4, through Lemma 9.116.52, $D$ is attained, and every polynomial maximizer satisfies (P-all) with $p\Gamma'$. Take a polynomial maximizer $F$ (Proposition 9.32.3, part 1). By Proposition 9.116.40, part 4, with $M = E_a$, $F_b$ is a polynomial maximizer, and it is homogeneous. Replace $F$ by $F_b$.

We run the top-index peeling of the proof of Corollary 9.68.2, from 3 to 1, and keep $F$ homogeneous. If $M(F) = \{1\}$, we stop. Otherwise let $J = J(F) > 1$. Then $\beta_J(F) \in p\Gamma'$, and Remark 9.52.6 gives $q \in B'$ with $\nu(F^{[J]}(W) - q^p) > \beta_J(F)$. Put $e' = b - (J/p)e_W$ and $q_0 = \pi_{e'}(q)$. By Lemma 9.116.39, part 3, with $M = E_a$, $q_0 \in E_ay^{e'} \subseteq B'$. Since $d$ divides $p - 1$, $(y^ez)^p = y^ex^{(p-1)e/d}z^p$ lies in $N_2y^e$, so $\pi_e(q^p) = \pi_e(q)^p$ for each $e$. Also $Je_W - (J/p)e_W = (J/p)(p - 1)e_W \in d\mathbb{Z}^m$. So $\pi_{b - Je_W}(q^p) = q_0^p$, and
$$F^{[J]}(W) - q_0^p = \pi_{b - Je_W}\big(F^{[J]}(W) - q^p\big).$$
By Lemma 9.116.39, part 1, its value is greater than $\beta_J(F)$. So $q_0$ serves as $q$ in that proof. In particular $\nu(q_0^p) = \beta_J(F)$, which is the value of $q$ that the weight count at the index $J/p$ uses. The proof gives the polynomial maximizer $F_{new} = F - q_0^pS^J + q_0S^{J/p}$, with $M(F_{new}) = M(F) \setminus \{J\}$. The new coefficient $q_0^p$ at $S^J$ lies in $E_ay^{b - Je_W}$, and $q_0$ at $S^{J/p}$ lies in $E_ay^{b - (J/p)e_W}$. So $F_{new}$ is homogeneous. After at most $\log_pJ$ steps we reach a homogeneous polynomial maximizer $F$ with $M(F) = \{1\}$.

Then $F(W)$ is a t-coordinate of $B$ over $B'$ (Lemma 9.26.10, part 2, through Lemma 9.116.52), and $F(W) \in C \cap N_2y^b$. Write $F(W) = y^bu''$ with $u'' \in N_2$. By Lemma 9.116.18, part 3, $u'' \in [u]_c$. The field $E_a(y)$ is henselian and contains $k(y, a)$, and $h(k(y, a))$ contains $E_a$ and $y$. So $B' = h(k(y, a))$, and $B = B'(y^bu'')^h = h(k(y, a, y^bu''))$. Proposition 9.116.19, part 4, with the partner $y^0a$, gives $u'' \in \mathrm{Gen}(N_2)$ with the partner $a$, and part 1 gives HR. $\square$

The scope is narrow. The frame must have a homogeneous coordinate, and the partner $a$ has the degree $0$. A homogeneous partner $y^ea$ gives the same base, because $h(k(y, y^ea)) = h(k(y, a))$. So Proposition 9.116.55 settles Q-EG (Question 9.116.23) at $D < 0$ for the homogeneous partners that admit a homogeneous frame coordinate. It says nothing at $D = 0$, where the criterion is Corollary 9.52.5, and nothing for a partner that is not homogeneous.

### What stays open

1. The additive class for $p = 2$. On the data of Theorem 9.28.23 with $p = 2$, the limit points of both sides of the separated form lie in $\Gamma$, and Theorem 9.116.49 does not apply. Outside the regions (N1) and (N2) of Proposition 9.116.46 we do not know whether the class meets $\mathrm{Gen}(N_2)$ (Remark 9.116.50, part 1).
2. The additive class for $p$ odd without (ZG). An infinite peeling would need $v^* = 0$ (Theorem 9.116.49, part 1). We do not know whether it occurs when a subsequence of the exponents of $t_2$ converges $p$-adically to an element of $\Gamma$ (Remark 9.116.50, part 2).
3. The case $D = 0$ in Proposition 9.116.55, and Q-EG (Question 9.116.23) for presentations or partners that are not homogeneous. At $D = 0$ the criterion is Corollary 9.52.5, and we do not know whether the construction keeps the grading.
4. Whether HR implies (Alt1') for some presentation. For the Galois minimal steps this is (SEP2-min) (Question 9.116.41). For the non-Galois steps of degree $p$ it is the same question for twisted (Alt1') (Corollary 9.116.54).
5. The general Galois minimal classes. No minimal step over a cell-2 base that is not HR is known, Galois or not. So (SEP) on cell 2 stays open, and with it the case $\tau = 2$ of T5-HR (Theorem 9.99.7).
6. (F-P) over an algebraically maximal $N_1$. Whether such a defect class exists is Question 9.75.19 and Example 9.76.5. Theorem 9.116.25 gives (F-P) only over a field $N_1$ that is not algebraically maximal. The same holds for (F-u) and (F-0) (Questions 9.59.26, 9.70.11 and 9.70.12).
7. The twisted Theorem 9.28.27 for $q = p^a$ with $a \ge 2$. Then $\wp_{c,q}$ is only $\mathbb{F}_q$-linear, the step over $N_2(y)$ has degree $q$, and Proposition 4.5.12 and the frame results of Lemma 9.116.52 are stated for degree $p$ only.
8. An infinite joint peeling with $D$ outside $K_0[t_1]$. A first test: is there $D \in N_1$ with $R_H(D) = -R_H(x_1^{-1}t_2)$ below $-1/2$, on the data of Example 9.116.37? Also the converse of Proposition 9.116.29, part 1, without the frame condition of part 2.

Section 9.120 answers items 1 and 2 for HR, and item 3 at $D = 0$ for homogeneous frames (Remark 9.120.15).

### Exercises

1. Show that $\wp_{c,q}(v) = cv^q - v$ is $\mathbb{F}_q$-linear on $N_2$, and that $X \mapsto X + v$ turns $cX^q - X = u$ into $cX^q - X = u + \wp_{c,q}(v)$. *Hint:* $i^q = i$ for $i \in \mathbb{F}_q$.
2. In Theorem 9.116.15, part 1, show that a nontrivial normal subgroup of a primitive permutation group is transitive. *Hint:* its orbits form a block system that $H$ preserves.
3. Show that $\mathbb{F}_4 \rtimes \mu_3 \cong A_4$. *Hint:* $A_4$ has the normal Klein four group $V_4$, and an element of order $3$ acts on $V_4 \setminus \{1\}$ by a $3$-cycle.
4. Check the identity $(w^p)^{[pi]} = (w^{[i]})^p$ for $w \in K[S]$ in characteristic $p$, and that $(w^p)^{[l]} = 0$ for $p \nmid l$. *Hint:* expand $w(S + T)^p$, and use that the Frobenius map is a ring homomorphism.
5. Check the telescoping identity in the proof of Lemma 9.116.33, part 1, for $e = 2$. *Hint:* $\wp(a^{p^{-1}}x^{p\gamma'}) = ax^{p^2\gamma'} - a^{p^{-1}}x^{p\gamma'}$.
6. Let $p = 3$ and $h = x_1^{-3} + x_1^{-1}$ in $H$. Compute $R_H(h)$, and find $c \in H$ with $h - \wp(c) = R_H(h)$. *Hint:* $-3 = 3 \cdot (-1)$ and $-1 \notin 3\Gamma$.
7. In Example 9.116.3 show directly that $N_2 \ne h(k(x, t_1, t_2^p))$ by a $p$-basis count. *Hint:* $(x, t_1, t_2^p)$ is $p$-dependent in $N_2$, because $t_2^p \in N_2^p$.
8. In Theorem 9.116.17, take $p = 3$ and $q = 3$. Compute $\lambda_1$, $d$ and the order of the group of the Galois closure. *Hint:* $\lambda_1 = 1 - q$, $d = q - 1$.
9. Let $p = 3$, $m = 2$ and $r = x_1^7x_2^{-2} + x_1^3$. Write $r = \sum_ex^er_e^3$, and find $a = r_0$ and $r' = r - a^3$. *Hint:* $x_1^7x_2^{-2} = x_1x_2(x_1^2x_2^{-1})^3$.
10. On the data of Theorem 9.28.23, show that $L(t_2^p) = \{p/2\}$, and that $p/2 \in \Gamma + 1/2$ exactly when $p$ is odd. *Hint:* $\Gamma \cap \mathbb{Q} = \mathbb{Z}$.

### What this section does not prove

1. It does not prove or refute (SEP) on cell 2, so it does not close the case $\tau = 2$ of T5-HR. It reduces the Galois minimal steps to (Alt1') for some presentation or a tame descent (Theorem 9.116.14), it gives the exact form of the other minimal steps (Theorem 9.116.15), and in degree $p$ it reduces the non-Galois steps to twisted (Alt1') with no tame descent (Corollary 9.116.54).
2. It does not prove that HR implies (Alt1') or twisted (Alt1') for some presentation.
3. It does not decide Q-EG (Question 9.116.23) or (SEP2-min) (Question 9.116.41).
4. It does not decide the additive class $r_1t_1^p + r_2t_2^p$ for $p = 2$ outside the regions (N1) and (N2), or for $p$ odd without (ZG).
5. It does not give a step that is not HR, and it does not give an infinite peeling of a defect step.
6. It does not decide the (F-P), (F-u) and (F-0) questions over an algebraically maximal $N_1$.
7. It does not treat the twisted classes with $q = p^a$, $a \ge 2$, by frames.
8. It does not change (SEP-NG)$_{\tau=2}$.
9. It does not rewrite the earlier sections. It adds status notes to the lists of open items of Section 9.99.
10. It does not formalize any statement in Lean.

### The next step

Three tasks come first. The first is the additive class for $p = 2$ on the data of Theorem 9.28.23: there both sides of the separated form have their limit points in $\Gamma$, so the test must compare the coefficients of $R_H(D)$ and $R_H(E)$, not only their supports. The second is the case $D = 0$ of Proposition 9.116.55: decide whether the construction of Corollary 9.52.5 keeps the grading. A yes, together with Proposition 9.116.55, closes the frame line of Q-EG for homogeneous frames. The third is the twisted Theorem 9.28.27 for $q = p^a$ with $a \ge 2$. It needs a form of Proposition 4.5.12 for the $\mathbb{F}_q$-linear map $\wp_q$, or a chain of steps of degree $p$ that keeps the grading of Lemma 9.116.18.

### Status

- All the numbered results of this section, Definition 9.116.32 and the two questions are new in this handbook. Status: proved here, relative to the results named in each status line.
- Relativity. Theorem 9.116.2 and the results that use it are relative to Theorem 9.93.7, through (T2) of Section 9.99. Theorem 9.116.9 is also relative to Theorem 9.60.4. Proposition 9.116.10, parts 2 and 3, Theorem 9.116.14, part 3, Proposition 9.116.19, part 3, and Proposition 9.116.40, parts 1 and 2, are relative to Theorem 4.1.2, so to [Kuh10]. Proposition 9.116.11 is relative to Theorems 9.75.2 and 9.75.8. Theorem 9.116.17 is relative to the method of Proposition 4.4.5 and to [Kuh10] through Theorem 4.2.5. Theorem 9.116.25 is relative to Theorem 9.28.19 and Theorem 9.75.2. Theorem 9.116.49 is relative to Corollary 9.28.30, through Proposition 9.116.12, part 4. Theorem 9.116.51, part 2, has the status of Proposition 9.6.10, part 2, and part 4 that of Corollary 9.60.6. Theorem 9.116.53 is relative to Theorem 4.2.5, so to [Kuh10], to Proposition 4.5.12 and to Theorem 9.49.6, part 1. Lemma 9.116.52 and Proposition 9.116.55 are relative to Theorem 9.49.6, part 1, and Corollary 9.68.2. The tame descents are relative to Proposition 9.28.32 and Corollary 9.50.11 with their status. Theorem 9.116.53 and Corollary 9.116.54 use no tame descent.
- Elementary results, with no outside input: Example 9.116.3, Lemmas 9.116.7 and 9.116.8, Theorem 9.116.15, Remark 9.116.16, Lemma 9.116.18, Propositions 9.116.20 to 9.116.22, Lemmas 9.116.27, 9.116.33 and 9.116.39, Proposition 9.116.34, Example 9.116.37, Lemma 9.116.42, Proposition 9.116.43, Corollary 9.116.44, Remark 9.116.45, Lemmas 9.116.47 and 9.116.48, and Theorem 9.116.51, parts 1 and 3. Proposition 9.116.46 uses only Lemma 9.116.27, Lemma 3.57.3 and Theorem 9.28.27.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No proof uses the field $\operatorname{cl}$ of Definition 9.8.1, except Example 9.116.3, which shows why.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

At $\tau = 1$ the descent to one coordinate closed (SEP-NG) (Section 9.112). At $\tau = 2$ no such descent exists (Proposition 9.112.14), and this section takes the other road: it works with the two coordinates at once. Full $p$-degree turns HR into density (Theorem 9.116.2), and the Jacobian shows that the first order part of density is free (Proposition 9.116.5). So the problem is pure approximation. For the Galois minimal steps every known sufficient condition gives a presentation whose first level meets the class, and this is the form of the open question (Question 9.116.41). The other minimal steps come from the twisted equation $cX^q - X = u$, which is the additive analogue of a Kummer equation over a field without the $p$-th roots of $c$. They exist at $\tau = 2$ (Theorem 9.116.17), and the tame base change makes them Artin-Schreier steps in a class with a nontrivial character. In degree $p$ the projection onto one graded piece turns the dominant index theorem over $k(y)$, Proposition 4.5.12, into a statement over $k(x)$, and this gives the twisted Theorem 9.28.27 without a tame descent of HR (Theorem 9.116.53). The additive class $r_1t_1^p + r_2t_2^p$ splits along the $p$-basis $x$ of $K_0$ (Proposition 9.116.43), and on the data of Theorem 9.28.23 the parity of $p$ separates the limit points of the two sides of its separated form (Theorem 9.116.49).

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma, the defect of a finite extension of a henselian field and its multiplicativity, and Krasner's lemma, in Lemma 9.116.7, Theorem 9.116.15, Lemma 9.116.27 and Proposition 9.116.30.
- [Mat86] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press, 1986. Used: Theorem 26.5 (derivations and $p$-bases), in the Setting and in Proposition 9.116.5.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2, in Proposition 9.116.10 and the results that depend on it, and through Theorem 4.2.5, in Theorems 9.116.17 and 9.116.53.

Cross-references: Volume 3 (Theorem 3.1.4), Section 2.6 (Theorem 2.6.7), Section 3.52 (Lemma 3.52.1), Section 3.57 (Lemma 3.57.3), Section 3.60 (Lemma 3.60.3), Section 4.1 (Theorem 4.1.2), Section 4.2 (Theorems 4.2.5, 4.2.6, 4.2.9 and 4.2.11, Lemmas 4.2.15, 4.2.19, 4.2.26 and 4.2.29, Corollary 4.2.24), Section 4.4 (Theorem 4.4.4, Proposition 4.4.5, Lemma 4.4.11), Section 4.5 (Lemmas 4.5.4, 4.5.10 and 4.5.16, Proposition 4.5.12), Section 9.1 (Definition 9.1.5), Section 9.6 (Lemma 9.6.6, Propositions 9.6.7 and 9.6.10), Section 9.8 (Definition 9.8.1), Section 9.16 (Fact A), Section 9.24 (Lemma 9.24.16, Definition 9.24.17, Proposition 9.24.26, Corollary 9.24.27), Section 9.26 (Definitions 9.26.2, 9.26.17 and 9.26.28, Lemmas 9.26.3, 9.26.10, 9.26.12 and 9.26.15, Propositions 9.26.5, 9.26.6, 9.26.18 and 9.26.29, Corollary 9.26.13, Remark 9.26.16), Section 9.28 (Lemmas 9.28.1, 9.28.2, 9.28.3, 9.28.14, 9.28.22 and 9.28.31, Propositions 9.28.16, 9.28.17, 9.28.29 and 9.28.32, Theorems 9.28.19, 9.28.23 and 9.28.27, Definition 9.28.26, Corollaries 9.28.28 and 9.28.30), Section 9.32 (Definition 9.32.1, Proposition 9.32.3), Section 9.42 (Proposition 9.42.1), Section 9.49 (Theorem 9.49.6, Remark 9.49.7), Section 9.50 (Corollary 9.50.11), Section 9.52 (Corollary 9.52.5, Remark 9.52.6), Section 9.59 (Question 9.59.26), Section 9.60 (Lemma 9.60.1, Theorem 9.60.4, Corollary 9.60.6), Section 9.68 (Theorem 9.68.1, Corollary 9.68.2), Section 9.70 (Questions 9.70.11 and 9.70.12), Section 9.75 (Theorems 9.75.2 and 9.75.8, Question 9.75.19), Section 9.76 (Corollary 9.76.4, Example 9.76.5, Remark 9.76.8), Section 9.86 (Remark 9.86.16), Section 9.93 (Theorem 9.93.7), Section 9.99 (Definition 9.99.1, Theorem 9.99.7), Section 9.102 (Theorem 9.102.28, Question 9.102.36), Section 9.112 (Proposition 9.112.14).
