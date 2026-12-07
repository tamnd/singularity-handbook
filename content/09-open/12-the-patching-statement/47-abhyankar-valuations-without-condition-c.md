---
title: Abhyankar valuations without condition (C)
nodes: [SG000000BV, SG0000001J, SG0000001E]
sources: [KK05, CJS20, AM69, Har, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Abhyankar valuations without condition (C)

Theorem 12.38.16 repairs an input $Y$ at an Abhyankar valuation $v$ centered at $s$ when $v$ satisfies condition (C): every nontrivial coarsening of $v$ is centered at $s$. When (C) fails, a coarsening $w$ of $v$ is centered at a point $y_w$ of $Y^*$, and every modification of $Y$ that is an isomorphism over $Y^*$ keeps the local ring $R_w$ of $Y$ at $y_w$ (Proposition 12.38.22). Problem 12.38.30, part 1, asks for $\mathrm{LU}^{\rm rel}(v, Y)$ in this case. In this section we find where the proof of Theorem 12.38.16 breaks without (C), we prove $\mathrm{LU}^{\rm rel}(v, Y)$ in the cases that the results of Section 12.18 cover, and we show that in general the center cannot have the monomial form that Theorem 12.38.16 gives.

The main results are these.

1. Lemmas 12.47.1 and 12.47.2 and Remark 12.47.3. Condition (C) enters the proof of Theorem 12.38.16 in two places, Step 3 and Step 4 (b), as Remark 12.38.19, item 3, says. Without (C) both steps fail for every choice of the data, and not only for a bad choice.
2. Lemma 12.47.4. No modification of $Y$ that is an isomorphism over $Y^*$ creates (C). What fails is every form of (C) that acts on the fixed ring $R_w$. A relative form of (C) over the closure of $y_w$ survives (Remark 12.47.5).
3. Proposition 12.47.7. $\mathrm{LU}^{\rm rel}(v, Y)$ follows from $\mathrm{LU}^{\rm iso}$ for $v$ on one normal projective model $\bar M$ of $K$, in which $R_w$ is again the local ring of the center of $w$. The proof does not use (C).
4. Theorems 12.47.10 and 12.47.11. Over an algebraically closed field, $\mathrm{LU}^{\rm rel}(v, Y)$ holds in rank 2 when $\dim R_w = 1$ or when $R_w$ is monomial for $w$ (condition (H$_w$)), and in rank at least 3 under a similar condition at the center of the finest proper coarsening. In rank 2 with $\dim R_w = 1$ this settles the class of Problem 12.46.13, part 4, over an algebraically closed field.
5. Proposition 12.47.13 and Corollaries 12.47.14 and 12.47.15. If the local ring at the center of $v$ has the form of Theorem 12.38.16, then $R_w$ is essentially étale over a localized polynomial ring on which $w$ is monomial. When $R_w$ has no residue transcendence for $w$ ($t = 0$), such a center exists if and only if (H$_w$) holds.
6. Example 12.47.16. A valuation of rank 2 at the origin of $\mathbb{A}^4$, built from a cusp, for which no modification of any input has a center of the form of Theorem 12.38.16. So (C) cannot be removed from Theorem 12.38.16, by any method. The input $X_s$ still has a repair.
7. Problem 12.47.18 and Conjecture 12.47.19. The open cases, among them ranks 3 and 4 with $\dim R_w = 1$, which Problem 12.38.30, part 1, omits. This case is partly settled in Section 12.57, and Section 12.61 settles it over an algebraically closed field.

Lemmas 12.47.1, 12.47.2, 12.47.4, 12.47.6 and 12.47.9, Propositions 12.47.7 and 12.47.13, Corollary 12.47.15 and Example 12.47.16 are proved here. Theorems 12.47.10, part 2, and 12.47.11 are proved given Theorems 12.18.61, 12.18.66 and 12.18.102. These theorems use [KK05] through Lemma 12.18.54, and they do not use [CJS20]. The statement of Theorem 12.18.66 gives only $\mathrm{LU}^{\rm iso}$. The monomial form of the center in Theorem 12.47.10 comes from the proofs of Theorems 12.18.61 and 12.18.66, which end in Proposition 12.18.58. No item depends on a computer.

### Conventions

We keep the Conventions of Section 12.38 and the notation of its subsection "When condition (C) fails". So $X$, $I$, $Z$, $s$, $A = \mathcal{O}_{X, s}$ with maximal ideal $\mathfrak{m}$ and residue field $\kappa$, $K = \operatorname{Frac} A$, $X_s = \operatorname{Spec} A$, $X_s^*$, and an input $f \colon Y \to X_s$ with $Y^* = f^{-1}(X_s^*)$ are as there, and $x_1, \dots, x_4$ is a regular system of parameters of $A$. Let $v$ be a valuation of $K$ centered at $s$, with value group $\Gamma$ and residue field $\kappa_v$. We put $y_0 = c_Y(v)$ and $R_0 = \mathcal{O}_{Y, y_0}$. An Abhyankar valuation of rank 1 satisfies (C) (Lemma 12.38.15). So when (C) fails, $v$ has rank at least 2.

Assume that (C) fails. Then $w$ is the finest coarsening of $v$ whose center on $X_s$ is not $s$, $\mathfrak{p}_w = \mathfrak{m}_w \cap A \ne \mathfrak{m}$ is its center, $y_w = c_Y(w)$ and $R_w = \mathcal{O}_{Y, y_w}$. By Proposition 12.38.22, part 1, $y_w \in Y^*$ and $R_w$ is regular. We put $d = \dim R_w$ and $t = \operatorname{trdeg}(\kappa_w / \kappa(y_w))$. If $v$ is an Abhyankar valuation, then $\operatorname{rr}(w) + t = d$ (Remark 12.38.25). Let $H_w = v(\mathcal{O}_w^\times)$. It is a convex subgroup of $\Gamma$, and $wK = \Gamma / H_w$. Let $\pi \colon \Gamma \to wK$ be the quotient map. Then $w = \pi \circ v$ on $K^\times$, and $\pi$ preserves the order: $\gamma \le \delta$ implies $\pi(\gamma) \le \pi(\delta)$. If $v$ is an Abhyankar valuation, then $\Gamma \cong \mathbb{Z}^4$, and $wK$ is a finitely generated ordered group, hence torsion free and free of rank $\operatorname{rr}(w)$. We write $\bar v$ for the valuation of $\kappa_w$ induced by $v$, as in Remark 12.38.25. So $\mathcal{O}_{\bar v} = \mathcal{O}_v / \mathfrak{m}_w$.

We use these names.

- (H$_w$) $d = \operatorname{rr}(w)$, and $R_w$ has a regular system of parameters whose values under $w$ form a $\mathbb{Z}$-basis of $wK$.
- A local ring $\mathcal{O}_{M, c_M(v)}$ has *KK form* if it is regular of dimension 4 and has a regular system of parameters whose values under $v$ form a $\mathbb{Z}$-basis of $\Gamma$. This is conclusion 2 of Theorem 12.38.16. The name refers to Knaf and Kuhlmann (Theorem 12.38.4).
- Let $T'_1, \dots, T'_4$ be elements of $K$ that are algebraically independent over $k$, and let $S' \subseteq \{1, \dots, 4\}$ be nonempty, with complement $S'^c$. We put $T'_{S'} = (T'_i : i \in S')$ and
$$B_{S'} = k(T'_{S'^c})[T'_{S'}]_{(T'_{S'})}.$$
It is a regular local ring of dimension $|S'|$, and it is the localization of $k[T'_1, \dots, T'_4]$ at the prime $(T'_{S'})$.
- Let $(B, \mathfrak{n}) \to (C, \mathfrak{n}_C)$ be a local homomorphism of Noetherian local rings, such that $C$ is a localization of a finitely generated $B$-algebra. We say that $C$ is *essentially étale* over $B$ if $C$ is flat over $B$, $\mathfrak{n} C = \mathfrak{n}_C$, and $C / \mathfrak{n}_C$ is a finite separable extension of $B / \mathfrak{n}$.

$\mathrm{LU}^{\rm rel}(v, Y)$ is as in Definition 12.38.1. For a normal projective model $M$ of $K/k$, $\mathrm{LU}^{\rm iso}(v; M)$ is the statement of Section 12.18 for the one model $M$: there is a projective birational $h \colon W \to M$, with $W$ a normal projective model, such that $c_W(v)$ is regular and $h$ is an isomorphism over $M \setminus Z_M(v)$, where $Z_M(v)$ is the closure of $c_M(v)$ (Definition 12.18.34 and the setting before Lemma 12.18.51).

### Where (C) is used

Remark 12.38.19, item 3, says that the proof of Theorem 12.38.16 uses (C) exactly twice. In Step 3 it gives an $N$ with $N v(x_{i_0}) > v(g_T)$, so that the denominator $g_T$ of the toric chart $T$ has the least value in $J = (g_T, h_1, \dots, h_r) + \mathfrak{m}^N$. In Step 4 (b) it gives a $K_0$ with $K_0 v(x_i) > v(a_j)$ for all $i$ and $j$, so that the exponent vectors $n_i$ of the $x_i$ lie in the interior of the final cone. Step 5 uses this interior. We show that without (C) neither inequality can hold, whatever $T$, $J$ and the parameters $a_j$ are.

**Lemma 12.47.1 (the least element of an admissible ideal).** Let $v$ be centered at $s$, assume that (C) fails, and let $Y$ be an input. Let $\mathfrak{a} \subseteq \mathcal{O}_Y$ be a coherent ideal with $V(\mathfrak{a}) \subseteq f^{-1}(s)$, and let $g \in \mathfrak{a}_{y_0}$ have the least value under $v$ among the elements of $\mathfrak{a}_{y_0}$.

1. $w(g) = 0$.
2. The local ring of the center of $v$ on $\operatorname{Bl}_{\mathfrak{a}} Y$ is contained in $R_w$.

Lean: none.

Status: proved here. Part 2 is a case of Proposition 12.38.22, part 2.

*Proof.* An element $g$ as in the statement exists: $\mathfrak{a}_{y_0}$ is generated by finitely many elements, and every element of $\mathfrak{a}_{y_0}$ is a combination of them with coefficients in $R_0 \subseteq \mathcal{O}_v$, so the generator of least value has the least value in $\mathfrak{a}_{y_0}$.

Part 1. Near $y_0$ the zero set of $\mathfrak{a}$ lies in $f^{-1}(s) = V(\mathfrak{m} \mathcal{O}_Y)$. So $\mathfrak{m} R_0$ lies in the radical of $\mathfrak{a}_{y_0}$, and since $R_0$ is Noetherian, $(\mathfrak{m} R_0)^N \subseteq \mathfrak{a}_{y_0}$ for some $N$. The elements $x_1, \dots, x_4$ generate $\mathfrak{m} \ne \mathfrak{p}_w$, so some $x = x_i$ is not in $\mathfrak{p}_w$, and $w(x) = 0$. Now $x^N \in \mathfrak{a}_{y_0}$, so $v(g) \le v(x^N)$. Apply $\pi$: $w(g) \le N w(x) = 0$. Also $g \in R_0 \subseteq \mathcal{O}_v \subseteq \mathcal{O}_w$, so $w(g) \ge 0$. Hence $w(g) = 0$.

Part 2. Let $\mathfrak{P} = \mathfrak{m}_w \cap R_0$. As in the proof of Proposition 12.38.22, part 2, $(R_0)_{\mathfrak{P}}$ is the local ring of the center of $w$ on $Y$, so $(R_0)_{\mathfrak{P}} = R_w$. The center of $v$ on $\operatorname{Bl}_{\mathfrak{a}} Y$ lies over $y_0$ and in the chart where $g$ generates the pullback of $\mathfrak{a}$, because $g$ has the least value. So its local ring is $R_0[\mathfrak{a}_{y_0} / g]_{\mathfrak{q}}$ with $\mathfrak{q} = \mathfrak{m}_v \cap R_0[\mathfrak{a}_{y_0} / g]$, as for the rings $S_J$ in the Conventions of Section 12.38. By part 1, $g \notin \mathfrak{P}$, so $1/g \in R_w$ and $R_0[\mathfrak{a}_{y_0} / g] \subseteq R_w$. An element of $R_0[\mathfrak{a}_{y_0} / g]$ outside $\mathfrak{m}_v$ has value 0 under $v$, hence under $w$. Since $\mathcal{O}_w$ dominates $R_w$, it is a unit of $R_w$. So the localization lies in $R_w$. $\square$

Apply the lemma to $Y = X_s$ and $\mathfrak{a} = J \mathcal{O}_{X_s}$ for an $\mathfrak{m}$-primary ideal $J$ of $A$. Step 3 needs $g_T$ to have the least value in $J$, so it needs $w(g_T) = 0$, that is, $g_T \notin \mathfrak{p}_w$, and then $T = A[h_1 / g_T, \dots, h_r / g_T]_{\mathfrak{q}} \subseteq A_{\mathfrak{p}_w}$. Without (C), Step 3 can absorb only toric charts that lie in $A_{\mathfrak{p}_w}$. The Knaf-Kuhlmann ring $S \subseteq T$ of Step 1 has no reason to lie in $A_{\mathfrak{p}_w}$. It does not if the finite set $\mathcal{F}$ of Step 1 contains an element of $\mathcal{O}_v \setminus A_{\mathfrak{p}_w}$, and such elements exist when $\operatorname{ht} \mathfrak{p}_w \ge 2$ (Proposition 12.38.22, part 4).

**Lemma 12.47.2 (Step 4 (b) fails without (C)).** Let $v$ be centered at $s$, and assume that (C) fails. Let $a_1, \dots, a_n \in \mathcal{O}_v$ be nonzero elements whose values generate $\Gamma$. Then there is no integer $K_0$ with $K_0 v(x_i) > v(a_j)$ for all $i$ and $j$.

Lean: none.

Status: proved here.

*Proof.* Suppose that $K_0$ exists. Choose $i$ with $x_i \notin \mathfrak{p}_w$, as in the proof of Lemma 12.47.1. Then $w(x_i) = 0$. Since $\pi$ preserves the order, $0 = K_0 w(x_i) \ge w(a_j)$ for each $j$, and $w(a_j) \ge 0$ because $a_j \in \mathcal{O}_w$. So $w(a_j) = 0$ for each $j$. The map $\pi$ is surjective and the $v(a_j)$ generate $\Gamma$, so the $w(a_j)$ generate $wK$. Hence $wK = 0$, and $w$ is trivial. This is a contradiction. $\square$

In Step 4 the $a_j$ are the regular parameters of $T$, and their values form a basis of $\Gamma$. So Step 4 (b) fails for every chart $T$. The lemma does not use that the $x_i$ are monomials in $a$. This hypothesis is needed only for the next remark.

**Remark 12.47.3 (the exponents lie on the boundary).** Keep the situation of Step 2 of the proof of Theorem 12.38.16: $T$ is regular with regular system of parameters $a_1, \dots, a_4$, $\gamma \colon \mathbb{Z}^4 \to \Gamma$ is the isomorphism $e_j \mapsto v(a_j)$, and $x_i = u_i a^{n_i}$ with $u_i$ a unit of $T$ and $n_i \in \mathbb{N}^4$. Assume that (C) fails, and choose $i$ with $x_i \notin \mathfrak{p}_w$.

1. There is $j$ with $w(a_j) > 0$, and $n_{ij} = 0$ for each such $j$. So $n_i$ lies in a proper face of $\mathbb{R}^4_{\ge 0}$.
2. Let $m''_1, \dots, m''_4$ be a basis of $\mathbb{Z}^4$ with $\gamma(m''_l) > 0$ for each $l$. Then $n_i$ is not in the interior of the cone spanned by $m''_1, \dots, m''_4$.

Lean: none.

Status: proved here.

*Proof.* We have $v(u_i) = 0$, so $0 = w(x_i) = \sum_j n_{ij} w(a_j)$, and each term is at least 0. So $n_{ij} = 0$ when $w(a_j) > 0$. If $w(a_j) = 0$ for all $j$, then $wK = 0$ as in the proof of Lemma 12.47.2. This gives part 1.

Part 2. Put $\lambda = \pi \circ \gamma \colon \mathbb{Z}^4 \to wK$. Then $\lambda(n_i) = w(x_i) - w(u_i) = 0$ and $\lambda(m''_l) \ge 0$ for each $l$. Suppose that $n_i$ is in the interior of the cone. Since the $m''_l$ form a basis of $\mathbb{Z}^4$ and $n_i \in \mathbb{Z}^4$, we have $n_i = \sum_l c_l m''_l$ with integers $c_l \ge 1$. Then $0 = \sum_l c_l \lambda(m''_l)$ is a sum of elements that are at least 0, so $\lambda(m''_l) = 0$ for each $l$. So $\lambda = 0$ and $wK = \pi(\Gamma) = 0$. This is a contradiction. $\square$

So without (C) the cone of Step 4 can never be chosen as Step 5 needs it, for any chart.

### No modification creates (C)

For a local ring $R \subseteq \mathcal{O}_v$ dominated by $v$, say that $v$ satisfies (C) *on* $R$ if every nontrivial coarsening of $v$ has the maximal ideal of $R$ as its center on $\operatorname{Spec} R$. For $R = A$ this is (C) (Lemma 12.38.15, part 2). One may hope to make (C) true on the local ring at the center of $v$ by a first modification of $Y$, and then run Theorem 12.38.16. The next lemma shows that this is impossible.

**Lemma 12.47.4 (no modification creates (C)).** Let $v$ be centered at $s$, assume that (C) fails, and let $Y$ be an input. Let $g \colon M \to Y$ be projective and birational, with $M$ integral, and an isomorphism over $Y^*$. Put $R = \mathcal{O}_{M, c_M(v)}$ and $P = \mathfrak{m}_w \cap R$.

1. The center $c_M(w)$ is the unique point of $g^{-1}(y_w)$. It lies in $g^{-1}(Y^*)$, and $\mathcal{O}_{M, c_M(w)} = R_w$.
2. $R_P = R_w$ and $P \ne \mathfrak{m}_R$. So $v$ does not satisfy (C) on $R$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The morphism $M \to X_s$ is proper, so $w$ has a unique center on $M$ [Har, Chapter II, Theorem 4.7], and $g$ maps it to the center $y_w$ of $w$ on $Y$, by the uniqueness of the morphism $\operatorname{Spec} \mathcal{O}_w \to Y$. Since $y_w \in Y^*$ and $g$ is an isomorphism over $Y^*$, the fibre $g^{-1}(y_w)$ is one point, with local ring $R_w$.

Part 2. The ring $R_P$ is the local ring of a generization of $c_M(v)$, and it is dominated by $\mathcal{O}_w$. By the uniqueness of the center it is the local ring of $c_M(w)$, so $R_P = R_w$ by part 1. This is the argument of Proposition 12.38.22, part 2. The point $c_M(v)$ lies over $s$, and $c_M(w)$ lies over $Y^*$. So $c_M(w) \ne c_M(v)$ and $P \ne \mathfrak{m}_R$. Then $w$ is a nontrivial coarsening of $v$ whose center on $\operatorname{Spec} R$ is not the maximal ideal. $\square$

So no modification that is an isomorphism over $Y^*$ makes $w$ centered at the center of $v$, and the ring $R_w$ stays the same. Every form of (C) that acts on the fixed ring $R_w$ fails on every such $M$. A relative form of (C) survives, and we record it because it explains why the obstruction concerns $R_w$ only.

**Remark 12.47.5 (the relative condition that survives).** Keep the situation of Lemma 12.47.4. Let $w'$ be a valuation with $\mathcal{O}_v \subseteq \mathcal{O}_{w'} \subsetneq \mathcal{O}_w$. These are the composites of $w$ with the nontrivial coarsenings of $\bar v$. Then $w'$ is centered at $s$, and its center $c_M(w')$ lies in the closure of $c_M(w)$ and in the closed fibre of $M \to X_s$. So $\bar v$ satisfies a relative form of (C) over the closure of $c_M(w)$: each nontrivial coarsening of $\bar v$ comes from a valuation whose center lies over $s$.

*Proof.* The coarsenings of $v$ form a chain, and $w$ is the finest one whose center on $X_s$ is not $s$. So $w'$, which is finer than $w$, is centered at $s$, and $c_M(w')$ lies over $s$. Put $R' = \mathcal{O}_{M, c_M(w')}$ and $\mathfrak{q} = \mathfrak{m}_w \cap R'$. Since $R' \subseteq \mathcal{O}_{w'} \subseteq \mathcal{O}_w$, the ring $R'_{\mathfrak{q}}$ is the local ring of a generization of $c_M(w')$ that is dominated by $\mathcal{O}_w$. By the uniqueness of the center, this generization is $c_M(w)$. So $c_M(w')$ lies in the closure of $c_M(w)$. $\square$

This relative condition concerns the closure of $c_M(w)$ near the closed fibre, and not the local ring $R_w$. It does not remove the obstruction of Proposition 12.38.22, part 4.

### The reduction to a projective model

The theorems of Section 12.18 are stated for normal projective models of $K/k$. An input is not of this kind: it is projective over the local scheme $X_s$. We now show that the relative problem reduces to the problem $\mathrm{LU}^{\rm iso}$ on one normal projective model, with no loss at $R_w$. First we make $I$ invertible, which costs nothing.

**Lemma 12.47.6 (principalization is free).** Let $Y$ be an input, and let $Y_1$ be the normalization of $\operatorname{Bl}_{I \mathcal{O}_Y} Y$.

1. $Y_1$ is normal and integral, $Y_1 \to Y$ is projective and birational, it is an isomorphism over $Y^*$, and $I \mathcal{O}_{Y_1}$ is invertible.
2. For every integral scheme $M$ with a dominant morphism $M \to Y_1$, the ideal $I \mathcal{O}_M$ is invertible.
3. Let $v$ be centered at $s$. Let $h \colon M \to Y_1$ be projective and birational, with $M$ integral, an isomorphism over the preimage of $Y^*$, and such that $c_M(v)$ is a regular point. Then the composite $M \to Y$ shows that $\mathrm{LU}^{\rm rel}(v, Y)$ holds.

Lean: none.

Status: proved here.

*Proof.* Part 1 is the first paragraph of the proof of Proposition 12.36.3. Part 2. Locally on $Y_1$, $I \mathcal{O}_{Y_1}$ is generated by one nonzero element $a$. A dominant morphism of integral schemes induces injective maps of local rings, so the image of $a$ in each local ring of $M$ is not zero, and it generates $I \mathcal{O}_M$ there. Part 3. The composite $M \to Y$ is projective [Har, Chapter II, Exercise 4.9] and birational, and it is an isomorphism over $Y^*$ by part 1. The point $c_M(v)$ is regular, and $I$ is principal there by part 2. So $M$ is good at $c_M(v)$. $\square$

**Proposition 12.47.7 ($\mathrm{LU}^{\rm iso}$ on a projective model gives $\mathrm{LU}^{\rm rel}$).** Let $v$ be centered at $s$ with $\kappa_v$ algebraic over $k$. Let $Y$ be an input, let $Y_1$ be as in Lemma 12.47.6, and put $y'_0 = c_{Y_1}(v)$. There are a normal projective model $\bar M$ of $K/k$, an open set $V \subseteq \bar M$ and a morphism $j \colon Y_1 \to V$ with these properties.

1. $j$ is injective, and for each $y \in Y_1$ it induces an equality $\mathcal{O}_{\bar M, j(y)} = \mathcal{O}_{Y_1, y}$ of subrings of $K$.
2. $\bar x = j(y'_0)$ is a closed point of $\bar M$, and it is the center of $v$ on $\bar M$. So $Z_{\bar M}(v) = \{\bar x\}$.
3. If $\mathrm{LU}^{\rm iso}(v; \bar M)$ holds, with $h \colon W \to \bar M$, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds, with a morphism $M \to Y$ such that $\mathcal{O}_{M, c_M(v)} = \mathcal{O}_{W, c_W(v)}$.

Lean: none.

Status: proved here.

*Proof.* Step 1 (spreading out). The composite $Y_1 \to Y \to X_s$ is projective and birational, $Y_1$ is integral, and the affine scheme $X_s$ has the ample line bundle $\mathcal{O}_{X_s}$. By Corollary 12.32.14, $Y_1 \cong \operatorname{Bl}_{\mathfrak{b}} X_s$ over $X_s$ for a nonzero ideal $\mathfrak{b}$ of $A$. Choose an affine open $U = \operatorname{Spec} C$ of $X$ that contains $s$. Then $C$ is a finitely generated $k$-algebra and a domain with fraction field $K$, and $A = C_{\mathfrak{n}}$ for the prime $\mathfrak{n}$ of $s$. Put $\Sigma = C \setminus \mathfrak{n}$. Multiply a finite set of generators of $\mathfrak{b}$ by units of $A$ so that they lie in $C$, and let $\mathfrak{b}'$ be the ideal of $C$ that they generate. Then $\mathfrak{b}' A = \mathfrak{b}$. The ring $A$ is flat over $C$, and blowing up commutes with flat base change [Stacks, Tag 0805], so $\operatorname{Bl}_{\mathfrak{b}'} U \times_U X_s \cong \operatorname{Bl}_{\mathfrak{b}} X_s$. The scheme $\operatorname{Bl}_{\mathfrak{b}'} U$ is a quasi-projective variety with function field $K$ [Har, Chapter II, Proposition 7.16]. Let $M_0$ be its closure in a projective space over $k$, and let $\bar M$ be the normalization of $M_0$. It is finite over $M_0$ [Har, Chapter I, Theorem 3.9A], so $\bar M$ is a normal projective model of $K/k$. Let $V \subseteq \bar M$ be the preimage of the open set $\operatorname{Bl}_{\mathfrak{b}'} U$ of $M_0$. Then $V$ is the normalization of $\operatorname{Bl}_{\mathfrak{b}'} U$. For an affine open $\operatorname{Spec} E$ of $\operatorname{Bl}_{\mathfrak{b}'} U$, its preimage in $V$ is $\operatorname{Spec} \tilde E$, where $\tilde E$ is the integral closure of $E$ in $K$, and its preimage in $V \times_U X_s$ is $\operatorname{Spec} \Sigma^{-1} \tilde E$. Integral closure commutes with localization [AM69, Proposition 5.12], so $V \times_U X_s$ is the normalization of $\operatorname{Bl}_{\mathfrak{b}} X_s$. This scheme is isomorphic to $Y_1$, which is normal. So $Y_1 \cong V \times_U X_s$ over $X_s$, and we let $j \colon Y_1 \to V$ be the projection.

Part 1. Over $\operatorname{Spec} \tilde E$, the map $j$ is $\operatorname{Spec} \Sigma^{-1} \tilde E \to \operatorname{Spec} \tilde E$. It is injective, and it preserves local rings [AM69, Proposition 3.11]. These affine sets cover $V$, so part 1 follows.

Part 2. By part 1, $\mathcal{O}_{\bar M, \bar x} = \mathcal{O}_{Y_1, y'_0}$, which is dominated by $\mathcal{O}_v$. So $\bar x$ is the center of $v$ on $\bar M$ (Proposition 12.2.5). The point $y'_0$ lies over $s$, and $\kappa(y'_0) \subseteq \kappa_v$ is algebraic over $\kappa(s)$. The ring $A$ is regular, hence universally catenary, and $\mathcal{O}_{Y_1, y'_0}$ is a localization of a finitely generated $A$-algebra with fraction field $K$. So the dimension formula [Mat, Theorem 15.6] gives $\dim \mathcal{O}_{Y_1, y'_0} = \dim A = 4$. Hence $\dim \mathcal{O}_{\bar M, \bar x} = 4 = \dim \bar M$, and the closure of $\bar x$ has dimension 0 [Har, Chapter II, Exercise 3.20]. So $\bar x$ is a closed point.

Part 3. Let $h \colon W \to \bar M$ be projective and birational, with $W$ a normal projective model, $c_W(v)$ regular, and $h$ an isomorphism over $\bar M \setminus \{\bar x\}$. Put $W_V = h^{-1}(V)$ and $W_1 = W_V \times_U X_s = W_V \times_V Y_1$. For an affine open $\operatorname{Spec} F$ of $W_V$, its preimage in $W_1$ is $\operatorname{Spec} \Sigma^{-1} F$, a domain with fraction field $K$. These open sets all contain the generic point, so $W_1$ is integral. As in part 1, the projection $W_1 \to W_V$ is injective and preserves local rings, and its image is the set of points of $W_V$ that map to points of $\operatorname{Spec} A$ in $U$. The morphism $W_1 \to Y_1$ is the base change of the projective birational $W_V \to V$. A closed immersion of $W_V$ into a projective space over $V$ gives a closed immersion of $W_1$ into a projective space over $Y_1$, so $W_1 \to Y_1$ is projective. It is an isomorphism over $j^{-1}(V \setminus \{\bar x\}) = Y_1 \setminus \{y'_0\}$, because $j$ is injective. The point $y'_0$ lies over $s$, so $W_1 \to Y_1$ is an isomorphism over the preimage of $Y^*$. The center $c_W(v)$ maps to $\bar x \in V$, and $\bar x$ maps to $s$ in $U$. So $c_W(v)$ is the image of a point $z \in W_1$ with $\mathcal{O}_{W_1, z} = \mathcal{O}_{W, c_W(v)}$. This ring is dominated by $\mathcal{O}_v$, so $z = c_{W_1}(v)$, and it is regular. Lemma 12.47.6, part 3, applied to $W_1 \to Y_1$, gives $\mathrm{LU}^{\rm rel}(v, Y)$ with $M = W_1$. $\square$

**Remark 12.47.8 (on the reduction).**

1. Let $k$ be algebraically closed and let $v$ be an Abhyankar valuation of rank 1 centered at $s$. Theorem 12.18.43 gives $\mathrm{LU}^{\rm iso}(v; \bar M)$, so Proposition 12.47.7 gives a second proof of Corollary 12.38.17, without the blowup form.
2. Proposition 12.47.7 does not use (C). The statement $\mathrm{LU}^{\rm iso}(v; \bar M)$ asks for more than we need: the modification must be an isomorphism off the point $\bar x$, and not only off the closed fibre. But both statements keep the point $j(c_{Y_1}(w))$ and its local ring $R_w$ fixed (Lemma 12.47.9). So the reduction does not change the obstruction of Proposition 12.38.22.

### The proved cases

**Lemma 12.47.9 (the coarsening on $\bar M$).** Let $v$ be centered at $s$ with $\kappa_v$ algebraic over $k$, assume that (C) fails, and let $Y$ be an input. Let $\bar M$, $j$ and $\bar x$ be as in Proposition 12.47.7. Put $R = \mathcal{O}_{\bar M, \bar x}$ and $P_w = \mathfrak{m}_w \cap R$.

1. Let $y^1_w$ be the point of $Y_1$ over $y_w$. Then $c_{\bar M}(w) = j(y^1_w)$, and its local ring is $R_w$.
2. $R_{P_w} = R_w$, $P_w \ne \mathfrak{m}_R$ and $\operatorname{ht} P_w = d$.
3. If $v$ has rank 2, then $w$ is the coarsening $\eta$ of rank 1, and in the notation of Section 12.18 for the model $\bar M$ we have $P = P_w$, $x_\eta = j(y^1_w)$ and $r_1 = \operatorname{rr}(w)$. Condition (H$_\eta$) of Theorem 12.18.66 for $\bar M$ is (H$_w$).

Lean: none.

Status: proved here.

*Proof.* Part 1. The morphism $Y_1 \to Y$ is an isomorphism over $Y^*$ (Lemma 12.47.6), so $y^1_w$ is the only point over $y_w$, and its local ring is $R_w$. By Proposition 12.47.7, part 1, $\mathcal{O}_{\bar M, j(y^1_w)} = R_w$, which is dominated by $\mathcal{O}_w$. So $j(y^1_w)$ is the center of $w$ on $\bar M$ (Proposition 12.2.5).

Part 2. By Proposition 12.18.8, the center of $w$ is the generization of $\bar x$ that corresponds to $P_w$, and $R_{P_w}$ is its local ring, which is $R_w$ by part 1. The points $y^1_w$ and $y'_0$ are different, since one lies over $\mathfrak{p}_w$ and the other over $\mathfrak{m}$, and $j$ is injective. So $P_w \ne \mathfrak{m}_R$. Finally $\operatorname{ht} P_w = \dim R_{P_w} = d$.

Part 3. The coarsenings of a valuation of rank 2 are the valuation, its coarsening of rank 1 and the trivial valuation. Since $w$ is nontrivial and $\mathcal{O}_v \subsetneq \mathcal{O}_w$, $w = \eta$. The rest follows from parts 1 and 2. $\square$

**Theorem 12.47.10 (rank 2).** Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of rank 2 centered at $s$ that fails (C), and let $Y$ be an input.

1. If $d = 1$, then (H$_w$) holds.
2. If (H$_w$) holds, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds. More precisely, there is $g \colon M \to Y$ as in Definition 12.38.1 such that $M$ is good at $c_M(v)$ and $\mathcal{O}_{M, c_M(v)}$ is a localization of a standard étale algebra over $k[T']_{(T')}$, where $T' = (T'_1, \dots, T'_4)$ is a regular system of parameters of $\mathcal{O}_{M, c_M(v)}$ whose values form a $\mathbb{Z}$-basis of $\Gamma$. In particular $\mathcal{O}_{M, c_M(v)}$ has KK form.

Lean: none.

Status: part 1 is proved here. Part 2 is proved here, given Theorem 12.18.66, and for $d = 1$ also given Theorem 12.18.61 alone. The form of the center in part 2 comes from the proofs of these theorems, through Proposition 12.18.58, and not from their statements.

*Proof.* Part 1. By Proposition 12.38.22, part 5, $R_w = \mathcal{O}_w$, a discrete valuation ring. So $wK \cong \mathbb{Z}$ is generated by the value of a uniformizer, which is a regular system of parameters of $R_w$, and $\operatorname{rr}(w) = 1 = d$.

Part 2. Since $k$ is algebraically closed and $v$ is an Abhyankar valuation, $\kappa_v = k$ and $v$ is an Abhyankar valuation of $K/k$ of rank 2, as in the setting of Section 12.18. Let $\bar M$ be as in Proposition 12.47.7. By Lemma 12.47.9, part 3, the model $\bar M$ satisfies the hypotheses of Theorem 12.18.66: $P \ne \mathfrak{m}$ and (H$_\eta$). So $\mathrm{LU}^{\rm iso}(v; \bar M)$ holds, and Proposition 12.47.7, part 3, gives $\mathrm{LU}^{\rm rel}(v, Y)$, with $\mathcal{O}_{M, c_M(v)} = \mathcal{O}_{W, c_W(v)}$ for the model $W$ of Theorem 12.18.66.

For the form of $\mathcal{O}_{W, c_W(v)}$ we read the proof of Theorem 12.18.66. Its Step 3 applies Proposition 12.18.58, in its mixed case, to a model $W_0$, and $W$ is the model that Proposition 12.18.58 gives. The conclusion of Proposition 12.18.58 is that $\mathcal{O}_{W, c_W(v)}$ is a localization of a standard étale algebra over $F[T']_{(T')}$, where $T'$ is a regular system of parameters whose values form a $\mathbb{Z}$-basis of $\Gamma$. Here $F = k(y)$ for elements $y$ whose residues form a separating transcendence basis of $\kappa_v / k$. Since $\kappa_v = k$, there are no $y$, and $F = k$.

If $d = 1$, then $\operatorname{ht} P = 1$ by Lemma 12.47.9, part 2, and Theorem 12.18.61 applies directly. Its proof also ends in Proposition 12.18.58, so the center has the same form. $\square$

**Theorem 12.47.11 (rank at least 3).** Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of rank $h \ge 3$ centered at $s$ that fails (C), and let $Y$ be an input. Let $\eta' = v_{h-1}$ be the finest proper coarsening of $v$, as in Section 12.18, let $Y_1$ be as in Lemma 12.47.6, and let $y' = c_{Y_1}(\eta')$. Assume that $y' \ne c_{Y_1}(v)$ and that the ring $\mathcal{O}_{Y_1, y'}$ satisfies:

- (H$^+_{\eta'}$) it is regular of dimension $\operatorname{rr}(\eta')$, it has a regular system of parameters whose values under $\eta'$ form a $\mathbb{Z}$-basis of $\eta' K$, and its residue field is $\kappa_{\eta'}$.

Then $\mathrm{LU}^{\rm rel}(v, Y)$ holds, and the local ring at the center can be taken of KK form. If $\eta'$ is not centered at $s$, then $w = \eta'$, $y'$ is the point over $y_w$, the condition $y' \ne c_{Y_1}(v)$ holds, and the hypothesis says that $R_w$ satisfies (H$_w$) and $\kappa(y_w) = \kappa_w$.

Lean: none.

Status: proved here, given Theorem 12.18.102. The KK form comes from the statement of Theorem 12.18.102.

*Proof.* Let $\bar M$, $j$ and $\bar x$ be as in Proposition 12.47.7, and put $R = \mathcal{O}_{\bar M, \bar x}$ and $P' = \mathfrak{m}_{\eta'} \cap R$. As in the proof of Lemma 12.47.9, $c_{\bar M}(\eta') = j(y')$ with the local ring $\mathcal{O}_{Y_1, y'}$, and by Proposition 12.18.8 this ring is $R_{P'}$. Since $j$ is injective and $y' \ne c_{Y_1}(v)$, $P' \ne \mathfrak{m}_R$. So $\bar M$ satisfies the hypotheses of Theorem 12.18.102. It gives $\mathrm{LU}^{\rm iso}(v; \bar M)$, and more precisely the conclusion of Proposition 12.18.98, which is the conclusion of Proposition 12.18.58, for a model $W_0$ obtained from $\bar M$ by one normalized blowup supported on $Z_{\bar M}(v) = \{\bar x\}$. As in the proof of Theorem 12.47.10, $F = k$, and the center has KK form. Proposition 12.47.7, part 3, gives $\mathrm{LU}^{\rm rel}(v, Y)$ with the same local ring.

If $\eta'$ is not centered at $s$, then $\eta'$ is a coarsening whose center is not $s$, and the only finer coarsening is $v$, which is centered at $s$. So $w = \eta'$. By Lemma 12.47.9, part 1, $y'$ is the point over $y_w$, with local ring $R_w$, and it is not $c_{Y_1}(v)$. Then $\dim R_w = \operatorname{rr}(w)$ and the condition on the parameters is (H$_w$). $\square$

Theorem 12.47.11 needs only $P' \ne \mathfrak{m}$, as Theorem 12.18.102 does. So it also covers some valuations with $w \ne \eta'$, namely those for which $\eta'$ is centered at $s$ but its center on $Y_1$ is not the center of $v$.

**Remark 12.47.12 (what the theorems leave).**

1. *Ranks 3 and 4 with $d = 1$.* Then $R_w$ is a discrete valuation ring, so $w$ has rank 1 and $w = v_1 = \eta$. The finer coarsening $\eta'$ is then centered at $s$. Theorem 12.47.11 applies only when the center of $\eta'$ on $Y_1$ is not the center of $v$. Theorem 12.18.103 needs $P = \mathfrak{m}$, and here $P = P_w \ne \mathfrak{m}$. Theorems 12.18.61 and 12.18.66 are for rank 2 only, and Remark 12.18.104 explains where their proofs stop in higher rank. Section 12.57 settles part of this case through the coarsening $v_2$ of rank 2. If $\operatorname{ht}\mathfrak{p}_w = 1$, Theorem 12.57.6 proves $\mathrm{LU}^{\rm rel}(v, Y)$ for every input. If $\operatorname{ht}\mathfrak{p}_w \ge 2$ and the layer index $\ell$ of Definition 12.57.9 is 2, Theorem 12.57.13 proves it. If $\ell \ge 3$, Theorem 12.47.11 covers the cases that Remark 12.57.16 lists, under its hypothesis. Corollary 12.61.6, part 1, settles the rest over an algebraically closed field, given Theorems 12.18.61 and 12.18.102 (Problem 12.57.19). Problem 12.38.30, part 1, asks only for $\dim R_w \ge 2$, and so it omits this case. Section 12.46 records the same class (Problem 12.46.13, part 4).
2. *Rank 2 with (H$_w$) false.* On $\bar M$ this is case (b1) of Problem 12.18.49 with $x_\eta$ regular and (H$_\eta$) false. Given [CJS20], Theorems 12.18.72 and 12.18.90 give $\mathrm{LU}^{\rm reg}(v; \bar M)$ in this case. But $\mathrm{LU}^{\rm reg}$ permits changes of $\bar M$ over its regular locus, in particular at $j(y^1_w)$, and $\mathrm{LU}^{\rm rel}$ forbids every change there, because $y_w \in Y^*$. So these theorems do not apply.

### The form of Theorem 12.38.16 forces an étale structure

We now show that a center of KK form puts a strong condition on the fixed ring $R_w$. The proof uses only the properties of $\mathcal{O}_{M, c_M(v)}$ from Lemma 12.47.4, so it also applies to the ring of Remark 12.38.27, item 1.

**Proposition 12.47.13 (KK form forces an étale structure).** Let $k$ be perfect. Let $v$ be centered at $s$, and assume that (C) fails. Let $S \subseteq K$ be a regular local ring with fraction field $K$, essentially of finite type over $k$ and dominated by $v$, such that $S_{P'} = R_w$ for $P' = \mathfrak{m}_w \cap S$. Assume that $S$ has a regular system of parameters $T'_1, \dots, T'_4$ whose values form a $\mathbb{Z}$-basis of $\Gamma$, and put $S' = \{i : w(T'_i) > 0\}$.

1. The $T'_i$ are algebraically independent over $k$, $D = k[T'_1, \dots, T'_4]_{(T')}$ is a subring of $S$, the map $D \to S$ is local, and $S$ is essentially étale over $D$.
2. $S'$ is not empty and $|S'| = d$. The $T'_i$ with $i \in S'$ form a regular system of parameters of $R_w$. The map $B_{S'} \to R_w$ is a local inclusion, and $R_w$ is essentially étale over $B_{S'}$.
3. The values $w(T'_i)$ with $i \in S'$ generate $wK$. If $t = 0$, they form a $\mathbb{Z}$-basis of $wK$, and (H$_w$) holds.

In particular this applies to $S = \mathcal{O}_{M, c_M(v)}$ for every $g \colon M \to Y$ as in Lemma 12.47.4 for which this ring has KK form.

Lean: none.

Status: proved here.

*Proof.* Step 1 ($v$ on $k[T']$). The values $v(T'_i)$ are linearly independent over $\mathbb{Z}$, so distinct monomials $T'^a$, $a \in \mathbb{N}^4$, have distinct values, and $v$ is 0 on $k^\times$. So for $f = \sum_a c_a T'^a$ with $c_a \in k$, not all 0, the terms have distinct values, and
$$v(f) = \min \{ v(T'^a) : c_a \ne 0 \}.$$
In particular $f \ne 0$, so the $T'_i$ are algebraically independent over $k$. Also $f \in \mathfrak{m}_v$ if and only if $c_0 = 0$. Since $\mathfrak{m}_S = \mathfrak{m}_v \cap S$, we get $k[T'] \cap \mathfrak{m}_S = (T') k[T']$, so the elements of $k[T'] \setminus (T')$ are units of $S$. Hence $D \subseteq S$, and $D \to S$ is local. Since $\operatorname{trdeg}_k K = 4$, the field $K$ is algebraic over $k(T')$.

Step 2 ($S$ over $D$). The ring $S$ is a localization of a finitely generated $k$-algebra, so also of a finitely generated $D$-algebra. We have $\mathfrak{m}_D S = (T') S = \mathfrak{m}_S$, and $\dim S = 4 = \dim D$. So the fibre $S / \mathfrak{m}_D S$ is the field $\kappa(S)$, of dimension 0. The ring $D$ is regular and $S$ is Cohen-Macaulay, so $S$ is flat over $D$ [Mat, Theorem 23.1]. The group $\Gamma \cong \mathbb{Z}^4$ has rational rank 4, so Abhyankar's inequality for $K/k$ gives $\operatorname{trdeg}_k \kappa_v = 0$. So $\kappa(S) \subseteq \kappa_v$ is algebraic over $k$. It is also finitely generated over $k$, so it is finite over $k$, and it is separable because $k$ is perfect. Since $\kappa(D) = k$, this proves part 1.

Step 3 (the prime of $w$ on $D$). Let $f = \sum_a c_a T'^a$ be as in Step 1, and let $a_0$ be the exponent with $v(f) = v(T'^{a_0})$. Since $\pi$ preserves the order, $\pi(v(T'^{a_0})) \le \pi(v(T'^a))$ for each $a$ with $c_a \ne 0$. So
$$w(f) = \min \Big\{ \sum_i a_i w(T'_i) : c_a \ne 0 \Big\}.$$
Each $w(T'_i)$ is at least 0, and it is positive exactly for $i \in S'$. So $w(f) > 0$ if and only if each monomial of $f$ contains a variable $T'_i$ with $i \in S'$. Hence $\mathfrak{m}_w \cap k[T'] = (T'_{S'}) k[T']$. Put $Q = P' \cap D = \mathfrak{m}_w \cap D$. Then $Q = (T'_{S'}) D$, and $D_Q = k[T']_{(T'_{S'})} = B_{S'}$. Since $D \subseteq S$ and $Q = P' \cap D$, we have $B_{S'} = D_Q \subseteq S_{P'} = R_w$, and the inclusion is local. The values $v(T'_i)$ generate $\Gamma$ and $\pi$ is surjective, so the $w(T'_i)$ generate $wK \ne 0$. So $S'$ is not empty. Also $\operatorname{ht} Q = \dim B_{S'} = |S'|$.

Step 4 (heights). Write $S' = \{i_1, \dots, i_e\}$, and let $\mathfrak{a}_l = (T'_{i_1}, \dots, T'_{i_l}) S$ for $0 \le l \le e$. The ring $S / \mathfrak{a}_l$ is regular of dimension $4 - l$ [Mat, Theorem 14.2], so it is a domain [Mat, Theorem 14.3], and $\mathfrak{a}_l$ is prime. The dimensions of the quotients are different, so $0 = \mathfrak{a}_0 \subsetneq \mathfrak{a}_1 \subsetneq \dots \subsetneq \mathfrak{a}_e$ is a chain of primes, and $\operatorname{ht} \mathfrak{a}_e \ge e$. We have $\mathfrak{a}_e \subseteq P'$. The dimension inequality [Mat, Theorem 15.5] for $D \subseteq S$ and $P'$ gives
$$\operatorname{ht} P' + \operatorname{trdeg}_{\kappa(Q)} \kappa(P') \le \operatorname{ht} Q + \operatorname{trdeg}_D S = e + 0.$$
So $e \le \operatorname{ht} \mathfrak{a}_e \le \operatorname{ht} P' \le e$, and $\kappa(P')$ is algebraic over $\kappa(Q)$. The primes $\mathfrak{a}_e \subseteq P'$ have the same finite height, so $\mathfrak{a}_e = P'$. Hence $d = \dim R_w = \operatorname{ht} P' = e = |S'|$, and the maximal ideal $P' R_w = Q R_w$ of $R_w$ is generated by the $T'_i$ with $i \in S'$. So these elements form a regular system of parameters of $R_w$.

Step 5 ($R_w$ over $B_{S'}$). The ring $R_w = S_{P'}$ is a localization of a finitely generated $B_{S'}$-algebra. Both rings are regular of dimension $e$, and $R_w / Q R_w = \kappa(P')$ has dimension 0. So $R_w$ is flat over $B_{S'}$ [Mat, Theorem 23.1]. The field $\kappa(P')$ is finitely generated and algebraic over $\kappa(Q)$, so it is finite over $\kappa(Q)$. It remains to show that it is separable.

We use the second fundamental exact sequence [Mat, Section 25]. Let $E \to C$ be a ring map, where $C$ is a local ring with maximal ideal $\mathfrak{n}_C$ generated by images of elements of $E$. Then $\mathfrak{n}_C / \mathfrak{n}_C^2 \to \Omega_{C/E} \otimes_C C/\mathfrak{n}_C \to \Omega_{(C/\mathfrak{n}_C)/E} \to 0$ is exact, and the first map sends $c$ to $dc \otimes 1$. The generators of $\mathfrak{n}_C$ come from $E$, so their differentials are 0, and the first map is 0. So $\Omega_{C/E} \otimes_C C/\mathfrak{n}_C \cong \Omega_{(C/\mathfrak{n}_C)/E}$.

Apply this to $D \to S$. We get $\Omega_{S/D} \otimes_S \kappa(S) \cong \Omega_{\kappa(S)/D} = \Omega_{\kappa(S)/k}$, because $D$ acts on $\kappa(S)$ through $D / \mathfrak{m}_D = k$. Write $\kappa(S) = k(\theta)$ with a separable minimal polynomial $q$. Then $q'(\theta) d\theta = 0$ and $q'(\theta) \ne 0$, so $\Omega_{\kappa(S)/k} = 0$. The module $\Omega_{S/D}$ is finitely generated over $S$, so $\Omega_{S/D} = 0$ by Nakayama's lemma. Differentials commute with localization, so $\Omega_{R_w / D} = (\Omega_{S/D})_{P'} = 0$. The natural map $\Omega_{R_w/D} \to \Omega_{R_w/B_{S'}}$ is surjective, so $\Omega_{R_w/B_{S'}} = 0$. Now apply the exact sequence to $B_{S'} \to R_w$, whose maximal ideal $Q R_w$ is generated by the $T'_i$, $i \in S'$. It gives $\Omega_{\kappa(P')/\kappa(Q)} = 0$.

Claim: a finite extension $L/F$ of fields with $\Omega_{L/F} = 0$ is separable. In characteristic 0 there is nothing to prove. Let the characteristic be $p > 0$. By Volume 1, Lemma 6.2.2, part 2, $L$ has a $p$-basis over $F$, and by Volume 1, Theorem 6.2.3, its differentials form a basis of $\Omega_{L/F} = 0$. So the $p$-basis is empty, and $L = F L^p$ (Volume 1, Definition 6.2.1). Here and below, a product of subfields means the subfield they generate. Let $L_s$ be the separable closure of $F$ in $L$. Then $L = L_s L^p$. If $L = L_s L^{p^n}$ for some $n \ge 1$, then $L^p = L_s^p L^{p^{n+1}}$, and so $L = L_s L^p = L_s L^{p^{n+1}}$. So $L = L_s L^{p^n}$ for every $n$. The extension $L / L_s$ is finite and purely inseparable, so $L^{p^n} \subseteq L_s$ for $n$ large. Hence $L = L_s$, and $L/F$ is separable.

By the claim, $\kappa(P')$ is separable over $\kappa(Q)$. So $R_w$ is essentially étale over $B_{S'}$. This proves part 2.

Step 6 (part 3). The $w(T'_i)$ generate $wK$ (Step 3), and $w(T'_i) = 0$ for $i \notin S'$. So the $w(T'_i)$ with $i \in S'$ generate $wK$, which is free of rank $\operatorname{rr}(w)$. If $t = 0$, then $|S'| = d = \operatorname{rr}(w)$ by Remark 12.38.25. A set of $\operatorname{rr}(w)$ generators of $\mathbb{Z}^{\operatorname{rr}(w)}$ is a basis, because a surjective endomorphism of $\mathbb{Z}^{\operatorname{rr}(w)}$ is an isomorphism. Together with Step 4 this is (H$_w$).

For the last sentence, $S = \mathcal{O}_{M, c_M(v)}$ is essentially of finite type over $k$, has fraction field $K$, is dominated by $v$, and has $S_{P'} = R_w$ by Lemma 12.47.4, part 2. $\square$

The proof uses that $k$ is perfect only in Step 2, to see that $\kappa(S)$ is separable over $k$. Since $\kappa(S) \subseteq \kappa_v$, it is enough that $\kappa_v / k$ is separable (Remark 12.62.11). When $\kappa_v / k$ is not separable, Proposition 12.62.10 applies.

**Corollary 12.47.14 (the case $t = 0$).** Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of rank 2 centered at $s$ that fails (C), let $Y$ be an input, and assume that $t = 0$. Then the following are equivalent.

1. There is $g \colon M \to Y$, projective and birational with $M$ integral and an isomorphism over $Y^*$, such that $\mathcal{O}_{M, c_M(v)}$ has KK form.
2. (H$_w$) holds.

If they hold, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds.

Lean: none.

Status: (1) implies (2) is proved here. (2) implies (1), and the last sentence, are proved here, given Theorem 12.18.66.

*Proof.* (1) implies (2) by Proposition 12.47.13, part 3. (2) implies (1) and the last sentence by Theorem 12.47.10, part 2. $\square$

**Corollary 12.47.15 (the relative Knaf-Kuhlmann ring).** Let $k$ be perfect. Let $v$ be centered at $s$, assume that (C) fails, and let $Y$ be an input.

1. If $t = 0$ and (H$_w$) fails, there is no ring $S$ as in Remark 12.38.27, item 1, for any finite set $\mathcal{F}$.
2. Assume that $t \ge 1$, and let $S$ and $T'$ be as in Proposition 12.47.13. Then $R_w$ is essentially étale over $B_{S'}$ with $|S'| = d > \operatorname{rr}(w)$. On the fraction field of $B_{S'}$, $w$ is the monomial valuation in the $T'_i$, $i \in S'$, over $k(T'_{S'^c})$, with the weights $w(T'_i)$, and these $d$ weights are linearly dependent over $\mathbb{Q}$.

Lean: none.

Status: proved here.

*Proof.* Part 1. A ring $S$ as in Remark 12.38.27, item 1, is regular local, essentially of finite type over $R_0$ and so over $k$, has fraction field $K$ because it contains $R_0$, is dominated by $v$, has $S_{\mathfrak{m}_w \cap S} = R_w$, and has a regular system of parameters whose values form a basis of $\Gamma$. So Proposition 12.47.13 applies, and its part 3 gives (H$_w$).

Part 2. The first claim is Proposition 12.47.13, part 2, and $d = \operatorname{rr}(w) + t > \operatorname{rr}(w)$ by Remark 12.38.25. A nonzero element of $k[T'_{S'^c}]$ has $w$-value 0 by Step 3 of that proof. Write $f \in k(T'_{S'^c})[T'_{S'}]$ as $f = \sum_b c_b T'^b_{S'}$ with $c_b \in k(T'_{S'^c})$, and clear the denominators by an element of $k[T'_{S'^c}]$. Step 3 then gives $w(f) = \min \{ \sum_{i \in S'} b_i w(T'_i) : c_b \ne 0 \}$. The $d$ weights lie in $wK$, which has rank $\operatorname{rr}(w) < d$, so they are linearly dependent over $\mathbb{Q}$. $\square$

