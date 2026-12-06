---
title: "The residual statement at closed points"
nodes: []
sources: [CP19, Har, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The residual statement at closed points

A projective regular modification of a normal variety can fail to be an isomorphism over the regular locus along strata of every dimension. This section shows two things. First, projective resolution in dimension $n - 1$ moves all the singular points of a modification $Y \to U$ into the fibres over finitely many closed points of $U$ (Proposition 8.7.4). This is a Noetherian induction on strata, and its only input is the lower dimension, used over purely transcendental extensions of the base field. Second, what remains is a problem at closed points of a regular $n$-fold, the statement $\mathrm{RelRes}_{n, \mathrm{closed}}$ (Definition 8.7.6). In dimension 3 it holds over every field (Theorem 8.7.8). Its proof uses strong principalization (Theorem 8.4.1), the codimension 2 lemma (Lemma 8.3.2) and the gluing criterion (Theorem 8.6.7). In dimension $n$ the same proof reduces $\mathrm{RelRes}_{n, \mathrm{closed}}$ to a connectivity condition on the non-isomorphism locus of a strong principalization (Proposition 8.7.11).

We keep the conventions of Section 8.6. We did not run Lean for this section.

### Projective resolution with the isomorphism clause

**Definition 8.7.1 (the statements $\mathrm{H}$).** Let $K$ be a field, $p \ge 0$ and $m \ge 0$.

1. $\mathrm{H}_m(K)$: every quasi-projective variety $Y$ over $K$ with $\dim Y \le m$ has a projective birational morphism $X \to Y$ with $X$ regular that is an isomorphism over $\mathrm{Reg}\, Y$.
2. $\mathrm{H}(p, m)$: $\mathrm{H}_m(K)$ holds for every field $K$ of characteristic $p$.

Lean: not in Lean. Planned in tamnd/singularity-lean#1320.

Both statements are monotone in $m$. For a reduced quasi-projective scheme $Y$ that is not irreducible the same conclusion follows from $\mathrm{H}_m(K)$, by the disjoint union over the irreducible components (Step 1 of the proof of Theorem 8.10.1). The class of all fields of characteristic $p$ is closed under finitely generated extensions. This is why the induction of Section 8.10 uses $\mathrm{H}(p, m)$ and not $\mathrm{H}_m(K)$ for one field. By Lipman's theorem, $\mathrm{H}(p, 2)$ holds for every $p$ (Example 8.7.2). For $m = 3$ see Corollary 8.9.7.

**Example 8.7.2 (dimension at most 2).** Let $Y$ be a quasi-projective variety of dimension at most 2 over a field $K$. Normalize $Y$, blow up the finitely many singular closed points, and repeat. By Lipman's theorem (Volume 4, Theorem 2.2.1, and [Stacks, Tag 0BGP]) this stops at a regular scheme, because $Y$ is excellent. Each normalization is finite and is an isomorphism over the normal locus, and each blowup of a singular closed point is projective and is an isomorphism away from that point. So the composite is projective by Lemma 8.6.6, and it is an isomorphism over $\mathrm{Reg}\, Y$. Hence $\mathrm{H}(p, 2)$ holds for every $p \ge 0$, with no condition on the field.

### Reduction to closed points

**Lemma 8.7.3 (closure of a constructible set).** Let $X$ be a Noetherian scheme and $E \subseteq X$ a constructible set. Then the closure $\overline{E}$ is the set of the specializations of points of $E$.

Lean: not in Lean.

Status: proved here.

*Proof.* Write $E = \bigcup_{i} (Z_i \cap O_i)$, a finite union with $Z_i$ irreducible and closed, $O_i$ open and $Z_i \cap O_i \ne \emptyset$. Then $Z_i \cap O_i$ contains the generic point $\zeta_i$ of $Z_i$. So $\overline{E} = \bigcup_i Z_i$, which is the set of the specializations of the points $\zeta_i \in E$. $\square$

**Proposition 8.7.4 (reduction to closed points).** Let $n \ge 1$ and $p \ge 0$, and assume $\mathrm{H}(p, n - 1)$. Let $K$ be a field of characteristic $p$, let $U$ be a quasi-projective variety of dimension $n$ over $K$, let $Y$ be a normal variety and let $\sigma \colon Y \to U$ be projective and birational. Then there are a finite set $T$ of closed points of $U$ and a projective birational morphism $h \colon Y_1 \to Y$ with $Y_1$ normal, such that $h$ is an isomorphism over $\mathrm{Reg}\, Y$ and $\mathrm{Sing}\, Y_1 \subseteq (\sigma h)^{-1}(T)$. One can take $T = \sigma h(\mathrm{Sing}\, Y_1) \subseteq \sigma(\mathrm{Sing}\, Y)$. Regularity of $U$ is not used.

Lean: not in Lean. Planned in tamnd/singularity-lean#1322.

Status: proved here, given $\mathrm{H}(p, n - 1)$ and cited standard results. Only $\mathrm{H}_{n-1}(L)$ for the purely transcendental extensions $L = K(t_1, \dots, t_d)$ with $1 \le d \le n - 1$ is used.

*Proof.* For a normal variety $Y'$ with a projective birational morphism $\sigma' \colon Y' \to U$ put $S(Y') = \sigma'(\mathrm{Sing}\, Y')$. It is closed, because $\mathrm{Sing}\, Y'$ is closed (varieties are excellent) and $\sigma'$ is proper. If every point of $S(Y)$ is closed, then $S(Y)$ is a finite set, because its irreducible components are points, and $h = \mathrm{id}$ works. Otherwise let $y$ be the generic point of an irreducible component of $S(Y)$ of dimension $d \ge 1$. We construct $h_1 \colon Y_1 \to Y$, projective and birational, with $Y_1$ normal and $h_1$ an isomorphism over $\mathrm{Reg}\, Y$, such that $S(Y_1) \subseteq S(Y)$ and $y \notin S(Y_1)$.

