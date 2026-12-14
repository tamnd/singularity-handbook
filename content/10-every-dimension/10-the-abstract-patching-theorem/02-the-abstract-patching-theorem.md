---
title: The abstract patching theorem
nodes: [SG0V10100A, SG0V10100B, SG0V10100C]
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The abstract patching theorem

The route in this section follows the anonymous Lean proof posted by Bhatt and Kollár [Anon26].

With the axioms in place we can state the theorem. It has a relative form, and the relative form is what makes an induction possible: the steps of Section 10.4 always join a new model to an old one along a level of a PL function, keeping the old one where it already works. The section states the theorem, explains the plan of its proof, and proves it completely in the simplest case, rational rank one, where the plan can be seen without boxes and families. It ends with an example showing that the hypothesis of the relative form is a real restriction.

### The statement

**Theorem 10.2.1 (abstract patching theorem).** Let $\mathcal G$ be a patching system that satisfies P1 to P8 (Definition 10.1.9). Let $\lambda, \alpha, \beta \in \Phi_\emptyset$, let $x' < x$ be reals, and let $s_0 \in M_\emptyset$ be a model with
$$\{\alpha - \beta \le x\} \subseteq \mathrm{Vis}^\circ_{s_0}(\lambda) \cap \mathrm{Vis}^\circ_{s_0}(\alpha) \cap \mathrm{Vis}^\circ_{s_0}(\beta).$$
Then some $s \in M_\emptyset$ has $\mathrm{Vis}_s(\lambda) = L_\emptyset$ and $\{\alpha - \beta \le x'\} \subseteq \mathrm{Mt}^\circ(s, s_0)$.

Node: SG0V10100A · Lean: `Singularity.Patching.AbstractPatchingTheorem`, `Singularity.Patching.abstractPatchingTheorem`

The proof occupies Section 10.4, which ends with the assembly of the induction. In words: if a model sees $\lambda$ near every point of a sublevel set of a PL function, then some model sees $\lambda$ everywhere and matches the given one near a smaller sublevel set. The two thresholds $x' < x$ cannot be merged: the new model is built by gluing across the band $\{x' \le \alpha - \beta \le x\}$, and gluing needs room.

**Corollary 10.2.2 (absolute form).** Let $\mathcal G$ be a patching system that satisfies P1 to P8. For every $\lambda \in \Phi_\emptyset$ some model $s \in M_\emptyset$ has $\mathrm{Vis}_s(\lambda) = L_\emptyset$.

Node: SG0V10100B · Lean: `Singularity.Patching.exists_visible_univ`

*Proof.* Take $\alpha = \beta = 0$, reals $x' < x < 0$, and any $s_0 \in M_\emptyset$, which exists because $M_\emptyset$ is nonempty. The set $\{\alpha - \beta \le x\} = \{0 \le x\}$ is empty, so the hypothesis of Theorem 10.2.1 holds, and the theorem gives $s$. $\square$

For the link of a frame (Chapter 11), Corollary 10.2.2 says that [for every stable ideal $J$ there is a stable ideal $I$ that controls $J$ at every point of the link]{.unproved latex-cmd="hbwarn"}. This is the global input of the method: Chapter 12 turns such an $I$ into one blowup that makes $J$ principal, and the induction of Chapter 11 makes repeated use of the relative form.

### Plan of the proof

Call a model in $M_i$ over a box an $i$-parameter family of models. The proof establishes four statements by a descending induction on the number $k$ of independent levels of a saturated set $K$: models on a box over $K$ that are given on its boundary can be filled across the box (Sph), models on the two sides of a PL hypersurface can be joined (Hyp), the filling can be done near one level fibre (Pt), and a global model exists (Glob). Large $k$ is vacuous because of P3: a set with $D$ independent levels is empty. The local input enters only in Pt, at one level fibre, through a chart over a box (P4), a homotopy in a new variable (P5), slicing back to the base (P2), and thickening (P6). Compactness replaces a triangulation: every covering argument takes a finite subcover of a cover by sublevel sets of PL functions, and the finitely many pieces are joined one at a time.

