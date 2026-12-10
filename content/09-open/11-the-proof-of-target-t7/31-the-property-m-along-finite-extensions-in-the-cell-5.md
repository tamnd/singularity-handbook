---
title: The property M along finite extensions in the cell 5
nodes: []
sources: [Mat, EGA4, Stacks, Kuh-book, Ful93, KK09, Kuh10, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The property M along finite extensions in the cell 5

Problem 11.9.6 asks for kernel K3: local uniformization for each pair of $\mathcal{C}(4, k)$ with $r \le 2$ that is not in the complete case. Its Status says that Target T5-R does not give all of K3 for $\Gamma \cong \mathbb{Z}^2$. A general pair of this kind is a finite extension of a field $k(x_1, x_2, t_1, t_2)$, and the property M must still go up along this extension. This section studies that step. It does not work on T5-R itself.

Local uniformization is already known in two parts of the cell 5. It is known in the complete case, by Theorem 2.7.7 [KK09, Theorem 1.5]. It is known for $\Gamma \cong \mathbb{Z}$, by Proposition 11.9.2. The examples of this section lie in the complete case, so they give no new pair with local uniformization.

The tool is a good ring of corank $s$ (Definition 11.31.1). Definition 3.50.1 asks for $s = 1$, and Problem 11.9.6 says that the form M of this chapter does not apply for $s \ge 2$. We show that one half of Section 3.50 holds for each $s$. A regular local ring with parameters $(x_1, \dots, x_m, t_1, \dots, t_s)$ and linearly independent values $\nu(x_i)$ still gives the monomial form of a finite set (Lemma 11.31.3), and M is the same as a monomial form on such rings (Proposition 11.31.4). The other half fails: a good ring of corank $s$ gives M only if the rational field $k(x, t)$ below it has M (Proposition 11.31.5). For $s = 1$ that field is in Setting RF, and Theorem 3.47.2 gives M. For $s = 2$ it is a field of Target T5.

The results are these. M goes up along each ramified radical step and each ramified Artin-Schreier step, in each corank, with no input from Theorem 3.47.2 or Target T5 (Theorem 11.31.6). It goes up along towers of such steps and of steps inside the henselization, along Galois extensions whose decomposition group has an order prime to $p$, and along the step of Target T7 in case R (Corollary 11.31.7). So in each corank the step of T7 keeps M if and only if its steps of case D keep M. This is the form of Theorem 11.8.7 for each corank. Along a tame extension that is not Galois we prove M only up to the descent of Question 3.59.15 (Proposition 11.31.8). Lemma 3.45.8 already gives M inside the henselization for each valued function field.

The reduction is Theorem 11.31.12. Let $\Gamma \cong \mathbb{Z}^2$. Then K3 for these pairs follows from T5-R with $m = 2$ and one more statement GR(2): each such pair has a good ring of corank $2$ whose parameters $x$ have values that are a basis of $\Gamma$. Given T5-R, GR(2) is also necessary. With Proposition 11.9.2, this gives K3 for each pair of the cell 5 with $n = 4$ and a finitely generated value group. Part of T5 rests on claims of Chapter 9 and Section 3.45 that no outside referee has read.

We are honest about the value. GR(2) asks for one regular local ring of a special form, so it is itself a weak form of local uniformization. The reduction says that T5-R makes this weak form enough. It does not prove a new case of K3. The first open case of GR(2) is an Artin-Schreier defect step over a field of Target T5 (Problem 11.31.13). This is the analog of Problem 3.50.20 for $s = 2$. The value groups that are not finitely generated stay outside the method, because they have no good ring whose parameters give the full value group.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. A pair $(F, \nu) \in \mathcal{C}(n, k)$ has rank one and residue field $k$ (Definition 11.1.1). We put $m = \operatorname{rr}\Gamma_F$ and $s = n - m$, and we assume $m \ge 1$. We use the states, monomials, later states and the rules (U), (C) and (D) of Definition 3.45.2, the property M of Definition 3.45.3, the facts (a) to (f) of Section 3.45, and Lemmas 3.50.2, 3.50.3 and 3.50.4. Lemma 3.50.3 is stated for each valued function field with residue field $k$, and Lemma 3.50.4 for each valued field, so both apply here with no change. For $x = (x_1, \dots, x_m)$ and $a \in \mathbb{Z}^m$ we write $x^a = x_1^{a_1} \cdots x_m^{a_m}$. A finite extension $F'$ of $F$ with an extension of $\nu$ is again in $\mathcal{C}(n, k)$ with the same $m$ (Volume 3, Corollary 2.1.3). We write $\wp(g) = g^p - g$. Henselizations are taken as in the Setting of Section 3.50.

The cells of Chapter 11 are those of Definition 11.1.4. The cells of Chapter 9 are a different split of the data of Target T5, and we always write "the cells of Chapter 9" for them.

### Good rings of corank $s$

**Definition 11.31.1 (good rings of corank $s$ and the form MG).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$ and $s = n - m$.

1. A *good ring of corank $s$* of $F$ is a regular local ring $S \subseteq F$, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$, with a regular system of parameters $(x_1, \dots, x_m, t_1, \dots, t_s)$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. We call $(x, t)$ the *parameters* of $S$, we put $w(a) = \sum_i a_i\nu(x_i)$ for $a \in \mathbb{Z}^m$, and we put $\Lambda_S = w(\mathbb{Z}^m)$.
2. The good ring $S$ is *full* if $\Lambda_S = \Gamma_F$, that is, if $\nu(x_1), \dots, \nu(x_m)$ is a basis of $\Gamma_F$.
3. MG($F$) is the statement: for each local ring $A \subseteq F$, essentially of finite type over $k$ and dominated by $\nu$ (the case $A = k$ is allowed), and each finite set $\Phi \subset F^\times$, there is a good ring $S$ of corank $s$ of $F$ with parameters $(x, t)$ such that $A \subseteq S$ and each $\varphi \in \Phi$ is $\varphi = x^{a(\varphi)}u_\varphi$ with $a(\varphi) \in \mathbb{Z}^m$ and $u_\varphi \in S^\times$.

Good rings of corank $1$ are `Singularity.IsGoodRing`. Parts 1 and 2 for $s = 2$ are in Lean in one form: a full good ring of corank 2 is `Singularity.T5KindOne.IsFullGoodRingTwo` (tamnd/singularity-lean#1153). Good rings of corank $s \ge 2$ that are not full, the corank $s \ge 3$, and part 3 are not in Lean.

Status: a definition of this project.

For $s = 1$ a good ring of corank $1$ is a good ring of Definition 3.50.1. By Lemma 3.43.2 (D1) a local domain essentially of finite type over $k$ with fraction field $F$ and residue field $k$ has dimension $n$, so the number of parameters is right. The map $w$ is injective, so $a(\varphi)$ is unique, and $\nu(x^av) = w(a)$ for $v \in S^\times$. The pair $(S, \{x_1, \dots, x_m\})$ is a state of $F$. A full good ring exists only if $\Gamma_F$ is finitely generated. This is part 4 of Lemma 11.29.3 for each corank, with the same proof.

**Lemma 11.31.2 (the sign chart).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$, let $R$ be a good ring of corank $s$ of $F$ with parameters $(x, t)$, and let $S_0 \subset \mathbb{Z}^m$ be a finite set with $w(a) \ge 0$ for each $a \in S_0$. Then there are a basis $\beta_1, \dots, \beta_m$ of $\mathbb{Z}^m$ and a good ring $R''$ of corank $s$ with parameters $(x'', t)$, $x''_i = x^{\beta_i}$, such that $R \subseteq R''$, $R^\times \subseteq R''^\times$, $\Lambda_{R''} = \Lambda_R$, and $x^a = x''^{b(a)}$ with $b(a) \in \mathbb{N}^m$ for each $a \in S_0$ and $b(a) \ne 0$ if $w(a) > 0$. If $R$ is full, then $R''$ is full.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Its cited input is [Ful93, Section 2.6], through Lemma 3.50.2.

*Proof.* This is Step 6 of the proof of Lemma 3.50.6, with $(t_1, \dots, t_s)$ in the place of $t$. Lemma 3.50.2 for $w$ on $\mathbb{Z}^m$, with $\Lambda = 0$ and the set $S_0 \cup \{e_1, \dots, e_m\}$, gives the basis $\beta$ with $w(\beta_i) > 0$, and $b(a) \in \mathbb{N}^m$ for $a$ in this set, with $b(e_i) \ne 0$. Then $x_i = x''^{b(e_i)}$. Apply Lemma 3.50.3 with $L = F$, the ring $R$, $d = n$, $\xi = (x''_1, \dots, x''_m)$ with the residues $0$, $h_i = x_i - X''^{b(e_i)}$ for $1 \le i \le m$, and $g = (X''_1, \dots, X''_m, t_1, \dots, t_s)$. Here $c + n = m + n = d + e$, and $x_i \in (h_i, X'')$, so $(h, g)$ generates $\mathfrak{n}P$. The lemma gives $R''$, regular with the parameters $(x'', t)$, with $R \subseteq R''$. The values $w(\beta_i)$ are linearly independent, so $R''$ is a good ring of corank $s$. A unit of $R$ has the value $0$, so it is a unit of $R''$ by rule (U). The vectors $\beta$ are a basis of $\mathbb{Z}^m$, so $\Lambda_{R''} = w(\mathbb{Z}^m) = \Lambda_R$. $\square$

**Lemma 11.31.3 (good rings from M).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$, and assume M($F$). Let $A \subseteq F$ be a local ring, essentially of finite type over $k$ and dominated by $\nu$ (the case $A = k$ is allowed), and let $Z \subset F^\times$ be finite. Then there is a good ring $R$ of corank $s$ with parameters $(x, t)$ such that $A \subseteq R$ and each $z \in Z$ is $z = x^{a(z)}u_z$ with $u_z \in R^\times$, and $a(z) \in \mathbb{N}^m$ if $\nu(z) \ge 0$. If $\Gamma_F$ is finitely generated, $R$ can be taken full.

Lean: for $s = 1$ and $A = k$ the lemma is `Singularity.T7GoodRing.goodRingMonomialOfPropertyM`, through Lemma 3.50.6. For $s = 2$, $A = k$ and $Z = \{x_1, \dots, x_m\}$, with values that form a basis of $\Gamma_F$, the last claim is `Singularity.T5FullGoodRing.exists_isFullGoodRingTwo` (tamnd/singularity-lean#1185). It takes $k$ algebraically closed, the residue field $k$, $\operatorname{trdeg}_kF = m + 2$, $x_i \ne 0$ and M($F$). It gives a full good ring $R$ of corank 2 (`Singularity.T5KindOne.IsFullGoodRingTwo`) with parameters $(x', t_1, t_2)$, and each $x_i$ is a unit of $R$ times $x'^{a_i}$ with $a_i \in \mathbb{Z}^m$. The statement does not give $a_i \in \mathbb{N}^m$. `Singularity.T5FullGoodRing.fullGoodRingOfPropertyM` proves from it the named statement `Singularity.T5KindOne.FullGoodRingOfPropertyM` with no hypothesis. The Lean proof does not use [Ful93, Section 2.6]. It applies the monomial transform of Lemma 5.13.7 (`Singularity.T2MonomialTransform.monomialTransform`) two times. Other rings $A$, other sets $Z$, the corank $s \ne 2$, and good rings that are not full are not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Its cited input is [Ful93, Section 2.6], through Lemma 3.50.2. For $s = 1$ it is Lemma 3.50.6.

*Proof.* Steps 1 and 2 of the proof of Lemma 3.50.6 hold word for word. They give a state $(A_1, D_1)$ with $D_1 = \{y_1, \dots, y_r\}$ and $A \subseteq A_1$, such that each $z \in Z$ and $m$ elements $z_1, \dots, z_m$ with linearly independent values are monomials of $(A_1, D_1)$. As in Step 3 there, $r \ge m$, and $r \le n$ because $D_1$ is a part of a regular system of parameters of the ring $A_1$ of dimension $n$. Complete $D_1$ to a regular system of parameters $(y_1, \dots, y_r, u_1, \dots, u_{n-r})$ of $A_1$.

Let $w_1(c) = \sum_jc_j\nu(y_j)$ on $\mathbb{Z}^r$. Its image has rational rank $m$, so its kernel has a basis $r_1, \dots, r_{r-m}$ (Lemma 3.50.2). Let $\zeta_l = y^{r_l}$, with the residue $c_l \in k^\times$. Lemma 3.50.2 for $w_1$ and the unit vectors gives $\beta_1, \dots, \beta_m$ such that $(\beta, r_1, \dots, r_{r-m})$ is a basis of $\mathbb{Z}^r$, the values $w_1(\beta_i)$ are positive and linearly independent, and $e_j = \sum_ib_i(j)\beta_i + \sum_lc_l(j)r_l$ with $b(j) \in \mathbb{N}^m \setminus \{0\}$. Let $x'_i = y^{\beta_i}$. Then $y_j = x'^{b(j)}\zeta^{c(j)}$. Apply Lemma 3.50.3 with $L = F$, the ring $A_1$, $d = n$, $\xi = (x'_1, \dots, x'_m, \zeta_1, \dots, \zeta_{r-m})$ with the residues $(0, \dots, 0, c_1, \dots, c_{r-m})$, so $e = r$. Write $X'_i$ and $Z_l$ for the variables. The $Z_l$ are units of $P$. Let $h_j = y_j - X'^{b(j)}Z^{c(j)}$ for $1 \le j \le r$, and
$$g = (X'_1, \dots, X'_m, Z_1 - c_1, \dots, Z_{r-m} - c_{r-m}, u_1, \dots, u_{n-r}).$$
This is $n$ elements, and $c + n = r + n = d + e$. Since $b(j) \ne 0$, $y_j \in (h_j, X')$, so $(h, g)$ generates $\mathfrak{n}P$. The lemma gives a regular local ring $R'$ with the parameters $(x', \zeta - c, u)$ and $A_1 \subseteq R'$. It is a good ring of corank $s$, because $(r - m) + (n - r) = s$. Each $\zeta_l$ is a unit of $R'$, so each $y_j$ and each $z \in Z$ is a monomial in $x'$ times a unit of $R'$ (rule (D)). Lemma 11.31.2 with the exponents of the $z \in Z$ with $\nu(z) \ge 0$ gives the signs.

If $\Gamma_F$ is finitely generated, it is free of rank $m$ (Lemma 3.55.6, part 4). Add to $Z$ elements $z_1, \dots, z_m$ whose values are a basis of $\Gamma_F$. On the final ring $R$, $\nu(z_i) = w(a(z_i)) \in \Lambda_R$, so $\Lambda_R = \Gamma_F$. $\square$

For $s = 1$ the last sentence is the argument of Remark 11.29.7.

**Proposition 11.31.4 (M is the form MG).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$. Then M($F$) holds if and only if MG($F$) holds. In MG($F$) we can take $a(\varphi) \in \mathbb{N}^m$ for each $\varphi \in \Phi$ with $\nu(\varphi) \ge 0$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Its cited input is [Ful93, Section 2.6], through Lemma 3.50.2. It does not use Theorem 3.47.2.

*Proof.* M gives MG by Lemma 11.31.3 with $Z = \Phi$. Assume MG($F$). With $A = k$ and $\Phi = \{1\}$ we get a good ring, so $F$ has a state. Let $(A_0, D_0)$ be a state and $\Sigma \subset F^\times$ finite. MG with $A = A_0$ and $\Phi = \Sigma \cup D_0$ gives $S$ with parameters $(x, t)$, $A_0 \subseteq S$ and $\varphi = x^{a(\varphi)}u_\varphi$. Let $S_0$ be the set of the differences $a(\varphi) - a(\varphi')$ with $\varphi, \varphi' \in \Sigma$ and $\nu(\varphi) \ge \nu(\varphi')$. Lemma 11.31.2 gives $S''$ with parameters $(x'', t)$. Then $(S'', \{x''_1, \dots, x''_m\})$ is a state. It is later than $(A_0, D_0)$, because $A_0 \subseteq S''$ and each $d \in D_0$ is $x''^{b(a(d))}u_d$ with $u_d \in S''^\times$. Each $\varphi \in \Sigma$ is a monomial of it. For $\varphi, \varphi' \in \Sigma$ with $\nu(\varphi) \ge \nu(\varphi')$ we have $\varphi/\varphi' = x''^bv$ with $b \in \mathbb{N}^m$ and $v \in S''^\times$, so $\varphi' \mid \varphi$ in $S''$. So $\Sigma$ is totally ordered by divisibility. The last sentence of the statement follows from Lemma 11.31.2 with the exponents of the $\varphi$ with $\nu(\varphi) \ge 0$. $\square$

So M is a statement on good rings of corank $s$ for each $s$. A single good ring does not give M. The next result shows what it gives.

**Proposition 11.31.5 (a good ring of corank $s$ lies over a rational field).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$, and let $S$ be a good ring of corank $s$ of $F$ with parameters $(x, t)$. Then $x_1, \dots, x_m, t_1, \dots, t_s$ are algebraically independent over $k$, $F$ is finite over $E' = k(x, t)$, and $E' \subseteq F \subseteq E'^h$. So M($F$) holds if M($E'$) holds. If $S$ is full, then $k(x) \subseteq E' \subseteq F$ are immediate extensions, and for $s = 2$ the elements $(x, t_1, t_2)$ are data of Target T5 for $E'$ (Definition 9.1.1, with $E'$ in the place of $F$), with $\Gamma_{E'} = \Gamma_F$.

This statement is not in Lean. For $s = 1$ the embedding is `Singularity.T7GoodRing.goodRingLeHenselization`, through Proposition 3.50.5.

Status: result of this project, not in a journal. No outside referee has read this proof. The cited input is [Mat], [EGA4] and [Stacks], as in Steps 1 to 4 and 6 of Proposition 3.50.5. Theorem 3.47.2 is not used.

*Proof.* Steps 1 to 4 and 6 of the proof of Proposition 3.50.5 hold with $T = (T_1, \dots, T_s)$ in the place of $T$. They use only that $S$ is a regular local ring of dimension $n$, essentially of finite type over $k$ and dominated by $\nu$, with residue field $k$ and the regular system of parameters $(x, t)$. Step 1 gives $\hat S \cong k[[X, T]]$, the algebraic independence and the finiteness of $F$ over $E'$. Steps 2 to 4 show that $S$ is a local ring of an étale algebra over $k[x, t]_{(x, t)}$, and Step 6 gives $S \subseteq \mathcal{O}_{E'^h}$. Step 5 of that proof is Setting RF, and it is the only step that needs $s = 1$. We do not use it. M($E'$) gives M($F$) by Lemma 3.45.8. If $S$ is full, then $\Gamma_{k(x)} = \bigoplus_i\mathbb{Z}\nu(x_i) = \Lambda_S = \Gamma_F$, and the residue fields are all $k$, so the extensions are immediate. For $s = 2$, $t_1$ is transcendental over $K_0 = k(x)$, $K_0(t_1)/K_0$ and $E'/K_0(t_1)$ are immediate, and $\nu$ has rank one on $E'$. This is Definition 9.1.1. $\square$

For $s = 1$ the field $E'$ is in Setting RF, and Theorem 3.47.2 gives M($E'$), so Proposition 11.31.5 gives Proposition 3.50.7. For $s = 2$ and a full ring, M($E'$) is Target T5 for $E'$.

### M along the ramified steps

**Theorem 11.31.6 (the ramified steps keep M in each corank).** Let $(E, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$, and assume M($E$). Let $F = E(\theta)$, with an extension of $\nu$, be one of these.

1. $\theta^\ell = g \in E^\times$ for a prime $\ell$ ($\ell = p$ is allowed), with $\nu(g) \notin \ell\Gamma_E$.
2. $\theta \notin E$, $\wp(\theta) = f \in E$, and $\Gamma_F \ne \Gamma_E$.

Then M($F$) holds, and $\nu$ has local uniformization on $F$.

This statement is not in Lean in this form. For $s = 1$ and $\ell = p$ the conclusion M($F$) of part 1 is the Prop `Singularity.PropertyMRamifiedRadicalStep`. `Singularity.T7RadicalStepM.propertyMRamifiedRadicalStep` (tamnd/singularity-lean#1128) proves it with no hypothesis, by this proof and Proposition 11.31.4. The step for one field is `Singularity.T7RadicalStepM.hasPropertyM_of_pow_eq`.

Status: result of this project, not in a journal. No outside referee has read this proof. Its cited input is [Ful93, Section 2.6], through Lemma 3.50.2. It does not use Theorem 3.47.2 or Target T5. It rests on Lemmas 3.50.2, 3.50.3 and 3.50.4, Proposition 3.50.12, the proofs of Lemmas 3.50.9 and 3.50.10 and of Proposition 3.50.13, Lemma 3.45.6 and Proposition 11.31.4. These are results of this project with written proofs, and no outside referee has read them.

*Proof.* Step 1 (a basis of powers). In case 1 let $y = \theta$. If $\nu(\theta) \in \Gamma_E$, then $\nu(g) = \ell\nu(\theta) \in \ell\Gamma_E$, which is false. So $\Gamma_E + \mathbb{Z}\nu(\theta)$ contains $\Gamma_E$ with the index $\ell$, and $\ell \le (\Gamma_F : \Gamma_E) \le [F : E] \le \ell$ (Volume 3, Corollary 2.1.3). So $[F : E] = \ell$. In case 2, Proposition 3.50.12 and Steps 1 and 2 of the proof of Proposition 3.50.13 apply, because they use only Lemma 3.50.4, the facts (a), (b) and (f) and Volume 3, and not the good ring or the corank. They give $[F : E] = p$ and $a_0 \in E$ with $f' = f - \wp(a_0)$, $\nu(f') < 0$ and $\nu(f') \notin p\Gamma_E$. Let $y = \theta - a_0$, so $\wp(y) = f'$, $\nu(y) = \nu(f')/p$, and $F = E(y)$. In both cases put $\ell = [F : E]$. Then $\nu(y) \notin \Gamma_E$ and $\ell\nu(y) \in \Gamma_E$. By Lemma 3.50.4 each $\psi \in F$ is $\psi = \sum_{i < \ell}c_iy^i$ with unique $c_i \in E$, and the nonzero terms $c_iy^i$ have values in distinct classes of $\Gamma_F/\Gamma_E$.

Step 2 (the data below). Let $A \subseteq F$ be local, essentially of finite type over $k$ and dominated by $\nu$, and let $\Phi \subset F^\times$ be finite. Write $A = B_{\mathfrak{q}}$ with $B = k[b_1, \dots, b_N]$, and let $\Psi$ be $\Phi$ with the nonzero $b_j$. Write each $\psi \in \Psi$ as in Step 1, with the coefficients $c_{\psi, i}$. By Proposition 11.31.4, MG($E$) holds. Apply it with $A = k$ to the set of the nonzero $c_{\psi, i}$ and to $g$ in case 1 or to $1/f'$ in case 2. This gives a good ring $R$ of corank $s$ of $E$ with parameters $(x, t)$, and $c_{\psi, i} = x^{a(\psi, i)}u_{\psi, i}$ with $u_{\psi, i} \in R^\times$. In case 1, $g = x^au$ with $a \notin \ell\mathbb{Z}^m$, as in Step 1 of the proof of Lemma 3.50.10. In case 2, $f' = x^{-b}v$ with $v \in R^\times$, $b \in \mathbb{N}^m \setminus \{0\}$ and $b \notin p\mathbb{Z}^m$, as in Step 3 of the proof of Proposition 3.50.13.

Step 3 (the chart). In case 1, apply Steps 2 to 4 of the proof of Lemma 3.50.10 with $(t_1, \dots, t_s)$ in the place of $t$. In Lemma 3.50.3 this takes $d = n$, $e = c = m$ and $g = (X'_1, \dots, X'_m, t_1, \dots, t_s)$, so $c + n = m + n = d + e$. The shift of Step 2 there replaces $y$ by $yx^c$, and each term $c_{\psi, i}y^i$ is then $c_{\psi, i}x^{-ic}(yx^c)^i$, so the coefficients stay monomials times units. In case 2, apply Steps 1 to 5 of the proof of Lemma 3.50.9 to $f'$ and the root $y$, with $(t_1, \dots, t_s)$ in the place of $t$. This takes $d = n$, $e = c = m + 1$ and the same $g$, so $c + n = m + 1 + n = d + e$, and the element $v - v_0$ lies in $\mathfrak{m}_R = (x, t)$. In both cases we get a good ring $S$ of corank $s$ of $F$ with parameters $(x', t)$ and $R \subseteq S$, such that each $x_i$ and $y$ are monomials in $x'$ times units of $S$. Lemma 11.29.4 is this chart for $\ell = p$ and $s = 1$.

Step 4 (the terms). By rule (D) each nonzero term is $c_{\psi, i}y^i = x'^{\gamma(\psi, i)}v_{\psi, i}$ with $v_{\psi, i} \in S^\times$. The terms of one $\psi$ have distinct values by Step 1, so their exponents $\gamma(\psi, i)$ are distinct.

Step 5 (the signs). For $\psi \in \Psi$ let $i_0 = i_0(\psi)$ be the index of the term of least value. Let $S_0$ be the set of the vectors $\gamma(\psi, i) - \gamma(\psi, i_0)$ with $i \ne i_0$, and of the vectors $\gamma(\psi, i_0)$ with $\nu(\psi) \ge 0$. The weight of $x'$ is positive on the first kind and at least $0$ on the second kind. Lemma 11.31.2 gives $S''$ with parameters $(x'', t)$ and $S \subseteq S''$. Each quotient $c_{\psi, i}y^i/c_{\psi, i_0}y^{i_0}$ with $i \ne i_0$ is then $x''^{b}v$ with $b \in \mathbb{N}^m \setminus \{0\}$, so it lies in $\mathfrak{m}_{S''}$. So
$$\psi = c_{\psi, i_0}y^{i_0}\Big(1 + \sum_{i \ne i_0}\frac{c_{\psi, i}y^i}{c_{\psi, i_0}y^{i_0}}\Big)$$
is a monomial in $x''$ times a unit of $S''$, with an exponent in $\mathbb{N}^m$ if $\nu(\psi) \ge 0$.

Step 6 ($A \subseteq S''$). Each nonzero $b_j$ has $\nu(b_j) \ge 0$, so $b_j \in S''$ by Step 5. So $B \subseteq S''$. An element of $B \setminus \mathfrak{q}$ has the value $0$, so it is a unit of $S''$ by rule (U). So $A \subseteq S''$. This proves MG($F$). Proposition 11.31.4 gives M($F$), and Lemma 3.45.6 gives local uniformization. $\square$

For $s = 1$ the theorem gives M($F$) from M($E$) for the steps of Lemma 3.50.10 and Proposition 3.50.13 without Theorem 3.47.2. The handbook proofs of those results pass through Proposition 3.50.7, and so through Theorem 3.47.2. For $s = 1$ and $\ell = p$ the hypotheses of part 1 are those of the Prop `Singularity.PropertyMRamifiedRadicalStep`: the transcendence degree $m + 1$, the rational rank $m$, rank one (Krull dimension $1$), the residue field $k$, M($E$), $\nu(g) \notin p\Gamma_E$, $F = E(\theta)$ and each extension of $\nu$ to $F$. So this route proves that Prop with no use of `Singularity.T3Assembly.RationalM`. The Lean proof `Singularity.T7RadicalStepM.propertyMRamifiedRadicalStep` (tamnd/singularity-lean#1128) follows this route.

**Corollary 11.31.7 (towers, Galois steps and the step of T7 in case R).** Let $(E, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$ and M($E$).

1. Let $E = E_0 \subseteq E_1 \subseteq \dots \subseteq E_N = F$ be finite extensions, with a valuation of $F$ that extends $\nu$, such that each step $E_{i+1}/E_i$ has one of the types (a) to (d) of Corollary 3.50.15. Then M($F$) holds.
2. Let $F/E$ be a finite Galois extension, with an extension of $\nu$ whose decomposition group $D$ has an order prime to $p$. Then M($F$) holds.
3. Let $a \in E \setminus E^p$, and let the step $E' = E(a^{1/p})/E$ be in case R. Then M($E'$) holds. So for a set $c$ of pairs of $\mathcal{C}(n, k)$ with $m \ge 1$ that is closed under steps, M goes up along each step $E(a^{1/p})/E$ with $E \in c$ if and only if it goes up along each such step in case D.

In each case $\nu$ has local uniformization on the top field.

This statement is not in Lean in this form. For $s = 1$ the first claim of part 3 is `Singularity.T7RadicalStepM.propertyMPthRootStepRamified` (tamnd/singularity-lean#1128), with no open Prop. For $s = 1$ the second claim of part 3 has the form of Theorem 11.8.7, statements 1 and 2, which is `Singularity.T7RadicalStepM.propertyMPthRootStep_iff_defect`, with no open Prop.

Status: result of this project, not in a journal. No outside referee has read this proof. Its cited input is [Ful93, Section 2.6] through Lemma 3.50.2, [Stacks] for the lifting of simple roots, and [Lan02, Chapter VI, Theorem 1.12 and Section 6] in part 2. Besides Theorem 11.31.6, it rests on Lemma 3.45.8 and on the proof of Corollary 3.50.11, part 1, results of this project that no outside referee has read, and on Theorem 11.3.6, part 1, which is classical. It does not use Theorem 3.47.2 or Target T5.

*Proof.* (1) By induction on $i$. Type (a), $E_i \subseteq E_{i+1} \subseteq E_i^h$: Lemma 3.45.8. Types (b) and (d): Theorem 11.31.6. Type (c), $\theta^\ell = g$ with $\ell \ne p$: if $\nu(g) \notin \ell\Gamma_{E_i}$, Theorem 11.31.6 applies. Otherwise the proof of Corollary 3.50.11, part 1, gives $\theta \in E_i^h$. That proof uses only fact (f) and the lifting of simple roots, so it holds in each corank. Then type (a) applies.

(2) Let $Z = F \cap E^h$. This is the decomposition field $F^D$ (Volume 3, Theorem 3.4.11, part 1), and M($Z$) holds by Lemma 3.45.8. The group $D$ is the Galois group of $F/Z$, and $\nu|_Z$ has one extension to $F$. Let $H \subseteq D$ be the set of the $\sigma$ such that $\sigma(y)/y$ has the residue $1$ for each $y \in F^\times$. It is a subgroup. Let $y \in F^\times$. The trace of $y$ from $F$ to $F^H$ is $y\sum_{\sigma \in H}\sigma(y)/y$, and the sum has the residue $|H|$, which is not $0$ in $k$ because $|H|$ divides $|D|$. So the trace has the value $\nu(y)$, and $\Gamma_F = \Gamma_{F^H}$. So $F/F^H$ is immediate, Galois with group $H$, and $\nu$ has one extension to $F$. By Volume 3, Proposition 3.4.14, part 2, and [Lan02, Chapter VI, Theorem 1.12], $|H| = [F : F^H]$ is the defect of $F/F^H$. Here we use that $\nu|_{F^H}$ has one extension to $F$, so the decomposition field of $F/F^H$ is $F^H$ and $F^H$ is the intersection of $F$ with the henselization of $F^H$ (Volume 3, Theorem 3.4.11, part 1). The defect is a power of $p$ (Volume 3, Theorem 3.1.4), and $|H|$ is prime to $p$. So $H = 1$. The map that sends $\sigma$ to the character $\nu(y) \mapsto$ (the residue of $\sigma(y)/y$) on $\Gamma_F/\Gamma_Z$ is well defined. Indeed, $\sigma(y)/y$ has the value $0$. If $\nu(y')$ and $\nu(y)$ have one class modulo $\Gamma_Z$, then $y' = yzu$ with $z \in Z^\times$ and $\nu(u) = 0$, so $\sigma(y')/y' = (\sigma(y)/y)(\sigma(u)/u)$, and $\sigma(u)/u$ has the residue $1$, because the residue of $u$ lies in $k$ and $\sigma$ fixes $k$. For the same reason the map is a homomorphism of $D$ into the abelian group of the homomorphisms $\Gamma_F/\Gamma_Z \to k^\times$, with the kernel $H = 1$. So $D$ is abelian. A composition series of $D$ gives a tower $Z = Z_0 \subseteq Z_1 \subseteq \dots \subseteq F$ of cyclic steps of prime degree $\ell \ne p$. The field $k$ contains the $\ell$-th roots of unity, so each step is $Z_{i+1} = Z_i(\theta)$ with $\theta^\ell \in Z_i$ [Lan02, Chapter VI, Section 6]. This is type (c), and part 1 gives M($F$).

(3) By Theorem 11.3.6, part 1, which uses only rank one and a perfect residue field, $(\Gamma_{E'} : \Gamma_E) = p$. Let $y \in E'$ with $\nu(y) \notin \Gamma_E$. As in the proof of Corollary 3.50.11, part 2, $E' = E(y)$ and $\nu(y^p) \notin p\Gamma_E$. Theorem 11.31.6, part 1, with $\ell = p$ and $g = y^p$ gives M($E'$). The last sentence follows, because each step is in case R or in case D. $\square$

Part 3 is the analog of Proposition 11.8.3 and Theorem 11.8.7 for each corank. It moves the property M and not a good ring. The case D steps stay open for $s \ge 2$. For $s = 1$ Theorem 11.29.6 gives a good ring above each unobstructed step of case D, and Corollary 11.27.4 gives M above each step over the fields of Corollary 6.10.17, given the claims that it names. The charts of Lemmas 11.29.4 and 11.29.5 work for each corank with the same proofs. They give a good ring of corank $s$ above the step, but by Proposition 11.31.5 such a ring gives M only with M of a rational field $k(x, t)$ with $s$ elements $t$.

The same Steps 1 to 6, with Lemma 3.45.17 and Lemma 6.16.1 in the place of the finite step, show that M goes up along value-transcendental adjunctions in each corank (Theorem 9.84.1).

### Tame extensions that are not Galois

**Proposition 11.31.8 (tame extensions, up to a descent).** Let $(E, \nu) \in \mathcal{C}(n, k)$ with $m \ge 1$ and M($E$), and let $F/E$ be finite, with an extension of $\nu$, such that $[F^h : E^h]$ is prime to $p$. Then there is a field $G$ with $E \subseteq G \subseteq F^h$ and these properties: $G/E$ is a tower of steps of type (c) of Corollary 3.50.15, M($G$) holds, $G^h = F^h$, and M($FG$) holds for the compositum $FG \subseteq F^h$, which is finite over $F$. So M($F$) holds if Question 3.59.15 has a positive answer for $F \subseteq FG \subseteq F^h$, and in particular if $G \subseteq F$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Its cited input is that of Corollary 11.31.7, part 1.

*Proof.* The residue fields are $k$, so $[F^h : E^h] = e \cdot d$ with $e = (\Gamma_F : \Gamma_E)$ and the defect $d$ (Volume 3, Proposition 3.4.14, part 2). The defect is a power of $p$ (Volume 3, Theorem 3.1.4), so $d = 1$ and $[F^h : E^h] = e$ is prime to $p$. Write $\Gamma_F/\Gamma_E$ as a sum of cyclic groups of orders $e_1, \dots, e_q$, generated by the classes of $\nu(y_1), \dots, \nu(y_q)$ with $y_j \in F$. Then $e_j\nu(y_j) = \nu(g_j)$ with $g_j \in E$, and $y_j^{e_j} = g_jw_j$ with $\nu(w_j) = 0$. Let $c_j \in k^\times$ be the residue of $w_j$. The polynomial $X^{e_j} - w_j/c_j$ has the simple residue root $1$, because $p \nmid e_j$, so it has a root $\rho_j \in F^h$ with the residue $1$ (fact (f) and [Stacks]). Let $\theta_j = y_j/\rho_j \in F^h$. Then $\theta_j^{e_j} = c_jg_j \in E$ and $\nu(\theta_j) = \nu(y_j)$. Let $G = E(\theta_1, \dots, \theta_q) \subseteq F^h$. Adjoining $\theta_j^{e_j/\ell_1}$, then $\theta_j^{e_j/(\ell_1\ell_2)}$, and so on, for the prime factors $\ell_i$ of $e_j$, gives a tower of steps of type (c). So M($G$) holds by Corollary 11.31.7, part 1. The group $\Gamma_G$ contains $\Gamma_E$ and each $\nu(\theta_j)$, so $\Gamma_G \supseteq \Gamma_F$, and $\Gamma_G \subseteq \Gamma_{F^h} = \Gamma_F$. So $G^h \subseteq F^h$ and $[G^h : E^h] \ge e = [F^h : E^h]$ (Volume 3, Corollary 2.1.3). So $G^h = F^h$. The field $FG$ is finite over $G$ and lies in $G^h$, so M($FG$) holds by Lemma 3.45.8. $\square$

Example 11.31.17 is a cubic extension of this kind with $[F^h : E^h] = 2$. Its Galois closure has M by Corollary 11.31.7, part 2, but along this route $F$ itself needs the descent. In that example $F$ has M by another route, because it has a full good ring of corank $2$.

### The reduction for $\Gamma \cong \mathbb{Z}^m$ and $s = 2$

**Definition 11.31.9 (the class $\mathcal{P}_m$ and four statements).** Let $m \ge 1$.

1. $\mathcal{P}_m$ is the class of the pairs $(F, \nu) \in \mathcal{C}(m + 2, k)$ with $\Gamma_F \cong \mathbb{Z}^m$.
2. Let $(F, \nu) \in \mathcal{P}_m$. A *T5 field* of $F$ is a subfield $K = k(x, t_1, t_2) \subseteq F$ such that $F/K$ is finite, $(x, t_1, t_2)$ are data of Target T5 for $(K, \nu|_K)$ (Definition 9.1.1), and $\Gamma_K = \Gamma_F$.
3. T5-M($m$) is the statement: M($K$) holds for all data of Target T5 with this $m$, with $\lambda_2$ finite or infinite.
4. IGU($m$) is the statement: for each $(F, \nu) \in \mathcal{P}_m$ and each T5 field $K$ of $F$ with $F/K$ separable, M($K$) gives M($F$).
5. GR($m$) is the statement: each $(F, \nu) \in \mathcal{P}_m$ has a full good ring of corank $2$.

This statement is not in Lean. The data of Target T5 are `Singularity.T5Data`, and T5-R is the Prop `Singularity.PropertyMSecondLevel`.

Status: a definition of this project.

T5-M($m$) is T5-R (Definition 9.1.4) together with the case $\lambda_2 = \infty$. By the remark after Definition 9.1.4, that case follows from Proposition 9.3.2 and Proposition 3.45.10, which are claims of this project. The letters IGU stand for "immediate going up".

**Proposition 11.31.10 (extensions of a T5 field).** Let $(F, \nu) \in \mathcal{P}_m$, and let $K$ be a T5 field of $F$.

1. $F/K$ is immediate, and $[F^h : K^h] = p^a$ with $a \ge 0$.
2. $F \subseteq K^h$ if and only if $a = 0$. In that case M($K$) gives M($F$).
3. If $[F : K] < p$, then $a = 0$.
4. If $\lambda_1 = \lambda_2 = \infty$ and $F/K$ is separable, then $a = 0$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 4 uses (M1) of Section 3.55, with its cited input [Kuh10, Theorem 1.1] through Volume 5, Corollary 4.5.6. Parts 1 to 3 have no cited input beyond Volume 3.

*Proof.* (1) $\Gamma_K = \Gamma_F$ and both residue fields are $k$. By Volume 3, Proposition 3.4.14, $F^h = K^hF$ and $[F^h : K^h]$ is the defect, a power of $p$ (Volume 3, Theorem 3.1.4). (2) If $a = 0$, then $F \subseteq F^h = K^h$. The converse is clear. Lemma 3.45.8 gives M($F$). (3) $[F^h : K^h] = [K^hF : K^h] \le [F : K] < p$. (4) Apply Lemma 3.55.2 with $\Omega_1 = F^h$, $B = K_0 = k(x)$, $N = h_{F^h}(K)$ and $M = F^h$, as in the proof of Proposition 3.55.3, part 2. Hypothesis 1 holds as there, because $F/K$ is finite and separable. For hypothesis 2: $\lambda_1 = \infty$ makes $K_0$ dense in $K_0(t_1)$, $\lambda_2 = \infty$ makes $K_0(t_1)$ dense in $K$, and (M2) makes $K$ dense in $N$. Hypothesis 3 is (M1), and $F^h/K_0$ is immediate. So $F^h = N = K^h$. $\square$

In part 4 the pair is in the complete case, and [KK09, Theorem 1.5] already gives local uniformization. So a defect $a \ge 1$ needs $\lambda_1 < \infty$ or $\lambda_2 < \infty$.

**Proposition 11.31.11 (IGU from T5-HR and a descent).** Let $m \ge 1$. Assume T5-M($m$), Target T5-HR (Definition 9.1.5) for all data with this $m$, and a positive answer to Question 3.59.15 for the fields of $\mathcal{P}_m$. Then IGU($m$) holds.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is conditional on its three hypotheses, which are open.

*Proof.* Let $(F, \nu) \in \mathcal{P}_m$ and let $K$ be a T5 field of $F$. Take $\hat K$, $N_2 = h(K) \subseteq \hat K$ and $\tilde\Omega$ as in Definition 9.1.5 for the data of $K$. By fact (a) there is an embedding of $K^h$ onto $N_2$ over $K$. The field $F^h = K^hF$ is finite over $K^h$, so this embedding extends to an embedding $\iota$ of $F^h$ in $\tilde\Omega$, and $\iota$ respects the valuations, because $N_2$ is henselian. Let $L = \iota(F^h)$. Then $[L : N_2] < \infty$, and $L/N_2$ is immediate by Proposition 11.31.10, part 1. T5-HR gives $t'_1, t'_2 \in L$ with $L = h(k(x, t'_1, t'_2))$ inside $L$. Let $F' = k(x, t'_1, t'_2)$. By Lemma 9.6.5, part 1, these are data of Target T5, so M($F'$) holds by T5-M($m$). The field $L$ is algebraic over $F'$ and over $\iota(F)$, and both are finitely generated over $k$. So $F'' = F' \cdot \iota(F) \subseteq L$ is finite over $F'$ and over $\iota(F)$. Lemma 9.6.5, part 2, gives M($F''$). Here $\iota(F) \subseteq F'' \subseteq L = \iota(F)^h$, and Question 3.59.15 gives M($\iota(F)$), so M($F$). $\square$

The proof does not use that $F/K$ is separable. This is the descent that the remark after Lemma 9.6.5 asks for: T5-HR moves the generators $t$ into $L$, and Question 3.59.15 brings M back to $F$. When $\tau_x(F) = 2$, Question 3.59.15 and T5-M($m$) are not needed: (HR-R) and T5-R give M($F$) and a T5 field $K'$ with $F \subseteq K'^h$ (Corollary 9.60.8).

**Theorem 11.31.12 (the reduction).** Let $m \ge 1$.

1. Each $(F, \nu) \in \mathcal{P}_m$ has a T5 field $K$ with $F/K$ separable. Each $x_1, \dots, x_m \in F$ whose values are a basis of $\Gamma_F$ is a part of the data of such a field.
2. Assume T5-M($m$). For $(F, \nu) \in \mathcal{P}_m$ these statements are equivalent: (a) M($F$); (b) $F$ has a full good ring of corank $2$; (c) $F \subseteq K^h$ for a T5 field $K$ of $F$.
3. These statements are equivalent: (a) M($F$) for each $(F, \nu) \in \mathcal{P}_m$; (b) T5-M($m$) and IGU($m$); (c) T5-M($m$) and GR($m$).
4. Let $m = 2$. Assume T5-R for all data with $m = 2$, and assume IGU(2) or GR(2). Then M($F$) holds and $\nu$ has local uniformization for each pair $(F, \nu) \in \mathcal{C}(4, k)$ with $\Gamma_F \cong \mathbb{Z}^2$. With Proposition 11.9.2 this gives kernel K3 for each pair of $\mathcal{C}(4, k)$ with $r \le 2$ and a finitely generated value group.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1 to 3 have the cited input of Lemma 11.31.3 and Proposition 11.31.5, that is, [Ful93, Section 2.6], [Mat], [EGA4] and [Stacks]. Part 4 also rests on Proposition 9.3.2, with its cited input Theorem 3.47.2, part 3, and on Proposition 3.45.10, through the case $\lambda_2 = \infty$ of T5-M(2). These are claims of this project, and no outside referee has read them. T5-R with $m = 2$ is open in the cell 4 of Chapter 9. The proofs of (a) $\Rightarrow$ (b) $\Rightarrow$ (c) of part 2 do not use T5-M($m$). With a unit change of the parameters, the T5 field in (c) can be taken to contain any given value basis $x$ (Theorem 9.77.2).

*Proof.* (1) $\Gamma_F$ is free of rank $m$ (Lemma 3.55.6, part 4). Let $\nu(x_1), \dots, \nu(x_m)$ be a basis. Their classes are a basis of $\Gamma_F/p\Gamma_F$, so $x$ is $p$-independent (Lemma 3.55.4). By Lemma 3.55.5, parts 3 and 2, with $n = m + 2$, there are $t_1, t_2 \in F$ such that $(x, t_1, t_2)$ is a $p$-basis and a separating transcendence basis of $F/k$. Let $K = k(x, t)$, so $F/K$ is finite and separable. The value group of $K_0 = k(x)$ is $\Gamma_F$, so $K_0 \subseteq K_0(t_1) \subseteq K \subseteq F$ are immediate, and $\nu$ has rank one on $K$. So $(x, t_1, t_2)$ are data of Target T5 for $K$, and $\Gamma_K = \Gamma_F$. This is the argument of Proposition 3.55.7, part 2, with two elements $t$.

(2) (a) gives (b) by Lemma 11.31.3, because $\Gamma_F$ is finitely generated. (b) gives (c) by Proposition 11.31.5: $E' = k(x, t)$ is a T5 field of $F$, and $F \subseteq E'^h$. (c) gives (a): T5-M($m$) gives M($K$), and Lemma 3.45.8 gives M($F$).

(3) The T5 fields with $\Gamma_K \cong \mathbb{Z}^m$ lie in $\mathcal{P}_m$, so (a) gives T5-M($m$), and it gives IGU($m$) at once. It gives GR($m$) by Lemma 11.31.3. (b) gives (a) by part 1. (c) gives (a) by part 2.

(4) T5-M(2) is T5-R with $m = 2$ and the case $\lambda_2 = \infty$, which follows from Proposition 9.3.2 and Proposition 3.45.10 (the remark after Definition 9.1.4). A pair of $\mathcal{C}(4, k)$ with $\Gamma_F \cong \mathbb{Z}^2$ lies in $\mathcal{P}_2$. Part 3 gives M($F$), and Lemma 3.45.6 gives local uniformization. A pair of $\mathcal{C}(4, k)$ with $r \le 2$ has $r \ge 1$, because $\nu$ is not trivial. If its value group is finitely generated, it is $\mathbb{Z}$ or $\mathbb{Z}^2$ (Lemma 3.55.6, part 4). Proposition 11.9.2 treats $\mathbb{Z}$. $\square$

In part 2 the word full matters. A good ring of corank $2$ that is not full lies over a field $k(x, t)$ whose value group can be larger than $\Lambda_S$, and such a field is not a T5 field. Part 2 says that M of a pair of $\mathcal{P}_m$ is a henselian rationality inside the field: the generators $t$ must lie in $F$. The direction from M to this henselian rationality needs no T5-M (Theorem 9.77.2). It needs only one state of $F$ in which the elements of a value basis are monomials (Theorem 9.88.6). The converse direction uses T5-M. On the purely transcendental fields of $\mathcal{P}_m$, M is equivalent to M on all fields of $\mathcal{P}_m$ with a state, and it implies T5-M($m$) (Theorem 9.88.13). T5-HR asks for the same thing inside $F^h$, and Proposition 11.31.11 shows the price of the difference. An immediate purely inseparable step $F = K(a^{1/p})$ over a T5 field is not a separable extension of $K$. By part 1, $F$ has another T5 field $K'$ with $F/K'$ separable, so IGU($m$) still applies to it.

### The smallest open statement

**Problem 11.31.13 (a good ring above a defect step in corank $2$).**

1. Prove GR(2): each pair $(F, \nu) \in \mathcal{C}(4, k)$ with $\Gamma_F \cong \mathbb{Z}^2$ has a full good ring of corank $2$.
2. The first case. Let $(x_1, x_2, t_1, t_2)$ be data of Target T5 with $m = 2$, let $K = k(x, t)$, let $f \in K$, and let $F = K(\theta)$ with $\wp(\theta) = f$ be in case 3 (defect) of Proposition 3.50.12. Show that $F$ has a full good ring of corank $2$.

Status: open. This statement is not in Lean.

By Theorem 11.31.12, part 2, given T5-M(2), part 2 is equivalent to M($F$) and to $F \subseteq K'^h$ for a T5 field $K'$ of $F$, and part 1 together with T5-R gives K3 for $\Gamma \cong \mathbb{Z}^2$. By Proposition 11.31.10, part 4, the defect in part 2 needs $\lambda_1 < \infty$ or $\lambda_2 < \infty$. If $\lambda_1 = \infty$ or $\lambda_2 = \infty$, then part 2 holds with no hypothesis, because the step is separable (Corollary 9.60.11, part 2, and Lemma 11.31.3). So part 2 is open only when both distances are finite. Part 2 also holds with no hypothesis when $K = k(x', s, f)$ for a value basis $x'$ of $K$ and an element $s \in K$. Then $F = k(x', s, \theta)$ is a field of data of Target T5, so it has a full good ring of corank 2 (Example 9.91.17). We do not know whether a defect step of this form exists. Among the Artin-Schreier steps over a T5 field, part 2 is the only case that this section does not do: a split step lies in $K^h$ (Proposition 11.31.10, part 2), and a ramified step keeps M (Theorem 11.31.6). Part 2 is the analog of Problem 3.50.20 for $s = 2$. The immediate purely inseparable step of case D is the other step of degree $p$ that stays open. For $s = 1$ Section 11.29 treats it through Theorem 11.29.6, and Problem 11.29.17, the obstructed case, is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17). We do not prove that part 2 gives part 1.

### Examples

**Example 11.31.14 (the base field).** Let $(F_0, \nu)$ be the pair of Example 13.8.9: $F_0 = k(x_1, x_2, y_1, y_2)$ with $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$ and $y_1, y_2 \mapsto \varphi_1, \varphi_2 \in tk[[t]]$. Then $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$, and $(F_0, \nu) \in \mathcal{P}_2$. The ring $R = k[x, y]_{(x, y)}$ is a full good ring of corank $2$ with parameters $(x_1, x_2, y_1, y_2)$: a polynomial with a nonzero constant term has the value $0$, and each parameter has a positive value, so $\nu$ dominates $R$. By Proposition 11.31.5, $(x_1, x_2, y_1, y_2)$ are data of Target T5, and $F_0$ is its own T5 field. Here $\lambda_1 = \lambda_2 = \infty$, because $k(x_1, x_2)$ is dense in $F_0$. So M($F_0$) is the case $\lambda_2 = \infty$ of T5-M(2), which follows from the claims Proposition 9.3.2 and Proposition 3.45.10 (the remark after Definition 9.1.4). Local uniformization is known by Corollary 13.8.6, with no claim.

**Example 11.31.15 (a Kummer step with $\ell = 3$).** Let $F_0$, $\nu$ and $R$ be as in Example 11.31.14, with $p$ arbitrary. Let $g = x_1x_2^2(1 + y_1)$, so $\nu(g) = 1 + 2\sqrt 2 \notin 3\Gamma$, and let $F = F_0(\theta)$ with $\theta^3 = g$. Here $a = (1, 2)$ and $u = 1 + y_1$. The kernel vector is $r = (1, 2, -3)$, and we take $\beta_1 = (1, 0, 0)$ and $\beta_2 = (0, 1, -1)$, as in Example 3.50.17. Then $x'_1 = x_1$ and $x'_2 = x_2/\theta$, with $\nu(x'_2) = (\sqrt 2 - 1)/3 > 0$, and
$$x_2 = x'_1x'^3_2u, \qquad \theta = x'_1x'^2_2u.$$
The chart of Step 3 of Theorem 11.31.6 gives the good ring $S$ of corank $2$ with parameters $(x'_1, x'_2, y_1, y_2)$. It is full: $\Lambda_S = \mathbb{Z} + \mathbb{Z}(\sqrt 2 - 1)/3$ contains $\sqrt 2$ and $(1 + 2\sqrt 2)/3$, so it is $\Gamma_F$. Let $\varphi = x_1^4 + \theta x_2^2$. In the basis of powers its coefficients are $x_1^4$ at $\theta^0$ and $x_2^2$ at $\theta^1$, and on $S$
$$\varphi = x'^4_1 + x'^3_1x'^8_2u^3.$$
The first term has the value $4$ and the second the value $(1 + 8\sqrt 2)/3$. The difference of the exponents is $(-1, 8)$, with the weight $(8\sqrt 2 - 11)/3 > 0$. The sign chart with $\beta''_1 = (1, -7)$ and $\beta''_2 = (-1, 8)$ has the determinant $1$ and the weights $(10 - 7\sqrt 2)/3 > 0$ and $(8\sqrt 2 - 11)/3 > 0$. Then $x'_1 = x''^8_1x''^7_2$ and $x'_2 = x''_1x''_2$, and
$$\varphi = x''^{32}_1x''^{28}_2(1 + x''_2u^3).$$
So $\varphi$ is a monomial times a unit of the good ring with parameters $(x''_1, x''_2, y_1, y_2)$.

**Example 11.31.16 (a ramified Artin-Schreier step, $p = 2$).** Let $p = 2$, let $F_0$, $\nu$ and $R$ be as in Example 11.31.14, and let
$$f = \frac{1}{x_1^2x_2^4} + \frac{y_1}{x_1x_2^2}.$$
Then $\nu(f) = -(2 + 4\sqrt 2) \in 2\Gamma$, so Step 1 of the proof of Theorem 11.31.6 needs the shift $a_0 = 1/(x_1x_2^2)$. We get $f' = f - \wp(a_0) = (1 + y_1)/(x_1x_2^2)$, with $\nu(f') = -(1 + 2\sqrt 2) \notin 2\Gamma$, and $b = (1, 2) \notin 2\mathbb{Z}^2$. Let $\theta$ be a root of $X^2 - X - f$, let $F = F_0(\theta)$, and let $z = 1/(\theta - a_0)$, so $\nu(z) = 1/2 + \sqrt 2$. The kernel vector is $r = (1, 2, -2)$, with $\beta_1 = (0, -1, 1)$ and $\beta_2 = (0, 1, 0)$ of the weights $1/2$ and $\sqrt 2$. So $x'_1 = z/x_2$, $x'_2 = x_2$ and $\zeta = x_1x_2^2z^{-2} = (1 + y_1)/(1 - x'_1x'_2)$, a unit. Then $x_1 = x'^2_1\zeta$, $x_2 = x'_2$ and $z = x'_1x'_2$. The chart gives a good ring $S$ of corank $2$ with parameters $(x'_1, x'_2, y_1, y_2)$, and it is full, because $\Lambda_S = \tfrac12\mathbb{Z} + \mathbb{Z}\sqrt 2 = \Gamma_F$. The generator is a monomial times a unit:
$$\theta = x'^{-2}_1x'^{-2}_2\zeta^{-1}(1 + x'_1x'_2\zeta).$$

**Example 11.31.17 (a tame cubic that is not Galois).** Let $p \ne 2$, let $F_0$ and $\nu$ be as in Example 11.31.14, and let $F = F_0(\alpha)$ with $\alpha^3 - \alpha^2 = x_1$. The polynomial $X^3 - X^2 - x_1$ has the degree $1$ in $x_1$, so it is irreducible over $k(x_1)$ by the lemma of Gauss, and so over the purely transcendental extension $F_0$. Its discriminant is $-x_1(4 + 27x_1)$. Over $F_0^h$ it has the root with the residue $1$, by Hensel's lemma, because $f(1) = -x_1$ and $f'(1) = 1$. The other two roots have the value $1/2$: with $x_1 = -\eta^2$ they are $\alpha = \pm\eta W$ with $W^2(1 \mp \eta W) = 1$ and $W = 1 + \eta/2 + \dots$, up to the signs. So $\nu$ has exactly two extensions to $F$. Take the extension with $\nu(\alpha) = 1/2$. Then $F \not\subseteq F_0^h$, $[F^h : F_0^h] = 2$, and $\Gamma_F = \tfrac12\mathbb{Z} + \mathbb{Z}\sqrt 2$. Proposition 11.31.8 applies: $\theta = \alpha\sqrt{1 - \alpha} \in F^h$, with the root of residue $1$, has $\theta^2 = \alpha^2(1 - \alpha) = -x_1$. So $G = F_0(\theta) = F_0(\sqrt{-x_1})$ has M by Theorem 11.31.6, $G^h = F^h$, and M($FG$) holds. The Galois closure $\tilde F = F(\sqrt{-x_1(4 + 27x_1)})$ lies in $F^h$, because $4 + 27x_1$ has the residue $4 \ne 0$. Its decomposition group has the order $[F^h : F_0^h] = 2$, prime to $p$, so M($\tilde F$) holds by Corollary 11.31.7, part 2. Along this route M($F$) still needs Question 3.59.15. But here $F$ has M by the argument of Example 11.31.14. The elements $\alpha, x_2, y_1, y_2$ generate $F$, because $x_1 = \alpha^3 - \alpha^2$, so they are algebraically independent. Their values $1/2$ and $\sqrt 2$ are a basis of $\Gamma_F$, and $\nu(y_1), \nu(y_2) > 0$. So $k[\alpha, x_2, y_1, y_2]_{(\alpha, x_2, y_1, y_2)}$ is a full good ring of corank $2$ of $F$, $F$ is its own T5 field, and $\lambda_1 = \lambda_2 = \infty$, because $y_1$ and $y_2$ are limits of polynomials in $x_1 \in k(\alpha)$. So M($F$) is again the case $\lambda_2 = \infty$ of T5-M(2). All the statements M of this example rest on M($F_0$) or on this case, and so on the claims Proposition 9.3.2 and Proposition 3.45.10. Local uniformization on $F$ is known with no claim: $F$ lies in the completion of $k(\alpha, x_2)$, so the pair is in the complete case and [KK09, Theorem 1.5] applies.

### Exercises

1. Let $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt 2$. Make $x_1^3 + x_2^2$ a monomial times a unit by the sign chart of Lemma 11.31.2 with $\beta = (3, -2), (-1, 1)$. Hint: the weights are $3 - 2\sqrt 2$ and $\sqrt 2 - 1$, and $e_1 = \beta_1 + 2\beta_2$, $e_2 = \beta_1 + 3\beta_2$.
2. In case 1 of Theorem 11.31.6, show that $X^\ell - g$ is irreducible over $E$ and that the values $\nu(c_i\theta^i)$ of the nonzero terms lie in distinct classes of $\Gamma_F/\Gamma_E$. Hint: Volume 3, Corollary 2.1.3.
3. In Example 11.31.17, show that $\nu$ has exactly two extensions to $F$, and find their ramification indices. Hint: one root lies in $F_0^h$, and the other two are conjugate over $F_0^h$.
4. Prove Theorem 11.31.12, part 1, in detail, and check it for Example 11.31.14. Hint: Lemmas 3.55.4 and 3.55.5.
5. In Example 11.31.16, show that $f = x^{-(2, 4)}(1 + y_1x_1x_2^2)$, so its exponent lies in $2\mathbb{Z}^2$ and Lemma 3.50.9 does not apply to $f$. Then check the formula for $\theta$. Hint: $\theta = 1/z + a_0$.

### What this section does not prove

- It does not prove K3 for $\Gamma \cong \mathbb{Z}^2$, not even given T5-R. GR(2), or IGU(2), is open (Problem 11.31.13).
- It does not prove that M goes up along an Artin-Schreier step with defect, or along an immediate purely inseparable step, for $s \ge 2$.
- It does not prove that M goes up along a tame extension that is not Galois. Proposition 11.31.8 needs Question 3.59.15.
- It does not treat the pairs of the cell 5 whose value group is not finitely generated. They have no full good ring, and Theorem 11.31.12 needs $\Gamma \cong \mathbb{Z}^m$.
- It does not prove T5-R or T5-HR, and it does not answer Question 3.59.15.
- It does not give a new pair with local uniformization. Its examples are in the complete case, where [KK09, Theorem 1.5] applies.
- It does not prove that a good ring of corank $s \ge 2$ gives M. Proposition 11.31.5 needs M of the rational field below it.

### Status

- Lemmas 11.31.2 and 11.31.3, Propositions 11.31.4, 11.31.5, 11.31.8, 11.31.10 and 11.31.11, Theorems 11.31.6 and 11.31.12, Corollary 11.31.7 and the examples are results of this project, not in a journal. No outside referee has read these proofs. Most of them carry the proofs of Section 3.50 to the corank $s$. Their cited input is [Ful93, Section 2.6] through Lemma 3.50.2, [Mat], [EGA4] and [Stacks] through Proposition 3.50.5, [Lan02] in Corollary 11.31.7, part 2, and [Kuh10, Theorem 1.1] through (M1) in Proposition 11.31.10, part 4.
- Theorem 11.31.6 and Corollary 11.31.7 do not use Theorem 3.47.2, Target T5 or any open statement. They rest on results of Sections 3.45 and 3.50 and on Proposition 11.31.4, results of this project that no outside referee has read. The statements M in Examples 11.31.14 and 11.31.17 rest on the case $\lambda_2 = \infty$ of T5-M(2), and so on the claims Proposition 9.3.2 and Proposition 3.45.10. Theorem 11.31.12, part 4, is conditional on T5-R with $m = 2$, which is open in the cell 4 of Chapter 9, on IGU(2) or GR(2), which is open, and on the claims Proposition 9.3.2 and Proposition 3.45.10. Proposition 11.31.11 is conditional on T5-HR and on Question 3.59.15.
- Problem 11.31.13 is open.
- The identities of Examples 11.31.15, 11.31.16 and 11.31.17, the sign chart of Exercise 1, the counts $c + n = d + e$ of the charts for $m \le 4$ and $s \le 3$, and the identity $f - \wp(a_0) = f'$ over $\mathbb{F}_p$ for $p \in \{2, 3, 5, 7\}$ were checked by a computer with sympy. This check is part of this project. It is not an outside referee.
- For $s = 1$, the form M of Theorem 11.31.6, part 1, with $\ell = p$, and of Corollary 11.31.7, part 3, is in Lean with no open Prop (`Singularity.T7RadicalStepM.propertyMRamifiedRadicalStep` and `Singularity.T7RadicalStepM.propertyMPthRootStepRamified`, tamnd/singularity-lean#1128). Definition 11.31.1, parts 1 and 2, for a full good ring of corank 2, is in Lean (tamnd/singularity-lean#1153). Lemma 11.31.3 is in Lean for $s = 2$, $A = k$ and a set $Z$ whose values form a basis of $\Gamma_F$, with exponents in $\mathbb{Z}^m$ (`Singularity.T5FullGoodRing.exists_isFullGoodRingTwo`, tamnd/singularity-lean#1185). The rest of this section is not in Lean. Good rings of corank $1$ are `Singularity.IsGoodRing`, M is `Singularity.HasPropertyM`, the data of Target T5 are `Singularity.T5Data`, and the step from M to local uniformization is `Singularity.hasLocalUniformization_of_hasPropertyM`.

### Notes and references

- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Section 2.6, through Lemma 3.50.2, in Lemmas 11.31.2 and 11.31.3 and in the charts of Theorem 11.31.6.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: through Steps 1 to 4 of Proposition 3.50.5, in Proposition 11.31.5, and through Lemma 3.55.5 ($p$-bases, Section 26), in Theorem 11.31.12, part 1.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: Sections 17.6 and 18.5, through Steps 4 and 6 of Proposition 3.50.5, in Proposition 11.31.5.
- [Stacks] The Stacks project. Used: étale ring maps and henselian local rings, through Proposition 3.50.5, and the lifting of simple roots, in Corollary 11.31.7 and Proposition 11.31.8.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through the facts (a), (b) and (f) of Section 3.45, the henselization. Mentioned: the defect and the fundamental equality, in Propositions 11.31.8 and 11.31.10.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Mentioned: Theorem 1.5, the complete case, in the introduction, in Proposition 11.31.10 and in Examples 11.31.14 and 11.31.17.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697 to 5727, arXiv 1003.5678. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6 and (M1) of Section 3.55, in Proposition 11.31.10, part 4.
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter VI, Theorem 1.12 (natural irrationalities), and Chapter VI, Section 6 (cyclic extensions and Kummer theory), in Corollary 11.31.7, part 2.
- The good rings of corank $s$, the form MG and the reduction are devices of this section. They carry the toric charts of Section 3.50 to the corank $s$. We do not claim that the ideas are new: the monomial form of a finite set on a regular local ring and the tame part of a Galois extension are standard. Theorem 11.31.12 is a bookkeeping of the open pieces, and it adds no new pair with local uniformization.
