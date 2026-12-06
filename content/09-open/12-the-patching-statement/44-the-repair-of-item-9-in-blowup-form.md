---
title: The repair of item 9 in blowup form
nodes: [SG000000BV, SG000000C9, SG000000CC, SG0000001J]
sources: [Har, EGA2, HS, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The repair of item 9 in blowup form

Section 12.39 repaired the germs of item 9 of Problem 12.26.52. At the point $q$ the input is $f \colon Y \to X_s$ with $Y = \mathrm{NBl}_{IM} X_s$, and the repair is $\rho \colon W \to Y$, where $W$ is obtained from $X_s$ by three blowups and one normalized blowup (Theorem 12.39.7). Definition 12.32.20 also asks for a stronger form of a repair, the blowup form: $W \cong \mathrm{Bl}_K Y$ over $Y$ for a coherent ideal $K$ whose zero set lies in the closed fibre $f^{-1}(q)$. Proposition 12.39.28 proved the blowup form under the hypothesis that $Y$ is $\mathbb{Q}$-factorial along $f^{-1}(q)$, and Problem 12.39.30, part 1, asked whether the hypothesis can be removed. This section removes it. The repair $\rho$ itself is in blowup form, over every field and in every characteristic (Theorem 12.44.10).

The idea is a twist. By Corollary 12.32.14 the projective morphism $\rho$ is the blowup of some coherent ideal of $Y$, and in fact we can name one. The composite $W_1$ of the three blowups is a normalized blowup $\mathrm{NBl}_{\mathcal{L}} X_s$ for an ideal $\mathcal{L}$ that we get from a relatively anti-ample divisor $H$, and then $W$ is the normalized blowup of $\mathcal{L} J \mathcal{O}_Y$ on $Y$ (Corollary 12.44.4). But the zero set of this ideal is $f^{-1}(S)$, the whole preimage of the surface $S$, and not only the fibre over $q$. The ideal is too big over $S \setminus \{q\}$. We cannot simply drop the part over $S \setminus \{q\}$, because we do not know that the divisors of $Y$ there are Cartier. That is the gap that $\mathbb{Q}$-factoriality filled in Proposition 12.39.28.

But one invertible ideal on $Y$ is known: the ideal $IM \mathcal{O}_Y$, because $Y$ is the normalized blowup of $IM$. If we multiply an ideal by an invertible fractional ideal, its normalized blowup does not change. So we divide $\mathcal{L} J^n \mathcal{O}_Y$ by $(IM \mathcal{O}_Y)^n$ and ask two questions. Is the quotient an ideal? Is it the unit ideal over $Y^* = f^{-1}(X_s \setminus \{q\})$? Over $S \setminus \{q\}$ everything is pulled back from the plane along $\varphi = (e, g)$, and there $\mathcal{L}$ behaves like a power of $(e, g)$. So over $S \setminus \{q\}$ the question is whether the ideals $(u, v) J$ and $IM$ of $k[u, v]$ have the same Newton polygon. They do: both have the vertices $(10, 0)$, $(6, 2)$, $(3, 4)$, $(0, 7)$ (Lemma 12.44.5). Over $q$ the question is whether a divisor $F$ on $W$ is effective. This is a finite computation with the fans of Section 12.39 (Proposition 12.44.8). The twist needs the factor $(u, v)$, and this factor comes from the blowup of $S$ inside $\mathcal{L}$: the support function of $J$ is not a combination of those of $I$ and $M$ (Exercise 3), so no twist by $I$ and $M$ alone can work.

The main results are these.

1. Proposition 12.44.8. The twisted divisor $F$ is effective, and it is supported in the closed fibre. Table 1 gives its coefficients.
2. Theorem 12.44.10. Put $K'' = (\mathcal{L} J^n \mathcal{O}_Y)(IM \mathcal{O}_Y)^{-n}$ and $K = \rho_* \mathcal{O}_W(-F)$. These are coherent ideals of $\mathcal{O}_Y$ with zero sets in $f^{-1}(q)$, and $W = \mathrm{NBl}_{K''} Y = \mathrm{NBl}_K Y$. For some $d \ge 1$ we have $W \cong \mathrm{Bl}_{K'} Y$ with $K' = \overline{K''^d}$. So $\rho$ is a repair in blowup form. No hypothesis on $Y$ is used.
3. Corollary 12.44.11. The same holds at $q'$.

What is proved how. The divisor $H$ and the ideal $\mathcal{L}$ rest on cited facts on relatively ample sheaves [EGA2, 4.6.13 (ii)] and [Har]. The plane identity and the coefficients of $F$ are proved by hand, from Table 2 and Proposition 12.39.17. The last step, from a normalized blowup to a blowup, is Lemma 12.40.17, which rests on [HS] and [EGA2]. The computations were also checked by computer (Remark 12.44.15). No proof depends on the computer, and no Lean was run.

For Target T8 nothing new follows, as for Section 12.39: Theorem 12.32.22 and Lemma 12.26.43 need only the projective form. The point of the section is the method. It is the first time that an input of $\mathrm{RelPrinc}_{4, \rm closed}$ with a non-toric model $Y$ is repaired in blowup form without a hypothesis on $Y$.

### Conventions

We keep the notation of Section 12.39. The field $k$ is arbitrary, of any characteristic, also $2$. We have $A = k[x, y, c, e]_{(x, y, c, e)}$, $g = x y + c^2$, $X_s = \operatorname{Spec} A$ with closed point $q$, $S = V(e, g)$, and the ideals $I$, $M$, $\mathfrak{b}_1$, $\mathfrak{b}_3$ and $J = \mathfrak{b}_1 I \mathfrak{b}_3$ of Definition 12.39.6 and Lemma 12.39.4. The input is $f \colon Y \to X_s$ with $Y = \mathrm{NBl}_{IM} X_s$ (Corollary 12.39.5). It is integral and normal, and it is excellent, because it is of finite type over the excellent ring $A$.

We write $\lambda_1 \colon W_1 \to X_s$ for the composite of the three blowups $W_0 = \mathrm{Bl}_S X_s$, $W_1'' = \mathrm{Bl}_z W_0$ and $W_1 = \mathrm{Bl}_v W_1''$, we write $\nu \colon W = \mathrm{NBl}_{J} W_1 \to W_1$, and $\lambda = \lambda_1 \circ \nu = f \circ \rho$. On $W_1$ we have the four prime divisors $D_S$, $D_G$, $D_z$ and $D_v$ of Section 12.39, the 13 pieces of Table 1 of Section 12.39, and on nine of them the coordinates $t_S$, $t_G$, $t_z$, $t_v$. We call the four pieces of Type 1 and the four pieces of Type 2 as in Table 2 of Section 12.39.

For an invertible ideal $\mathfrak{a}$ on a regular integral scheme we write $\mathrm{div}(\mathfrak{a})$ for the effective Cartier divisor with $\mathcal{O}(-\mathrm{div}(\mathfrak{a})) = \mathfrak{a}$. For a prime divisor $E$ of $W$ we write $\mathrm{ord}_E$ for its valuation, and for a coherent ideal $\mathfrak{a}$ of $W_1$ or of $X_s$ we write $\mathrm{ord}_E(\mathfrak{a})$ for the minimum of $\mathrm{ord}_E$ on local generators of $\mathfrak{a}$ at the image of the generic point of $E$. Some letters of the research note are renamed here, to avoid clashes with Section 12.39: the integer $k$ of the note is $r$, the ideal $L$ is $\mathcal{L}$, and the divisor $G$ of the note is $F$. The letter $G$ is the name of a chart and of a divisor in Section 12.39, and the divisor $F$ plays the role of the divisor $F$ of Proposition 12.39.28. The divisor $H$ of this section is not the divisor $H$ of the proof of that proposition.

### The divisor $H$ and the ideal $\mathcal{L}$

**Lemma 12.44.1 (pullbacks of the centres).** On $W_1$ the inverse images of the three centres are invertible, and
$$(e, g) \mathcal{O}_{W_1} = \mathcal{O}(-E_1^*), \quad E_1^* = D_S + D_z + 3 D_v, \qquad \mathfrak{m}_z \mathcal{O}_{W_1} = \mathcal{O}(-E_z^*), \quad E_z^* = D_z + D_v, \qquad \mathfrak{m}_v \mathcal{O}_{W_1} = \mathcal{O}(-D_v).$$
Here $\mathfrak{m}_z = (x, y, c, e, T)$ is the ideal of $z$ on the chart $Q$ of $W_0$, and $\mathfrak{m}_v$ is the ideal of $v$ on $W_1''$. Also $V(t_z) \subseteq \lambda_1^{-1}(q)$ on the pieces of Type 1, $V(t_z) \cup V(t_v) \subseteq \lambda_1^{-1}(q)$ on the pieces of Type 2 and on $V_c \cap D(w)$, and $V(c)$, $V(e)$, $V(T)$ lie in $\lambda_1^{-1}(q)$ on $R_c \cap D(e_1)$, $R_e$ and $V_T$.

Lean: none.

Status: proved here by hand.

*Proof.* The inverse image of the centre of a blowup is invertible on the blowup, and it stays invertible under further pullback to an integral scheme. We compute the divisors on the pieces with the formulas of Lemmas 12.39.8 to 12.39.10. On $R_x$ we have $e = x e_1$ and $g = x^2 e_1 T_1$, so $(e, g) \mathcal{O} = (x e_1)$, and $\mathfrak{m}_z \mathcal{O} = (x)$, since $y$, $c$, $e$, $T$ are multiples of $x$. With $t_S = e_1$ and $t_z = x$ this gives $D_S + D_z$ and $D_z$. On $V_x$ we have $e = x_1^3 T_2 w$, $g = x_1^4 T_2^2 w$, $T = x_1 T_2$ and $(x, y, c) \mathcal{O} = (x_1^2 T_2)$. So $(e, g) \mathcal{O} = (x_1^3 T_2 w)$ and $\mathfrak{m}_z \mathcal{O} = (x_1 T_2)$, which gives $3 D_v + D_z + D_S$ and $D_v + D_z$. On $V_T$ we have $e = T^3 f_2$, $g = T^4 f_2$ and $(x, y, c) \mathcal{O} = T^2 (x_2, y_2, c_2)$, so $(e, g) \mathcal{O} = (T^3 f_2)$ and $\mathfrak{m}_z \mathcal{O} = (T)$. Here $D_v = V(T)$ and $D_S = V(f_2)$ (Remark 12.39.13), and $D_z$ does not meet $V_T$. On $R_e$ and on $R_c \cap D(e_1)$ both ideals are generated by $e$, respectively by $c$, which is the equation of $D_z$, and $D_S$ does not meet these pieces. On $G$ we have $(e, g) \mathcal{O} = (g \tau, g) = (g)$, the exceptional divisor of $\mathrm{Bl}_S$, which is $D_S$ there, and $z$, $v$ do not lie over $G$. The other pieces are the same after renaming. The ideal of $D_v$ is the inverse image of $\mathfrak{m}_v$, by definition of $D_v$.

For the loci over $q$: on each listed piece, $x$, $y$, $c$ and $e$ are multiples of the listed coordinates. For example on $R_x$ we have $(y, c, e) = x (y_1, c_1, e_1)$, on $V_x$ the elements $x, y, c$ are multiples of $x_1^2 T_2$ and $e = x_1^3 T_2 w$, and on $V_T$ they are multiples of $T^2$. $\square$

The coefficient $3$ of $D_v$ in $E_1^*$ is $1 + 2$: the divisor $E_1$ contributes $1$ through $T$, and the strict transform $f$ of $E_1 \cap R_T$ has multiplicity $2$ at $v$ (Proposition 12.39.14).

For integers $m, m' \ge 1$ put
$$H = D_v + m' (E_z^* + m E_1^*) = m m' D_S + (m' + m m') D_z + (1 + m' + 3 m m') D_v,$$
an effective Cartier divisor on $W_1$.

**Lemma 12.44.2 ($H$ is relatively anti-ample).** There is $m_0$ such that for every $m \ge m_0$ there is $m'_0(m)$ with this property: for $m' \ge m'_0(m)$ the invertible sheaf $\mathcal{O}_{W_1}(-H)$ is ample relative to $\lambda_1$. Since $X_s$ is affine, it is then ample on $W_1$ [EGA2, Section 4.6].

Lean: none.

Status: proved here, given [EGA2, 4.6.13 (ii)] and [Har, Chapter II, Proposition 7.13 and Theorem 7.6].

*Proof.* Let $\mathfrak{b}$ be a coherent ideal on a Noetherian scheme $T$. The blowup $\mathrm{Bl}_{\mathfrak{b}} T$ is $\operatorname{Proj} \bigoplus_d \mathfrak{b}^d$, and its sheaf $\mathcal{O}(1)$ is the inverse image ideal $\mathfrak{b} \mathcal{O}$ [Har, Chapter II, Proposition 7.13 and its proof]. Over each affine open subset of $T$ the graded algebra is generated in degree 1, so $\mathfrak{b} \mathcal{O}$ is very ample over that open set, hence ample there [Har, Chapter II, Theorem 7.6]. By definition this means that $\mathfrak{b} \mathcal{O}$ is ample relative to $\mathrm{Bl}_{\mathfrak{b}} T \to T$ [EGA2, Section 4.6]. So $\mathcal{O}(-E_1)$, $\mathcal{O}(-E_z)$ and $\mathcal{O}(-D_v)$ are ample relative to the three blowups.

The criterion [EGA2, 4.6.13 (ii)] says: let $p \colon X'' \to X'$ and $p' \colon X' \to X$ be quasi-compact morphisms with $X$ quasi-compact, let $\mathcal{A}$ be ample relative to $p$ and $\mathcal{B}$ ample relative to $p'$. Then $\mathcal{A} \otimes p^* \mathcal{B}^{\otimes j}$ is ample relative to $p' \circ p$ for all large $j$. All our morphisms are of finite type between Noetherian schemes, and $X_s$ is affine. Apply the criterion to $W_1'' \to W_0 \to X_s$ with $\mathcal{A} = \mathcal{O}(-E_z)$ and $\mathcal{B} = \mathcal{O}(-E_1)$. This gives $m_0$ such that $\mathcal{O}(-E_z - m E_1^*)$ is ample relative to $W_1'' \to X_s$ for $m \ge m_0$. Fix such an $m$, and apply the criterion to $W_1 \to W_1'' \to X_s$ with $\mathcal{A} = \mathcal{O}(-D_v)$ and $\mathcal{B} = \mathcal{O}(-E_z - m E_1^*)$. This gives $m'_0(m)$. The pullbacks of the invertible ideals are the inverse image ideals of Lemma 12.44.1, so the result is $\mathcal{O}_{W_1}(-H)$. $\square$

The order of the choices matters: first $m$, then $m'$. From now on we fix $m$ and $m'$ as in Lemma 12.44.2.

**Lemma 12.44.3 ($W_1$ as a normalized blowup).** For $r \ge 1$ put $\mathcal{L} = \lambda_{1*} \mathcal{O}_{W_1}(-r H)$. Then $\mathcal{L}$ is a nonzero coherent ideal of $\mathcal{O}_{X_s}$. For all large $r$ we have $\mathcal{L} \mathcal{O}_{W_1} = \mathcal{O}_{W_1}(-r H)$, and $W_1 \cong \mathrm{NBl}_{\mathcal{L}} X_s$ over $X_s$.

Lean: none.

Status: proved here, given standard facts from [Har] and [EGA2, 5.5.5 (v)].

*Proof.* Since $H \ge 0$, the sheaf $\mathcal{O}_{W_1}(-rH)$ is an ideal of $\mathcal{O}_{W_1}$. Since $X_s$ is normal and $\lambda_1$ is proper and birational, $\lambda_{1*} \mathcal{O}_{W_1} = \mathcal{O}_{X_s}$ (Exercise 5 of Section 12.39). So $\mathcal{L}$ is a quasi-coherent subsheaf of $\mathcal{O}_{X_s}$ [Har, Chapter II, Proposition 5.8], hence coherent. Its module of global sections is $H^0(W_1, \mathcal{O}(-rH))$.

By Lemma 12.44.2 the sheaf $\mathcal{O}_{W_1}(-H)$ is ample on $W_1$. So for all large $r$ the sheaf $\mathcal{O}_{W_1}(-rH)$ is generated by its global sections [Har, Chapter II, Section 7, the definition of an ample sheaf], and in particular $\mathcal{L} \ne 0$. The ideal $\mathcal{L} \mathcal{O}_{W_1}$ is the ideal generated by $H^0(W_1, \mathcal{O}(-rH)) = \mathcal{L}(X_s)$, so it is $\mathcal{O}_{W_1}(-rH)$.

Since $\mathcal{L} \mathcal{O}_{W_1}$ is invertible, the universal property of the blowup [Har, Chapter II, Proposition 7.14] gives an $X_s$-morphism $\beta \colon W_1 \to P = \mathrm{Bl}_{\mathcal{L}} X_s$, with $\beta^* \mathcal{O}_P(1) = \mathcal{L} \mathcal{O}_{W_1} = \mathcal{O}_{W_1}(-rH)$. It is projective, because $W_1$ is projective over $X_s$ (Lemma 12.39.11) and $P$ is separated over $X_s$ [EGA2, 5.5.5 (v)]. It is quasi-finite. Indeed, suppose that a fibre of $\beta$ over a point with residue field $\kappa$ contains an integral curve $C$. It is proper over $\kappa$. The restriction of $\mathcal{O}_P(1)$ to the point is trivial, so $\mathcal{O}_{W_1}(-rH)|_C \cong \mathcal{O}_C$. But the restriction of an ample sheaf to a closed subscheme is ample [Har, Chapter III, Exercise 5.7 (a)], so $\mathcal{O}_C$ is ample. Then for a closed point $P_0 \in C$ the ideal sheaf of $P_0$ is generated by global sections, so some global function on $C$ vanishes at $P_0$ and is not zero. But $H^0(C, \mathcal{O}_C)$ is a domain of finite dimension over $\kappa$ [Har, Chapter III, Theorem 5.2], so it is a field, and every nonzero global function is a unit. This is a contradiction. So the fibres of $\beta$ are finite, and $\beta$ is finite, as a projective quasi-finite morphism [Har, Chapter III, Exercise 11.2].

Both $W_1$ and $P$ are integral and isomorphic to $X_s$ over a dense open subset of $X_s$, so $\beta$ is birational. Since $W_1$ is normal, $\beta$ factors through the normalization $\tilde P$ of $P$ [Har, Chapter II, Exercise 3.8], and $W_1 \to \tilde P$ is finite and birational onto a normal integral scheme. Locally this is an extension $B \subseteq B'$ of domains with the same fraction field, with $B'$ finite over $B$ and $B$ integrally closed, so $B' = B$. So $W_1 \cong \tilde P = \mathrm{NBl}_{\mathcal{L}} X_s$. $\square$

From now on we fix $r$ as in Lemma 12.44.3. Over a point of $S \setminus \{q\}$ the centres $z$ and $v$ are absent, $H = m m' E_1^*$, and so $\mathcal{L}$ agrees there with the integral closure of $(e, g)^{r m m'}$. We do not use this, but it explains the choice of the exponent $n$ below.

**Corollary 12.44.4 (the untwisted centre).** We have $W = \mathrm{NBl}_{\mathcal{L} J} X_s$ and $W = \mathrm{NBl}_{\mathcal{L} J \mathcal{O}_Y} Y$ over $Y$. The zero set of $\mathcal{L} J \mathcal{O}_Y$ is $f^{-1}(S)$.

Lean: none.

Status: proved here.

*Proof.* Lemma 12.39.1, part 2, with $T = X_s$, $\mathfrak{b}_1 = \mathcal{L}$ and $\mathfrak{b}_2 = J$, gives $\mathrm{NBl}_{\mathcal{L} J} X_s = \mathrm{NBl}_J W_1 = W$, by Lemma 12.44.3. The same lemma with $\mathfrak{b}_1 = IM$ and $\mathfrak{b}_2 = \mathcal{L} J$ gives $\mathrm{NBl}_{\mathcal{L} J \mathcal{O}_Y} Y = \mathrm{NBl}_{IM \mathcal{L} J} X_s$. On $W$ the ideals $IM$, $\mathcal{L}$ and $J$ are invertible (Corollary 12.39.18 and Lemma 12.44.3), and on a normal integral scheme over $X_s$ on which $IM \mathcal{L} J$ is invertible each factor is invertible. So both schemes have the universal property of Lemma 12.39.1, part 1, for $IM \mathcal{L} J$, and they agree. Finally $V(\mathcal{L}) = \lambda_1(\mathrm{Supp}\, H) = S$ and $V(J) = S$, so the zero set of $\mathcal{L} J \mathcal{O}_Y$ is $f^{-1}(S)$. $\square$

So $\rho$ is already the normalized blowup of an explicit ideal of $Y$, but its zero set is too big. The rest of the section moves the zero set into $f^{-1}(q)$.

### The plane identity

**Lemma 12.44.5 (the plane identity).** In $k[u, v]$ put $\mathfrak{b}_1 = (u^2, v)$, $I = (u^3, v^2)$, $\mathfrak{b}_3 = (u^4, u^2 v, v^3)$, $J = \mathfrak{b}_1 I \mathfrak{b}_3$ and $M = (u^7, u^5 v, u^3 v^2, u^2 v^3, u v^4, v^5)$. Then the Newton polyhedra of $(u, v) J$ and of $IM$ are equal, with the vertices $(10, 0)$, $(6, 2)$, $(3, 4)$, $(0, 7)$. So their support functions satisfy $\psi_{(u, v)} + \psi_J = \psi_{IM} = \psi_I + \psi_M$. On the rays $(1, 0)$, $(1, 1)$, $(2, 3)$, $(1, 2)$, $(0, 1)$ of the fan $\Sigma_2$ of Lemma 12.39.19 the values are

| Ray | $(1, 0)$ | $(1, 1)$ | $(2, 3)$ | $(1, 2)$ | $(0, 1)$ |
|---|---|---|---|---|---|
| $\psi_{(u, v)}$ | 0 | 1 | 2 | 1 | 0 |
| $\psi_I$ | 0 | 2 | 6 | 3 | 0 |
| $\psi_M$ | 0 | 5 | 12 | 7 | 0 |
| $\psi_J$ | 0 | 6 | 16 | 9 | 0 |
| $\psi_{IM}$ | 0 | 7 | 18 | 10 | 0 |

Also $\psi_{(u, v)}$ is not a linear combination of $\psi_I$ and $\psi_M$ on these rays.

Lean: none.

Status: proved here by hand.

*Proof.* The Newton polygon of a product of monomial ideals in two variables is the Minkowski sum of the Newton polygons (proof of Lemma 12.39.16, part 2). So it starts at the sum of the vertices on the bottom edges, and its bounded edges are the bounded edges of the factors, ordered by slope. The bounded edges of the factors are these: $(u, v)$ has the edge $(-1, 1)$; $(u^2, v)$ has $(-2, 1)$; $(u^3, v^2)$ has $(-3, 2)$; $(u^4, u^2 v, v^3)$ has $(-2, 1)$ and $(-2, 2)$; and $M$ has the vertices $(7, 0)$, $(3, 2)$, $(0, 5)$ (proof of Lemma 12.39.19, part 2), so it has the edges $(-4, 2)$ and $(-3, 3)$.

For $(u, v) J$ the start is $(1 + 2 + 3 + 4, 0) = (10, 0)$. The edges of slope $-1/2$ add up to $(-4, 2)$, the edge of slope $-2/3$ is $(-3, 2)$, and the edges of slope $-1$ add up to $(-3, 3)$. So the vertices are $(10, 0)$, $(6, 2)$, $(3, 4)$, $(0, 7)$. For $IM$ the start is $(3 + 7, 0) = (10, 0)$, and the edges are $(-4, 2)$, $(-3, 2)$, $(-3, 3)$ in the same order. So the vertices are the same.

The support function $\psi_{\mathfrak{a}}(w) = \min_{m} \langle m, w \rangle$ of a monomial ideal depends only on its Newton polyhedron, and $\psi$ of a product is the sum. This gives the identity. The table is a direct evaluation. For example $\psi_M(2, 3) = \min(14, 13, 12, 13, 14, 15) = 12$, and $\psi_J(2, 3) = \psi_{\mathfrak{b}_1}(2, 3) + \psi_I(2, 3) + \psi_{\mathfrak{b}_3}(2, 3) = 3 + 6 + 7 = 16$. Finally, $a \psi_I + b \psi_M = \psi_{(u, v)}$ on the rays $(1, 1)$, $(2, 3)$, $(1, 2)$ means $2a + 5b = 1$, $6a + 12b = 2$ and $3a + 7b = 1$. The first and third equations give $a = -2$ and $b = 1$, and then $6a + 12b = 0 \ne 2$. $\square$

The identity says that over $S \setminus \{q\}$, where all the ideals are pulled back from the plane, $(e, g) J$ and $IM$ have the same order along every divisor. The last statement says that the factor $(u, v)$ cannot be produced from $I$ and $M$. In the construction it comes from $\mathcal{L}$.

### The twisted divisor

Put $n = r m m'$.

**Definition 12.44.6 (the twisted divisor).** Let $H_W = \nu^* H$, and let
$$F = r H_W + n\, \mathrm{div}(J \mathcal{O}_W) - n\, \mathrm{div}(IM \mathcal{O}_W),$$
a Cartier divisor on $W$. Equivalently, since $\mathcal{L} \mathcal{O}_W = \mathcal{O}_W(-r H_W)$ by Lemma 12.44.3,
$$\mathcal{O}_W(-F) = (\mathcal{L} \mathcal{O}_W) (J \mathcal{O}_W)^n (IM \mathcal{O}_W)^{-n}.$$

Lean: none.

Status: definition. The ideals $J \mathcal{O}_W$ and $IM \mathcal{O}_W$ are invertible by Corollary 12.39.18.

At a prime divisor $E$ of $W$ the coefficient of $F$ is
$$\mathrm{ord}_E F = r\, \mathrm{ord}_E(H) - n\, \delta_E, \qquad \delta_E = \mathrm{ord}_E(I) + \mathrm{ord}_E(M) - \mathrm{ord}_E(J).$$
On the four pieces where all ideals are invertible we can write $F$ down directly. On the other nine pieces we use a function on the orthant of the $t$ coordinates.

**Lemma 12.44.7 (the coefficient function).** Let $E$ be a prime divisor of $W$, and let $\eta = \nu(\xi)$, where $\xi$ is the generic point of $E$.

1. If $\eta$ lies in $G$, $R_c \cap D(e_1)$, $R_e$ or $V_T$, then $\nu$ is an isomorphism near $\eta$, and near $\eta$ the divisor $F$ is $0$, $r m' \,\mathrm{div}(c)$, $r m' \,\mathrm{div}(e)$ or $r (1 + m' + m m') \,\mathrm{div}(T)$, respectively.
2. If $\eta$ lies in one of the other nine pieces, with $t$ coordinates $t_1, \dots, t_s$, put $w = (\mathrm{ord}_E t_1, \dots, \mathrm{ord}_E t_s) \in \mathbb{Z}^s_{\ge 0}$. Let $a \in \mathbb{Z}^s_{\ge 0}$ be the vector of coefficients of $H$ along the divisors $V(t_i)$, and let $\psi_{\mathfrak{a}}$ be the support function of the monomial part of $\mathfrak{a} \mathcal{O}_{W_1}$ on the piece, from Table 2 of Section 12.39, including the monomial factor in front. Then
$$\mathrm{ord}_E F = \gamma(w), \qquad \gamma(w) = r \langle a, w \rangle + n\, \psi_J(w) - n\, \psi_I(w) - n\, \psi_M(w).$$
The function $\gamma$ is linear on each maximal cone of the fan of $J$: the cones of Table 3 of Section 12.39 on the pieces of Type 1, the cones of Table 4 on the pieces of Type 2, and the two cones $\mathrm{cone}((1, 0), (1, 1))$ and $\mathrm{cone}((1, 1), (0, 1))$ on $V_c \cap D(w)$.

Lean: none.

Status: proved here by hand.

*Proof.* (1) On these four pieces $J \mathcal{O}_{W_1}$ is invertible (Proposition 12.39.12), so $\nu$ is an isomorphism over them. By Lemma 12.44.1, $H$ is $m m' \,\mathrm{div}(g)$ on $G$, $(m' + m m') \,\mathrm{div}(c)$ on $R_c \cap D(e_1)$, $(m' + m m') \,\mathrm{div}(e)$ on $R_e$, and $(1 + m' + 3 m m') \,\mathrm{div}(T) + m m' \,\mathrm{div}(f_2)$ on $V_T$. By Table 2 of Section 12.39, $J$ and $IM$ are $(g^6)$ and $(g^7)$ on $G$, $(c^9)$ and $(c^{10})$ on $R_c \cap D(e_1)$, $(e^9)$ and $(e^{10})$ on $R_e$, and $(T^{24} f_2^6)$ and $(T^{26} f_2^7)$ on $V_T$. So on $V_T$, for example,
$$F = r (1 + m' + 3 m m') \,\mathrm{div}(T) + r m m' \,\mathrm{div}(f_2) - 2 n \,\mathrm{div}(T) - n \,\mathrm{div}(f_2) = r (1 + m' + m m') \,\mathrm{div}(T),$$
since $n = r m m'$. The other three pieces are the same computation.

(2) On the piece each ideal $\mathfrak{a}$ among $I$, $M$, $J$ is a unit times a monomial ideal in the $t_i$ (Table 2 of Section 12.39). The unit has order $0$ at $E$, because it is a unit at $\eta$. So $\mathrm{ord}_E(\mathfrak{a})$ is the minimum of $\langle m, w \rangle$ over the exponents $m$ of the monomial generators, which is $\psi_{\mathfrak{a}}(w)$. In the same way $H$ is $\sum_i a_i \,\mathrm{div}(t_i)$ on the piece, by Lemma 12.44.1, so $\mathrm{ord}_E(H) = \langle a, w \rangle$. The function $\psi_J$ is linear on each cone of the normal fan of $J$, by definition. By Proposition 12.39.17 and Tables 3 and 4 of Section 12.39, on each maximal cone some generator of $I$ and some generator of $M$ is minimal on all the rays, hence on the whole cone (the remark after Lemma 12.39.15). So $\psi_I$ and $\psi_M$ are linear on each maximal cone too. On $V_c \cap D(w)$ the three ideals are monomials times $(t_z, t_v)$, and the claim is clear. $\square$

The vector $a$ is $(m m', 0, m' + m m')$ on Type 1, in the order $(t_S, t_G, t_z)$. It is $(m m', m' + m m', 1 + m' + 3 m m')$ on Type 2, in the order $(t_S, t_z, t_v)$, and $(m' + m m', 1 + m' + 3 m m')$ on $V_c \cap D(w)$, in the order $(t_z, t_v)$.

**Proposition 12.44.8 (the coefficients of $F$).** The values of $\gamma$ on the rays of the fans of $J$ are those of Table 1. Consequently:

1. $F \ge 0$, so $F$ is an effective Cartier divisor and $\mathcal{O}_W(-F)$ is an invertible ideal of $\mathcal{O}_W$.
2. $\mathrm{Supp}\, F \subseteq \lambda^{-1}(q) = \rho^{-1}(f^{-1}(q))$.
3. The coefficient of $F$ at every prime divisor of $W$ is a nonnegative integral combination of the entries of the last column of Table 1. In particular $F$ has the coefficient $0$ at $D_S$ and $D_G$, the coefficient $r m'$ at $D_z$ and the coefficient $r (1 + m' + m m')$ at $D_v$, and $F \ne 0$.

Table 1. The coefficients of $F$ at the rays. The divisor $E_{\rho}$ is the divisor of $W$ given by the ray $\rho$ (Remark 12.44.14). The pieces are Type 1 (T1), in $(w_S, w_G, w_z)$, Type 2 (T2), in $(w_S, w_z, w_v)$, and $V_c \cap D(w)$ (Vw), in $(w_z, w_v)$.

| Divisor | Ray | Centre in $X_s$ | $\mathrm{ord}\, I$ | $\mathrm{ord}\, M$ | $\mathrm{ord}\, J$ | $\delta$ | $\mathrm{ord}\, H$ | Coefficient of $F$ |
|---|---|---|---|---|---|---|---|---|
| $D_S$ | T1 $(1,0,0)$, T2 $(1,0,0)$ | $S$ | 2 | 5 | 6 | 1 | $m m'$ | $0$ |
| $D_G$ | T1 $(0,1,0)$ | $V(g)$ | 0 | 0 | 0 | 0 | $0$ | $0$ |
| $E_{SG}(1,1)$ | T1 $(1,1,0)$ | $S$ | 3 | 7 | 9 | 1 | $m m'$ | $0$ |
| $E_{SG}(2,1)$ | T1 $(2,1,0)$ | $S$ | 6 | 12 | 16 | 2 | $2 m m'$ | $0$ |
| $D_z$ | T1 $(0,0,1)$, T2 $(0,1,0)$, Vw $(1,0)$ | $q$ | 3 | 7 | 9 | 1 | $m' + m m'$ | $r m'$ |
| $E_{Sz}$ | T1 $(1,0,1)$, T2 $(1,1,0)$ | $q$ | 6 | 13 | 17 | 2 | $m' + 2 m m'$ | $r m'$ |
| $D_v$ | T2 $(0,0,1)$, Vw $(0,1)$ | $q$ | 8 | 18 | 24 | 2 | $1 + m' + 3 m m'$ | $r (1 + m' + m m')$ |
| $E_{zv}$ | T2 $(0,1,1)$, Vw $(1,1)$ | $q$ | 12 | 26 | 34 | 4 | $1 + 2 m' + 4 m m'$ | $r (1 + 2 m')$ |

On the four pieces with all ideals invertible, $F$ is $0$ on $G$, $r m' \,\mathrm{div}(t_z)$ on $R_c \cap D(e_1)$ and $R_e$, and $r (1 + m' + m m') \,\mathrm{div}(T)$ on $V_T$ (Lemma 12.44.7, part 1).

Lean: none.

Status: proved here by hand, from Table 2 and Proposition 12.39.17. Checked by computer (Remark 12.44.15).

*Proof.* The entries of the table. Each entry is $\psi_{\mathfrak{a}}$ of Table 2 of Section 12.39 at the ray, and the coefficient is $r\, \mathrm{ord}\, H - n \delta$ with $n = r m m'$. We give one entry in full, in two ways.

*Worked example: the coefficient at $E_{zv}$.* Take the piece $V_x$ of Type 2, with $t_S = w$, $t_z = T_2$, $t_v = x_1$, and the ray $\rho = (0, 1, 1)$. It is the valuation with $\mathrm{ord}\, w = 0$, $\mathrm{ord}\, T_2 = 1$ and $\mathrm{ord}\, x_1 = 1$. From Table 2 of Section 12.39:
$$\mathrm{ord}\, I = \mathrm{ord}\big(v^8 z^3 S^2 (z, S v)\big) = 8 + 3 + 0 + \min(1, 1) = 12, \qquad \mathrm{ord}\, M = 18 + 7 + 0 + \min(1, 1) = 26,$$
$$\mathrm{ord}\, J = \mathrm{ord}\big(v^{24} z^9 S^6 (z^2, S z, S^2 v)\big) = 24 + 9 + 0 + \min(2, 1, 1) = 34.$$
So $\delta = 12 + 26 - 34 = 4$. We check this from the original generators. By Lemma 12.39.10, $e = x_1^3 T_2 w$, $g = x_1^4 T_2^2 w$ and $(x, y, c) \mathcal{O} = (x_1^2 T_2)$, so $\mathrm{ord}\, e = 4$, $\mathrm{ord}\, g = 6$ and $\mathrm{ord}(x, y, c) = 3$. Then $\mathrm{ord}(e^3, g^2) = \min(12, 12) = 12$. The generators $e^7$, $e^5 g$, $e^3 g^2 x$, $e^2 g^3$, $e g^4$, $g^5$ of $M$ have the orders $28$, $26$, $27$, $26$, $28$, $30$, so $\mathrm{ord}\, M = 26$. Also $\mathrm{ord}\, \mathfrak{b}_1 = \min(8, 6) = 6$ and $\mathrm{ord}\, \mathfrak{b}_3 = \min(16, 17, 18) = 16$, for $e^4$, $e^2 g x$, $g^3$, so $\mathrm{ord}\, J = 6 + 12 + 16 = 34$. Next, $\mathrm{ord}\, E_1^* = \mathrm{ord}(e, g) = 4$, $\mathrm{ord}\, E_z^* = \mathrm{ord}(x, y, c, e, T) = \mathrm{ord}(x_1 T_2) = 2$ and $\mathrm{ord}\, D_v = \mathrm{ord}\, x_1 = 1$. So
$$\mathrm{ord}\, H = 1 + m' (2 + 4 m) = 1 + 2 m' + 4 m m', \qquad \mathrm{ord}_{E_{zv}} F = r (1 + 2 m' + 4 m m') - 4 r m m' = r (1 + 2 m').$$
On $V_c \cap D(w)$ the same divisor is the ray $(1, 1)$, and Table 2 gives $8 + 3 + 1$, $18 + 7 + 1$ and $24 + 9 + 1$, the same values.

The other entries are the same computation. For example at $D_S$ on Type 1, the ray $(1, 0, 0)$ gives $\mathrm{ord}\, I = 2 + \min(1, 0) = 2$, $\mathrm{ord}\, M = 5 + \min(2, 1, 0) = 5$ and $\mathrm{ord}\, J = 6 + \min(3, 2, 1, 0) = 6$, so $\delta = 1$, and the coefficient is $r m m' - n = 0$. At $E_{SG}(2, 1)$, the ray $(2, 1, 0)$ gives $4 + \min(2, 2) = 6$, $10 + \min(4, 3, 2) = 12$ and $12 + \min(6, 5, 4, 4) = 16$, so $\delta = 2$, $\mathrm{ord}\, H = 2 m m'$, and the coefficient is $0$. A divisor that appears on several pieces gets the same values on each of them.

The centres in $X_s$. A ray with $w_z = 0$ on Type 1 lies in the face $\{w_z = 0\}$, and its divisor has its centre on $W_1$ at a point where $t_z$ is a unit. On a piece of Type 1, $t_z$ is $x$, $y$ or $c$, and the locus over $q$ is $V(t_z)$ (Lemma 12.44.1 and its proof), so this point does not lie over $q$. If also $w_S > 0$, the point lies in $D_S$, so it lies over $S$. The ray $(0, 1, 0)$ gives $D_G$, which maps onto $V(g)$. The rays with $w_z > 0$ or $w_v > 0$ have centres in $V(t_z) \cup V(t_v)$, which lies over $q$ (Lemma 12.44.1).

(1) and (3). Let $E$ be a prime divisor of $W$. If $\eta$ lies in one of the four pieces of Lemma 12.44.7, part 1, the coefficient is $0$, $r m' \,\mathrm{ord}_E(t)$ or $r (1 + m' + m m') \,\mathrm{ord}_E(T)$, a nonnegative multiple of an entry of the table. Otherwise $\mathrm{ord}_E F = \gamma(w)$ by Lemma 12.44.7, part 2. The maximal cones of the fan of $J$ cover the orthant $\mathbb{R}^s_{\ge 0}$, and they are regular (Proposition 12.39.17). So $w = \sum_j c_j \rho_j$ with integers $c_j \ge 0$ and $\rho_j$ the rays of a maximal cone that contains $w$, and $\gamma(w) = \sum_j c_j \gamma(\rho_j)$, since $\gamma$ is linear on the cone. All $\gamma(\rho_j)$ are entries of the last column, and they are $\ge 0$. So $\mathrm{ord}_E F \ge 0$ for every prime divisor $E$. Since $W$ is regular, the local equations of $F$ are then regular functions [Mat, Theorem 11.5], so $F$ is effective. The coefficients at $D_z$ and $D_v$ are positive, so $F \ne 0$.

(2). Suppose $\mathrm{ord}_E F > 0$. If $\eta$ lies in one of the four pieces of Lemma 12.44.7, part 1, then $\eta \in V(c)$, $V(e)$ or $V(T)$, which lie over $q$ (Lemma 12.44.1). Otherwise $\gamma(w) > 0$. On a piece of Type 1, suppose $w_z = 0$. In the decomposition $w = \sum_j c_j \rho_j$ every ray with $c_j > 0$ then has $w_z = 0$, since $w_z \ge 0$ on all rays. The rays with $w_z = 0$ are $(1, 0, 0)$, $(0, 1, 0)$, $(1, 1, 0)$ and $(2, 1, 0)$, and $\gamma$ is $0$ on them. So $\gamma(w) = 0$, a contradiction. Hence $w_z = \mathrm{ord}_E t_z > 0$, so $\eta \in V(t_z)$, which lies over $q$. On a piece of Type 2 the same argument with the face $\{w_z = w_v = 0\}$, whose only ray is $(1, 0, 0)$, gives $\eta \in V(t_z) \cup V(t_v)$. On $V_c \cap D(w)$ the face $\{w_z = w_v = 0\}$ is $\{0\}$. In all cases $\lambda(\xi) = q$. Since $\lambda^{-1}(q)$ is closed, every prime divisor in $\mathrm{Supp}\, F$ lies in it. $\square$

The proof does not need the list of all prime divisors of $W$. It only needs that every prime divisor has a centre on one of the 13 pieces, and that $\gamma$ is linear on the cones. Remark 12.44.14 shows that the list in Table 1 is in fact complete over $S$.

The first rows of the table show the plane identity at work. At $D_S$, $E_{SG}(1, 1)$ and $E_{SG}(2, 1)$ the point $(\mathrm{ord}\, e, \mathrm{ord}\, g)$ of the plane is $(1, 1)$, $(1, 2)$ and $(2, 3)$, and $\delta$ equals $\psi_{(u, v)}$ there, which is $1$, $1$, $2$ (Lemma 12.44.5). The coefficient $r\, \mathrm{ord}\, H = n \,\mathrm{ord}(e, g)$ of the twist cancels exactly this. Over $q$ the divisor $H$ has the extra terms $m' E_z^* + D_v$, and they make the coefficients positive.

### The blowup form

**Lemma 12.44.9 (the ideals $K''$ and $K$).** Put
$$K'' = (\mathcal{L} J^n \mathcal{O}_Y) (IM \mathcal{O}_Y)^{-n}, \qquad K = \rho_* \mathcal{O}_W(-F).$$

1. The ideal $IM \mathcal{O}_Y$ is invertible. So $K''$ is a well defined coherent fractional ideal of $Y$: on an open set $U$ with $IM \mathcal{O}_U = h \mathcal{O}_U$ it is $h^{-n} \mathcal{L} J^n \mathcal{O}_U$, which does not depend on the choice of $h$.
2. $K'' \mathcal{O}_W = \mathcal{O}_W(-F)$.
3. $K$ is a coherent ideal of $\mathcal{O}_Y$, and $K'' \subseteq K \subseteq \mathcal{O}_Y$. So $K''$ is a coherent ideal of $\mathcal{O}_Y$. Also $K \mathcal{O}_W = \mathcal{O}_W(-F)$.
4. $K'' = K = \mathcal{O}_Y$ on $Y^*$. So $V(K'') \cup V(K) \subseteq f^{-1}(q)$.

Lean: none.

Status: proved here.

*Proof.* (1) $Y = \mathrm{NBl}_{IM} X_s$ (Corollary 12.39.5), so $IM \mathcal{O}_Y$ is invertible. Two local generators differ by a unit, which does not change $h^{-n} \mathcal{L} J^n \mathcal{O}_U$.

(2) On $\rho^{-1}(U)$ we get $h^{-n} (\mathcal{L} \mathcal{O}_W) (J \mathcal{O}_W)^n = (\mathcal{L} \mathcal{O}_W)(J \mathcal{O}_W)^n (IM \mathcal{O}_W)^{-n}$, which is $\mathcal{O}_W(-F)$ by Definition 12.44.6.

(3) $F \ge 0$ by Proposition 12.44.8, so $\mathcal{O}_W(-F) \subseteq \mathcal{O}_W$ and $K \subseteq \rho_* \mathcal{O}_W = \mathcal{O}_Y$, since $Y$ is normal and $\rho$ is proper and birational (Exercise 5 of Section 12.39). As a quasi-coherent subsheaf of $\mathcal{O}_Y$, $K$ is coherent. A section $\phi$ of $K''$ over an open set $U$ is a rational function, and by part 2 it is a section of $\mathcal{O}_W(-F)$ over $\rho^{-1}(U)$, that is, a section of $K$ over $U$. Finally $K'' \mathcal{O}_W \subseteq K \mathcal{O}_W \subseteq \mathcal{O}_W(-F)$, and the outer two agree by part 2.

(4) By Proposition 12.44.8, part 2, $F$ does not meet $\rho^{-1}(Y^*)$. So $\mathcal{O}_W(-F) = \mathcal{O}_W$ there, and $K = \rho_* \mathcal{O}_W = \mathcal{O}_Y$ on $Y^*$. Since $\rho$ is an isomorphism over $Y^*$ (Theorem 12.39.7), $K''|_{Y^*}$ corresponds to $K'' \mathcal{O}_W$ on $\rho^{-1}(Y^*)$, which is $\mathcal{O}_W$ there. $\square$

The fractional ideal $K''$ is the twist of the introduction: the ideal $\mathcal{L} J^n \mathcal{O}_Y$ of Corollary 12.44.4, divided by the invertible ideal $(IM \mathcal{O}_Y)^n$. The ideal $K$ is the same thing seen from $W$. Part 3 needs $F \ge 0$, so it needs the whole of Proposition 12.44.8, and the exponent $n = r m m'$ is the only one that works (Exercise 4).

**Theorem 12.44.10 (the repair of item 9 is in blowup form).** Let $k$ be any field, of any characteristic. Let $\rho \colon W \to Y$ be the repair of Theorem 12.39.7 at $q$, and let $K''$ and $K$ be as in Lemma 12.44.9.

1. $K'' \subseteq K \subseteq \overline{K''}$, where $\overline{K''}$ is the integral closure of the ideal $K''$. Also $V(K'') = V(K) \subseteq f^{-1}(q)$.
2. $W \cong \mathrm{NBl}_{K''} Y \cong \mathrm{NBl}_K Y$ over $Y$.
3. There is $d \ge 1$ such that $W \cong \mathrm{Bl}_{K'} Y$ over $Y$, with $K' = \overline{K''^d}$ and $V(K') = V(K'') \subseteq f^{-1}(q)$.

So $\rho$ is a repair in blowup form, in the sense of Definition 12.32.20 and of Definition 12.40.1 with $S = X_s$ and $B = \{q\}$. No hypothesis on $Y$ is needed.

Lean: none.

Status: proved here, given Lemma 12.40.17 (which rests on [HS] and [EGA2]) and Lemma 12.40.4, and the cited facts in Lemmas 12.44.2 and 12.44.3.

*Proof.* We first prove part 2 for $K''$.

$W \cong \mathrm{NBl}_{K''} Y$. Let $N$ be an integral normal scheme with a proper birational morphism $N \to Y$. Then $IM \mathcal{O}_N$ is invertible, as a pullback of an invertible ideal, and $(K'' \mathcal{O}_N)(IM \mathcal{O}_N)^n = \mathcal{L} J^n \mathcal{O}_N$. So $K'' \mathcal{O}_N$ is invertible if and only if $\mathcal{L} J^n \mathcal{O}_N$ is invertible. In a local domain a product of nonzero ideals is invertible only if each factor is (proof of Lemma 12.39.1, part 2). So this holds if and only if $\mathcal{L} \mathcal{O}_N$ and $J \mathcal{O}_N$ are both invertible. If they are, then $N \to X_s$ factors through $\mathrm{NBl}_{\mathcal{L}} X_s = W_1$ (Lemma 12.39.1, part 1, and Lemma 12.44.3), the morphism $N \to W_1$ is proper and birational, and it factors through $\mathrm{NBl}_J W_1 = W$ (Lemma 12.39.1, part 1). The composite $N \to W \to Y$ is the given morphism, because both are $X_s$-morphisms to the separated $X_s$-scheme $Y$ that agree on a dense open subset of the reduced scheme $N$. Conversely, on $W$ the ideal $K'' \mathcal{O}_W = \mathcal{O}_W(-F)$ is invertible. So among such $N$, the ones that factor through $W$ over $Y$ are exactly those with $K'' \mathcal{O}_N$ invertible, and the factorization is unique. By Lemma 12.39.1, part 1, with $T = Y$, the scheme $\mathrm{NBl}_{K''} Y$ has the same property. The two factorizations are inverse to each other, by uniqueness. So $W \cong \mathrm{NBl}_{K''} Y$ over $Y$.

Part 1. Let $U = \operatorname{Spec} B$ be an affine open subset of $Y$, let $R = \bigoplus_{j \ge 0} K''(U)^j t^j \subseteq B[t]$ be the Rees algebra, and $P = \operatorname{Proj} R = \mathrm{Bl}_{K''} U$. By what we just proved, $\pi \colon \rho^{-1}(U) \to P$ is the normalization, and it is finite, because $Y$ is excellent. The ideal $K'' \mathcal{O}_P$ is $\mathcal{O}_P(1)$, so $\mathcal{O}_W(-jF) = (K'' \mathcal{O}_W)^j = \pi^* \mathcal{O}_P(j)$. Put $C = \bigoplus_{j \ge 0} H^0(\rho^{-1}(U), \mathcal{O}_W(-jF))\, t^j$. Since $\mathcal{O}_W(-jF) \subseteq \mathcal{O}_W$ and $H^0(\rho^{-1}(U), \mathcal{O}_W) = B$, this is a subring of $B[t]$ that contains $R$. By the projection formula $C_j = H^0(P, \mathcal{G}(j))$ with the coherent sheaf $\mathcal{G} = \pi_* \mathcal{O}_W$. Such a module $\bigoplus_{j \ge 0} H^0(P, \mathcal{G}(j))$ is a finitely generated $R$-module: in large degrees it agrees with a finitely generated graded $R$-module [Har, Chapter II, Exercise 5.9], and each graded piece is a finite $B$-module [Har, Chapter III, Theorem 5.2]. So $C$ is finite over $R$, and every element of $C$ is integral over $R$. Let $\phi \in K(U) = C_1$. An equation of integral dependence of $\phi t$ over $R$, cut down to its homogeneous part of degree $s$, has the form $\phi^s + a_1 \phi^{s - 1} + \dots + a_s = 0$ with $a_i \in K''(U)^i$. So $\phi$ lies in the integral closure of $K''(U)$. This gives $K \subseteq \overline{K''}$, and $K'' \subseteq K$ is Lemma 12.44.9. An ideal and its integral closure have the same radical, so $V(K'') = V(K)$, and it lies in $f^{-1}(q)$ by Lemma 12.44.9, part 4.

Part 2 for $K$. By part 1 and Lemma 12.40.4, part 2, $\mathrm{NBl}_K Y \cong \mathrm{NBl}_{K''} Y$ over $Y$.

Part 3. $Y$ is a normal excellent integral scheme and $K''$ is a nonzero coherent ideal. Lemma 12.40.17 with $T = Y$ and $J = K''$ gives $d \ge 1$ with $\mathrm{NBl}_{K''} Y \cong \mathrm{Bl}_{\overline{K''^d}} Y$ and $V(\overline{K''^d}) = V(K'')$. Combine with part 2.

Finally, $\rho$ is a repair by Theorem 12.39.7, and $W \cong \mathrm{Bl}_{K'} Y$ over $Y$ with $K'$ coherent and $V(K') \subseteq f^{-1}(q)$. This is the blowup form of Definition 12.32.20, and of Definition 12.40.1 with $S = X_s$ and $B = \{q\}$. $\square$

**Corollary 12.44.11 (the point $q'$).** Theorem 12.44.10 holds at $q'$, for the repair of Theorem 12.39.23.

Lean: none.

Status: proved here.

*Proof.* The automorphism $\iota$ of the proof of Theorem 12.39.23 carries $S$, $z$, $v$, $I$, $M$ and $J$ to their analogues at $q'$. So it carries the three blowups, their exceptional divisors and the divisors $E_1^*$, $E_z^*$, $D_v$ to their analogues. Hence it carries $H$, $\mathcal{L}$, $F$, $K''$ and $K$ to the corresponding objects at $q'$, built with the same $m$, $m'$, $r$ and $n$, and every step of the proof transports. $\square$

### Remarks

**Remark 12.44.12 (the relation to Proposition 12.39.28).** A posteriori the bundle $\mathcal{O}_W(-F)$ is ample relative to $\rho$. Indeed $K' \mathcal{O}_W$ is the sheaf $\mathcal{O}(1)$ of $W = \mathrm{Bl}_{K'} Y$, so it is ample relative to $\rho$ (proof of Lemma 12.44.2). Also $K''^d \mathcal{O}_W \subseteq K' \mathcal{O}_W$, and $K' \mathcal{O}_W$ lies in the integral closure of $K''^d \mathcal{O}_W = \mathcal{O}_W(-dF)$. An invertible ideal of a normal scheme is integrally closed (Exercise 5), so an ideal between it and its integral closure is equal to it. So $K' \mathcal{O}_W = \mathcal{O}_W(-dF)$, and $\mathcal{O}_W(-F)$ is ample relative to $\rho$. So $F$ is an effective divisor in the closed fibre with $\mathcal{O}_W(-F)$ relatively ample, exactly what Proposition 12.39.28 built from $\mathbb{Q}$-factoriality. There the hypothesis was needed to make the closure of a divisor over $Y^*$ Cartier. Here the explicit Cartier divisor $n \,\mathrm{div}(IM \mathcal{O}_Y)$ takes its place, and Lemma 12.44.5 shows that it has the right coefficients over $S \setminus \{q\}$. In general, for a repair $\rho \colon W \to Y$ with $W$ and $Y$ normal, the blowup form holds if and only if there is an effective Cartier divisor $F$ on $W$ over $f^{-1}(q)$ with $\mathcal{O}_W(-F)$ relatively ample: one direction is the argument above, and the other is Step 4 of the proof of Proposition 12.39.28. We do not use this equivalence.

**Remark 12.44.13 (why Corollary 12.40.19 does not apply).** Proposition 12.40.18 and Corollary 12.40.19 give the blowup form when the first step is a blowup $\mathrm{Bl}_{J_W} S$ with $V(J_W)$ over the bad set and all later normalized blowups have their centres over the bad set. In Section 12.39 the first blowup $\mathrm{Bl}_S X_s$ has centre $S$, the last step $\mathrm{NBl}_J$ has $V(J) = S$, and $W_1 \to X_s$ is not an isomorphism over $X_s^*$. So these results do not apply as stated. The twist replaces the condition "all centres over the bad set" by a weaker one: the total centre $\mathcal{L} J^n$ agrees with $(IM)^n$ up to order along every divisor over $S \setminus \{q\}$, and the difference is effective over $q$.

**Remark 12.44.14 (the prime divisors of $W$ over $S$).** The divisors of Table 1 are all the prime divisors of $W$ whose centre in $X_s$ lies in $S$, up to the components of the strata. A prime divisor of $W$ that is not exceptional over $W_1$ is the strict transform of a prime divisor of $W_1$. Those over $S$ lie in $\lambda_1^{-1}(S) = \mathrm{Supp}\, E_1^* = D_S \cup D_z \cup D_v$ (Lemma 12.44.1). A prime divisor $E$ that is exceptional over $W_1$ has its centre $\eta$ at a point where $J \mathcal{O}_{W_1}$ is not invertible, so in one of the nine pieces with $t$ coordinates. By the isomorphism $N_1 \cong N_2$ in the proof of Lemma 12.39.15, the divisors of $W$ over $\eta$ correspond to the rays of the fan of $J$ at $\eta$ that are not coordinate rays, and the valuation is the monomial valuation with the ray as weights. All such rays have exactly two nonzero entries (Tables 3 and 4 and part 3 of Proposition 12.39.17), so $\eta$ is the generic point of a stratum of codimension 2, and the rays are those of Table 1. If a stratum such as $D_S \cap D_z$ has several components, each gives a divisor with the same data. None of the proofs uses this remark.

**Remark 12.44.15 (computer checks).** The proofs in this section are by hand or by citation. The computations were also checked by computer, in two independent ways, and no Lean was run. The script of the research note (`plans/scripts/t2-item9/blowup_form_twist.py` of the project) checks that the chart formulas of Lemmas 12.39.8 to 12.39.10 on the nine pieces with $t$ coordinates satisfy $e T = g$. On every ray of the local fans of every piece it computes the orders of $I$, $M$, $J$, $IM$ and of the inverse images of the three centres from the original generators, decides whether the divisor lies over $q$, and checks that the coefficient of $F$, a polynomial in $(m, m', r)$, is $0$ off the fibre over $q$ and has positive coefficients over $q$. It also checks that a divisor gets the same data on every piece, and it checks the plane identity. It runs 111 checks over each of $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$, and the plane checks, 445 checks in all, with 0 failures. The referee reran it unchanged and got the same output. The referee also wrote an independent script from Table 2 and Proposition 12.39.17. It checks the coefficients on all 14 rays of the three kinds of fan, the regularity of the 9 maximal cones, the linearity of $\gamma$ on each maximal cone, the covering of the orthant by the cones, the vertices of Lemma 12.44.5 by Minkowski sums, and one negative control: with $n = r m m' + r$ the coefficient at $D_S$ becomes $-r$, and the check rejects it. It runs 973 checks with 0 failures. The relative ampleness of Lemma 12.44.2, the cover of $W_1$ by the 13 pieces and Lemma 12.40.17 are not checked by computer.

**Problem 12.44.16 (what is open).**

1. Make the ideal $K'$ explicit. This needs bounds for $m_0$, $m'_0(m)$, the exponent $r$ of Lemma 12.44.3 and the exponent $d$ of Lemma 12.40.17, that is, the degrees in which the relevant section rings are generated. We did not compute them.
2. Problem 12.39.30, parts 2 and 3, stay open: whether $Y$ is regular at its points over $q$, and whether the method of Section 12.39 repairs the germs where $S$ has a $D_4$, $E_6$ or $E_8$ point.
3. Formulate and prove a general twist criterion. A natural form: let $f \colon Y = \mathrm{NBl}_{Q} X_s \to X_s$ be an input, and let a repair be a normalized blowup $\mathrm{NBl}_{P} X_s$ of a product $P$ of ideals. Assume that some powers of $P$ and of $Q$ have the same order along every divisor over $X_s \setminus \{q\}$, and that the difference divisor is effective over $q$. Then the repair is in blowup form. This would bear on Problem 12.40.22 and on Problem 12.32.47, part 5.
4. The semilocal form. We did not check whether the model $Y'$ of Theorem 12.39.24 is a blowup of $A$ with centre over $\{q, q'\}$. The local ideals at $q$ and $q'$ glue to a coherent ideal on $A$ that is trivial away from the fibres, so we expect this to follow, but we have not written the argument.

Lean: none.

Status: open.

### Exercises

1. Check the coefficient $3$ in $E_1^* = D_S + D_z + 3 D_v$ on the piece $V_c \cap D(x_2)$. Hint: by Lemma 12.39.10, $e = c_1^3 T_2 w$ and $g = c_1^4 T_2^2 w$, so $(e, g) \mathcal{O} = (c_1^3 T_2 w)$.
2. Compute the coefficient of $F$ at $E_{Sz}$ on a piece of Type 2, from Table 2 of Section 12.39. Hint: the ray is $(1, 1, 0)$, the orders of $I$, $M$, $J$ are $6$, $13$, $17$, and $\mathrm{ord}\, H = m m' + m' + m m'$.
3. Show that $\psi_J$ is not a linear combination of $\psi_I$ and $\psi_M$ on the rays of $\Sigma_2$. Explain why this means that no twist of $J^n \mathcal{O}_Y$ by powers of $I \mathcal{O}_Y$ and $M \mathcal{O}_Y$ alone is trivial over $S \setminus \{q\}$. Hint: $2a + 5b = 6$ and $3a + 7b = 9$ give $a = 3$ and $b = 0$, but $6a + 12b = 18 \ne 16$.
4. Replace $n$ by another integer $n_1 > 0$ in Definition 12.44.6. Show that the coefficient at $D_S$ is $r m m' - n_1$. Deduce that for $n_1 > r m m'$ the twisted ideal is not contained in $\mathcal{O}_Y$, and that for $n_1 < r m m'$ its zero set contains the image of $D_S$, which is not contained in $f^{-1}(q)$. Hint: $D_S$ maps onto a divisor of $Y$ over $S$, because $\rho$ is an isomorphism over $Y^*$.
5. Let $B$ be a normal Noetherian domain and $h \in B$ nonzero. Show that the integral closure of $(h)$ is $(h)$. Hint: if $x^s + a_1 x^{s - 1} + \dots + a_s = 0$ with $a_i \in (h^i)$, divide by $h^s$.
6. Let $C$ be an integral scheme, proper over a field $\kappa$, of dimension $1$. Show that $\mathcal{O}_C$ is not ample. Hint: $H^0(C, \mathcal{O}_C)$ is a field, as in the proof of Lemma 12.44.3.

### What this section does not prove

- It does not prove $\mathrm{RelPrinc}_{4, \rm closed}(k)$ in blowup form. It proves the blowup form for the two explicit inputs at $q$ and $q'$.
- It does not give the ideal $K'$ explicitly, because $\mathcal{L}$ is a push-forward and the exponents $m$, $m'$, $r$ and $d$ are not computed (Problem 12.44.16, part 1).
- It does not decide whether $Y$ is regular or $\mathbb{Q}$-factorial at its points over $q$. The blowup form no longer depends on this.
- It does not treat the global model $Y'$ of Theorem 12.39.24 (Problem 12.44.16, part 4), and it does not give a general criterion (Problem 12.44.16, part 3).

### Status

- Lemma 12.44.1, Corollary 12.44.4, Lemma 12.44.5, Lemma 12.44.7 and Proposition 12.44.8 are proved here by hand, from Table 2 and Proposition 12.39.17, over every field and in every characteristic.
- Lemmas 12.44.2 and 12.44.3 are proved here, given cited facts on relatively ample sheaves [EGA2, 4.6.13 (ii)] and on blowups, ample sheaves and finite morphisms [Har].
- Lemma 12.44.9, Theorem 12.44.10 and Corollary 12.44.11 are proved here, given Lemma 12.40.17, Lemma 12.40.4 and Theorems 12.39.7 and 12.39.23. Theorem 12.44.10 solves Problem 12.39.30, part 1.
- Remarks 12.44.12 to 12.44.14 are proved here and are not used in the proofs. Problem 12.44.16 is open.
- The computations were checked by computer in two independent ways (Remark 12.44.15). No proof depends on a computer, and no Lean was run.
- The results come from a research note of this project and from a referee report on it, with verdict "safe with fixes". While we wrote this section we made these corrections. (1) In Lemma 12.44.2 the integer $m$ is chosen first and $m'$ after it. (2) The note proved $F \ge 0$ from a list of all prime divisors of $W$ over $S$. We prove it for every prime divisor at once, with the function $\gamma$, which is linear on the cones of the fans of $J$ (Lemma 12.44.7 and Proposition 12.44.8), and we prove the list separately (Remark 12.44.14). (3) We add the ideal $K = \rho_* \mathcal{O}_W(-F)$ and prove $K'' \subseteq K \subseteq \overline{K''}$, so that both descriptions give $W$. (4) We prove $W = \mathrm{NBl}_{K''} Y$ by the universal property of Lemma 12.39.1, and not by a twist of Rees algebras. (5) We prove in full that $\beta \colon W_1 \to \mathrm{Bl}_{\mathcal{L}} X_s$ is finite. (6) The plane identity is stated for Newton polyhedra and support functions, which is all that is used. (7) We renamed $k$, $L$, $G$ and $d_E$ of the note to $r$, $\mathcal{L}$, $F$ and $\delta_E$, to avoid clashes with Section 12.39.

### Notes and references

The method is the one that proves the blowup form in Proposition 12.39.28: find an effective divisor over the closed fibre whose negative is relatively ample, and take the section ring. The new point is where the divisor comes from. Proposition 12.39.28 obtains it from $\mathbb{Q}$-factoriality, which we cannot check. Here it is the difference between a relatively anti-ample divisor on the tower of blowups and a multiple of the divisor of the comparison ideal $IM$, which is Cartier on $Y$ by construction. The plane identity of Lemma 12.44.5 makes the difference vanish over $S \setminus \{q\}$, and the fans of Section 12.39 make it effective over $q$.

- [EGA2] A. Grothendieck, Éléments de géométrie algébrique II, Publ. Math. IHÉS 8 (1961). Used: Section 4.6 (relatively ample sheaves) and 4.6.13 (ii) (relative ampleness under composition), in Lemma 12.44.2, and 5.5.5 (v) (a morphism from a projective scheme to a separated one is projective), in Lemma 12.44.3. Also through Lemma 12.40.17.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, Proposition 5.8 (push-forward of quasi-coherent sheaves), Exercise 3.8 (normalization), Exercise 5.9 (graded modules and sections of twists), Section 7 (ample sheaves), Theorem 7.6, Proposition 7.13 and Proposition 7.14 (blowups and their universal property); Chapter III, Theorem 5.2 (finiteness of cohomology), Exercise 5.7 (a) (restriction of ample sheaves) and Exercise 11.2 (projective quasi-finite morphisms are finite).
- [HS] C. Huneke and I. Swanson, Integral Closure of Ideals, Rings, and Modules (2006). Used through Lemma 12.40.17, in Theorem 12.44.10.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 11.5 (a normal Noetherian domain is the intersection of its localizations at height 1 primes), in Proposition 12.44.8.
