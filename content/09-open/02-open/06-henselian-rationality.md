---
title: Henselian rationality and transcendence defect one, what is known
nodes: []
sources: [KK05, KK09, Kuh10, Kuh10b, Kuh16, KR23, CKR25, Tem13, CP08, CP09, CP19, Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Henselian rationality and transcendence defect one

This section is a survey for a student who wants to work on valuations with transcendence defect one. It collects what the literature proves on henselian rationality and on these valuations, and it states the point that is open. It gives no new theorem. Each cited statement has its exact reference. For a paper on arXiv we give the numbers of the arXiv version, and the numbers of the journal version can be different. We do not repeat the proofs of the cited theorems. We give the idea of each one, and a full proof only where the proof is short or where we use its details. The remarks and examples with a full proof are elementary computations in the setting of the book. We do not claim them as results.

The section has seven parts. The first part gives the setting and the definitions, and it says why henselian rationality matters for local uniformization. The second part gives the theorems that are proved. The third part reads the Artin-Schreier step of Kuhlmann, and it shows where his proof uses the hypothesis on the base field. The fourth part gives the dependent and the independent defect. The fifth part states the open descent. The sixth part gives the counterexample of Kuhlmann. The seventh part is a list of what is known and what is open.

### The setting

In this section $p$ is a prime number and $k$ is an algebraically closed field of characteristic $p$. Let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$, with the value group $\Gamma$ and the residue field $F\nu$. Let $r$ be the rational rank of $\Gamma$ and let $d$ be the transcendence degree of $F\nu$ over $k$. The defect number $n - r - d$ of Definition 3.35.1 is the *transcendence defect*. The Abhyankar valuations are the valuations with transcendence defect 0. This section is about transcendence defect one, with $d = 0$, so $r = n - 1$.

Let $\nu$ also have rank 1 and a finitely generated value group. Lemma 3.35.4 gives $u_1, \dots, u_m \in F$, with $m = n - 1$, whose values form a basis of $\Gamma \cong \mathbb{Z}^m$ and are linearly independent over $\mathbb{Q}$. Let $K_0 = k(u_1, \dots, u_m)$. The restriction of $\nu$ to $K_0$ is the monomial valuation of Volume 5, Section 4.5, and $F/K_0$ is immediate of transcendence degree one. We use the notation of Volume 5, Section 4.5: $s(e) = \sum_i e_i \nu(u_i)$ for $e \in \mathbb{Q}^m$, $u^e = u_1^{e_1} \cdots u_m^{e_m}$ for $e \in \mathbb{Z}^m$, and $K = K_0^h$ is a henselization of $K_0$. The map $s$ is injective, $\Gamma = s(\mathbb{Z}^m)$, and $K$ has the value group $\Gamma$ and the residue field $k$. We fix an algebraic closure of $F$ and an extension of $\nu$ to it, and we take all henselizations, completions and roots in it. For a valued field $E$ we write $E^h$ for its henselization and $E^c$ for its completion. We write $v$ for the valuation in statements on general valued fields, as the sources do, and $\nu$ in the setting.

We use these definitions of Kuhlmann [Elimination of ramification II, Section 1]. An extension of valued fields is *immediate* if it does not change the value group and the residue field.

**Definition 2.6.1 (tame and separably tame).** Let $(K, v)$ be a henselian field, and let $p_0$ be the characteristic of its residue field $Kv$. An algebraic extension $(L/K, v)$ is *tame* if each finite subextension $E/K$ has these three properties.

1. (TE1) The index $(vE : vK)$ is not divisible by $p_0$.
2. (TE2) The extension $Ev/Kv$ is separable.
3. (TE3) The extension is defectless: $[E : K] = (vE : vK)[Ev : Kv]$.

A *tame field* is a henselian field whose algebraic extensions are all tame. A *separably tame field* is a henselian field whose separable algebraic extensions are all tame. A valued field is *algebraically maximal* if it has no proper immediate algebraic extension, and *separable-algebraically maximal* if it has no proper immediate separable algebraic extension.

This statement is not in Lean.

Kuhlmann notes that a tame extension in this sense is a defectless tamely ramified extension [Elimination of ramification II, Remark 1.1]. He also notes these facts [Elimination of ramification II, Section 1]: a henselian field is tame if and only if its absolute ramification field is algebraically closed, so each tame field is perfect; each tame field is algebraically maximal; and each separably tame field is separable-algebraically maximal. A separably tame field with a nontrivial valuation has a $p_0$-divisible value group and a perfect residue field [Kuh16, Theorem 3.10], as cited in the proof of Proposition 1.5 of [Elimination of ramification II].

**Definition 2.6.2 (henselian rational and henselian generated).** Let $(F/K, v)$ be a valued function field. It is *henselian rational* if there is a transcendence basis $T \subset F$ of $F/K$ such that $F$ lies in the henselization of $K(T)$ [Elimination of ramification II, Section 1]. Knaf and Kuhlmann call the same property *henselian generated*, and they call $(F/K, v)$ *inertially generated* if there is a transcendence basis $T$ such that $F$ lies in the absolute inertia field of $K(T)$ [KK09, Section 1].

This statement is not in Lean.

Volume 5, Section 4.5, uses the same definition. If $F \subseteq K(T)^h$, then each henselization of $F$ is a henselization of $K(T)$, as Kuhlmann says after the definition. For $T = \{y\}$ with $y \in F$ in our setting, the conditions $F \subseteq K_0(y)^h$ and $F.K \subseteq K(y)^h$ are the same. Indeed $K_0(y) \subseteq K(y) \subseteq K_0(y)^h$, because the henselian field $K_0(y)^h$ contains $K = K_0^h$. So $K(y)^h = K_0(y)^h$. Here $F.K$ is the compositum in the algebraic closure. The theorems of Kuhlmann are stated over a henselian base, so in the setting we apply them to $F.K$ over $K$.

**Remark 2.6.3 (three facts of the setting).** In the setting let $F/K_0$ be finitely generated, and let $q = p^e$ with $e \ge 1$.

1. The field $K$ is henselian, defectless and algebraically maximal, so it is separable-algebraically maximal. It has rank 1.
2. The extensions $F/K_0$ and $F.K/K$ are separable.
3. $[F : K_0F^q] = q$.

This statement is not in Lean.

*Proof.* Part 1 is Volume 5, Corollary 4.5.6. An immediate separable algebraic extension is an immediate algebraic extension, so $K$ is also separable-algebraically maximal. The group $\Gamma$ lies in $\mathbb{R}$, so $K$ has rank 1.

Part 2. The field $K_0^{1/p}$ is $K_0(u_1^{1/p}, \dots, u_m^{1/p})$, because $k$ is perfect. It has the degree $p^m$ over $K_0$. The field $F(u_1^{1/p}, \dots, u_m^{1/p})$ has the values $s(e/p)$ for $e \in \mathbb{Z}^m$. These values form a group that contains $\Gamma = \nu F$ with the index $p^m$, because $s$ is injective. So $[F(u_1^{1/p}, \dots, u_m^{1/p}) : F] \ge p^m$ by the fundamental inequality, and the degree is at most $p^m$. So $[F.K_0^{1/p} : F] = [K_0^{1/p} : K_0]$, and $F$ and $K_0^{1/p}$ are linearly disjoint over $K_0$. By the criterion of MacLane, $F/K_0$ is separable. For $K$, the extension $K/K_0$ is separable algebraic, so $K = K_0K^p = K^p(u_1, \dots, u_m)$ and $[K : K^p] \le p^m$. So $K^{1/p} = K(u_1^{1/p}, \dots, u_m^{1/p})$, and the same argument with the immediate extension $F.K$ of $K$ in place of $F$ shows that $F.K/K$ is separable.

Part 3. The field $F$ is finitely generated of transcendence degree $m + 1$ over the perfect field $k$, so $[F : F^p] = p^{m + 1}$ by Volume 1, Proposition 6.2.5. The map $z \mapsto z^p$ is an isomorphism of $F$ onto $F^p$, so $[F^{p^i} : F^{p^{i + 1}}] = p^{m + 1}$ for each $i$, and $[F : F^q] = q^{m + 1}$. The field $k$ is perfect, so $k \subseteq F^q$, and $u_i^q \in F^q$. Let $E_q = \{0, \dots, q - 1\}^m$. Then $K_0F^q = F^q(u_1, \dots, u_m) = \sum_{e \in E_q} u^eF^q$. We show that the $q^m$ monomials $u^e$, $e \in E_q$, are linearly independent over $F^q$. Let $c_e \in F$, not all 0. The field $F$ is immediate over $K_0$, so $\nu(c_e) = s(n_e)$ for some $n_e \in \mathbb{Z}^m$ if $c_e \ne 0$. Then $\nu(c_e^qu^e) = s(qn_e + e)$. For $e \ne e'$ in $E_q$ the vectors $qn_e + e$ and $qn_{e'} + e'$ are different, because $e - e' \notin q\mathbb{Z}^m$. The map $s$ is injective, so the nonzero terms $c_e^qu^e$ have different values. So their sum has the least of these values, and it is not 0. Thus $[K_0F^q : F^q] = q^m$, and $[F : K_0F^q] = q^{m + 1}/q^m = q$. $\square$

