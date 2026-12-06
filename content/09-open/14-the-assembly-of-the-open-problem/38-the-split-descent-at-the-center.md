---
title: "The split descent at the center"
nodes: [SG0000001H]
sources: [Mat, KK09, Tem13, Cut15]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The split descent at the center

The split descent $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ of Definition 14.13.9 is one of the two named statements to which Theorem 14.20.7 reduces the Galois half of kernel G. Section 14.20 shows that a split extension $F_1 = F[k_1]$ of the constants lies in the henselization $h(F)$. This section studies what the extension does at the center of $\nu$ on an affine model. The results are these.

1. The split descent passes along towers of constant fields. So $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ holds if it holds for the instances in which $k_1/k$ has no intermediate field, and also if it holds for the instances in which $k_1$ is the decomposition field of a finite Galois extension (Theorem 14.38.1).
2. Let $A$ be an affine model of $\nu$ over $k$ whose residue field at the center contains the residues of the elements of $k_1$. We call this the residue condition. Then the local ring $R$ of $A$ at the center and the local ring $R'$ of $A[k_1]$ at the center of $\nu_1$ have the same truncations $R/\mathfrak{m}^N \cong R'/\mathfrak{m}'^N$ and isomorphic completions, and the ideals that contain a power of the maximal ideal correspond (Theorem 14.38.3). If $\nu$ has rank one, the valuation ideals, the graded algebras, the implicit prime ideals of [HOST12] and the extensions of the valuation to the completions also correspond (Theorem 14.38.4).
3. We call an ideal of $A$ punctual if, at the center, it contains a power of the maximal ideal. Under the residue condition, the regular local rings that come from blow-ups of punctual ideals descend: $\nu$ has a regular punctual blow-up of $A$ if and only if $\nu_1$ has a regular punctual blow-up of $A[k_1]$, and then $\nu$ has a uniformizing model over $k$ that contains $A$ (Theorem 14.38.5). So an instance of the split descent holds as soon as the uniformizing model upstairs can be taken to be a punctual blow-up of a model defined over $k$ (Corollary 14.38.6).
4. If $k_\nu$ is finite over $k$, the residue condition holds on all large models at once. Then the split step of Theorem 14.20.7 follows from a statement about one valuation over one field, with no descent in it: at the models where local uniformization holds, it can be done by a punctual blow-up (Corollary 14.38.7).
5. A split extension is trivial after henselization, and at a center with the residue condition it is trivial after completion. So the ramification index, the residue degree, the defect, the completion, the graded algebra and the implicit prime ideal see nothing of it. This explains why the defect theory of Kuhlmann, the descent statements of Knaf and Kuhlmann and of Temkin, and the monomialization of Cutkosky do not give the split descent (Proposition 14.38.10 and Remark 14.38.11).

No new case of $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ is proved here. The section proves the punctual form of the split descent, and it locates the remaining obstruction: centers of blow-ups that are not punctual, that is, centers that leave the closed point and meet the other points over it. Kernel G stays open.

### The setting

We keep the settings of Sections 14.13, 14.15 and 14.20. The prime $p$ is fixed, $k$ is a perfect field of characteristic $p$, $F/k$ is a function field of transcendence degree $n$, $k$ is algebraically closed in $F$, and $\nu$ is a valuation of $F/k$ with value group $\Gamma$ and residue field $\kappa_\nu$. A *split datum* is a pair $(k_1, \nu_1)$ as in Definition 14.13.9, part 2: $k_1$ is a finite extension of $k$ inside $\bar k$, and $\nu_1$ is an extension of $\nu$ to $F_1 = F[k_1]$ such that for each $\lambda \in k_1$ there is an $a \in \mathcal{O}_\nu$ with $\lambda - a \in \mathfrak{m}_{\nu_1}$. The field $k_1$ is separable over $k$, because $k$ is perfect. By Lemma 14.20.1, $F \otimes_k k_1 \to F_1$ is an isomorphism, and by Proposition 14.20.2, $\nu_1$ has the value group $\Gamma$ and the residue field $\kappa_\nu$. We fix a primitive element $\theta$ of $k_1$ over $k$, with minimal polynomial $P \in k[X]$.

Affine models, centers and uniformizing models are as in Section 14.15. For a domain $C$, a valuation $\mu$ with $C \subseteq \mathcal{O}_\mu$ and a nonzero finitely generated ideal $J$ of $C$, the ring $\mathcal{O}(C, J, \mu)$ is the local ring at the center of $\mu$ of the chart $C[J/f]$, for a $\mu$-minimal $f \in J$ (Lemma 14.13.5). For an affine model $A$ of $\nu$ over $k$ we write $\mathfrak{p}$ for its center, $R = A_{\mathfrak{p}}$, $\mathfrak{m} = \mathfrak{p}R$, $A_1 = A[k_1] \subseteq F_1$, $\mathfrak{p}_1 = \mathfrak{m}_{\nu_1} \cap A_1$, $R' = (A_1)_{\mathfrak{p}_1}$ and $\mathfrak{m}' = \mathfrak{p}_1R'$. The residue field $\kappa(\mathfrak{p})$ is a subfield of $\kappa_\nu$.

### Towers of split fields

**Theorem 14.38.1 (towers of split fields).** Let $p$ be a prime and $n \ge 0$. Let $(k, k_1, F, \nu, \nu_1, Z)$ be an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$.

1. Let $k'$ be a field with $k \subseteq k' \subseteq k_1$, put $F' = F[k']$ and $\nu' = \nu_1|_{F'}$. Then $(k, k', F, \nu, \nu', Z)$ and $(k', k_1, F', \nu', \nu_1, Z)$ are instances of $\mathrm{D}^{\mathrm{spl}}_n(p)$. If both hold, then the given instance holds.
2. In part 1, $\nu'$ has the value group $\Gamma$ and the residue field $\kappa_\nu$. So $\nu'$ has the same rank, the same rational rank $r$ and the same $d$ as $\nu$, as a valuation of $F'/k'$.
3. Let $k_2$ be a finite extension of $k_1$ inside $\bar k$, and let $\nu_2$ be an extension of $\nu_1$ to $F[k_2]$ such that $(k, k_2, F, \nu, \nu_2, Z)$ is an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$. If this instance holds, then the given instance holds.
4. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ holds if and only if it holds for the instances in which there is no field strictly between $k$ and $k_1$.
5. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ holds if and only if it holds for the instances of the following form: there are an extension $\nu^\infty$ of $\nu$ to $F[\bar k]$ and a finite Galois extension $k_2$ of $k$ inside $\bar k$ such that $k_1 = k_2 \cap k_s$, where $k_s$ is the full decomposition field of $\nu^\infty$, and $\nu_1 = \nu^\infty|_{F_1}$. That is, $k_1$ is the decomposition field of $\nu^\infty|_{F[k_2]}$.

Status: parts 1 to 3 are proved here, given Lemma 14.20.1, Proposition 14.20.2 and the ascent in the proof of Proposition 14.13.10. Parts 4 and 5 also use Lemma 14.20.5 and Proposition 13.11.8, with its status, as in the proof of Corollary 14.10.20.

Lean: not in Lean.

*Proof.* 1. The first tuple: $k'$ is a finite extension of $k$ inside $\bar k$, and $\nu'$ extends $\nu$. For $\lambda \in k' \subseteq k_1$ there is an $a \in \mathcal{O}_\nu$ with $\lambda - a \in \mathfrak{m}_{\nu_1} \cap F' = \mathfrak{m}_{\nu'}$. The second tuple: $k'$ is perfect, because it is finite over the perfect field $k$. By Lemma 14.20.1 with $L = k'$, $k'$ is algebraically closed in $F'$, and $F'/k'$ is a function field of transcendence degree $n$. The field $F'[k_1]$ is $F[k_1] = F_1$. Each nonzero element of $k'$ is algebraic over $k$, so it is a unit of $\mathcal{O}_{\nu'}$, and $\nu'$ is a valuation of $F'/k'$. We have $Z \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu'}$, and for $\lambda \in k_1$ the element $a \in \mathcal{O}_\nu$ of the given instance lies in $\mathcal{O}_{\nu'}$. So the second tuple is an instance. If $\nu_1$ has a uniformizing model over $k_1$ for $Z$, the second instance gives one over $k'$ for $Z$ of $\nu'$, and the first instance gives one over $k$ for $Z$ of $\nu$.

2. By part 1, $(k', \nu')$ is a split datum over $k$, so Proposition 14.20.2 applies to it. The field $k'$ is algebraic over $k$, so $\operatorname{trdeg}_{k'}\kappa_\nu = \operatorname{trdeg}_k \kappa_\nu$.

