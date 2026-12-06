---
title: "The step form and regular models"
nodes: [SG0000001J, SG000000BS, SG000000BQ]
sources: [CP19, Har, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The step form and regular models

This section does two things. First, it replaces the family of statements $\mathrm{Patch}(p, n)$ by a family of step statements $\mathrm{PatchStep}(p, n)$, one for each $n \ge 4$, that an induction on the dimension can use (Lemma 8.1.3). Second, it proves the sub-target G8.1 in every dimension and over every field: local uniformization in dimension $n$ and the fundamental theorem $\mathrm{Fund}_n$ give a regular projective model of each function field and a projective regular modification of each projective variety (Theorem 8.1.5). This is Volume 9, Theorem 12.7.2, with $4$ replaced by $n$ and with the words "algebraically closed" removed. The proof is the same proof, and we write it out so that the reader can check that it uses the dimension nowhere. Under local uniformization, $\mathrm{Fund}_n$ is then the same as projective regular modification in dimension $n$ (Proposition 8.1.6). So the whole weight of G8 beyond local uniformization sits in $\mathrm{Fund}_n$ and in the isomorphism over the regular locus. Sections 8.2 to 8.5 treat these. We did not run Lean for this section.

### Setting

A *variety* over a field $k$ is an integral separated scheme of finite type over $k$. A *model* of a function field $K/k$ is a variety with function field $K$. For a valuation $\nu$ of $K/k$ and a model $V$, the *center* $c_V(\nu)$ is the point of $V$ whose local ring $\nu$ dominates, if it exists. On a separated model the center is unique if it exists, and on a proper model it exists, by the valuative criterion (Volume 9, Proposition 12.2.8). We use the statements of Section 0.1 and Volume 9, Definition 14.1.2:

- $\mathrm{Res}(p, n)$, the Lean `Singularity.ResolutionInDim p n`: each variety $X$ with $\dim X \le n$ over a field of characteristic $p$ has a proper morphism $\pi \colon Y \to X$ with $Y$ regular, $\pi$ an isomorphism over $\mathrm{Reg}\, X$, and $\pi^{-1}(\mathrm{Reg}\, X)$ dense in $Y$;
- $\mathrm{LU}(p, m)$, the Lean `Singularity.LocalUniformizationInDim p m`: for each function field $K/k$ of transcendence degree $m$ over a field of characteristic $p$, each valuation ring $\mathcal{O}_\nu$ of $K$ that contains $k$, and each finite set $Z \subseteq \mathcal{O}_\nu$, there is a finitely generated $k$-algebra $A$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that $A_{\mathfrak{m}_\nu \cap A}$ is regular;
- $\mathrm{Patch}(p, n)$, the Lean `Singularity.T0Statements.PatchInDim p n`: if $\mathrm{LU}(p, m)$ holds for each $m \le n$, then $\mathrm{Res}(p, n)$ holds.

**Definition 8.1.1 (the fundamental theorem and its companions).** Let $k$ be a field and $n \ge 1$.

1. $\mathrm{Fund}_n(k)$: for each function field $K/k$ of transcendence degree $n$ and each pair $V_0$, $V_1$ of normal projective models of $K/k$, let $N$ be the set of the valuations $\nu$ of $K/k$ such that $c_{V_0}(\nu)$ or $c_{V_1}(\nu)$ is a regular point. Then there is a normal projective model $W$, with birational morphisms $W \to V_0$ and $W \to V_1$, such that $c_W(\nu)$ is a regular point for each $\nu \in N$. A triple $(V_0, V_1, N)$ with $N$ a subset of this set is a triple *as in* $\mathrm{Fund}_n(k)$.
2. $\mathrm{Reg}_n(k)$: each function field $K/k$ of transcendence degree $n$ has a regular projective model.
3. $\mathrm{Res}^{\mathrm{pr}}_n(k)$: each projective variety $X$ of dimension $n$ over $k$ has a projective birational morphism $Y \to X$ with $Y$ regular.

Node: SG000000BQ · Lean: `Singularity.FundamentalTheoremInDim`

The Lean statement `Singularity.FundamentalTheoremInDim p n` asks for an algebraically closed field $k$ of characteristic $p$ and uses complete normal models in place of projective ones. The faithful Lean form for one function field in dimension 4 is `Singularity.T8KernelsQP.FundamentalPairProjective`, with projective models (Volume 9, Definition 12.6.1). The Lean statement `Singularity.RegularModificationInDim p n` is a form of part 3 over algebraically closed fields, with a proper morphism in place of a projective one. Part 1 for $n = 4$ is Volume 9, Definition 12.6.1. Since the conclusion of $\mathrm{Fund}_n$ is a property of each valuation separately, the statement for the largest $N$ gives the statement for every subset of it.

### The step form of the patching statement

Volume 9, Remark 14.7.10, notes a defect of the family $\mathrm{Patch}(p, n)$: $\mathrm{Patch}(p, n)$ does not formally give $\mathrm{Patch}(p, n - 1)$, because its hypothesis "$\mathrm{LU}(p, m)$ for each $m \le n$" is stronger than the hypothesis of $\mathrm{Patch}(p, n - 1)$. So an induction on the dimension cannot use the family as it stands. The following form removes the defect.

**Definition 8.1.2 (the step statement).** For a prime $p$ and $n \ge 4$, $\mathrm{PatchStep}(p, n)$ is the statement: if $\mathrm{LU}(p, m)$ holds for each $m \le n$ and $\mathrm{Res}(p, n - 1)$ holds, then $\mathrm{Res}(p, n)$ holds.

Lean: not on main. The statement `PatchStepInDim` and Lemma 8.1.3 are planned in tamnd/singularity-lean#1283.

**Lemma 8.1.3 (the step form).** Let $p$ be a prime and $N \ge 4$. If $\mathrm{PatchStep}(p, n)$ holds for each $n$ with $4 \le n \le N$, then $\mathrm{Patch}(p, n)$ holds for each $n \le N$. Conversely, $\mathrm{Patch}(p, n)$ gives $\mathrm{PatchStep}(p, n)$. So $\mathrm{Patch}(p, n)$ holds for every $n$ if and only if $\mathrm{PatchStep}(p, n)$ holds for every $n \ge 4$.

Node: SG0000001J · Lean: `Singularity.resolution_of_localUniformization_four`

Status: proved here, given the theorem of Cossart-Piltant [CP19, Theorem 1.1]. The Lean name on the Node line is the statement $\mathrm{Patch}(p, 4)$ for every prime $p$. The lemma itself is not in Lean.

*Proof.* The converse is clear: $\mathrm{PatchStep}(p, n)$ has the hypotheses of $\mathrm{Patch}(p, n)$ and one more.

Fix $n \le N$ and assume $\mathrm{LU}(p, m)$ for each $m \le n$. We prove $\mathrm{Res}(p, m)$ for each $m \le n$ by induction on $m$. For $m \le 3$, $\mathrm{Res}(p, m)$ holds with no hypothesis. Indeed, [CP19, Theorem 1.1] gives, for each reduced quasi-excellent separated Noetherian scheme of dimension at most 3, a proper birational morphism from a regular scheme that is an isomorphism over the regular locus. Volume 9, Theorem 2.1.4, states this in the form of `IsResolution`, and a variety over a field is excellent. For $4 \le m \le n$, the hypotheses $\mathrm{LU}(p, m')$ for $m' \le m$ hold, because $m \le n$, and $\mathrm{Res}(p, m - 1)$ holds by induction. So $\mathrm{PatchStep}(p, m)$ gives $\mathrm{Res}(p, m)$. For $m = n$ this is the conclusion of $\mathrm{Patch}(p, n)$. $\square$

**Remark 8.1.4 (where the lower dimension enters).** The induction of Lemma 8.1.3 needs only $\mathrm{PatchStep}$, and $\mathrm{PatchStep}$ is what a proof by induction on the dimension would give. In the route of this chapter (Section 8.5) the hypothesis $\mathrm{Res}(p, n - 1)$ is never used. The open inputs of the route are principalization of ideals, a closure condition and the isomorphism over the regular locus, and all three live in ambient dimension $n$. The only known source of strong principalization in dimension $n$ is embedded resolution of subvarieties of dimension $n - 1$ of regular schemes of dimension $n$ (Section 8.5). That statement is stronger than $\mathrm{Res}(p, n - 1)$, because it asks for an embedding, a boundary and an isomorphism clause.

### Regular models from local uniformization

**Theorem 8.1.5 (G8.1 in every dimension).** Let $k$ be a field of characteristic $p \ge 0$ and $n \ge 1$. Assume that every valuation of every function field of transcendence degree $n$ over $k$ has local uniformization in the sense of $\mathrm{LU}(p, n)$, and assume $\mathrm{Fund}_n(k)$. Then:

1. $\mathrm{Reg}_n(k)$ holds;
2. $\mathrm{Res}^{\mathrm{pr}}_n(k)$ holds;
3. each variety $X$ of dimension $n$ over $k$ has a proper birational morphism $W \to X$ with $W$ regular.

Node: SG000000BS · Lean: `Singularity.regularModification_of_weakLocalUniformization_fundamental_four`

Status: proved here, given cited standard results. The Lean name on the Node line is the statement for $n = 4$ over algebraically closed fields, with proper morphisms and complete normal models; it is not proved in Lean (Volume 9, Theorem 12.7.2). The form for every $n$ is planned in tamnd/singularity-lean#1286.

*Proof.* Part 1. Let $K/k$ have transcendence degree $n$, and let $\nu$ be a valuation of $K/k$. Choose generators $x_1, \dots, x_r$ of $K$ over $k$. Put $y_i = x_i$ if $x_i \in \mathcal{O}_\nu$, and $y_i = x_i^{-1}$ otherwise. Then $y_i \in \mathcal{O}_\nu$ and $k(y_1, \dots, y_r) = K$. Local uniformization for $Z = \{y_1, \dots, y_r\}$ gives a finitely generated $k$-algebra $A$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ and $A_P$ regular, where $P = \mathfrak{m}_\nu \cap A$. The fraction field of $A$ is $K$, so $\operatorname{Spec} A$ is an affine model of $K$, and the center of $\nu$ on it is $P$, a regular point. Embed $\operatorname{Spec} A$ in $\mathbb{A}^M_k \subseteq \mathbb{P}^M_k$, let $\bar X$ be its closure, and let $V_\nu$ be the normalization of $\bar X$. The normalization of a variety is finite [Har, Chapter II, Exercise 3.8], so $V_\nu$ is a normal projective model. A regular local ring is a normal domain [Mat, Theorem 14.3 and Theorem 19.4], so the normalization is an isomorphism over a neighborhood of $P$, and $c_{V_\nu}(\nu)$ is a regular point.

Let $\mathrm{ZR}(K/k)$ be the Zariski-Riemann space of $K/k$. The regular locus of the variety $V_\nu$ is open, because varieties are excellent. The center map $\mathrm{ZR}(K/k) \to V_\nu$ is continuous, so the set $O_\nu$ of the valuations with a regular center on $V_\nu$ is an open neighborhood of $\nu$. The space $\mathrm{ZR}(K/k)$ is quasi-compact (Volume 9, Theorem 12.3.9). So finitely many sets $O_{\nu_1}, \dots, O_{\nu_s}$ cover it. Put $W_1 = V_{\nu_1}$, and for $1 \le i < s$ let $W_{i+1}$ be the model that $\mathrm{Fund}_n(k)$ gives for the pair $(W_i, V_{\nu_{i+1}})$. By induction on $i$, each $\mu \in O_{\nu_1} \cup \dots \cup O_{\nu_i}$ has a regular center on $W_i$: if $\mu$ has a regular center on $W_{i-1}$ or on $V_{\nu_i}$, then $\mu$ lies in the set $N$ of that pair. So each valuation of $K/k$ has a regular center on $W = W_s$. Each point $w$ of $W$ is the center of a valuation of $K/k$, because $\mathcal{O}_{W, w}$ is a local subring of $K$, and each local subring of a field is dominated by a valuation ring of the field [Stacks, Tag 00IA]. So each point of $W$ is regular, and $W$ is regular.

Part 2. Let $X$ be a projective variety of dimension $n$, let $\bar X$ be its normalization, a normal projective model of $K = k(X)$, and let $W$ be a regular projective model of $K$ from part 1. Apply $\mathrm{Fund}_n(k)$ to the pair $(\bar X, W)$. Its set $N$ contains every valuation of $K/k$, because every center on $W$ is regular. So each center on the model $W'$ that it gives is regular, and $W'$ is regular by the last argument of part 1. The varieties $W'$ and $X$ are projective over $k$, so the morphism $W' \to \bar X \to X$ is projective [Har, Chapter II, Exercise 4.9], and it is birational.

Part 3. By the theorem of Nagata on compactifications [Stacks, Tag 0F41] there is a proper variety $\bar X$ that contains $X$ as a dense open subscheme. By Chow's lemma [Stacks, Tag 0200] there is a projective variety $X'$ with a proper birational morphism $X' \to \bar X$. Apply part 2 to $X'$ and restrict the result to the preimage of $X$. $\square$

**Proposition 8.1.6 (the fundamental theorem is projective regular modification).** Let $k$ be a field and $n \ge 1$.

1. $\mathrm{Res}^{\mathrm{pr}}_n(k)$ implies $\mathrm{Fund}_n(k)$.
2. Under the hypothesis on local uniformization of Theorem 8.1.5, $\mathrm{Fund}_n(k)$ holds if and only if $\mathrm{Res}^{\mathrm{pr}}_n(k)$ holds.

Lean: not in Lean.

Status: proved here.

*Proof.* 1. Let $V_0$ and $V_1$ be normal projective models of $K/k$. Let $\Gamma$ be the closure of the graph of the birational map $V_0 \dashrightarrow V_1$ in $V_0 \times_k V_1$. It is a projective variety of dimension $n$ with birational morphisms to $V_0$ and $V_1$. Let $W \to \Gamma$ be a projective birational morphism with $W$ regular. Then $W$ is a normal projective model that dominates $V_0$ and $V_1$, and every center on $W$ is regular. So $W$ satisfies the conclusion of $\mathrm{Fund}_n(k)$ for the largest set $N$.

2. One direction is part 1, and the other is Theorem 8.1.5, part 2. $\square$

So, given local uniformization, each condition that gives $\mathrm{Fund}_n$ carries the full weight of projective resolution in dimension $n$, without the isomorphism clause. There is no condition that gives $\mathrm{Fund}_n$ and is much weaker than $\mathrm{Res}^{\mathrm{pr}}_n$.

**Remark 8.1.7 (what Theorem 8.1.5 does not give).** The morphism $W \to X$ of Theorem 8.1.5 need not be an isomorphism over $\mathrm{Reg}\, X$. So it is a regular modification, and it need not be a resolution in the sense of `IsResolution`. The missing statement is $\mathrm{ISO}(p, n)$: if $X$ has a regular modification, then $X$ has a resolution that is an isomorphism over $\mathrm{Reg}\, X$. It is the dimension $n$ form of the kernel K6 of Volume 9, Remark 12.7.5, and Section 8.5 treats it as the gap (G-c). The proof of Theorem 8.1.5 uses no property of the field $k$. So, if $\mathrm{Fund}_n$ is proved over every field, the passage through algebraically closed fields (sub-target G8.9) is not needed for G8.1.

**Example 8.1.8 (small dimensions).** For $n = 1$, a normal projective curve over $k$ is regular, because its local rings are normal of dimension at most 1, so they are fields or discrete valuation rings. Two normal projective models of a function field of transcendence degree 1 are isomorphic, because both are the set of the valuations of $K/k$ with its natural structure [Har, Chapter I, Section 6, for algebraically closed $k$]. So $\mathrm{Fund}_1(k)$ holds with $W = V_0$. For $n = 2$, $\mathrm{Fund}_2$ over algebraically closed fields is the patching of Volume 9, Section 12.5, which rests on the factorization of birational morphisms of regular surfaces into point blowups. For $n = 3$, Corollary 8.4.2 proves $\mathrm{Fund}_3(k)$ over every field. For $n \ge 4$, $\mathrm{Fund}_n$ is open in positive characteristic.

### Exercises

1. Show that $\mathrm{Res}(p, m)$ implies $\mathrm{Res}(p, m')$ for $m' \le m$. Explain why the same argument fails for $\mathrm{Patch}(p, m)$.
2. In part 1 of the proof of Theorem 8.1.5, show that $k(y_1, \dots, y_r) = K$, and show that the center of $\nu$ on $\operatorname{Spec} A$ is the prime $\mathfrak{m}_\nu \cap A$.
3. Let $V$ be a model of $K/k$ and $v \in V$. Show that some valuation of $K/k$ has center $v$ on $V$. Deduce that a model on which every valuation of $K/k$ with a center has a regular center is regular.
4. Prove $\mathrm{Fund}_1(k)$ for an arbitrary field $k$. Which step of the argument of Example 8.1.8 uses that the models are normal, and which uses that they are projective?
5. Let $V_0$ dominate $V_1$ by a birational morphism $\alpha$. Show that the conclusion of $\mathrm{Fund}_n$ for $(V_0, V_1)$ is a model $W \to V_0$ that is regular over $\mathrm{Reg}\, V_0 \cup \alpha^{-1}(\mathrm{Reg}\, V_1)$.
6. In part 2 of the proof of Theorem 8.1.5, why does the proof apply $\mathrm{Fund}_n$ to the pair $(\bar X, W)$ and not to the pair $(X, W)$?

### What this section does not prove

- It does not prove $\mathrm{Fund}_n(k)$ or $\mathrm{Res}^{\mathrm{pr}}_n(k)$ for any $n \ge 4$ in positive characteristic.
- It does not prove that $W \to X$ in Theorem 8.1.5 can be chosen to be an isomorphism over $\mathrm{Reg}\, X$. This is the gap (G-c) of Section 8.5.
- It does not prove the step statement $\mathrm{PatchStep}(p, n)$ for any $n \ge 4$.

### Status

- Definitions 8.1.1 and 8.1.2 are definitions.
- Lemma 8.1.3 is proved here, given [CP19, Theorem 1.1]. Remark 8.1.4 is a remark.
- Theorem 8.1.5 is proved here, given cited standard results. Its form for $n = 4$ over algebraically closed fields is Volume 9, Theorem 12.7.2.
- Proposition 8.1.6 is proved here.
- Example 8.1.8 is proved here for $n = 1$ over algebraically closed fields, with the cited input; the other cases are references.
- None of these results is proved in Lean. Lemma 8.1.3 and Theorem 8.1.5 are planned in tamnd/singularity-lean#1283 and #1286.

### Notes and references

- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Theorem 1.1, in Lemma 8.1.3.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter I, Section 6; Chapter II, Exercises 3.8 and 4.9.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorems 14.3 and 19.4.
- [Stacks] The Stacks project. Used: Tag 00IA (valuation rings dominate local rings), Tag 0F41 (Nagata compactification), Tag 0200 (Chow's lemma). The tags were not checked for this edition [U].
- The proof of Theorem 8.1.5 is the proof of Volume 9, Theorem 12.7.2, which follows the scheme of Zariski: quasi-compactness of the Zariski-Riemann space, then a two-model theorem. Lemma 8.1.3 and Proposition 8.1.6 are results of this project.
