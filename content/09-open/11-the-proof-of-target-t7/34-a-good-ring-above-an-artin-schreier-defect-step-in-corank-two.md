---
title: A good ring above an Artin-Schreier defect step in corank two
nodes: []
sources: [Mat, EGA4, Stacks, Kuh-book, Ful93, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A good ring above an Artin-Schreier defect step in corank two

Problem 11.31.13, part 2, is the first open case of GR(2). Let $(x_1, x_2, t_1, t_2)$ be data of Target T5, let $K = k(x, t)$, and let $F = K(\theta)$ with $\wp(\theta) = f \in K$ be an Artin-Schreier defect step. The problem asks for a full good ring of corank $2$ of $F$ (Definition 11.31.1). Given T5-M(2), this is the same as M($F$), and the same as $F \subseteq K''^h$ for a T5 field $K''$ of $F$ (Theorem 11.31.12, part 2). The defect needs $\lambda_1 < \infty$ or $\lambda_2 < \infty$ (Proposition 11.31.10, part 4). This section works on that problem. It does not solve it in general.

The tool is a chart of type T for the Artin-Schreier equation. Let $R$ be a good ring of $K$, let $f' = f + \wp(a)$ be a representative of the class $f + \wp(K)$, and let $\mu \in R$. Put $\eta = \mu(\theta + a)$. Then $\eta^p - \mu^{p-1}\eta = \mu^pf'$. If $g = \mu^pf'$ is a parameter of $R$ that can replace the last element $t'_s$ of the regular system of parameters, then $R[\eta]$ is a good ring of $F$ with the parameter $\eta$ in the place of $g$, and it is full if $R$ is full (Theorem 11.34.3). The proof is elementary, it holds in each corank $s$, and it needs no property M and no Target T5. For $s = 1$ it is a partial answer to Problem 3.50.20. It is the Artin-Schreier form of Lemma 11.29.5, where the equation is $\eta^p = g$.

The results are these. Lemma 11.34.1 shows that a presentation $F = k(x, y)$ with a basis of values in $x$ gives a full good ring. Lemma 11.34.2 shows that a field inside the henselization of a field with a good ring gets a good ring with the same parameters, if the coefficients of one Hensel polynomial lie in that ring. Theorem 11.34.3 is the Artin-Schreier chart. With these we decide part 2 of Problem 11.31.13 in four cases. If a representative $f'$ is a generator of $K$ over $K_0(y)$, then $F$ is rational and has a full good ring, with no condition (Corollary 11.34.4). If a representative lies in a subfield $K_0(y)$ with $K = K_0(y, t)$, then the step comes from a defect step of corank $1$, and $F$ has a full good ring if that step keeps M (Proposition 11.34.5). Given T5-M(2), $F$ has a full good ring if $[K : K_0(y, f')] < p$ for some $y$ and some representative $f'$ (Proposition 11.34.6), and if $K = K_0(y, t)$ with $t$ in the closure of $K_0(y)$ (Proposition 11.34.7). In the last case, if the henselization of $K_0(y)$ is algebraically maximal, then $K$ has no defect step at all.

The simplest explicit example with $\lambda_1 < \infty$ comes from Test 2 of Section 3.58. It has $p = 2$, $\lambda_1 = -2$ and $\lambda_2 = \infty$, and we decide it: it is a defect step, and $F$ has a full good ring, with no condition (Example 11.34.8). The field of Test 2 itself, with $\lambda_1 = -2$ and $\lambda_2 = -1$, has no Artin-Schreier defect step at all, by the results of Chapter 9 (Example 11.34.9). The general case stays open. Problem 11.34.10 states what is left.

We are honest about the value. The four cases are the cases where the class of $f$ has a representative of a simple form. In each case the proof finds a rational presentation of $F$, a subfield $F_1$ of corank $1$ with $F = F_1(t)$, or a new T5 field $K''$ of $F$ with $F \subseteq K''^h$. Theorem 11.34.3 gives a full good ring of $F$ only from a full good ring of $K$ with a special parameter. A general defect step has no representative of these forms, and for it we prove nothing. Local uniformization is not known in general for the pairs of $\mathcal{C}(4, k)$. It is known in the complete case [KK09, Theorem 1.5], and the defect steps of this section are not in the complete case over $k(x)$. For the field of Example 11.34.8, local uniformization follows from Corollary 3.58.14, a claim of this project. We do not know a proof in the literature for this field.

### The setting

We keep the setting of Section 11.31. So $k$ is an algebraically closed field of characteristic $p > 0$, a pair $(F, \nu) \in \mathcal{C}(n, k)$ has rank one and residue field $k$, $m = \operatorname{rr}\Gamma_F \ge 1$ and $s = n - m$. We use good rings of corank $s$ (Definition 11.31.1), the class $\mathcal{P}_m$, T5 fields and the statements T5-M($m$) and GR($m$) (Definition 11.31.9), and the facts (a) to (f) of Section 3.45. Henselizations are taken inside a fixed henselization $F^h$ of $F$, as in the Setting of Section 3.50, and we write $h(L)$ for the henselization of a subfield $L$ inside $F^h$ (Lemma 3.52.1). We write $\wp(g) = g^p - g$.

