---
title: "The projective induction"
nodes: []
sources: [CP19, Har, Liu, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The projective induction

This section assembles the projective induction. First, projective resolution with the isomorphism clause, $\mathrm{H}_n(K)$, gives the Lean statement $\mathrm{Res}_n(K)$ for all reduced separated schemes of finite type, quasi-projective or not (Theorem 8.10.1). The proof is a finite sequence of gluings over an affine cover, one blowup for each open set. Second, the residual statement at closed points gives the fundamental theorem $\mathrm{Fund}_n$ and weak principalization in dimension $n$ (Theorem 8.10.5). Third, under $\mathrm{H}(p, n - 1)$, the statement $\mathrm{H}_n(K)$ is equivalent to the conjunction of three statements: the residual statement $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$, local uniformization $\mathrm{LU}_n(K)$ and the statement $\mathrm{SA}_n(K)$ on strict transforms (Theorem 8.10.6). This gives a step statement $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$, and its iteration gives $\mathrm{Patch}(p, n)$ (Corollary 8.10.9).

We keep the conventions of Sections 8.6 to 8.9. We did not run Lean for this section.

### $\mathrm{H}$ gives $\mathrm{Res}$

For a field $K$ and $n \ge 0$, $\mathrm{Res}_n(K)$ is the Lean statement `Singularity.ResolutionInDim` restricted to the one field $K$: every reduced separated scheme $X$ of finite type over $K$ with $\dim X \le n$ has a proper morphism $\pi \colon X' \to X$ with $X'$ regular, $\pi$ an isomorphism over $\mathrm{Reg}\, X$, and $\pi^{-1}(\mathrm{Reg}\, X)$ dense in $X'$. So $\mathrm{Res}(p, n)$ of Section 8.1 is $\mathrm{Res}_n(K)$ for every field $K$ of characteristic $p$.

**Theorem 8.10.1 ($\mathrm{H}$ implies $\mathrm{Res}$).** Let $K$ be a field and $n \ge 0$. Then $\mathrm{H}_n(K)$ implies $\mathrm{Res}_n(K)$. So $\mathrm{H}(p, n)$ implies $\mathrm{Res}(p, n)$.

Lean: not in Lean. Planned in tamnd/singularity-lean#1323.

Status: proved here, given Theorem 8.6.1 and cited standard results.

*Proof.* Let $X$ be a reduced separated scheme of finite type over $K$ with $\dim X \le n$.

Step 1 (components). Let $X_1, \dots, X_c$ be the irreducible components of $X$ with the reduced structure, and let $f \colon \bigsqcup_i X_i \to X$ be the induced morphism. A regular local ring is a domain, so a point of $\mathrm{Reg}\, X$ lies on exactly one $X_i$. Near such a point $X$ and $X_i$ have the same underlying space, and they are equal as schemes, because $X$ is reduced. So $\mathrm{Reg}\, X \cap X_i \subseteq \mathrm{Reg}\, X_i$, and $f$ is an isomorphism over $\mathrm{Reg}\, X$. Assume that for each $i$ we have a proper morphism $\pi_i \colon X_i' \to X_i$ with $X_i'$ regular and integral and $\pi_i$ an isomorphism over $\mathrm{Reg}\, X_i$. Then $\pi = f \circ \bigsqcup_i \pi_i$ is proper, $X' = \bigsqcup_i X_i'$ is regular, and $\pi$ is an isomorphism over $\mathrm{Reg}\, X$. The set $\pi^{-1}(\mathrm{Reg}\, X) \cap X_i' = \pi_i^{-1}(\mathrm{Reg}\, X \cap X_i)$ is open in the irreducible space $X_i'$, and it is not empty, because the generic point of $X_i$ is a regular point of the reduced scheme $X$. So it is dense in $X_i'$, and $\pi^{-1}(\mathrm{Reg}\, X)$ is dense in $X'$. So we can assume that $X = V$ is integral.

Step 2 (an integral $V$). Cover $V$ by affine open sets $V_1, \dots, V_r$, and put $O_i = V_1 \cup \dots \cup V_i$. We construct integral schemes $X^{(0)} = V, X^{(1)}, \dots, X^{(r)}$ and morphisms $\pi_i \colon X^{(i)} \to V$ with the following properties: $X^{(i)}$ is the blowup of $X^{(i-1)}$ along a nonzero coherent ideal, $\pi_i$ is an isomorphism over $\mathrm{Reg}\, V$, and $\pi_i^{-1}(O_i)$ is regular.

Let $i \ge 1$ and let $X^{(i-1)}$ be constructed. Put $Y_i = \pi_{i-1}^{-1}(V_i)$. We claim that $Y_i$ is projective over $V_i$. Indeed, the restriction of $X^{(j)}$ over $V_i$ is the blowup of the restriction of $X^{(j-1)}$ over $V_i$, because blowing up commutes with restriction to open sets. A blowup along a coherent ideal of finite type is projective [Stacks, Tag 087S], and a composite of projective morphisms with a quasi-compact target, here the affine scheme $V_i$, is projective [Stacks, Tag 0C4P]. So by induction on $j$, the restriction of $X^{(j)}$ over $V_i$ is projective over $V_i$ for each $j \le i - 1$. So $Y_i$ is a quasi-projective variety over $K$ of dimension $\dim V \le n$.

By $\mathrm{H}_n(K)$ there is a projective birational morphism $Y_i' \to Y_i$ with $Y_i'$ regular that is an isomorphism over $\mathrm{Reg}\, Y_i$. By Theorem 8.6.1 and Lemma 8.6.2, $Y_i' \cong \mathrm{Bl}_{\mathcal{J}_i} Y_i$ with $\mathcal{J}_i$ invertible on $\mathrm{Reg}\, Y_i$. Apply Lemma 8.6.3 on the integral open subscheme $Y_i \cup \mathrm{Reg}\, X^{(i-1)}$ of $X^{(i-1)}$, with $A = Y_i$ and $P = \mathrm{Reg}\, X^{(i-1)}$. Then $A \cap P = \mathrm{Reg}\, Y_i$, where $\mathcal{J}_i$ is invertible. Extend the resulting ideal to a coherent ideal on $X^{(i-1)}$, and let $X^{(i)}$ be its blowup. The ideal is invertible on the nonempty open set $P$, so it is nonzero, and $X^{(i)}$ is integral. Over $Y_i$ the scheme $X^{(i)}$ is $Y_i'$, which is regular. Over $P$ the blowup is an isomorphism. The set $\pi_{i-1}^{-1}(O_{i-1})$ is regular by induction, and $\pi_{i-1}^{-1}(\mathrm{Reg}\, V) \cong \mathrm{Reg}\, V$ is regular. So both sets lie in $P$. Hence $\pi_i^{-1}(O_i)$ is regular, and $\pi_i$ is an isomorphism over $\mathrm{Reg}\, V$.

Finally $\pi_r$ is proper, as a composite of projective morphisms. The scheme $X^{(r)} = \pi_r^{-1}(O_r)$ is regular and integral, $\pi_r$ is an isomorphism over $\mathrm{Reg}\, V$, and $\pi_r^{-1}(\mathrm{Reg}\, V)$ is a nonempty open subset of an irreducible space, so it is dense. $\square$

Theorem 8.10.1 does not need $X$ to be quasi-projective. So it gives the Lean statement for all reduced separated schemes of finite type, including those that are not irreducible. It plays the role of the patching step in the proof of Volume 9, Theorem 12.35.1. That proof uses the flattening theorem of Raynaud and Gruson, because there the local resolutions are only proper. Here each local resolution is projective, so it is a single blowup, and the gluing of Lemma 8.6.3 is enough.

### The fundamental theorem from the residual statement

**Definition 8.10.2 (the dominated form of the fundamental theorem).** Let $K$ be a field and $n \ge 1$.

1. $\mathrm{Dom}_n(K)$: for each projective birational morphism $\alpha \colon V \to V'$ of normal projective varieties of dimension $n$ over $K$, there is a normal projective variety $W$ with a projective birational morphism $h \colon W \to V$ such that $h^{-1}(\mathrm{Reg}\, V \cup \alpha^{-1}(\mathrm{Reg}\, V')) \subseteq \mathrm{Reg}\, W$.
2. For $\alpha$ as in part 1 put $A = \alpha^{-1}(\mathrm{Reg}\, V')$. $\mathrm{R}(\alpha)$ is the statement: there is a projective birational morphism $\sigma \colon X_A \to A$ with $X_A$ regular such that $\overline{F_\sigma} \cap \mathrm{Reg}\, V \subseteq A$, where the closure is taken in $V$.

Lean: not in Lean.

**Lemma 8.10.3 (regular centers on a dominating model).** Let $V_0$ and $V_1$ be normal projective models of a function field $L / K$, let $N$ be the set of the valuations of $L / K$ with a regular center on $V_0$ or on $V_1$, and let $W$ be a normal projective model with birational morphisms $g_i \colon W \to V_i$. Then $c_W(\nu)$ is regular for every $\nu \in N$ if and only if $g_0^{-1}(\mathrm{Reg}\, V_0) \cup g_1^{-1}(\mathrm{Reg}\, V_1) \subseteq \mathrm{Reg}\, W$.

Lean: not in Lean.

Status: proved here.

*Proof.* Centers map to centers: if $w = c_W(\nu)$, then $\mathcal{O}_\nu$ dominates $\mathcal{O}_{W, w}$, which dominates $\mathcal{O}_{V_i, g_i(w)}$, so $g_i(w) = c_{V_i}(\nu)$. "If": for $\nu \in N$ with $c_{V_i}(\nu)$ regular, $c_W(\nu) \in g_i^{-1}(\mathrm{Reg}\, V_i)$. "Only if": let $w \in g_i^{-1}(\mathrm{Reg}\, V_i)$. Some valuation ring $\mathcal{O}_\nu$ of $L$ dominates $\mathcal{O}_{W, w}$ [Stacks, Tag 00IA], and $\nu$ is trivial on $K$. Then $c_W(\nu) = w$, because $W$ is separated, and $c_{V_i}(\nu) = g_i(w)$ is regular. So $\nu \in N$, and $w$ is regular. $\square$

**Theorem 8.10.4 (the fundamental theorem is a statement about one dominating pair).** Let $K$ be a field and $n \ge 1$.

1. $\mathrm{Fund}_n(K) \Leftrightarrow \mathrm{Dom}_n(K)$.
2. Let $\alpha \colon V \to V'$ be as in Definition 8.10.2. Then $\mathrm{R}(\alpha)$ gives the conclusion of $\mathrm{Dom}_n(K)$ for $\alpha$. So, if $\mathrm{R}(\alpha)$ holds for every such $\alpha$, then $\mathrm{Fund}_n(K)$ holds.

Lean: not in Lean.

Status: proved here, given Theorem 8.6.1.

*Proof.* 1. ($\Rightarrow$) Let $\alpha \colon V \to V'$ be given, and let $W$, with $g \colon W \to V$ and $g' \colon W \to V'$, be the model that $\mathrm{Fund}_n(K)$ gives for the pair $(V, V')$. The morphisms $g'$ and $\alpha g$ agree on a dense open set, $W$ is reduced and $V'$ is separated, so $g' = \alpha g$. Lemma 8.10.3 gives $g^{-1}(\mathrm{Reg}\, V) \cup g^{-1}(\alpha^{-1}(\mathrm{Reg}\, V')) \subseteq \mathrm{Reg}\, W$. The morphism $g$ is projective, because $W$ and $V$ are projective [Har, Chapter II, Exercise 4.9]. So $h = g$ works.