So, when $t = 0$ and (H$_w$) fails, the route of Remark 12.38.27 is blocked at its first item. When $t \ge 1$ a center of KK form is not excluded, but $w$ must then be monomial on $R_w$, up to an étale map, with weights that are linearly dependent over $\mathbb{Q}$. Example 12.38.23 is of this kind (Example 12.47.17).

Corollary 12.47.15 uses that $k$ is perfect only through Proposition 12.47.13. So it also holds when $\kappa_v / k$ is separable, in place of $k$ perfect (Remark 12.62.11).

### Examples

**Example 12.47.16 (a cusp in the center of $w$).** Let $k$ be algebraically closed, $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$, $L = k(x_1, x_2)$ and $\mathfrak{p} = (x_3, x_4) A$. Then $A_{\mathfrak{p}} = L[x_3, x_4]_{(x_3, x_4)}$. Put $u = x_3$, $z = x_4$ and
$$z_1 = z/u, \qquad u_3 = u^3 / z^2.$$
Then $u = z_1^2 u_3$ and $z = z_1^3 u_3$, so $K = L(z_1, u_3)$, and $z_1$, $u_3$ are algebraically independent over $L$. Put $\sigma = u_3 - 1$ and $R'' = L[z_1, u_3]_{(z_1, \sigma)}$, a regular local ring of dimension 2. Fix an irrational real number $\gamma > 0$, and let $w$ be the monomial valuation of $K = L(z_1, \sigma)$ over $L$ with $w(z_1) = 1$ and $w(\sigma) = \gamma$: on a nonzero polynomial in $z_1$ and $\sigma$ with coefficients in $L$, $w$ is the least value of its monomials. Let $\bar v$ be the monomial valuation of $L$ over $k$ with $\bar v(x_1) = 1$ and $\bar v(x_2) = \sqrt{2}$. The residue field of $w$ is $L$ (see below), and we let $v$ be the composite of $w$ and $\bar v$: $\mathcal{O}_v$ is the set of $f \in \mathcal{O}_w$ whose residue in $L$ lies in $\mathcal{O}_{\bar v}$.