3. By Lemma 14.20.1 over the perfect field $k_1$, which is algebraically closed in $F_1$, the map $F_1 \otimes_{k_1} k_2 \to F[k_2]$ is an isomorphism. Let $B_1$ be a uniformizing model over $k_1$ for $Z$ of $\nu_1$. The ascent in the proof of Proposition 14.13.10, with $k_1$ in the place of $E$ and $k_2$ in the place of $k_1$, shows that $B_1[k_2]$ is a uniformizing model over $k_2$ for $Z$ of $\nu_2$. The instance at $k_2$ gives a uniformizing model over $k$ for $Z$ of $\nu$.

4. One direction is clear. For the other, assume that the instances with no intermediate field hold. We prove by induction on $m$ that each instance of $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ with $[k_1 : k] = m$ holds, for all perfect base fields at once. If $m = 1$, then $\nu_1 = \nu$ and there is nothing to prove. Let $m \ge 2$, and let the instance have a field $k'$ with $k \subsetneq k' \subsetneq k_1$. The first instance of part 1 has the same valuation $\nu$, so it is of reduced type, and $[k' : k] < m$. It holds by induction. For the second instance, if $\nu'$ is of reduced type over $k'$, it holds by induction, because $[k_1 : k'] < m$. If $\nu'$ is not of reduced type over $k'$, then Proposition 13.11.8 gives a uniformizing model over $k'$ for $Z$ of $\nu'$, so the conclusion of the second instance holds. Part 1 gives the given instance.

5. One direction is clear. For the other, let $(k, k_1, F, \nu, \nu_1, Z)$ be an instance of reduced type, and let $\nu^\infty$ be an extension of $\nu_1$ to $F[\bar k]$, with full decomposition field $k_s$. For $\lambda \in k_1$ we have $\lambda - a \in \mathfrak{m}_{\nu^\infty}$ for some $a \in \mathcal{O}_\nu$, so the residue of $\lambda$ lies in $\kappa_\nu$, and $k_1 \subseteq k_s$. Let $k_2$ be the normal closure of $k_1$ in $\bar k$, and put $k_{\mathrm{dec}} = k_2 \cap k_s \supseteq k_1$. By Lemma 14.20.5, part 2, it is the decomposition field of $\nu^\infty|_{F[k_2]}$. Each $\lambda \in k_{\mathrm{dec}}$ has its residue in $\kappa_\nu$, so there is an $a \in \mathcal{O}_\nu$ with $\lambda - a \in \mathfrak{m}_{\nu^\infty}$. So $(k, k_{\mathrm{dec}}, F, \nu, \nu^\infty|_{F[k_{\mathrm{dec}}]}, Z)$ is an instance of the given form, with the same $\nu$. By part 3 it implies the given instance. $\square$

Let $k_2$ be the normal closure of $k_1$, with group $G$, and let $H$ be the subgroup that fixes $k_1$. There is no field strictly between $k$ and $k_1$ exactly when $H$ is a maximal subgroup of $G$. Over a finite field $k$ each extension is cyclic, so part 4 reduces $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ over finite fields to the extensions of prime degree. The two reductions of parts 4 and 5 do not combine in an obvious way: the decomposition field of part 5 need not be minimal over $k$.

### The local ring at the center

**Definition 14.38.2 (the residue condition and punctual ideals).**

1. Let $(k_1, \nu_1)$ be a split datum and let $A$ be an affine model of $\nu$ over $k$. The model $A$ satisfies the *residue condition* for $k_1$ if the residue of each element of $k_1$ lies in the subfield $\kappa(\mathfrak{p})$ of $\kappa_\nu$.
2. Let $C$ be a Noetherian domain, let $\mu$ be a valuation of its fraction field with $C \subseteq \mathcal{O}_\mu$, and let $\mathfrak{c}$ be the center of $\mu$ on $C$. A nonzero ideal $J$ of $C$ is *punctual* for $\mu$ if $\mathfrak{c}^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$ for some $N \ge 1$. A *punctual local ring* of $C$ for $\mu$ is a ring $\mathcal{O}(C, J, \mu)$ with $J$ punctual. We say that $\mu$ is *punctually uniformized at* $C$ if some punctual local ring of $C$ for $\mu$ is regular.

Status: definitions.

Lean: not in Lean.

Some remarks on the definition. The residues of $\theta$ generate the residues of $k_1 = k[\theta]$, so $A$ satisfies the residue condition if and only if the residue of $\theta$ lies in $\kappa(\mathfrak{p})$, for example if $A$ contains an element $a$ with $\theta - a \in \mathfrak{m}_{\nu_1}$. If $A$ satisfies it, so does each affine model $B \supseteq A$, because $\kappa(\mathfrak{p}) \subseteq \kappa(\mathfrak{m}_\nu \cap B)$ inside $\kappa_\nu$. The ideal $J = C$ is punctual, and $\mathcal{O}(C, C, \mu) = C_{\mathfrak{c}}$. So if $C_{\mathfrak{c}}$ is regular, $\mu$ is punctually uniformized at $C$. If $J$ is punctual, then $(J + \mathfrak{c}^N)C_{\mathfrak{c}} = JC_{\mathfrak{c}}$, so $J$ and $J + \mathfrak{c}^N$ have the same local ring by Lemma 14.21.4. If also $J \subseteq \mathfrak{c}$, then $J + \mathfrak{c}^N$ has the radical $\mathfrak{c}$. So the punctual local rings with $J \subseteq \mathfrak{c}$ are the local rings of the blow-ups of ideals with radical $\mathfrak{c}$, as in the punctual local uniformization of Remark 14.13.14, part 2. If $J \not\subseteq \mathfrak{c}$, then a $\mu$-minimal $f \in J$ is a unit of $C_{\mathfrak{c}}$, and $\mathcal{O}(C, J, \mu) = C_{\mathfrak{c}}$. For a valuation with $d = 0$, the center of an affine model is a maximal ideal, and its residue field is finite over $k$.