**Remark 10.2.3 (a homotopy reading).** No proof in this book uses this remark, which only offers a way to read the induction. The level fibres are the fibres of the evaluation map $L_\emptyset \to \mathbb R^{\Phi_\emptyset}$. On its compact image the PL functions form a $\mathbb Q$-vector lattice of continuous functions that separates points and contains the rational constants, which is the structure of a rational piecewise linear space; by P3 its rational dimension is at most $D - 1$. Models over a saturated set then behave like sections of a sheaf of spaces in which matching plays the role of a path, a model in $M_i$ over a box is an $i$-parameter family of such sections, and $\mathrm{Sph}(i, k)$ reads as the vanishing of an $i$-th homotopy group over sets with $k$ independent levels. In this reading, a set with $k$ independent levels is a piece of a rational polyhedron of codimension $k$, and the descending induction on $k$ is an induction over skeleta, carried out through generic hyperplane sections.

### The case of rational rank one

When P3 holds with $D = 1$, every PL function takes rational values, and the level sets of a PL function at irrational heights are empty. Then two models can be joined across an irrational level with nothing to do on the level itself, and the proof reduces to its global part. We give this case in full, so that the shape of the argument is visible before the boxes of Section 10.4. It uses two results of Section 10.3, Lemma 10.3.1(a) and (e) and Lemma 10.3.5(a), whose proofs there do not depend on this proposition.

**Proposition 10.2.4 (the case $D = 1$).** Let $\mathcal G$ be a patching system that satisfies P1, P3 with $D = 1$, P7 on $L_\emptyset$ with $n = 0$, and P8. Then the conclusion of Theorem 10.2.1 holds.

Node: SG0V10100C · Lean: `Singularity.Patching.rankOne_patching`

Lean: the absolute form is `Singularity.Patching.exists_visible_univ_of_rankOne`.

*Idea of the proof.* Choose models that work near each level fibre (P8), cut out by bump functions, and take finitely many of them by compactness. Make them see the bump functions (P7). Join them one at a time across irrational levels of the bumps, where nothing has to be glued because those levels are empty. Finally join the global model to $s_0$ across an irrational level of $\alpha - \beta$.

*Proof.* Throughout, for a PL function $\varphi = \varphi_1 - \varphi_2$ and a model $s$, we say that $s$ sees $\varphi$ near a set $A$ if $A \subseteq \mathrm{Vis}^\circ_s(\varphi_1) \cap \mathrm{Vis}^\circ_s(\varphi_2)$.

*Step 1: rational values.* For $w \in L_\emptyset$ the space $\{\varphi(w) : \varphi \in \mathrm{PL}_\emptyset\}$ contains $1$, the value of the constant $1$ of Lemma 10.1.5, and has dimension at most $1$ by P3. Hence it is $\mathbb Q$, and every PL function takes rational values at every point.

*Step 2: joining across an empty level.* We show: let $C \subseteq L_\emptyset$ be closed, $\varphi \in \mathrm{PL}_\emptyset$, $x_1 < y_1$ reals, and $s, t \in M_\emptyset$ such that $s$ sees $\varphi$ near $C \cap \{\varphi \le y_1\}$ and $t$ sees $\varphi$ near $C \cap \{\varphi \ge x_1\}$. Then there are an irrational $c \in (x_1, y_1)$ and $r \in M_\emptyset$ with $C \cap \{\varphi \le c\} \subseteq \mathrm{Mt}^\circ(r, s)$ and $C \cap \{\varphi \ge c\} \subseteq \mathrm{Mt}^\circ(r, t)$. Choose an irrational $c \in (x_1, y_1)$. By Step 1 the set $C \cap \{\varphi = c\}$ is empty, and $C$ is compact, so $d_0 = \min_C|\varphi - c|$ is positive if $C \ne \emptyset$; if $C = \emptyset$ any $r$ works. Let $d = \min(d_0, c - x_1, y_1 - c) > 0$. Then $C \cap \{c - d < \varphi < c + d\} = \emptyset$, so $C \cap \{\varphi \le c + d/2\} = C \cap \{\varphi \le c - d\} \subseteq C \cap \{\varphi \le y_1\}$ and $C \cap \{\varphi \ge c - d/2\} \subseteq C \cap \{\varphi \ge x_1\}$, and the band $C \cap \{c - d/2 \le \varphi \le c + d/2\}$ is empty. Lemma 10.3.5(a), applied with $K = C$, $b = c - d/2$ and $c + d/2$ in place of $c$, gives $r$ with $C \cap \{\varphi \le c + d/2\} \subseteq \mathrm{Mt}^\circ(r, s)$ and $C \cap \{\varphi \ge c - d/2\} \subseteq \mathrm{Mt}^\circ(r, t)$, which contains the claim.