1. $A_{\mathfrak{p}} \subseteq R''$, and $R''$ dominates $A_{\mathfrak{p}}$. $w$ dominates $R''$, $\kappa_w = L$, $wK = \mathbb{Z} \oplus \mathbb{Z} \gamma$, and $w$ is centered at $\mathfrak{p}$ on $A$.
2. $w(u) = 2$, $w(z) = 3$ and $w(z^2 - u^3) = 6 + \gamma$.
3. $v$ is an Abhyankar valuation of rank 2 centered at $s$, with $\kappa_v = k$, and its coarsening of rank 1 is $w$. So (C) fails, $w$ is as in the Conventions, and $\mathfrak{p}_w = \mathfrak{p}$.
4. Let $Y$ be an input with $Y \to X_s$ an isomorphism over $X_s^*$. Then $R_w = A_{\mathfrak{p}}$, $d = 2 = \operatorname{rr}(w)$, $t = 0$, and (H$_w$) fails.
5. Take $I = \mathfrak{m}$. Then for every input $Y$ and every $g \colon M \to Y$ as in Lemma 12.47.4, $\mathcal{O}_{M, c_M(v)}$ does not have KK form. So conclusion 2 of Theorem 12.38.16 fails for every input.
6. Still with $I = \mathfrak{m}$, $\operatorname{Bl}_{\mathfrak{m}} X_s \to X_s$ is a repair of the input $X_s$. So $\mathrm{LU}^{\rm rel}(v, X_s)$ holds, with a regular center that does not have KK form.