Step 1 (the generic fibre over the stratum). Choose an affine open set $\operatorname{Spec} B \subseteq U$ that contains $y$, and let $\mathfrak{p} \subset B$ be the prime of $y$. The domain $B / \mathfrak{p}$ is finitely generated over $K$ of transcendence degree $d$. Choose $t_1, \dots, t_d \in B$ whose images in $B / \mathfrak{p}$ are algebraically independent over $K$. Then $K[t] \cap \mathfrak{p} = 0$. Put $\Sigma = K[t] \setminus \{0\}$, $L = K(t)$ and $B_\Sigma = \Sigma^{-1} B$, a finitely generated $L$-algebra. The points of $\operatorname{Spec} B_\Sigma$ are the primes $\mathfrak{q}$ of $B$ with $\mathfrak{q} \cap K[t] = 0$. They include all generizations of $y$. The point $y$ is closed in $\operatorname{Spec} B_\Sigma$, because $(B / \mathfrak{p})_\Sigma$ is a domain that is finitely generated and algebraic over $L$, so it is a field. Put $Y_B = \sigma^{-1}(\operatorname{Spec} B)$ and $Y_\Sigma = Y_B \times_{\operatorname{Spec} B} \operatorname{Spec} B_\Sigma$, with the canonical morphism $\iota \colon Y_\Sigma \to Y_B$. Then $Y_\Sigma$ is integral and projective over the affine $L$-scheme $\operatorname{Spec} B_\Sigma$, so it is a quasi-projective variety over $L$. Its dimension is $\operatorname{trdeg}_L K(Y) = n - d \le n - 1$.

Step 2 (resolve it). By $\mathrm{H}_{n-1}(L)$ there is a projective birational morphism $X_\Sigma \to Y_\Sigma$ with $X_\Sigma$ regular that is an isomorphism over $\mathrm{Reg}\, Y_\Sigma$. By Theorem 8.6.1, $X_\Sigma \cong \mathrm{Bl}_{\mathcal{J}_\Sigma} Y_\Sigma$ for a nonzero coherent ideal $\mathcal{J}_\Sigma$, and by Lemma 8.6.2, $\mathcal{J}_\Sigma$ is invertible on $\mathrm{Reg}\, Y_\Sigma$.