For $q = p$, part 3 is the first statement of Volume 5, Proposition 4.8.7, and the proof is the same.

### Why henselian rationality matters

Henselian rationality is the form of local uniformization along one valuation that a valuation theorist can work with. It gives local uniformization in one direction, and it is necessary in the other direction.

The first direction is Volume 9, Theorem 3.23.11. Let $F_1 \subseteq F$ be a subfield with $F/F_1$ finite and $F \subseteq F_1^h$. If $(F_1, \nu)$ has local uniformization, then $(F, \nu)$ has local uniformization. In the setting, take $F_1 = K_0(y)$. This field is a function field over $k$ of transcendence degree $m + 1$, and the valuation on it has transcendence defect one again. So henselian rationality reduces the problem for $F$ to the problem for the rational function field $K_0(y)$ with the same value group. Volume 5, Section 4.5, explains this step.

The second direction is a theorem of Knaf and Kuhlmann. Let $(F/K, P)$ be a valued function field with a place $P$, and let $\mathcal{O}_K$ be the valuation ring of the restriction to $K$. Knaf and Kuhlmann call $P$ *smoothly $\mathcal{O}_K$-uniformizable* if there is a model $X$ of $F$ over $\operatorname{Spec}\mathcal{O}_K$ that is smooth over $\operatorname{Spec}\mathcal{O}_K$ at the center of $P$ [KK09, Section 1]. If $P$ is trivial on $K$, then $\mathcal{O}_K = K$.

**Theorem 2.6.4 (Knaf-Kuhlmann [KK09, Theorem 1.6]).** Let $(F/K, P)$ be a valued function field such that $P$ is smoothly $\mathcal{O}_K$-uniformizable. Then $(F/K, P)$ is inertially generated. In particular $F/K$ and $FP/KP$ are separable. If in addition $FP = KP$, then $(F/K, P)$ is henselian generated.

This statement is not in Lean.

Over the perfect field $k$, a point of a variety is regular if and only if it is smooth. So in our setting, local uniformization of $\nu$ on $F/k$ gives a model of $F/k$ that is smooth at the center, and $F\nu = k$. By Theorem 2.6.4, $F$ then lies in $k(T)^h$ for a transcendence basis $T$ of $F/k$. This is a necessary condition for local uniformization. It is over $k$, and it does not give a transcendence basis that contains $u_1, \dots, u_m$. So it is a weaker statement than $F \subseteq K_0(y)^h$.

### What is proved

*Abhyankar valuations.* Knaf and Kuhlmann prove local uniformization of Abhyankar valuations [KK05, Theorem 1.1]. This is Theorem 2.3.3. Their proof uses this theorem on generation, which we need below. A valued function field has *no transcendence defect* if its transcendence defect is 0.

**Theorem 2.6.5 (Knaf-Kuhlmann [KK05, Theorem 3.4]).** Let $(F/K, P)$ be a valued function field without transcendence defect, such that $FP/KP$ is separable, $(K, P)$ is a defectless field and $v_PF/v_PK$ is torsion free. Then $(F/K, P)$ is inertially generated. More exactly, there is a transcendence basis $T = \{x_1, \dots, x_\rho, y_1, \dots, y_\tau\}$ such that $v_PF = v_PK \oplus \mathbb{Z}v_Px_1 \oplus \dots \oplus \mathbb{Z}v_Px_\rho$, the residues $y_1P, \dots, y_\tau P$ form a separating transcendence basis of $FP/KP$, and $F$ lies in the absolute inertia field of $K(T)$. The last property holds for each $T$ with the first two properties.

This statement is not in Lean.

If the residue field is algebraically closed, then the absolute inertia field of $K(T)$ is its henselization. So an Abhyankar valuation of $F/k$ with residue field $k$ is henselian generated. In the setting this applies to $K_0/k$ with $T = \{u_1, \dots, u_m\}$, where it is trivial. The proof uses the generalized stability theorem [KK05, Theorem 3.1], which is Volume 5, Theorem 4.5.4, in the form of [Kuh10, Theorem 1.1].

*Immediate function fields of transcendence degree one.* The main theorems of Kuhlmann are these. The paper is F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Below we call it [ER2], and the numbers are those of the arXiv version.

**Theorem 2.6.6 (Kuhlmann [ER2, Theorems 1.2 and 1.3]).** Let $(F/K, v)$ be an immediate function field of transcendence degree 1.

1. If $(K, v)$ is a tame field, then $(F/K, v)$ is henselian rational.
2. If $(K, v)$ is a separably tame field and $F/K$ is separable, then $(F/K, v)$ is henselian rational.

This statement is not in Lean.

For a transcendence degree at least 1 the two theorems say this: for each immediate extension $(N, v)$ of $(F, v)$ that is a tame field (a separably tame field, with $N/F$ separable, in the second case), there is a finite immediate extension $F_1$ of $F$ inside $N$ such that $F_1/K$ is henselian rational. Proposition 1.5 of [ER2] says that such fields $N$ exist. The same statement over a tame field is Theorem 5.10 of F.-V. Kuhlmann, The defect, in: Commutative algebra, Noetherian and non-Noetherian perspectives, Springer, New York, 2011, arXiv 1004.2135, which we call [Def] below. There it has the form: there is $x \in F$ with $F^h = K(x)^h$.

**Theorem 2.6.7 (Kuhlmann [ER2, Theorem 2.3]).** Let $(K, v)$ be a henselian field. If the valued function field $(F/K, v)$ is a separable subextension of $K^c/K$, then $F \subseteq K(T)^h$ for each separating transcendence basis $T$ of $F/K$. In particular $(F/K, v)$ is henselian rational.

This statement is not in Lean.

The proof is short: $F.K(T)^h$ is a separable algebraic subextension of $K^c/K(T)^h$, and a henselian field is separable-algebraically closed in its completion. Theorem 2.2 of [ER2] proves that every immediate function field over a field of residue characteristic 0, or over a finitely ramified field, is henselian rational. The proof uses the lemma of Ostrowski. In positive residue characteristic the generator must be chosen with care, as Kuhlmann writes after Theorem 5.10 of [Def].