($\Leftarrow$) Let $V_0$ and $V_1$ be given. Let $\tilde \Gamma$ be the normalization of the closure of the graph of $V_0 \dashrightarrow V_1$, with projections $p_0$ and $p_1$. It is a normal projective model. Apply $\mathrm{Dom}_n(K)$ to $p_0 \colon \tilde \Gamma \to V_0$. It gives $h_1 \colon W_1 \to \tilde \Gamma$ with $h_1^{-1}(\mathrm{Reg}\, \tilde \Gamma \cup p_0^{-1}(\mathrm{Reg}\, V_0)) \subseteq \mathrm{Reg}\, W_1$. Apply $\mathrm{Dom}_n(K)$ to $p_1 h_1 \colon W_1 \to V_1$. It gives $h \colon W \to W_1$ with $h^{-1}(\mathrm{Reg}\, W_1 \cup (p_1 h_1)^{-1}(\mathrm{Reg}\, V_1)) \subseteq \mathrm{Reg}\, W$. Put $g_i = p_i h_1 h$. Then $g_1^{-1}(\mathrm{Reg}\, V_1) \subseteq \mathrm{Reg}\, W$, and $g_0^{-1}(\mathrm{Reg}\, V_0) \subseteq h^{-1}(\mathrm{Reg}\, W_1) \subseteq \mathrm{Reg}\, W$. Lemma 8.10.3 gives the conclusion of $\mathrm{Fund}_n(K)$ for the pair.