Step 3 (spread out the ideal). Let $\mathcal{J}_B = \ker\bigl(\mathcal{O}_{Y_B} \to \iota_*(\mathcal{O}_{Y_\Sigma} / \mathcal{J}_\Sigma)\bigr)$. It is a quasi-coherent subsheaf of $\mathcal{O}_{Y_B}$, so it is coherent. On an affine open set $\operatorname{Spec} C$ of $Y_B$ it is the ideal $\{f \in C : f / 1 \in \mathcal{J}_\Sigma(\Sigma^{-1} C)\}$, and its localization at $\Sigma$ is $\mathcal{J}_\Sigma(\Sigma^{-1} C)$: if $g = f / s \in \mathcal{J}_\Sigma(\Sigma^{-1} C)$ with $s \in \Sigma$, then $f / 1 = s g \in \mathcal{J}_\Sigma(\Sigma^{-1} C)$. So $\iota^* \mathcal{J}_B = \mathcal{J}_\Sigma$. Blowing up commutes with the flat base change $\iota$ [Stacks, Tag 0805], so $\mathrm{Bl}_{\mathcal{J}_B} Y_B \times_{\operatorname{Spec} B} \operatorname{Spec} B_\Sigma \cong X_\Sigma$. In particular the points of $\mathrm{Bl}_{\mathcal{J}_B} Y_B$ over $\operatorname{Spec} B_\Sigma$ have the local rings of points of $X_\Sigma$, and these are regular.

Step 4 (a neighborhood of $y$). Let $E_1 \subseteq \operatorname{Spec} B$ be the image of $\mathrm{Sing}(\mathrm{Bl}_{\mathcal{J}_B} Y_B)$. It is closed, and by Step 3 it contains no point of $\operatorname{Spec} B_\Sigma$. Let $Z_{\mathrm{ni}} \subseteq Y_B$ be the closed set where $\mathcal{J}_B$ is not invertible, and put $E_2 = \sigma(Z_{\mathrm{ni}} \cap \mathrm{Reg}\, Y_B)$. It is constructible by Chevalley's theorem [Stacks, Tag 054K]. A point of $Z_{\mathrm{ni}} \cap \mathrm{Reg}\, Y_B$ over $\operatorname{Spec} B_\Sigma$ would be a regular point of $Y_\Sigma$ at which $\mathcal{J}_\Sigma$ is not invertible, which is impossible. So $E_2$ contains no generization of $y$, and $y \notin \overline{E_2}$ by Lemma 8.7.3. Also $y \notin E_1$. Let $N \subseteq \operatorname{Spec} B$ be the open set $\operatorname{Spec} B \setminus (E_1 \cup \overline{E_2})$, which contains $y$. Put $Y_N = \sigma^{-1}(N)$ and $\mathcal{J}_N = \mathcal{J}_B|_{Y_N}$. Then $\mathrm{Bl}_{\mathcal{J}_N} Y_N$ is regular, and $\mathcal{J}_N$ is invertible on $\mathrm{Reg}\, Y_N$.

Step 5 (glue and blow up). Apply Lemma 8.6.3 to the open set $Y_N \cup \mathrm{Reg}\, Y$ of $Y$, with $A = Y_N$, $P = \mathrm{Reg}\, Y$ and the ideal $\mathcal{J}_N$, which is invertible on $A \cap P = \mathrm{Reg}\, Y_N$. Extend the result to a coherent ideal $\mathcal{J}_2$ of $\mathcal{O}_Y$, and let $h_1 \colon Y_1 \to Y$ be the normalization of $\mathrm{Bl}_{\mathcal{J}_2} Y$. The normalization of a variety is finite, so $h_1$ is projective and birational. Over $\mathrm{Reg}\, Y$ the ideal is invertible, so $h_1$ is an isomorphism there. Over $Y_N$ the blowup is regular, hence normal, so $Y_1$ is regular over $Y_N$. Since $h_1$ is an isomorphism over $\mathrm{Reg}\, Y$, we get $h_1(\mathrm{Sing}\, Y_1) \subseteq \mathrm{Sing}\, Y$. Hence $S(Y_1) \subseteq S(Y) \setminus N$, a closed subset of $S(Y)$ that does not contain $y$.

