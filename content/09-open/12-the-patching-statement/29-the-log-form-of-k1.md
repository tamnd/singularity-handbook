---
title: The log form of K1
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, CP19, CPS26, Cut09, CLS, Kol07, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The log form of K1

Step 5 of the proof of Theorem 12.7.13 applies K1 to an ideal $J_2$ that has no special form. We show first that this use cannot be made weaker: the claim of Step 5 for all its data is equivalent to K1 (Proposition 12.29.1). So the route to T8 needs K1 in full. Theorem 12.16.38 reduces K1 to its log form $\mathrm{K1}^{\log}$ (Conjecture 12.16.37). In $\mathrm{K1}^{\log}$ the divisor $D$ lies in a global snc divisor $E$, and the output must keep the preimage of $E$ snc. This snc clause is what makes the induction of Theorem 12.16.38 close.

Sections 12.16, 12.25, 12.27 and 12.28 prove K1 for many pairs, but they do not check the snc clause. So their results are not yet cases of $\mathrm{K1}^{\log}$, and they do not yet feed the induction. In this section we check the clause for each of them. The answers are these.

1. For the toric theorems the clause holds when $E$ is toric, that is, when $E$ is a union of coordinate hyperplanes that contains the support of the monomial. This gives Theorem 12.16.17 in log form (Theorem 12.29.8), the log forms of Theorem 12.27.13 and Theorem 12.28.10 away from the exceptional orbits (Theorems 12.29.13 and 12.29.18), and cases (S), (R) and the trinomial instance (Corollaries 12.29.16 and 12.29.17 and Theorem 12.29.19).
2. For a non-toric $E$ the toric route fails, for every regular refinement and every finish in the non-invertible locus (Proposition 12.29.11). This refutes only the route, not $\mathrm{K1}^{\log}$ for that datum: Theorem 12.29.20 covers the datum, given [Cut09].
3. The procedure of the proof of Theorem 12.16.14 can break the clause (Example 12.29.21). When the divisor $D$ is regular near the intersection, a run of Theorem 12.21.7 with the boundary on $D$ repairs this (Theorem 12.29.20). When the other divisor is regular and transversal to the rest of $E$, Proposition 12.21.15 does the same (Theorem 12.29.22).
4. Theorem 12.29.25 collects these cases into a class $\mathcal{C}$ of data, and Corollary 12.29.26 says how they enter the induction of Theorem 12.16.38.

$\mathrm{K1}^{\log}$ does not ask for the strong form. Some results of this section give the strong form, and some do not. In particular Theorem 12.29.8, and so Corollary 12.29.9 for odd $p$, gives $\mathrm{K1}^{\log}$ but not the strong form, because its first step is a toric modification and not a sequence of blowups along regular centers. Theorem 12.29.25 says exactly which cases have the strong form.

We cite these results and do not prove them: [Cut09, Theorem 5.6], through Theorem 12.21.7 and Proposition 12.21.15; [CJS20], through Lemma 12.7.22, Theorem 12.16.14 and Lemma 12.16.68, part 5; [Kol07, Theorem 68], through Theorem 12.25.7; and [CLS], through Theorem 12.16.17. We also use standard facts from [Har] and [Mat]. All the proofs in this section are by hand. A referee checked the chart formulas of Proposition 12.29.11, Example 12.29.12, Corollary 12.29.16, Theorem 12.29.19 and Example 12.29.21 with 85 computations in sympy, for $p = 3, 5, 7, 11$ where $p$ enters. These checks confirm the hand computations, and no proof relies on them. No item depends on a computer.

### Step 5 needs K1 in full

We recall the claim of Step 5 of the proof of Theorem 12.7.13. Let $k$ be a field and let $K$ be a function field of dimension 4 over $k$. Let $V_2$ and $V_3$ be normal projective models of $K$, let $\Phi$ be the fundamental locus of $V_2 \dashrightarrow V_3$, let $\tilde U_2 \subseteq \mathrm{Reg}\, V_2$ be open, put $G = \Phi \cap \tilde U_2$, and let $\bar G$ be the closure of $G$ in $V_2$. The claim is that there are a normal projective model $V_4$ and a birational morphism $\delta \colon V_4 \to V_2$ such that $\delta^{-1}(\tilde U_2)$ is regular, the map $V_4 \dashrightarrow V_3$ is a morphism on $\delta^{-1}(\tilde U_2)$, and $\delta$ is an isomorphism over $V_2 \setminus \bar G$. We call $(K, V_2, V_3, \tilde U_2)$ the *data* of Step 5. The paragraph "Where weak principalization is used" after the proof of Theorem 12.7.13 shows that the proof uses four properties of the output $\sigma \colon W_2 \to \tilde U_2$ of K1: $W_2$ is regular, $J_2 \mathcal{O}_{W_2}$ is invertible, $\sigma$ is an isomorphism over $\tilde U_2 \setminus G$, and $\sigma$ is projective. It never follows the centers, so the strong form is not needed. The next proposition shows that nothing weaker than K1 can serve.

**Proposition 12.29.1 (Step 5 is K1).** Let $k$ be an algebraically closed field. These statements are equivalent.

1. K1 holds over $k$, that is, $\mathrm{Princ}_4^{\rm w}(k)$ of Definition 12.7.10, part 1.
2. The claim of Step 5 of the proof of Theorem 12.7.13 holds for all data $(K, V_2, V_3, \tilde U_2)$ over $k$.

Lean: none.

Status: proved here, given Lemmas 12.7.6 and 12.7.7.

*Proof.* Statement 1 gives statement 2. This is the proof of Step 5 in the proof of Theorem 12.7.13. It assumes $\mathrm{Princ}_4^{\rm w}(k)$ and uses Lemmas 12.7.6 and 12.7.7, and nothing else of the theorem.

Statement 2 gives statement 1. Let $U$ be a regular quasi-projective 4-fold over $k$, and let $I = \mathcal{O}_U(-D) I'$ be a nonzero coherent ideal as in Lemma 12.7.9. Let $K$ be the function field of $U$.

Step 1 (the model $V_2$). Choose an immersion $U \subseteq \mathbb{P}^M_k$, let $\bar U$ be the closure, and let $V_2$ be the normalization of $\bar U$. It is a normal projective model of $K$, because the normalization is finite. The normalization is an isomorphism over the normal open set $U$ of $\bar U$, so $U$ is an open subset of $V_2$, and $U \subseteq \mathrm{Reg}\, V_2$.

Step 2 (the model $V_3$). Let $B = \operatorname{Bl}_{I'} U$. It is integral, birational over $U$, and projective over $U$ [Har, Chapter II, Section 7], so it is a closed subscheme of $U \times \mathbb{P}^N_k$ for some $N$. Let $\bar B$ be its closure in $V_2 \times \mathbb{P}^N_k$, and let $V_3$ be the normalization of $\bar B$. It is a normal projective model of $K$. Let $\pi_3 \colon V_3 \to V_2$ be the composite of the normalization map and the projection. The set $B$ is closed in $U \times \mathbb{P}^N_k$, so $\bar B \cap (U \times \mathbb{P}^N_k) = B$. Normalization commutes with restriction to open sets, so $\pi_3^{-1}(U)$ is the normalization $N$ of $B$.

Step 3 (the locus $G$). Put $\tilde U_2 = U$. Over $U \setminus V(I')$ the map $B \to U$ is an isomorphism, so $B$ is regular there, and $N = B$ there. So the map $V_2 \dashrightarrow V_3$ is a morphism on $U \setminus V(I')$, and $G = \Phi \cap U \subseteq V(I')$. The set $V(I')$ is closed in $U$, so $\bar G \cap U \subseteq V(I')$.

Step 4 (the output). Statement 2 gives $V_4$ and $\delta$. Put $W = \delta^{-1}(U)$, and let $\psi \colon W \to V_3$ be the morphism that extends $V_4 \dashrightarrow V_3$. The two morphisms $\pi_3 \circ \psi$ and $\delta|_W$ from $W$ to $V_2$ induce the identity of $K$, so they agree on a dense open subset of $W$. The scheme $W$ is reduced and $V_2$ is separated, so they agree on $W$ [Har, Chapter II, Exercise 4.2]. So $\psi(W) \subseteq \pi_3^{-1}(U) = N$, and we get a morphism $W \to N \to B$ over $U$. The ideal $I' \mathcal{O}_B$ is invertible [Har, Chapter II, Proposition 7.13]. Locally it is generated by one element, and its pullback to the integral scheme $W$ is not zero, because $W \to B$ is birational. So $I' \mathcal{O}_W$ is invertible, and so is $I \mathcal{O}_W = \mathcal{O}_W(-\delta^* D) \cdot I' \mathcal{O}_W$.

Step 5 (the properties). The scheme $W$ is regular, by statement 2. The morphism $\delta$ is a morphism of projective varieties, so it is projective [Har, Chapter II, Exercise 4.9], and so is its restriction $W \to U$ over the open set $U$. It is birational. It is an isomorphism over $U \setminus V(I')$, because $U \setminus V(I') \subseteq V_2 \setminus \bar G$ by step 3. So $W \to U$ is the output of $\mathrm{Princ}_4^{\rm w}(k)$ for $(U, I)$. $\square$

So the T8 construction needs K1 in full, unless the construction itself can be arranged so that only special pairs $(V_2, V_3)$ occur. We do not know whether this is possible. Theorem 12.16.38 then gives a target that suffices.

**Theorem 12.29.2 ($\mathrm{K1}^{\log}$ gives Step 5).** Let $k$ be an algebraically closed field of characteristic $p > 0$. If Conjecture 12.16.37 holds over $k$, then K1 holds over $k$, and the claim of Step 5 of the proof of Theorem 12.7.13 holds for all data over $k$.

Lean: none.

Status: proved here, given Lemma 12.7.22, which cites [CJS20].

*Proof.* Theorem 12.16.38 gives K1 over $k$. Proposition 12.29.1 gives the claim of Step 5. $\square$

We do not know whether K1 implies $\mathrm{K1}^{\log}$ (Remark (2) after Theorem 12.16.38). The rest of this section proves $\mathrm{K1}^{\log}$ for classes of data.

### Conventions

*The data.* A *log datum* is a tuple $(U, E, D, G)$ as in Conjecture 12.16.37: $U$ is a regular variety, $E$ is a reduced snc divisor on $U$, and $D$ and $G$ are effective divisors on $U$ with no common component and with $\operatorname{Supp} D \subseteq E$. Put $J = \mathcal{O}(-D) + \mathcal{O}(-G)$ and $Z = \operatorname{Supp} D \cap \operatorname{Supp} G$. By Lemma 12.16.5, part 2, $Z$ is the non-invertible locus of $J$. We say that *$\mathrm{K1}^{\log}$ holds* for the datum if there is a projective birational morphism $\sigma \colon W \to U$ with $W$ regular and integral, $\sigma$ an isomorphism over $U \setminus Z$, $J \mathcal{O}_W$ invertible, and $\sigma^{-1}(E)_{\rm red}$ snc. It holds *in the strong form* if, in addition, $\sigma$ is a composite of blowups along regular centers, each of which lies in the non-invertible locus of the transform of $J$. The divisor $G$ may have components in $E$. Such components are not in $\operatorname{Supp} D$. We write $E^c$ for the sum of the components of $E$ that are not in $\operatorname{Supp} D$.

*Snc.* A reduced effective divisor $B$ on a regular scheme $Y$ is *snc at* a point $y$ if the components of $B$ through $y$ are regular at $y$ and their local equations at $y$ are part of a regular system of parameters of $\mathcal{O}_{Y, y}$. It is *snc* if it is snc at each point. This is the definition before Setting (P) in Section 12.16. A reduced divisor whose components are components of an snc divisor is snc, because a subset of a part of a regular system of parameters is again a part of one.

*The names of the two sides.* In $\mathrm{K1}^{\log}$ the divisor $D$ is the side in $E$. In Sections 12.25, 12.27 and 12.28 the names are the other way round: there $D$ is the divisor of $F$ and $G$ is the divisor of the monomial $x^\gamma$. To avoid a clash we write
$$H = \operatorname{div} F, \qquad M = \operatorname{div} x^\gamma \quad (\text{or } \operatorname{div} x^\beta)$$
for the toric results. In their log form, $M$ is the divisor $D$ of $\mathrm{K1}^{\log}$ and $H$ is the divisor $G$. We keep the letters $D_N$ and $G_N$ of Lemma 12.16.68 when we quote the toric sections, and we say each time which side is meant. The proof of Theorem 12.16.17 uses $E_0$ for the divisor $\sum_\rho \varphi(\rho) D_\rho$, so we do not use $E_0$ for a part of the boundary.

*Toric divisors.* The proof of Theorem 12.16.17 writes $D_\rho$ for the toric divisor of a ray $\rho$, and Sections 12.25, 12.27 and 12.28 write $E_\rho$. We keep the notation of the section that we quote. A toric divisor $E_\rho$ is not a component of the boundary $E$ unless we say so. Definition 12.27.2, part 5, uses a lattice vector called $E$. We do not need it, and we write $e$ for a lattice vector with $\langle e, m_0 \rangle = 1$ when one occurs.

*Points.* We write $u$ or $q$ for a closed point, $q_c$ for the torus points of the pointwise tests of Lemmas 12.27.6 and 12.29.6, and $\xi$ for a point that is not closed. We keep the conventions of Sections 12.25, 12.27 and 12.28 for fans, charts with the coordinates $T_i$, faces $\operatorname{in}_v$ and singular zeros.

### Two general lemmas

The first lemma lets us check the snc clause pointwise.

**Lemma 12.29.3 (the snc locus is open).** Let $Y$ be a regular variety over a field, and let $B$ be a reduced effective divisor on $Y$. The set of points of $Y$ at which $B$ is snc is open.

Lean: none.

Status: proved here.

*Proof.* Let $q$ be a point at which $B$ is snc, and let $B_1, \dots, B_r$ be the components of $B$ through $q$. Choose an affine open neighborhood $Y_0$ of $q$ that misses the other components of $B$ and on which $B_a = V(h_a)$ for $a = 1, \dots, r$. The $h_a$ are part of a regular system of parameters at $q$. For a set $A \subseteq \{1, \dots, r\}$ put $Y_A = V(h_a : a \in A) \subseteq Y_0$. Its local ring at $q$ is regular of dimension $\dim \mathcal{O}_{Y, q} - |A|$ [Mat, Theorem 14.2]. So $q$ lies on exactly one irreducible component $C_A$ of $Y_A$, and $C_A$ has codimension $|A|$ in $Y_0$ by the dimension formula for varieties [Har, Chapter II, Exercise 3.20]. Let $N_q$ be the open subset of $Y_0$ that we get when we remove, for each $A$, the other components of $Y_A$ and the singular locus of $Y_A$. The singular locus is closed, because $Y_A$ is of finite type over a field. Let $y \in N_q$, and let $A$ be the set of indices with $h_a(y) = 0$. Then $y \in C_A$, and the local ring $\mathcal{O}_{C_A, y} = \mathcal{O}_{Y, y}/(h_a : a \in A)$ is regular of dimension $\dim \mathcal{O}_{Y, y} - |A|$, by the same dimension formula. By [Mat, Theorem 14.2] the $h_a$ with $a \in A$ are part of a regular system of parameters at $y$. On $N_q$ we have $B = V(h_1 \cdots h_r)$ and $B_a = V(h_a)$, so $B$ is snc at $y$. So $N_q$ is an open neighborhood of $q$ on which $B$ is snc. $\square$

This is the argument of Step 4 of the proof of Theorem 12.16.17, applied to any snc divisor. It has a useful consequence: to show that $B$ is snc on an open set $V$, it is enough to check the closed points of $V$. The set of points of $V$ at which $B$ is not snc is closed in $V$, by the lemma. A nonempty closed subset of a variety contains a closed point. So if $B$ is snc at each closed point of $V$, the set is empty.

The second lemma is the finish. It is Proposition 12.16.10 with a larger snc divisor in the run.

**Lemma 12.29.4 (log monomial finish).** Let $Y$ be a regular variety over a field $k$, and let $E_Y$ be a reduced snc divisor on $Y$. Let $A$ and $A'$ be effective divisors on $Y$ with no common component, put $\mathcal{K} = \mathcal{O}(-A) + \mathcal{O}(-A')$ and $Z_Y = \operatorname{Supp} A \cap \operatorname{Supp} A'$. Assume that there is an open set $V \supseteq Z_Y$ on which $B = (E_Y + A + A')_{\rm red}|_V$ is snc. Then there is a finite sequence of blowups $\tau \colon Y_n \to \dots \to Y_0 = Y$ along regular closed centers with these properties.

1. Each center lies in the non-invertible locus of the transform of $\mathcal{K}$, and in the preimage of $Z_Y$.
2. $\mathcal{K} \mathcal{O}_{Y_n}$ is invertible.
3. $Y_n$ is a regular variety, $\tau$ is projective and birational, and $\tau$ is an isomorphism over $Y \setminus Z_Y$.
4. $\tau^{-1}(E_Y)_{\rm red}$ is snc.

Lean: none.

Status: proved here, given [CJS20, Lemma 3.2].

*Proof.* Step 1 (the run). The divisors $A|_V$ and $A'|_V$ are supported on the snc divisor $B$. Apply Lemma 12.7.26 to $V$ with this $B$, with the components of $B$ as the labels. Each center is $B^{(l)}_i \cap B^{(l)}_j$ for two labels of the current snc divisor $B^{(l)}$, where $B^{(l+1)}$ consists of the strict transforms of the labels of $B^{(l)}$ and the new exceptional divisor. So each center is regular and has normal crossings with $B^{(l)}$ (part 1 of Lemma 12.7.26). It lies in the non-invertible locus of the transform of $\mathcal{K}$ and in $\operatorname{Supp} A^{(l)} \cap \operatorname{Supp} A'^{(l)}$ (part 2), so it lies over $Z_Y$. At the end $\mathcal{K}$ is invertible on $V_n$ (part 3).

Step 2 (the extension). The second paragraph of the proof of Proposition 12.16.10, with $D_0 = A$ and $D_1 = A'$, extends the run to $Y$. It shows that each center is closed in $Y_l$, that the preimage of $V$ in $Y_l$ is $V_l$, that $\tau$ is an isomorphism over $Y \setminus Z_Y$, that each center lies in the non-invertible locus, and that $\mathcal{K} \mathcal{O}_{Y_n}$ is invertible. Each $Y_l$ is regular, because the blowup of a regular variety along a regular center is regular. Each $Y_l$ is integral, because a center is a proper closed subset of the integral scheme $Y_l$, so its ideal is not zero, and the Rees algebra of a nonzero ideal of a domain is a domain. A blowup is projective and birational [Har, Chapter II, Section 7], and a composite of projective morphisms is projective [Har, Chapter II, Exercise 4.9]. This gives parts 1 to 3.