Lean: none.

Status: proved here.

*Proof.* Part 1. We have $u, z \in (z_1) R'' \subseteq \mathfrak{m}_{R''}$, so $L[u, z] \subseteq R''$. Modulo $\mathfrak{m}_{R''}$, an element $f \in L[u, z]$ is congruent to its constant term $f(0, 0) \in L$. So if $f \notin (u, z)$, then $f$ is a unit of $R''$. Hence $A_{\mathfrak{p}} \subseteq R''$ and $\mathfrak{m}_{R''} \cap A_{\mathfrak{p}} = \mathfrak{p} A_{\mathfrak{p}}$. A polynomial in $z_1$ and $\sigma$ with a nonzero constant term has $w$-value 0, and $w(z_1)$, $w(\sigma)$ are positive. So $R'' \subseteq \mathcal{O}_w$, and $w$ dominates $R''$. The values $1$ and $\gamma$ of the regular parameters $z_1$, $\sigma$ are linearly independent over $\mathbb{Q}$, so Lemma 12.18.65, parts 2 and 4, gives $\kappa_w = \kappa(R'') = L$ and $wK = \mathbb{Z} \oplus \mathbb{Z} \gamma$. Then $A \subseteq A_{\mathfrak{p}} \subseteq \mathcal{O}_w$, and $\mathfrak{m}_w \cap A = \mathfrak{m}_{R''} \cap A = \mathfrak{p}$.