Step 6 (termination). Repeat with $(Y_1, \sigma h_1)$ in place of $(Y, \sigma)$. The closed sets $S(Y) \supsetneq S(Y_1) \supsetneq S(Y_2) \supsetneq \dots$ form a strictly decreasing chain in the Noetherian space $U$, so the process stops at a model $Y_m$ for which every point of $S(Y_m)$ is closed. Each step is an isomorphism over the regular locus of the model before it, which contains the preimage of $\mathrm{Reg}\, Y$. So the composite $h$ is an isomorphism over $\mathrm{Reg}\, Y$. It is projective by Lemma 8.6.6, because every model is projective over $U$. Since $h$ is an isomorphism over $\mathrm{Reg}\, Y$, $\mathrm{Sing}\, Y_m$ maps into $\mathrm{Sing}\, Y$, so $T = \sigma h(\mathrm{Sing}\, Y_m) \subseteq \sigma(\mathrm{Sing}\, Y)$. $\square$

**Remark 8.7.5 (what the reduction does not give).** The conclusion is that $\mathrm{Sing}\, Y_1$ lies over finitely many closed points of $U$. It does not say that $\mathrm{Sing}\, Y_1$ is finite. For $U = Y$ and $\sigma = \mathrm{id}$, it says that every normal quasi-projective $n$-fold has a projective modification that is an isomorphism over its regular locus and whose singular locus lies over finitely many closed points of $Y$. A fibre over one of these points can contain singular curves or surfaces. An earlier version of the research note stated "only finitely many singular points" here, and its referee report showed that this does not follow. Volume 9, Section 12.36, had the same false sentence, and this edition corrects it.

Projectivity of the resolution in dimension $n - 1$ is essential in Step 3, because it lets us spread out an ideal. With only a proper resolution of $Y_\Sigma$ we can spread out the scheme [EGA4, 8.8.2 and 8.10.5] and glue schemes along the isomorphism locus, but the result is then only proper over $Y$. Chow's lemma does not help, because it destroys regularity. So the proper form $\mathrm{Res}(p, n - 1)$ does not suffice as an input here.

The order of the strata is free. In the language of valuations, $y$ is the center on $U$ of the valuations whose center on $Y$ is a singular point over $y$, and the induction is a Noetherian induction on the closed set $S(Y)$. At a closed point $x$ of $U$ the field $L$ of Step 1 would be $K$ itself, and $Y \times_U \operatorname{Spec} \mathcal{O}_{U, x}$ has dimension $n$. No input of dimension less than $n$ acts there. This is the $n$-dimensional content of the problem, and the next definition isolates it.

### The residual statement

**Definition 8.7.6 (inputs, repairs and $\mathrm{RelRes}_{n, \mathrm{closed}}$).** Let $K$ be a field and $n \ge 1$.

1. An *input* in dimension $n$ over $K$ is a triple $(U, T, \sigma)$, where $U$ is a regular quasi-projective variety of dimension $n$ over $K$, $T \subseteq U$ is a finite set of closed points, and $\sigma \colon Y \to U$ is a projective birational morphism with $Y$ normal and $Y \setminus \sigma^{-1}(T)$ regular.
2. A *repair* of the input is a projective birational morphism $g \colon Y' \to Y$ with $Y'$ regular that is an isomorphism over $Y \setminus \sigma^{-1}(T)$.
3. $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$: every input in dimension $n$ over $K$ has a repair.

Lean: not in Lean. Planned in tamnd/singularity-lean#1320.

**Remark 8.7.7 (the local form of Volume 9).** Volume 9, Definition 12.36.2, uses the same name $\mathrm{RelRes}_{4, \mathrm{closed}}(k)$ for a *local* statement: the base is the spectrum $X_s$ of the local ring of a regular quasi-projective 4-fold at a closed point $s$, and the repair must be an isomorphism over the preimage of the punctured spectrum. Volume 9, Proposition 12.36.3, shows that the local form is equivalent to $\mathrm{RelPrinc}_{4, \mathrm{closed}}(k)$. The local form implies the global form of Definition 8.7.6: treat the points of $T$ one at a time, spread the repair over a neighborhood of the point as in Step 3 of the proof of Proposition 8.7.4, and glue with Lemma 8.6.3. The converse holds because every input of the local form spreads out over an open neighborhood of $s$ [EGA4, 8.8.2 and 8.10.5]. We do not write out these two arguments here [U]. They are Proposition 5.2 and Lemma 7.1 of the research note on the closure condition, which its referee report checked. In this chapter the name $\mathrm{RelRes}_{n, \mathrm{closed}}$ always means the global form.

