---
title: "Dimension three"
nodes: []
sources: [CP19, CP08, CP09, Cos92, Cut09, EGA4, Lip78, Pil, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension three

This section proves the isomorphism clause in dimension 3 over every field: if a quasi-projective 3-fold has a projective regular modification, then it has one that is an isomorphism over its regular locus (Theorem 8.9.4). The proof uses strong principalization and Abhyankar's theorem from [CP19], and nothing else from the literature on resolution in dimension 3. It goes in four steps. Theorem 8.8.3 moves the closure of the bad part of the non-isomorphism locus into the regular locus of a new model. A principalization on the regular modification transfers the modification to the new model (Proposition 8.9.2). A gluing and a repair at closed points finish the proof (Lemma 8.9.3). With local uniformization this gives $\mathrm{H}_3(K)$ for every field $K$ (Theorem 8.9.6), and with the local uniformization that follows from [CP19, Theorem 1.1(i)] it gives $\mathrm{H}(p, 3)$ for every $p$ (Corollary 8.9.7). The published proof of [CP19, Theorem 1.1(i)] uses a sketch, and Remark 8.9.8 states exactly where. This section uses that sketch only for complete local rings, as statement (M).

We keep the conventions of Sections 8.6 to 8.8. We did not run Lean for this section.

### The statements

**Definition 8.9.1 ($\mathrm{ISO}^{\mathrm{pr}}$ and $\mathrm{LU}$ over one field).** Let $K$ be a field, $p \ge 0$ and $n \ge 1$.

1. $\mathrm{ISO}^{\mathrm{pr}}_n(K)$: every quasi-projective variety $X$ of dimension $n$ over $K$ that has a projective birational morphism $W \to X$ with $W$ regular has one that is an isomorphism over $\mathrm{Reg}\, X$. $\mathrm{ISO}^{\mathrm{pr}}(p, n)$: $\mathrm{ISO}^{\mathrm{pr}}_n(K)$ for every field $K$ of characteristic $p$.
2. $\mathrm{LU}_n(K)$: for every function field $L / K$ of transcendence degree $n$, every valuation $\nu$ of $L / K$ and every finite set $s \subseteq \mathcal{O}_\nu$, there is a finitely generated $K$-algebra $B$ with $s \subseteq B \subseteq \mathcal{O}_\nu$ such that $B_{\mathfrak{m}_\nu \cap B}$ is regular. So $\mathrm{LU}(p, n)$ of Section 8.1 is $\mathrm{LU}_n(K)$ for every field $K$ of characteristic $p$.

Lean: not in Lean.

$\mathrm{ISO}^{\mathrm{pr}}(p, n)$ is the projective form of the statement $\mathrm{ISO}(p, n)$ of Remark 8.1.7 and Problem 8.5.8. The induction of Section 8.10 uses the projective form.

### Transferring a modification to a new model

**Proposition 8.9.2 (the transfer).** Let $X$ be a normal quasi-projective variety of dimension $n$ over $K$, let $\alpha \colon W \to X$ be projective and birational with $W$ regular, and put $O = \mathrm{Reg}\, X$ and $G = \overline{F_\alpha \cap O}$. Let $\beta \colon Z \to X$ be projective and birational with $Z$ normal, $\beta$ an isomorphism over $O$ and $\tilde G \subseteq \mathrm{Reg}\, Z$. Assume $\mathrm{Princ}^{\mathrm{w}}(p, n)$ over $K$ (Definition 8.2.1). Then there is a projective birational morphism $\Psi \colon W_A \to Z$ with $W_A$ regular such that $\overline{F_\Psi \cap \beta^{-1}(O)} = \tilde G \subseteq \mathrm{Reg}\, Z$. For $n = 3$ the hypothesis holds over every field, by Theorem 8.4.1 and Lemma 8.2.2.

Lean: not in Lean.

Status: proved here, given $\mathrm{Princ}^{\mathrm{w}}(p, n)$ and Theorem 8.6.1.

*Proof.* The set $G$ satisfies the hypotheses of $\mathrm{SA}_n$: $\dim G \le n - 2$ by Lemma 8.6.4, and the components of the closed subset $F_\alpha \cap O$ of $O$ have their generic points in $O$. By Theorem 8.6.1, $Z \cong \mathrm{Bl}_{\mathcal{J}} X$ for a nonzero coherent ideal $\mathcal{J}$, and $\mathcal{J}$ is invertible on $O$ by Lemma 8.6.2. Apply $\mathrm{Princ}^{\mathrm{w}}(p, n)$ to the ideal $\mathcal{J} \mathcal{O}_W$ on the regular quasi-projective variety $W$. Write $\mathcal{J} \mathcal{O}_W = \mathcal{O}_W(-D) \mathcal{J}'$ as in Section 8.2. The non-invertible locus of $\mathcal{J} \mathcal{O}_W$ is $V(\mathcal{J}')$ (Volume 9, Lemma 12.7.9). So we get $\rho \colon W_A \to W$, projective and birational, with $W_A$ regular, $\mathcal{J} \mathcal{O}_{W_A}$ invertible, and $\rho$ an isomorphism over the invertible locus of $\mathcal{J} \mathcal{O}_W$, which contains $\alpha^{-1}(O)$. By the universal property of blowing up, $\alpha \rho$ factors as $\beta \Psi$ with $\Psi \colon W_A \to Z$, which is projective by Lemma 8.6.6. Over $\beta^{-1}(O) \cong O$, $\Psi$ is identified with $\alpha \rho$, and $\alpha \rho$ is identified with $\alpha$ over $O$, because $\rho$ is an isomorphism over $\alpha^{-1}(O)$. So $F_\Psi \cap \beta^{-1}(O) = \beta^{-1}(F_\alpha \cap O)$, and its closure is $\tilde G$. $\square$

