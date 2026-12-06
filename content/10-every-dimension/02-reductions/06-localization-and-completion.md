---
title: "Localization and completion"
nodes: [SG00000030, SG0000002Z, SG00000038]
sources: [EGA4, Mat, Stacks, Tem08, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Localization and completion

This section treats sub-target G2.5, localization and completion. The aim is to reduce resolution of quasi-excellent schemes to a problem at one point, and then to a problem over a complete local ring. We prove both reductions for resolutions made of blowups (Theorem 2.6.4 and Corollary 2.6.7). The point problem that the proof needs is a scheme over a local ring whose singular set lies in the closed fibre. It is not the spectrum of a local ring with an isolated singular point, which is the form of the plan. For that form, and for resolutions that are not made of blowups, we have no proof (Remark 2.6.5). G2.5 is not in Lean.

### Setting

In this section $p$ is a prime and $n \ge 0$. All schemes are noetherian. A scheme $X$ is quasi-excellent if it has an open cover by spectra of quasi-excellent rings (map node SG00000030). Then $\operatorname{Reg}(X)$ is open, and each scheme of finite type over $X$ and each localization of $X$ is quasi-excellent [EGA4, Scholie 7.8.3]. For a reduced quasi-excellent scheme $X$ we put $\operatorname{Sing}(X) = X \setminus \operatorname{Reg}(X)$, as in Definition 0.2.1. For a local ring $(R, \mathfrak{m})$ and a scheme $Z$ over $R$ we write $Z_s = Z \times_R \operatorname{Spec}(R/\mathfrak{m})$ for the closed fibre.

**Definition 2.6.1 (blowup sequences).** Let $X$ be a reduced scheme and let $T \subseteq X$ be closed. A *blowup sequence over $T$* is a sequence $X_r \to X_{r-1} \to \dots \to X_0 = X$, where $X_{i+1}$ is the blowup of $X_i$ in a coherent ideal $\mathcal{I}_i$ with $V(\mathcal{I}_i) \subseteq f_i^{-1}(T)$, and $f_i \colon X_i \to X$ is the composition. If $X$ is quasi-excellent, a *resolution by blowups* of $X$ is a blowup sequence over $\operatorname{Sing}(X)$ with $X_r$ regular.

The centres need not be regular. So a resolution of the form $\mathrm{Res}^{\mathrm{bl}}$ (Definition 0.2.2, part 3) is a resolution by blowups, and the converse is not claimed.

**Lemma 2.6.2 (properties of blowup sequences).** Let $X$ be a reduced quasi-excellent scheme, and let $X_r \to \dots \to X_0 = X$ be a blowup sequence over a closed set $T$.

1. Each $X_i$ is reduced and quasi-excellent, and $f_i$ is proper.
2. $f_i$ is an isomorphism over $X \setminus T$, and $f_i^{-1}(X \setminus T)$ is dense in $X_i$, if $X \setminus T$ is dense in $X$.
3. If $T = \operatorname{Sing}(X)$ and $X_r$ is regular, then $f_r$ is a resolution of $X$ in the sense of Definition 0.2.1.
4. Let $g \colon X' \to X$ be a morphism of finite type of reduced schemes such that each generic point of $X'$ maps to a generic point of $X$ with an isomorphism of residue fields. Then $\dim \mathcal{O}_{X', x'} \le \dim \mathcal{O}_{X, g(x')}$ for each $x' \in X'$. In particular $\dim X_i \le \dim X$, if $X \setminus T$ is dense.
5. Let $X' \to X$ be flat. Then the base change $X_r \times_X X' \to \dots \to X'$ is a blowup sequence over the preimage of $T$, with the ideals $\mathcal{I}_i \mathcal{O}_{X_i \times_X X'}$.

Status: proved here, elementary, given the cited facts on blowups.

Lean: not in Lean. The version of Mathlib that the project uses has no blowup of a scheme along an ideal sheaf (see the Lean line of Proposition 0.2.3).

*Proof.* Part 1. A blowup of a noetherian scheme in a coherent ideal is projective over it, so it is proper, and it is of finite type, so it is quasi-excellent. Locally it is the Proj of the Rees algebra $\bigoplus_d \mathcal{I}^d$, which is a subring of $\mathcal{O}[t]$, so it is reduced if the base is reduced. Part 2. The blowup in $\mathcal{I}$ is an isomorphism over the complement of $V(\mathcal{I})$, and the exceptional set is the zero set of an invertible ideal, so it is nowhere dense. By induction on $i$, the set $f_i^{-1}(X \setminus T)$ is open, it maps isomorphically onto $X \setminus T$, and it is dense in the complement of the exceptional set, hence in $X_i$. Part 3 follows from parts 1 and 2. Part 4. Let $Z'$ be an irreducible component of $X'$ through $x'$, with the reduced structure, and let $Z$ be the component of $X$ that contains $g(Z')$. Choose affine open sets $\operatorname{Spec} B \subseteq Z'$ through $x'$ and $\operatorname{Spec} A \subseteq Z$ with $g(\operatorname{Spec} B) \subseteq \operatorname{Spec} A$. By the hypothesis, $A \subseteq B \subseteq \operatorname{Frac}(A)$, with $B$ of finite type over $A$. The dimension inequality [Mat, Theorem 15.5] gives $\operatorname{ht} P \le \operatorname{ht}(P \cap A)$ for each prime $P$ of $B$. The local ring $\mathcal{O}_{X', x'}$ has dimension the largest such height over the components through $x'$, and $\operatorname{ht}(P \cap A) \le \dim \mathcal{O}_{X, g(x')}$. For the last claim, each generic point of $X_i$ lies in the dense open set $f_i^{-1}(X \setminus T)$, which maps isomorphically onto an open subset of $X$. Part 5. The blowup commutes with flat base change [Stacks, Tag 0805]. Apply this to each step. $\square$