**Theorem 14.38.3 (the local ring at the center).** Let $(k_1, \nu_1)$ be a split datum, and let $A$ be an affine model of $\nu$ over $k$ that satisfies the residue condition for $k_1$.

1. $A_1$ is an affine model of $\nu_1$ over $k_1$, the map $A \otimes_k k_1 \to A_1$ is an isomorphism, and $\mathfrak{p}_1 \cap A = \mathfrak{p}$.
2. The map $R \to R'$ is flat and local, $\mathfrak{m}R' = \mathfrak{m}'$, and $\kappa(\mathfrak{p}) \to \kappa(\mathfrak{p}_1)$ is an isomorphism. The ring $R$ is regular if and only if $R'$ is regular, and $\dim R = \dim R'$.
3. For each $N \ge 1$ the map $R/\mathfrak{m}^N \to R'/\mathfrak{m}'^N$ is an isomorphism. So the map of completions $\hat R \to \hat R'$ is an isomorphism.
4. The map $I \mapsto IR'$ is a bijection from the set of ideals of $R$ that contain a power of $\mathfrak{m}$ onto the set of ideals of $R'$ that contain a power of $\mathfrak{m}'$. Its inverse is $I' \mapsto I' \cap R$, and $R/I \to R'/IR'$ is an isomorphism.

Status: proved here, given Lemma 14.20.1 and [Mat, Theorems 7.5, 15.1 and 23.7].

Lean: not in Lean.

*Proof.* 1. The field $k_1$ is flat over $k$, so $A \otimes_k k_1 \to F \otimes_k k_1$ is injective, and $F \otimes_k k_1 \to F_1$ is an isomorphism by Lemma 14.20.1. The image of $A \otimes_k k_1$ is $A[k_1] = A_1$. It is a finitely generated $k_1$-algebra, and its fraction field contains $F$ and $k_1$, so it is $F_1$. Each element of $k_1$ is integral over $k \subseteq \mathcal{O}_{\nu_1}$, so $A_1 \subseteq \mathcal{O}_{\nu_1}$. Since $\nu_1$ extends $\nu$, we get $\mathfrak{p}_1 \cap A = \mathfrak{m}_{\nu_1} \cap A = \mathfrak{m}_\nu \cap A = \mathfrak{p}$.

2. By part 1, $A_1 \cong A \otimes_k k[X]/(P) = A[X]/(P)$ is a free $A$-module with basis $1, \theta, \dots, \theta^{m-1}$, where $m = \deg P$. The ring $R'$ is a localization of the free $R$-module $R[X]/(P)$, so $R \to R'$ is flat. It is local, because $\mathfrak{p}_1 \cap A = \mathfrak{p}$. By the residue condition there is an $a \in R$ whose residue in $\kappa_\nu$ is the residue of $\theta$. Then $\theta - a \in \mathfrak{m}_{\nu_1} \cap R' = \mathfrak{m}'$. Write $\bar a$ for the image of $a$ in $\kappa(\mathfrak{p})$. The fibre $R'/\mathfrak{m}R'$ is the localization of $\kappa(\mathfrak{p})[X]/(\bar P)$ at the image of $\mathfrak{p}_1$, where $\bar P$ is the image of $P$. This ring is Artinian, so the image of $\mathfrak{p}_1$ is a maximal ideal, and it contains $X - \bar a$. So it is $(X - \bar a)$, and $\bar P(\bar a) = 0$. The polynomial $P$ is separable, so $\bar P = (X - \bar a)H$ with $H(\bar a) \ne 0$. Then $H$ is a unit in the localization, and $R'/\mathfrak{m}R' = \kappa(\mathfrak{p})[X]_{(X - \bar a)}/(X - \bar a) = \kappa(\mathfrak{p})$. So $\mathfrak{m}R'$ is the maximal ideal $\mathfrak{m}'$, and $\kappa(\mathfrak{p}) \to \kappa(\mathfrak{p}_1)$ is an isomorphism. The fibre is a field, so it is regular of dimension $0$. [Mat, Theorem 23.7 (i) and (ii)] gives that $R$ is regular if and only if $R'$ is regular, and [Mat, Theorem 15.1] gives $\dim R' = \dim R + 0$.

3. A flat local homomorphism is faithfully flat, so $IR' \cap R = I$ for each ideal $I$ of $R$ [Mat, Theorem 7.5]. Let $M$ be an $R$-module of finite length $\ell$. Then $M \otimes_R R'$ has $R'$-length $\ell$: this is clear for $M = \kappa(\mathfrak{p})$, because $\kappa(\mathfrak{p}) \otimes_R R' = R'/\mathfrak{m}R' = \kappa(\mathfrak{p}_1)$, and the general case follows by induction on $\ell$, because $- \otimes_R R'$ is exact. An $R'$-module of finite length has the same length as an $R$-module, because its composition factors are $\kappa(\mathfrak{p}_1)$, which is the simple $R$-module $\kappa(\mathfrak{p})$ by part 2. Now $\mathfrak{m}'^N = \mathfrak{m}^NR'$, so $R'/\mathfrak{m}'^N = (R/\mathfrak{m}^N) \otimes_R R'$. The map $R/\mathfrak{m}^N \to R'/\mathfrak{m}'^N$ is injective, because $\mathfrak{m}^NR' \cap R = \mathfrak{m}^N$, and both sides have the same finite length as $R$-modules. So it is an isomorphism. The $\mathfrak{m}'$-adic topology of $R'$ is the $\mathfrak{m}R'$-adic topology, so passing to the inverse limit gives $\hat R \cong \hat R'$.

4. Let $\mathfrak{m}^N \subseteq I$. Then $\mathfrak{m}'^N = \mathfrak{m}^NR' \subseteq IR'$, and $IR' \cap R = I$ by faithful flatness. Let $I'$ be an ideal of $R'$ with $\mathfrak{m}'^N \subseteq I'$. Then $\mathfrak{m}^N \subseteq I' \cap R$. By part 3 each $x \in I'$ has the form $x = y + e$ with $y \in R$ and $e \in \mathfrak{m}'^N \subseteq I'$. Then $y \in I' \cap R$, and $x \in (I' \cap R)R' + \mathfrak{m}^NR' = (I' \cap R)R'$. So $I' = (I' \cap R)R'$. The isomorphism of part 3 maps $I/\mathfrak{m}^N$ onto $IR'/\mathfrak{m}'^N$, so it induces $R/I \cong R'/IR'$. $\square$

So, at a center with the residue condition, the split extension is invisible to every invariant of $R$ that depends only on the rings $R/\mathfrak{m}^N$: the completion, the Hilbert-Samuel function, the embedding dimension, the multiplicity and regularity. Example 14.38.9 shows that the residue condition is needed.