Part 2. $w(u) = w(z_1^2) + w(1 + \sigma) = 2$ and $w(z) = 3$. Also
$$z^2 - u^3 = z_1^6 u_3^2 - z_1^6 u_3^3 = -z_1^6 u_3^2 \sigma,$$
so $w(z^2 - u^3) = 6 + \gamma$.

Part 3. The residue map $\mathcal{O}_w \to \kappa_w = L$ is the identity on $L$. For $f \in A$, its image in $\kappa_w$ is its image in $\kappa(R'') = \kappa(\mathfrak{p}) = L$, which is $f(x_1, x_2, 0, 0)$. If $f = g/b$ with $g, b \in k[x]$ and $b(0) \ne 0$, then $f(x_1, x_2, 0, 0) \in k[x_1, x_2]_{(x_1, x_2)} \subseteq \mathcal{O}_{\bar v}$. So $A \subseteq \mathcal{O}_v$. Let $f \in \mathfrak{m}$. If $f \in \mathfrak{p}$, then $w(f) > 0$, so $f \in \mathfrak{m}_w \subseteq \mathfrak{m}_v$. If $f \notin \mathfrak{p}$, then $f(x_1, x_2, 0, 0)$ is a nonzero element of the maximal ideal of $k[x_1, x_2]_{(x_1, x_2)}$, so its $\bar v$-value is positive, and $f \in \mathfrak{m}_v$. So $\mathfrak{m}_v \cap A = \mathfrak{m}$, and $v$ is centered at $s$. The value group of $\bar v$ is $\mathbb{Z} + \mathbb{Z}\sqrt{2}$, of rank 2, and its residue field is $k$. The value group of $v$ is an extension of $wK$ by $\bar v L^\times$, so $\operatorname{rr}(v) = 4$, $v$ has rank 2, and $\kappa_v = k$. The coarsenings of $v$ are $v$, $w$ and the trivial valuation. The center of $w$ is $\mathfrak{p} \ne \mathfrak{m}$, so $v_1 = w$, (C) fails, and $w$ is the finest coarsening not centered at $s$.