**Definition 2.6.3 (the statements of this section).** Let $p$ be a prime and let $n \ge 0$.

1. $\mathrm{BRes}^{\mathrm{qe}}(p, n)$: each reduced quasi-excellent scheme $X$ of dimension at most $n$ with $p = 0$ in $\mathcal{O}_X$ has a resolution by blowups.
2. $\mathrm{Pt}(p, n)$, the point problem: let $(R, \mathfrak{m})$ be a quasi-excellent local ring with $p = 0$ in $R$, and let $Z$ be a reduced scheme of finite type over $R$ with $\dim Z \le n$ and $\operatorname{Sing}(Z) \subseteq Z_s$. Then $Z$ has a resolution by blowups.
3. $\mathrm{Pt}^{\mathrm{pr}}(p, n)$, the proper point problem: the same as $\mathrm{Pt}(p, n)$, but only for $\dim R \le n$ and for $Z$ proper over $R$ such that $Z \to \operatorname{Spec} R$ is an isomorphism over a dense open set $U \subseteq \operatorname{Spec} R$ and the preimage of $U$ is dense in $Z$.

In part 2 the scheme $Z$ is quasi-excellent, because it is of finite type over $R$. Each blowup sequence of $Z$ over $\operatorname{Sing}(Z)$ is a blowup sequence over $Z_s$. By Lemma 2.6.2, part 3, $\mathrm{BRes}^{\mathrm{qe}}(p, n)$ implies $\mathrm{Res}^{\mathrm{qe}}(p, n)$ of Definition 0.2.2, part 6. In part 3 we have $\dim Z \le \dim R \le n$, by Lemma 2.6.2, part 4.

### Localization

**Theorem 2.6.4 (localization, in blowup form).** Let $p$ be a prime and let $n \ge 0$. The statements $\mathrm{BRes}^{\mathrm{qe}}(p, n)$, $\mathrm{Pt}(p, n)$ and $\mathrm{Pt}^{\mathrm{pr}}(p, n)$ are equivalent.

Status: proved here. The idea of the noetherian induction is the one the plan names, from [Tem08, Proposition 2.3.4] in characteristic 0. We did not read that proposition for this section, and the proof below does not use it.

Lean: not in Lean. The plan puts the Lean form of G2.5(a) in `Singularity/General/G8Patching/Localization.lean`, which is not on main.