**Theorem 14.38.4 (valuation ideals in rank one).** In the setting of Theorem 14.38.3, assume that $\nu$ has rank one. For $\beta \in \Gamma$ put $P_\beta = \{x \in R : \nu(x) \ge \beta\}$ and $P_\beta^+ = \{x \in R : \nu(x) > \beta\}$, and define $P'_\beta$ and $P'^+_\beta$ in $R'$ in the same way with $\nu_1$.

1. Each $P_\beta$ and each $P_\beta^+$ contains a power of $\mathfrak{m}$. We have $P'_\beta = P_\beta R'$ and $P'^+_\beta = P_\beta^+R'$.
2. The map $\operatorname{gr}_\nu R = \bigoplus_{\beta \ge 0} P_\beta/P_\beta^+ \to \operatorname{gr}_{\nu_1}R'$ that $R \to R'$ induces is an isomorphism of graded rings. So $\nu(R \setminus \{0\}) = \nu_1(R' \setminus \{0\})$.
3. The isomorphism $\hat R \to \hat R'$ maps $P_\beta\hat R$ onto $P'_\beta\hat R'$ for each $\beta$. So it maps the implicit prime ideal $H = \bigcap_\beta P_\beta\hat R$ of [HOST12] onto the implicit prime ideal $H'$ of $R'$, and the induced isomorphism $\hat R/H \to \hat R'/H'$ carries the unique extension $\hat\nu_1$ of $\nu_1$ to $\hat R'/H'$ to the unique extension $\hat\nu$ of $\nu$ to $\hat R/H$.

Status: proved here, given Theorem 14.38.3. Part 3 uses [HOST12, Section 2, formula (24), Theorem 2.3 and Definition 2.6].

Lean: not in Lean.

*Proof.* 1. A valuation of rank one has an archimedean value group. Let $x_1, \dots, x_s$ generate $\mathfrak{p}$. They have positive values, because $\mathfrak{p}$ is the center. Let $\delta = \min_i \nu(x_i) > 0$. Then each element of $\mathfrak{m}^N$ has value at least $N\delta$. For $\beta \in \Gamma$ choose $N$ with $N\delta > \beta$. Then $\mathfrak{m}^N \subseteq P_\beta^+ \subseteq P_\beta$, and in the same way $\mathfrak{m}'^N = \mathfrak{m}^NR' \subseteq P'^+_\beta \subseteq P'_\beta$. Since $\nu_1$ restricts to $\nu$ on $F$, we have $P'_\beta \cap R = P_\beta$ and $P'^+_\beta \cap R = P^+_\beta$. Theorem 14.38.3, part 4, gives $P'_\beta = P_\beta R'$ and $P'^+_\beta = P^+_\beta R'$.

2. Let $\beta \ge 0$. By part 1 and Theorem 14.38.3, part 4, the map $R/P_\beta^+ \to R'/P'^+_\beta$ is an isomorphism of rings. It maps the ideal $P_\beta/P_\beta^+$ onto the ideal that the image of $P_\beta$ generates, which is $P_\beta R'/P'^+_\beta = P'_\beta/P'^+_\beta$. So the map is bijective in each degree. It is a map of graded rings, because $R \to R'$ is a ring map. A value $\beta \ge 0$ lies in $\nu(R \setminus \{0\})$ exactly when $P_\beta \ne P_\beta^+$, that is, when the part of degree $\beta$ is not zero, and the same holds for $R'$.

3. The isomorphism $\hat R \to \hat R'$ is the completion of $R \to R'$, so it maps $P_\beta\hat R$ onto $P_\beta\hat R' = (P_\beta R')\hat R' = P'_\beta\hat R'$. By part 2 the two semigroups $\Phi = \nu(R \setminus \{0\})$ and $\Phi' = \nu_1(R' \setminus \{0\})$ are equal, so the intersections $H = \bigcap_{\beta \in \Phi}P_\beta\hat R$ and $H' = \bigcap_{\beta \in \Phi}P'_\beta\hat R'$ correspond. These are the implicit prime ideals of [HOST12, formula (24) and Definition 2.6]. By [HOST12, Theorem 2.3], $H$ is prime and $\nu$ extends uniquely to a valuation $\hat\nu$ centered at $\hat R/H$, and the same holds for $R'$. Let $\psi \colon \hat R/H \to \hat R'/H'$ be the induced isomorphism. Then $\hat\nu_1 \circ \psi$ is a valuation centered at $\hat R/H$ whose restriction to $R$ is $\nu_1|_R = \nu$. By uniqueness it is $\hat\nu$. $\square$

### The punctual split descent

**Theorem 14.38.5 (the punctual split descent).** Let $(k_1, \nu_1)$ be a split datum, and let $A$ be an affine model of $\nu$ over $k$ that satisfies the residue condition for $k_1$.

1. Let $J$ be a nonzero ideal of $A$, and let $f \in J$ be $\nu$-minimal. Then $f$ is $\nu_1$-minimal in $JA_1$, and $A_1[JA_1/f] = A[J/f][k_1]$. The map $\mathcal{O}(A, J, \nu) \to \mathcal{O}(A_1, JA_1, \nu_1)$ is flat and local, the maximal ideal of the first ring generates the maximal ideal of the second ring, and the residue fields are equal. The first ring is regular if and only if the second ring is regular.
2. If $J$ is punctual for $\nu$, then $JA_1$ is punctual for $\nu_1$.
3. Let $J_1$ be a punctual ideal of $A_1$ for $\nu_1$. Put $I = J_1R' \cap R$ and $J = I \cap A$. Then $J$ is punctual for $\nu$, and $\mathcal{O}(A_1, J_1, \nu_1) = \mathcal{O}(A_1, JA_1, \nu_1)$.
4. The map $\mathcal{O}(A, J, \nu) \mapsto \mathcal{O}(A_1, JA_1, \nu_1)$ is a bijection from the set of punctual local rings of $A$ for $\nu$ onto the set of punctual local rings of $A_1$ for $\nu_1$. Its inverse is $S' \mapsto S' \cap F$. It preserves and reflects regularity.
5. $\nu$ is punctually uniformized at $A$ if and only if $\nu_1$ is punctually uniformized at $A_1$. In that case $\nu$ has a uniformizing model $B = A[J/f]$ over $k$ with $A \subseteq B$, for a punctual ideal $J$ of $A$ and a $\nu$-minimal $f \in J$.

Status: proved here, given Theorem 14.38.3, Lemma 14.13.5, Lemma 14.21.4 and [Mat, Theorems 7.5 and 23.7].

Lean: not in Lean.

*Proof.* 1. An element of $JA_1$ has the form $\sum_i \lambda_ig_i$ with $\lambda_i \in k_1$ and $g_i \in J$. For $\lambda_i \ne 0$ we have $\nu_1(\lambda_ig_i) = \nu(g_i) \ge \nu(f)$, because $\lambda_i$ is a unit of $\mathcal{O}_{\nu_1}$. So $f$ is $\nu_1$-minimal in $JA_1$. The ring $A_1[JA_1/f]$ is generated over $A_1$ by the elements $\sum_i\lambda_i(g_i/f)$, so it lies in $A[J/f][k_1]$, and the ring $A[J/f][k_1]$ is generated by $A$, $k_1$ and the $g/f$ with $g \in J$, which lie in $A_1[JA_1/f]$. So the two rings are equal. The chart $C = A[J/f]$ is an affine model of $\nu$ over $k$: it is a finitely generated $k$-algebra with fraction field $F$, and it lies in $\mathcal{O}_\nu$ by Lemma 14.13.5, part 1. It contains $A$, so it satisfies the residue condition. By definition, $\mathcal{O}(A, J, \nu)$ is the local ring of $C$ at the center of $\nu$, and $\mathcal{O}(A_1, JA_1, \nu_1)$ is the local ring of $C[k_1]$ at the center of $\nu_1$. Theorem 14.38.3, part 2, applied to $C$, gives the claims.

2. If $\mathfrak{m}^N \subseteq JR$, then $\mathfrak{m}'^N = \mathfrak{m}^NR' \subseteq JR' = (JA_1)R'$.

3. Since $J_1$ is punctual, $\mathfrak{m}'^N \subseteq J_1R'$ for some $N$. By Theorem 14.38.3, part 4, $I$ contains $\mathfrak{m}^N$ and $IR' = J_1R'$. The ring $R$ is a localization of $A$, so $JR = I$, and $J$ is nonzero and punctual. Then $(JA_1)R' = (JR)R' = IR' = J_1R'$. Lemma 14.21.4, applied to the Noetherian domain $A_1 \subseteq \mathcal{O}_{\nu_1}$ with center $\mathfrak{p}_1$, gives $\mathcal{O}(A_1, J_1, \nu_1) = \mathcal{O}(R', J_1R', \nu_1) = \mathcal{O}(R', (JA_1)R', \nu_1) = \mathcal{O}(A_1, JA_1, \nu_1)$.

4. By part 2 the map sends punctual local rings to punctual local rings, and by part 3 it is onto. Let $S = \mathcal{O}(A, J, \nu)$ and $S' = \mathcal{O}(A_1, JA_1, \nu_1)$. By part 1, $S \to S'$ is flat and local, so it is faithfully flat. Let $x \in S' \cap F$, and write $x = y/z$ with $y, z \in S$ and $z \ne 0$. Then $y = xz \in zS' \cap S = zS$ [Mat, Theorem 7.5], so $x \in S$. So $S' \cap F = S$, and the map is injective with the stated inverse. Part 1 gives the claim on regularity.

5. The equivalence is part 4. If $\mathcal{O}(A, J, \nu)$ is regular for a punctual $J$, let $f \in J$ be $\nu$-minimal. Then $B = A[J/f]$ is a finitely generated $k$-algebra with $A \subseteq B \subseteq \mathcal{O}_\nu$ and fraction field $F$, and its local ring at the center of $\nu$ is $\mathcal{O}(A, J, \nu)$, which is regular. $\square$

Part 3 is the point of the theorem. The ideal $J$ is not a trace or a norm of $J_1$. It is read off from $J_1$ at the center, through the isomorphism $R/\mathfrak{m}^N \cong R'/\mathfrak{m}'^N$. Away from the center $J$ and $J_1A_1$ can differ, and Lemma 14.21.4 shows that this does not matter. Compare Proposition 14.20.9 and Corollary 14.15.7, part 2: there the ideal upstairs must have the radical $\mathfrak{p}'$ on the integral closure, or must satisfy the condition $\mathfrak{p}'R \subseteq \sqrt{fR}$, and the descent goes through Theorem 14.15.6. Here the ideal needs to be punctual only at the center, the model upstairs is $A[k_1]$ itself, and the descended local ring is explicit.

**Corollary 14.38.6 (the split descent from punctual models).** Let $p$ be a prime and $n \ge 0$, and let $(k_1, \nu_1)$ be a split datum.

1. Let $(k, k_1, F, \nu, \nu_1, Z)$ be an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$. Assume that there is an affine model $A$ of $\nu$ over $k$ with $Z \subseteq A$ that satisfies the residue condition for $k_1$, such that $\nu_1$ is punctually uniformized at $A[k_1]$. Then the instance holds.
2. $\nu$ has local uniformization over $k$ if and only if for each finite $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A$ of $\nu$ over $k$ with $Z \subseteq A$ that satisfies the residue condition for $k_1$, such that $\nu_1$ is punctually uniformized at $A[k_1]$.

Status: proved here, given Theorem 14.38.5.

Lean: not in Lean.

*Proof.* 1. Theorem 14.38.5, part 5, gives a uniformizing model $B \supseteq A \supseteq Z$ over $k$.

2. If the condition holds, part 1 applies to each $Z$. Conversely, let $Z$ be finite, and choose $a \in \mathcal{O}_\nu$ with $\theta - a \in \mathfrak{m}_{\nu_1}$. Let $B$ be a uniformizing model over $k$ for $Z \cup \{a\}$. It satisfies the residue condition, and its local ring at the center is regular, so $\nu$ is punctually uniformized at $B$ with $J = B$. Theorem 14.38.5, part 5, shows that $\nu_1$ is punctually uniformized at $B[k_1]$. $\square$

So an instance of the split descent asks for a uniformizing model upstairs, and Corollary 14.38.6 says that it is enough, and for all sets $Z$ at once also necessary, to find one of a special shape: a punctual blow-up of a model $A[k_1]$ with $A$ defined over $k$ and with the residue condition. The hypothesis of $\mathrm{D}^{\mathrm{spl}}_n(p)$ gives a uniformizing model upstairs of no particular shape. Two gaps separate the two. The first gap is the shape: the model upstairs need not be punctual (Example 14.20.10, part 2). The second gap is the residue condition. A uniformizing model $B_1$ over $k_1$ need not contain any model $A[k_1]$ with $A$ over $k$ and $\operatorname{Frac}A = F$. For example, for $F = k(x)$, $k_1 = k(\gamma)$ with $\gamma^2 = c$, $\nu_1$ the valuation of $k_1(x)$ at $x - \gamma$ and $B_1 = k_1[1/(x + \gamma)] \subseteq \mathcal{O}_{\nu_1}$, we have $B_1 \cap F = k$, because an element of $F$ that lies in $B_1$ has its only pole at $x = -\gamma$, and the conjugate pole at $x = \gamma$ must then be absent. The next corollary removes the second gap when $k_\nu$ is finite over $k$.

**Corollary 14.38.7 (finite constants in the residue field).** Let $\nu^\infty$ be an extension of $\nu$ to $F[\bar k]$, let $k_s$, $F_s$ and $\nu_s$ be as in Definition 14.20.4, and assume that the algebraic closure $k_\nu$ of $k$ in $\kappa_\nu$ is finite over $k$.

1. There is an affine model $A_0$ of $\nu$ over $k$ with $k_\nu \subseteq \kappa(\mathfrak{p}_0)$, where $\mathfrak{p}_0$ is its center. Each affine model $A \supseteq A_0$ satisfies the residue condition for every split datum $(k_1, \nu_1)$, so Theorem 14.38.5 applies to $A$ and to every split datum. In particular it applies to $(k_s, \nu_s)$.
2. For an affine model $C$ of $\nu_s$ over $k_s$, let $(\mathrm{Pt})(C)$ be the statement: if $\nu_s$ has a uniformizing model over $k_s$ that contains $C$, then $\nu_s$ is punctually uniformized at $C$. Assume that $\nu_s$ has local uniformization over $k_s$, and that $(\mathrm{Pt})(A[k_s])$ holds for each affine model $A \supseteq A_0$ of $\nu$ over $k$. Then $\nu$ has local uniformization over $k$.
3. Let $n = 4$, and assume $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ and $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$. Let $\nu$ be of reduced type, with $\kappa_\nu$ finite over $k$. If $(\mathrm{Pt})(A[k_s])$ holds for each affine model $A \supseteq A_0$ of $\nu$ over $k$, then $\nu$ has local uniformization over $k$.

Status: proved here, given Theorem 14.38.5 and Lemma 14.20.5. Part 3 also uses the proof of Theorem 14.20.7 and Proposition 13.11.8, with its status.

Lean: not in Lean.

*Proof.* 1. Let $b_1, \dots, b_t$ generate $k_\nu$ over $k$, and choose $a_i \in \mathcal{O}_\nu$ with residue $b_i$. Let $A$ be an affine model of $\nu$ over $k$. One exists: for generators $y_1, \dots, y_m$ of $F/k$, choose $z_j \in \{y_j, y_j^{-1}\}$ with $z_j \in \mathcal{O}_\nu$, and take $k[z_1, \dots, z_m]$. Put $A_0 = A[a_1, \dots, a_t]$. Then $k_\nu \subseteq \kappa(\mathfrak{p}_0)$. For a split datum $(k_1, \nu_1)$, the residue of an element of $k_1$ lies in $\kappa_\nu$ and is algebraic over $k$, so it lies in $k_\nu \subseteq \kappa(\mathfrak{p}_0) \subseteq \kappa(\mathfrak{m}_\nu \cap A)$ for each $A \supseteq A_0$. By Lemma 14.20.5, part 5, $k_s$ is finite over $k$ and $(k_s, \nu_s)$ is a split datum.

2. Let $Z \subseteq \mathcal{O}_\nu$ be finite, and put $A = A_0[Z]$. The ring $A_s = A[k_s]$ is an affine model of $\nu_s$ over $k_s$ (Theorem 14.38.3, part 1). Let $B_s$ be a uniformizing model over $k_s$ of $\nu_s$ for a finite set of generators of $A_s$. It contains $A_s$. By $(\mathrm{Pt})(A_s)$, $\nu_s$ is punctually uniformized at $A_s$, and by part 1 and Theorem 14.38.5, part 5, $\nu$ has a uniformizing model $B \supseteq A \supseteq Z$ over $k$.

3. By $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, $\nu^\infty$ has local uniformization over $\bar k$. By Lemma 14.20.5, part 4, the data $(k_s, F_s, \nu_s)$ satisfy the hypotheses of $\mathrm{D}^{\mathrm{rat}}_4(p)$. As in the proof of Theorem 14.20.7, part 3, if $\nu_s$ is of reduced type over $k_s$, then $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ gives local uniformization of $\nu_s$ over $k_s$, and otherwise Proposition 13.11.8 gives it. Since $d = 0$, we have $k_\nu = \kappa_\nu$ (Lemma 14.20.5, part 5), so $k_\nu$ is finite over $k$, and part 2 applies. $\square$

The statement $(\mathrm{Pt})(C)$ is about one valuation over one field. It has no descent in it: it asks that local uniformization at the model $C$, when it holds, can be done by the blow-up of an ideal with radical the center. This is the relative form of the punctual local uniformization of Remark 14.13.14, part 2. We do not know whether $(\mathrm{Pt})(C)$ holds for the valuations of reduced type, and we do not know whether it fails for some valuation in some dimension.

### Examples

**Example 14.38.8 (Example 14.20.10 at the center).** Keep the data of Example 14.20.10: $p$ is odd, $k = \mathbb{F}_p$, $c \in k$ is a nonsquare, $\gamma^2 = c$, $k_1 = k(\gamma)$, $F = k(x, y, w)$, $u = x - \gamma$, $z = y - \gamma(x^2 - c)$, and $\nu_1$ is the monomial valuation of $k_1(u, z, w)$ with $\nu_1(u) = 1$, $\nu_1(z) = 7$ and $\nu_1(w) = 5$. Let $A = k[x, y, w]$, with center $\mathfrak{p} = (x^2 - c, y, w)$. Then $\kappa(\mathfrak{p}) = k[x]/(x^2 - c)$, and the residue of $\gamma$ is the residue of $x \in A$. So $A$ satisfies the residue condition, and $A_1 = k_1[u, z, w]$ with $\mathfrak{p}_1 = (u, z, w)$. The valuation has $d = 2$, so it is not of reduced type. The example shows only the mechanism.

1. The ideal $(z, w)$ of $A_1$ has a regular blow-up at the center, but it is not punctual, because its zero set is a curve through $\mathfrak{p}_1$ and the conjugate point $\sigma(\mathfrak{p}_1)$. Its trace on $A$ has a singular blow-up (Example 14.20.10, parts 2 and 3).
2. Let $J_1 = (z, w) + \mathfrak{p}_1^5$. It is punctual. Each monomial $u^az^bw^e$ with $a + b + e = 5$ has the value $a + 7b + 5e \ge 5$, so $w$ is $\nu_1$-minimal in $J_1$. The chart is generated over $A_1$ by $t = z/w$, by the monomials divided by $w$, which lie in $A_1[t]$ when $b + e \ge 1$, and by $s = u^5/w$. So $C_1 = A_1[J_1/w] = k_1[u, w, t, s]$, with $z = tw$ and $ws = u^5$. Here $\nu_1(t) = 2$ and $\nu_1(s) = 0$, so the center of $\nu_1$ on $C_1$ does not contain $s$. In $C_1[1/s]$ we have $w = u^5/s$, so $C_1[1/s] = k_1[u, t, s, s^{-1}]$. The field $F_1$ has transcendence degree $3$ over $k_1$, so $u$, $t$ and $s$ are algebraically independent, and $C_1[1/s]$ is a localization of a polynomial ring. So $\mathcal{O}(A_1, J_1, \nu_1)$ is regular, and $\nu_1$ is punctually uniformized at $A_1$.
3. Theorem 14.38.5, part 3, gives a punctual ideal of $A$ with the same local ring upstairs. Here it can be written down. Let $h = y - g(x)(x^2 - c)$ be as in Example 14.20.10, part 4. Then $h - z = (\gamma - g)(x^2 - c)$, with $\gamma - g \in u^7k_1[x]$ and $x^2 - c = u(x + \gamma)$. So $h - z \in u^8A_1 \subseteq \mathfrak{p}_1^5$. Since $\mathfrak{p}R' = \mathfrak{m}'$, we get $J_1R' = ((h, w) + \mathfrak{p}^5)R'$. So we may take $J = (h, w) + \mathfrak{p}^5$, by Theorem 14.38.3, part 4, and Lemma 14.21.4. The same computation as in part 2, with $x^2 - c$ in the place of $u$ and $h$ in the place of $z$, shows directly that $A[J/w] = k[x, w, h/w, (x^2 - c)^5/w]$ is regular at the center of $\nu$.

So the punctual repair of the ideal $(z, w)$ descends with no choice of approximation. Theorem 14.38.5 makes the repair of Example 14.20.10, part 4, systematic for punctual ideals. Exercise 4 shows that the exponent $5$ matters: for the exponent $6$ the punctual local ring is singular.

**Example 14.38.9 (the residue condition is needed).** Let $p$ be odd, $k = \mathbb{F}_p$, $c \in k$ a nonsquare, $\gamma^2 = c$ and $k_1 = k(\gamma)$. Let $F = k(x)$, let $\nu$ be the valuation of $F$ at $x^2 - c$, and let $\nu_1$ be the valuation of $F_1 = k_1(x)$ at $x - \gamma$. The residue of $\gamma$ is the residue of $x$, so $(k_1, \nu_1)$ is a split datum. Put $T = x^2 - c$, $U = xT$ and $A = k[T, U]$. Then $x = U/T$, so $\operatorname{Frac}A = F$, and $A \subseteq \mathcal{O}_\nu$. The relation is $U^2 = T^3 + cT^2$, so $\operatorname{Spec}A$ has a node at the origin, and its tangent cone $U^2 - cT^2$ is irreducible over $k$. The center is $\mathfrak{p} = (T, U)$, with $\kappa(\mathfrak{p}) = k$. So $A$ does not satisfy the residue condition.

1. The ring $A_1/\mathfrak{p}A_1 = k_1$ is a field, so $\mathfrak{p}_1 = \mathfrak{p}A_1$, and $R' = R \otimes_k k_1$ with residue field $k_1$. The ideal $\mathfrak{m}/\mathfrak{m}^2$ has the basis $T, U$, so $\dim_k R/\mathfrak{m}^2 = 3$ and $\dim_k R'/\mathfrak{m}'^2 = 6$. The map $R/\mathfrak{m}^2 \to R'/\mathfrak{m}'^2$ is not onto.
2. The ideal $J_1 = (U - \gamma T) + \mathfrak{m}'^2$ of $R'$ contains a power of $\mathfrak{m}'$, but it is not extended from $R$. The automorphism $\sigma = \mathrm{id} \otimes \sigma$ of $R \otimes_k k_1$ fixes each extended ideal, and $\sigma(J_1) = (U + \gamma T) + \mathfrak{m}'^2$. If $\sigma(J_1) = J_1$, then $2\gamma T \in J_1$, so $J_1 = \mathfrak{m}'$, but $\dim_{k_1}\mathfrak{m}'/J_1 = 1$.
3. The ideal $\mathfrak{p}$ is punctual, $T$ is $\nu$-minimal in it, and $A[\mathfrak{p}/T] = k[T, x] = k[x]$, whose center $(x^2 - c)$ has the residue field $k_1$. So one punctual blow-up gives a model with the residue condition, and here also a regular one.

### Why the literature does not give the split descent

**Proposition 14.38.10 (a split extension is trivial after henselization).** Let $(k_1, \nu_1)$ be a split datum, and let $\iota \colon F_1 \to h(F)$ be the embedding of Proposition 14.20.2. Then $h(F)$ is a henselization of $(\iota(F_1), \nu_1)$. So the extension $(F_1, \nu_1)/(F, \nu)$ has ramification index $1$, residue degree $1$ and defect $1$, and the henselizations of $F$ and $F_1$ are equal.

Status: proved here, given Proposition 14.20.2 and Volume 3, Proposition 3.4.14.

Lean: not in Lean.

*Proof.* By Volume 3, Proposition 3.4.14, the henselization of the finite extension $\iota(F_1)$ of $F$ is the compositum $h(F)\iota(F_1)$, and its degree over $h(F)$ is $efd$, where $e$, $f$ and $d$ are the ramification index, the residue degree and the defect. Since $\iota(F_1) \subseteq h(F)$, the compositum is $h(F)$, so $efd = 1$. $\square$

**Remark 14.38.11 (the literature).** We compare the split descent with five bodies of work. Remarks 14.15.12, 14.20.11, 14.21.14 and 14.28.9 record the places that earlier sections read, and we do not repeat them.

1. Defect theory. The work of Kuhlmann on local uniformization in positive characteristic controls the defect of finite extensions, which is computed on the henselizations. By Proposition 14.38.10 a split extension has no defect, no ramification and no residue extension, and its henselization is $h(F)$ itself. So no statement in terms of the defect, of the ramification theory of $h(F)$, or of immediate extensions of $h(F)$ can tell $F_1$ from $F$. The obstruction to the split descent is not valuation theoretic in this sense.
2. Knaf and Kuhlmann. [KK09, Theorem 1.5] gives local uniformization in the complete case with a separable residue field, and Proposition 13.11.8 uses it. In that case the split descent holds for the trivial reason that $\nu$ has local uniformization over $k$. Their main theorem gives local uniformization after a finite extension of the function field [KK09, Theorem 1.2], and [KK09, Corollary 1.3] controls the residue field and the value group of that extension. This is the direction of ascent. We found no statement in [KK09] that descends local uniformization along an extension inside the henselization (Remark 14.15.12).
3. Temkin. The descent local uniformization of [Tem13, Section 1.4] asks for a refinement $Y'$ of a model $Y$ of $L$ such that $K$ is centered at a regular point of the normalization of $Y'$ in $K$. For $K = F_1$ and $L = F$ this is the split descent (Remark 14.20.11). Temkin proves inseparable local uniformization and a simultaneous logarithmic form for valuations of height one [Tem13, Theorems 1.3.2 and 4.1.1]. These results allow a purely inseparable extension of the function field, and we know no form of them that removes it for a separable extension inside $h(F)$.
4. Cutkosky. A local monomialization of an extension of regular local rings $R \to S$ along a valuation is a pair of sequences of blow-ups after which the map is monomial [Cut15, Definitions 1.1 and 1.2], and [Cut15, Theorem 1.4] shows that it can fail in positive characteristic when there is defect. For a split extension at a center with the residue condition, Theorem 14.38.3 shows that $R \to R'$ is already flat with $\mathfrak{m}R' = \mathfrak{m}'$ and no residue extension. When $R$ is regular it is monomial with the identity matrix. But monomialization starts from regular local rings, so it presupposes the local uniformization that the split descent asks for. It does not produce it.
5. The formal approach. Theorems 14.38.3 and 14.38.4 show that at a center with the residue condition the completion, the graded algebra $\operatorname{gr}_\nu R$, the implicit prime ideal and the extended valuation $\hat\nu$ of [HOST12] are the same for $\nu$ and for $\nu_1$. So a criterion for local uniformization that uses only these data gives the same answer for $\nu$ and $\nu_1$. But local uniformization at $A$ is not decided by these data: a uniformizing model can blow up centers that are not punctual, and those centers are not seen in $R/\mathfrak{m}^N$.

So the split descent is invisible to henselization, to completion at a good center and to the defect. What remains is global over the center: the other points of $\operatorname{Spec}A_1$ over $\mathfrak{p}$, which carry the other extensions of $\nu$ to $F_1$, and the centers of blow-ups that pass through them. Example 14.20.10 is the model case, and Example 14.38.8 shows that the punctual repair removes it there.

### What stays open

1. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ for each prime $p$. No case of it beyond the cases of Proposition 13.11.8, where local uniformization over $k$ is already known, is proved here. In particular the Abhyankar case and the complete case with a separable residue field are trivial instances, and the instances of rational rank at least $2$ and rank one with $d = 0$ stay open.
2. The statement $(\mathrm{Pt})(C)$ of Corollary 14.38.7 for valuations of reduced type, and the punctual local uniformization of Remark 14.13.14, part 2. Section 14.39 shows that $(\mathrm{Pt})$ fails in rank $2$ (Example 14.39.13), that in rank one it reduces to punctual local uniformization on one model above each model (Theorem 14.39.6), and that it holds for $n = 2$ and for rational rank $4$ (Corollary 14.39.7 and Theorem 14.39.9). No valuation of reduced type is monomial on a model (Proposition 14.39.10), so the reduced type stays open.
3. The residue condition when $k_\nu$ is infinite over $k$ (Example 14.28.4). Then no affine model satisfies it for all split data, because the residue field at the center of an affine model is finite over $k$ when $d = 0$, while $k_s \cong k_\nu$ is infinite. The finite level $k_1$ that Lemma 14.10.1 gives for a model $A$ may need residues that $\kappa(\mathfrak{p})$ does not contain, and enlarging $A$ can raise the level again. We do not know how to break this circle. Theorem 14.39.11 shows that at a fixed finite level the residue condition costs only a punctual blow-up, and that a uniform level would break the circle. Remark 14.39.12 states the two missing statements.
4. HD($F_s/F$), Iso($F_s/F$), EqLU($F_s/F$) and ItIso($F_s/F$) of Sections 14.15, 14.21 and 14.22 stay open.

### Exercises

1. In Theorem 14.38.1, part 1, check that $\nu'$ is trivial on $k'$ and that $\mathfrak{m}_{\nu_1} \cap F' = \mathfrak{m}_{\nu'}$.
2. In Example 14.38.9, compute $\dim_k R/\mathfrak{m}^N$ and $\dim_k R'/\mathfrak{m}'^N$ for each $N \ge 1$. (Hint: the Hilbert-Samuel function of a node is $2N - 1$.)
3. In the setting of Theorem 14.38.3, show that $R$ and $R'$ have the same Hilbert-Samuel function and the same multiplicity, and that an element $x \in R$ is part of a regular system of parameters of $R$ if and only if it is part of one of $R'$, when $R$ is regular.
4. In Example 14.38.8, let $J_1' = (z, w) + \mathfrak{p}_1^6$. Show that $w$ is $\nu_1$-minimal in $J_1'$, that $A_1[J_1'/w] = k_1[u, w, t, s']$ with $s' = u^6/w$ and $ws' = u^6$, that $\nu_1(s') = 1$, and that $\mathcal{O}(A_1, J_1', \nu_1)$ is not regular.
5. Show that over a finite field $k$, $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ holds if and only if it holds for the instances with $[k_1 : k]$ prime.
6. In the setting of Theorem 14.38.3, show that the primes of $A_1$ over $\mathfrak{p}$ correspond to the irreducible factors of $\bar P$ in $\kappa(\mathfrak{p})[X]$, and that $\mathfrak{p}_1$ corresponds to the factor $X - \bar a$. Conclude that $\mathfrak{p}A_1 = \mathfrak{p}_1$ only if $k_1 = k$.