**Theorem 2.6.8 (Kuhlmann [ER2, Theorem 1.4]).** Let $(K, v)$ be a separable-algebraically maximal field of rank 1, and let $(F/K, v)$ be a separable immediate function field of transcendence degree 1. Assume that there is no valuation preserving embedding of $F$ in $K^c$ over $K$. If $(F.L/L, v)$ is henselian rational for some tame extension $(L/K, v)$, then $(F/K, v)$ is henselian rational.

This statement is not in Lean.

Kuhlmann deduces Theorem 2.6.8 from Theorem 14.5 of Kuhlmann and Vlahu, The relative approximation degree, Math. Z. 276 (2014), whose hypothesis is "algebraically maximal" [ER2, Section 1]. Theorem 2.6.8 removes a tame extension of the base. It does not remove an extension that is not tame.

**Theorem 2.6.9 (Kuhlmann [ER2, Theorem 1.6]).** Let $(F/K, v)$ be a valued function field of transcendence degree 1 such that $vF/vK$ is a torsion group and $Fv/Kv$ is algebraic. Extend $v$ to the algebraic closure of $F$. Then there is a finite extension $L$ of $K$ such that $(F.L/L, v)$ is henselian rational.

This statement is not in Lean.

The proof [ER2, Section 6] passes to the algebraic closure $\tilde K$ of $K$. This field is tame, so Theorem 2.6.6 applies to $F.\tilde K$ over $\tilde K$. Then [ER2, Proposition 5.8] comes down to a finite subextension $L$ of $\tilde K/K$. The extension $F.L/L$ need not be immediate, and the paper gives no control on $L/K$.

*Local uniformization after an extension.* Knaf and Kuhlmann prove: for a place $P$ of a function field $F/K$ and a finite set $Z \subset \mathcal{O}_P$, there are a finite purely inseparable extension $\mathcal{K}/K$ and a finite separable extension $\mathcal{F}/F.\mathcal{K}$ such that the extension of $P$ to $\mathcal{F}$, with $Z$, is smoothly $\mathcal{K}$-uniformizable [KK09, Theorem 1.2]. If $K$ has characteristic $p$, one can choose $\mathcal{F}$ such that the residue field extension of $\mathcal{F}/F$ is finite and purely inseparable and the quotient of the value groups is a finite $p$-group [KK09, Corollary 1.3]. In our setting $K = k$ is perfect, so $\mathcal{K} = k$, the residue field of $\mathcal{F}$ is $k$, and $\mathcal{F}$ is a finite separable extension of $F$. Kuhlmann explains why the approach extends $F$ [Def, after Open problem (LU)]: it applies henselian rationality to subfunction fields of lower transcendence degree, these fields are too small to be tame fields, and so it enlarges them until they become separably tame.

*Local uniformization without an extension.* If $F$ lies in the completion of a subfield $F_0$ on which the valuation is Abhyankar, with $\nu F_0$ torsion free over the value group of the base and a separable residue field extension, then the valuation is strongly smoothly uniformizable [KK09, Theorem 1.5]. This is Theorem 3.23.2. In the setting, Proposition 3.35.3 uses it for the value group $\mathbb{Z}$. For $m = 1$ in the setting, the argument of the proof of Proposition 3.35.3, with $t = u_1$, shows that $F \subseteq K_0^c$, so $F.K \subseteq K^c$. By Remark 2.6.3 there is $x \in F$ such that $F/K_0(x)$ is separable, and then Theorem 2.6.7 gives $F.K \subseteq K(x)^h$, so $F \subseteq K_0(x)^h$. Volume 5, Lemma 4.7.1, gives the same fact in the language of Volume 5: $\Lambda = \infty$ for $m = 1$.

*Inseparable local uniformization.* Temkin proves local uniformization after a finite purely inseparable extension [Tem13, Theorem 1.3.2]. This is Theorem 2.3.4. Over our perfect field $k$ the extension $l/k$ of that theorem is trivial, so a finite purely inseparable extension $L$ of $F$ has a model whose center is a simple smooth point. By Theorem 2.6.4, $L$ is then henselian generated over $k$. Temkin proves the theorem by induction on the transcendence defect, with the Abhyankar valuations as the start [Tem13, Section 4.1]. The step for transcendence defect one is a result on curves. Theorem 3.2.3 of [Tem13] says: if $k_1$ is a deeply ramified analytic field and $K_1$ is a one-dimensional analytic $k_1$-field of type 4, then $K_1$ is the closure of $l(T)$ for a finite extension $l$ of $k_1$ and an element $T$. A field of type 4 is a transcendentally immediate one. This is an analytic form of henselian rationality. In characteristic $p$ a deeply ramified field is perfect, so this theorem does not apply to the completion of $K_0$. Theorem 3.2.6 of [Tem13] treats an equicharacteristic analytic field $k_1$ and a terminal point of a curve: after a finite purely inseparable extension $k'/k_1$, the neighborhoods of the points in the fiber become split discs. If a field $k_p \subset k_1^{1/p^\infty}$ is dense in the completed perfection, one can take $k' \subset k_p$. For $k_1 = K_0^c$ one can take $k_p = K_0^c(u_1^{1/p^\infty}, \dots, u_m^{1/p^\infty})$: for $z$ with $z^q \in K_0^c$ choose $a \in K_0$ near $z^q$, then $a^{1/q} \in k_p$ and $\nu(z - a^{1/q}) = \nu(z^q - a)/q$ is large. So $k'$ is generated by $q$-th roots of $u_1, \dots, u_m$ for some $q$. Theorem 3.3.1 of [Tem13] is the algebraic form of the step: for a field of height one and transcendence degree one with a transcendentally immediate valuation, there are a refining model, a purely inseparable extension $l$ of the base and separable extensions $m_i$ of $l$ such that the centers become smooth-equivalent to the closed points of $\operatorname{Spec}$ of the valuation rings of the $m_i$.

*Dimension at most 3.* Cossart and Piltant prove local uniformization for function fields of transcendence degree 3 (Theorem 2.1.5). The papers [CP08, CP09] need a field $k$ that is differentially finite over a perfect subfield, and [CP19] removes this hypothesis. In the setting this covers $m \le 2$. With Theorem 2.6.4 it gives $F \subseteq k(T)^h$ for a transcendence basis $T$ of $F/k$ when $m \le 2$. It does not give $F \subseteq K_0(y)^h$. Kuhlmann writes in the introduction of [ER2] that the purely inseparable steps of Cossart and Piltant "can be avoided in the present paper by using the fact that the function fields we consider are separably generated".

### The Artin-Schreier step of Kuhlmann

The proof of Theorem 2.6.6 reduces to the rank 1 case and then to Galois extensions of degree $p$ of $K(x)^h$, where $K(x)/K$ is immediate and transcendental. We read this step, because it shows where the hypothesis on the base is used. Let $(K, v)$ have characteristic $p$ and let $\wp(X) = X^p - X$. If $K$ has rank 1 and $K(x)/K$ is immediate, then $K[x]$ is dense in $K(x)^h$ [ER2, Lemma 4.1], which is Lemma 10.1 of Kuhlmann and Vlahu. So each Galois extension $E$ of degree $p$ of $K(x)^h$ is $K(x)^h(\vartheta)$ with $\vartheta^p - \vartheta = f(x)$ and $f \in K[X]$ [ER2, Section 4].