*Step 3: local models and bumps.* Let $v \in L_\emptyset$. By P8 there is $s'_v \in M_\emptyset$ with $\mathrm{Fib}(v) \subseteq \mathrm{Vis}^\circ_{s'_v}(\lambda)$. Lemma 10.3.1(e), applied to the open set $\mathrm{Vis}^\circ_{s'_v}(\lambda)$, gives $\beta_v \in \mathrm{PL}_\emptyset$ with $\beta_v < 0$ on $\mathrm{Fib}(v)$ and $\{\beta_v \le 0\} \subseteq \mathrm{Vis}^\circ_{s'_v}(\lambda)$. Put $b_v = \beta_v(v)/2$. Since $\beta_v$ is constant on $\mathrm{Fib}(v)$ with value $\beta_v(v) < b_v$, the open set $\{\beta_v < b_v\}$ contains $v$. These open sets cover the compact space $L_\emptyset$, so finitely many of them, for $v$ in a finite set $F$, cover it.

*Step 4: models that see the bumps.* Write $\beta_v = \beta_v^+ - \beta_v^-$ and put $\lambda'' = \lambda + \sum_{v \in F}(\beta_v^+ + \beta_v^-) \in \Phi_\emptyset$. By (V2), a model that sees $\lambda''$ at a point sees $\lambda$ and every $\beta_v$ there, and the same holds for interiors. For $v \in F$ apply P7 on $L_0 = L_\emptyset$ with $n = 0$, $K_0 = \{\beta_v \le 0\}$ (saturated), the PL function $0 - 0$, any $a' < a$, the log function $\lambda''$ and $s_0 = s'_v$. The hypothesis $K_0 \subseteq \mathrm{Vis}^\circ_{s'_v}(0)$ holds because $K_0 \subseteq \mathrm{Vis}^\circ_{s'_v}(\lambda) \subseteq \mathrm{Val}^\circ(s'_v)$ by (V1). P7 gives $t_v$ with $\{\beta_v \le 0\} \subseteq \mathrm{Vis}^\circ_{t_v}(\lambda'')$.

*Step 5: successive joins.* For $F' \subseteq F$ let $K_{F'} = \bigcup_{v \in F'}\{\beta_v \le b_v\}$, a closed set. We show by induction on $|F'|$ that some $s_{F'}$ has $K_{F'} \subseteq \mathrm{Vis}^\circ_{s_{F'}}(\lambda'')$. For $F' = \emptyset$ any model works. Let $F'' = F' \cup \{v\}$ with $v \notin F'$, and let $C = K_{F''}$. Choose a rational $x_1$ with $b_v < x_1 < b_v/2$ (recall $b_v < 0$), and apply Step 2 to $C$, $\varphi = \beta_v$, $x_1$ and $y_1 = b_v/2$, with $t_v$ in the role of $s$ and $s_{F'}$ in the role of $t$. The hypotheses hold: $C \cap \{\beta_v \le y_1\} \subseteq \{\beta_v \le 0\} \subseteq \mathrm{Vis}^\circ_{t_v}(\lambda'')$, and a point of $C$ with $\beta_v \ge x_1 > b_v$ is not in $\{\beta_v \le b_v\}$, so it lies in $K_{F'} \subseteq \mathrm{Vis}^\circ_{s_{F'}}(\lambda'')$; by (V2) these models see $\beta_v$ near the respective sets. Step 2 gives $c$ and $r$. On $C \cap \{\beta_v \le c\} \subseteq \{\beta_v \le 0\}$ we have $r \approx t_v$ and $t_v$ sees $\lambda''$, both in the interior sense, so $r$ sees $\lambda''$ there by Lemma 10.1.3(3). On $C \cap \{\beta_v \ge c\} \subseteq C \cap \{\beta_v \ge x_1\} \subseteq K_{F'}$ the same argument with $s_{F'}$ applies. So $K_{F''} \subseteq \mathrm{Vis}^\circ_r(\lambda'')$, and $s_{F''} = r$ completes the induction.

*Step 6: the global model.* By Step 3, $K_F = L_\emptyset$, so $s_F$ sees $\lambda''$, hence $\lambda$, at every point. This proves the absolute form. For the relative form, let $\lambda, \alpha, \beta, x' < x$ and $s_0$ be as in Theorem 10.2.1, and $\psi = \alpha - \beta$. Steps 3 to 5 applied to $\lambda + \alpha + \beta$ in place of $\lambda$ give $s_1$ that sees $\lambda + \alpha + \beta$, hence $\lambda$, $\alpha$ and $\beta$, at every point of $L_\emptyset$; so these visible sets and their interiors are all of $L_\emptyset$. Apply Step 2 to $C = L_\emptyset$, $\varphi = \psi$, $x_1 = x'$, $y_1 = x$, with $s_0$ in the role of $s$ and $s_1$ in the role of $t$: $s_0$ sees $\psi$ near $\{\psi \le x\}$ by hypothesis, and $s_1$ sees $\psi$ everywhere. Step 2 gives $c \in (x', x)$ and $r$ with $\{\psi \le c\} \subseteq \mathrm{Mt}^\circ(r, s_0)$ and $\{\psi \ge c\} \subseteq \mathrm{Mt}^\circ(r, s_1)$. By (10.1), $r$ sees $\lambda$ on $\{\psi \le c\}$, where $s_0$ sees it, and on $\{\psi \ge c\}$, where $s_1$ sees it. So $\mathrm{Vis}_r(\lambda) = L_\emptyset$ and $\{\psi \le x'\} \subseteq \{\psi \le c\} \subseteq \mathrm{Mt}^\circ(r, s_0)$. $\square$

The proof used P1 only through Lemma 10.3.5(a), P7 only with $n = 0$, and P8; it did not use P2, P4, P5 or P6. Section 10.4 explains why: for $D = 1$ the statement $\mathrm{Sph}(0, 1)$, which is where those hypotheses enter, concerns sets with one independent level, and these are empty (Exercise 10.7.15).

Proposition 11.3.3 shows that P3 holds with $D = 1$ for the link of a frame in two cases. The first is a normal curve with the trivial torus: the link is the finite set of normalized discrete valuations at the points of $V(\pi)$, and every level fibre is a point. The second is $\mathbb A^1$ with the torus $\mathbb G_m$ acting with weight one and $\pi = (t)$: the link is the single point $|t| = e^{-1}$. In both cases Proposition 10.2.4 is elementary, and Exercise 10.7.4 asks for the details.

### The hypothesis of the relative form

**Example 10.2.5 (the hypothesis of the relative form).** First, consider E6 with the bidegree torus, $\lambda = \log|(x^2, y^3)|$, $\alpha = \log|x|$, $\beta = \log|y|$, the thresholds $-1/5$ and $-1/3$ in the roles of $x$ and $x'$ (not to be confused with the coordinate $x$), and $s_0 = (y)$. With $a = -\log|x|$ we have $\alpha - \beta = -a - (a - 1) = 1 - 2a$, so $\{\alpha - \beta \le -1/5\} = \{a \ge 3/5\}$. Every model sees every log function at every point (Example 9.5.1), so the hypothesis holds and $s = s_0$ is a conclusion, with $\mathrm{Mt}^\circ(s_0, s_0) = \mathrm{Val}^\circ(s_0) = L_\emptyset$. So is $s = \mathcal O$, because $\mathrm{Mt}(\mathcal O, (y)) = \mathrm{Vis}_{\mathcal O}(\log|y|) \cap \mathrm{Vis}_{(y)}(0) = L_\emptyset$.

Second, consider the frame $(\mathbb A^2, (x))$ with the trivial torus, so that $\log|x| = -1$ on the link and stable ideals are those that contain a power of $x$. Take $\lambda = \log|(x, y)|$, $\alpha = \log|(y, x^2)|$, $\beta = \log|x| = -1$ and the threshold $-1/2$ in the role of $x$. Since $|x^2|_w = e^{-2}$, the region $\{\alpha - \beta \le -1/2\}$ is $\{w : \max(|y|_w, e^{-2}) \le e^{-3/2}\} = \{w : |y|_w \le e^{-3/2}\}$, and every point in it is centred at the origin, because $|x|_w$ and $|y|_w$ are less than $1$. At such a point $|(x, y)|_w = e^{-1}$.

With $s_0 = \mathcal O$ the hypothesis fails at every point of the region: $\tau(y) = y + Y$, so the coefficient $1$ of $Y$ lies in the Taylor ideal of $(x, y)$, whose norm is then $1 > e^{-1} = |(x, y)|_w$ (Example 9.5.2). With $s_0 = (x, y)$ the hypothesis fails as well, now for $\alpha$. In the chart $y = xy_1$ of the blowup of $(x, y)$, a point $w$ of the region has $|y_1|_w = |y|_w/|x|_w \le e^{-1/2} < 1$, so it is centred at the origin $x = y_1 = 0$ of the chart, where $(y, x^2)\mathcal O = x(y_1, x)$. The boundary at this centre is $V(x)$ and $y_1$ is not a boundary coordinate, so $\tau(xy_1) = x(1 + X)(y_1 + Y_1)$, in which the coefficient of the monomial $Y_1$ is $x$. Hence the Taylor ideal of $(y, x^2)$ at this centre contains $x$, of norm $e^{-1}$, while $|(y, x^2)|_w \le e^{-3/2}$.

With $s_0 = (y, x^2)$ the hypothesis holds, and in fact $s_0$ sees $\lambda$, $\alpha$ and $\beta$ at every point of the link. The normalized blowup of $(y, x^2)$ is covered by two charts. In the chart $y = x^2u$ the model is smooth with boundary $V(x)$, and $(x, y) = (x)$, $(y, x^2) = (x^2)$ and $(x) = (x)$ are generated by boundary sections. In the chart $x^2 = yv$ the model is the toric surface $\operatorname{Spec} k[x, y, v]/(x^2 - yv)$, which is log regular with boundary $V(x) = V(y) \cup V(v)$, and $(x, y)$, $(y, x^2) = (y)$ and $(x)$ are generated by the monomials $x$, $y$, $v$, which are boundary sections. Lemma 9.3.1(i) applies at the centre of every point, so $s_0$ controls the three ideals everywhere, and $s = s_0$ is a conclusion of the theorem.

The example makes two points. The hypothesis of the relative form is a real restriction: of three natural models near the origin, only one satisfies it. And the theorem has content only when no single model is visibly good everywhere; this is the situation that Section 10.4 handles.

We have stated the abstract patching theorem, reduced its absolute form to the relative one, and proved it when the rational rank is one, where joining across irrational levels needs no gluing at all. In higher rank the levels are not empty, and filling them is the work of Sections 10.3 and 10.4.