Proposition 3.50.12 is stated in the Setting of Section 3.50, that is, for corank $1$. Its proof uses only that $\nu$ has rank one and the residue field $k$, so it holds for each field of $\mathcal{C}(n, k)$. We use it in this sense, as Problem 11.31.13 does. So let $K$ be a field of $\mathcal{C}(n, k)$, let $f \in K$, and let $F = K(\theta)$ with $\wp(\theta) = f$ be in case 3 (defect). Then $[F : K] = p$, $F/K$ is immediate, $\theta \notin K^h$, and for each $c \in K$ we have $\nu(\theta - c) < 0$ and $\nu(f - \wp(c)) = p\nu(\theta - c)$. A *representative* of the step is an element $f' = f + \wp(a)$ with $a \in K$. Its *generator* is $\theta' = \theta + a$, so $\wp(\theta') = f'$ and $K(\theta') = F$.

Let $K = k(x, t_1, t_2)$ with data $(x, t_1, t_2)$ of Target T5 and $m = 2$, and let $K_0 = k(x)$. A *presentation* of $K$ is a pair $y, t \in K$ with $K = K_0(y, t)$. Then $y$ is transcendental over $K_0$, $t$ is transcendental over $K_0(y)$, and $(x, y, t)$ are data of Target T5 for $K$, because each field between $K_0$ and $K$ is immediate over $K_0$ (Lemma 9.1.2, part 4). Let $F/K$ be a defect step. Then $F/K_0$ is immediate, so each field $L$ with $K_0 \subseteq L \subseteq F$ has $\Gamma_L = \Gamma_F$ and residue field $k$. In particular $(F, \nu) \in \mathcal{P}_2$, and a subfield $K'' = k(x, y_1, y_2) \subseteq F$ with $\operatorname{trdeg}_kK'' = 4$ is a T5 field of $F$.

### Good rings from presentations and from Hensel polynomials

**Lemma 11.34.1 (a presentation gives a full good ring).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$ and $s = n - m$. Let $x_1, \dots, x_m \in F$ have values that are a basis of $\Gamma_F$, and let $y_1, \dots, y_s \in F$ with $F = k(x, y)$. Then $x_1, \dots, x_m, y_1, \dots, y_s$ are algebraically independent over $k$. Change $x_i$ to $x_i^{-1}$ if $\nu(x_i) < 0$, choose $N \ge 0$ with $N\nu(x_1) + \nu(y_j) > 0$ for each $j$, and put $\tilde y_j = x_1^Ny_j$. Then $S = k[x, \tilde y]_{(x, \tilde y)}$ is a full good ring of corank $s$ of $F$ with parameters $(x, \tilde y)$. For $s = 2$ the elements $(x, \tilde y_1, \tilde y_2)$ are data of Target T5, and $F$ is its own T5 field.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary. It is the argument of Examples 11.31.14 and 11.31.17.

*Proof.* The field $F$ has transcendence degree $n = m + s$ over $k$ and is generated by these $n$ elements, so they are algebraically independent. The changes keep this property, and the new values $\nu(x_i) > 0$ are still a basis of $\Gamma_F$. So $A = k[x, \tilde y]$ is a polynomial ring in $n$ variables, and $S$ is a regular local ring of dimension $n$ with the regular system of parameters $(x, \tilde y)$, essentially of finite type over $k$ and with fraction field $F$. Each variable has a positive value. So each element of $A$ has a value $\ge 0$, an element of the ideal $(x, \tilde y)$ has a positive value, and an element with a nonzero constant term $c$ has the value $0$, because it is $c$ plus an element of positive value. So the elements of $A$ outside $(x, \tilde y)$ are units of $\mathcal{O}_\nu$, $S \subseteq \mathcal{O}_\nu$, and $\nu$ dominates $S$. The values $\nu(x_i)$ are a basis of $\Gamma_F$, so $S$ is a full good ring of corank $s$. The last claim is Proposition 11.31.5, with $E' = k(x, \tilde y) = F$. $\square$

**Lemma 11.34.2 (the Hensel chart).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$, let $K'' \subseteq F$ be a subfield that contains $k$ with $F/K''$ finite, and let $R''$ be a good ring of corank $s$ of $K''$ with parameters $(x, t)$ and the maximal ideal $\mathfrak{m}''$. Assume that $F = K''(\tau)$ with $\nu(\tau) > 0$, and that there is $g \in R''[T]$ with $g(\tau) = 0$, $g(0) \in \mathfrak{m}''$ and $g'(0) \in R''^\times$. Then $F/K''$ is separable, there is an embedding $\iota$ of $F$ in $K''^h$ over $K''$ that respects the valuations, and $R_1 = R''^h \cap \iota(F)$ is a good ring of corank $s$ of $\iota(F) \cong F$ with the same parameters $(x, t)$. If $R''$ is full, then $R_1$ is full.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Lemmas 11.25.1 and 11.25.2 and on Lemma 3.45.7, parts 1, 2, 4 and 5, with their cited input, the henselization of a local ring [Stacks] and [EGA4]. It needs no property M.

*Proof.* The ring $R''$ is regular, essentially of finite type over $k$ and dominated by $\nu$. Write $R'' = C_{\mathfrak{q}}$ with a finitely generated $k$-algebra $C \subseteq R''$ with fraction field $K''$. Then $C \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap C = \mathfrak{m}'' \cap C = \mathfrak{q}$ because $\nu$ dominates $R''$. So $R''$ is the local ring of the affine model $C$ at the center of $\nu$, that is, a regular chart of $K''$ in the sense of Section 11.25. The coefficients of $g$ lie in $R'' \subseteq \mathcal{O}_\nu$. By the Taylor formula, $g'(\tau) - g'(0) \in \tau\mathcal{O}_\nu$, so $\nu(g'(\tau)) = \nu(g'(0)) = 0$. So $\tau$ is a simple root of $g$, its minimal polynomial over $K''$ divides $g$ and is separable, and $F/K''$ is separable. Condition (c) of Lemma 11.25.1 holds for $M_0 = K''$, $M = F$, $\tau$ and $g$, so condition (a) gives the embedding $\iota$. The henselization $R''^h$ is a henselian local ring with residue field $k$, and $R''^h \subseteq \mathcal{O}_{K''^h}$ (Lemma 3.45.7, part 1). The reduction of $g$ modulo $\mathfrak{m}''$ has the simple root $0$, so $g$ has a root $\tau^* \in \mathfrak{m}''R''^h$. Now $\iota(\tau)$ and $\tau^*$ are roots of $g$ in $\mathcal{O}_{K''^h}$ with positive values, and $\nu(g'(\iota(\tau))) = 0$. As in the proof of Lemma 11.25.1, (c) implies (b), the Taylor formula gives $0 = (\tau^* - \iota(\tau))(g'(\iota(\tau)) + (\tau^* - \iota(\tau))H)$ with $H \in \mathcal{O}_{K''^h}$, and the second factor is a unit. So $\iota(\tau) = \tau^* \in R''^h$, and $\iota(F) = K''(\tau^*)$ lies in the fraction field $L(R'')$ of $R''^h$. Lemma 11.25.2, part 1, in the setting of Section 11.25 with the field $\iota(F)$, $M_0 = K''$, $M = \iota(F)$ and $R_0 = R''$, shows that $R_1$ is a regular local ring, essentially of finite type over $k$, with fraction field $\iota(F)$ and dominated by $\nu$, and that $(x, t)$ is a regular system of parameters of $R_1$. This step uses that $\iota(F)$ is finite over $K''$. By Lemma 3.45.7, parts 2, 4 and 5, with $S = R''$ and the finite extension $\iota(F) \subseteq L(R'')$ of $K''$, the ring $R_1 = R''^h \cap \iota(F)$ is the localization of the integral closure of $R''$ in $\iota(F)$ at the center of $\nu$. That integral closure is a localization of the integral closure $C'$ of $C$ in $\iota(F)$, and $C'$ is a finite $C$-module, because $C$ is a finitely generated $k$-algebra and $\iota(F)/K''$ is finite. So $R_1$ is a local ring of the finitely generated $k$-algebra $C'$, and it is essentially of finite type over $k$. The finiteness cannot be dropped: if $L(R'')$ is infinite over $K''$, then $R''^h \cap L(R'') = R''^h$ is not essentially of finite type over $k$, because its fraction field is not finitely generated over $k$. The values $\nu(x_i)$ are linearly independent, so $R_1$ is a good ring of corank $s$, with $\Lambda_{R_1} = \Lambda_{R''}$. If $R''$ is full, then $\Lambda_{R_1} = \Gamma_{K''} = \Gamma_F$, because $K''^h/K''$ is immediate. $\square$

Lemma 11.34.2 shows what the property M is used for in Theorem 11.31.12, part 2, (c) gives (b). If $F \subseteq K''^h$, then Lemma 11.25.1, (d), gives $\tau$ and $g$ with coefficients in $\mathcal{O}_\nu \cap K''$. If M($K''$) holds, Lemma 11.31.3 gives a full good ring $R''$ of $K''$ that contains these coefficients, and then $g(0) \in \mathfrak{m}''$ and $g'(0) \in R''^\times$ hold by the values. So one full good ring of $K''$ that contains the finitely many coefficients of one Hensel polynomial is enough. This is less than M($K''$).

### The Artin-Schreier chart

**Theorem 11.34.3 (the Artin-Schreier chart).** Let $(K, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$ and $s = n - m \ge 1$, and let $F = K(\theta)$ with $\wp(\theta) = f \in K$ be in case 3 (defect) of Proposition 3.50.12. Let $R$ be a good ring of corank $s$ of $K$ with parameters $(x, t'_1, \dots, t'_s)$ and the maximal ideal $\mathfrak{m}_R$. Let $a \in K$ and $\mu \in R \setminus \{0\}$, and put $f' = f + \wp(a)$ and $g = \mu^pf'$. Assume that $g \in R$ and that $(x, t'_1, \dots, t'_{s-1}, g)$ is a regular system of parameters of $R$. Put $\eta = \mu(\theta + a)$. Then:

1. $\eta^p - \mu^{p-1}\eta = g$, and $\nu(g) = p\nu(\eta)$, so $\nu(\mu) > \nu(\eta) > 0$ and $\mu \in \mathfrak{m}_R$.
2. $R[\eta] \cong R[Y]/(Y^p - \mu^{p-1}Y - g)$, and $S = R[\eta]$ is a local ring with the maximal ideal $(\mathfrak{m}_R, \eta)$.
3. $S$ is a good ring of corank $s$ of $F$ with parameters $(x, t'_1, \dots, t'_{s-1}, \eta)$, and $\Lambda_S = \Lambda_R$. If $R$ is full, then $S$ is full.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary. Its only cited input is Lemma 3.43.2 (D1) and Proposition 3.50.12, results of this project.

*Proof.* (1) Since $\wp(\theta + a) = f + \wp(a) = f'$, we have $(\theta + a)^p = f' + (\theta + a)$. Multiply by $\mu^p$. This gives $\eta^p = g + \mu^{p-1}\eta$. In case 3, $\nu(\theta + a) = \nu(\theta - (-a)) < 0$ and $\nu(f') = p\nu(\theta + a)$. So $\nu(g) = p\nu(\mu) + p\nu(\theta + a) = p\nu(\eta)$. The element $g$ lies in $\mathfrak{m}_R$, and $\nu$ dominates $R$, so $\nu(g) > 0$ and $\nu(\eta) > 0$. Then $\nu(\mu) = \nu(\eta) - \nu(\theta + a) > \nu(\eta) > 0$, so $\mu$ is not a unit of $R$, and $\mu \in \mathfrak{m}_R$.

(2) The element $\eta$ generates $F$ over $K$, because $\mu \ne 0$, and it is a root of the monic polynomial $P = Y^p - \mu^{p-1}Y - g \in R[Y]$ of degree $p = [F : K]$. So $P$ is the minimal polynomial of $\eta$ over $K$. The $R$-module $R[Y]/(P)$ is free with the basis $1, Y, \dots, Y^{p-1}$, so it embeds in $K[Y]/(P) \cong F$, and its image is $R[\eta]$. So $R[\eta] \cong R[Y]/(P)$. Modulo $\mathfrak{m}_R$ we have $\mu \equiv 0$ and $g \equiv 0$, so $R[\eta]/\mathfrak{m}_RR[\eta] \cong k[Y]/(Y^p)$. This ring is local with the maximal ideal $(Y)$. Each maximal ideal of $R[\eta]$ contains $\mathfrak{m}_R$, because $R[\eta]$ is integral over $R$. So $R[\eta]$ is local with the maximal ideal $\mathfrak{n} = (\mathfrak{m}_R, \eta)$ and the residue field $k$.

(3) We have $g = \eta(\eta^{p-1} - \mu^{p-1}) \in \eta R[\eta]$. So $\mathfrak{m}_R = (x, t'_1, \dots, t'_{s-1}, g)R$ gives $\mathfrak{n} = (x, t'_1, \dots, t'_{s-1}, \eta)$, with $m + s = n$ generators. The ring $S$ is a domain, essentially of finite type over $k$, with fraction field $F$ and residue field $k$. By Lemma 3.43.2 (D1), $\dim S = \operatorname{trdeg}_kF = n$. So $S$ is regular, and $(x, t'_1, \dots, t'_{s-1}, \eta)$ is a regular system of parameters. We have $R \subseteq \mathcal{O}_\nu$ and $\nu(\eta) > 0$, so $S \subseteq \mathcal{O}_\nu$, and each generator of $\mathfrak{n}$ has a positive value. So $\nu$ dominates $S$. The values $\nu(x_i)$ are the same as for $R$, so $S$ is a good ring of corank $s$ and $\Lambda_S = \Lambda_R$. The extension $F/K$ is immediate, so $\Gamma_F = \Gamma_K$, and $S$ is full if $R$ is full. $\square$

The hypothesis says that the representative $f'$ is a parameter up to the factor $\mu^p$, and it is a condition on one good ring of $K$. Part 1 shows that $\mu$ is never a unit. So $f'$ has a pole along $\mu$. The theorem does not need Target T5, so it applies in each corank. For $s = 1$ it gives a good ring of $F$ for each defect step of Problem 3.50.20 whose class has a representative $f' = \mu^{-p}g$ with a good ring $R$ of $E$ that has the parameters $(x, g)$. The swap criterion of Section 3.53 asks for a different form of the class, a representative near $A + Bt$ (condition (AF)). We do not compare the two conditions here.

**Corollary 11.34.4 (a representative that is a generator).** Let $K$ be a T5 field with $m = 2$, and let $F = K(\theta)$ be in case 3 of Proposition 3.50.12. Assume that $K = K_0(y, f')$ for an element $y \in K$ and a representative $f'$ of the step, with the generator $\theta'$. Then $F = K_0(y, \theta')$, the elements $x_1, x_2, y, \theta'$ are algebraically independent over $k$, and $F$ has a full good ring of corank $2$. So part 2 of Problem 11.31.13 holds for $F$, with no hypothesis.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary.

*Proof.* We have $f' = \wp(\theta') \in K_0(y, \theta')$, so $F = K(\theta') = K_0(y, f', \theta') = K_0(y, \theta')$. The field $F$ has transcendence degree $4$ over $k$ and is generated by $x_1, x_2, y, \theta'$. The values $\nu(x_1), \nu(x_2)$ are a basis of $\Gamma_K = \Gamma_F$. Lemma 11.34.1 gives the full good ring. $\square$

Theorem 11.34.3 gives the same ring. Change $x_i$ to $x_i^{-1}$ if $\nu(x_i) < 0$, and choose $b \in \mathbb{N}^2$ with $p(b_1\nu(x_1) + b_2\nu(x_2)) + \nu(f') > 0$ and $N$ with $N\nu(x_1) + \nu(y) > 0$. Put $\tilde y = x_1^Ny$, $\mu = x^b$ and $g = \mu^pf'$. By Lemma 11.34.1, $R = k[x, \tilde y, g]_{(x, \tilde y, g)}$ is a full good ring of $K = k(x, \tilde y, g)$, and $(x, \tilde y, g)$ is a regular system of parameters. Theorem 11.34.3 with $a$ such that $f' = f + \wp(a)$ gives $S = R[\eta]$ with $\eta = x^b\theta'$, and $S = k[x, \tilde y, \eta]_{(x, \tilde y, \eta)}$, because $g = \eta^p - \mu^{p-1}\eta$.

### Representatives of a special form

**Proposition 11.34.5 (a representative in a subfield of corank $1$).** Let $K$ be a T5 field with $m = 2$, let $F = K(\theta)$ be in case 3 of Proposition 3.50.12, and let $K = K_0(y, t)$ be a presentation. Assume that a representative $f'$ of the step lies in $E_y = K_0(y)$, with the generator $\theta'$. Let $F_1 = E_y(\theta')$.

1. $F_1/E_y$ is in case 3 (defect) of Proposition 3.50.12, in the Setting of Section 3.50, and $\Lambda(y) = \sup\nu(y - K_0) < \infty$.
2. $F = F_1(t)$, and $t$ is transcendental over $F_1$.
3. If M($F_1$) holds, then $F$ has a full good ring of corank $2$.
4. M($F_1$) holds if the class $f' + \wp(h(E_y))$ has a representative that satisfies (AF) of Section 3.53 for the base $E_y$, for example if $f' + \wp(c) = P(y)$ for some $c \in E_y$ and some $P \in K_0[T]$ with $\deg P < p$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 3 has the cited input of Lemma 11.31.3, that is, [Ful93, Section 2.6]. Part 4 is Corollaries 3.53.13 and 3.53.14, results of this project, and the fact (M1) of Section 3.55. Corollary 3.53.13 has cited input through Proposition 3.50.7, that is, Theorem 3.47.2 with its cited input. Part 1 uses Proposition 3.55.3, part 2, with its cited input.

*Proof.* (1) The field $E_y$ has transcendence degree $3 = m + 1$ over $k$, rank one, the value group $\Gamma_F$ of rational rank $2$, and residue field $k$, so it is in the Setting of Section 3.50, and so is $F_1$. The polynomial $X^p - X - f'$ has no root in $E_y$, because its roots $\theta' + i$ are not in $K \supseteq E_y$. The field $F_1 \subseteq F$ is immediate over $K_0$, so the step $F_1/E_y$ is not ramified. If it were split, then $\theta' \in h(E_y) \subseteq h(K)$ by Lemma 3.52.1, part 1, which is false. So it is in case 3. If $\Lambda(y) = \infty$, then Proposition 3.55.3, part 2, for $t = y$ and the field $F_1$ gives $F_1 \subseteq h(E_y)$, which is false. So $\Lambda(y) < \infty$.

(2) $F = K(\theta') = K_0(y, t, \theta') = F_1(t)$. The field $F_1$ has transcendence degree $3$ and $F$ has $4$, so $t$ is transcendental over $F_1$.

(3) The group $\Gamma_{F_1} = \Gamma_F$ is free of rank $2$. M($F_1$) and Lemma 11.31.3 with $s = 1$ give a full good ring $R_1$ of $F_1$ with parameters $(x', \tau)$. Choose $N$ with $N\nu(x'_1) + \nu(t) > 0$, and put $\tilde t = x_1'^Nt$, which is transcendental over $F_1$. So $R_1[\tilde t]$ is a polynomial ring over $R_1$, and $S = R_1[\tilde t]_{(\mathfrak{m}_{R_1}, \tilde t)}$ is a regular local ring of dimension $3 + 1 = 4$ with the regular system of parameters $(x', \tau, \tilde t)$, essentially of finite type over $k$ and with fraction field $F_1(t) = F$. An element $\sum_ir_i\tilde t^i$ with $r_i \in R_1$ has a value $\ge 0$, because $\nu(r_i) \ge 0$ and $\nu(\tilde t) > 0$. If it is not in $(\mathfrak{m}_{R_1}, \tilde t)$, then $r_0$ is a unit, and its value is $0$. So $\nu$ dominates $S$. The values of $x'$ are a basis of $\Gamma_{F_1} = \Gamma_F$, so $S$ is a full good ring of corank $2$.

(4) The Setting of Section 3.53 holds for $m = 2$, $x$ and the element $y$: $E_y = K_0(y)$ is immediate over $K_0$, and $\Lambda(y) < \infty$ by part 1. The step $F_1/E_y$ is in case 3, so Corollary 3.53.13, last sentence, gives M($F_1$) if the class has a representative with (AF). A polynomial representative $P(y)$ with $P \in K_0[T]$ and $\deg P < p$ has $J(P) = 1$ by Corollary 3.53.14, so it satisfies (AF) by Lemma 3.53.9. Here $J$ is the dominant index of Definition 3.53.4, for the element $y$ in the place of $t$. The polynomial $P$ is not constant. Otherwise $\theta' + c$ is a root in $F^h$ of $X^p - X - P$ with $P \in K_0$, the extension $h(K_0)(\theta' + c)/h(K_0)$ is algebraic and immediate, and (M1) of Section 3.55 gives $\theta' + c \in h(K_0) \subseteq h(E_y)$. But $c \in E_y$, and $\theta' \notin h(E_y)$ by the proof of part 1. $\square$

**Proposition 11.34.6 (a representative of degree below $p$).** Let $K$ be a T5 field with $m = 2$, and let $F = K(\theta)$ be in case 3 of Proposition 3.50.12. Let $y \in K$ and let $f'$ be a representative with the generator $\theta'$. Assume that $y$ and $f'$ are algebraically independent over $K_0$, and that $d = [K : K_0(y, f')] < p$. Let $K'' = K_0(y, \theta')$.

1. $K''$ is a T5 field of $F$, $[K'' : K_0(y, f')] = p$ and $[F : K''] = d$.
2. $F \subseteq K''^h$, that is, $F$ embeds in $K''^h$ over $K''$ and respects the valuations.
3. If M($K''$) holds, for example given T5-M(2), then M($F$) holds and $F$ has a full good ring of corank $2$.
4. If $d = 1$, then $F = K''$ and $F$ has a full good ring of corank $2$ with no hypothesis. For $p = 2$ this is the only case.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 3 is conditional on M($K''$). It uses Lemma 3.45.8 and Lemma 11.31.3, with the cited input [Ful93, Section 2.6]. Parts 1, 2 and 4 need no property M.

*Proof.* (1) The element $f'$ is transcendental over $K_0(y)$, so $X^p - X - f'$ is irreducible over $K_0(y)(f')$: it has the degree $1$ in $f'$ and content $1$, so the lemma of Gauss applies. So $[K'' : K_0(y, f')] = p$, and $\theta'$ is transcendental over $K_0(y)$. We have $K_0(y, f') \subseteq K'' \subseteq F$, and $[F : K_0(y, f')] = [F : K][K : K_0(y, f')] = pd$. So $[F : K''] = pd/p = d$. The field $K''$ has transcendence degree $4$ and lies in $F$, so it is a T5 field of $F$ (the Setting).

(2) $[F : K''] = d < p$, so Proposition 11.31.10, part 3, gives $[F^h : K''^h] = 1$, and part 2 gives $F \subseteq K''^h$.

(3) M($K''$) and Lemma 3.45.8 give M($F$). The group $\Gamma_F \cong \mathbb{Z}^2$ is finitely generated, so Lemma 11.31.3 with $A = k$ and $Z = \emptyset$ gives a full good ring of corank $2$ of $F$. T5-M(2) gives M($K''$), because $K''$ has the data $(x, y, \theta')$ of Target T5.

(4) If $d = 1$, then $K = K_0(y, f')$, and Corollary 11.34.4 applies. For $p = 2$, $d < p$ means $d = 1$. $\square$

The condition $d < p$ holds, for example, if $K = K_0(y, t)$ and $f' = P(t)/Q(t)$ with coprime $P, Q \in K_0(y)[T]$ of degree less than $p$ and $f' \notin K_0(y)$. Then $[K : K_0(y, f')] = \max(\deg P, \deg Q)$. This is the corank $2$ form of Corollary 3.53.14, where a polynomial representative of degree less than $p$ in $t$ passes the test of Section 3.53. The proof here is shorter, but it needs M($K''$).

**Proposition 11.34.7 (a dense generator).** Let $K$ be a T5 field with $m = 2$, and let $K = K_0(y, t)$ be a presentation such that $t$ lies in the closure of $K_0(y)$, that is, $\sup\nu(t - K_0(y)) = \infty$.

1. Let $F = K(\theta)$ with $\wp(\theta) = f$ be in case 3 of Proposition 3.50.12. Put $a = 0$ if $\partial f/\partial t \ne 0$ and $a = t$ otherwise, where $\partial/\partial t$ is the derivation of $K = K_0(y)(t)$ over $K_0(y)$. Let $f' = f + \wp(a)$ and $\theta' = \theta + a$, and let $K'' = K_0(y, \theta')$. Then $K''$ is a T5 field of $F$, $F = K''(t)$, $F/K''$ is separable, and $F \subseteq K''^h$. If M($K''$) holds, for example given T5-M(2), then M($F$) holds and $F$ has a full good ring of corank $2$. In fact M($F$) and the full good ring hold with no hypothesis (Corollary 9.60.11 and Example 9.60.12, part 1).
2. If $h(K_0(y))$ is algebraically maximal, then each finite separable immediate extension of $K$ lies in $K^h$. In particular $K$ has no Artin-Schreier defect step.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 1 uses Lemma 3.45.11, a known statement, and is conditional on M($K''$) for its last sentence. Corollary 9.60.11 removes this condition. That sentence uses Lemma 3.45.8 and Lemma 11.31.3, with the cited input [Ful93, Section 2.6]. Part 2 uses Lemma 3.55.2, a standard argument, and the fact (M2) of Section 3.55.

*Proof.* (1) We have $\partial f'/\partial t = \partial f/\partial t + \partial(a^p - a)/\partial t = \partial f/\partial t - \partial a/\partial t$. If $\partial f/\partial t \ne 0$ and $a = 0$, this is $\partial f/\partial t \ne 0$. Otherwise it is $-1$. So $\partial f'/\partial t \ne 0$, and $f' \notin K_0(y)$. The field $K_0(y)$ is algebraically closed in the purely transcendental extension $K_0(y)(t)$, so $f'$ is transcendental over $K_0(y)$, and so is $\theta'$. So $K'' = K_0(y, \theta')$ has transcendence degree $4$, and it is a T5 field of $F$ (the Setting). Write $f' = P(t)/Q(t)$ with $P, Q \in K_0(y)[T]$ and $Q(t) \ne 0$. Put $G(T) = P(T) - f'Q(T) \in K''[T]$, because $f' = \wp(\theta') \in K''$. Then $G(t) = 0$ and
$$G'(t) = P'(t) - f'Q'(t) = Q(t)\frac{P'(t)Q(t) - P(t)Q'(t)}{Q(t)^2} = Q(t)\frac{\partial f'}{\partial t} \ne 0.$$
So $G \ne 0$, $t$ is algebraic and separable over $K''$, and $F = K(\theta') = K_0(y, t, \theta') = K''(t)$ is finite and separable over $K''$. Choose $b_j \in K_0(y)$ with $\nu(t - b_j) \to \infty$. An element of $F = K''[t]$ is $\sum_ic_it^i$ with $c_i \in K''$, and $\sum_ic_ib_j^i \in K''$ tends to it. So $K''$ is dense in $F$. Lemma 3.45.11 gives $F \subseteq K''^h$. If M($K''$) holds, Lemma 3.45.8 gives M($F$), and Lemma 11.31.3 gives the full good ring, as in the proof of Proposition 11.34.6, part 3.

(2) Let $F$ be a finite separable immediate extension of $K$. Apply Lemma 3.55.2 with $\Omega_1 = F^h$, $B = K_0(y)$, $N = h(K)$ and $M = F^h$. Hypothesis 1: $N$ is henselian by Lemma 3.52.1, part 1. The compositum $FN$ is finite over $N$, so it is henselian (fact (b)), it contains $F$, and it lies in $F^h$. So $F^h = FN$ by Lemma 3.52.1, part 1, and $F^h/N$ is finite and separable, because $F/K$ is separable. Hypothesis 2: the closure of $B$ in the completion of $F^h$ is a field that contains $t$, so $B$ is dense in $K$, and $K$ is dense in $N$ by (M2). So $B$ is dense in $N$. Hypothesis 3: $K_B = h(K_0(y))$ is algebraically maximal, and $F^h/K_B$ is immediate, because $F/K_0$ is immediate. So $F^h = N = h(K)$, and $F \subseteq K^h$. A defect step has $\theta \notin K^h$, so it does not exist. $\square$

Part 2 shows that part 1 is not empty only if $h(K_0(y))$ is not algebraically maximal. Then $K_0(y)$ has an immediate algebraic extension inside its henselization that is not trivial, and the defect over $K$ comes, in this sense, from a defect over the field $K_0(y)$ of corank $1$. Part 1 also shows that the T5 field of $F$ that Theorem 11.31.12, part 2, (c), asks for need not be $K$: here $F \not\subseteq K^h$ and $F \subseteq K''^h$.

### Examples

In the next two examples $p = 2$, $k = \overline{\mathbb{F}}_2$, and $H$, $K_0 = k(u_1, u_2)$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $s_n$, $w$, $\vartheta = u_1^{-2}w$, $t_1 = \vartheta^2 + \vartheta$, $E = K_0(t_1)$ and $c'_N$ are as in Test 1 and Test 2 of Section 3.58. So $\nu(u_1) = 1$, $\nu(u_2) = \sqrt2$, $\nu(w) = s_1 = 2 - \sqrt2$, $\nu(\vartheta) = -\sqrt2$ and $\nu(t_1) = -2\sqrt2$. We choose $z \in u_1k[[u_1]] \subseteq H$ transcendental over $K_0(\vartheta)$, as in Proposition 3.58.13, part 1. Then $\nu(z) \ge 1$, and $z$ lies in the closure of $K_0$ in $H$.

**Example 11.34.8 (a decided defect step with $\lambda_1 = -2$).** Let $K = K_0(t_1, z)$, $f = t_1$ and $F = K(\vartheta)$, so $\wp(\vartheta) = \vartheta^2 + \vartheta = f$ in characteristic $2$.

1. $(u_1, u_2, t_1, z)$ are data of Target T5 for $K$, with $\lambda_1 = -2$ and $\lambda_2 = \infty$.
2. $\nu(\vartheta - b) < -1$ for each $b \in h_H(K)$. So $\vartheta \notin K^h$, and $F/K$ is in case 3 (defect) of Proposition 3.50.12, with $[F : K] = 2$.
3. $F = K_0(\vartheta, z) = k(u_1, u_2, w, z)$, and $S = k[u_1, u_2, w, z]_{(u_1, u_2, w, z)}$ is a full good ring of corank $2$ of $F$. So part 2 of Problem 11.31.13 holds for this step, with no hypothesis.
4. In Theorem 11.34.3, take $R = k[u_1, u_2, \tilde t_1, z]_{(u_1, u_2, \tilde t_1, z)}$ with $\tilde t_1 = u_1^4t_1$, $a = 0$ and $\mu = u_1^2$. Then $g = \tilde t_1 = w^2 + u_1^2w$, $\nu(g) = 4 - 2\sqrt2 > 0$, $\eta = w$, and the chart $R[\eta]$ is $S$.
5. M($F$) holds, and the valuation of $F/k$ has local uniformization.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1 and 2 rest on Proposition 3.58.12 and Lemma 9.20.2, results of this project with their cited input. Parts 3 and 4 are elementary. Part 5 rests on Corollary 3.58.14 and Proposition 3.58.12, part 1, results of this project. The values in parts 2 and 4, the identity of part 4 and the values $\nu(t_1 - d_N) = 2(s_{N+1} - 2)$ for $N \le 4$ were checked by a computer with sympy.

*Proof.* (1) $t_1$ is transcendental over $K_0$, $E/K_0$ is immediate, and $\lambda_1 = -2$ by Lemma 9.20.2, part 3. The element $z$ is transcendental over $K_0(\vartheta) \supseteq E$, and $K \subseteq H$ is immediate over $E$. The field $H$ is henselian of rank one, so $K$ has rank one. So these are data of Target T5. The element $z$ lies in the closure of $K_0 \subseteq E$, so $\lambda_2 = \sup\nu(z - E) = \infty$.

(2) By Proposition 3.58.12, part 3, $\nu(\vartheta - c) < -1$ for each $c \in E$. The field $E$ is dense in $K = E(z)$, because $z$ is a limit of elements of $K_0$, and $K$ is dense in $h_H(K)$ by (M2) of Section 3.55. So $E$ is dense in $h_H(K)$. Let $b \in h_H(K)$, and choose $c \in E$ with $\nu(b - c) > -1$. If $\nu(\vartheta - b) \ge -1$, then $\nu(\vartheta - c) \ge \min(\nu(\vartheta - b), \nu(b - c)) \ge -1$, which is false. So $\nu(\vartheta - b) < -1$. In particular $\vartheta \notin h_H(K)$, which is a henselization of $K$ (Lemma 3.52.1), and $\vartheta \notin K$. So $X^2 + X + t_1$ has no root in $K$, and the step is not split. The field $F$ lies in $H$, so it is immediate over $K$, and the step is not ramified. So it is in case 3.

(3) $t_1 \in K_0(\vartheta)$, so $F = K_0(t_1, z, \vartheta) = K_0(\vartheta, z)$, and $K_0(\vartheta) = K_0(w)$. The values $1$ and $\sqrt2$ of $u_1$ and $u_2$ are a basis of $\Gamma_0 = \Gamma_F$, and $\nu(w) = 2 - \sqrt2 > 0$ and $\nu(z) \ge 1$. So Lemma 11.34.1 applies with $y = (w, z)$ and $N = 0$, and gives $S$.

(4) $u_1^4t_1 = u_1^4\vartheta^2 + u_1^4\vartheta = w^2 + u_1^2w$. The two terms have the values $2(2 - \sqrt2) \approx 1.17$ and $2 + 2 - \sqrt2 \approx 2.59$, so $\nu(\tilde t_1) = 4 - 2\sqrt2$. The elements $u_1, u_2, \tilde t_1, z$ generate $K$, so $R$ is a full good ring of $K$ by Lemma 11.34.1. Here $f' = f = t_1$, $g = \mu^2f = \tilde t_1$, and $(u_1, u_2, z, g)$ is a regular system of parameters of $R$. Theorem 11.34.3 gives $\eta = u_1^2\vartheta = w$, and $R[w] = S$, because $\tilde t_1 \in k[u_1, w]$.

(5) M($K_0$) holds (proof of Proposition 3.58.12, part 1). The element $\vartheta$ is a limit of the pCs $(c'_N)$ in $K_0$ of transcendental type (Proposition 3.58.12, part 1). The truncations $z_j \in k[u_1]$ of $z$ have $\nu(z - z_j) \ge j$, and $z \ne z_j$. As in the proof of Proposition 3.58.13, part 3, a subsequence is a pCs in $K_0(\vartheta)$ with the limit $z$. Let $G \in K_0(\vartheta)[X]$ be nonzero. Then $G(z) \ne 0$, because $z$ is transcendental over $K_0(\vartheta)$, and $\nu(G(z_j)) = \nu(G(z))$ for large $j$. So the pCs is of transcendental type over $K_0(\vartheta)$. Corollary 3.58.14 with $E = K_0$, the elements $\vartheta$ and $z$, gives M($K_0(\vartheta, z)$) = M($F$) and local uniformization. $\square$

The example is a case of Corollary 11.34.4 with $y = z$ and $f' = t_1$, and of Proposition 11.34.5 with the presentation $K = K_0(t_1, z)$, $y = t_1$ and $f' = t_1 \in K_0(y)$. There $F_1 = K_0(\vartheta)$ is rational, and M($F_1$) holds by Corollary 3.58.14, part 1, with $E = K_0$ and the element $\vartheta$. The defect step $E^h(\vartheta)/E^h$ of Proposition 3.58.12, part 3, survives the base change from $E$ to $K = E(z)$, because $z$ is a limit of elements of $K_0$. The pair is not in the complete case over $K_0$, because $\nu(\vartheta - K_0)$ has the supremum $-1$ (Lemma 9.20.2, part 2). We do not know if $F$ lies in the completion of another subfield on which $\nu$ is an Abhyankar valuation, so we do not know if [KK09, Theorem 1.5] applies. So the statement of part 5 rests on Corollary 3.58.14, a claim of this project. The full good ring of part 3 needs no claim.

**Example 11.34.9 (the field of Test 2 has no defect step).** Let $t_2 = \vartheta + z$ and $K_T = K_0(t_1, t_2)$, the field of Test 2 with this $z$. Its data $(u_1, u_2, t_1, t_2)$ have $\lambda_1 = -2$ and $\lambda_2 = -1$ (Example 9.1.8, part 2). Then $K_T$ has no Artin-Schreier defect step. So part 2 of Problem 11.31.13 is empty for $K_T$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Corollary 9.31.7 and on Section 9.30, through the proof of Corollary 9.31.8, part 1. The project's referees checked those results, and they have had no outside reading.

*Proof.* We apply Proposition 11.34.7, part 2, with the presentation $y = t_2$ and $t = t_1$. By Proposition 3.58.13, part 2, $K_T = K_0(t_2, t_1)$ and $t_1$ is transcendental over $K_0(t_2)$. By part 3 there, $t_1 = t_2^2 + t_2 + \zeta$ with $\zeta = z^2 + z$, and $t_1$ lies in the closure of $K_0(t_2)$. By Proposition 3.58.12, part 2, $\nu(t_2 - c'_N) = s_{N+1} - 2 = \gamma_N$ for each $N$, and $t_2 \in H$, so $t_2$ satisfies part 1 of Definition 9.20.1 in the place of $\vartheta^\circ$. The proof of Corollary 9.31.8, part 1, shows that $h(K_0(\vartheta^\circ))$ is isomorphic as a valued field to $L = h(k(u_1, u_2, w))$, and $L$ is algebraically maximal by Corollary 9.31.7. So $h(K_0(t_2))$ is algebraically maximal, and Proposition 11.34.7, part 2, applies. $\square$

The two examples have the same $\lambda_1 = -2$, and they differ in $\lambda_2$. In Example 11.34.8 the second generator $z$ is dense over $K_0$, and the defect step of $E$ survives. In Example 11.34.9 the generator $\vartheta$ of that defect step is $t_2 + z$, and $\wp(z) = \zeta$ has a positive value, so the step of $E$ splits over $K_T$. Let $z \in H$ be transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$ but outside the closure of $K_0$. Then $F = K_0(\vartheta, z)$ still has the full good ring of Lemma 11.34.1. But the proof of part 2 fails, because $E$ need not be dense in $K_0(t_1, z)$, and we do not know if $F/K_0(t_1, z)$ is a defect step. We also do not know if M($F$) holds.

### The smallest open statement

**Problem 11.34.10 (a defect step with no special representative).** Let $K$ be a T5 field with $m = 2$, and let $F = K(\theta)$ with $\wp(\theta) = f$ be in case 3 of Proposition 3.50.12. Assume these conditions.

- (i) For no $y \in K$ and no representative $f'$ such that $y, f'$ are algebraically independent over $K_0$ is $[K : K_0(y, f')] < p$. For $p = 2$: $K \ne K_0(y, f')$ for all $y$ and $f'$.
- (ii) No presentation $K = K_0(y, t)$ has $t$ in the closure of $K_0(y)$.
- (iii) For no presentation $K = K_0(y, t)$ does the class $f + \wp(K)$ meet $K_0(y)$.
- (iv) No full good ring $R$ of $K$ and no $a$ and $\mu$ satisfy the hypothesis of Theorem 11.34.3.

Show that $F$ has a full good ring of corank $2$. By Lemma 11.34.2, with no hypothesis, it is enough to find a T5 field $K''$ of $F$ and a full good ring $R''$ of $K''$ with $\tau$ and $g$ as in that lemma.

Status: open. This statement is not in Lean.

Part 2 of Problem 11.31.13 holds for each step that fails (iv), with no hypothesis, by Theorem 11.34.3. Given T5-M(2), it holds for each step that fails (i) or (ii), by Propositions 11.34.6 and 11.34.7. If it fails (i) with $K = K_0(y, f')$, no hypothesis is needed (Corollary 11.34.4). It holds for each step that fails (iii) if the step of corank $1$ of Proposition 11.34.5 keeps M. So, given T5-M(2) and a positive answer to Problem 3.50.20 in the form "M goes up along each Artin-Schreier defect step of corank $1$", part 2 of Problem 11.31.13 is Problem 11.34.10. We do not know a step that satisfies (i) to (iv), and we do not know if such a step exists. For $s = 1$ the analog of condition (iv) together with condition (AF) is the open Problem 3.53.20.

### Exercises

1. Check the identity $\eta^p - \mu^{p-1}\eta = \mu^p(f + \wp(a))$ of Theorem 11.34.3, part 1, for $p = 3$, with $\eta = \mu(\theta + a)$ and $\theta^3 - \theta = f$. Hint: $(\theta + a)^3 = \theta^3 + a^3$ in characteristic $3$.
2. In Theorem 11.34.3, assume only that $X^p - X - f$ has no root in $K$, that $\nu(\eta) > 0$ and that $\mu \in \mathfrak{m}_R$, not that the step is a defect step. Show that parts 2 and 3 still hold, with $\Lambda_S = \Lambda_R$, but that $S$ need not be full if the step is ramified. Hint: the proof of parts 2 and 3 uses only these facts, and $\Gamma_F \ne \Gamma_K$ in case 2.
3. In Proposition 11.34.6, let $K = K_0(y, t)$ and $f' = t^2 + yt$ with $p \ge 3$. Show that $[K : K_0(y, f')] = 2$ and $[F : K''] = 2$ if $F/K$ is a defect step with this representative. Hint: $T^2 + yT - f'$ is irreducible over $K_0(y, f')$, because it has the degree $1$ in $f'$.
4. In Example 11.34.8, show that $\nu(u_1^4t_1) = 4 - 2\sqrt2$ and that $u_1^4t_1 \in (w)$ in $S$. Find the factor. Hint: $u_1^4t_1 = w(w + u_1^2)$.
5. Prove the claim after Proposition 11.34.6: if $f' = P(t)/Q(t)$ with coprime $P, Q \in K_0(y)[T]$ and $f' \notin K_0(y)$, then $[K_0(y, t) : K_0(y, f')] = \max(\deg P, \deg Q)$. Hint: $t$ is a root of $P(T) - f'Q(T)$, which is irreducible over $K_0(y)[f']$ by the lemma of Gauss.

### What this section does not prove

- It does not prove part 2 of Problem 11.31.13 in general. It proves it for the steps with a representative of one of the forms of Corollary 11.34.4, Propositions 11.34.5, 11.34.6 and 11.34.7 and Theorem 11.34.3. Propositions 11.34.5, 11.34.6 and 11.34.7 need M of another field, M($F_1$) or M($K''$). Theorem 11.34.3 gives a full good ring of $F$ only if the good ring $R$ of $K$ in its hypothesis is full. Problem 11.34.10 is open.
- It does not prove GR(2) (Problem 11.31.13, part 1), and it does not prove that part 2 gives part 1.
- It does not prove T5-M(2). Propositions 11.34.6 and 11.34.7, part 1, use M of one T5 field $K''$, which is a case of T5-M(2).
- It does not prove that M goes up along an Artin-Schreier defect step of corank $1$. Proposition 11.34.5 uses that statement for one step, and it holds by Section 3.53 only for the representatives that pass the test there.
- It does not use the fibration of Theorem 11.29.8. That fibration is a tool for corank $1$, and we do not know its form for $s = 2$.
- It does not give a new pair with local uniformization that rests on no claim. In Example 11.34.8 local uniformization rests on Corollary 3.58.14, a claim of this project. The full good ring of that example rests on no claim.
- It does not treat the immediate purely inseparable steps over a T5 field, the other open step of degree $p$ of Section 11.31.

### Status

- Lemmas 11.34.1 and 11.34.2, Theorem 11.34.3, Corollary 11.34.4, Propositions 11.34.5, 11.34.6 and 11.34.7 and Examples 11.34.8 and 11.34.9 are results of this project, not in a journal. No outside referee has read these proofs.
- Lemma 11.34.1, Theorem 11.34.3, Corollary 11.34.4 and parts 3 and 4 of Example 11.34.8 are elementary and need no property M and no Target T5. Lemma 11.34.2 needs no property M either. It rests on Lemmas 11.25.1, 11.25.2 and 3.45.7, with the cited input [Stacks] and [EGA4], and it uses that $F/K''$ is finite.
- Proposition 11.34.5, part 3, is conditional on M($F_1$), a statement of corank $1$. Part 4 gives it by Corollaries 3.53.13 and 3.53.14, results of this project, for the representatives that pass the test of Section 3.53. Corollary 3.53.13 has cited input through Proposition 3.50.7 and Theorem 3.47.2. Propositions 11.34.6, part 3, and 11.34.7, part 1, are conditional on M($K''$), which follows from T5-M(2). They pass from M($F$) to a full good ring by Lemma 11.31.3, with the cited input [Ful93, Section 2.6]. T5-M(2) is open in the cell 4 of Chapter 9.
- Example 11.34.8, part 5, rests on Corollary 3.58.14. Example 11.34.9 rests on Corollary 9.31.7 and Section 9.30, through the proof of Corollary 9.31.8, part 1. The project's referees checked those results, and they have had no outside reading.
- Problem 11.34.10 is open, and Problem 11.31.13 stays open.
- The identity of Theorem 11.34.3, part 1, and the reduction of $Y^p - \mu^{p-1}Y - g$ modulo $(\mu, g)$ for $p \in \{2, 3, 5, 7\}$, the identity $u_1^4t_1 = w^2 + u_1^2w$, the values $\lambda^n = A_n + B_n\sqrt2$ for $n \le 7$, $\nu(\tau_n) = s_n$, $\nu(w)$, $\nu(\vartheta)$, $\nu(t_1)$ and $\nu(u_1^4t_1)$, the values $\nu(t_1 - d_N) = 2(s_{N+1} - 2)$ for $N \le 4$ on truncated Hahn series, and the identity $G'(t) = Q(t)\,\partial f'/\partial t$ of Proposition 11.34.7 for three sample pairs $P, Q$ were checked by a computer with sympy. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. Good rings of corank $1$ are `Singularity.IsGoodRing`, M is `Singularity.HasPropertyM`, the data of Target T5 are `Singularity.T5Data`, and the step from M to local uniformization is `Singularity.hasLocalUniformization_of_hasPropertyM`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: regular local rings and the lemma of Gauss, in Lemma 11.34.1, Theorem 11.34.3 and Proposition 11.34.6.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: through Lemma 11.25.2, in Lemma 11.34.2.
- [Stacks] The Stacks project. Used: henselian local rings and the lifting of simple roots, in Lemma 11.34.2.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Section 2.6, through Lemma 11.31.3, in Proposition 11.34.5, part 3, Proposition 11.34.6, part 3, and Proposition 11.34.7, part 1.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through the facts (a), (b) and (f) of Section 3.45, the henselization and Hensel's lemma. Mentioned: fields of Hahn series, in Examples 11.34.8 and 11.34.9.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Advances in Mathematics 221 (2009). Mentioned: Theorem 1.5, the complete case, in the introduction and in Example 11.34.8.