**Theorem 8.7.8 ($\mathrm{RelRes}_{3, \mathrm{closed}}$ over every field).** For every field $K$, of any characteristic, $\mathrm{RelRes}_{3, \mathrm{closed}}(K)$ holds.

Lean: not in Lean.

Status: proved here, given Theorem 8.4.1 ([CP19, Proposition 4.4]) and Theorem 8.3.1 ([CP19, Proposition 4.2], Abhyankar) through Lemma 8.3.2.

*Proof.* Let $(U, T, \sigma \colon Y \to U)$ be an input. Since $U$ is quasi-projective, $Y \cong \mathrm{Bl}_{\mathcal{K}} U$ for a nonzero coherent ideal $\mathcal{K}$ (Theorem 8.6.1). The scheme $Y$ is normal, so it is its own normalization. The scheme $U$ is regular, excellent, irreducible, Noetherian and of dimension 3. Theorem 8.4.1, applied to $\mathcal{K}$, gives a composite $\rho \colon W \to U$ of blowups along regular closed centers, each contained in the locus where the transform of $\mathcal{K}$ is not invertible, with $W$ regular and $\mathcal{K} \mathcal{O}_W$ invertible. By the universal property of blowing up there is a morphism $\varphi \colon W \to Y$ over $U$. It is birational, and it is projective by Lemma 8.6.6.

Let $\Phi$ be an irreducible component of $F_\varphi$ with generic point $\eta \notin \sigma^{-1}(T)$. Then $\eta \in \mathrm{Reg}\, Y$, and $d := \dim \mathcal{O}_{Y, \eta} \ge 2$ by Lemma 8.6.4. Put $u = \sigma(\eta)$ and $c = \dim \mathcal{O}_{U, u}$. The closure of $u$ is $\sigma(\overline{\{\eta\}})$, and its dimension is at most $\dim \overline{\{\eta\}}$. On the varieties $U$ and $Y$ of dimension 3 we have $\dim \mathcal{O} + \dim \overline{\{\cdot\}} = 3$. So $c \ge d \ge 2$. If $c = 2$, then $d = 2$, and $\mathcal{O}_{Y, \eta}$ is regular of dimension 2. Lemma 8.3.2, with $Z = Y$, $\tau = \varphi$ and $\zeta = \eta$, says that $\varphi^{-1}$ is a morphism on a neighborhood of $\eta$. By Lemma 8.6.5, $\eta \notin F_\varphi$, a contradiction. So $c = 3$, that is, $u$ is a closed point $t$ of $U$ with $t \notin T$, and $\Phi \subseteq \sigma^{-1}(t)$. A component whose generic point lies in $\sigma^{-1}(T)$ lies in $\sigma^{-1}(t)$ for a point $t \in T$, because $\sigma^{-1}(T)$ is closed and the points of $T$ are closed. Hence $F_\varphi \subseteq \sigma^{-1}(T \cup \{t_1, \dots, t_m\})$ for finitely many closed points $t_i \notin T$.

Put $H' = F_\varphi \cap \sigma^{-1}(T)$ and $H = F_\varphi \cap \sigma^{-1}(\{t_1, \dots, t_m\})$. These sets are closed and disjoint, and they cover $F_\varphi$. Also $H \subseteq Y \setminus \sigma^{-1}(T) \subseteq \mathrm{Reg}\, Y$. Theorem 8.6.7 gives a projective birational $Y' \to Y$ with $Y'$ regular that is an isomorphism over $Y \setminus H' \supseteq Y \setminus \sigma^{-1}(T)$. This is a repair. $\square$

**Remark 8.7.9 (what the proof uses).** The proof uses neither $\mathrm{H}(p, 2)$ nor Proposition 8.7.4, and no property of the field $K$: not perfectness, not $[K : K^p] < \infty$, not the characteristic. It needs strong principalization for the regular 3-fold $U$, and Abhyankar's theorem at the points of codimension 2 of $U$. The only place where the dimension enters is the range $3 \le c \le n - 1$ for the codimension of the image of a component of $F_\varphi$ that lies over a non-closed point. It is empty for $n = 3$. This is the same range as in Corollary 8.3.5, and it comes from the same lemma.