Part 4. The point $y_w$ lies over $\mathfrak{p}$, so $R_w = A_{\mathfrak{p}}$ when $Y \to X_s$ is an isomorphism over $X_s^*$. Then $d = 2 = \operatorname{rr}(w)$, and $t = 0$ because $\kappa_w = L = \kappa(\mathfrak{p})$. Suppose that $s_1, s_2$ is a regular system of parameters of $A_{\mathfrak{p}}$ whose values form a $\mathbb{Z}$-basis of $wK$. The ideal $\mathfrak{p} A_{\mathfrak{p}}$ is generated by $u$ and $z$, with values 2 and 3, so every element of $\mathfrak{p} A_{\mathfrak{p}}$ has value at least 2. Write $u = c_1 s_1 + c_2 s_2$ with $c_i \in A_{\mathfrak{p}}$. Then $2 = w(u) \ge \min(w(s_1), w(s_2)) \ge 2$, so $w(s_l) = 2$ for some $l$. But $2 = 2 \cdot 1$ with $1 = w(z_1) \in wK$, and an element of a $\mathbb{Z}$-basis of a free abelian group is not of the form $n \beta$ with $n \ge 2$: write $\beta$ in the basis and compare the coefficients of the basis element. This is a contradiction. So (H$_w$) fails.

