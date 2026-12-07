---
title: A divisor budget for the fixed-supply regress
nodes: [SG000000BV, SG0000001J, SG000000CC, SG000000C9]
sources: [EGA4, Mat, Har, CLS, KKMS, KK05, Kat94, Niz06]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A divisor budget for the fixed-supply regress

Problem 12.58.26 asks for a property (W) of witnesses that forces finite call trees, and for a computation of the witnesses of Theorem 12.38.16 on toric inputs. This section answers the first part in a form that is both necessary and sufficient, and it tests the second part on three toric roots. The answer to the first part is a statement about divisors. Every edge of a call tree comes with a model over the base of the parent, its host model, and the base of the child is a local ring of this model. The exceptional divisors of the host model are exceptional over the parent and are not exceptional over the child. So a call tree is finite exactly when the host models of all its edges have, together, finitely many exceptional divisors. A supply whose host models take their exceptional divisors from one finite set of valuations of $K$, fixed at the root, has finite call trees, and every supply with finite trees has such a set. We call the set a budget. A budget is made of valuations of $K$, so it does not move with the coordinates of a node. This is necessary: a property of a node that is invariant under lattice isomorphisms and forces finite trees must fail at the root of $S_{\rm 2pt}$.

The results are these.

1. *Descent.* Let $\mathbf{N} \to \mathbf{C}$ be an edge of a call tree with host model $M$. Every valuation that is exceptional over the base of $\mathbf{C}$ is exceptional over the base of $\mathbf{N}$. The exceptional divisors of $M$ over the base of $\mathbf{N}$ are finitely many, there is at least one, and none of them is exceptional over the base of $\mathbf{C}$ (Lemma 12.64.3). Every edge has a host model (Lemma 12.64.5).
2. *Finite trees and divisors.* A call tree has finitely many nodes if and only if the set $\Delta(T)$ of the exceptional divisors of all its host models is finite, and then its height is at most $|\Delta(T)|$ (Theorem 12.64.6). This holds for every supply, every class of inputs and every characteristic. For $S_{\rm 2pt}$ the set is infinite, because the characteristic polynomial of $B$ is a Pisot polynomial (Lemma 12.64.7, Proposition 12.64.8). On toric inputs the set is a set of rays (Corollary 12.64.9).
3. *Budgets.* A supply that respects a budget at a member has a finite call tree there, of height at most the size of the budget, and a finite call tree has a least budget (Definition 12.64.10, Theorem 12.64.11). So $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C}')$ holds if and only if $S$ is total and respects a budget at every member (Corollary 12.64.12). This is a reformulation of the node, and the budget is the weakest property that forces finite trees (Remark 12.64.13).
4. *The candidates of Problem 12.58.26, part 1.* Witnesses that refine a fixed fan do not force finite trees, and witnesses that are coarsenings of a fixed fan do so only when the condition binds every fan that the supply builds (Proposition 12.64.14). A lattice-invariant property of nodes that forces finite trees must fail at $Q'$ for $S_{\rm 2pt}$ (Proposition 12.64.15). The condition that no singular face of a witness meets the relative interior of a regular cone of another witness forces $r = 1$ (Proposition 12.64.16). A descent of the multiset of indices forces finite trees, but it fails for the two supplies that we can compute (Proposition 12.64.17).
5. *Witnesses of Theorem 12.38.16 on toric inputs.* We fix explicit choices in the proof of Theorem 12.38.16 and a supply $S_{\rm N2a}$ built from them (Construction 12.64.18), and we prove that its choices are legal (Lemmas 12.64.19 to 12.64.21). On three roots, each computed witness is regular only at the cone of its valuation, with one exception, and the child of the first pair is not isomorphic to the root (Examples 12.64.22 and 12.64.23). So $S_{\rm N2a}$ does not repeat the self-similar path of Section 12.58 at depth 1. A budget for $S_{\rm N2a}$ at $Q'$ has at least 54 elements (Proposition 12.64.24). Termination of $S_{\rm N2a}$ is open (Problem 12.64.26).

The external inputs are Theorems 12.50.13, 12.50.17 and 12.50.19, Theorem 12.54.5 and Corollary 12.54.6, Theorem 12.38.16 and its proof, and the definitions and results of Section 12.58. We use the purity theorem of van der Waerden [EGA4, Corollaire 21.12.12], the theorems of Krull and Akizuki and of Auslander and Buchsbaum [Mat, Theorems 11.7 and 20.3], spreading out [EGA4, 8.8.2 and 8.10.5], standard toric facts from [CLS] and [KKMS], and the lattice lemma of Knaf and Kuhlmann [KK05, Lemma 4.2] through Lemma 12.38.10. Remark 12.64.25 uses [Kat94] and [Niz06] and is conditional. The numbers in Examples 12.64.22 and 12.64.23 and in Proposition 12.64.24 were computed by machine in exact arithmetic. The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts, with the corrections listed in the Status subsection. Nothing here is in Lean.

### Conventions

We keep the Conventions of Sections 12.50, 12.54, 12.56 and 12.58, and in particular supplies, call trees, stuck nodes and totality from Definition 12.58.1, and $\mathrm{N3c}^{\rm fix}$, $\mathrm{N2}^S$ and $\mathrm{Term}$ from Definition 12.58.24. We write $\mathbf{N}$ and $\mathbf{C}$ for nodes of a call tree, so that the letter $N$ is free for the integers of Theorem 12.38.16. For a node $\mathbf{N}$ with input $(X_{\mathbf{N}}, I_{\mathbf{N}}, s_{\mathbf{N}}, Y_{\mathbf{N}})$ we put $A_{\mathbf{N}} = \mathcal{O}_{X_{\mathbf{N}}, s_{\mathbf{N}}}$, a regular local ring of dimension 4, essentially of finite type over $k$, with fraction field $K$. In Section 12.58 a call tree is *finite* if it has finitely many nodes and no stuck node. Here most statements concern the number of nodes only, and we then say *has finitely many nodes*.

In toric statements we write $\mathbb{Z}^4$ for the lattice that Section 12.58 calls $N$, with dual lattice $M$, and we keep its notation $U_\sigma$, $x_\sigma$, $X_\Sigma$, $Y_\Sigma$, index, star and (T1) to (T4). For a nonzero $v \in \sigma_0 \cap \mathbb{Z}^4$ let $\nu_v$ be the monomial valuation with $\nu_v(\sum c_m x^m) = \min \{ \langle m, v \rangle : c_m \ne 0 \}$ on $k[M]$, extended to $K$. For $v$ with positive coordinates this is the valuation of Section 12.58. A *toric input* is an input whose base is the local ring at $x_\sigma$ of $U_\sigma$ for a regular cone $\sigma$ of dimension 4, with model $Y_\Sigma$ for a fan $\Sigma$ with support $\sigma$, and with a monomial ideal $I$ such that $I \mathcal{O}_{Y_\Sigma}$ is invertible. The root $Q'$ is a toric input, and every child of a toric input under a toric supply is again one, because the model of an input $D_t$ or $E_t$ is a blowup along its own ideal. On a toric model that dominates the model of a toric input, the good points are the regular points. A *ray* of a fan means its primitive generator.

### Exceptional divisors

**Definition 12.64.1 (divisorial and exceptional valuations).** Let $A$ be a regular local ring, essentially of finite type over $k$, with fraction field $K$.