*Proof.* The scheme $Z$ of $\mathrm{Pt}(p, n)$ is reduced, quasi-excellent, of dimension at most $n$, with $p = 0$. So $\mathrm{BRes}^{\mathrm{qe}}(p, n)$ gives $\mathrm{Pt}(p, n)$. The statement $\mathrm{Pt}^{\mathrm{pr}}(p, n)$ is a special case of $\mathrm{Pt}(p, n)$. We show that $\mathrm{Pt}^{\mathrm{pr}}(p, n)$ gives $\mathrm{BRes}^{\mathrm{qe}}(p, n)$.

Let $X$ be reduced and quasi-excellent of dimension at most $n$ with $p = 0$. We build a blowup sequence over $\operatorname{Sing}(X)$, step by step. For a blowup sequence $X_i \to \dots \to X_0 = X$ over $\operatorname{Sing}(X)$, put $S_i = f_i(\operatorname{Sing}(X_i))$. It is closed, because $\operatorname{Sing}(X_i)$ is closed and $f_i$ is proper, and $S_i \subseteq \operatorname{Sing}(X)$, by Lemma 2.6.2, part 2. If $S_i = \emptyset$, then $X_i$ is regular, and we stop. If $S_i \ne \emptyset$, we extend the sequence to $X_j \to \dots \to X_i$ with $S_j \subseteq S_i$ and $S_j \ne S_i$. Since $X$ is noetherian, a strictly decreasing sequence of closed sets stops, so after finitely many extensions $S_j = \emptyset$.

Step 1 (the point). Let $\xi$ be the generic point of an irreducible component of $S_i$. Let $R = \mathcal{O}_{X, \xi}$, with maximal ideal $\mathfrak{m}$, and let $Z = X_i \times_X \operatorname{Spec} R$. Over an affine open set $\operatorname{Spec} A \ni \xi$ of $X$ and an affine open set $\operatorname{Spec} B$ of $X_i$ over it, $Z$ is $\operatorname{Spec}$ of a localization of $B$. So the points of $Z$ are the points $x \in X_i$ such that $f_i(x)$ is a generization of $\xi$, and the local rings of $Z$ are the local rings of $X_i$ at these points. A point of $S_i$ that is a generization of $\xi$ is $\xi$ itself, because the closure of $\xi$ is a component of $S_i$. So $\operatorname{Sing}(Z) \subseteq Z_s$. The ring $R$ is quasi-excellent with $p = 0$, and $\dim R \le \dim X \le n$. The scheme $Z$ is reduced and proper over $R$, and it is an isomorphism over the dense open set $U = \operatorname{Reg}(\operatorname{Spec} R)$, because $f_i$ is an isomorphism over $\operatorname{Reg}(X)$. The preimage of $U$ is dense in $Z$, because each generic point of $Z$ is a generic point of $X_i$, and these lie in $f_i^{-1}(\operatorname{Reg}(X))$ by Lemma 2.6.2, part 2. So $\mathrm{Pt}^{\mathrm{pr}}(p, n)$ applies to $(R, Z)$, and gives a resolution by blowups $Z_s' \to \dots \to Z_0 = Z$ with ideals $\mathcal{J}_0, \dots, \mathcal{J}_{s-1}$, where $V(\mathcal{J}_j)$ lies over $\operatorname{Sing}(Z)$, hence over the closed point of $\operatorname{Spec} R$.

Step 2 (spreading out). The scheme $\operatorname{Spec} R$ is the limit of the affine open neighbourhoods $V$ of $\xi$ in $X$, and $Z$ is the limit of the open sets $f_i^{-1}(V)$. By [EGA4, 8.5.2 and 8.8.2] there is such a $V$ and a blowup sequence of $f_i^{-1}(V)$, with coherent ideals $\mathcal{J}_j^V$, whose base change to $\operatorname{Spec} R$ is the given sequence. Here we use that the morphism $\operatorname{Spec} R \to V$ is flat, so that the base change of a blowup is the blowup of the extended ideal (Lemma 2.6.2, part 5). We shrink $V$ in two ways, each time to a smaller neighbourhood of $\xi$.

