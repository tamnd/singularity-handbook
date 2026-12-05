---
title: "Defect steps over the fields of the chain"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Defect steps over the fields of the chain

Proposition 9.6.7 reduces T5-HR for the separable part $L_s$ of a field $L$ to a chain of defect steps $N_2(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = L_s(y)$ over the tame base $K' = h(k(y))$. Sections 9.40 to 9.43 classify the defect steps over $N_2$. If $n_0 > 1$, then $L_0 = N_2(y)$ is not $N_2$, and every step of the chain is a step over a field that contains $N_2(y)$. So these sections, as written, cover no step of the chain at all. If $n_0 = 1$, they cover the first step only. This section moves the classification to the fields $L_i$, and it gives an induction along the chain.

The key notion is a framed field. The field $L_i$ is *framed* if it has a generating pair over $k(y)$ that is independent over $K'$ in the sense of Definition 9.28.38. Under (Ind), the first field $L_0$ is framed by $(t_1, t_2)$ (Lemma 9.49.3). Over a framed field $L_i$ the classification of Sections 9.40 to 9.43 holds for the new data $(y; s_1, s_2)$, with the value group $\Gamma' = \frac{1}{n_0}\Gamma$ in the place of $\Gamma$ (Theorem 9.49.6). The change of the value group is necessary. Read with $\Gamma$, two statements are false over $L_0$, and one definition is not well defined (Example 9.49.8).

The induction is this. Over a framed field $L_i$, every step that is not balanced for the framing pair gives a framed field $L_{i + 1}$. One member of the pair stays, and the new member $\theta'$ lies in $\theta + L_i$ (Theorem 9.49.9). The gap lemma supplies the hypothesis (R*) of Theorem 9.28.49. As a by-product, the gap lemma gives $\mu_A = s_A = s_g$ also for $s_g = 0$, and this is a positive case of Question 9.28.43 (Remark 9.49.10). Theorems 9.49.11 and 9.49.12 state the chain theorem in a one-step form and in a tracked form. Along a framed chain the clauses (D) and (t) of the lifted descent hypothesis hold, and T5-HR for $L_s$ follows once the clause (G) holds for one member of the last pair. This is so if $t_1$ or $t_2$ is never replaced, or if $n_0 = 1$.

At a balanced step with a partner $z$, Theorem 9.49.13 decides whether the pair $(z, \theta')$ is independent. The twisted generator of Lemma 9.45.1 also works over $L_i$, but it never gives an independent pair, so it does not feed the induction (Theorem 9.49.15). If $n_0 = 1$, the last step needs only a generating pair (Proposition 9.49.16). Part F collects the results in Corollary 9.49.17, and Remark 9.49.18 states what the chain condition of the plan for cell 4 now reduces to.

The section has six parts. Part A defines the framed fields and shows that $L_0$ is framed. Part B proves the transfer principle. Part C proves the induction step at an unbalanced step. Part D proves the chain theorem. Part E treats the balanced steps with a partner and the twisted pairs. Part F states what the chain condition reduces to.

The section does not decide any balanced configuration. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.40, 9.42, 9.43 and 9.45. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$ (Definition 9.1.1). We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. The hypotheses (Ind) and (SHI) are those of Section 9.40. The notions t-element, t-coordinate and algebraic point test are those of Definition 9.26.2, and independent pairs are those of Definition 9.28.38.

The chain. Let $L$ be as in Definition 9.1.5, and let $L_s$ be the separable closure of $N_2$ in $L$ (Lemma 9.6.6). Proposition 9.6.7 gives $n_0 \ge 1$ prime to $p$, elements $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$, and the chain
$$N_2(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = L_s(y), \qquad L_{i + 1} = L_i(\theta_i), \quad \wp(\theta_i) = g_i \in L_i, \quad [L_{i + 1} : L_i] = p.$$
We put $K' = h(k(y))$ and $\Gamma' = \bigoplus_i\mathbb{Z}\nu(y_i)$. Since $\nu(y_i) = \nu(x_i)/n_0$, we have $\Gamma' = \frac{1}{n_0}\Gamma$. For $z \in L_i$ we put $E_z = h(k(y, z))$. In this section $E_z$ always means this field over $k(y)$, and not the field $h(k(x, z))$ of Section 9.43.

Frames over $k(y)$. As in the paragraph before Corollary 9.45.9, a *frame over $k(y)$* is a triple $(E', L', W)$. Here $E'$ is henselian with $h(k(y)) \subseteq E' \subseteq L'$, the field $L'$ is henselian and immediate over $E'$, and $W$ is a t-coordinate of $L'$ over $E'$. Weights, frame suprema, maximizers and polynomial representatives are defined as in Definition 9.32.1, parts 2 and 3. For a henselian field $E \subseteq L_i$ and $g \in L_i$ we write $D_E(g) = \sup_{e \in [g]_{L_i}}\operatorname{dist}(e, E)$. For a defect step $\wp(\theta) = g$ over $L_i$, the *class supremum* $s_g$ is the supremum of the values of $[g]_{L_i}$.

Definition 9.32.1, part 1, asks the base of a frame to have the value group $\Gamma$. If $n_0 > 1$, the bases of the frames over $k(y)$ inside $L_i$ have the value group $\Gamma'$ (Lemma 9.49.2), so they are not frames in that literal sense. This is one reason why the transfer below must replace $\Gamma$ by $\Gamma'$.

The lifted descent hypothesis (LD), with its clauses (G), (D) and (t), is that of Remark 9.43.19.

### Part A. Framed fields

The fields of the chain are henselian with the value group $\Gamma'$ and the residue field $k$. We first fix the words for steps and pairs over them.

**Definition 9.49.1 (defect steps over $L_i$, generating pairs and framed fields).** Let $0 \le i \le n$.

1. Let $g \in L_i$ and $\wp(\theta) = g$. The step $\wp(\theta) = g$ is a *defect step over $L_i$* if $[L_i(\theta) : L_i] = p$ and $L_i(\theta)/L_i$ is immediate.
2. A *generating pair* of $L_i$ is a pair $(s_1, s_2)$ of elements of $L_i$ with $L_i = h(k(y, s_1, s_2))$. The first members of generating pairs form the set $\mathrm{Gen}_y(L_i)$ of Definition 9.28.26, part 1.
3. The field $L_i$ is *framed by* $(s_1, s_2)$ if $(s_1, s_2)$ is a generating pair of $L_i$ and $(s_1, s_2)$ is independent over $K'$. It is *framed* if it is framed by some pair.
4. Let $L_i$ be framed by $(s_1, s_2)$. We put $B_1 = h(K'(s_1))$, $B_2 = h(K'(s_2))$ and $\delta_k = \operatorname{dist}(s_k, K')$ for $k = 1, 2$. The *standard frames* are $\mathcal{F}_1 = (B_2, L_i, s_1)$ and $\mathcal{F}_2 = (B_1, L_i, s_2)$.
5. Let $L_i$ be framed by $(s_1, s_2)$. A defect step $\wp(\theta) = g$ over $L_i$ is *balanced for* $(s_1, s_2)$ if $s_g = D_{B_1}(g) = D_{B_2}(g)$.
6. Let $\wp(\theta) = g$ be a defect step over $L_i$. An element $z \in L_i$ is a *partner* of the step if there is $\theta'$ with $\theta' - \theta \in L_i$ and $L_i(\theta) = h(k(y, \theta', z))$.

Status: a definition of this project from the research notes li, checked by the referee report on them.

This statement is not in Lean.

Part 4 overrides the notation $B_2 = h(k(x, t_2))$ of the Setting inside statements about a framed field $L_i$. We have $B_1 = h(k(y, s_1))$ and $B_2 = h(k(y, s_2))$, by Lemma 3.52.1, part 1, applied in both directions. Part 5 is the condition (Bal) of Definition 9.40.2 for the data $(y; s_1, s_2)$. Part 6 is the partner of the Setting of Section 9.43, read over $k(y)$, as in Lemma 9.28.31. The distances $\delta_1$ and $\delta_2$ are finite, because $s_1$ is a t-element over $K'$ and $s_2$ is one too (Lemma 9.28.39, part 1).

**Lemma 9.49.2 (the fields of the chain).**

1. Each $L_i$ is henselian, with the value group $\Gamma'$ and the residue field $k$, and $L_i/K'$ is immediate.
2. Let $B$ be a henselian field with $h(K_0) \subseteq B \subseteq L_i$ and the value group $\Gamma'$. Then $y_1, \dots, y_m \in B$, so $K' \subseteq B$.
3. Let $g \in L_i$ and $\wp(\theta) = g$. The step $\wp(\theta) = g$ is a defect step over $L_i$ if and only if $[g]_{L_i}$ is a defect class. In that case $s_g \le 0$, and $\operatorname{dist}(\theta, L_i) = s_g/p$, not attained.
4. The elements $(y; t_1, t_2)$ are data of Target T5. Their field $F(y) = k(y, t_1, t_2)$ has the completion $\hat F(y)$. So these data have the same algebraic closure $\tilde\Omega$ as the original data, and their field $N_2$ is $L_0$.

Status: a result of this project from the research notes li, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The field $L_i$ is finite over the henselian field $N_2$, so it is henselian. By Proposition 9.6.7, part 2, the fields $L_0 = N_2(y)$ and $L_n = L_s(y)$ have the value group $\Gamma'$ and the residue field $k$. The field $L_i$ lies between them, so $\Gamma' \subseteq \nu(L_i^\times) \subseteq \Gamma'$, and the same holds for the residue field. The field $K' \subseteq L_0$ has the value group $\Gamma'$ and the residue field $k$, because $k(y)$ has them.

(2) Take $b \in B$ with $\nu(b) = \nu(y_1)$. Then $b^{n_0}/x_1 \in B$ has the value $0$. Let $c \in k^\times$ be its residue. Then $b^{n_0}/(cx_1)$ is a $1$-unit of the henselian field $B$. Since $p \nmid n_0$, it has an $n_0$-th root in $B$ by Hensel's lemma for $1$-units, the fact (St4) of Section 4.5. So $B$ contains an $n_0$-th root of $cx_1$. Such a root is $\zeta c^{1/n_0}y_1$ for an $n_0$-th root of unity $\zeta$. The field $k$ is algebraically closed and lies in $h(K_0) \subseteq B$, so $\zeta, c^{1/n_0} \in B$. Hence $y_1 \in B$. The same argument gives each $y_i$. So $k(y) \subseteq B$, and $K' \subseteq B$ because $B$ is henselian (Lemma 3.52.1, part 1).

(3) By part 4, Lemmas 9.28.1 and 9.28.2 hold for the data $(y; t_1, t_2)$, over each henselian field $B \supseteq k(y)$ with the value group $\Gamma'$ and the residue field $k$. Take $B = L_i$, which is allowed by part 1. Lemma 9.28.2 gives the equivalence, the distance $s_g/p$ and the fact that it is not attained. Lemma 9.28.1, part 3, gives $s_g \le 0$.

(4) This is Proposition 9.6.7, part 2. The field $F(y)$ is finite over $F$, so its completion is $\hat F(y)$, and the algebraic closures agree. $\square$

So the chain is a chain of defect steps in the sense of part 1 of Definition 9.49.1: the proof of Proposition 9.6.7, part 1, shows that each step is immediate. Part 2 says that a frame over $k(y)$ inside $L_i$ is the same as a frame whose base contains $h(K_0)$ and has the value group $\Gamma'$.

The next lemma starts the induction. It shows that the hypothesis (Ind) at the level of $x$ passes to the level of $y$.

**Lemma 9.49.3 ((Ind) passes to the level of $y$).** Assume (Ind). Then $(t_1, t_2)$ is independent over $K'$, with $\operatorname{dist}(t_1, K') = \lambda_1$ and $\operatorname{dist}(t_2, h(k(y, t_1))) = \lambda_2$. So $L_0 = N_2(y)$ is framed by $(t_1, t_2)$.

Status: a result of this project from the research notes li, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By (Ind), $t_1$ is a t-element over $h(K_0)$ with the distance $\lambda_1$. The field $K' = h(K_0)(y)$ is algebraic over $h(K_0)$. By Proposition 9.26.5, part 2, $t_1$ is a t-element over $K'$ with the distance $\lambda_1$.

By (Ind), $t_2$ is a t-element over $N_1$ with the distance $\lambda_2$. The field $N_1(y) = h(k(y, t_1)) = h(K'(t_1))$ (Proposition 9.6.7, part 2) is algebraic over $N_1$. By Proposition 9.26.5, part 2, $t_2$ is a t-element over $h(K'(t_1))$ with the distance $\lambda_2$.

The condition (H). From $h(K_0) \subseteq K' \subseteq N_1(y)$ we get
$$\lambda_2 = \operatorname{dist}(t_2, h(K_0)) \le \operatorname{dist}(t_2, K') \le \operatorname{dist}(t_2, N_1(y)) = \lambda_2.$$
The first equality is (H) for the pair over $h(K_0)$, together with $\operatorname{dist}(t_2, N_1) = \lambda_2$. So $\operatorname{dist}(t_2, K') = \operatorname{dist}(t_2, h(K'(t_1)))$, and $(t_1, t_2)$ is independent over $K'$. Finally $L_0 = h(k(y, t_1, t_2))$ by Proposition 9.6.7, part 2. $\square$

Corollary 9.28.50 assumes that $(t_1, t_2)$ is independent over $K'$, and Theorem 9.28.41, part 1, proves this for the data of Theorem 9.28.23. Lemma 9.49.3 shows that the assumption follows from (Ind) in general. The proof is the argument of Theorem 9.28.41, part 1, in general form.

### Part B. The transfer principle

Every result of Sections 9.40 to 9.43 is stated for the data $(x; t_1, t_2)$ and the field $N_2$. A framed field $L_i$ carries new data $(y; s_1, s_2)$, and these data satisfy (Ind). For the results that assume Setting H we also need a Hahn field. The next theorem builds one.

Let $H' = k((y^{\Gamma'}))$ be the Hahn field of Section 3.54 built on the monomials $y^\gamma$ with $\gamma \in \Gamma'$. For a subfield $E$ of $H'$ we write $h_{H'}(E)$ for the henselization of $E$ inside $H'$.

**Theorem 9.49.4 (a Hahn model of a framed field).** Let $L_i$ be framed by $(s_1, s_2)$. There are $s_1^*, s_2^* \in H'$ and an isomorphism of valued fields
$$\psi : L_i \to L_i^* = h_{H'}(k(y, s_1^*, s_2^*))$$
with the following properties.

1. $\psi$ is the identity on $k(y)$, where $y_i \in H'$ is the monomial $y_i$.
2. $\psi(s_1) = s_1^*$ and $\psi(s_2) = s_2^*$.
3. $\psi$ extends to an isomorphism of valued fields between algebraic closures.
4. The data $(y; s_1^*, s_2^*)$ satisfy (SHI), read with $H'$ in the place of $H$.

Status: a result of this project from the research notes li, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Step 1: the base. The values $\nu(y_i)$ are linearly independent over $\mathbb{Q}$. So distinct monomials $y^e$ have distinct values, and $\nu(\sum_e a_ey^e) = \min\{\nu(y^e) : a_e \ne 0\}$. Hence the map $y_i \mapsto y_i \in H'$ is a valued embedding of $k(y)$. The field $H'$ is henselian. By the uniqueness of the henselization, fact (a) of Section 3.45, the embedding extends to a valued embedding $\varphi_0$ of $K' = h(k(y))$.

Step 2: a sequence for $s_1$. The element $s_1$ is a t-element over $K'$. So $\delta_1 = \operatorname{dist}(s_1, K')$ is finite, and it is not attained, because the algebraic point test with $\alpha \in K'$ gives $\nu(s_1 - \alpha) < \delta_1$. Take $c_n \in K'$ with $\nu(s_1 - c_n)$ strictly increasing to $\delta_1$. By Lemma 9.26.3, part 1, $(c_n)$ is a pseudo Cauchy sequence of transcendental type over $K'$ with the limit $s_1$. The sequence $(\varphi_0(c_n))$ has the same properties over $\varphi_0(K')$, because transcendental type is defined by the values of polynomials over the base.

Step 3: a limit in $H'$. Lemma 3.54.2, part 1, is stated for $H$, but its proof uses only the well ordering of supports, so it holds for every Hahn field. It gives a limit $s_1^* \in H'$ of $(\varphi_0(c_n))$.

Step 4: the first isomorphism. Lemma 3.54.2, part 2, gives a valued isomorphism $K'(s_1) \to \varphi_0(K')(s_1^*)$ over $\varphi_0$ with $s_1 \mapsto s_1^*$. Here the two extension fields are $\tilde\Omega$ and $H'$. Both are henselian: $\tilde\Omega$ is algebraically closed, and $H'$ is a Hahn field. So Lemma 3.54.2, part 3, extends the isomorphism to $\varphi_1 : B_1 \to h_{H'}(k(y, s_1^*))$.

Step 5: the second isomorphism. By the independence, $s_2$ is a t-element over $B_1$. Steps 2 to 4 with $s_2$ and the base $B_1$ give $s_2^* \in H'$ and a valued isomorphism $\varphi_2 : h(B_1(s_2)) \to h_{H'}(\varphi_1(B_1)(s_2^*))$. The source is $L_i$ and the target is $L_i^*$. Put $\psi = \varphi_2$. This proves parts 1 and 2.

Step 6: algebraic closures. The isomorphism $\psi$ extends to an isomorphism of algebraic closures. Every such extension respects the valuations, because a henselian valuation has exactly one extension to an algebraic closure. This is part 3.

Step 7: (SHI). Being a t-element, distances and the condition (H) are defined from the valuation, the field operations over the base, and the algebraic point test. The test can be read in any algebraically closed field of rank one (the comment after Definition 9.26.2). So $(s_1^*, s_2^*)$ is independent over $\varphi_0(K')$, and $L_i^*/k(y)$ is immediate. For Setting H, read with $(y, \Gamma', H')$: the elements $s_k^*$ lie in $H'$; every field between $k(y)$ and $H'$ has the value group $\Gamma'$ and the residue field $k$; and $H'$ is complete, so the completion of $k(y, s_1^*, s_2^*)$ lies in $H'$. This is part 4. $\square$

**Remark 9.49.5 (the model and the given embedding).**

1. In Setting H, $H(y) = H'$. Each exponent in $\Gamma'$ is $c + \gamma$ with $c$ in a finite set of representatives of $\Gamma'/\Gamma$ and $\gamma \in \Gamma$, and a well ordered support splits into finitely many well ordered parts. So $H' = \sum_cy^cH$, and $[H' : H] = n_0^m$. Hence $L_0 = N_2(y) \subseteq H'$.
2. The given embedding $L_i \subseteq H'$, when it exists, extends to $L_{i + 1} = L_i(\theta)$ if and only if $\theta \in H'$, that is, $g \in \wp(H')$. The field $H'$ is maximal, so it has no proper immediate extension. Since $k$ is algebraically closed, $H'(\theta)/H'$ is ramified if $g \notin \wp(H')$. Whether $g \in \wp(H')$ holds in general is open.
3. So (SHI) passes through a framed step only up to isomorphism. The limits $s_k^*$ are not unique, because each element close enough to a limit is also a limit. So the Hahn model is not unique. Statements about Hahn supports, such as Lemma 9.42.12 and Corollary 9.42.13, hold for the model only, and not for an arbitrary embedding.

Status: a remark of this project from the research notes li, checked by the referee report on them.

This statement is not in Lean.

The transfer principle has four tiers. They differ in what a result needs: only a frame, arbitrary data of T5, (Ind), or (SHI).

**Theorem 9.49.6 (the transfer principle).** In each tier below, the results hold with $\Gamma'$ in the place of $\Gamma$ and $k(y)$ in the place of $K_0$.

1. (Tier (a), frames.) Let $0 \le i \le n$. Every result stated for arbitrary data of T5 and an arbitrary frame (Definition 9.32.1), or for an arbitrary henselian base as in Lemma 9.28.1, holds for the frames $(B, L_i, W)$ over $k(y)$. By Lemma 9.49.2, part 2, these are the frames with a base $B \supseteq h(K_0)$ with the value group $\Gamma'$. This tier includes Lemma 9.26.10, Lemmas 9.28.1 and 9.28.2, Lemma 9.32.2, Proposition 9.32.3, Theorem 9.32.19, Theorems 9.35.3 and 9.35.4, Lemma 9.38.1, Lemmas 9.40.1 and 9.40.5, Theorem 9.40.8, Proposition 9.42.1, Theorem 9.42.4 and Proposition 9.43.4. It also includes Lemma 9.43.1 and Proposition 9.43.8 with the partner of Definition 9.49.1, part 6, and Lemma 9.43.13 with $\mathrm{Gen}_y(L_i)$ in the place of $\mathrm{Gen}(N_2)$.
2. (Tier (b), generating pairs.) Let $(s_1, s_2)$ be a generating pair of $L_i$. Then $(y; s_1, s_2)$ are data of T5, with $k(y)$ in the place of $K_0$, $\Gamma'$ in the place of $\Gamma$, $B_1 = h(k(y, s_1))$ in the place of $N_1$, $h(k(y, s_2))$ in the place of $B_2$, $L_i$ in the place of $N_2$, $\operatorname{dist}(s_1, K')$ in the place of $\lambda_1$ and $\operatorname{dist}(s_2, B_1)$ in the place of $\lambda_2$. Every result stated for arbitrary data of T5, under hypotheses that the new data satisfy, holds for the defect steps over $L_i$. Examples are Theorem 9.28.27, Proposition 9.6.10 when the distance it needs is finite, and Theorem 9.45.14.
3. (Tier (c), (Ind).) If $L_i$ is framed by $(s_1, s_2)$, the new data satisfy (Ind). So every result of Sections 9.40 to 9.43 that assumes (Ind) holds over $L_i$, with the standard frames $\mathcal{F}_1$ and $\mathcal{F}_2$.
4. (Tier (d), (SHI).) If $L_i$ is framed, every result of Sections 9.40 to 9.43 that assumes (SHI) holds over $L_i$, for each conclusion that is invariant under valued isomorphisms over $k(y)$. Such conclusions are statements about classes, values, distances, frame suprema, t-elements and t-coordinates, frames, partners, the cases $(\alpha)$ and $(\beta)$, the cases of Theorem 9.35.4, the nine term family with coefficients in $K'$, and the configurations (M), (D), (D-aa) and (D-33). This tier includes Propositions 9.38.2 and 9.38.3 for the standard frames of $L_i$.

Status: a result of this project from the research notes li, checked by the referee report on them. We use the repair of the report: the notes put Propositions 9.38.2 and 9.38.3 in tier (a), and the report moved them to tier (d), because both are stated in Setting H for standard frames.

This statement is not in Lean.

*Proof.* (1) The definition of a frame and the hypotheses of the listed results do not mention $t_1$ or $t_2$. They ask only for data of T5 with the fields $K_0$ and $\tilde\Omega$ and the group $\Gamma$ that they use. By Lemma 9.49.2, part 4, $(y; t_1, t_2)$ are such data, with the same $\tilde\Omega$, the field $k(y)$ and the group $\Gamma'$. Lemma 9.43.1, Propositions 9.43.4 and 9.43.8 and Lemma 9.43.13 mention $N_2$. Their proofs use $N_2$ only as the field $L$ of a frame, and as a henselian field that contains $K_0$ with the value group $\Gamma$ and the residue field $k$. Lemma 9.43.1 uses Lemma 9.32.2, part 3, in the frame $(E_z, N_2, W)$, and the definition of a partner. Proposition 9.43.4 uses Lemmas 9.28.1 and 9.28.2 over $N_2$ and over the base. Proposition 9.43.8 uses Lemma 9.43.1, Proposition 9.32.3 and Proposition 9.42.1. Lemma 9.43.13 uses the transcendence degree $2$ and the separability of henselizations. By Lemma 9.49.2, part 1, $L_i$ is such a field over $k(y)$. The field $L_i$ is algebraic over $k(y, t_1, t_2)$, so it has the transcendence degree $2$ over $k(y)$.

(2) We check Definition 9.1.1 for $(y; s_1, s_2)$. The field $k(y, s_1, s_2)$ lies in $L_i$ and carries the restricted valuation of rank one, trivial on $k$. The values $\nu(y_i) = \nu(x_i)/n_0$ are linearly independent over $\mathbb{Q}$. The field $L_i = h(k(y, s_1, s_2))$ has the transcendence degree $2$ over $k(y)$, so $s_1$ is transcendental over $k(y)$, and $s_2$ is transcendental over $k(y, s_1)$. The fields $k(y, s_1)$ and $k(y, s_1, s_2)$ lie between $k(y)$ and $L_i$. By Lemma 9.49.2, part 1, they have the value group $\Gamma'$ and the residue field $k$, so the extensions are immediate.

The handbook forms the henselizations of the new data inside the completion of $k(y, s_1, s_2)$. The field $L_i$ is the henselization of $k(y, s_1, s_2)$ inside $L_i$. Both are henselizations of the same valued field. So there is exactly one valued isomorphism between them over $k(y, s_1, s_2)$, by fact (a) of Section 3.45, and it extends to algebraic closures as a valued isomorphism. Every statement of Sections 9.28 and 9.40 to 9.45 is about elements algebraic over the field $N_2$ of the data, about the valuation on them, and about the type through the algebraic point test, which can be read in any algebraically closed field of rank one (the comment after Definition 9.26.2). So the statements for the new data are the statements over $L_i$.

(3) By definition, (Ind) for the new data says that $(s_1, s_2)$ is independent over $h(k(y)) = K'$ and that $L_i/k(y)$ is immediate. The first holds because $L_i$ is framed by $(s_1, s_2)$, and the second holds by Lemma 9.49.2, part 1. Apply part 2.

(4) Apply the result to the data $(y; s_1^*, s_2^*)$ of Theorem 9.49.4 and the step $\wp(\psi(\theta)) = \psi(g)$ over $L_i^*$, where $\psi$ also denotes an extension to algebraic closures. Then carry the conclusion back by $\psi^{-1}$. The listed conclusions are defined from the field operations, the valuation and $k(y)$, so $\psi^{-1}$ keeps them. The hypotheses carry over in the same way. Examples are the condition that the class meets $V_1$ and $V_2$ (Lemma 9.36.2, part 3), the condition that it contains an element of the nine term family, and the configurations. For Propositions 9.38.2 and 9.38.3, the standard frames of $L_i$ go to the standard frames of $L_i^*$, and the conclusions (equal value sets, the normalized split) are of the listed kind. $\square$

The tiers are not equally strong. Tiers (a) and (b) hold over every $L_i$. Tiers (c) and (d) need a framed field. If $L_i$ is not framed, the hypothesis (Ind) of the results of tiers (c) and (d) fails for every generating pair. Then their transfer is open, not false.

**Remark 9.49.7 (the transfer, result by result).** The table lists the main results of Sections 9.40 to 9.43, their tier, and their status over a framed field $L_i$, over a field $L_i$ that is not framed, and in the reading with $\Gamma$ in the place of $\Gamma'$.

| Result | Kind | Framed $L_i$ | $L_i$ not framed | Read with $\Gamma$ |
|---|---|---|---|---|
| Theorem 9.40.3, the gap lemma | (Ind) | holds, tier (c); sharpened by Theorem 9.49.9, part 3 | open; if only (H) fails, Theorem 9.45.14 holds at the loss $\Delta$, tier (b) | $\Gamma$ enters only through Lemma 9.28.1; holds |
| Theorem 9.40.8 | frame | holds, tier (a) | holds, tier (a) | no $\Gamma$ in the statement |
| Proposition 9.42.1, parts 1 and 2 | frame | holds, tier (a) | holds, tier (a) | no $\Gamma$ in the statement |
| Proposition 9.42.1, part 3 | frame | holds with $\Gamma'$ | holds with $\Gamma'$ | false (Example 9.49.8) |
| Lemma 9.40.5 | frame | holds with $\Gamma'$ | holds with $\Gamma'$ | false (Example 9.49.8) |
| Definition 9.43.2, the coset $\mathcal{C}(E)$ | frame | well defined in $\mathbb{R}/\Gamma'$ | well defined in $\mathbb{R}/\Gamma'$ | not well defined in $\mathbb{R}/\Gamma$ (Example 9.49.8) |
| Corollary 9.42.2 | (Ind) and (Bal) | holds, tier (c), with the cosets $\delta_k + \Gamma'$ | the frame part holds as Proposition 9.43.8; the rest is open | not claimed |
| Theorem 9.42.4 | frame | holds, tier (a), with $\lambda = -\delta \in \frac1p\Gamma' \setminus \Gamma'$ | holds, tier (a) | not claimed |
| Propositions 9.42.7 and 9.42.8, Corollary 9.43.5 | (SHI) | hold, tier (d), with $\Gamma'$ | open: no standard frames | not claimed |
| Lemma 9.43.1, Propositions 9.43.4 and 9.43.8 | frame and immediacy | hold, tier (a), with $r \in \Gamma' \setminus p\Gamma'$ in Proposition 9.43.4 | hold, tier (a), for every frame over $k(y)$ | not claimed |
| Proposition 9.43.7 | independent pair | holds, tier (c), for every independent generating pair, with $s_g - d_w \in \Gamma'$ | empty: no such pair exists | not claimed |
| Lemma 9.43.13 | transcendence degree | holds with $\mathrm{Gen}_y(L_i)$ | holds | not claimed |
| Proposition 9.6.10, Proposition 9.42.6, Theorem 9.40.9 to Corollary 9.40.14, Corollary 9.43.9, Propositions 9.43.14 and 9.43.15 | data, (Ind) or (SHI) | hold, tiers (b) to (d) | Proposition 9.6.10 holds by tier (b) when the distance it needs is finite; the rest is open | Corollary 9.43.9, part 4, is unchanged, since $\mathbb{Q}\Gamma' = \mathbb{Q}\Gamma$ |
| Lemma 9.42.12, Corollary 9.42.13 | Setting H and an embedding | hold for the Hahn model of Theorem 9.49.4 only | open | not claimed |

Status: a remark of this project from the research notes li, checked by the referee report on them, with the repair of Theorem 9.49.6 on Propositions 9.38.2 and 9.38.3.

This statement is not in Lean.

The next example shows that the value group must change. It uses only tier (a).

**Example 9.49.8 ($\Gamma$ must become $\Gamma'$).** Let $n_0 > 1$ be prime to $p$. Take data of T5 in which $t_2$ is a t-element over $N_1$, for example the data of Theorem 9.28.23.

1. By Proposition 9.26.5, part 4, $t_2$ is a t-element over $N_1(y)$ with the distance $\lambda_2$. Also $L_0 = h(N_1(y)(t_2))$, and $L_0/N_1(y)$ is immediate, because both fields have the value group $\Gamma'$ and the residue field $k$. So $(N_1(y), L_0, t_2)$ is a frame over $k(y)$, with $\lambda = \lambda_2$.
2. The value $\nu(y_1)$ is not $0$. Choose $a \in \mathbb{Z}$ with $n_0 \nmid a$ and $a\nu(y_1) > \lambda_2$, and put $m_a = y_1^{-a} \in N_1(y)$. Then $W' = m_at_2$ is a t-coordinate of $L_0$ over $N_1(y)$. Indeed $\operatorname{dist}(W', N_1(y)) = \nu(m_a) + \lambda_2$, because $m_aN_1(y) = N_1(y)$. The algebraic point test for $W'$ follows from the test for $t_2$ with $\alpha/m_a$ in the place of $\alpha$. And $N_1(y)(W')^h = L_0$.
3. The distance $\mu' = \lambda_2 - a\nu(y_1)$ of $W'$ is negative. By Proposition 9.32.3, part 3, read over $k(y)$, $D_{N_1(y)}(W') = \mu'$. So
$$D_{N_1(y)}(W') - \lambda = \mu' - \lambda = -a\nu(y_1) = -\frac{a}{n_0}\nu(x_1).$$
This number lies in $\Gamma'$. It does not lie in $\Gamma$, because the $\nu(x_i)$ form a $\mathbb{Z}$-basis of $\Gamma$ and $n_0 \nmid a$. So Lemma 9.40.5 and Proposition 9.42.1, part 3, read with $\Gamma$, are false over $L_0$. With $\Gamma'$ they hold.
4. The elements $t_2$ and $m_at_2$ are both t-coordinates of $L_0$ over $E = N_1(y)$, and their distances differ by $\nu(m_a) \notin \Gamma$. So $\operatorname{dist}(W, E) + \Gamma$ depends on the choice of the t-coordinate $W$, and Definition 9.43.2, read in $\mathbb{R}/\Gamma$, does not define a coset. In $\mathbb{R}/\Gamma'$ it does, by Lemma 9.40.5 with $\Gamma'$.

Under the literal Definition 9.32.1, the triple $(N_1(y), L_0, t_2)$ is not a frame at all, because its base has the value group $\Gamma'$. So the example refutes the reading of Sections 9.40 to 9.43 by substitution of $(y; s_1, s_2)$ for $(x; t_1, t_2)$ with $\Gamma$ kept. It does not refute any statement of the handbook. Theorem 9.28.49 and Corollary 9.28.50 already work over $K'$ with $\Gamma'$. For the step statements Corollary 9.42.2, Proposition 9.43.7, part 3, Corollary 9.43.9 and Proposition 9.43.14 read with $\Gamma$ we claim no counterexample. They are proved with $\Gamma'$. The scaling by $m_a$ changes the partner question, so it does not decide them.

Status: an example of this project from the research notes li, checked by the referee report on them. The report checked the coset arithmetic of part 3 by computer for small $p$, $n_0$ and $a$. No argument rests on that check.

This statement is not in Lean.

### Part C. An unbalanced step keeps a framing

Over a framed field the gap lemma holds by tier (c). It gives a partner at every step that is not balanced. We now show that it gives more: a new independent pair.

**Theorem 9.49.9 (an unbalanced step keeps a framing).** Let $L_i$ be framed by $(s_1, s_2)$, and let $\wp(\theta) = g$ be a defect step over $L_i$ with the class supremum $s_g$. Put $L_{i + 1} = L_i(\theta)$.

1. If $s_g < D_{B_1}(g)$, there is $\theta'$ with $\theta' - \theta \in L_i$ such that $L_{i + 1} = h(k(y, \theta', s_2))$, $(\theta', s_2)$ is independent over $K'$, $L_{i + 1}/K'$ is immediate, and $\operatorname{dist}(\theta', B_2) = \operatorname{dist}(\theta', K') = s_g/p$. So $L_{i + 1}$ is framed by $(\theta', s_2)$.
2. If $s_g < D_{B_2}(g)$, there is $\theta''$ with $\theta'' - \theta \in L_i$ such that $L_{i + 1}$ is framed by $(s_1, \theta'')$, and $\operatorname{dist}(\theta'', K') = s_g/p$.
3. In part 1, let $A$ and the normalization $(c, f_1)$ be as in the proof, and let $\mu_A$ be its number. Then $\mu_A = s_A = s_g$. Moreover $D_{B_2}(g) = s_g$ if $s_g < 0$, and $D_{B_2}(g) \in \{0, \infty\}$ if $s_g = 0$.
4. If the step is not balanced for $(s_1, s_2)$, then $L_{i + 1}$ is framed, by a pair that contains $s_1$ or $s_2$.

Status: a result of this project from the research notes li, checked by the referee report on them. We use the remark of the report: Step D cites only Proposition 9.32.3, part 3.

This statement is not in Lean.

*Proof.* (1) Step A: the element $A + Y$. This is Steps 1 and 2 of the proof of Theorem 9.40.3, part 2, for the data $(y; s_1, s_2)$ (Theorem 9.49.6, part 3). Since $D_{B_1}(g) > s_g$, some $e \in [g]_{L_i}$ has $\operatorname{dist}(e, B_1) > s_g$. So there is $b \in B_1$ with $\nu(e - b) > s_g$; if $e \in B_1$, take $b = e$. Write $e = g - \wp(c_1)$ with $c_1 \in L_i$, and put $\theta_1 = \theta - c_1$, $A = b$ and $Y = e - b$. Then
$$\wp(\theta_1) = A + Y, \qquad A \in B_1, \qquad \nu(Y) > s_g.$$
For $a \in [A]_{L_i}$, the element $a + Y$ lies in $[g]_{L_i}$, so $\nu(a + Y) < s_g < \nu(Y)$ and $\nu(a) = \nu(a + Y)$. So $a \mapsto a + Y$ is a bijection of $[A]_{L_i}$ onto $[g]_{L_i}$ that keeps the values. Hence the values of $[A]_{L_i}$ lie in $p\Gamma'$, are finite, and have the supremum $s_g$, not attained (Lemma 9.49.2, part 3, and Lemma 9.28.1, part 3). The class $[A]_{B_1} \subseteq [A]_{L_i}$ is not trivial, since $0 \notin [A]_{L_i}$. It is not ramified, since a ramified class contains an element of value outside $p\Gamma'$. By Lemma 9.28.1, part 3, over $B_1$, it is a defect class, and its supremum $s_A$ is at most $s_g$.

Step B: the condition (R*). By Lemma 9.28.2 over $B_1$, $\wp(\zeta) = A$ is a defect step over $B_1$. Let $(c, f_1)$ be given by Proposition 4.5.12 with the base $K'$, the coordinate $s_1$ and $L = B_1$, as in Theorem 9.28.49, and put $\mu' = \nu(f_1^{[1]}(s_1)) + \delta_1$. This is the number $\mu_A$ of the normalization $(c, f_1)$ of $[A]_{B_1}$ (the paragraph before Lemma 9.28.42, over $K'$). Lemma 9.28.42, part 3, holds over $K'$ with the same proof (the paragraph after the proof of Theorem 9.28.49). So
$$\mu' \le s_A \le s_g < \nu(Y).$$
The element $e = Y$ of $[Y]_{L_i}$ has $\nu(e) > \mu'$. This is (R*).

Step C: Theorem 9.28.49. Its hypotheses hold for the step $\wp(\theta_1) = A + Y$ with $w = A$: $L_i = h(k(y, s_1, s_2))$, the pair $(s_1, s_2)$ is independent over $K'$, $L_i/K'$ is immediate, and (R*) holds. It gives $\theta'$ with $\theta' - \theta_1 \in L_i$, hence $\theta' - \theta \in L_i$, such that $L_{i + 1} = L_i(\theta_1) = h(k(y, \theta', s_2))$, $\theta'$ is a t-element over $B_2$ with $\operatorname{dist}(\theta', B_2) = \operatorname{dist}(\theta', K') = \mu'/p$, $(\theta', s_2)$ is independent over $K'$, and $L_{i + 1}/K'$ is immediate. Step D below gives $\mu' = s_g$.

Step D: $\mu' = s_g$. By Step 2 of the proof of Theorem 9.28.49, $y' = \wp(\theta')$ lies in $[g]_{L_i}$, and it is a t-coordinate of $L_i$ over $B_2$ with the distance $\mu'$. Work in the frame $\mathcal{F}_1 = (B_2, L_i, s_1)$, by tier (a). For each $e \in [g]_{L_i}$ we have $\nu(e) \le \operatorname{dist}(e, B_2)$, because $0 \in B_2$, so $D_{B_2}(g) \ge s_g$. If $\mu' < 0$, Proposition 9.32.3, part 3, gives $D_{B_2}(g) = \mu'$, so $\mu' \ge s_g$. If $\mu' \ge 0$, then $\mu' \ge 0 \ge s_g$. In both cases $\mu' \ge s_g$. With Step B, $\mu' = s_A = s_g$. So $\operatorname{dist}(\theta', K') = s_g/p$.

(3) Step D gives $\mu_A = \mu' = s_A = s_g$. If $s_g < 0$, then $\mu' < 0$, and Proposition 9.32.3, part 3, gives $D_{B_2}(g) = \mu' = s_g$. If $s_g = 0$, then $y'$ has the distance $0$ to $B_2$, so $D_{B_2}(g) \ge 0$. By Proposition 9.32.3, part 2, $D_{B_2}(g) > 0$ forces $D_{B_2}(g) = \infty$. So $D_{B_2}(g) \in \{0, \infty\}$.

(2) By Lemma 9.28.39, $(s_2, s_1)$ is independent over $K'$. Part 1 for this pair, which exchanges $B_1$ and $B_2$, gives $\theta''$ with $\theta'' - \theta \in L_i$, $L_{i + 1} = h(k(y, \theta'', s_1))$ and $(\theta'', s_1)$ independent over $K'$, with $\operatorname{dist}(\theta'', K') = s_g/p$. By Lemma 9.28.39 again, $(s_1, \theta'')$ is independent.

(4) By Theorem 9.40.3, part 1, in tier (c), $s_g \le D_{B_1}(g)$ and $s_g \le D_{B_2}(g)$. If the step is not balanced, one of the two inequalities is strict. Apply part 1 or part 2. $\square$

In part 1 the member $s_2$ stays and the member $s_1$ is replaced. Theorem 9.28.49 assumes (R*). Theorem 9.49.9 shows that (R*) holds, for the pair in use, at every step that is not balanced for that pair. So the words "and more" in Remark 9.43.19, item 6, ask for nothing new outside the balanced case.

The proof of part 3 does not use the field $L_i$ beyond the frame $\mathcal{F}_1$. So it also applies to the gap lemma itself.

**Remark 9.49.10 (the gap lemma at $s_g = 0$, and Question 9.28.43).**

1. Assume (Ind), and let $\wp(\theta) = g$ be a defect step over $N_2$ with $s_g < D_{N_1}(g)$, as in Theorem 9.40.3, part 2. Let $A$ be the element of the proof, and let $(c_0, f_1)$ be any normalization of $[A]_{N_1}$. Then $\mu_A = s_A = s_g$, also when $s_g = 0$. Moreover $D_{B_2}(g) = s_g$ if $s_g < 0$, and $D_{B_2}(g) \in \{0, \infty\}$ if $s_g = 0$. Theorem 9.40.3, part 4, states this only for $s_g < 0$. This is an addition to Theorem 9.40.3, part 4, not a correction.
2. So the second question of Question 9.28.43 has a positive answer for the classes $[A]_{N_1}$ that the gap lemma produces: $\mu_A = s_A$ for every normalization. The same holds over each framed field $L_i$, for the classes $[A]_{B_1}$ of Theorem 9.49.9.

Status: a remark of this project from the research notes li, checked by the referee report on them. The report proposed part 2.

This statement is not in Lean.

*Proof.* (1) The proof of Theorem 9.40.3, part 2, works for every normalization. It gives $F(t_1) \in [g]_{N_2}$, a t-coordinate of $N_2$ over $B_2$ with the distance $\mu_A$, and $\mu_A \le s_A \le s_g$. Now repeat Step D and part 3 of the proof of Theorem 9.49.9 in the frame $\mathcal{F}_1 = (B_2, N_2, t_1)$, with $F(t_1)$ in the place of $y'$. If $\mu_A < 0$, Proposition 9.32.3, part 3, gives $D_{B_2}(g) = \mu_A$, and $D_{B_2}(g) \ge s_g$ by Theorem 9.40.3, part 1. If $\mu_A \ge 0$, then $\mu_A \ge s_g$. So $\mu_A = s_A = s_g$. The claims on $D_{B_2}(g)$ follow as in part 3 of the proof of Theorem 9.49.9.

(2) Part 1, and Theorem 9.49.9, part 3, whose proof also works for every pair $(c, f_1)$ given by Proposition 4.5.12. $\square$

### Part D. The chain theorem

Theorem 9.49.9 moves a framing through one step. We first state what one step gives at the end of the chain. Then we follow a pair along the whole chain.

**Theorem 9.49.11 (one step of a framed chain).** Let $i < n$, let $L_i$ be framed by $P = (s_1, s_2)$, and assume that the step $L_{i + 1}/L_i$ satisfies one of the following:

- it is not balanced for $P$;
- it satisfies the hypotheses of Theorem 9.28.49 for $(s_1, s_2)$ or for $(s_2, s_1)$, with some Artin-Schreier generator of the step.

Then:

1. $L_{i + 1}$ is framed by a pair that consists of one member of $P$ and one new element $\theta'$, where $\theta' - \theta \in L_i$ for an Artin-Schreier generator $\theta$ of the step.

Let $i + 1 = n$, and let $(u, v)$ be the pair of part 1. Then moreover:

2. (D) and (t) of Remark 9.43.19 hold for $(s_1, s_2) = (u, v)$ and for $(s_1, s_2) = (v, u)$.
3. If (G) holds for $s_1 = u$, or for $s_1 = v$, then (LD) holds, and T5-HR holds for $L_s$. If $L$ is separable over $N_2$, then $L = L_s$, and T5-HR holds for $L$.
4. (G) holds for each member of $(u, v)$ that lies in $L_s$. If $n_0 = 1$, it holds for both members.

Status: a result of this project from the research notes li, checked by the referee report on them. We use the repair of the report: the notes stated the chain theorem with a pair at every field of the chain, and the report pointed out that this hypothesis already contains the conclusion; so the theorem is stated here for one step, and Theorem 9.49.12 states the tracked form.

This statement is not in Lean.

*Proof.* (1) If the step is not balanced for $P$, apply Theorem 9.49.9, part 4. Otherwise Theorem 9.28.49, parts 1 and 3, applies to $(s_1, s_2)$, or to $(s_2, s_1)$, which is independent by Lemma 9.28.39. It gives $\theta'$ with $\theta' - \theta \in L_i$, $L_{i + 1} = h(k(y, \theta', s_2))$ or $h(k(y, \theta', s_1))$, and an independent pair.

(2) By Definition 9.28.38 over $A = K'$, $u$ is a t-element over $K'$, so $\operatorname{dist}(u, K') < \infty$. This is (D). Also $v$ is a t-element over $h(K'(u))$, and $h(K'(u)) = h(k(y, u))$ by Lemma 3.52.1, part 1. This is (t). Lemma 9.28.39 gives the same for $(v, u)$.

(3) Here $L_s(y) = L_n = h(k(y, u, v))$, and (G), (D) and (t) hold for the chosen order. This is (LD). Remark 9.43.19, item 1, gives T5-HR for $L_s$ through Corollary 9.26.14. If $L$ is separable over $N_2$, then $L_s = L$.

(4) Let $z \in \{u, v\}$ lie in $L_s$, and let $\sigma \in \mathrm{Gal}(L_s(y)/L_s)$. Then $\sigma(z) = z$, and $\sigma(y_j) = \zeta_jy_j$ with $\zeta_j \in k$. So $\sigma(k(y, z)) = k(y, z)$, and $\sigma(h(k(y, z))) = h(k(y, z))$ by Lemma 3.52.1, part 3. This is Exercise 7 of Section 9.26 with $b = 0$, as in Remark 9.28.33. If $n_0 = 1$, then $y = x$, and the group is trivial. $\square$

For $n = 0$ there is no step, and $L_s = N_2$. Indeed $N_2(y)/N_2$ is tame and totally ramified, and $L_s/N_2$ is immediate, so $L_s(y) = N_2(y)$ forces $L_s = N_2$.

The useful form follows one pair from $L_0$ to $L_n$. Its hypothesis can be checked step by step.

**Theorem 9.49.12 (tracked chains).** Assume (Ind), and put $P_0 = (t_1, t_2)$. Let $i < n$, and assume that $P_i$ is defined and that $L_i$ is framed by $P_i$. If the step $L_{i + 1}/L_i$ is not balanced for $P_i$, or satisfies the hypotheses of Theorem 9.28.49 for $P_i$ in some order and with some Artin-Schreier generator, let $P_{i + 1}$ be the pair that Theorem 9.49.9 or Theorem 9.28.49 gives. Assume that $P_i$ is defined for every $i \le n$. Then:

1. $L_i$ is framed by $P_i$ for each $i \le n$.
2. Each pair $P_{i + 1}$ keeps one member of $P_i$ and replaces the other by an element outside $L_i$. So $t_k$ is a member of $P_n$ if and only if $t_k$ is never replaced along the chain.
3. Parts 2 to 4 of Theorem 9.49.11 hold for $(u, v) = P_n$.
4. If $t_1$ or $t_2$ is a member of $P_n$, then (LD) holds, and T5-HR holds for $L_s$. The same holds if $n_0 = 1$.

Status: a result of this project from the research notes li, checked by the referee report on them. The tracked form is the form that the report asked for.

This statement is not in Lean.

*Proof.* (1) By induction on $i$. For $i = 0$ this is Lemma 9.49.3. If $L_i$ is framed by $P_i$, Theorem 9.49.11, part 1, shows that $L_{i + 1}$ is framed by $P_{i + 1}$.

(2) By Theorem 9.49.11, part 1, the new member $\theta'$ satisfies $\theta' - \theta \in L_i$ with $\theta \notin L_i$, so $\theta' \notin L_i$. The elements $t_1$ and $t_2$ lie in $L_0 \subseteq L_i$, so neither can come back as a new member. Hence $t_k \in P_n$ if and only if $t_k \in P_i$ for every $i$.

(3) Apply Theorem 9.49.11 to the last step, with $P = P_{n - 1}$. For $n = 0$ there is nothing to prove.

(4) The elements $t_1, t_2$ lie in $N_2 \subseteq L_s$. Apply Theorem 9.49.11, parts 3 and 4. $\square$

Corollary 9.28.50 is the case in which every step satisfies (R*) for $(s_1^{(i)}, t_2)$ and $t_2$ is kept. Theorem 9.49.12 generalizes it in two ways. A step may be unbalanced instead of satisfying (R*), and either member may be replaced at each step. If both $t_1$ and $t_2$ are replaced along the chain and $n_0 > 1$, the clause (G) for the last pair is the remaining condition. Remark 9.28.33, last item, lists it as not known for mixed chains, and it stays open here.

### Part E. Balanced steps

At a balanced step the gap lemma gives nothing. A partner may still exist. The next theorem decides when the pair that a partner gives is independent.

**Theorem 9.49.13 (a balanced step with a partner).** Let $\wp(\theta) = g$ be a defect step over $L_i$ with the class supremum $s_g$. Let $z \in L_i$ be a t-element over $K'$, let $(E_z, L_i, W)$ be a frame over $k(y)$ for some $W$, and let $z$ be a partner of the step. By Lemma 9.43.1, in tier (a), $[g]_{L_i}$ contains a t-coordinate $V$ of $L_i$ over $E_z$. Let $\theta'$ satisfy $\theta' - \theta \in L_i$ and $\wp(\theta') = V$. Then $L_{i + 1} = h(k(y, z, \theta'))$, and the following are equivalent:

- (i) $(z, \theta')$ is independent over $K'$, so that $L_{i + 1}$ is framed by $(z, \theta')$;
- (ii) $\operatorname{dist}(V, E_z) = s_g$ and $\operatorname{dist}(\theta', K') = s_g/p$.

If $D_{E_z}(g) < \infty$, then $\operatorname{dist}(V, E_z) = D_{E_z}(g)$ by Proposition 9.42.1, part 1. So the first condition of (ii) does not depend on $V$, and it reads $D_{E_z}(g) = s_g$. It holds for $z = s_k$ at every step that is balanced for a framing pair $(s_1, s_2)$, since then $E_z = B_k$ and $D_{B_k}(g) = s_g$.

Status: a result of this project from the research notes li, checked by the referee report on them. The notes assumed that $L_i$ is framed. The proof does not use this, so the statement drops it.

This statement is not in Lean.

*Proof.* The equality $L_{i + 1} = h(k(y, z, \theta'))$ is the proof of Lemma 9.43.1, in tier (a). Put $\mu = \operatorname{dist}(V, E_z)$, which is finite, because $V$ is a t-element over $E_z$. Put $\delta = \operatorname{dist}(\theta', E_z)$. Since $\theta' - \theta \in L_i$, $\operatorname{dist}(\theta', L_i) = \operatorname{dist}(\theta, L_i) = s_g/p$ by Lemma 9.49.2, part 3. From $K' \subseteq E_z \subseteq L_i$ we get
$$\operatorname{dist}(\theta', K') \le \delta \le s_g/p \le 0. \qquad (*)$$
Apply Proposition 9.26.8 with $B = E_z$, the henselian field $L_i$ in the place of $B_2$, $w = V \in L_i$ and $\theta_0 = \theta' \notin L_i$. Part 0 gives $\delta \le 0$. Part 1 gives $p\delta \le \mu$. Part 2 says that $\theta'$ is a t-element over $E_z$ if and only if $p\delta = \mu$.

Next, $\mu \ge s_g$. If $D_{E_z}(g) < \infty$, then $\mu = D_{E_z}(g)$ by Proposition 9.42.1, part 1, and $D_{E_z}(g) \ge s_g$ because $0 \in E_z$. If $D_{E_z}(g) = \infty$, then $\mu < 0$ is impossible, because Proposition 9.32.3, part 3, would give $D_{E_z}(g) = \mu$. So $\mu \ge 0 \ge s_g$.

(i) implies (ii). By Definition 9.28.38, $\theta'$ is a t-element over $h(K'(z)) = E_z$, so $p\delta = \mu$. Then $p\delta = \mu \ge s_g \ge p\delta$ by $(*)$. Hence $\mu = s_g$ and $\delta = s_g/p$. The condition (H) gives $\operatorname{dist}(\theta', K') = \delta = s_g/p$.

(ii) implies (i). By $(*)$, $\delta = s_g/p$, so $p\delta = s_g = \mu$, and $\theta'$ is a t-element over $E_z$. Also $\operatorname{dist}(\theta', K') = \delta$, which is (H), and $z$ is a t-element over $K'$. So $(z, \theta')$ is independent over $K'$. $\square$

**Remark 9.49.14 (what Theorem 9.49.13 decides).**

1. At a balanced step with a standard partner $s_k$, the framing passes through the pair $(s_k, \theta')$ if and only if condition (ii) holds for the chosen $V$, that is, if and only if $\operatorname{dist}(\theta', K') = \operatorname{dist}(\theta', L_i)$. At an unbalanced step this is automatic, by Theorem 9.49.9.
2. The first half of (ii) does not depend on $V$. The second half can depend on $V$, because $\theta'$ moves with $V$.
3. If (ii) fails for every $V$, the field $L_{i + 1}$ may still be framed by another pair. Such a pair may have a member outside $\theta + L_i$, or two new members, as in Remark 9.43.19, item 7. Theorem 9.49.13 does not exclude this. In that case, whether $L_{i + 1}$ is framed is open.
4. So Theorem 9.49.13 is the only obstruction to continuing Theorem 9.49.12 through a balanced step with a standard partner by means of the pair $(s_k, \theta')$. It is not shown to be the only obstruction to the framing of $L_{i + 1}$.

Status: a remark of this project from the research notes li, checked by the referee report on them. We use the repair of the report: the notes said that the framing passes on if and only if (ii) holds, and that (ii) is the only obstruction; the report showed that Theorem 9.49.13 decides only the pair $(z, \theta')$ for one $V$.

This statement is not in Lean.

Over an algebraically maximal $E_z$, condition (ii) of Theorem 9.49.13 reduces to $\operatorname{dist}(\theta', K') = s_g/p$ (Remark 9.59.21).

The twisted generator of Lemma 9.45.1 gives a third mechanism. Its statements in Section 9.45 are stated over $N_2$, but Lemma 9.45.1 is stated for arbitrary henselian fields, and the paragraph before Corollary 9.45.9 reads Lemma 9.45.2, part 1, and Theorem 9.45.7, parts 1 to 3, over $k(y)$. Proposition 9.45.5, case 3, and Proposition 9.45.11, part 1, are frame results, so they hold over $k(y)$ by tier (a). We now place the mechanism in the chain.

**Theorem 9.49.15 (twisted pairs over $L_i$).** Let $z \in L_i$, let $E = E_z$, and let $(E, L_i, W)$ be a frame over $k(y)$. Let $\wp(\theta) = g$ be a defect step over $L_i$ whose class contains $a_1W + uW^p$ with $a_1, u \in E$, in the unattained obstruction with the numbers $\delta$ and $\chi_E$. (By Lemma 9.45.2 a representative $a_0 + a_1W + uW^p$ with an $E$-point reduces to this case.) Let $\theta'$ with $\theta' - \theta \in L_i$ satisfy $\wp(\theta') = a_1W + uW^p$, and put $s = \theta'/W$.

1. $L_{i + 1} = h(k(y, z, s))$.
2. $D_E(g) = \chi_E < 0$, it is not attained, $s_g \le \chi_E$, and $z$ is not a partner of the step.
3. $\operatorname{dist}(s, E) = \delta$, and $s$ is not a t-element over $E$. The field $L_{i + 1}$ has no t-coordinate over $E$. So $z$ lies in no generating pair of $L_{i + 1}$ that is independent over $K'$, in either order.
4. Let $L_i$ be framed by $(s_1, s_2)$, and let $z = s_1$, so $E = B_1$. Then $D_{B_2}(g) = s_g$ and $D_{B_1}(g) = \chi_E$.
   - If $s_g < \chi_E$, then $L_{i + 1}$ is framed by $(\theta'', s_2)$ for some $\theta''$ with $\theta'' - \theta \in L_i$ (Theorem 9.49.9, part 1). The twisted pair is not needed.
   - If $s_g = \chi_E$, the step is balanced for $(s_1, s_2)$. No framing of $L_{i + 1}$ contains $s_1$. A framing that contains $s_2$ is obtained when $s_2$ is a partner and condition (ii) of Theorem 9.49.13 holds for $z = s_2$. Whether other framings exist is open.

   The case $z = s_2$, $E = B_2$, is the same with $s_1$ and $s_2$ exchanged.
5. Let $i + 1 = n$ and $n_0 > 1$. Then (LD) with $s_1 = z$ fails for every second generator. For the order $(s, z)$, the clause (D) holds, since $\operatorname{dist}(s, K') \le \operatorname{dist}(s, E) = \delta < \infty$. The clauses (t) for $z$ over $h(k(y, s))$ and (G) for $s$ are open.

Status: a result of this project from the research notes li, checked by the referee report on them. We use the repair of the report on part 4: the notes said that a framing containing $s_2$ needs the partner $s_2$ and condition (ii), and the report showed that this is only a sufficient condition, because a framing $(s_2, w)$ need not have $w \in \theta + L_i$.

This statement is not in Lean.

*Proof.* (1) The frame gives a henselian field $E \subseteq L_i$ with $L_i = E(W)^h$ and $L_i/E$ immediate, and $[L_{i + 1} : L_i] = p$. Lemma 9.45.1, part 2, gives $L_{i + 1} = E(s)^h$. The field $h(k(y, z, s))$ is henselian and contains $k(y, z)$, so it contains $E$ and $s$, hence $E(s)^h = L_{i + 1}$ (Lemma 3.52.1, part 1). The other inclusion is clear, since $L_{i + 1}$ is henselian and contains $y$, $z$ and $s$.

(2) Proposition 9.45.11, part 1, in tier (a), gives $D_E(g) = \chi_E < 0$, not attained, and $s_g \le \chi_E$. Proposition 9.45.5, case 3, in tier (a), shows that $z$ is not a partner. Its proof uses Theorem 9.32.19, part 2, Proposition 9.32.3, part 2, and Lemma 9.43.1 in the frame $(E, L_i, W)$.

(3) Theorem 9.45.7, parts 1 to 3, read over $k(y)$, gives the first two claims. Let $(z, w)$ be a generating pair of $L_{i + 1}$ that is independent over $K'$. Then $w$ is a t-element over $h(K'(z)) = E$, and $L_{i + 1} = h(E(w))$. The extension $L_{i + 1}/E$ is immediate by Lemma 9.49.2, part 1. So $w$ is a t-coordinate of $L_{i + 1}$ over $E$, a contradiction. For the order $(w, z)$, use Lemma 9.28.39.

(4) Theorem 9.40.3, part 3, in tier (c): if $s_g < D_{B_2}(g)$, the class contains a t-coordinate of $L_i$ over $B_1$, and $s_1$ is a partner by Lemma 9.43.1. This contradicts part 2. So $D_{B_2}(g) \le s_g$, and $D_{B_2}(g) = s_g$ by Theorem 9.40.3, part 1. Part 2 gives $D_{B_1}(g) = \chi_E$. If $s_g < \chi_E$, Theorem 9.49.9, part 1, applies. If $s_g = \chi_E$, the three numbers $s_g$, $D_{B_1}(g)$ and $D_{B_2}(g)$ are equal, and the step is balanced. Part 3 excludes a framing with $s_1$. If $s_2$ is a partner and condition (ii) holds, Theorem 9.49.13 with $z = s_2$ gives the framing $(s_2, \theta''')$; the standard frame $\mathcal{F}_1 = (B_2, L_i, s_1)$ is a frame over $E_{s_2} = B_2$.

(5) The first claim is Corollary 9.45.9 with $s_1 = z$, or part 3. The clause (D) holds because $K' \subseteq E$ gives $\operatorname{dist}(s, K') \le \operatorname{dist}(s, E) = \delta < \infty$ by part 3. $\square$

So the twisted pair keeps $L_{i + 1}$ henselian rational over $k(y)$ at a step where the partner $z$ fails. This is the condition for asking the widened question at the step $i + 1$ (Remark 9.45.10, item 3). But its generator $z$ never feeds the induction of Theorems 9.49.9 to 9.49.13. For $E = B_1$ or $E = B_2$, the twisted pair is needed only when $s_g = \chi_E$. For a base $E_z$ that is not a standard base, part 4 says nothing.

Over an algebraically maximal $E_z$ the hypothesis of Theorem 9.49.15 never holds (Remark 9.59.21).

### Part F. What the chain condition reduces to

If $n_0 = 1$, the descent from $L_s(y)$ to $L_s$ is empty, and the last step needs only a generating pair.

**Proposition 9.49.16 (the case $n_0 = 1$).** Let $n_0 = 1$. Then $y = x$, $L_0 = N_2$ and $L_n = L_s$. T5-HR for $L_s$ is the statement $\mathrm{Gen}_y(L_n) \ne \emptyset$, with no clause (G), (D) or (t). So:

1. the twisted pair of Theorem 9.49.15, part 1, at the last step gives T5-HR for $L_s$;
2. the pair of Lemma 9.28.31 at the last step gives T5-HR for $L_s$;
3. in Target statement 9.28.34, part 2, and the conditions (G) and (D) of part 1 can be dropped.

Status: a result of this project from the research notes li, checked by the referee report on them. Part 3 is from the report.

This statement is not in Lean.

*Proof.* Definition 9.1.5 for $L_s$ asks for $t'_1, t'_2 \in L_s$ with $L_s = h(k(x, t'_1, t'_2))$. With $n_0 = 1$, this is a generating pair of $L_n$. Theorem 9.49.15, part 1, gives $L_n = h(k(x, z, s))$ with $z, s \in L_n$. Lemma 9.28.31 gives $L_n = h(k(x, \theta', z))$. Proposition 9.28.32 and Corollary 9.26.14 descend from $L_s(y)$ to $L_s$, and for $n_0 = 1$ there is nothing to descend. So part 1 of Target statement 9.28.34 without (G) and (D) already gives T5-HR for $L_s$ through Lemma 9.28.31. $\square$

We collect the results for a separable field $L$. Then $L = L_s$.

**Corollary 9.49.17 (henselian rationality along a tracked chain).** Assume (Ind). Let $L$ be as in Definition 9.1.5, and let $L$ be separable over $N_2$. Put $P_0 = (t_1, t_2)$. Assume that for each $i < n$ the field $L_i$ is framed by $P_i$, and that the step $L_{i + 1}/L_i$ is of one of the following kinds:

- it is not balanced for $P_i$, and $P_{i + 1}$ is the pair of Theorem 9.49.9;
- it satisfies (R*) for $P_i$ in some order, and $P_{i + 1}$ is the pair of Theorem 9.28.49;
- it is balanced for $P_i$, a member $s_k$ of $P_i$ is a partner, condition (ii) of Theorem 9.49.13 holds for $z = s_k$ and for some t-coordinate $V$ of $L_i$ over $B_k$ in the class, and $P_{i + 1} = (s_k, \theta')$.

If (G) holds for one member of $P_n$, then T5-HR holds for $L$. This is so if $t_1$ or $t_2$ is a member of $P_n$, or if $n_0 = 1$.

Status: a result of this project from the research notes li, checked by the referee report on them. We use the repairs of the report: the tracked form, "for some t-coordinate $V$" in the third kind, and the conclusion "T5-HR holds for $L$" in the place of a claim for every separable $L$.

This statement is not in Lean.

*Proof.* Each kind of step gives a pair $P_{i + 1}$ that frames $L_{i + 1}$: Theorem 9.49.9, part 4, Theorem 9.28.49, parts 1 and 3, and Theorem 9.49.13 with $z = s_k$, whose frame over $E_{s_k} = B_k$ is a standard frame. Each pair keeps one member of $P_i$ and has one new member outside $L_i$. So parts 1 and 2 of Theorem 9.49.12 hold with the same proof. Theorem 9.49.11, parts 2 to 4, applied to the last step, gives the conclusion, since $L = L_s$. $\square$

Now we can say what the chain condition of the plan for cell 4 reduces to. We call the data *SA4-good* if T5-HR holds for every field $L$ as in Definition 9.1.5 that is separable over $N_2$. This is one of the two inputs of the plan for cell 4 with $\tau = 2$. The other input is the henselian rationality of $N_2$ itself, in the form $N_2 = h(k(x, t'_1, t'_2))$ with $t'_2$ of transcendental type over $h(k(x, t'_1))$, which Setting H needs. Through Proposition 9.6.7, SA4-good for $L$ splits into two conditions on the chain of $L$. The *step condition* asks that $[g_i]_{L_i}$ meets $\mathrm{Gen}_y(L_i)$ at each step, as in Lemma 9.28.31. The *descent condition* asks for (G), (D) and (t) at the last step, as in Target statement 9.28.34, parts 1 and 2.

**Remark 9.49.18 (what SA4-good reduces to).** Let $L$ be as in Definition 9.1.5 and separable over $N_2$, so $L = L_s$, with the chain $L_0 = N_2(y) \subseteq \dots \subseteq L_n = L(y)$. SA4-good for $L$ is T5-HR for $L$.

1. The case $n_0 = 1$. SA4-good for $L$ is exactly $\mathrm{Gen}_y(L_n) \ne \emptyset$ (Proposition 9.49.16). The descent condition is empty. The step condition is only a means to this end. A pair at the last step may come from Lemma 9.28.31, from the twisted pair of Theorem 9.49.15, part 1, or from any other construction.
2. The case $n_0 > 1$. A sufficient condition is that $L_n$ is framed by a pair $(u, v)$ and that (G) holds for $u$ or for $v$ (Theorem 9.49.11, parts 2 and 3). Then (D) and (t) are automatic, so the descent condition reduces to (G). The clause (G) is automatic if $u$ or $v$ lies in $L$. A framed field $L_n$ is sufficient for (D) and (t), but it is not necessary: (D) asks only for a finite distance of $s_1$ to $K'$, and not for the condition (H).
3. Under (Ind), $L_n$ is framed if every step of the tracked chain is of one of the three kinds of Corollary 9.49.17: not balanced for the current pair, (R*) for the current pair, or balanced with a standard partner that satisfies condition (ii) of Theorem 9.49.13 for some $V$.
4. What stays open for SA4-good, along this route:
   - (i) the balanced configurations of Section 9.43 over framed fields $L_i$, now with $\Gamma'$: (D-aa) (Question 9.43.12), (D-33) at $s_g = 0$ (Question 9.43.17), the termination of peeling (Proposition 9.42.17), the case $\rho = \chi$ (Remark 9.42.20), and the region of the table (III) with $D_B = 0$ (Remark 9.42.5);
   - (ii) condition (ii) of Theorem 9.49.13 at balanced steps with a partner, and framings of $L_{i + 1}$ that are not of the form $(z, \theta')$ (Remark 9.49.14 and Theorem 9.49.15, part 4); this includes the question of Remark 9.43.19, item 7, on pairs in which both generators are new;
   - (iii) the steps over $L_i$ after the chain has left the framed fields, where only tiers (a) and (b) of Theorem 9.49.6 apply;
   - (iv) the clause (G) for the last pair when both $t_1$ and $t_2$ were replaced and $n_0 > 1$ (Remark 9.28.33, last item);
   - (v) the other input of the plan, the henselian rationality of $N_2$ with $t'_2$ of transcendental type, which this section does not touch. So the case $\tau = 2$ of cell 4 stays open.

Status: a remark of this project from the research notes li, checked by the referee report on them. Parts 1 to 4 follow the summary of the report. We use its repairs: a framed field $L_n$ is sufficient for (D) and (t), not necessary, and item (ii) of part 4 includes the framings that are not of the form $(z, \theta')$.

This statement is not in Lean.

### What stays open

1. The balanced configurations over a framed field $L_i$, with $\Gamma'$: (D-aa), (D-33) at $s_g = 0$, peeling, the case $\rho = \chi$ and the table (III) with $D_B = 0$ (Remark 9.49.18, part 4, item (i)).
2. Whether condition (ii) of Theorem 9.49.13 holds at balanced steps with a standard partner, and whether $L_{i + 1}$ can be framed by a pair that is not of the form $(z, \theta')$ when (ii) fails for every $V$ (Remark 9.49.14).
3. Whether the given embedding of Setting H extends along a framed step, that is, whether $g \in \wp(H')$ (Remark 9.49.5, part 2).
4. The steps over a field $L_i$ that is not framed. There only tiers (a) and (b) of Theorem 9.49.6 apply.
5. The clause (G) for the last pair of a mixed chain with $n_0 > 1$.
6. For the twisted pair at the last step with $n_0 > 1$, the clauses (t) and (G) for the order $(s, z)$ (Theorem 9.49.15, part 5).
7. Whether the literal readings with $\Gamma$ of Corollary 9.42.2, Proposition 9.43.7, part 3, Corollary 9.43.9 and Proposition 9.43.14 hold over $L_i$ (Example 9.49.8).

### Exercises

1. Show that $\Gamma' = \frac{1}{n_0}\Gamma$, and that $\mathbb{Q}\Gamma' = \mathbb{Q}\Gamma$. *Hint:* $\nu(y_i) = \nu(x_i)/n_0$.
2. In Lemma 9.49.2, part 2, explain why the proof needs $k$ algebraically closed, and where it uses $p \nmid n_0$. *Hint:* the roots of unity of order $n_0$ and the element $c^{1/n_0}$ must lie in $B$; Hensel's lemma for $X^{n_0} - u$ needs a simple root of the residue polynomial.
3. Let $B$ be henselian, let $W$ be a t-element over $B$, and let $m \in B^\times$. Show that $mW$ is a t-element over $B$ with $\operatorname{dist}(mW, B) = \nu(m) + \operatorname{dist}(W, B)$. *Hint:* $\nu(mW - \alpha) = \nu(m) + \nu(W - \alpha/m)$, and $\alpha/m$ is algebraic over $B$ if $\alpha$ is.
4. In Example 9.49.8, take $p = 2$, $n_0 = 3$, $m = 1$, $\nu(x_1) = 1$ and $\lambda_2 = 1/2$. Find the smallest $a > 0$ with $3 \nmid a$ and $a\nu(y_1) > \lambda_2$, and compute $\mu'$ and $\mu' - \lambda$. *Hint:* $\nu(y_1) = 1/3$, so $a = 2$.
5. Let $(s_1, s_2)$ be independent over $K'$. Show that $h(K'(s_1)) = h(k(y, s_1))$. *Hint:* Lemma 3.52.1, part 1, in both directions.
6. In the proof of Theorem 9.49.9, part 1, show that $a \mapsto a + Y$ maps $[A]_{L_i}$ onto $[g]_{L_i}$. *Hint:* every element of $[g]_{L_i}$ is $e - \wp(c)$ with $c \in L_i$, and $e - \wp(c) = (A - \wp(c)) + Y$.
7. Show that in Theorem 9.49.12 a member of $P_n$ that lies in $L_0$ is one of $t_1$ and $t_2$. *Hint:* each new member lies outside the field over which it is added.
8. In Theorem 9.49.13, show that if $\operatorname{dist}(\theta', K') < \operatorname{dist}(\theta', L_i)$, then $(z, \theta')$ is not independent, whatever $\operatorname{dist}(V, E_z)$ is. *Hint:* use $(*)$ and the condition (H).

### What this section does not prove

1. It does not decide any balanced configuration over $N_2$ or over $L_i$.
2. It does not show that $L_{i + 1}$ is framed after a balanced step, except through condition (ii) of Theorem 9.49.13.
3. It does not prove the clause (G) for mixed chains with $n_0 > 1$.
4. It does not show that the twisted pairs help the descent. They never give an independent pair (Theorem 9.49.15, part 3).
5. It does not prove T5-HR for any new field $L$ unconditionally. Its conclusions are conditional on the kinds of the steps along the chain.
6. It does not touch the purely inseparable part $L/L_s$ of Target statement 9.28.34, part 3, or the henselian rationality of $N_2$ itself.

### The next step

The proved part is this. Under (Ind) the first field of the chain is framed (Lemma 9.49.3), and over a framed field the classification of Sections 9.40 to 9.43 holds with $\Gamma'$ (Theorem 9.49.6). A step that is not balanced keeps a framing (Theorem 9.49.9), and along a tracked chain the clauses (D) and (t) hold at the end (Theorem 9.49.12). A balanced step with a standard partner keeps the framing through the pair $(s_k, \theta')$ exactly under condition (ii) of Theorem 9.49.13.

So the chain condition is now a question about balanced steps, and about the clause (G). The first test case is a balanced step with a standard partner $s_k$. There one must compare $\operatorname{dist}(\theta', K')$ with $\operatorname{dist}(\theta', L_i) = s_g/p$. The second test case is the clause (G) for a pair in which both members are new, for $n_0 > 1$.

The rest of this paragraph states expectations, not results. We expect that the comparison of distances in the first test case can be made through the normalization of Proposition 4.5.12 over the base $E_{s_k}$, as in Step B of the proof of Theorem 9.49.9. We do not see a tool for the clause (G) beyond Lemma 9.26.15.

### Status

- Definition 9.49.1, Lemmas 9.49.2 and 9.49.3, Theorem 9.49.4, Remark 9.49.5, Theorem 9.49.6, Remark 9.49.7, Example 9.49.8, Theorem 9.49.9, Remark 9.49.10, Theorems 9.49.11, 9.49.12, 9.49.13, Remark 9.49.14, Theorem 9.49.15, Proposition 9.49.16, Corollary 9.49.17 and Remark 9.49.18 come from the research notes li. A referee report checked the notes. It found every proved result correct in substance. It found one tier attribution wrong, one induction stated in an idle form, and three readings that claimed more than the proofs give. It found no error in the statements of the handbook that the notes use.
- The section uses every repair of the report: Propositions 9.38.2 and 9.38.3 in tier (d) of Theorem 9.49.6; the chain theorem in a one-step form and a tracked form (Theorems 9.49.11 and 9.49.12), with "never replaced" read in the tracked form; the conclusion "T5-HR holds for $L$" in the place of a claim for every separable field, and a framed field $L_n$ as a sufficient condition for (D) and (t), not a necessary one; the reading of Theorem 9.49.13 for one pair and one $V$ (Remark 9.49.14); "is obtained" in the place of "needs" in Theorem 9.49.15, part 4, and "for $E = B_1$ or $B_2$" for the claim that the twisted pair is needed only at $s_g = \chi_E$; and the positive case of Question 9.28.43 (Remark 9.49.10). Step D of Theorem 9.49.9 cites Proposition 9.32.3, part 3, as the report suggested. Proposition 9.49.16, part 3, is from the report.
- The section also uses the wording that the notes proposed for Remark 9.43.19, item 6, and the report accepted. That remark now says that the excluded partners include the pairs that the two mechanisms produce from the standard pair $(t_1, t_2)$.
- Left out: the list of the notes on which hypotheses survive one step, which the report found too strong as written; the update of the plan of the project that the notes proposed; and the remarks of the notes on the plan itself, beyond the definitions in Part F.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is a transfer: a framed field of the chain carries new data of Target T5 with the value group $\Gamma'$, and the classification of Sections 9.40 to 9.43 holds for these data, through a Hahn model when Setting H is needed. The second is that the gap lemma supplies the hypothesis (R*) of Theorem 9.28.49 at every unbalanced step, so independent pairs pass along the chain until the first balanced step.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences of transcendental type and their limits, through Lemma 3.54.2, in the Hahn model of Theorem 9.49.4, and the normalization of Proposition 4.5.12 in Theorem 9.49.9.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Lemma 9.26.3, Proposition 9.26.5, Lemma 9.28.39 and Lemma 9.32.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base, through Lemmas 9.28.1 and 9.28.2, and the uniqueness of the henselization.