### What this section does not prove

- It does not prove $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$, or any instance of it that is not covered by Proposition 13.11.8.
- It does not prove $(\mathrm{Pt})(C)$ or punctual local uniformization for any valuation of reduced type.
- It does not remove the residue condition, and it does not treat the valuations of reduced type with $k_\nu$ infinite over $k$.
- It does not prove HD, Iso, EqLU or ItIso for any extension of the constants.
- It does not prove $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$, kernel G, kernel K3, kernel P, Target T0 or $\mathrm{Res}(p, 4)$.
- Nothing in this section is in Lean.

### Status

- Theorem 14.38.1: parts 1 to 3 proved here. Parts 4 and 5 proved here, given Proposition 13.11.8, with its status.
- Definition 14.38.2: definitions.
- Theorem 14.38.3: proved here, given Lemma 14.20.1 and [Mat].
- Theorem 14.38.4: parts 1 and 2 proved here. Part 3 proved here, given [HOST12, Theorem 2.3].
- Theorem 14.38.5 and Corollary 14.38.6: proved here.
- Corollary 14.38.7: parts 1 and 2 proved here. Part 3 proved here, given the proof of Theorem 14.20.7 and Proposition 13.11.8, with its status. Its hypotheses $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ and $(\mathrm{Pt})$ are open.
- Proposition 14.38.10: proved here, given Volume 3, Proposition 3.4.14.
- Remark 14.38.11: a comparison, with the readings listed below.
- Section 14.39 treats items 2 and 3 of What stays open. It proves $(\mathrm{Pt})$ in some cases outside the reduced type and refutes it in rank $2$, and it leaves both items open for the reduced type.
- The status of row $\mathrm{D}^{\mathrm{spl}}_4$, of Corollary 14.10.20 and of row G does not change. An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The punctual form of the descent and the comparison of the local rings at the center are elementary consequences of flatness. We know no source that states them for split extensions of the constants. The implicit prime ideal is from [HOST12]. We read Section 2 of the arXiv version of [HOST12], which treats valuations of rank one centered in a local Noetherian domain.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 7.5 (faithful flatness and contraction of extended ideals), Theorem 15.1 (dimension and flat local maps) and Theorem 23.7 (i) and (ii) (descent and ascent of regularity), in Theorems 14.38.3 and 14.38.5.
- [HOST12] F. J. Herrera Govantes, M. A. Olalla Acosta, M. Spivakovsky and B. Teissier, Extending a valuation centred in a local domain to the formal completion, Proc. London Math. Soc. (3) 105 (2012), 571-621, arXiv 1007.4658. Used, with the numbering of the arXiv version: Section 2, formula (24), the definition $H = \bigcap_{\beta \in \Phi}P_\beta\hat R$; Remark 2.1; Theorem 2.3, $H$ is prime and $\nu$ extends uniquely to a valuation centered at $\hat R/H$; and Definition 2.6, in Theorem 14.38.4, part 3, and in Remark 14.38.11, part 5.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.5, through Proposition 13.11.8, and Theorem 1.2 and Corollary 1.3, in Remark 14.38.11, part 2, for comparison only.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Section 1.4 and Theorems 1.3.2 and 4.1.1, in Remark 14.38.11, part 3, for comparison only, as read in Remarks 14.15.12 and 14.20.11.
- [Cut15] S. D. Cutkosky, Counterexamples to local monomialization in positive characteristic, Math. Ann. 362 (2015), 321-334, arXiv 1404.7459. Used: Definitions 1.1 and 1.2 and Theorem 1.4, in Remark 14.38.11, part 4, for comparison only, as read in Section 14.36.