The set $v(x - K) = \{v(x - c) : c \in K\}$ has no largest element. The *approximation type of $x$ over $K$ is transcendental* if for each $h \in K[X]$ there is $\alpha \in v(x - K)$ such that the value $v(h(c))$ is the same for all $c \in K$ with $v(x - c) \ge \alpha$ [ER2, Section 4].

**Lemma 2.6.10 (the normal form, [ER2, Lemma 4.2]).** Let $K$ have characteristic $p$, let $K(x)/K$ be immediate and transcendental with residue characteristic $p$, and let the approximation type of $x$ over $K$ be transcendental. Then for each $f(x) \in K[x]$ there are a finite purely inseparable extension $K'/K$ and a polynomial $g(z) \in f(x) + \wp(K'(x)^h)$ with these properties.

1. $g(z) = a_nz^n + \dots + a_1z + a_0 \in K'[z]$, where $z = (x - c)/d$ with $c \in K$, $0 \ne d \in K$ and $v(z) = 0$.
2. For each $i > 0$, $a_i = 0$ or $v(a_i) < 0$, and $a_i = 0$ if $p$ divides $i$.
3. The values $v(a_i)$ of the nonzero $a_i$ with $i > 0$ are distinct.

If $(K, v)$ is perfect or separably tame, then one can take $K' = K$.

This statement is not in Lean.

The field $K'$ comes from the proof: the coefficients of $g$ contain the $p^\nu$-th roots of values of the Hasse derivatives $f_{jp^\nu}(c)$. For a separably tame $K$ the proof takes $K' = K$ by this fact: a separably tame field is dense in its perfect hull [Kuh16, Corollary 3.12]. So the coefficients can be moved into $K$ without a change of the conditions.

**Lemma 2.6.11 ([ER2, Lemma 4.6]).** Let $K(x)/K$ be immediate and transcendental, and let $K$ be separable-algebraically maximal. Then the approximation type of $x$ over $K$ is transcendental.

This statement is not in Lean.

**Lemma 2.6.12 ([ER2, Lemma 4.7]).** Let $K(z)/K$ be immediate with $v(z) = 0$, and let the approximation type of $z$ over $K$ be transcendental. Let $f(X) = a_nX^n + \dots + a_0 \in K[X]$, and assume that there is $i_0 \in \{1, \dots, n\}$ with $p \nmid i_0$ such that $a_{i_0}$ is the only coefficient of least value among $a_1, \dots, a_n$. Then $K(z)^h = K(f(z))^h$.

This statement is not in Lean.

Kuhlmann takes Lemma 2.6.12 from Theorem 9.1 and Corollary 7.7 of Kuhlmann and Vlahu, and he notes a direct proof of Ershov. The arXiv version prints the conclusion as "$K(z)^h = K(f(z)^h)$". We read it as $K(z)^h = K(f(z))^h$, which is the form that the next proof uses.

**Proposition 2.6.13 ([ER2, Proposition 4.8]).** Let $(K, v)$ be a separably tame field of characteristic $p$ and rank 1, let $K(x)/K$ be immediate and transcendental, and let $E$ be a Galois extension of degree $p$ of $K(x)^h$. Then there is $\vartheta \in E$ with $E = K(\vartheta)^h$.

This statement is not in Lean.

*Proof (from [ER2]).* By the density of $K[x]$ in $K(x)^h$ we can write $E = K(x)^h(\vartheta)$ with $\vartheta^p - \vartheta = f(x)$ and $f \in K[X]$. A separably tame field is separable-algebraically maximal [Kuh16, Theorem 3.10], so by Lemma 2.6.11 the approximation type of $x$ over $K$ is transcendental. By Lemma 2.6.10 with $K' = K$ we can change $\vartheta$ by an element of $K(x)^h$ and assume $\vartheta^p - \vartheta = g(z)$ with $g$ as in Lemma 2.6.10. By properties 2 and 3 of Lemma 2.6.10, the coefficient of least value among $a_1, \dots, a_n$ is unique and has an index prime to $p$. Since $g(z) = \vartheta^p - \vartheta \in K[\vartheta]$, we have $K(g(z))^h \subseteq K(\vartheta)^h$. By Lemma 2.6.12, $K(x)^h = K(z)^h = K(g(z))^h \subseteq K(\vartheta)^h$. So $E = K(x)^h(\vartheta) = K(x, \vartheta)^h = K(\vartheta)^h$. $\square$

The proof of Theorem 2.6.6 then goes as follows [ER2, Section 5]. A henselian field of characteristic $p$ with a divisible value group and an algebraically closed residue field has this property: each finite separable extension is a tower of Galois extensions of degree $p$ [ER2, Lemma 5.1]. With Proposition 2.6.13 at each step this gives the theorem over a separable-algebraically closed field of rank 1 [ER2, Proposition 5.2]. Over a separably tame field $K$ of rank 1, the extension $K^{\rm sep}/K$ is tame by the definition, so Theorem 2.6.8 comes down from $F.K^{\rm sep}$ to $F$ [ER2, Proposition 5.3].

So the proof uses the hypothesis on the base $K$ at three places.

1. Lemma 2.6.11 needs $K$ separable-algebraically maximal.
2. Lemma 2.6.10 with $K' = K$ needs $K$ perfect or separably tame. The proof uses that $K$ is dense in its perfect hull.
3. The reduction to the separable-algebraically closed case needs $K^{\rm sep}/K$ tame, so that Theorem 2.6.8 applies.

In the setting, place 1 holds by Remark 2.6.3. The next example shows that places 2 and 3 fail.

**Example 2.6.14 ($K = K_0^h$ is not separably tame).** In the setting let $m \ge 1$.

1. The field $K$ is not dense in its perfect hull. More exactly, $\nu(u_1^{1/p} - c) \le \nu(u_1)/p$ for each $c \in K$.
2. Let $\vartheta$ be a root of $X^p - X - u_1^{-1}$. Then $K(\vartheta)/K$ is separable of degree $p$, and it is not tame. So $K$ is not separably tame.
3. Let $L/K$ be a tame extension. Then $L$ is not separably tame.

For $p = 2$, $m = 2$, $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt 2$, the root $\vartheta$ of $X^2 - X - u_1^{-1}$ has the value $-1/2$, and $-1/2 \notin \mathbb{Z} + \mathbb{Z}\sqrt 2$.

This statement is not in Lean.

*Proof.* The value $\nu(u_1)/p = s(e_1/p)$, with $e_1$ the first unit vector, is not in $\Gamma = s(\mathbb{Z}^m)$, because $s$ is injective on $\mathbb{Q}^m$ and $e_1/p \notin \mathbb{Z}^m$.

Part 1. Let $c \in K$. Then $\nu(c) \in \Gamma$, so $\nu(c) \ne \nu(u_1^{1/p})$. Two elements with different values have a difference with the smaller value. So $\nu(u_1^{1/p} - c) = \min(\nu(u_1)/p, \nu(c)) \le \nu(u_1)/p$. Thus $u_1^{1/p}$ is not a limit of elements of $K$.

Part 2. The polynomial $X^p - X - u_1^{-1}$ has the derivative $-1$, so it is separable, and $[K(\vartheta) : K] \le p$. If $\nu(\vartheta) \ge 0$, then $\nu(\vartheta^p - \vartheta) \ge 0$, but $\nu(u_1^{-1}) = -\nu(u_1) < 0$. So $\nu(\vartheta) < 0$, then $p\nu(\vartheta) < \nu(\vartheta)$, and $\nu(\vartheta^p - \vartheta) = p\nu(\vartheta)$. So $\nu(\vartheta) = -\nu(u_1)/p \notin \Gamma$. The element $p\nu(\vartheta)$ lies in $\Gamma$, so the class of $\nu(\vartheta)$ in $\nu K(\vartheta)/\Gamma$ has order $p$, and $(\nu K(\vartheta) : \Gamma) \ge p$. With the fundamental inequality, $[K(\vartheta) : K] = (\nu K(\vartheta) : \Gamma) = p$. This index is divisible by $p$, so (TE1) fails.