2. Let $\sigma \colon X_A \to A$ be as in $\mathrm{R}(\alpha)$, and put $F = F_\sigma$, a closed subset of $A$. The scheme $A$ is quasi-projective over $K$, so $X_A \cong \mathrm{Bl}_{\mathcal{J}} A$ for a coherent ideal $\mathcal{J}$ (Theorem 8.6.1), and $\mathcal{J}$ is invertible on $A \setminus F$ (Lemma 8.6.2). Let $\bar F$ be the closure of $F$ in $V$, and put $P = \mathrm{Reg}\, V \setminus \bar F$. It is open and regular, and $A \cap P \subseteq A \setminus F$. Lemma 8.6.3 on the integral scheme $A \cup P$ gives an ideal $\mathcal{J}_1$ with $\mathcal{J}_1|_A = \mathcal{J}$ and $\mathcal{J}_1|_P$ invertible. Extend it to a coherent ideal $\mathcal{J}_2$ on $V$, and let $h \colon W \to V$ be the normalization of $\mathrm{Bl}_{\mathcal{J}_2} V$. Then $W$ is a normal projective variety, and $h$ is projective and birational. Over $A$, the blowup is $X_A$, which is regular, so the normalization does not change it there. Over $P$, $h$ is an isomorphism. So $h^{-1}(A \cup P)$ is regular. By $\mathrm{R}(\alpha)$, $\mathrm{Reg}\, V \setminus P = \mathrm{Reg}\, V \cap \bar F \subseteq A$, so $\mathrm{Reg}\, V \cup A = P \cup A$. The last claim follows from part 1. $\square$

