---
title: Fields that are not algebraically closed
nodes: [SG0000001J]
sources: [Tem13, CP19, Stacks, EGA4, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Fields that are not algebraically closed

Target T8 is stated over each field $k$ of characteristic $p$ (Conjecture 12.1.1). Over an algebraically closed field, Proposition 12.1.7 gives a route from $\mathrm{Fund}_4$ to Target T8 for one variety. Over the other fields the chapter has no such route (Remark 12.1.15). The Lean plan tamnd/singularity-lean#686 names the missing step the kernel K5: Target T8 for one variety over $k$, from Target T8 over an algebraic closure $\bar k$. This section studies K5.

K5 is open. This section proves three things about it. First, the hypothesis of Target T8 ascends from $k$ to each separable algebraic extension of $k$ (Theorem 12.13.6 and Corollary 12.13.7). Second, a regular modification over $\bar k$ comes from a finite extension of $k$ (Lemma 12.13.8). Third, K5 follows from two open statements: Galois descent of a regular modification, and K5 for a separably closed field (Theorem 12.13.14). Over a perfect field the second statement is empty. So over a perfect field K5 is a problem of Galois descent alone.

We also give a model that is defined over $k$ and that dominates all the conjugates of a regular blowup (Proposition 12.13.9). Example 12.13.10, in dimension 4, shows that this model can be singular. Example 12.13.11, in dimension 3, shows a case where it is regular, while the two regular blowups below it do not descend to $k$. Remark 12.13.12 treats the imperfect fields and the inseparable form of Temkin.

### Conventions

Let $p$ be a prime and let $k$ be a field of characteristic $p$. A *variety* over $k$ is an integral separated scheme of finite type over $k$. For a variety $X$ we write $K = k(X)$ for its function field. A *valuation* of $K/k$ is a valuation ring $\mathcal{O}_\nu$ of $K$ that contains $k$. We write $\operatorname{ZR}_X$ for the set of the valuations of $K/k$ with a center on $X$. We fix an algebraic closure $\bar k$ of $k$, and we write $k^s \subseteq \bar k$ for the separable closure of $k$ in $\bar k$. For an algebraic extension $k'/k$ we write $X_{k'} = X \times_k \operatorname{Spec} k'$.

A *regular modification* of $X$ is a proper birational morphism $X' \to X$ with $X'$ regular, and $\mathcal{R}(k)$ is the class of the varieties over $k$ with a regular modification (Definition 12.10.1). By Remark 12.4.2 we may take $X'$ integral. *Local uniformization* is the plain form of Definition 12.1.3, part 1. By Lemma 12.1.4, part 3, it is equivalent to the affine form, and we use the affine form in the proofs. Both forms depend on the base field, because they refer to the models of $K/k$. We say that $\nu$ has local uniformization *over $k$* when we want to name the base field.

### The statement

**Definition 12.13.1 (the hypothesis and the statement over a field).** Let $k$ be a field of characteristic $p$.

1. For a variety $X$ over $k$, $\mathrm{H}_k(X)$ is the statement: each $\nu \in \operatorname{ZR}_X$ has local uniformization over $k$. This is the hypothesis of Target T8 for $X$.
2. $\mathrm{T8}(k)$ is the statement: each variety $X$ of dimension 4 over $k$ with $\mathrm{H}_k(X)$ lies in $\mathcal{R}(k)$. This is Target T8 (Conjecture 12.1.1) for all the varieties of dimension 4 over $k$.

Lean: this statement is not in Lean in this form. The statement `Singularity.T8Statements.PatchFour` of Conjecture 12.1.1 is Target T8 for the models of Zariski.

**Conjecture 12.13.2 (the kernel K5).** Let $p$ be a prime, and let $k$ be a field of characteristic $p$ with an algebraic closure $\bar k$. If $\mathrm{T8}(\bar k)$ holds, then $\mathrm{T8}(k)$ holds.

Lean: this statement is not in Lean. The plan tamnd/singularity-lean#686 calls it the kernel K5, and it has no Lean name on `main`.

Status: open as a descent statement, as far as we know. For an algebraically closed field $k$ there is nothing to prove. For the other fields of characteristic $p$ we know no proof that passes through $\bar k$. In dimension at most 3 the analogue of K5 holds, because each variety of dimension at most 3 has a resolution (Theorem 2.1.4, [CP19]). The conclusion $\mathrm{T8}(k)$ also follows from the kernels K1 and K2 stated over $k$ itself, with no use of $\bar k$ (Corollary 12.13.18). So on the route of Sections 12.1 and 12.7, K5 is not needed, provided that the kernels are proved over all fields.

K4 does not give K5. The premise of K4 (Conjecture 12.1.11) is local uniformization for all function fields over all fields of characteristic $p$. The hypothesis $\mathrm{H}_k(X)$ gives local uniformization only for the valuations in $\operatorname{ZR}_X$ (Remark 12.1.15). The next remark explains why the case of $\bar k$ does not give the case of $k$ directly.

**Remark 12.13.3 (why the case of $\bar k$ does not transfer).** Let $X$ be a variety of dimension 4 over $k$ with $\mathrm{H}_k(X)$. The direct route has three steps. Pass to $X_{\bar k}$, apply $\mathrm{T8}(\bar k)$ to it, and descend the regular modification to $X$. Each step has a problem.

1. *$X_{\bar k}$ need not be a variety.* Let $\alpha \in K \setminus k$ be algebraic over $k$. If $k(\alpha)$ contains an element of $K \setminus k$ that is separable over $k$, we may take $\alpha$ separable. Otherwise $k(\alpha)/k$ is purely inseparable, and $\alpha^{p^e} \in k$ for some $e \ge 1$. If $\alpha$ is separable over $k$, then $K \otimes_k \bar k$ is not irreducible [Stacks, Tag 0G33]. If $\alpha^{p^e} \in k$, choose $\beta \in \bar k$ with $\beta^{p^e} = \alpha^{p^e}$. Then $\alpha \otimes 1 - 1 \otimes \beta$ is a nonzero nilpotent of $K \otimes_k \bar k$. In both cases $X_{\bar k}$ is not integral. If $k$ is algebraically closed in $K$ and $K/k$ is not separable, then $K \otimes_k \bar k$ is still not reduced [Stacks, Tag 030W]. Even when $X_{\bar k}$ is a variety, it need not be normal. Example 12.10.8 gives a regular curve $C$ over $\mathbb{F}_p(t)$ for which $C_{\bar k}$ is a cuspidal curve, and $C \times_k \mathbb{A}^3_k$ is a regular 4-fold with the same defect.
2. *The hypothesis does not ascend by itself.* Let $w$ be a valuation of $\bar k(X_{\bar k})/\bar k$ with a center on $X_{\bar k}$. Its restriction $\nu$ to $K$ lies in $\operatorname{ZR}_X$, so $\nu$ has local uniformization over $k$. This gives an affine model $A$ of $K/k$ with a regular local ring at the center of $\nu$. The base change $A \otimes_k \bar k$ can be singular at the center of $w$. In Example 12.11.9 the variety $X$ is regular, and $X_{\bar k}$ is singular along a surface. So local uniformization of $\nu$ does not give local uniformization of $w$ by base change alone.
3. *The descent is open.* Let $X'' \to X_{\bar k}$ be a regular modification. We know no general way to produce from it a regular modification of $X$. This holds even when $k$ is perfect and $X''$ is defined over a finite Galois extension of $k$ (Example 12.13.10).

The rest of the section solves problem 1 and problem 2 for separable extensions, and it reduces problem 3 to two named open statements.

### The reduction to a regular function field

**Lemma 12.13.4 (reduction to $k$ algebraically closed in $K$).** Let $X$ be a variety of dimension 4 over $k$ with function field $K$, and let $k_1$ be the algebraic closure of $k$ in $K$.

