---
title: The patching statement under the hypothesis of T8
nodes: [SG000000BV, SG0000001J]
sources: [KK05, Kuh00, Har, Stacks, Cut20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The patching statement under the hypothesis of T8

Theorem 12.42.2 shows that $\mathrm{RelPrinc}_{4, \rm closed}(k)$ gives Target T8 over $k$. Target T8 has a hypothesis: local uniformization for the valuations with a center on $X$. The local statement $\mathrm{RelPrinc}_{4, \rm closed}(k)$ has no hypothesis. This section asks how much of $\mathrm{RelPrinc}_{4, \rm closed}(k)$ the hypothesis of T8 can supply. The results are these.

1. The hypothesis of T8 is local uniformization in the plain form, and the chain uses it at one place only, Theorem 12.3.9 (Remark 12.46.2).
2. The chain of Theorem 12.42.2 applies $\mathrm{RelPrinc}_{4, \rm closed}(k)$ only to inputs with the function field $K = k(X)$. So the statement $\mathrm{RelPrinc}(K)$ for the one function field $K$ gives a projective regular modification of every $X$ with $k(X) = K$ and $\mathrm{H}_k(X)$ (Lemma 12.46.3).
3. Local uniformization of a valuation does not give punctual local uniformization at its regular centers (Example 12.46.5).
4. Let $v$ be a valuation of rank one with a residue field algebraic over $k$. The pointwise step of Section 12.38 for $v$ at every regular closed center is equivalent to punctual local uniformization at every such center, and it implies the statement $(\mathrm{Pt})$ of Section 14.38 at every affine model, with no hypothesis of local uniformization. If $v$ has local uniformization, then all these statements are equivalent, and they are equivalent to uniformization inside the singular locus at every affine model (Theorem 12.46.6).
5. In rank $2$ this fails: the valuation of Example 14.39.13 satisfies condition (C) at the origin of $\mathbb{A}^4 = \operatorname{Spec} k[t, tz, tw_3, tw_4]$, and it has punctual local uniformization there, but $(\mathrm{Pt})$ fails at another affine model (Example 12.46.10).
6. Under local uniformization for every valuation of $K/k$, four statements give $\mathrm{RelPrinc}(K)$: $(\mathrm{Pt})$ in rank one, the pointwise step in rank at least $2$, and a patching statement. Conversely, $\mathrm{RelPrinc}(K)$ gives all four, with no hypothesis (Theorem 12.46.11). The equivalence is formal in one place, and it proves no new case of T8 (Remark 12.46.12).
7. Problem 12.46.13 lists the open cases by class of valuation. It contains a class that Problem 12.38.30, parts 1 and 2, does not contain: the Abhyankar valuations that fail (C) with $\dim R_w = 1$.

Every proof is a reading of results proved elsewhere in the handbook. The new arguments are short: the audit of Lemma 12.46.3, the assembly in Theorem 12.46.6, and the computation of Example 12.46.10. Nothing here is in Lean.

### Conventions

We keep the Conventions of Section 12.38 and the setting of Section 14.42. So $k$ is a field, an input over $k$ is as in Definition 12.32.20, $\mathrm{LU}^{\rm rel}(v, Y)$ is as in Definition 12.38.1, condition (C) is as in Lemma 12.38.15, and $S_J$, $w$, $\mathfrak{p}_w$ and $R_w$ are as in Section 12.38. A valuation $v$ of $K$ is *centered at* $s$ if $\mathcal{O}_{X, s} \subseteq \mathcal{O}_v$ and $\mathfrak{m}_v \cap \mathcal{O}_{X, s}$ is the maximal ideal. We use Section 14.39 with its base field $K$ replaced by $k$ and its function field $E$ replaced by $K$. An *affine model* of $v$ over $k$ is a finitely generated $k$-subalgebra $C \subseteq \mathcal{O}_v$ with fraction field $K$. Its center is $\mathfrak{m}_v \cap C$. A *uniformizing model* is an affine model $B$ such that $B$ is regular at its center (Section 14.15). Punctual ideals, punctual local rings and the phrase "punctually uniformized at $C$" are as in Definition 14.38.2, part 2, and $\mathrm{PLU}(B)$ and "uniformized at $C$ inside the singular locus" are as in Definition 14.39.4. $\mathrm{PLU}(A, v)$ is as in Definition 14.42.2. "Local uniformization" is the plain form of Definition 12.1.3, part 1, which is equivalent to the affine form by Lemma 12.1.4, part 3.

### The statements

**Definition 12.46.1 (closed valuations and the statements over one function field).** Let $k$ be a field, and let $K/k$ be a function field of transcendence degree 4.

1. A valuation $v$ of $K/k$ is *closed* if its residue field $\kappa_v$ is algebraic over $k$.
2. A *regular closed center* of $v$ is a pair $(X', s)$, where $X'$ is a model of $K/k$ (Definition 12.2.1) that is regular and quasi-projective over $k$, and $v$ is centered at the point $s \in X'$.
3. $\mathrm{RelPrinc}(K)$ is the statement: every input $(X, I, s, f \colon Y \to X_s)$ over $k$ with $k(X) = K$ has a repair (Definition 12.32.20).
4. $\mathrm{H}(K)$ is the statement: every valuation of $K/k$ has local uniformization.
5. $\mathrm{PS}(v)$, the *pointwise step* for $v$, is the statement: for every regular closed center $(X', s)$ of $v$ and every input $(X', I, s, f \colon Y \to X'_s)$ with this $X'$ and this $s$, $\mathrm{LU}^{\rm rel}(v, Y)$ holds. We say that $\mathrm{PS}(v)$ holds *in blowup form* if $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form for all these inputs.
6. For an affine model $C$ of $v$ over $k$, $(\mathrm{Pt})(C)$ is the statement: if $v$ has a uniformizing model over $k$ that contains $C$, then $v$ is punctually uniformized at $C$. This is the statement of Corollary 14.38.7, part 2, read for $v$ over $k$, as in Corollary 14.40.6, part 2.
7. $(\mathrm{PT1})(K)$ is the statement: $(\mathrm{Pt})(C)$ holds for every closed valuation $v$ of $K/k$ of rank one and every affine model $C$ of $v$ over $k$.
8. $(\mathrm{PW2})(K)$ is the statement: $\mathrm{PS}(v)$ holds for every closed valuation $v$ of $K/k$ of rank at least $2$.
9. $(\mathrm{PATCH})(K)$ is the statement: if $\mathrm{PS}(v)$ holds for every closed valuation $v$ of $K/k$, then $\mathrm{RelPrinc}(K)$ holds.
10. $\mathrm{K1}(K)$, $\mathrm{K2}(K)$ and $\mathrm{Fund}_4(K)$ are the statements of Definition 12.13.15, parts 2, 3 and 1, restricted to the function field $K$: in part 2 only for the varieties $U$ with function field $K$, in parts 1 and 3 only for the pairs and triples of normal projective models of $K/k$.

Lean: none.

Status: definitions.

A closed valuation is not trivial, because the residue field of the trivial valuation is $K$, which is not algebraic over $k$. If $v$ is centered at $s \in X'$, then $\kappa(s) \subseteq \kappa_v$, so for a closed valuation $\kappa(s)$ is algebraic over $k$ and $s$ is a closed point of $X'$. So the local ring $\mathcal{O}_{X', s}$ has dimension 4, and the data $(X', I, s, f)$ in part 5 are inputs in the sense of Definition 12.32.20 as soon as $s$ lies in the non-invertible locus of $I$ and (H1) and (H2) hold. By Lemma 12.38.2, these are the valuations at which the goodness of an input is tested. A repair of an input is good at every point, so $\mathrm{RelPrinc}(K)$ gives $\mathrm{PS}(v)$ for every closed valuation $v$ of $K/k$.

**Remark 12.46.2 (what T8 assumes, and where it enters).** Conjecture 12.1.1 assumes that each valuation of $k(X)/k$ with a center on $X$ has local uniformization in the plain form of Definition 12.1.3, part 1. Definition 12.13.1 calls this hypothesis $\mathrm{H}_k(X)$. By Lemma 12.1.4, part 3, the plain form is equivalent to the affine form. It is not the weak form $\mathrm{LU}^-$, the existence form or the embedded form. The proof of Target T8 from $\mathrm{Fund}_4$ uses $\mathrm{H}_k(X)$ in Step 2 of Proposition 12.1.7 and in the same step of Theorem 12.13.16, and only there. That step gives it to Theorem 12.3.9, part 1, and Step 2 of the proof of Theorem 12.13.16 says that the hypothesis of Theorem 12.3.9, part 1, is $\mathrm{H}_k(X)$. The paragraph after the proof of Proposition 12.1.7 says that local uniformization is not used for valuations without a center on $X$. Parts 1 to 3 of Theorem 12.42.2 use no local uniformization. So the hypothesis of T8 enters the chain of Theorem 12.42.2 only in part 4, through Theorem 12.3.9. The statement $\mathrm{LU}^{\rm reg}_{\rm loc}$ of Definition 12.19.10 is of another kind. By Theorem 12.19.11 it is equivalent to $\mathrm{Fund}_4$, so it is on the side of the conclusion of the chain. It asks for no isomorphism over a regular locus and for no principal ideal, and we do not know whether it implies $\mathrm{PLU}$ or $(\mathrm{Pt})$ for any class of valuations.

Lean: none.

Status: a reading of Sections 12.1, 12.13, 12.19 and 12.42. It proves nothing new.

### The audit of the chain

**Lemma 12.46.3 (the chain needs only the one function field).** Let $k$ be a field of characteristic $p > 0$, let $K/k$ be a function field of transcendence degree 4, and assume $\mathrm{RelPrinc}(K)$. Then $\mathrm{K1}(K)$, $\mathrm{K2}(K)$ and $\mathrm{Fund}_4(K)$ hold. Every variety $X$ of dimension 4 over $k$ with function field $K$ and with $\mathrm{H}_k(X)$ has a regular modification $X' \to X$ that is projective.

Lean: none.

Status: proved here, given Theorem 12.42.2 and the results that its proof cites, with their status.

*Proof.* The proof of Theorem 12.42.2 gives the claims, if each call that it makes to $\mathrm{RelPrinc}_{4, \rm closed}(k)$, to $\mathrm{K1}(k)$ or to $\mathrm{Fund}_4(k)$ is a call at data with function field $K$. A call to $\mathrm{K1}(k)$ goes through Theorem 12.32.22, which calls $\mathrm{RelPrinc}_{4, \rm closed}(k)$ only at inputs whose base is the base of $\mathrm{K1}$. The table lists every call. In it, $V_0$, $V_1$ and $V_2$ are normal projective models of $K/k$, and the sets $U_0$, $U_1$, $\tilde U_2$, $U_a$, $U_b$ and $F'$ are as in the places cited.

| Place in the chain | Open statement called | Data of the call | Function field |
|---|---|---|---|
| Theorem 12.13.16, Steps 3 and 4 | $\mathrm{Fund}_4(k)$ | pairs of normal projective models of $k(X)/k$ | $K$ |
| Theorem 12.13.17, through Construction 12.7.11, Steps 2 and 3 | $\mathrm{K1}(k)$, through Theorem 12.32.22 | the ideal $I$ on $U_0 = \operatorname{Reg} V_0$ and the ideal $\mathcal{K}$ on $U_1 = \operatorname{Reg} V_1$ | $K$ |
| Theorem 12.13.17, through Theorem 12.7.13, Step 5 | $\mathrm{K1}(k)$, through Theorem 12.32.22 | the ideal $J_2$ on $\tilde U_2 \subseteq \operatorname{Reg} V_2$ | $K$ |
| Corollary 12.36.17, the induction started on $A_a'$ (Remark 12.32.23(a)) | $\mathrm{RelPrinc}_{4, \rm closed}(k)$ | the inputs $(U_a, \mathcal{K}, s, W \times_{U_a} (U_a)_s)$, with $U_a \subseteq U_1$, $s \in F'$ and $W$ a model of the induction | $K$ |
| Corollary 12.36.17, through Proposition 12.26.18 and Corollary 12.26.19, part 4 | $\mathrm{K1}(k)$, applied on the base itself (Corollary 12.16.3 and Proposition 12.8.7) | ideals on $U_b \subseteq U_1$ | $K$ |
| Theorem 12.32.22 (Theorem C) | $\mathrm{RelPrinc}_{4, \rm closed}(k)$ | the inputs $(X, I, s, W \times_X X_s)$, with $X$ the base of $\mathrm{K1}$, $W$ a model of the induction and $s \in B(W)$ | $k(X)$ |
| Theorems 12.36.5, 12.36.9 and 12.36.16 | off the chain, listed for completeness | none: Corollary 12.36.17 does not use their statements (the paragraph after Theorem 12.42.2) | none |

In each row the data have function field $K$. The base of each call is an open subset of $\operatorname{Reg} V$ for a normal projective model $V$ of $K/k$, so its function field is $K$. In the row of Theorem 12.32.22, $k(X)$ is $K$, because the bases $X$ on which the chain calls $\mathrm{K1}(k)$ are the sets $U_0$, $U_1$, $\tilde U_2$ and $U_b$ of the other rows. The other steps of the chain call nothing open. Theorem 12.36.14, with Lemma 12.36.11 and Propositions 12.36.12 and 12.36.13, uses neither $\mathrm{K1}$ nor $\mathrm{RelPrinc}_{4, \rm closed}$, and it is proved given Theorems 12.5.7 and 12.35.1. Lemma 12.26.4, part 3, and Lemma 12.26.20 are proved. Theorem 12.32.17, which gives the first model of the induction of Theorem 12.32.22, is proved given Theorems 12.21.2 and 12.5.7 and [Stacks, Tag 0C5R]. Theorem 12.3.9 is proved. So $\mathrm{RelPrinc}(K)$ gives $\mathrm{K1}(K)$ (Theorem 12.42.2, part 1), $\mathrm{K2}(K)$ (part 2) and $\mathrm{Fund}_4(K)$ (part 3), and Theorem 12.13.16 applied to $X$ gives the projective regular modification (part 4). $\square$

The data of the table are the only data that the chain produces. Conversely, every regular quasi-projective 4-fold $U$ with function field $K$ is an open subset of $\operatorname{Reg} V$ for a normal projective model $V$ of $K/k$: take the closure of $U$ in a projective space and normalize it. The normalization is an isomorphism over the normal locus, which contains $U$. So the bases of $\mathrm{RelPrinc}(K)$ are the open subsets of the regular loci of the normal projective models of $K/k$, and Lemma 12.46.3 does not make the statement $\mathrm{RelPrinc}(K)$ smaller than this.

**Remark 12.46.4 (the hypothesis $\mathrm{H}(K)$ and the hypothesis $\mathrm{H}_k(X)$).** Let $X$ be a variety of dimension 4 over $k$ with function field $K$. Then $\mathrm{H}(K)$ implies $\mathrm{H}_k(X)$. If $X$ is proper over $k$, then $\operatorname{ZR}_X = \operatorname{ZR}(K/k)$ by Proposition 12.2.8, part 1, which is the valuative criterion [Har, Chapter II, Theorem 4.7]. So for proper $X$ the two hypotheses are the same. If $X$ is not proper, then $\mathrm{H}(K)$ also asks for local uniformization of the valuations without a center on $X$. For these valuations local uniformization is open in the same way as for the valuations with a center on $X$. So $\mathrm{H}(K)$ is not a small extra condition, and for $X$ not proper, Theorem 12.46.11 below assumes more than Target T8 does. The reason for $\mathrm{H}(K)$ is this. The bases in Lemma 12.46.3 are open in $\operatorname{Reg} V$ for normal projective models $V$, so a closed point $s$ of a base can lie over the boundary of $X$. Then a closed valuation centered at $s$ need not have a center on $X$, and $\mathrm{H}_k(X)$ says nothing about it. The statement $(\mathrm{PATCH})(K)$ ranges over all inputs with function field $K$, including these. A relative form would restrict Lemma 12.46.3 and $(\mathrm{PATCH})(K)$ together to inputs over $X$, for example by models $V_i$ that dominate a fixed compactification of $X$. We have not checked that the chain allows this. So we state Theorem 12.46.11 under $\mathrm{H}(K)$ only.

Lean: none.

Status: the equality for proper $X$ is proved here, given Proposition 12.2.8. The relative form is not proved.

### Local uniformization does not give punctual local uniformization

**Example 12.46.5 (local uniformization without $\mathrm{PLU}$).** Let $v$ be the valuation of Example 12.38.23 on $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$. It is an Abhyankar valuation of rank 2 with residue field $k$, so it is closed. Its residue field is separable over $k$, so Theorem 12.38.4 applies. For each finite set $\mathcal{F} \subseteq \mathcal{O}_v$ it gives a smooth point $x'$ of a model $X'$ with $\mathcal{F} \subseteq \mathcal{O}_{X', x'}$. An affine open neighbourhood of $x'$ and $\mathcal{F}$ generate an affine model of $v$ that is regular at its center, by the intermediate ring lemma of Section 14.39. So $v$ has local uniformization in the affine form, and in the plain form by Lemma 12.1.4, part 3. Condition (C) fails, and $\operatorname{ht}\mathfrak{p}_w = 2$, so $\mathrm{PLU}(A, v)$ fails by Proposition 12.38.22, part 4 (Remark 14.42.5). So local uniformization of $v$ does not give $\mathrm{PLU}(A, v)$.

Lean: none.

Status: proved here, given Theorem 12.38.4 ([KK05, Theorem 1.1]) and Proposition 12.38.22.

The example lies outside (C). Without (C), the failure of $\mathrm{PLU}(A, v)$ does not show that the pointwise step fails at $A$, because the converse direction, Theorem 14.42.4, part 2, needs (C). For the Abhyankar valuations with $\kappa_v$ separable over $k$, local uniformization holds unconditionally by Theorem 12.38.4. So for them the hypothesis of T8 gives nothing new, and the open part of the pointwise step is purely relative.

### Rank one

**Theorem 12.46.6 (the pointwise step in rank one).** Let $k$ be a field, let $K/k$ be a function field of transcendence degree 4, and let $v$ be a closed valuation of $K/k$ of rank one. Consider these statements.

1. $\mathrm{PS}(v)$ holds.
2. $\mathrm{PLU}(\mathcal{O}_{X', s}, v)$ holds for every regular closed center $(X', s)$ of $v$.
3. $\mathrm{PLU}(C)$ holds for every affine model $C$ of $v$ over $k$.
4. $(\mathrm{Pt})(C)$ holds for every affine model $C$ of $v$ over $k$.
5. $v$ is punctually uniformized at every affine model $C$ of $v$ over $k$.
6. $v$ is uniformized inside the singular locus at every affine model $C$ of $v$ over $k$.

Then statements 1 and 2 are equivalent, and if they hold, $\mathrm{PS}(v)$ holds in blowup form. Statements 3, 5 and 6 are equivalent. Statement 3 implies statement 2, and statement 2 implies statement 4. None of this uses local uniformization. If $v$ has local uniformization, then statement 4 implies statement 5, and all six statements are equivalent.

Lean: none.

Status: proved here, given Theorem 12.3.6, Lemma 12.1.4, Lemma 12.38.15, Theorems 14.39.5 and 14.39.6, Lemma 14.42.3 and Theorem 14.42.4.

*Proof.* The valuation $v$ has rank one, so it is not trivial, and Sections 14.39 and 14.42 apply to it.

(1) $\Leftrightarrow$ (2). Let $(X', s)$ be a regular closed center of $v$, and put $A = \mathcal{O}_{X', s}$. By Lemma 12.38.15, last sentence, $v$ satisfies (C) at $s$. If statement 1 holds, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds for the inputs $(X', \mathcal{J}_s, s, \operatorname{Bl}_J X'_s)$ of Theorem 14.42.4, part 2, and that part gives $\mathrm{PLU}(A, v)$. Conversely, if $\mathrm{PLU}(A, v)$ holds, then Theorem 14.42.4, part 1, gives $\mathrm{LU}^{\rm rel}(v, Y)$ in blowup form for every input at $(X', s)$. Part 1 needs neither (C) nor a hypothesis on the rank.

(2) $\Rightarrow$ (4). Let $C$ be an affine model, and let $B \supseteq C$ be a uniformizing model, as in the hypothesis of $(\mathrm{Pt})(C)$. Let $\mathfrak{b}$ be the center of $v$ on $B$. The domain $B/\mathfrak{b}$ embeds in $\kappa_v$, so it is algebraic over $k$, hence a field, and $\mathfrak{b}$ is a maximal ideal. The regular locus of $\operatorname{Spec} B$ is open (Theorem 12.3.6) and contains $\mathfrak{b}$. So there is $g \in B \setminus \mathfrak{b}$ with $B_g$ regular. Since $v(g) = 0$, we have $B_g \subseteq \mathcal{O}_v$, and $C \subseteq B \subseteq B_g$ are affine models. The scheme $X' = \operatorname{Spec} B_g$ is a regular affine model of $K/k$, and $v$ is centered at the closed point $s = \mathfrak{b}B_g$, with $\mathcal{O}_{X', s} = B_{\mathfrak{b}}$. So $(X', s)$ is a regular closed center of $v$. By statement 2, $\mathrm{PLU}(B_{\mathfrak{b}}, v)$ holds. By Lemma 14.42.3, applied to the affine open neighbourhood $X'$ of $s$ in $X'$, $\mathrm{PLU}(B_g)$ holds. Theorem 14.39.6, part 2, applied to $C \subseteq B_g$, shows that $v$ is punctually uniformized at $C$. This is the conclusion of $(\mathrm{Pt})(C)$.

(3) $\Rightarrow$ (2). Let $(X', s)$ be a regular closed center, and let $\operatorname{Spec} B$ be an affine open neighbourhood of $s$ in $X'$. By Lemma 14.42.3, $B$ is an affine model of $v$, and $\mathrm{PLU}(B)$ is equivalent to $\mathrm{PLU}(\mathcal{O}_{X', s}, v)$. Statement 3 gives $\mathrm{PLU}(B)$.

(3) $\Leftrightarrow$ (5). Let $C$ be an affine model, and apply Theorem 14.39.6, part 3, with $C_0 = C$. If statement 3 holds, then statement 2 of that part holds for $C_0$, so statement 1 of that part holds, and $v$ is punctually uniformized at $C$. If statement 5 holds, then statement 1 of that part holds for $C_0$, so statement 2 of that part holds, and $\mathrm{PLU}(C)$ holds.

(5) $\Leftrightarrow$ (6). Theorem 14.39.5, part 1, gives (5) $\Rightarrow$ (6). For the converse, let $C$ be an affine model. Statement 6 gives uniformization inside the singular locus at every affine model that contains $C$, and Theorem 14.39.5, part 3, with $C_0 = C$, gives that $v$ is punctually uniformized at $C$.

(4) $\Rightarrow$ (5) under local uniformization. Let $C$ be an affine model, and let $Z$ be a finite set of generators of the $k$-algebra $C$. Local uniformization in the affine form (Lemma 12.1.4, part 3) gives a uniformizing model $B \supseteq Z$, so $B \supseteq C$. Then $(\mathrm{Pt})(C)$ gives that $v$ is punctually uniformized at $C$.

With local uniformization the implications close the circle (5) $\Rightarrow$ (3) $\Rightarrow$ (2) $\Rightarrow$ (4) $\Rightarrow$ (5), and (1) $\Leftrightarrow$ (2) and (5) $\Leftrightarrow$ (6) join the other two statements. $\square$

Statement 6 is the form that blowups with centers inside the singular locus would give. An embedded proof of local uniformization makes a sequence of blowups whose centers lie in the singular loci of the successive models. Each such center lies over $\operatorname{Sing} C$, because a blowup with a center in the singular locus is an isomorphism over the regular locus. Statement 6 asks for one blowup of $C$ along an ideal $K'$ with $\mathfrak{s}(C)^M C_{\mathfrak{c}} \subseteq K' C_{\mathfrak{c}}$. That the composite of such a sequence has this form is plausible, but it needs an argument, and we have not checked that the known embedded proofs give statement 6.

**Corollary 12.46.7 (rank one and $\mathrm{RelPrinc}(K)$).** Let $k$ be a field, and let $K/k$ be a function field of transcendence degree 4.

1. $\mathrm{RelPrinc}(K)$ implies $(\mathrm{PT1})(K)$.
2. Assume $\mathrm{H}(K)$ and $(\mathrm{PT1})(K)$. Then $\mathrm{PS}(v)$ holds in blowup form for every closed valuation $v$ of $K/k$ of rank one.

Lean: none.

Status: proved here, given Theorem 12.46.6.

*Proof.* 1. By the paragraph after Definition 12.46.1, $\mathrm{RelPrinc}(K)$ gives $\mathrm{PS}(v)$ for every closed valuation $v$. For $v$ of rank one, Theorem 12.46.6, (1) $\Rightarrow$ (2) $\Rightarrow$ (4), gives $(\mathrm{Pt})(C)$ at every affine model $C$. No local uniformization is used.

2. Let $v$ be closed of rank one. By $\mathrm{H}(K)$ it has local uniformization, and by $(\mathrm{PT1})(K)$ statement 4 of Theorem 12.46.6 holds. So statement 1 holds, in blowup form. $\square$

**Remark 12.46.8 (the known cases of $(\mathrm{PT1})(K)$).** Let $v$ be a closed valuation of $K/k$ of rank one.

1. *Discrete valuations.* If $vK \cong \mathbb{Z}$, then at every regular closed center $(X', s)$ the quadratic sequence of $\mathcal{O}_{X', s}$ along $v$ reaches $\mathcal{O}_v$ (Lemma 14.40.1, part 3), and Corollary 14.42.6, part 1, gives $\mathrm{PLU}(\mathcal{O}_{X', s}, v)$. So statement 2 of Theorem 12.46.6 holds, and statement 4 follows with no local uniformization. For the valuations of reduced type, Corollary 14.40.6, part 2, gives statement 4 directly.
2. *Quadratic sequences.* If the quadratic sequence reaches $\mathcal{O}_v$ at every regular closed center of $v$, then the same argument gives statements 2 and 4. If every affine model of $v$ lies in an affine model $B$ that is regular at its center and whose quadratic sequence reaches $\mathcal{O}_v$, then Corollary 14.39.7, part 1, gives $\mathrm{PLU}(B)$ for these $B$, and Theorem 14.39.6, part 3, gives statement 5, hence all six statements. If the sequence reaches $\mathcal{O}_v$ at one regular center $A$ only, then Corollary 14.42.6 gives the pointwise step at $A$ only, and Theorem 14.39.6, part 2, gives $(\mathrm{Pt})(C)$ only for the affine models $C$ contained in the model $B$ of Lemma 14.42.3. This is not $(\mathrm{PT1})(K)$ for $v$.
3. *Abhyankar valuations.* If $\operatorname{rr}(v) = 4$ and $\kappa_v$ is separable over $k$, then $v$ satisfies (C) at every center (Lemma 12.38.15), and Theorem 12.38.16 with Remark 12.38.20 gives $\mathrm{PS}(v)$ in blowup form. So statement 1, and hence statement 4, of Theorem 12.46.6 holds. Theorem 14.39.9 gives statement 5 when $k$ is perfect and algebraically closed in $K$. The paragraph after its proof says that the proof uses only that $\kappa_v$ is separable over $k$.

The open part of $(\mathrm{PT1})(K)$ is the closed valuations of rank one that are not discrete and not Abhyankar valuations, outside the cases of item 2, and the Abhyankar valuations of rank one with $\kappa_v$ not separable over $k$, which occur only for $k$ imperfect. Remark 14.42.7 says that, in rank one, one statement serves kernel P and kernel G. Both $(\mathrm{PT1})(K)$, for every $K$, and the input $(\mathrm{Pt})$ of kernel G follow from one uniform statement: $(\mathrm{Pt})(C)$ at every affine model, for every valuation of rank one with residue field algebraic over the base field, of a function field of transcendence degree 4 over any field of characteristic $p$. The two are not the same statement. Kernel G needs $(\mathrm{Pt})(A[k_s])$ for $\nu_s$ over $k_s$ at the models $A \supseteq A_0$ over $k$, and only for the valuations of reduced type (Corollary 14.38.7, part 2). The statement $(\mathrm{PT1})(K)$ needs $(\mathrm{Pt})$ for $v$ over $k$ at every affine model, also in the complete case with $\kappa_v/k$ separable, which the reduced type excludes.

Lean: none.

Status: items 1 to 3 are proved here, given the results cited in them. The rest is a description of what is open.

**Remark 12.46.9 (the test case of Example 12.38.29).** Let $v$ be the valuation of Example 12.38.29 on $F = k(u_1, \dots, u_4)$, with $u_1 = 1/\theta$, $u_2 = z$, $u_3 = x_3$ and $u_4 = x_4$. It is centered at the origin of $\operatorname{Spec} B$, $B = k[u_1, \dots, u_4]$, its residue field is $k$, and its value group is $\Gamma_p + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$, of rank one and rational rank 3 and not finitely generated (Claim 3). So it is closed, of rank one, not discrete and not an Abhyankar valuation, and it lies in the open part of $(\mathrm{PT1})(F)$. Put $A = B_{(u_1, \dots, u_4)}$. Assume that $v$ has local uniformization, for example under $\mathrm{H}(F)$, and that $(\mathrm{Pt})(C)$ holds for every affine model $C \supseteq B$. Then Theorem 14.39.6, part 4, with $C_0 = B$, gives the statements of part 3, so $\mathrm{PLU}(B)$ holds, and Lemma 14.42.3 gives $\mathrm{PLU}(A, v)$. By Theorem 14.42.4, part 3, this is the pointwise step at $(\mathbb{A}^4_k, 0)$. Without local uniformization, part 4 does not apply. Conversely, $\mathrm{PLU}(A, v)$ gives punctual uniformization at the affine models $C \subseteq B$ only (Theorem 14.39.6, part 2). Remark 14.39.12 describes the same gap for kernel G: we do not know that punctual uniformization passes from a model to the models above it. We know no argument that gives $\mathrm{PLU}(A, v)$ from the local uniformization of $v$. For this $v$, Section 12.48 proves $\mathrm{PLU}(A, v)$ and local uniformization directly, from a product structure of $v$ (Corollary 12.48.7). It proves $\mathrm{PLU}$ at the product models above $B$ only. Section 12.49 shows that the product models are not cofinal above $B$ (Proposition 12.49.1), and it proves $\mathrm{PLU}(C)$ at every affine model $C$ of $v$ by another route (Theorem 12.49.4). So $(\mathrm{Pt})(C)$ holds at every affine model $C \supseteq B$, with no hypothesis of local uniformization, and the pointwise step holds at every regular closed center of $v$ (Corollary 12.49.7, and Theorem 12.46.6, statement 3). The gap described above stays open for other valuations.

Lean: none.

Status: the deduction under local uniformization is proved here, given Theorems 14.39.6 and 14.42.4 and Lemma 14.42.3. $\mathrm{PLU}(A, v)$ is proved in Section 12.48 (Corollary 12.48.7), and $\mathrm{PLU}$ and $(\mathrm{Pt})$ at every affine model of $v$ are proved in Section 12.49 (Theorem 12.49.4 and Corollary 12.49.7).

### Rank two

**Example 12.46.10 ($\mathrm{PLU}$ at a center with (C), and $(\mathrm{Pt})$ fails).** Let $k$ be a field, let $E = k(t, z, w_3, w_4)$, and let $\mu$ be the monomial valuation of $k(z, w_3, w_4)$ with $\mu(z) = 1$, $\mu(w_3) = \sqrt{2}$ and $\mu(w_4) = \sqrt{3}$. Let $\nu$ be $\operatorname{ord}_t$ composed with $\mu$: for $f \in k[t, z, w_3, w_4]$ nonzero, write $f = t^a g$ with $g(0, z, w_3, w_4) \ne 0$, and put $\nu(f) = (a, \mu(g(0, z, w_3, w_4)))$ in $\mathbb{Z} \times \mathbb{R}$ with the lexicographic order. This is the valuation of Example 14.39.13 for $n = 4$.

1. $\nu$ has rank 2, rational rank 4 and residue field $k$. So it is a closed Abhyankar valuation, and it has local uniformization.
2. Put $D = k[t, tz, tw_3, tw_4]$. It is a polynomial ring in 4 variables, $D \subseteq \mathcal{O}_\nu$, its fraction field is $E$, and $\nu$ is centered at the origin $s$ of $\operatorname{Spec} D \cong \mathbb{A}^4_k$. So $(\operatorname{Spec} D, s)$ is a regular closed center of $\nu$.
3. $\nu$ satisfies (C) at $s$. So Theorem 12.38.16 gives $\mathrm{LU}^{\rm rel}(\nu, Y)$ in blowup form for every input $Y$ at $(\operatorname{Spec} D, s)$, and Theorem 14.42.4, part 3, gives $\mathrm{PLU}(D_{\mathfrak{n}}, \nu)$, where $\mathfrak{n} = (t, tz, tw_3, tw_4)$.
4. $(\mathrm{Pt})(C)$ fails for $\nu$ at the affine model $C = k[t^2, t^3, z, w_3, w_4]$. Here $z \notin D$, so $C \not\subseteq D$.
5. At the origin $s_0$ of $\operatorname{Spec} k[t, z, w_3, w_4]$, condition (C) fails, $w = \operatorname{ord}_t$ and $\mathfrak{p}_w = (t)$. For the input $Y = X_{s_0}$ we have $\dim R_w = 1$.

Lean: none.

Status: proved here, given Theorem 12.38.4 ([KK05, Theorem 1.1]), Theorem 12.38.16, Theorem 14.42.4, Proposition 12.38.22 and Example 14.39.13.

*Proof.* 1. The value group is $\mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3})$, because $1, \sqrt{2}, \sqrt{3}$ are linearly independent over $\mathbb{Q}$. It has rank 2 and rational rank 4. The residue field of $\operatorname{ord}_t$ is $k(z, w_3, w_4)$, and the residue field of the monomial valuation $\mu$ with rationally independent weights is $k$. So $\kappa_\nu = k$. Then $\kappa_\nu$ is separable over $k$, and Theorem 12.38.4 gives local uniformization as in Example 12.46.5.

2. The four elements $t, tz, tw_3, tw_4$ generate the field $E$, because $z = tz/t$ and $w_j = tw_j/t$. The field $E$ has transcendence degree 4, so they are algebraically independent, and $D$ is a polynomial ring with fraction field $E$. Their values $(1, 0)$, $(1, 1)$, $(1, \sqrt{2})$ and $(1, \sqrt{3})$ are positive. So $D \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap D$ contains $\mathfrak{n}$. This ideal is maximal, with $D/\mathfrak{n} = k$, so $\mathfrak{m}_\nu \cap D = \mathfrak{n}$.

3. The coarsening $\nu_1$ of Lemma 12.38.15 is $\operatorname{ord}_t$. A nonzero element of $\mathfrak{n}$ is a polynomial in $t, tz, tw_3, tw_4$ with no constant term, so it is divisible by $t$ in $k[t, z, w_3, w_4]$, and $\operatorname{ord}_t$ is at least $1$ on it. An element of $D \setminus \mathfrak{n}$ has a nonzero constant term, so $\operatorname{ord}_t$ is $0$ on it. So $\operatorname{ord}_t$ is positive on every nonzero element of the maximal ideal of $D_{\mathfrak{n}}$, and (C) holds. The hypotheses (Abh), (Res) and (Sep) of Theorem 12.38.16 hold, because $\operatorname{rr}(\nu) = 4$ and $\kappa_\nu = \kappa(s) = k$. Theorem 12.38.16 gives statement 1 of Theorem 14.42.4, part 3, and that part gives statement 4.

4. This is Example 14.39.13 for $n = 4$: the valuation of $k(z, w_3, w_4)$ is centered at the origin of $k[z, w_3, w_4]$, because its weights are positive. The model $k[t, z, w_3, w_4]$ is a uniformizing model that contains $C$, and the center of $\operatorname{ord}_t$ on $C$ has a local ring that is not normal. So $(\mathrm{Pt})(C)$ fails by Proposition 14.39.3, part 3. Each element of $D$ is a sum of terms $c\, t^{e} z^{a} w_3^{b} w_4^{c'}$ with $e \ge a + b + c'$, so $z \notin D$.

5. At $s_0$ the center of $\operatorname{ord}_t$ is $(t)$, which is not the maximal ideal, so (C) fails. The coarsenings of $\nu$ are $\nu$, $\operatorname{ord}_t$ and the trivial valuation, so $w = \operatorname{ord}_t$ and $\mathfrak{p}_w = (t)$. For $Y = X_{s_0}$, Proposition 12.38.22, part 3, gives $R_w = A_{(t)}$ with $A = k[t, z, w_3, w_4]_{(t, z, w_3, w_4)}$, a discrete valuation ring. $\square$

So, in rank 2, punctual local uniformization at a regular center where (C) holds does not give $(\mathrm{Pt})$ at all affine models, even for one valuation. In rank at least 2 the target is $\mathrm{PLU}$ at the regular centers with (C), not $(\mathrm{Pt})$. The proof of Theorem 14.39.6 uses fact (A) of Section 14.39. In rank at least 2, fact (A) holds at a model $C$ only if the coarsening $\nu_1$ is positive on the center of $\nu$ on $C$, that is, only if (C) holds at $C$. Condition (C) at one model does not pass to the models above it: $k[t, z, w_3, w_4] = D[\mathfrak{n}/t]$ is a chart of the blowup of the origin of $\operatorname{Spec} D$, and the center of $\nu_1 = \operatorname{ord}_t$ on it is $(t)$, which is not a closed point. Part 5 shows that the same valuation lies in the class of Problem 12.46.13, part 4, at another regular closed center. That class depends on the pair of the valuation and the input, not on the valuation alone.

### The conditional statement

**Theorem 12.46.11 (the patching statement under local uniformization).** Let $k$ be a field of characteristic $p > 0$, and let $K/k$ be a function field of transcendence degree 4.

1. Assume $\mathrm{H}(K)$, $(\mathrm{PT1})(K)$, $(\mathrm{PW2})(K)$ and $(\mathrm{PATCH})(K)$. Then $\mathrm{RelPrinc}(K)$ holds, so $\mathrm{K1}(K)$, $\mathrm{K2}(K)$ and $\mathrm{Fund}_4(K)$ hold, and every variety $X$ of dimension 4 over $k$ with function field $K$ has a regular modification $X' \to X$ that is projective.
2. Conversely, $\mathrm{RelPrinc}(K)$ implies $(\mathrm{PT1})(K)$, $(\mathrm{PW2})(K)$ and $(\mathrm{PATCH})(K)$, with no hypothesis of local uniformization.

Lean: none.

Status: proved here, given Lemma 12.46.3 and Corollary 12.46.7. The hypotheses $(\mathrm{PT1})(K)$, $(\mathrm{PW2})(K)$ and $(\mathrm{PATCH})(K)$ are open in general, and $\mathrm{H}(K)$ is open in characteristic $p$.

*Proof.* 1. Let $v$ be a closed valuation of $K/k$. If $v$ has rank one, Corollary 12.46.7, part 2, gives $\mathrm{PS}(v)$. If $v$ has rank at least 2, $(\mathrm{PW2})(K)$ gives $\mathrm{PS}(v)$. So the hypothesis of $(\mathrm{PATCH})(K)$ holds, and $\mathrm{RelPrinc}(K)$ follows. Lemma 12.46.3 gives the rest. It needs $\mathrm{H}_k(X)$, which $\mathrm{H}(K)$ contains (Remark 12.46.4).

2. Corollary 12.46.7, part 1, gives $(\mathrm{PT1})(K)$. The paragraph after Definition 12.46.1 gives $\mathrm{PS}(v)$ for every closed $v$, in particular $(\mathrm{PW2})(K)$. The statement $(\mathrm{PATCH})(K)$ is an implication whose conclusion is $\mathrm{RelPrinc}(K)$, so it holds. $\square$

**Remark 12.46.12 (what Theorem 12.46.11 says).**

1. *The equivalence is formal.* Under $\mathrm{H}(K)$, Theorem 12.46.11 says that $\mathrm{RelPrinc}(K)$ is equivalent to the conjunction of $(\mathrm{PT1})(K)$, $(\mathrm{PW2})(K)$ and $(\mathrm{PATCH})(K)$. One of the three conjuncts is the implication to $\mathrm{RelPrinc}(K)$ itself. So the content of the theorem is two statements: $\mathrm{RelPrinc}(K)$ implies $(\mathrm{PT1})(K)$ and $(\mathrm{PW2})(K)$, and the deduction of part 1. It is not a reduction of $\mathrm{RelPrinc}(K)$ to smaller statements.
2. *The patching step.* $(\mathrm{PATCH})(K)$ is a global form of the patching step of Problem 12.38.30, part 3. It assumes the pointwise step at all inputs with function field $K$, also at the blowups of a given input and at other regular closed centers, not only at the one input to be repaired. Section 12.50 works with one input at a time. It reduces the patching step for one input to $\mathrm{LU}^{\rm rel}$ in blowup form, a relative form of Theorem 12.36.14 and the finiteness of a tree of descendants (Theorem 12.50.19 and Problem 12.50.29).
3. *Rank at least 2.* The hypothesis $(\mathrm{PW2})(K)$ stays separate. The reduction to $(\mathrm{Pt})$ fails in rank at least 2: $(\mathrm{Pt})$ can fail at an affine model while $\mathrm{PLU}$ holds at a regular center with (C) (Example 12.46.10). Under (C), Section 12.53 reduces the pointwise step in rank at least 2 to data in rank one: $\mathrm{PLU}(A, v)$ holds if and only if $\mathrm{PLU}(A, v_1)$ holds for the coarsest nontrivial coarsening $v_1$ (Theorem 12.53.5).
4. *No patching over rank one.* Lemma 12.38.2 tests the goodness of an input at the centers of all closed valuations, of every rank. We know no patching argument that uses the centers of the valuations of rank one only.
5. *No new case.* Theorem 12.46.11 reorganizes the open problem. It proves no new case of Target T8 and no new case of $\mathrm{RelPrinc}_{4, \rm closed}(k)$.

Lean: none.

Status: a reading of Theorem 12.46.11 and Example 12.46.10.

### The open cases

**Problem 12.46.13 (the open cases of $\mathrm{RelPrinc}(K)$ by class).** Let $k$ be a field of characteristic $p > 0$, and let $K/k$ be a function field of transcendence degree 4. Let $v$ be a closed valuation of $K/k$, let $(X', s)$ be a regular closed center of $v$, put $A = \mathcal{O}_{X', s}$, and let $Y$ be an input at $(X', s)$. Condition (C) depends on $A$, and $\dim R_w$ depends on $Y$: in Example 12.38.23, $\dim R_w = 2$ for $Y = X_s$ and $\dim R_w = 1$ for $Y = \operatorname{Bl}_{(x_3, x_4)} X_s$. So the classes below are classes of triples $(v, A, Y)$, and of pairs $(v, Y)$ when the center is fixed. Prove $\mathrm{LU}^{\rm rel}(v, Y)$ in each of the following classes.

1. *Rank one, not discrete, not Abhyankar*, outside the case of Corollary 14.42.6. The pointwise step is $\mathrm{PLU}(A, v)$ (Theorem 14.42.4, part 3). Under local uniformization it holds at all regular closed centers if and only if $(\mathrm{Pt})$ holds at all affine models (Theorem 12.46.6). For Example 12.38.29, Section 12.48 proves it at the origin of $\mathbb{A}^4_k$ (Corollary 12.48.7), and Section 12.49 proves it at every regular closed center (Corollary 12.49.7, part 3). For rational rank $1$, Section 12.51 proves it at the origin of $\mathbb{A}^4_k$ when $F$ is generated over a subfield of transcendence degree $2$ by two dense elements (Corollary 12.51.5), and Corollary 12.51.12 gives such a valuation for which the quadratic sequence of $A$ does not reach $\mathcal{O}_v$. The other valuations of rational rank $1$ are Problem 12.51.15.
2. *Rank at least 2, (C) at $A$, not Abhyankar.* The pointwise step is $\mathrm{PLU}(A, v)$ (Theorem 14.42.4, part 3), and this is the target, not $(\mathrm{Pt})$ (Example 12.46.10). Is there a reduction to data in rank one? Yes: Section 12.53 shows that $\mathrm{PLU}(A, v)$ holds if and only if $\mathrm{PLU}(A, v_1)$ holds, where $v_1$ is the coarsest nontrivial coarsening of $v$ (Theorem 12.53.5). It proves the pointwise step when the quadratic sequence of $A$ along $v_1$ reaches $\mathcal{O}_{v_1}$, in particular when $v_1$ is discrete, which includes every $v$ with $d_1 = 3$ (Corollary 12.53.7), when $d_1 = 2$ (Corollary 12.53.8), and when $v_1$ is a Gauss extension as in Proposition 12.53.10. Here $d_1$ is the transcendence degree of the residue field of $v_1$. The case $d_1 = 1$ with $v_1$ not discrete is Problem 12.53.15. Section 12.55 reduces this case to $\mathrm{PLU}$ at one affine model over the field $k(y)$ (Proposition 12.55.4), proves it under the conditions of Corollary 12.55.9 and Theorem 12.55.11, and states the rest as Problem 12.55.15.
3. *Abhyankar, (C) fails at $A$, $\dim R_w \ge 2$.* This is Problem 12.38.30, part 1. Here $\mathrm{PLU}(A, v)$ fails if $\operatorname{ht}\mathfrak{p}_w \ge 2$, and a repair must use ideals that do not come from $A$ (Remark 14.42.5). Proposition 12.53.11, part 4, gives a necessary condition for $\mathrm{PLU}(A, v)$ in the classes 3, 4 and 5.
4. *Abhyankar, (C) fails at $A$, $\dim R_w = 1$.* Problem 12.38.30, parts 1 and 2, does not contain this class. There is no known obstruction: Proposition 12.38.22, part 5, gives none, and the rings $S_J$ can exhaust $\mathcal{O}_v$ (Example 12.38.24). $\mathrm{PLU}(A, v)$ and the pointwise step are open (Remark 14.42.5). Example 12.46.10, part 5, is in this class. If $\mathrm{PLU}(A, v)$ holds, then $A_{\mathfrak{p}_1}$ is the valuation ring of $v_1$, a discrete valuation ring (Proposition 12.53.11, part 4).
5. *Not Abhyankar, (C) fails at $A$.* These valuations have rank at least 2. For $k$ algebraically closed this is part of Problem 12.38.30, part 2. If $\mathrm{PLU}(A, v)$ holds, then $v_1$ is discrete, its residue field has transcendence degree $3$, and the residue valuation of $v$ on it is not an Abhyankar valuation (Proposition 12.53.11, part 4).
6. *Abhyankar, (C) at $A$, $\kappa_v$ not separable over $k$.* This occurs only for $k$ imperfect. Theorem 12.38.16 and Remark 12.38.20 need $\kappa_v$ separable over $k$. In rank at least 2, Remark 12.53.14 proves the pointwise step when $d_1 = 2$ or $d_1 = 3$. Corollary 12.55.3 proves $\mathrm{PLU}(A, v)$ and the pointwise step for every rank and every $d_1$, from the theorem of Cutkosky [Cut20] through Theorem 12.55.2 and, in rank at least 2, Theorem 12.53.5. So part 6 is closed, with $\mathrm{LU}^{\rm rel}(v, Y)$ in the blowup form of Theorem 14.42.4, part 1.
7. *Patching.* Prove $(\mathrm{PATCH})(K)$, or the patching step of Problem 12.38.30, part 3. Section 12.50 reduces the patching step for one input to the three items of Problem 12.50.29.
8. *The relative form.* Restrict Lemma 12.46.3 and $(\mathrm{PATCH})(K)$ to the inputs over a variety $X$ that is not proper, so that Theorem 12.46.11 holds under $\mathrm{H}_k(X)$ in place of $\mathrm{H}(K)$ (Remark 12.46.4).

Lean: none.

Status: open. Parts 1 to 6 cover every closed valuation at every regular closed center outside two proved classes: the Abhyankar valuations with (C) at $A$ and $\kappa_v$ separable over $k$, of every rank (Theorem 12.38.16 and Remark 12.38.20), and the valuations of rank one whose quadratic sequence at $A$ reaches $\mathcal{O}_v$, in particular the discrete valuations (Corollary 14.42.6). Parts 1 to 7 together give $\mathrm{RelPrinc}(K)$, and so Target T8 for the varieties with function field $K$ (Lemma 12.46.3). Toric inputs have a repair for every valuation (Proposition 12.38.26). Section 12.53 proves further cases of parts 2 and 6, and Problem 12.53.15 states the open part of part 2. Section 12.55 closes part 6 (Corollary 12.55.3), proves further cases of part 2 with $d_1 = 1$, and states the rest as Problem 12.55.15.

Indeed, a closed valuation of rank one satisfies (C) at every center (Lemma 12.38.15). If it is an Abhyankar valuation, it is in a proved class or in part 6. If not, it is discrete, or in the case of Corollary 14.42.6, or in part 1. A closed valuation of rank at least 2 with (C) at $A$ is in a proved class, in part 6 or in part 2. Without (C) at $A$, it is in part 3 or 4 if it is an Abhyankar valuation, and in part 5 if not.

### Exercises

1. Show that a closed valuation of $K/k$ is not trivial, and that its center on every model of $K/k$ is a closed point. Hint: the residue field of the center embeds in $\kappa_v$.
2. In Example 12.46.10, show that $D = k[t, tz, tw_3, tw_4]$ is a polynomial ring, that its fraction field is $E$, and that $z \notin D$. Hint: compare the degree in $t$ with the degree in $z, w_3, w_4$ of each monomial.
3. Let $X$ be a proper variety of dimension 4 over $k$ with function field $K$. Show that $\mathrm{H}_k(X)$ and $\mathrm{H}(K)$ are the same statement. Hint: Proposition 12.2.8, part 1.
4. Show directly from the definitions that $\mathrm{RelPrinc}(K)$ implies $(\mathrm{PW2})(K)$. Hint: a repair is good at every point.
5. In Example 12.46.10, part 5, show that the argument of Example 12.38.24 applies and that every element of $\mathcal{O}_\nu$ lies in a ring $S_J$ with $J$ an ideal of $A$ primary to the maximal ideal. Explain why this does not prove $\mathrm{PLU}(A, \nu)$.

### What this section does not prove

- It does not prove $\mathrm{RelPrinc}(K)$ or $\mathrm{RelPrinc}_{4, \rm closed}(k)$ for any field of characteristic $p$, and it proves no new case of Target T8.
- It proves no new case of $(\mathrm{PT1})(K)$, $(\mathrm{PW2})(K)$ or $(\mathrm{PATCH})(K)$. Remark 12.46.8 lists the cases proved elsewhere.
- It does not prove that local uniformization implies $(\mathrm{Pt})$ or $\mathrm{PLU}$ for any class of valuations, and it does not prove that $\mathrm{LU}^{\rm reg}_{\rm loc}$ implies either of them.
- It does not prove the relative form of Lemma 12.46.3 and Theorem 12.46.11 under $\mathrm{H}_k(X)$ for $X$ not proper.
- It does not prove that the known embedded proofs of local uniformization give uniformization inside the singular locus.
- It does not prove a reduction of the pointwise step in rank at least 2 to rank one. Section 12.53 proves one under (C).
- It does not prove the pointwise step for the class of Problem 12.46.13, part 4.
- Nothing in this section is in Lean.

### Status

- Definition 12.46.1: definitions.
- Remark 12.46.2: a reading of Sections 12.1, 12.13, 12.19 and 12.42.
- Lemma 12.46.3: proved here, given Theorem 12.42.2 and the results that its proof cites, with their status.
- Remark 12.46.4: the equality for proper $X$ is proved here, given Proposition 12.2.8. The relative form is not proved.
- Example 12.46.5: proved here, given Theorem 12.38.4 ([KK05, Theorem 1.1]) and Proposition 12.38.22.
- Theorem 12.46.6 and Corollary 12.46.7: proved here, given Theorems 14.39.5, 14.39.6 and 14.42.4, Lemma 14.42.3, Lemma 12.38.15, Lemma 12.1.4 and Theorem 12.3.6.
- Remark 12.46.8: items 1 to 3 proved here, given the results that they cite. The rest describes what is open.
- Remark 12.46.9: the deduction under local uniformization is proved here. $\mathrm{PLU}(A, v)$ for this valuation is proved in Section 12.48, and $\mathrm{PLU}$ and $(\mathrm{Pt})$ at every affine model in Section 12.49.
- Example 12.46.10: proved here, given Theorem 12.38.4, Theorem 12.38.16, Theorem 14.42.4 and Example 14.39.13.
- Theorem 12.46.11: proved here, given Lemma 12.46.3 and Corollary 12.46.7. Its hypotheses are open.
- Remark 12.46.12: a reading.
- Problem 12.46.13: open. Section 12.50 reduces item 7 for one input to Problem 12.50.29. Section 12.53 answers the question of item 2 under (C), proves item 2 in the cases of Corollaries 12.53.7 and 12.53.8 and Proposition 12.53.10, and leaves Problem 12.53.15 open. It gives a necessary condition in items 3, 4 and 5 (Proposition 12.53.11) and treats item 6 in rank at least 2 for $d_1 \ge 2$ (Remark 12.53.14). Section 12.55 closes item 6 in every rank (Corollary 12.55.3), proves item 2 for $d_1 = 1$ in the cases of Corollary 12.55.9 and Theorem 12.55.11, and leaves Problem 12.55.15 open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) The note wrote the inputs of Theorem 12.32.22 with the names of the model and the base exchanged. The table of Lemma 12.46.3 uses the names $(X, I, s, W \times_X X_s)$ of the handbook, and it marks Theorems 12.36.5, 12.36.9 and 12.36.16 as off the chain. (2) The note offered three readings of the hypothesis of local uniformization, and called the extra condition for $X$ not proper small. Two of the readings are the same statement $\mathrm{H}(K)$, the third does not support the theorem, and the extra condition is not small (Remark 12.46.4). (3) The note said that $\mathrm{PLU}$ is possible for the valuations without (C) with $\operatorname{ht}\mathfrak{p}_w = 1$. Only the absence of a known obstruction is proved (Problem 12.46.13, part 4), and $\dim R_w$ depends on the input. (4) The note missed the class of Problem 12.46.13, part 4. Problem 12.38.30 now names it. (5) The note applied Lemma 14.42.3 to an affine model that need not be regular. The proof of Theorem 12.46.6 uses a regular principal open set $B_g$, and it shows that statement 2 implies statement 4 with no local uniformization. (6) So Corollary 12.46.7, part 1, and Theorem 12.46.11, part 2, need no hypothesis of local uniformization. (7) The note omitted the hypothesis that $k$ is algebraically closed in $K$ from its citation of Theorem 14.39.9, and it claimed $(\mathrm{Pt})$ when the quadratic sequence reaches $\mathcal{O}_v$ at one center. Remark 12.46.8, item 2, states what this gives. (8) The note gave the value group of Example 12.38.29 as $\frac{1}{p^\infty}\mathbb{Z}$ and its coordinates as $x_1, \dots, x_4$. They are $\Gamma_p + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$ and $u_1, \dots, u_4$, and the deduction in Remark 12.46.9 uses local uniformization. (9) Example 12.46.10 is new: the note said that the rank 2 example fails (C) at its regular center, and the referee found a center where (C) holds. (10) Theorem 12.46.11 is stated under $\mathrm{H}(K)$ only, Remark 12.46.12 says that the equivalence is formal, and $(\mathrm{PATCH})(K)$ is called a global form of the patching step. (11) A comparison in the note between the local form of $\mathrm{RelRes}_{4, \rm closed}$ and another resolution statement described Definition 12.36.2 wrongly. We leave it out. (12) The note said that the reduction to $(\mathrm{Pt})$ is false in rank at least 2. Remark 12.46.12, item 3, says only that it fails for $(\mathrm{Pt})$, and that a reduction to rank one is open. The note also merged $(\mathrm{PT1})(K)$ with the input $(\mathrm{Pt})$ of kernel G. Remark 12.46.8 says that one uniform statement gives both. An outside expert has not read this section.

### Notes and references

The audit of Lemma 12.46.3 reads the proofs of Sections 12.7, 12.13, 12.26, 12.32 and 12.36 along the chain of Theorem 12.42.2. Theorem 12.46.6 joins Theorem 14.42.4, which relates the pointwise step to $\mathrm{PLU}$ at a regular center, to Theorems 14.39.5 and 14.39.6, which relate $\mathrm{PLU}$ on models to $(\mathrm{Pt})$. Example 12.46.10 finds a regular center with (C) for the valuation of Example 14.39.13: the chart $k[t, z, w_3, w_4]$ of Example 14.39.13 is a chart of the blowup of the origin of $\operatorname{Spec} D$. The results are results of this project, not in a journal. A referee of this project checked them.

- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter II, Theorem 4.7 (the valuative criterion of properness), through Proposition 12.2.8, in Remark 12.46.4.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846, arXiv math/0304159. Used: Theorem 1.1, through Theorem 12.38.4, in Example 12.46.5 and Example 12.46.10, and through Theorems 12.38.16 and 14.39.9 in Remark 12.46.8.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), no. 4, 859 to 891, doi 10.1307/mmj/20205888, arXiv:2003.06374. Cited through Theorem 12.55.2 and Corollary 12.55.3, in Problem 12.46.13, part 6, and its status.
- [Kuh00] F.-V. Kuhlmann, Valuation theoretic and model theoretic aspects of local uniformization, in: Resolution of Singularities (Obergurgl 1997), Progress in Mathematics 181, Birkhäuser (2000), 381-456, arXiv:1003.5689. Not used in a proof. Example 27, through Example 12.38.29, gives the test case of Remark 12.46.9.
- [Stacks] The Stacks project. Used: Tag 0C5R (factorization into blowups of points), through Theorem 12.32.17, in the proof of Lemma 12.46.3.