Step 3 (the snc clause over $V$). The divisor $B^{(n)}$ is snc. This holds by induction on $l$: the blowup along a regular center with normal crossings with an snc divisor has an snc total transform [CJS20, Lemma 3.2], as in the paragraph before Lemma 12.7.26. Each center lies in $\operatorname{Supp} B^{(l)}$, so the preimage of $\operatorname{Supp} B$ in $V_n$ is the union of the components of $B^{(n)}$. Now $\tau^{-1}(E_Y) \cap V_n$ is the support of the pullback of the Cartier divisor $E_Y|_V$. If $E_Y \cap V$ is empty there is nothing to prove. Otherwise the pullback is a nonzero effective Cartier divisor on the integral scheme $V_n$, so its support has pure codimension 1 by the principal ideal theorem of Krull. It lies in the preimage of $\operatorname{Supp} B$, which is a finite union of prime divisors. A closed set of pure codimension 1 inside a finite union of prime divisors is a union of some of them: each of its irreducible components lies in one of the prime divisors and has the same dimension. So $\tau^{-1}(E_Y)_{\rm red} \cap V_n$ is a sum of components of the snc divisor $B^{(n)}$, and it is snc.

Step 4 (the snc clause off $Z_Y$). The morphism $\tau$ is an isomorphism over $Y \setminus Z_Y$, and $E_Y$ is snc there. So $\tau^{-1}(E_Y)_{\rm red}$ is snc on $Y_n \setminus \tau^{-1}(Z_Y)$.

Step 5. The open sets $V_n$ and $Y_n \setminus \tau^{-1}(Z_Y)$ cover $Y_n$, because $\tau^{-1}(Z_Y) \subseteq \tau^{-1}(V) = V_n$. Being snc is a local property. This gives part 4. $\square$

The components of $E_Y$ in $B$ that are not in $\operatorname{Supp} A \cup \operatorname{Supp} A'$ have coefficient 0 in $A$ and in $A'$. So they never form a bad pair of Lemma 12.7.26, and they are never centers. But they are labels, so each center has normal crossings with them. This is all that the snc clause needs.