1. The extension $k_1/k$ is finite. The valuations of $K/k$ and of $K/k_1$ are the same.
2. A valuation of $K/k$ has local uniformization over $k$ if and only if it has local uniformization over $k_1$.
3. There are a quasi-projective variety $X_1$ of dimension 4 over $k_1$ with function field $K$, and a proper birational morphism $X_1 \to X$ of $k$-schemes. The field $k_1$ is algebraically closed in $K$. The set $\operatorname{ZR}_{X_1}$ of the valuations of $K/k_1$ with a center on $X_1$ is equal to $\operatorname{ZR}_X$, and $\mathrm{H}_k(X)$ holds if and only if $\mathrm{H}_{k_1}(X_1)$ holds.
4. If $X_1 \in \mathcal{R}(k_1)$, then $X \in \mathcal{R}(k)$.
5. If $k$ is perfect, then $k_1$ is perfect, and $K/k_1$ is separable.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* Part 1. Let $t_1, \dots, t_4$ be a transcendence basis of $K/k$. The ring $k_1 \otimes_k k[t_1, \dots, t_4] = k_1[t_1, \dots, t_4]$ is a domain, so $k_1 \otimes_k k(t_1, \dots, t_4)$ is the field $k_1(t_1, \dots, t_4)$, and it is a subfield of $K$. So $[k_1 : k] = [k_1(t_1, \dots, t_4) : k(t_1, \dots, t_4)] \le [K : k(t_1, \dots, t_4)]$, which is finite. A valuation ring of $K$ is integrally closed in $K$. If it contains $k$, it contains each element of $K$ that is integral over $k$, so it contains $k_1$.

Part 2. We use the affine form. Let $\theta_1, \dots, \theta_d$ be a basis of $k_1$ over $k$. Assume that $\nu$ has the affine form over $k$, and let $S \subseteq \mathcal{O}_\nu$ be finite. By part 1, $\theta_i \in \mathcal{O}_\nu$. The affine form over $k$, applied to $S \cup \{\theta_1, \dots, \theta_d\}$, gives an affine model $A$ of $K/k$ with $S \cup \{\theta_i\} \subseteq A \subseteq \mathcal{O}_\nu$ and $A_{\mathfrak{m}_\nu \cap A}$ regular. Then $k_1 \subseteq A$, and $A$ is of finite type over $k_1$, so $A$ is an affine model of $K/k_1$. Conversely, an affine model of $K/k_1$ is of finite type over $k$, because $k_1/k$ is finite. So it is an affine model of $K/k$.

Part 3. Let $X^n \to X$ be the normalization. It is finite and birational (Volume 1, Theorem 2.4.7). For each affine open $V \subseteq X^n$ the ring $\mathcal{O}(V)$ is integrally closed in $K$, so it contains $k_1$. So $X^n$ is a $k_1$-scheme, and it is separated and of finite type over $k_1$. Apply Step 1 of the proof of Proposition 12.1.7 (Chow's lemma [Stacks, Tag 0200]) to $X^n$ over $k_1$. It gives a quasi-projective variety $X_1$ over $k_1$ and a proper birational morphism $X_1 \to X^n$. The composite $X_1 \to X^n \to X$ is proper and birational. The algebraic closure of $k_1$ in $K$ is $k_1$. By Proposition 12.2.8, a valuation of $K/k$ has a center on $X$ if and only if it has a center on $X_1$. With parts 1 and 2 this gives the last two claims.

Part 4. Let $X_1' \to X_1$ be a regular modification. Then $X_1' \to X_1 \to X$ is proper and birational, and $X_1'$ is regular.

Part 5. The Frobenius map is an isomorphism of fields $k_1 \to k_1^p$ that maps $k$ onto $k^p = k$. So $[k_1^p : k] = [k_1 : k]$, and $k_1^p = k_1$. For a perfect field $k_1$ we have $k_1^{1/p} = k_1$, so $K \otimes_{k_1} k_1^{1/p} = K$ is reduced, and $K/k_1$ is separable [Stacks, Tag 030W]. $\square$

**Lemma 12.13.5 (the base change is a variety).** Let $X$ be a variety over $k$ with function field $K$, and let $k'/k$ be an algebraic extension. Assume one of these two conditions.

- (a) The extension $k'/k$ is separable, and each element of $K$ that is separable algebraic over $k$ lies in $k$.
- (b) The extension $K/k$ is separable, and $k$ is algebraically closed in $K$.

Then $K' = K \otimes_k k'$ is a field. The scheme $X_{k'}$ is a variety over $k'$ of dimension $\dim X$ with function field $K'$. For each affine open $\operatorname{Spec} A \subseteq X$, the ring $A \otimes_k k'$ is a subring of $K'$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* First we show that $K'$ is a domain. In case (a), $k'$ is separable over $k$, so $k'$ is geometrically reduced over $k$ [Stacks, Tag 030W], and $K \otimes_k k'$ is reduced. The field $K$ is geometrically irreducible over $k$ [Stacks, Tag 0G33], so $K \otimes_k k'$ has one minimal prime. In case (b), the same two tags give that $K$ is geometrically reduced and geometrically irreducible over $k$. In both cases $K'$ is reduced with one minimal prime, so it is a domain. It is integral over the field $K$, so it is a field.

Let $\operatorname{Spec} A \subseteq X$ be an affine open. The map $A \to K$ is injective, and $k'$ is flat over $k$, so $A \otimes_k k' \to K'$ is injective. So $A \otimes_k k'$ is a domain, and its fraction field is $K'$, because $K'$ is the localization of $A \otimes_k k'$ at the nonzero elements of $A$. The open sets $\operatorname{Spec}(A \otimes_k k')$ cover $X_{k'}$. Each of them is integral, and its generic point is the one point of $X_{k'}$ over the generic point of $X$, because the fiber over it is $\operatorname{Spec} K'$. So any two of these open sets meet, $X_{k'}$ is irreducible, and $X_{k'}$ is integral. It is separated and of finite type over $k'$ by base change. Let $t_1, \dots, t_n$ be a transcendence basis of $K/k$. Then $k[t_1, \dots, t_n] \otimes_k k' = k'[t_1, \dots, t_n]$ is a subring of $K'$, and $K'$ is algebraic over $k'(t_1, \dots, t_n)$. So $K'$ has transcendence degree $n$ over $k'$, and $\dim X_{k'} = n$. $\square$

By Lemma 12.13.4 we may assume that $k$ is algebraically closed in $K$. Then condition (a) holds for each separable algebraic extension $k'/k$, and $X_{k^s}$ is a variety. If $k$ is perfect, then condition (b) holds, and $X_{\bar k}$ is a variety. This solves problem 1 of Remark 12.13.3 in these cases.

### Ascent of local uniformization along a separable extension

**Theorem 12.13.6 (ascent along a separable algebraic extension).** Let $K/k$ be a finitely generated field extension, and let $k'/k$ be a separable algebraic extension such that $K' = K \otimes_k k'$ is a field. Let $w$ be a valuation of $K'/k'$, and let $\nu$ be its restriction to $K$, with $\mathcal{O}_\nu = \mathcal{O}_w \cap K$. If $\nu$ has local uniformization over $k$, then $w$ has local uniformization over $k'$.

Lean: this statement is not in Lean.

Status: proved here, given [Stacks, Tags 0ASJ and 031E]. We do not claim that it is new.

