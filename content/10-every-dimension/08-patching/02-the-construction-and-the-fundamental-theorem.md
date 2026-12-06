---
title: "The construction and the fundamental theorem"
nodes: [SG000000CC, SG000000C9, SG000000C6]
sources: [Cut09, Har, Liu, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The construction and the fundamental theorem

This section proves the sub-target G8.2 in every dimension: weak principalization in dimension $n$ and the closure condition $(\mathrm{A}^{\mathrm{w}})$ give $\mathrm{Fund}_n$ (Theorem 8.2.6). The proof is the proof of Cutkosky of [Cut09, Theorem 15.1], in the form of Volume 9, Theorem 12.7.13, with $4$ replaced by $n$. We list each tool that the proof uses and check that none of them depends on the dimension. The dimension enters only through the two hypotheses. We also prove the chain criterion, which turns $(\mathrm{A}^{\mathrm{w}})$ into a finite combinatorial condition on the components of a fundamental locus (Theorem 8.2.5). Section 8.3 uses it to show that most of $(\mathrm{A}^{\mathrm{w}})$ holds automatically. We did not run Lean for this section.

### Principalization in dimension $n$

Let $U$ be a regular variety and $I \subseteq \mathcal{O}_U$ a nonzero coherent ideal. Since the local rings of $U$ are factorial [Mat, Theorem 20.3], we can write $I = \mathcal{O}_U(-D) \cdot I'$ with $D$ an effective divisor and $V(I')$ of codimension at least 2. The non-invertible locus of $I$ is $V(I')$ (Volume 9, Lemma 12.7.9). The proof of that lemma has no hypothesis on the dimension.

**Definition 8.2.1 (three forms of principalization).** Let $k$ be a field, $p$ its characteristic and $n \ge 2$. Let $U$ be a regular quasi-projective variety of dimension $n$ over $k$ and $I = \mathcal{O}_U(-D) I'$ a nonzero coherent ideal as above.

1. $\mathrm{Princ}^{\mathrm{w}}(p, n)$ over $k$, weak principalization: for each such $(U, I)$ there is a projective birational morphism $\sigma \colon W \to U$ with $W$ regular, $I \mathcal{O}_W$ invertible, and $\sigma$ an isomorphism over $U \setminus V(I')$.
2. $\mathrm{Princ}^{\mathrm{bl}}(p, n)$ over $k$: for each such $(U, I)$ there is such a $\sigma$ that is a composite of blowups along regular centers, each of which maps into $V(I')$.
3. $\mathrm{Princ}^{\mathrm{st}}(p, n)$ over $k$, strong principalization: for each such $(U, I)$ there is a composite $U = S_0 \leftarrow S_1 \leftarrow \dots \leftarrow S_r = W$ of blowups along regular integral closed centers $Y_j \subseteq S_j$, with $Y_j$ contained in the locus where $I \mathcal{O}_{S_j}$ is not invertible, such that $I \mathcal{O}_W$ is invertible.

Node: SG000000CC · Lean: `Singularity.WeakPrincipalizationFourQP`

The Lean name is part 1 for $n = 4$, over every field (Volume 9, Definition 12.7.10). The forms for every $n$ are planned in tamnd/singularity-lean#1284. For $n = 4$, part 1 is the kernel K1 of Volume 9, Conjecture 12.1.9. For $n = 3$, part 3 holds for every regular excellent scheme of dimension 3 (Theorem 8.4.1).

**Lemma 8.2.2 (the three forms).** $\mathrm{Princ}^{\mathrm{st}}(p, n) \Rightarrow \mathrm{Princ}^{\mathrm{bl}}(p, n) \Rightarrow \mathrm{Princ}^{\mathrm{w}}(p, n)$, over each field.

Lean: not in Lean.

Status: proved here.

*Proof.* Let $U = S_0 \leftarrow \dots \leftarrow S_r = W$ be a strong principalization of $I = \mathcal{O}_U(-D) I'$. Over $U \setminus V(I')$ the ideal $I$ is invertible, and the pullback of an invertible ideal is invertible. So, by induction on $j$, each $S_j \to U$ is an isomorphism over $U \setminus V(I')$, and each center $Y_j$, which lies in the non-invertible locus of $I \mathcal{O}_{S_j}$, maps into $V(I')$. This is the first arrow. For the second arrow, the blowup of a regular scheme along a regular center is regular, so $W$ is regular. Each blowup is projective and birational, and $U$ is quasi-projective, so the composite is projective [Har, Chapter II, Exercise 4.9]. It is an isomorphism over $U \setminus V(I')$, because each center maps into $V(I')$. $\square$

### The construction

We fix the data of the proof. The construction is Volume 9, Construction 12.7.11, with $4$ replaced by $n$. Volume 9, Lemmas 12.7.6 to 12.7.9, which the construction uses, have no hypothesis on the dimension in their statements or proofs: a projective birational morphism onto a regular quasi-projective variety that is an isomorphism off a closed set $G$ of codimension at least 2 is a blowup $\mathrm{Bl}_J$ with $V(J) \subseteq G$ (Lemma 12.7.6); an ideal on an open set extends to the whole variety (Lemma 12.7.7); the normalized join of two models is locally the source where the birational map is a morphism (Lemma 12.7.8); and the divisorial decomposition above (Lemma 12.7.9).

**Construction 8.2.3 (the models $V_2$ and $V_3$).** Let $k$ be a field, $n \ge 2$, assume $\mathrm{Princ}^{\mathrm{w}}(p, n)$ over $k$, and let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_n(k)$, with function field $K$. Put $U_i = \mathrm{Reg}\, V_i$ for $i = 0, 1$. Each $U_i$ is open in a projective variety, so it is a regular quasi-projective variety of dimension $n$.

Step 1. Let $\Gamma$ be the join of $V_0$ and $V_1$, the closure of the graph of $V_0 \dashrightarrow V_1$. The projection $\Gamma \to V_0$ is projective and birational, so $\Gamma \cong \mathrm{Bl}_I V_0$ for a nonzero coherent ideal $I$ [Har, Chapter II, Theorem 7.17], [Liu, Theorem 8.1.24].

Step 2. Apply $\mathrm{Princ}^{\mathrm{w}}$ to $I|_{U_0}$. It gives a regular $W_0 = \mathrm{Bl}_J U_0$ with $I \mathcal{O}_{W_0}$ invertible. Choose a coherent ideal $J'$ on $V_0$ with $J'|_{U_0} = J$ (Volume 9, Lemma 12.7.7). Any such choice is allowed: this is Step 2 *in the wide sense* of Volume 9, Definition 12.23.2. Put $X_1 = \mathrm{Bl}_{J'} V_0$, and let $\pi \colon V_2 \to V_0$ be the normalization of $\mathrm{Bl}_{I \mathcal{O}_{X_1}} X_1$. Then $V_2$ is a normal projective model, $\pi^{-1}(U_0) \cong W_0$ is regular, and $\pi$ factors through $\Gamma$ by the universal property of the blowup [Har, Chapter II, Proposition 7.14]. Let $\alpha \colon V_2 \to V_1$ be the composite $V_2 \to \Gamma \to V_1$. It is projective and birational, so $V_2 \cong \mathrm{Bl}_{\mathcal{K}} V_1$ for a coherent ideal $\mathcal{K}$.

Step 3. Put $A = \alpha^{-1}(U_1) = \mathrm{Bl}_{\mathcal{K}|_{U_1}} U_1$. Apply $\mathrm{Princ}^{\mathrm{w}}$ (or $\mathrm{Princ}^{\mathrm{st}}$, if it is available) to $\mathcal{K}|_{U_1}$. It gives a regular $W_1 = \mathrm{Bl}_H U_1$ with $\mathcal{K} \mathcal{O}_{W_1}$ invertible, and a morphism $\tau \colon W_1 \to A$ over $U_1$. Let $H^\sharp$ be an extension of $H$ to $V_1$, and let $\beta \colon V_3 \to V_1$ be the normalization of $\mathrm{Bl}_{H^\sharp} V_1$. Then $V_3$ is a normal projective model, $\beta^{-1}(U_1) \cong W_1$, and the birational map $\gamma \colon V_3 \dashrightarrow V_2$ is the morphism $\tau$ on $\beta^{-1}(U_1)$.

Step 4. Put $U_2 = \mathrm{Reg}\, V_2$, let $L = \{c_{V_2}(\nu) : \nu \in N,\ c_{V_1}(\nu) \in \mathrm{Sing}\, V_1\}$, let $\Phi \subseteq V_2$ be the fundamental locus of $\gamma^{-1} \colon V_2 \dashrightarrow V_3$, and put $B = A \setminus U_2$, the singular points of $V_2$ over $\mathrm{Reg}\, V_1$.

Lean: the data of the construction for $n = 4$ is `Singularity.T8KernelsQP.IsCutkoskyDataProjective`, with all models projective (Volume 9, Theorem 12.7.13). The form for every $n$ is planned in tamnd/singularity-lean#1284.

The construction has four properties that the rest of the chapter uses.

- (P1) $L \subseteq U_2$. Let $\nu \in N$ with $c_{V_1}(\nu) \in \mathrm{Sing}\, V_1$. Then $c_{V_0}(\nu)$ is regular, because $\nu \in N$, so $c_{V_0}(\nu) \in U_0$, and $c_{V_2}(\nu) \in \pi^{-1}(U_0) \cong W_0$, which is regular.
- (P2) $\alpha(L) \subseteq \mathrm{Sing}\, V_1$, because birational morphisms send centers to centers (Volume 9, Proposition 12.2.13).
- (P3) $\gamma = \tau$ is a morphism on $\beta^{-1}(U_1)$, and $\beta^{-1}(U_1)$ is regular.
- (P4) $\Phi$ has codimension at least 2 in $V_2$ (Volume 9, Theorem 12.2.24), because $V_2$ is normal and $V_3$ is projective.

### The closure condition and the chain criterion

**Definition 8.2.4 (the closure condition).** For one run of Construction 8.2.3, the condition $(\mathrm{A}^{\mathrm{w}})$ is: there is an open set $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$ and
$$\overline{\Phi \cap \tilde U_2} \cap A \subseteq \tilde U_2,$$
where the closure is taken in $V_2$. The statement $(\mathrm{A}^{\mathrm{w}})_n(k)$ is: for each triple $(V_0, V_1, N)$ over $k$ in dimension $n$, some run of the construction, that is, some choice in Steps 2 and 3, satisfies $(\mathrm{A}^{\mathrm{w}})$.

Node: SG000000C9 · Lean: `Singularity.T8FundamentalRoute.WeakPatchingCondition`

The Lean name is the condition for the models of Zariski in dimension 4 (Volume 9, Definition 12.7.12). For $n = 4$, $(\mathrm{A}^{\mathrm{w}})_4(k)$ is the kernel K2 of Volume 9, Conjecture 12.1.10. The set $\Phi \cap \tilde U_2$ is the part of the fundamental locus that the next step removes by a blowup over $\tilde U_2$. The condition says that the closure of this part does not reach a point over $\mathrm{Reg}\, V_1$ outside $\tilde U_2$, where that blowup would not be controlled.

**Theorem 8.2.5 (the chain criterion).** Let $X$ be a topological space, $A \subseteq X$, $U \subseteq X$ open and $L \subseteq U$. Let $\Gamma_1, \dots, \Gamma_m$ be closed sets, each the closure of a point $\eta_i$, and put $\Phi = \Gamma_1 \cup \dots \cup \Gamma_m$. Write $i \to j$, a *link*, if $\Gamma_i \cap \Gamma_j \cap A \ne \emptyset$. A *bad chain* is a sequence $i_0, \dots, i_s$ with $s \ge 0$ such that $\Gamma_{i_0} \cap L \ne \emptyset$, $i_t \to i_{t+1}$ for each $t < s$, and $\Gamma_{i_s} \cap (A \setminus U) \ne \emptyset$. Then the following are equivalent:

1. there is an open set $\tilde U$ with $L \subseteq \tilde U \subseteq U$ and $\overline{\Phi \cap \tilde U} \cap A \subseteq \tilde U$;
2. there is no bad chain.

Lean: `Singularity.weakPatching_iff_not_hasBadChain` (proved in Lean, for a finite index type).

Status: proved here, and in Lean. This is Volume 9, Theorem 12.7.15.

*Proof.* We use one fact: if $q \in \overline{\{\eta\}}$ and $q$ lies in an open set $O$, then $\eta \in O$, because otherwise $\eta$ lies in the closed set $X \setminus O$, and so does $q$.

(1 gives 2.) Let $\tilde U$ be as in statement 1 and suppose that $i_0, \dots, i_s$ is a bad chain. We show by induction on $t$ that $\eta_{i_t} \in \tilde U$. For $t = 0$, take $q \in \Gamma_{i_0} \cap L \subseteq \tilde U$ and apply the fact. If $\eta_{i_t} \in \tilde U$, then $\Gamma_{i_t} \subseteq \overline{\Phi \cap \tilde U}$. Take $q \in \Gamma_{i_t} \cap \Gamma_{i_{t+1}} \cap A$. Then $q \in \overline{\Phi \cap \tilde U} \cap A \subseteq \tilde U$, so $\eta_{i_{t+1}} \in \tilde U$ by the fact. At the end, $\Gamma_{i_s} \subseteq \overline{\Phi \cap \tilde U}$. Take $b \in \Gamma_{i_s} \cap (A \setminus U)$. Then $b \in \overline{\Phi \cap \tilde U} \cap A \subseteq \tilde U \subseteq U$, a contradiction.

(2 gives 1.) Let $R$ be the set of the indices $i$ that are reached by a sequence $i_0 \to i_1 \to \dots \to i_t = i$ with $\Gamma_{i_0} \cap L \ne \emptyset$. Put $\tilde U = U \setminus \bigcup_{j \notin R} \Gamma_j$. It is open, because the union is finite. If $q \in L \cap \Gamma_j$, then $j \in R$, so $L \subseteq \tilde U$. The points of $\Phi \cap \tilde U$ lie in $\bigcup_{i \in R} \Gamma_i$, which is closed, so $\overline{\Phi \cap \tilde U} \subseteq \bigcup_{i \in R} \Gamma_i$. Let $q \in \Gamma_i \cap A$ with $i \in R$. If $q \notin U$, then the sequence that reaches $i$ is a bad chain, which is excluded. So $q \in U$. If $q \in \Gamma_j$ for some $j$, then $q \in \Gamma_i \cap \Gamma_j \cap A$, so $i \to j$ and $j \in R$. So $q$ lies in no $\Gamma_j$ with $j \notin R$, and $q \in \tilde U$. $\square$

In Construction 8.2.3 take $X = V_2$, $U = U_2$, the $\Gamma_i$ the irreducible components of $\Phi$ with their generic points, and $A = \alpha^{-1}(U_1)$. Then statement 1 is $(\mathrm{A}^{\mathrm{w}})$, and $A \setminus U = B$. The space $V_2$ is Noetherian, so $\Phi$ has finitely many components.

### The fundamental theorem in dimension $n$

**Theorem 8.2.6 (G8.2 in every dimension).** Let $k$ be a field and $n \ge 2$. Assume $\mathrm{Princ}^{\mathrm{w}}(p, n)$ over $k$, and let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_n(k)$. If some run of Construction 8.2.3 satisfies $(\mathrm{A}^{\mathrm{w}})$, then the conclusion of $\mathrm{Fund}_n$ holds for $(V_0, V_1, N)$. Hence $\mathrm{Princ}^{\mathrm{w}}(p, n)$ and $(\mathrm{A}^{\mathrm{w}})_n(k)$ give $\mathrm{Fund}_n(k)$.

Node: SG000000C6 · Lean: `Singularity.T8KernelsQP.fundamentalPairProjective_of_kernelTwoProjective`

Status: proved here, given cited standard results. The Lean name is the theorem for $n = 4$ with projective models, proved in Lean from the removal step `Singularity.T8KernelsQP.RemovalStepProjective` (Volume 9, Theorem 12.7.13). The form for every $n$ is planned in tamnd/singularity-lean#1285.

*Proof.* Fix a run of the construction and an open set $\tilde U_2$ as in $(\mathrm{A}^{\mathrm{w}})$. Put $G = \Phi \cap \tilde U_2$, and let $\bar G$ be its closure in $V_2$.

Step 5 (removal of the fundamental locus over $\tilde U_2$). The set $\tilde U_2$ is open in $V_2$ and lies in $U_2$, so it is a regular quasi-projective variety of dimension $n$. The set $G$ is closed in $\tilde U_2$ and has codimension at least 2 by (P4). Let $Z_2$ be the join of $\tilde U_2$ and $V_3$. The projection $Z_2 \to \tilde U_2$ is projective and birational, because $V_3$ is projective, and it is an isomorphism over $\tilde U_2 \setminus G$, because the map $V_2 \dashrightarrow V_3$ is a morphism there. By Volume 9, Lemma 12.7.6, $Z_2 \cong \mathrm{Bl}_{J_2} \tilde U_2$ with $V(J_2) \subseteq G$. Write $J_2 = \mathcal{O}(-D_2) J_2'$. Then $V(J_2') \subseteq G$. Apply $\mathrm{Princ}^{\mathrm{w}}(p, n)$ to $J_2$. It gives a projective birational $W_2 \to \tilde U_2$ with $W_2$ regular, $J_2 \mathcal{O}_{W_2}$ invertible, and an isomorphism over $\tilde U_2 \setminus G$. By the universal property of the blowup, $W_2 \to \tilde U_2$ factors through $Z_2$, so $W_2 \to Z_2 \to V_3$ is a morphism. Lemma 12.7.6 applies again, and $W_2 \cong \mathrm{Bl}_{H_2} \tilde U_2$ with $V(H_2) \subseteq G$. Let $H_2'$ be the extension of $H_2$ to $V_2$ of Volume 9, Lemma 12.7.7, part 2, which is the unit ideal off $\bar G$, and let $\delta \colon V_4 \to V_2$ be the normalization of $\mathrm{Bl}_{H_2'} V_2$. Then $V_4$ is a normal projective model, $\delta^{-1}(\tilde U_2) \cong W_2$ is regular, the map $V_4 \dashrightarrow V_3$ is a morphism on $\delta^{-1}(\tilde U_2)$, and $\delta$ is an isomorphism over $V_2 \setminus \bar G$.

Step 6 (the final model). Let $W$ be the normalization of the join of $V_4$ and $V_3$. It is a normal projective model, and it dominates $V_4$, $V_2$, $V_0$, $V_3$ and $V_1$. Let $\nu \in N$, let $p_i$ be the center of $\nu$ on $V_i$ for $1 \le i \le 4$, and let $p_W$ be its center on $W$. These centers exist, because the models are projective, and the morphisms send them to each other. There are three cases.

- (a) $p_1 \in \mathrm{Sing}\, V_1$. Then $p_2 \in L \subseteq \tilde U_2$, so $p_4 \in \delta^{-1}(\tilde U_2)$, which is regular, and the map $V_4 \dashrightarrow V_3$ is a morphism on this open set. By Volume 9, Lemma 12.7.8, $\mathcal{O}_{W, p_W} \cong \mathcal{O}_{V_4, p_4}$, which is regular.
- (b) $p_1 \in U_1$ and $p_2 \in \tilde U_2$. The argument of case (a) applies.
- (c) $p_1 \in U_1$ and $p_2 \notin \tilde U_2$. Then $p_2 \in A \setminus \tilde U_2$, so $p_2 \notin \bar G$ by $(\mathrm{A}^{\mathrm{w}})$. So $\delta$ is an isomorphism over a neighborhood $O_2$ of $p_2$. The point $p_3$ lies in the regular open set $\beta^{-1}(U_1)$, and $\gamma$ is a morphism there with $\gamma(p_3) = p_2$ (P3). On the open neighborhood $O_3 = \beta^{-1}(U_1) \cap \gamma^{-1}(O_2)$ of $p_3$ the map $V_3 \dashrightarrow V_4$ is the morphism $(\delta|_{\delta^{-1}(O_2)})^{-1} \circ \gamma$. By Lemma 12.7.8 with the roles exchanged, $\mathcal{O}_{W, p_W} \cong \mathcal{O}_{V_3, p_3}$, which is regular.

So each $\nu \in N$ has a regular center on $W$. $\square$

**Remark 8.2.7 (the tools, and where the dimension enters).** The proof uses: [Har, Chapter II, Theorem 7.17] and [Liu, Theorem 8.1.24], that a projective birational morphism onto a quasi-projective variety is a blowup; Volume 9, Lemmas 12.7.6 to 12.7.9; Volume 9, Theorem 12.2.24, that the fundamental locus of a rational map from a normal variety to a proper one has codimension at least 2; Volume 9, Proposition 12.2.13, that morphisms of models send centers to centers; and $\mathrm{Princ}^{\mathrm{w}}(p, n)$ three times, in Step 2 for $I|_{U_0}$, in Step 3 for $\mathcal{K}|_{U_1}$, and in Step 5 for $J_2$. Step 5 uses the isomorphism clause and the projectivity of the output. None of the cited results has a hypothesis on the dimension. So the dimension enters only through $\mathrm{Princ}^{\mathrm{w}}(p, n)$ and $(\mathrm{A}^{\mathrm{w}})$. The proof uses no property of $k$, so it holds over every field. The form with a finite subset $N_0 \subseteq N$ (Volume 9, Theorem 12.7.13, part 2) holds in dimension $n$ with the same proof.

**Example 8.2.8 (a regular second model).** Assume $\mathrm{Princ}^{\mathrm{w}}(p, n)$ over $k$, and let $V_1$ be regular. Then $U_1 = V_1$ and $L = \emptyset$, and $\tilde U_2 = \emptyset$ satisfies $(\mathrm{A}^{\mathrm{w}})$. So Theorem 8.2.6 gives, for every normal projective model $V_0$, a normal projective model $W$ that dominates $V_0$ and $V_1$ on which every valuation has a regular center, so a regular $W$. In other words, under $\mathrm{Princ}^{\mathrm{w}}(p, n)$, $\mathrm{Reg}_n(k)$ gives $\mathrm{Res}^{\mathrm{pr}}_n(k)$. The closure condition matters only when both models are singular, and only at the valuations whose center on $V_1$ is singular.

### Exercises

1. Let $U$ be a regular variety and $I$ a nonzero coherent ideal. Show that $I$ is invertible at $x$ if and only if $I'_x = \mathcal{O}_{U, x}$, with $I = \mathcal{O}_U(-D) I'$ as above.
2. Show that a composite of blowups along regular centers can be an isomorphism over $U \setminus V(I')$ and still not satisfy part 3 of Definition 8.2.1. (Blow up a closed point where $I$ is already invertible.)
3. In the chain criterion, show that the set $\tilde U$ of the proof (2 gives 1) is the largest open set that satisfies statement 1 and is contained in $U \setminus \bigcup_{j \notin R} \Gamma_j$. Is it the largest open set that satisfies statement 1?
4. Give a space $X$ with three closed sets $\Gamma_1, \Gamma_2, \Gamma_3$ and sets $A$, $U$, $L$ such that there is a bad chain of length $s = 2$ and none of length $0$ or $1$.
5. Prove (P4) from the fact that a rational map from a normal variety to a proper variety is defined at each point of codimension 1.
6. In case (c) of Step 6, which hypothesis fails if $p_2 \in \bar G$? Give the point where the proof breaks.

### What this section does not prove

- It does not prove $\mathrm{Princ}^{\mathrm{w}}(p, n)$ or $(\mathrm{A}^{\mathrm{w}})_n(k)$ for any $n \ge 4$ in positive characteristic.
- It does not prove that the choice in Step 2 or Step 3 can be made so that $(\mathrm{A}^{\mathrm{w}})$ holds. Section 8.4 shows that some choices fail.

### Status

- Definitions 8.2.1 and 8.2.4 and Construction 8.2.3 are definitions.
- Lemma 8.2.2 is proved here.
- Theorem 8.2.5 is proved here and in Lean (Volume 9, Theorem 12.7.15).
- Theorem 8.2.6 is proved here, given cited standard results; for $n = 4$ it is Volume 9, Theorem 12.7.13, and is proved in Lean in its projective form from the removal step.
- Remark 8.2.7 and Example 8.2.8 are proved here.
- The forms for every $n$ are planned in tamnd/singularity-lean#1284 and #1285.

### Notes and references

- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127, arXiv:math/0606530. Used: the proof of Theorem 15.1, which is the model for Construction 8.2.3 and Theorem 8.2.6.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, Theorem 7.17, Proposition 7.14, Exercise 4.9.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves, Oxford University Press (2002). Used: Theorem 8.1.24.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 20.3.
- The other inputs are Volume 9, Lemmas 12.7.6 to 12.7.9, Theorem 12.2.24, Proposition 12.2.13, Definition 12.23.2 and Theorems 12.7.13 and 12.7.15.
