---
title: "The discriminant of the Artin-Schreier core"
nodes: [SG00000009]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## The discriminant of the Artin-Schreier core

This section treats sub-target G2.6. A step of degree $p$ in characteristic $p$ is given locally by one of two kinds of equations: an Artin-Schreier equation $t^p - g^{p-1} t - f = 0$, or a purely inseparable equation $t^p - f = 0$. We compute the discriminant in $t$ of $t^p + at + b$ over each ring of characteristic $p$. The answer depends only on $a$. So the discriminant of the Artin-Schreier core is $\pm g^{p(p-1)}$ for every $f$, and the core is quasi-ordinary when $g$ is a unit times a monomial. The discriminant of the purely inseparable core $t^p - f$ is 0. Each statement of this section is proved in full, and the main ones are proved in Lean in Release 0.10.31 of tamnd/singularity-lean (tamnd/singularity-lean#1256).

### Conventions

Let $R$ be a commutative ring and let $F \in R[t]$ be monic of degree $n \ge 1$. For $G \in R[t]$, the resultant $\mathrm{Res}(F, G)$ is the determinant of the Sylvester matrix of $F$ and $G$. If $R$ is a field and $F = \prod_{i=1}^n (t - \theta_i)$ over an algebraic closure, then $\mathrm{Res}(F, G) = \prod_{i=1}^n G(\theta_i)$. In particular $\mathrm{Res}(F, c) = c^n$ for a constant $c$. The discriminant of $F$ is
$$\mathrm{disc}(F) = (-1)^{n(n-1)/2}\,\mathrm{Res}(F, F').$$
Over a field, $\mathrm{disc}(F) = \prod_{i < j} (\theta_i - \theta_j)^2$. These are the conventions of Mathlib: for monic $F$ of positive degree, `Polynomial.resultant_deriv` gives $\mathrm{Res}(F, F') = (-1)^{n(n-1)/2}\,\mathrm{disc}(F)$, and `Polynomial.resultant_C_right` gives $\mathrm{Res}(F, c) = c^n$.

### The discriminant

**Proposition 2.4.1 (the discriminant of $t^p + at + b$).** Let $p$ be a prime, let $R$ be a commutative ring of characteristic $p$, and let $a, b \in R$. Then
$$\mathrm{disc}_t(t^p + at + b) = (-1)^{p(p-1)/2}\,a^p.$$

Status: proved here and in Lean (project note 08, Proposition 2.4.1). It is in Release 0.10.31 of tamnd/singularity-lean (tamnd/singularity-lean#1256).

Lean: `Singularity.General.discr_X_pow_char_add`, proved, for a commutative ring `R` with `[Fact p.Prime]` and `[CharP R p]`.

*Proof.* Put $F = t^p + at + b$. It is monic of degree $p$, because $p \ge 2 > 1$. Its derivative is $F' = p\,t^{p-1} + a$. Since $p = 0$ in $R$, we get $F' = a$, a constant. So
$$\mathrm{disc}(F) = (-1)^{p(p-1)/2}\,\mathrm{Res}(F, a) = (-1)^{p(p-1)/2}\,a^p. \qquad \square$$

We give a second proof over a field, with the roots. It shows where the answer comes from.

*Second proof, over a field.* Let $R = K$ be a field. If $a = 0$, then $F = t^p + b$ has one root of multiplicity $p$, and both sides are 0. Let $a \ne 0$, and let $\theta$ be a root of $F$ in an algebraic closure. For each $c$ we have $F(\theta + c) = F(\theta) + c^p + ac = c^p + ac$, because $(\theta + c)^p = \theta^p + c^p$. So the roots of $F$ are $\theta + c$ for the $p$ roots $c$ of $c^p + ac$. These roots are distinct, because the derivative of $c^p + ac$ is the unit $a$. Then
$$\prod_{i \ne j} (\theta_i - \theta_j) = \prod_{i} \prod_{j \ne i} (\theta_i - \theta_j) = \prod_i F'(\theta_i) = a^p,$$
and $\prod_{i < j} (\theta_i - \theta_j)^2 = (-1)^{p(p-1)/2} \prod_{i \ne j} (\theta_i - \theta_j)$, because there are $p(p-1)/2$ pairs $i < j$. $\square$

The second proof gives the general case too. The discriminant of $t^p + At + B$ over $\mathbb{F}_p[A, B]$ is a polynomial in $A$ and $B$, and $\mathbb{F}_p[A, B]$ lies in the field $\mathbb{F}_p(A, B)$. For each ring $R$ of characteristic $p$ there is a ring homomorphism $\mathbb{F}_p[A, B] \to R$ with $A \mapsto a$ and $B \mapsto b$, and the discriminant commutes with it.

**Corollary 2.4.2 (the discriminant of the Artin-Schreier core).** Let $p$ be a prime, let $R$ be a commutative ring of characteristic $p$, and let $f, g \in R$. Then
$$\mathrm{disc}_t(t^p - g^{p-1} t - f) = (-1)^{p(p-1)/2}\,(-1)^p\,g^{p(p-1)}.$$
It does not depend on $f$.

Status: proved here and in Lean (project note 08, Proposition 2.4.1, second part). It is in Release 0.10.31.

Lean: `Singularity.General.discr_artinSchreier`, proved.

*Proof.* Proposition 2.4.1 with $a = -g^{p-1}$ and $b = -f$ gives $(-1)^{p(p-1)/2}(-g^{p-1})^p = (-1)^{p(p-1)/2}(-1)^p g^{p(p-1)}$. $\square$

For $p$ odd the sign is $(-1)^{(p+1)/2}$, since $(-1)^p = -1$ and $p(p-1)/2 \equiv (p-1)/2 \pmod 2$. For $p = 2$ the sign is 1, because $-1 = 1$ in $R$.

### Quasi-ordinary cores

**Definition 2.4.3 (quasi-ordinary polynomials).** Let $R$ be a local ring and let $s = \{x_1, \dots, x_d\}$ be a regular system of parameters of $R$: the elements of $s$ generate the maximal ideal, and $d = \dim R$. A polynomial $F \in R[t]$ is *quasi-ordinary* with respect to $s$ if $F$ is monic and
$$\mathrm{disc}_t(F) = u\,x_1^{\beta_1} \cdots x_d^{\beta_d}$$
for a unit $u$ of $R$ and integers $\beta_i \ge 0$.

Status: a definition (project note 08, Section 2.4). If $R$ is Noetherian, then $R$ is a regular local ring.

Lean: `Singularity.General.IsQuasiOrdinary s F`, with the regular system of parameters `Singularity.IsRegularSystemOfParameters s`. A Noetherian local ring with a regular system of parameters is regular (`Singularity.isRegularLocalRing_of_isRegularSystemOfParameters`).

**Corollary 2.4.4 (the Artin-Schreier core with monomial data is quasi-ordinary).** Let $p$ be a prime, let $R$ be a local ring of characteristic $p$, and let $s = \{x_1, \dots, x_d\}$ be a regular system of parameters of $R$. Let $g = u\,x_1^{\beta_1} \cdots x_d^{\beta_d}$ with $u$ a unit. Then for each $f \in R$ the polynomial $t^p - g^{p-1} t - f$ is quasi-ordinary with respect to $s$.

Status: proved here and in Lean (project note 08, Corollary 2.4.2, the part on the discriminant). It is in Release 0.10.31. The Lean proof needs no Noetherian hypothesis.

Lean: `Singularity.General.isQuasiOrdinary_artinSchreier_of_monomial`, proved.

*Proof.* The polynomial is monic of degree $p$. By Corollary 2.4.2 its discriminant is
$$(-1)^{p(p-1)/2}(-1)^p\,u^{p(p-1)}\,x_1^{p(p-1)\beta_1} \cdots x_d^{p(p-1)\beta_d}.$$
The factor $(-1)^{p(p-1)/2}(-1)^p u^{p(p-1)}$ is a unit. $\square$

**Remark 2.4.5 (the core is étale outside $g = 0$).** Project note 08, Corollary 2.4.2, also says that the cover $R[t]/(F)$ with $F = t^p - g^{p-1} t - f$ is étale over $R$ outside $g = 0$. The proof is elementary. Over $R[1/g]$ the polynomial $F$ is monic, and $F' = -g^{p-1}$ is a unit. So $R[1/g][t]/(F)$ is a standard étale algebra over $R[1/g]$. This part is not in Lean.

**Remark 2.4.6 (the purely inseparable core).** For $F = t^p - f$ we have $a = 0$, so $\mathrm{disc}_t(F) = 0$ by Proposition 2.4.1. Let $R$ be a regular local ring of positive dimension. It is a domain, and each unit times a monomial in a regular system of parameters is not 0. So $t^p - f$ is never quasi-ordinary. Also $F' = 0$, so the cover $R[t]/(F)$ is étale at no point. This is the difference between the two kinds of steps of degree $p$. The Artin-Schreier core has a discriminant that is a monomial when $g$ is one, for all $f$. The purely inseparable core has no discriminant to work with. The hypersurfaces $z^p + g = 0$ of the map node SG00000009 are of the second kind, and their resolution in dimension 4 is open.

### Examples

**Example 2.4.7 (small primes).** We compare Proposition 2.4.1 with the classical formulas over $\mathbb{Z}$, reduced modulo $p$.

- $p = 2$. The classical discriminant of $t^2 + at + b$ is $a^2 - 4b$. Modulo 2 it is $a^2$. The formula gives $(-1)^1 a^2 = -a^2 = a^2$.
- $p = 3$. The classical discriminant of $t^3 + at + b$ is $-4a^3 - 27b^2$. Modulo 3 it is $-4a^3 = -a^3$. The formula gives $(-1)^3 a^3 = -a^3$.
- $p = 5$. The classical discriminant of $t^5 + at + b$ is $256 a^5 + 3125 b^4$. Modulo 5 it is $256 a^5 = a^5$, since $256 = 51 \cdot 5 + 1$. The formula gives $(-1)^{10} a^5 = a^5$.

**Example 2.4.8 (an Artin-Schreier core over $\mathbb{F}_3$).** Let $R = \mathbb{F}_3[x, y]_{(x, y)}$, with the regular system of parameters $s = \{x, y\}$, and let $F = t^3 - x^2 t - y$. This is the Artin-Schreier core with $p = 3$, $g = x$ and $f = y$. Corollary 2.4.2 gives
$$\mathrm{disc}_t(F) = (-1)^3 (-1)^3 x^6 = x^6.$$
Proposition 2.4.1 with $a = -x^2$ gives $(-1)^3(-x^2)^3 = x^6$ as well. The classical formula gives $-4(-x^2)^3 - 27y^2 = 4x^6 = x^6$ in characteristic 3. With the roots: if $\theta$ is a root, the roots are $\theta$, $\theta + x$ and $\theta - x$, since $c^3 - x^2 c = c(c - x)(c + x)$. Then $\prod_{i < j} (\theta_i - \theta_j)^2 = (x \cdot 2x \cdot x)^2 = 4x^6 = x^6$. So $F$ is quasi-ordinary with respect to $s$, with $u = 1$, $\beta_x = 6$ and $\beta_y = 0$, as Corollary 2.4.4 says. Over $R[1/x]$ the cover is étale (Remark 2.4.5). Over $x = 0$ it is $t^3 - y$, which is purely inseparable.

### Exercises

1. Check Proposition 2.4.1 by hand for $p = 2$ and $p = 3$ from the Sylvester matrix. Show that $\mathrm{disc}_t(t^p - f) = 0$ for each $f$.
2. (L) State and prove in Lean: over `ZMod 5`, the discriminant of $t^5 + at + b$ is $a^5$. Hint: apply `Singularity.General.discr_X_pow_char_add` with $p = 5$, and compute $(-1)^{10}$.
3. Compute $\mathrm{disc}_t(t^2 - gt - f)$ in characteristic 2 directly, and compare it with Corollary 2.4.2.
4. Prove Remark 2.4.5: if $F \in A[t]$ is monic and $F'$ is a unit in $A[t]/(F)$, then $A[t]/(F)$ is étale over $A$.

### Status

- Proposition 2.4.1 and Corollaries 2.4.2 and 2.4.4 are proved here and in Lean, in Release 0.10.31 of tamnd/singularity-lean (tamnd/singularity-lean#1256).
- Definition 2.4.3 is a definition, in Lean.
- Remark 2.4.5 is proved here, elementary. It is not in Lean.
- Remark 2.4.6 and Examples 2.4.7 and 2.4.8 are proved here, elementary.

### Notes and references

The formula of Proposition 2.4.1 is classical. We follow project note 08, Section 2.4. The Lean proof uses the resultant and the discriminant of Mathlib (`Polynomial.resultant_deriv` and `Polynomial.resultant_C_right`). Sub-target G2.6 of the plan is complete with this section, but for the étale part of Remark 2.4.5.