*Proof.* Step 1 (the valuation ring upstairs, for $k'/k$ finite). By the theorem of the primitive element, $k' = k(\theta)$, and the minimal polynomial $g \in k[T]$ of $\theta$ is separable, of degree $d$. Put $B = \mathcal{O}_\nu \otimes_k k' = \mathcal{O}_\nu[T]/(g)$. It is a free $\mathcal{O}_\nu$-module with the basis $1, \theta, \dots, \theta^{d-1}$. Tensoring the inclusion $\mathcal{O}_\nu \subseteq K$ with $k'$ over $k$ keeps it injective, so $B$ is a subring of $K'$. Since $g$ is separable, there are $a, b \in k[T]$ with $a g + b g' = 1$. So $g'$ is a unit of $B$, and $B$ is a standard étale $\mathcal{O}_\nu$-algebra. The element $\theta$ is integral over $k \subseteq \mathcal{O}_w$, and $\mathcal{O}_w$ is integrally closed, so $\theta \in \mathcal{O}_w$. So $B \subseteq \mathcal{O}_w$. Let $\mathfrak{q} = \mathfrak{m}_w \cap B$. It is a prime of $B$, and $\mathfrak{q} \cap \mathcal{O}_\nu = \mathfrak{m}_w \cap \mathcal{O}_\nu = \mathfrak{m}_\nu$. By [Stacks, Tag 0ASJ], $B_\mathfrak{q}$ is a valuation ring. Each element of $K'$ is $b/s$ with $b \in B$ and $s \in \mathcal{O}_\nu \setminus \{0\}$, so the fraction field of $B_\mathfrak{q}$ is $K'$. An element $s \in B \setminus \mathfrak{q}$ is a unit of $\mathcal{O}_w$, so $B_\mathfrak{q} \subseteq \mathcal{O}_w$, and $\mathfrak{m}_w \cap B_\mathfrak{q} = \mathfrak{q} B_\mathfrak{q}$. So $\mathcal{O}_w$ dominates $B_\mathfrak{q}$. A valuation ring is maximal for domination, so $\mathcal{O}_w = B_\mathfrak{q}$.

Step 2 (the affine form, for $k'/k$ finite). Let $S \subseteq \mathcal{O}_w$ be finite. By Step 1, each $f \in S$ is $f = b_f / s_f$ with $b_f, s_f \in B$ and $s_f \notin \mathfrak{q}$. Write $b_f = \sum_j \beta_{f,j} \theta^j$ and $s_f = \sum_j \sigma_{f,j} \theta^j$ with $\beta_{f,j}, \sigma_{f,j} \in \mathcal{O}_\nu$. Let $T \subseteq \mathcal{O}_\nu$ be the finite set of these coefficients. The affine form for $\nu$ gives an affine model $A$ of $K/k$ with $T \subseteq A \subseteq \mathcal{O}_\nu$ such that $A_\mathfrak{p}$ is regular, where $\mathfrak{p} = \mathfrak{m}_\nu \cap A$. Put $A' = A \otimes_k k' = A[\theta]$. It is a subring of $K'$ (Lemma 12.13.5), it is of finite type over $k'$, its fraction field is $K'$, and $A' \subseteq B \subseteq \mathcal{O}_w$. So $A'$ is an affine model of $K'/k'$. Let $\mathfrak{p}' = \mathfrak{m}_w \cap A'$. Then $b_f, s_f \in A'$ and $s_f \notin \mathfrak{p}'$, so $S \subseteq A'_{\mathfrak{p}'}$.

The map $A_\mathfrak{p} \to A'_{\mathfrak{p}'}$ is local, because $\mathfrak{p}' \cap A = \mathfrak{p}$. It is flat, because $A'$ is free over $A$. Its closed fiber $A'_{\mathfrak{p}'} / \mathfrak{p} A'_{\mathfrak{p}'}$ is a localization of $\kappa(\mathfrak{p}) \otimes_k k' = \kappa(\mathfrak{p})[T]/(g)$. Since $g$ is separable, this ring is a finite product of fields, and its localization at a prime is a field. So the closed fiber is regular, and $A'_{\mathfrak{p}'}$ is regular [Stacks, Tag 031E].

Put $A'' = A'[S]$. It is an affine model of $K'/k'$ with $S \subseteq A'' \subseteq \mathcal{O}_w$. Let $\mathfrak{p}'' = \mathfrak{m}_w \cap A''$. We have $A' \subseteq A'' \subseteq A'_{\mathfrak{p}'}$, and $\mathcal{O}_w$ dominates $A'_{\mathfrak{p}'}$. So the elements of $A'' \setminus \mathfrak{p}''$ are units of $A'_{\mathfrak{p}'}$, and the elements of $A' \setminus \mathfrak{p}'$ lie in $A'' \setminus \mathfrak{p}''$. So $A''_{\mathfrak{p}''} = A'_{\mathfrak{p}'}$, which is regular. This is the affine form for $w$ and $S$. By Lemma 12.1.4, part 3, $w$ has local uniformization over $k'$.

Step 3 ($k'/k$ infinite). Let $S \subseteq \mathcal{O}_w$ be finite. The field $K'$ is the union of the subfields $K \otimes_k k_0$, where $k_0$ runs over the finite subextensions of $k'/k$. Choose $k_0$ with $S \subseteq K_0 = K \otimes_k k_0$. The ring $K_0$ is a subring of the field $K'$ and is integral over $K$, so it is a field. Let $w_0$ be the restriction of $w$ to $K_0$. Its restriction to $K$ is $\nu$. Steps 1 and 2 give an affine model $A_0$ of $K_0/k_0$ with $S \subseteq A_0 \subseteq \mathcal{O}_{w_0}$ and a regular local ring at the center $\mathfrak{p}_0$ of $w_0$. Put $A'' = A_0 \otimes_{k_0} k'$. Since $K_0 \otimes_{k_0} k' = K'$, the ring $A''$ is a subring of $K'$, and it is an affine model of $K'/k'$ with $S \subseteq A'' \subseteq \mathcal{O}_w$. Let $\mathfrak{p}'' = \mathfrak{m}_w \cap A''$. The map $(A_0)_{\mathfrak{p}_0} \to A''_{\mathfrak{p}''}$ is flat and local. Its closed fiber is a localization of $\kappa(\mathfrak{p}_0) \otimes_{k_0} k'$. This ring is a union of finite products of fields, so it is reduced, and each of its elements is integral over $\kappa(\mathfrak{p}_0)$. So its local rings are reduced of dimension 0, and they are fields. By [Stacks, Tag 031E], $A''_{\mathfrak{p}''}$ is regular. $\square$

**Corollary 12.13.7 (the hypothesis over a separable extension).** Let $X$ be a variety of dimension 4 over $k$ such that $k$ is algebraically closed in $k(X)$. Let $k'/k$ be a separable algebraic extension, for example $k' = k^s$. Then $X_{k'}$ is a variety of dimension 4 over $k'$, and $\mathrm{H}_k(X)$ implies $\mathrm{H}_{k'}(X_{k'})$. If $k$ is perfect, this holds for $k' = \bar k$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* By Lemma 12.13.5, case (a), $X_{k'}$ is a variety of dimension 4 with function field $K' = K \otimes_k k'$. Let $w$ be a valuation of $K'/k'$ with a center $y$ on $X_{k'}$, and let $x \in X$ be the image of $y$. Let $\nu$ be the restriction of $w$ to $K$. The map $\mathcal{O}_{X,x} \to \mathcal{O}_{X_{k'},y}$ is local, and $\mathcal{O}_w$ dominates $\mathcal{O}_{X_{k'},y}$. So $\mathcal{O}_{X,x} \subseteq \mathcal{O}_w \cap K = \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap \mathcal{O}_{X,x} = \mathfrak{m}_x$. So $\nu$ has the center $x$ on $X$, and $\nu \in \operatorname{ZR}_X$. By $\mathrm{H}_k(X)$, $\nu$ has local uniformization over $k$. By Theorem 12.13.6, $w$ has local uniformization over $k'$. If $k$ is perfect, then $k^s = \bar k$. $\square$

So over a perfect field, problems 1 and 2 of Remark 12.13.3 disappear after Lemma 12.13.4. The variety $X_{\bar k}$ satisfies the hypothesis of Target T8, and $\mathrm{T8}(\bar k)$ gives $X_{\bar k} \in \mathcal{R}(\bar k)$. What is left is the descent.

### Reduction to a finite Galois extension

**Lemma 12.13.8 (a regular modification comes from a finite extension).** Let $X$ be a variety over $k$, let $\Omega/k$ be an algebraic extension such that $X_\Omega$ is a variety, and let $X'' \to X_\Omega$ be a regular modification with $X''$ integral.

1. There are a finite subextension $k'/k$ of $\Omega/k$ and a regular modification $Y \to X_{k'}$, with $Y$ integral and $X_{k'}$ a variety, whose base change to $\Omega$ is $X'' \to X_\Omega$. If $\Omega$ is the union of its finite subextensions that are Galois over $k$, for example if $\Omega = k^s$, then we can take $k'/k$ Galois.
2. Assume that $\Omega = \bar k$, that $X$ is quasi-projective over $k$, and that $X'' \to X_{\bar k}$ is projective. Then in part 1 we can take $Y = \mathrm{Bl}_{\mathcal{I}'} X_{k'}$ for a nonzero coherent ideal $\mathcal{I}' \subseteq \mathcal{O}_{X_{k'}}$.

Lean: this statement is not in Lean.

Status: proved here, given [EGA4, 8.8.2 and 8.10.5], [Stacks, Tag 01WM] and [Har, Chapter II, Theorem 7.17]. An earlier draft chose the open set $U$ in part 1 without proof. The proof below gives it.