Part 5. With $I = \mathfrak{m}$ we have $Z = \{s\}$ near $s$, so by (H1) every input is an isomorphism over $X_s^*$, and part 4 applies. By Proposition 12.47.13, part 3, with $t = 0$, a local ring of KK form at the center of $v$ would give (H$_w$).

Part 6. $X_s$ is an input for $I = \mathfrak{m}$. The scheme $\operatorname{Bl}_{\mathfrak{m}} X_s$ is regular, $\mathfrak{m}$ is invertible on it, and the blowup is projective, birational and an isomorphism over $X_s^*$. So it is a repair, and it is good at the center of $v$. By part 5 this center does not have KK form. $\square$

The ring $R''$ comes from the resolution of the cusp $z^2 = u^3$ in the plane $\operatorname{Spec} L[u, z]$. Blow up the origin and take the chart with coordinates $(u, z_1)$. Blow up the origin again and take the chart with coordinates $(z_1, u_2)$, $u_2 = u / z_1$. Blow up a third time and take the chart with coordinates $(z_1, u_3)$, $u_3 = u_2 / z_1$. There the total transform of the cusp is $z_1^6 u_3^2 (1 - u_3)$, the last exceptional curve is $z_1 = 0$, and the strict transform is $u_3 = 1$ (Exercise 1). So $R''$ is the local ring of the point where the strict transform meets the last exceptional curve, and $w$ gives weight 1 to the exceptional curve and the irrational weight $\gamma$ to the strict transform. On $\operatorname{Bl}_{\mathfrak{m}} X_s$, the center of $v$ is the origin of the chart of $x_1$, with regular parameters $x_1$, $x_2/x_1$, $x_3/x_1$, $x_4/x_1$ and $w$-values $0$, $0$, $2$, $3$ (Exercise 6). The values 2 and 3 do not generate $wK$, as Proposition 12.47.13 predicts.

**Example 12.47.17 (two more valuations of rank 2).** Let $k$ be algebraically closed, let $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$, $L = k(x_1, x_2)$ and $\mathfrak{p} = (x_3, x_4) A$, and assume that $Z \cap X_s = \{s\}$, for example $I = \mathfrak{m}$. Then $R_w = A_{\mathfrak{p}}$ for every input in the two cases below, as in Example 12.38.23.

1. Let $v$ be the monomial valuation with values $(0, 1)$, $(0, \sqrt{2})$, $(1, 0)$, $(\sqrt{5}, 0)$ at $x_1, \dots, x_4$, in $\mathbb{R}^2$ with the lexicographic order. Then $w$ is the monomial valuation with weights $(0, 0, 1, \sqrt{5})$, $\mathfrak{p}_w = \mathfrak{p}$, and $x_3$, $x_4$ show that (H$_w$) holds. So $\mathrm{LU}^{\rm rel}(v, Y)$ holds for every input $Y$, toric or not, with a center of KK form.
2. Let $v$ be the valuation of Example 12.38.23. Then $w = \operatorname{ord}_{\mathfrak{p}}$, $\operatorname{rr}(w) = 1$, $d = 2$ and $t = 1$. Take $S = A$, which is the local ring of the center of $v$ on $X_s$, and $T' = (x_1, \dots, x_4)$. Then $S' = \{3, 4\}$ and $B_{S'} = L[x_3, x_4]_{(x_3, x_4)} = A_{\mathfrak{p}} = R_w$, and $w$ on $B_{S'}$ is monomial with the weights $1, 1$. So Proposition 12.47.13 gives no obstruction to KK form here.

Lean: none.

Status: part 1 is proved here, given Theorem 12.18.66. Part 2 is proved here.

*Proof.* Part 1. The four values are linearly independent over $\mathbb{Z}$ and generate a group $\Gamma$ of rank 4, so $v$ is an Abhyankar valuation of rank 2 with residue field $k$, centered at $s$. The convex subgroup of $\Gamma$ of rank 1 is $\Gamma \cap (\{0\} \times \mathbb{R})$, so $\pi$ is the first coordinate. For a polynomial $f$, $w(f) = \pi(v(f))$ is the least first coordinate of the values of its monomials (Exercise 3), so $w$ is monomial with weights $(0, 0, 1, \sqrt{5})$. A polynomial has positive $w$-value if and only if each of its monomials contains $x_3$ or $x_4$. So $\mathfrak{p}_w = \mathfrak{p}$, and (C) fails. The regular parameters $x_3$, $x_4$ of $A_{\mathfrak{p}}$ have the values $1$ and $\sqrt{5}$, which form a basis of $wK = \mathbb{Z} + \mathbb{Z}\sqrt{5}$, and $d = 2 = \operatorname{rr}(w)$. So (H$_w$) holds, and Theorem 12.47.10, part 2, applies to every input.

Part 2. Example 12.38.23 shows that the values of $x_1, \dots, x_4$ form a basis of $\Gamma$ and that $w = \operatorname{ord}_{\mathfrak{p}}$, with $w(x_3) = w(x_4) = 1$ and $w(x_1) = w(x_2) = 0$. So $\operatorname{rr}(w) = 1$, and $t = d - \operatorname{rr}(w) = 1$ by Remark 12.38.25. The remaining claims are direct. $\square$

In part 2 the toric inputs have a repair (Proposition 12.38.26), and an input $Y$ for which $Y_1$ is regular at the center of $v$ needs nothing more than Lemma 12.47.6. The inputs that are not toric and for which $Y_1$ is singular at the center of $v$ are open. They belong to Problem 12.47.18, part 1. This is the first case in which a new idea, and not a new obstruction, is needed.

### What remains open

**Problem 12.47.18 (the fixed coarsening).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Let $v$ be an Abhyankar valuation centered at $s$ that fails (C), let $Y$ be an input, and assume that $Y_1$ (Lemma 12.47.6) is singular at $c_{Y_1}(v)$. Prove $\mathrm{LU}^{\rm rel}(v, Y)$ in each of these cases.

1. $v$ has rank 2, $d \ge 2$, and (H$_w$) fails. This contains every case with $t \ge 1$, because (H$_w$) needs $d = \operatorname{rr}(w)$. It also contains the inputs of Example 12.47.16 that are singular at the center of $v$. Remark 12.62.12 states this part precisely, and Proposition 12.62.13 splits it into five cases by the numbers $(d, \operatorname{rr}(w), t)$.
2. $v$ has rank 3 or 4, $d = 1$, $\operatorname{ht}\mathfrak{p}_w \ge 2$, the layer index $\ell$ of Definition 12.57.9 is at least 3, and the hypothesis of Theorem 12.47.11 fails. This is Problem 12.57.19. Theorem 12.57.6 settles the case $\operatorname{ht}\mathfrak{p}_w = 1$, and Theorem 12.57.13 settles the case $\ell = 2$. Problem 12.38.30, part 1, omits this case. Corollary 12.61.6, part 1, solves this part, given Theorem 12.61.5.
3. $v$ has rank 3 or 4, $d \ge 2$, the hypothesis of Theorem 12.61.5 fails ((H$_w$) when $e = 1$, (H$^+_w$) when $e \ge 2$) and the hypothesis of Theorem 12.47.11 also fails. Here $e$ is the index with $w = v_e$, where $v_i$ is the coarsening of $v$ of rank $i$ (Section 12.61, Conventions). An earlier version of this part asked only that the hypothesis of Theorem 12.47.11 fails. Theorem 12.61.5 solves the other cases of that version.

Lean: none.

Status: part 1 is open; part 2 is solved, given Theorem 12.61.5 (Corollary 12.61.6, part 1); part 3, in the form above, is open.

We say why the problem is hard, in the terms of this section.