- Let $N$ be the non-regular locus of the last scheme of the sequence over $V$. It is closed, and its image in $V$ is closed. A point of the last scheme over a generization of $\xi$ is a point of $Z_{s'}'$ with the same local ring, and $Z_{s'}'$ is regular. So the image of $N$ does not contain $\xi$, and we remove it from $V$.
- The image in $V$ of each centre $V(\mathcal{J}_j^V)$ is closed. Its points that are generizations of $\xi$ are images of points of $V(\mathcal{J}_j)$, so they equal $\xi$. Remove from $V$ the irreducible components of these images that do not contain $\xi$. A component that contains $\xi$ has a generic point that is a generization of $\xi$ in the image, so it is the closure of $\xi$. So after this step each centre lies over $\overline{\{\xi\}} \cap V$.

Step 3 (extension to $X_i$). Let $W \subseteq X_i$ be open and let $\mathcal{J}$ be a coherent ideal on $W$. Let $\mathcal{J}'$ be the sheaf of sections $a$ of $\mathcal{O}_{X_i}$ with $a|_W \in \mathcal{J}$. It is a coherent ideal with $\mathcal{J}'|_W = \mathcal{J}$, and $\mathcal{J}'$ is the unit ideal on the complement of the closure of $V(\mathcal{J})$. So $V(\mathcal{J}')$ is the closure of $V(\mathcal{J})$ in $X_i$. Apply this to the first ideal $\mathcal{J}_0^V$ with $W = f_i^{-1}(V)$ and blow up $X_i$ in $\mathcal{J}'_0$. Over $V$ this is the first blowup of the sequence over $V$. Then do the same with the next ideal on the blowup, and so on. We get a blowup sequence $X_j \to \dots \to X_i$ whose restriction over $V$ is the sequence of Step 2. Each centre is the closure of a centre over $V$, and it maps into the closure of $\xi$ in $X$, because the maps are proper. The closure of $\xi$ lies in $S_i \subseteq \operatorname{Sing}(X)$. So $X_j \to \dots \to X_0$ is a blowup sequence over $\operatorname{Sing}(X)$.

Step 4 (the measure decreases). The morphism $X_j \to X_i$ is an isomorphism over $X \setminus \overline{\{\xi\}}$, so $S_j \setminus \overline{\{\xi\}} = S_i \setminus \overline{\{\xi\}}$, and $S_j \cap \overline{\{\xi\}} \subseteq \overline{\{\xi\}} \subseteq S_i$. So $S_j \subseteq S_i$. Over $V$ the scheme $X_j$ is regular, by Step 2, so $S_j \cap V = \emptyset$. Since $\xi \in S_i \cap V$, we get $S_j \ne S_i$. $\square$

**Remark 2.6.5 (the form of the plan, and what stays open).** The plan states G2.5(a) as: $\mathrm{Res}^{\mathrm{qe}}(p, n - 1)$ and resolution of the local schemes with an isolated singular point give $\mathrm{Res}^{\mathrm{qe}}(p, n)$. It records the status [U], "likely elementary". We make three points.

1. In the first round of the proof of Theorem 2.6.4, $i = 0$ and $Z = \operatorname{Spec} \mathcal{O}_{X, \xi}$ is local with the isolated singular point $\xi$. In the later rounds $Z = X_i \times_X \operatorname{Spec} \mathcal{O}_{X, \xi}$ is not local. Its singular set is a closed subset of the closed fibre, and it can have positive dimension or several points (Example 2.6.9). The induction must run on one fixed scheme $X$, so it cannot restart at $X_i$ with its own local rings. This is why the proof needs $\mathrm{Pt}$ and not only the isolated local form.
2. The proof does not use $\mathrm{Res}^{\mathrm{qe}}(p, n - 1)$. We do not see how a resolution in dimension $n - 1$ would turn the local isolated form into $\mathrm{Pt}(p, n)$.
3. The proof needs resolutions by blowups. A blowup commutes with flat base change, so the resolution of $Z$ spreads out to a neighbourhood and its centres extend to $X_i$ by closure. A general proper morphism over a neighbourhood of $\xi$ does not extend to $X_i$ in this simple way.

In characteristic 0 Temkin passes from local to global with functorial resolution [Tem08, Proposition 2.3.4] (named by the plan, not read by us). In characteristic $p$ no functorial resolution is known in dimension 4 or more. So the form of the plan, and the analogue of Theorem 2.6.4 for $\mathrm{Res}^{\mathrm{qe}}$ in place of $\mathrm{BRes}^{\mathrm{qe}}$, are open.

### Completion

**Proposition 2.6.6 (completion of the point problem).** Let $(R, \mathfrak{m})$ be a quasi-excellent local ring with completion $\hat R$. Let $Z$ be a reduced scheme of finite type over $R$ with $\operatorname{Sing}(Z) \subseteq Z_s$, and let $\hat Z = Z \times_R \operatorname{Spec} \hat R$, with projection $g \colon \hat Z \to Z$.

1. $\hat Z$ is reduced and quasi-excellent, $g$ is flat, and $g$ is an isomorphism of $\hat Z \times_{\hat R} \hat R/\mathfrak{m}^k \hat R$ onto $Z \times_R R/\mathfrak{m}^k$ for each $k \ge 1$. So $g$ maps $\hat Z_s$ isomorphically onto $Z_s$.
2. $\operatorname{Sing}(\hat Z) = g^{-1}(\operatorname{Sing}(Z))$. In particular $\operatorname{Sing}(\hat Z) \subseteq \hat Z_s$.
3. The map $\mathcal{J} \mapsto \mathcal{J} \mathcal{O}_{\hat Z}$ is a bijection from the coherent ideals of $Z$ with zero set in $Z_s$ onto the coherent ideals of $\hat Z$ with zero set in $\hat Z_s$, and $\operatorname{Bl}_{\mathcal{J} \mathcal{O}_{\hat Z}} \hat Z = (\operatorname{Bl}_{\mathcal{J}} Z) \times_R \operatorname{Spec} \hat R$.
4. Base change by $g$ is a bijection from the blowup sequences of $Z$ over $\operatorname{Sing}(Z)$ onto the blowup sequences of $\hat Z$ over $\operatorname{Sing}(\hat Z)$, and a sequence is a resolution by blowups if and only if its base change is one.

So $Z$ has a resolution by blowups if and only if $\hat Z$ has one.

Status: proved here, given the cited facts: the formal fibres of a quasi-excellent local ring are geometrically regular (map node SG00000030), regular morphisms are stable under base change of finite type [EGA4, 6.8.3], regularity goes up and down along a flat local map with regular fibres [Mat, Theorem 23.7] (map nodes SG00000038 and SG0000002Z), and reducedness goes up [Mat, Corollary to Theorem 23.9].

Lean: not in Lean.

*Proof.* Part 1. The ring $R$ is quasi-excellent, so $R \to \hat R$ is flat with geometrically regular fibres, that is, a regular homomorphism. Its base change $g$ by the morphism of finite type $Z \to \operatorname{Spec} R$ is a regular morphism [EGA4, 6.8.3]. So $g$ is flat, and $\hat Z$ is reduced [Mat, Corollary to Theorem 23.9]. It is quasi-excellent, because it is of finite type over the complete local ring $\hat R$, which is excellent. The claim on $\mathfrak{m}^k$ holds because $\hat R / \mathfrak{m}^k \hat R = R / \mathfrak{m}^k$.

Part 2. For $\hat z \in \hat Z$ with $z = g(\hat z)$, the map $\mathcal{O}_{Z, z} \to \mathcal{O}_{\hat Z, \hat z}$ is flat and local with a regular closed fibre, because $g$ is regular. So $\mathcal{O}_{\hat Z, \hat z}$ is regular if and only if $\mathcal{O}_{Z, z}$ is regular [Mat, Theorem 23.7].

Part 3. Let $\mathcal{J}$ be a coherent ideal of $Z$ with $V(\mathcal{J}) \subseteq Z_s = V(\mathfrak{m} \mathcal{O}_Z)$. Then $\mathfrak{m} \mathcal{O}_Z$ lies in the radical of $\mathcal{J}$, and since $Z$ is noetherian, $\mathfrak{m}^k \mathcal{O}_Z \subseteq \mathcal{J}$ for some $k$. So $\mathcal{J}$ is the preimage of an ideal of $\mathcal{O}_Z / \mathfrak{m}^k \mathcal{O}_Z$. The same holds on $\hat Z$. By part 1 the two quotient sheaves are the same sheaf on the same space $Z \times_R R/\mathfrak{m}^k$. Since $g$ is flat, $\mathcal{J} \mathcal{O}_{\hat Z}$ contains $\mathfrak{m}^k \mathcal{O}_{\hat Z}$ and has the same image in this quotient as $\mathcal{J}$. This gives the bijection. The blowup commutes with the flat base change $g$ [Stacks, Tag 0805].

Part 4. By part 3, applied to $Z$ and then to each blowup $Z_j$, which is again of finite type over $R$ with $\hat Z_j = Z_j \times_R \operatorname{Spec} \hat R$, the blowup sequences of $Z$ over $Z_s$ correspond to those of $\hat Z$ over $\hat Z_s$. Under the isomorphism of closed fibres of part 1, the preimage of $\operatorname{Sing}(Z)$ in $Z_j$ corresponds to the preimage of $\operatorname{Sing}(\hat Z)$ in $\hat Z_j$, by part 2. So the conditions on the centres agree. For the last claim, $Z_j \to Z$ is an isomorphism outside $Z_s$, and $Z$ is regular there, so $\operatorname{Sing}(Z_j) \subseteq (Z_j)_s$. If $Z_j$ is regular, then $\hat Z_j$ is regular by part 2. If $\hat Z_j$ is regular, then each point of $(Z_j)_s$ is the image of a point of $\hat Z_j$, so it is regular by part 2, and $Z_j$ is regular. $\square$

**Corollary 2.6.7 (reduction to complete local rings).** Let $p$ be a prime and let $n \ge 0$. Then $\mathrm{BRes}^{\mathrm{qe}}(p, n)$ holds if and only if $\mathrm{Pt}^{\mathrm{pr}}(p, n)$ holds for all complete local rings $R$.

Status: proved here, given Theorem 2.6.4 and Proposition 2.6.6.

Lean: not in Lean.

*Proof.* A complete local ring is excellent, so one direction is Theorem 2.6.4. Conversely, let $(R, Z)$ be as in $\mathrm{Pt}^{\mathrm{pr}}(p, n)$ with $R$ quasi-excellent, with the dense open set $U \subseteq \operatorname{Spec} R$. Then $\hat R$ is complete with $\dim \hat R = \dim R \le n$ and $p = 0$. The scheme $\hat Z$ is reduced, proper over $\hat R$, and $\operatorname{Sing}(\hat Z) \subseteq \hat Z_s$ (Proposition 2.6.6). Let $\hat U$ be the preimage of $U$ in $\operatorname{Spec} \hat R$. The map $\operatorname{Spec} \hat R \to \operatorname{Spec} R$ is flat, so it maps generic points to generic points, and $\hat U$ is dense. The morphism $\hat Z \to \operatorname{Spec} \hat R$ is an isomorphism over $\hat U$, by base change. The map $g$ is flat, so the generic points of $\hat Z$ map to generic points of $Z$, which lie over $U$. So the preimage of $\hat U$ in $\hat Z$ is dense. Thus $(\hat R, \hat Z)$ is as in $\mathrm{Pt}^{\mathrm{pr}}(p, n)$, and $\hat Z$ has a resolution by blowups. By Proposition 2.6.6, so has $Z$. This proves $\mathrm{Pt}^{\mathrm{pr}}(p, n)$ for all quasi-excellent $R$, and Theorem 2.6.4 gives $\mathrm{BRes}^{\mathrm{qe}}(p, n)$. $\square$

The plan states G2.5(b) as: the point problem reduces to the complete local ring. Corollary 2.6.7 proves this in blowup form. For a resolution that is not made of blowups, one must descend a proper morphism from $\hat Z$ to $Z$. That needs a theorem of formal glueing or of algebraization, and we did not check one for this purpose. So that form is open here.

### Worked examples

**Example 2.6.8 (completion separates branches).** Let $k$ be a field of characteristic $p \ne 2$, let $X = \{y^2 = x^2(1 + x)\} \subseteq \mathbb{A}^2_k$, and let $R = \mathcal{O}_{X, 0}$ and $Z = \operatorname{Spec} R$. The ring $R$ is a domain, because $y^2 - x^2(1 + x)$ is irreducible. In $k[[x, y]]$ the series $1 + x$ has a square root $u = 1 + x/2 + \dots$, so $\hat R = k[[x, y]]/((y - xu)(y + xu))$ has two minimal primes, and $\hat Z$ has two components. The blowup of $\mathfrak{m} = (x, y)$ resolves $Z$: in the chart $y = x y_1$ the strict transform is $y_1^2 = 1 + x$, which is regular. Its base change is the blowup of $\mathfrak{m} \hat R$, which separates the two branches of $\hat Z$. This is the bijection of Proposition 2.6.6, part 4, for a sequence of length 1.

**Example 2.6.9 (a point problem that is not local).** Let $k$ be a field of characteristic $p \ne 2$, let $X = \{z^2 = xy(x + y)\} \subseteq \mathbb{A}^3_k$, and let $X_1 \to X$ be the blowup of the origin. In the chart $y = x y_1$, $z = x z_1$ the strict transform is $z_1^2 = x y_1 (1 + y_1)$. Its singular points are the points with $z_1 = 0$, $y_1 (1 + y_1) = 0$ and $x (1 + 2 y_1) = 0$, that is, $(x, y_1, z_1) = (0, 0, 0)$ and $(0, -1, 0)$, and at each of them the equation is $z_1^2 = x \cdot y_1' \cdot (\text{unit})$ for a coordinate $y_1'$, a point of type $A_1$. The chart $x = x_1 y$, $z = z_1 y$ gives one more such point, at $x_1 = 0$, and the chart $x = x_2 z$, $y = y_2 z$ meets no singular point. So $\operatorname{Sing}(X_1)$ is three points on the exceptional curve. Take $\xi$ the origin and $R = \mathcal{O}_{X, 0}$. Then $Z = X_1 \times_X \operatorname{Spec} R$ is proper over $R$, it is not local, and $\operatorname{Sing}(Z)$ is three closed points of $Z_s$. If a resolution procedure blows up the origin first, the point problem at the origin after one step is of this kind. Blowing up the three points with their reduced structure resolves $Z$.

### Exercises

1. Prove Lemma 2.6.2, part 2, for one blowup of $\mathbb{A}^2_k$ in the ideal $(x, y^2)$, and find the singular point of the blowup.
2. Check the singular points in Example 2.6.9, and show that one blowup of each of them gives a regular scheme.
3. Let $(R, \mathfrak{m})$ be a noetherian local ring, $Z$ of finite type over $R$, and $\mathcal{J}$ a coherent ideal of $Z$ with $V(\mathcal{J}) \subseteq Z_s$. Show that $\mathfrak{m}^k \mathcal{O}_Z \subseteq \mathcal{J}$ for some $k$.
4. In Step 3 of the proof of Theorem 2.6.4, show that $\mathcal{J}'$ is coherent and that $V(\mathcal{J}')$ is the closure of $V(\mathcal{J})$.
5. Explain why Step 2 of the proof of Theorem 2.6.4 fails for a resolution $Z' \to Z$ that is proper but not a sequence of blowups.