The condition $\overline{F_\sigma} \cap \mathrm{Reg}\, V \subseteq A$ is a closure condition of the same shape as $(\mathrm{A}^{\mathrm{w}})$ of Definition 8.2.4. But it concerns the non-isomorphism locus of a resolution of $A$, and not the fundamental locus of a principalization. The next theorem meets it with input in dimension $n - 1$ and input at closed points.

**Theorem 8.10.5 (consequences of the residual statement).** Let $n \ge 2$ and $p \ge 0$, assume $\mathrm{H}(p, n - 1)$, and let $K$ be a field of characteristic $p$ for which $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$ holds.

1. For every projective birational morphism $\alpha \colon V \to V'$ of normal projective varieties of dimension $n$ over $K$, with $A = \alpha^{-1}(\mathrm{Reg}\, V')$, there are a finite set $T \subseteq \alpha(\mathrm{Sing}\, A)$ of closed points of $\mathrm{Reg}\, V'$ and a projective birational morphism $\sigma \colon X_A \to A$ with $X_A$ regular and $F_\sigma \subseteq \mathrm{Sing}\, A \cup \alpha^{-1}(T)$. In particular $\mathrm{R}(\alpha)$ holds.
2. $\mathrm{Dom}_n(K)$ and $\mathrm{Fund}_n(K)$ hold.
3. $\mathrm{Princ}^{\mathrm{w}}(p, n)$ holds over $K$.
4. If $\mathrm{LU}_n(K)$ holds, then $\mathrm{Res}^{\mathrm{pr}}_n(K)$ holds.

Lean: not in Lean.

Status: proved here, given $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$.

*Proof.* 1. The set $A$ is open in $V$, so it is normal, and $\alpha|_A \colon A \to U' := \mathrm{Reg}\, V'$ is projective and birational onto a regular quasi-projective variety of dimension $n$. Proposition 8.7.4 gives $h \colon A_1 \to A$, an isomorphism over $\mathrm{Reg}\, A$, and the finite set $T = \alpha h(\mathrm{Sing}\, A_1) \subseteq \alpha(\mathrm{Sing}\, A)$ of closed points of $U'$, with $\mathrm{Sing}\, A_1 \subseteq (\alpha h)^{-1}(T)$. So $(U', T, \alpha h)$ is an input. Let $g \colon X_A \to A_1$ be a repair, and put $\sigma = h g$. Over the open set $\mathrm{Reg}\, A \setminus \alpha^{-1}(T)$ the morphism $h$ is an isomorphism, and the preimage lies in $A_1 \setminus (\alpha h)^{-1}(T)$, over which $g$ is an isomorphism. So $F_\sigma \subseteq \mathrm{Sing}\, A \cup \alpha^{-1}(T)$. A closed point of the open subset $U'$ of the variety $V'$ is a closed point of $V'$. So $\alpha^{-1}(T)$ is closed in $V$, and it lies in $A$. The closure of $\mathrm{Sing}\, A = A \cap \mathrm{Sing}\, V$ lies in the closed set $\mathrm{Sing}\, V$. Hence $\overline{F_\sigma} \cap \mathrm{Reg}\, V \subseteq \alpha^{-1}(T) \subseteq A$.