- The ring $R_w$ is fixed. Every admissible modification keeps $\mathcal{O}_{M, c_M(v)} \subseteq R_w$ and keeps $R_w$ as its localization at the prime of $w$ (Lemma 12.47.4). So the coarsening $w$ can never be improved at its center.
- In positive characteristic, the only known method for Abhyankar valuations of rank 2 whose coarsening is not centered at the point is that of Theorem 12.18.66, through Propositions 12.18.58 and 12.18.63. It builds a center of KK form. By Proposition 12.47.13 this forces $R_w$ to be essentially étale over some $B_{S'}$ with $w$ monomial, and this is (H$_w$) when $t = 0$. So when $t = 0$ and (H$_w$) fails, the method cannot work, and a solution must give a regular center of $v$ on which $v$ is not monomial in any regular system of parameters. Example 12.47.16, part 6, shows that such centers exist.
- When $t \ge 1$, Corollary 12.47.15 permits KK form with $|S'| = d > \operatorname{rr}(w)$. The étale lifting criterion of Proposition 12.18.63 is stated in a setting where the $\eta$-values of $T_S$ form a $\mathbb{Z}$-basis of $\eta K$, that is, $|S| = r_1$. Its extension to $|S| = r_1 + t$ is the natural next step.
- On $\bar M$, part 1 is the open case of Problem 12.18.49 (b1), with $x_\eta$ regular and (H$_\eta$) false. The results that solve it given [CJS20] give only $\mathrm{LU}^{\rm reg}$ and may change $\bar M$ at the center of $\eta$ (Remark 12.47.12, item 2).
- In parts 2 and 3 the residue valuation of $\kappa_\eta$ has rank at least 2, and the proofs of Theorems 12.18.61 and 12.18.66 stop for the reasons of Remark 12.18.104. In part 2 the method of Section 12.57 passes through $\mathrm{PLU}$ at a model, and Proposition 12.57.15 shows that this fails when $\ell \ge 3$. Section 12.61 avoids both obstacles. It repairs the layers $v_{e+1}, \dots, v_h$ one at a time by Theorems 12.18.61, 12.18.66 and 12.18.102, each on a projective model, and it uses no $\mathrm{PLU}$. What remains in part 3 is the first layer, at the fixed ring $R_w$ (Remark 12.61.8).

**Conjecture 12.47.19 (étale (H$_w$) suffices).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Let $v$ be an Abhyankar valuation of rank 2 centered at $s$ that fails (C), let $Y$ be an input, and assume that $t \ge 1$. Assume:

- (H$^{\rm et}_w$) there are a projective birational $g \colon M \to Y$, with $M$ normal and integral and $g$ an isomorphism over $Y^*$, and a system of parameters $T_1, \dots, T_4$ of $\mathcal{O}_{M, c_M(v)}$ whose values form a $\mathbb{Z}$-basis of $\Gamma$, such that $R_w$ is essentially étale over $B_{S'}$, where $S' = \{i : w(T_i) > 0\}$ and $B_{S'}$ is formed with the $T_i$.

Then $\mathrm{LU}^{\rm rel}(v, Y)$ holds, with a center of KK form.

Lean: none.

Status: open.

By Proposition 12.47.13, (H$^{\rm et}_w$) is necessary for a center of KK form: the regular parameters of such a center are a system of parameters. As in Step 3 of the proof of Proposition 12.47.13, $B_{S'} \subseteq R_w$ always holds. With (H$^{\rm et}_w$) in place of (H$_\eta$), Step 2 of the proof of Theorem 12.18.66 is already done, and what remains is a form of Proposition 12.18.63 for $|S'| > r_1$. We have not checked it. In Example 12.47.17, part 2, (H$^{\rm et}_w$) holds for $Y = X_s$ with $M = X_s$ and $T = x$.

### Exercises

1. Check the identities $u = z_1^2 u_3$, $z = z_1^3 u_3$ and $z^2 - u^3 = z_1^6 u_3^2 (1 - u_3)$ of Example 12.47.16, and check the three blowups of the cusp described after it. Hint: in the second chart the strict transform is $z_1 - u_2 = 0$, and in the third it is $1 - u_3 = 0$.
2. Let $G$ be a free abelian group with a basis $\beta_1, \dots, \beta_r$. Show that $\beta_1 \notin nG$ for $n \ge 2$. Deduce that in Example 12.47.16 no element of value 2 is part of a regular system of parameters whose values form a basis of $wK$. Hint: compare the coefficients of $\beta_1$.
3. Let $H$ be a convex subgroup of an ordered abelian group $\Gamma$, and let $\pi \colon \Gamma \to \Gamma / H$ be the quotient map. Show that $\pi$ preserves the order, and that $\pi(\min(\gamma_1, \dots, \gamma_n)) = \min(\pi(\gamma_1), \dots, \pi(\gamma_n))$. Hint: if $\gamma \le \delta$ and $\pi(\gamma) > \pi(\delta)$, then $\delta - \gamma$ is positive and lies below an element of $H$.
4. In Example 12.47.17, part 1, show that $\mathfrak{p}_w = (x_3, x_4)$ and that $x_3$, $x_4$ satisfy (H$_w$) on $A_{\mathfrak{p}}$. Show also that $v$ satisfies (C) if the values of $x_1$ and $x_2$ are changed to $(1, 1)$ and $(1, \sqrt{2})$. Hint: Lemma 12.38.15, part 1.
5. In Example 12.47.17, part 2, show that $A_{\mathfrak{p}} = B_{S'}$ for $T' = x$ and $S' = \{3, 4\}$, and check the conclusions of Proposition 12.47.13 and Corollary 12.47.15, part 2, directly.
6. In Example 12.47.16 with $I = \mathfrak{m}$, show that the center of $v$ on $\operatorname{Bl}_{\mathfrak{m}} X_s$ is the origin of the chart of $x_1$, and compute the $w$-values of $x_1$, $x_2/x_1$, $x_3/x_1$, $x_4/x_1$. Deduce directly that their $v$-values do not form a basis of $\Gamma$. Hint: $v(x_1)$ and $v(x_2)$ lie in $H_w$, and $v(x_3)$, $v(x_4)$ do not.
7. Let $v$ be an Abhyankar valuation of rank 2 that fails (C), with $d = 1$. Show that $t = 0$, $\operatorname{rr}(w) = 1$ and $\kappa(y_w) = \kappa_w$. Hint: $R_w = \mathcal{O}_w$ by Proposition 12.38.22, part 5.

### What this section does not prove

This section does not prove $\mathrm{LU}^{\rm rel}(v, Y)$ for every Abhyankar valuation that fails (C). In rank 2 it proves it when $d = 1$ or (H$_w$) holds, given Theorems 12.18.61 and 12.18.66. In ranks 3 and 4 it proves it only under the hypothesis of Theorem 12.47.11, given Theorem 12.18.102. Section 12.57 adds the cases with $d = 1$ and either $\operatorname{ht}\mathfrak{p}_w = 1$ or $\ell = 2$. Section 12.61 adds, over an algebraically closed field, every case with $d = 1$, and the cases with $d \ge 2$ under (H$_w$) when $e = 1$ or (H$^+_w$) when $e \ge 2$ (Theorem 12.61.5). Problem 12.47.18, parts 1 and 3, are open, and so is Conjecture 12.47.19. Example 12.47.16 shows only that a center of KK form does not exist. It does not show that $\mathrm{LU}^{\rm rel}(v, Y)$ fails for any input, and for the inputs that are singular at the center of $v$ the question is open. The section does not treat the patching step (Problem 12.38.30, part 3) or the valuations that are not Abhyankar (Problem 12.38.30, part 2). Theorems 12.18.61, 12.18.66 and 12.18.102 each have one internal referee and no outside reader.

### Status

- Lemmas 12.47.1, 12.47.2, 12.47.4, 12.47.6 and 12.47.9, Remarks 12.47.3 and 12.47.5, Propositions 12.47.7 and 12.47.13, Corollary 12.47.15 and Example 12.47.16 are proved here. Remark 12.47.8, item 1, uses Theorem 12.18.43.
- Theorem 12.47.10, part 1, is proved here. Theorem 12.47.10, part 2, Corollary 12.47.14, (2) implies (1), and Example 12.47.17, part 1, are proved here, given Theorem 12.18.66, and for $d = 1$ given Theorem 12.18.61. Theorem 12.47.11 is proved here, given Theorem 12.18.102. These theorems use [KK05] through Lemma 12.18.54, and they do not use [CJS20]. The KK form in Theorem 12.47.10 is read off the proofs of Theorems 12.18.61 and 12.18.66.
- Problem 12.47.18, parts 1 and 3, and Conjecture 12.47.19 are open. Section 12.57 reduces Problem 12.47.18, part 2, to the cases of Problem 12.57.19, and Corollary 12.61.6, part 1, solves part 2, given Theorem 12.61.5. Part 3 now asks only for the cases that neither Theorem 12.61.5 nor Theorem 12.47.11 reaches. Problem 12.38.30 stays open. Its part 1 is now proved in rank 2 when (H$_w$) holds, and the class $d = 1$ of Problem 12.46.13, part 4, is proved in rank 2 over an algebraically closed field.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections. (1) The note said that no modification creates (C) "or any relative form of it". A relative form survives (Remark 12.47.5). What fails is every form of (C) that acts on $R_w$ (Lemma 12.47.4). (2) The note cited [Har, Chapter II, Theorem 7.17] for an input over $X_s$, which is not a variety. We use Corollary 12.32.14, which holds over a Noetherian affine base, and we spread out by hand (Proposition 12.47.7). (3) The statement of Theorem 12.18.66 gives only $\mathrm{LU}^{\rm iso}$. The KK form in Theorem 12.47.10 is read off its proof, through Proposition 12.18.58, and we say so. (4) Lemma 12.47.1, part 2, is a case of Proposition 12.38.22, part 2, and we say so. The monomial hypothesis on the $x_i$ moved from Lemma 12.47.2 to Remark 12.47.3, the only place that uses it. (5) The note proved part 2 of Proposition 12.47.13 by localizing an essentially étale map. We prove it from the dimension inequality and the module of differentials, so that every step is in [Mat] or Volume 1. In Example 12.47.16 we show that (H$_w$) fails by the primitivity of basis elements, and not through Lemma 12.18.65, part 1. (6) The note required that $\eta'$ is not centered at $s$ in Theorem 12.47.11. Theorem 12.18.102 needs only that the center of $\eta'$ on the model is not the center of $v$, and we state the theorem in that form.

### Notes and references

The obstruction of Proposition 12.38.22 says that the local ring of the coarsening $w$ is fixed. This section adds that a center of the form of Theorem 12.38.16 forces this fixed ring to be étale over a localized polynomial ring on which $w$ is monomial. When $t = 0$ this is exactly the hypothesis (H$_\eta$) of Theorem 12.18.66, so the method of Section 12.18 reaches as far as this form permits. The reduction to a projective model is standard. The cusp example uses the resolution of the plane cusp by three point blowups. The results are results of this project, not in a journal. A referee of this project checked them.

- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley (1969). Used: Proposition 3.11 (primes and local rings of a localization) and Proposition 5.12 (integral closure commutes with localization), in Proposition 12.47.7.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Not used in a proof. Cited through Theorems 12.18.72 and 12.18.90 in Remark 12.47.12.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer (1977). Used: Chapter I, Theorem 3.9A, Chapter II, Theorem 4.7, Exercise 3.20, Exercise 4.9 and Proposition 7.16, in Lemmas 12.47.4 and 12.47.6 and Proposition 12.47.7.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used through Lemma 12.18.54 in Theorems 12.18.61, 12.18.66 and 12.18.102, and so in Theorems 12.47.10 and 12.47.11.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press (1986). Used: Theorems 14.2, 14.3, 15.5, 15.6 and 23.1, and Section 25, in Propositions 12.47.7 and 12.47.13.
- [Stacks] The Stacks Project Authors, The Stacks Project, https://stacks.math.columbia.edu. Used: Tag 0805 (blowing up commutes with flat base change), in Proposition 12.47.7.