### Every dimension

**Proposition 8.7.10 (a criterion by connected components).** Let $(U, T, \sigma \colon Y \to U)$ be an input in dimension $n$ over $K$. A repair exists if and only if there is a projective birational morphism $\varphi \colon W \to Y$ with $W$ regular such that every connected component of $F_\varphi$ that meets $\mathrm{Sing}\, Y$ is contained in $\sigma^{-1}(T)$.

Lean: not in Lean.

Status: proved here, given Theorem 8.6.1.

*Proof.* If $g$ is a repair, take $\varphi = g$. Then $F_g \subseteq \sigma^{-1}(T)$. Conversely, $F_\varphi$ is a Noetherian topological space, so it has finitely many connected components, and each of them is closed. Let $H'$ be the union of the components that meet $\mathrm{Sing}\, Y$, and $H$ the union of the others. Then $H \subseteq \mathrm{Reg}\, Y$ and $H' \subseteq \sigma^{-1}(T)$. Theorem 8.6.7 gives a regular modification that is an isomorphism over $Y \setminus H' \supseteq Y \setminus \sigma^{-1}(T)$. $\square$

For an input with $Y = \mathrm{Bl}_{\mathcal{K}} U$ we call $\varphi \colon W \to Y$ *strong* if $W \to U$ is a strong principalization of $\mathcal{K}$ in the sense of Definition 8.2.1, part 3: a composite of blowups along regular integral closed centers, each in the locus where the transform of $\mathcal{K}$ is not invertible, with $\mathcal{K} \mathcal{O}_W$ invertible. For an irreducible component $\Phi$ of $F_\varphi$ with generic point $\eta$ put $c(\Phi) = \dim \mathcal{O}_{U, \sigma(\eta)}$.

**Proposition 8.7.11 (the condition $(\mathrm{C}^n_{\mathrm{rel}})$).** Let $(U, T, \sigma)$ be an input in dimension $n$ over $K$ with $Y = \mathrm{Bl}_{\mathcal{K}} U$, and let $\varphi$ be strong.

1. Every irreducible component $\Phi$ of $F_\varphi$ with generic point outside $\sigma^{-1}(T)$ has $3 \le c(\Phi) \le n$. If $c(\Phi) = n$, then $\Phi$ lies over a closed point of $U \setminus T$.
2. Let $(\mathrm{C}^n_{\mathrm{rel}})$ be the condition: no connected component of $F_\varphi$ that meets $\mathrm{Sing}\, Y$ contains an irreducible component $\Phi$ with generic point outside $\sigma^{-1}(T)$ and $3 \le c(\Phi) \le n - 1$. Then $(\mathrm{C}^n_{\mathrm{rel}})$ holds if and only if every connected component of $F_\varphi$ that meets $\mathrm{Sing}\, Y$ lies in $\sigma^{-1}(T)$.
3. Hence $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$ holds if every input $(U, T, \mathrm{Bl}_{\mathcal{K}} U \to U)$ has a strong $\varphi$ that satisfies $(\mathrm{C}^n_{\mathrm{rel}})$.

For $n = 4$ the condition says: no connected component of $F_\varphi$ that meets $\mathrm{Sing}\, Y$ contains a component that lies over the generic point of a curve in $U$.

Lean: not in Lean.

Status: proved here, given Lemma 8.3.2 and Theorem 8.6.1.

*Proof.* 1. This is the argument of the proof of Theorem 8.7.8 in dimension $n$. We have $c \ge d \ge 2$, and $c = 2$ is excluded by Lemma 8.3.2 and Lemma 8.6.5. Lemma 8.3.2 holds for regular Noetherian schemes of every dimension. If $c = n$, then $\sigma(\eta)$ is a closed point.

2. If a connected component $\Gamma$ that meets $\mathrm{Sing}\, Y$ lies in $\sigma^{-1}(T)$, then every irreducible component of $\Gamma$ lies over a point of $T$, so $\Gamma$ contains no component of the excluded type. Conversely, assume that $\Gamma$ contains no component of the excluded type. Then every irreducible component of $\Gamma$ maps to a closed point: either $c = n$, or its generic point lies over a point of $T$. So $\sigma(\Gamma)$ is a connected finite set of closed points, that is, one point $t$. The set $\Gamma$ meets $\mathrm{Sing}\, Y \subseteq \sigma^{-1}(T)$, so $t \in T$.