Part 3. The field $L$ is henselian, because it is algebraic over the henselian field $K$. Assume that $\nu(u_1)/p \in \nu L$. Then $\nu(u_1)/p \in \nu E$ for a finite subextension $E/K$ of $L/K$, and its class in $\nu E/\Gamma$ has order $p$. So $p$ divides $(\nu E : \Gamma)$, which contradicts (TE1). So $\nu(u_1)/p \notin \nu L$. The computation of part 2 over $L$ shows that a root $\vartheta$ of $X^p - X - u_1^{-1}$ has $\nu(\vartheta) = -\nu(u_1)/p \notin \nu L$. So $L(\vartheta)/L$ is a separable extension of degree $p$ that is not tame. $\square$

So in the setting, Lemma 2.6.10 holds only with a finite purely inseparable extension $K'$ of $K$, and its proof gives no way to remove $K'$. The extension $K^{\rm sep}/K$ is not tame, and no tame extension of $K$ is separably tame, so Theorem 2.6.8 cannot bring the result of Theorem 2.6.6 down to $K$. This is the reason, as Volume 5, Section 4.5, says, why the theorems of Kuhlmann do not apply in the setting. Volume 5, Sections 4.5 to 4.8, works over $K_0$ and $K$ with normal forms of its own.

### Dependent and independent defect

Kuhlmann divides the Artin-Schreier defect extensions into two kinds [Kuh10b, Section 4.1]. Let $(L/K, v)$ be an Artin-Schreier defect extension of valued fields of characteristic $p$, with a generator $\vartheta$ and $a = \vartheta^p - \vartheta \in K$. The *distance* $\delta = \operatorname{dist}(\vartheta, K)$ is a cut that the set $v(\vartheta - K)$ defines [Kuh10b, Section 2.3]. It does not depend on the choice of the generator, and $\delta \le 0^-$ [Kuh10b, Section 4.1]. The extension is *dependent* if there is an immediate purely inseparable extension $K(\eta)/K$ of degree $p$ with $\eta \sim_K \vartheta$, where $\sim_K$ is the relation of [Kuh10b, Section 2.3]. Otherwise it is *independent*.

**Proposition 2.6.15 (Kuhlmann [Kuh10b, Proposition 4.2]).** The Artin-Schreier defect extension $(L/K, v)$ is independent if and only if its distance is idempotent: $\delta = p\delta$.

This statement is not in Lean.

Two consequences in [Kuh10b] are these. If $K$ has no proper immediate purely inseparable extension, then $K$ has no dependent Artin-Schreier defect extension [Kuh10b, Corollary 4.3]. If $K$ has an immediate purely inseparable extension $K(\eta)/K$ of degree $p$ with $\eta \notin K^c$, then $K$ has a dependent Artin-Schreier defect extension, given by $\vartheta^p - \vartheta = (\eta/b)^p$ for suitable $b \in K$ [Kuh10b, Proposition 4.4]. Kuhlmann and Rzepka give a definition for each Galois defect extension $\mathcal{E}$ of degree $p$, through the set $\Sigma_{\mathcal{E}}$ of the values $v((\sigma f - f)/f)$, $f \in L^\times$, for $\sigma \ne 1$ in the Galois group [KR23, Introduction]. The extension has independent defect if $\Sigma_{\mathcal{E}} = \{\alpha \in vK : \alpha > H_{\mathcal{E}}\}$ for a proper convex subgroup $H_{\mathcal{E}}$ such that $vK/H_{\mathcal{E}}$ has no smallest positive element. In rank 1 this says that $\Sigma_{\mathcal{E}}$ is the set of all positive elements of $vK$. They note that a dependent defect needs a purely inseparable defect extension outside the completion, so a field that is dense in its perfect hull has only independent defect. They also note that the work of Temkin and of Kuhlmann indicates that dependent defect is the harder kind for local uniformization [KR23, Introduction]. A subgroup $H$ of an ordered group $G$ is *strongly convex* if it is a proper convex subgroup and $G/H$ has no smallest positive element [CKR25, Section 1].

**Theorem 2.6.16 (Cutkosky-Kuhlmann-Rzepka [CKR25, Theorem 1.7]).** Let $\mathcal{E} = (L/K, v)$ be an Artin-Schreier defect extension generated by $\vartheta$ with $\vartheta^p - \vartheta = a \in K$. Then $v(\vartheta - c) < 0$ and $v(a - \wp(c)) = pv(\vartheta - c)$ for each $c \in K$, so $v(a - \wp(K)) = pv(\vartheta - K)$. The following are equivalent.

1. (a) $\mathcal{E}$ has independent defect.
2. (b) $v(\vartheta - K) = -\{\alpha \in vK : \alpha > H\}$ for a strongly convex subgroup $H$ of $vK$.
3. (c) $v(a - \wp(K)) = -\{\alpha \in pvK : \alpha > H\}$ for a strongly convex subgroup $H$ of $vK$.
4. (d) There is a strongly convex subgroup $H$ of $vK$ such that for each $b \in K$ with $v(b) > H$ there is $c \in K$ with $v(a - \wp(c)) \ge -v(b)$.

If $vK$ is $p$-divisible, they are also equivalent to (e) $pv(\vartheta - K) = v(\vartheta - K)$ and to (f) $v(a - \wp(K)) = v(\vartheta - K)$. If $(K, v)$ has rank 1, then (d) is equivalent to (g): for each $b \in \mathcal{O}_K$ there is $c \in K$ with $v(a - \wp(c)) \ge -v(b)$.

This statement is not in Lean.

Cutkosky, Kuhlmann and Rzepka also prove that a Galois defect extension of degree $p$ has independent defect if and only if the module of Kähler differentials $\Omega_{\mathcal{O}_L/\mathcal{O}_K}$ is 0 [CKR25, Theorem 1.4], and that each Galois defect extension of prime degree of a deeply ramified field has independent defect [CKR25, Theorem 1.3].

**Remark 2.6.17 (rank one with the value group $\mathbb{Z}^m$).** In the setting let $x \in F$ be transcendental over $K$ and $E = K(x)^h$. Then $E$ has rank 1, the value group $\Gamma \cong \mathbb{Z}^m$ and the residue field $k$.

1. If $m = 1$, then $E$ has no Artin-Schreier defect extension.
2. If $m \ge 2$, an Artin-Schreier defect extension $E(\vartheta)/E$ has independent defect if and only if $\nu(\vartheta - E) = \Gamma^{<0}$, the set of the negative elements of $\Gamma$. Since $\Gamma$ is not $p$-divisible, the tests (e) and (f) of Theorem 2.6.16 are not available, and one must use (b), (c), (d) or (g).

This statement is not in Lean.

