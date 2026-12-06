---
title: The isomorphism clause and a new case of K2
nodes: [SG000000BQ, SG000000C1, SG000000C5, SG000000C9, SG000000CC]
sources: [Har, Liu, Mat, CLS, Hir64, CP08, CP09, CP19, AKMW02, Wlo03, AT19, Oda88, Mor96, AMR99, Mat00, Mat00a, Eck01, Kar03, DSK11, Mac21, Cut04]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The isomorphism clause and a new case of K2

Problem 12.20.20, item 5, asks whether $\mathrm{Fund}_4$ gives $\mathrm{K2}^\natural$. Recall the chain. Under K1, Construction 12.7.11 produces a pair $(V_2, V_3)$ for each triple $(V_0, V_1, N)$. The kernel K2 asks that some choice in Steps 2 and 3 gives the condition (A$^{\rm w}$). The weaker statement $\mathrm{K2}^\natural$ asks that some choice gives (A$^\natural_\exists$) for some open set $\tilde U_2$ (Remark 12.20.127, part 3). Under K1 we have $\mathrm{K2} \Rightarrow \mathrm{K2}^\natural \Rightarrow \mathrm{Fund}_4$. Item 5 asks whether the last arrow can be reversed.

This section does not answer item 5. It does three things.

First, it uses the special shape of the pairs of Construction 12.7.11. The morphism $\alpha \colon V_2 \to V_1$ is an isomorphism over an open subset of $U_1 = \mathrm{Reg}\, V_1$, and we call the complement $Z_\alpha$. It depends only on the choice in Step 2 (Proposition 12.23.3). Because Step 3 applies the full K1, with its isomorphism clause, both the bad set $B$ and the part of the fundamental locus over $U_1$ lie over $Z_\alpha$ (Lemma 12.23.5). This gives a new case of K2: if no connected component of $Z_\alpha$ meets $\alpha(B)$ and has a closure that meets $\alpha(L)$, then (A$^{\rm w}$) holds for every output of Step 3 (Theorem 12.23.6). Example 12.8.14 shows the configuration that the theorem excludes (Proposition 12.23.8).

Second, it isolates what $\mathrm{Fund}_4$ fails to give. A $\mathrm{Fund}_4$ model of the pair $(V_2, V_3)$ is already regular where $\mathrm{K2}^\natural$ asks for regularity. One condition is missing: an isomorphism clause near the points of $W$ over $B$ (Proposition 12.23.12 and Corollary 12.23.13). So item 5 is implied by this clause. We do not know that it is equivalent to it. Being a $\mathrm{Fund}_4$ model does not force any isomorphism clause (Proposition 12.23.18).

Third, it collects the cases where item 5 is known. A projective resolution of the join $\Gamma$ of Step 1 that is an isomorphism over $\mathrm{Reg}\, \Gamma$ gives K2 with no use of K1, if we allow any extension of the ideal in Step 2 (Proposition 12.23.20). This proves K2 for every toric triple (Proposition 12.23.25). The section ends with what stays open (Problem 12.23.28).

### Conventions

We keep the notation of Construction 12.7.11 and Definition 3.67.1. The field $k$ is algebraically closed, and $(V_0, V_1, N)$ is a triple as in Definition 12.6.1, with function field $K$ and $U_i = \mathrm{Reg}\, V_i$. For an admissible pair $(V_2, V_3)$ we write $\pi \colon V_2 \to V_0$, $\alpha \colon V_2 \to V_1$, $\beta \colon V_3 \to V_1$, $U_2 = \mathrm{Reg}\, V_2$, $A = \alpha^{-1}(U_1)$, $W = \beta^{-1}(U_1)$, $\gamma_A \colon W \to A$ (Proposition 12.20.1, part 1), $B = A \setminus U_2$, $\Phi$ for the fundamental locus of $V_2 \dashrightarrow V_3$, and $L$ for the set of Step 4. By Lemma 3.67.2, $L = \alpha^{-1}(\mathrm{Sing}\, V_1) \cap \pi^{-1}(U_0)$. Definition 12.23.2, Proposition 12.23.3 and Lemmas 12.23.4 and 12.23.5 hold over any field $k$, with $\mathrm{K1}(k)$ of Definition 12.13.15, part 2, in place of K1: their proofs use the field only through K1 and through [Har, Chapter II, Theorem 7.17], which Corollary 12.32.14 replaces (Section 12.42).

A *Construction pair* is a pair $(V_2, V_3)$ that Construction 12.7.11 produces with some choices in Steps 2 and 3. Each output of K1 in that construction is an output of $\mathrm{Princ}_4^{\rm w}$ in the sense of Definition 12.7.10, part 1, so it carries the isomorphism clause. Construction pairs exist under K1, and a statement that asserts their existence is conditional on K1. A statement about a given Construction pair does not use K1 again.

The text of Step 3 calls the set $\alpha^{-1}(U_1)$ by the letter $Z$. We call it $A$, as in Step 4, and we keep the letter $Z$ for the closed set $Z_\alpha$ of Proposition 12.23.3. The letter $\Gamma$ denotes the join of Step 1. Sections 12.8 and 12.20 call the curve $V(\sigma_0)$ of Example 12.8.14 by the letter $\Gamma$. We call it $C_0$.

### The pairs of Construction 12.7.11 in explicit form

**Lemma 12.23.1 (the model of Step 2).** Let $V_2$ be the model of Step 2 of Construction 12.7.11, with the ideals $I$ of Step 1 and $J'$ of Step 2.