The handbook finish, Proposition 12.16.10, runs Lemma 12.7.26 with the smaller divisor $(A + A')_{\rm red}$. The next lemma shows that it keeps $E_Y$ snc too, as long as the larger divisor $B$ is snc near $Z_Y$.

**Lemma 12.29.5 (the handbook finish keeps a larger snc divisor).** Keep the hypotheses of Lemma 12.29.4. Let $V_0 \supseteq Z_Y$ be an open set on which $B_0 = (A + A')_{\rm red}|_{V_0}$ is snc, and let $\tau \colon Y_n \to Y$ be the sequence of Proposition 12.16.10 for $(A, A')$ with this $V_0$, that is, the run of Lemma 12.7.26 on $V_0$ with $B_0$, extended to $Y$. Then $\tau^{-1}(E_Y)_{\rm red}$ is snc.

Lean: none.

Status: proved here, given [CJS20, Lemma 3.2].

*Proof.* Put $V' = V \cap V_0$. It is an open set that contains $Z_Y$. Blowups commute with restriction to open sets, so over $V'$ the run is the run of Lemma 12.7.26 on $V'$ with $B_0|_{V'}$. Let $V'_l$ be the preimage of $V'$ in $Y_l$, let $B_0^{(l)}$ be the current divisor of the run on $V'_l$, and let $B'^{(l)}$ be the total transform of $B|_{V'}$, that is, the strict transforms of its components together with all the exceptional divisors so far. We show by induction on $l$ that $B'^{(l)}$ is snc and that each label of $B_0^{(l)}$ is a union of components of $B'^{(l)}$.

For $l = 0$ this holds, because each component of $B_0$ is a component of $B$. Let $l \ge 0$. A label of $B_0^{(l)}$ is regular, but it may be disconnected. Its components are components of $B'^{(l)}$ by induction, and they are pairwise disjoint, because two components of a regular divisor that meet would make it singular at a common point. A center is $C = B^{(l)}_{0, i} \cap B^{(l)}_{0, j}$ with $i \ne j$, and two different labels have no common component. So $C$ is a disjoint union of the sets $P \cap Q$, where $P$ and $Q$ are different components of $B'^{(l)}$. Each $P \cap Q$ is a stratum of the snc divisor $B'^{(l)}$, so it has normal crossings with $B'^{(l)}$. The pieces are disjoint and closed, so $C$ has normal crossings with $B'^{(l)}$. By [CJS20, Lemma 3.2] the total transform $B'^{(l+1)}$ is snc. The labels of $B_0^{(l+1)}$ are the strict transforms of the labels of $B_0^{(l)}$, which are unions of strict transforms of components of $B'^{(l)}$, and the exceptional divisor of the blowup along $C$, which is a union of components of $B'^{(l+1)}$. This proves the induction.

Each center lies in $\operatorname{Supp} B_0^{(l)} \subseteq \operatorname{Supp} B'^{(l)}$. So steps 3 to 5 of the proof of Lemma 12.29.4 apply, with $V'$ in place of $V$ and $B'^{(n)}$ in place of $B^{(n)}$. $\square$

So for the snc clause the only thing to check about an output of the toric theorems, or of the regular case, is the hypothesis of Lemma 12.29.4: near the final non-invertible locus, the preimage of $E$ together with both divisors must be snc.

### A transversal pointwise test

The toric theorems of Sections 12.27 and 12.28 show that the non-monomial divisor is regular near the final non-invertible locus. For the snc clause we need more: the divisor must also cross the toric divisors through each point transversally, because the components of $E$ are toric divisors there. The pointwise test of Lemma 12.27.6 has a transversal form with the same proof.

*Transversality.* Let $X$ be a regular toric variety, let $q$ be a closed point of $X$, and let $q \in O_\tau$, where $\tau$ has the rays $\rho_1, \dots, \rho_r$. In the chart $U_\tau$ with the coordinates $T_1, \dots, T_n$, the toric divisors through $q$ are the $E_{\rho_i}$ with $i \le r$, with the local equations $T_i$. Let $H$ be an effective Cartier divisor on $X$ with $q \in H$. We say that $H$ is *transversal at $q$* if a local equation of $H$ at $q$, together with $T_1, \dots, T_r$, is part of a regular system of parameters of $\mathcal{O}_{X, q}$. Then $H$ is reduced and regular at $q$, and $(H + \sum_{i \le r} E_{\rho_i})_{\rm red}$ is snc at $q$.

We use a standard fact on a regular local ring $(R, \mathfrak{m})$: elements of $\mathfrak{m}$ are part of a regular system of parameters if and only if their classes in $\mathfrak{m}/\mathfrak{m}^2$ are linearly independent. Indeed, a regular system of parameters is a basis of $\mathfrak{m}/\mathfrak{m}^2$, and by Nakayama's lemma any lift of a basis of $\mathfrak{m}/\mathfrak{m}^2$ generates $\mathfrak{m}$.

**Lemma 12.29.6 (the transversal pointwise test).** Let $k$ be algebraically closed, let $\Sigma$ be a regular fan, let $h \in k[M]$ be nonzero, and let $\tau \in \Sigma$ with the rays $\rho_1, \dots, \rho_r$ and $M(\tau) \ne \emptyset$. Use the coordinates $T_1, \dots, T_n$ of $U_\tau$, and write $h = \big( \prod_{i \le r} T_i^{\operatorname{val}_h(\rho_i)} \big) h_\tau$ as in Lemma 12.25.3, part 1. Let $q$ be a closed point of $O_\tau \cap H_\Sigma$ at which $h_\tau, T_1, \dots, T_r$ are not part of a regular system of parameters of $\mathcal{O}_{X_\Sigma, q}$. For $c \in (k^*)^r$ let $q_c \in T_N(k)$ be the point with $T_i(q_c) = c_i$ for $i \le r$ and $T_j(q_c) = T_j(q)$ for $j > r$. Then each $q_c$ is a singular zero of $f_\tau$.

Lean: none.

Status: proved here.

*Proof.* The chart is $U_\tau \cong \mathbb{A}^r \times \mathbb{G}_m^{n-r}$, and $q$ has $T_i(q) = 0$ for $i \le r$ and $T_j(q) = a_j \in k^*$ for $j > r$. So the maximal ideal $\mathfrak{m}$ of $\mathcal{O}_{X_\Sigma, q}$ has the regular system of parameters $T_1, \dots, T_r, T_{r+1} - a_{r+1}, \dots, T_n - a_n$. For a regular function $f$ on $U_\tau$ with $f(q) = 0$, the Taylor expansion at $q$ shows that the class of $f$ in $\mathfrak{m}/\mathfrak{m}^2$ is $\sum_{i \le r} \frac{\partial f}{\partial T_i}(q) \, [T_i] + \sum_{j > r} \frac{\partial f}{\partial T_j}(q) \, [T_j - a_j]$. Since $q \in H_\Sigma \cap U_\tau = V(h_\tau)$, we have $h_\tau(q) = 0$. By the standard fact above, $h_\tau, T_1, \dots, T_r$ fail to be part of a regular system of parameters exactly when the class of $h_\tau$ lies in the span of the classes of $T_1, \dots, T_r$, that is, when $\partial h_\tau / \partial T_j (q) = 0$ for all $j > r$.

Now we follow the proof of Lemma 12.27.6. Put $g = h_\tau(0, \dots, 0, T_{r+1}, \dots, T_n)$. Then $f_\tau = \big( \prod_{i \le r} T_i^{\operatorname{val}_h(\rho_i)} \big) g$ on the torus, and $g \ne 0$ because $M(\tau) \ne \emptyset$. Since $T_i(q) = 0$ for $i \le r$, we have $g(q) = h_\tau(q) = 0$. Setting $T_1, \dots, T_r$ to 0 commutes with $\partial / \partial T_j$ for $j > r$, so $\partial g / \partial T_j (q) = \partial h_\tau / \partial T_j (q) = 0$ for $j > r$. The polynomial $g$ does not depend on $T_1, \dots, T_r$, so $g$ and all its partial derivatives vanish at each $q_c$. On the torus $f_\tau$ is a monomial times $g$, so $f_\tau$ and its partial derivatives vanish at $q_c$. The $T_i$ are the characters of a basis of $M$, so $q_c$ is a singular zero of $f_\tau$. $\square$

The hypothesis of Lemma 12.27.6, that $H_\Sigma$ is not regular at $q$, is the special case in which $h_\tau$ alone is not part of a regular system of parameters. So Lemma 12.29.6 is stronger, and its proof is the same. With it, the proofs of Proposition 12.27.7, part 2, and Lemma 12.27.11, part 2, give transversality in place of regularity. The only change is in case 2 of Proposition 12.27.7, which loses its singularity condition.

**Lemma 12.29.7 (transversally bad points).** Assume (T0) and (T1') of Definition 12.27.2, and let $\Sigma_M$ be the fan of Proposition 12.27.7. Use the pair $(D_{\Sigma_M}, G_{\Sigma_M})$ of Section 12.27, so that $D_{\Sigma_M}$ is the side of $F$.

1. Let $q$ be a closed point of $\operatorname{Supp} D_{\Sigma_M} \cap \operatorname{Supp} G_{\Sigma_M}$, and let $q \in O_\tau$ with $\tau \in \Sigma_M$. Then $D_{\Sigma_M} = H_{\Sigma_M}$ near $q$, and $H_{\Sigma_M}$ is transversal at $q$, except in these two cases. (Case 1) $\tau \subseteq P_j$ and $b_j(q) \in \Lambda_j$ for some $j$. (Case 2') $\tau$ is an exceptional face $\omega$.
2. Assume also (T2). Fix $j$ and $\lambda \in \Lambda_j$, and let $\Sigma'$, $Y'$, $W$ and $X'$ be as in Lemma 12.27.11. Let $q$ be a closed point of $Y'$ over $W$ in $\operatorname{Supp} D' \cap \operatorname{Supp} G'$, and let $q \in O_{\tau'}$. Then $D' = H'$ near $q$. (a) If $\tau'$ has a ray with $w_\beta > 0$, then $H'$ is transversal at $q$. (b) If $\tau' \subseteq P_{\mathbb{R}} \times 0$, then $X' \to X_M$ is an isomorphism near $q$, and $H'$ is transversal at $q$, except when the image $p$ of $q$ in $X_M$ is a point of case 1 for a pair $(j', \lambda') \ne (j, \lambda)$ or a point of case 2'.

We call the points of case 1 and case 2' the *transversally bad points*. Case 2' contains case 2 of Proposition 12.27.7, and case 1 is the same as there.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Part 1. Since $\mu$ is linear on $\tau$, Lemma 12.27.4, part 4, gives $M(\tau) \ne \emptyset$ and $D_{\Sigma_M} = H_{\Sigma_M}$ near $q$. By Lemma 12.25.3, part 1, with $h = F$, the local equation of $H_{\Sigma_M}$ on $U_\tau$ is $h_\tau$. Suppose that $H_{\Sigma_M}$ is not transversal at $q$. Let $v$ be a point in the relative interior of $\tau$. By Lemma 12.25.3, part 6, $f_\tau = \operatorname{in}_v F$, and by Lemma 12.29.6 each $q_c$ is a singular zero of $\operatorname{in}_v F$ on the torus. If $v$ is not in the relative interior of an exceptional face, the second paragraph of the proof of Proposition 12.27.7, part 2, applies word for word and gives case 1. If $v$ is in the relative interior of an exceptional face $\omega$, the third paragraph of that proof gives $\tau = \omega$, which is case 2'.

Part 2. Since $\mu'$ is linear on $\tau'$, Lemma 12.27.8, part 5, gives $M'(\tau') \ne \emptyset$ and $D' = H'$ near $q$. Suppose that $H'$ is not transversal at $q$. In case (a), let $(v, w_\beta)$ be a point of the relative interior of $\tau'$. Then $w_\beta > 0$ and $v \in P \cap \mathbb{R}^4_{\ge 0}$. By Lemma 12.25.3, part 6, and Lemma 12.27.8, part 3, $f_{\tau'} = \operatorname{in}_{(v, w_\beta)} \tilde h = \operatorname{in}_{(v, w_\beta)} F^\flat$. By Lemma 12.29.6, applied to $\tilde h$ on $Y'$, this face has a singular zero on $T'$. This contradicts (T2). In case (b), Lemma 12.27.11, part 1, shows that $Y' \to Y_P$ is an isomorphism over $U_{\tau'}$, so $X' \to X_M$ is an isomorphism near $q$, and the pair at $q$ is the pair of $X_M$ at $p$, because the pair of Lemma 12.16.68 changes only over the centers. Under $U_P \cong X_{\Sigma^P}(P_N) \times \mathbb{G}_m \subseteq Y_P$ of Lemma 12.27.8, part 1, the toric divisor $E_\rho$ of $X_M$ for a ray $\rho$ of $\tau'$ corresponds to the toric divisor $E_\rho$ of $Y_P$. So $H'$ is transversal at $q$ if and only if $H_{\Sigma_M}$ is transversal at $p$. By part 1 this holds unless $p$ is a transversally bad point. If $p$ is a point of case 1 for $(j, \lambda)$, then $b_0(p) = \lambda$, that is, $\beta(p) = 0$. This is false, because $\beta$ is a unit on $U_{\tau'}$ by Lemma 12.27.11, part 1. $\square$

### Theorem 12.16.17 in log form

The first toric theorem is the easiest case. The toric modification of Theorem 12.16.17 is built from the Newton polyhedron in the coordinates $x_1, \dots, x_n$, so every coordinate hyperplane becomes a union of toric divisors. If $E$ is a union of coordinate hyperplanes, its preimage is snc for free, and the only point to check is the transversality of $D_F$ near $Z'$. Step 3 of the proof of Theorem 12.16.17 already gives it.

**Theorem 12.29.8 (Theorem 12.16.17 in log form).** Let $k$ be a field, let $n \ge 1$, and let $F$ and $\beta$ be as in the notation before Theorem 12.16.17, so that no $x_i$ with $\beta_i > 0$ divides $F$. Assume (ND). Let $I \subseteq \{1, \dots, n\}$ be a set that contains each $i$ with $\beta_i > 0$, and put $E = V(\prod_{i \in I} x_i)$. Let $\sigma_0 \colon X_\Sigma \to \mathbb{A}^n_k$, $D_F$, $D_M$ and $Z'$ be as in Steps 1 and 4 of the proof of Theorem 12.16.17. Then:

1. $\sigma_0^{-1}(E)_{\rm red}$ is snc.
2. There is an open set $V \supseteq Z'$ of $X_\Sigma$ on which $(\sigma_0^{-1}(E) + D_F + D_M)_{\rm red}$ is snc.
3. Let $\pi \colon W \to X_\Sigma$ be the sequence of Lemma 12.29.4 for $Y = X_\Sigma$, $E_Y = \sigma_0^{-1}(E)_{\rm red}$, $A = D_M$ and $A' = D_F$, and put $\sigma = \sigma_0 \circ \pi$. Then $W$ is regular and integral, $\sigma$ is projective and birational, $\sigma$ is an isomorphism over $\mathbb{A}^n_k \setminus V(J)$, $J \mathcal{O}_W$ is invertible, and $\sigma^{-1}(E)_{\rm red}$ is snc. The sequence of Proposition 12.16.10 in Step 5 of the proof of Theorem 12.16.17 has the same properties.

For $n = 4$ and $k$ algebraically closed of characteristic $p > 0$, this is $\mathrm{K1}^{\log}$ for the log datum $(\mathbb{A}^4_k, E, \operatorname{div} x^\beta, \operatorname{div} F)$.

Lean: none.

Status: proved here, given [CLS, Chapter 7 and Theorem 11.1.9] over $k$ and [CJS20, Lemma 3.2].

*Proof.* Step 1 (the preimage of $E$). Let $\tau \in \Sigma$, and use the coordinates $u_1, \dots, u_k, t_{k+1}, \dots, t_n$ of $U_\tau$ from Step 3 of the proof of Theorem 12.16.17. We have $e_i = \sum_{j \le n} \langle \rho_j, e_i \rangle \rho_j^*$ in $M$, so on $U_\tau$
$$x_i = \chi^{e_i} = \prod_{j \le k} u_j^{\langle \rho_j, e_i \rangle} \cdot \prod_{j > k} t_j^{\langle \rho_j, e_i \rangle}.$$
The second product is a unit, and the exponents $\langle \rho_j, e_i \rangle$ with $j \le k$ are at least 0, because $\rho_j \in \mathbb{R}^n_{\ge 0}$. So $\sigma_0^{-1}(E) \cap U_\tau = V(\prod_{j \in S} u_j)$, where $S$ is the set of the $j \le k$ with $\langle \rho_j, e_i \rangle > 0$ for some $i \in I$. This is a union of coordinate hyperplanes of $U_\tau \cong \mathbb{A}^k \times \mathbb{G}_m^{n-k}$, so it is snc. The charts $U_\tau$ cover $X_\Sigma$. This proves part 1.

Step 2 (the clause at $Z'$). Let $q \in Z'$, and let $q \in O(\tau)$, where $\tau$ has $k$ rays. By Step 3 of the proof of Theorem 12.16.17, case (ii) holds for $\tau$, and $u_1, \dots, u_k, \tilde F$ are part of a regular system of parameters of $\mathcal{O}_{U_\tau, q}$. This holds for all $i \le k$, and not only for those with $d_i > 0$. On $U_\tau$ the divisor $D_F$ has the local equation $\tilde F$, and $D_M = \sum_{i \le k} d_i V(u_i)$, by Step 4 of that proof. The toric divisors $D_\rho$ with $\rho \notin \tau$ do not meet $U_\tau$. So on $U_\tau$
$$(\sigma_0^{-1}(E) + D_F + D_M)_{\rm red} = V\Big(\tilde F \prod_{j \in S \cup S_M} u_j\Big), \qquad S_M = \{i \le k : d_i > 0\}.$$
The divisor $V(\tilde F)$ is regular at $q$, so its only component through $q$ has the local equation $\tilde F$. The components through $q$ have the local equations $\tilde F$ and $u_j$ with $j \in S \cup S_M$, and these are part of $u_1, \dots, u_k, \tilde F$. So the divisor is snc at $q$. By Lemma 12.29.3 the set $V$ of the points where it is snc is open, and it contains $Z'$. This proves part 2.

Step 3 (the finish). By Step 4 of the proof of Theorem 12.16.17, $D_F$ and $D_M$ are effective with no common component, and $Z' = \operatorname{Supp} D_M \cap \operatorname{Supp} D_F$. The variety $X_\Sigma$ is regular and integral. By parts 1 and 2, Lemma 12.29.4 applies. It gives $\pi$ with $J' \mathcal{O}_W$ invertible, so $J \mathcal{O}_W = \mathcal{O}(-E_0) \cdot J' \mathcal{O}_W$ is invertible. The variety $W$ is regular and integral, and $\pi$ is projective, birational, and an isomorphism over $X_\Sigma \setminus Z'$. As in Step 5 of the proof of Theorem 12.16.17, $Z' \subseteq \sigma_0^{-1}(V(J))$ and $\sigma_0$ is an isomorphism over $\mathbb{A}^n_k \setminus V(J)$ by Step 2 of that proof. So $\sigma$ is an isomorphism over $\mathbb{A}^n_k \setminus V(J)$. It is projective as a composite of projective morphisms [Har, Chapter II, Exercise 4.9], and it is birational. The set $\sigma^{-1}(E)$ is the preimage of $\sigma_0^{-1}(E)$ under $\pi$, so $\sigma^{-1}(E)_{\rm red} = \pi^{-1}(E_Y)_{\rm red}$, which is snc by Lemma 12.29.4, part 4. For the sequence of Proposition 12.16.10, use Lemma 12.29.5 in place of Lemma 12.29.4, with the open set of Step 4 of the proof of Theorem 12.16.17 as $V_0$.

For $n = 4$, $E$ is a reduced snc divisor that contains $\operatorname{Supp} \operatorname{div} x^\beta$, and $\operatorname{div} x^\beta$ and $\operatorname{div} F$ have no common component, so the tuple is a log datum. Its locus $Z$ is $V(J)$, so the conclusion is $\mathrm{K1}^{\log}$ for it. $\square$

The polynomial $F$ may be divisible by $x_i$ for an $i \in I$ with $\beta_i = 0$. Then $\operatorname{div} F$ has a component in $E$, which the conventions allow.

The theorem gives $\mathrm{K1}^{\log}$, but not the strong form. As the remark after Theorem 12.16.17 says, the toric step $\sigma_0$ is not a sequence of blowups along regular centers. The hypothesis on $E$ is used only in Step 1, where each component of $E$ must be a coordinate hyperplane in the coordinates of the Newton polyhedron. Proposition 12.29.11 shows that it cannot be dropped.

**Corollary 12.29.9 (the smallest test).** Let $k$ be algebraically closed of characteristic $p > 0$, let $a, b \ge 0$ with $a + b \ge 1$, and use the coordinates $x, y, w, z$ on $\mathbb{A}^4_k$. Put $F = z^p + w^2$, $D = \operatorname{div} x^a y^b$, $G = \operatorname{div} F$ and $E = V(xy)$. Then $\mathrm{K1}^{\log}$ holds for $(\mathbb{A}^4_k, E, D, G)$. For $p = 2$ it holds in the strong form.

Lean: none.

Status: proved here, given [CLS, Chapter 7 and Theorem 11.1.9] and [CJS20, Lemma 3.2].

*Proof.* The polynomial $F$ is divisible by neither $x$ nor $y$, because of the term $z^p$. So $D$ and $G$ have no common component, and $\operatorname{Supp} D \subseteq E$.

Let $p$ be odd. List the exponents in the order $(x, y, w, z)$, as before Corollary 12.16.19. Then $P = (0, 0, 0, p)$, $\beta = (a, b, 0, 0)$, and $g = w^2$ has the exponent $e = (0, 0, 2, 0)$. Since $p$ is odd, $w^2 \notin k[x, y, w]^p$, so the proof of Corollary 12.16.20 gives (ND). There $m = e - P = (0, 0, 2, -p)$, and $\delta = 1$. That proof holds for $a, b \ge 0$ with $a + b \ge 1$, as the paragraph before Corollary 12.16.19 says. The set $I$ of the indices of $x$ and $y$ contains the support of $\beta$. So Theorem 12.29.8 applies with $E = V(xy)$.

Let $p = 2$. Then $F = z^2 + w^2 = (z + w)^2$. Use the coordinates $x, y, z, w'$ with $w' = z + w$. Then $G = 2 V(w')$, and $(E + D + G)_{\rm red} = V(x y w')$, which is snc on $\mathbb{A}^4_k$. Lemma 12.29.4 applies with $Y = \mathbb{A}^4_k$, $E_Y = E$, $A = D$, $A' = G$ and $V = \mathbb{A}^4_k$. It gives blowups along regular centers in the non-invertible locus, after which $J$ is invertible and the preimage of $E$ is snc. The composite is an isomorphism over $\mathbb{A}^4_k \setminus Z$, projective and birational, and its source is regular and integral. This is the strong form. $\square$

For odd $p$ we do not claim the strong form, because the proof goes through the toric modification $\sigma_0$.

**Example 12.29.10 (the chart with the boundary).** Let $p$ be odd, let $a = 1$ and $b = 0$, and keep $E = V(xy)$. This is Example 12.16.18 with the boundary added. Use the cone $\tau_0 = \operatorname{cone}(e_x, \rho, e_y)$ and the coordinates $u_1, u_2, y, t$ of $U_{\tau_0} \cong \mathbb{A}^3 \times \mathbb{G}_m$ from that example, so that
$$x = u_1 u_2^{2p}, \qquad z = u_2^2 t, \qquad w = u_2^p t^{(p+1)/2}, \qquad F = u_2^{2p} t^p (1 + t).$$
On this chart $D_F = V(1 + t)$ and $D_M = V(u_1)$. The preimage of $V(x)$ is $V(u_1 u_2)$: the strict transform $V(u_1)$ and the toric divisor $V(u_2) = D_\rho \cap U_{\tau_0}$. The preimage of $V(y)$ is $V(y)$. So
$$(\sigma_0^{-1}(E) + D_F + D_M)_{\rm red} = V\big(u_1 u_2 y (1 + t)\big)$$
on $U_{\tau_0}$. The functions $u_1, u_2, y, 1 + t$ are part of a regular system of parameters at each point where they vanish, so this divisor is snc on $U_{\tau_0}$. By Example 12.16.18 the whole of $Z' = V(u_1, 1 + t)$ lies in $U_{\tau_0}$. The run of Lemma 12.29.4 has one step: the blowup of $Z'$, which is the stratum $V(u_1) \cap V(1 + t)$. In the chart $u_1 = (1 + t) u'$ the pair becomes $(V(u'), 0)$ after the common part is removed, and in the chart $1 + t = u_1 t'$ it becomes $(0, V(t'))$. So $J$ is invertible, and by [CJS20, Lemma 3.2] the total transform of $V(u_1 u_2 y (1 + t))$ is snc. The output is the weak principalization $W = \operatorname{Bl}_{Z'} X_\Sigma$ of Example 12.16.18, and $\sigma^{-1}(E)_{\rm red}$ is snc on it.

Lean: none.

Status: proved here, given Theorem 12.29.8.

### A non-toric boundary

In $\mathrm{K1}^{\log}$ the divisor $E$ is any snc divisor that contains $\operatorname{Supp} D$. It is natural to ask whether Theorem 12.29.8 holds for such an $E$ in place of a union of coordinate hyperplanes. It does not. The next proposition gives a datum for which no regular refinement and no finish in the non-invertible locus keeps the preimage of $E$ snc. This refutes only the toric route for this datum. The divisor $D$ there is regular, and Theorem 12.29.20 gives $\mathrm{K1}^{\log}$ for the same datum, given [Cut09].

**Proposition 12.29.11 (the toric route fails for a non-toric $E$).** Let $k$ be algebraically closed of odd characteristic $p$, and put $c = (p + 1)/2$. Use the coordinates $x, y, z, w$ on $\mathbb{A}^4_k$, and put
$$F = z^p + w^2, \qquad D = \operatorname{div} x, \qquad G = \operatorname{div} F, \qquad E = V(x) \cup E', \qquad E' = V\big(w - (y - 1 - z)^2\big).$$
Then:

1. $E$ is snc, $\operatorname{Supp} D \subseteq E$, and the pair $(F, x)$ satisfies (ND).
2. Let $\Sigma$ be any regular refinement of $\Sigma_\Gamma$, let $\sigma_0 \colon X_\Sigma \to \mathbb{A}^4_k$ be the toric morphism, and let $W \to X_\Sigma$ be any finite sequence of blowups whose centers lie in the non-invertible locus of the transform of $J = (F, x)$. Let $\sigma \colon W \to \mathbb{A}^4_k$ be the composite. Then $\sigma^{-1}(E)_{\rm red}$ is not snc.

Lean: none.

Status: proved here. A referee confirmed the identity $\varphi = s u_2^p - Y'^2$ below by machine; the proof does not use this.

*Proof.* Part 1. The divisor $E'$ is the graph of a function of $(y, z)$, so it is regular. The differentials $dx$ and $d(w - (y - 1 - z)^2)$ are linearly independent at each point, because only the second involves $dw$. So $V(x)$ and $E'$ meet transversally, and $E$ is snc. The pair $(F, x)$ is the pair of Example 12.16.18, which checks (ND).

Part 2. Step 1 (the ray $\rho$). List the exponents in the order $(x, y, z, w)$, and put $\rho = (2p, 0, 2, p)$. It is primitive, because $p$ is odd. The points $A = (1, 0, 0, 0)$, $B = (0, 0, p, 0)$ and $C = (0, 0, 0, 2)$ have the $\rho$-weight $2p$, and $\langle \rho, e_y \rangle = 0$. So the face $\Gamma_\rho$ contains $\operatorname{conv}(A, B, C) + \mathbb{R}_{\ge 0} e_y$. The vectors $B - A$, $C - A$ and $e_y$ are linearly independent, so $\Gamma_\rho$ has dimension 3, and it is a facet of the 4-dimensional polyhedron $\Gamma$. A weight $u$ that is minimized on all of $\Gamma_\rho$ is orthogonal to $B - A$, $C - A$ and $e_y$, so it is a multiple of $\rho$. So the normal cone of $\Gamma_\rho$ is the ray $\operatorname{cone}(\rho)$, and it is a cone of $\Sigma_\Gamma$.

Step 2 ($\rho$ is a ray of $\Sigma$). Let $\sigma \in \Sigma$ be the cone whose relative interior contains $\rho$. Since $\Sigma$ refines $\Sigma_\Gamma$, $\sigma$ lies in a cone $\sigma'$ of $\Sigma_\Gamma$. Let $\kappa$ be the smallest face of $\sigma'$ that contains $\rho$. A face of a cone that contains a point of the relative interior of a convex subset contains the whole subset, so $\sigma \subseteq \kappa$. The point $\rho$ lies in the relative interior of $\kappa$ and of $\operatorname{cone}(\rho)$, which are cones of $\Sigma_\Gamma$, so $\kappa = \operatorname{cone}(\rho)$. So $\sigma \subseteq \operatorname{cone}(\rho)$, and $\sigma = \operatorname{cone}(\rho)$. So $U_\rho$ is an open subset of $X_\Sigma$.

Step 3 (the chart $U_\rho$). With $\rho_4 = (0, 0, 1, c)$, the vectors $e_x, \rho, e_y, \rho_4$ form a basis of $N$, as in Example 12.16.18. Let $u_1, u_2, y, t$ be the dual characters. Then
$$U_\rho = \operatorname{Spec} k[u_2, u_1^{\pm 1}, y^{\pm 1}, t^{\pm 1}], \qquad x = u_1 u_2^{2p}, \quad z = u_2^2 t, \quad w = u_2^p t^c.$$
The exponent matrix of $(u_1, u_2, t)$ in $(x, z, w)$ has the determinant $2c - p = 1$. On $U_\rho$,
$$J \mathcal{O}_{U_\rho} = \big( u_2^{2p} t^p (1 + t), \ u_1 u_2^{2p} \big) = u_2^{2p} \big( t^p (1 + t), u_1 \big) = (u_2^{2p}),$$
because $u_1$ is a unit. So $J \mathcal{O}$ is invertible on $U_\rho$. By induction on the blowups, each center misses the preimage of $U_\rho$, because $J$ is invertible there, and the preimage of $U_\rho$ maps isomorphically onto $U_\rho$. So $U_\rho$ is an open subset of $W$, and $\sigma^{-1}(E) \cap U_\rho = \sigma_0^{-1}(E) \cap U_\rho$.

Step 4 (the preimage of $E$ on $U_\rho$). The preimage of $V(x)$ is $V(u_1 u_2^{2p}) = V(u_2)$. The preimage of $E'$ is $V(\varphi)$, with
$$\varphi = u_2^p t^c - (y - 1 - u_2^2 t)^2.$$
So $\sigma^{-1}(E) \cap U_\rho = V(u_2 \varphi)$. The function $\varphi$ is not divisible by $u_2$, because $\varphi|_{u_2 = 0} = -(y - 1)^2 \ne 0$.

Step 5 (a point where the clause fails). Let $P_1 \in U_\rho$ be the point with $(u_1, u_2, y, t) = (1, 0, 1, 1)$. It maps to $(x, y, z, w) = (0, 1, 0, 0)$, which lies in $Z = V(x, z^p + w^2)$ and on $E'$. Put $Y' = y - 1 - u_2^2 t$ and $s = t^c$, a unit near $P_1$. The maximal ideal $\mathfrak{m}$ of $R = \mathcal{O}_{W, P_1}$ is generated by $u_1 - 1, u_2, y - 1, t - 1$, and $Y' \equiv y - 1$ modulo $\mathfrak{m}^2$. So $u_1 - 1, u_2, Y', t - 1$ is a regular system of parameters, and
$$\varphi = s u_2^p - Y'^2.$$
Suppose that $\sigma^{-1}(E)_{\rm red}$ is snc at $P_1$. The ring $R$ is a UFD, so $\varphi = \varepsilon \prod_{a \le l} f_a^{n_a}$ with $\varepsilon$ a unit and $f_1, \dots, f_l$ pairwise non-associate primes, and $l \ge 1$ because $\varphi(P_1) = 0$. The components of $\sigma^{-1}(E)_{\rm red}$ through $P_1$ are $V(u_2)$ and the $V(f_a)$, with these local equations, and no $f_a$ is associate to $u_2$, by step 4. By snc, $u_2, f_1, \dots, f_l$ are part of a regular system of parameters of $R$. Put $\bar R = R/(u_2)$. It is a regular local ring, and the images $\bar f_a$ are part of a regular system of parameters of $\bar R$ [Mat, Theorem 14.2]. In $\bar R$ we have $\bar\varphi = -\bar Y'^2$, and $\bar Y'$ is part of a regular system of parameters, so it is a prime element. In the UFD $\bar R$ each $\bar f_a$ is a non-unit that divides $\bar Y'^2$, so it is associate to a power of $\bar Y'$, and it is associate to $\bar Y'$, because $\bar f_a \notin \bar{\mathfrak{m}}^2$. So $\sum_a n_a = 2$. If $l = 2$, then $\bar f_1$ and $\bar f_2$ are both associate to $\bar Y'$, so their classes in $\bar{\mathfrak{m}}/\bar{\mathfrak{m}}^2$ are dependent, which is false. So $l = 1$, $n_1 = 2$, and $\varphi = \varepsilon f_1^2$. Now put $R' = R/(Y')$, a regular local ring in which $u_2$ is part of a regular system of parameters, so a prime element. In $R'$ we have $\bar\varepsilon \bar f_1^2 = s u_2^p$. This is not 0, so $\bar f_1 \ne 0$, and the exponent of the prime $u_2$ in the left side is even. In the right side it is $p$, which is odd. This is a contradiction. So $\sigma^{-1}(E)_{\rm red}$ is not snc at $P_1$. $\square$

The proof shows more: $V(\varphi)$ is singular at $P_1$, because $\varphi \in \mathfrak{m}^2$, and it has only one branch there. So the failure is not a failure of transversality between two regular components. It is a singularity of the strict transform of $E'$, created by the toric modification. Near $P_1$ the pair $(V(u_2), V(\varphi))$ is a plane cusp $Y'^2 = s u_2^p$ times a surface, together with its tangent line $u_2 = 0$.

Proposition 12.29.11 refutes only the toric route: Theorem 12.16.17 with any refinement, followed by any finish in the non-invertible locus, such as Proposition 12.16.10 or Lemma 12.29.4. It does not refute $\mathrm{K1}^{\log}$ for this datum. The divisor $D = \operatorname{div} x$ is regular, and Theorem 12.29.20 gives $\mathrm{K1}^{\log}$ for $(\mathbb{A}^4_k, E, D, G)$, given [Cut09]. The cusp can also be resolved by hand over $U_\rho$, by blowups outside the non-invertible locus.

**Example 12.29.12 (a local repair).** Keep the notation of Proposition 12.29.11, and work on the open set $U_\rho$ of $W$, where $J$ is invertible. Change the coordinate $y$ to $Y' = y - 1 - u_2^2 t$, and put $s = t^c$, a unit. Then $\sigma^{-1}(E) \cap U_\rho = V(u_2) \cup V(Y'^2 - s u_2^p)$. We blow up $U_\rho$ along these centers.

1. Put $Y_0 = Y'$. For $i = 0, 1, \dots, (p - 3)/2$, blow up $V(u_2, Y_i)$ in the current $u_2$-chart. In the $u_2$-chart of this blowup, $Y_i = u_2 Y_{i+1}$, and the strict transform of $V(Y_i^2 - s u_2^{p - 2i})$ is $V(Y_{i+1}^2 - s u_2^{p - 2i - 2})$. The components of the preimage of $E$ there are $V(u_2)$, which is now the exceptional divisor, and this strict transform. In the $Y$-chart, $u_2 = Y_i v$, and the strict transform is $V(\psi)$ with $\psi = s Y_i^{p - 2i - 2} v^{p - 2i} - 1$. Both exponents are at least 1, so $V(\psi)$ misses $V(Y_i)$ and $V(v)$, which are the other components there. On $V(\psi)$ the functions $Y_i$ and $v$ are units, and $\partial \psi / \partial Y_i = (p - 2i - 2)/Y_i$ and $\partial \psi / \partial v = (p - 2i)/v$. One of $p - 2i - 2$ and $p - 2i$ is prime to $p$: for $i = 0$ the first is $p - 2$, and for $i \ge 1$ the second is $p - 2i$ with $0 < 2i < p$. So $V(\psi)$ is regular, and the preimage of $E$ is snc in the $Y$-chart.
2. After these $(p - 1)/2$ blowups, the $u_2$-chart has the components $V(u_2)$ and $V(Y^2 - s u_2)$, with $Y = Y_{(p-1)/2}$. The second is regular, but it is tangent to $V(u_2)$ along $V(u_2, Y)$. Blow up $V(u_2, Y)$. In the $u_2$-chart, $Y = u_2 Y''$, and the strict transform $V(s - u_2 Y''^2)$ misses $V(u_2)$; on it $Y''$ is a unit, so its derivative in $u_2$ is a unit, and it is regular. In the $Y$-chart, $u_2 = Y v$, and the components $V(Y)$, $V(v)$ and $V(Y - s v)$ all pass through $V(Y, v)$.
3. Blow up $V(Y, v)$. In the $Y$-chart, $v = Y v'$, and the components are $V(Y)$, $V(v')$ and $V(1 - s v')$, where the last misses $V(v')$ and is transversal to $V(Y)$. In the $v$-chart, $Y = v Y'''$, and the components are $V(v)$, $V(Y''')$ and $V(Y''' - s)$, where the last misses $V(Y''')$.