*Proof.* The extension $E/K$ is immediate, so $E$ has the value group $\Gamma \subset \mathbb{R}$ and the residue field $k$. Let $E(\vartheta)/E$ be an Artin-Schreier defect extension. It is immediate and not trivial, so the set $\nu(\vartheta - E)$ has no largest element [Kuh10b, Section 4.1]. By Theorem 2.6.16 it consists of negative elements of $\Gamma$. Part 1. For $m = 1$ the group $\Gamma = \mathbb{Z}\nu(u_1)$ is discrete, and each nonempty set of negative elements of $\Gamma$ has a largest element. This is a contradiction. Part 2. The convex subgroups of $\Gamma \subset \mathbb{R}$ are $\{0\}$ and $\Gamma$. For $m \ge 2$ the group $\Gamma$ is dense in $\mathbb{R}$, so it has no smallest positive element, and $\{0\}$ is the only strongly convex subgroup. So (b) of Theorem 2.6.16 says $\nu(\vartheta - E) = -\{\alpha \in \Gamma : \alpha > 0\} = \Gamma^{<0}$. $\square$

In the language of Proposition 2.6.15, part 2 says that the defect is independent if and only if the distance is the cut $0^-$. Proposition 3.23.20 and Example 3.23.21 give Artin-Schreier defect extensions of both kinds over fields $k(x_1, x_2, w)$ with the value group $\mathbb{Z} + \mathbb{Z}\sqrt 2$. The literature that we read does not describe which kinds occur in the steps that a proof of henselian rationality in the setting must treat. Volume 5, Theorem 4.6.6, decides when $K(f^{1/p})/K$ has a defect, and Volume 5, Section 4.6, lists the classification of [Kuh10b] as a part that it does not prove.

### The open descent

We put together what the cited theorems give in the setting. Let $F$ be finitely generated over $K_0$, and apply the theorems to $F.K$ over $K$. By Remark 2.6.3, $K$ is separable-algebraically maximal of rank 1 and $F.K/K$ is separable, immediate and of transcendence degree 1.

1. If $F.K$ embeds in $K^c$ over $K$, then $F.K/K$ is henselian rational by Theorem 2.6.7, and $\nu$ has local uniformization by Theorem 3.23.2.
2. Otherwise, Theorem 2.6.9 gives a finite extension $L/K$ such that $F.L/L$ is henselian rational, and Theorem 2.6.8 removes $L$ if $L/K$ is tame.
3. The extension $L$ of Theorem 2.6.9 is in general not tame, and by Example 2.6.14 no tame extension of $K$ is a base for Theorem 2.6.6. The part of $L/K$ that the cited theorems do not remove is wild: it is made of steps of degree $p$, which are Artin-Schreier extensions or purely inseparable extensions.

The purely inseparable steps can be moved from the base to the function field by the Frobenius map. Temkin uses the same map in [Tem13, Remark 1.3.5 (i)].

**Remark 2.6.18 (the Frobenius computation).** In the setting let $F/K_0$ be finitely generated, let $q = p^e$ with $e \ge 1$, and let $y \in F.K_0^{1/q}$ with $F.K_0^{1/q} \subseteq K_0^{1/q}(y)^h$. Let $w = y^q$. Then $w \in K_0F^q$ and $K_0F^q \subseteq K_0(w)^h$. The field $F$ is purely inseparable of degree $q$ over $K_0F^q$.

This statement is not in Lean.

*Proof.* Let $\Omega$ be the algebraic closure of $F$ with the extension of $\nu$, and let $\varphi(z) = z^q$. The field $\Omega$ is perfect, so $\varphi$ is an automorphism of $\Omega$. It satisfies $\nu(\varphi(z)) = q\nu(z)$, so it maps the valuation ring of $\Omega$ onto itself. So $\varphi$ maps the henselization of each subfield $E$ of $\Omega$ onto the henselization of $\varphi(E)$, because the henselization is defined by the valuation ring alone. The field $k$ is perfect, so $\varphi(K_0^{1/q}) = k(u_1, \dots, u_m) = K_0$, and $\varphi(F.K_0^{1/q}) = F^q.K_0 = K_0F^q$. So $w = \varphi(y) \in K_0F^q$, and $K_0F^q = \varphi(F.K_0^{1/q}) \subseteq \varphi(K_0^{1/q}(y)^h) = K_0(w)^h$. Each $z \in F$ has $z^q \in K_0F^q$, and $[F : K_0F^q] = q$ by Remark 2.6.3. $\square$

So a henselian rational $F.K_0^{1/q}$ over $K_0^{1/q}$ gives a henselian rational subfield $K_0F^q$ of $F$, with the generator $w \in K_0F^q$, and $F$ is purely inseparable of degree $q$ over it. To come back to $F$ one must descend through this purely inseparable extension. For $q = p$ and $K_0F^p = K_0(w)$, Volume 5, Theorem 4.8.6, does this step, and Proposition 4.8.7 says that these are exactly the fields to which it applies. In the general case $K_0F^q$ is only a finite extension of $K_0(w)$ inside $K_0(w)^h$, and this case is not in the cited literature or in the book.

Temkin describes the same descent for local uniformization [Tem13, Remark 1.3.5]. Assume that $[k : k^p]$ is finite, and let $L/E$ be the purely inseparable extension of his Theorem 1.3.2 for a function field $E$. Then there is a tower $E = E_r \supset \dots \supset E_0 = L^{p^n}$ in which each $E_i = E_{i - 1}(a_i^{1/p})$ is purely inseparable of degree $p$ over $E_{i - 1}$. (Temkin writes $K_i$ for $E_i$.) The field $E_0$ has a regular model by the Frobenius isomorphism. Temkin writes: "If we know how to uniformize valuations on $\alpha_p$-torsors over regular schemes, then we can uniformize" the valuation ring of $K_1$, and step by step the original one. He concludes that his theorem "implies that local uniformization would follow from local uniformization of hypersurfaces in $\mathbf{A}^{d+1}$ given by equations of the form $t^p = f(x_1, \dots, x_d)$", and that "The latter case is often called the inseparable case" [Tem13, Remark 1.3.5 (ii) and (iii)]. Part (iv) of the remark notes that Cossart and Piltant treat the equations $t^p + g^{p - 1}t + f = 0$, with the Artin-Schreier case $g \ne 0$ and the inseparable case $g = 0$. Temkin does not solve the descent. The abstract of [Tem13] says: "It is still an open problem if local uniformization exists in positive characteristic and dimension larger than three."

Kuhlmann lists two open problems in [Def, Section 5]. We quote them.

**Problem 2.6.19 (Kuhlmann, Open problem (HR) of [Def]).** "Improve Theorem 5.10 by finding versions that work with weaker assumptions. For instance, can the assumption ``tame'' be replaced by ``henselian and perfect'' or just ``perfect'', or can it even be dropped altogether? Then, even with a weaker assumption on $(K,v)$, can the assumption ``immediate'' be replaced by ``$vF/vK$ is a torsion group and $Fv=Kv$''?"

Status: open.

This statement is not in Lean.

Theorem 5.10 of [Def] is the case of a tame field in Theorem 2.6.6; the source has a reference to its label there. The base $K = K_0^h$ of the setting is henselian and not perfect, so it lies in the case "dropped altogether".

**Problem 2.6.20 (Kuhlmann, Open problem (LU) of [Def]).** "Prove (or disprove) local uniformization without extension of the function field."

Status: open in positive characteristic for function fields of transcendence degree at least 4. For transcendence degree at most 3 it is Theorem 2.1.5.

This statement is not in Lean.

Kuhlmann also asks if the separable and the purely inseparable alterations of Theorem 5.11 and Theorem 5.12 of [Def] can be put together to remove the alteration. He notes that a purely inseparable defect extension of degree $p$ that does not lie in the completion can be turned into an Artin-Schreier defect extension [Def, Example 3.17 and the text after Theorem 5.12], so the same defect can appear on both sides. In the setting the descent of Remark 2.6.18 is the following question. We state it for the setting. It is a special case of the base $K$ in Problem 2.6.19.