2. Part 1 and Theorem 8.10.4.

3. Let $U$ be a regular quasi-projective variety of dimension $n$ over $K$, and let $I = \mathcal{O}_U(-D) I'$ be as in Definition 8.2.1. Let $\sigma \colon Y \to U$ be the normalization of $\mathrm{Bl}_I U$. The ideal $I$ is invertible on $U \setminus V(I')$, so $\sigma$ is an isomorphism over $U \setminus V(I')$, and $\sigma(\mathrm{Sing}\, Y) \subseteq V(I')$. Proposition 8.7.4 gives $h \colon Y_1 \to Y$ and $T \subseteq \sigma(\mathrm{Sing}\, Y) \subseteq V(I')$ as in part 1, and a repair $g$ of $(U, T, \sigma h)$ gives $Y' \to Y$ with $Y'$ regular that is an isomorphism over $\mathrm{Reg}\, Y \setminus \sigma^{-1}(T)$. So $Y' \to U$ is projective and birational (Lemma 8.6.6), $I \mathcal{O}_{Y'}$ is invertible, because it is the pullback of the invertible ideal $I \mathcal{O}_Y$, and $Y' \to U$ is an isomorphism over $U \setminus V(I')$.

4. Part 2 and Theorem 8.1.5, part 2. $\square$

Theorem 8.10.5 uses neither local uniformization (for parts 1 to 3), nor Construction 8.2.3, nor any strong principalization. It shows that, in the projective induction, the closure condition $(\mathrm{A}^{\mathrm{w}})$ and the gap (G-a) of Section 8.5 are not needed: $\mathrm{Fund}_n(K)$ comes from $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$. The research note on the closure condition also shows that $(\mathrm{A}^{\mathrm{w}})$ holds in its weak reading under the same hypotheses. We do not use this.

### The projective step

**Theorem 8.10.6 (the projective step).** Let $n \ge 2$ and $p \ge 0$, and assume $\mathrm{H}(p, n - 1)$. For every field $K$ of characteristic $p$:
$$\mathrm{H}_n(K) \iff \mathrm{RelRes}_{n, \mathrm{closed}}(K) \wedge \mathrm{LU}_n(K) \wedge \mathrm{SA}_n(K).$$
In addition, if $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$ holds, then $\mathrm{SA}_n(K) \Rightarrow \mathrm{ISO}^{\mathrm{pr}}_n(K)$. If $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$ and $\mathrm{LU}_n(K)$ hold, then $\mathrm{SA}_n(K) \Leftrightarrow \mathrm{ISO}^{\mathrm{pr}}_n(K) \Leftrightarrow \mathrm{H}_n(K)$.

Lean: not in Lean.

Status: proved here, given $\mathrm{H}(p, n - 1)$ and Theorem 8.6.1.

*Proof.* ($\Rightarrow$) $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$: for an input $(U, T, \sigma \colon Y \to U)$, the variety $Y$ is quasi-projective, and $\mathrm{H}_n(K)$ gives $Y' \to Y$ with $Y'$ regular that is an isomorphism over $\mathrm{Reg}\, Y \supseteq Y \setminus \sigma^{-1}(T)$. $\mathrm{LU}_n(K)$: $\mathrm{H}_n(K)$ gives $\mathrm{Res}^{\mathrm{pr}}_n(K)$, and the proof of $\mathrm{Res}^{\mathrm{pr}}_3(K) \Rightarrow \mathrm{LU}_3(K)$ in Theorem 8.9.6 uses the dimension nowhere. $\mathrm{SA}_n(K)$: given $(X, G)$, take $\beta$ from $\mathrm{H}_n(K)$. Then $Z$ is regular, so $\tilde G \subseteq \mathrm{Reg}\, Z$.

($\Leftarrow$) Varieties of dimension less than $n$ are covered by $\mathrm{H}(p, n - 1)$. Let $Y$ be a quasi-projective variety of dimension $n$ over $K$. By Theorem 8.10.5, part 4, $\mathrm{Res}^{\mathrm{pr}}_n(K)$ holds. Restricting a projective regular modification of a projective closure of $Y$ gives a projective regular modification $\alpha_0 \colon W \to Y$. So it suffices to prove the implication $\mathrm{SA}_n(K) \Rightarrow \mathrm{ISO}^{\mathrm{pr}}_n(K)$ under $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$.

This is the proof of Theorem 8.9.4 with three changes. Theorem 8.8.3 is replaced by $\mathrm{SA}_n(K)$, applied to the normalization $X^*$ and to $G = \overline{F_\alpha \cap \mathrm{Reg}\, X^*}$, which has dimension at most $n - 2$ by Lemma 8.6.4. In Proposition 8.9.2 the hypothesis $\mathrm{Princ}^{\mathrm{w}}(p, n)$ over $K$ holds by Theorem 8.10.5, part 3. Lemma 8.9.3 is used in its form for general $n$, which needs $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$.

For the last equivalence: $\mathrm{ISO}^{\mathrm{pr}}_n(K)$ and $\mathrm{Res}^{\mathrm{pr}}_n(K)$ give $\mathrm{H}_n(K)$ as above, and $\mathrm{H}_n(K) \Rightarrow \mathrm{SA}_n(K)$ was shown. $\square$

Theorem 8.10.6 splits the step into three parts. Local uniformization is target G4. The statement $\mathrm{RelRes}_{n, \mathrm{closed}}$ is about the fibres over finitely many closed points of a regular variety. The statement $\mathrm{SA}_n$ is about strict transforms of subvarieties of dimension at most $n - 2$ through singular points. The gluing (Theorem 8.6.7 and Lemma 8.9.3) costs nothing. In dimension 3 all three parts hold over every field, given local uniformization (Theorems 8.7.8, 8.8.3 and 8.9.6).

**Definition 8.10.7 (the projective step statement).** For a prime $p$ and $n \ge 4$, $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$ is the statement: if $\mathrm{LU}(p, m)$ holds for each $m \le n$ and $\mathrm{H}(p, n - 1)$ holds, then $\mathrm{H}(p, n)$ holds.

Lean: not in Lean. Planned in tamnd/singularity-lean#1323.

**Corollary 8.10.8 (the step in terms of the residual statements).** Let $p$ be a prime and $n \ge 4$. Then $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$ is equivalent to the statement: if $\mathrm{LU}(p, m)$ holds for each $m \le n$ and $\mathrm{H}(p, n - 1)$ holds, then $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$ and $\mathrm{SA}_n(K)$ hold for every field $K$ of characteristic $p$.

Lean: not in Lean.

Status: proved here. Whether $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$ holds for any $n \ge 4$ is open.

*Proof.* Under the hypotheses, $\mathrm{LU}_n(K)$ holds for every $K$ of characteristic $p$. Apply Theorem 8.10.6 to each $K$. $\square$

**Corollary 8.10.9 (the projective induction).** Let $p$ be a prime and $N \ge 3$. If $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$ holds for each $n$ with $4 \le n \le N$, then $\mathrm{Patch}(p, n)$ holds for each $n \le N$.

Lean: not in Lean. Planned in tamnd/singularity-lean#1323.

Status: proved here, given [CP19, Propositions 4.2 and 4.4] and Lipman's theorem. It does not use [CP19, Theorem 1.1].

*Proof.* Fix $n \le N$, and assume $\mathrm{LU}(p, m)$ for each $m \le n$. We prove $\mathrm{H}(p, m)$ for each $m \le n$ by induction on $m$. For $m \le 2$ use Example 8.7.2, which needs no hypothesis. If $n \ge 3$, then $\mathrm{LU}(p, 3)$ is assumed, and Theorem 8.9.6 gives $\mathrm{H}_3(K)$ for every $K$ of characteristic $p$. For $4 \le m \le n$, the hypotheses of $\mathrm{PatchStep}^{\mathrm{pr}}(p, m)$ hold, so it gives $\mathrm{H}(p, m)$. Finally Theorem 8.10.1 gives $\mathrm{Res}(p, n)$ from $\mathrm{H}(p, n)$. $\square$

In particular, $\mathrm{Patch}(p, n)$ holds for $n \le 3$ given only [CP19, Propositions 4.2 and 4.4] and Lipman's theorem, because local uniformization is a hypothesis of $\mathrm{Patch}$. With [CP19, Theorem 1.1(i)] as published in addition, $\mathrm{Res}(p, n)$ holds with no hypothesis for $n \le 3$ (Corollary 8.9.7 and Theorem 8.10.1), with the caveat on the sketch in the status line of Corollary 8.9.7.

**Remark 8.10.10 (comparison with the step form of Section 8.1).** The hypothesis $\mathrm{H}(p, n - 1)$ of $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$ is stronger than the hypothesis $\mathrm{Res}(p, n - 1)$ of $\mathrm{PatchStep}(p, n)$ (Definition 8.1.2), by Theorem 8.10.1. Its conclusion $\mathrm{H}(p, n)$ is also stronger than $\mathrm{Res}(p, n)$. So neither statement implies the other formally. Both iterate to $\mathrm{Patch}(p, n)$: $\mathrm{PatchStep}$ by Lemma 8.1.3, and $\mathrm{PatchStep}^{\mathrm{pr}}$ by Corollary 8.10.9. The projective form has the advantage that its inductive hypothesis is exactly what Proposition 8.7.4 uses, and that its step splits as in Theorem 8.10.6. Each of its parts is a statement in ambient dimension $n$ that can be attacked directly.

### Exercises

1. In Step 1 of the proof of Theorem 8.10.1, show that $f$ is an isomorphism over $\mathrm{Reg}\, X$ even when two components meet.
2. Show that the morphism $\pi_r$ of Theorem 8.10.1 is projective in the sense of [Stacks, Tag 01W8], using that $V$ is quasi-compact. Why does the statement $\mathrm{Res}_n(K)$ ask only for a proper morphism?
3. In the proof of Theorem 8.10.4, part 2, show that $\mathcal{J}_2 \ne 0$.
4. Deduce Proposition 8.1.6, part 1, from Theorem 8.10.4.
5. Write out the proof of Theorem 8.10.6 ($\Leftarrow$) for $n = 3$, and check that it gives Theorem 8.9.6.

### What this section does not prove

- It does not prove $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$ for any $n \ge 4$.
- It does not prove $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$ or $\mathrm{SA}_n(K)$ for any $n \ge 4$. Section 8.11 collects what is known for $n = 4$.
- It does not relate $\mathrm{PatchStep}^{\mathrm{pr}}$ to the gaps (G-a) to (G-d) of Section 8.5 beyond the remarks above.

### Status

- Theorem 8.10.1 ($\mathrm{H} \Rightarrow \mathrm{Res}$) is proved here, given Theorem 8.6.1.
- Lemma 8.10.3 and Theorem 8.10.4 are proved here.
- Theorem 8.10.5 is proved here, given $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$.
- Theorem 8.10.6 and Corollaries 8.10.8 and 8.10.9 are proved here, given $\mathrm{H}(p, n - 1)$ where it is stated, and [CP19, Propositions 4.2 and 4.4] and Lipman's theorem for $n \le 3$.
- $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$ is open for every $n \ge 4$.
- None of these results is in Lean. The Lean statements are planned in tamnd/singularity-lean#1320 and #1323.

### Notes and references

- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Propositions 4.2 and 4.4, through Sections 8.3, 8.4 and 8.7; Theorem 1.1(i) through Corollary 8.9.7.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Exercise 4.9 and Exercise 5.15.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves. Used: Theorem 8.1.24, through Theorem 8.6.1.
- [Stacks] The Stacks Project. Used: Tag 00IA (valuation rings dominate local rings), Tag 087S and Tag 0C4P (blowups are projective, and a composite of projective morphisms over an affine base is projective). The tag numbers were taken from the referee report on the research note and were not checked for this edition [U].
- Theorem 8.10.1 is Theorem 7.1 of the research note on the projective induction, with the citation for projectivity corrected as in its referee report. Lemma 8.10.3, Theorem 8.10.4 and Theorem 8.10.5 are Lemma 2.1, Theorems 2.3 and 2.6, and Theorem 5.3, parts 1, 2, 3 and 5, of the research note on the closure condition, which its referee report checked. Theorem 8.10.6 and Corollaries 8.10.8 and 8.10.9 are Theorem 8.1 and Corollaries 8.2 and 8.3 of the research note on the projective induction.