**Lemma 8.9.3 (gluing and repair).** Let $Z$ be a normal quasi-projective variety of dimension $n$ over $K$, let $O' \subseteq \mathrm{Reg}\, Z$ be open, and let $\Psi \colon W' \to Z$ be projective and birational with $W'$ regular, such that $G' := \overline{F_\Psi \cap O'} \subseteq \mathrm{Reg}\, Z$. Assume that $n = 3$, or that $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$ hold. Then there is a projective birational morphism $Z' \to Z$ with $Z'$ regular that is an isomorphism over $O'$.

Lean: not in Lean.

Status: proved here. For $n = 3$ it rests on Theorem 8.7.8, so on [CP19, Propositions 4.2 and 4.4]. For general $n$ it is conditional on $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$.

*Proof.* Let $R_1$ be the union of the irreducible components of $F_\Psi$ that are not contained in $G'$. A component with generic point in $O'$ lies in $G'$, so $R_1 \subseteq Z \setminus O'$, and $F_\Psi = G' \cup R_1$. Put $Q = G' \cap R_1$. Then $Q \subseteq \mathrm{Reg}\, Z \setminus O'$, and $\dim Q \le n - 3$: each component $\Gamma$ of $G'$ has $\dim \Gamma \le n - 2$ by Lemma 8.6.4 and its generic point in $O'$, so $R_1 \cap \Gamma$ is a proper closed subset of $\Gamma$.

First gluing. Put $Z^\circ = Z \setminus Q$, $A = Z \setminus G'$ and $P = \mathrm{Reg}\, Z \setminus R_1$. Then $A, P \subseteq Z^\circ$. A point of $Z^\circ$ outside $A$ lies in $G' \setminus R_1 \subseteq P$, because $G' \subseteq \mathrm{Reg}\, Z$. So $A \cup P = Z^\circ$, and $A \cap P = \mathrm{Reg}\, Z \setminus F_\Psi$. Write $W' \cong \mathrm{Bl}_{\mathcal{L}} Z$ (Theorem 8.6.1), with $\mathcal{L}$ invertible off $F_\Psi$ (Lemma 8.6.2). Lemma 8.6.3 on $Z^\circ$ gives an ideal $\mathcal{L}_1$ with $\mathcal{L}_1|_A = \mathcal{L}|_A$ and $\mathcal{L}_1|_P$ invertible. Extend it to a coherent ideal $\mathcal{L}_2$ on $Z$, and let $\sigma_2 \colon Z_2 \to Z$ be the normalization of $\mathrm{Bl}_{\mathcal{L}_2} Z$. Over $Z^\circ$ the blowup is regular, because it is $\Psi^{-1}(A)$ over $A$ and an isomorphism over $P$. So the normalization does not change it there: $\sigma_2^{-1}(Z^\circ)$ is regular, and $\sigma_2$ is an isomorphism over $P$. Also $O' \subseteq P$, because $O' \cap R_1 = \emptyset$.

Repair. Let $U = \mathrm{Reg}\, Z$, $Y = \sigma_2^{-1}(U)$ and $\sigma = \sigma_2|_Y \colon Y \to U$. Then $Y$ is normal, $\sigma$ is projective and birational, and $Y \setminus \sigma^{-1}(Q)$ is regular. If $n = 3$, then $Q$ is a finite set of closed points, and $(U, Q, \sigma)$ is an input. Theorem 8.7.8 gives a repair $g \colon Y' \to Y$, an isomorphism over $Y \setminus \sigma^{-1}(Q)$. For general $n$, Proposition 8.7.4 gives $h \colon Y_1 \to Y$ and a finite set $T \subseteq \sigma(\mathrm{Sing}\, Y) \subseteq Q$ of closed points with $\mathrm{Sing}\, Y_1 \subseteq (\sigma h)^{-1}(T)$. So $(U, T, \sigma h)$ is an input, and a repair $g' \colon Y' \to Y_1$ composed with $h$ is an isomorphism over $\mathrm{Reg}\, Y \setminus \sigma^{-1}(T) \supseteq Y \setminus \sigma^{-1}(Q)$. In both cases call the result $g \colon Y' \to Y$.

Second gluing. Write $Y' \cong \mathrm{Bl}_{\mathcal{M}} Y$ (Theorem 8.6.1, since $Y$ is quasi-projective), with $\mathcal{M}$ invertible on $Y \setminus \sigma^{-1}(Q)$ (Lemma 8.6.2). In $Z_2$ take $A_2 = Y$ and $P_2 = \sigma_2^{-1}(Z^\circ)$, which is regular. Since $Q \subseteq U$, we have $A_2 \cup P_2 = Z_2$, and $A_2 \cap P_2 = Y \setminus \sigma^{-1}(Q)$. Lemma 8.6.3 gives $\mathcal{M}_1$ on $Z_2$ with $\mathcal{M}_1|_Y = \mathcal{M}$ and $\mathcal{M}_1|_{P_2}$ invertible. The blowup $Z' := \mathrm{Bl}_{\mathcal{M}_1} Z_2$ is $Y'$ over $A_2$ and is isomorphic to $P_2$ over $P_2$, so it is regular. The composite $Z' \to Z_2 \to Z$ is projective and birational (Lemma 8.6.6). It is an isomorphism over $O'$, because $\sigma_2$ is an isomorphism over $O'$ and $\sigma_2^{-1}(O') \subseteq P_2$, since $O' \cap Q = \emptyset$. $\square$

### The isomorphism clause in dimension 3

**Theorem 8.9.4 ($\mathrm{ISO}^{\mathrm{pr}}_3$ over every field).** Let $K$ be a field of any characteristic, perfect or not, and let $X$ be a quasi-projective variety of dimension 3 over $K$ that has a projective birational morphism $\alpha_0 \colon W \to X$ with $W$ regular. Then $X$ has a projective birational morphism $X' \to X$ with $X'$ regular that is an isomorphism over $\mathrm{Reg}\, X$. So $\mathrm{ISO}^{\mathrm{pr}}(p, 3)$ holds for every $p \ge 0$.

Lean: not in Lean.

Status: proved here, given [CP19, Propositions 4.2 and 4.4] (Theorems 8.3.1 and 8.4.1). It does not use [Cos92], [Pil] or [CP19, Theorem 1.1].

*Proof.* Let $\nu \colon X^* \to X$ be the normalization. It is finite, and it is an isomorphism over the normal locus, which contains $\mathrm{Reg}\, X$. The scheme $W$ is normal, so $\alpha_0$ factors through a morphism $\alpha \colon W \to X^*$, which is projective by Lemma 8.6.6 and birational. Let $O = \mathrm{Reg}\, X^*$ and $G = \overline{F_\alpha \cap O}$. By Lemma 8.6.4, $\dim G \le 1$, and the components of $G$ have their generic points in $O$. Theorem 8.8.3 gives $\beta \colon Z \to X^*$, normal, projective and birational, an isomorphism over $O$, with $\tilde G \subseteq \mathrm{Reg}\, Z$. Proposition 8.9.2, with $n = 3$, gives $\Psi \colon W_A \to Z$ with $W_A$ regular and $\overline{F_\Psi \cap \beta^{-1}(O)} \subseteq \mathrm{Reg}\, Z$. The open set $O' = \beta^{-1}(O)$ is regular, because $\beta$ is an isomorphism over the regular set $O$. Lemma 8.9.3, with $n = 3$, gives $Z' \to Z$, regular, an isomorphism over $O'$. The composite $Z' \to Z \to X^* \to X$ is projective and birational (Lemma 8.6.6). It is an isomorphism over $\mathrm{Reg}\, X$, because $\nu^{-1}(\mathrm{Reg}\, X) \cong \mathrm{Reg}\, X$ lies in $O$. $\square$

**Remark 8.9.5 (comparison with [CP19, Proposition 4.6, Step 4]).** Step 4 of [CP19, Proposition 4.6] proves the isomorphism clause, clause (ii) of [CP19, Theorem 1.1]. The authors write that they "only sketch the argument and refer to [25] (see also [71] section 6)", where [25] is [Cos92] and [71] is [Pil]. The sketch has two parts. Its step (a), "iterating finitely many blowing ups of X at intersection points of $F_1$ and Sing X, then applying Proposition 4.4", is Theorem 8.8.3 followed by Proposition 8.9.2. Theorem 8.8.3 shows that normalizations between the point blowups are enough, and its step (b) supplies the local computation that the sketch leaves out. Its step (b), "disconnect $F_1'$ from components of G containing points of Sing Y", is replaced by Lemma 8.9.3, whose only input that is not formal is Theorem 8.7.8. The final construction of [CP19], a subscheme of a fibre product over $X$, is replaced by the gluing of Theorem 8.6.7, which also gives global projectivity. Theorem 8.9.4 proves a statement about *some* regular modification. It is not a proof that the particular modification $\pi$ of [CP19] can be chosen to be an isomorphism over the regular locus.

### $\mathrm{H}$ in dimension 3

**Theorem 8.9.6 ($\mathrm{H}_3$, local uniformization and projective resolution).** For every field $K$: $\mathrm{H}_3(K) \Leftrightarrow \mathrm{LU}_3(K) \Leftrightarrow \mathrm{Res}^{\mathrm{pr}}_3(K)$.

Lean: not in Lean.

Status: proved here, given [CP19, Propositions 4.2 and 4.4] and Lipman's theorem.

*Proof.* $\mathrm{H}_3(K) \Rightarrow \mathrm{Res}^{\mathrm{pr}}_3(K)$: a projective variety is quasi-projective.

$\mathrm{Res}^{\mathrm{pr}}_3(K) \Rightarrow \mathrm{LU}_3(K)$: let $L$, $\nu$ and $s$ be given. Add to $s$ finitely many generators of $L / K$, chosen in $\mathcal{O}_\nu$ (replace a generator by its inverse if needed, as in the proof of Theorem 8.1.5). Then $V_0 = \operatorname{Spec} K[s]$ is an affine model of $L$, and $\nu$ has a center on $V_0$. Let $V$ be a projective closure of $V_0$ and $W \to V$ a projective regular modification. The center $w$ of $\nu$ on $W$ lies over the center on $V$, which is in $V_0$. Take an affine open set $\operatorname{Spec} B \ni w$ inside the preimage of $V_0$. Then $K[s] \subseteq B \subseteq \mathcal{O}_{W, w} \subseteq \mathcal{O}_\nu$, and $B_{\mathfrak{m}_\nu \cap B} = \mathcal{O}_{W, w}$ is regular.

$\mathrm{LU}_3(K) \Rightarrow \mathrm{Res}^{\mathrm{pr}}_3(K)$: Theorem 8.1.5, part 2, with $\mathrm{Fund}_3(K)$ from Corollary 8.4.2.

$\mathrm{Res}^{\mathrm{pr}}_3(K) \Rightarrow \mathrm{H}_3(K)$: for $\dim Y \le 2$ use Example 8.7.2. For $\dim Y = 3$, let $\bar Y$ be a projective closure, $\bar W \to \bar Y$ a projective regular modification, and restrict it over $Y$. This gives a projective regular modification of $Y$, and Theorem 8.9.4 gives one that is an isomorphism over $\mathrm{Reg}\, Y$. $\square$

**Corollary 8.9.7 ($\mathrm{H}(p, 3)$).** For every field $K$ of characteristic $p$, for every $p \ge 0$, perfect or not, every quasi-projective variety over $K$ of dimension at most 3 has a projective birational morphism from a regular variety that is an isomorphism over its regular locus. The same holds for reduced quasi-projective $K$-schemes of dimension at most 3 that are not irreducible.

Lean: not in Lean.

Status: proved here, given [CP19, Theorem 1.1(i)] as published, [CP19, Propositions 4.2 and 4.4] and Lipman's theorem. The published proof of [CP19, Theorem 1.1(i)] uses clause (ii) of the same theorem for $\operatorname{Spec} \hat A$, through [CP19, Proposition 4.8], and clause (ii) rests on the sketch in [CP19, Proposition 4.6, Step 4] (Remark 8.9.8). So this corollary depends on that sketch, as Volume 9, Corollary 12.35.8, does. The dependence is confined to complete local rings: it is statement (M) of Remark 8.9.8.

*Proof.* By Theorem 8.9.6 it suffices to prove $\mathrm{LU}_3(K)$. Let $L$, $\nu$ and $s$ be given, choose generators as in the proof of Theorem 8.9.6, and put $X = \operatorname{Spec} K[s]$. It is a reduced, separated, excellent scheme of dimension 3. [CP19, Theorem 1.1(i)] gives a proper birational morphism $\pi \colon X' \to X$ with $X'$ regular. Clause (ii) is not used as a statement. The center of $\nu$ on $X$ exists, and by the valuative criterion of properness it lifts to a point $x' \in X'$ such that $\mathcal{O}_\nu$ dominates the regular local ring $\mathcal{O}_{X', x'}$. An affine open set $\operatorname{Spec} B \ni x'$ in the component of $X'$ that contains the generic point gives $K[s] \subseteq B \subseteq \mathcal{O}_\nu$ with $B_{\mathfrak{m}_\nu \cap B} = \mathcal{O}_{X', x'}$ regular. The last sentence follows from Step 1 of the proof of Theorem 8.10.1. $\square$

The class of all fields of characteristic $p$ is closed under finitely generated extensions. So Corollary 8.9.7 supplies the hypothesis $\mathrm{H}(p, 3)$ of Proposition 8.7.4 in dimension 4 over every field.

**Remark 8.9.8 (where clause (ii) of [CP19] enters, and statement (M)).** The proof of [CP19, Theorem 1.1] runs as follows. Theorem 1.5 (the local theorem, Chapters 2 and 3) gives Proposition 4.10, local uniformization for complete local domains of dimension 3. This gives Proposition 4.8, local uniformization for all quasi-excellent local domains of dimension 3. This gives Proposition 4.6, Theorem 1.1 for every $X$. Inside the proof of Proposition 4.8 one reads: "By assumption in this proposition and Proposition 4.6, Theorem 1.1 holds for $\hat X$ ... there exists $g \in A$, $g \ne 0$ such that $\hat \pi$ is an isomorphism above $\hat X_g = \operatorname{Spec} \hat A_g$ by Theorem 1.1(ii)". So the proof of clause (i) for a general $X$, including affine varieties over a field, uses clause (ii) for $\hat X = \operatorname{Spec} \hat A$, where $\hat A$ is the completion of a quasi-excellent local domain of dimension 3. The ring $\hat A$ is reduced, and it need not be a domain. In [CP19] clause (ii) comes only from Proposition 4.6, Step 4, which is a sketch. Steps 1 to 3 of Proposition 4.6 do not use clause (ii). Step 3 is "achieving (i) in Theorem 1.1 with $\pi$ projective for $X = \operatorname{Spec} A$ affine".

If the sketch is accepted, Corollary 8.9.7 is a complete proof of $\mathrm{H}(p, 3)$ from the cited literature. If it is not accepted, the one missing statement is the following.

(M) For every reduced complete local ring $\hat A$ of dimension at most 3 that is the completion of a quasi-excellent local domain, the proper birational morphism $\hat \pi \colon \hat Y \to \operatorname{Spec} \hat A$ with $\hat Y$ regular given by [CP19, Proposition 4.6, Steps 1 to 3] can be chosen to be an isomorphism over $\mathrm{Reg}\, \operatorname{Spec} \hat A$.

What [CP19, Proposition 4.8] uses is weaker: an isomorphism over $\operatorname{Spec} \hat A_g$ for some nonzero $g \in A$. Statement (M) implies this weaker form. Take $g \ne 0$ in $A$ that vanishes on $\mathrm{Sing}\, \operatorname{Spec} A$, which is a proper closed set because $A$ is a quasi-excellent domain. Then $\operatorname{Spec} \hat A_g$ lies in the preimage of $\mathrm{Reg}\, \operatorname{Spec} A$, which is $\mathrm{Reg}\, \operatorname{Spec} \hat A$ [EGA4, 7.8.3]. An isomorphism over some dense open subset of $\operatorname{Spec} \hat A$ would not be enough: the non-isomorphism locus could contain a prime $Q$ of height 1 of $\hat A$ with $Q \cap A = 0$, and no $g \in A$ cuts out such a set.

So Corollary 8.9.7 and Volume 9, Theorem 12.35.1, rest on the same sketch, but in different places. Theorem 12.35.1 uses it for the scheme $N$ itself. Corollary 8.9.7 uses it only for $\operatorname{Spec} \hat A$. Corollary 8.9.7 moves the use of the sketch from $N$ to $\operatorname{Spec} \hat A$. It does not remove it.

**Remark 8.9.9 (a route to (M), not written out).** We expect that (M) follows from [CP19, Proposition 4.6, Steps 1 to 3] for $\operatorname{Spec} \hat A$, together with [CP19, Propositions 4.2 and 4.4], by the proof of Theorem 8.9.4. We call this claim Theorem A$'$. It is not proved here [U]. Each step of Sections 8.6 to 8.9 is stated for, or extends to, schemes projective over an excellent Noetherian local ring whose local rings are quotients of regular local rings. A write-up must check at least the following points.

1. Theorem 8.6.1 holds over $\operatorname{Spec} \hat A$ [Liu, Theorem 8.1.24], and Theorem 8.6.7 holds there because $\hat A$ is complete, hence excellent, so $\mathrm{Reg}$ is open.
2. Theorem 8.8.3 applies in case (ii): $\hat A$ is excellent, and by Cohen's structure theorem every local ring of a scheme of finite type over $\hat A$ is a quotient of a regular local ring.
3. Theorem 8.7.8 uses $\dim \mathcal{O}_{u} + \dim \overline{\{u\}} = 3$ on $U$ and $Y$. For an integral scheme $Z$ projective over a complete local domain of dimension 3, all closed points lie over the closed point and have local rings of dimension 3, and $Z$ is catenary. So the equality holds for points of $Z$, with closures taken in the proper scheme $Z$. The write-up must take closures in $Z$ and not in the open set $U = \mathrm{Reg}\, Z$: a point of dimension 2 can be closed in $U$ when its closure in $Z$ is a local curve whose only closed point is singular.
4. Lemma 8.6.4, Lemma 8.3.2 and Theorem 8.4.1 are stated for regular excellent schemes.
5. The ring $\hat A$ need not be equidimensional, because a quasi-excellent local domain need not be universally catenary. Its irreducible components are handled one at a time, as in Step 1 of the proof of Theorem 8.10.1, and the components of dimension at most 2 by Lipman's theorem [Lip78].

Even with Theorem A$'$, the rest of the chain in [CP19] (Proposition 4.8 after the quoted sentence, Lemma 4.9, which is [CP08, Proposition 6.2], and the last step of Proposition 4.10) was not checked here, and it remains cited as published.

**Remark 8.9.10 (what the cited theorems give).** The following list compares the sources of the isomorphism clause in dimension 3.

- [CP19, Theorem 1.1]: all quasi-excellent schemes, so all fields. The morphism is proper, and projective over each piece of a chosen finite affine cover. The isomorphism over the regular locus is clause (ii), proved by the sketch of Proposition 4.6, Step 4.
- [CP08] and [CP09, Theorem on p. 1839]: fields $k$ with $[k : k^p] < \infty$, as cited in the introduction of [CP19]. Projective, with the isomorphism clause, according to the abstracts (Volume 9, Remark 12.35.13). We did not read these papers for this edition.
- [Cut09, Theorem 1.1]: projective varieties over an algebraically closed field of characteristic other than 2, 3 and 5. Projective, with the isomorphism clause (Section 17 there).
- Volume 9, Corollary 12.35.8: all fields, projective, with the isomorphism clause. It uses [CP19, Theorem 1.1] including clause (ii).
- Corollary 8.9.7: all fields, projective, with the isomorphism clause. It uses clause (i) of [CP19, Theorem 1.1], whose published proof uses clause (ii) only for $\operatorname{Spec} \hat A$.
- Theorem 8.9.4: all fields, the isomorphism clause for a variety that already has a projective regular modification. It uses only [CP19, Propositions 4.2 and 4.4].

The class of fields matters for the induction of Section 8.10, because Proposition 8.7.4 uses $\mathrm{H}(p, n - 1)$ over $K(t_1, \dots, t_d)$. The class of all fields of characteristic $p$ and the class of fields with $[K : K^p] < \infty$ are closed under finitely generated extensions, since $[L : L^p] = [K : K^p] \, p^{\mathrm{trdeg}(L / K)}$. The class of perfect fields and the class of algebraically closed fields are not. So [Cut09] does not suffice as an input for the induction, [CP08] and [CP09] suffice for the subclass $[K : K^p] < \infty$, and over all fields the input is Corollary 8.9.7 or Volume 9, Corollary 12.35.8.

### Exercises

1. In the proof of Proposition 8.9.2, show that $\rho$ is an isomorphism over $\alpha^{-1}(O)$, using that $\mathcal{J} \mathcal{O}_W$ is invertible there.
2. In the first gluing of Lemma 8.9.3, check that $A \cup P = Z^\circ$ and $A \cap P = \mathrm{Reg}\, Z \setminus F_\Psi$.
3. Show that for $n = 3$ the set $Q$ of Lemma 8.9.3 is a finite set of closed points of $Z$.
4. Carry out the proof of Theorem 8.9.4 for the cone $X = \{x y = z w\}$ and the modification $\alpha_2$ of Example 8.6.10, part 2.
5. Show that (M) implies the weaker form used by [CP19, Proposition 4.8], as in Remark 8.9.8.

### What this section does not prove

- It does not remove the dependence of Corollary 8.9.7 on the sketch in [CP19, Proposition 4.6, Step 4]. It confines it to statement (M).
- It does not prove (M). Remark 8.9.9 gives a route.
- It does not prove that the morphism $\pi$ of [CP19, Theorem 1.1] can be chosen to be an isomorphism over the regular locus.

### Status

- Proposition 8.9.2 is proved here, given $\mathrm{Princ}^{\mathrm{w}}(p, n)$. For $n = 3$ the hypothesis holds by Theorem 8.4.1.
- Lemma 8.9.3 is proved here, for $n = 3$ from [CP19, Propositions 4.2 and 4.4], and for general $n$ given $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(K)$.
- Theorem 8.9.4 ($\mathrm{ISO}^{\mathrm{pr}}(p, 3)$ over every field) and Theorem 8.9.6 are proved here, given [CP19, Propositions 4.2 and 4.4] and Lipman's theorem.
- Corollary 8.9.7 ($\mathrm{H}(p, 3)$ over every field) is proved here, given [CP19, Theorem 1.1(i)] as published. Through [CP19, Proposition 4.8] it depends on the sketch in [CP19, Proposition 4.6, Step 4], for complete local rings only (statement (M)).
- Theorem A$'$ (Remark 8.9.9) is not proved [U].
- None of these results is in Lean.

### Notes and references

- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Theorem 1.1(i), Propositions 4.2, 4.4, 4.6 (Steps 1 to 4), 4.8 and 4.10. The quotations in Remarks 8.9.5 and 8.9.8 are from arXiv:1412.0868v2.
- [CP08] V. Cossart, O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Used: Proposition 6.2, as quoted in [CP19].
- [CP09] V. Cossart, O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Cited from the introduction of [CP19] only.
- [Cos92] V. Cossart, Modèle projectif régulier et désingularisation, Math. Ann. 293 (1992), 115-121. Cited in [CP19, Proposition 4.6, Step 4]. We did not read it for this edition [U].
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127. Used: Theorem 1.1 and Section 17, for comparison.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: 7.8.3 (regular loci and completion). The number was not checked [U].
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151-207. Used through Example 8.7.2.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves. Used: Theorem 8.1.24.
- [Pil] O. Piltant, An axiomatic version of Zariski's patching theorem, RACSAM 107 (2013), 91-121. Section 6 is cited in [CP19, Proposition 4.6, Step 4].
- Theorem 8.9.4, Theorem 8.9.6 and Corollary 8.9.7 are Theorems 6.1 and 6.2 and Corollary 6.3 of the research note on the projective induction. The status line of Corollary 8.9.7 carries the correction of its referee report.
