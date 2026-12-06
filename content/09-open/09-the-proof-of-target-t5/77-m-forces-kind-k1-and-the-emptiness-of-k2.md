---
title: "M forces the kind (K1), and the question whether (K2) is empty"
nodes: []
sources: [EP, KT18, Ful93, Mat, EGA4, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## M forces the kind (K1), and the question whether (K2) is empty

Section 9.74 sorts the pairs of the class $(\mathrm O)_G$ that are not of kind (K1) into the kinds (K2), (K3) and (K4). On kind (K2) it gives a normal form (Proposition 9.74.5) and asks whether M holds there (Question 9.74.6). This section answers that question at every instance, and the answer is no.

The main result is short. Let $(F, \nu)$ be a pair of $\mathcal{P}_m$, and let $x$ be a value basis of $F$. If M($F$) holds, then $F$ lies in the henselization of a field $K_0(t_1, t_2)$ with $t_1, t_2 \in F$ and with the given $x$ (Theorem 9.77.2). So M($F$) gives kind (K1), with no hypothesis on $\tau$ and without T5-M($m$). The proof is the good ring of Lemma 11.31.3, followed by a unimodular change of its monomial parameters by units. Then Proposition 11.31.5 places $F$ inside the henselization of a rational field over $K_0$.

From this we get the following.

- M fails on every pair of kind (K2), (K3) or (K4) (Corollary 9.77.3). So Question 9.74.6 has the answer no at each instance. An instance exists if and only if kind (K2) is not empty, and whether it is empty is open (Question 9.77.12).
- GAP$_m$ holds if and only if (N1) and (N2) hold and each pair of $(\mathrm O)_G$ has kind (K1) (Corollary 9.77.4). No other hypothesis is needed.
- A member of kind (K2) is the same thing as a finitely generated subfield, not of kind (K1), of the henselization of a field with M of a certain shape (Corollary 9.77.6). Off kind (K1), the absence of a datum of Theorem 9.4.6 is automatic (Proposition 9.77.5).
- Kind (K2) splits by the $p$-degree of $\hat F$. The part with full $p$-degree is empty under (CT) of Definition 9.73.1. The other part is empty under a finiteness statement FIN$_{(K2)}$ at $\delta = 1$, and this is open at $\delta = 2$ (Theorem 9.77.7).
- Each pair of kind (K2) breaks the exchange property inside $F^h$ (Lemma 9.77.8). So the exchange property on all of $(\mathrm O)_G$ makes kind (K2) empty (Proposition 9.77.9).

We do not use (TERM) on all data of T5-R with $\tau = 1$ in this section. Where we use (TERM), we assume it at the fields where we apply it, or we assume (TERM)$_{(\mathrm O),\tau=1}$ of Definition 9.74.1, and we state it as a hypothesis.

The tools are Section 9.60 (Setting G and Lemma 9.60.1), Section 9.66 (the kinds, the class $(\mathrm O)_G$ and (EX-O)), Section 9.73 (CT fields), Section 9.74 (the normal form of kind (K2)) and Section 11.31 (good rings and T5 fields).

### Setting

We use the Setting of Section 9.74. So $(F, \nu)$ is a valued function field over the algebraically closed field $k$ of characteristic $p$, of rank one with residue field $k$, with $\operatorname{trdeg}_kF = m + 2$ and $m \ge 1$. The values of $x = (x_1, \dots, x_m)$ form a basis of $\Gamma_F$, $K_0 = k(x)$, and $\mathbb{M}$ is a big field. Each pair $(F, \nu) \in \mathcal{P}_m$ with each such choice of $x$ is in Setting G (Section 9.60). Closures and henselizations of subfields of $F^h$ are taken in $\hat F$, and $h(B)$ is the henselization of $B$ inside $F^h$. We use the facts (R1) to (R6) of Section 9.60, the words of the Setting of Section 9.66 and the words for presentations of Section 9.74.

Kind (K1) is the property: there are $a, b \in F$ with $F \subseteq h(K_0(a, b))$. It makes sense for every pair $(F, x)$ in Setting G, in $(\mathrm O)_G$ or not. The kinds (K2), (K3) and (K4) each begin with "not (K1)" (Section 9.66).

Let $(F, x) \in (\mathrm O)_G$ have kind (K2). We call a pair $(s, \eta)$ with the properties of Proposition 9.74.5 a *normal form* of $(F, x)$, and we put $K'' = K_0(s, \eta)$. We use two facts on it.

- (F1) $\hat{K''} = \hat F$. By Proposition 9.74.5, part 1, $h(K'') = F^h$. By (R2), $K''$ and $F$ are both dense in $F^h$, so they have the same completion.
- (F2) The swapped data $(x, \eta, s)$ are data of T5-R for $K''$. The field $F^h$ is algebraic over $K''$ and contains $F$, so $\operatorname{trdeg}_kK'' = m + 2$, and $\eta, s$ are algebraically independent over $K_0$. The extensions $K_0(\eta)/K_0$ and $K''/K_0(\eta)$ are immediate, because $F^h/K_0$ is immediate. Since $s \notin \operatorname{cl}(\eta)$, (R5) gives $\operatorname{dist}(s, K_0(\eta)) \le \operatorname{dist}(s, K_0(\eta)^{ac}) < \infty$. So Definition 9.1.1 holds for $(x, \eta, s)$ with $\lambda_2 < \infty$, and these are data of T5-R (Definition 9.1.4).

### Part A. The definitions

**Definition 9.77.1 (emptiness of (K2), M-gap fields, hidden fields of (O), and four statements).**

1. (K2-EMPTY) is the statement: no pair of $(\mathrm O)_G$ has kind (K2). We also write it as (K2) $= \emptyset$, and we write (K3) $= \emptyset$ and (K4) $= \emptyset$ in the same way.
2. An *M-gap field* is a field $K$ of data $(x, t_1, t_2)$ of T5-R such that $\tau(K) = 1$, (C) fails for $K$ at each $V \in \hat K$, the data are not bi-closed, and M($K$) holds.
3. Let $(F, x) \in (\mathrm O)_G$ have kind (K2). A *hidden field of (O)* of the pair is a field $K = K_0(a, b)$ with $a, b \in F^h$ such that $(x, a, b)$ are data of T5-R for $K$, $K$ lies in (O), $\tau(K) = 1$ and $h(K) = F^h$. The first part of the data is the given $x$.
4. (EX-G) is the statement: for each pair $(F, x) \in (\mathrm O)_G$ and all $y, w \in F^h$ with $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$, we have $w \in \operatorname{cl}(y)$.
5. FIN$_{(K2)}$ is the statement: for each pair $(F, x)$ of kind (K2) and each normal form $(s, \eta)$ of it, $[A(U) : N(U)] < \infty$ for $U = k(x, s)$. Here $A(U)$ and $N(U)$ are as in Section 9.7, for the data $(x, \eta, s)$ of $K''$, so they are taken in $K''^h = F^h$.
6. A pair of kind (K2) lies in (K2-cont) if $[\hat F : \hat F^p] = p^{m+2}$. Otherwise it lies in (K2-disc).

Status: definitions of this project from the k2 research notes, checked by the referee report on them, with its repairs R7 and R8. Parts 3 and 6 are in the form of these repairs: a hidden field of (O) uses the given $x$, and the two parts of (K2) are defined by the $p$-degree of $\hat F$ alone.

This statement is not in Lean.

(EX-G) is (EX-O) of Section 9.66, asked on all pairs of $(\mathrm O)_G$ and not only on the fields of (O). In part 3 the condition "the same $x$" matters. With the same $x$, the closures of $K$ and of $(F, x)$ are the same, because $\hat K = \hat F$ and the closures do not depend on the big field (Lemma 9.8.2, part 2). With another value basis the closure changes. Part 6 does not depend on the normal form, because it uses only $\hat F$. Theorem 9.77.7 relates it to the derivations of $K''$.

### Part B. M forces kind (K1)

**Theorem 9.77.2 (M gives a henselian presentation inside $F$ with the same $x$).** Let $(F, \nu) \in \mathcal{P}_m$, and let $x \in F^m$ have values that form a basis of $\Gamma_F$. Put $K_0 = k(x)$. Assume M($F$). Then:

1. There are $t_1, t_2 \in F$ such that $(x, t_1, t_2)$ are data of Target T5 for $E' = K_0(t_1, t_2)$, $E'$ is a T5 field of $F$ (Definition 11.31.9, part 2), and $h(E') = F^h \supseteq F$. In particular $(F, x)$ has kind (K1), with $a = t_1$ and $b = t_2$.
2. $F$ has a full good ring $R$ of corank 2 (Definition 11.31.1) with parameters $(x'', t_1, t_2)$ such that $k(x'') = K_0$.

There is no hypothesis on $\tau_x(F)$, and T5-M($m$) is not assumed.

Status: a result of this project from the k2 research notes, checked by the referee report on them, with its repair R1 in Step 5. It is relative to Lemma 11.31.3 and Proposition 11.31.5, which are results of this project with the cited input [Ful93, Section 2.6], [Mat], [EGA4] and [Stacks].

Lean: the theorem is in Lean in part, with no named hypothesis (tamnd/singularity-lean#1185). The Lean statements take $k$ algebraically closed of characteristic $p$, $F$ finitely generated over $k$ with $\operatorname{trdeg}_kF = m + 2$ and $m > 0$, a valuation of rank one with the residue field $k$, and $x$ with nonzero entries whose values form a basis of $\Gamma_F$. Part 2 is `Singularity.T5FullGoodRing.exists_isFullGoodRingTwo_of_hasPropertyM`, with a full good ring of corank 2 in the form `Singularity.T5KindOne.IsFullGoodRingTwo`. Of part 1, `Singularity.T5FullGoodRing.exists_le_henselization_of_hasPropertyM` gives $t_1, t_2 \in F$ with $F \subseteq h(K_0(t_1, t_2))$, and `Singularity.T5FullGoodRing.isKindOne_of_hasPropertyM` gives kind (K1) (`Singularity.T5ExchangeTauOne.IsKindOne`). On $(\mathrm O)_G$ the claim on the kind is `Singularity.T5FullGoodRing.isKindOne_of_isClassOG_of_hasPropertyM`. These are the results of `Singularity.T5KindOne` (tamnd/singularity-lean#1153) without its named hypothesis `Singularity.T5KindOne.FullGoodRingOfPropertyM`, which is Lemma 11.31.3 with $A = k$ and $s = 2$. `Singularity.T5FullGoodRing.fullGoodRingOfPropertyM` proves this statement (see the Lean line of Lemma 11.31.3). The claims of part 1 that $(x, t_1, t_2)$ are data of Target T5 for $E'$, that $E'$ is a T5 field of $F$, and that $h(E') = F^h$ are not in Lean.

*Proof.* Step 0 (the class). $(F, \nu)$ lies in $\mathcal{C}(m + 2, k)$ (Definition 11.1.1), its rational rank is $m$, and $\Gamma_F \cong \mathbb{Z}^m$ is finitely generated. In the notation of Section 11.31, $s = 2$.

Step 1 (a full good ring). Apply Lemma 11.31.3 with $A = k$ and $Z = \{x_1, \dots, x_m\}$. Since $\Gamma_F$ is finitely generated, it gives a full good ring $R$ of corank 2 with parameters $(x', t_1, t_2)$, where $x' = (x'_1, \dots, x'_m)$, and
$$x_i = x'^{a_i}u_i, \qquad a_i \in \mathbb{Z}^m, \quad u_i \in R^\times \quad (1 \le i \le m).$$
Here $R \subseteq F$ is a regular local ring of dimension $m + 2$, dominated by $\nu$. Because $R$ is full, the values $\nu(x'_1), \dots, \nu(x'_m)$ form a basis of $\Gamma_F$ (Definition 11.31.1, part 2).

Step 2 (the exponent matrix is unimodular). Let $A = (a_{ij})$ be the $m \times m$ integer matrix with the rows $a_i$. A unit of a ring dominated by $\nu$ has the value $0$, so $\nu(x_i) = \sum_j a_{ij}\nu(x'_j)$. Both $(\nu(x_i))_i$ and $(\nu(x'_j))_j$ are $\mathbb{Z}$-bases of $\Gamma_F$. So there is an integer matrix $B = (b_{ji})$ with $\nu(x'_j) = \sum_i b_{ji}\nu(x_i)$. We substitute and get $\nu(x'_j) = \sum_l (BA)_{jl}\nu(x'_l)$. The $\nu(x'_l)$ are linearly independent, so $BA = I$. So $A \in GL_m(\mathbb{Z})$ and $B = A^{-1}$.

Step 3 (the change by units). Put
$$w_j = \prod_i u_i^{b_{ji}} \in R^\times, \qquad x''_j = x'_jw_j \in R \quad (1 \le j \le m).$$
Then, because $AB = I$,
$$\prod_j x''^{\,a_{ij}}_j = \prod_j x'^{\,a_{ij}}_j \cdot \prod_l u_l^{\sum_j a_{ij}b_{jl}} = x'^{a_i}u_i = x_i.$$
We apply $B$ to these identities and use $BA = I$. This gives $x''_j = \prod_i x_i^{b_{ji}}$. So $x$ and $x''$ are Laurent monomials in each other, and $k(x'') = k(x) = K_0$.

Step 4 ($R$ with the new parameters). The maximal ideal of $R$ is generated by $(x', t_1, t_2)$. Each $x''_j$ is $x'_j$ times a unit of $R$, so $(x'', t_1, t_2)$ generates the same ideal. It has $m + 2 = \dim R$ elements, so it is a regular system of parameters. Also $\nu(x''_j) = \nu(x'_j)$, so the values $\nu(x''_j)$ form a basis of $\Gamma_F$. So $R$ is a full good ring of corank 2 with the parameters $(x'', t_1, t_2)$. This is part 2.

Step 5 (the rational field). Apply Proposition 11.31.5 to $R$ with the parameters $(x'', t_1, t_2)$. It gives the following. The elements $x'', t_1, t_2$ are algebraically independent over $k$. The field $F$ is finite over $E' = k(x'', t_1, t_2) = K_0(t_1, t_2)$, and $E' \subseteq F \subseteq E'^h$, that is, there is a valued embedding $\iota$ of $F$ over $E'$ into $E'^h$. Since $R$ is full, $(x'', t_1, t_2)$ are data of Target T5 for $E'$, with $\Gamma_{E'} = \Gamma_F$.

We now show $h(E') = F^h$. The field $E'^h$ is henselian, and it is algebraic over $\iota(F)$. The henselization of $\iota(F)$ inside $E'^h$ is a henselian field that contains $E'$. So it contains the henselization of $E'$ inside $E'^h$, which is $E'^h$ itself. So $E'^h$, with $\iota$, is a henselization of $F$. The field $F^h$, with the inclusion, is also a henselization of $F$. So there is a valued isomorphism $\varphi : F^h \to E'^h$ that extends $\iota$. It is the identity on $E'$, because $\iota$ is. By (R6), $\varphi$ maps the henselization $h(E')$ of $E'$ inside $F^h$ onto the henselization of $E'$ inside $E'^h$, which is all of $E'^h$. So $h(E') = F^h$, and $F \subseteq F^h = h(E')$. The elements $t_1, t_2$ lie in $R \subseteq F$.

Step 6 (the data with the given $x$). Definition 9.1.1 uses $x$ only through the field $K_0 = k(x)$, through $x \in E'^m$, and through the condition that the $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. Item 2 of that definition holds for $x$, since the $\nu(x_i)$ form a basis of $\Gamma_F$, and $x \in K_0^m \subseteq E'^m$. Items 3 and 4 for $(x, t_1, t_2)$ are the same conditions as for $(x'', t_1, t_2)$, because $k(x) = k(x'')$ and $E' = K_0(t_1, t_2)$. So $(x, t_1, t_2)$ are data of Target T5 for $E'$. Also $F/E'$ is finite and $\Gamma_{E'} = \Gamma_F$. So $E'$ is a T5 field of $F$ (Definition 11.31.9, part 2). With $a = t_1$ and $b = t_2$, Step 5 gives $F \subseteq h(K_0(a, b))$, which is kind (K1). $\square$

The theorem sharpens Theorem 11.31.12, part 2. In that theorem the hypothesis T5-M($m$) is used only for the direction (c) $\Rightarrow$ (a). The proofs of (a) $\Rightarrow$ (b) $\Rightarrow$ (c) cite only Lemma 11.31.3 and Proposition 11.31.5. So (a) $\Rightarrow$ (c) holds with no hypothesis. What is new in Theorem 9.77.2 is this observation, together with the change of Steps 2 to 4. That change moves the parameters so that $k(x'') = K_0$, so the T5 field contains the given value basis $x$. It is the move $x''_i = x^{\beta_i}$ of Lemma 11.31.2, with units added. Remark 9.74.7, item 4, quoted Theorem 11.31.12, part 2, as it is stated, with T5-M($m$) and with an unknown value basis $x'$. The theorem removes both.

At $F_{ex}$ both conclusions hold for the value basis $x$ of Setting 9.71.6 without assuming M (Proposition 9.84.9), so the theorem gives no obstruction there.

**Corollary 9.77.3 (M fails off kind (K1)).** Let $(F, x)$ be in Setting G, and let it not be of kind (K1). Then M($F$) fails. In particular M fails on each pair of $(\mathrm O)_G$ of kind (K2), (K3), (K4a) or (K4b). Also:

1. Let $(F, x)$ have kind (K2), with a normal form $(s, \eta)$. Then M($F$) fails and M($F(\eta)$) holds. So Question 3.59.15 has the answer no for $F \subseteq F(\eta)$, and Question 9.74.6 has the answer no for $(F, x)$. So Question 9.74.6 has the answer no at each instance. An instance exists if and only if kind (K2) is not empty, and that is Question 9.77.12, which is open.
2. Let $(F, x)$ have kind (K3), and let $t'$ be a henselian presentation of $F^h$ with M. Then Question 3.59.15 has the answer no for $F \subseteq F(t'_1, t'_2)$. So both sides of the equivalence of Theorem 9.74.8, part 5, are false.
3. The statement "Question 9.74.6 has a positive answer for each pair of kind (K2)" holds if and only if (K2) $= \emptyset$.
4. Q3.59.15$_{\tau=1}$ (Definition 9.74.1, part 3) implies (K2) $=$ (K3) $= \emptyset$. More generally, let Question 3.59.15 have a positive answer for each extension $F \subseteq F(t'_1, t'_2)$, where $(F, x) \in (\mathrm O)_G$ and $t'$ is a henselian presentation of $F^h$ with M. Then (K2) $=$ (K3) $= \emptyset$.
5. A pair of kind (K2), (K3) or (K4) is a pair $(F, \nu) \in \mathcal{P}_m$ on which M fails. So it refutes each of the three equivalent statements of Theorem 11.31.12, part 3: M on all of $\mathcal{P}_m$; T5-M($m$) and IGU($m$); T5-M($m$) and GR($m$). Under T5-M($m$), such a pair has no full good ring of corank 2. So "M on all of $\mathcal{P}_m$" implies (K2) $=$ (K3) $=$ (K4) $= \emptyset$, and in particular (K2-EMPTY).

Status: a result of this project from the k2 research notes, checked by the referee report on them, with its repairs R3 and R4. It is relative to Theorem 9.77.2.

Lean: the corollary is in Lean in part, with no named hypothesis, under the hypotheses of the Lean line of Theorem 9.77.2 (tamnd/singularity-lean#1185). The first claim is `Singularity.T5FullGoodRing.not_hasPropertyM_of_not_isKindOne`. The claim on the kinds (K2), (K3) and (K4) is `Singularity.T5FullGoodRing.not_hasPropertyM_of_kinds`, with the kinds `Singularity.T5ExchangeTauOne.IsKindTwo`, `Singularity.T5ExchangeTauOne.IsKindThree` and `Singularity.T5ExchangeTauOne.IsKindFour`. On $(\mathrm O)_G$ it is `Singularity.T5FullGoodRing.not_hasPropertyM_of_isClassOG_of_kinds`. Of part 1, only the failure of M($F$) is in Lean: `Singularity.T5FullGoodRing.not_hasPropertyM_of_isClassOG_of_isKindTwo`, so Question 9.74.6 has the answer no at each instance. Part 3 is `Singularity.T5FullGoodRing.propertyMKindTwo_iff_kindTwoEmptyClassOG`, with Question 9.74.6 as `Singularity.T5KindsTwoToFour.PropertyMKindTwo` and (K2-EMPTY) as `Singularity.T5KindOne.KindTwoEmptyClassOG`. Of part 5, `Singularity.T5FullGoodRing.not_kinds_of_hasPropertyM` proves that a pair with M has none of the kinds (K2), (K3) and (K4). M($F(\eta)$) in part 1, parts 2 and 4, and the link with Theorem 11.31.12 in part 5 are not in Lean.

*Proof.* The first claim is the contrapositive of Theorem 9.77.2, part 1: each pair in Setting G is a pair of $\mathcal{P}_m$ with a value basis $x$. Each of the kinds (K2), (K3) and (K4) requires "not (K1)".

(1) M($F$) fails by the first claim. M($F(\eta)$) holds by Proposition 9.74.5, part 5. The field $F(\eta)$ is finite over $F$ and lies in $F^h$, so $F \subseteq F(\eta)$ is an instance of Question 3.59.15, and its answer is no. Question 9.74.6 asks whether M($F$) holds, and it does not. The instances of Question 9.74.6 are the pairs of kind (K2), so an instance exists exactly when kind (K2) is not empty.

(2) M($F$) fails by the first claim. The field $F(t'_1, t'_2)$ lies in $F^h = h(K_0(t'_1, t'_2))$ and is finite over $K_0(t'_1, t'_2)$, so Lemma 3.45.8 gives M($F(t'_1, t'_2)$). This is also Theorem 9.74.8, part 5.

(3) By part 1, the statement fails at each pair of kind (K2). So it holds for all of them exactly when there are none.

(4) A pair of kind (K2) gives a negative instance by part 1, with the presentation $(s, \eta)$ of Proposition 9.74.5, part 1, and $F(s, \eta) = F(\eta)$. A pair of kind (K3) gives one by part 2. Each such instance has $\tau_x(F) = 1$, and $F \subseteq F(t'_1, t'_2) \subseteq F^h$ with $F(t'_1, t'_2)/F$ finite. So it is covered by Q3.59.15$_{\tau=1}$ and by the more general hypothesis.

(5) The pair $(F, \nu)$ lies in $\mathcal{P}_m$, and M($F$) fails by the first claim. So statement (a) of Theorem 11.31.12, part 3, fails, and so do the equivalent statements (b) and (c). Under T5-M($m$), Theorem 11.31.12, part 2, gives (b) $\Rightarrow$ (a) for this pair. Since M($F$) fails, $F$ has no full good ring of corank 2. The last claim is the contrapositive of the first part of (5). $\square$

**Corollary 9.77.4 (what GAP$_m$ is).**

1. GAP$_m$ holds if and only if (N1) and (N2) hold and each pair of $(\mathrm O)_G$ has kind (K1). No other hypothesis is needed.
2. GAP$_m$ holds if and only if (N1) and (N2) hold and (K2) $=$ (K3) $=$ (K4) $= \emptyset$. In particular GAP$_m$ implies (K2) $=$ (K3) $=$ (K4) $= \emptyset$.
3. Let (K3) $=$ (K4) $= \emptyset$. Then GAP$_m$ holds if and only if (N1), (N2) and (K2-EMPTY) hold.
4. Let (N1) and (N2) hold. Then for each pair $(F, x) \in (\mathrm O)_G$, M($F$) holds if and only if the pair has kind (K1).
5. Assume (TERM)$_{(\mathrm O),\tau=1}$. Then the following are equivalent: (a) Question 3.59.15 has a positive answer for each extension $F \subseteq F(t'_1, t'_2)$, where $(F, x) \in (\mathrm O)_G$ and $t'$ is a henselian presentation of $F^h$ with M; (b) (K2) $=$ (K3) $= \emptyset$, and (N1) and (N2) hold.

Status: a result of this project from the k2 research notes, checked by the referee report on them, relative to Theorem 9.77.2. Parts 2 and 3 are stated without (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$. Part 5 keeps (TERM)$_{(\mathrm O),\tau=1}$ as a hypothesis.

Lean: part 4 is `Singularity.T5KindOneM.hasPropertyM_iff_isKindOne_of_isClassOG`, from the named statements (N1), in the form of Definition 9.8.1 (`Singularity.T5TauAlgebraic.ClassONOneCl`), and (N2) (`Singularity.T5ClassO.ClassONTwo`), which are open (tamnd/singularity-lean#1187 and #1189). `Singularity.T5KindOneM.hasPropertyM_iff_isKindOne` is the same result for a pair of $\mathcal{P}_m$ that lies in $(\mathrm O)_G$, and `Singularity.T5FullGoodRing.hasPropertyM_iff_isKindOne` is the form that takes M on the kind (K1) at the pair as a hypothesis (tamnd/singularity-lean#1185). Part 1 is in Lean for all $m$ together: `Singularity.T5KindOneM.propertyMClassOG_iff` proves that GAP$_m$ holds for each $m$ if and only if (N1), (N2) and the named statement `Singularity.T5KindOneM.KindOneClassOG` for each $m$ hold. GAP$_m$ is `Singularity.T5KindsTwoToFour.PropertyMClassOG`. Parts 2, 3 and 5 are not in Lean.

*Proof.* (1) Let GAP$_m$ hold. Proposition 9.66.7, part 3, gives (N1) and (N2). Each pair of $(\mathrm O)_G$ has M, so it has kind (K1) by Theorem 9.77.2. Conversely, let (N1) and (N2) hold and let each pair have kind (K1). Theorem 9.66.6, part 3, gives M on each pair of kind (K1), so GAP$_m$ holds.

(2) Each pair of $(\mathrm O)_G$ has exactly one of the kinds (K1) to (K4) (Proposition 9.66.7, part 4). So each pair has kind (K1) if and only if (K2) $=$ (K3) $=$ (K4) $= \emptyset$. Now apply part 1.

(3) This follows from part 2.

(4) If the pair has kind (K1), Theorem 9.66.6, part 3, gives M($F$). If M($F$) holds, Theorem 9.77.2 gives kind (K1).

(5) (a) $\Rightarrow$ (b). By Corollary 9.77.3, part 4, (a) gives (K2) $=$ (K3) $= \emptyset$. Let $K$ be a field of (O) with $\tau(K) = 1$ and data $(x, t_1, t_2)$. By Proposition 9.66.7, part 1, $(K, x) \in (\mathrm O)_G$. The hypothesis gives (TERM) at $K$. The field $K$ lies in cell 4, so, after the swap of Theorem 9.11.10, part 5, (TERM) at $K$ gives a henselian good pair of $K^h$, as in the proof of Corollary 9.66.14, part 2. By Proposition 9.74.4, part 1, it is a henselian presentation $t'$ of $K^h$ with M. Lemma 3.45.8 gives M($K(t'_1, t'_2)$), as in Corollary 9.77.3, part 2. Then (a) at $(K, x)$ and $t'$ gives M($K$). So M holds on each field of (O) with $\tau = 1$, and Proposition 9.66.7, part 2, gives (N1) and (N2).

(b) $\Rightarrow$ (a). Let $(F, x) \in (\mathrm O)_G$ have a henselian presentation $t'$ with M. Then $(F, x)$ is not of kind (K4), and by (b) it is not of kind (K2) or (K3). So it has kind (K1). Then (N1) and (N2) give M($F$) (Theorem 9.66.6, part 3), and the instance of (a) has a positive answer. $\square$

Theorems 9.74.8 and 9.74.10 give sufficient conditions for the hypothesis of part 3. Kind (K3) is empty if (TERM) holds at the field $K_0(t'_1, t'_2)$ of each henselian presentation $t'$ with M of each pair of kind (K3) (Theorem 9.74.8, part 1). Kind (K4b) is empty under (N1) and (N2), and under (TERM)$_{(\mathrm O),\tau=1}$ (Theorem 9.74.10, parts 3 and 4). Kind (K4a) is empty if (HR-R) holds at a T5 field of each pair of kind (K4a) (Theorem 9.74.10, part 2).

### Part C. Where to look for a member of kind (K2)

**Proposition 9.77.5 (off kind (K1), the class $(\mathrm O)_G$ needs only $\tau = 1$ and the failure of (C)).**

1. Let $(F, x)$ be in Setting G with $\tau_x(F) = 1$, and let (C) fail at each $V \in \hat F$. If $(F, x)$ is not of kind (K1), then $(F, x) \in (\mathrm O)_G$, it has kind (K2), (K3) or (K4), and M($F$) fails.
2. Let $F_{ex}$ be the field of Theorem 9.71.8, with its data $(x, t_1, t_2)$. Let $F'$ be a finite extension of $F_{ex}$ such that $(F', x)$ is in Setting G, with a big field $\mathbb{M}$ for $F'$. If $(F', x)$ is not of kind (K1), then $(F', x) \in (\mathrm O)_G$, it has kind (K2), (K3) or (K4), and M($F'$) fails. This needs no hypothesis on M($F_{ex}$).

Status: a result of this project from the k2 research notes, checked by the referee report on them, with its repair R10. It is relative to Theorem 9.77.2.

This statement is not in Lean.

*Proof.* (1) M($F$) fails by Corollary 9.77.3. If $F$ had a datum of Theorem 9.4.6, then M($F$) would hold, by the Setting of Section 9.66 and Proposition 9.66.2, part 2. So $F$ has no datum. Now $\tau_x(F) = 1$, (C) fails at each $V$, and there is no datum. This is the definition of $(\mathrm O)_G$ (the Setting of Section 9.66). By Proposition 9.66.7, part 4, the pair has exactly one of the kinds (K1) to (K4), and it is not (K1).

(2) The fields $F_{ex}$ and $F'$ are in Setting G with the same $x$ and the same big field, and $F'$ is algebraic over $F_{ex}$. So Lemma 9.60.1 and Theorem 9.71.8, part 6, give $\tau_x(F') = \tau(F_{ex}) = 1$. By Proposition 9.74.12, part 4, (C) fails for $F'$. Now apply part 1. $\square$

So the obstacle named in Remark 9.74.13, to keep the absence of a datum under a defect extension, is not an extra condition. A candidate for kind (K2) must be non-(K1) anyway, and then the absence of a datum is automatic. The real obstacle is to make the extension non-(K1).

**Corollary 9.77.6 (members of kind (K2) from M-gap fields).**

1. Let $(F, x)$ have kind (K2), with a normal form $(s, \eta)$. Then $K'' = K_0(s, \eta)$, with the data $(x, s, \eta)$, is an M-gap field, and $h(K'') = F^h$.
2. Conversely, let $K$ be an M-gap field with data $(x, t_1, t_2)$ and a big field $\mathbb{M}$. Let $F$ be finitely generated over $k$, with $K_0 \subseteq F \subseteq K^h$ and $h(F) = K^h$, where henselizations are taken in $\hat K$. If $(F, x)$ is not of kind (K1), then $(F, x) \in (\mathrm O)_G$, and it has kind (K2).
3. So (K2) is not empty if and only if some M-gap field $K$ has a finitely generated subfield $F \supseteq K_0$ of $K^h$ with $h(F) = K^h$ such that $(F, x)$ is not of kind (K1).
4. Let $K$ be a field of the data $(x, t_1, t_2)$ of Target T5. Then $(K, x)$ has kind (K1), with $a = t_1$ and $b = t_2$. So no field of data with its own $x$ is itself a pair of kind (K2). This holds for $F_{ex}$ of Theorem 9.71.8 and for the bi-closed Krasner limit field of Theorem 9.58.7.
5. $F_{ex}$ is an M-gap field if and only if M($F_{ex}$) holds, that is, if and only if $F_{ex}$ does not lie in (O). If M($F_{ex}$) holds, then (K2) is not empty as soon as $F_{ex}^h$ has a finitely generated subfield $F \supseteq K_0$ with $h(F) = F_{ex}^h$ such that $(F, x)$ is not of kind (K1). Such an $F$ then lies in $(\mathrm O)_G$, and M($F$) fails.
6. Let $K$ be a field of (O) with $\tau(K) = 1$, and assume (TERM) at $K$. Then $K^h$ has a henselian good pair $(u, v)$, and $K_0(u, v)$, with the data $(x, u, v)$, is an M-gap field with $h(K_0(u, v)) = K^h$. The only finitely generated subfield with the same henselization that this gives is $K$ itself, and $(K, x)$ has kind (K1). So this gives no member of kind (K2).

Status: a result of this project from the k2 research notes, checked by the referee report on them, with its repair R12 in part 6. Part 6 is conditional on (TERM) at the field $K$ where it is applied. For $m = 2$, M($F_{ex}$) holds (Theorem 9.92.5), and for every $m \ge 2$ (Corollary 9.96.22), so $F_{ex}$ is an M-gap field, and the condition of the second sentence of part 5 is the only open point there (Corollary 9.92.7, part 3).

This statement is not in Lean.

*Proof.* (1) By Proposition 9.74.5, parts 1 and 4, $(x, s, \eta)$ are data of T5-R for $K''$ with $\tau(K'') = 1$, the data are not bi-closed, M($K''$) holds and $h(K'') = F^h$. The pair $(s, \eta)$ is a henselian presentation of $F^h$, so Lemma 9.74.3, part 2, shows that (C) fails for $K''$.

(2) We first check Setting G for $(F, x)$. The field $F$ is finitely generated over $k$. The field $K^h = h(F)$ is algebraic over $F$ and over $K$, so $\operatorname{trdeg}_kF = \operatorname{trdeg}_kK = m + 2$. The field $K^h$ is immediate over $K_0$, and $K_0 \subseteq F \subseteq K^h$. So $\Gamma_F = \bigoplus_i \mathbb{Z}\nu(x_i)$, the residue field of $F$ is $k$, and the rank is one.

By (R2), $F$ and $K$ are both dense in $K^h$, so $\hat F = \hat K$. By Lemma 9.60.1, $\tau_x(F) = \tau(K) = 1$, because $K^h$ is algebraic over both. Let (C) hold for $F$ at some $V \in \hat F$, so $F \subseteq L_V$. The field $L_V$ is closed in $\mathbb{M}$, and $F$ is dense in $K^h$. So $K \subseteq K^h \subseteq L_V$, and $V \in \hat K$. This is (C) for $K$, which is excluded. So (C) fails for $F$.

Part 1 of Proposition 9.77.5 now gives $(F, x) \in (\mathrm O)_G$. The pair $(t_1, t_2)$ is a henselian presentation of $F^h = K^h$ with M. It is not bi-closed: if $t_1 \in \operatorname{cl}(t_2)$ and $t_2 \in \operatorname{cl}(t_1)$, then $K = K_0(t_1, t_2)$ lies in the algebraically closed fields $\operatorname{cl}(t_1)$ and $\operatorname{cl}(t_2)$ (Lemma 9.8.2, part 1), and the data of $K$ are bi-closed. The pair is not of kind (K1), so it has kind (K2) by the definition of the kinds in Section 9.66.

(3) This is parts 1 and 2. For "only if", take $K = K''$ and the field $F$ of the pair.

(4) $K = K_0(t_1, t_2) \subseteq h(K)$. Proposition 9.66.7, part 1, says the same for the fields of (O) with $\tau = 1$.

(5) $F_{ex}$ is a field of data of T5-R (Theorem 9.71.8, part 4) with $\tau(F_{ex}) = 1$ (part 6 of that theorem), and its data are not bi-closed (parts 3 and 7). (C) fails for it (Corollary 9.71.11, part 1). So it is an M-gap field exactly when M($F_{ex}$) holds, and by Corollary 9.71.11, part 3, this holds exactly when $F_{ex}$ does not lie in (O). The second claim is part 2 with $K = F_{ex}$, and the last claim is Proposition 9.77.5, part 1.

(6) By Proposition 9.66.7, part 1, $(K, x) \in (\mathrm O)_G$, and it has kind (K1). As in the proof of Corollary 9.66.14, part 2, (TERM) at $K$ gives a henselian good pair $(u, v)$ of $K^h$. By Proposition 9.74.4, part 1, it is a henselian presentation of $K^h$ with M, and $v \notin \operatorname{cl}(u)$, so the data $(x, u, v)$ are not bi-closed. By Lemma 9.74.3, parts 1 and 2, $(x, u, v)$ are data of T5-R for $K_0(u, v)$, with $\tau = 1$, and (C) fails for $K_0(u, v)$. So $K_0(u, v)$ is an M-gap field, and $h(K_0(u, v)) = K^h$. Part 4 gives the last claim. $\square$

### Part D. The two parts of kind (K2)

**Theorem 9.77.7 (the dichotomy for kind (K2)).** Let $(F, x)$ have kind (K2), with a normal form $(s, \eta)$ and $K'' = K_0(s, \eta)$. Let $\partial_s$ and $\partial_\eta$ be the derivations of $K''$ over $K_0(\eta)$ and over $K_0(s)$, that is, $\partial_1$ and $\partial_2$ for the data $(x, s, \eta)$.

1. $\partial_s$ is continuous.
2. The pair lies in (K2-cont) if and only if $\partial_\eta$ is continuous. Then $K''$ is a CT field (Definition 9.73.1, part 1), and M($K''$) holds.
3. The pair lies in (K2-disc) if and only if $\partial_\eta$ is not continuous. Then:
   - (a) $[\hat F : \hat F^p] = p^{m+1}$, $(x, s)$ is a $p$-basis of $\hat F$, and $\eta \in \hat F^p(x, s)$;
   - (b) $S_{L_s}$ is dense in $\hat F$, and $[A(U) : N(U)] = [S_{L_s} : L_s] = \infty$ for $U = k(x, s)$, with $A$ and $N$ for the data $(x, \eta, s)$. This is a negative instance of Question 9.7.4, part 1, when $K''$ with the data $(x, \eta, s)$ lies in cell 4.
4. Consequently:
   - (CT) implies that (K2-cont) is empty;
   - FIN$_{(K2)}$ implies that (K2-disc) is empty;
   - (CT) and FIN$_{(K2)}$ together imply (K2-EMPTY).

Status: a result of this project from the k2 research notes, checked by the referee report on them, with its repair R7. Part 3 (b) and the second and third items of part 4 used Theorem 9.15.17, part 5. Its first claim is false in general: Section 9.104 refutes the forward direction of [KT18, Lemma 2.4] (b) in characteristic $p$, on which it rested. These parts hold with no outside input at $\delta(K'') = 1$ (Corollary 9.103.11, Corollary 9.101.7, part 1, and Corollary 9.16.4, part 1). They are open at $\delta = 2$: (K2-disc) data with $\delta = 2$ need a new proof. Section 9.93 proves (CT) (Corollary 9.93.9, part 2). So (K2-cont) is empty with no hypothesis (Corollary 9.93.9, part 8). FIN$_{(K2)}$ alone implies (K2-EMPTY) at $\delta = 1$ (Corollary 9.93.11, part 4), and this is open at $\delta = 2$.

This statement is not in Lean.

*Proof.* We work with the data $(x, s, \eta)$ of T5-R for $K''$ (Proposition 9.74.5, part 4). By (F1), $\hat{K''} = \hat F$, so each statement on the $p$-degree or on closures for $K''$ is one for $F$.

(1) For the data $(x, s, \eta)$ we have $t_1 = s$ and $t_2 = \eta$. Since $s \notin \operatorname{cl}(\eta)$ (Proposition 9.74.5, part 2), $K'' \not\subseteq \operatorname{cl}(\eta)$. Theorem 9.12.2, part 1, gives $s \notin \hat F^p(x, \eta)$. Lemma 9.11.11, part 1, then says that $\partial_s$ is continuous.

(2) By Lemma 9.11.11, part 2, $[\hat F : \hat F^p] = p^{m+2}$ if and only if $\partial_s$ and $\partial_\eta$ are both continuous. By part 1 this holds if and only if $\partial_\eta$ is continuous. In this case $K''$ is a field of data of T5-R with $\tau(K'') = 1$ and full $p$-degree, and its data are not bi-closed, since $K'' \not\subseteq \operatorname{cl}(\eta)$. So $K''$ is a CT field. M($K''$) holds by Proposition 9.74.5, part 1.

(3) The first claim follows from part 2.

(a) Apply Theorem 9.12.2, part 5, in the form of its last sentence, to the pair $(u, v) = (\eta, s)$ with $K'' = K_0(u, v)$. The derivation in place of $\partial_1$ is the derivation over $K_0(v) = K_0(s)$, which is $\partial_\eta$, and it is not continuous. Also $K'' \not\subseteq \operatorname{cl}(u) = \operatorname{cl}(\eta)$. So $[\hat F : \hat F^p] = p^{m+1}$, and $(x, v) = (x, s)$ is a $p$-basis. Lemma 9.11.11, part 1, for the data $(x, s, \eta)$ says that $\partial_\eta$ is continuous if and only if $\eta \notin \hat F^p(x, s)$. So $\eta \in \hat F^p(x, s)$.

(b) By (F2), $(x, \eta, s)$ are data of T5-R for $K''$. By Proposition 9.74.5, part 3, $\eta$ is transcendental over $L_s$. So we are in the T5 setting of Section 9.15 for these data, with $L = L_s$ and $t = \eta$. Their first derivation is $\partial_\eta$, and it is not continuous. Theorem 9.15.17, part 5, gives that $S_{L_s}$ is dense in $\hat F$ and that $[S_{L_s} : L_s] = \infty$. Section 9.104 shows that the first claim of Theorem 9.15.17, part 5, is false in general, so this step is open at $\delta = 2$. At $\delta(K'') = 1$, Corollary 9.103.11 gives that $S_{L_s}$ is dense in $\hat F$ with no outside input, and Corollary 9.101.7, part 1, gives that FIN fails at $U$. Corollary 9.16.4, part 1, gives $[S_{L_s} : L_s] = [A(U) : N(U)]$ for $U = k(x, t_2) = k(x, s)$, with no hypothesis on the first coordinate. So $[A(U) : N(U)] = \infty$. Question 9.7.4, part 1, is posed in cell 4. Proposition 9.74.5, part 4, places $K''$ in cell 3 or cell 4 only for the order $(x, s, \eta)$. So the equality is a negative instance of Question 9.7.4, part 1, exactly when $K''$ with the data $(x, \eta, s)$ lies in cell 4.

(4) By part 2, a pair of (K2-cont) gives a CT field, which (CT) excludes. By part 3 (b), a pair of (K2-disc) gives $[A(k(x, s)) : N(k(x, s))] = \infty$ for a normal form, which FIN$_{(K2)}$ excludes. Each pair of kind (K2) lies in exactly one of (K2-cont) and (K2-disc). $\square$

FIN$_{(K2)}$ is a statement of its own. It asks for finiteness at $U = k(x, s)$ with $s \in F$, for the swapped data of a field $K''$ that need not lie in cell 4. So it is not a case of Question 9.7.4, part 1, in general. Corollary 9.15.18 gives the same shape on the class (O) at $\delta = 1$: a derivation that is not continuous forces a failure of FIN. At $\delta = 2$ this is open (Section 9.104). Theorem 9.77.7, part 3, is the analogue for the M-gap field $K''$, which does not lie in (O).

### Part E. Kind (K2) and the exchange property

**Lemma 9.77.8 (a pair of kind (K2) breaks the exchange property inside $F^h$).** Let $(F, x)$ have kind (K2), with a normal form $(s, \eta)$. Then $\eta, s \in F^h$, $\eta \in \operatorname{cl}(s) \setminus \operatorname{cl}(\emptyset)$ and $s \notin \operatorname{cl}(\eta)$.

Status: a result of this project from the k2 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* $\eta \in \operatorname{cl}(s)$ and $s \notin \operatorname{cl}(\eta)$ are Proposition 9.74.5, part 2. The elements $s$ and $\eta$ are algebraically independent over $K_0$ (fact (F2)), so $\eta$ is transcendental over $K_0$. By Proposition 9.74.5, part 3, $\operatorname{dist}(\eta, K_0) \le \operatorname{dist}(\eta, K_0(s)) < \infty$. The first inequality holds because $K_0 \subseteq K_0(s)$. Now $\eta \in \hat{K''}$, and $(x, s, \eta)$ are data of Target T5 for $K''$ with the same $K_0$. So Proposition 9.8.6, applied to $y = \eta$, gives $\eta \notin \operatorname{cl}(\emptyset)$. $\square$

**Proposition 9.77.9 ((EX-G), (EX-O), (CT$_h$), and (N1) with (CT$_{bi}$), on kind (K2)).**

1. (EX-G) implies (K2-EMPTY). (EX-G) at the pairs of $(\mathrm O)_G$ of kind (K1) is equivalent to (EX-O). If (K3) $=$ (K4) $= \emptyset$, then (EX-G) is equivalent to (EX-O) together with (K2-EMPTY). If also (TERM)$_{(\mathrm O),\tau=1}$ holds, then this is equivalent to $(\mathrm O)_G = \emptyset$.
2. Let $(F, x)$ have kind (K2), with a normal form $(s, \eta)$, and let $K = K_0(a, b)$ be a hidden field of (O) of the pair (Definition 9.77.1, part 3). Then:
   - (i) $a$ and $b$ do not both lie in $F$;
   - (ii) (EX-O) fails at $K$;
   - (iii) if the pair lies in (K2-cont), then (CT$_h$) fails at $K$;
   - (iv) if (N1) and (CT$_{bi}$) hold, then $K$ lies in (O1-bi, disc), and the pair lies in (K2-disc).
3. So (EX-O) implies that no pair of kind (K2) has a hidden field of (O). (CT$_h$) implies that no pair of (K2-cont) has one. Under (N1) and (CT$_{bi}$), each hidden field of (O) of a pair of kind (K2) lies in (O1-bi, disc), and the pair lies in (K2-disc).

Status: a result of this project from the k2 research notes, checked by the referee report on them, with its repair R8 in part 2. Part 1 keeps (TERM)$_{(\mathrm O),\tau=1}$ as a hypothesis, and it does not use (TERM)$_{\tau=1}$ or (SEP)$_{\tau=1}$. By Section 9.93, (CT$_{bi}$) holds vacuously and (K2-cont) is empty (Corollary 9.93.9, parts 2 and 8). So item 2 (iii) has no instance, and item 2 (iv) and the last claim of part 3 need only (N1).

This statement is not in Lean.

*Proof.* (1) By Lemma 9.77.8, a pair of kind (K2) is a failure of (EX-G) at $(y, w) = (\eta, s)$. So (EX-G) implies (K2-EMPTY).

Let $(F, x)$ have kind (K1), with $a, b \in F$ and $K = K_0(a, b)$. Then $K \subseteq F \subseteq h(K) \subseteq F^h$, so $h(K) = F^h$ by (R6). By Theorem 9.66.6, part 1, $K$ is a field of (O) with data $(x, a, b)$ of T5-R and $\tau(K) = 1$. So (EX-O) at $K$ is the exchange property for all $y, w \in K^h = F^h$. The closures are the same, because the data use the same $x$, $\hat K = \hat F$, and the big field does not matter (Lemma 9.8.2, part 2). So (EX-O) at $K$ gives (EX-G) at $(F, x)$. Conversely, let $K$ be a field of (O) with $\tau(K) = 1$ and data $(x, t_1, t_2)$. By Proposition 9.66.7, part 1, $(K, x) \in (\mathrm O)_G$ has kind (K1), and (EX-G) at $(K, x)$ is (EX-O) at $K$.

Let (K3) $=$ (K4) $= \emptyset$. Then each pair of $(\mathrm O)_G$ has kind (K1) or (K2). So (EX-G) holds if and only if it holds on the pairs of kind (K1) and on the pairs of kind (K2). The first is (EX-O). The second holds if and only if there are no pairs of kind (K2), by Lemma 9.77.8.

Let also (TERM)$_{(\mathrm O),\tau=1}$ hold. Then (EX-O) holds if and only if (O) has no field with $\tau = 1$ (Corollary 9.66.14, part 2, and the remark after it; the converse direction is vacuous). By Proposition 9.66.7, part 1, and Theorem 9.66.6, part 1, this holds if and only if (K1) $= \emptyset$. So (EX-O) together with (K2-EMPTY) holds if and only if $(\mathrm O)_G = \emptyset$.

(2) (i) If $a, b \in F$, then $F \subseteq F^h = h(K_0(a, b))$, and the pair has kind (K1). This is excluded.

(ii) By (R2), $K$ is dense in $h(K) = F^h$, so $\hat K = \hat F$. The data of $K$ use the same $x$, so the closures of $K$ are those of $(F, x)$ (Lemma 9.8.2, part 2). The elements $\eta, s$ lie in $F^h = K^h$. By Lemma 9.77.8, $\eta \in \operatorname{cl}(s) \setminus \operatorname{cl}(\emptyset)$ and $s \notin \operatorname{cl}(\eta)$. So (EX-O) fails at $K$.

(iii) In (K2-cont) the $p$-degree of $\hat K = \hat F$ is $p^{m+2}$. So $K$ is a field of (O) with $\tau(K) = 1$ and full $p$-degree. The pair $(s, \eta)$ is a henselian presentation of $K^h = F^h$, and it is not bi-closed, since $s \notin \operatorname{cl}(\eta)$. This contradicts (CT$_h$) at $K$ (Definition 9.73.1, part 3).

(iv) (N1) makes the data of $K$ bi-closed, since $K$ lies in (O) with $\tau(K) = 1$. So $K$ lies in (O1-bi). The pair $(s, \eta)$ is a henselian presentation of $K^h$ that is not bi-closed, so (CT$_{bi}$) excludes $K \in$ (O1-bi, cont) (Definition 9.73.1, part 4). So $K$ lies in (O1-bi, disc). By the definition in Section 9.62 and Lemma 9.11.11, part 2, the $p$-degree of $\hat K$ is then less than $p^{m+2}$. Since $\hat K = \hat F$, the pair lies in (K2-disc).

(3) This follows from part 2. $\square$

**Remark 9.77.10 (what the statements on (O) do not reach, and Krasner approximation).** Let $(F, x)$ have kind (K2), with a normal form $(s, \eta)$.

1. Let $K$ be a hidden field of (O) of the pair, in (O1-bi, disc). Then (N2-disc), that is, M on (O1-bi, disc), gives M($K$). It gives nothing on $F$: M($F$) fails anyway (Corollary 9.77.3). The two facts fit together. The extension $F \subseteq FK$ lies in $F^h = K^h$, and it is a negative instance of Question 3.59.15. So (N2-disc) is consistent with a hidden field of (O) in (O1-bi, disc). This is a remark, not a theorem.
2. We do not know whether (EX-O), (N1), (N2), (N2-disc), (CT$_{bi}$) or (CT$_h$), alone or together, imply (K2-EMPTY). The step that fails is this. Each of these is a statement about fields of (O). The only field that the present tools attach to a pair of kind (K2) is $K''$, and $K''$ does not lie in (O) (Proposition 9.74.5, part 4). The field $F$ is not a field of data with its own $x$ (the paragraph on the defect after Definition 9.74.1). So these statements can act only through a hidden field of (O), and no tool produces one. In the other direction, under (TERM)$_{(\mathrm O),\tau=1}$, (EX-O) makes (O) empty on $\tau = 1$ (Corollary 9.66.14), and kind (K2) is about fields outside (O). So we do not expect (EX-O) alone to imply (K2-EMPTY). This last sentence is a heuristic.
3. Let $\eta$ be Krasner approximable over $L_s$, for the swapped data $(x, \eta, s)$ of (F2). Then the pair lies in (K2-disc), and $[S_{L_s} : L_s] = \infty$. This item is proved. Proposition 9.11.14, part 1, for the data $(x, \eta, s)$ shows that $\partial_\eta$ is not continuous. So the $p$-degree is not full (Lemma 9.11.11, part 2), and the pair lies in (K2-disc). If $[S_{L_s} : L_s] < \infty$, then Proposition 9.11.14, part 2, would give (C) for $K''$, and (C) fails for $K''$ (Lemma 9.74.3, part 2). So $[S_{L_s} : L_s] = \infty$.
4. The field $F_{ex}$ of Theorem 9.71.8 has the same profile as such a $K''$: its first coordinate is approximable in the same way, (C) and FIN fail for it, its data are not bi-closed, $\tau = 1$, and its $p$-degree is $p^{m+1}$ (Theorem 9.71.8, parts 6 and 7, and Theorems 9.71.9 and 9.71.10). This suggests that the profile of item 3 is not empty for fields of T5-R. It says nothing about pairs: $F_{ex}$ itself has kind (K1) as a pair (Corollary 9.77.6, part 4). This item is a heuristic.

Status: a remark of this project from the k2 research notes, checked by the referee report on them, with its repairs R9 and R11. Item 1 is not a theorem. Item 2 records an open question and the step that fails. Item 3 is proved. The second sentence of item 2 and all of item 4 are heuristics.

This statement is not in Lean.

**Remark 9.77.11 (what an induction or a transfer of M cannot do on kind (K2)).** Two routes to M on kind (K2) looked natural. Both are dead, because M fails there (Corollary 9.77.3). We record the steps where they fail, since the same steps block a proof of (K2-EMPTY) along these lines.

1. An induction on the defect along $\eta$. Any argument whose last step is "M($F$) for a pair of kind (K2)" proves a false statement, unless kind (K2) is empty. So it can only be a proof of (K2-EMPTY). In the normal form its goal is then to produce $a, b \in F$ with $F \subseteq h(K_0(a, b))$, which contradicts "not (K1)".
2. There is no defect along $\eta$. Since $F(\eta) \subseteq F^h$, we have $F(\eta)^h = F^h$, and the local degree of $F(\eta)/F$ at $\nu$ is $1$. So an induction on a defect along $\eta$ has nothing to induct on.
3. The invariant that is positive off kind (K1) is global. Put $\delta(F, x) = \min\{a : [F^h : h(K)] = p^a\}$, over the T5 fields $K \ni x$ of $F$. Off kind (K1), $\delta \ge 1$ (the paragraph on the defect after Definition 9.74.1, and Proposition 11.31.10). On kind (K1), $\delta = 0$. Indeed, let $a, b \in F$ with $F \subseteq h(K_0(a, b))$. The field $F$ is finitely generated, so it is finite over $K_0(a, b)$, and $F^h$ is immediate over $K_0$. So $K_0(a, b)$ is a T5 field of $F$, and $h(K_0(a, b)) = F^h$. An induction on $\delta$ needs a step from $\delta$ to $\delta - 1$. That is a field $F_1$ with $F \subseteq F_1 \subseteq F^h$ that has a T5 field $K_1 \ni x$ of smaller index, together with a way back from kind (K1) at $F_1$ to kind (K1) at $F$. This is a descent of henselian rationality along $F \subseteq FF_1 \subseteq F^h$, a statement of the same type as Question 3.59.15, and it is not known.
4. A tower of steps of degree $p$ is not automatic. Let $\tilde L$ be the Galois closure of $F^h/h(K)$, with the group $G$, and let $H = \operatorname{Gal}(\tilde L/F^h)$. Then $[G : H] = p^a$. Group theory alone does not give a chain of subgroups from $H$ to $G$ with index $p$ at each step. For example, $G = A_4$, $H = C_3$ and $p = 2$: the group $A_4$ has no subgroup of order $6$. With $k$ algebraically closed and value group $\mathbb{Z}^m$, the group $G$ has the shape $V \rtimes C$, with $V$ a $p$-group and $C$ abelian of order prime to $p$ with at most $m$ generators. The group $A_4 = V_4 \rtimes C_3$ has this shape. We have not checked whether such a group occurs for an immediate extension in Setting G. This item is a heuristic caution, and nothing uses it.
5. A transfer of M from $K''$ to $F$. Its goal M($F$) is false on kind (K2). So each tool that ends in M($F$) or in a presentation inside $F$ must fail at some step. Lemma 9.4.4 and Theorem 9.4.6 need $\operatorname{dist}(\eta, K_0(s)^{ac}) < \infty$, but this distance is $\infty$ (Proposition 9.74.5, part 3). This is the gap of Proposition 9.60.13, part 1 (ii). Proposition 9.60.13, part 2, moves a coordinate $t'_i$ with $t'_i \notin \operatorname{cl}(t'_{3-i})$ into $F$. Here only $s$ can move, and $s$ already lies in $F$. A henselian good pair gives only a new normal form of the same shape (Remark 9.74.7, item 1). Section 9.73 gives M only on the field of a presentation, never on $F$. At full $p$-degree it gives exactly the CT field $K''$ of Theorem 9.77.7, part 2. Section 9.68 works over $h(K)$ for a field of data $K$, and no statement there produces elements of $F$ from elements of $F^h$.
6. The closure $\operatorname{cl}(s)$ contains $F$ and $K''$ (Proposition 9.74.5, part 2). But M is not a property of closures, so "M through $\operatorname{cl}(s)$" has no statement to transfer. We expect $\operatorname{cl}(s)$ to be very large over $K_0(s)$, but we have not proved anything about its size. This last sentence is a heuristic.

Status: a remark of this project from the k2 research notes, checked by the referee report on them, with its repairs R5, R6 and R14. Items 4 and 6 contain heuristics, labelled as such.

This statement is not in Lean.

### Part F. The open question

**Question 9.77.12 (is there a pair of kind (K2)?).** Is there a pair $(F, x) \in (\mathrm O)_G$ of kind (K2)? Equivalently: does (K2-EMPTY) fail? We say that the question has the answer no if kind (K2) is empty.

Status: open. A question of this project from the k2 research notes, checked by the referee report on them. Its route through (CT) and FIN$_{(K2)}$ (Theorem 9.77.7, part 4) works at $\delta = 1$ and is open at $\delta = 2$ (Section 9.104).

This statement is not in Lean.

If a pair of kind (K2) or (K3) has a field with a state, that field is a counterexample of Type I to Question 9.85.25 (Corollary 9.86.19). Whether these fields have a state is open. A field has a state if and only if it lies in $\operatorname{Frac}(S_y^h)$ for a transcendence basis $y$ of elements of positive value, with $S_y = k[y]_{(y)}$ (Theorem 9.88.2). No state of a field of kind (K2), (K3) or (K4) makes $x$ monomial (Corollary 9.88.8), and a field of kind (K2) or (K3) with a state makes the purely transcendental field $k(y)$ a counterexample of Type I as well (Corollary 9.88.11). If kind (K2) is empty, the question remains for kind (K3) (Proposition 9.88.22). Section 9.88 studies it.

We collect what is known.

- (K2-EMPTY) is equivalent to the statement "Question 9.74.6 has a positive answer for each pair of kind (K2)" (Corollary 9.77.3, part 3). It is the last hypothesis of Corollary 9.74.11, part 1.
- (K2-EMPTY) is necessary for GAP$_m$ (Corollary 9.77.4, part 2) and for M on all of $\mathcal{P}_m$ (Corollary 9.77.3, part 5). So it is a necessary condition of the programme, not an extra hypothesis.
- Each of the following implies (K2-EMPTY): Q3.59.15$_{\tau=1}$ (Corollary 9.77.3, part 4); (CT) together with FIN$_{(K2)}$, at $\delta = 1$ (Theorem 9.77.7, part 4; open at $\delta = 2$, Section 9.104); (EX-G) (Proposition 9.77.9, part 1).
- Whether (EX-O), (N1), (N2), (N2-disc), (CT$_{bi}$) or (CT$_h$) imply (K2-EMPTY) is open (Remark 9.77.10, item 2).
- A member of kind (K2) is the same as a finitely generated subfield $F \supseteq K_0$, not of kind (K1), of $K^h$ for an M-gap field $K$, with $h(F) = K^h$ (Corollary 9.77.6, part 3). Such a member would be a counterexample to M on $\mathcal{P}_m$ and to Question 3.59.15.

A subfield $F$ that is not of kind (K1) must need three generators over $K_0$ up to henselization: no two elements of $F$ may generate $F^h$ as a henselization over $K_0$. The natural attempt takes $b \in F$ very close to $\eta$. It fails for the reason of Remark 9.77.11, item 5. Since $\operatorname{dist}(\eta, K_0(s)^{ac}) = \infty$, the field $h(K_0(s, b))$ need not be stable under small changes of $b$. We have no construction and no obstruction.

### What stays open

- Question 9.77.12, the emptiness of kind (K2). If kind (K2) is empty, kind (K3) is not known to be empty (Proposition 9.88.22), and whether the fields of kind (K3) have a state stays open (Section 9.88).
- Whether an M-gap field exists at all without a hypothesis, and whether some M-gap field $K$ has a finitely generated subfield $F \supseteq K_0$ with $h(F) = K^h$ that is not of kind (K1) (Corollary 9.77.6). Under (TERM) at a field of (O) with $\tau = 1$, M-gap fields exist (Corollary 9.77.6, part 6), but they give no member of kind (K2).
- Whether M($F_{ex}$) holds, so whether $F_{ex}$ is an M-gap field (Corollary 9.77.6, part 5).
- Whether (EX-O), (N1), (N2), (N2-disc), (CT$_{bi}$) or (CT$_h$) imply (K2-EMPTY) (Remark 9.77.10, item 2).
- (CT) and FIN$_{(K2)}$.

### Exercises

1. Let $m = 2$, $x_1 = x'_1x'_2u_1$ and $x_2 = x'_2u_2$ with units $u_1, u_2$. Find $A$, $B = A^{-1}$ and $x''$ as in Steps 2 and 3 of the proof of Theorem 9.77.2, and check that $x''_1 = x_1x_2^{-1}$ and $x''_2 = x_2$. *Hint:* $A$ has the rows $(1, 1)$ and $(0, 1)$, so $B$ has the rows $(1, -1)$ and $(0, 1)$, and $w_1 = u_1u_2^{-1}$, $w_2 = u_2$.
2. Let $(F, x)$ have kind (K2), with a normal form $(s, \eta)$. Show that $(F(\eta), x)$ is in Setting G and has kind (K1). *Hint:* $s, \eta \in F(\eta)$, and $F(\eta) \subseteq F^h = h(K_0(s, \eta))$.
3. Show that an M-gap field does not lie in (O). *Hint:* if an M-gap field lies in (O), then Corollary 9.46.4, part 2, applies, because its data are not bi-closed.
4. Show that the part (K2-cont) or (K2-disc) of a pair of kind (K2) does not depend on the choice of the normal form. *Hint:* Definition 9.77.1, part 6, uses only $\hat F$.
5. Let $(F, x) \in (\mathrm O)_G$ have kind (K1), with $a, b \in F$ and $K = K_0(a, b)$. Show that (EX-G) at $(F, x)$ is the same statement as (EX-O) at $K$. *Hint:* $h(K) = F^h$ by (R6), $K$ lies in (O) with $\tau(K) = 1$ by Theorem 9.66.6, part 1, and the closures agree by Lemma 9.8.2, part 2, since $\hat K = \hat F$ and the data use the same $x$.
6. Let $(F, x)$ have kind (K2) in (K2-disc), with a normal form $(s, \eta)$. Show that $(x, s)$ is a $p$-basis of $\hat F$, and conclude that $x_1, \dots, x_m, s$ are $p$-independent in $F$. *Hint:* Theorem 9.77.7, part 3 (a), and $F \subseteq \hat F$.

### What this section does not prove

- It does not prove that kind (K2) is empty, and it does not prove that it is non-empty.
- It does not prove anything on the kinds (K3) and (K4) beyond the failure of M there (Corollary 9.77.3) and the facts of Section 9.74.
- It does not prove (CT), FIN$_{(K2)}$, (EX-G), (EX-O), (N1), (N2) or Question 3.59.15.
- It does not use (TERM) on all data of T5-R with $\tau = 1$, and it proves nothing about (TERM).
- It does not decide whether M($F_{ex}$) holds. Section 9.92 proves it for $m = 2$ (Theorem 9.92.5).

### The next step

The search for a member of kind (K2) is now a question of henselian rationality. Take an M-gap field $K$ and look for a finitely generated subfield $F \supseteq K_0$ of $K^h$ with $h(F) = K^h$ such that no two elements of $F$ generate $F^h$ as a henselization over $K_0$. If M($F_{ex}$) holds, $F_{ex}$ is the first test field (Corollary 9.77.6, part 5), and every finite extension of $F_{ex}$ in Setting G that is not of kind (K1) lies in $(\mathrm O)_G$ (Proposition 9.77.5, part 2). In the other direction, a proof of (K2-EMPTY) can go through (CT) and FIN$_{(K2)}$, or through the exchange property on all of $(\mathrm O)_G$.

### Status

- Definition 9.77.1, Theorem 9.77.2, Corollaries 9.77.3, 9.77.4 and 9.77.6, Proposition 9.77.5, Theorem 9.77.7, Lemma 9.77.8, Proposition 9.77.9, Remarks 9.77.10 and 9.77.11 and Question 9.77.12 are results of this project from the k2 research notes. The referee report on those notes checked them and found no wrong result, and we apply its repairs R1 to R14.
- Theorem 9.77.2 is relative to Lemma 11.31.3 and Proposition 11.31.5. It needs no hypothesis on $\tau$ and no T5-M($m$).
- Theorem 9.77.7, part 3 (b), and its consequence through FIN$_{(K2)}$ hold at $\delta = 1$ with no outside input (Corollary 9.103.11, Corollary 9.101.7, part 1, and Corollary 9.16.4, part 1). They are open at $\delta = 2$, because their old proof used Theorem 9.15.17, part 5, whose first claim Section 9.104 refutes in general.
- Corollary 9.77.4, part 5, assumes (TERM)$_{(\mathrm O),\tau=1}$, and Corollary 9.77.6, part 6, assumes (TERM) at one field of (O). These hypotheses are stated, and they are not proved here.
- Question 9.77.12 is open. Remarks 9.77.10 and 9.77.11 contain heuristics, labelled as such.
- In Lean (tamnd/singularity-lean#1153, #1185, #1187 and #1189): Theorem 9.77.2, in part, and Corollary 9.77.3, the first claim, the claim on the kinds (K2) to (K4), and parts 1, 3 and 5 in part, with no named hypothesis; and Corollary 9.77.4, parts 1 and 4, from (N1) and (N2), which are open. Part 1 is in Lean for all $m$ together. The Lean line of each statement gives the details. The other statements of this section are not in Lean. Status note: Section 9.105 proves (N1) in the handbook (Corollary 9.105.51, part 4), but the Lean statement (N1) has no proof yet, and (N2) stays open.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. A good ring of Lemma 11.31.3 has monomial parameters $x'$ that differ from a given value basis $x$ by a unimodular matrix and by units. A change of the parameters by units moves $x'$ to a system $x''$ with $k(x'') = k(x)$. So M($F$) gives a T5 field that contains the given $x$, and with it kind (K1).

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations, their minimality, their uniqueness up to a unique valued isomorphism and their density in rank one, through (R2) and (R6), in Theorem 9.77.2 and Corollary 9.77.6.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used: Lemma 2.4, through Theorem 9.15.17, part 5, in Theorem 9.77.7, part 3 (b). We have not checked the proof of Lemma 2.4. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Section 2.6, through Lemma 11.31.3, in Theorem 9.77.2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: through Proposition 11.31.5, in Theorem 9.77.2.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: through Proposition 11.31.5, in Theorem 9.77.2.
- [Stacks] The Stacks project. Used: through Proposition 11.31.5, in Theorem 9.77.2.