After these blowups the preimage of $E$ is snc over $U_\rho$. Each center is regular and closed in the blown-up $U_\rho$: the center of step 1 for $i + 1$ is the intersection of the last exceptional divisor with the reduced strict transform, which misses the exceptional divisor in the $Y$-chart, and the same holds in steps 2 and 3. All centers lie in the preimage of $D_\rho \cap U_\rho$, which maps into $V(x, z, w) \subseteq Z$. So the isomorphism over $\mathbb{A}^4_k \setminus Z$ is kept, and $J$ stays invertible. The centers do not lie in the non-invertible locus, so this repair is in the weak form.

Lean: none.

Status: proved here. A referee checked the chart formulas by machine for $p = 3, 5, 7, 11$; the proof does not use this.

The repair is local on $U_\rho$. The first center is the closure of $V(u_2, Y')$ in $X_\Sigma$, and it meets the non-invertible locus $Z' = V(u_1, 1 + t)$ of the chart $U_{\tau_0}$ at $u_1 = 0$. A global repair would have to check the charts there and the interplay with the finish of Lemma 12.29.4. We do not do this. For this datum it is not needed, because Theorem 12.29.20 applies.

### Theorem RT in log form

Now we turn to Theorem 12.27.13. Its output $X_N$ is glued from two kinds of toric pieces: the toric variety $X_M$ of Stage M, and the toric varieties $Y'_l$ of Stage β, which use the flat coordinates of a direction. On both kinds of pieces a coordinate hyperplane of $\mathbb{A}^4$ pulls back to a union of toric divisors. So for a toric $E$ the snc clause reduces to the transversality of the non-monomial divisor, which Lemma 12.29.7 controls. The exceptional faces need a new condition, because there the theorem does nothing and the original divisor $V(F)$ stays.

**Theorem 12.29.13 (Theorem RT in log form).** Let $k$ be algebraically closed, and assume (T0), (T1'), (T2) and (T3) of Definition 12.27.2. Let $I \subseteq \{1, 2, 3, 4\}$ contain each $i$ with $\gamma_i > 0$, put $E = V(\prod_{i \in I} x_i)$, $H = \operatorname{div} F$ and $M = \operatorname{div} x^\gamma$. Put
$$S^{\log}_{\rm exc} = \bigcup_{\omega \text{ exceptional}} \{ q \in O_\omega \cap Z \text{ closed} : (H + E)_{\rm red} \text{ is not snc at } q \}.$$
Let $\rho_N \colon X_N \to \mathbb{A}^4_k$ be the sequence of Theorem 12.27.13, with the pair $(D_N, G_N)$ of Lemma 12.16.68, where $D_N$ is the side of $F$ and $G_N$ is the side of $x^\gamma$. Put $E_N = \rho_N^{-1}(E)_{\rm red}$ and $Z_N = \operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. Then:

1. $E_N$ is snc.
2. Let $x$ be a closed point of $Z_N$ whose image in $\mathbb{A}^4_k$ is not in $S^{\log}_{\rm exc}$. Then $(E_N + D_N + G_N)_{\rm red}$ is snc at $x$.
3. If $S^{\log}_{\rm exc} = \emptyset$, then $\mathrm{K1}^{\log}$ holds in the strong form for the log datum $(\mathbb{A}^4_k, E, M, H)$. This holds in particular if (T1) holds.

Lean: none.

Status: proved here, given Theorem 12.25.7 and [CJS20, Lemma 3.2].

*Proof.* We use the notation of the proof of Theorem 12.27.13: the fan $\Sigma_M$, the pairs $l = (j, \lambda)$, the fans $\Sigma'_l$, $Y'_l = X_{\Sigma'_l}$, and the sets $K_l \subseteq V_l \subseteq U_{P_j}$. For a pair $l$ we write $e$ for the lattice vector of Definition 12.27.2, part 5.

Part 1. By Proposition 12.27.12, $X_N \to X_M$ is an isomorphism over $X_M \setminus \bigcup_l K_l$, and over $V_l$ the space $X_N$ is $Y'_l$ over $V_l$. Since $K_l \subseteq V_l$, the preimages of $X_M \setminus \bigcup_l K_l$ and of the $V_l$ cover $X_N$. Being snc is local, so it is enough to treat these open sets.

On $X_M$ each $x_i$ is the character $\chi^{e_i}$, which is regular because the rays of $\Sigma_M$ lie in the orthant, and $\operatorname{div} \chi^{e_i} = \sum_\rho \langle \rho, e_i \rangle E_\rho$. So the preimage of $E$ in $X_M$ is a union of toric divisors. On a chart $U_\tau \cong \mathbb{A}^r \times \mathbb{G}_m^{4-r}$ of the regular fan $\Sigma_M$, the toric divisors are coordinate hyperplanes $V(T_i)$, so a union of toric divisors is snc. This treats the preimage of $X_M \setminus \bigcup_l K_l$.

Fix $l = (j, \lambda)$. On $U_P$, with $P = P_j$, the computation of Lemma 12.27.8, part 2, gives
$$x_i = b_0^{\langle e, e_i \rangle} \chi^{e'_i}, \qquad e'_i = e_i - \langle e, e_i \rangle m_0 \in e^\perp.$$
Here $b_0 = \lambda (1 + \beta)$ is a unit on $U_P = \{\beta \ne -1\}$, so its pullback is a unit on the preimage of $V_l$. The character $\chi^{e'_i}$ of $N'$ has the weight $\langle \rho, e'_i \rangle = \langle \rho, e_i \rangle \ge 0$ at each ray $\rho$ of $\Sigma^P$, and the weight 0 at $e_\beta$. So it is regular on $Y_P$, its pullback to $Y'_l$ is a regular character, and its divisor on $Y'_l$ is a sum of toric divisors. So over $V_l$ the preimage of $E$ is a union of toric divisors of the regular toric variety $Y'_l$, and it is snc as before.

Part 2. Let $p$ be the image of $x$ in $X_M$. Let $\mathcal{T}$ be the set of the toric divisors through $x$ of the toric piece that we use near $x$, that is, the divisors $E_\rho$ for the rays $\rho$ of the cone with $x$ in its orbit. In each case below, we show three things near $x$: the components of $E_N$ and of $G_N$ through $x$ are in $\mathcal{T}$; $D_N = H'$ for the closure $H'$ of the non-toric part of the divisor of $F$ or $\tilde h$; and $H'$ is transversal at $x$. Then the components of $(E_N + D_N + G_N)_{\rm red}$ through $x$ are $H'$ and some divisors in $\mathcal{T}$. Their local equations are a local equation of $H'$ and some of the coordinates $T_i$, which are part of a regular system of parameters by transversality. So the divisor is snc at $x$.

Case (a): $p \in K_l$ for some $l = (j, \lambda)$. Over $V_l$, $X_N$ is $Y'_l$, and $x \in O_{\tau'}$ for a cone $\tau' \in \Sigma'_l$. By step 5 (i) of the proof of Theorem 12.27.13, $\tau'$ has a ray with $w_\beta > 0$. Lemma 12.27.8, parts 4 and 5, hold with $W = V_l$, as in step 4 of that proof. So $D_N = H'$ near $x$, $G_N$ is a sum of toric divisors of $Y'_l$, and by Lemma 12.29.7, part 2 (a), $H'$ is transversal at $x$. By part 1, $E_N$ is a union of toric divisors of $Y'_l$ near $x$.

Case (b): $p$ lies in no $K_l$, and $p$ is not a transversally bad point. Then $X_N \to X_M$ is an isomorphism near $p$, and the pair and $E_N$ near $x$ are those of $X_M$ near $p$, because the pair of Lemma 12.16.68 changes only over the centers. So $p \in \operatorname{Supp} D_M \cap \operatorname{Supp} G_M$, where $(D_M, G_M) = (D_{\Sigma_M}, G_{\Sigma_M})$. By Lemma 12.29.7, part 1, $D_M = H_{\Sigma_M}$ near $p$, and $H_{\Sigma_M}$ is transversal at $p$. By Lemma 12.27.3, $G_M$ is a sum of toric divisors, and by part 1 so is $E_M$.

Case (c): $p$ lies in no $K_l$, and $p$ is a transversally bad point of case 1. So $p \in O_\tau$ with $\tau \subseteq P_j$ and $b_j(p) = \lambda \in \Lambda_j$. Put $l = (j, \lambda)$. Step 5 (ii) of the proof of Theorem 12.27.13 shows that $p \in V_l$, that $\tau + e_\beta \in \Sigma'_l$, and that $x \in O_{\tau + e_\beta}$ in $Y'_l$. This cone has the ray $e_\beta$. As in case (a), Lemma 12.27.8, part 5, Lemma 12.29.7, part 2 (a), and part 1 give the three claims.

Case (d): $p$ lies in no $K_l$, and $p$ is a transversally bad point of case 2' but not of case 1. So $p \in O_\omega$ for an exceptional face $\omega$. As in case (b), $X_N \to X_M$ is an isomorphism near $p$, with the same pair and the same $E_N$. By Proposition 12.27.7, part 1, $\omega \in \Sigma_M$, and the chart $U_\omega$ of $X_M$ maps by the identity onto the open set $U_\omega$ of $\mathbb{A}^4$. The rays of $\omega$ are coordinate rays $e_i$, and $\operatorname{val}(e_i) = 0$ because no coordinate divides $F$. So $\varphi(e_i) = \gamma_i \ge 0$, and by Lemma 12.27.3, on $U_\omega$,
$$G_M = \sum_{e_i \in \omega} \gamma_i E_{e_i} = M|_{U_\omega}, \qquad D_M = H_{\Sigma_M} = H|_{U_\omega}.$$
The second equality uses $h_\omega = F$, as in the proof of Proposition 12.27.7, part 2, and the first uses that the $x_i$ with $e_i \notin \omega$ are units on $U_\omega$. The preimage of $E$ in $U_\omega$ is $E \cap U_\omega$. So near $p$ the divisor $(E_M + D_M + G_M)_{\rm red}$ is $(E + H + M)_{\rm red} = (E + H)_{\rm red}$ near the image $q$ of $p$, because $\operatorname{Supp} M \subseteq E$. The point $x$ lies over $Z$ by Lemma 12.16.68, part 3, so $q \in O_\omega \cap Z$, and $q$ is closed. By hypothesis $q \notin S^{\log}_{\rm exc}$, so $(E + H)_{\rm red}$ is snc at $q$, and $(E_N + D_N + G_N)_{\rm red}$ is snc at $x$.

Part 3. Put $B_N = (E_N + D_N + G_N)_{\rm red}$. By Lemma 12.29.3 the set of the points where $B_N$ is not snc is closed in $X_N$. Its intersection with $Z_N$ is closed. If it were not empty, it would contain a closed point of $X_N$, which is a closed point of $Z_N$. By part 2 this is impossible. So $B_N$ is snc on an open set $V \supseteq Z_N$. By Lemma 12.16.68, part 1, $D_N$ and $G_N$ are effective with no common component, and $X_N$ is a regular variety. It is integral, because each center is a proper closed subset of an integral scheme. Lemma 12.29.4 applies with $Y = X_N$, $E_Y = E_N$ (snc by part 1), $A = G_N$ and $A' = D_N$. It gives $\pi \colon W \to X_N$, and we put $\sigma = \rho_N \circ \pi$. Then:

- $W$ is regular and integral, and $\sigma$ is projective and birational [Har, Chapter II, Exercise 4.9].
- By Lemma 12.16.68, part 2, $(F, x^\gamma) \mathcal{O}_{X_N} = \mathcal{O}(-C) \cdot (\mathcal{O}(-D_N) + \mathcal{O}(-G_N))$ for an effective divisor $C$. So $(F, x^\gamma) \mathcal{O}_W$ is invertible, and at each stage the non-invertible locus of the transform of $(F, x^\gamma)$ is the non-invertible locus of the transform of $\mathcal{O}(-D_N) + \mathcal{O}(-G_N)$.
- The centers of $\rho_N$ are regular and closed, and they lie in the non-invertible locus by Lemma 12.16.68, part 3. The centers of $\pi$ are regular and closed, and they lie in the non-invertible locus by the previous item.
- All the centers lie over $Z$, so $\sigma$ is an isomorphism over $\mathbb{A}^4_k \setminus Z$.
- $\sigma^{-1}(E)_{\rm red} = \pi^{-1}(E_N)_{\rm red}$ is snc by Lemma 12.29.4, part 4.

So $\mathrm{K1}^{\log}$ holds in the strong form. If (T1) holds, no face is exceptional, and $S^{\log}_{\rm exc} = \emptyset$. $\square$

**Remark 12.29.14 (the log exceptional set).** Let $q \in O_\omega \cap Z$ with $\omega$ exceptional. If $V(F)$ is reduced near $q$ and singular at $q$, then $q \in S^{\log}_{\rm exc}$. So $S^{\log}_{\rm exc}$ contains the closed points of $Z \cap \operatorname{Sing} V(F) \cap \bigcup_\omega O_\omega$ at which $F$ is reduced. It can be larger. A point where $V(F)$ is regular but tangent to a coordinate hyperplane $V(x_i)$ with $i \in I$ and $e_i \in \omega$ lies in $S^{\log}_{\rm exc}$. At a point $q \in O_\omega \cap V(F)$, the hyperplanes of $E$ through $q$ are the $V(x_i)$ with $i \in I$ and $e_i \in \omega$. If some $\partial F / \partial x_j$ with $e_j \notin \omega$ or $j \notin I$ is not 0 at $q$, then $dF(q)$ is not in the span of these $dx_i(q)$, so $F$ and these $x_i$ are part of a regular system of parameters at $q$, and $(H + E)_{\rm red}$ is snc at $q$. We use this test below. In Theorem 12.27.13 the bad points of case 2 lie over $B_{\rm exc}$, and the theorem does not treat them. In Theorem 12.29.13 the larger set $S^{\log}_{\rm exc}$ is left. In the examples below, a second procedure covers it.

The examples need a patching statement with the snc clause. It is Proposition 12.27.12 with one more check.

**Proposition 12.29.15 (log patching).** Let $k$ be a field, let $U$ be a regular quasi-projective variety over $k$ of dimension at most 4, and let $(U, E, D, G)$ be a log datum. Let $V_l$, $K_l$ and $\Pi_l \colon V'_l \to V_l$, for $l = 1, \dots, s$, be as in Proposition 12.27.12, and assume that $V_1 \cup \dots \cup V_s \supseteq Z$. Let $(D'_l, G'_l)$ be the pair of $\Pi_l$. Assume for each $l$:

1. $\Pi_l^{-1}(E \cap V_l)_{\rm red}$ is snc;
2. $(\Pi_l^{-1}(E \cap V_l) + D'_l + G'_l)_{\rm red}$ is snc at each closed point of $\operatorname{Supp} D'_l \cap \operatorname{Supp} G'_l$.

Then $\mathrm{K1}^{\log}$ holds in the strong form for $(U, E, D, G)$.

Lean: none.

Status: proved here, given [CJS20, Lemma 3.2].

The conditions of Lemma 12.16.68 are symmetric in $D$ and $G$, so it does not matter which side is in $E$.

*Proof.* Let $\rho \colon X \to U$ be the sequence of Proposition 12.27.12, with the pair $(D_X, G_X)$, and put $E_X = \rho^{-1}(E)_{\rm red}$ and $Z_X = \operatorname{Supp} D_X \cap \operatorname{Supp} G_X$. The map $\rho$ is an isomorphism over $U \setminus \bigcup_l K_l$, where $E$ is snc, and the preimage of $V_l$ is $V'_l$ with the pair of $\Pi_l$. These open sets cover $X$, because $K_l \subseteq V_l$. By hypothesis 1, $E_X$ is snc. Let $x$ be a closed point of $Z_X$. By Lemma 12.16.68, part 3, $\rho(x) \in Z$, so $\rho(x) \in V_l$ for some $l$. Then $x$ is a closed point of $V'_l$ in $\operatorname{Supp} D'_l \cap \operatorname{Supp} G'_l$, and by hypothesis 2, $(E_X + D_X + G_X)_{\rm red}$ is snc at $x$. Now part 3 of the proof of Theorem 12.29.13 applies word for word, with $U$ in place of $\mathbb{A}^4_k$. $\square$

### Cases (S) and (R) in log form

**Corollary 12.29.16 (case (S) in log form).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a \ge 1$ and $b \ge 0$, and let $F = z^p + (w^2 - y^3)^2 + w^5$. Put $E = V(xy)$. Then $\mathrm{K1}^{\log}$ holds in the strong form for $(\mathbb{A}^4_k, E, \operatorname{div} x^a y^b, \operatorname{div} F)$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and [CJS20, Lemma 3.2].

*Proof.* We use procedures 1 and 2 and the sets $K_1 = Z \cap \{wz = 0\}$, $V_1 = \mathbb{A}^4 \setminus L_2$, $K_2 = Z \cap L_2$ and $V_2 = \{wz \ne 0\}$ of the proof of Theorem 12.27.21. They satisfy the hypotheses of Proposition 12.27.12, and $V_1 \cup V_2 = \mathbb{A}^4$. The divisor $E = V(xy)$ is a union of coordinate hyperplanes for the coordinates $x, y, w, z$ of procedure 1 and for the coordinates $x, y, w', z'$ of procedure 2, and it contains $\operatorname{Supp} \operatorname{div} x^a y^b$. So Theorem 12.29.13 applies to both procedures. By its parts 1 and 2, the hypotheses of Proposition 12.29.15 hold if $S^{\log}_{\rm exc}$ of procedure $l$ does not meet $V_l$, for $l = 1, 2$. We use the test of Remark 12.29.14.

Procedure 1. By Lemma 12.27.18, part 4, the exceptional faces are $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$. Their orbits lie in $\{y = 0, \ wz \ne 0\}$, and on $\{y = 0\}$
$$F|_{y = 0} = z^p + w^4 + w^5, \qquad \frac{\partial F}{\partial w}\Big|_{y = 0} = w^3 (4 + 5 w).$$
The coordinate $w$ is not in $E$, and $e_w$ is in neither face. So a point $q$ of these orbits with $\partial F / \partial w (q) \ne 0$ is not in $S^{\log}_{\rm exc}$. On the orbits $w \ne 0$, so a point of $S^{\log}_{\rm exc}$ has $w = w_0$, and then $F(q) = 0$ gives $z^p = z_1^p$, that is, $z = z_1$. So $S^{\log}_{\rm exc} \subseteq L_2$, which does not meet $V_1$.

Procedure 2. By Lemma 12.27.20 the exceptional faces are $\operatorname{cone}(e_y)$, $\operatorname{cone}(e_x, e_y)$, $\operatorname{cone}(e_{w'})$ and $\operatorname{cone}(e_x, e_{w'})$.

- The orbits of $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$ lie in $\{y = 0, \ w' \ne 0, \ z' \ne 0\}$. The derivative of $F$ in $w'$ is the derivative in $w$, so as above a point of $S^{\log}_{\rm exc}$ there has $w^3 (4 + 5 w) = 0$. Since $w' \ne 0$, $w \ne w_0$, so $w = 0$, and then $F = 0$ gives $z = 0$. Such a point is not in $V_2$.
- The orbit of $\operatorname{cone}(e_{w'})$ lies in $\{x y \ne 0\}$, where $x^a y^b$ is a unit. So it does not meet $Z$.
- The orbit of $\operatorname{cone}(e_x, e_{w'})$ lies in $\{x = 0, \ w' = 0, \ y \ne 0\}$, and there the only hyperplane of $E$ is $V(x)$. In the formula for $F_2$ before Lemma 12.27.20, the terms that are linear in $w'$ are $\frac{16}{5} w' y^3$, so $\partial F_2 / \partial w' = \frac{16}{5} y^3 \ne 0$ on this orbit. So the orbit contains no point of $S^{\log}_{\rm exc}$.

So $S^{\log}_{\rm exc}$ of procedure 2 does not meet $V_2$, and Proposition 12.29.15 gives the claim. $\square$

The corollary also holds with $E = V(x)$ when $b = 0$. More generally, let $\sigma$ be the output of $\mathrm{K1}^{\log}$ for $(U, E, D, G)$, and let $E' \subseteq E$ be a reduced divisor with $\operatorname{Supp} D \subseteq E'$. Then $\sigma^{-1}(E')_{\rm red}$ is a union of components of the snc divisor $\sigma^{-1}(E)_{\rm red}$, by the argument of step 3 of the proof of Lemma 12.29.4, so it is snc, and the same $\sigma$ serves $(U, E', D, G)$. This proof does not allow $V(w)$ or $V(z)$ in $E$, because they are not coordinate hyperplanes for procedure 2.

**Corollary 12.29.17 (case (R) in log form).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 1$, and let $F_R = z^p + (w^2 - y^3)^2 + x w^5$. Let $E$ be a union of coordinate hyperplanes of $x, y, w, z$ that contains $V(xy)$. Then $\mathrm{K1}^{\log}$ holds in the strong form for $(\mathbb{A}^4_k, E, \operatorname{div} x^a y^b, \operatorname{div} F_R)$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and [CJS20, Lemma 3.2].

*Proof.* By Corollary 12.27.24, (T0), (T1), (T2) and (T3) hold. Theorem 12.29.13, part 3, applies. $\square$

Here $E$ may contain $V(w)$ and $V(z)$, because no face is exceptional and no second procedure is needed. For $a, b \ge 0$ with $a + b \ge 1$ the same holds by Corollary 12.28.22 and Theorem 12.29.18 below.

### Theorem H in log form

In Theorem 12.28.10 the 4-fold $W_r$ is embedded in the toric 5-fold $X_{\Sigma_Q}$ as the hypersurface $\widehat W_r$, and Lemma 12.28.5 shows that it is transversal to all the orbits. So the toric divisors of the 5-fold cut an snc divisor on it, and the preimage of a toric $E$ is a union of such pieces. The criterion of step 4 of the proof of Theorem 12.28.10 has a transversal form, and steps 5 and 6 of that proof apply to it without change.

**Theorem 12.29.18 (Theorem H in log form).** Let $k$ be algebraically closed, and assume (T0) and (H0) to (H4) of Definition 12.28.1. Let $I$, $E$, $H$ and $M$ be as in Theorem 12.29.13, and define $S^{\log}_{\rm exc}$ in the same way, with the exceptional faces of Definition 12.28.1, part 6. Let $\Pi_H \colon X_N \to \mathbb{A}^4_k$ be the sequence of Theorem 12.28.10, with the pair $(D_N, G_N)$, and put $E_N = \Pi_H^{-1}(E)_{\rm red}$ and $Z_N = \operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. Then parts 1, 2 and 3 of Theorem 12.29.13 hold, with these changes. In part 3 the condition (T1) is replaced by the condition that no face is exceptional.

Lean: none.

Status: proved here, given Theorem 12.25.7 and [CJS20, Lemma 3.2].

*Proof.* Part 1. The space $X_N$ is $W_r$ glued with $X_M \setminus Z_M$ (step 2 of the proof of Theorem 12.28.10). On $X_M \setminus Z_M$ the preimage of $E$ is a union of toric divisors of $X_M$, as in part 1 of the proof of Theorem 12.29.13, so it is snc. On $W_r = \widehat W_r$, the function $x_i$ is the restriction of the character $\chi^{(e_i, 0)}$ of $X_{\Sigma_Q}$, because $\Psi^* \chi^{(e_i, 0)} = x_i$ (Lemma 12.28.4, part 3) and a toric morphism pulls back characters to characters. This character is regular on $X_{\Sigma_Q}$, because $|\Sigma_Q|$ lies in $\mathbb{R}^5_{\ge 0}$. So the preimage of $E$ in $W_r$ is the union of some sets $E_\rho \cap \widehat W_r$. Let $u$ be a closed point of $\widehat W_r$, let $u \in O_\gamma$ with $\gamma \in \Sigma_Q$, and let $\rho_1, \dots, \rho_d$ be the rays of $\gamma$, with the coordinates $T_1, \dots, T_5$ of $U_\gamma$. By Lemma 12.28.5, part 2, $\tilde L, T_1, \dots, T_d$ are part of a regular system of parameters of $\mathcal{O}_{X_{\Sigma_Q}, u}$. So the images of $T_1, \dots, T_d$ are part of a regular system of parameters of $\mathcal{O}_{\widehat W_r, u} = \mathcal{O}_{X_{\Sigma_Q}, u}/(\tilde L)$ [Mat, Theorem 14.2]. Near $u$ the sets $E_\rho \cap \widehat W_r$ are the sets $V(T_i)$ with $i \le d$, so their union is snc at $u$. By Lemma 12.29.3 and the remark after it, the preimage of $E$ is snc on $W_r$.

Part 2. Let $u$ be a closed point of $Z_N$ whose image is not in $S^{\log}_{\rm exc}$. By step 3 of the proof of Theorem 12.28.10, $u \in \widehat W_r$, the pair near $u$ is the restriction of $(\hat D_r, \hat G_r)$, and $\hat D_r = \hat H_r$ near $u$. Let $u \in O_\gamma$, and use the chart $U_\gamma$ as in part 1 and $\tilde P$ as in step 4 of that proof. Near $u$, $D_N = V(\tilde L, \tilde P) \subseteq U_\gamma$, $G_N$ is a sum of sets $V(T_i) \cap \widehat W_r$ with $i \le d$, and so is $E_N$ by part 1. Suppose first that $\tilde L, \tilde P, T_1, \dots, T_d$ are part of a regular system of parameters of $\mathcal{O}_{U_\gamma, u}$. Then the images of $\tilde P, T_1, \dots, T_d$ are part of a regular system of parameters of $\mathcal{O}_{\widehat W_r, u}$ [Mat, Theorem 14.2]. So $D_N$ is regular at $u$ with the local equation $\tilde P$, and $(E_N + D_N + G_N)_{\rm red}$ is snc at $u$.

Suppose next that they are not. We have $\tilde P(u) = 0$, and $d\tilde L(u), dT_1(u), \dots, dT_d(u)$ are independent by Lemma 12.28.5, part 2. So $d\tilde P(u) = \lambda \, d\tilde L(u) + \sum_{i \le d} \mu_i \, dT_i(u)$ for some $\lambda, \mu_i \in k$. Compare the coefficients of $dT_j$ with $j > d$. Since $T_i(u) = 0$ for $i \le d$, this gives $dp_0(u) = \lambda \, dl_0(u)$ for the polynomials $p_0$ and $l_0$ of step 5 of the proof of Theorem 12.28.10, and $p_0(u) = l_0(u) = 0$. Step 5 uses only this relation, so it applies and gives $\gamma = \operatorname{lift}(\omega)$ for an exceptional face $\omega$. By step 6, and Lemma 12.28.7, part 3, the composite $X_N \to \mathbb{A}^4$ is an open embedding on $O' = U_{\operatorname{lift}(\omega)} \cap \widehat W_r$, with an image $U' \subseteq U_\omega$, and it maps $u$ to a closed point $u_0 \in O_\omega$. On $O'$ the pair $(D_N, G_N)$ is effective with no common component, and its difference is the pullback of $\operatorname{div}(x^\gamma / F)$ (Lemma 12.16.68, parts 1 and 4). On $U'$ the pair $(H, M)$ has the same properties. Two effective divisors with no common component are the negative and the positive part of their difference, so the open embedding carries $(D_N, G_N)$ to $(H, M)$. It carries $E_N$ to $E$. So $(E_N + D_N + G_N)_{\rm red}$ near $u$ is $(E + H + M)_{\rm red} = (E + H)_{\rm red}$ near $u_0$. The point $u_0$ lies in $O_\omega \cap Z$ by Lemma 12.16.68, part 3, and not in $S^{\log}_{\rm exc}$. So the divisor is snc at $u$.

Part 3. Part 3 of the proof of Theorem 12.29.13 applies word for word, with $\Pi_H$ in place of $\rho_N$. The centers of $\Pi_H$ are regular and closed (Theorem 12.28.10). $\square$

So Corollary 12.28.22 gives $\mathrm{K1}^{\log}$ in the strong form for $F_R$ and $x^a y^b$ with $a, b \ge 0$ and $a + b \ge 1$, for every union $E$ of coordinate hyperplanes of $x, y, w, z$ that contains $\operatorname{Supp} \operatorname{div} x^a y^b$, because no face is exceptional there.

**Theorem 12.29.19 (Theorem T in log form).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 0$ with $a + b \ge 1$, let $F = z^p + (w^2 - y^3 - x^6)^2 + w^5$, and put $E = V(xy)$. Then $\mathrm{K1}^{\log}$ holds in the strong form for $(\mathbb{A}^4_k, E, \operatorname{div} x^a y^b, \operatorname{div} F)$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and [CJS20, Lemma 3.2].

*Proof.* Step 1 (the points where the clause fails before any blowup). Let $Z_E$ be the set of the closed points $q \in Z$ at which $(\operatorname{div} F + E)_{\rm red}$ is not snc. Each set $S^{\log}_{\rm exc}$ below lies in $Z_E$. We show that $Z_E \subseteq \{0, R_2\}$, with the test of Remark 12.29.14. We use the partial derivatives from the proof of Lemma 12.28.13:
$$\partial_x F = -12 x^5 q, \qquad \partial_y F = -6 y^2 q, \qquad \partial_w F = 4 w q + 5 w^4, \qquad \partial_z F = 0.$$
Let $q_0 \in Z$. Then $x = 0$ or $y = 0$ at $q_0$. If $x = 0$ and $y \ne 0$, the only hyperplane of $E$ through $q_0$ is $V(x)$, and the clause fails only if $\partial_y F = \partial_w F = 0$. The first gives $q = 0$, then the second gives $w = 0$, and then $q = -y^3 \ne 0$, which is false. If $y = 0$ and $x \ne 0$, the same argument with $\partial_x F$ gives $q = 0$, $w = 0$ and $q = -x^6 \ne 0$, which is false. If $x = y = 0$, the clause fails only if $\partial_w F = 0$. There $q = w^2$ and $\partial_w F = w^3 (4 + 5 w)$, so $w = 0$ or $w = w_0$, and $F = 0$ gives $z = 0$ or $z = z_1$.

Step 2 (procedure 1). Procedure 1 is $\Pi_H$ for $F$ (Corollary 12.28.16). The only exceptional face is $\operatorname{cone}(e_x, e_y)$, whose orbit is $\{x = y = 0, \ wz \ne 0\}$. So $S^{\log}_{\rm exc} \subseteq \{0, R_2\} \cap \{wz \ne 0\} = \{R_2\}$.

Step 3 (procedure 2). Procedure 2 is the sequence of Theorem 12.27.13 for $F_2$ in the coordinates $x, y, w', z'$, with $r = 0$. Its hypotheses hold by Lemma 12.28.18. In these coordinates $E = V(xy)$ is still a union of coordinate hyperplanes. Every proper face of the orthant is exceptional, but each point of $S^{\log}_{\rm exc}$ lies in $Z_E$ and in the orbit of a proper face. The point $R_2$ is the new origin, which is the orbit of the whole orthant. So $S^{\log}_{\rm exc} \subseteq \{0, R_2\} \setminus \{R_2\} = \{0\}$.

Step 4 (patching). Use the sets $K_1 = \{0\}$, $V_1 = \mathbb{A}^4 \setminus \{R_2\}$, $K_2 = \{R_2\}$ and $V_2 = \mathbb{A}^4 \setminus \{0\}$ of the proof of Theorem 12.28.19. They satisfy the hypotheses of Proposition 12.27.12, and $V_1 \cup V_2 = \mathbb{A}^4$. By Theorem 12.29.18, parts 1 and 2, for procedure 1, and Theorem 12.29.13, parts 1 and 2, for procedure 2, the hypotheses of Proposition 12.29.15 hold, because $S^{\log}_{\rm exc}$ of procedure $l$ does not meet $V_l$. Proposition 12.29.15 gives the claim. $\square$

In the same way, Corollary 12.28.21 and Theorem 12.29.18 give a second proof of Corollary 12.29.16, with $\Pi_H$ in place of procedure 1: the exceptional faces of $\Pi_H$ for $F_S$ are $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$, as for procedure 1, and the computation of $S^{\log}_{\rm exc}$ is the same.

### The regular case with a boundary

Theorem 12.16.14 proves K1 when one divisor is regular near $Z$. In $\mathrm{K1}^{\log}$ the natural divisor to ask this of is $D$, the side in $E$. The proof of Theorem 12.16.14 restricts the problem to $D$: by the rule (R) of its Step 1, a blowup along a center in $D \cap \operatorname{Supp} G$ changes the divisor $H = G|_D$ by its controlled transform. Step 2 then makes $\operatorname{Supp} H$ snc by [CJS20] with an empty boundary, and Steps 3 and 4 finish. No step looks at $E$, and Example 12.29.21 below shows that the output can break the snc clause. The repair is to run the problem on $D$ with the boundary that $E$ cuts out on $D$. Theorem 12.21.7 does this for a marked ideal on a regular 3-fold. With the marking 1 it resolves $H$ to the end, so it also replaces Steps 3 and 4.

**Theorem 12.29.20 (the side in $E$ is regular).** Let $k$ be an algebraically closed field, let $U$ be a regular quasi-projective 4-fold over $k$, and let $(U, E, D, G)$ be a log datum. Assume that there is an open set $V \supseteq Z$ such that $D|_V$, as a closed subscheme of $V$, is regular. Then $\mathrm{K1}^{\log}$ holds in the strong form for $(U, E, D, G)$.

Lean: none.

Status: proved here, given Theorem 12.21.7, that is, given [Cut09, Theorem 5.6], and [CJS20, Lemma 3.2].

*Proof.* If $Z$ is empty, then $J$ is the unit ideal, and $\sigma = \mathrm{id}$ works. Let $Z \ne \emptyset$. In the proof we write $E^{(i)}$ for the boundary on the $i$-th variety, and $P_i$ for the exceptional divisor of the $i$-th blowup.

Step 0 (reduction to $V = U$). Suppose that the theorem holds for $(V, E|_V, D|_V, G|_V)$, with a sequence of blowups whose centers lie in the non-invertible locus of the transform of $J$. Its centers lie in the preimage of $Z$. As in Step 0 of the proof of Theorem 12.16.14, the second paragraph of the proof of Proposition 12.16.10 extends the sequence to a sequence $\sigma \colon W \to U$ along the same centers. The centers stay in the non-invertible locus, $J \mathcal{O}_W$ is invertible, and $\sigma$ is an isomorphism over $U \setminus Z$. As in Step 2 of the proof of Lemma 12.29.4, $W$ is regular and integral, and $\sigma$ is projective and birational. The preimage of $V$ in $W$ is the output over $V$, so $\sigma^{-1}(E)_{\rm red}$ is snc on it. Off $\sigma^{-1}(Z)$ the morphism $\sigma$ is an isomorphism, and $E$ is snc there. These two open sets cover $W$, because $\sigma^{-1}(Z) \subseteq \sigma^{-1}(V)$. So we may assume $V = U$. Then, as in Step 0 of the proof of Theorem 12.16.14, $D$ is a disjoint union of regular prime divisors, and it is reduced. Each of these prime divisors lies in $\operatorname{Supp} D \subseteq E$, so it is a component of $E$. The divisor $D$ may be disconnected.

Step 1 (the problem on $D$). Let $E_D = (E - D)|_D$ be the restriction to $D$ of the components of $E$ that are not components of $D$. We show that $E_D$ is snc on $D$. Let $q \in D$. Exactly one component of $D$ passes through $q$, because the components of $D$ are disjoint. Let $V(t_1)$ be this component near $q$, and let $V(t_2), \dots, V(t_s)$ be the other components of $E$ through $q$. Since $E$ is snc, $t_1, \dots, t_s$ are part of a regular system of parameters of $\mathcal{O}_{U, q}$. So the images $\bar t_2, \dots, \bar t_s$ are part of a regular system of parameters of $\mathcal{O}_{D, q} = \mathcal{O}_{U, q}/(t_1)$ [Mat, Theorem 14.2], and $E_D$ is snc at $q$. No component of $D$ lies in $\operatorname{Supp} G$, so $H_0 = G|_D$ is an effective Cartier divisor on $D$. Let $I_0 = \mathcal{O}_D(-H_0)$ be its ideal. It is nonzero on each connected component of $D$. The scheme $D$ is regular, quasi-projective, and of pure dimension 3. Apply Theorem 12.21.7 to $D$, the boundary $E_D$, the ideal $I_0$ and the marking $a = 1$. It gives blowups $D_{i+1} \to D_i$ along regular closed centers $C_i$, for $0 \le i < N$, with $D_0 = D$ and $E_{D, 0} = E_D$, such that:

1. $C_i \subseteq \operatorname{Sing}(I_i, 1) = V(I_i)$, and $C_i$ has normal crossings with $E_{D, i}$;
2. $I_{i+1} = I_{F_i}^{-1} \pi_{D, i}^* I_i$ is the controlled transform, where $\pi_{D, i} \colon D_{i+1} \to D_i$ is the blowup and $F_i$ is its exceptional divisor;
3. $E_{D, i+1}$ is the sum of the strict transforms of the components of $E_{D, i}$ and of $F_i$;
4. $\operatorname{Sing}(I_N, 1) = \emptyset$, that is, $I_N = \mathcal{O}_{D_N}$.

A center may have codimension 1 in $D_i$. By the conventions at the start of Section 12.21, $\pi_{D, i}$ is then the identity, $F_i = C_i$, and the strict transform of a component of $E_{D, i}$ that is a component of $C_i$ is empty.

Step 2 (lifting the centers). Put $U_0 = U$, $G_0 = G$ and $H_0 = G|_D$ as above. Suppose that $U_i$, $D_i$ and $G_i$ are built, that $D_i$ is the strict transform of $D$ in $U_i$ and is the variety $D_i$ of Step 1, and that the ideal of $H_i = G_i|_{D_i}$ is $I_i$. Then $C_i \subseteq V(I_i) = \operatorname{Supp} H_i = D_i \cap \operatorname{Supp} G_i$. The set $C_i$ is closed in $D_i$, which is closed in $U_i$. Let $\pi_i \colon U_{i+1} \to U_i$ be the blowup along $C_i$, with the exceptional divisor $P_i$. Step 1 of the proof of Theorem 12.16.14 applies. It gives: $U_{i+1}$ is regular; the strict transform $D_{i+1}$ of $D_i$ is $\operatorname{Bl}_{C_i} D_i$; $\pi_i^* D_i = D_{i+1} + P_i$; $G_{i+1} = \pi_i^* G_i - P_i$ is effective; $J_i \mathcal{O}_{U_{i+1}} = \mathcal{O}(-P_i) J_{i+1}$ with $J_i = \mathcal{O}(-D_i) + \mathcal{O}(-G_i)$; $D_{i+1}$ and $G_{i+1}$ have no common component; $P_i|_{D_{i+1}} = F_i$; and the rule (R), $H_{i+1} = \pi_{D, i}^* H_i - F_i$. In terms of ideals, (R) says that the ideal of $H_{i+1}$ is $I_{F_i}^{-1} \pi_{D, i}^* I_i = I_{i+1}$. If $C_i$ has codimension 1 in $D_i$, then $D_{i+1} = D_i$, and (R) lowers the coefficient of each component of $C_i$ in $H_i$ by 1, as in Step 3 of the proof of Theorem 12.16.14. This is again the controlled transform. So the induction goes on, and the two sequences agree.

By induction, $J \mathcal{O}_{U_i} = \mathcal{O}(-A_i) J_i$, where $A_i$ is the sum of the pullbacks of $P_0, \dots, P_{i-1}$. By Lemma 12.16.5, part 2, the non-invertible locus of the transform of $J$ on $U_i$ is $D_i \cap \operatorname{Supp} G_i$, and $C_i$ lies in it. The transform of $J$ is the unit ideal over $U \setminus Z$, so $C_i$ lies in the preimage of $Z$.

Step 3 (the boundary). Put $E^{(0)} = E$, and let $E^{(i+1)}$ be the sum of the strict transforms of the components of $E^{(i)}$ and of $P_i$. We prove by induction on $i$ these two statements.

- (a) $E^{(i)}$ is snc, and each component of $D_i$ is a component of $E^{(i)}$.
- (b) $(E^{(i)} - D_i)|_{D_i} = E_{D, i}$.

For $i = 0$, (a) holds by Step 0 and (b) is the definition of $E_D$. Let $i \ge 0$, and assume (a) and (b) for $i$.

First, $C_i$ has normal crossings with $E^{(i)}$. Let $q \in C_i$, and let $V(u_1)$ be the component of $D_i$ through $q$, near $q$. Let $e_1, \dots, e_s$ be the local equations of the other components of $E^{(i)}$ through $q$. By (a), $u_1, e_1, \dots, e_s$ are part of a regular system of parameters of $\mathcal{O}_{U_i, q}$. By (b), the divisor of the $\bar e_j$ on $D_i$ is $E_{D, i}$ near $q$, and $C_i$ has normal crossings with it by Step 1. So Lemma 12.21.13, part 2, with $Z = D_i$ near $q$ and $t = 1$, shows that $C_i$ has normal crossings with $E^{(i)}$ at $q$.

Now (a) for $i + 1$. By [CJS20, Lemma 3.2] the blowup along a regular center with normal crossings with an snc divisor has an snc total transform. So $E^{(i+1)}$ is snc. The divisor $D_{i+1}$ is the strict transform of $D_i$. The center has codimension at least 2 in $U_i$, so it contains no component of $D_i$, and each component of $D_{i+1}$ is the strict transform of a component of $E^{(i)}$.

Next, (b) for $i + 1$. Off $P_i$ nothing changes. Let $q' \in D_{i+1} \cap P_i$ lie over $q \in C_i$. By the normal crossings, and by Lemma 12.21.13, part 2, which gives this form, there is a regular system of parameters $x_1, \dots, x_4$ of $\mathcal{O}_{U_i, q}$ with $C_i = V(x_1, \dots, x_c)$, $c \ge 2$, $D_i = V(x_1)$, and each component of $E^{(i)}$ through $q$ equal to some $V(x_j)$. The blowup is covered near $q$ by the charts of $x_l$ with $l \le c$. In the chart of $x_l$ the divisor $P_i$ is $V(x_l)$, and the strict transform of $V(x_j)$ is $V(x_j / x_l)$ if $j \le c$ and $j \ne l$, empty if $j = l$, and $V(x_j)$ if $j > c$. In the chart of $x_1$ the strict transform $D_{i+1}$ is empty, so $q'$ lies in the chart of some $x_l$ with $2 \le l \le c$. There $D_{i+1} = V(x_1 / x_l)$, and the other coordinates restrict to the coordinates of the chart of $\bar x_l$ of the blowup of $D_i$ along $C_i = V(\bar x_2, \dots, \bar x_c)$. In this chart the exceptional divisor is $V(\bar x_l) = P_i|_{D_{i+1}}$, and the strict transform of $V(\bar x_j)$ is $V(\bar x_j / \bar x_l)$, empty, or $V(\bar x_j)$, in the same three cases. So for each component $V(x_j) \ne D_i$ of $E^{(i)}$ through $q$, the restriction to $D_{i+1}$ of its strict transform is the strict transform of $V(\bar x_j) = V(x_j)|_{D_i}$. If $c = 2$, the blowup of $D_i$ is the identity, and the case $j = l = 2$ is the empty strict transform of the convention of Step 1. Together with $P_i|_{D_{i+1}} = F_i$ and (b) for $i$, this gives (b) for $i + 1$ near $q'$.

Step 4 (the end). By Step 1, $I_N = \mathcal{O}_{D_N}$, so $H_N = 0$ and $D_N \cap \operatorname{Supp} G_N = \operatorname{Supp} H_N = \emptyset$. So $J_N$ is the unit ideal, and $J \mathcal{O}_{U_N} = \mathcal{O}(-A_N)$ is invertible. Each center lies in $D_i \subseteq E^{(i)}$, so the preimage of $E^{(i)}$ in $U_{i+1}$ is the union of the strict transforms of its components and $P_i$. So $\sigma^{-1}(E)_{\rm red} = E^{(N)}$ for the composite $\sigma \colon U_N \to U$, and it is snc by (a). Each $U_i$ is regular and integral, and $\sigma$ is projective and birational, as in Step 2 of the proof of Lemma 12.29.4. It is an isomorphism over $U \setminus Z$, because each center lies in the preimage of $Z$. Each center lies in the non-invertible locus of the transform of $J$ by Step 2. $\square$

The theorem changes the proof of Theorem 12.16.14 in two places. First, Step 2 of that proof uses an empty boundary, so its centers need not have normal crossings with $E_D$, and Lemma 12.21.13 does not apply to them. Here Theorem 12.21.7 runs with the boundary $E_D$, and Step 3 above carries the normal crossings up to $U_i$. Second, the marked ideal $(I_0, 1)$ is resolved to the end: $\operatorname{Sing}(I_N, 1) = \emptyset$ means $H_N = 0$. So Steps 3 and 4 of the proof of Theorem 12.16.14 are not needed. The price is the input: [Cut09, Theorem 5.6], through Theorem 12.21.7, in place of [CJS20, Theorem 0.3]. The proof does not use the characteristic, because Theorem 12.21.7 holds in each characteristic.

The datum of Proposition 12.29.11 has $D = \operatorname{div} x$, which is regular. So Theorem 12.29.20 gives $\mathrm{K1}^{\log}$ in the strong form for it, given [Cut09]. The toric route fails for this datum, but the theorem does not use a fan.

**Example 12.29.21 (the procedure of Theorem 12.16.14 breaks the clause).** Let $k$ be a field, use the coordinates $x, y, z, w$ on $U = \mathbb{A}^4_k$, and put
$$E = V(x) \cup V(y), \qquad D = \operatorname{div} x, \qquad G = \operatorname{div}(y - z^2), \qquad Z = V(x, y - z^2).$$
This is a log datum, $D$ and $G$ are regular, and Theorem 12.29.20 applies when $k$ is algebraically closed. We show that the procedure of the proof of Theorem 12.16.14 can give an output on which the preimage of $E$ is not snc, and we repair this output by hand.

*The procedure.* The divisor $D$ is regular, so $V = U$ in Step 0. In Step 2, $X_0 = \operatorname{Supp} H_0 = V(y - z^2)$ in $D \cong \mathbb{A}^3_k$ with the coordinates $y, z, w$. It is already regular, and the boundary is empty, so Step 2 needs no blowup, and we take $N = 0$. In Step 3 the support of $H$ has one component $F_1 = V(y - z^2) \subseteq D$, with the coefficient $c_1 = 1$. So Step 3 blows up $U$ along $Z$ once. Then $M = (c_1 - 1) E''_1 = 0$ in Step 4, the pair $(D', M)$ has $J' = \mathcal{O}$, and Proposition 12.16.10 does nothing. Let $\sigma_1 \colon U_1 \to U$ be the blowup along $Z$.

*The failing chart.* In the chart of $U_1$ where $y - z^2 = x t$, the coordinates are $x, t, z, w$, and $y = z^2 + x t$. There $J \mathcal{O} = (x, x t) = (x)$ is invertible, as expected. The preimage of $V(x)$ is the exceptional divisor $V(x)$, and the preimage of $V(y)$ is $V(z^2 + x t)$. The polynomial $z^2 + x t$ is irreducible, because it has degree 1 in $t$ and $x$ does not divide $z^2$. So $V(z^2 + x t)$ is a component of $\sigma_1^{-1}(E)_{\rm red}$. It contains the line $L = V(x, z, t)$, and $z^2 + x t$ lies in the square of the maximal ideal at each point of $L$. So this component is singular along $L$: it is a quadric cone in $x, z, t$ times the $w$-line. So $\sigma_1^{-1}(E)_{\rm red}$ is not snc at the points of $L$. These points map to $V(x, y, z) \subseteq Z$.

*The cause.* The surface $X_0 = V(y - z^2)$ in $D$ is tangent to the boundary $E_D = V(y)$ along $V(y, z)$. Step 2 sees no boundary, so it does not separate them. In the language of Theorem 12.29.22 below, the hypothesis (Tr) fails: $G$ and the component $V(y)$ of $E^c$ have the same differential $dy$ at the points of $V(x, y, z)$.

*A repair.* All the centers below lie in the non-invertible locus of the transform of $J$.

1. Blow up $U$ along $V(x, y, z)$. It lies in $Z$, and it is a coordinate subspace while the components of $E$ are coordinate hyperplanes, so it has normal crossings with $E$. In the chart $y = x y_1$, $z = x z_1$ we get $J \mathcal{O} = (x)$, which is invertible, and the preimage of $E$ is $V(x y_1)$. In the chart $x = y x_1$, $z = y z_1$ we get $J \mathcal{O} = y \cdot (x_1, 1 - y z_1^2)$, and the preimage of $E$ is $V(x_1 y)$. The strict transform $V(1 - y z_1^2)$ of $G$ misses $V(y)$, and at its points $z_1 \ne 0$, so $d(1 - y z_1^2)$ has the coefficient $-z_1^2 \ne 0$ at $dy$, and $x_1, 1 - y z_1^2$ are part of a regular system of parameters. So the divisor $V(x_1 y (1 - y z_1^2))$ is snc in this chart. In the chart $x = z x_2$, $y = z y_2$ we get $J \mathcal{O} = z \cdot (x_2, y_2 - z)$, and the preimage of $E$ is $V(x_2 y_2 z)$. The three divisors $V(y_2)$, $V(z)$ and $V(y_2 - z)$ pass through the line $V(x_2, y_2, z)$, and their differentials are dependent there. So the clause, together with the pair, still fails along this line.
2. Blow up the line $V(x_2, y_2, z)$ of the last chart. It is the closed set $\{[0 : 0 : 1]\} \times \mathbb{A}^1_w$ of the exceptional divisor $\mathbb{P}^2 \times \mathbb{A}^1_w$, so it is closed. It lies in the non-invertible locus $V(x_2, y_2 - z)$, and it is a stratum of the preimage of $E$. In the chart $y_2 = x_2 b'$, $z = x_2 c'$ we get $J \mathcal{O} = (x_2^2 c')$, which is invertible. In the chart $x_2 = y_2 a$, $z = y_2 c$ we get
$$J \mathcal{O} = y_2^2 c \cdot (a, 1 - c),$$
and the preimage of $E$ is $V(a y_2 c)$. In the chart $x_2 = z a$, $y_2 = z b$ we get
$$J \mathcal{O} = z^2 \cdot (a, b - 1),$$
and the preimage of $E$ is $V(a b z)$. The prefactors $y_2^2 c$ and $z^2$ are monomials in the equations of the boundary, and they are not units. At the points of $V(a, 1 - c)$ we have $c = 1$, so $V(c)$ does not pass, and $a, y_2, 1 - c$ are part of a regular system of parameters. In the same way $a, z, b - 1$ are part of a regular system of parameters at the points of $V(a, b - 1)$.
3. Let $U_2$ be the result, with the pair $(D_2, G_2)$ of Lemma 12.16.68, that is, the strict transforms of $D$ and $G$, with $J \mathcal{O}_{U_2} = \mathcal{O}(-M_2)(\mathcal{O}(-D_2) + \mathcal{O}(-G_2))$. The computations above, and the chart of the first blowup away from the second center, where $y_2 = z \ne 0$ on the non-invertible locus, show that $(E_2 + D_2 + G_2)_{\rm red}$ is snc at each closed point of $\operatorname{Supp} D_2 \cap \operatorname{Supp} G_2$, where $E_2$ is the preimage of $E$. By Lemma 12.29.3 and the remark after it, it is snc on an open set that contains $\operatorname{Supp} D_2 \cap \operatorname{Supp} G_2$. The divisor $E_2$ is snc by [CJS20, Lemma 3.2], because both centers have normal crossings with the boundary. So Lemma 12.29.4 finishes, with all centers in the non-invertible locus.

So $\mathrm{K1}^{\log}$ holds in the strong form for this datum, by hand. The repair blows up the points where the surface $X_0$ is tangent to the boundary before the pair is made monomial. Theorem 12.29.20 does the same in general, through the boundary $E_D$ of Theorem 12.21.7.

Lean: none.

Status: proved here, given [CJS20, Lemma 3.2]. A referee checked the five charts of the repair by machine; the proof does not use this.

### The other side is regular and transversal

Now let the other divisor $G$ be regular near $Z$. Theorem 12.16.14 applies with the roles of $D$ and $G$ exchanged, but the boundary is now the problem: $G$ may be tangent to a component of $E$, and the procedure does not see this. We use the last stage of the scheme of Section 12.21 instead. It separates a regular hypersurface from a boundary by centers on the hypersurface, and it keeps a second part of the boundary transversal. The hypothesis is that $G$ is transversal to the part of $E$ that is not in $\operatorname{Supp} D$.

Split $G = X + R_E$, where $R_E$ is the sum of the terms of $G$ whose components lie in $E$, and $X$ is the sum of the other terms. The components of $R_E$ are not in $\operatorname{Supp} D$, because $D$ and $G$ have no common component. So they are components of $E^c$. Consider this condition.

- (Tr) There is an open set $V \supseteq Z$ such that $X|_V$, as a closed subscheme of $V$, is regular, and $(X + E^c)_{\rm red}|_V$ is snc.

If $X|_V$ is regular, then $X|_V$ is reduced, and its components are disjoint. The divisor $R_E$ may meet $X$, and it may have any coefficients. This does no harm, because its components lie in $E^c$.

**Theorem 12.29.22 (the other side is regular and transversal).** Let $k$ be an algebraically closed field of characteristic $p > 0$, let $U$ be a regular quasi-projective 4-fold over $k$, and let $(U, E, D, G)$ be a log datum that satisfies (Tr). Then $\mathrm{K1}^{\log}$ holds in the strong form for $(U, E, D, G)$.

Lean: none.

Status: proved here, given Proposition 12.21.15, that is, given Theorem 12.21.7 and Corollary 12.21.8, and so [Cut09, Theorem 5.6], and given [CJS20, Lemma 3.2]. Parts 1 to 3 of Lemma 12.16.68 are used, and their proofs do not use Theorem 12.16.14.

*Proof.* Step 0 (reductions). If $Z$ is empty, $\sigma = \mathrm{id}$ works. The hypothesis (Tr) holds for $(V, E|_V, D|_V, G|_V)$ with the open set $V$. The sequence below has its centers in the non-invertible locus of the transform of $J$, so, as in Step 0 of the proof of Theorem 12.29.20, we may assume $V = U$. If $X$ is empty, then $(E + D + G)_{\rm red} = E$ is snc, and Lemma 12.29.4 with $Y = U$, $E_Y = E$, $A = D$ and $A' = G$ gives the claim in the strong form. So let $X$ be nonempty. Then $X$ is a regular hypersurface with no component in $E$, and $\operatorname{mult}_q X = 1 < p$ at each point $q$ of $X$.

Step 1 (the run). Apply Definition 12.21.14 to $W = U$, the boundary $E$ and the hypersurface $X$. The maximal multiplicity is 1, so the run has only its last stage, with $m = 1$. At the start of the stage $E^- = E$ and $E^+ = \emptyset$, and $\Sigma = \operatorname{Sing}(I_X, 1) = X$. By the last sentence of the proof of Proposition 12.21.15, $X$ is a maximal contact at each of its points. By (Tr), $X + E^c$ is snc at each point of $X$. So Definition 12.21.14 allows us to move the components of $E^c$ into $E^+$ at the start. Then $E^-$ is the sum of the components of $\operatorname{Supp} D$, and $E^+ = E^c$. The hypothesis of Proposition 12.21.15 holds, with $H_q = X$ for each $q \in \Sigma$. The proposition gives blowups $\pi_i \colon U_{i+1} \to U_i$, for $0 \le i < N$, along regular closed centers $C_i$ of codimension at least 2 with normal crossings with the boundary $E_i = E_i^- + E_i^+$, such that at the end $\Sigma_N \cap E_N^- = \emptyset$. By Corollary 12.21.5 with the marking 1, $\Sigma_i = X_i$ is the strict transform of $X$. The new exceptional divisors go into $E^+$, so $E_i^-$ is the sum of the strict transforms of the components of $\operatorname{Supp} D$. The centers of the proof of Proposition 12.21.15 lie in $\Sigma_i$ and in strata of $E_i^-$, so $C_i \subseteq X_i \cap E_i^-$, as in the remark after Proposition 12.21.18.

Step 2 (the centers are in the non-invertible locus). A regular connected scheme is irreducible, and the blowup along a disjoint union of closed subschemes is the composite of the blowups along the pieces. So we may treat the connected components of each $C_i$ one at a time, and assume each $C_i$ is irreducible. Let $(D_i, G_i)$ be the pair of Lemma 12.16.68. We show by induction that $C_i \subseteq \operatorname{Supp} D_i \cap \operatorname{Supp} G_i$, so that the lemma applies. A center has codimension at least 2, so it contains the generic point of no prime divisor. So the coefficient of the strict transform of a prime divisor in $\pi_i^* D_i$ is its coefficient in $D_i$, and the term $m_i P_i$ of the lemma does not change it, where $P_i$ is the exceptional divisor. The same holds for $G_i$. So each component of $X_i$ is a component of $G_i$, and each component of $E_i^-$ is a component of $D_i$. So $C_i \subseteq X_i \cap E_i^- \subseteq \operatorname{Supp} D_i \cap \operatorname{Supp} G_i$. By Lemma 12.16.68, part 3, this is the non-invertible locus of $J \mathcal{O}_{U_i}$, and it lies in the preimage of $Z$.

Step 3 (the divisors at the end). By [CJS20, Lemma 3.2] and induction, $E_N$ is snc. Each center lies in $E_i^- \subseteq E_i$, so the preimage of $E$ in $U_N$ is $E_N$, as a set. We show that $X_i + E_i^+$ is snc at each point of $X_i$. For $i = 0$ this is (Tr). Let $q' \in X_{i+1}$. If $q'$ is not on $P_i$, nothing changed near $q'$. If $q'$ lies over $q \in C_i$, then $C_i \subseteq X_i$, $C_i$ has normal crossings with $E_i^+$, and $X_i + E_i^+$ is snc at $q$. So Lemma 12.21.13, part 1, with $H = X_i$, shows that $X_{i+1} + E_{i+1}^+$ is snc at $q'$. Now $X_N \cap E_N^- = \emptyset$. At a point of $X_N$ the components of $E_N$ through it lie in $E_N^+$, so $(X_N + E_N)_{\rm red}$ is snc there. At a point off $X_N$ it is $E_N$ near the point, which is snc. So $(X_N + E_N)_{\rm red}$ is snc on $U_N$.

Step 4 (the finish). Let $\rho \colon U_N \to U$ be the composite. By Lemma 12.16.68, part 2, $J \mathcal{O}_{U_N} = \mathcal{O}(-M_N)(\mathcal{O}(-D_N) + \mathcal{O}(-G_N))$, and $D_N$ and $G_N$ have no common component by part 1. We have $\operatorname{Supp} D_N \subseteq \rho^{-1}(\operatorname{Supp} D) \subseteq \rho^{-1}(E) = E_N$. The set $\rho^{-1}(\operatorname{Supp} G)$ is the union of the strict transforms of the components of $G$ and of some exceptional divisors. The strict transforms of the components of $X$ form $X_N$, and the strict transforms of the components of $R_E$ and the exceptional divisors are components of $E_N$. So $\operatorname{Supp} G_N \subseteq X_N \cup E_N$. So $(E_N + D_N + G_N)_{\rm red}$ is a sum of components of the snc divisor $(X_N + E_N)_{\rm red}$, and it is snc on $U_N$. Lemma 12.29.4, with $Y = U_N$, $E_Y = E_N$, $A = D_N$, $A' = G_N$ and the open set $U_N$, gives blowups along regular centers in the non-invertible locus of the transform of $\mathcal{O}(-D_N) + \mathcal{O}(-G_N)$, which is the non-invertible locus of the transform of $J$ by part 2 of Lemma 12.16.68. After them $J$ is invertible, and the preimage of $E_N$, which is the preimage of $E$, is snc. All the centers lie over $Z$, so the composite $\sigma$ is an isomorphism over $U \setminus Z$. It is projective and birational, and its source is regular and integral, as in Step 2 of the proof of Lemma 12.29.4. $\square$

The datum of Example 12.29.21 fails (Tr), because $G$ is tangent to $V(y)$, and it satisfies the hypothesis of Theorem 12.29.20. Conversely, if $D$ is not regular near $Z$, for example if two components of $D$ meet at a point of $Z$, Theorem 12.29.20 does not apply, and Theorem 12.29.22 may. When (Tr) fails, Proposition 12.21.15 cannot start with $E^+ = E^c$. If it starts with $E^+ = \emptyset$, as in Proposition 12.21.18, then it may blow up centers in $X \cap E^c$. These lie over $X \cap E^c$, which need not lie in $Z$, and then $\sigma$ is not an isomorphism over $U \setminus Z$. We do not know how to treat this case when $D$ is not regular near $Z$.

The next theorem allows preparatory blowups before the run. It is the form in which the method applies after a partial computation, for example after a toric modification has made the non-boundary part of $G$ regular.

**Theorem 12.29.23 (the log finish after preparatory blowups).** Let $k$ be an algebraically closed field of characteristic $p > 0$, let $U$ be a regular quasi-projective 4-fold over $k$, and let $(U, E, D, G)$ be a log datum. Let $\tau \colon U' \to U$ be a finite sequence of blowups along regular closed centers, each of which lies in the preimage of $Z$. Let $X'$ be the strict transform of the reduced sum of the components of $G$ that are not in $E$. Put $E' = \tau^{-1}(E)_{\rm red}$, let $E'^c$ be the sum of the strict transforms of the components of $E$ that are not in $\operatorname{Supp} D$, and let $B'$ be the sum of the other components of $E'$. Assume:

1. $X'$ is regular at each point of $\tau^{-1}(Z)$;
2. $E'$ is snc at each point of $\tau^{-1}(Z)$;
3. $(X' + E'^c)_{\rm red}$ is snc at each point of $X' \cap \tau^{-1}(Z)$.

Then $\mathrm{K1}^{\log}$ holds for every log datum $(U, E, D_1, G_1)$ with $\operatorname{Supp} D_1 = \operatorname{Supp} D$ and $\operatorname{Supp} G_1 = \operatorname{Supp} G$. The centers of the output lie over $Z$, but they need not lie in the non-invertible locus of the transform of $J$.

Lean: none.

Status: proved here, given Proposition 12.21.15, that is, given [Cut09, Theorem 5.6], and given [CJS20, Lemma 3.2].

*Proof.* The centers lie over $Z \subseteq \operatorname{Supp} D \subseteq E$, so each exceptional divisor of $\tau$ lies in $\tau^{-1}(E)$, and $B'$ is the sum of the strict transforms of the components of $\operatorname{Supp} D$ and of the exceptional divisors of $\tau$. The morphism $\tau$ is an isomorphism over $U \setminus Z$, because each center lies over $Z$.

Step 1 (the open set $\Omega$). Let $\Omega_1$ be the set of points at which $E'$ is snc, and let $\Omega_2$ be the set of points at which $(X' + E'^c)_{\rm red}$ is snc. Both are open, by Lemma 12.29.3. Put $\Omega = \Omega_1 \cap \Omega_2$. It contains $\tau^{-1}(Z)$. Indeed, let $q \in \tau^{-1}(Z)$. Then $q \in \Omega_1$ by hypothesis 2. If $q \in X'$, then $q \in \Omega_2$ by hypothesis 3. If $q \notin X'$, then near $q$ the divisor $(X' + E'^c)_{\rm red}$ is $E'^c$, whose components are components of $E'$, which is snc at $q$. Hypothesis 1 is part of hypothesis 3 at the points of $X'$, and we keep it for clarity. The divisor $E'$ is snc on all of $U'$: on $\Omega_1 \supseteq \tau^{-1}(Z)$ by hypothesis 2, and off $\tau^{-1}(Z)$ because $\tau$ is an isomorphism there and $E$ is snc.

Step 2 (the run on $\Omega$). On $\Omega$ the divisor $X = X'|_\Omega$ is a regular hypersurface, because $X' + E'^c$ is snc there. Its components are strict transforms of components of $G$ that are not in $E$, so none of them is a component of $E'$. As in Step 1 of the proof of Theorem 12.29.22, apply Proposition 12.21.15 with $m = 1$ to $W = \Omega$, the boundary $E'|_\Omega$, and $X$, with $E^- = B'|_\Omega$ and $E^+ = E'^c|_\Omega$. The move of $E'^c$ into $E^+$ at the start is allowed, because $X + E'^c$ is snc on $\Omega$. If $X$ is empty, the run is empty. The centers lie in $X_i \cap E_i^-$, so they lie over $X' \cap B'$.

Step 3 (the centers lie over $Z$). A point of $X'$ maps into $\operatorname{Supp} G$. A point of the strict transform of a component of $\operatorname{Supp} D$ maps into $\operatorname{Supp} D$, and a point of an exceptional divisor of $\tau$ maps into $Z$. So $X' \cap B' \subseteq \tau^{-1}(Z)$. This set is closed in $U'$, and it lies in $\Omega$. Let $\Omega_i$ and $U'_i$ be the results after $i$ blowups, where $U'_0 = U'$, and let $T_i$ be the preimage of $X' \cap B'$ in $U'_i$. Assume that the preimage of $\Omega$ in $U'_i$ is $\Omega_i$. Then $T_i$ is closed in $U'_i$ and lies in $\Omega_i$. The center $C_i$ is closed in $\Omega_i$ and lies in $T_i$, so it is closed in $T_i$, and so it is closed in $U'_i$. Put $U'_{i+1} = \operatorname{Bl}_{C_i} U'_i$. Blowups commute with restriction to open sets, so the preimage of $\Omega$ in $U'_{i+1}$ is $\Omega_{i+1}$, and $U'_{i+1} \to U'_i$ is an isomorphism off $C_i \subseteq T_i$. This is the argument of the second paragraph of the proof of Proposition 12.16.10.

Step 4 (the divisors at the end). Let $\rho \colon U'_N \to U$ be the composite, and let $E_N$ be the boundary of the run, extended by $E'$ off $T_N$. As in Step 3 of the proof of Theorem 12.29.22, $(X_N + E_N)_{\rm red}$ is snc on $\Omega_N$, where $X_N$ is the strict transform of $X$. Each center lies in $E_i^- \subseteq E_i$, so $\rho^{-1}(E)_{\rm red} = E_N$. It is snc on $\Omega_N$, and off $T_N$ it is isomorphic to $E'$, which is snc by Step 1. The sets $\Omega_N$ and $U'_N \setminus T_N$ cover $U'_N$, so $E_N$ is snc.

Step 5 (the finish). Let $(U, E, D_1, G_1)$ be a log datum with $\operatorname{Supp} D_1 = \operatorname{Supp} D$ and $\operatorname{Supp} G_1 = \operatorname{Supp} G$, and put $J_1 = \mathcal{O}(-D_1) + \mathcal{O}(-G_1)$. Its locus $\operatorname{Supp} D_1 \cap \operatorname{Supp} G_1$ is $Z$. Let $A$ be the minimum of $\rho^* D_1$ and $\rho^* G_1$, coefficient by coefficient, and put $A_1 = \rho^* D_1 - A$ and $A_0 = \rho^* G_1 - A$. Then $A_1$ and $A_0$ are effective with no common component, and
$$J_1 \mathcal{O}_{U'_N} = \mathcal{O}(-A) \cdot \big(\mathcal{O}(-A_1) + \mathcal{O}(-A_0)\big).$$
Lemma 12.29.4 needs this form, without a common component. We have $\operatorname{Supp} A_1 \subseteq \rho^{-1}(\operatorname{Supp} D) \subseteq E_N$. The set $\rho^{-1}(\operatorname{Supp} G)$ is the union of the strict transforms of the components of $G$ and of some exceptional divisors, so $\operatorname{Supp} A_0 \subseteq X_N \cup E_N$, as in Step 4 of the proof of Theorem 12.29.22. Put $Z_Y = \operatorname{Supp} A_1 \cap \operatorname{Supp} A_0$. It lies in $\rho^{-1}(Z)$, which lies in $\Omega_N$, because $\tau^{-1}(Z) \subseteq \Omega$. On $\Omega_N$ the divisor $(E_N + A_1 + A_0)_{\rm red}$ is a sum of components of the snc divisor $(X_N + E_N)_{\rm red}$, so it is snc. Lemma 12.29.4, with $Y = U'_N$, $E_Y = E_N$, $A = A_1$, $A' = A_0$ and the open set $\Omega_N$, gives $\pi \colon Y_n \to U'_N$ with $\mathcal{O}(-A_1) + \mathcal{O}(-A_0)$ invertible on $Y_n$, $\pi$ an isomorphism over $U'_N \setminus Z_Y$, and $\pi^{-1}(E_N)_{\rm red}$ snc. So $J_1 \mathcal{O}_{Y_n}$ is invertible. Put $\sigma = \rho \circ \pi$. Then $\sigma^{-1}(E)_{\rm red} = \pi^{-1}(E_N)_{\rm red}$ is snc. The morphism $\tau$ is an isomorphism over $U \setminus Z$, the run is an isomorphism off $T_N$, which lies over $Z$, and $\pi$ is an isomorphism off $Z_Y \subseteq \rho^{-1}(Z)$. So $\sigma$ is an isomorphism over $U \setminus Z$. The source $Y_n$ is regular and integral, and $\sigma$ is projective and birational, as in Step 2 of the proof of Lemma 12.29.4. $\square$

The centers of $\tau$ and of the run lie over $Z$, but not always in the non-invertible locus. For instance $E^-$ contains the exceptional divisors of $\tau$, and a center in $X_i \cap P$, for an exceptional divisor $P$ of $\tau$, need not lie in the support of the transform of $D_1$. So the theorem gives $\mathrm{K1}^{\log}$, and not the strong form. With $\tau = \mathrm{id}$, Lemma 12.29.3 shows that hypotheses 1 to 3 hold exactly when (Tr) holds for the datum $(U, E, D, G_{\rm red})$. So Theorem 12.29.23 contains Theorem 12.29.22 in the weak form, and it allows any coefficients on the two sides.

### The class $\mathcal{C}$ and Theorem K

We collect the cases of this section.

**Definition 12.29.24 (the class $\mathcal{C}$).** Let $k$ be an algebraically closed field of characteristic $p > 0$. A log datum $(U, E, D, G)$, with $U$ a regular quasi-projective 4-fold over $k$, lies in the class $\mathcal{C}$ if one of these conditions holds.

- (a) There is an open set $V \supseteq Z$ on which $(E + D + G)_{\rm red}$ is snc.
- (b) There is an open set $V \supseteq Z$ such that $D|_V$ is regular.
- (c) The condition (Tr) before Theorem 12.29.22 holds.
- (d) $U = \mathbb{A}^4_k$, $E$ is a union of coordinate hyperplanes that contains $\operatorname{Supp} D$, and the datum is the datum of one of these results: Theorem 12.29.8 with $n = 4$; Theorem 12.29.13 or Theorem 12.29.18 with $S^{\log}_{\rm exc} = \emptyset$; Corollaries 12.29.9, 12.29.16 and 12.29.17; Theorem 12.29.19.
- (e) There is a sequence $\tau \colon U' \to U$ that satisfies the hypotheses of Theorem 12.29.23.

Lean: none.

Status: definition.

**Theorem 12.29.25 (Theorem K: $\mathrm{K1}^{\log}$ for the class $\mathcal{C}$).** Let $k$ be an algebraically closed field of characteristic $p > 0$. For every log datum in $\mathcal{C}$, the conclusion of Conjecture 12.16.37 holds. More precisely:

1. In cases (a), (b) and (c), it holds in the strong form.
2. In case (d), it holds in the strong form when the datum is that of Theorem 12.29.13, Theorem 12.29.18, Corollary 12.29.16, Corollary 12.29.17 or Theorem 12.29.19, or that of Corollary 12.29.9 with $p = 2$.
3. In case (d) through Theorem 12.29.8, which includes Corollary 12.29.9 for odd $p$, and in case (e), the proof gives $\mathrm{K1}^{\log}$, but not the strong form.

Lean: none.

Status: proved here. Case (a) is given [CJS20, Lemma 3.2]. Case (d) is given, in addition, [CLS, Chapter 7 and Theorem 11.1.9] and Theorem 12.25.7, that is, [Kol07, Theorem 68]. Cases (b), (c) and (e) are given, in addition, [Cut09, Theorem 5.6], through Theorem 12.21.7 and Proposition 12.21.15.

*Proof.* Case (a): Lemma 12.29.4 with $Y = U$, $E_Y = E$, $A = D$ and $A' = G$. Its centers lie in the non-invertible locus of the transform of $J$, so this is the strong form. Case (b): Theorem 12.29.20. Case (c): Theorem 12.29.22. Case (d): Theorem 12.29.8, through the last sentence of its statement, Theorem 12.29.13, part 3, Theorem 12.29.18, part 3, Corollary 12.29.9, Corollary 12.29.16, Corollary 12.29.17 and Theorem 12.29.19. Case (e): Theorem 12.29.23 with $D_1 = D$ and $G_1 = G$. $\square$

Part 3 says what the proofs give, and nothing more. We do not claim that the strong form fails in these cases. The toric modification $\sigma_0$ of Theorem 12.16.17 is not a composite of blowups along regular centers, as the remark after that theorem says, and the centers of Theorem 12.29.23 need not lie in the non-invertible locus. Conjecture 12.16.37 does not ask for the strong form, so the first sentence of Theorem 12.29.25 holds in all five cases.

Now we come back to the induction of Theorem 12.16.38. In its step $(\ast)_m$ the proof applies Conjecture 12.16.37 to one log datum,
$$(W_{m-1}, \ E_{m-1}, \ G_{m-1} - C, \ \Delta - C),$$
whose side in $E_{m-1}$ is $G_{m-1} - C$, unless one of the two divisors is 0. The datum at step $m$ depends on the outputs chosen at the steps before $m$. So a statement that uses $\mathcal{C}$ must fix one run of the induction.

**Corollary 12.29.26 (the class $\mathcal{C}$ in the induction).** Let $k$ be an algebraically closed field of characteristic $p > 0$, let $U$ be a regular quasi-projective 4-fold over $k$, and let $I$ be a nonzero coherent ideal on $U$. Fix Steps 1 and 2 of the proof of Theorem 12.16.38 for $(U, I)$. Suppose that there is one run of its induction, that is, one choice of the morphism $\tau \colon W_m \to W_{m-1}$ at each step $m = 1, \dots, r$, such that at each $m$ one of these holds:

- one of $G_{m-1} - C$ and $\Delta - C$ is 0, and $\tau = \mathrm{id}$;
- the log datum $(W_{m-1}, E_{m-1}, G_{m-1} - C, \Delta - C)$ lies in $\mathcal{C}$, and $\tau$ is an output of Theorem 12.29.25 for it.

Then K1 holds for $(U, I)$. If $(U, I)$ is the pair $(\tilde U_2, J_2)$ to which Step 5 of the proof of Theorem 12.7.13 applies K1, for data $(K, V_2, V_3, \tilde U_2)$, then the claim of Step 5 holds for these data.

Lean: none.

Status: proved here, given Theorem 12.29.25 and the proof of Theorem 12.16.38.

*Proof.* The proof of Theorem 12.16.38 uses Conjecture 12.16.37 only in the step $(\ast)_m$, and only through these properties of $\tau$: $W_m$ is regular and integral, $\tau$ is projective and birational, $\tau$ is an isomorphism over the complement of $\operatorname{Supp}(G_{m-1} - C) \cap \operatorname{Supp}(\Delta - C)$, $\mathcal{K}' \mathcal{O}_{W_m}$ is invertible, and $\tau^{-1}(E_{m-1})_{\rm red}$ is snc. The tuple at step $m$ is a log datum: $W_{m-1}$ is a regular quasi-projective 4-fold, $E_{m-1}$ is snc, the two divisors have no common component, and $\operatorname{Supp}(G_{m-1} - C) \subseteq E_{m-1}$, by that proof. The output of Theorem 12.29.25 has the properties above, and the identity has them when one divisor is 0. The variety $W_m$ is quasi-projective, because $\tau$ is projective and $W_{m-1}$ is quasi-projective [Har, Chapter II, Exercise 4.9]. So the given run satisfies $(\ast)_m$ for $m = 1, \dots, r$, and the rest of the proof of Theorem 12.16.38 gives K1 for $(U, I)$.

For the second claim, the proof of Step 5 in the proof of Theorem 12.7.13 uses K1 only for the pair $(\tilde U_2, J_2)$, and only the four properties of its output that are listed before Proposition 12.29.1. So K1 for this pair gives the claim of Step 5 for these data. $\square$

The corollary is an implication, and its hypothesis is not known to hold for any data of Step 5 that are not already covered by other means. Three remarks explain why.

1. Case (d) is a statement on $\mathbb{A}^4_k$ with a toric boundary. In the induction, $W_{m-1}$ is not $\mathbb{A}^4_k$. So case (d) enters only as a local model. To use it one would need a local-to-global layer: a version of (d) for a regular 4-fold with a toroidal structure at each point of the cosupport, glued as in Proposition 12.29.15. We do not have it.
2. Cases (a), (b), (c) and (e) are global, and they enter directly. But they are conditions on the datum. At step $m$, case (b) asks that $G_{m-1} - C$ be regular near the cosupport, and case (c) asks that the part of $\Delta - C$ outside $E_{m-1}$ be regular and transversal to the components of $E_{m-1}$ that are not in $\operatorname{Supp}(G_{m-1} - C)$. Neither is automatic.
3. Theorem 12.29.25 is the only input from this section. The induction itself is unchanged.

### A conditional route through order reduction

**Remark 12.29.27 (the preprint of Cossart, Piltant and Schober).** The preprint [CPS26] gives a conditional route to $\mathrm{K1}^{\log}$. It is version 1, and it has not been refereed. Its hypothesis $\mathrm{HOR}_d$ [CPS26, Definition 1.3] is about one specific algorithm, the algorithm of Cossart, Jannsen and Saito. It says this. Let $J$ be a locally principal ideal on a regular scheme of dimension at most $d$ with an snc boundary $B$, such that the order of $J$ is not constant along $V(J)$, or $V(J)_{\rm red}$ does not have normal crossings with $B$, or $V(J)$ meets old components of the boundary. Then the algorithm stops after finitely many blowups, and the reduction of the final strict transform of $J$ is regular and has normal crossings with the exceptional divisor and the reduced preimage of $B$. So $\mathrm{HOR}_d$ is not the statement that some embedded resolution exists.

1. [CPS26, Theorem 1.6] is the following statement. Assume $\mathrm{HOR}_d$ for a category of excellent noetherian schemes that is stable under blowups along regular centers. Let $X$ be a regular connected scheme in it of dimension at most $d$, let $B$ be an snc divisor on $X$, and let $I \ne (1)$ be a nonzero ideal. Then there is a finite sequence of blowups along regular centers with these properties. Each center lies in $V(I_i)$, where $I_i$ is the weak transform of $I$, that is, the total transform divided by the power of the new exceptional divisor given by the maximal order. Each center has simple normal crossings with the exceptional divisor and the reduced preimage of $B$. At the end the total transform of $I$ is locally principal, and the reduced total transform of $I$ together with the reduced preimage of $B$ is an snc divisor. This is log principalization.
2. Let $k$ be an algebraically closed field of characteristic $p > 0$, and take $d = 4$ and the schemes of finite type over $k$. Then $\mathrm{HOR}_4$ gives Conjecture 12.16.37, and Theorem 12.29.2 then gives K1 and the claim of Step 5. But Theorem 1.6 must not be applied to the ideal itself. First remove its divisorial factor. Let $U$ be a regular quasi-projective 4-fold and $I$ a nonzero ideal on $U$. The scheme $U$ is locally factorial, so $I = \mathcal{O}(-D_0) I'$ with $D_0$ effective and $I'$ without a divisorial part. Then $I$ is invertible at a point if and only if $I'$ is the unit ideal there, so $V(I')$ is the locus where $I$ is not invertible. Apply Theorem 1.6 to $I'$ on each connected component of $U$, with the boundary $E$ of Conjecture 12.16.37, or with no boundary for K1. The zero set of each weak transform of $I'$ lies in the preimage of the zero set of the one before. So every center lies over $V(I')$, and the composite is an isomorphism over $U \setminus V(I')$. It is projective, because each blowup is projective and $U$ is quasi-projective. The total transform of $I'$, and so that of $I$, is invertible, and the reduced preimage of $E$ is snc, by the last property of item 1. In Conjecture 12.16.37 the ideal $J = \mathcal{O}(-D) + \mathcal{O}(-G)$ has no divisorial part, because $D$ and $G$ have no common component. So $J' = J$, and the isomorphism clause holds over $U \setminus (\operatorname{Supp} D \cap \operatorname{Supp} G)$, as the conjecture asks. Applied to $I$ itself, Theorem 1.6 does not give the isomorphism clause. For example, if $I = (f)$ with $V(f)$ singular, then $I$ is already invertible, but the snc clause at the end forces an embedded resolution of $V(f)$, so the sequence blows up points where $I$ is invertible.
3. $\mathrm{HOR}_4$ is open, so item 2 is a conditional route and not a proof of any case of K1. By [CPS26, after Remark 1.4], $\mathrm{HOR}_4$ implies embedded resolution of 3-dimensional hypersurfaces in regular 4-dimensional schemes, and this is open in characteristic $p$ [Cut09, introduction]. The preprint lets the algorithm of Cossart, Jannsen and Saito be replaced only by an algorithm that depends only on the maximal order locus and the preceding blowups [CPS26, after Corollary 1.7]. The toric procedures and the local repairs of this chapter depend on choices, so they do not meet the hypothesis.
4. [CPS26, Corollary 1.7] is unconditional in dimension at most 3. The preprint takes $\mathrm{HOR}_3$ from the work of Cossart, Jannsen and Saito, so the conclusion of item 1 holds for every regular excellent noetherian scheme of dimension at most 3 with an snc boundary, in every characteristic, and also when the residue fields are not perfect. The algorithm is canonical and commutes with Zariski localization. But it works only at the maximal marking: the marking is the global maximal order of $I$, and the weak transform is taken at this order. It gives nothing for a marked ideal $(I, a)$ with $a$ below the maximal order, and the preprint does not claim compatibility with étale maps.
5. The centers of [CPS26] lie in the zero set of the weak transform, not in the locus where the total transform is not invertible. If the weak transform is $(h)$ with $V(h)$ singular, the sequence goes on blowing up, although the total transform is already invertible. So neither Theorem 1.6 nor Corollary 1.7 gives the strong form, in which each center lies in the locus where the current transform of the ideal is not invertible, in dimension 3 or in dimension 4. Where an isomorphism over the principal locus is needed, as in Proposition 12.16.9, [CPS26] cannot replace [CP19, Proposition 4.4], and we keep [CP19].
6. The preprint does not touch K2. It proves nothing about singular 4-folds that are not hypersurfaces, and even under $\mathrm{HOR}_4$ the route of item 2 gives K1 only.

### Exercises

1. In Example 12.29.21, show that the singular locus of $V(z^2 + x t) \subseteq \mathbb{A}^4_k$ is the line $V(x, z, t)$, in every characteristic. Hint: the partial derivatives are $t$, $2 z$ and $x$, and in characteristic 2 use the equation itself.
2. Check the five charts of the repair in Example 12.29.21, and find the coefficients of the exceptional divisors in $M_2$. Hint: in the last chart of the first blowup, $J \mathcal{O} = z \cdot (x_2, y_2 - z)$.
3. For the datum of Proposition 12.29.11, show that $E_D$ is the surface $V(w - (y - 1 - z)^2)$ of $D \cong \mathbb{A}^3_k$, that $\operatorname{Supp} H_0 = V(z^p + w^2)$ is singular along the line $V(z, w)$, and that this line meets $E_D$ only at $(y, z, w) = (1, 0, 0)$. Hint: this point is the image of the point $P_1$ of the proof of Proposition 12.29.11.
4. In Step 3 of the proof of Theorem 12.29.20, treat the case $c = 2$ of (b) for $i + 1$ directly. Hint: the blowup of $D_i$ along $C_i$ is the identity, and $q'$ lies in the chart of $x_2$, where $P_i|_{D_{i+1}} = V(\bar x_2) = C_i$.
5. Show that if $E = \operatorname{Supp} D$, then (Tr) says only that the part $X$ of $G$ outside $E$ is regular near $Z$. Hint: then $E^c = 0$, and the components of a regular divisor are disjoint and regular.
6. Let $E = V(x) \cup V(y)$, $D = \operatorname{div} x$ and $G = \operatorname{div}(y - z^2 - w)$ on $\mathbb{A}^4_k$. Show that the datum lies in class (a), so that Lemma 12.29.4 gives the strong form at once. Compare with Example 12.29.21. Hint: the differentials of $x$, $y$ and $y - z^2 - w$ are independent everywhere.
7. Show that a regular connected noetherian scheme is irreducible. Hint: a local ring of a regular scheme is a domain, so it has one minimal prime, and two components through a point would give two.
8. In Theorem 12.29.23, take $\tau = \mathrm{id}$. Show that hypotheses 1 to 3 hold if and only if (Tr) holds for the datum $(U, E, D, G_{\rm red})$. Hint: then $X'$ is the part $X$ of $G$ outside $E$, and use Lemma 12.29.3.

### What this section does not prove

- It does not prove $\mathrm{K1}^{\log}$ (Conjecture 12.16.37) in general, and it does not prove K1.
- It does not decide whether K1 implies $\mathrm{K1}^{\log}$ (Remark (2) after Theorem 12.16.38).
- It does not give a global repair of the toric route for the datum of Proposition 12.29.11. Example 12.29.12 is local. Theorem 12.29.20 covers this datum by another route, given [Cut09].
- It does not treat the log forms of Theorems 12.27.13 and 12.28.10 for a non-toric $E$. We expect the phenomenon of Proposition 12.29.11 there too, but we computed no fan.
- At the exceptional orbits with $S^{\log}_{\rm exc} \ne \emptyset$ and no second procedure, it says nothing beyond the snc of $(H + E)_{\rm red}$ at the points of $Z$.
- It does not treat a datum for which $D$ is not regular near $Z$ and (Tr) fails, for example a regular $G$ that is tangent to a component of $E^c$ at a point where two components of $D$ meet.
- It applies Theorem 12.29.23 to no computed preparatory sequence $\tau$. When $E$ is larger than $\operatorname{Supp} D$, hypothesis 3 must be checked for each $\tau$, and we have not done this, for example for case (R) with $a = 0$ and $E = V(xy)$.
- It gives no local-to-global layer for case (d), so case (d) does not enter the induction of Theorem 12.16.38.
- It works over an algebraically closed field.

### Status

- Lemmas 12.29.3 and 12.29.6 and Proposition 12.29.11 are proved here by hand. Example 12.29.12 is proved here by hand.
- Proposition 12.29.1 is proved here, given Lemmas 12.7.6 and 12.7.7. Theorem 12.29.2 is proved here, given Lemma 12.7.22, which cites [CJS20].
- Lemmas 12.29.4 and 12.29.5, Proposition 12.29.15 and Example 12.29.21 are proved here, given [CJS20, Lemma 3.2].
- Theorem 12.29.8 and Corollary 12.29.9 are proved here, given [CLS, Chapter 7 and Theorem 11.1.9] and [CJS20, Lemma 3.2]. Example 12.29.10 is proved here, given Theorem 12.29.8.
- Lemma 12.29.7 is proved here, given Theorem 12.25.7, that is, given [Kol07, Theorem 68]. Theorems 12.29.13, 12.29.18 and 12.29.19 and Corollaries 12.29.16 and 12.29.17 are proved here, given Theorem 12.25.7 and [CJS20, Lemma 3.2].
- Theorems 12.29.20, 12.29.22 and 12.29.23 are proved here, given [Cut09, Theorem 5.6], through Theorem 12.21.7 and Proposition 12.21.15, and [CJS20, Lemma 3.2].
- Theorem 12.29.25 is proved here, given the results above. Corollary 12.29.26 is proved here as an implication, given Theorem 12.29.25 and the proof of Theorem 12.16.38.
- Remark 12.29.27 reports [CPS26] and [CP19]. It proves nothing new. Its item 2 is a reduction given [CPS26, Theorem 1.6], and it is conditional on $\mathrm{HOR}_4$, which is open.
- No item depends on a computer. A referee checked the chart formulas of Proposition 12.29.11, Example 12.29.12, Corollary 12.29.16, Theorem 12.29.19 and Example 12.29.21 with sympy.
- The results come from a research note of this project and a referee report. While we checked the note, we corrected these points. (1) The exponent in the proof of Corollary 12.29.9 is corrected. (2) Lemma 12.29.7 states the transversal variant of the pointwise test that Theorem 12.29.13 needs. (3) In Example 12.29.21 the prefactors of the second blowup are the monomials $y_2^2 c$ and $z^2$, not units. (4) In the proof of Theorem 12.29.20 the chart of $x_1$ has an empty strict transform of $D_i$, and the induction proves the snc of $E^{(i)}$ and the boundary identity in the order used. (5) The proof of Theorem 12.29.23 removes the common part of the two pullbacks before Lemma 12.29.4, and it says why $E'$ is snc on all of $U'$. (6) Theorem 12.29.25 claims the strong form only where the proofs give it. (7) Corollary 12.29.26 fixes one run of the induction. (8) The proof of Corollary 12.29.16 no longer says that it uses $a \ge 1$ at a step where it does not. (9) Example 12.29.10 names the cone $\tau_0$. (10) Proposition 12.29.11 refutes only the toric route, and Theorem 12.29.20 covers its datum. (11) A remark on coordinate changes after Proposition 12.29.11 is left out, because its wording was not precise. (12) Theorem 12.29.22 asks only that the part of $G$ outside $E$ be regular.

### Notes and references

The log form of K1 is Conjecture 12.16.37, and Theorem 12.16.38 shows that it implies K1. This section checks the snc clause for the earlier results of Chapter 12. For the toric results the clause comes from the toric structure of the boundary, and the only work is at the final non-invertible locus. For the regular cases it comes from a resolution with a boundary: Theorem 12.21.7 for the side in $E$ and Proposition 12.21.15 for the other side. The idea of running the problem on a regular divisor with the induced boundary is the usual induction on the dimension in resolution of singularities, as in [Kol07, Chapter 3].

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Lemma 3.2 (a blowup along a center with normal crossings with an snc divisor has an snc total transform), in Lemmas 12.29.4 and 12.29.5 and in all the results that use them; Theorem 0.3, through Lemma 12.7.22 and Theorem 12.16.14.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. Used: Proposition 4.4 (principalization of an ideal on a regular excellent 3-dimensional scheme, with each center in the locus where the current transform is not invertible), in Remark 12.29.27. We use the numbering of the arXiv version, and we did not check it against the journal version.
- [CPS26] V. Cossart, O. Piltant and B. Schober, Principalization of ideals using desingularization, preprint, arXiv:2611.36073v1 (2026), not refereed. Used: Definition 1.3 (the hypothesis $\mathrm{HOR}_d$), Theorem 1.6 (log principalization given $\mathrm{HOR}_d$) and Corollary 1.7 (log principalization in dimension at most 3), in Remark 12.29.27.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv:math/0606530. Used: Theorem 5.6, through Theorem 12.21.7 and Proposition 12.21.15, in Theorems 12.29.20, 12.29.22 and 12.29.23.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties (2011). Used: Chapter 7 and Theorem 11.1.9, through Theorem 12.16.17, in Theorem 12.29.8 and Corollary 12.29.9.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer (1977). Used: Chapter II, Section 7 and Proposition 7.13 (blowups), Exercise 4.2 (morphisms that agree on a dense open set), Exercise 4.9 (composites of projective morphisms) and Exercise 3.20 (dimension), in Proposition 12.29.1, Lemmas 12.29.3 and 12.29.4 and Corollary 12.29.26.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7. Chapter 3, as background for the induction on the dimension.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 14.2 (parameters of a regular quotient), in Lemma 12.29.3, Proposition 12.29.11 and Theorem 12.29.20.