1. $V_2$ is the normalization of $\mathrm{Bl}_{J' I} V_0$.
2. $\pi^{-1}(U_0) \cong W_0$, and it is regular.
3. The closure of $B$ in $V_2$ lies in $\pi^{-1}(\mathrm{Sing}\, V_0)$.

Lean: none.

Status: proved here.

*Proof.* (1) We first show that a product of two nonzero ideals on an integral scheme is invertible only if both factors are. Locally, let $R$ be a local domain and let $\mathfrak{a}, \mathfrak{b}$ be ideals with $\mathfrak{a} \mathfrak{b} = (f)$ and $f \ne 0$. Then $\mathfrak{a} \cdot (f^{-1} \mathfrak{b}) = R$, so $\mathfrak{a}$ is an invertible fractional ideal, and an invertible ideal of a local domain is principal [Mat, Theorem 11.3]. The same holds for $\mathfrak{b}$.

Put $Y = \mathrm{Bl}_{J' I} V_0$ and $Y' = \mathrm{Bl}_{I \mathcal{O}_{X_1}} X_1$. On $Y$ the ideal $J' I \mathcal{O}_Y$ is invertible, so $J' \mathcal{O}_Y$ and $I \mathcal{O}_Y$ are invertible. By the universal property of the blowup [Har, Chapter II, Proposition 7.14], $Y \to V_0$ factors through $X_1 = \mathrm{Bl}_{J'} V_0$, and then through $Y'$. On $Y'$ the ideal $J' \mathcal{O}_{Y'}$ is invertible, as the pullback of the invertible ideal $J' \mathcal{O}_{X_1}$, and $I \mathcal{O}_{Y'}$ is invertible. So $J' I \mathcal{O}_{Y'}$ is invertible, and $Y' \to V_0$ factors through $Y$. Both composites are birational morphisms over $V_0$ that are the identity on a dense open set, so they are the identity (Lemma 12.2.11). So $Y \cong Y'$ over $V_0$, and $V_2$ is the normalization of $Y$.

(2) This is in the text of Step 2.

(3) A point of $B$ is a singular point of $V_2$. By part 2 it does not lie in $\pi^{-1}(U_0)$. So $B$ lies in the closed set $\pi^{-1}(\mathrm{Sing}\, V_0)$, and so does its closure. $\square$

Step 2 uses the extension $J' = J^\sharp$ of Lemma 12.7.7, part 1. The text of Step 2 states two properties of its output: $\pi^{-1}(U_0) \cong W_0$ is regular, and $I \mathcal{O}_{V_2}$ is invertible. The proof of Theorem 12.7.13 uses only these properties of Step 2, and the proof of Theorem 12.19.4, part 1, says that Steps 5 and 6 use only properties 1 to 4 of Definition 3.67.1, the condition (A$^{\rm w}$) and K1. Any coherent extension of $J$ has the two properties, by the proof above. This leads to a wider convention.

**Definition 12.23.2 (Step 2 in the wide sense).** A *choice in Step 2 in the wide sense* is a choice of an output $W_0 = \mathrm{Bl}_J U_0$ of K1 for $I|_{U_0}$ and of any coherent ideal $J'$ on $V_0$ with $J'|_{U_0} = J$. The models $X_1$ and $V_2$ are then defined as in Step 2. A *Construction pair in the wide sense* is a pair that Steps 2 and 3 produce from such a choice. *K2 in the wide sense* asks that some Construction pair in the wide sense satisfies (A$^{\rm w}$), and $\mathrm{K2}^\natural$ in the wide sense asks the same for (A$^\natural_\exists$) and some $\tilde U_2$.

Lean: none.

Status: definition.

A Construction pair in the wide sense is an admissible pair. Property 1 of Definition 3.67.1 is clear. Property 2 holds because $L \subseteq \pi^{-1}(U_0) \cong W_0$, which is regular. Properties 3 and 4 come from Step 3, which does not change. So Theorem 12.7.13 (through Theorem 12.19.4, part 1) and Theorem 12.20.115 apply to these pairs, and K2 in the wide sense gives $\mathrm{Fund}_4$ under K1, just as K2 does. Lemma 12.23.1 holds in the wide sense with the same proof. We use the wide sense only in Proposition 12.23.20, in Route 1 of Proposition 12.23.25, part 3, and in Problem 12.23.28, part 2. Every other result of this section is stated for one fixed pair, and it holds for Construction pairs in both senses, because its proof uses only the two properties of Step 2 above.

**Proposition 12.23.3 (the non-isomorphism locus of $\alpha$).** Let $V_2$ come from a choice in Step 2, and let $\mathcal{K}$ be an ideal of Step 3, so that $V_2 \cong \mathrm{Bl}_{\mathcal{K}} V_1$. Write $\mathcal{K}|_{U_1} = \mathcal{O}(-D) \mathcal{K}'$ as in Lemma 12.7.9, and put $Z_\alpha = V(\mathcal{K}') \subseteq U_1$. Let $O_\alpha$ be the union of the open sets $O \subseteq U_1$ over which $\alpha$ is an isomorphism. Then $\alpha$ is an isomorphism over $O_\alpha$, and
$$Z_\alpha = U_1 \setminus O_\alpha.$$
So $Z_\alpha$ is closed in $U_1$, and it depends only on $\alpha$, that is, only on the choice in Step 2, and not on the choice of $\mathcal{K}$.

Lean: none.

Status: proved here.

*Proof.* Being an isomorphism over an open set is local on the target, so $\alpha$ is an isomorphism over $O_\alpha$. On $U_1 \setminus Z_\alpha$ the ideal $\mathcal{K} = \mathcal{O}(-D)$ is invertible (Lemma 12.7.9). On an affine open set $\operatorname{Spec} R$ where $\mathcal{K} = (f)$ with $f$ a nonzerodivisor, the blowup is $\operatorname{Proj} R[fT] \cong \operatorname{Proj} R[T] = \operatorname{Spec} R$. So $\alpha$ is an isomorphism over $U_1 \setminus Z_\alpha$, and $U_1 \setminus Z_\alpha \subseteq O_\alpha$.

Conversely, let $\alpha$ be an isomorphism over an open set $O \subseteq U_1$. The ideal $\mathcal{K} \mathcal{O}_{V_2}$ is invertible, and under the isomorphism $\alpha^{-1}(O) \cong O$ it corresponds to $\mathcal{K}|_O$. So $\mathcal{K}$ is invertible at each point $x \in O$, and Lemma 12.7.9 gives $\mathcal{K}'_x = \mathcal{O}_{U_1, x}$, that is, $x \notin Z_\alpha$. So $O_\alpha \cap Z_\alpha = \emptyset$. $\square$

**Lemma 12.23.4 (the outputs of Step 3).** Let $V_2$ come from a choice in Step 2, and put $A^\circ = \alpha^{-1}(U_1 \setminus Z_\alpha)$. Let $W_1$ be a regular scheme with a projective birational morphism $\sigma \colon W_1 \to U_1$. Then $\sigma$ is a valid output of Step 3, that is, an output of K1 for $\mathcal{K}|_{U_1}$, if and only if both of these hold:

1. $\sigma = \alpha \circ \tau$ for a morphism $\tau \colon W_1 \to A$;
2. $\tau$ is an isomorphism over $A^\circ$.

In that case $V_3$ is the normalization of $\mathrm{Bl}_{H^\sharp} V_1$ for a coherent ideal $H$ with $W_1 \cong \mathrm{Bl}_H U_1$, which exists by Corollary 12.32.14 or [Liu, Theorem 8.1.24].

Lean: none.

Status: proved here.

*Proof.* By Definition 12.7.10, part 1, an output of K1 for $\mathcal{K}|_{U_1}$ is a regular $W_1$ with a projective birational $\sigma$ such that $\mathcal{K} \mathcal{O}_{W_1}$ is invertible and $\sigma$ is an isomorphism over $U_1 \setminus Z_\alpha$. The first two properties are hypotheses. The ideal $\mathcal{K} \mathcal{O}_{W_1}$ is invertible if and only if $\sigma$ factors through $A = \mathrm{Bl}_{\mathcal{K}|_{U_1}} U_1$ [Har, Chapter II, Proposition 7.14], and the factorization $\tau$ is unique because $A \to U_1$ is separated. By Proposition 12.23.3, $\alpha$ maps $A^\circ$ isomorphically onto $U_1 \setminus Z_\alpha$. Over this set $\sigma = \alpha|_{A^\circ} \circ \tau$, so $\sigma$ is an isomorphism over $U_1 \setminus Z_\alpha$ if and only if $\tau$ is an isomorphism over $A^\circ$. The last sentence is the text of Step 3. $\square$

**Lemma 12.23.5 (where $B$ and $\Phi \cap A$ lie).** Let $(V_2, V_3)$ be a Construction pair.

1. $A^\circ \subseteq U_2$. So $B \subseteq \alpha^{-1}(Z_\alpha)$.
2. $\Phi \cap A^\circ = \emptyset$. So $\Phi \cap A \subseteq \alpha^{-1}(Z_\alpha)$.
3. $B \subseteq \pi^{-1}(\mathrm{Sing}\, V_0) \cap \alpha^{-1}(Z_\alpha)$, and the closure of $B$ does not meet $L$.
4. $\alpha(L)$ is the set of the centers $c_{V_1}(\nu)$ of the $\nu \in N$ for which $c_{V_1}(\nu)$ is singular. So it depends only on the triple, and not on the choices in Steps 2 and 3.

Lean: none.

Status: proved here.

*Proof.* (1) The set $A^\circ$ is open in $V_2$, and it is isomorphic to the open subset $U_1 \setminus Z_\alpha$ of the regular scheme $U_1$. So it is regular, and $A^\circ \subseteq U_2$. Then $B = A \setminus U_2 \subseteq A \setminus A^\circ = \alpha^{-1}(Z_\alpha)$.

(2) By Step 3, $W \cong W_1$ and $\gamma_A = \tau$. By Lemma 12.23.4, $\gamma_A$ is an isomorphism over the open set $A^\circ$. So by Proposition 12.20.1, part 2, no point of $A^\circ$ lies in $\Phi$.

(3) The first claim combines part 1 with Lemma 12.23.1, part 3. The second is Proposition 12.20.2, part 3.

(4) A morphism of models maps the center of a valuation to its center, so $\alpha(c_{V_2}(\nu)) = c_{V_1}(\nu)$. By definition $L$ is the set of the $c_{V_2}(\nu)$ with $\nu \in N$ and $c_{V_1}(\nu) \in \mathrm{Sing}\, V_1$. $\square$

### A configuration criterion for K2

**Theorem 12.23.6 (the configuration criterion).** Let $V_2$ come from a choice in Step 2. Suppose that no connected component $Z^c$ of $Z_\alpha$ has both of these properties:

- $Z^c \cap \alpha(B) \ne \emptyset$;
- the closure of $Z^c$ in $V_1$ meets $\alpha(L)$.

Then every Construction pair $(V_2, V_3)$ with this $V_2$ satisfies (A$^{\rm w}$), whatever the output of Step 3. If K1 holds, such pairs exist, so K2 holds for the triple, and $\mathrm{K2}^\natural$ holds for it. The hypothesis depends only on the choice in Step 2.

Lean: none.

Status: proved here, as an implication. The existence of the pairs, and so K2 and $\mathrm{K2}^\natural$, is conditional on K1.

*Proof.* Let $(V_2, V_3)$ be a Construction pair. By Theorem 12.20.3, (A$^{\rm w}$) fails if and only if some connected component $C$ of $\Phi \cap A$ meets $B$ and has a closure that meets $L$. Suppose that $C$ is such a component.

By Lemma 12.23.5, part 2, $C \subseteq \alpha^{-1}(Z_\alpha)$, so $\alpha(C) \subseteq Z_\alpha$. The set $Z_\alpha$ is a noetherian topological space, so it has finitely many irreducible components, and so finitely many connected components, each of which is open and closed in $Z_\alpha$. The image $\alpha(C)$ is connected, so it lies in one connected component $Z^c$.

The component $C$ meets $B$, so $Z^c$ meets $\alpha(B)$. By continuity $\alpha(\overline{C}) \subseteq \overline{\alpha(C)} \subseteq \overline{Z^c}$, where the closures are in $V_2$ and in $V_1$. The closure of $C$ meets $L$, so the closure of $Z^c$ meets $\alpha(L)$. This contradicts the hypothesis. So (A$^{\rm w}$) holds.

The hypothesis does not mention $W_1$, so the argument holds for each output of Step 3. Under K1 an output exists, and K2 asks only for one choice with (A$^{\rm w}$). Under K1, (A$^{\rm w}$) for $\tilde U_2$ gives (A$^\natural_\exists$) for $\tilde U_2$ (Theorem 12.20.115, part 1), so $\mathrm{K2}^\natural$ holds (Remark 12.20.127, part 3). The set $Z_\alpha$ depends only on $\alpha$ (Proposition 12.23.3), $B$ depends only on $V_2$, and $\alpha(L)$ depends only on the triple (Lemma 12.23.5, part 4). $\square$

**Corollary 12.23.7 (cases of the criterion).** Fix a choice in Step 2, and assume K1. Then K2 and $\mathrm{K2}^\natural$ hold for the triple in each of these cases.

- (a) $V_0$ is regular. Then $B = \emptyset$.
- (b) $V_1$ is regular. Then $L = \emptyset$.
- (c) $Z_\alpha$ is finite.
- (d) The closure of $Z_\alpha$ in $V_1$ does not meet $\alpha(L)$. This holds, for example, if $Z_\alpha$ is closed in $V_1$.
- (e) $\alpha(B)$ does not meet any connected component of $Z_\alpha$ whose closure meets $\mathrm{Sing}\, V_1$.

Cases (a) and (b) are known: Remark 12.7.14, parts 2 and 3, and Proposition 12.8.20, parts 1 to 3. The new cases are (c), (d) and (e), and (c) is a case of (d).

Lean: none.

Status: proved here, as an implication. It is conditional on K1.

*Proof.* (a) Lemma 12.23.1, part 3, gives $B = \emptyset$, so no component meets $\alpha(B)$. (b) Lemma 3.67.2 gives $L = \emptyset$. (c) A point of $Z_\alpha$ is closed in $U_1$, because $Z_\alpha$ is finite and closed in $U_1$. A point that is closed in an open subset of a variety is a closed point of the variety, because the closed points of a scheme of finite type over a field are dense in each closed subset. So $Z_\alpha$ is a finite set of closed points of $V_1$. It is closed in $V_1$, and this is case (d). (d) The closure of each component lies in the closure of $Z_\alpha$. (e) We have $\alpha(L) \subseteq \mathrm{Sing}\, V_1$. In each case Theorem 12.23.6 applies. $\square$

### The example of Section 12.8

**Proposition 12.23.8 (Example 12.8.14 and the configuration).** Take the triple of Example 12.8.14, with $V_1 = \mathbb{P}(1, 1, 1, 1, 2)$, $\mathrm{Sing}\, V_1 = \{p_1\}$, the curve $V(\tau_1)$ from $p_1$ to $p_1'$ with generic point $\eta_1$, and the curve $C_0 = V(\sigma_0) \subseteq V_0$ with generic point $\eta_2$.

1. For each choice in Step 2, also in the wide sense, $\eta_1 \in Z_\alpha$. So $V(\tau_1) \setminus \{p_1\} \subseteq Z_\alpha$. Also $p_1 \in \alpha(L)$.
2. For the choice $J = \mathcal{O}$ in Step 2, so that $V_2 = V_0$, the configuration that Theorem 12.23.6 excludes occurs. The connected component of $Z_\alpha$ that contains $V(\tau_1) \setminus \{p_1\}$ contains $p_1' = \alpha(z)$ with $z \in B$, and its closure contains $p_1 \in \alpha(L)$.
3. For the choice $J = \mathcal{O}$, the toric output $W_1$ of Theorem 12.8.22, part 1, gives a Construction pair with (A$^{\rm w}$) (Remark 12.20.120, part 6). This pair needs no use of K1. So the hypothesis of Theorem 12.23.6 is sufficient for (A$^{\rm w}$) but not necessary.

Lean: none.

Status: proved here. Part 3 is Remark 12.20.120, part 6, with the remark below.

*Proof.* (1) The model $V_0$ dominates $V_1$, so the join of Step 1 is $V_0$ and $I = \mathcal{O}$. An output of K1 for the unit ideal is an isomorphism over all of $U_0$, so $W_0 \cong U_0$ for each choice, and $\pi$ is an isomorphism over $U_0$ (Lemma 12.23.1, part 2). The local ring $\mathcal{O}_{V_0, \eta_2} = S_0 = k(t)[a, b, c]_{(a, b, c)}$ is regular, so $\eta_2 \in U_0$, and $V_2$ has exactly one point $\eta_2'$ over $\eta_2$, with local ring $S_0$. It maps to $\eta_1$, and $\eta_1 \in U_1$, because $R = k(t)[x, y, z]_{(x, y, z)}$ is regular.

Suppose that $\eta_1 \notin Z_\alpha$. By Proposition 12.23.3, $\alpha$ is an isomorphism over an open neighborhood of $\eta_1$. Then the local homomorphism $R \to S_0$ that $\alpha$ gives at $\eta_2'$ is an isomorphism. By Example 12.8.14 it sends $x \mapsto b c^2$, $y \mapsto a b c$ and $z \mapsto a^3 b$. So the maximal ideal of $S_0$ is the image of $(x, y, z)$, which is $(b c^2, a b c, a^3 b) \subseteq b S_0$. Then $(a, b, c) \subseteq b S_0$, so the maximal ideal of $S_0$ is principal, and Krull's principal ideal theorem gives $\dim S_0 \le 1$. But $\dim S_0 = 3$. So $\eta_1 \in Z_\alpha$.

The set $Z_\alpha$ is closed in $U_1$, so it contains the closure of $\eta_1$ in $U_1$, which is $V(\tau_1) \cap U_1 = V(\tau_1) \setminus \{p_1\}$. The monomial valuation $v$ of Example 12.8.14 has its center $p_2$ on $V_0$, which is regular, and its center $p_1$ on $V_1$, which is singular. So $v \in N$, and $p_1 \in \alpha(L)$ by Lemma 12.23.5, part 4.

(2) The set $V(\tau_1) \setminus \{p_1\}$ is irreducible, so it lies in one connected component $Z^c$ of $Z_\alpha$, and $p_1' \in Z^c$. By the proof of Theorem 12.8.15, part 2, $z \in B$ and $\alpha(z) = p_1'$. The closure of $Z^c$ contains $V(\tau_1)$, so it contains $p_1$.

(3) With $J = \mathcal{O}$, Step 2 takes $W_0 = U_0$, which needs no K1. Remark 12.20.120, part 6, shows that the toric $W_1$ is a morphism $f$ as in Corollary 12.20.117. The proof of that corollary shows that $W_1 \to U_1$ is an output of K1 for $\mathcal{K}|_{U_1}$ without using K1, and that (A$^{\rm w}$) holds with $\tilde U_2 = U_2$. $\square$

The proof of part 1 is a check on $\alpha$ alone. It involves no output of Step 3. Exercise 1 gives a second proof.

**Remark 12.23.9 (on the hypotheses of Theorem 12.23.6).**

1. The theorem uses the isomorphism clause of K1 in Step 3, through Lemma 12.23.5, part 2. The paragraph "Where weak principalization is used" after Theorem 12.7.13 says that Step 3 uses only the regularity of $W_1$ and the morphism $\tau$. That paragraph is about the proof of Theorem 12.7.13, not about the definition of the pair, so there is no conflict. The theorem does not apply to a strong admissible pair whose $W$ is not an output of K1, such as the pair of Goward in Example 12.20.122, which is not known to be a Construction pair.
2. When the configuration occurs, the answer can depend on the output of Step 3. In Example 12.8.14 with $J = \mathcal{O}$, the toric $W_1$ gives (A$^{\rm w}$) (Proposition 12.23.8, part 3), and each principalization $W_1$ by blowups along regular centers makes (A$^{\rm w}$) fail (Theorem 12.8.15, part 2).
3. The theorem gives the full K2, not only $\mathrm{K2}^\natural$. Apart from the known cases $B = \emptyset$ and $V_1$ regular, it is the only case of item 5 that we know outside $\mathrm{R}^{\rm reg}$, toric triples and characteristic 0 (Proposition 12.23.25).

Lean: none.

Status: a remark. Parts 1 and 2 are proved in the items that they cite. Part 3 is an assessment.

### The isomorphism clause

We now name the condition that $\mathrm{K2}^\natural$ asks of a pair, in a form that does not mention $\tilde U_2$.

**Definition 12.23.10 (the condition $\mathrm{G2}^\natural$).** Let $(V_2, V_3)$ be an admissible pair. The condition $\mathrm{G2}^\natural(V_2, V_3)$ is: there are a normal projective model $Y$ and birational morphisms $h \colon Y \to V_2$ and $q \colon Y \to V_3$ such that

1. $Y$ is regular at each point of $h^{-1}(L \cup A)$;
2. $q$ is an isomorphism over an open neighborhood $\Omega$ of $\gamma_A^{-1}(B)$ in $W$.

We call part 2 the *isomorphism clause*. A model $Y$ with these properties is a $\mathrm{G2}^\natural$ model of the pair.

Lean: none.

Status: definition.

**Proposition 12.23.11 ($\mathrm{G2}^\natural$ is (A$^\natural_\exists$)).** Let $(V_2, V_3)$ be an admissible pair.

1. If (A$^\natural_\exists$) holds for some $\tilde U_2$, then $\mathrm{G2}^\natural(V_2, V_3)$ holds.
2. If $\mathrm{G2}^\natural(V_2, V_3)$ holds with the model $Y$, then (A$^\natural_\exists$) holds for $\tilde U_2 = U_2 \setminus h(\mathrm{Sing}\, Y)$, and $A \setminus \tilde U_2 = B$.
3. So $\mathrm{K2}^\natural$ holds for the triple if and only if some Construction pair satisfies $\mathrm{G2}^\natural$.

No part uses K1.

Lean: none.

Status: proved here.

*Proof.* (1) Let $V_5$, with $h \colon V_5 \to V_2$ and $q \colon V_5 \to V_3$, be the normalization of the join of $V_4$ and $V_3$, as in the proof of Theorem 12.20.115, part 2. It is a normal projective model. The proof of Theorem 12.20.115, part 3, shows that $V_5$ is regular at each point over $\tilde U_2 \cup A$, and that $q$ is an isomorphism over the open set $\Omega \supseteq \gamma_A^{-1}(A \setminus \tilde U_2) \supseteq \gamma_A^{-1}(B)$ of Definition 12.20.114. Also $L \subseteq \tilde U_2$. So $Y = V_5$ is a $\mathrm{G2}^\natural$ model.

(2) The scheme $Y$ is of finite type over $k$, so $\mathrm{Sing}\, Y$ is closed, and $h$ is proper, so $S = h(\mathrm{Sing}\, Y)$ is closed. By property 1 of Definition 12.23.10, $S$ does not meet $L \cup A$. Put $\tilde U_2 = U_2 \setminus S$. It is open, $L \subseteq \tilde U_2 \subseteq U_2$, and $A \setminus \tilde U_2 = A \setminus U_2 = B$, because $A \cap S = \emptyset$. Take $V_4 = Y$ and $\delta = h$. Then $\delta^{-1}(\tilde U_2) \subseteq Y \setminus \mathrm{Sing}\, Y$ is regular, and $V_4 \dashrightarrow V_3$ is the morphism $q$. This is property 1 of Definition 12.20.114. The inverse of $q$ over $\Omega$ is a morphism $\Omega \to Y$ that represents $W \dashrightarrow V_4$, and $\Omega \supseteq \gamma_A^{-1}(B) = \gamma_A^{-1}(A \setminus \tilde U_2)$. This is property 2.

(3) By Remark 12.20.127, part 3, $\mathrm{K2}^\natural$ asks for a Construction pair with (A$^\natural_\exists$) for some $\tilde U_2$. Parts 1 and 2 finish the proof. $\square$

Part 1 is in Theorem 12.20.115, part 3. Part 2 is the converse, and the two parts together give the form of $\mathrm{K2}^\natural$ without a choice of $\tilde U_2$.

**Proposition 12.23.12 ($\mathrm{Fund}_4$ models of the pair).** Let $(V_2, V_3)$ be an admissible pair, and let $Y$ be a $\mathrm{Fund}_4$ model for the pair of normal projective models $(V_2, V_3)$, as in Definition 12.6.1, with morphisms $h \colon Y \to V_2$ and $q \colon Y \to V_3$. Then $Y$ is regular at each point of $h^{-1}(L \cup A)$. So if, in addition, $q$ is an isomorphism over an open neighborhood of $\gamma_A^{-1}(B)$ in $W$, then $Y$ is a $\mathrm{G2}^\natural$ model of the pair. If $B = \emptyset$, every such $Y$ is a $\mathrm{G2}^\natural$ model.

Lean: none.

Status: proved here. The argument is that of Proposition 12.19.5, restricted to $L \cup A$.

*Proof.* Let $N'$ be the set of the valuations whose center on $V_2$ or on $V_3$ is regular. Let $y \in h^{-1}(L \cup A)$, and choose a valuation $\nu$ with center $y$ on $Y$ (Lemma 12.19.1, part 4). If $h(y) \in L \subseteq U_2$, then the center $h(y)$ of $\nu$ on $V_2$ is regular, so $\nu \in N'$. If $h(y) \in A$, then $\alpha(h(y)) \in U_1$. The morphisms $\beta \circ q$ and $\alpha \circ h$ agree on a dense open set and $V_1$ is separated, so they are equal. So $q(y) \in \beta^{-1}(U_1) = W$, which is regular, and again $\nu \in N'$. In both cases $y = c_Y(\nu)$ is regular. If $B = \emptyset$, the isomorphism clause holds with $\Omega = \emptyset$. $\square$

**Corollary 12.23.13 (item 5 and the isomorphism clause).**

1. If some Construction pair has $B = \emptyset$, then (A$^{\rm w}$) holds for it with $\tilde U_2 = U_2$ (Proposition 12.8.20, part 1). So, under K1, K2 and $\mathrm{K2}^\natural$ hold for the triple. This needs no $\mathrm{Fund}_4$.
2. Suppose that for some Construction pair there is a $\mathrm{Fund}_4$ model of $(V_2, V_3)$ whose morphism $q$ to $V_3$ is an isomorphism over an open neighborhood of $\gamma_A^{-1}(B)$ in $W$. Then $\mathrm{K2}^\natural$ holds for the triple. So item 5 of Problem 12.20.20 is implied by this statement: $\mathrm{Fund}_4$ gives, for each triple, such a model for some Construction pair. The converse is open.

Lean: none.

Status: part 1 is proved here, as an implication, and it is conditional on K1. Part 2 is proved here. The converse of part 2 is open.

*Proof.* (1) Under K1, (A$^{\rm w}$) gives (A$^\natural_\exists$) (Theorem 12.20.115, part 1). (2) By Proposition 12.23.12 the model is a $\mathrm{G2}^\natural$ model, and Proposition 12.23.11, part 3, gives $\mathrm{K2}^\natural$. $\square$

We do not know the converse of part 2. A $\mathrm{G2}^\natural$ model $Y$ is regular over $L \cup A$, but it need not be regular at the centers of the valuations whose center on $V_2$ is a regular point outside $L \cup A$, or whose center on $V_3$ is a regular point outside $W$. These points lie over $\mathrm{Sing}\, V_0$ or over $\mathrm{Sing}\, V_1 \setminus \alpha(L)$. To make $Y$ a $\mathrm{Fund}_4$ model of $(V_2, V_3)$ we must change it there and keep the isomorphism clause, and $\mathrm{Fund}_4$ gives no control of this kind (Proposition 12.23.18).

### The join form

Proposition 12.20.10 is stated for strong admissible pairs. Construction pairs are not known to be strong. The proof of its part 1 does not use the strong condition.

**Lemma 12.23.14 (the join of an admissible pair).** Let $(V_2, V_3)$ be an admissible pair. Let $\Gamma_{23} \subseteq V_2 \times_k V_3$ be the closure of the graph of $V_2 \dashrightarrow V_3$, with the reduced structure, and let $V_2^+$ be its normalization, with $p^+ \colon V_2^+ \to V_2$ and $q^+ \colon V_2^+ \to V_3$. Write $A^+$, $L^+$ and $\Phi^+$ for the sets of $V_2^+$. Then $V_2^+$ is a normal projective model that dominates $V_0$, $V_1$, $V_2$ and $V_3$, $p^+$ is an isomorphism over $V_2 \setminus \Phi$, $q^+$ maps $A^+ = (p^+)^{-1}(A)$ isomorphically onto $W$, $\Phi^+ = \emptyset$, and $L^+ = (p^+)^{-1}(L)$.

Lean: none.

Status: proved here.

*Proof.* This is Proposition 12.20.10, part 1, and its proof applies word for word. That proof uses that $W$ is regular, so normal (property 3 of Definition 3.67.1), that $\gamma$ is a morphism on $W$ (property 4), and Lemma 3.67.2. It never uses that $W \to U_1$ is a composite of blowups along regular centers. $\square$

**Proposition 12.23.15 (the join form of $\mathrm{G2}^\natural$).** Let $(V_2, V_3)$ be an admissible pair, with $V_2^+$ as in Lemma 12.23.14, and put $B^+ = (p^+)^{-1}(B) \subseteq A^+$. Let $\mathrm{G2}^\natural_+(V_2^+)$ be the statement: there are a normal projective model $Y$ and a birational morphism $h' \colon Y \to V_2^+$ such that $Y$ is regular at each point of $h'^{-1}(L^+ \cup A^+)$, and $h'$ is an isomorphism over an open neighborhood $\Omega^+$ of $B^+$ in $A^+$. Then $\mathrm{G2}^\natural(V_2, V_3)$ holds if and only if $\mathrm{G2}^\natural_+(V_2^+)$ holds.

Lean: none.

Status: proved here.

*Proof.* We first note two facts. The morphisms $\alpha \circ p^+$ and $\beta \circ q^+$ agree, so $(q^+)^{-1}(W) = A^+$. The morphisms $\gamma_A \circ q^+$ and $p^+$ from $A^+$ to $V_2$ agree on a dense open set, and $V_2$ is separated, so $\gamma_A \circ q^+ = p^+$ on $A^+$.

($\Leftarrow$) Put $h = p^+ \circ h'$ and $q = q^+ \circ h'$. Then $h^{-1}(L \cup A) = h'^{-1}(L^+ \cup A^+)$, so $Y$ is regular there. Put $\Omega = q^+(\Omega^+)$. It is open in $W$, because $q^+|_{A^+}$ is an isomorphism onto $W$. Let $w \in \gamma_A^{-1}(B)$, and write $w = q^+(a)$ with $a \in A^+$. Then $p^+(a) = \gamma_A(w) \in B$, so $a \in B^+ \subseteq \Omega^+$ and $w \in \Omega$. Since $(q^+)^{-1}(W) = A^+$, we have $(q^+)^{-1}(\Omega) = \Omega^+$ and $q^{-1}(\Omega) = h'^{-1}(\Omega^+)$. So over $\Omega$ the morphism $q$ is the composite of the isomorphisms $h'^{-1}(\Omega^+) \to \Omega^+$ and $\Omega^+ \to \Omega$.

($\Rightarrow$) Let $Y$, $h$ and $q$ be as in Definition 12.23.10. The morphism $(h, q) \colon Y \to V_2 \times_k V_3$ maps the generic point into the graph, and $Y$ is reduced, so it factors through $\Gamma_{23}$. It is dominant and $Y$ is normal, so it factors through the normalization $V_2^+$ [Har, Chapter II, Exercise 3.8]. This gives $h'$ with $h = p^+ \circ h'$ and $q = q^+ \circ h'$. As above, $h'^{-1}(L^+ \cup A^+) = h^{-1}(L \cup A)$, so $Y$ is regular there. Let $\Omega$ be as in Definition 12.23.10, and put $\Omega^+ = (q^+|_{A^+})^{-1}(\Omega)$. It is open, and it contains $B^+$: for $a \in B^+$ we have $\gamma_A(q^+(a)) = p^+(a) \in B$, so $q^+(a) \in \Omega$. As above, $h'^{-1}(\Omega^+) = q^{-1}(\Omega)$, and over $\Omega^+$ we have $h' = (q^+|_{\Omega^+})^{-1} \circ q$, which is an isomorphism. $\square$

**Lemma 12.23.16 (the interference set).** Let $(V_2, V_3)$ be a Construction pair, and put $S_L = L^+ \cap \mathrm{Sing}\, V_2^+$.

1. $S_L \subseteq (p^+)^{-1}(L \cap \Phi)$.
2. The closure of $S_L$ does not meet $A^+$.
3. The closure of $B^+$ lies in $(\pi \circ p^+)^{-1}(\mathrm{Sing}\, V_0)$, and it does not meet $L^+$.
4. The set $\mathcal{Z} = \overline{S_L} \cap \overline{B^+}$ lies in $(p^+)^{-1}(\pi^{-1}(\mathrm{Sing}\, V_0) \cap \alpha^{-1}(\mathrm{Sing}\, V_1) \cap \Phi)$, and it does not meet $L^+ \cup A^+$.

Lean: none.

Status: proved here.

*Proof.* (1) By Lemma 12.23.14, $p^+$ is an isomorphism over $V_2 \setminus \Phi$, and $L \subseteq U_2$. So the points of $L^+$ over $L \setminus \Phi$ are regular. For strong pairs this is Proposition 12.20.104, part 2.

(2) The set $\mathrm{Sing}\, V_2^+$ is closed, and it does not meet the open set $A^+ \cong W$, which is regular.

(3) By continuity $\overline{B^+} \subseteq (p^+)^{-1}(\overline{B})$. Lemma 12.23.1, part 3, and Lemma 12.23.5, part 3, give the claim, since $L^+ = (p^+)^{-1}(L)$.

(4) We have $L \subseteq \alpha^{-1}(\mathrm{Sing}\, V_1)$, and $\Phi$ and $\alpha^{-1}(\mathrm{Sing}\, V_1)$ are closed. By part 1, $\overline{S_L} \subseteq (p^+)^{-1}(\Phi \cap \alpha^{-1}(\mathrm{Sing}\, V_1))$. Intersect with part 3. The set $\mathcal{Z}$ does not meet $A^+$ by part 2, and it does not meet $L^+$ by part 3. $\square$

Informally, $\mathrm{G2}^\natural_+(V_2^+)$ asks for a modification that resolves the points of $S_L$, keeps $Y$ regular over $A^+$, and is an isomorphism near $B^+$. The last two requirements and the first can conflict only near the points of $\mathcal{Z}$, which lie over $\mathrm{Sing}\, V_0$, over $\mathrm{Sing}\, V_1$ and in $\Phi$.

**Remark 12.23.17 (the easy cases of the join form).**

1. If $S_L = \emptyset$, then $\mathrm{G2}^\natural$ holds with $Y = V_2^+$ and $h' = \mathrm{id}$. Indeed $V_2^+$ is regular at $L^+$ because $S_L = \emptyset$, it is regular at $A^+ \cong W$, and $h'$ is an isomorphism everywhere. Then Proposition 12.23.15 applies.
2. If $B = \emptyset$, then (A$^{\rm w}$) holds with $\tilde U_2 = U_2$ (Proposition 12.8.20, part 1).
3. Assume K1. If $\mathrm{G2}^\natural$ fails for a Construction pair, then (A$^\natural_\exists$) fails for every $\tilde U_2$ (Proposition 12.23.11, part 1), so (A$^{\rm w}$) fails (Theorem 12.20.115, part 1). Then Theorem 12.20.3 gives a bad component, and Theorem 12.23.6 shows that the configuration occurs for this $V_2$. By parts 1 and 2, also $S_L \ne \emptyset$ and $B \ne \emptyset$.

Lean: none.

Status: a remark. Each part is proved in the items that it cites. Part 3 is conditional on K1.

### Fund_4 models are not rigid

**Proposition 12.23.18 ($\mathrm{Fund}_4$ models are not rigid).** Let $X_0$ and $X_1$ be normal projective models of $K$, and let $V$ be a $\mathrm{Fund}_4$ model for $(X_0, X_1)$. Let $C \subseteq V$ be a regular closed subscheme with $C \subseteq \mathrm{Reg}\, V$, each of whose components has codimension at least 2 in $V$. Then $V' = \mathrm{Bl}_C V$ is again a $\mathrm{Fund}_4$ model for $(X_0, X_1)$, and $V' \to V$ is not an isomorphism over any open set that meets $C$. A closed point of $\mathrm{Reg}\, V$ is such a $C$. So being a $\mathrm{Fund}_4$ model does not force any isomorphism clause: if $V \to X_0$ is an isomorphism over an open set $O \subseteq X_0$, then for a closed point $c$ of $V$ over $O$, the model $\mathrm{Bl}_c V$ is a $\mathrm{Fund}_4$ model whose morphism to $X_0$ is not an isomorphism over any open neighborhood of the image of $c$.

Lean: none.

Status: proved here.

*Proof.* The morphism $f \colon V' \to V$ is the blowup of a coherent ideal on a projective variety, so it is projective and birational, and $V'$ is a projective model that dominates $X_0$ and $X_1$. Over $V \setminus C$ it is an isomorphism. Over the open set $\mathrm{Reg}\, V$ it is the blowup of a regular scheme along a regular closed subscheme, so $f^{-1}(\mathrm{Reg}\, V)$ is regular [Liu, Theorem 8.1.19]. The two open sets $V \setminus C$ and $\mathrm{Reg}\, V$ cover $V$, because $C \subseteq \mathrm{Reg}\, V$. So $V'$ is normal.

Let $\nu$ have a regular center on $X_0$ or on $X_1$. Its center $v$ on $V$ is regular, because $V$ is a $\mathrm{Fund}_4$ model, and its center $v'$ on $V'$ maps to $v$. If $v \notin C$, then $f$ is an isomorphism near $v$, so $v'$ is regular. If $v \in C$, then $v' \in f^{-1}(\mathrm{Reg}\, V)$, which is regular. So $V'$ is a $\mathrm{Fund}_4$ model.

Suppose that $f$ is an isomorphism over an open set $O$ that contains a point $x \in C$. The ideal $I_C \mathcal{O}_{V'}$ is invertible, and over $O$ it corresponds to $I_C|_O$. So $I_{C, x}$ is an invertible ideal of the local domain $\mathcal{O}_{V, x}$, hence principal [Mat, Theorem 11.3]. It is a proper nonzero ideal, so its height is at most 1 by Krull's principal ideal theorem. But its height is the codimension of $C$ at $x$, which is at least 2. This is a contradiction. A closed point of $\mathrm{Reg}\, V$ is a regular closed subscheme of codimension 4. For the last claim, $V \to X_0$ is an isomorphism over $O$, so $\mathrm{Bl}_c V \to X_0$ is an isomorphism over an open neighborhood of the image of $c$ only if $\mathrm{Bl}_c V \to V$ is an isomorphism over an open neighborhood of $c$. $\square$

So the conclusion of $\mathrm{Fund}_4$ is stable under modifications inside the regular locus. An isomorphism clause, if item 5 holds, must come from a construction that uses $\mathrm{Fund}_4$ in some other way.

**Remark 12.23.19 (the formal routes to the clause).** We list the routes that we tried.

- (a) A $\mathrm{Fund}_4$ model $Y$ of $(V_2, V_1)$, with $W_1 = h^{-1}(A)$ in Step 3. This is the natural attempt of Problem 12.20.20, item 5. Each point of $Y$ over $U_1$ is the center of a valuation with a regular center on $V_1$, so $h^{-1}(A)$ is regular and projective over $U_1$. By Lemma 12.23.4, $W_1 = h^{-1}(A)$ is a valid output of Step 3 if and only if $h^{-1}(A) \to A$ is an isomorphism over $A^\circ$. Proposition 12.23.18 shows that $\mathrm{Fund}_4$ does not force this.
- (b) A $\mathrm{Fund}_4$ model $V$ of $(V_2^+, V_0)$ that dominates $V_2^+$, as the model $Y$ of $\mathrm{G2}^\natural_+$. The set $L^+$ lies over $U_0$, and $A^+ \subseteq \mathrm{Reg}\, V_2^+$. So $V$ is regular over $L^+ \cup A^+$, by the argument of Proposition 12.23.12. It satisfies $\mathrm{G2}^\natural_+$ if and only if $V \to V_2^+$ is an isomorphism near $B^+$, which is the missing clause again.
- (c) Step 5 applied to the pair $(Y, V_3)$, with $Y$ as in (a). This is the alternation (N4) of Section 3.25. We do not see a way to get the clause near $\gamma_A^{-1}(B)$ from it. This item is a heuristic, not a statement.
- (d) A change of the choice in Step 2 that makes $B = \emptyset$. By Lemma 12.23.1 in the wide sense, the outputs of Step 2 are the normalized blowups of $J' I$, with $J'$ any extension of $J$. A choice with $B = \emptyset$ is a resolution of $A$ that is an isomorphism over $\pi^{-1}(U_0) \cap A$. Proposition 12.23.20 makes this precise in one direction.
- (e) Compactness. The set $E = c_{V_2}^{-1}(B)$ is quasi-compact (Lemma 12.19.1, part 3), so finitely many local models cover it. To glue them into one projective model with an isomorphism clause is a question of projectivity that we cannot answer, and $\mathrm{Fund}_4$ for a finite set of valuations gives no isomorphism clause, by Proposition 12.23.18. This item is a heuristic.

Lean: none.

Status: a remark. The statements in (a), (b) and (d) are proved in the items that they cite. Items (c) and (e) are heuristics.

### The freedom in Step 2

**Proposition 12.23.20 (a resolution of the join gives K2).** Let $\Gamma$ be the join of Step 1, and let $\rho \colon X_1 \to \Gamma$ be a projective birational morphism with $X_1$ regular that is an isomorphism over $\mathrm{Reg}\, \Gamma$. Then:

1. $X_1 \cong \mathrm{Bl}_{J'} V_0$ for a coherent ideal $J'$, and with $J = J'|_{U_0}$ the morphism $W_0 = \mathrm{Bl}_J U_0 \to U_0$ is an output of K1 for $I|_{U_0}$. So $(W_0, J')$ is a choice in Step 2 in the wide sense.
2. For this choice $V_2 = X_1$. So $V_2$ is regular and $B = \emptyset$.
3. $W_1 = A$, with $\tau = \mathrm{id}$, is a valid output of Step 3, and the resulting Construction pair in the wide sense satisfies (A$^{\rm w}$) with $\tilde U_2 = U_2 = V_2$.

So K2 in the wide sense holds for the triple, with no use of K1. Under K1, $\mathrm{K2}^\natural$ in the wide sense holds as well. The conclusion of $\mathrm{Fund}_4$ is trivial in this case, because $V_2 = X_1$ is a regular projective model that dominates $V_0$ and $V_1$.

Lean: none.

Status: proved here. The statement on $\mathrm{K2}^\natural$ is conditional on K1.

*Proof.* (1) The morphism $\Gamma \to V_0$ is projective, so the composite $X_1 \to V_0$ is projective [Har, Chapter II, Exercise 4.9] and birational, and $X_1 \cong \mathrm{Bl}_{J'} V_0$ for a coherent ideal $J'$ (Corollary 12.32.14 or [Liu, Theorem 8.1.24]). Blowups commute with restriction to open sets, so the preimage of $U_0$ in $X_1$ is $W_0 = \mathrm{Bl}_J U_0$. It is regular, as an open subset of $X_1$, and $W_0 \to U_0$ is projective and birational. It factors through $\Gamma = \mathrm{Bl}_I V_0$, so $I \mathcal{O}_{W_0}$ is invertible. Write $I|_{U_0} = \mathcal{O}(-D) I'$ as in Lemma 12.7.9. Over $U_0 \setminus V(I')$ the ideal $I$ is invertible, so $\Gamma \to V_0$ is an isomorphism over this set, as in the proof of Proposition 12.23.3. So the part of $\Gamma$ over $U_0 \setminus V(I')$ is isomorphic to an open subset of $U_0$, and it lies in $\mathrm{Reg}\, \Gamma$. So $\rho$ is an isomorphism over it, and $W_0 \to U_0$ is an isomorphism over $U_0 \setminus V(I')$. This is an output of K1 for $I|_{U_0}$ (Definition 12.7.10, part 1).

(2) The model $V_2$ is the normalization of $\mathrm{Bl}_{I \mathcal{O}_{X_1}} X_1$. The ideal $I \mathcal{O}_{X_1}$ is invertible, because $X_1 \to V_0$ factors through $\Gamma$, so the blowup is $X_1$. The scheme $X_1$ is regular, so normal, and $V_2 = X_1$. So $U_2 = V_2$ and $B = \emptyset$.

(3) The set $A = \alpha^{-1}(U_1)$ is open in $V_2$, so it is regular. The morphism $A = \mathrm{Bl}_{\mathcal{K}|_{U_1}} U_1 \to U_1$ is projective [Har, Chapter II, Proposition 7.10(b)] and birational. With $\tau = \mathrm{id}_A$ both conditions of Lemma 12.23.4 hold, so $W_1 = A$ is a valid output of Step 3. Since $B = \emptyset$, Proposition 12.8.20, part 1, gives (A$^{\rm w}$) with $\tilde U_2 = U_2$. The outputs of K1 in Steps 2 and 3 were given explicitly, so no use of K1 was made. Under K1, Theorem 12.20.115, part 1, gives (A$^\natural_\exists$). $\square$

Compare Remark 12.7.14, part 3, where $V_0$ is regular and Step 2 alone gives a regular $V_2$, and Theorem 12.19.4, part 4, where a resolution of $V_2$ that is an isomorphism over $U_2$ gives the S-form. Proposition 12.23.20 is a statement of resolution type: its hypothesis is a projective resolution of the 4-fold $\Gamma$ that is an isomorphism over its regular locus. It is useful only where such a resolution is known (Proposition 12.23.25).

**Remark 12.23.21 (a frozen form of $\mathrm{Fund}_4$).** Let $\mathrm{Fund}_4^{\rm fr}(k)$ be the statement: let $X_0$ and $X_1$ be normal projective models of a function field $K/k$ of transcendence degree 4, with $X_0$ dominating $X_1$, and let $F \subseteq \mathrm{Reg}\, X_0$ be closed in some open set $O \subseteq \mathrm{Reg}\, X_0$. Then there is a $\mathrm{Fund}_4$ model for $(X_0, X_1)$ that dominates $X_0$ and whose morphism to $X_0$ is an isomorphism over an open neighborhood of $F$.

1. $\mathrm{Fund}_4^{\rm fr}(k)$ gives $\mathrm{K2}^\natural$ for each triple over $k$ that has a Construction pair. Take $X_0 = V_2^+$, $X_1 = V_0$ and $F = B^+$, which is closed in the open set $O = A^+ \subseteq \mathrm{Reg}\, V_2^+$. A $\mathrm{Fund}_4$ model $V$ of $(V_2^+, V_0)$ that dominates $V_2^+$ is regular over $L^+ \cup A^+$, as in Remark 12.23.19 (b). If $V \to V_2^+$ is an isomorphism near $B^+$, then $\mathrm{G2}^\natural_+(V_2^+)$ holds, and Propositions 12.23.15 and 12.23.11 give $\mathrm{K2}^\natural$.
2. The statement $\mathrm{Fund}_4^{\rm fr}$ has the isomorphism clause built in, so part 1 is close to a restatement of Proposition 12.23.15. It is not a reduction.
3. $\mathrm{Res}_4^{\rm iso, pr}(k)$ gives $\mathrm{Fund}_4^{\rm fr}(k)$ at once: a projective resolution $V \to X_0$ that is an isomorphism over $\mathrm{Reg}\, X_0 \supseteq F$ is regular, so all the centers on it are regular. The statement $\mathrm{R}^{\rm reg}(k)$ of Definition 12.20.118 does not apply directly, because $V_2^+$ is not projective over a regular base. To use it we would have to glue local resolutions into one projective model, and we have no proof of such a gluing.
4. Compare $\mathrm{Fund}_4^\Phi(V_2, V_3)$ of Theorem 12.19.4, part 3, the frozen form already in the handbook. It asks that the model is an isomorphism over $U_2 \setminus \Phi$.

Lean: none.

Status: a remark. Parts 1 and 3 are proved here. Parts 2 and 4 are comparisons.

### Factorization and the repair loop

**Proposition 12.23.22 (factorization over $U_1$ does not reach $L$).** Let $X_0 \dashrightarrow X_1 \dashrightarrow \dots \dashrightarrow X_m$ be birational maps between models of $K$, each with a morphism to $U_1$ that is compatible with the maps. Then no valuation $\nu$ with $c_{V_1}(\nu) \in \mathrm{Sing}\, V_1$ has a center on any $X_i$. In particular this holds for each weak or strong factorization of a birational map between $W$ and the part over $U_1$ of a $\mathrm{Fund}_4$ model, relative to $U_1$.

Lean: none.

Status: proved here.

*Proof.* Let $x$ be the center of $\nu$ on $X_i$. The morphism $X_i \to U_1 \subseteq V_1$ maps $x$ to a center of $\nu$ on $V_1$. The variety $V_1$ is separated, so the center is unique [Har, Exercise II.4.5], and it is $c_{V_1}(\nu) \in \mathrm{Sing}\, V_1$. But the image of $x$ lies in $U_1$. This is a contradiction. $\square$

**Remark 12.23.23 (what factorization can give).**

1. The points of $L$ lie over $\mathrm{Sing}\, V_1$, and the isomorphism clause concerns a model over $V_2$, which is singular at $B$. A factorization relative to $U_1$ gives models over $U_1$ only (Proposition 12.23.22). Its models that dominate both ends are common regular roofs over $U_1$, and K1 already gives these (Step 5 of the proof of Theorem 12.7.13). We do not see how a factorization could give the regularity at $L$ or the clause near $\gamma_A^{-1}(B)$. This is a heuristic, not a theorem.
2. The factorization theorems that we know are in characteristic 0. [AKMW02, Theorem 0.1.1] is weak factorization for complete nonsingular varieties over an algebraically closed field of characteristic 0, and [AT19, Theorem 1.2.1] is weak factorization of a blowup of a noetherian quasi-excellent regular $\mathbb{Q}$-scheme. [AT19, Theorem 1.3.3, part 2, and Theorem 1.4.1] give the same statement in positive and mixed characteristic under three hypotheses: functorial embedded resolution for schemes of dimension at most $d + 1$, so of dimension 5 for 4-folds, the $\mathbb{G}_m$-equivariance of their Hypothetical Statement 2.2.13, part 2, and the principalization of their Hypothetical Statement 2.3.6. In characteristic $p$ no weak factorization of 4-folds is known.
3. Factorization in dimension 3 enters K2 only through the strong reading, that is, through $\mathrm{DF}_L$, relative strong factorization at the points of type M2, and Problem 12.20.20, items M1 to M4. Item 5 is about the weak reading, and it needs none of these.

Lean: none.

Status: a remark. Part 1 is a heuristic. Parts 2 and 3 report the literature and the handbook.

**Remark 12.23.24 (the repair loop on Construction pairs).** Assume K1, take a Construction pair, and take a run of the repair loop of Definition 12.20.123. By Proposition 12.20.124, part 1, each $W^{(m)} \to U_1$ is again an output of K1 for $\mathcal{K}|_{U_1}$, and $V_3^{(m)}$ is the normalization of $\mathrm{Bl}_{M^\sharp} V_1$ with $W^{(m)} \cong \mathrm{Bl}_M U_1$. So each $(V_2, V_3^{(m)})$ is a Construction pair with the same $V_2$. So $Z_\alpha$, $A^\circ$, $B$ and the hypothesis of Theorem 12.23.6 do not change along the run, and neither does $\Phi \cap A$ (Proposition 12.20.124, part 2). If the configuration does not occur, (A$^{\rm w}$) holds at round 0. If (A$^{\rm w}$) fails, some runs never stop (Theorem 12.20.125). A run that stops ends with (A$^\natural$) for some output of Step 5. This gives (A$^\natural_\exists$) (Theorem 12.20.115, part 1), and so $\mathrm{G2}^\natural$ (Proposition 12.23.11, part 1). So a stopping run gives the isomorphism clause by definition. Whether some run stops for each triple is open.

Lean: none.

Status: a remark, conditional on K1. Each statement is proved in the items that it cites, or is marked open.

### Where item 5 is known

**Proposition 12.23.25 (the known cases of item 5).**

1. $\mathrm{R}^{\rm reg}(k)$ gives $\mathrm{K2}^\natural$ for every triple over $k$. So a triple for which $\mathrm{Fund}_4$ holds and $\mathrm{K2}^\natural$ fails would disprove $\mathrm{R}^{\rm reg}(k)$.
2. In characteristic 0, $\mathrm{K2}^\natural$ holds for every triple.
3. Let $V_0$ and $V_1$ be toric varieties for one split torus $T$ (a toric triple). Then K2 in the wide sense holds for the triple, with no use of K1 (Route 1 below), and under K1 so does $\mathrm{K2}^\natural$ in the wide sense. If some choice in Step 2 gives a toric $V_2$ with a toric morphism $\alpha$, for example $J = \mathcal{O}$ when $V_0$ dominates $V_1$ by a toric morphism, then K2 holds for this choice in the sense of Construction 12.7.11 (Route 2 below). Route 2 needs K1 only to run Step 2, and with $J = \mathcal{O}$ it needs none.
4. Under K1, K2 and $\mathrm{K2}^\natural$ hold in the cases of Theorem 12.23.6 and Corollary 12.23.7.

Lean: none.

Status: proved here. Parts 1 and 2 are proved as implications, and the statements on $\mathrm{K2}^\natural$ in parts 3 and 4 are conditional on K1.

*Proof.* (1) By Corollary 12.20.119, $\mathrm{R}^{\rm reg}(k)$ gives K1, and for each choice in Step 2 a choice in Step 3 with (A$^{\rm w}$). Under K1, Theorem 12.20.115, part 1, gives (A$^\natural_\exists$), which is $\mathrm{K2}^\natural$ (Remark 12.20.127, part 3).

(2) In characteristic 0, each integral quasi-projective variety has a projective resolution that is an isomorphism over its regular locus (Volume 2, Theorem 1.1.3, from [Hir64]). Applied to the normal 4-folds of Definition 12.20.118, this gives $\mathrm{R}^{\rm reg}(k)$, and part 1 applies.

(3) Route 1. The join $\Gamma$ is the closure of $T$ in $V_0 \times_k V_1$, and its normalization is the toric variety $X(\Sigma_0 \wedge \Sigma_1)$, as for $X(\Sigma_3 \wedge \Sigma_0)$ in Step 5 of the proof of Proposition 12.20.11, part 2, and for $X(\Sigma_2 \wedge \Sigma_3)$ in Example 12.20.122. By [CLS, Theorem 11.1.9] there is a refinement $\Sigma'$ of $\Sigma_0 \wedge \Sigma_1$ by star subdivisions such that $\Sigma'$ is smooth, $\Sigma'$ contains each smooth cone of $\Sigma_0 \wedge \Sigma_1$, and $X(\Sigma') \to X(\Sigma_0 \wedge \Sigma_1)$ is projective. A toric variety is regular exactly on the union of the open sets of its smooth cones, and these cones are kept, so $X(\Sigma') \to X(\Sigma_0 \wedge \Sigma_1)$ is an isomorphism over the regular locus, as in the proof of Example 12.20.122, part 2. The normalization $X(\Sigma_0 \wedge \Sigma_1) \to \Gamma$ is finite and birational, and it is an isomorphism over the normal locus of $\Gamma$, which contains $\mathrm{Reg}\, \Gamma$. The preimage of $\mathrm{Reg}\, \Gamma$ is then regular, so the first morphism is an isomorphism over it. So $X(\Sigma') \to \Gamma$ is projective [Har, Chapter II, Exercise 4.9], birational, and an isomorphism over $\mathrm{Reg}\, \Gamma$, with $X(\Sigma')$ regular. Proposition 12.23.20 applies.

Route 2. Let $V_2$ be toric with $\alpha$ toric. Then $A = \alpha^{-1}(U_1)$ is a $T$-invariant open subset of $V_2$, so it is the toric variety of a subfan. By [CLS, Theorem 11.1.9] it has a projective toric resolution $f \colon W \to A$ by star subdivisions that keeps each smooth cone, so $f$ is an isomorphism over $\mathrm{Reg}\, A = A \cap U_2$. Corollary 12.20.117 makes $W$ a valid output of Step 3 with (A$^{\rm w}$) for $\tilde U_2 = U_2$. Its proof uses K1 only to run Step 2. This is Theorem 12.8.22, part 1, read with Corollary 12.20.117, and Remark 12.20.120, part 6, is the case of Example 12.8.14. If $V_0$ dominates $V_1$, then $I = \mathcal{O}$, the choice $J = \mathcal{O}$ gives $V_2 = V_0$, and no K1 is used.

In both routes, under K1, Theorem 12.20.115, part 1, gives (A$^\natural_\exists$).

(4) This is Theorem 12.23.6 and Corollary 12.23.7. $\square$

For toric triples the conclusion of $\mathrm{Fund}_4$ was known before, in the strong form $\mathrm{Fund}_4^{\rm str}$ (Proposition 12.20.11, part 2). Part 3 adds K2 itself, in the wide sense.

**Remark 12.23.26 (dimension 3).** The analogue of item 5 in dimension 3 holds in each characteristic. Cossart and Piltant give resolutions that are isomorphisms over the regular locus:

- [CP19, Theorem 1.1], quoted in the handbook as Theorem 7.7.19: for quasi-excellent schemes of dimension at most 3, proper, regular, an isomorphism over the regular locus, with a simple normal crossings preimage of the singular locus. It is projective over each piece of a chosen finite affine cover, not globally.
- [CP08] and [CP09]: a projective birational resolution of a quasi-projective 3-fold that is an isomorphism away from the singular locus, over a field that is differentially finite over a perfect subfield. An algebraically closed field is such a field.

The projective form is the analogue of $\mathrm{R}^{\rm reg}$ in dimension 3. K1 in dimension 3 is [CP19, Proposition 4.4], and it also follows from this analogue by the argument of Corollary 12.16.3. Construction 12.7.11, Corollary 12.20.117, Corollary 12.20.119 and Theorem 12.20.115 are formal in the dimension. So the analogue of $\mathrm{K2}^\natural$ holds outright in dimension 3, not only given $\mathrm{Fund}_3$. Since $\mathrm{Fund}_3$ is known (Corollary 12.6.7), the analogue of item 5 holds in either reading. So item 5 is a question in dimension 4.

Lean: none.

Status: a remark. It is proved given the cited results. We did not write out the analogues of the formal steps in dimension 3.

**Remark 12.23.27 (the literature on strong factorization).** We record the status of the factorization results that the research note on item 5 consulted. We read the statements and the abstracts. We did not check the proofs.

- The strong factorization conjecture of Oda [Oda88, Section 1.6] is open. [AKMW02] states it as Conjecture 0.2.1, and Section 0.5 there says that it stands unproven, even in dimension 3. [AT19, Section 1.2] says that strong factorization is not known even for toric threefolds. [DSK11] says that it is open in general in dimension at least 3, and proves some special cases.
- Morelli [Mor96] proposed proofs of weak and strong toric factorization. Karu found a gap in the strong part. Włodarczyk [Wlo03, introduction] and [AKMW02, Section 0.5] record this.
- [AMR99] gives an algorithm for strong toric factorization in its Section 7. The erratum [Mat00], by Matsuki alone, says that Proposition 7.8 of [AMR99] does not preserve the condition $(\ast)$, as Karu pointed out, so the algorithm for strong factorization in Section 7 does not work. The erratum gives a counterexample in dimension 3.
- Eckl's paper [Eck01] was withdrawn by the author on 7 May 2001, because of a counterexample to its step 6.2 found by Karu. It is not a proof.
- [Mac21] proves strong factorization for pairs of smooth fans that refine the braid arrangement fan. [Kar03] proves local strong factorization of toric birational maps.
- [Cut04, Corollary 1.5] shows that the conjecture of Oda for toric 3-folds implies the strong factorization conjecture of Abhyankar and Hironaka for complete 3-folds in characteristic 0.
- [AKMW02] and [Wlo03] prove weak factorization in characteristic 0. [Mat00a] is a set of lectures on the proof of [AKMW02].

None of these results gives an isomorphism clause for a resolution of a 4-fold in characteristic $p$.

Lean: none.

Status: a report on the literature.

### What stays open

**Problem 12.23.28 (what is open).**

1. Item 5 of Problem 12.20.20 for triples where the configuration of Theorem 12.23.6 occurs for every choice in Step 2. By Corollary 12.23.13, part 2, item 5 would follow from the isomorphism clause near $\gamma_A^{-1}(B)$ for a $\mathrm{Fund}_4$ model of some Construction pair.
2. Whether the freedom in Step 2 in the wide sense (Definition 12.23.2), for example $J' = J^\sharp M$ with $V(M) \subseteq \mathrm{Sing}\, V_0$, can always remove the configuration of Theorem 12.23.6. This asks less than making $B$ empty. By Proposition 12.23.20 the freedom removes $B$ entirely whenever $\Gamma$ has a projective resolution that is an isomorphism over $\mathrm{Reg}\, \Gamma$.
3. A test triple for item 5: a triple for which $\mathrm{Fund}_4$ holds and no Construction pair with (A$^{\rm w}$) is known. By the results of this section, such a triple must have these properties. $V_0$ is singular (Corollary 12.23.7 (a)), and $V_1$ is singular (Corollary 12.23.7 (b)). It is not toric, and the characteristic is $p > 0$ (Proposition 12.23.25). The join $\Gamma$ has no projective resolution that is an isomorphism over $\mathrm{Reg}\, \Gamma$ that we can produce (Proposition 12.23.20). For every choice in Step 2, a connected component of $Z_\alpha$ meets $\alpha(B)$ and has a closure that meets $\alpha(L)$ (Theorem 12.23.6). Section 12.26 studies when the freedom in Step 2 removes this configuration.

Lean: none.

Status: open.

To sum up, item 5 is still open. This section proves that it is implied by an isomorphism clause near $\gamma_A^{-1}(B)$ for a $\mathrm{Fund}_4$ model of some Construction pair, and we do not know that it is equivalent to this clause. Under K1, item 5 can fail for a given choice in Step 2 only in one configuration: a connected component of the non-isomorphism locus $Z_\alpha$ of $\alpha$ over $U_1$ meets $\alpha(B)$, and its closure in $V_1$ reaches $\alpha(L)$. A reduction of item 5 to a local resolution statement is under study.

### Exercises

1. In Proposition 12.23.8, part 1, put $a' = x z / y^2$ in the fraction field of $R$. Show that $a'$ maps to $a$, and that $a' \notin R$. Deduce again that $R \to S_0$ is not surjective. Hint: $R$ is a unique factorization domain, and $y$ is a prime element that divides neither $x$ nor $z$.
2. Let $R$ be a domain and $\mathfrak{a}, \mathfrak{b}$ nonzero ideals. Show that if $\mathfrak{a} \mathfrak{b}$ is invertible, then $\mathfrak{a}$ and $\mathfrak{b}$ are invertible. Deduce that $\mathrm{Bl}_{\mathfrak{a} \mathfrak{b}} \operatorname{Spec} R$ dominates $\mathrm{Bl}_{\mathfrak{a}} \operatorname{Spec} R$. Hint: $\mathfrak{a} \cdot (f^{-1} \mathfrak{b}) = R$ for $\mathfrak{a} \mathfrak{b} = (f)$, and use the universal property of the blowup.
3. Show that case (c) of Corollary 12.23.7 is a case of case (d). Give an example of a closed subset of $U_1$ that is not closed in $V_1$. Hint: the closed points of a variety are dense in each closed subset. For the example, take $V(\tau_1) \setminus \{p_1\}$ in Example 12.8.14.
4. Let $V$ be a regular variety of dimension $n \ge 2$ and $c \in V$ a closed point. Show directly that $\mathrm{Bl}_c V \to V$ is not an isomorphism over any open neighborhood of $c$. Hint: the ideal $\mathfrak{m}_c$ has height $n$, and an invertible ideal of a local domain is principal.
5. In Proposition 12.23.11, part 2, check that $A \setminus \tilde U_2 = B$, and that $L \subseteq \tilde U_2$. Hint: $h^{-1}(A)$ and $h^{-1}(L)$ consist of regular points of $Y$.
6. Show that $\alpha(L)$ does not depend on the choice in Step 2, but that $\alpha(B)$ can depend on it. Hint: Lemma 12.23.5, part 4, for the first claim. For the second, in Example 12.8.14 the join is $V_0$, which is toric, so Proposition 12.23.25, part 3, Route 1, gives a choice in the wide sense with $B = \emptyset$. Compare it with the choice $J = \mathcal{O}$, where $z \in B$.
7. Show that if the join $\Gamma$ of Step 1 is regular, then Proposition 12.23.20 applies with $X_1 = \Gamma$, and that $V_2 = \Gamma$. Hint: take $\rho = \mathrm{id}$.
8. In Example 12.8.14, show that the closure of $V(\tau_1) \setminus \{p_1\}$ in $V_1$ contains $p_1$. Hint: $V(\tau_1)$ is an irreducible curve, and a nonempty open subset of an irreducible space is dense.

### What this section does not prove

- It does not prove item 5 of Problem 12.20.20, and it gives no counterexample to it.
- It does not prove the converse of Corollary 12.23.13, part 2: we do not know that $\mathrm{K2}^\natural$ gives a $\mathrm{Fund}_4$ model of a Construction pair with the isomorphism clause.
- It does not prove that some run of the repair loop stops for each triple (Remark 12.23.24).
- It does not prove that the freedom in Step 2 removes the configuration of Theorem 12.23.6 (Problem 12.23.28, part 2).
- It does not give a test triple for item 5 (Problem 12.23.28, part 3).
- It does not use the results of the research note of this project on Step 2. That note has not been refereed.
- It does not prove the cited results: [CLS, Theorem 11.1.9], [Liu, Theorem 8.1.19], [Mat, Theorem 11.3], [Hir64], [CP08], [CP09], [CP19], and the facts of [Har] that it uses. It reports the literature of Remark 12.23.27 only at the level of statements and abstracts.
- No item of this section is in Lean.

### Status

- Lemmas 12.23.1, 12.23.4, 12.23.5, 12.23.14 and 12.23.16, Propositions 12.23.3, 12.23.8, 12.23.11, 12.23.12, 12.23.15, 12.23.18, 12.23.20 and 12.23.22, and Corollary 12.23.13, part 2, are proved here.
- Theorem 12.23.6, Corollary 12.23.7, Corollary 12.23.13, part 1, and Proposition 12.23.25 are proved here, as implications. The parts that assert the existence of Construction pairs, or that pass from K2 to $\mathrm{K2}^\natural$, are conditional on K1. Proposition 12.23.25, part 2, uses [Hir64], and part 3 uses [CLS, Theorem 11.1.9].
- Remarks 12.23.9, 12.23.17, 12.23.19, 12.23.21, 12.23.23, 12.23.24, 12.23.26 and 12.23.27 are remarks. The heuristics in them are marked as such.
- Problem 12.23.28 is open.
- The section comes from the research note "Problem 12.20.20, item 5: does $\mathrm{Fund}_4$ give $\mathrm{K2}^\natural$ for the pairs of Construction 12.7.11?" of this project and from its referee report. One referee has checked the proofs. No outside expert has read them yet. The section uses only the items that the report marks as safe, with the fixes that it asks for.
- We made these corrections to the note, after its referee report. (1) The set $Z_\alpha$ is the non-isomorphism locus of $\alpha$, so it depends only on the choice in Step 2 (Proposition 12.23.3). (2) Proposition 12.23.12 is stated in its "if" form only, and the words "equivalent" and "if and only if" are removed from Corollary 12.23.13, from the introduction and from Problem 12.23.28. The case $B = \emptyset$ needs no $\mathrm{Fund}_4$ (Corollary 12.23.13, part 1). (3) Proposition 12.20.10, part 1, is used for admissible pairs through Lemma 12.23.14, whose proof uses only properties 1 to 4 of Definition 3.67.1. (4) Corollary 12.23.7 says that cases (a) and (b) are known, and that case (c) is a case of case (d). (5) Section 5.2 (c) of the note, the conclusion of its Proposition 6.1, the end of its Section 6.2 and the corresponding part of its summary are remarks (Remarks 12.23.19, 12.23.23 and 12.23.24). (6) The toric case is proved by the two routes of the report (Proposition 12.23.25, part 3). (7) The wide convention in Step 2 is stated (Definition 12.23.2), with the places where it is used. (8) The literature is corrected: Eckl's paper was withdrawn, Matsuki's erratum is by Matsuki alone and names Proposition 7.8 and Section 7, the hypotheses of [AT19, Theorem 1.3.3] are stated, Machacek's paper is cited with its journal, [DSK11] says "open in general", and [Mat00a] expounds the proof of weak factorization. (9) Proposition 12.23.8 replaces the caveat of the note's Remark 1 by a check on $\alpha$ alone.
- In the note, Lemma 2.1 is Lemma 12.23.1 and Definition 12.23.2, Lemma 2.2 is Lemma 12.23.4, and Lemma 2.3 is Lemma 12.23.5. Theorem 3.1 is Theorem 12.23.6, with Proposition 12.23.3 from the report, and Corollary 3.2 is Corollary 12.23.7. The remarks after Corollary 3.2 are Proposition 12.23.8 and Remark 12.23.9. Proposition 2.7 of the earlier note on (A$^\natural$) is Proposition 12.23.11. Proposition 4.1 is Proposition 12.23.12, Corollary 4.2 is Corollary 12.23.13, Proposition 4.3 is Proposition 12.23.15, with Lemma 12.23.14, Lemma 4.4 is Lemma 12.23.16, and Remark 4.5 is Remark 12.23.17. Proposition 5.1 is Proposition 12.23.18, Section 5.2 is Remark 12.23.19, and its item (d), in the sharper form of the report, is Proposition 12.23.20. Definition 5.3 and Proposition 5.4 are Remark 12.23.21. Proposition 6.1 is Proposition 12.23.22 and Remark 12.23.23, Section 6.2 is Remark 12.23.24, Proposition 6.3 is Proposition 12.23.25, and Remark 6.4 is Remark 12.23.26. Section 7 is Remark 12.23.27, and the open items of Section 8 are Problem 12.23.28.

### Notes and references

- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter II, Proposition 7.14 (the universal property of the blowup), in Lemmas 12.23.1 and 12.23.4; Theorem 7.17 (a projective birational morphism is a blowup), cited through Corollary 12.32.14, in Lemma 12.23.4 and Proposition 12.23.20; Proposition 7.10(b) and Exercise 4.9 (projective morphisms), in Propositions 12.23.20 and 12.23.25; Exercise 3.8 (the universal property of the normalization), in Proposition 12.23.15; Exercise 4.5 (the uniqueness of centers on a separated scheme), in Proposition 12.23.22.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves (2002). Used: Theorem 8.1.19, the blowup of a regular scheme along a regular closed subscheme is regular, in Proposition 12.23.18; Theorem 8.1.24, a projective birational morphism onto a quasi-projective scheme over a Noetherian ring is a blowup, in Lemma 12.23.4 and Proposition 12.23.20.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 11.3 (an invertible ideal of a local domain is principal), in Lemma 12.23.1 and Proposition 12.23.18; Krull's principal ideal theorem, in Propositions 12.23.8 and 12.23.18.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties (2011). Used: Theorem 11.1.9 (regular refinements by star subdivisions that keep the regular cones), in Proposition 12.23.25, part 3. It is not in the map of the project.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero, Ann. of Math. 79 (1964). Used through Volume 2, Theorem 1.1.3, in Proposition 12.23.25, part 2.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Used: the projective resolution with an isomorphism over the regular locus, as stated in the abstract, in Remark 12.23.26.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Used: with [CP08], in Remark 12.23.26.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Theorem 1.1 (through Theorem 7.7.19) and Proposition 4.4 (principalization of regular excellent schemes of dimension 3), in Remark 12.23.26.
- [AKMW02] D. Abramovich, K. Karu, K. Matsuki and J. Włodarczyk, Torification and factorization of birational maps, J. Amer. Math. Soc. 15 (2002), no. 3, 531-572, arXiv:math/9904135. Used: Theorem 0.1.1, Conjecture 0.2.1 and Section 0.5, in Remarks 12.23.23 and 12.23.27.
- [Wlo03] J. Włodarczyk, Toroidal varieties and the weak factorization theorem, Invent. Math. 154 (2003), 223-331, arXiv:math/9904076. Used: the introduction, in Remark 12.23.27.
- [AT19] D. Abramovich and M. Temkin, Functorial factorization of birational maps for qe schemes in characteristic 0, Algebra Number Theory 13 (2019), 379-424, arXiv:1606.08414. Used: Theorem 1.2.1, Theorem 1.3.3, part 2, Theorem 1.4.1 and Hypothetical Statements 2.2.13 and 2.3.6, in Remark 12.23.23; Section 1.2, in Remark 12.23.27.
- [Oda88] T. Oda, Convex Bodies and Algebraic Geometry, Springer, 1988, Section 1.6. Used: the statement of the conjecture, in Remark 12.23.27.
- [Mor96] R. Morelli, The birational geometry of toric varieties, J. Algebraic Geom. 5 (1996), 751-782. Used: in Remark 12.23.27.
- [AMR99] D. Abramovich, K. Matsuki and S. Rashid, A note on the factorization theorem of toric birational maps after Morelli and its toroidal extension, Tohoku Math. J. (2) 51 (1999), 489-537, arXiv:math/9803126. Used: Section 7, in Remark 12.23.27.
- [Mat00] K. Matsuki, Correction: A note on the factorization theorem of toric birational maps after Morelli and its toroidal extension, Tohoku Math. J. (2) 52 (2000), 629-631, arXiv:math/0006038. Used: in Remark 12.23.27, for the failure of Proposition 7.8 of [AMR99] and of the strong factorization of its Section 7.
- [Mat00a] K. Matsuki, Lectures on factorization of birational maps, arXiv:math/0002084. Used: in Remark 12.23.27, as an exposition of the proof of weak factorization of [AKMW02].
- [Eck01] T. Eckl, On the strong factorization of toric birational maps, arXiv:math/0104262, version 1, withdrawn by the author on 7 May 2001. Used: in Remark 12.23.27, as a withdrawn paper. It is not in the map of the project.
- [Kar03] K. Karu, Local strong factorization of toric birational maps, J. Algebraic Geom. 14 (2005), no. 1, 165-175, arXiv:math/0303148. Used: in Remark 12.23.27.
- [DSK11] S. Da Silva and K. Karu, On Oda's strong factorization conjecture, Tohoku Math. J. 63 (2011), 163-182, arXiv 0911.4693. Used: in Remark 12.23.27, for the status of the conjecture in dimension at least 3.
- [Mac21] J. Machacek, Strong factorization and the braid arrangement fan, Tohoku Math. J. (2) 73 (2021), 99-104, arXiv 1807.05475. Used: in Remark 12.23.27.
- [Cut04] S. D. Cutkosky, Strong toroidalization of birational morphisms of 3-folds, arXiv:math/0412497. Used: Corollary 1.5, in Remark 12.23.27. It is not in the map of the project.