### Status

- Lemma 2.6.2 is proved, elementary, given the cited facts on blowups.
- Theorem 2.6.4 (G2.5(a) in blowup form, with the point problem $\mathrm{Pt}$) is proved.
- G2.5(a) in the form of the plan, with the isolated local form and $\mathrm{Res}^{\mathrm{qe}}(p, n - 1)$, is open. So is the analogue of Theorem 2.6.4 for resolutions that are not made of blowups (Remark 2.6.5).
- Proposition 2.6.6 and Corollary 2.6.7 (G2.5(b) in blowup form) are proved, given the cited facts on quasi-excellent rings and regular morphisms. The form for general resolutions is open.
- G2.5 is not in Lean.

### Notes and references

- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: Scholie 7.8.3 (quasi-excellent schemes), 6.8.3 (base change of regular morphisms), 8.5.2 and 8.8.2 (limits of coherent sheaves and of morphisms).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 15.5 (the dimension inequality), Theorem 23.7 and the Corollary to Theorem 23.9 (flat local maps), Section 32 (G-rings).
- [Stacks] The Stacks project. Used: Tag 0805 (blowing up commutes with flat base change).
- [Tem08] M. Temkin, Desingularization of quasi-excellent schemes in characteristic zero, Adv. Math. 219 (2008), 488 to 522. Named by the plan for Proposition 2.3.4, the passage from local to global. Not read for this section.
- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. The form $\mathrm{Res}^{\mathrm{qe}}$ is their form in dimension 3 (Definition 0.2.2, part 6).
- The plan: Volume 10 outline, Section 2.5. The Lean paths are fixed in project note 20.
