---
title: The steps over the fields of Corollary 6.10.17
nodes: []
sources: [Kuh-book, KK05, CP19, CJS20, Gir83, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The steps over the fields of Corollary 6.10.17

Problem 11.9.5 asks for Target T7 in the wild part of the cell 4. Its smallest open form is HR($F$), or equivalently M($F$) (Proposition 3.50.7), for one field $F$ of the Setting with $m = 3$, $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F \le 2$ and $d(F) = 4$. Example 11.9.11 gives a concrete pair where the step looked open: the field $F = k(x_1, x_2, x_3, t)$ of Corollary 6.10.17, with $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$, and a general element $a \in F \setminus F^p$. This section studies the steps $F' = F(a^{1/p})$ over this field and over a class of fields that contains it.

The first result is that the step of Example 11.9.11 is not open, given the claims of Chapters 3 and 6. Section 6.19 computes all distances of the base field of rational rank one, and they are rational (Corollary 6.19.21). So no element of the completion $\hat F$ has a tie (Corollary 6.19.24, part 1), and the spectator lemma of Section 6.16 makes the completion of each step a rational complete field. Then Theorem 6.11.8 gives HR($F'$), and Theorem 7.1.3, part 3, gives M($F'$) and local uniformization. Corollary 6.19.24, part 4, already contains this argument. Example 11.9.11 did not use it. Theorem 11.27.3 states the result for a class $\mathcal{W}$ of fields that is defined by the completion (Definition 11.27.1), and Corollary 11.27.4 states it for the pair of Example 11.9.11. This part is an assembly of earlier claims. It adds no new step.

The second part asks how far the method goes. The class $\mathcal{W}$ is closed under the steps whose element is a monomial in the spectator coordinates, and under the steps by $x_1^{1/p}$ (Proposition 11.27.7, Lemma 11.27.8). So for a sequence $c$ with a hypothesis (G$\infty$) that is stronger than (G), each field of the towers $F(x_1^{1/p^{e_1}}, \dots, x_m^{1/p^{e_m}})$ is in $\mathcal{W}$, and Target T7 and T7$^{\mathrm{M}}$ hold at each of them, for each element $a$, given the same claims (Corollary 11.27.10). The hypothesis (G$\infty$) holds for some sequence over each algebraically closed field (Lemma 11.27.9).

The third part finds the obstruction. The step by $t^{1/p}$ gives the field $F_1 = F(t^{1/p})$. Its completion is a field with spectator coordinates over the base $L_0$, the closure of $k(x_1, t^{1/p})$. The base $L_0$ is a rational complete field of rational rank one, and the step needs no hypothesis (Proposition 11.27.12). But in its natural coordinates $(t^{1/p}, x_1)$ the field $L_0$ is not a base field of the kind of Section 6.10, because the sequence does not satisfy (G). We do not know if other coordinates make it one. We describe $L_0$ as the kernel of a derivation (Proposition 11.27.11), and we do not know if its distances are rational. This is Problem 11.27.13, the new smallest open statement. A positive answer gives Target T7 and T7$^{\mathrm{M}}$ at $F_1$ for each $m \ge 2$, given the claims. For $m = 2$ this is not new (see below).

We are honest about the value of these results. They do not prove (UP$_3$), T3($3$) or Problem 11.9.5. They prove Target T7 for one class of pairs, given the claims of Chapters 3 and 6 that the proofs name. Each of these claims has a written proof that no outside referee has read. The fields of $\mathcal{W}$ with the rational rank $m$ have the transcendence degree $m + 1$. For $m = 2$ they have the transcendence degree 3 and lie in the cell 1 (Lemma 11.8.1, part 2). There Theorem 3.48.7, through [CP19] and [CJS20], gives M, and with it HR and local uniformization, for each field of the Setting (Remark 7.1.4, part 1). So for $m = 2$ the results of this section give nothing new. For $m \ge 3$ we know no result in the literature that gives local uniformization for these pairs. The results of [CP19] and [CJS20] are in dimension at most 3. The pairs are not Abhyankar pairs, so [KK05] does not apply. The theorem of [Tem13] gives local uniformization only after a finite purely inseparable extension of the function field, and not for the pair itself. So for $m \ge 3$ the section gives new cases of local uniformization given the claims, but its main content is a test of the method of Chapters 6 and 7 on concrete steps. Section 7.12 gives a conditional route to (UP$_m$) for each $m$ (Theorem 7.12.7), under the hypotheses H1, H2, H3 and H5 stated there, and under these hypotheses Corollary 7.1.5 gives T3($3$), with the status of Theorem 7.4.19, and with it Target T7$^{\mathrm{rc}}$ in the whole wild part of the cell 4 (Theorem 11.9.3, part 2). The results of this section do not use H1 to H5. They use the smaller input of Sections 6.16 and 6.19, and they hold only for the class $\mathcal{W}$.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the Setting of Definition 7.1.1 and the notation HR, M, $d(F)$ there. For a valued field $(L, \nu)$ of characteristic $p$ with real values and $g \in L$ we write
$$d_L(g) = \operatorname{dist}(g, L^p) = \sup_{h \in L}\nu(g - h^p),$$
and $D(L) = \{d_L(g) : g \in L \setminus L^p\}$, the set of the distances of $L$. In Chapter 11 the number $\delta(a)$ of Definition 11.3.2 is $d_E(a)$ for the field $E$ of the step. We do not use the letter $s$ for the invariant of Chapter 11: all pairs of this section have $s = 1$ in the sense of Lemma 11.8.1, part 1.

As in Section 6.10, $H = k((x^{\mathbb{Q}}))$ with the valuation $\nu$ and $\nu(x) = 1$, and $\omega(a) = \sum_{l \ge 1}a_lx^{-1/p^l}$ for a sequence $a$ in $k$. For a sequence $c$ with hypothesis (G) (Definition 6.10.9) we put $t = \omega(c)$, and we let $\mathbb{F}_c$ be the closure of $k(x, t)$ in $H$. This is the field $\mathbb{F}_0$ of the subsection of Section 6.19 on the base field, with the derivations $\bar D_t$ and $\bar D_x$ of Lemma 6.19.16. When we use another element $X \in H$ with $\nu(X) > 0$ in the place of $x$, we write $\nu_X = \nu/\nu(X)$, so that $\nu_X(X) = 1$, and $\omega_X(a) = \sum_la_lX^{-1/p^l}$. For a sequence $c = (c_1, c_2, \dots)$ we write $\sigma c = (c_2, c_3, \dots)$ for the shifted sequence and $c^{1/p} = (c_1^{1/p}, c_2^{1/p}, \dots)$.

For the fields with spectator coordinates we use Section 6.16: a base field $\mathbb{F}_0$, weights $w$ that are independent modulo $\Gamma_0 \otimes \mathbb{Q}$, the field $\mathbb{F}_0\langle y\rangle$, the coefficients $c_a$, the numbers $e_a$, the set $\mathcal{S}$ and the ties (Definitions 6.16.2 and 6.16.9). (UP) for a field $\mathbb{F}_0$ means $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$. By Remark 6.11.14, part 2, (UP) holds for each rational complete field of rational rank one of the analytic regime, with the status that the remark names. We call this fact (UP$_1$).

### The class $\mathcal{W}$

**Definition 11.27.1 (the class $\mathcal{W}$).** Let $m \ge 2$. A valued field $(L, \nu)$ is *in the class $\mathcal{W}$* if it is in the Setting with the rational rank $m$, and if there are these data:

- a rational complete field $\mathbb{F}_0$ of rational rank one of the analytic regime, with the value group $\Gamma_0$, such that $D(\mathbb{F}_0) \subseteq \Gamma_0 \otimes \mathbb{Q}$;
- a set $J$ with $m - 1$ elements and weights $w \in \mathbb{R}^J$ that are independent modulo $\Gamma_0 \otimes \mathbb{Q}$;
- an isomorphism of fields $\sigma \colon \hat L \to \mathbb{F}_0\langle y\rangle$ over $k$ and a real number $\lambda > 0$ with $\nu' \circ \sigma = \lambda\nu$, where $\nu'$ is the valuation of $\mathbb{F}_0\langle y\rangle$.

We call $\mathbb{F}_0$ a *base* of $L$.

This statement is not in Lean.

Status: a definition of this section.

By Proposition 6.16.4, parts 1 and 3, the field $\mathbb{F}_0\langle y\rangle$ is a rational complete field of rational rank $m$ of the analytic regime. So $d(L) = m + 1$ for each $L$ in $\mathcal{W}$. By Proposition 6.16.4, part 5, $\dim_{\mathbb{F}_p}\Gamma_L/p\Gamma_L = \dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 + m - 1$. The value group $\Gamma_0$ has rational rank one and is not $0$, so $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 \le 1$. So $L$ is wild if and only if $\Gamma_0 = p\Gamma_0$. For $m = 3$ the wild pairs of $\mathcal{W}$ lie in the wild part of the cell 4 with $n = 4$, by Lemma 11.8.1, part 3. For $m = 2$ the pairs of $\mathcal{W}$ lie in the cell 1 (Lemma 11.8.1, part 2), where M and local uniformization are known (Remark 7.1.4, part 1). If $\Gamma_0 = p\Gamma_0$, then $\Gamma_0$ and $\Gamma_L$ are not finitely generated.

**Lemma 11.27.2 (the fields of Corollary 6.10.17 are in $\mathcal{W}$).** Let $m \ge 2$, let $1, \gamma_2, \dots, \gamma_m$ be linearly independent over $\mathbb{Q}$, let $c$ satisfy (G), and let $F = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17. Then $F$ is in $\mathcal{W}$, with a base isomorphic to $\mathbb{F}_c$, the weights $(\gamma_2, \dots, \gamma_m)$ and $\lambda = 1$. The pair is wild, and $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = m - 1$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is an assembly of Corollary 6.10.17, Remark 6.16.5 and Corollary 6.19.21, with their status.

*Proof.* By Corollary 6.10.17, $F$ is in the Setting with the rational rank $m$, $\Gamma_F = \mathbb{Z}[1/p] \oplus \bigoplus_{i \ge 2}\mathbb{Z}\gamma_i$ and $d(F) = m + 1$. By Remark 6.16.5, the closure $\hat F$ of $F$ in $H_G$ is $\mathbb{F}_1\langle x_2, \dots, x_m\rangle$ with the weights $(\gamma_2, \dots, \gamma_m)$, where $\mathbb{F}_1$ is the closure of $k(x_1, t)$ in $H_G$. The field $\hat F$ is a completion of $F$, so we take for $\sigma$ the identity and $\lambda = 1$. The proof of Remark 6.16.5 identifies the elements of $H_G$ with support in $\mathbb{Q}$ with $H$, by $y^\gamma \mapsto x^\gamma$, as a valued field over $k$. This map sends $x_1$ to $x$ and $t$ to $\omega(c)$, so it maps $\mathbb{F}_1$ onto $\mathbb{F}_c$. So $\mathbb{F}_1$ is a rational complete field of rational rank one of the analytic regime with the value group $\mathbb{Z}[1/p]$ (Remark 6.16.5), and $D(\mathbb{F}_1) = D(\mathbb{F}_c) = \mathbb{Z}[1/p] \subseteq \mathbb{Q}$ by Corollary 6.19.21, part 1. The weights are independent modulo $\mathbb{Q}$, because $1, \gamma_2, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$. The group $\mathbb{Z}[1/p]$ is $p$-divisible, so $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = m - 1 < m$. $\square$

### One step over the class

**Theorem 11.27.3 (one step over $\mathcal{W}$).** Let $(L, \nu)$ be in $\mathcal{W}$ with the rational rank $m \ge 2$, let $a \in L \setminus L^p$, let $L' = L(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $L'$.

1. HR($L$) and M($L$) hold, $L$ has a good ring, and $\nu$ has local uniformization on $L$.
2. $(L', w)$ is in the Setting with the rational rank $m$, $d(L') = m + 1$, and $\dim_{\mathbb{F}_p}\Gamma_{L'}/p\Gamma_{L'} = \dim_{\mathbb{F}_p}\Gamma_L/p\Gamma_L$. The completion of $L'$ is $\hat L(\theta)$.
3. $\hat L(\theta)$ is a rational complete field of rational rank $m$.
4. HR($L'$) and M($L'$) hold, $L'$ has a good ring, and $w$ has local uniformization on $L'$.

So Target T7 and Target T7$^{\mathrm{M}}$ hold for each pair of $\mathcal{W}$ and each step: the hypothesis holds, and the conclusion holds. The theorem is conditional on the claims of Chapters 3 and 6 that its Status names: (UP$_1$), Theorems 6.11.8 and 6.16.10, Proposition 3.50.7 and, for the wild pairs, Theorem 3.47.2 in case (a).

This statement is not in Lean. The general statement of Target T7 is `Singularity.LocalUniformizationPthRootStep p n`, and its form for M is `Singularity.PropertyMPthRootStep p m`, which Lean proves (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`).

Status: result of this project, not in a journal. No outside referee has read this proof. It is an assembly, and it is conditional on these claims of the handbook, each a claim with a written proof that no outside referee has read. Parts 1 and 4 rest on Theorem 6.11.8, part 1, and on Theorem 7.1.3, part 3, that is, Proposition 3.50.7 with Lemma 3.45.6. When $L$ is wild, $\Gamma_L$ and $\Gamma_{L'}$ are not finitely generated, so Proposition 3.50.7 uses Theorem 3.47.2 in case (a), which has no literature support known to the project. Parts 1 and 3 use Proposition 6.16.4, parts 1 and 3. Part 3 rests on Theorem 6.16.10, with the status that it names (Proposition 6.16.6, Corollary 6.15.5 and Proposition 6.11.11, part 3), on Remark 6.16.11, part 5, and on (UP$_1$). (UP$_1$) is Remark 6.11.14, part 2: Theorem 3.48.7, which depends on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4], then Proposition 3.50.7 and Theorem 6.11.10, part 3. Remark 6.11.14 had no check by a second person, and whether its part 2 passes through Theorem 3.47.2 in case (a) for a value group such as $\mathbb{Z}[1/p]$ was not checked (Status of Corollary 6.19.24). The second route to (UP$_1$) is Corollary 6.13.10, under the readings (G1) to (G4) of [Gir83]. The hypothesis $D(\mathbb{F}_0) \subseteq \Gamma_0 \otimes \mathbb{Q}$ is a part of Definition 11.27.1, so the theorem does not use Corollary 6.19.21. Corollary 6.19.21 enters only through Lemma 11.27.2, for the fields of Corollary 6.10.17. Local uniformization here is local uniformization of the valuation on the field $L$ or $L'$ itself (Lemma 3.45.6), and not only after a purely inseparable extension. For $m = 2$ the conclusions are known from Theorem 3.48.7 (Remark 7.1.4, part 1), and the theorem is new only for $m \ge 3$.

*Proof.* Let $\sigma \colon \hat L \to \mathbb{F} = \mathbb{F}_0\langle y\rangle$ and $\lambda$ be as in Definition 11.27.1.

(1) The field $\mathbb{F}$ is a rational complete field of rational rank $m$ (Proposition 6.16.4, part 1). The conditions of Definition 6.11.7 do not change under an isomorphism of fields over $k$ that multiplies the valuation by $\lambda > 0$: completeness, rank one, the residue field, linear independence over $\mathbb{Q}$ of values and density are kept. So $\hat L$ is a rational complete field of rational rank $m$. We have $d(L) = m + 1$, so Theorem 6.11.8, part 1, gives HR($L$). Theorem 7.1.3, part 3, gives M($L$) and local uniformization, and Proposition 3.50.7 gives a good ring.

(2) By Lemma 11.8.1, parts 1 and 4, $(L', w)$ is in the Setting with the same $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$. The field $\hat L(\theta)$ is a finite extension of the complete field $\hat L$ of rank one, so it is complete, and the valuation has exactly one extension to it (fact (F1) of Section 6.1). All norms on the finite dimensional $\hat L$-space $\hat L(\theta)$ are equivalent, so the subspace $\sum_{i < p}L\theta^i = L'$ is dense in $\sum_{i < p}\hat L\theta^i = \hat L(\theta)$. So $\hat L(\theta)$ is a completion of $L'$. It is a finite extension of $\hat L$, so its $p$-degree is the $p$-degree of $\hat L$ (Exercise 3 of Section 11.9), and $d(L') = d(L) = m + 1$.

(3) If $a \in \hat L^p$, then $\hat L(\theta) = \hat L$, and part 1 gives the claim. Let $a \notin \hat L^p$, and put $b = \sigma(a)$. Then $b \notin \mathbb{F}^p$. The base $\mathbb{F}_0$ satisfies (UP) by (UP$_1$). Since $D(\mathbb{F}_0) \subseteq \Gamma_0 \otimes \mathbb{Q}$, no element of $\mathbb{F}$ has a tie (Remark 6.16.11, part 5). So Theorem 6.16.10 gives $b \in \mathcal{S}(\mathbb{F})$: the field $\mathbb{F}(b^{1/p})$ is a rational complete field of rational rank $m$. The polynomials $T^p - a$ and $T^p - b$ are irreducible over $\hat L$ and $\mathbb{F}$, and $\sigma$ maps the first to the second. So $\sigma$ extends to an isomorphism of fields $\tilde\sigma \colon \hat L(\theta) \to \mathbb{F}(b^{1/p})$ with $\tilde\sigma(\theta) = b^{1/p}$. The map $\nu'' \circ \tilde\sigma$, where $\nu''$ is the valuation of $\mathbb{F}(b^{1/p})$, is a valuation of $\hat L(\theta)$ that extends $\lambda\nu$. The extension of $\lambda\nu$ to the purely inseparable extension $\hat L(\theta)$ is unique, so $\nu'' \circ \tilde\sigma = \lambda w$. As in part 1, $\hat L(\theta)$ is a rational complete field of rational rank $m$.

(4) By parts 2 and 3, Theorem 6.11.8, part 1, gives HR($L'$). Theorem 7.1.3, part 3, gives M($L'$) and local uniformization of $w$, and Proposition 3.50.7 gives a good ring. $\square$

The proof does not use the hypothesis of Target T7, local uniformization of $\nu$ on $L$. It proves the conclusion directly, as in the cells 2, 3 and 5 with $\Gamma \cong \mathbb{Z}$ (Section 11.9). The proof does not decide if the step is in case R or in case D. Theorem 6.16.10 treats both cases at the same time.

**Corollary 11.27.4 (the pair of Example 11.9.11).** Let $m \ge 2$, and let $F = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17. For $m = 3$ this is the pair of Example 11.9.11. Let $a \in F \setminus F^p$, and let $F' = F(a^{1/p})$ with the extension $w$ of $\nu$. Then HR($F'$) and M($F'$) hold, $F'$ has a good ring, and $w$ has local uniformization on $F'$. So Target T7 and Target T7$^{\mathrm{M}}$ hold for this pair and each step. This is conditional on the claims that Lemma 11.27.2 and Theorem 11.27.3 use. For $m \ge 3$ each step over $F$ that is in case D is a case of Problem 11.9.9, and the corollary gives the good ring that this problem asks for.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is conditional on the claims that the Status of Lemma 11.27.2 and of Theorem 11.27.3 names, including Corollary 6.19.21, (UP$_1$) and Theorem 3.47.2 in case (a). The same conclusion follows from Corollary 6.19.24, part 4, with $L = F'$, and Theorem 7.1.3, part 3. Example 11.9.11 did not use these results. For $m = 2$ the conclusion is known from Theorem 3.48.7 (Remark 7.1.4, part 1).

*Proof.* Lemma 11.27.2 and Theorem 11.27.3, part 4. $\square$

For $m = 3$ the pair lies in the wild part of the cell 4, and the corollary is a case of Problem 11.9.5 where the step is closed, given the claims. It does not prove Problem 11.9.5, and it does not prove Problem 11.9.9 in general. Problem 11.9.5 asks for each pair of the wild part, and by Theorem 7.1.3 it is a form of (UP$_3$). Theorem 7.14.1 proves (UP$_3$) and solves Problem 11.9.5 by another route, as a result of this project that no outside expert has read. The Lean form of (UP$_3$) is proved in Lean (tamnd/singularity-lean#1035), but the step from it to Problem 11.9.5 is not.

### Case D over the field and over its completion

The case of a step is defined with approximations in $E$ (Definition 11.3.2). The results of Section 6.16 compute distances in the completion. The next lemma connects them.

**Lemma 11.27.5 (approximation in the completion).** Let $(E, v)$ be a valued field of characteristic $p$ with real values, let $\hat E$ be its completion, and let $a \in E$.

1. $d_E(a) = d_{\hat E}(a)$, that is, $\sup_{h \in E}v(a - h^p) = \sup_{h \in \hat E}v(a - h^p)$.
2. If this number is finite, then it is attained by some $h \in E$ if and only if it is attained by some $h \in \hat E$.

So the step $E(a^{1/p})/E$ is in case D if and only if $d_{\hat E}(a)$ is infinite or is not attained in $\hat E$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is elementary.

*Proof.* Each $h \in E$ lies in $\hat E$, so $d_E(a) \le d_{\hat E}(a)$. Let $h \in \hat E$. If $a = h^p$, let $N$ be a real number, and choose $h' \in E$ with $pv(h - h') > N$. Then $v(a - h'^p) = v((h - h')^p) > N$. So $d_E(a) = \infty$. If $a \ne h^p$, put $\gamma = v(a - h^p)$, and choose $h' \in E$ with $pv(h - h') > \gamma$. Then
$$a - h'^p = (a - h^p) + (h - h')^p, \qquad v(a - h'^p) = \gamma.$$
So each finite value $v(a - h^p)$ with $h \in \hat E$ is a value $v(a - h'^p)$ with $h' \in E$. This gives part 1 and part 2. The last claim follows with Definition 11.3.2. $\square$

**Example 11.27.6 (a step of case D with no tie).** Let $p$ be odd, let $m \ge 2$, let $F$ be the field of Corollary 6.10.17, and let
$$a = x_1^2 + t^2x_2^p.$$
In $\hat F = \mathbb{F}_1\langle x_2, \dots, x_m\rangle$ the element $a$ has two coefficients that are not $0$: $c_0(a) = x_1^2$ and $c_{p\epsilon_2}(a) = t^2$, where $\epsilon_2$ is the index of $x_2$. Both indices lie in $p\mathbb{Z}^J$. By Example 6.19.23, part 3, with the exponents $(0, 2)$ and $(2, 0)$ of $(t, x_1)$,
$$e_0(a) = d_{\mathbb{F}_1}(x_1^2) = 3, \qquad e_{p\epsilon_2}(a) = d_{\mathbb{F}_1}(t^2) + p\gamma_2 = p\gamma_2 - \frac{1}{p}.$$
These numbers are not equal: equality gives $\gamma_2 = (3p + 1)/p^2 \in \mathbb{Q}$, which is false. So $a$ has no tie, and by Lemma 6.16.7, part 3, $d_{\hat F}(a) = \min(3, p\gamma_2 - 1/p)$. This number is finite, so $a \notin \hat F^p$.

The distance is not attained. Let $a^*$ be the index where the minimum is attained, and let $b \in \hat F$. By Proposition 6.16.3, parts 3 and 4,
$$\nu(a - b^p) \le \nu\bigl(c_{a^*}(a) - c_{a^*/p}(b)^p\bigr) + a^* \cdot w.$$
The coefficient $g = c_{a^*}(a)$ is $x_1^2$ or $t^2$, and $g \notin \mathbb{F}_1^p$, because $d_{\mathbb{F}_1}(g)$ is finite. By Corollary 6.19.21, part 2, no distance of $\mathbb{F}_1$ is attained, so $\nu(g - c_{a^*/p}(b)^p) < d_{\mathbb{F}_1}(g)$. So $\nu(a - b^p) < e_{a^*}(a) = d_{\hat F}(a)$. By Lemma 11.27.5 the step $F' = F(a^{1/p})$ is in case D. By Theorem 11.3.6, part 2, it is immediate, and $\Gamma_{F'} = \Gamma_F$. By Corollary 11.27.4, HR($F'$), M($F'$), a good ring and local uniformization hold for $F'$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Example 6.19.23 and Corollary 6.19.21 with their status. The numbers were checked by a computer (see the Status of this section).

The example is a step of defect: the extension is immediate of degree $p$, and the completion $\hat F$ is henselian, because it is complete of rank one. By Lemma 11.27.5 the step $\hat F(a^{1/p})/\hat F$ is in case D too, so it has the defect $p$ by Theorem 11.3.6, part 4. It is not a step where the approximation by a ramified element, as in Proposition 11.8.3, gives the good ring. The good ring comes from the completion. We do not know if $F'$ is again in $\mathcal{W}$. Proposition 11.27.7 does not apply to it, because $\hat F^p(a)$ is not $\hat F^p$ of an element of the base or of a monomial with an index outside $p\mathbb{Z}^J$ in an evident way.

### Steps that stay in the class

**Proposition 11.27.7 (steps that stay in $\mathcal{W}$).** Let $(L, \nu)$ be in $\mathcal{W}$ with the data $\mathbb{F}_0$, $J$, $w$, $\sigma$ and $\lambda$ of Definition 11.27.1, and put $\mathbb{F} = \mathbb{F}_0\langle y\rangle$. Let $a \in L \setminus L^p$, let $L' = L(a^{1/p})$, and put $b = \sigma(a)$.

1. If $a \in \hat L^p$, then $\hat L' = \hat L$, and $L'$ is in $\mathcal{W}$ with the same data.
2. (The monomial step.) Assume that $\mathbb{F}^p(b) = \mathbb{F}^p(gy^\alpha)$ for some $g \in \mathbb{F}_0^\times$ and some $\alpha \in \mathbb{Z}^J \setminus p\mathbb{Z}^J$. Then $L'$ is in $\mathcal{W}$ with the same base $\mathbb{F}_0$ and new weights $w'$. If $j \in J$ has $p \nmid \alpha_j$ and $u$ is an integer with $u\alpha_j \equiv 1$ modulo $p$, then $w'_i = w_i$ for $i \ne j$ and $pw'_j = u\nu(g) + w_j + \sum_{i \ne j}u\alpha_iw_i$.
3. (The base step.) Assume that $\mathbb{F}^p(b) = \mathbb{F}^p(s_0)$ for some $s_0 \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$. Put $L_0 = \mathbb{F}_0(s_0^{1/p})$. Then $L_0$ is a rational complete field of rational rank one of the analytic regime, $\Gamma_{L_0} \otimes \mathbb{Q} = \Gamma_0 \otimes \mathbb{Q}$, and $\hat L'$ is isomorphic to $L_0\langle y\rangle$ with the weights $w$, with the valuation multiplied by $\lambda$. If $D(L_0) \subseteq \Gamma_0 \otimes \mathbb{Q}$, then $L'$ is in $\mathcal{W}$ with the base $L_0$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 2 uses the proof of Proposition 6.16.6, part 2, and needs no (UP). Part 3 uses the proof of Proposition 6.16.6, part 1, and (UP$_1$), with their status.

*Proof.* By Theorem 11.27.3, part 2, $L'$ is in the Setting with the rational rank $m$, and $\hat L' = \hat L(\theta)$ with $\theta^p = a$. As in the proof of Theorem 11.27.3, part 3, $\sigma$ extends to an isomorphism $\hat L(\theta) \to \mathbb{F}(b^{1/p})$ that multiplies the valuation by $\lambda$. We use one fact on $p$-th roots. In an algebraic closure $\Omega$ of $\mathbb{F}$, the map $h \mapsto h^{1/p}$ is an isomorphism of fields from $\mathbb{F}^p(b)$ onto $\mathbb{F}(b^{1/p})$. So $\mathbb{F}^p(b) = \mathbb{F}^p(z)$ gives $\mathbb{F}(b^{1/p}) = \mathbb{F}(z^{1/p})$ in $\Omega$.

(1) $\theta \in \hat L$, so $\hat L(\theta) = \hat L$.

(2) Let $z$ be the element of the proof of Proposition 6.16.6, part 2, for $gy^\alpha$, with $n_i = u\alpha_i$. That proof shows $\mathbb{F}^p(z) = \mathbb{F}^p(gy^\alpha) = \mathbb{F}^p(b)$, and that $\mathbb{F}(z^{1/p})$ is isomorphic as a valued field over $\mathbb{F}_0$ to $\mathbb{F}_0\langle y'\rangle$, where $y'$ has the weights $w'$ of the claim, and $w'$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$. So $\hat L' \cong \mathbb{F}(b^{1/p}) = \mathbb{F}(z^{1/p}) \cong \mathbb{F}_0\langle y'\rangle$, and the composed isomorphism multiplies the valuation by $\lambda$. The base $\mathbb{F}_0$ and its distances do not change. So $L'$ is in $\mathcal{W}$.

(3) By (UP$_1$), $s_0 \in \mathcal{S}(\mathbb{F}_0)$. The proof of Proposition 6.16.6, part 1, shows that $L_0$ is a rational complete field of rational rank one of the analytic regime with $\Gamma_{L_0} \otimes \mathbb{Q} = \Gamma_0 \otimes \mathbb{Q}$, and that $\mathbb{F}(s_0^{1/p})$ is isomorphic as a valued field to $L_0\langle y\rangle$ with the weights $w$. By the fact above, $\mathbb{F}(b^{1/p}) = \mathbb{F}(s_0^{1/p})$. So $\hat L' \cong L_0\langle y\rangle$, and the isomorphism multiplies the valuation by $\lambda$. The weights $w$ are independent modulo $\Gamma_{L_0} \otimes \mathbb{Q} = \Gamma_0 \otimes \mathbb{Q}$. If $D(L_0) \subseteq \Gamma_0 \otimes \mathbb{Q}$, all conditions of Definition 11.27.1 hold for $L'$ with the base $L_0$. $\square$

So Theorem 11.27.3 applies again at $L'$ in parts 1 and 2, and in part 3 when the distances of $L_0$ are rational. This gives Target T7 two steps deep for these steps. The proposition does not cover the steps whose element has its least term $e_{a^*}$ at an index $a^* \in p\mathbb{Z}^J \setminus \{0\}$ with a coefficient that is not a $p$-th power times a coefficient of the base, as in Example 11.27.6. For such a step, Theorem 6.16.10 uses Corollary 6.16.8 and Corollary 6.15.5, and these give a rational coordinate system of $\mathbb{F}(b^{1/p})$ but no spectator structure. So we do not know if $L'$ is in $\mathcal{W}$.

### The shift and the towers

The base field $\mathbb{F}_c$ of Section 6.19 has a simple behaviour under the root of $x$. We write $X = x^{1/p}$ in $H$. Then $H = k((X^{\mathbb{Q}}))$, and $\nu_X = p\nu$.

**Lemma 11.27.8 (the shift).** Let $c$ be a sequence in $k$ such that $c$ and $\sigma c$ satisfy (G).

1. $t = c_1X^{-1} + t'$ with $t' = \sum_{j \ge 1}c_{j+1}X^{-1/p^j} = \omega_X(\sigma c)$.
2. $\mathbb{F}_c(X)$ is the closure of $k(X, t)$ in $H$. With the valuation $\nu_X$ it is the field $\mathbb{F}_{\sigma c}$ in the variable $X$. So $D(\mathbb{F}_c(X)) = \mathbb{Z}[1/p] \subseteq \mathbb{Q}$, and no distance of $\mathbb{F}_c(X)$ is attained.
3. Let $m \ge 2$, and let $F = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17 for $\gamma$ and $c$, in $H_G = k((y^G))$. Put $Y = y^{1/p}$. Then $F(x_1^{1/p}) = k(Y, x_2, \dots, x_m, t')$ with $t' = \omega_Y(\sigma c)$, and with the valuation $\nu_Y = p\nu$ it is the field of Corollary 6.10.17 for the numbers $1, p\gamma_2, \dots, p\gamma_m$, the sequence $\sigma c$ and the variable $Y$. For $j \ge 2$ the field $F(x_j^{1/p})$ is the field of Corollary 6.10.17 for the numbers $\gamma$ with $\gamma_j$ replaced by $\gamma_j/p$, the sequence $c$ and the variable $y$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 2 uses Corollary 6.19.21 for $\sigma c$ with its status.

*Proof.* (1) For $i \ge 1$ we have $x^{-1/p^i} = X^{-p/p^i} = X^{-1/p^{i-1}}$. So $t = \sum_{i \ge 1}c_iX^{-1/p^{i-1}} = c_1X^{-1} + \sum_{j \ge 1}c_{j+1}X^{-1/p^j}$.

(2) The field $\mathbb{F}_c(X)$ is a finite extension of the complete field $\mathbb{F}_c$, so it is complete. It contains $k(x, t)(X) = k(X, t)$. As in the proof of Theorem 11.27.3, part 2, the subfield $k(x, t)(X)$ is dense in $\mathbb{F}_c(X)$, because $k(x, t)$ is dense in $\mathbb{F}_c$ and all norms on the finite dimensional $\mathbb{F}_c$-space $\mathbb{F}_c(X)$ are equivalent. So $\mathbb{F}_c(X)$ is the closure of $k(X, t)$ in $H$. By part 1, $k(X, t) = k(X, t')$, and $t' = \omega_X(\sigma c)$. So in the variable $X$, with $H = k((X^{\mathbb{Q}}))$ and $\nu_X$, the closure of $k(X, t')$ is the field $\mathbb{F}_{\sigma c}$ of Section 6.19 for the sequence $\sigma c$, which satisfies (G). By Corollary 6.19.21, parts 1 and 2, for $\sigma c$, the distances for $\nu_X$ are the elements of $\mathbb{Z}[1/p]$, and none is attained. The distances for $\nu$ are the distances for $\nu_X$ divided by $p$, and $\mathbb{Z}[1/p]/p = \mathbb{Z}[1/p]$.

(3) In $H_G$ put $Y = y^{1/p}$. Then $H_G = k((Y^G))$, because $G$ is a $\mathbb{Q}$-vector space, and $\nu_Y = p\nu$. We have $x_1^{1/p} = Y$ and $x_i = Y^{p\gamma_i}$. The numbers $1, p\gamma_2, \dots, p\gamma_m$ are linearly independent over $\mathbb{Q}$, and they generate the same $\mathbb{Q}$-space $G$. As in part 1, $t = c_1Y^{-1} + \omega_Y(\sigma c)$, so $F(x_1^{1/p}) = k(Y, x_2, \dots, x_m, t)$ is $k(Y, x_2, \dots, x_m, \omega_Y(\sigma c))$. This is the field of Corollary 6.10.17 for these data. For $j \ge 2$, $x_j^{1/p} = y^{\gamma_j/p}$, and the numbers $1, \gamma_2, \dots, \gamma_j/p, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$ and generate $G$. $\square$

The step by $x_1^{1/p}$ is in case D (Exercise 5 of Section 11.9), and the step by $x_j^{1/p}$ with $j \ge 2$ is in case R, because $\gamma_j \notin p\Gamma_F$. Part 3 needs (G) for $\sigma c$, and (G) for $c$ does not give it (Lemma 11.27.9, part 3). So we use a stronger hypothesis.

**Lemma 11.27.9 (hypothesis (G$\infty$)).** We say that a sequence $c$ in $k$ satisfies *(G$\infty$)* if $D_n(\sigma^rc) \ne 0$ for all $r \ge 0$ and $n \ge 1$, that is, if each shifted sequence $\sigma^rc$ satisfies (G).

1. If the $c_i$ are algebraically independent over $\mathbb{F}_p$, then $c$ satisfies (G$\infty$).
2. For each algebraically closed field $k$ of characteristic $p$ there is a sequence in $k$ with (G$\infty$).
3. (G) does not imply (G$\infty$). There is a sequence with $c_1 = 1$, $c_2 = 0$ and $c_3 = 1$ that satisfies (G), and each such sequence has $D_1(\sigma c) = 0$.
4. If $c$ satisfies (G$\infty$), then $\sigma c$ and $c^{1/p}$ satisfy (G$\infty$). If $c$ satisfies (G), then $c^{1/p}$ satisfies (G).

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 6.10.10 with its status. The identities were checked by a computer (see the Status of this section).

*Proof.* The entries of $A_n(\sigma^rc)$ are $c_{r+l+i}^{p^i}$ with $1 \le l \le n$ and $0 \le i \le n - 1$. So $D_n(\sigma^rc)$ is the polynomial $D_n$ of Lemma 6.10.10 in the variables $c_{r+1}, \dots, c_{r+2n-1}$. We call $N = r + 2n - 1$ the top index of the condition $(r, n)$.

(1) By Lemma 6.10.10, part 2, $D_n$ is a polynomial over $\mathbb{F}_p$ that is not $0$. Its value at the algebraically independent elements $c_{r+1}, \dots, c_{r+2n-1}$ is not $0$.

(2) We choose $c_1, c_2, \dots$ in this order. Let $N \ge 1$, and assume that $c_1, \dots, c_{N-1}$ are chosen such that $D_n(\sigma^rc) \ne 0$ for each condition $(r, n)$ with a top index less than $N$. The conditions with the top index $N$ are the pairs $(r, n)$ with $r \ge 0$, $n \ge 1$ and $r + 2n - 1 = N$. There are finitely many. For $n = 1$ the condition is $c_N \ne 0$. For $n \ge 2$, Lemma 6.10.10, part 1, for the sequence $\sigma^rc$ gives
$$D_n(\sigma^rc) = c_N^{p^{n-1}}D_{n-1}(\sigma^rc) + R,$$
where $R$ depends only on $c_{r+1}, \dots, c_{N-1}$. The condition $(r, n - 1)$ has the top index $N - 2$, so $D_{n-1}(\sigma^rc) \ne 0$. The map $e \mapsto e^{p^{n-1}}$ is a bijection of $k$, because $k$ is perfect. So exactly one value of $c_N$ gives $D_n(\sigma^rc) = 0$. So the conditions with the top index $N$ exclude finitely many values of $c_N$. The field $k$ is infinite, so we can choose $c_N$. Each condition has a finite top index, so the sequence satisfies (G$\infty$).

(3) $D_1(c) = c_1 = 1$ and $D_2(c) = c_1c_3^p - c_2^{p+1} = 1$. The conditions $(0, n)$ with $n \ge 3$ have the top index $2n - 1 \ge 5$. Choose $c_4, c_5, \dots$ as in part 2, with only the conditions $(0, n)$: each of them excludes one value of $c_{2n-1}$. So the sequence satisfies (G). For each such sequence $D_1(\sigma c) = c_2 = 0$.

(4) $\sigma^r(\sigma c) = \sigma^{r+1}c$. The polynomial $D_n$ has its coefficients in $\mathbb{F}_p$, and $e \mapsto e^{1/p}$ is an automorphism of the field $k$ that fixes $\mathbb{F}_p$. So $D_n(\sigma^r(c^{1/p})) = D_n(\sigma^rc)^{1/p}$, and this is $0$ if and only if $D_n(\sigma^rc) = 0$. $\square$

**Corollary 11.27.10 (the towers of roots of the coordinates).** Let $m \ge 2$, let $1, \gamma_2, \dots, \gamma_m$ be linearly independent over $\mathbb{Q}$, let $c$ satisfy (G), and let $F = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17. Let $e \in \mathbb{N}^m$, and assume that $\sigma^{e_1}c$ satisfies (G). This holds for each $e$ if $c$ satisfies (G$\infty$). Put
$$F_e = F(x_1^{1/p^{e_1}}, \dots, x_m^{1/p^{e_m}}), \qquad Y = y^{1/p^{e_1}}.$$
Then $F_e$, with the valuation $p^{e_1}\nu$, is the field of Corollary 6.10.17 for the numbers $1, p^{e_1 - e_2}\gamma_2, \dots, p^{e_1 - e_m}\gamma_m$, the sequence $\sigma^{e_1}c$ and the variable $Y$. So $F_e$ is in $\mathcal{W}$, $\Gamma_{F_e} = \mathbb{Z}[1/p] \oplus \bigoplus_{i \ge 2}\mathbb{Z}p^{-e_i}\gamma_i$, and Target T7 and Target T7$^{\mathrm{M}}$ hold at $F_e$ for each $a \in F_e \setminus F_e^p$: HR, M, a good ring and local uniformization hold for $F_e(a^{1/p})$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is conditional on the claims that the Status of Lemma 11.27.2 and of Theorem 11.27.3 names. For $m = 2$ the conclusion on Target T7 is known from Theorem 3.48.7.

*Proof.* In $H_G = k((Y^G))$ we have $\nu_Y = p^{e_1}\nu$, $x_1^{1/p^{e_1}} = Y$ and $x_i^{1/p^{e_i}} = y^{\gamma_i/p^{e_i}} = Y^{p^{e_1 - e_i}\gamma_i}$. The numbers $1, p^{e_1 - e_i}\gamma_i$ are linearly independent over $\mathbb{Q}$ and generate $G$. As in Lemma 11.27.8, part 1, $x_1^{-1/p^i} = Y^{-p^{e_1}/p^i}$, so
$$t = \sum_{i \le e_1}c_iY^{-p^{e_1 - i}} + \sum_{j \ge 1}c_{e_1 + j}Y^{-1/p^j} \in k[Y^{-1}] + \omega_Y(\sigma^{e_1}c).$$
So $F_e = k(Y, x_2^{1/p^{e_2}}, \dots, x_m^{1/p^{e_m}}, \omega_Y(\sigma^{e_1}c))$. This is the field of Corollary 6.10.17 for the stated data, because $\sigma^{e_1}c$ satisfies (G). Lemma 11.27.2 puts it in $\mathcal{W}$, and the valuation $p^{e_1}\nu$ is a positive multiple of $\nu$, so $F_e$ with $\nu$ is in $\mathcal{W}$ too. Corollary 6.10.17 gives the value group for $\nu_Y$, and we divide by $p^{e_1}$. Theorem 11.27.3 gives the rest. $\square$

So for a sequence with (G$\infty$) the class $\mathcal{W}$ contains a natural infinite family of wild pairs that is closed under the steps by the roots of the coordinates $x_i$, and Target T7 holds at each pair of the family for each step. The family does not contain $F(t^{1/p})$. The next part studies this field.

### The base steps as kernels of derivations

Put $\tau = t^{1/p}$ in $H$, and let $\mathbb{F}'$ be the closure of $k(X, \tau)$ in $H$. By Lemma 11.27.9, part 4, the sequence $c^{1/p}$ satisfies (G).

**Proposition 11.27.11 (the base steps as kernels).** Let $c$ satisfy (G).

1. $\mathbb{F}' = \mathbb{F}_c^{1/p}$ and $\mathbb{F}'^p = \mathbb{F}_c$. In the variable $X$, with the valuation $\nu_X$, $\mathbb{F}'$ is the field $\mathbb{F}_{c^{1/p}}$, because $\tau = \omega_X(c^{1/p})$. So $(\tau, X)$ is a $p$-basis of $\mathbb{F}'$, and $\mathbb{F}'$ has the derivations $\bar D_\tau$ and $\bar D_X$ of Lemma 6.19.16.
2. Let $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$, and put $u = s_0^{1/p} \in \mathbb{F}'$ and $D_u = \bar D_\tau(u)\bar D_X - \bar D_X(u)\bar D_\tau$. Then $D_u$ is a derivation of $\mathbb{F}'$ that is not $0$, and
$$\operatorname{Ker}D_u = \mathbb{F}'^p(u) = \mathbb{F}_c(s_0^{1/p}).$$
So each base step of $\mathbb{F}_c$ in the sense of Proposition 11.27.7, part 3, is the kernel of a derivation of $\mathbb{F}'$.
3. $\mathbb{F}_c(x^{1/p}) = \operatorname{Ker}\bar D_\tau$, and $\mathbb{F}_c(t^{1/p}) = \operatorname{Ker}\bar D_X$.
4. The derivations $\bar D_\tau$ and $\bar D_X$ commute. So $\bar D_\tau$ maps $L_0 = \operatorname{Ker}\bar D_X$ into itself, and its restriction is a derivation $\partial$ of $L_0$ with $\partial\tau = 1$, $\partial x = 0$ and $\nu(\partial h) \ge \nu(h)$ for $h \in L_0^\times$. Each derivation of $\mathbb{F}'$ is $0$ at $x = X^p$, so no derivation of $L_0$ with the value $1$ at $x$ is the restriction of a derivation of $\mathbb{F}'$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 6.10.15 and Lemma 6.19.16 for the sequence $c^{1/p}$, with their status.

*Proof.* (1) The field $H$ is perfect, and the Frobenius map $\phi(h) = h^p$ is an automorphism of $H$ with $\nu(\phi(h)) = p\nu(h)$. So $\phi$ is a homeomorphism, and it maps the closure of a subfield onto the closure of its image. We have $\phi(k(X, \tau)) = k^p(x, t) = k(x, t)$, because $k$ is perfect. So $\phi(\mathbb{F}') = \mathbb{F}_c$, that is, $\mathbb{F}'^p = \mathbb{F}_c$. Next, $\tau = \sum_ic_i^{1/p}x^{-1/p^{i+1}} = \sum_ic_i^{1/p}X^{-1/p^i} = \omega_X(c^{1/p})$, so $\mathbb{F}'$ is the field $\mathbb{F}_{c^{1/p}}$ in the variable $X$. Theorem 6.10.15, part 3, and Lemma 6.19.16 for $c^{1/p}$ give the $p$-basis and the derivations.

(2) The map $D_u$ is an $\mathbb{F}'$-linear combination of derivations, so it is a derivation. We have $D_u(u) = \bar D_\tau(u)\bar D_X(u) - \bar D_X(u)\bar D_\tau(u) = 0$, $D_u(X) = \bar D_\tau(u)$ and $D_u(\tau) = -\bar D_X(u)$. We have $u \notin \mathbb{F}'^p$, because $u^p = s_0 \notin \mathbb{F}_c^p = \mathbb{F}'^{p^2}$. By Lemma 6.19.16, part 4, $\bar D_\tau(u)$ and $\bar D_X(u)$ are not both $0$. So $D_u \ne 0$. The kernel of a derivation is a subfield that contains $\mathbb{F}'^p$. So $\mathbb{F}'^p(u) \subseteq \operatorname{Ker}D_u \subsetneq \mathbb{F}'$. We have $[\mathbb{F}' : \mathbb{F}'^p] = p^2$ and $[\mathbb{F}'^p(u) : \mathbb{F}'^p] = p$, so $[\mathbb{F}' : \mathbb{F}'^p(u)] = p$, a prime. So $\operatorname{Ker}D_u = \mathbb{F}'^p(u)$. Finally $\mathbb{F}'^p(u) = \mathbb{F}_c(s_0^{1/p})$.

(3) For $s_0 = x$ we have $u = X$, $\bar D_\tau X = 0$ and $\bar D_XX = 1$, so $D_u = -\bar D_\tau$. For $s_0 = t$ we have $u = \tau$ and $D_u = \bar D_X$. Both $x$ and $t$ lie outside $\mathbb{F}_c^p$ (Theorem 6.10.15, part 3).

(4) The commutator $[\bar D_\tau, \bar D_X]$ is a derivation of $\mathbb{F}'$. It is $0$ at $\tau$ and at $X$, by Lemma 6.19.16, part 2. By Lemma 6.19.16, part 3, it is $0$. So for $h \in \operatorname{Ker}\bar D_X$ we have $\bar D_X(\bar D_\tau h) = \bar D_\tau(\bar D_Xh) = 0$. The restriction $\partial$ is a derivation of $L_0$ with $\partial\tau = 1$, and $\partial x = 0$ because $x = X^p \in \mathbb{F}'^p$. By Lemma 6.19.16, part 1, for $\nu_X$, $\nu_X(\bar D_\tau h) \ge \nu_X(h)$, and this is the same inequality for $\nu$. The last claim: each derivation is $0$ on $\mathbb{F}'^p$, and $x \in \mathbb{F}'^p$. $\square$

So the step by $x^{1/p}$ gives the kernel of the coordinate derivation $\bar D_\tau$, and this kernel is again a base field of Section 6.10, by Lemma 11.27.8, part 2, when $\sigma c$ satisfies (G). The step by $t^{1/p}$ gives the kernel of $\bar D_X$. For this kernel Section 6.19 gives only half of the method: a derivation with the value $1$ at $\tau$ and a good bound, but no derivation with the value $1$ at $x$ and a bound. Theorem 6.19.19 needs both.

### The second step through $t$

**Proposition 11.27.12 (the second step through $t$).** Let $m \ge 2$, let $F = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17 for $\gamma$ and $c$, let $\tau = t^{1/p}$, and put
$$F_1 = F(\tau) = k(x_1, \dots, x_m, \tau).$$
Let $L_0$ be the closure of $k(x_1, \tau)$ in $H_G$.

1. $L_0 = \mathbb{F}_1(\tau)$, where $\mathbb{F}_1$ is the closure of $k(x_1, t)$. It is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(\tau, x_1)$ and the value group $\mathbb{Z}[1/p]$. It is isomorphic to the field $\operatorname{Ker}\bar D_X = \mathbb{F}_c(t^{1/p})$ of Proposition 11.27.11, part 3. This part uses no (UP).
2. $F_1$ is in the Setting with $d(F_1) = m + 1$, the completion $\hat F_1$ is $L_0\langle x_2, \dots, x_m\rangle$ with the weights $(\gamma_2, \dots, \gamma_m)$, and HR($F_1$) holds.
3. Let $b \in F_1 \setminus F_1^p$. If $b \in \hat F_1^p$, or if $b$ has no tie in $L_0\langle x_2, \dots, x_m\rangle$, then HR, M, a good ring and local uniformization hold for $F_1(b^{1/p})$.
4. If an element of $\hat F_1$ has a tie, then there is $g \in L_0 \setminus L_0^p$ with $d_{L_0}(g) \notin \mathbb{Q}$. So if $D(L_0) \subseteq \mathbb{Q}$, then $F_1$ is in $\mathcal{W}$, and Target T7 and Target T7$^{\mathrm{M}}$ hold at $F_1$ for each step.
5. In the coordinates $(\tau, x_1)$ the field $L_0$ is not a base field of Section 6.10: $\tau = \omega_{x_1}(c^\flat)$ with $c^\flat = (0, c_1^{1/p}, c_2^{1/p}, \dots)$, and $D_1(c^\flat) = 0$, so $c^\flat$ does not satisfy (G).
6. By Lemma 6.19.6 with $e_1 = dx_1$ and $e_2 = d\tau$ in $\Omega_{L_0}$, put $\delta = \sup_{f \in L_0}|dx_1 + f\,d\tau|$. If $d_{L_0}(\tau) \in \mathbb{Q}$, and if $\delta$ is not attained or $\delta \in \mathbb{Q}$, then $D(L_0) \subseteq \mathbb{Q}$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1, 2 and 5 use Corollary 6.10.17, Remark 6.16.5, Lemma 6.16.1 and Proposition 6.16.4 with their status. Part 3 uses (UP$_1$), Theorem 6.16.10, Theorem 6.11.8 and Theorem 7.1.3, part 3, as in Theorem 11.27.3. Part 4 uses Proposition 6.16.19, part 2. Part 6 uses Proposition 6.19.3 and Lemma 6.19.6. The hypothesis of part 4 is open (Problem 11.27.13).

*Proof.* (1) The field $\mathbb{F}_1(\tau)$ is a finite extension of the complete field $\mathbb{F}_1$, so it is complete, and as in the proof of Lemma 11.27.8, part 2, the subfield $k(x_1, t)(\tau) = k(x_1, \tau)$ is dense in it. So $L_0 = \mathbb{F}_1(\tau)$. The elements $x_1$ and $\tau$ are algebraically independent over $k$, because $k(x_1, \tau)$ is algebraic over $k(x_1, t)$, which has the transcendence degree $2$. We have $\nu(x_1) = 1 \ne 0$. The value group of $L_0$ lies between $\mathbb{Z}[1/p]$ and $p^{-1}\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. The residue field is $k$, because $L_0 \subseteq H_G$ and $H_G$ has the residue field $k$. The field $L_0$ is a finite extension of $\mathbb{F}_1$, so $[L_0 : L_0^p] = [\mathbb{F}_1 : \mathbb{F}_1^p] = p^2$ (Exercise 3 of Section 11.9). So $L_0$ is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(\tau, x_1)$. The identification of Lemma 11.27.2 maps $\mathbb{F}_1$ onto $\mathbb{F}_c$, and it extends to the $p$-th roots in the perfect fields, so it maps $L_0$ onto $\mathbb{F}_c(t^{1/p})$.

(2) By Lemma 11.8.1, part 4, $F_1$ is in the Setting with the rational rank $m$. The weights $(\gamma_2, \dots, \gamma_m)$ are independent modulo $\Gamma_{L_0} \otimes \mathbb{Q} = \mathbb{Q}$. By Lemma 6.16.1, part 4, with $K = L_0$ and $M = H_G$, the valuation of $H_G$ on $L_0(x_2, \dots, x_m)$ is the Gauss valuation with these weights. Its closure in the complete field $H_G$ is a completion, so it is $L_0\langle x_2, \dots, x_m\rangle$. By Proposition 6.16.4, part 1, with $E = k(x_1, \tau)$, the field $F_1 = E(x_2, \dots, x_m)$ is dense in it. So $\hat F_1 = L_0\langle x_2, \dots, x_m\rangle$. By Proposition 6.16.4, parts 1 and 3, it is a rational complete field of rational rank $m$ of the analytic regime, so $d(F_1) = m + 1$, and Theorem 6.11.8, part 1, gives HR($F_1$). HR($F_1$) also follows directly: $F_1 = k(x, \tau)$ is a rational function field, and $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$.

(3) If $b \in \hat F_1^p$, then $\hat F_1(b^{1/p}) = \hat F_1$. Otherwise, by (UP$_1$) for $L_0$ and Theorem 6.16.10, $b \in \mathcal{S}(\hat F_1)$. In both cases the completion $\hat F_1(b^{1/p})$ of $F_1(b^{1/p})$ is a rational complete field of rational rank $m$, and the end of the proof of Theorem 11.27.3 applies.

(4) The first claim is Proposition 6.16.19, part 2, with $\Gamma_{L_0} \otimes \mathbb{Q} = \mathbb{Q}$. If $D(L_0) \subseteq \mathbb{Q}$, then part 2 shows that $F_1$ is in $\mathcal{W}$ with the base $L_0$, the weights $(\gamma_2, \dots, \gamma_m)$ and $\lambda = 1$, and Theorem 11.27.3 applies.

(5) $\tau = \sum_{i \ge 1}c_i^{1/p}x_1^{-1/p^{i+1}}$. So $\tau = \omega_{x_1}(c^\flat)$ with $c^\flat_1 = 0$ and $c^\flat_{i+1} = c_i^{1/p}$. Then $D_1(c^\flat) = c^\flat_1 = 0$.

(6) The field $L_0$ is complete of rank one with $[L_0 : L_0^p] = p^2$, so it is in the standing setting of Section 6.19, with $N = 2$. By Proposition 6.19.3, part 3, $d_{L_0}(g) = |dg|$ for each $g$. The pair $(\tau, x_1)$ is a $p$-basis of $L_0$: $L_0 = \mathbb{F}_1(\tau)$, $\mathbb{F}_1 = \mathbb{F}_1^p(t, x_1)$ and $t = \tau^p$, so $L_0 = \mathbb{F}_1^p(t)(x_1, \tau) = L_0^p(x_1, \tau)$, because $L_0^p = \mathbb{F}_1^p(t)$. So $dx_1, d\tau$ is a basis of $\Omega_{L_0}$. By Lemma 6.19.6 the norms of the nonzero differentials lie in $|d\tau| + \Gamma_{L_0}$ if $\delta$ is not attained, and in $(\delta + \Gamma_{L_0}) \cup (|d\tau| + \Gamma_{L_0})$ if it is attained. With $|d\tau| = d_{L_0}(\tau)$ and $\Gamma_{L_0} = \mathbb{Z}[1/p]$ the hypothesis puts all norms in $\mathbb{Q}$. $\square$

In the coordinates $(\tau, x_1)$ the first entry of the sequence is $0$. This is the source of the obstruction. Theorem 6.10.15 and Section 6.19 use $c_1 \ne 0$ in the value $\nu(t) = -1/p$, and they use (G) in the derivation $\bar D_x$ of Lemma 6.10.14 and in the distance $\operatorname{dist}(x^{1/p}, F) = 2/p$ of Theorem 6.10.15, part 4. A change of coordinates $x_1' = x_1 \cdot e$ with $e$ a unit does not remove the problem in an evident way, because the support of $\tau$ in the powers of $x_1$ stays in $(-1/p^{i+1})_{i \ge 1}$.

### The open questions

**Problem 11.27.13 (the distances of the base after the root of $t$).** Let $c$ be a sequence in $k$ with (G), or with (G$\infty$). Let $L_0 = \mathbb{F}_c(t^{1/p})$, the closure of $k(x, t^{1/p})$ in $H$, which is the kernel of $\bar D_X$ in $\mathbb{F}_{c^{1/p}}$ (Proposition 11.27.11, part 3). Is each distance of $L_0$ rational, that is, $D(L_0) \subseteq \mathbb{Q}$? More generally, is $D(\mathbb{F}_c(s_0^{1/p})) \subseteq \mathbb{Q}$ for each $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$?

This statement is not in Lean. The general statements that it serves are `Singularity.LocalUniformizationWildCorankOne p 3`, proved in Lean with no named hypothesis (tamnd/singularity-lean#1065), and `Singularity.StepByPthRootProblem p m`, proved in Lean for each $m$ with no named hypothesis (tamnd/singularity-lean#1035, Section 7.12).

Status: the first question has a positive answer given the claims: $D(L_0) = \mathbb{Z}[1/p]$ (Corollary 11.36.6). The general question is reduced to Problem 11.36.10 and proved for four classes of $s_0$ (Theorems 11.36.4 and 11.36.5). It has a positive answer given the claims: $D(\mathbb{F}_c(s_0^{1/p})) = \mathbb{Z}[1/p]$ for each $s_0$ (Corollary 11.41.2). Fields after more base steps are Problem 11.41.14, and Section 11.43 answers it, given the same claims: each field after a finite number of base steps has $D = \mathbb{Z}[1/p]$ (Corollary 11.43.4).

A positive answer for one sequence $c$ gives, by Proposition 11.27.12, part 4, Target T7 and Target T7$^{\mathrm{M}}$ at $F(t^{1/p})$ for each $m \ge 2$ and each choice of $\gamma$, given the claims that Theorem 11.27.3 uses. For $m = 2$ this is known from Theorem 3.48.7. For $m = 3$ it gives them at a pair of the wild part of the cell 4 that is not covered by Corollary 11.27.10. A positive answer to the general question gives, by Proposition 11.27.7, part 3, that each base step from the base $\mathbb{F}_c$ itself stays in $\mathcal{W}$. Later base steps need more (Problem 11.41.14, answered in Section 11.43). By Proposition 11.27.12, part 6, it is enough to show that $d_{L_0}(t^{1/p})$ is rational and that the supremum $\delta$ is not attained or rational. A positive answer is not automatic: Theorem 6.20.15 gives base fields of rational rank one of the open class with an irrational distance, so some fields of this kind have ties (Proposition 6.16.19, part 2).

What is missing. A pair of derivations of $L_0$, dual to the $p$-basis $(t^{1/p}, x)$, with bounds of the kind of Lemma 6.19.16, part 1, and the two distances of Theorem 6.10.15, part 4, for $L_0$. Proposition 11.27.11, part 4, gives the first derivation and its bound. The second derivation is not a restriction from $\mathbb{F}_{c^{1/p}}$.

What would remain. Even with a positive answer, this method does not solve Problem 11.9.5. The class $\mathcal{W}$ is a thin part of the wild part of the cell 4: its fields have a completion with spectator coordinates over a base of rational rank one. A general wild field of the Setting with $m = 3$ need not have such a completion, and for it Target T7 is a form of (UP$_3$) (Problem 6.11.13). Theorem 7.14.1 proves (UP$_3$), as a result of this project that no outside expert has read. Its Lean form is proved in Lean (tamnd/singularity-lean#1035). We do not know either if $\mathcal{W}$ is closed under the steps of Example 11.27.6.

### Exercises

1. Let $c$ be a sequence with $c_1 = 1$, $c_2 = 0$ and $c_3 = 1$. Compute $D_1(c)$, $D_2(c)$ and $D_1(\sigma c)$. Show that the sequence extends to a sequence with (G), and explain why no extension satisfies (G$\infty$). Show that a sequence of algebraically independent elements satisfies (G$\infty$).
2. Let $c$ and $\sigma c$ satisfy (G), and put $X = x^{1/p}$. Check the identity $t = c_1X^{-1} + \omega_X(\sigma c)$ of Lemma 11.27.8, part 1. Compute $\nu_X(t)$ and $\nu_X(\omega_X(\sigma c))$.
3. Show that $D_n(c^{1/p}) = D_n(c)^{1/p}$ for each $n$, and conclude that $c^{1/p}$ satisfies (G) if $c$ does.
4. In the field $F$ of Corollary 6.10.17 with $m \ge 2$, let $a = tx_2$. Show that the step $F(a^{1/p})$ is a monomial step in the sense of Proposition 11.27.7, part 2, compute the new weight $w'_2$, and show that the step is in case R.
5. In the field $F$ of Corollary 6.10.17 with $m \ge 2$, let $a = x_1 + tx_2^p$. Compute $e_0(a)$ and $e_{p\epsilon_2}(a)$, show that $a$ has no tie, compute $d_{\hat F}(a)$, and show that the step is in case D.
6. Let $c$ satisfy (G), and let $s_0 = x + t \in \mathbb{F}_c$. Compute the derivation $D_u$ of Proposition 11.27.11, part 2, and show that $\mathbb{F}_c(s_0^{1/p})$ contains neither $x^{1/p}$ nor $t^{1/p}$.

### What this section does not prove

- It does not prove (UP$_3$), T3($3$) or Problem 11.9.5. Theorem 7.12.7 gives (UP$_m$) only under the hypotheses H1, H2, H3 and H5 of Section 7.12, and this section does not use or prove them. Theorem 11.27.3 holds only for the class $\mathcal{W}$, whose fields have a completion with spectator coordinates over a base of rational rank one with rational distances.
- It does not prove that $\mathcal{W}$ is closed under steps. Proposition 11.27.7 shows it only for the monomial steps, for the steps by an element of $\hat L^p$, and for the base steps when the new base has rational distances. Corollary 11.27.10 gives a family closed under the steps by the roots of the coordinates $x_i$. The field $F(t^{1/p})$ is in $\mathcal{W}$ only if Problem 11.27.13 has a positive answer, and we do not know if the field of Example 11.27.6 is in $\mathcal{W}$.
- It gives no new step from local uniformization below to local uniformization above. The proofs of Theorem 11.27.3 and Corollary 11.27.4 do not use the hypothesis of Target T7.
- It is not a result without hypotheses. Each statement depends on claims with written proofs that no outside referee has read: Corollary 6.10.17, the results of Section 6.19 (through Proposition 6.15.10, part 2), Theorem 6.11.8, part 1, Theorem 6.16.10, (UP$_1$) through Remark 6.11.14, part 2, with Theorem 3.48.7 and [CP19], [CJS20], Proposition 3.50.7 and Theorem 6.11.10, part 3, or through Corollary 6.13.10 with [Gir83], and Proposition 3.50.7, which in the wild case uses Theorem 3.47.2 in case (a) with no literature support known to the project. Whether Remark 6.11.14, part 2, passes through Theorem 3.47.2 in case (a) for the value group $\mathbb{Z}[1/p]$ was not checked.
- It does not prove that the field of Example 11.27.6 or any other field of $\mathcal{W}$ is not rational in an evident way. Some steps give fields that are again rational function fields with good parameters, as for $a = t$ and $a = x_1$. The method does not need this.
- It does not decide Problem 11.9.9 in general. It gives a positive answer only for the steps of case D over the fields of $\mathcal{W}$ with $m \ge 3$, given the claims.
- It gives nothing new for $m = 2$. Then the pairs lie in the cell 1, and Theorem 3.48.7, through [CP19] and [CJS20], gives M and local uniformization (Remark 7.1.4, part 1).
- It does not prove the results of Chapters 3, 6 and 7 that it uses, and it does not edit Chapter 7.

### Status

- Lemma 11.27.2, Theorem 11.27.3, Corollary 11.27.4, Lemma 11.27.5, Example 11.27.6, Propositions 11.27.7, 11.27.11 and 11.27.12, Lemmas 11.27.8 and 11.27.9 and Corollary 11.27.10 are results of this project, proved here from earlier claims of this handbook. Result of this project, not in a journal. No outside referee has read this proof.
- Lemma 11.27.2, Theorem 11.27.3 and Corollary 11.27.4 are assemblies of Chapter 6 and Chapter 7 claims. Corollary 11.27.4 also follows from Corollary 6.19.24, part 4, and Theorem 7.1.3, part 3. Example 11.9.11 said that the step is open, and it did not use these results. Theorem 11.27.3 is conditional on (UP$_1$), Theorem 6.11.8, part 1, Theorem 6.16.10, Proposition 3.50.7 and, for the wild pairs, Theorem 3.47.2 in case (a), as its Status says. The new content of the section is the class $\mathcal{W}$ and its closure properties, the reduction from $\hat E$ to $E$ in Lemma 11.27.5, the shift and the hypothesis (G$\infty$), the description of the base steps as kernels, and the obstruction of Proposition 11.27.12 with Problem 11.27.13.
- For $m = 2$ the pairs of $\mathcal{W}$ have the transcendence degree 3 and lie in the cell 1. Theorem 3.48.7, through [CP19] and [CJS20], already gives M and local uniformization for them (Remark 7.1.4, part 1), so the conclusions of Theorem 11.27.3 for $m = 2$ are not new. We know no result in the literature that gives local uniformization for the pairs of $\mathcal{W}$ with $m \ge 3$. So the conclusions of Theorem 11.27.3 for these pairs are new cases of local uniformization given the claims. Their value as unconditional results is the value of the claims. The main content is about the method of Chapters 6 and 7.
- Problem 11.27.13 is open in this handbook. This section does not prove (UP$_3$) or solve Problem 11.9.5. Theorem 7.14.1 does both, as a result of this project.
- The recursion of Lemma 6.10.10, part 1, for the shifted sequences, the Frobenius rule for $D_n$, the sequence of Lemma 11.27.9, part 3, a sequence with (G$\infty$) up to the top index $7$ in $\mathrm{GF}(27)$, the exponents of Lemma 11.27.8, the numbers of Example 11.27.6 and of Exercises 4, 5 and 6, and the independence of the new weights in Proposition 11.27.7, part 2, were checked by a computer with sympy, for the primes $p \le 7$ that each check names. The script is `the-steps-over-the-fields-of-corollary-6-10-17_check.py`. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. The general statements are `Singularity.LocalUniformizationWildCorankOne p 3` for Problem 11.9.5, `Singularity.StepByPthRootProblem p m` for (UP$_m$), `Singularity.LocalUniformizationPthRootStepDefect p n` for case D of Target T7, and `Singularity.PropertyMPthRootStep p m` for Target T7$^{\mathrm{M}}$. They are stated. `StepByPthRootProblem p m` (tamnd/singularity-lean#1035), `LocalUniformizationWildCorankOne p 3` (tamnd/singularity-lean#1065) and `Singularity.PropertyMPthRootStep p m` (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`) are proved with no named hypothesis, and the other is open.

### Notes and references

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Mentioned: immediate extensions and the defect, through Theorem 11.3.6, in Example 11.27.6.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Mentioned: in the introduction. The pairs of this section are not Abhyankar pairs, so the theorem does not apply to them.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used: Theorem 1.1, through Theorem 3.48.7 and Remark 6.11.14, part 2, for (UP$_1$). Through Remark 7.1.4, part 1, it also covers the pairs of $\mathcal{W}$ with $m = 2$.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv 0905.2191, Lecture Notes in Math. 2270. Used: Corollary 0.4, through Theorem 3.48.7 and Remark 6.11.14, part 2, for (UP$_1$), and with [CP19] for the pairs of $\mathcal{W}$ with $m = 2$.
- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983). Mentioned: the second route to (UP$_1$), through Corollary 6.13.10 under the readings (G1) to (G4).
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Mentioned: in the introduction. It gives local uniformization after a finite purely inseparable extension, and not for the pairs of this section as they are.
- The class $\mathcal{W}$, the hypothesis (G$\infty$) and the description of the base steps as kernels are the devices of this section. We do not claim that the ideas are new. The use of the completion to decide HR is Theorem 6.11.8, and the spectator lemma is Section 6.16.