*Proof.* Part 1. The scheme $X_\Omega$ is the limit of the schemes $X_{k_0}$, where $k_0$ runs over the finite subextensions of $\Omega/k$, and the transition maps are affine. If $\Omega$ is the union of its finite Galois subextensions, these are cofinal, and we let $k_0$ run over them. The morphism $X'' \to X_\Omega$ is of finite presentation. By [EGA4, 8.8.2] there are $k_0$ and a morphism of finite type $Y \to X_{k_0}$ whose base change to $\Omega$ is $X'' \to X_\Omega$.

Next we find a dense open set $U \subseteq X$ such that $X'' \to X_\Omega$ is an isomorphism over $U_\Omega$. Not every open set of $X_\Omega$ has the form $U_\Omega$, so this needs an argument. Let $B \subseteq X_\Omega$ be the complement of the largest open set over which $X'' \to X_\Omega$ is an isomorphism. It is closed. The projection $q \colon X_\Omega \to X$ is a base change of $\operatorname{Spec} \Omega \to \operatorname{Spec} k$, which is integral because $\Omega/k$ is algebraic. So $q$ is integral, hence universally closed [Stacks, Tag 01WM], and $q(B)$ is closed in $X$. The fiber of $q$ over the generic point $\eta$ of $X$ is $\operatorname{Spec}(K \otimes_k \Omega)$. The ring $K \otimes_k \Omega$ is a localization of $A \otimes_k \Omega$ for an affine open $\operatorname{Spec} A \subseteq X$, and $A \otimes_k \Omega$ is a domain because $X_\Omega$ is integral. So $K \otimes_k \Omega$ is a domain that is integral over the field $K$, and it is a field. So the fiber over $\eta$ is one point, the generic point of $X_\Omega$. This point is not in $B$, because $X'' \to X_\Omega$ is birational. So $\eta \notin q(B)$. Put $U = X \setminus q(B)$. It is open and nonempty, so it is dense, and $U_\Omega = q^{-1}(U) \subseteq X_\Omega \setminus B$. So $X'' \to X_\Omega$ is an isomorphism over $U_\Omega$.

By [EGA4, 8.10.5], after we enlarge $k_0$, the morphism $Y \to X_{k_0}$ is proper and is an isomorphism over $U_{k_0}$. Put $k' = k_0$. The morphism $X'' \to Y$ is faithfully flat, because it is a base change of $\operatorname{Spec} \Omega \to \operatorname{Spec} k'$. So $Y$ is reduced, because $\mathcal{O}_Y \to \mathcal{O}_{X''}$ is injective, and $Y$ is irreducible, because it is the image of $X''$. For each $y \in Y$ choose $y'' \in X''$ over $y$. The map $\mathcal{O}_{Y,y} \to \mathcal{O}_{X'',y''}$ is flat and local, and its target is regular. So $\mathcal{O}_{Y,y}$ is regular [Stacks, Tag 00OF]. In the same way $X_{k'}$ is integral, because $X_\Omega$ is integral. So $Y \to X_{k'}$ is a regular modification.

Part 2. The scheme $X_{\bar k}$ is a quasi-projective variety over the algebraically closed field $\bar k$. By [Har, Chapter II, Theorem 7.17] there is a coherent ideal $\mathcal{I} \subseteq \mathcal{O}_{X_{\bar k}}$ with $X'' \cong \mathrm{Bl}_\mathcal{I} X_{\bar k}$ over $X_{\bar k}$. It is nonzero, because $X'' \to X_{\bar k}$ is birational. Choose a finite affine open cover $X = U_1 \cup \dots \cup U_m$, with $U_j = \operatorname{Spec} A_j$. Over $U_j$ the ideal $\mathcal{I}$ is generated by finitely many elements of $A_j \otimes_k \bar k$. Their coefficients lie in a finite subextension $k'/k$ of $\bar k/k$. Let $\mathcal{I}'_j \subseteq A_j \otimes_k k'$ be the ideal that these elements generate. The intersection $U_j \cap U_l$ is affine, because $X$ is separated. Over it, $\mathcal{I}'_j$ and $\mathcal{I}'_l$ give two ideals with the same extension to $\bar k$. Since $\bar k$ is faithfully flat over $k'$, the two ideals are equal. So the $\mathcal{I}'_j$ glue to a coherent ideal $\mathcal{I}' \subseteq \mathcal{O}_{X_{k'}}$ with $\mathcal{I}' \mathcal{O}_{X_{\bar k}} = \mathcal{I}$. Put $Y = \mathrm{Bl}_{\mathcal{I}'} X_{k'}$. Blowing up commutes with flat base change [Stacks, Tag 0805], so $Y \times_{k'} \bar k \cong \mathrm{Bl}_\mathcal{I} X_{\bar k} \cong X''$. As in part 1, $Y$ is integral and regular. The morphism $Y \to X_{k'}$ is projective, and it is an isomorphism over the dense open set where $\mathcal{I}' = \mathcal{O}$. $\square$

The descent from $\bar k$ is thus a descent from a finite extension. When $k'/k$ is Galois, the group acts on the ideals of $\mathcal{O}_{X_{k'}}$, and a stable ideal descends to $k$. The next proposition uses this.

### The Galois-invariant blowup