1. A *divisorial valuation over $A$* is a discrete valuation ring $R$ with fraction field $K$ and $A \subseteq R$ such that $R$ is the localization at a maximal ideal of the integral closure of $\mathcal{O}_{M', \eta}$, for some integral scheme $M'$ of finite type over $\operatorname{Spec} A$ with function field $K$ and some point $\eta$ of codimension 1 of $M'$. The *center* of $R$ on $\operatorname{Spec} A$ is $\mathfrak{m}_R \cap A$.
2. $\mathrm{Exc}(A)$ is the set of divisorial valuations over $A$ whose center on $\operatorname{Spec} A$ has height at least 2.
3. Let $M$ be an integral scheme, projective and birational over $\operatorname{Spec} A$. Then $\mathrm{Div}_{\rm exc}(M / A)$ is the set of the localizations at maximal ideals of the integral closures of the rings $\mathcal{O}_{M, \eta}$, for the points $\eta$ of codimension 1 of $M$ whose image in $\operatorname{Spec} A$ has height at least 2.

We identify a valuation with its valuation ring. The ring $\mathcal{O}_{M', \eta}$ is a Noetherian local domain of dimension 1, so its integral closure is a Dedekind domain with finitely many maximal ideals by the theorem of Krull and Akizuki [Mat, Theorem 11.7], and its localizations are discrete valuation rings. So we do not need excellence here. An element $R$ of $\mathrm{Div}_{\rm exc}(M / A)$ dominates $\mathcal{O}_{M, \eta}$, so its center on $\operatorname{Spec} A$ is the image of $\eta$, and $\mathrm{Div}_{\rm exc}(M / A) \subseteq \mathrm{Exc}(A)$. These are the exceptional prime divisors of $M \to \operatorname{Spec} A$, counted with the branches of the normalization.

Status: definition.

Lean: none.

**Lemma 12.64.2 (the toric dictionary).** Let $\sigma$ be a regular cone of dimension 4, let $A$ be the local ring of $U_\sigma$ at $x_\sigma$, let $\Sigma$ be a fan with support $\sigma$, and put $M = X_\Sigma \times_{U_\sigma} \operatorname{Spec} A$.

1. $\mathrm{Div}_{\rm exc}(M / A) = \{ \nu_v : v \text{ a ray of } \Sigma \text{ that is not an edge of } \sigma \}$.
2. For a primitive $v \in \sigma \cap \mathbb{Z}^4$, the valuation $\nu_v$ is divisorial over $A$, and it lies in $\mathrm{Exc}(A)$ if and only if $v$ is not an edge of $\sigma$.
3. The map $v \mapsto \nu_v$ is injective on primitive vectors.

Status: proved here, given [CLS, Theorem 3.2.6, Lemma 3.3.21 and Proposition 4.1.2].

Lean: none.

*Proof.* Let $\rho$ be a ray of $\Sigma$ with generator $v$, and let $D_\rho$ be its orbit closure, a torus-invariant prime divisor of $X_\Sigma$. The order of vanishing of $x^m$ along $D_\rho$ is $\langle m, v \rangle$ [CLS, Proposition 4.1.2]. In a basis of $\mathbb{Z}^4$ whose first vector is $v$, the chart $U_\rho$ is $\mathbb{A}^1 \times \mathbb{G}_m^3$ and $D_\rho$ is the zero set of the first coordinate, so the order of vanishing of a Laurent polynomial is the least first coordinate of its exponents. So the valuation of $D_\rho$ is $\nu_v$. Let $\tau$ be the smallest face of $\sigma$ that contains $\rho$. By (T3) [CLS, Lemma 3.3.21] the generic point of $D_\rho$ maps to the generic point of the orbit closure of $\tau$ in $U_\sigma$, a prime of height $\dim \tau$, which specializes to $x_\sigma$ [CLS, Theorem 3.2.6]. So the generic point of $D_\rho$ is a point of codimension 1 of $M$, and its image has height at least 2 if and only if $\dim \tau \ge 2$, that is, if and only if $\rho$ is not an edge of $\sigma$. A prime divisor of $M$ that is not torus-invariant is not contained in the union of the $D_\rho$, so it meets the torus. The morphism $X_\Sigma \to U_\sigma$ is the identity on the torus, so the local ring of $M$ at the generic point of such a divisor is the local ring of $\operatorname{Spec} A$ at its image, and the image has height 1. The model $X_\Sigma$ is normal, so $\mathcal{O}_{M, \eta}$ is already a discrete valuation ring at every point $\eta$ of codimension 1. This proves part 1.

Part 2. If $v$ is not an edge of $\sigma$, let $\Sigma_v$ be the star subdivision of $\sigma$ at $v$ [CLS, Section 11.1]. Then $v$ is a ray of $\Sigma_v$, and part 1 gives $\nu_v \in \mathrm{Div}_{\rm exc} \subseteq \mathrm{Exc}(A)$. If $v$ is an edge of $\sigma$, then $\nu_v$ is the valuation of the divisor $D_v$ of $U_\sigma$, which is divisorial over $A$ with center of height 1. Part 3: $\nu_v(x^m) = \langle m, v \rangle$ for all $m \in M$ determines $v$, and two equivalent valuations with value group $\mathbb{Z}$ are equal. $\square$

**Lemma 12.64.3 (descent of exceptional valuations).** Let $A$ be a regular local ring, essentially of finite type over $k$, with fraction field $K$. Let $M$ be an integral scheme, projective and birational over $\operatorname{Spec} A$, let $t \in M$ be a point over the closed point of $\operatorname{Spec} A$, and put $B = \mathcal{O}_{M, t}$.

1. $\mathrm{Exc}(B) \subseteq \mathrm{Exc}(A)$.
2. $\mathrm{Div}_{\rm exc}(M / A) \cap \mathrm{Exc}(B) = \emptyset$.
3. $\mathrm{Div}_{\rm exc}(M / A)$ is finite, and it is not empty when $B \ne A$.

Status: proved here, given [EGA4, Corollaire 21.12.12, 8.8.2 and 8.10.5], [Mat, Theorems 11.7 and 20.3] and [Har, Chapter III, Exercise 11.2].

Lean: none.

*Proof.* Part 1. Let $R \in \mathrm{Exc}(B)$ with center $\mathfrak{q} = \mathfrak{m}_R \cap B$ of height at least 2. Since $A \to B$ is local, $A \subseteq R$, and the center of $R$ on $\operatorname{Spec} A$ is $\mathfrak{p} = \mathfrak{q} \cap A$. If $\mathfrak{p} = 0$, every nonzero element of $A$ is a unit of $R$, so $K \subseteq R$, which is absurd. If $\mathfrak{p}$ has height 1, then $A_{\mathfrak{p}}$ is a discrete valuation ring, because $A$ is normal, and $R$ dominates it. A discrete valuation ring is maximal for domination among the local subrings of $K$, so $R = A_{\mathfrak{p}}$. The elements of $A \setminus \mathfrak{p}$ are units of $R$, so they lie in $B \setminus \mathfrak{q}$, and $A_{\mathfrak{p}} \subseteq B_{\mathfrak{q}} \subseteq R = A_{\mathfrak{p}}$. Then $B_{\mathfrak{q}}$ has dimension 1, against $\operatorname{ht} \mathfrak{q} \ge 2$. So $\mathfrak{p}$ has height at least 2.

It remains to show that $R$ is divisorial over $A$. By definition $R$ is a localization of the integral closure of $\mathcal{O}_{M', \eta'}$ for an integral scheme $M'$ of finite type over $\operatorname{Spec} B$ with function field $K$ and a point $\eta'$ of codimension 1. The scheme $\operatorname{Spec} B$ is the limit of the affine open neighbourhoods of $t$ in $M$. So $M'$ spreads out to a scheme $M''$ of finite type over an affine open neighbourhood $V$ of $t$, with $M'' \times_V \operatorname{Spec} B \cong M'$ [EGA4, 8.8.2 and 8.10.5]. The morphism $M' \to M''$ is a limit of open immersions, so $\mathcal{O}_{M'', \eta'} = \mathcal{O}_{M', \eta'}$. This ring is a domain, so $\eta'$ lies on exactly one irreducible component of $M''$ and is not in the closed support of the nilradical. We replace $M''$ by an open neighbourhood of $\eta'$ that misses the other components and this support. Then $M''$ is integral, its generic point is a generization of $\eta'$, so its function field is $K$, and $\eta'$ has codimension 1. Since $V$ is of finite type over $\operatorname{Spec} A$, so is $M''$. So $R$ is divisorial over $A$, and $R \in \mathrm{Exc}(A)$.

Part 2. Let $R \in \mathrm{Div}_{\rm exc}(M / A)$, a localization of the integral closure of $\mathcal{O}_{M, \eta}$ with $\eta$ of codimension 1, and assume $R \in \mathrm{Exc}(B)$. Then $B \subseteq R$, and $\mathfrak{q} = \mathfrak{m}_R \cap B$ is a point of $\operatorname{Spec} B$, which we view as a point of $M$ with local ring $B_{\mathfrak{q}}$. The ring $R$ dominates $B_{\mathfrak{q}}$ and $\mathcal{O}_{M, \eta}$. The scheme $M$ is separated, so the center of $R$ on $M$ is unique, and $\mathfrak{q} = \eta$. Then $\mathfrak{q}$ has height 1, a contradiction.

Part 3. Let $f \colon M \to \operatorname{Spec} A$ be the structure morphism, and let $\mathrm{Ex} \subseteq M$ be the set of points at which $f$ is not a local isomorphism. It is closed. Assume $B \ne A$. Then $\mathrm{Ex}$ is not empty. Otherwise $f$ is a local isomorphism at every point, so it is quasi-finite, and since it is proper it is finite [Har, Chapter III, Exercise 11.2]. Then $M = \operatorname{Spec} C$ with $A \subseteq C \subseteq K$ and $C$ finite over $A$. Since $A$ is normal, $C = A$, and $B = A$ because $t$ lies over the closed point.

The local rings of $\operatorname{Spec} A$ are regular, hence factorial [Mat, Theorem 20.3]. By the purity theorem of van der Waerden, a birational morphism of finite type from an integral scheme to a locally factorial integral scheme has an exceptional set of pure codimension 1 [EGA4, Corollaire 21.12.12]. The morphism $f$ is separated and of finite type, $M$ is integral and $f$ is birational, so every irreducible component of $\mathrm{Ex}$ has codimension 1 in $M$. Let $\eta$ be the generic point of one, and let $\mathfrak{p} = f(\eta)$. If $\mathfrak{p} = 0$, then $\mathcal{O}_{M, \eta}$ contains $K$, so $\eta$ is the generic point of $M$, which is absurd. If $\mathfrak{p}$ has height 1, then $\mathcal{O}_{M, \eta}$ is a local subring of $K$ that dominates the discrete valuation ring $A_{\mathfrak{p}}$, so it equals $A_{\mathfrak{p}}$. Two schemes of finite type over $A$ with isomorphic local rings at corresponding points are isomorphic near these points [EGA4, 8.8.2], so $f$ is a local isomorphism at $\eta$, and $\eta \notin \mathrm{Ex}$, which is absurd. So $\mathfrak{p}$ has height at least 2, and the localizations of the integral closure of $\mathcal{O}_{M, \eta}$ lie in $\mathrm{Div}_{\rm exc}(M / A)$. There is at least one, so $\mathrm{Div}_{\rm exc}(M / A) \ne \emptyset$.

Finiteness holds for every $B$. A point $\eta$ of codimension 1 of $M$ with image of height at least 2 is not a point where $f$ is a local isomorphism, because $\dim \mathcal{O}_{M, \eta} = 1 < 2 \le \dim A_{f(\eta)}$. So $\eta \in \mathrm{Ex}$, and since $\eta$ has codimension 1 and every component of $\mathrm{Ex}$ has codimension 1, $\eta$ is the generic point of a component. The scheme $M$ is Noetherian, so $\mathrm{Ex}$ has finitely many components, and each $\eta$ gives finitely many valuations [Mat, Theorem 11.7]. $\square$

**Remark 12.64.4 (the blowup form).** When $M$ is in blowup form over $\operatorname{Spec} A$, part 3 also follows without purity. Then $M = \mathrm{Bl}_J \operatorname{Spec} A$ for one ideal $J$, since a composite of blowups over an affine base is a blowup. As $A$ is factorial, $J = g J'$ with $g \in A$ and $\operatorname{ht} J' \ge 2$, and $\mathrm{Bl}_J = \mathrm{Bl}_{J'}$. If $B \ne A$, then $J' \ne A$, and the components of the Cartier divisor $V(J' \mathcal{O}_M)$ are points of codimension 1 with image in $V(J')$, of height at least 2. The purity argument is needed for the host model $V_2^+$ of Corollary 12.54.6, which need not be in blowup form.

Status: proved here, given [Mat, Theorem 20.3].

Lean: none.

**Lemma 12.64.5 (host models).** Let $S$ be a supply, let $T$ be one of its call trees, and let $\mathbf{N} \to \mathbf{C}$ be an edge of $T$. Let $M_{\mathbf{N}\mathbf{C}}$ be:

- the model $M_0$ of the pair, if $\mathbf{C}$ is a $D$-child of the Step 2 call;
- the model $V_2^+$ of Theorem 12.54.5, if $\mathbf{C}$ is a $D$-child of the call in Corollary 12.54.6;
- the model $M_1$ of the pair, if $\mathbf{C}$ is an input $E_t$;
- the model $V_2$, if $\mathbf{C}$ is a $D$-child of the Step 5 call.

Here the pair is $(W_j, M_{j+1})$ in the notation of the proof of Theorem 12.50.5, part 1, written $(M_0, M_1)$ as in Construction 12.50.6. Then $M_{\mathbf{N}\mathbf{C}}$ is integral, projective and birational over $\operatorname{Spec} A_{\mathbf{N}}$, and $A_{\mathbf{C}} = \mathcal{O}_{M_{\mathbf{N}\mathbf{C}}, t}$ for a closed point $t$ over $s_{\mathbf{N}}$, with $A_{\mathbf{C}} \ne A_{\mathbf{N}}$. We call $M_{\mathbf{N}\mathbf{C}}$ the *host model* of the edge.

Status: proved here, given Theorems 12.50.13, 12.50.17 and 12.50.19, Theorem 12.54.5 and Corollary 12.54.6.

Lean: none.

*Proof.* Each of the four models is the model of an SP-datum or of the pair: $(M_0, U_0, L)$ in Step 2, $(V_2^+, \mathrm{Good}(V_2^+), \mathfrak{K} \mathcal{O})$ in Corollary 12.54.6, the datum of Step 5 on $V_2$, and $(M_1, U_1, \mathcal{K}|_{U_1})$ in Theorem 12.50.17. Each is an input over $Y_{\mathbf{N}}$; for $V_2^+$ this is part 4 of Theorem 12.54.5, which also gives that $V_2^+$ is integral and normal. So each is integral, projective and birational over $Y_{\mathbf{N}}$, hence over $\operatorname{Spec} A_{\mathbf{N}}$. Theorem 12.50.13 gives the base ring $\mathcal{O}_{U^\circ, t} = \mathcal{O}_{M, t}$ of $D_t$ for the model $M$ of its SP-datum, with $t$ a closed point of $U_s$, and says that it strictly dominates $A_{\mathbf{N}}$. Theorem 12.50.17 gives the base ring $\mathcal{O}_{U_1^\circ, t} = \mathcal{O}_{M_1, t}$ of $E_t$, with $t \in F_1$ a closed point of $M_1$ over $s_{\mathbf{N}}$, and Theorem 12.50.19 says that it strictly dominates $A_{\mathbf{N}}$. $\square$

So no composite model over an intermediate node is needed.

### Finite trees and exceptional divisors

For a call tree $T$ put
$$\Delta(T) = \bigcup_{\mathbf{N} \to \mathbf{C}} \mathrm{Div}_{\rm exc}(M_{\mathbf{N}\mathbf{C}} / A_{\mathbf{N}}),$$
the union over all edges of $T$.

**Theorem 12.64.6 (finite trees are finite sets of divisors).** Let $S$ be a supply on a class $\mathcal{C}'$, let $\mathbf{Y} \in \mathcal{C}'$, and let $T = T_S(\mathbf{Y})$.

1. For every edge $\mathbf{N} \to \mathbf{C}$ of $T$, the set $\Delta(T) \cap \mathrm{Exc}(A_{\mathbf{C}})$ is a proper subset of $\Delta(T) \cap \mathrm{Exc}(A_{\mathbf{N}})$, and the difference contains $\mathrm{Div}_{\rm exc}(M_{\mathbf{N}\mathbf{C}} / A_{\mathbf{N}})$.
2. $T$ has finitely many nodes if and only if $\Delta(T)$ is finite. In that case every path from the root has at most $|\Delta(T)|$ edges, so the height of $T$ is at most $|\Delta(T)|$.

The theorem holds for every supply, every class of inputs and every field $k$.

Status: proved here, given Lemmas 12.64.3 and 12.64.5 and Lemma 12.58.3.

Lean: none.

*Proof.* Part 1. By Lemma 12.64.5 and Lemma 12.64.3, part 1, $\mathrm{Exc}(A_{\mathbf{C}}) \subseteq \mathrm{Exc}(A_{\mathbf{N}})$, so the first set lies in the second. By definition, and since $\mathrm{Div}_{\rm exc} \subseteq \mathrm{Exc}$, the set $\mathrm{Div}_{\rm exc}(M_{\mathbf{N}\mathbf{C}} / A_{\mathbf{N}})$ lies in $\Delta(T) \cap \mathrm{Exc}(A_{\mathbf{N}})$. By Lemma 12.64.3, part 2, it misses $\mathrm{Exc}(A_{\mathbf{C}})$, and by part 3, with $A_{\mathbf{C}} \ne A_{\mathbf{N}}$, it is not empty.

Part 2. If $T$ has finitely many nodes, $\Delta(T)$ is a finite union of sets that are finite by Lemma 12.64.3, part 3. Conversely, if $\Delta(T)$ is finite, then $\mu(\mathbf{N}) = |\Delta(T) \cap \mathrm{Exc}(A_{\mathbf{N}})|$ is a natural number, at most $|\Delta(T)|$, that drops by at least 1 along every edge by part 1. So every path from the root has at most $|\Delta(T)|$ edges. By Lemma 12.58.3 every node has finitely many children, so by the lemma of König $T$ has finitely many nodes. $\square$

The measure $\mu$ counts valuations of $K$, which do not depend on the coordinates of a node. Proposition 12.64.15 shows that this is necessary. In words, an infinite call tree is the same thing as a supply that keeps creating new exceptional divisors.

**Lemma 12.64.7 (a Pisot polynomial).** The polynomial $p(x) = x^4 - x^3 - x^2 - x - 1$ of Lemma 12.58.14 is a Pisot polynomial: its root $l > 1$ is real, and its other three roots have modulus less than 1. In particular no root of $p$ is a root of unity.

Status: proved here.

Lean: none.

*Proof.* Let the roots be $l, \lambda_2, \lambda_3, \lambda_4$. By the relations between roots and coefficients, $\sum \lambda_i = 1$ and $\sum_{i < j} \lambda_i \lambda_j = -1$, so $\sum \lambda_i^2 = 1 + 2 = 3$. By the rule of signs of Descartes, $p$ has exactly one positive root, and $p(1.927) < 0$ (Lemma 12.58.14), so $l > 1.927$. If all roots were real, then $\sum \lambda_i^2 \ge l^2 > 1.927^2 > 3.71 > 3$, which is false. Now $p(-1) = 1 > 0 > -1 = p(0)$, so $p$ has a negative root $\mu$, and the roots are $l$, $\mu$ and a pair $\lambda, \bar\lambda$ of complex conjugate roots. We have $p(-0.52) < 0$: indeed $0.52^4 + 0.52^3 - 0.52^2 + 0.52 - 1 < 0.074 + 0.141 - 0.270 + 0.520 - 1 < 0$. So $-1 < \mu < -0.52$. The product of the roots is $p(0) = -1$, so $l \mu |\lambda|^2 = -1$ and $|\lambda|^2 = 1 / (l |\mu|) < 1 / (1.927 \cdot 0.52) < 1$. So $|\mu| < 1$ and $|\lambda| < 1$. A root of unity has modulus 1, so no root of $p$ is one. $\square$

**Proposition 12.64.8 (the divisors of $S_{\rm 2pt}$).** Let $T = T_{S_{\rm 2pt}}(Q')$, the infinite path $\mathbf{N}_0, \mathbf{N}_1, \dots$ of Theorem 12.58.13 (where the nodes are written $N_n$).

1. Under the regular rule, the host model of $\mathbf{N}_n \to \mathbf{N}_{n+1}$ is the transport of $M_b$, and $\nu_{B^n w_{G''}} \in \Delta(T)$. The vectors $B^n w_{G''}$, $n \ge 0$, are pairwise distinct.
2. Under the named rule, the host model of $\mathbf{N}_n \to \mathbf{N}_{n+1}$ is the transport of $M_a$, and $\nu_{C^n w_{G'}} \in \Delta(T)$. The vectors $C^n w_{G'}$, $n \ge 0$, are pairwise distinct.

So $\Delta(T)$ is infinite, as Theorem 12.64.6 predicts.

Status: proved here, given Theorem 12.58.13, Lemma 12.58.14 and Remark 12.58.16.

Lean: none.

*Proof.* Part 1. By Theorem 12.58.13, part 1, $\mathbf{N}_{n+1}$ is the input $E_{t'}$ of $\mathbf{N}_n$, so the host model is the model $M_1 = M_b$ of the pair, transported to $\mathbf{N}_n$. In the coordinates of the root, the decoration of $\mathbf{N}_n$ is the chart of $B^n$, so this host model is $Y_{B^n \Sigma_b}$ near the fibre over the fixed point of $\sigma_n = B^n(\sigma_0)$. The vector $w_{G''} = (2, 3, 3, 5)$ is a ray of $\Sigma_b$ and not an edge of $\sigma_0$, so $B^n w_{G''}$ is a ray of $B^n \Sigma_b$ and not an edge of $\sigma_n$. Lemma 12.64.2, part 1, at the node $\mathbf{N}_n$ gives $\nu_{B^n w_{G''}} \in \Delta(T)$. If $B^i w_{G''} = B^j w_{G''}$ with $i < j$, then $v = B^i w_{G''} \ne 0$ satisfies $B^{j - i} v = v$, so some eigenvalue of $B$ is a root of unity. This contradicts Lemma 12.64.7.

Part 2. By Theorem 12.58.13, part 2, $\mathbf{N}_{n+1}$ is the $D$-child $D_{t''}$ of the Step 2 call, so the host model is $M_0 = M_a$, and its ray $w_{G'} = (2, 2, 3, 1)$ is not an edge of $\sigma_0$. As in part 1, $\nu_{C^n w_{G'}} \in \Delta(T)$. The characteristic polynomial $q$ of $C$ is irreducible over $\mathbb{Q}$ and has a root $\mu > 2.59$ (Remark 12.58.16). If $q$ had a root of unity $\zeta$ as a root, then $q$ would be the minimal polynomial of $\zeta$ over $\mathbb{Q}$, all its roots would be conjugates of $\zeta$ and have modulus 1, against $\mu > 1$. So the vectors $C^n w_{G'}$ are pairwise distinct, by the argument of part 1. By Lemma 12.64.2, part 3, distinct vectors give distinct valuations. $\square$

**Corollary 12.64.9 (the toric form).** Let $S$ be a supply on a class of toric inputs whose Theorem A rule gives $F = \emptyset$ at every SP-datum. Write all fans in the coordinates of the root $\mathbf{Y}$, with base cone $\sigma_0$. Then $S$ calls no $D$-children, and the host models are the witnesses $M_{j+1}$ of the pairs that have a child. Let $\mathrm{Rays}(T)$ be the set of the rays of all these host witnesses at all nodes of $T = T_S(\mathbf{Y})$.

1. If $T$ has at least one edge, then $\Delta(T) = \{ \nu_v : v \in \mathrm{Rays}(T) \setminus \{e_1, \dots, e_4\} \}$, and $e_1, \dots, e_4 \in \mathrm{Rays}(T)$.
2. $T$ has finitely many nodes if and only if $\mathrm{Rays}(T)$ is finite, and then the height of $T$ is at most $|\mathrm{Rays}(T)| - 4$.
3. Along every edge $\mathbf{N} \to \mathbf{C}$ the host witness $M$ has a ray in $\sigma_{\mathbf{N}}$ that is not an edge of $\sigma_{\mathbf{N}}$ and is not in $\sigma_{\mathbf{C}}$ unless it is an edge of $\sigma_{\mathbf{C}}$.

Such Theorem A rules exist on toric SP-data: refine by the normal fan of the monomial ideal, and then resolve by star subdivisions at singular cones [CLS, Theorem 11.1.9], as in the regular rule of Construction 12.58.9.

Status: proved here, given Theorem 12.64.6 and Lemma 12.64.2.

Lean: none.

*Proof.* With $F = \emptyset$ at every SP-datum there are no $D$-children, so every edge is an input $E_t$ with host model $M_1 = M_{j+1}$ (Lemma 12.64.5). Part 1. By Lemma 12.64.2 at each node, $\Delta(T)$ is the set of the $\nu_v$ for the rays $v$ of host witnesses at $\mathbf{N}$ that are not edges of $\sigma_{\mathbf{N}}$. The base cone of a child is a maximal cone of a host witness at its parent, so by induction every edge of every $\sigma_{\mathbf{N}}$ is one of $e_1, \dots, e_4$ or a ray of a host witness at an ancestor that is not an edge of the base cone there. The root has a child, so a host witness at the root subdivides $\sigma_0$ and contains $e_1, \dots, e_4$. By Lemma 12.64.3, part 1, $\Delta(T) \subseteq \mathrm{Exc}(A_{\mathbf{Y}})$, which contains no $\nu_{e_i}$ (Lemma 12.64.2, part 2). Part 2 follows from part 1 and Theorem 12.64.6.

Part 3 is a direct toric proof of the drop in Theorem 12.64.6. The input $Y_{\mathbf{N}}$ is not good, so its fan is not the fan of the faces of $\sigma_{\mathbf{N}}$. A subdivision of a simplicial cone of dimension 4 whose rays are only its 4 edges is trivial (Exercise 3). So $Y_{\mathbf{N}}$ has a ray $v$ that is not an edge of $\sigma_{\mathbf{N}}$, and $M$ refines $Y_{\mathbf{N}}$, so $v$ is a ray of $M$. The cone $\sigma_{\mathbf{C}}$ is a cone of $M$, and a ray of $M$ that lies in a cone of $M$ is an edge of that cone. $\square$

### Budgets

**Definition 12.64.10 (budgets).** Let $S$ be a supply on a class $\mathcal{C}'$ and let $\mathbf{Y} \in \mathcal{C}'$. A *budget at $\mathbf{Y}$* is a finite set $\mathcal{B} \subseteq \mathrm{Exc}(A_{\mathbf{Y}})$. For a node $\mathbf{N}$ of $T_S(\mathbf{Y})$ put $\mathcal{B}_{\mathbf{N}} = \mathcal{B} \cap \mathrm{Exc}(A_{\mathbf{N}})$. The supply $S$ *respects* $\mathcal{B}$ at $\mathbf{Y}$ if for every edge $\mathbf{N} \to \mathbf{C}$ of $T_S(\mathbf{Y})$:

- (W1) $\mathrm{Div}_{\rm exc}(M_{\mathbf{N}\mathbf{C}} / A_{\mathbf{N}}) \subseteq \mathcal{B}_{\mathbf{N}}$.

The budget passes to the children by the rule

- (W2) $\mathcal{B}_{\mathbf{C}} = \mathcal{B}_{\mathbf{N}} \cap \mathrm{Exc}(A_{\mathbf{C}})$,

which holds by Lemma 12.64.3, part 1. So if $S$ respects $\mathcal{B}$ at $\mathbf{Y}$, it respects $\mathcal{B}_{\mathbf{N}}$ at every node $\mathbf{N}$, for the subtree at $\mathbf{N}$.

Status: definition.

Lean: none.

**Theorem 12.64.11 (budgets force finite trees).** Let $S$ be a supply on $\mathcal{C}'$ and $\mathbf{Y} \in \mathcal{C}'$.

1. If $S$ respects a budget $\mathcal{B}$ at $\mathbf{Y}$, then $T_S(\mathbf{Y})$ has finitely many nodes, and the subtree at each node $\mathbf{N}$ has height at most $|\mathcal{B}_{\mathbf{N}}|$.
2. If $T = T_S(\mathbf{Y})$ has finitely many nodes, then $\Delta(T)$ is a budget at $\mathbf{Y}$, $S$ respects it, and every budget that $S$ respects at $\mathbf{Y}$ contains it.

Status: proved here, given Theorem 12.64.6.

Lean: none.

*Proof.* Part 1. By (W1), $\Delta(T) \subseteq \mathcal{B}$, so $\Delta(T)$ is finite and Theorem 12.64.6 applies. Along an edge $\mathbf{N} \to \mathbf{C}$ the nonempty set $\mathrm{Div}_{\rm exc}(M_{\mathbf{N}\mathbf{C}} / A_{\mathbf{N}})$ lies in $\mathcal{B}_{\mathbf{N}}$ and misses $\mathcal{B}_{\mathbf{C}}$ (Lemma 12.64.3, parts 2 and 3), so $|\mathcal{B}_{\mathbf{C}}| < |\mathcal{B}_{\mathbf{N}}|$. Part 2. $\Delta(T)$ is finite by Theorem 12.64.6, and it lies in $\mathrm{Exc}(A_{\mathbf{Y}})$ because $\mathrm{Div}_{\rm exc}(M_{\mathbf{N}\mathbf{C}} / A_{\mathbf{N}}) \subseteq \mathrm{Exc}(A_{\mathbf{N}}) \subseteq \mathrm{Exc}(A_{\mathbf{Y}})$ by Lemma 12.64.3, part 1, along the path from the root. Condition (W1) for $\Delta(T)$ is its definition, and (W1) for any $\mathcal{B}$ says that $\mathcal{B}$ contains every set in the union that defines $\Delta(T)$. $\square$

**Corollary 12.64.12 (the node in budget form).** Let $S$ be a supply on a class $\mathcal{C}'$ that is closed under the descendants that $S$ calls. Let $\mathrm{N3c}^{\rm div}(K, S, \mathcal{C}')$ be the statement: $S$ is total on $\mathcal{C}'$, and at every $\mathbf{Y} \in \mathcal{C}'$ the supply $S$ respects some budget. Then $\mathrm{N3c}^{\rm div}(K, S, \mathcal{C}')$ holds if and only if $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C}')$ holds, so if and only if $\mathrm{N2}^S(\mathcal{C}')$ holds and $S$ respects a budget at every member.

Status: proved here, given Theorem 12.64.11 and Proposition 12.58.25.

Lean: none.

*Proof.* By Theorem 12.64.11, $S$ respects a budget at $\mathbf{Y}$ if and only if $T_S(\mathbf{Y})$ has finitely many nodes. So the condition on budgets is $\mathrm{Term}(S, \mathcal{C}')$, and Proposition 12.58.25, part 3, gives the claim. $\square$

So the budget form is a reformulation of $\mathrm{N3c}^{\rm fix}$ and not a weaker node. It holds in every characteristic and needs no toric or log structure. It changes the question from "does the recursion stop" to "does the supply create only finitely many exceptional divisors of $K$ over the root".

**Remark 12.64.13 (the weakest such property).** Let (W) be any property of a supply at a member such that $T_S(\mathbf{Y})$ has finitely many nodes whenever $S$ has (W) at $\mathbf{Y}$. By Theorem 12.64.11, part 2, if $S$ has (W) at $\mathbf{Y}$, then $S$ respects a budget at $\mathbf{Y}$. So respecting a budget is the weakest property that forces finite call trees: every such property implies it along the trees it controls. The statement is close to a tautology. Its content is the form of the obstruction: a proof of $\mathrm{Term}(S)$ must bound the exceptional divisors that $S$ creates over the root by one finite set of valuations of $K$, for example from data at the root. A supply whose witness at each member is a repair has $r = 1$, no children and the empty budget, so for a supply that may consult a repair the budget condition is empty, and it has content only for a named supply.

Status: proved here, given Theorem 12.64.11.

Lean: none.

### The candidates of Problem 12.58.26

All supplies in this subsection are on classes of toric inputs, and all fans are written in the coordinates of the root, with base cone $\sigma_0$.

**Proposition 12.64.14 (fixed fans).** Let $S$ be a supply on a class of toric inputs whose models are all toric, and let $\mathbf{Y}$ be a member with fan $\Sigma_{\mathbf{Y}}$.

1. Every witness at every node $\mathbf{N}$ of $T_S(\mathbf{Y})$ refines the restriction of $\Sigma_{\mathbf{Y}}$ to $\sigma_{\mathbf{N}}$. So the condition "all witnesses refine one fixed fan" holds for every such supply, including $S_{\rm 2pt}$, whose tree is infinite, and it does not force finite trees.
2. Let $\Sigma$ be a fan with support $\sigma_0$. Assume that every fan that $S$ builds at every node of $T_S(\mathbf{Y})$ (the witnesses, the outputs of Theorem A, the models $V_2$ and $V_2^+$) has all its rays in $\mathrm{rays}(\Sigma)$. Then $\Delta(T) \subseteq \{ \nu_v : v \in \mathrm{rays}(\Sigma) \setminus \{e_1, \dots, e_4\} \}$, and $T_S(\mathbf{Y})$ has finitely many nodes and height at most $|\mathrm{rays}(\Sigma)| - 4$.
3. Assume that $\Sigma$ is regular, that $Y_\Sigma$ is an input over $Y$ in blowup form, and that $\Sigma$ refines every witness at the root. Then $Y_\Sigma$ is a repair of $\mathbf{Y}$ in blowup form. For every pair at the root, $V_2 = Y_\Sigma$ is a choice in Step 2 in the wide sense with $F_1 = \emptyset$, and with a Theorem A rule that gives $F = \emptyset$ the root has no child.

Status: proved here, given Theorem 12.64.6 and Lemma 12.64.2.

Lean: none.

*Proof.* Part 1. By induction on the depth. The fan of $Y_{\mathbf{Y}}$ is $\Sigma_{\mathbf{Y}}$. A witness at $\mathbf{N}$ is a blowup of $Y_{\mathbf{N}}$, so it refines the fan of $Y_{\mathbf{N}}$. The model of a child $E_t$ is $V_2$ near $t$, and $V_2$ dominates $M_1$, which dominates $Y_{\mathbf{N}}$. The model of a child $D_t$ is an output of Theorem A on an open set of a model that dominates $Y_{\mathbf{N}}$. So the fan of every child input refines the restriction of the fan of $Y_{\mathbf{N}}$ to the child cone. For $S_{\rm 2pt}$ the tree is infinite by Theorem 12.58.13.

Part 2. Each host model is one of the fans that $S$ builds, so by Lemma 12.64.2 every element of $\Delta(T)$ is $\nu_v$ for a ray $v$ of $\Sigma$, and $v$ is not an $e_i$ because $\Delta(T) \subseteq \mathrm{Exc}(A_{\mathbf{Y}})$. Theorem 12.64.6 gives the rest.

Part 3. $Y_\Sigma$ is regular, it dominates a witness, on which $I$ is invertible, and it is in blowup form, so it is good, and it is a repair in blowup form. It dominates $M_0$ and $M_1$ of every pair at the root, and $\pi^{-1}(U_0)$ is good because all of $Y_\Sigma$ is good. So it is a choice in the wide sense, and its bad image $F_1$ is empty. With $F = \emptyset$ at every SP-datum there are no $D$-children either. $\square$

The hypothesis of part 2 must bind every fan that $S$ builds, not only the witnesses. The input of a child $E_t$ is $V_2$ near $t$, and every witness at the child refines it, so it contains the rays that the Theorem A rule and the choice of $V_2$ add. A bound on the rays of the witnesses alone does not pass to the children. With this hypothesis, part 2 is the condition (W1) for the budget $\{ \nu_v : v \in \mathrm{rays}(\Sigma) \setminus \{e_1, \dots, e_4\} \}$. Part 3 shows that with a regular $\Sigma$ the condition presupposes a repair. A version that does not collapse would need witnesses that are coarsenings of $\Sigma$ but are not good.

**Proposition 12.64.15 (transport).** Let $\Phi$ be a property of a node of a call tree of a supply on toric inputs, together with all the data that the supply uses at the node (input, witnesses, cover, and the choices of Definition 12.58.1). Assume that $\Phi$ is invariant under lattice isomorphisms: if a lattice isomorphism carries a node with its data to another node with its data, then $\Phi$ holds at both or at neither. Assume that $\Phi$ forces finite trees: for every supply $S$ on toric inputs and every member $\mathbf{Y}$, if $\Phi$ holds at every node of $T_S(\mathbf{Y})$, then $T_S(\mathbf{Y})$ has finitely many nodes. Then $\Phi$ fails at $Q'$ for $S_{\rm 2pt}$, under either Theorem A rule. The same holds at the root of every self-similar supply, that is, a supply $S$ and member $\mathbf{Y}$ such that some proper descendant of $\mathbf{Y}$, with the data of $S$ at it and at its descendants, is the transport of $\mathbf{Y}$ with the data of $S$ at it and at its descendants.

Status: proved here, given Theorem 12.58.13.

Lean: none.

*Proof.* Suppose $\Phi$ holds at $Q'$ for $S_{\rm 2pt}$. In the proof of Theorem 12.58.13, the node $\mathbf{N}_{n+1}$ with its data is the transport of $\mathbf{N}_n$ with its data, by the lattice isomorphism $B$ or $C$, because the supply at a member of $\mathcal{C}_{Q'}$ is the transport along the decoration. So $\Phi$ holds at every node of the tree, which is infinite. This contradicts the assumption on $\Phi$. For a self-similar supply the same induction gives an infinite path of transports of $\mathbf{Y}$. $\square$

Lattice-invariant properties that force finite trees exist. The property "the input is good" forces height 0. So does "every pair at the node has $F_1 = \emptyset$", for a supply whose Theorem A rule gives $F = \emptyset$. Both fail at $Q'$ for $S_{\rm 2pt}$, as the proposition requires. So a working condition (W) must either refer to data that is not transported, such as the root or valuations of $K$, or fail at $Q'$ for $S_{\rm 2pt}$. A budget refers to valuations of $K$: the set $\mathcal{B}_{\mathbf{N}}$ shrinks along every edge, so the decorated child is never the transport of the decorated parent, and $S_{\rm 2pt}$ respects no budget at $Q'$ (Proposition 12.64.8).

**Proposition 12.64.16 (singular faces inside regular cones).** At a node $\mathbf{N}$ of a call tree of a supply on toric inputs, let $M_1, \dots, M_r$ be the witnesses of the cover. Assume that for $i \ne j$ no singular face of $M_i$ meets the relative interior of a regular cone of $M_j$. Then every $M_i$ is good, and a minimal subcover has $r = 1$.

Status: proved here, given (T3).

Lean: none.

*Proof.* Every $M_i$ is an isomorphism over $Y^*_{\mathbf{N}}$, and $Y^*_{\mathbf{N}}$ is good by (H2). A face of $M_i$ in the boundary of $\sigma_{\mathbf{N}}$ corresponds to an orbit that does not map to $s_{\mathbf{N}}$, so it lies over $Y^*_{\mathbf{N}}$ and is regular. Let $f$ be a singular face of $M_i$, and let $p$ be a primitive lattice point in the relative interior of $f$. Then $p$ lies in the interior of $\sigma_{\mathbf{N}}$, so $\nu_p$ is centered at $s_{\mathbf{N}}$ and is a point of $\mathcal{V}_s$. The open sets $G(M_j)$ cover $\mathcal{V}_s$, so some $M_j$ is good at $\nu_p$. By (T3) the center of $\nu_p$ on $M_j$ is the orbit of the smallest cone $g$ of $M_j$ that contains $p$, so $p$ lies in the relative interior of $g$, and $g$ is regular. If $j = i$, then $g = f$, which is singular. So $j \ne i$, and $f$ meets the relative interior of the regular cone $g$ of $M_j$, against the assumption. So no $M_i$ has a singular face. Then each $M_i$ is regular, $I$ is invertible on it, and it is good, so $G(M_1) = \mathcal{V}_s$. $\square$

So in this reading the condition is the existence of a good witness, and the tree has height 0. The weaker reading, that no singular cone of $M_i$ is *contained* in a regular cone of $M_j$, allows singular cones that cross the boundary of a regular cone of another witness. Whether it forces finite trees is open. It is invariant under transport, so by Proposition 12.64.15 it can force finite trees only if it fails for every self-similar supply. $S_{\rm 2pt}$ fails it: the singular cone $\tau_a$ of $M_a$ lies in $\sigma'$, a regular maximal cone of $M_b$.

**Proposition 12.64.17 (the multiset of indices).** Let $\iota$ assign to each toric input the finite multiset of the indices of the singular simplicial faces of its fan. Order finite multisets of positive integers by the multiset order of Dershowitz and Manna. If $\iota(\mathbf{C}) < \iota(\mathbf{N})$ for every edge $\mathbf{N} \to \mathbf{C}$ of $T_S(\mathbf{Y})$, then $T_S(\mathbf{Y})$ has finitely many nodes. For $S_{\rm 2pt}$ the multiset is $\{2\}$ at every node. For $S_{\rm N2a}$ of Construction 12.64.18 it grows along the first edge at $Q'$, from $\{2\}$ to a multiset with 53 elements that contains 140.

Status: proved here, given Lemma 12.58.3; the values for $S_{\rm N2a}$ are computed (Example 12.64.23).

Lean: none.

*Proof.* The multiset order on finite multisets over a well-founded order is well-founded (Exercise 5). So every path from the root is finite, and Lemma 12.58.3 with the lemma of König gives finitely many nodes. For $S_{\rm 2pt}$ every node is a transport of $Q'$, whose only singular face is $\tau$, of index 2. A multiset that contains an element larger than 2 is larger than $\{2\}$. $\square$

Neither supply that we can compute has the property, so it does not help with Problem 12.58.26, part 3.

### The witnesses of Theorem 12.38.16 on toric inputs

We now fix explicit choices in the proof of Theorem 12.38.16 at monomial valuations of toric inputs. Throughout, the node has base cone $\sigma = \operatorname{cone}(e_1, \dots, e_4)$ in its own coordinates $x_1, \dots, x_4$, its input has the fan $\Sigma$, and all exponents are written in the coordinates $x$. The monomial valuations used are the *flag valuations*: for $v_1$ a lattice point in the interior of $\sigma$, let $i_2 < i_3 < i_4$ be the first indices such that $v_1, e_{i_2}, e_{i_3}, e_{i_4}$ is a basis of $\mathbb{Q}^4$, and let $\nu = \nu[v_1]$ be the valuation with
$$\nu(x^m) = (\langle m, v_1 \rangle, m_{i_2}, m_{i_3}, m_{i_4}) \in \mathbb{Z}^4$$
in the lexicographic order, extended to polynomials by the minimum and to $K$ by quotients. It has rank 4 and rational rank 4, and residue field $k$, so (Abh), (Res) and (Sep) hold. Condition (C) holds because the first coordinate of $\nu(x_i)$ is positive for every $i$, so a multiple of $\nu(x_i)$ exceeds any given value. Let $c$ be the cone of $\Sigma$ that contains the center of $\nu$, that is, the smallest cone of $\Sigma$ that contains $v_1$.

**Construction 12.64.18 (the supply $S_{\rm N2a}$ on toric inputs).**

*The witness.* The steps of the proof of Theorem 12.38.16 become the following choices.

| Step of Theorem 12.38.16 | Choice |
|---|---|
| 1 (the chart $S$) | a basis $m' = (m'_1, \dots, m'_4)$ of $\mathbb{Z}^4$ with $\nu(x^{m'_j}) > 0$, obtained from $e_1, \dots, e_4$ by the Euclid steps of the lattice lemma [KK05, Lemma 4.2] (Lemma 12.38.10), whose $\mathbb{N}$-span contains the facet normals of $c$ and $e_1, \dots, e_4$; $S = A[x^{m'_1}, \dots, x^{m'_4}]$ localized at the center of $\nu$ |
| 2 (monomial denominator) | $T = S$; $g_T = x^\beta$ with $\beta_i = \sum_j \max(-m'_{j,i}, 0)$, and $h_j = x^{\beta + m'_j}$ |
| 3 (absorbing $T$) | $N$ least with $N \nu(x_{i_0}) > \nu(x^\beta)$; $J = (x^\beta, x^{\beta + m'_1}, \dots, x^{\beta + m'_4}, x_1^N, \dots, x_4^N)$ |
| 4 (unimodular chart) | $K_0$ least with $K_0 \nu(x_i) > \nu(x^{\max(m'_j, 0)})$ for all $i, j$; a basis $m''$ from the lattice lemma, started at $m'$, whose $\mathbb{N}$-span contains the $m'_j$, the vectors $\alpha - \beta$ with $|\alpha| = N$, and $K_0 e_i \pm m'_j$; $\delta = \min_{i, j} \ell_j(e_i)$ for the coordinate functions $\ell_j$ of $m''$ |
| 5 (second ideal) | $E' = \mathbb{N}^4$, $p = 0$, $q_1 = (1, 1, 1, 1)$, $K_1 = \max(0, \max_{i, j} (-m''_{j,i}))$, $q_0 = K_1 q_1$; $N''$ least with $N'' \delta \ge |\ell_j(q_0)|$ for all $j$; $J_2 = (x^{q_0}, x^{q_0 + m''_1}, \dots, x^{q_0 + m''_4}, x_1^{N''}, \dots, x_4^{N''})$ |
| 6, 7 (the model) | the normalized blowup of $Y$ along $J J_2 \mathcal{O}_Y$: the toric variety of the common refinement of $\Sigma$ with the normal fans of the Newton polyhedra of $J$ and $J_2$ |

*The supply.*

- ($\rho$1) *The cover.* Let $W_0'$ be $\Sigma$, and after $j$ witnesses let $W_j'$ be the common refinement of $\Sigma$ and these witnesses. Take the cone of $W_j'$ of largest dimension, least in a fixed order, that lies in no regular cone of a chosen witness. Let $v_1$ be the sum of its rays and take the witness at $\nu[v_1]$. At $Q'$ the first cone is $\operatorname{cone}(e_2, e_3, e_4, w)$, and the first witness is at $v_1 = (1, 2, 2, 3)$. The first pair $(M_0, M_1)$ depends only on the first two witnesses. A finite completion of the cover exists, by quasi-compactness of $\mathcal{V}_s$ (Theorem 12.50.5), and we fix one. The children of the first pair do not depend on it.
- ($\rho$2) *Theorem A rule.* A regular toric output with $F = \emptyset$, as in Corollary 12.64.9. So no call of $\mathrm{SP}^{\rm w}$ creates a $D$-child. In particular the call of Corollary 12.54.6 creates none, because $V_2$ below is already in blowup form, so $Z = \emptyset$, as in Lemma 12.58.12, part 2.
- ($\rho$3) *The model $V_2$.* Start from the join of $M_0$ and $M_1$, the common refinement of their fans. Call a face $f$ of the current fan *bad* if it is singular and either the smallest cone of $M_0$ that contains its relative interior is regular, or the smallest cone of $M_1$ that contains it is regular of dimension less than 4. In rounds: let $r_0$ be the least dimension of a bad face, sort the bad faces of dimension $r_0$ by a fixed key, and star them one after another, a simplicial face at a nonzero lattice point of the half-open parallelepiped spanned by its rays, chosen by a fixed rule, and a face that is not simplicial at the sum of its rays. Stop when no face is bad. The result is $V_2$.
- *The children.* $F_1$ is the set of the regular maximal cones $c'$ of $M_1$ whose interior meets the relative interior of a singular face of $V_2$. The child $E_t$ at the fixed point $t$ of $c' \in F_1$ has base cone $c'$ and input fan the restriction of $V_2$ to $c'$, written in the basis of $c'$ and put in a canonical form under the 24 orderings of that basis.

Status: definition.

Lean: none.

**Lemma 12.64.19 (the witness is legal).** At a flag valuation $\nu$ of a toric input, the model $M$ of Construction 12.64.18 is the normalization of $\mathrm{Bl}_{J J_2 \mathcal{O}_Y} Y$. It is the blowup of $Y$ along the integral closure of $(J J_2 \mathcal{O}_Y)^d$ for some $d \ge 1$, an ideal cosupported on $f^{-1}(s)$, so it is an input over $Y$ in blowup form. It satisfies parts 1 to 4 of Theorem 12.38.16 at $\nu$, with this ideal in place of $J_{\rm tot} \mathcal{O}_Y$. So it is a witness of $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ as Definition 12.58.1, part (a), asks.

Status: proved here, given Theorem 12.38.16 and its proof, Lemma 12.38.10 and [KKMS, Chapter I, Section 2].

Lean: none.

*Proof.* We check the choices against the proof of Theorem 12.38.16. Step 1: $m'$ is a basis of $\mathbb{Z}^4$, so its $\mathbb{N}$-span is $\operatorname{cone}(m') \cap \mathbb{Z}^4$, which is saturated. It contains the facet normals of $c$, which generate $c^\vee$, so it contains $c^\vee \cap M$, and $e_1, \dots, e_4$. So $R_0 \subseteq S$ and $A \subseteq S$. The map $m \mapsto \nu(x^m)$ is an isomorphism of $\mathbb{Z}^4$ onto the value group $\Gamma$, so the values $\nu(x^{m'_j})$ form a basis of $\Gamma$. Step 2: $S = A[h_j / g_T]$ localized, and $\beta + m'_j \ge 0$ by the choice of $\beta$; the later steps use only the displayed properties of $T$. Step 3: every monomial of degree $N$ lies in the convex hull of $N e_1, \dots, N e_4$, so the ideals $(x_1^N, \dots, x_4^N)$ and $\mathfrak{m}^N$ have the same Newton polyhedron and the same normalized blowup. Step 4: in the exponents of $x$, the vector $n_i$ is $e_i$ and the basis vector $e_j$ of the chart is $m'_j$. So targets (a) and (b) of the proof are the vectors listed, and $K_0 \nu(x_i) > \nu(c_j)$ with $c_j = x^{\max(m'_j, 0)}$. The minimum of the linear function $\ell_j$ on $\operatorname{conv}(n_1, \dots, n_4)$ is taken at a vertex, so $\delta$ is a legal choice. Target (c), $p_l - p_{l_0}$, is not listed, and this is harmless: $I \mathcal{O}_Y$ is invertible, so near the center of $\nu$ it is generated by the monomial of exponent $p_{l_0}$, and $p_l - p_{l_0} \in c^\vee \subseteq \operatorname{cone}(m') \subseteq \operatorname{cone}(m'')$. Step 5: with $b_i = x_i$, the monoid $E'$ is $\mathbb{N}^4$, which is saturated, so $p = 0$ is legal, and $K_1 q_1 + m''_j \ge 0$ is the condition $K_1 q_1 + m''_j \in \operatorname{cone}(E')$.

So $J J_2$, with $\mathfrak{m}^N$ and $\mathfrak{m}^{N''}$ in place of the powers of the $x_i$, is an ideal $J_{\rm tot}$ of the proof, and $\mathrm{Bl}_{J_{\rm tot} \mathcal{O}_Y} Y$ satisfies parts 1 to 4 of Theorem 12.38.16. By [KKMS, Chapter I, Section 2], on each chart $U_\tau$ of $Y$ the normalized blowup along a monomial ideal is the toric variety of the common refinement of $\tau$ with the normal fan of its Newton polyhedron, and it is the blowup along the integral closure of a suitable power. So $M$ is the normalization of $\mathrm{Bl}_{J_{\rm tot} \mathcal{O}_Y} Y$, and also of $\mathrm{Bl}_{J J_2 \mathcal{O}_Y} Y$. Both ideals contain a power of every $x_i$, so they are cosupported on $f^{-1}(s)$, and $M \to Y$ is an isomorphism over $Y^*$. The blowup is regular at the center of $\nu$, by part 2 of Theorem 12.38.16, so the finite birational normalization is an isomorphism there, and parts 2 to 4 hold on $M$. $\square$

The programs that computed the examples below check the conclusion at every witness: the cone of $M$ that contains the center of $\nu$ is regular, and its dual basis is $m''$.

**Lemma 12.64.20 (the model $V_2$ is a legal choice).** At a pair $(M_0, M_1)$ of $S_{\rm N2a}$ at a toric input:

1. $V_2$ is a choice in Step 2 in the wide sense, and its bad image $F_1$ is the finite set of the fixed points of the cones in $F_1$. So Theorem 12.50.17 applies to it directly.
2. Every star of ($\rho$3) is placed at a point of the relative interior of a singular face of the current fan, so it changes only singular cones. The pair $(V_2, \mathrm{id})$ satisfies the statement of Theorem 12.54.5, parts 1 to 4, and the call of Corollary 12.54.6 returns $V_2$.
3. $V_2$ is not the output of the proof of Theorem 12.54.5. Steps R3 and R4 of that proof resolve the singular faces of $V_2$ of dimension 2 and 3 whose relative interior lies in the interior of a cone of $F_1$, and ($\rho$3) does not. At $Q'$ there are 2 such faces of dimension 2 and 15 of dimension 3.

Whether $V_2$ is a choice in Step 2 in the narrow sense of Construction 12.50.6, that is, whether it comes from an output of $\mathrm{SP}^{\rm w}$ at the SP-datum of Step 2 and an extension as in Lemma 12.50.1, part 5, was not checked. Theorem 12.50.17 does not need it.

Status: parts 1 and 2 proved here, given Theorem 12.50.17 and (T1) to (T3); the face counts in part 3 are computed.

Lean: none.

*Proof.* Part 1. The join is an isomorphism over $Y^*$, which is good by (H2), so all faces in the boundary of $\sigma$ are regular and never bad. A bad face is singular, so its relative interior lies in the interior of $\sigma$, and every new ray lies in the interior of $\sigma$. So $V_2$ is a projective toric modification of $Y$ that is an isomorphism over $Y^*$, and it is in blowup form. It refines the join, so it dominates $M_0$ and $M_1$. At the end no face is bad, so every face of $V_2$ whose relative interior lies in a regular cone of $M_0$ is regular, and $\pi^{-1}(U_0)$ is good. Over $U_1 = \mathrm{Good}(M_1)$ the ideal is invertible, so a point of $A_1 = \alpha^{-1}(U_1)$ is bad if and only if it is singular. A singular face of $V_2$ whose relative interior lies in a regular cone of $M_1$ lies in a regular maximal cone $c'$, since all faces over the regular cones of dimension less than 4 are regular. By (T3) its orbit maps to the fixed point of $c'$. So $F_1$ is the set of these fixed points, a finite set of closed points of $M_1$.

Part 2. A bad face of least dimension $r_0$ has every proper face regular: a proper face $g$ of a bad face $f$ is again bad if it is singular, because the smallest cone of $M_0$ or $M_1$ that contains $g$ is a face of the one that contains $f$, and a face of a regular cone is regular, of dimension less than 4 if the cone has dimension less than 4. A nonzero lattice point of the half-open parallelepiped of $f$ with a zero coefficient would lie in the parallelepiped of a proper face, which would then be singular. So the star point lies in the relative interior of $f$, and a star at such a point changes only the cones that contain $f$, which are singular. The faces of dimension $r_0$ do not contain each other, so a star at one keeps the others as faces, still bad. For part 2 of Theorem 12.54.5 with $h = \mathrm{id}$ there is nothing to check, $V_2$ is toric, hence normal, and parts 3 and 4 are part 1 of this lemma. The model $V_2$ is in blowup form, so in Corollary 12.54.6 we may take $\mathfrak{K}$ with $\mathrm{Bl}_{\mathfrak{K}} Y = V_2$. Then $Z = \emptyset$, and the argument of Lemma 12.58.12, part 2, shows that the call returns $V_2$.

Part 3. Let $f$ be a singular face of $V_2$ of dimension 2 or 3 whose relative interior lies in the interior of $c' \in F_1$. By (T3) the orbit closure of $f$ lies over the fixed point of $c'$, which lies in $U_1$. Steps R3 and R4 resolve the generic points of the components of dimension 2 and 1 of the singular locus over $U_1$, and these include the orbit closures of such faces. The counts are computed (Example 12.64.23). $\square$

**Lemma 12.64.21 (the child is a local computation).** Let $c' \in F_1$ at a pair of $S_{\rm N2a}$. Let $V_{c'}$ be the fan obtained by the rule of ($\rho$3) started from the join of $M_0$ with the fan of the faces of $c'$, where a face is bad if it is singular and either its smallest cone of $M_0$ is regular or it lies in the boundary of $c'$. Then the cones of $V_2$ contained in $c'$ are the cones of $V_{c'}$.

Status: proved here; at $Q'$ also checked by machine.

Lean: none.

*Proof.* Star subdivisions do not commute in general (Exercise 4), so we also need the order of the stars. We compare the global run of ($\rho$3) with the local run, round by round.

1. The initial fans agree inside $c'$: the cones of the join contained in $c'$ are the intersections of the cones of $M_0$ with $c'$ and its faces.
2. The tests agree on faces in $c'$. A face in the boundary of $c'$ has as smallest cone of $M_1$ a proper face of $c'$, which is regular of dimension less than 4. A face that meets the interior of $c'$ has smallest cone $c'$ in $M_1$, of dimension 4. The condition on $M_0$ is the same in both runs.
3. A bad face $f$ not contained in $c'$ has its star point outside $c'$. Its relative interior lies in the relative interior of one cone of $M_1$. If the star point, which lies in the relative interior of $f$, were in $c'$, this cone would be a face of $c'$, and $f \subseteq c'$.
4. The star point lies in the relative interior of the face, as in the proof of Lemma 12.64.20, part 2.
5. The order agrees. The bad faces contained in $c'$ are bad faces of the global run, so a global round of least dimension $r_0$ contains every bad face of dimension $r_0$ in $c'$, if there is one, and a global round whose dimension is less than the least local one has no face in $c'$. The global batch is sorted by the same key, so the faces in $c'$ are starred in the local order. The other stars of the batch are outside $c'$ by point 3, and do not change the cones in $c'$, or they are at faces of the same dimension, which a star does not destroy.

By induction on the rounds the two fans agree inside $c'$. $\square$

At $Q'$ the global run makes 1119 stars and gives a fan with 5058 cones, $F_1$ is one cone $c'$, and the 2059 cones of the global fan in $c'$ are exactly the 2059 cones of the local run.

### Computations

The numbers below were computed by machine in exact integer and rational arithmetic, by the research note, and the rows marked so were computed again by the referee. The *good fraction* of a fan is the fraction of 3000 random interior directions whose smallest cone in the fan is regular. For the fan of $Q'$ it is 0.546.

**Example 12.64.22 (the shape of one witness).** At $Q'$, the witnesses of Construction 12.64.18 at three flags are as follows.

| $v_1$ | $N$ | $K_0$ | $N''$ | maximal cones | regular maximal cones | good fraction | singular simplicial faces (dim 2 / 3 / 4) | singular faces not simplicial (dim 3 / 4) | largest index |
|---|---|---|---|---|---|---|---|---|---|
| (4,4,4,2) | 4 | 3 | 552 | 39 | 1 | 0.000 | 93 / 31 / 2 | 75 / 36 | 161620369 |
| (5,5,5,4) | 4 | 2 | 414 | 36 | 1 | 0.000 | 83 / 33 / 3 | 63 / 32 | 11180671875 |
| (1,2,2,3) | 5 | 3 | 286 | 47 | 1 | 0.001 | 117 / 44 / 4 | 88 / 42 | 342225 |

In every witness computed for this section (the three above, the six of Example 12.64.23, and seven more of a greedy cover at $Q'$), the cone that contains the center of $\nu$ is the only regular maximal cone, with one exception: the second witness at the root $(1,1,1,3)$ has 3 regular maximal cones. The rest of the orthant is covered by singular cones of large index, many of them not simplicial. The ideals $J$ and $J_2$ have generators of degree $N$ and $N''$, and their Newton polyhedra have long thin faces. So a witness of Theorem 12.38.16 with these choices is good only at the cone that the proof controls, and the cover needs many witnesses. The greedy cover at $Q'$ did not stop within 7 witnesses. The referee checked the witness at $(1,2,2,3)$ (47 cones, 1 regular maximal cone), and that both witnesses of the first pair at $Q'$ subdivide the orthant.

Status: computed. This is a statement about these choices, not about Theorem 12.38.16.

Lean: none.

**Example 12.64.23 (the first-pair children).** We take three roots: $Q'$, which is the star of the orthant at $(1,1,1,2)$, and the stars of the orthant at $(1,1,1,3)$ and at $(2,2,2,1)$, each with the ideal of the corresponding weighted blowup. For the first pair of $S_{\rm N2a}$ at each root, $F_1$ is one cone, the cone of $M_1$ that contains the center of $\nu_1$, the valuation of $M_1$. So the first pair has exactly one child.

| root | singular faces of the root (indices) | $v_1$ of $M_0$; of $M_1$ | $N, K_0, K_1, N''$ | witness cones, rays, regular maximal cones | stars in ($\rho$3) | child cones, rays | child singular faces (not simplicial) | child largest index | child is isomorphic to the root |
|---|---|---|---|---|---|---|---|---|---|
| $(1,1,1,2) = Q'$ | 1 (2) | (1,2,2,3); (373,752,426,2591) | 5,3,26,286; 5,7,22,264 | 47,55,1; 51,58,1 | 1032 | 2059, 1042 | 53 (0) | 140 | no |
| $(1,1,1,3)$ | 1 (3) | (1,2,2,4); (605,1362,651,5945) | 6,4,43,602; 6,10,43,731 | 48,57,1; 48,53,3 | 3816 | 7496, 3761 | 357 (3) | 1046 | no |
| $(2,2,2,1)$ | 7 (all 2) | (1,3,3,3); (549,1657,1175,3795) | 7,3,38,494; 7,7,32,448 | 33,43,1; 35,45,1 | 997 | 1971, 1007 | 45 (0) | 1530 | no |

At $Q'$ the largest indices of the child are 35 (six times) and 140 (six times); at $(1,1,1,3)$ they are 523 (twice) and 1046 (six times); at $(2,2,2,1)$ they are 17 (nine times), 765 (twice) and 1530 (once). The runs took 124, 777 and 112 seconds. The referee recomputed the row of $Q'$ from the start, with the same values, and checked that the child subdivides its base cone. At $Q'$ the 53 singular faces of the child all lie in the interior of the child cone and over singular cones of $M_0$: 2 of dimension 2, 15 of dimension 3 and 36 of dimension 4.

With the rule that follows the proof of Theorem 12.54.5 more closely, which in the interior of the cone of $F_1$ also stars every singular face of dimension at most 3 in the same rounds, the child at $Q'$ changes. The referee computed it: 1460 stars, a child with 3770 cones and 1470 rays, and 153 singular faces, all of dimension 4, with largest index 35. It is also not isomorphic to the root.

So the supply $S_{\rm N2a}$ does not repeat the self-similar path of Theorem 12.58.13 at depth 1 on these roots: the child of $Q'$ has thousands of cones, the root has 4. This answers Problem 12.58.26, part 2, in its literal form, for these choices. The number of singular faces and the indices grow along the first edge, so Proposition 12.64.17 does not apply to $S_{\rm N2a}$. The growth is measured for the rule ($\rho$3); under the second rule the index is smaller, but the numbers of cones and of singular faces are larger.

Status: computed.

Lean: none.

**Proposition 12.64.24 (a lower bound for budgets).** Let $\mathcal{B}$ be a budget that $S_{\rm N2a}$ respects at one of the roots $Q'$, $(1,1,1,3)$ and $(2,2,2,1)$.

1. $|\mathcal{B}| \ge 54$ at $Q'$, $|\mathcal{B}| \ge 49$ at $(1,1,1,3)$ and $|\mathcal{B}| \ge 41$ at $(2,2,2,1)$.
2. If the child of the first pair has a child, then $|\mathcal{B}| \ge 1092$ at $Q'$, $|\mathcal{B}| \ge 3806$ at $(1,1,1,3)$ and $|\mathcal{B}| \ge 1044$ at $(2,2,2,1)$.

Status: proved here, given Lemma 12.64.2 and the computations of Example 12.64.23; part 2 is conditional on its hypothesis.

Lean: none.

*Proof.* Part 1. $F_1$ is not empty, so the first pair has a child, and the edge has host model $M_1$. By Lemma 12.64.2 and (W1), $\mathcal{B}$ contains $\nu_v$ for every ray $v$ of $M_1$ that is not an edge of the orthant. The computed numbers of these rays are 54, 49 and 41.

Part 2. Let the child $\mathbf{C}$, with base cone $c'$, have a child. By ($\rho$2) it is an input $E_t$ at $\mathbf{C}$, whose host model is a witness at $\mathbf{C}$. This witness refines the input fan of $\mathbf{C}$, so it contains every ray of that fan, and by Lemma 12.64.2 and (W1) at $\mathbf{C}$, the budget $\mathcal{B}_{\mathbf{C}} \subseteq \mathcal{B}$ contains $\nu_v$ for every ray $v$ of the input fan of $\mathbf{C}$ that is not an edge of $c'$. The computed numbers of these rays, in the coordinates of the root, are 1038, 3757 and 1003, and these sets are disjoint from the sets of part 1. So $|\mathcal{B}| \ge 54 + 1038 = 1092$, $49 + 3757 = 3806$ and $41 + 1003 = 1044$. $\square$

The hypothesis of part 2 does not follow from the fact that the child is not good. A node that is not good has a cover with $r \ge 2$, but it is a leaf if every pair at it has $F_1 = \emptyset$, and then its witnesses are not host models. The larger set that also contains the exceptional divisors of all witnesses at all nodes has at least 1092 elements at $Q'$ with no condition, but it is not a budget in the sense of Definition 12.64.10. In either case the height bound of Theorem 12.64.11 gives no useful number for $S_{\rm N2a}$, even if a budget exists.

The hypothesis of part 2 is not decided. A run of the same rules one level below $Q'$, on the child of Example 12.64.23, computed the first two witnesses at the child, at $v_1 = (1, 1, 1, 14)$ and at $v_1 = (118355, 23000183, 1865990, 26696437)$ in the coordinates of the child. They have 9832 and 9802 maximal cones, 6459 and 6368 rays, and 4 and 13 regular maximal cones, with $N'' = 84390$ and $N'' = 65608748$. The common refinement of the input of the child with both witnesses has 20074 maximal cones. The run took about 48 minutes for the two witnesses and then stopped, without computing the model $V_2$ of the first pair at the child. So it is not known whether $F_1$ is empty there, that is, whether the child of the first pair has a child. This computation is open. Status: computed, and incomplete.

### Log regular inputs

**Remark 12.64.25 (log regular inputs).** Let $\mathbf{N}$ be an input whose base carries a log regular structure with the properties (K1) to (K3) of Section 12.40, with Kato fan $F(X)$. Call a supply *log* if every model that it builds is, near the closed fibre, the log modification $X \times_{F(X)} F'$ for a subdivision $F'$ of $F(X)$, or a log blowup of a coherent log ideal, which is such a modification by [Niz06]. We expect the following. A child at a closed point $t$ of a finite bad image lies at the point of a maximal cone of $F'$, so its Kato fan is that cone, in the same lattice as the root. The exceptional divisors of a log modification over the closed stratum are the rays of $F'$ that are not rays of $F(X)$, by the correspondence of Kato [Kat94, (10.3)]. Then Corollary 12.64.9 holds with Kato fans in place of toric fans: a log supply has finite call trees if and only if the set of rays of all the subdivisions that it uses is finite. The witnesses of Theorem 12.38.16 are log modifications when $\nu$ is monomial in the log coordinates and the chart of Step 1 is the log chart; this last point was not checked. In the toric case a cover by witnesses at monomial valuations is enough: goodness at the center of a valuation on a toric model depends only on the cone that contains its orbit, so the flag valuations of Construction 12.64.18 give a cover.

Status: conditional on the correspondence of Kato [Kat94, (10.3)], on [Niz06] and on the identification of the lattice at the child; the last sentence is proved here.

Lean: none.

### What remains

**Problem 12.64.26 (the toric regress of Theorem 12.38.16).**

1. *Termination.* Is $\Delta(T_{S_{\rm N2a}}(Q'))$ finite for the choices of Construction 12.64.18? Is it finite for some legal choice in Theorem 12.38.16, for example with $m''$ chosen to make $J_2$ small? With these choices we expect that $S_{\rm N2a}$ does not terminate at $Q'$. The only evidence is the growth in Example 12.64.23, so this expectation is weak.
2. *A budget from the root.* Is there a supply on toric inputs built from pointwise witnesses, not from a known repair, for which a budget can be named at the root, for example the rays of a fixed regular subdivision of the root fan? Proposition 12.64.14, part 3, shows that the direct version collapses to a repair.
3. *The weaker reading.* Does the condition that no singular cone of a witness is contained in a regular cone of another witness of the same cover force finite trees for toric supplies?
4. *Log charts.* Is the chart of Step 1 of Theorem 12.38.16 at a monomial valuation of a log regular input the log chart, so that the witnesses at monomial valuations are log modifications?
5. *The narrow sense.* Is the model $V_2$ of ($\rho$3) a choice in Step 2 in the narrow sense of Construction 12.50.6?
6. *Depth.* Compute the pairs $(W_j, M_{j+1})$ for $j \ge 1$, and decide whether the child of the first pair at $Q'$ has a child. This decides the hypothesis of Proposition 12.64.24, part 2.

Status: open.

Lean: none.

### Exercises

1. Let $\sigma = \mathbb{R}^2_{\ge 0}$ and $v = (1, 1)$. Show that $\nu_v$ is the valuation of the exceptional curve of the blowup of $\mathbb{A}^2$ at the origin, and that $\nu_{e_1}$ has center of height 1 on $\mathbb{A}^2$. Hint: Lemma 12.64.2 with the star subdivision at $v$.
2. Show that $B w_{G''} = (5, 5, 7, 2)$ and $B^2 w_{G''} = (10, 12, 7, 5)$, and check directly that $w_{G''}$, $B w_{G''}$ and $B^2 w_{G''}$ are pairwise distinct. Hint: by the proof of Lemma 12.58.14, $B v = (v_1 + v_2, v_1 + v_3, v_1 + v_4, v_1)$.
3. Show that a subdivision of a simplicial cone $\sigma$ of dimension 4 whose rays are the 4 edges of $\sigma$ is the fan of the faces of $\sigma$. Hint: a cone of dimension 4 of the subdivision is spanned by 4 of its rays.
4. In the cone $\operatorname{cone}(a, b, c)$ of dimension 3, star first at $a + b$ and then at $b + c$, and then in the other order. Show that the two fans differ. Hint: the first order gives $\operatorname{cone}(a, a + b, c)$, which the second does not contain.
5. Show that the multiset order of Dershowitz and Manna on finite multisets of positive integers is well-founded. Hint: induction on the largest element, and then on the number of times it occurs.
6. Let $S$ respect $\mathcal{B}$ at $\mathbf{Y}$. Show that $S$ respects $\mathcal{B}_{\mathbf{N}}$ at every node $\mathbf{N}$, for the subtree at $\mathbf{N}$, and that $|\mathcal{B}_{\mathbf{N}}|$ bounds the height of that subtree. Hint: (W2) and Lemma 12.64.3.
7. Show directly that $p(x) = x^4 - x^3 - x^2 - x - 1$ has exactly two real roots. Hint: Descartes' rule of signs for $p(x)$ and $p(-x)$, and the sum of the squares of the roots.

### What this section does not prove

- It does not prove $\mathrm{Term}(S)$ for any named supply, and it does not decide whether $S_{\rm N2a}$ terminates on toric inputs. Problem 12.58.26, part 3, stays open.
- The budget form of Corollary 12.64.12 is a reformulation of $\mathrm{N3c}^{\rm fix}$, not a proof of it.
- It does not say whether the weaker reading of the condition of Proposition 12.64.16 forces finite trees.
- It does not check that the model $V_2$ of ($\rho$3) is a choice in Step 2 in the narrow sense.
- Remark 12.64.25 is conditional. It does not check [Kat94, (10.3)] or [Niz06], or that the chart of Theorem 12.38.16 is a log chart.
- The computations concern one legal instance of Theorem 12.38.16 and only the children of the first pair. Other choices of $m''$, of the flags, of the cover order or of $N$, $K_0$, $K_1$ and $N''$ could behave differently.
- The bounds 1092, 3806 and 1044 of Proposition 12.64.24 are conditional on its hypothesis. The computation one level below $Q'$ stopped after two witnesses at the child and does not decide it.
- Nothing in this section is in Lean.

### Status

- Definition 12.64.1: definition.
- Lemma 12.64.2: proved here, given standard toric facts.
- Lemma 12.64.3: proved here, given [EGA4, Corollaire 21.12.12, 8.8.2 and 8.10.5], [Mat, Theorems 11.7 and 20.3] and [Har, Chapter III, Exercise 11.2].
- Remark 12.64.4: proved here.
- Lemma 12.64.5: proved here, given Theorems 12.50.13, 12.50.17 and 12.50.19, Theorem 12.54.5 and Corollary 12.54.6.
- Theorem 12.64.6: proved here, given the same results.
- Lemma 12.64.7: proved here.
- Proposition 12.64.8: proved here, given Theorem 12.58.13.
- Corollary 12.64.9: proved here.
- Definition 12.64.10: definition.
- Theorem 12.64.11 and Corollary 12.64.12: proved here, given Theorem 12.64.6 and Proposition 12.58.25.
- Remark 12.64.13: proved here.
- Propositions 12.64.14 to 12.64.17: proved here; the values for $S_{\rm N2a}$ in Proposition 12.64.17 are computed.
- Construction 12.64.18: definition.
- Lemma 12.64.19: proved here, given Theorem 12.38.16 and its proof and [KKMS].
- Lemma 12.64.20: parts 1 and 2 proved here; the counts of part 3 are computed; the narrow sense is not checked.
- Lemma 12.64.21: proved here, and checked by machine at $Q'$.
- Examples 12.64.22 and 12.64.23: computed.
- Proposition 12.64.24: part 1 proved here, given the computations; part 2 conditional on its hypothesis.
- Remark 12.64.25: conditional.
- Problem 12.64.26: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) The proof of Lemma 12.64.3, part 1, checked the height of the center but not that the valuation is divisorial over $A$; we add the spreading-out argument. (2) Proposition 12.64.8 needs that no root of $p$ is a root of unity; we prove that $p$ is a Pisot polynomial (Lemma 12.64.7), and we treat the named rule with $C$. (3) The note overstated the uniqueness of the budget property. It is the weakest property that forces finite trees (Remark 12.64.13). (4) The note claimed that no lattice-invariant property can force finite trees. This is false: "the input is good" is such a property. What holds is Proposition 12.64.15: such a property must fail at $Q'$ for $S_{\rm 2pt}$, and at the root of every self-similar supply. (5) In Proposition 12.64.16 the argument uses a point in the relative interior of any singular face, not a maximal cone inside a singular cone. (6) The computed witness is the normalized blowup, not $\mathrm{Bl}_{J J_2} Y$, and target (c) of Step 4 is dropped, which is harmless (Lemma 12.64.19). (7) The note called ($\rho$3) the toric choice in Theorem 12.54.5. It is a choice in Step 2 in the wide sense with a finite bad image, so Theorem 12.50.17 applies, and it satisfies the statement of Theorem 12.54.5, but it is not the output of its proof (Lemma 12.64.20). We give the referee's computation with the rule of the proof (Example 12.64.23). (8) The note's reason for the local computation of children missed that star subdivisions do not commute; we add the argument on the order of the stars (Lemma 12.64.21). (9) The note claimed that a budget at $Q'$ needs at least 1092 elements. The proved bounds are 54, 49 and 41; the bounds 1092, 3806 and 1044 hold only if the child of the first pair has a child (Proposition 12.64.24). (10) The growth of the indices is measured for the rule ($\rho$3); the rule of the proof of Theorem 12.54.5 gives a smaller index and more cones. (11) We say "has finitely many nodes" where the note said "finite", since a finite call tree in the sense of Section 12.58 also has no stuck node. (12) Every edge has a host model over the base of the parent, so the composite model that the note kept in reserve is not needed (Lemma 12.64.5).
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section turns the termination of a fixed supply into a finiteness statement about valuations. The proofs are standard algebra: valuation rings that are maximal for domination, the purity of the exceptional locus, and the lemma of König. The toric part identifies exceptional divisors with rays, so a toric call tree is finite exactly when its witnesses use finitely many rays, and $S_{\rm 2pt}$ fails because its matrix $B$ moves one ray to infinitely many. The multiset order is due to N. Dershowitz and Z. Manna (1979). The computations were made in pure Python on a server of this project, with exact integer and rational arithmetic, by the research note and in part again by the referee. They are evidence, not part of the proofs.

- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: Corollaire 21.12.12 (purity of the exceptional locus, after van der Waerden), and 8.8.2 and 8.10.5 (spreading out), in Lemma 12.64.3.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press (1986). Used: Theorem 11.7 (Krull and Akizuki) in Definition 12.64.1 and Lemma 12.64.3, and Theorem 20.3 (regular local rings are factorial) in Lemma 12.64.3 and Remark 12.64.4.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer (1977). Used: Chapter III, Exercise 11.2 (proper and quasi-finite implies finite), in Lemma 12.64.3.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Theorem 3.2.6, Lemma 3.3.21 and Proposition 4.1.2 in Lemma 12.64.2, Section 11.1 for star subdivisions, and Theorem 11.1.9 for the Theorem A rule of Corollary 12.64.9.
- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal Embeddings I, Lecture Notes in Mathematics 339, Springer (1973). Used: Chapter I, Section 2 (normalized blowups of monomial ideals and normal fans), in Lemma 12.64.19.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833 to 846, arXiv math/0304159. Used: Lemma 4.2 (the lattice lemma), through Lemma 12.38.10, in Construction 12.64.18.
- [Kat94] K. Kato, Toric singularities, Amer. J. Math. 116 (1994), 1073-1099. Used: (10.3), in the conditional Remark 12.64.25.
- [Niz06] W. Nizioł, Toric singularities: log-blow-ups and global resolutions, J. Algebraic Geom. 15 (2006), 1-29. Used: log blowups as log modifications, in the conditional Remark 12.64.25.