**Problem 2.6.21 (the purely inseparable descent).** In the setting let $m \ge 2$, let $F/K_0$ be finitely generated, and let $q = p^e$. Assume that $F.K_0^{1/q} \subseteq K_0^{1/q}(y)^h$ for some $y \in F.K_0^{1/q}$. Is there $y' \in F$ with $F \subseteq K_0(y')^h$?

Status: open. The question in this form is not stated in the cited literature. For $q = p$ and $K_0F^p$ a rational function field over $K_0$ the answer is yes by Volume 5, Theorem 4.8.6, with Proposition 4.8.7 and Remark 2.6.18.

This statement is not in Lean.

A positive answer to Problem 2.6.21 would not prove Conjecture 3.35.7 (a-H). The cited theorems do not give a $q$ with $F.K_0^{1/q}$ henselian rational over $K_0^{1/q}$, and the Artin-Schreier steps of item 3 above remain. The next part shows that a descent of this kind can fail over another base.

### The counterexample of Kuhlmann

The paper is F.-V. Kuhlmann, Elementary properties of power series fields over finite fields, J. Symbolic Logic 66 (2001), 771-791, which we call [EP] below. We read a preprint version dated 28 March 2001, and we give its numbers. Kuhlmann defines in [EP, Section 5]: a valued function field $(F/L, v)$ of transcendence degree 1 is henselian rational if there is $x \in F^h$ with $F^h = L(x)^h$.

**Theorem 2.6.22 (Kuhlmann [EP, Theorems 3 and 23, Proposition 28 and Theorem 29]).** Let $K$ be $\mathbb{F}_p(t)^h$ or $\mathbb{F}_p((t))$, with the $t$-adic valuation $v_t$. There are a field $L \supseteq K$ and valuations $w$ and $v = w \circ v_t$ of $L$ with these properties.

1. $L/K$ is regular of transcendence degree 1. The field $(L, w)$ is henselian and defectless, $wL = \mathbb{Q}$, and the residue field of $w$ is $K$.
2. The field $(L, v)$ is henselian and defectless, its value group is a $\mathbb{Z}$-group with the smallest positive element $v(t)$, it has rank 2, and $Lv = \mathbb{F}_p$.
3. The elements $1, t, \dots, t^{p - 1}$ form a basis of $L$ over $L^p$.
4. There are $x \in L$ and a function field $F = L(x_0, x_1)$ over $L$, with $x_1$ transcendental over $L$ and $x_0^p - x_0 = x - tx_1^p$, such that $F/L$ is regular of transcendence degree 1, $w$ and $v$ have immediate extensions to $F$, and $L$ is not existentially closed in $F$ in the language of rings.
5. The valued function fields $(F/L, w)$ and $(F/L, v)$ are not henselian rational.

This statement is not in Lean.

The proof of part 5 [EP, Theorem 29] is this. Assume $F^h = L(x)^h$. The field $(L, v)$ is henselian and defectless, so it is algebraically maximal. The element $x$ is not in $L$, so it is a limit of a pseudo Cauchy sequence in $L$ without a limit in $L$ [Kap42, Theorem 1], and this sequence is of transcendental type because $L$ is algebraically maximal [Kap42, Theorem 3]. By Lemma 26 of [EP], $L$ is then existentially closed in $F$. This contradicts part 4. Kuhlmann notes that "the only known method for showing that a function field is not henselian rational is the model theoretic method" [EP, Section 5].

**Example 2.6.23 (the shape of the counterexample).** In Theorem 2.6.22 let $s = t^{1/p}$.

1. $s \notin L$, and $F(s) = L(s)(y)$ with $y = x_0 + sx_1$. So $F$ becomes a rational function field after the purely inseparable extension $L(s)/L$ of degree $p$ of the base.
2. $x_0$ is transcendental over $L$, $x_1^p = t^{-1}(x + x_0 - x_0^p) \in L(x_0)$, and $[F : L(x_0)] = p$. So $F$ is purely inseparable of degree $p$ over the rational function field $L(x_0)$.

This statement is not in Lean.

*Proof.* Part 1. By part 3 of Theorem 2.6.22, $t \notin L^p$, so $s \notin L$, and $[L(s) : L] = p$. We have $y^p = x_0^p + tx_1^p = x_0 + x$ by the equation of $x_0$. So $x_0 = y^p - x \in L(y)$, since $x \in L$. Then $x_1 = (y - x_0)/s \in L(s)(y)$. So $F(s) = L(s)(x_0, x_1) \subseteq L(s)(y)$, and $y \in F(s)$ gives equality. Part 2. If $x_0$ were algebraic over $L$, then $x_1$ would be algebraic over $L$, because $x_1^p \in L(x_0)$. But $F/L$ has transcendence degree 1. So $x_0$ is transcendental. The formula for $x_1^p$ is the equation of $x_0$ solved for $x_1^p$. So $[F : L(x_0)]$ is 1 or $p$. If it were 1, then $F = L(x_0)$ would be henselian rational with $T = \{x_0\}$, which contradicts part 5 of Theorem 2.6.22. So the degree is $p$. $\square$

Kuhlmann notes both parts in [EP, after Theorem 29], the first in the form $F(t^{1/p}) = L(t^{1/p})(x_0 + t^{1/p}x_1)$. He also shows there that a separable extension $L' = L(a)$ of degree $p$, with $t = a^p - da$ for some $d \in L$ of large value, makes $(F.L')^h$ henselian rational: with $b \in L'(x_1)^h$ such that $b^p - b = -dax_1^p$ and $z = x_0 + ax_1 + b$ one gets $z^p - z = x - ax_1$ and $L'(x_0, x_1)^h = L'(z)^h$. So both kinds of base extension remove the obstruction, and neither descends to $L$.

The example differs from the setting in the base. The base $(L, w)$ has rank 1 and the $p$-divisible value group $\mathbb{Q}$, but its residue field $K$ is not perfect. The base $(L, v)$ has the perfect residue field $\mathbb{F}_p$, but it has rank 2. The base $K = K_0^h$ of the setting has rank 1, the value group $\mathbb{Z}^m$, which is not $p$-divisible, and the algebraically closed residue field $k$. Part 2 of Example 2.6.23 has the shape of Volume 5, Theorem 4.8.6: an immediate field that is purely inseparable of degree $p$ over a rational function field. Over $K_0$ that theorem gives henselian rationality, and over $L$ it fails. So the shape alone does not decide the question, and a proof of Problem 2.6.21 must use properties of the base $K_0$. The proof of Theorem 2.6.22 gives a necessary condition that holds over each algebraically maximal base.

**Proposition 2.6.24 (Kuhlmann, [EP, Lemma 26 and the proof of Theorem 29]).** Let $(L, v)$ be a henselian and algebraically maximal field, and let $(F/L, v)$ be an immediate function field of transcendence degree 1. If $(F/L, v)$ is henselian rational, then $(L, v)$ is existentially closed in $(F, v)$, in the language of valued fields.

This statement is not in Lean.

*Proof.* Let $F \subseteq L(x)^h$ with $x \in F$ transcendental over $L$. The extension $L(x)/L$ is immediate and $x \notin L$, so $x$ is a limit of a pseudo Cauchy sequence in $L$ without a limit in $L$ [Kap42, Theorem 1]. Since $L$ is algebraically maximal, this sequence is of transcendental type [Kap42, Theorem 3]. Lemma 26 of [EP] says: if $(L, v)$ is henselian and $L(x)/L$ is immediate, with $x$ a limit of a pseudo Cauchy sequence of transcendental type in $L$, then $(L, v)$ is existentially closed in $(L(x), v)^h$. An existential sentence with parameters in $L$ that holds in $F$ holds in $L(x)^h \supseteq F$, so it holds in $L$. $\square$

