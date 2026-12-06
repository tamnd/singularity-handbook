---
title: "M along value-transcendental adjunctions and the padding of F_ex"
nodes: []
sources: [Ful93, Kap42, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## M along value-transcendental adjunctions and the padding of $F_{ex}$

Sections 9.79 and 9.81 close many routes to M($F_{ex}$). Each closed route asks for a base inside $F_{ex}$ and a step from the base to $F_{ex}$ that keeps M. The handbook has four kinds of such steps. M goes up inside the henselization (Lemma 3.45.8), along a dense purely transcendental extension (Proposition 3.45.10), along a step of transcendental type (Theorem 3.58.7), and along the ramified steps of Theorem 11.31.6. The first and the last are algebraic. The second and the third are immediate.

This section studies a fifth kind of step. Let $K$ be a valued function field with M($K$), and let $y$ be an element whose value is not in the rational span of the values of $K$. We call such an element value-transcendental over $K$. The extension $K(y)/K$ is transcendental, and it is not immediate, because the value group grows. So none of the four results applies to it. Does M go up from $K$ to $K(y)$?

The answer is yes, in each transcendence defect (Theorem 9.84.1). The proof follows Steps 1 to 6 of the proof of Theorem 11.31.6. A polynomial extension of a good ring takes the place of the finite step, and the Gauss valuation of Lemma 6.16.1 gives the leading terms. For the field $F_{ex}$ of Setting 9.71.6 we get three consequences.

- Padding. Let the choices of Setting 9.71.6 lie in a direct summand $\Gamma_0$ of $\Gamma$ that contains $\gamma_1$. Then $F_{ex}$ is a field $F_{ex}$ of smaller dimension, with value-transcendental monomials adjoined. So M of the smaller field gives M($F_{ex}$) (Proposition 9.84.6). The kernel case of the monomial bases of Section 9.79 is such a padding (Corollary 9.84.7).
- No base case below $m = 2$. Setting 9.71.6 cannot be met with $m = 1$ (Proposition 9.84.8). So the reduction by padding ends at fields with $m = 2$, and there it is M($F_{ex}$) itself.
- No obstruction from Theorem 9.77.2. The field $F_{ex}$ has a full good ring of corank 2, and both conclusions of Theorem 9.77.2 hold at its value basis $x$ without M (Proposition 9.84.9).

We also show that a value-transcendental datum of Theorem 9.4.6, which we call a flag, gives M (Corollary 9.84.3), and we find the shape of a flag at $m = 2$ (Proposition 9.84.4 and Remark 9.84.5). Remarks 9.84.10 and 9.84.11 record what the results say about other approaches to M($F_{ex}$). Example 9.84.12 treats the smallest choice.

This section does not decide M($F_{ex}$). Section 9.92 proves it for $m = 2$ (Theorem 9.92.5). With Proposition 9.84.6 this gives M($F_{ex}$) for the paddings of fields with $m = 2$ (Remark 9.92.12).

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, as in Section 11.31. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1: the pairs $(F, \nu)$ where $F/k$ is a function field of transcendence degree $n$ and $\nu$ is a valuation of $F/k$ of rank one with the residue field $k$. For such a pair the group $\Gamma_F$ is not zero, so $\operatorname{rr}\Gamma_F \ge 1$ (the text after Definition 11.1.1). We use the good rings of corank $s$, the full good rings, the map $w$, the group $\Lambda_S$ and the form MG of Definition 11.31.1, and the property M of Definition 3.45.3. By Proposition 11.31.4, M($F$) and MG($F$) are equivalent for each $(F, \nu) \in \mathcal{C}(n, k)$. For a tuple $u = (u_1, \dots, u_N)$ and $a \in \mathbb{Z}^N$ we write $u^a = u_1^{a_1} \cdots u_N^{a_N}$.

Value-transcendental elements. Let $(K, \nu)$ be a valued field with real values, and let $(L, \nu)$ be a valued field with real values that contains $(K, \nu)$ as a valued subfield. We identify $\Gamma_K \otimes \mathbb{Q}$ with the rational span $\mathbb{Q}\Gamma_K$ of $\Gamma_K$ in $\mathbb{R}$. Let $J$ be a finite set that is not empty. A family $y = (y_j)_{j \in J}$ of elements of $L^\times$ is *value-transcendental over $K$* if its values $w_j = \nu(y_j)$ have this property: $c \in \mathbb{Z}^J$ and $c \cdot w \in \Gamma_K \otimes \mathbb{Q}$ give $c = 0$. This is the hypothesis of Lemma 6.16.1. In words, the values $w_j$ are linearly independent over $\mathbb{Q}$ modulo $\mathbb{Q}\Gamma_K$. In particular each $w_j$ is not zero.

Flags. Let $(F, \nu)$ be a valued function field over $k$ of rank one with the residue field $k$. A *flag* of $F$ is a pair $(K, y)$ with these properties: $K$ is a field with $k \subseteq K \subseteq F$, $\operatorname{rr}\Gamma_K \ge 1$ and M($K$); $y = (y_1, \dots, y_r)$ is a family of elements of $F^h$ that is value-transcendental over $K$; $F \subseteq h(K(y))$; and either all $y_j$ lie in $F$, or $r = 1$. We call $K$ the *base* of the flag. Here $h(B)$ is the henselization of a subfield $B \subseteq F^h$ inside $F^h$.

The field $F_{ex}$. For the field $F_{ex}$ we use Setting 9.71.6 with its choices (a) to (h), and the notation there: $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i \subset \mathbb{R}$, $H = k((t^\Gamma))$, $\mathbb{M} = k((t^{\mathbb{Q}\Gamma}))$, $x_i = t^{\gamma_i}$, $K_0 = k(x)$, $z$, $\zeta$, $q_n$, $Q_n$, $A_n$, $\kappa_n$, $\varepsilon_j$, $g_n$, $\sigma_n$, $c_n$, $s_n$, $K^{(n)}$, $\theta_n$, $m_n$, $a_n$, $\rho_n$, $t_1$, $t_2$, $E = K_0(t_1)$ and $F = F_{ex} = K_0(t_1, t_2)$. By Theorem 9.71.8, part 4, $(x, t_1, t_2)$ are data of T5-R. So $F$ is a valued function field over $k$ of rank one with $\operatorname{trdeg}_kF = m + 2$ (Lemma 9.1.2), with $\Gamma_F = \Gamma$ and the residue field $k$. So $F \in \mathcal{C}(m + 2, k)$, with the rational rank $m$ and the transcendence defect $2$, and $F$ lies in the class $\mathcal{P}_m$ of Definition 11.31.9.

### Part A. M goes up along value-transcendental adjunctions

The idea of the proof is simple. Take a good ring of $K$ in which finitely many coefficients are monomials times units. Adjoin the elements $y_j$ as new parameters. By the Gauss valuation, each polynomial in $y$ has exactly one term of least value. Then a monomial change of the parameters makes this term divide the other terms, and the polynomial becomes a monomial times a unit.

**Theorem 9.84.1 (M goes up along value-transcendental adjunctions).** Let $(K, \nu) \in \mathcal{C}(n, k)$, put $m = \operatorname{rr}\Gamma_K$ and $s = n - m$, and assume M($K$). (The condition $m \ge 1$ holds automatically, by the text after Definition 11.1.1.) Let $(L, \nu)$ be a valued field with real values that contains $(K, \nu)$ as a valued subfield. Let $J$ be a finite set that is not empty, put $r = |J|$, and let $y = (y_j)_{j \in J} \in (L^\times)^J$ be value-transcendental over $K$, with the values $w_j = \nu(y_j)$. Put $F = K(y)$, with the restriction of $\nu$. Then:

1. The family $y$ is algebraically independent over $K$, and $\nu$ on $F$ is the Gauss valuation of Lemma 6.16.1, part 2. So $\Gamma_F = \Gamma_K \oplus \bigoplus_j\mathbb{Z}w_j$, the residue field of $F$ is $k$, and $(F, \nu) \in \mathcal{C}(n + r, k)$, with $\operatorname{rr}\Gamma_F = m + r$ and the same transcendence defect $s$.
2. M($F$) holds.
3. If $\Gamma_K$ is finitely generated, then MG($F$) holds with full good rings: in Definition 11.31.1, part 3, the good ring $S$ can be taken full.

Status: a result of this project from the mdir research notes, checked by the referee report on them, which found it correct. We use its repairs R1 and R2: the condition $\operatorname{rr}\Gamma_K \ge 1$ is not a hypothesis, $k$ is algebraically closed, and Remark 9.84.2 compares the theorem with the other results on the ascent of M. Its cited input is [Ful93, Section 2.6], through Lemma 3.50.2, in Lemma 11.31.2 and Proposition 11.31.4. It does not use Theorem 3.47.2, Theorem 4.1.2 or any open statement.

Lean: for one element ($r = 1$), value-transcendence is `Singularity.T5MAscent.IsValueTranscendental`. Part 1 is `Singularity.T5MAscent.transcendental`, `Singularity.T5MAscent.exists_valuation_eq_of_mem_adjoin` and `Singularity.T5MAscent.eq_of_valuation_mul_zpow_eq` (the value group $\Gamma_K \oplus \mathbb{Z}w$), with the core of Lemma 6.16.1 as `Singularity.T5MAscent.eq_of_valuation_mul_pow_eq` and `Singularity.T5MAscent.exists_valuation_aeval_eq` (tamnd/singularity-lean#1159). Part 2 is `Singularity.T5ValueAscent.valueTranscendentalAscent`, which proves the named statement `Singularity.T5MAscent.ValueTranscendentalAscent`, and `Singularity.T5ValueAscent.hasPropertyM_of_isValueTranscendental`, which asks only that the residue field is $k$ (tamnd/singularity-lean#1166). The Lean proof makes one chart, with the lattice part of Lemma 11.31.2 as `Singularity.T5ValueAscent.exists_signChart`, and it does not use Proposition 11.31.4 or MG. For a family of any size $r$, value-transcendence is `Singularity.T5ValueAscentFamily.IsValueTranscendentalFamily`, and `Singularity.T5ValueAscentFamily.isValueTranscendentalFamily_iff` shows that it is the condition of the theorem, with $\mathbb{Q}\Gamma_K$ (tamnd/singularity-lean#1168). Of part 1, `Singularity.T5ValueAscentFamily.exists_valuation_eq_prod` and `Singularity.T5ValueAscentFamily.eq_of_valuation_mul_prod_eq` give the value group $\Gamma_K \oplus \bigoplus_j\mathbb{Z}w_j$. Part 2 is `Singularity.T5ValueAscentFamily.hasPropertyM_of_isValueTranscendentalFamily`, by induction on $r$ from the case of one element (tamnd/singularity-lean#1168). It asks only that the residue field is $k$ and that $k$ lies in the valuation ring. It uses no hypothesis on $k$, on the rank or on the finite generation of $F$. The algebraic independence of the family is not stated as one theorem in Lean. Lean has only that each $y_j$ is transcendental over the field generated by $K$ and the earlier $y_i$, by `Singularity.T5MAscent.transcendental` with `Singularity.T5ValueAscentFamily.IsValueTranscendentalFamily.tail`. The residue field, the transcendence degree and the class $\mathcal{C}(n + r, k)$ in part 1, and part 3, are not in Lean.

*Proof.* Step 0 (the class). Lemma 6.16.1, part 4, with $L$ in the place of its field $M$, says that $y$ is algebraically independent over $K$ and that $\nu$ on $K(y)$ is the valuation of part 2 of that lemma. Part 2 gives $\Gamma_F = \Gamma_K \oplus \bigoplus_j\mathbb{Z}w_j$, with a direct sum. Part 3 gives the residue field of $K$, which is $k$. The field $F$ is finitely generated over $k$ of transcendence degree $n + r$. The valuation has real values, and it is not trivial because $\Gamma_K \ne 0$. So it has rank one, and $F \in \mathcal{C}(n + r, k)$. Its rational rank is $m + r$, so its transcendence defect is $n + r - (m + r) = s$. This is part 1. If we replace $y_j$ by $y_j^{-1}$, then $F$ does not change, $w_j$ becomes $-w_j$, and the hypothesis on $w$ still holds. So we may assume $w_j > 0$ for each $j$.

Step 1 (what we must show). By Proposition 11.31.4, applied to $F$, it is sufficient to prove MG($F$). Let $A \subseteq F$ be a local ring, essentially of finite type over $k$ and dominated by $\nu$, and let $\Phi \subset F^\times$ be finite. Write $A = B_{\mathfrak{q}}$, with $B = k[b_1, \dots, b_N] \subseteq F$ a finitely generated $k$-algebra and $\mathfrak{q}$ a prime ideal of $B$. Since $A$ lies in the valuation ring of $\nu$, we have $\nu(b) \ge 0$ for each $b \in B$. Since $A$ is dominated by $\nu$, its maximal ideal is $A \cap \mathfrak{m}_\nu$, so $\mathfrak{q} = B \cap \mathfrak{m}_\nu$. Put $\Psi = \Phi \cup \{b_j : b_j \ne 0\}$. Since $y$ is algebraically independent over $K$ and $F = K(y)$, for each $\psi \in \Psi$ we can choose nonzero polynomials $P_\psi, Q_\psi \in K[y]$ with $\psi = P_\psi/Q_\psi$. Let $C \subset K^\times$ be the finite set of all the nonzero coefficients of all the $P_\psi$ and $Q_\psi$.

Step 2 (a good ring of $K$). Since M($K$) holds and $K \in \mathcal{C}(n, k)$, MG($K$) holds by Proposition 11.31.4. We apply it with the local ring $k$ and the finite set $C$. It gives a good ring $R$ of corank $s$ of $K$ with parameters $(u, v)$, where $u = (u_1, \dots, u_m)$ and $v = (v_1, \dots, v_s)$, and for each $f \in C$ an exponent $a(f) \in \mathbb{Z}^m$ and a unit $h_f \in R^\times$ with $f = u^{a(f)}h_f$. If $\Gamma_K$ is finitely generated, Lemma 11.31.3 with $A = k$ and $Z = C$ gives such an $R$ that is full.

Step 3 (adjoin $y$). The pair $(R, \{u_1, \dots, u_m\})$ is a state of $K$ (the text after Definition 11.31.1). The elements $y_j$ are algebraically independent over $K$, and they have positive values. So Lemma 3.45.17, with $K$ in the place of $E$ and $R$ in the place of $R_E$, applies. It says that $S = R[y]_{(\mathfrak{m}_R, y)}$ is a regular local ring of dimension $n + r$, essentially of finite type over $k$, with the fraction field $K(y) = F$, dominated by $\nu$, with the regular system of parameters $(u, y, v)$, and with $R^\times \subseteq S^\times$. Put $u' = (u_1, \dots, u_m, y_1, \dots, y_r)$, and put $w'(a, c) = \sum_ia_i\nu(u_i) + \sum_jc_jw_j$ for $(a, c) \in \mathbb{Z}^m \times \mathbb{Z}^J$. The values $\nu(u_1), \dots, \nu(u_m), w_1, \dots, w_r$ are linearly independent over $\mathbb{Q}$. Indeed, take a rational relation $\sum_ia_i\nu(u_i) + \sum_jc_jw_j = 0$, and clear the denominators, so that $a$ and $c$ are integral. Then $c \cdot w = -\sum_ia_i\nu(u_i) \in \Gamma_K$, so $c = 0$. Then $a = 0$, because the $\nu(u_i)$ are linearly independent. So $S$ is a good ring of corank $s$ of $F$ with the parameters $(u', v)$, in the sense of Definition 11.31.1, part 1, with the map $w'$. If $R$ is full, then $\Lambda_S = \Lambda_R \oplus \bigoplus_j\mathbb{Z}w_j = \Gamma_K \oplus \bigoplus_j\mathbb{Z}w_j = \Gamma_F$, so $S$ is full.

Step 4 (the leading term). Let $P$ be one of the polynomials $P_\psi$ or $Q_\psi$ with $\psi \in \Psi$. Write $P = \sum_{c \in I_P}f_cy^c$, with a finite set $I_P \subset \mathbb{N}^J$ and $f_c \in C$. Each term is
$$f_cy^c = u'^{e(c)}h_{f_c}, \qquad e(c) = (a(f_c), c) \in \mathbb{Z}^{m + r},$$
so $\nu(f_cy^c) = w'(e(c)) = \nu(f_c) + c \cdot w$. By Lemma 6.16.1, part 1, these values are pairwise different. So exactly one index $c_0 = c_0(P)$ has the least value, and $\nu(P) = w'(e(c_0))$ by Lemma 6.16.1, part 4. Put $e_P = e(c_0)$. Then
$$P = u'^{e_P}v_P, \qquad v_P = h_{f_{c_0}} + \sum_{c \ne c_0}u'^{e(c) - e_P}h_{f_c},$$
and $w'(e(c) - e_P) > 0$ for each $c \ne c_0$.

Step 5 (the sign chart). Let $S_0 \subset \mathbb{Z}^{m + r}$ be the finite set of the vectors $e(c) - e_P$, for all $P$ as in Step 4 and all $c \in I_P$ with $c \ne c_0(P)$, together with the vectors $e_\psi = e_{P_\psi} - e_{Q_\psi}$ for the $\psi \in \Psi$ with $\nu(\psi) \ge 0$. Since $\nu(\psi) = \nu(P_\psi) - \nu(Q_\psi) = w'(e_\psi)$, each $a \in S_0$ has $w'(a) \ge 0$. Lemma 11.31.2, applied to $F$, the good ring $S$ and the set $S_0$, gives a basis $\beta_1, \dots, \beta_{m+r}$ of $\mathbb{Z}^{m+r}$ and a good ring $S''$ of corank $s$ of $F$ with the parameters $(u'', v)$, $u''_i = u'^{\beta_i}$, such that $S \subseteq S''$, $S^\times \subseteq S''^\times$, $\Lambda_{S''} = \Lambda_S$, and $u'^a = u''^{b(a)}$ with $b(a) \in \mathbb{N}^{m+r}$ for each $a \in S_0$ and $b(a) \ne 0$ if $w'(a) > 0$. The vector $b(a)$ is the coordinate vector of $a$ in the basis $\beta$. Indeed $u''^{b} = u'^{\sum_ib_i\beta_i}$, and $u'^a = u'^{a'}$ gives $w'(a) = w'(a')$ and so $a = a'$, because $w'$ is injective. So $b$ is linear, and $u'^a = u''^{b(a)}$ for every $a \in \mathbb{Z}^{m+r}$.

Now let $c \ne c_0(P)$. Then $u'^{e(c) - e_P} = u''^{b}$ with $b \in \mathbb{N}^{m+r} \setminus \{0\}$. This is a product of parameters of $S''$, so it lies in the maximal ideal of $S''$. Each $h_{f_c}$ lies in $R^\times \subseteq S^\times \subseteq S''^\times$. So $v_P$ is a unit of $S''$ plus an element of the maximal ideal of $S''$, and $v_P \in S''^\times$. Hence $P = u''^{b(e_P)}v_P$, and each $\psi \in \Psi$ is
$$\psi = u''^{b(e_\psi)}\,\frac{v_{P_\psi}}{v_{Q_\psi}}, \qquad \frac{v_{P_\psi}}{v_{Q_\psi}} \in S''^\times,$$
with $b(e_\psi) \in \mathbb{N}^{m+r}$ when $\nu(\psi) \ge 0$.

Step 6 ($A \subseteq S''$). Each nonzero $b_j$ lies in $\Psi$ and has $\nu(b_j) \ge 0$. So $b_j$ is a monomial in $u''$ with exponents in $\mathbb{N}$, times a unit of $S''$, and $b_j \in S''$. So $B \subseteq S''$. Let $b \in B \setminus \mathfrak{q}$. Then $\nu(b) = 0$, because $\nu \ge 0$ on $B$ and $\mathfrak{q} = B \cap \mathfrak{m}_\nu$. The maximal ideal of $S''$ lies in $\mathfrak{m}_\nu$, because $S''$ is dominated by $\nu$. So $b$ is not in it, and $b$ is a unit of $S''$. So $A = B_{\mathfrak{q}} \subseteq S''$. Each $\varphi \in \Phi \subseteq \Psi$ is a monomial in $u''$ times a unit of $S''$, by Step 5. This is MG($F$) for the given $A$ and $\Phi$. Proposition 11.31.4 gives M($F$). This is part 2.

If $\Gamma_K$ is finitely generated, then $R$ is full by Step 2, $S$ is full by Step 3, and $S''$ is full because $\Lambda_{S''} = \Lambda_S$. This is part 3. $\square$

Part 3 also follows from part 2 directly. The group $\Gamma_F = \Gamma_K \oplus \bigoplus_j\mathbb{Z}w_j$ is finitely generated exactly when $\Gamma_K$ is, and Lemma 11.31.3, applied to $F$, gives full good rings.

**Remark 9.84.2 (relation to the other ascent results).**

1. The proof has the skeleton of Steps 1 to 6 of the proof of Theorem 11.31.6: Proposition 11.31.4, a good ring of the base from MG, an extension of this ring, a leading term, the sign chart of Lemma 11.31.2, and the inclusion $A \subseteq S''$. Lemma 3.45.17 takes the place of the finite step, and Lemma 6.16.1, part 1, takes the place of the computation of the leading term. The only new input is that the terms of a polynomial in $y$ have pairwise different values, and this is the value-transcendence of $y$.
2. The handbook has other results on the ascent of M: Lemma 3.45.8 (inside the henselization), Proposition 3.45.10 (along a dense purely transcendental extension), Theorem 3.58.7 (along a step of transcendental type) and Theorem 11.31.6 (along the ramified steps). None of them covers a value-transcendental adjunction. The extension $K(y)/K$ is transcendental, so Lemma 3.45.8 and Theorem 11.31.6 do not apply. It is not immediate, so Proposition 3.45.10 and Theorem 3.58.7 do not apply. In fact $y_j$ has neither approximation type of Definition 3.58.2 over $K$: for $c \in K$ we have $\nu(c) \ne w_j$, so $\nu(y_j - c) = \min(w_j, \nu(c)) \le w_j$, and the set $\nu(y_j - K)$ has the largest element $w_j$.
3. Theorem 4.1.3 gives M for every field of $\mathcal{C}(m + 1, k)$ with a finitely generated value group of rational rank $m$. So it gives the conclusion of Theorem 9.84.1 when the defect $s$ is $1$ and $\Gamma_K$ is finitely generated, with no hypothesis M($K$). Theorem 3.48.7 gives M in transcendence degree at most $3$, in each rank. The results of Chapter 6 on spectator coordinates (Propositions 6.16.4, 6.16.6 and 6.26.7, Corollary 6.21.17, Theorems 6.29.17 and 6.30.10) and Proposition 11.27.12 use Lemma 6.16.1 for distances, for (UP) and for henselian rationality, not for M. So Theorem 9.84.1 is new for the defect $s \ge 2$, and for value groups that are not finitely generated. All its uses in this section have $s = 2$, where Theorems 4.1.2 and 4.1.3 do not apply.
4. The theorem needs no hypothesis on distances. Let $\Omega$ be a valued field with real values that contains $L$ and an algebraic closure $K^{ac}$ of $K$. For $c \in K^{ac} \setminus \{0\}$ the value $\nu(c)$ lies in $\mathbb{Q}\Gamma_K$, and $w_j$ does not. So $\nu(y_j - c) = \min(w_j, \nu(c)) \le w_j$, and also $\nu(y_j - 0) = w_j$. So $\operatorname{dist}(y_j, K^{ac}) \le \nu(y_j) < \infty$.
5. By Lemma 3.45.8, M goes up from $K$ to each finite extension of $K(y)$ inside $h(K(y))$.
6. The converse is open: we do not know whether M($K(y)$) implies M($K$).

Status: a remark of this project from the mdir research notes, checked by the referee report on them, with its repair R1 in item 3.

This statement is not in Lean.

### Part B. Flags

A datum of Theorem 9.4.6 is a field $B$ with $k \subseteq B \subseteq F$ and an element $\eta \in F^h$ with $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. The hard hypothesis is M($B(\eta)$). In the data of Section 9.79 the field $B(\eta)$ often contains $F$ with finite index, and then M($B(\eta)$) is as hard as M($F$). Theorem 9.84.1 gives data where M($B(\eta)$) comes from M($B$).

**Corollary 9.84.3 (a flag gives M).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with the residue field $k$. Let $K$ be a field with $k \subseteq K \subseteq F$, $\operatorname{rr}\Gamma_K \ge 1$ and M($K$). Let $y_1, \dots, y_r \in F^h$ be value-transcendental over $K$.

1. If $y_j \in F$ for each $j$ and $F \subseteq h(K(y))$, then M($F$) holds.
2. If $r = 1$ and $F \subseteq h(K(y))$, then M($F$) holds.

So each flag $(K, y)$ of $F$ gives M($F$).

Status: a result of this project from the mdir research notes, checked by the referee report on them, which found it correct. We use its repair R3: the elements $y_j$ lie in $F^h$, and part 1 asks that they lie in $F$. It is relative to Theorem 9.4.6.

This statement is not in Lean.

*Proof.* The field $K$ is an intermediate field of the finitely generated extension $F/k$, so it is finitely generated over $k$, and it is a function field over $k$. Its residue field lies between $k$ and the residue field $k$ of $F$. Its value group lies in $\Gamma_F \subset \mathbb{R}$, and it is not zero because $\operatorname{rr}\Gamma_K \ge 1$. So $(K, \nu) \in \mathcal{C}(n_K, k)$ with $n_K = \operatorname{trdeg}_kK$. The henselization $F^h$ is an immediate extension of $F$, so it has real values. Theorem 9.84.1 with $L = F^h$ gives M($K(y)$).

(1) Now $K(y) \subseteq F \subseteq h(K(y))$. The field $F$ is finitely generated over $k$, so it is finitely generated over $K(y)$, and it is algebraic over $K(y)$, because $h(K(y))$ is. So $F$ is a finite extension of $K(y)$ inside the henselization of $K(y)$. Lemma 3.45.8 gives M($F$).

(2) By Remark 9.84.2, item 4, $\operatorname{dist}(y, K^{ac}) \le \nu(y) < \infty$. So Theorem 9.4.6 applies with $B = K$ and $\eta = y$: we have $k \subseteq K \subseteq F$, $y \in F^h$, $F \subseteq h(K(y))$, M($K(y)$), and $\operatorname{dist}(y, K^{ac}) < \infty$. It gives M($F$). $\square$

So a flag $(K, y)$ with $r = 1$ is a datum of Theorem 9.4.6 in which M($B(\eta)$) is not M($F$) in disguise. Compare it with the datum $(E'_i, y_i)$ of the kernel case (Corollary 9.84.7). There $F = E'_i(y_i)$, so M($E'_i(y_i)$) is M($F$), and the datum is circular. Corollary 9.84.7 does not use this datum. It uses M($E'_i$) and Theorem 9.84.1 instead.

At $m = 2$ the shape of a flag of $F_{ex}$ is forced.

**Proposition 9.84.4 (the shape of a flag at $m = 2$).** Let $F = F_{ex}$ with $m = 2$, and let $(K, y)$ be a flag of $F$, with $y = (y_1, \dots, y_r)$. Then $r = 1$, $\operatorname{trdeg}_kK = 3$, $\Gamma_K = \mathbb{Z}\delta$ is cyclic with $\delta > 0$, $(\delta, \nu(y_1))$ is a basis of $\Gamma$, M($K$) holds by Theorem 3.48.7, and $x$ is not algebraic over $K$.

Status: a result of this project from the mdir research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* By Theorem 9.84.1, part 1, $y$ is algebraically independent over $K$, and $\Gamma_{K(y)} = \Gamma_K \oplus \bigoplus_j\mathbb{Z}\nu(y_j)$. The henselization is an immediate extension [EP], so $h(K(y))$ has the same value group.

First let all $y_j$ lie in $F$. Then $K(y) \subseteq F \subseteq h(K(y))$. So $F$ is algebraic over $K(y)$, and $\operatorname{trdeg}_kK + r = \operatorname{trdeg}_kF = 4$. The value groups give $\Gamma_{K(y)} \subseteq \Gamma_F \subseteq \Gamma_{h(K(y))} = \Gamma_{K(y)}$. Now let $r = 1$ and $y_1 \in F^h$. The field $F^h$ is henselian and contains $K(y)$, so it contains $h(K(y))$. The field $h(K(y))$ is henselian and contains $F$, so it contains $F^h$ by the minimality of the henselization [EP]. So $F^h = h(K(y))$. Then $F^h$ is algebraic over $K(y)$ and over $F$, so $\operatorname{trdeg}_kK + r = 4$, and $\Gamma_F = \Gamma_{F^h} = \Gamma_{K(y)}$.

In both cases $\Gamma = \Gamma_F = \Gamma_K \oplus \bigoplus_j\mathbb{Z}\nu(y_j)$. The group $\Gamma$ has the rational rank $2$, $\operatorname{rr}\Gamma_K \ge 1$ and $r \ge 1$. So $r = 1$ and $\operatorname{rr}\Gamma_K = 1$. The group $\Gamma_K$ is a subgroup of $\Gamma \cong \mathbb{Z}^2$, so it is free, and it has rank $1$. So $\Gamma_K = \mathbb{Z}\delta$ for some $\delta > 0$, and $\Gamma = \mathbb{Z}\delta \oplus \mathbb{Z}\nu(y_1)$, so $(\delta, \nu(y_1))$ is a basis of $\Gamma$. Also $\operatorname{trdeg}_kK = 4 - 1 = 3$, so Theorem 3.48.7 gives M($K$). Suppose that $x$ is algebraic over $K$. Then $K(x)$ is algebraic over $K$, so $\Gamma_{K(x)}/\Gamma_K$ is a torsion group, and $\operatorname{rr}\Gamma_{K(x)} = 1$. But $\Gamma_{K(x)}$ contains $\nu(K_0^\times) = \Gamma$, of rational rank $2$. This is a contradiction. $\square$

So at $m = 2$ the base of a flag is a transverse base in the sense of Section 9.79, of transcendence degree $3$ with a cyclic value group, and the flag element completes its value group to $\Gamma$. The hypothesis M($K$) in the definition of a flag is automatic at $m = 2$. The simplest transverse bases of Section 9.79 are not flag bases. By Theorem 9.85.4 no flag exists at $m = 2$, so Proposition 9.84.4 has no instance; it is kept because its argument is used in Corollaries 9.85.5 and 9.85.7.

**Remark 9.84.5 (bases that are not flag bases).**

1. The oblique base $E' = k(x_2, \dots, x_m, t_1, t_2)$ of Section 9.79 never gives a flag with $y = x_1$. Indeed $\nu(E'^\times)$ has the rational rank $m$ (Proposition 9.79.17), so $\nu(x_1) \in \mathbb{Q}\nu(E'^\times)$, and $x_1$ is not value-transcendental over $E'$.
2. Let $m = 2$. No field $K = k(x^a, t_1, t_2)$ with $a \in \mathbb{Z}^2$ is the base of a flag. For $a = 0$ the field $k(t_1, t_2)$ has the transcendence degree $2$, not $3$. Let $a$ be primitive. Then there is $A \in \operatorname{GL}_2(\mathbb{Z})$ with the first row $a$. For the monomial basis $y' = x^A$ and $i = 2$, the field $K$ is the field $E'_2 = k(y'_1, t_1, t_2)$ of Proposition 9.79.23, and $\nu(E_2'^\times)$ has the rational rank $2$ by part 1 of that proposition. Now let $a = da'$ with $d \ge 2$ and $a'$ primitive. Then $x^{a'}$ is a root of $X^d - x^a$, so $k(x^{a'}, t_1, t_2)$ is finite over $K$, and the rational rank of $\Gamma_K$ is again $2$. A flag base at $m = 2$ has a cyclic value group (Proposition 9.84.4). So the base of a flag at $m = 2$ is not of the form $k(x^a, t_1, t_2)$. This item is also a special case of Theorem 9.85.4, which shows that no flag exists at $m = 2$.

Status: a remark of this project from the mdir research notes, checked by the referee report on them, with its repair R4 in item 2. Item 2 rests on Proposition 9.79.23, part 1.

This statement is not in Lean.

### Part C. Padding and the kernel case

Setting 9.71.6 uses the basis $\gamma$ only through the group $\Gamma$ and the element $\gamma_1$. Indeed each monomial $t^\gamma$ with $\gamma \in \Gamma$ lies in $K_0$, so $K_0 = k(t^\gamma : \gamma \in \Gamma)$. The choice (a) uses $x_1 = t^{\gamma_1}$, the choices (d) and (f) use the sets $Q_j\Gamma$ and $\Gamma$, and the other choices are built from these. Also each $\mathbb{Z}$-basis of $\Gamma$ is linearly independent over $\mathbb{Q}$, because it spans the same $\mathbb{Q}$-vector space of dimension $m$. So we may speak of *Setting 9.71.6 for $(\Gamma, \gamma_1)$*, with any basis of $\Gamma$ that starts with $\gamma_1$, and the field $F_{ex}$ does not depend on the rest of the basis.

Now let $\Gamma_0 \subseteq \Gamma$ be a direct summand of rank $m_0 \ge 2$ with $\gamma_1 \in \Gamma_0$. Put $H_0 = k((t^{\Gamma_0}))$ and $\mathbb{M}_0 = k((t^{\mathbb{Q}\Gamma_0}))$. Then $\mathbb{M}_0$ is a valued subfield of $\mathbb{M}$, and Setting 9.71.6 for $(\Gamma_0, \gamma_1)$ uses $H_0$ and $\mathbb{M}_0$ in the place of $H$ and $\mathbb{M}$. Its field $K_0$ is $k(t^\gamma : \gamma \in \Gamma_0)$.

**Proposition 9.84.6 (padding).** Let $\Gamma = \Gamma_0 \oplus \Gamma_1$, where $\Gamma_0$ has the rank $m_0 \ge 2$ and contains $\gamma_1$, and $\Gamma_1 \ne 0$ has the rank $m - m_0$, with a basis $\delta_1, \dots, \delta_{m - m_0}$. Make the choices (a) to (h) of Setting 9.71.6 for $(\Gamma_0, \gamma_1)$, inside $\mathbb{M}_0$. They give the field $F_0 = k(t^\gamma : \gamma \in \Gamma_0)(t_1, t_2) \subseteq \mathbb{M}_0$. Then:

1. The same choices are choices of Setting 9.71.6 for $(\Gamma, \gamma_1)$, and the field $F_{ex}$ that they give is $F = F_0(y)$, with $y = (t^{\delta_1}, \dots, t^{\delta_{m - m_0}})$.
2. The family $y$ is value-transcendental over $F_0$, and M($F_0$) implies M($F$). Equivalently, if M($F$) fails, then M($F_0$) fails.

We call $F$ the *padding* of $F_0$ by $\Gamma_1$, and $F_0$ its *core*.

Status: a result of this project from the mdir research notes, checked by the referee report on them, which found it correct. It is relative to Theorem 9.71.8, part 4, and Theorem 9.84.1.

Lean: part 2 is in Lean for a padding by one element ($m - m_0 = 1$). The value-transcendence of $y$ is `Singularity.T5MAscent.isValueTranscendental_of_pow_mem`. The implication M($F_0$) $\Rightarrow$ M($F$) and its second form are `Singularity.T5MAscent.hasPropertyM_of_padding` and `Singularity.T5MAscent.not_hasPropertyM_core`, with `Singularity.T5MAscent.ValueTranscendentalAscent` as a hypothesis (tamnd/singularity-lean#1159), and `Singularity.T5ValueAscent.hasPropertyM_of_padding'` and `Singularity.T5ValueAscent.not_hasPropertyM_core'` without it (tamnd/singularity-lean#1166). The Lean forms take the value condition on $F_0$ and $y$ as a hypothesis. Part 2 for $m - m_0 \ge 2$ is not in Lean as a statement on paddings. Its last step, M($F_0$) $\Rightarrow$ M($F$) once $y$ is value-transcendental over $F_0$, is `Singularity.T5ValueAscentFamily.hasPropertyM_of_isValueTranscendentalFamily` (tamnd/singularity-lean#1168). Part 1 is not in Lean, because Setting 9.71.6 is in Lean only for $m = 2$ (see its Lean line).

*Proof.* (1) The element $\gamma_1$ is a member of a basis of $\Gamma$, so it is primitive in $\Gamma$. If $\gamma_1 = dg$ with $g \in \Gamma_0$ and $d \in \mathbb{Z}$, then $d = \pm1$. So $\gamma_1$ is primitive in $\Gamma_0$, and $\Gamma_0$ has a basis $\gamma_1, \gamma'_2, \dots, \gamma'_{m_0}$. Together with $\delta$ this is a basis of $\Gamma$ that starts with $\gamma_1$. We check the choices (a) to (h) for $(\Gamma, \gamma_1)$.

- (a), (b) and (c) use only $x_1$, $p$ and $q_1$, and these do not change.
- (d) $\varepsilon_0 \in \Gamma_0 \subseteq \Gamma$ with $0 < \varepsilon_0 < \zeta$, and $\varepsilon_j \in Q_j\Gamma_0 \subseteq Q_j\Gamma$ lies in the same interval as before.
- (e) The elements $g_n$, $c_n$ and the numbers $\mu_n$, $\sigma_n$ depend only on the $\varepsilon_j$ and $\zeta$. Each $s_n \in \mathbb{M}_0 \subseteq \mathbb{M}$ is a root of the same equation $A_n(X) = s_{n-1} - c_n$.
- (f) $\theta_n \in \Gamma_0 \subseteq \Gamma$, and the interval $(\kappa_n, \kappa_n + \zeta/q_n)$ depends only on $\zeta$ and $q_n$.
- (g) The elements $a_n$ do not change.
- (h) The valuation of $\mathbb{M}$ restricts to the valuation of $\mathbb{M}_0$. So a pseudo-limit of $(a_n)$ in $\mathbb{M}_0$ is a pseudo-limit of $(a_n)$ in $\mathbb{M}$.

So the choices are choices for $(\Gamma, \gamma_1)$. The field $K_0$ for $\Gamma$ is $k(t^\gamma : \gamma \in \Gamma) = k(t^\gamma : \gamma \in \Gamma_0)(y)$, so $F = K_0(t_1, t_2) = F_0(y)$.

(2) The value group of $F_0$ lies in $\nu(\mathbb{M}_0^\times) = \mathbb{Q}\Gamma_0$, so $\Gamma_{F_0} \otimes \mathbb{Q} \subseteq \mathbb{Q}\Gamma_0$ inside $\mathbb{R}$. The real numbers $\gamma_1, \gamma'_2, \dots, \gamma'_{m_0}, \delta_1, \dots, \delta_{m - m_0}$ form a basis of $\Gamma$, so they are linearly independent over $\mathbb{Q}$. So $c \in \mathbb{Z}^{m - m_0}$ and $c \cdot \delta \in \mathbb{Q}\Gamma_0$ give $c = 0$, and $y$ is value-transcendental over $F_0$. The field $F_0$ is the field $F_{ex}$ of Setting 9.71.6 for $(\Gamma_0, \gamma_1)$, with $m_0 \ge 2$. By Theorem 9.71.8, part 4, and Lemma 9.1.2, it is a valued function field of rank one with $\operatorname{trdeg}_kF_0 = m_0 + 2$, the value group $\Gamma_0$ and the residue field $k$. So $F_0 \in \mathcal{C}(m_0 + 2, k)$. Theorem 9.84.1 with $K = F_0$, $L = \mathbb{M}$ and the family $y$ shows that M($F_0$) implies M($F$). $\square$

Being a padding is a property of the choices, that is, of a presentation of $F$. A field $F_{ex}$ whose choices do not lie in a proper direct summand might still be a padding for other choices that give the same field.

The kernel case of the monomial bases of Section 9.79 is a padding. We recall it. Let $y' = x^A$ with $A \in \operatorname{GL}_m(\mathbb{Z})$, fix $i$, and let $\lambda = \lambda_i : \Gamma \to \mathbb{Z}$ be the $i$-th coordinate in the basis $\nu(y')$, as in Proposition 9.79.23. Put $E'_i = k(y'_j\ (j \ne i), t_1, t_2)$, $H_\lambda = \ker\lambda$ and $\mathbb{M}_\lambda = k((t^{\mathbb{Q}H_\lambda})) \subseteq \mathbb{M}$. We write $H_\lambda$ and not $H$, because $H$ is the field $k((t^\Gamma))$ of Setting 9.71.6. The *kernel case* is the case where $\lambda(\zeta) = 0$ and $\lambda(\varepsilon_{j-1}/Q_{j-1}) = 0$ for each $j \ge 1$. Then each coefficient in the formula for $y'_i\mathfrak{d}_i$ of Proposition 9.79.23 is $0$, so $\mathfrak{d}_i = 0$, and the base $E'_i$ lies in item 1 of the list "These are left" of Remark 9.79.28.

**Corollary 9.84.7 (the kernel case is a padding).** In Setting 9.71.6, let $y' = x^A$, $i$, $\lambda$, $H_\lambda$, $\mathbb{M}_\lambda$ and $E'_i$ be as above, and assume the kernel case. Assume also that $\theta_n \in H_\lambda$ for each $n \ge 1$ and that $t_2 \in \mathbb{M}_\lambda$. Then:

1. $m \ge 3$.
2. $\Gamma = H_\lambda \oplus \mathbb{Z}\nu(y'_i)$, the group $H_\lambda$ has the rank $m - 1$ and contains $\gamma_1$, each $\varepsilon_j$ lies in $Q_jH_\lambda$, and each $s_n$ lies in $\mathbb{M}_\lambda$.
3. The field $E'_i$ is the field $F_{ex}$ of Setting 9.71.6 for $(H_\lambda, \gamma_1)$, with the same choices, and $F = E'_i(y'_i)$ is its padding by $\mathbb{Z}\nu(y'_i)$ (Proposition 9.84.6).
4. The element $y'_i$ is value-transcendental over $E'_i$, and M($E'_i$) implies M($F$). So for these choices M($F_{ex}$) in dimension $m$ follows from M($F_{ex}$) in dimension $m - 1$.
5. For each $m \ge 3$ there are choices of this kind. Take $y' = x$ and $i \ge 2$, so that $\lambda$ is the $i$-th coordinate and $H_\lambda = \bigoplus_{l \ne i}\mathbb{Z}\gamma_l$. Choose $\varepsilon_0 \in H_\lambda \cap (0, \zeta)$, $\varepsilon_j \in Q_jH_\lambda \cap (\max(\varepsilon_{j-1}, \zeta - 1/j), \zeta)$ and $\theta_n \in H_\lambda \cap (\kappa_n, \kappa_n + \zeta/q_n)$, and take for $t_2$ a pseudo-limit of $(a_n)$ in $\mathbb{M}_\lambda$.

Status: a result of this project from the mdir research notes, checked by the referee report on them, with its repair R5: the kernel case needs $m \ge 3$, part 5 shows that the choices exist, the kernel of $\lambda$ is written $H_\lambda$, and the corollary answers only the question of the step from $E'_i$ to $F$ (see below). The description of the kernel case follows a further research note on the Jacobian criterion for bases, checked by the referee report on it, with the repairs R6 and R7 of that report.

Lean: part 4 is `Singularity.T5MAscent.isValueTranscendental_of_coordinate` ($y'_i$ is value-transcendental over $E'_i$) and `Singularity.T5MAscent.hasPropertyM_of_kernelCase` (M($E'_i$) implies M($F$)), with `Singularity.T5MAscent.ValueTranscendentalAscent` as a hypothesis (tamnd/singularity-lean#1159), and `Singularity.T5ValueAscent.hasPropertyM_of_kernelCase'` without it (tamnd/singularity-lean#1166). The Lean form takes the coordinate $\lambda$ as a hypothesis: it vanishes on the values of $E'_i$, and $\lambda(\nu(y'_i)) = 1$. Of part 1, the step that a cyclic subgroup of $\mathbb{R}$ does not contain a strictly increasing sequence in $(0, \zeta)$ is `Singularity.T5MAscent.not_strictMono_mem_zmultiples` (tamnd/singularity-lean#1159). Parts 2, 3 and 5 are not in Lean, because Setting 9.71.6 is not in Lean.

*Proof.* (1) Suppose $m = 2$. Then $H_\lambda$ has the rank $1$, so it is a cyclic subgroup of $\mathbb{R}$, and it meets $(0, \zeta)$ in finitely many points. In the kernel case $\lambda(\varepsilon_j) = Q_j\lambda(\varepsilon_j/Q_j) = 0$, so $H_\lambda$ contains the infinitely many distinct numbers $\varepsilon_j \in (0, \zeta)$. This is a contradiction. This is the last step of the proof of Proposition 9.79.23, part 1.

(2) We have $\lambda(\nu(y'_i)) = 1$, so $\lambda$ is onto, and $\Gamma = H_\lambda \oplus \mathbb{Z}\nu(y'_i)$. The group $H_\lambda$ has the basis $\nu(y'_j)$, $j \ne i$, so it has the rank $m - 1$, and $k(t^\gamma : \gamma \in H_\lambda) = k(y'_j\ (j \ne i))$. Since $\zeta = \pm\gamma_1$ and $\lambda(\zeta) = 0$, we have $\gamma_1 \in H_\lambda$. Each $\varepsilon_j/Q_j$ lies in $\Gamma$ (choice (d)) and in $\ker\lambda$, so $\varepsilon_j \in Q_jH_\lambda$. In particular the supports of $z$, of each $c_n = t^{\varepsilon_{n-1}/Q_{n-1}}$ and of $g_0 = \sum_jt^{\varepsilon_j}$ lie in $H_\lambda$, so these elements lie in $\mathbb{M}_\lambda$. The field $\mathbb{M}_\lambda$ is maximally complete, its value group $\mathbb{Q}H_\lambda$ is divisible, and its residue field $k$ is algebraically closed. So it is algebraically closed [Kap42]. We show $s_n \in \mathbb{M}_\lambda$ by induction on $n$. We have $s_0 = g_0 \in \mathbb{M}_\lambda$. Let $s_{n-1} \in \mathbb{M}_\lambda$. The polynomial $A_n(X) - s_{n-1} + c_n$ has its coefficients in $\mathbb{M}_\lambda$, so it is a product of linear factors over $\mathbb{M}_\lambda$. So all its roots in $\mathbb{M}$ lie in $\mathbb{M}_\lambda$, and $s_n$ is one of them.

(3) By parts 1 and 2, $H_\lambda$ is a direct summand of $\Gamma$ of rank $m - 1 \ge 2$ that contains $\gamma_1$. We check that the choices are choices of Setting 9.71.6 for $(H_\lambda, \gamma_1)$ inside $\mathbb{M}_\lambda$. The choices (a), (b), (c) and (g) do not depend on the group. For (d), $\varepsilon_0 \in H_\lambda$ and $\varepsilon_j \in Q_jH_\lambda$ by part 2. For (e), $s_n \in \mathbb{M}_\lambda$ by part 2. For (f), $\theta_n \in H_\lambda$ by hypothesis. For (h), $t_2 \in \mathbb{M}_\lambda$ by hypothesis, and it is a pseudo-limit of $(a_n)$ in $\mathbb{M}$, so also in $\mathbb{M}_\lambda$. The field $F_{ex}$ for $(H_\lambda, \gamma_1)$ is $k(t^\gamma : \gamma \in H_\lambda)(t_1, t_2) = k(y'_j\ (j \ne i), t_1, t_2) = E'_i$. Proposition 9.84.6, with $\Gamma_0 = H_\lambda$, $\Gamma_1 = \mathbb{Z}\nu(y'_i)$ and $\delta_1 = \nu(y'_i)$, gives $F = E'_i(t^{\nu(y'_i)}) = E'_i(y'_i)$, because $y'_i$ is a monomial in $x$ and so $y'_i = t^{\nu(y'_i)}$.

(4) This is Proposition 9.84.6, part 2.

(5) Let $m \ge 3$, $y' = x$ and $i \ge 2$. Then $\lambda(\gamma_1) = 0$, so $\lambda(\zeta) = 0$. The group $H_\lambda$ has the rank $m - 1 \ge 2$, so it is dense in $\mathbb{R}$, and so is $Q_jH_\lambda$ for each $j$. So the sets in part 5 are not empty, and the choices of $\varepsilon_j$ and $\theta_n$ exist. They satisfy (d) and (f) for $\Gamma$, and $\lambda(\varepsilon_{j-1}/Q_{j-1}) = 0$ for each $j$, so we are in the kernel case. These choices are also choices (a) to (g) of Setting 9.71.6 for $(H_\lambda, \gamma_1)$ inside $\mathbb{M}_\lambda$, by part 2. Theorem 9.71.8, part 2, for this setting gives a pseudo-limit $t_2 \in \mathbb{M}_\lambda$ of $(a_n)$. It is also a pseudo-limit in $\mathbb{M}$, so the choice (h) holds for $\Gamma$. $\square$

The kernel case raises two questions. The first asks whether M goes up along the value-transcendental step $E'_i \subseteq E'_i(y'_i)$. Corollary 9.84.7 answers it: yes, by Theorem 9.84.1. The second question is about the other choices of the kernel case, where $\lambda$ vanishes on $\zeta$ and on each $\varepsilon_{j-1}/Q_{j-1}$, but some $\theta_n$ is not in $H_\lambda$ or $t_2$ is not in $\mathbb{M}_\lambda$. For these choices the field $F$ is not shown to be a padding, and we do not know whether $F$ lies in the closure of $E_i'^{ac}$ in $\mathbb{M}$. This second question stays open.

### Part D. No base case below $m = 2$

Proposition 9.84.6 lowers $m$. We ask where it stops.

**Proposition 9.84.8 (no base case below $m = 2$).**

1. Setting 9.71.6 cannot be met with $m = 1$. If $\Gamma = \mathbb{Z}\gamma_1$, then no choice (d) exists, and the choice (f) fails for each large $n$.
2. Each field $F_{ex}$ has the transcendence degree $m + 2 \ge 4$. So Theorem 3.48.7, which gives M in transcendence degree at most $3$, never applies to $F_{ex}$.
3. For $m = 2$ no field $F_{ex}$ is a padding as in Proposition 9.84.6, and the kernel case of Corollary 9.84.7 does not occur.
4. Let $F$ be the padding of a core $F_0$ of dimension $m_0$. If M($F$) fails, then M($F_0$) fails. Repeat this as long as the core is again a padding. The dimension falls strictly at each step, and it stays at least $2$. So a counterexample to M($F_{ex}$) that is an iterated padding gives a counterexample whose presentation is not a padding, of a dimension at least $2$.

Status: a result of this project from the mdir research notes, checked by the referee report on them, with its repair R6: the status names Theorem 9.71.8, part 4, and the text after the proof says "not reached by Proposition 9.84.6 as stated". It is relative to Theorem 9.71.8, part 4, Theorem 3.48.7, Proposition 9.84.6 and Corollary 9.84.7.

Lean: of part 1, `Singularity.T5MAscent.not_choiceD` proves that no choice (d) exists for $\Gamma = \mathbb{Z}\gamma_1$, with the step `Singularity.T5MAscent.not_strictMono_mem_zmultiples`, and `Singularity.T5MAscent.not_choiceF` proves that the interval of the choice (f) contains no element of $\mathbb{Z}\gamma_1$ when $2\zeta/(q_n - 1) \le |\gamma_1|$ (tamnd/singularity-lean#1159). Parts 2 to 4 are not in Lean.

*Proof.* (1) Let $\Gamma = \mathbb{Z}\gamma_1$. Since $Q_j$ is an integer, $Q_j\Gamma \subseteq \Gamma$, so the choice (d) asks for a strictly increasing sequence $\varepsilon_0 < \varepsilon_1 < \cdots$ in $\Gamma \cap (0, \zeta)$. This set is finite, so there is no such sequence. Also $\kappa_n = \zeta/(q_n - 1)$ and $\zeta/q_n < \kappa_n$, so the interval $(\kappa_n, \kappa_n + \zeta/q_n)$ lies in $(0, 2\zeta/(q_n - 1))$. It contains no nonzero element of $\mathbb{Z}\gamma_1$ as soon as $2\zeta/(q_n - 1) \le |\gamma_1|$, and $0$ is not in it. So the choice (f) fails for each large $n$.

(2) Theorem 9.71.8, part 4, and Lemma 9.1.2.

(3) Proposition 9.84.6 needs $2 \le m_0 < m$, so $m \ge 3$. Corollary 9.84.7, part 1, says that the kernel case needs $m \ge 3$.

(4) Proposition 9.84.6, part 2, gives the first claim. Each core has the dimension $m_0$ with $2 \le m_0 < m$, so the repetition stops. $\square$

So an induction on $m$ through padding has this shape. The step holds: M of the core gives M of the padding (Proposition 9.84.6). There is no base case $m = 1$. The base case is $m = 2$, and there it is the question M($F_{ex}$) itself, which is open in this section. Section 9.92 proves it (Theorem 9.92.5), so the induction reaches every padding of a field with $m = 2$. A field $F_{ex}$ with $m \ge 3$ whose choices lie in no proper direct summand that contains $\gamma_1$, for example with $\theta_n$ that use all coordinates, or with $t_2$ outside every field $\mathbb{M}_0$, is not reached by Proposition 9.84.6 as stated. Being a padding is a property of a presentation, and such a field might have another presentation that is a padding.

### Part E. A full good ring at $F_{ex}$

Theorem 9.77.2 says what M gives for a pair of $\mathcal{P}_m$: a T5 field inside $F$ with the given value basis, and a full good ring of corank 2. These are necessary conditions for M($F_{ex}$). So a failure of one of them at $F_{ex}$ would prove that M($F_{ex}$) fails. We show that both hold at $F_{ex}$ for the value basis $x$, without M.

**Proposition 9.84.9 (a full good ring of corank 2 at $F_{ex}$).** Let $F = F_{ex}$. Put $\beta_1 = \gamma_1$ if $\gamma_1 > 0$ and $\beta_1 = -\gamma_1$ otherwise, and for $i \ge 2$ put $\beta_i = \gamma_i + N_i\beta_1$, with $N_i \in \mathbb{N}$ so large that $\beta_i > 0$. Put $x'_i = t^{\beta_i}$. Then:

1. $\beta$ is a basis of $\Gamma$ with all $\beta_i > 0$, $k(x') = K_0$, $\nu(t_1) = \varepsilon_0 > 0$ and $\nu(t_2) = \sigma_1 > 0$.
2. $R_0 = k[x', t_1, t_2]_{(x', t_1, t_2)}$ is a full good ring of corank $2$ of $F$ with the parameters $(x', t_1, t_2)$ and $k(x') = K_0$. So $F$ has a full good ring of corank $2$, as GR($m$) of Definition 11.31.9, part 5, asks.
3. $F$ is a T5 field of itself (Definition 11.31.9, part 2), and $h(F) = F^h$. So both conclusions of Theorem 9.77.2 hold at $F$ for the value basis $x$, with $t_1$, $t_2$ and $x'' = x'$, without the hypothesis M($F$).
4. Part 3 holds with each monomial value basis $x^A$, $A \in \operatorname{GL}_m(\mathbb{Z})$, in the place of $x$.

Status: a result of this project from the mdir research notes, checked by the referee report on them, with its repair R7: parts 3 and 4 and the scope of the text after the proof. It is relative to Theorem 9.71.8, parts 2 and 4.

This statement is not in Lean.

*Proof.* (1) The matrix that takes $\gamma$ to $\beta$ is triangular with the diagonal entries $\pm1$, so it lies in $\operatorname{GL}_m(\mathbb{Z})$, and $\beta$ is a basis of $\Gamma$. So each $x_i$ is a Laurent monomial in $x'$ and each $x'_i$ is a Laurent monomial in $x$, and $k(x') = K_0$. The least exponent of $t_1 = g_0 = \sum_{j \ge 0}t^{\varepsilon_j}$ is $\varepsilon_0$, so $\nu(t_1) = \varepsilon_0 > 0$. By Theorem 9.71.8, part 2, with $a_0 = 0$, we get $\nu(t_2) = \nu(t_2 - a_0) = \rho_0 = \sigma_1 = \varepsilon_1/Q_1 > 0$.

(2) The $m + 2$ elements $x', t_1, t_2$ generate $F = K_0(t_1, t_2)$ over $k$, and $\operatorname{trdeg}_kF = m + 2$. So they are algebraically independent over $k$, and $k[x', t_1, t_2]$ is a polynomial ring. Its localization $R_0$ at the maximal ideal $(x', t_1, t_2)$ is a regular local ring of dimension $m + 2$, essentially of finite type over $k$, with the fraction field $F$ and the regular system of parameters $(x', t_1, t_2)$. Each of these generators has a positive value. So $\nu \ge 0$ on the polynomial ring and $\nu > 0$ on the ideal $(x', t_1, t_2)$. An element of the polynomial ring outside this ideal has a nonzero constant term, so it has the value $0$. So $R_0$ lies in the valuation ring, and its maximal ideal lies in $\mathfrak{m}_\nu$: $R_0$ is dominated by $\nu$. The values $\beta_1, \dots, \beta_m$ form a basis of $\Gamma = \Gamma_F$, so they are linearly independent over $\mathbb{Q}$, and $\Lambda_{R_0} = \Gamma_F$. So $R_0$ is a full good ring of corank $2$ (Definition 11.31.1, parts 1 and 2).

(3) Definition 11.31.9, part 2, asks for a subfield $K = k(x, t_1, t_2) \subseteq F$ with $F/K$ finite, with data $(x, t_1, t_2)$ of Target T5 for $K$, and with $\Gamma_K = \Gamma_F$. For $K = F$ these hold: $F/F$ is finite, the data are data of Target T5 by Theorem 9.71.8, part 4, and $\Gamma_K = \Gamma_F$. The field $h(F)$ is the henselization of $F$ inside $F^h$, which is $F^h$. So part 1 of Theorem 9.77.2 holds with $E' = F$, and part 2 holds with $R = R_0$ and $x'' = x'$, by part 2.

(4) Let $A \in \operatorname{GL}_m(\mathbb{Z})$. Then $k(x^A) = K_0$, and the values of $x^A$ form a basis of $\Gamma$. Definition 9.1.1 uses $x$ only through $K_0$, through $x \in K_0^m$, and through the linear independence of the $\nu(x_i)$ over $\mathbb{Q}$ (Step 6 of the proof of Theorem 9.77.2). So $(x^A, t_1, t_2)$ are data of Target T5 for $F$, and the proof of part 3 goes through. $\square$

The same proof works for every field $K_0(t_1, t_2)$ of data of Target T5. Replace $t_i$ by $t_i^{-1}$ if $\nu(t_i) < 0$, and by $t_i - c$ with $c \in k$ the residue of $t_i$ if $\nu(t_i) = 0$. This is possible because the residue field is $k$. Then $\nu(t_i) > 0$, and the ring $k[x', t_1, t_2]_{(x', t_1, t_2)}$ is a full good ring of corank 2. So GR($m$) holds at every field of data of Target T5 with $\Gamma_{K_0} \cong \mathbb{Z}^m$, and in particular at every field $F_{ex}$. This does not touch Problem 11.31.13, which asks for GR(2) on all of $\mathcal{P}_2$: the ring $R_0$ exists because $F$ itself is a rational field $K_0(t_1, t_2)$.

Theorem 9.77.2 is a statement for every value basis $\tilde x \in F^m$ of $F$. Proposition 9.84.9 checks its conclusions at $x$ and at the monomial value bases $x^A$, for which $k(x^A) = K_0$. Let $\tilde x \in F^m$ be a value basis with $k(\tilde x) \ne K_0$, for example $\tilde x_1 = x_1(1 + t_1)$ and $\tilde x_i = x_i$ for $i \ge 2$. At such a basis we have not checked the conclusions. So Theorem 9.77.2 gives no obstruction to M($F_{ex}$) at the value basis $x$ or at a monomial value basis. At other value bases the question is not checked.

### Part F. What the results say about other approaches

**Remark 9.84.10 (an explicit $t_2$ gives nothing new).** One could try to construct $t_2$ explicitly as a limit of the sequence $(a_n)$ and then check the conditions of a datum of Theorem 9.4.6 by hand. There is nothing to construct.

1. The sequence $(a_n)$ has no limit. By Theorem 9.71.8, part 2, $\nu(a_{n+1} - a_n) = \rho_n$ increases strictly to the finite number $\rho$. So $(a_n)$ is pseudo Cauchy, and it is not Cauchy.
2. The pseudo-limits of $(a_n)$ form the ball $\nu(t'_2 - t_2) \ge \rho$ (Remark 9.71.18), and each point of the ball is a choice (h). So there is no preferred $t_2$.
3. As subfields of $\mathbb{M}$, different choices give different fields in general. Let $u \in \mathbb{M}$ with $\nu(u) \ge \rho$ and $u \notin F$. Then $t_2 + u$ is a pseudo-limit, and $t_2 + u \notin F$, so $K_0(t_1, t_2 + u) \ne F$. Such $u$ exist. Otherwise $F$ contains the ball $\nu(u) \ge \rho$, so it contains an element $b$ of value $\rho'$ for some $\rho' \ge \rho$ in $\mathbb{Q}\Gamma$, and $bv$ for each $v$ in the valuation ring of $\mathbb{M}$. Then $F$ contains the valuation ring of $\mathbb{M}$, and $F = \mathbb{M}$. But $\Gamma_F = \Gamma \ne \mathbb{Q}\Gamma$.
4. We do not know whether different choices give valued fields that are not isomorphic, or different answers to M. Remark 9.71.18 makes no claim on this. So M($F_{ex}$) is one question for each choice.
5. For a given choice, a datum $(E, \eta)$ with $\eta \in F^h$ and $F \subseteq E(\eta)$ exists if and only if M($F$) holds (Corollary 9.71.11, part 2, Theorem 9.79.14 and Remark 9.79.28). A datum with $x$ algebraic over its base reduces to the base $E$ (Proposition 9.79.16). So to check a datum by hand is to prove M($F$), unless the base is transverse. A flag with $r = 1$ (Corollary 9.84.3) is the form such a transverse datum takes when the new coordinate is value-transcendental.

Status: a remark of this project from the mdir research notes, checked by the referee report on them, with its repair R8: item 2 is Remark 9.71.18, item 1 follows at once from Theorem 9.71.8, part 2, and item 3 claims different fields only as subfields of $\mathbb{M}$.

This statement is not in Lean.

**Remark 9.84.11 (what a proof that M($F_{ex}$) fails must survive).** No obstruction to M($F_{ex}$) is known. For $m = 2$ there is none, since M($F_{ex}$) holds (Theorem 9.92.5). The following items narrow where one could be. Each item says whether it is proved or heuristic.

1. Frobenius (proved, by Proposition 9.72.7, part 1). M($G$) holds if and only if M($G^p$) holds, for each valued function field $G$ over the perfect field $k$. Apply this to $G = F^{1/p^j}$ inside $\mathbb{M}$, whose $p$-th power is $F^{1/p^{j-1}}$. So M($F$) holds if and only if M($F^{1/p^n}$) holds, for each $n$. An obstruction cannot depend on the Frobenius level, and the Frobenius ladder of Section 9.78 and Proposition 9.79.11 asks the same question at each rung.
2. Padding (proved, by Proposition 9.84.6). An obstruction for a padding is an obstruction for its core. So it must be visible in the dimension of the core. A value-transcendental adjunction carries no obstruction (Theorem 9.84.1).
3. Finite truncations. Proved, by Remark 9.79.27: each truncated field $F_N$ of Model A has M. Heuristic: so an obstruction would have to use the whole infinite tower $K^{(n)} \subseteq F^h$, that is, the failure of FIN at $E$. This second sentence is not a proof, because the fields $F_N$ are not subfields of $F_{ex}$, and no result moves M between them and $F_{ex}$.
4. Necessary conditions for M (proved, by Proposition 9.84.9). Both conclusions of Theorem 9.77.2 hold at $F_{ex}$ for the value basis $x$ and for each monomial value basis. At other value bases they are not checked. The closed routes of Remark 9.79.28 and Theorem 9.81.13 close tools for a proof of M. They are not obstructions to M.
5. Purely inseparable ascent (heuristic, relative to Volume 3, Theorem 4.2.2). By the theorem of Temkin, for each finite set $S$ in the valuation ring of $F$ there is a finite purely inseparable extension $L/F$ such that the extension of $\nu$ to $L$ has a regular center that contains $S$. Such an $L$ lies in $F^{1/p^n}$ for some $n$, and M($F^{1/p^n}$) is equivalent to M($F$) by item 1. So an obstruction would have to be a failure of M along a purely inseparable tower $F \subseteq L \subseteq F^{1/p^n}$ whose two ends have the same answer. The theorem of Temkin gives the local uniformization of finite sets, not M. So this item is only a heuristic constraint.
6. Expectation (heuristic). M($F$) for a function field is expected to follow from the embedded local uniformization of valuations of rank one in the dimension $\operatorname{trdeg}_kF$: monomialize finitely many elements, and then order them by more blowing up. So a proof that M($F_{ex}$) fails would be expected to give a counterexample to embedded local uniformization in dimension $m + 2 \ge 4$ in characteristic $p$, which is expected to hold. This makes a negative answer unlikely. Nothing in this section proves M($F_{ex}$).
7. The step that is left (heuristic). The distance of $t_2$ to $\operatorname{cl}(t_1)$ is $\rho$, and it is not attained (Theorem 9.71.8, part 3). The approximants $a_n$ lie in $K_0(s_n) = E(s_n)$. Indeed $s_{j-1} = A_j(s_j) + c_j$ with $c_j \in K_0$, so $t_1 = s_0 \in K_0(s_n)$, and the $m_j$ lie in $K_0$. Also $[K^{(n)} : K^{(0)}] = Q_n$ with $K^{(0)} = h(E)$ (Theorem 9.71.8, part 1). So $t_2$ behaves like an element of algebraic type over $E$ with an infinite tower of immediate steps of growing degree. The handbook has tools for the ascent of M along immediate steps of transcendental type (Theorem 3.58.7) and along finite steps (Theorem 11.31.6 and Lemma 3.45.8), and Section 3.59 has tools of algebraic type for finite towers. None of them covers an infinite immediate tower of growing degree. This is the step that M($F_{ex}$) needs, and it is the same obstacle as the failure of FIN at $E$ and at $U$ (Theorem 9.71.8, part 5; Theorem 9.71.9, part 3).

Status: a remark of this project from the mdir research notes, checked by the referee report on them, with its repair R9: the second sentence of item 3 is marked heuristic, item 6 says "is expected to follow from", and item 7 cites Theorem 9.71.8, part 5, and Theorem 9.71.9, part 3.

This statement is not in Lean.

**Example 9.84.12 (the smallest choice).** Take the example after Setting 9.71.6: $m = 2$, $p = 2$, $q_1 = 16$, $\gamma = (1, \sqrt2)$ and $z = x_1$, so $\zeta = 1$, $\kappa_1 = 1/15$, and $\theta_1 \in (\mathbb{Z} + \mathbb{Z}\sqrt2) \cap (1/15, 1/15 + 1/16)$.

1. By Proposition 9.84.8, part 3, this field is not a padding, and the kernel case does not occur. So the reduction of Part C gives nothing here.
2. Proposition 9.84.9 gives the full good ring $k[x', t_1, t_2]_{(x', t_1, t_2)}$ with $x' = (x_1, x_2x_1^N)$ for each $N \ge 0$ with $\sqrt2 + N > 0$. Here $N = 0$ works, so $x' = x$ and the ring is $k[x_1, x_2, t_1, t_2]_{(x_1, x_2, t_1, t_2)}$.
3. M($F$) is equivalent to each form listed in Remark 9.79.28.
4. This field has no flag (Theorem 9.85.4). By Remark 9.84.5, item 2, no field $k(x^a, t_1, t_2)$ with $a \in \mathbb{Z}^2$ is the base of a flag of it.

Status: an example of this project from the mdir research notes, checked by the referee report on them, with its repair R10 in item 4.

This statement is not in Lean.

### What stays open

1. M($F_{ex}$). For $m = 2$ it holds for each admissible choice, also for the smallest choice of Example 9.84.12 (Theorem 9.92.5). For $m \ge 3$ it holds for the paddings of fields with $m = 2$, and it is conditional otherwise (Remark 9.92.12). The question is asked for each choice of $t_2$, and we do not know whether the answer can depend on the choice.
2. Flags at $m = 2$. Does some field $F_{ex}$ with $m = 2$ have a flag, that is, a field $K \subseteq F$ of transcendence degree $3$ with a cyclic value group, with $x$ not algebraic over $K$ and $K$ not of the form $k(x^a, t_1, t_2)$, and an element $y \in F^h$, value-transcendental over $K$, with $F \subseteq h(K(y))$? A positive answer gives M for that field (Corollary 9.84.3). No: Theorem 9.85.4.
3. The converse. Does M($F_{ex}$) imply that $F_{ex}$ has a flag? At $m = 2$ no flag exists, so the implication holds exactly when M($F_{ex}$) fails (Remark 9.85.8); for $m \ge 3$ the base of a flag has the shape of Corollary 9.85.7.
4. The fields $F_{ex}$ with $m \ge 3$ that are not paddings for any presentation. Proposition 9.84.6 reduces only the choices that lie in a proper direct summand that contains $\gamma_1$, with $t_2$ in the matching Hahn field.
5. Value-transcendental descent. Does M($K(y)$) imply M($K$) when $y$ is value-transcendental over $K$? A positive answer makes padding an equivalence: M($F$) holds if and only if M($F_0$) holds, in Proposition 9.84.6.
6. M along an infinite immediate tower of algebraic type. Let $E \subseteq F$ with M($E$), and let $t_2 \in F$ be a pseudo-limit of a sequence $a_n \in E(s_n)$, where $E \subseteq E(s_1) \subseteq E(s_2) \subseteq \cdots \subseteq F^h$ is an infinite immediate tower with M($E(s_n)$) for each $n$ and $[h(E(s_n)) : h(E)] \to \infty$. When does M($E(t_2)$) hold? For $F_{ex}$ this is M($F$) itself. It is the infinite form of the steps of algebraic type of Section 3.59. This is a new form of the question, not a reduction of it. Section 9.85 proves the non-uniform form (Theorem 9.85.14 and Corollary 9.85.15), shows that the uniform forms fail at $F_{ex}$ (Theorem 9.85.21), and reduces what is left to Question 9.85.25. Section 9.86 makes the level of the non-uniform form uniform in the degree of the problem (Theorem 9.86.15) and writes what is left as SD($F(r_n)/F_{ex}$) for $n \ge 2$ (Proposition 9.86.6).
7. Theorem 9.77.2 at the value bases $\tilde x$ of $F_{ex}$ with $k(\tilde x) \ne K_0$.
8. The kernel case for the other choices: with $\lambda$ zero on $\zeta$ and on each $\varepsilon_{j-1}/Q_{j-1}$, but with some $\theta_n \notin H_\lambda$ or $t_2 \notin \mathbb{M}_\lambda$. Does $F$ lie in the closure of $E_i'^{ac}$ in $\mathbb{M}$?

### Exercises

1. Let $K = k(x_1, x_2) \subseteq \mathbb{M}$ with $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, as in Example 9.84.12, and let $y \in \mathbb{M}$ with $\nu(y) = \sqrt3$. Show that $y$ is value-transcendental over $K$. For $P = y^2 + x_1y + x_2$, find the values of the three terms, and show that $\nu(P) = \sqrt2$ with the leading term $x_2$. *Hint:* if $\sqrt3 = a + b\sqrt2$ with $a, b \in \mathbb{Q}$, square both sides and get $ab = 0$. Then compare $\sqrt2 < 1 + \sqrt3 < 2\sqrt3$, and use Lemma 6.16.1, parts 1 and 4.
2. In Exercise 1, put $u' = (x_1, x_2, y)$. Show that the vectors $e_P = (0, 1, 0)$, $(0, -1, 2)$ and $(1, -1, 1)$ of Steps 4 and 5 of the proof of Theorem 9.84.1 have positive values under $w'$. Show that $\beta = ((1, 0, 0), (0, -1, 1), (0, 1, 0))$ is a basis of $\mathbb{Z}^3$ in which all three vectors have coordinates in $\mathbb{N}$, and that $P = u''_3(1 + u''_1u''_2 + u''^2_2u''_3)$ for $u'' = (x_1, y/x_2, x_2)$. So $P$ is a monomial times a unit of $k[u'']_{(u'')}$. *Hint:* the determinant of $\beta$ is $-1$, and $\nu(y/x_2) = \sqrt3 - \sqrt2 > 0$.
3. Prove part 1 of Proposition 9.84.8 with the choice (f) alone: for $\Gamma = \mathbb{Z}\gamma_1$, show that the interval $(\kappa_n, \kappa_n + \zeta/q_n)$ contains no element of $\Gamma$ when $q_n > 1 + 2\zeta/|\gamma_1|$. *Hint:* $\kappa_n + \zeta/q_n < 2\kappa_n$.
4. Let $m = 2$. Show directly that $k(x_1^2x_2, t_1, t_2)$ is not the base of a flag of $F_{ex}$. *Hint:* the matrix with the rows $(2, 1)$ and $(1, 1)$ has the determinant $1$. Use Proposition 9.79.23, part 1, with $i = 2$, and Proposition 9.84.4.
5. Let $F$ be the padding of $F_0$ by $\Gamma_1 = \mathbb{Z}\delta_1$, as in Proposition 9.84.6 with $m - m_0 = 1$. Show that the choices are in the kernel case of Corollary 9.84.7 for a monomial basis $y' = x^A$ and the coordinate $\lambda$ dual to $\delta_1$. *Hint:* a basis $\gamma_1, \gamma'_2, \dots, \gamma'_{m_0}$ of $\Gamma_0$ together with $\delta_1$ is a basis of $\Gamma$, so its monomials are $x^A$ for some $A \in \operatorname{GL}_m(\mathbb{Z})$. The map $\lambda$ vanishes on $\Gamma_0$, which contains $\zeta$, each $\varepsilon_j/Q_j$ and each $\theta_n$.
6. In the proof of Proposition 9.84.4, case $r = 1$ and $y_1 \in F^h$, show that $F^h = h(K(y))$. Say which inclusion uses that $F^h$ is henselian, and which inclusion uses that $h(K(y))$ is henselian. *Hint:* the henselization of a subfield $B \subseteq F^h$ inside $F^h$ is the smallest henselian subfield of $F^h$ that contains $B$ [EP].

### What this section does not prove

1. It does not decide M($F_{ex}$) for any choice, also not for the smallest choice of Example 9.84.12. Section 9.92 decides it for $m = 2$ (Theorem 9.92.5).
2. It does not prove that M descends along value-transcendental adjunctions.
3. It does not treat the fields $F_{ex}$ with $m \ge 3$ that are not paddings, and it does not treat the other choices of the kernel case.
4. It does not decide whether a field $F_{ex}$ has a flag. Section 9.85 shows that no field $F_{ex}$ with $m = 2$ has a flag (Theorem 9.85.4).
5. It does not prove that the choice of $t_2$ changes the valued field $F_{ex}$ up to isomorphism, or the answer to M.
6. It does not check Theorem 9.77.2 at value bases $\tilde x$ with $k(\tilde x) \ne K_0$.
7. It formalizes only some of its statements in Lean, and some only in part (see their Lean lines). Theorem 9.84.1, part 1, is in Lean only in part, part 3 is not in Lean, and the statements on the choices of Setting 9.71.6 are not in Lean.

### The next step

The reductions of this section end at the fields $F_{ex}$ with $m = 2$, and there the question is M($F_{ex}$) itself. The step that it needs is item 6 of What stays open: the ascent of M along an infinite immediate tower of algebraic type, which is the form in which the failure of FIN at $E$ meets M. The flag questions, items 2 and 3, are open. Section 9.85 closes item 2 and removes item 3 at $m = 2$, and it treats item 6. Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5).

### Status

- Theorem 9.84.1, Corollary 9.84.3, Propositions 9.84.4, 9.84.6, 9.84.8 and 9.84.9, Corollary 9.84.7, Remarks 9.84.2, 9.84.5, 9.84.10 and 9.84.11, and Example 9.84.12 are results of this project from the mdir research notes, checked by the referee report on them, which found no gap and no false statement. We apply the repairs R1 and R2 (Theorem 9.84.1 and Remark 9.84.2), R3 (Corollary 9.84.3), R4 (Remark 9.84.5 and Example 9.84.12), R5 (Corollary 9.84.7), R6 (Proposition 9.84.8), R7 (Proposition 9.84.9 and the text after it), R8 (Remark 9.84.10), R9 (Remark 9.84.11), R10 (Example 9.84.12) and R11 (the plan of the section).
- Left out: the proposition of the research notes on the ball of pseudo-limits, which is Remark 9.71.18 (repair R8). Remark 9.84.10 cites Remark 9.71.18 in its place. The suggested edits of Setting 9.71.6 and of Section 9.71 are not made (repair R11). Proposition 9.84.8, part 1, takes the place of the edit of Setting 9.71.6. The heuristic search for a flag base at the smallest choice is also left out.
- The description of the kernel case in Corollary 9.84.7 follows a research note on the Jacobian criterion for bases, checked by the referee report on it, with the repairs R6 and R7 of that report.
- Relativity: Theorem 9.84.1 rests on Lemma 6.16.1, Lemma 3.45.17, Lemma 11.31.2, Lemma 11.31.3 and Proposition 11.31.4, whose cited input is [Ful93, Section 2.6], through Lemma 3.50.2. Corollary 9.84.3, part 2, is relative to Theorem 9.4.6. The results on $F_{ex}$ are relative to Theorem 9.71.8.
- In Lean: Theorem 9.84.1, parts 1 and 2, for one element (tamnd/singularity-lean#1159 and #1166), and part 2 and the value group of part 1 for a family (tamnd/singularity-lean#1168); Proposition 9.84.6, part 2, for a padding by one element; Corollary 9.84.7, part 4, and a step of part 1; Proposition 9.84.8, part 1; and Exercise 3 (`Singularity.T5MAscent.not_choiceF_of_large`). The results on the padding and the kernel case hold in Lean without a hypothesis, since `Singularity.T5ValueAscent.valueTranscendentalAscent` proves `Singularity.T5MAscent.ValueTranscendentalAscent`. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. If the values of $y$ are independent of the values of $K$, then each polynomial in $y$ over $K$ has exactly one term of least value. A good ring of $K$ makes the coefficients monomials, the new elements $y_j$ become new monomial parameters, and the sign chart of Section 11.31 makes the least term divide the others. So M goes up from $K$ to $K(y)$. At $F_{ex}$ the observation applies to the monomials of the value group that the choices do not use, and it lowers the dimension until $m = 2$.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations are immediate and minimal among the henselian fields that contain the base, in Proposition 9.84.4.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Section 2.6, through Lemma 3.50.2, in Lemma 11.31.2 and Proposition 11.31.4, and so in Theorem 9.84.1.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: a field of Hahn series with a divisible value group and an algebraically closed residue field is algebraically closed and maximally complete, in Corollary 9.84.7.