3. This follows from part 2 and Proposition 8.7.10. $\square$

The condition $(\mathrm{C}^4_{\mathrm{rel}})$ is false in general. Theorem 8.12.14 gives an input in dimension 4, over every field, for which $(\mathrm{C}^4_{\mathrm{rel}})$ fails for every strong $\varphi$. So the hypothesis of part 3 fails for some inputs, and part 3 does not give $\mathrm{RelRes}_{4, \mathrm{closed}}$. That input has a repair, so it is not a counterexample to $\mathrm{RelRes}_{4, \mathrm{closed}}$. We expect that $(\mathrm{C}^n_{\mathrm{rel}})$ also fails for some input when $n \ge 5$, but a product with an affine space is not an input, and we did not check a construction [U]. Section 8.11 explains why the dimension 3 argument does not reach $(\mathrm{C}^4_{\mathrm{rel}})$, and Section 8.12 replaces the condition by the extension problem $\mathrm{Ext}^{\mathrm{c3}}_4$.

### Exercises

1. In Step 1 of the proof of Proposition 8.7.4, show that a prime $\mathfrak{q}$ of $B$ with $\mathfrak{q} \subseteq \mathfrak{p}$ satisfies $\mathfrak{q} \cap K[t] = 0$.
2. Let $Y$ be the cone over a smooth plane cubic curve, times the affine line, over an algebraically closed field. Compute the models of the proof of Proposition 8.7.4 for $U = Y$ and $\sigma = \mathrm{id}$, and show that $T$ is empty at the end.
3. Show that a connected closed subset of a scheme that is a finite union of closed points is one point.
4. Prove $\mathrm{RelRes}_{2, \mathrm{closed}}(K)$ directly from Example 8.7.2.
5. Let $(U, T, \sigma)$ be an input and $T \subseteq T'$ a larger finite set of closed points. Show that $(U, T', \sigma)$ is an input, and that every repair of $(U, T, \sigma)$ is a repair of $(U, T', \sigma)$.

### What this section does not prove

- It does not prove $\mathrm{RelRes}_{n, \mathrm{closed}}$ for $n \ge 4$. Section 8.11 collects the reductions.
- It does not prove that the singular locus can be made finite. Proposition 8.7.4 makes it lie over finitely many closed points of the base.
- It does not write out the equivalence between the local and the global forms of $\mathrm{RelRes}$ (Remark 8.7.7).

### Status

- Example 8.7.2 is proved here, given Lipman's theorem.
- Lemma 8.7.3 and Proposition 8.7.10 are proved here.
- Proposition 8.7.4 is proved here, given $\mathrm{H}(p, n - 1)$.
- Theorem 8.7.8 is proved here, given [CP19, Propositions 4.2 and 4.4], over every field.
- Proposition 8.7.11 is proved here. The condition $(\mathrm{C}^4_{\mathrm{rel}})$ fails for some inputs (Theorem 8.12.14), so the hypothesis of part 3 is false in general for $n = 4$. For $n \ge 5$ we expect the same [U].
- None of these results is in Lean. The definitions are planned in tamnd/singularity-lean#1320, and the reduction to closed points in tamnd/singularity-lean#1322.

### Notes and references

- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Proposition 4.2 (through Theorem 8.3.1) and Proposition 4.4 (through Theorem 8.4.1).
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: 8.8.2 and 8.10.5 (spreading out), in remarks only.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Exercise 5.15, through Lemma 8.6.3.
- [Stacks] The Stacks project. Used: Tag 0805 (blowing up and flat base change), Tag 054K (Chevalley's theorem), Tag 0BGP (Lipman's theorem). The tag numbers were not checked for this edition [U].
- Proposition 8.7.4 is Proposition 5.1 of the research note on the closure condition, with the corrections of its referee report. Theorem 8.7.8 and Propositions 8.7.10 and 8.7.11 are Theorem 3.1 and Propositions 3.2 and 3.3 of the research note on the projective induction.