Let $k'/k$ be a finite Galois extension with group $G$, and let $X$ be a variety over $k$ such that $X_{k'}$ is a variety. For $\sigma \in G$, the ring maps $1 \otimes \sigma$ of the rings $A \otimes_k k'$, for $\operatorname{Spec} A \subseteq X$ affine, glue to an automorphism of the sheaf of rings $\mathcal{O}_{X_{k'}}$ over the identity of the underlying space of $X$. For an ideal $\mathcal{I}' \subseteq \mathcal{O}_{X_{k'}}$ we write $\sigma(\mathcal{I}')$ for its image. The ring map $1 \otimes \sigma$ is also an automorphism $f_\sigma$ of the scheme $X_{k'}$, which is not $k'$-linear. It carries $\mathcal{I}'$ to $\sigma(\mathcal{I}')$, so it gives an isomorphism of schemes $\mathrm{Bl}_{\mathcal{I}'} X_{k'} \cong \mathrm{Bl}_{\sigma(\mathcal{I}')} X_{k'}$.

**Proposition 12.13.9 (the Galois-invariant blowup).** Let $k'/k$, $G$ and $X$ be as above. Let $\mathcal{I}' \subseteq \mathcal{O}_{X_{k'}}$ be a nonzero coherent ideal such that $Y = \mathrm{Bl}_{\mathcal{I}'} X_{k'}$ is regular. For $\sigma \in G$ put $Y^\sigma = \mathrm{Bl}_{\sigma(\mathcal{I}')} X_{k'}$, and put $\mathcal{N}' = \prod_{\sigma \in G} \sigma(\mathcal{I}')$.

1. There is a unique coherent ideal $\mathcal{N}_0 \subseteq \mathcal{O}_X$ with $\mathcal{N}_0 \mathcal{O}_{X_{k'}} = \mathcal{N}'$.
2. The morphism $W_0 = \mathrm{Bl}_{\mathcal{N}_0} X \to X$ is projective and birational, $W_0$ is integral, and $W_0 \times_k k' \cong W' := \mathrm{Bl}_{\mathcal{N}'} X_{k'}$ over $X_{k'}$.
3. Each $Y^\sigma$ is regular, and $W'$ has a morphism to each $Y^\sigma$ over $X_{k'}$.
4. $W_0$ is regular if and only if $W'$ is regular. In this case $W_0 \to X$ is a regular modification.
5. Let $Z \subseteq X_{k'}$ be the set of the points at which at least two of the ideals $\sigma(\mathcal{I}')$, $\sigma \in G$, are not invertible. Then $Z$ is closed, and $W'$ is regular at each point over $X_{k'} \setminus Z$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* Part 1. The ideal $\mathcal{N}'$ is stable under each $\tau \in G$, because $\tau$ permutes the factors. Let $\operatorname{Spec} A \subseteq X$ be an affine open, and let $N' \subseteq A \otimes_k k'$ be the ideal of sections of $\mathcal{N}'$. Let $\theta_1, \dots, \theta_d$ be a basis of $k'$ over $k$. For $n \in N'$ and each $i$, the element $\operatorname{tr}(\theta_i n) = \sum_{\sigma \in G} \sigma(\theta_i n)$ lies in $N'$ and is fixed by $G$, so it lies in $N' \cap A$, because $(A \otimes_k k')^G = A$. The matrix $(\sigma(\theta_i))_{\sigma, i}$ is invertible, by the independence of characters of Dedekind. So $n$ is a $k'$-linear combination of the elements $\operatorname{tr}(\theta_i n)$, and $N' = (N' \cap A) \otimes_k k'$. The ideals $N' \cap A$ are compatible with localization at the elements of $A$, so they glue to a coherent ideal $\mathcal{N}_0$ with $\mathcal{N}_0 \mathcal{O}_{X_{k'}} = \mathcal{N}'$. It is unique, because $\mathcal{N}_0 = \mathcal{N}' \cap \mathcal{O}_X$ by faithful flatness. This is the case of ideals of Galois descent for quasi-coherent modules [Stacks, Tag 0CDR].

Part 2. A blowup of a Noetherian scheme in a coherent ideal is projective over it [Har, Chapter II, Section 7]. The ideal $\mathcal{N}_0$ is nonzero, because $\mathcal{N}'$ is a product of nonzero ideals on the integral scheme $X_{k'}$. So $W_0 \to X$ is an isomorphism over the dense open set where $\mathcal{N}_0 = \mathcal{O}_X$. Over an affine open $\operatorname{Spec} A$ of $X$ with $\mathcal{N}_0 = (f_1, \dots, f_r)$, the blowup is covered by the spectra of the rings $A[f_1/f_i, \dots, f_r/f_i] \subseteq K$, which are domains with the fraction field $K$. So $W_0$ is integral. Blowing up commutes with the flat base change $X_{k'} \to X$ [Stacks, Tag 0805], so $W_0 \times_k k' \cong \mathrm{Bl}_{\mathcal{N}'} X_{k'}$.

Part 3. The isomorphism $\mathrm{Bl}_{\mathcal{I}'} X_{k'} \cong \mathrm{Bl}_{\sigma(\mathcal{I}')} X_{k'}$ above shows that $Y^\sigma$ is regular. On $W'$ the ideal $\mathcal{N}' \mathcal{O}_{W'}$ is invertible. Let $w \in W'$. The local ring $\mathcal{O}_{W',w}$ is a local domain, and $\mathcal{N}' \mathcal{O}_{W',w} = g \mathcal{O}_{W',w}$ with $g \ne 0$. It is the product of the ideals $\sigma(\mathcal{I}') \mathcal{O}_{W',w}$. The lemma in Step 3 of Example 12.11.6 says: if $I_1 I_2$ is a nonzero principal ideal of a local domain, then $I_1$ is principal. Apply it with $I_1 = \sigma(\mathcal{I}') \mathcal{O}_{W',w}$ and $I_2$ the product of the other factors. So each $\sigma(\mathcal{I}') \mathcal{O}_{W'}$ is invertible. By the universal property of the blowup [Stacks, Tag 0806], $W' \to X_{k'}$ factors through $Y^\sigma$.

Part 4. The morphism $W' \to W_0$ is a base change of $\operatorname{Spec} k' \to \operatorname{Spec} k$, so it is faithfully flat. Its fiber over $u \in W_0$ is the spectrum of $\kappa(u) \otimes_k k'$, which is a finite product of fields, because $k'/k$ is separable. If $W_0$ is regular, then $W'$ is regular [Stacks, Tag 031E]. If $W'$ is regular, then $W_0$ is regular [Stacks, Tag 00OF]. In this case $W_0 \to X$ is a regular modification by part 2.

Part 5. For a coherent ideal on the integral scheme $X_{k'}$, the set of the points where it is not invertible is closed. So $Z$ is a finite union of intersections of two closed sets, and it is closed. Let $x \in X_{k'} \setminus Z$. There are $\tau \in G$ and an open neighborhood $V$ of $x$ such that $\sigma(\mathcal{I}')$ is invertible on $V$ for each $\sigma \ne \tau$. On $V$ we have $\mathcal{N}' = \mathcal{L} \cdot \tau(\mathcal{I}')$, with $\mathcal{L}$ invertible. The blowup of an invertible ideal is the identity [Stacks, Tag 0806]. By [Stacks, Tag 080A], the blowup of $V$ in $\mathcal{L} \cdot \tau(\mathcal{I}')$ is the blowup in $\tau(\mathcal{I}')$. So $W'$ is isomorphic to $Y^\tau$ over $V$, and $Y^\tau$ is regular. $\square$

So the descent of $Y$ succeeds when $W'$ is regular. Over the set $Z$ the conjugates of $\mathcal{I}'$ interact, and $W'$ can be singular there. The next example shows this in dimension 4.

### Two examples

**Example 12.13.10 (a singular invariant blowup in dimension 4).** Let $p$ be odd, let $\lambda \in k$ be an element that is not a square in $k$, and let $k' = k(\sqrt{\lambda})$, with the group $G = \{1, \sigma\}$ and $\sigma(\sqrt{\lambda}) = -\sqrt{\lambda}$. Let $X = \mathbb{A}^4_k = \operatorname{Spec} k[x, y, z, w]$. Over $k'$ put
$$y_1 = y - \sqrt{\lambda}\, z, \qquad z_1 = y + \sqrt{\lambda}\, z.$$
Since $p \ne 2$, the elements $x, y_1, z_1, w$ are coordinates of $\mathbb{A}^4_{k'}$, and $\sigma(y_1) = z_1$. Let $\mathcal{I}' = (x, y_1)$, the ideal of the plane $P = V(x, y_1)$. Then $\sigma(\mathcal{I}') = (x, z_1)$ is the ideal of the plane $Q = V(x, z_1)$.

*The blowup $Y$ is regular.* The blowup $Y = \mathrm{Bl}_P \mathbb{A}^4_{k'}$ has the two charts $k'[x, y_1/x, z_1, w]$ and $k'[x/y_1, y_1, z_1, w]$. Both are polynomial rings, so $Y$ is regular, and so is $Y^\sigma = \mathrm{Bl}_Q \mathbb{A}^4_{k'}$.

*The invariant ideal.* We have $\mathcal{N}' = (x, y_1)(x, z_1) = (x^2, x y_1, x z_1, y_1 z_1)$. Here $x y_1 + x z_1 = 2xy$, $x z_1 - x y_1 = 2 \sqrt{\lambda}\, x z$ and $y_1 z_1 = y^2 - \lambda z^2$. Since $2$ and $\sqrt{\lambda}$ are units of $k'$, we get
$$\mathcal{N}' = \mathcal{N}_0\, k'[x, y, z, w], \qquad \mathcal{N}_0 = (x^2,\ xy,\ xz,\ y^2 - \lambda z^2) \subseteq k[x, y, z, w].$$
So $W_0 = \mathrm{Bl}_{\mathcal{N}_0} \mathbb{A}^4_k$ is the model of Proposition 12.13.9.

*The invariant blowup is singular.* Consider the chart of $W' = \mathrm{Bl}_{\mathcal{N}'} \mathbb{A}^4_{k'}$ where $y_1 z_1$ generates $\mathcal{N}'$. Its ring is $k'[x, y_1, z_1, w, x^2/(y_1 z_1), x/z_1, x/y_1]$. Put $a = x/y_1$, $b = y_1$, $c = x/z_1$ and $d = z_1$. Then $x = ab = cd$ and $x^2/(y_1 z_1) = ac$, so the ring is $k'[a, b, c, d, w]$ with the relation $ab = cd$. This is the ring $R_2 S_2$ of Example 12.11.1, part 4, in the coordinates $x, y_1, z_1, w$. The argument there uses only monomial charts, and it holds over each field. So the chart is $k'[a, b, c, d, w]/(ab - cd)$, and $W'$ is singular along the line $\ell_J = V(a, b, c, d)$, which lies over the line $V(x, y_1, z_1) = V(x, y, z)$. By Step 3 of Example 12.11.6, $W'$ is the join of $Y$ and $Y^\sigma$. By Proposition 12.13.9, part 4, $W_0$ is singular at the points under $\ell_J$, which form a curve over the line $V(x, y, z)$ of $\mathbb{A}^4_k$. Here $Z = P \cap Q = V(x, y_1, z_1)$, as in part 5.

*One more invariant step.* Let $\ell = V(x, y_1, z_1)$. It is defined over $k$, as $V(x, y, z)$. The blowup $\mathrm{Bl}_\ell \mathbb{A}^4_{k'}$ has three polynomial charts. In the chart with the coordinates $x/z_1, y_1/z_1, z_1, w$, the strict transform $\tilde P$ of $P$ is $V(x/z_1, y_1/z_1)$, and $\tilde P$ does not meet the other two charts. In the same way the strict transform $\tilde Q$ of $Q$ is $V(x/y_1, z_1/y_1)$ in the chart with the coordinates $x/y_1, y_1, z_1/y_1, w$. On the overlap of these two charts $y_1/z_1$ is a unit, so $\tilde P \cap \tilde Q = \emptyset$. The union $\tilde P \cup \tilde Q$ is stable under $\sigma$, and it is a disjoint union of two coordinate planes in polynomial charts. So its blowup is regular. The ideal of $\ell$ is defined over $k$, and the ideal of $\tilde P \cup \tilde Q$ is stable under $\sigma$. The proof of Proposition 12.13.9, part 1, applies to each ideal that is stable under $G$. So both centers descend to $k$, and by [Stacks, Tag 0805] both blowups descend to $k$. The model over $k$ is regular [Stacks, Tag 00OF]. The result is a regular model over $k$, projective over $\mathbb{A}^4_k$.

Of course $X = \mathbb{A}^4_k$ is regular, so Target T8 holds for $X$ with the identity. The example does not test K5. It shows that Proposition 12.13.9 can give a singular model when $Y$ is regular, and that in this example a better choice of $G$-stable centers gives a regular model. In general we know no rule that chooses $G$-stable centers which give a regular model.

**Example 12.13.11 (a threefold with two conjugate small resolutions).** Let $p$, $\lambda$, $k'$ and $G = \{1, \sigma\}$ be as in Example 12.13.10. Let
$$X = V(xy - z^2 + \lambda w^2) \subseteq \mathbb{A}^4_k.$$
Over $k'$ put $u = z - \sqrt{\lambda}\, w$ and $v = z + \sqrt{\lambda}\, w$. Then $X_{k'} = V(xy - uv)$, and $\sigma$ fixes $x$ and $y$ and exchanges $u$ and $v$. The polynomial $xy - uv$ is irreducible, so $X$ is geometrically integral, of dimension 3, with function fields $K = k(X)$ and $K' = K \otimes_k k'$. The partial derivatives of $xy - uv$ are $y, x, -v, -u$, so the origin $0$ is the only singular point.

*Two small resolutions.* Let $Y = \mathrm{Bl}_{(x, u)} X_{k'}$. In the chart where $x$ generates, put $s = u/x$. Then $u = sx$ and $x(y - sv) = 0$, so $y = sv$, and the chart is $k'[x, s, v]$. In the chart where $u$ generates, put $t = x/u$. Then $v = ty$, and the chart is $k'[u, y, t]$. So $Y$ is regular. Off the origin the ideal $(x, u)$ is the ideal of the prime divisor $V(x, u)$ of a regular scheme, so it is invertible there, and $Y \to X_{k'}$ is an isomorphism over $X_{k'} \setminus \{0\}$. The fiber over $0$ is a line $\mathbb{P}^1$. In the same way $Y^\sigma = \mathrm{Bl}_{(x, v)} X_{k'}$ has the charts $k'[x, r, u]$ with $r = v/x$ and $k'[v, y, q]$ with $q = x/v$, and it is regular. The automorphism $\sigma$ of $K'$ maps the charts of $Y$ onto the charts of $Y^\sigma$.

*Neither small resolution descends.* Let $\mu$ be the order valuation of $k'[x, s, v]$ at its origin. Its center on $Y$ is a closed point. On the chart $k'[x, r, u]$ of $Y^\sigma$ we have $\mu(x) = 1$, $\mu(u) = 2$ and $\mu(r) = 0$. Let $g \in k'[T]$ be nonzero of degree $n$. Then $x^n g(v/x)$ is a nonzero form of degree $n$ in $x$ and $v$, so $\mu(x^n g(r)) = n$ and $\mu(g(r)) = 0$. So the residue of $r$ is transcendental over $k'$. An element $f$ of $k'[x, r, u]$ is congruent modulo $(x, u)$ to some $g(r)$, and the elements of $(x, u)$ have positive value. So the center of $\mu$ on $Y^\sigma$ is the prime $(x, u)$ of $k'[x, r, u]$, the generic point of the exceptional line of $Y^\sigma$. Suppose that $Y$ is the base change of a model $Y_0$ of $K/k$. Then the set of the local rings of $Y$ in $K'$ is stable under $\sigma$, because the charts $\mathcal{O}(V) \otimes_k k'$ are. Since $\sigma$ maps the local rings of $Y$ onto those of $Y^\sigma$, the models $Y$ and $Y^\sigma$ have the same local rings. The center of $\mu$ on a separated model is the one local ring that $\mathcal{O}_\mu$ dominates (Proposition 12.2.5). So the centers of $\mu$ on $Y$ and on $Y^\sigma$ are the same local ring. But they have dimensions 3 and 2. This is a contradiction. The same argument applies to $Y^\sigma$.

*The invariant blowup is regular.* On $X_{k'}$ we have $uv = xy$, so
$$\mathcal{N}' = (x, u)(x, v) = (x^2, xu, xv, xy) = x \cdot (x, y, u, v).$$
The ideal $(x)$ is invertible, so by [Stacks, Tag 080A] the blowup in $\mathcal{N}'$ is the blowup of the origin. Over $k$, $\mathcal{N}_0 = x \cdot (x, y, z, w)$, and $W_0 = \mathrm{Bl}_0 X$. The blowup $\mathrm{Bl}_0 X_{k'}$ has four charts. In the chart where $x$ generates, $y = x y'$, $u = x u'$, $v = x v'$, and the equation becomes $y' = u' v'$, so the chart is $k'[x, u', v']$. The charts where $y$, $u$ or $v$ generates are the same, with $k'[y, u'', v'']$, $k'[u, x', y']$ and $k'[v, x', y']$. All four are polynomial rings. So $W' = \mathrm{Bl}_0 X_{k'}$ is regular, and $W_0 = \mathrm{Bl}_0 X$ is a regular modification of $X$ (Proposition 12.13.9, part 4). By part 3, $W'$ dominates $Y$ and $Y^\sigma$. In this example $Z = \{0\}$, so part 5 only gives regularity off the exceptional divisor. The regularity at the exceptional divisor comes from the chart computation.

The exceptional divisor of $W_0$ is the quadric surface $xy = z^2 - \lambda w^2$ in $\mathbb{P}^3_k$. Over $k'$ it is $\mathbb{P}^1 \times \mathbb{P}^1$, and $\sigma$ exchanges the two rulings (Exercise 7). The product $X \times_k \mathbb{A}^1_k$ gives the same picture in dimension 4. So a regular model over $k'$ can fail to descend, while a larger model over $k$ is regular. The descent problem asks for such a larger model in general.

### The imperfect case

**Remark 12.13.12 (fields that are not perfect).** Let $k$ be an imperfect field, and assume that $k$ is algebraically closed in $K$ (Lemma 12.13.4). Corollary 12.13.7 still gives $\mathrm{H}_{k^s}(X_{k^s})$. The step from $k^s$ to $\bar k$ is purely inseparable, and here all three problems of Remark 12.13.3 come back.

1. *The base change.* If $K/k$ is not separable, then $X_{\bar k}$ is not reduced (Remark 12.13.3, part 1). If $K/k$ is separable, $X_{\bar k}$ is a variety, but it need not be normal or regular. Target T8 over $\bar k$ applies to integral varieties. So one has to apply it to the normalization of $(X_{\bar k})_{\rm red}$, whose function field is a purely inseparable extension of a quotient of $K \otimes_k \bar k$.
2. *The ascent.* The proof of Theorem 12.13.6 uses two facts: $\mathcal{O}_\nu \otimes_k k'$ is étale over $\mathcal{O}_\nu$, for [Stacks, Tag 0ASJ], and the closed fiber $\kappa(\mathfrak{p}) \otimes_k k'$ is a product of fields, for [Stacks, Tag 031E]. Both fail when $k'/k$ is purely inseparable. The ring $\kappa(\mathfrak{p}) \otimes_k k'$ can have nilpotents, and $A \otimes_k k'$ can be singular at the center when $A$ is regular there (Example 12.11.9). We do not know whether $\mathrm{H}$ ascends along a purely inseparable extension.
3. *The descent.* Regularity descends along each field extension [Stacks, Tag 00OF]. Assume that $X_{\bar k}$ is a variety in $\mathcal{R}(\bar k)$. Lemma 12.13.8, part 1, over the base $k^s$ with $\Omega = \bar k$, gives a finite purely inseparable extension $k''/k^s$ and a regular modification $Y \to X_{k''}$. The composite $Y \to X_{k''} \to X_{k^s}$ is proper and surjective. Its extension of function fields is $K \otimes_k k''$ over $K \otimes_k k^s$, which is purely inseparable of degree $[k'' : k^s]$. This degree is greater than 1 when $k'' \ne k^s$. So it is a purely inseparable alteration of $X_{k^s}$, and Example 12.10.19 shows that a regular purely inseparable cover says nothing on a regular modification of the base.

Temkin proves local uniformization after a finite purely inseparable extension (Volume 5, Theorem 4.1.1, which is [Tem13, Theorem 1.3.2]), with a global form [Tem13, Corollary 1.3.3], as Remark 12.10.20 explains. These results hold for each valuation, with no hypothesis. They give regular centers only after purely inseparable extensions of $k$ and of $K$. So they give neither $\mathrm{H}_{\bar k}$ for a model over $\bar k$ nor a regular modification of $X$. Over a perfect field, problems 1 and 2 disappear (Corollary 12.13.7), and only the Galois descent is left.

### The open steps

**Conjecture 12.13.13 (the open steps of K5).** Let $p$ be a prime.

1. (K5.1', Galois descent.) Let $k$ be a field of characteristic $p$, let $k'/k$ be a finite Galois extension, and let $X$ be a variety of dimension 4 over $k$ such that $X_{k'}$ is a variety and $\mathrm{H}_k(X)$ holds. If $X_{k'} \in \mathcal{R}(k')$, then $X \in \mathcal{R}(k)$.
2. (K5.2, separably closed fields.) Let $l$ be a separably closed field of characteristic $p$ with an algebraic closure $\bar l$. If $\mathrm{T8}(\bar l)$ holds, then $\mathrm{T8}(l)$ holds.

Lean: this statement is not in Lean. We propose the names K5.1' and K5.2 for the two parts, as sub-boxes of the kernel K5 of tamnd/singularity-lean#686.

Status: open as descent statements, as far as we know. Both parts follow from the kernels K1 and K2 over the fields in question (Corollary 12.13.18), and these kernels are open. Part 2 is Conjecture 12.13.2 for a separably closed field, and it is empty when $l$ is perfect. Remark 12.13.28 gives its state: it holds in dimension at most 3, and it is open in dimension 4. Part 1 holds in dimension at most 3, because then $X \in \mathcal{R}(k)$ by Theorem 2.1.4 [CP19]. The converse of part 1 holds (Exercise 4). Part 1 also holds for $X$ if $X_{k'}$ has a regular modification of the form $\mathrm{Bl}_{\mathcal{I}'} X_{k'}$ with $\sigma(\mathcal{I}') = \mathcal{I}'$ for each $\sigma \in G$: then $\mathcal{N}'$ in Proposition 12.13.9 is a power of $\mathcal{I}'$, and $W' = \mathrm{Bl}_{\mathcal{I}'} X_{k'}$ [Stacks, Tag 080A]. So part 1 asks for a regular modification of $X_{k'}$ that is stable under $G$. Proposition 12.13.24 gives the same conclusion for a quasi-projective regular modification with an action of $G$, and Proposition 12.13.26 proves part 1 when the singular points of $X$ are isolated and split.

*Why part 1 carries the hypothesis $\mathrm{H}_k(X)$.* An earlier draft stated part 1 as K5.1, without the hypothesis $\mathrm{H}_k(X)$. That form asks for more than Theorem 12.13.14 uses, and the extra part is an open statement of another kind. Indeed, if $X \in \mathcal{R}(k)$, then $\mathrm{H}_k(X)$ holds (Exercise 12). So K5.1 contains the statement: if $X_{k'} \in \mathcal{R}(k')$, then each $\nu \in \operatorname{ZR}_X$ has local uniformization over $k$. This is a descent of local uniformization along the finite extension $k'/k$ of the constants, for the valuations with a center on $X$. It is a global relative of the statement $\mathrm{D}^{\mathrm{c}}_4(p)$ of Definition 14.5.13, and Remark 14.5.17, part 1, explains why that descent is open even for a Galois extension. The regular modification of $X_{k'}$ gives a regular center to each extension of $\nu$ to $K \otimes_k k'$, but its conjugates under $G$ are other models, and one needs one model over $k$ that is regular at the center of $\nu$. K5.1' adds $\mathrm{H}_k(X)$ and so removes this extra problem. Theorem 12.13.14 still holds with K5.1', because its proof applies part 1 only to a variety $X_1$ with $\mathrm{H}_{k_1}(X_1)$.

**Theorem 12.13.14 (K5 from the open steps).** Let $k$ be a field of characteristic $p$. Assume part 1 of Conjecture 12.13.13, and assume $\mathrm{T8}(l)$ for each separably closed field $l$ with $k \subseteq l \subseteq \bar k$. Then $\mathrm{T8}(k)$ holds. In particular:

1. If $k$ is perfect, then $\mathrm{T8}(\bar k)$ and part 1 of Conjecture 12.13.13 give $\mathrm{T8}(k)$.
2. Conjecture 12.13.13 implies Conjecture 12.13.2 for each field of characteristic $p$.

Lean: this statement is not in Lean.

Status: proved here, as an implication. Its hypotheses are open.

*Proof.* Let $X$ be a variety of dimension 4 over $k$ with $\mathrm{H}_k(X)$. Lemma 12.13.4 gives a finite extension $k_1/k$ inside $K$, with $k_1$ algebraically closed in $K$, and a quasi-projective variety $X_1$ over $k_1$ with $\mathrm{H}_{k_1}(X_1)$. Fix an embedding of $k_1$ into $\bar k$ over $k$. Then $\bar k$ is an algebraic closure of $k_1$. Let $l$ be the separable closure of $k_1$ in $\bar k$. It is separably closed, and $k \subseteq l \subseteq \bar k$. By Corollary 12.13.7, $X_{1,l}$ is a variety of dimension 4 over $l$ with $\mathrm{H}_l(X_{1,l})$. By $\mathrm{T8}(l)$ it has a regular modification $X'' \to X_{1,l}$, with $X''$ integral. The field $l$ is the union of its finite subextensions that are Galois over $k_1$. By Lemma 12.13.8, part 1, there are a finite Galois extension $k'/k_1$ and a regular modification of $X_{1,k'}$, which is a variety. The variety $X_1$ satisfies $\mathrm{H}_{k_1}(X_1)$, which is the hypothesis of part 1 of Conjecture 12.13.13 over $k_1$. So part 1 gives $X_1 \in \mathcal{R}(k_1)$. By Lemma 12.13.4, part 4, $X \in \mathcal{R}(k)$.

For claim 1, let $k$ be perfect. Each algebraic extension of $k$ is perfect. A field that is perfect and separably closed is algebraically closed. So the only separably closed field between $k$ and $\bar k$ is $\bar k$. For claim 2, assume $\mathrm{T8}(\bar k)$. Each separably closed $l$ with $k \subseteq l \subseteq \bar k$ has the algebraic closure $\bar k$, so part 2 gives $\mathrm{T8}(l)$. $\square$

So the kernel K5 splits into K5.1', a descent statement over each field, and K5.2, a statement over the separably closed fields that are not perfect. Over a perfect field only K5.1' is needed. The next subsection shows that the route of Sections 12.1 and 12.7 avoids both statements: it runs over the field $k$ itself.

### Exercises

1. Let $X$ be a normal variety over $k$, and let $k_1$ be the algebraic closure of $k$ in $k(X)$. Show that $k_1 \subseteq \mathcal{O}(V)$ for each nonempty open $V \subseteq X$, and that $X$ is a variety over $k_1$. Hint: $\mathcal{O}(V)$ is an intersection of local rings that are integrally closed in $k(X)$.
2. Let $k = \mathbb{F}_p(t)$, and let $X = V(x^p - t y^p - 1) \subseteq \mathbb{A}^2_k$. Show that $X$ is a variety, that $X_{\bar k}$ is not reduced, and that $\theta = (x - 1)/y$ lies in $K = k(X)$ with $\theta^p = t$. Show that $K = k(\theta)(y)$, and that Lemma 12.13.4 replaces $k$ by $k(\theta)$. Hint: $(x - 1)^p = x^p - 1 = t y^p$.
3. Assume that $[k : k^p] = p$, so that $k^{1/p} = k(t^{1/p})$ for each $t \in k \setminus k^p$. Let $K/k$ be a finitely generated extension such that $k$ is algebraically closed in $K$. Show that $K/k$ is separable, so that $X_{\bar k}$ is a variety by Lemma 12.13.5, case (b). Hint: $K \otimes_k k^{1/p} = K[T]/(T^p - t)$. If $t = s^p$ with $s \in K$, then $s$ is algebraic over $k$, so $s \in k$, which is false. So $T^p - t$ is irreducible over $K$, and the ring is a field. Use [Stacks, Tag 030W].
4. Let $k'/k$ be a finite separable extension, and let $X$ be a variety over $k$ such that $X_{k'}$ is a variety. Show that if $X' \to X$ is a regular modification, then $X'_{k'} \to X_{k'}$ is a regular modification. Show by Example 12.11.9 that this fails for a purely inseparable extension. Hint: the fibers of $X'_{k'} \to X'$ are spectra of finite products of separable field extensions, and [Stacks, Tag 031E] applies.
5. Let $k'/k$ be a finite Galois extension with group $G$ and a basis $\theta_1, \dots, \theta_d$. Show that the matrix $(\sigma(\theta_i))_{\sigma \in G, 1 \le i \le d}$ is invertible. Hint: a vector in its kernel gives a linear relation among the characters $\sigma \colon k'^\times \to k'^\times$.
6. In Example 12.13.10, check that $\mathcal{N}' = (x^2, xy, xz, y^2 - \lambda z^2)\, k'[x, y, z, w]$, and compute the other three charts of $W'$. Show that they are polynomial rings. Hint: they are the rings $R_1 S_1$, $R_1 S_2$ and $R_2 S_1$ of Example 12.11.1 in the coordinates $x, y_1, z_1, w$.
7. In Example 12.13.11, show that the exceptional divisor $E$ of $W_0$ is the quadric $xy = z^2 - \lambda w^2$ in $\mathbb{P}^3_k$, that $E_{k'} \cong \mathbb{P}^1 \times \mathbb{P}^1$, and that $\sigma$ exchanges the two rulings. Deduce that $E$ contains no line defined over $k$. Hint: the lines $\{x = su,\ v = sy\}$ form one ruling, and $\sigma$ maps them to the lines $\{x = sv,\ u = sy\}$.
8. In Example 12.13.11, show that the morphism $W' \to Y$ maps $E_{k'}$ onto the exceptional line of $Y$, and that its fibers over this line are the lines of one ruling of $E_{k'}$. Hint: on the chart $k'[x, u', v']$ of $W'$ we have $s = u/x = u'$, so the map to the chart $k'[x, s, v]$ of $Y$ is $(x, u', v') \mapsto (x, u', x v')$.
9. (Open.) Let $k'/k$ be a quadratic extension of fields of characteristic $p$, and let $X$ be a variety of dimension 4 over $k$ with one singular point, such that $X_{k'}$ is a variety in $\mathcal{R}(k')$. Decide whether $X \in \mathcal{R}(k)$. This is part 1 of Conjecture 12.13.13 in a small case.

### What this section does not prove

- It does not prove K5 (Conjecture 12.13.2) for any field that is not algebraically closed, beyond the varieties that are known to lie in $\mathcal{R}(k)$ (Section 12.10).
- It does not prove Galois descent of a regular modification (Conjecture 12.13.13, part 1) in dimension 4. Proposition 12.13.9 gives a model over $k$, and Example 12.13.10 shows that this model can be singular.
- It does not prove that the hypothesis of Target T8 ascends along a purely inseparable extension, and it does not treat a base change $X_{\bar k}$ that is not reduced or not normal beyond Remark 12.13.12.
- It does not prove that local uniformization descends from $K \otimes_k k'$ to $K$. Theorem 12.13.6 is the ascent only.
- It does not prove a projective form of Target T8 over $\bar k$. Lemma 12.13.8, part 2, needs a projective regular modification. Proposition 12.1.7 gives a projective one over an algebraically closed field, under $\mathrm{Fund}_4$.
- It does not prove the cited results: the theorems of the Stacks project that it quotes by tag, the limit theorems [EGA4, 8.8.2 and 8.10.5], the theorem of Hartshorne on projective birational morphisms [Har, Chapter II, Theorem 7.17], Chow's lemma, the theorem of Cossart and Piltant (Theorem 2.1.4), and the theorems of Temkin.

### Status

- Definition 12.13.1 is a definition. Conjecture 12.13.2 (K5) is open.
- Remark 12.13.3 is proved here, with [Stacks, Tags 0G33 and 030W] and Examples 12.10.8 and 12.11.9.
- Lemmas 12.13.4 and 12.13.5 are proved here, given Chow's lemma and the cited tags.
- Theorem 12.13.6 and Corollary 12.13.7 are proved here, given [Stacks, Tags 0ASJ and 031E]. As far as we know they are not in the earlier parts of the handbook. We do not claim that they are new.
- Lemma 12.13.8 is proved here, given [EGA4, 8.8.2 and 8.10.5], [Har, Chapter II, Theorem 7.17] and [Stacks, Tags 01WM, 0805 and 00OF].
- Proposition 12.13.9 is proved here, given [Stacks, Tags 0805, 0806, 080A, 031E and 00OF].
- Examples 12.13.10 and 12.13.11 are proved here.
- Remark 12.13.12 is proved here, with the theorems of Temkin as stated in Remark 12.10.20.
- Conjecture 12.13.13 is open. Theorem 12.13.14 is proved here as an implication.
- No statement of this section is in Lean. The plan tamnd/singularity-lean#686 names the kernel K5, and Conjecture 12.13.13 proposes the sub-boxes K5.1 and K5.2.

### Notes and references

The reduction to a field that is algebraically closed in $K$, the base change of a geometrically integral variety, and the descent of ideals along a Galois extension are standard. The ascent of local uniformization along a separable extension rests on the fact that an étale extension of a valuation ring, localized at a prime over the maximal ideal, is a valuation ring. The conifold of Example 12.13.11 is a classical example of a threefold with two small resolutions. Its form over a field that is not algebraically closed shows the descent problem in the smallest case.

- [Stacks] The Stacks project. Used: Tag 0200 (Chow's lemma), Tag 030W (separable field extensions are the geometrically reduced ones), Tag 0G33 (geometrically irreducible field extensions), Tag 0ASJ (an étale extension of a valuation ring, localized at a prime over the maximal ideal, is a valuation ring), Tag 031E (a flat local map with a regular base and a regular closed fiber has a regular target), Tag 00OF (regularity descends along a flat local map), Tag 01WM (an integral morphism is universally closed), Tag 0805 (blowing up commutes with flat base change), Tag 0806 (the universal property of blowing up), Tag 080A (blowing up in a product of two ideals), Tag 0CDR (Galois descent of quasi-coherent modules).
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHES. Used: 8.8.2 (morphisms of finite presentation over a limit) and 8.10.5 (properness and isomorphisms over a limit), in Lemma 12.13.8.
- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter II, Theorem 7.17 (a projective birational morphism to a quasi-projective variety is a blowup), and Chapter II, Section 7, for the projectivity of a blowup.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used through Theorem 2.1.4, for dimension at most 3.
- [Tem13] M. Temkin, J. Algebra 373 (2013). Used: Theorem 1.3.2 and Corollary 1.3.3, through Volume 5, Section 4.1, and Remark 12.10.20.