Kuhlmann states the argument inside the proof of Theorem 29 of [EP]. We state it alone. In the setting, $K = K_0^h$ is henselian and algebraically maximal (Remark 2.6.3). So if $F.K/K$ is henselian rational, then $K$ is existentially closed in $F.K$. We know no reference that decides whether $K$ is existentially closed in each immediate function field of transcendence degree 1 over it.

### What is known and what is open

The list is for the setting: $k$ algebraically closed of characteristic $p$, $\nu$ of rank 1 with transcendence defect one, $d = 0$, $\Gamma \cong \mathbb{Z}^m$, $K_0 = k(u_1, \dots, u_m)$, $K = K_0^h$ and $F/K_0$ immediate of transcendence degree one.

- Known: local uniformization of the Abhyankar base $K_0$ (Theorem 2.3.3, [KK05, Theorem 1.1]).
- Known: henselian rationality over tame and separably tame bases (Theorem 2.6.6, [ER2, Theorems 1.2 and 1.3]).
- Known: henselian rationality of $F.K$ over $K$ if $F.K$ lies in $K^c$ (Theorem 2.6.7), and local uniformization in that case (Theorem 3.23.2).
- Known: henselian rationality after a finite extension of the base (Theorem 2.6.9), with no control on the extension.
- Known: descent through a tame extension of the base when $F.K$ does not embed in $K^c$ (Theorem 2.6.8).
- Known: local uniformization after a finite separable extension of $F$ (KK09, Theorem 1.2 and Corollary 1.3) and after a finite purely inseparable extension of $F$ (Theorem 2.3.4, [Tem13, Theorem 1.3.2]).
- Known: local uniformization implies $F \subseteq k(T)^h$ for a transcendence basis $T$ of $F/k$ (Theorem 2.6.4, [KK09, Theorem 1.6]).
- Known: the case $m = 1$, where $F \subseteq K_0(x)^h$ (Proposition 3.35.3 with Theorem 2.6.7, and Volume 5, Lemma 4.7.1).
- Known: local uniformization for $m \le 2$, that is, transcendence degree at most 3 (Theorem 2.1.5, [CP08, CP09, CP19]).
- Known in the book: the purely inseparable step $z^p = g(x^p) + Gx + b$ (Volume 5, Theorem 4.5.16), the Artin-Schreier step for the class $\mathcal{A}$ (Volume 5, Theorem 4.7.17), the purely inseparable step of degree $p$ over $K_0(x)$ (Volume 5, Theorem 4.8.6, with Proposition 4.8.7 and Corollary 4.8.8). These are results of this project, with new proofs that are not yet in a journal.
- Known: the classification of Artin-Schreier defect into dependent and independent defect, and its tests (Proposition 2.6.15, Theorem 2.6.16); in rank 1 with $\Gamma = \mathbb{Z}^m$, $m \ge 2$, independence means distance $0^-$ (Remark 2.6.17).
- Known: over a henselian defectless base, an immediate function field of transcendence degree 1 need not be henselian rational (Theorem 2.6.22), and over an algebraically maximal base henselian rationality implies existential closedness (Proposition 2.6.24).
- Open: henselian rationality of $F$ over $K_0$ (or of $F.K$ over $K$) for $m \ge 2$ without an extension of the base. It is not in the cited literature. It is Conjecture 3.35.7 (a-H) and a case of Problem 2.6.19.
- Open: the purely inseparable descent of Problem 2.6.21, except the case of Volume 5, Theorem 4.8.6.
- Open: Volume 5, Question 4.7.25, with Example 4.7.24, and the mixed step of the list in Volume 5, Section 4.7.
- Open: local uniformization in positive characteristic for function fields of transcendence degree at least 4 (Conjecture 2.3.1, Problem 2.6.20). So $\mathrm{Res}(p, 4)$ stays open.

### What this section does not prove

This section proves no new theorem. It does not prove henselian rationality in the setting for $m \ge 2$, and it does not prove local uniformization or resolution of singularities in positive characteristic and dimension 4 or more. It does not solve the purely inseparable descent of Problem 2.6.21 and it does not treat the Artin-Schreier steps of the base extension. It does not decide which kinds of defect occur in the setting, and it does not decide whether $K$ is existentially closed in its immediate function fields. The proofs that it gives are proofs of elementary facts in the setting (Remark 2.6.3, Example 2.6.14, Remark 2.6.17, Remark 2.6.18, Example 2.6.23) or short proofs that follow the source (Proposition 2.6.13, Proposition 2.6.24).

### Status

This section is a survey. Theorems 2.6.4 to 2.6.9, 2.6.16 and 2.6.22, Lemmas 2.6.10 to 2.6.12 and Propositions 2.6.13, 2.6.15 and 2.6.24 are cited, and their numbers were checked against the arXiv versions of the papers and against the author's copy of [EP]. Definitions 2.6.1 and 2.6.2 are the definitions of the sources. Remarks 2.6.3, 2.6.17 and 2.6.18 and Examples 2.6.14 and 2.6.23 are elementary computations. Problems 2.6.19 and 2.6.20 are quoted from [Def], and Problem 2.6.21 is a form of the descent for the setting. All three are open. None of the statements of this section is in Lean, and the map has no nodes for them. An outside expert has not yet read the section.

### Notes and references

The main source is F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508 [ER2], with the numbers of the arXiv version of 25 January 2019. The survey F.-V. Kuhlmann, The defect, in: Commutative algebra, Noetherian and non-Noetherian perspectives, Springer, New York, 2011, arXiv 1004.2135 [Def], contains Theorem 5.10 and the open problems (HR) and (LU); its Example 2.8 says that for an immediate $F$ that does not lie in $K(x)^h$ "we do not know what to do". The counterexample is F.-V. Kuhlmann, Elementary properties of power series fields over finite fields, J. Symbolic Logic 66 (2001), 771-791 [EP]. The results of Kuhlmann and Vlahu that [ER2] uses are in F.-V. Kuhlmann and I. Vlahu, The relative approximation degree, Math. Z. 276 (2014), 203-235. Local uniformization of Abhyankar valuations and the generation theorem are Knaf and Kuhlmann [KK05], and local uniformization in a finite extension and Theorem 1.6 are [KK09], arXiv math/0702856. The generalized stability theorem is [Kuh10, Theorem 1.1]. Tame and separably tame fields are in [Kuh16], arXiv 1304.0194; we use its Theorem 3.10 and Corollary 3.12 as [ER2] cites them. Inseparable local uniformization is Temkin [Tem13], arXiv 0804.1554, with the numbers of that version. The classification of Artin-Schreier defect extensions is [Kuh10b], arXiv 1003.5639. The definition of independent defect through ramification is Kuhlmann and Rzepka [KR23], arXiv 1811.04396, and the tests of Theorem 2.6.16 are Cutkosky, Kuhlmann and Rzepka [CKR25], arXiv 2305.10022, with the numbers of the arXiv version. Pseudo Cauchy sequences are Kaplansky [Kap42], and the facts on henselizations and completions are in [Kuh-book]. Local uniformization in dimension 3 is [CP08, CP09, CP19]. The setting is Volume 5, Section 4.5, and Volume 9, Section 3.35; Volume 5, Sections 4.6 to 4.8, gives the results of the project on the purely inseparable and Artin-Schreier steps over $K_0$. See also arXiv 2512.06386, arXiv 2609.03451, arXiv 2302.07710 and arXiv 1003.5685.
