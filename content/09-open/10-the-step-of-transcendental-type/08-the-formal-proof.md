---
title: The formal proof
nodes: []
sources: [Kap42, KK09, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof

This section is for a reader who knows the proof of Sections 10.2 to 10.6 and wants to read the Lean proof of Theorem 10.1.1 in the project tamnd/singularity-lean (tracking issue tamnd/singularity-lean#677). Theorem 10.8.1 states the Lean target `Singularity.PropertyMPseudoLimitStep`, and Theorem 10.8.11 gives its Lean proof `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (PR #717). Propositions 10.8.13 to 10.8.16 give the Lean proofs of the other claims of Theorem 10.1.1 and of Corollary 10.7.7, parts 1 and 2 (PR #730). These are for a pCs indexed by $\mathbb{N}$. Propositions 10.8.17 to 10.8.25 pass from a pCs indexed by any totally ordered set $\Lambda$ with no largest element to a pCs indexed by $\mathbb{N}$, and they give Theorem 10.1.1 and Corollary 10.7.7, with part 3, for each such $\Lambda$ (PR #770). Remark 10.8.2 compares each hypothesis with Theorem 10.1.1, and it names the hypotheses that the Lean proof does not use. Remark 10.8.3 compares the Lean definitions with Section 10.2. The next subsections take the Lean modules one at a time. Each one states the part of the chapter that the module proves, with a Status line and a Lean line, and a paragraph says where the Lean proof follows the text and where it differs. Two differences matter most. Lean proves part 1 of Kaplansky's lemma from part 3, not from the roots (Proposition 10.8.4). Lean replaces Step 5 of the proof of Theorem 10.1.1, the later state of a given state, by a general lemma on finite sets (Proposition 10.8.6 and Remark 10.8.12). A table at the end lists each statement of the chapter with its Lean name, its module and its status. Only the Status lines and the Status column record the state of the Lean work. The rest of the text describes the Lean statements and proofs.

### Conventions

Lean writes valuations multiplicatively. We write $v$ for the Lean valuation `W.valuation` and translate each Lean statement into the additive valuation $\nu$ of this chapter. A large additive value is a small multiplicative value. So $v(x) < 1$ in Lean is $\nu(x) > 0$ here, $v(x) = 1$ is $\nu(x) = 0$, and $v(a) < v(b)$ is $\nu(a) > \nu(b)$. Each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean. All names are in the namespace `Singularity`. A number like #694 is a pull request of tamnd/singularity-lean. In Lean the set $\Sigma$ of Definition 10.2.5 is called `S`, and the field of Theorem 10.1.1 is the field `F` of the Lean statement, with $F = E(t)$.

### The Lean statement

**Theorem 10.8.1 (the Lean form of Theorem 10.1.1).** Let $k$, $E$ and $F$ be fields with $k \subseteq E \subseteq F$. Let $F$ be finitely generated over $k$, and let $W$ be a valuation ring of $F$ with $k \subseteq W$ and Krull dimension $1$. Let $t \in F$ with $F = E(t)$, and let $(c_n)_{n \in \mathbb{N}}$ be a pCs in $E$ with the limit $t$, of transcendental type. If $E$ has the property M for the restriction of $W$ to $E$, then $F$ has the property M for $W$.

Status: this is Theorem 10.1.1 for $F = E(t)$ and a pCs indexed by $\mathbb{N}$, without the last three claims. It is proved in Lean, with no hypothesis (PR #717, Theorem 10.8.11). The other claims are proved in Lean as separate theorems (PR #730, Propositions 10.8.13 to 10.8.15). Theorem 10.8.23 gives the form for a pCs indexed by any $\Lambda$ (PR #770).

Lean: the statement is `Singularity.PropertyMPseudoLimitStep` in the module `PropertyM` (#433). It is a definition of type `Prop`, not an axiom:

```
def PropertyMPseudoLimitStep : Prop :=
  ∀ (k E F : Type u) [Field k] [Field E] [Field F] [Algebra k E] [Algebra k F] [Algebra E F]
    [IsScalarTower k E F], IsFunctionField k F → ∀ W : ValuationSubring F,
      (∀ a : k, algebraMap k F a ∈ W) → ringKrullDim W = 1 →
        ∀ (t : F) (c : ℕ → E), IntermediateField.adjoin E {t} = ⊤ →
          IsPseudoCauchySeq W (fun n => algebraMap E F (c n)) →
          IsPseudoLimit W (fun n => algebraMap E F (c n)) t →
          IsTranscendentalType W c →
          HasPropertyM k (W.comap (algebraMap E F)) → HasPropertyM k W
```

The proof is `Singularity.T9Assembly.propertyMPseudoLimitStep_holds : PropertyMPseudoLimitStep` in the module `T9Assembly` (Theorem 10.8.11).

**Remark 10.8.2 (the hypotheses, one by one).** We go through the hypotheses of Theorem 10.8.1 in the order of the Lean statement.

1. `IsFunctionField k F`. This is the predicate `Singularity.IsFunctionField` of the module `Singularity.Statements.LocalUniformization`, not the predicate of Mathlib with the same short name. It says that $F$ is finitely generated over $k$ as a field, with any finite transcendence degree. With the next two hypotheses it makes $(F, \nu)$ a valued function field over $k$ of rank one, as in Definition 10.2.1. The Lean proof does not use it.
2. `∀ a : k, algebraMap k F a ∈ W`. This is $k \subseteq W$. For a field $k$ it gives $\nu(a) = 0$ for each $a \in k^\times$, because $a$ and $a^{-1}$ lie in $W$. So it is the condition of Definition 10.2.1, part 1. The Lean proof does not use it. The Lean notions of state and of M need no condition on $k$: a state is a $k$-subalgebra dominated by $W$, and this already puts $k$ inside $W$.
3. `ringKrullDim W = 1`. A valuation ring of Krull dimension $1$ is a valuation ring of rank one. This is the rank one of Definition 10.2.1, part 2. The Lean proof does not use it. This agrees with Remark 10.6.3: the proof of M does not use the rank. In the chapter the rank enters only in the claim on $E^h$ (Lemma 10.3.11) and in the passage to a pCs indexed by $\mathbb{N}$ (Lemma 10.3.8, part 2), and the Lean statement contains neither. The Lean form of the claim on $E^h$ has its own hypothesis of rank one (Proposition 10.8.14, part 2). The Lean forms for each index set use the rank for the passage to $\mathbb{N}$ (Proposition 10.8.18 and Theorem 10.8.23).
4. `IntermediateField.adjoin E {t} = ⊤`. This says that the field $E(t)$ generated by $t$ over $E$ inside $F$ is all of $F$. It replaces the subfield $E(t) \subseteq F$ of Theorem 10.1.1. The reason is technical. In Lean a subfield is a different type from the field around it, and the property M of a subfield $E(t)$ would need the valuation ring $W \cap E(t)$ and a coercion at each step. With $F = E(t)$ the conclusion is M for $W$ itself. Theorem 10.1.1 for a larger $F$ follows from this case and Lemma 10.2.2 on paper. Lean proves the form for a subfield $E(t) \subseteq F$ directly from this case, without Lemma 10.2.2 (Proposition 10.8.15, PR #730).
5. `IsPseudoCauchySeq W (fun n => algebraMap E F (c n))`. This is Definition 10.3.3, part 1, for $\Lambda = \mathbb{N}$: $\nu(c_\sigma - c_\rho) < \nu(c_\tau - c_\sigma)$ for $\rho < \sigma < \tau$. The values are taken in $F$, through the map $E \to F$. A pCs in a field of rank one has a cofinal subsequence indexed by $\mathbb{N}$ (Lemma 10.3.8, part 2), so the index set $\mathbb{N}$ loses nothing on paper. Lean proves this step for a pCs with a limit (Proposition 10.8.18, PR #770), and the statement `Singularity.PropertyMPseudoLimitStepFamily` of Theorem 10.8.23 has a family indexed by any $\Lambda$ in place of this hypothesis.
6. `IsPseudoLimit W (fun n => algebraMap E F (c n)) t`. This is $\nu(t - c_\rho) = \nu(c_\sigma - c_\rho)$ for all $\rho < \sigma$. Definition 10.3.3, part 2, first defines $\gamma_\rho$ and then asks $\nu(t - c_\rho) = \gamma_\rho$. The Lean form asks the equality for each $\sigma > \rho$. So it contains the fact that $\gamma_\rho$ does not depend on $\sigma$ (Lemma 10.3.4, part 1), and in Lean this fact is a one line consequence (`T9Kaplansky.valuation_sub_eq`).
7. `IsTranscendentalType W c`. This is Definition 10.3.5: for each $f \in E[X]$ there is $N$ with $\nu(f(c_n)) = \nu(f(c_N))$ for all $n \ge N$. The values are taken in $F$. The three hypotheses 5 to 7 together are the structure `IsTranscendentalPseudoLimit W c t` of the module `TranscendentalDistance` (#517), which the Lean work on Target T1 introduced (`T9Kaplansky.isTranscendentalPseudoLimit_iff`).
8. `HasPropertyM k (W.comap (algebraMap E F))`. The valuation ring `W.comap (algebraMap E F)` is $W \cap E$, the valuation ring of the restriction of $\nu$ to $E$. So this is M($E$). In the chapter $E$ is a valued function field by Lemma 10.2.2. In Lean no such fact is needed, because `HasPropertyM` is defined for any field.

The conclusion `HasPropertyM k W` is M($E(t)$), since $F = E(t)$. Theorem 10.8.1 does not contain the other claims of Theorem 10.1.1: $t$ is transcendental over $E$, $E(t)|E$ is immediate, and the claim on $E^h$. The first one is proved in Lean as a step (Proposition 10.8.4). The other two are proved in Lean as separate theorems (Propositions 10.8.13 and 10.8.14, PR #730). For a pCs indexed by any $\Lambda$, the three claims are Theorem 10.8.23, part 1, and Proposition 10.8.24 (PR #770).

Theorem 10.1.1 implies Theorem 10.8.1. The converse needs the two paper steps of items 4 and 5. Lean proves the form for a subfield of item 4 in another way (Proposition 10.8.15). Lean proves the step of item 5 in rank one (Propositions 10.8.18 and 10.8.21), and Theorem 10.8.23 and Proposition 10.8.24 give the claims of Theorem 10.1.1 for a pCs indexed by any $\Lambda$ (PR #770). Remark 10.1.2 says the same.

Status: a comparison of two statements. It is a result of this project.

Lean: the module documentation of `PropertyM` (#433) explains the index set $\mathbb{N}$ and the hypothesis $F = E(t)$. The module documentation of `T9Family` (#770) explains the passage to any index set.

### The definitions

**Remark 10.8.3 (the definitions of Section 10.2 in Lean).** The module `PropertyM` (#433) has the following definitions. Here $K$ is a field over $k$ with a valuation ring $V$, $A$ is a $k$-subalgebra of $K$, and $D$ is a finite subset of $A$.

1. `IsState V A D`. The ring $A$ is a regular local ring (`IsRegularLocalRing`), essentially of finite type over $k$ (`Algebra.EssFiniteType k A`), with fraction field $K$ (`IsFractionRing A K`). Each element of $A$ lies in $V$, and each element of $A$ that is not a unit has $v < 1$, that is, $\nu > 0$. The set $D$ is part of a regular system of parameters of $A$ (`IsPartOfRegularSystemOfParameters D`, module `ToricStepRegular`). This is Definition 10.2.3, part 2, with two small changes of form. First, `Algebra.EssFiniteType` says that $A$ is a localization of a finitely generated $k$-algebra at a multiplicative set. For a local ring $A$ this is the same as Definition 10.2.3, part 1, because we can then localize at the prime ideal under the maximal ideal of $A$. Second, domination is stated as "a non unit has positive value". Since $A \subseteq V$, the units of $A$ have the value $0$, so this is the condition $\mathfrak{m}_F \cap A = \mathfrak{m}_A$. Lean proves that the elements of $D$ are nonzero (`IsState.ne_zero`, module `T2Transfer`, #602). This is the second remark after Definition 10.2.3, and Step 5 (b) of the proof of Theorem 10.1.1.
2. `IsMonomial A D s`. There are a unit $u$ of $A$ and a function $a : A \to \mathbb{Z}$ with $s = u\prod_{x \in D}x^{a(x)}$ in $K$. This is Definition 10.2.3, part 3. The exponents are indexed by the elements of $D$, not by a list $x_1, \dots, x_r$.
3. `IsLaterState V A D A' D'`. The pair $(A', D')$ is a state, $A \subseteq A'$, and each element of $D$ is a monomial of $(A', D')$. This is Definition 10.2.3, part 5.
4. `DividesIn A s' s`. This is $s/s' \in A$, so $s'$ divides $s$ in $A$. This is Definition 10.2.3, part 4, with the order of the two arguments as in $s' \mid s$.
5. `IsTotallyOrderedByDivisibility A S`. For all $s, s' \in S$, `DividesIn A s s'` or `DividesIn A s' s`. This is Definition 10.2.3, part 4. Here $S$ is a finite set (`Finset K`).
6. `HasPropertyM k V`. There is a state, and for each state $(A, D)$ and each finite set $S$ of nonzero elements of $K$ there is a later state $(A', D')$ in which each element of $S$ is a monomial and $S$ is totally ordered by divisibility in $A'$. This is Definition 10.2.5, word for word.

The Lean definitions do not ask that $K$ be a function field, that $V$ contain $k$, or that $V$ have rank one. So the rules of Lemma 10.2.4 and the property M make sense for any valued field over $k$, as Remark 10.6.3 says.

Status: definitions. They are in Lean (#433).

Lean: `Singularity.IsState`, `Singularity.IsMonomial`, `Singularity.IsLaterState`, `Singularity.DividesIn`, `Singularity.IsTotallyOrderedByDivisibility` and `Singularity.HasPropertyM` in the module `PropertyM`.

### The module T9Kaplansky

**Proposition 10.8.4 (Kaplansky's lemma in Lean).** Let $(c_n)_{n \in \mathbb{N}}$ be a pCs in $E$ of transcendental type with the limit $t \in F$. Then the Taylor formula of Lemma 10.3.2, part 3, holds for $f \in E[X]$ and $a, b \in F$, and parts 1 to 4 of Lemma 10.3.7 hold. In addition, $t$ is transcendental over $E$.

Status: proved in Lean (PR #694).

Lean: in the module `T9Kaplansky`, namespace `Singularity.T9Kaplansky`: `aeval_eq_sum_hasseDeriv` (the Taylor formula), `valuation_sub_eq` ($\gamma_\rho$ does not depend on $\sigma$), `exists_valuation_eval_ne_zero` (part 1), `exists_dominant_index` (part 2), `exists_valuation_eval_eq_aeval` (part 3), `exists_valuation_aeval_hasseDeriv_mul_lt` (part 4 with the values at $t$) and `exists_valuation_eval_hasseDeriv_mul_lt` (part 4 in the form of Lemma 10.3.7). The transcendence of $t$ is `IsTranscendentalPseudoLimit.transcendental` in the module `TranscendentalDistance` (#517). Lemma 10.3.4, part 2, is `IsPseudoCauchySeq.strictAnti` and `IsPseudoLimit.strictAnti` in the module `PropertyM`.

The Lean proof takes the parts of Lemma 10.3.7 in another order. The text proves part 1 first: if the eventual value of $\nu(f^{[i]}(c_\rho))$ were $\infty$, the pairwise distinct $c_\rho$ would be infinitely many roots of $f^{[i]}$. Then it proves part 2 with the eventual values $\beta_i$ at the points $c_\rho$, then part 3, and it gets the transcendence of $t$ from part 3. Lean starts from the module `TranscendentalDistance`, which the Lean proof of Target T1 wrote. There `IsTranscendentalPseudoLimit.transcendental` proves that $t$ is transcendental by a different argument: for $g$ of degree at least $1$, the distance of $g(t)$ from the elements of $E$ is not attained (`exists_taylorMax_lt`), so in particular $g(t) \ne 0$. The same module gives the dominant index (`IsTranscendentalPseudoLimit.exists_valuation_sub_eq_seq`), but with the values $\nu(f^{[j]}(t))$ at $t$ in place of the eventual values at $c_\rho$. From this Lean proves part 3 as in the text: if the eventual value $B$ of $\nu(f(c_n))$ were not $\nu(f(t))$, then $\nu(f(t) - f(c_n))$ would be the constant $\min(\nu(f(t)), B)$, against the strict increase of part 2. Then part 1 follows from part 3 applied to $f^{[i]}$: the eventual value of $\nu(f^{[i]}(c_n))$ is $\nu(f^{[i]}(t))$, and this is finite because $t$ is transcendental. Part 3 then also shows that the values at $t$ in Lean's part 2 are the eventual values $\beta_i$ of the text. Part 4 is first proved at $t$ and then moved to the points $c_n$ with part 3 for each $f^{[j]}$.

### The module T9TaylorBound

**Proposition 10.8.5 (the Taylor bound in Lean).** Let $Z \subseteq E[X] \setminus \{0\}$ be finite. There is $\rho_0$ such that for all $\rho_0 \le \rho < \sigma$, with $c = c_\sigma$, $\mu = c_\sigma - c_\rho$ and $t' = (t - c)/\mu$, parts 1 to 3 of Lemma 10.4.1 hold, $t'$ is transcendental over $E$, and $E(t') = E(t)$.

Status: proved in Lean (PR #694).

Lean: in the module `T9TaylorBound`, namespace `Singularity.T9TaylorBound`: `exists_taylorBound` and `exists_isTaylorCenter`, with the structure `IsTaylorCenter W t Z c μ` that collects the conclusions, `aeval_eq_sum_mul_pow` (part 2), `transcendental_div` and `adjoin_div_eq` ($t'$ is transcendental and $E(t') = E(t)$).

The Lean proof is the proof of the text. The index $\rho_0$ is a common bound of the indices of Kaplansky's lemma, part 4, in its form at $t$ (`T9Kaplansky.exists_valuation_aeval_hasseDeriv_mul_lt`), for the finitely many $g \in Z$. This plays the role of the largest $\rho_2(g)$ in the text. Two differences of form. Lean takes the scale $\mu = c_\sigma - c_\rho$ only, while the text allows each $\mu$ with $\nu(\mu) = \gamma_\rho$. And the field `valuation_term_lt` of `IsTaylorCenter` states the strict inequality of part 3 for each $i \ge 1$, also when $g^{[i]} = 0$. Then the term is $0$, and the inequality says $\nu(g(c)) < \infty$. Lemma 10.4.3, the free choice of the center and of the scale, is not in Lean, and the proof does not need it.

### The modules PropertyMLocalUniformization and T2Transfer

**Proposition 10.8.6 (the rules (U) and (C), and the property M from finite sets).** Let $(A, D)$ be a state of $K$ for $V$.

1. Each element of $A$ lies in $V$. An element $a \in A$ with $\nu(a) = 0$ is a unit of $A$, and then $a^{-1} \in A$. This is Lemma 10.2.4, parts 6 and 1.
2. Let $x \in V$ be nonzero, and let $x$ and $1$ be comparable in $A$. Then $x \in A$. This is the last claim of Lemma 10.2.4, part 2.
3. The elements of $D$ are nonzero.
4. Assume that for each finite set $S$ of nonzero elements of $K$ there is a state $(A, D)$ of $K$ in which each element of $S$ is a monomial and $S$ is totally ordered by divisibility in $A$. Then $K$ has the property M.

Status: proved in Lean (PRs #602 and #683).

Lean: `IsState.mem`, `IsState.isUnit_of_valuation_eq_one`, `IsState.inv_mem` and `IsState.mem_of_dividesIn` in the module `PropertyMLocalUniformization` (#683) for parts 1 and 2. `IsState.ne_zero` and `T2Transfer.hasPropertyM_of_forall_finset` in the module `T2Transfer` (#602) for parts 3 and 4. Part 4 is Volume 9, Lemma 5.9.3.

Part 4 is the reason why the Lean proof of Theorem 10.1.1 has no Step 5 (a), (b), (f) and (g). Its proof is the same argument as Step 5 of the text, done once for all valued fields. The existence of a state is the case $S = \emptyset$. For a given state $(A_0, D_0)$ and a finite set $S$, the proof takes finitely many generators of $A_0$ over $k$ (`Algebra.essFiniteType_iff`), and it applies the hypothesis to the larger set $S' = S \cup D_0 \cup \{\text{nonzero generators}\} \cup \{1\}$. In the state $(A, D)$ for $S'$, each generator is comparable with $1$, so it lies in $A$ by part 2. Each element of $A_0$ is a quotient $b/s$ of elements of the subalgebra generated by the generators with $\nu(s) = 0$, so $s^{-1} \in A$ by part 1, and $A_0 \subseteq A$. The elements of $D_0$ are monomials of $(A, D)$ because they lie in $S'$. So $(A, D)$ is later than $(A_0, D_0)$. This is Step 5 (a), (f) and (g) of the text, and part 3 is Step 5 (b). The difference is the place: the text puts the generators of $A_0$ and the elements of $D_0$ into the set $Z$ of polynomials, while Lean puts them into $S$ before the proof of Theorem 10.1.1 starts.

### The modules ToricStepRegular and PolynomialState

**Proposition 10.8.7 (the polynomial state for one variable).** Let $t' \in F$ be transcendental over $E$ with $F = E(t')$ and $\nu(t') > 0$, and let $(R_E, D_E)$ be a state of $E$ for the restriction of $\nu$. Let $R$ be the localization of $R_E[t']$ at the center of $\nu$ on $R_E[t']$. Then $(R, D_E \cup \{t'\})$ is a state of $F$, and $R_E \subseteq R$.

Status: proved in Lean (PR #700).

Lean: `Singularity.PolynomialState.exists_isState_polynomial` and `Singularity.IsState.mono` in the module `PolynomialState` (#700), with `isPart_polynomial_of_isRegularSystemOfParameters` in the module `ToricStepRegular` (#332).

The center of $\nu$ on $R_E[t']$ is the ideal $(\mathfrak{m}, t')$ of Lemma 10.5.4, part 5, so $R$ is the ring $R' = R_E[t']_{(\mathfrak{m}, t')}$ of the text. Proposition 10.8.7 gives Lemma 10.5.4, parts 3, 4, 6 and the first claim of part 7, for the set $D_E \cup \{t'\}$. This set is part of a regular system of parameters of $R'$, which is a weak form of part 2. It does not give the dimension formula $\dim R' = d + 1$ of part 2, or part 8, and the proof of M does not need them. The regularity comes from `isPart_polynomial_of_isRegularSystemOfParameters`, the one variable case of Step 5 of the toric step of Volume 5, Lemma 4.3.12. It works for any prime $P$ of $R_E[X]$ that lies over $\mathfrak{m}$. The module `PolynomialState` was written for Target T4 (tamnd/singularity-lean#676), where `CompletionPrinciple` uses it for Proposition 3.45.10 in one variable. This is the dense case of Remark 10.3.10, with the same method.

**Proposition 10.8.8 (Theorem 10.5.2 and Lemma 10.5.4 with the dimension).** Let $(R, \mathfrak{m})$ be a Noetherian local ring with a regular system of parameters $s$, and let $B = R[X]_{(\mathfrak{m}, X)}$. Then the images of $s$ and $X$ are a regular system of parameters of $B$, and $\dim B = \dim R + 1$. For the state $(R_E, D_E)$ and $t'$ of Proposition 10.8.7, the ring $R' = R_E[t']_{(\mathfrak{m}, t')}$ is a regular local ring of dimension $\dim R_E + 1$, $(R', D_E)$ is a state of $F$, $D_E \cup \{t'\}$ is part of a regular system of parameters of $R'$, $R_E^\times \subseteq R'^\times$, and $1 + t'R' \subseteq R'^\times$.

Status: proved in Lean (PR tamnd/singularity-lean#729). The proof of Theorem 10.8.1 does not need it (Remark 10.8.12, item 4).

Lean: the first claim is `Singularity.PolynomialRegular.isRegularSystemOfParameters_union_X` in the module `Singularity.Algebra.PolynomialRegular`. The image of $X$ is not an image of an element of $s$, the images of $s$ and $X$ are a regular system of parameters of $B$, and $\dim B = \dim R + 1$. `PolynomialRegular.isRegularLocalRing_localization` gives the regular local ring of dimension $\dim R + 1$ for a regular local ring $R$. The claims on $R'$ are `Singularity.T9PolynomialState.exists_isState_polynomial_regular` in the module `Singularity.Valuation.T9PolynomialState`: $(R', D_E)$ is a state of $F$, $D_E \cup \{t'\}$ is part of a regular system of parameters of $R'$, $\dim R' = \dim R_E + 1$, $R_E^\times \subseteq R'^\times$, and $1 + t'r$ is a unit of $R'$ for each $r \in R'$. The axioms are `propext`, `Classical.choice` and `Quot.sound`.

The proof of Theorem 10.8.1 uses weaker forms of these claims, which were in Lean before PR #729: `isPart_polynomial_of_isRegularSystemOfParameters` (module `ToricStepRegular`) says that the images of $s$ and $X$ are part of a regular system of parameters of $B$, Proposition 10.8.7 gives the state $(R', D_E \cup \{t'\})$, `IsState.mono` gives the state $(R', D_E)$, and Proposition 10.8.9, part 4, gives $R_E^\times \subseteq R'^\times$.

Proposition 10.8.8 is the full content of Theorem 10.5.2 and Lemma 10.5.4, and a reader can compare it with Proposition 10.8.7. The Lean proof of Theorem 10.8.1 avoids each claim of Proposition 10.8.8 that Proposition 10.8.7 does not give. It uses the state $(R', D_E \cup \{t'\})$ in place of $(R', D_E)$, so it needs only that $D_E \cup \{t'\}$ is part of a regular system of parameters. It gets the units of Step 3 from rule (U), so it does not need $1 + t'R' \subseteq R'^\times$ (Proposition 10.8.10). It never uses the dimension of $R'$.

### The module T9Rules

**Proposition 10.8.9 (the rules in general form, and the transport from $E$ to $F$).** Let $(A, D)$ be a state of $K$ for $V$.

1. (C) Let $a, b \in K^\times$ be comparable in $A$ with $\nu(a) \le \nu(b)$. Then $a$ divides $b$ in $A$.
2. (U) If $x \in A$ and $\nu(x) = 0$, then $x^{-1} \in A$.
3. If the elements of $D$ are nonzero, the monomials of $(A, D)$ form a group under multiplication, and each element of $D$ is a monomial.
4. (D) Let $R$ be the ring of a state of $E$ and $R'$ the ring of a state of $F$, with $R$ mapped into $R'$ by $E \to F$. Then the units of $R$ map to units of $R'$. A monomial of $(R, D)$ maps to a monomial of $(R', D')$ if each element of $D$ does. Divisibility in $R$ and total order by divisibility in $R$ go to $R'$.

Status: proved in Lean (PR #717).

Lean: in the module `T9Rules`, namespace `Singularity.T9Rules`: `isState_dividesIn_of_valuation_le` and `isState_dividesIn_of_div_mem` (C), `inv_mem_of_mem_of_valuation_eq_one` (U), `inv_mem_map` (D), `isMonomial_of_mem`, and `isUnit_mk_of_inv_mem` and `inv_mem_of_isUnit` (a nonzero $x \in A$ is a unit of $A$ if and only if $x^{-1} \in A$). In the same module, namespace `Singularity`: `IsMonomial.mul`, `IsMonomial.inv`, `IsMonomial.div`, `IsMonomial.pow`, `IsMonomial.zpow` and `IsMonomial.prod_zpow` (part 3), and `IsMonomial.map`, `DividesIn.map` and `IsTotallyOrderedByDivisibility.map` (part 4).

These are Lemma 10.2.4, parts 1 to 4, and the first claims of Lemma 10.5.4, part 7. The Lean rule (D) differs from the text. The text proves $A^\times \subseteq A'^\times$ with the valuation: a unit has the value $0$, and $A'$ is dominated by $\nu$. In Lean the ring $R$ of $E$ maps into $R'$ by a ring map, and a ring map sends units to units. So the Lean rule (D) does not use the valuation. Lemma 10.2.4, part 5 (later than is transitive) is not needed and not in Lean.

### The module T9Steps

**Proposition 10.8.10 (Steps 3 to 5 for fixed data).** Let $Z \subseteq E[X]$ be finite, let $c \in E$ and $\mu \in E^\times$, and let $\Sigma_E$ be the set of the nonzero elements $g^{[i]}(c)\mu^i$ with $g \in Z$. Let $(R_E, D_E)$ be a state of $E$ in which the elements of $\Sigma_E$ are monomials and $\Sigma_E$ is totally ordered by divisibility. Let $(R', D')$ be a state of $F$ with $R_E$ mapped into $R'$, $t' \in R'$ and $D_E$ mapped into $D'$.

1. (Step 3) Let $g \in Z$ satisfy the Taylor formula of Lemma 10.4.1, part 2, with $g(c) \ne 0$ and $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$ for each $i$. Then $g(t)/g(c) \in R'$. If also $\nu(g(c)) = \nu(g(t))$, then $g(t)/g(c)$ is a unit of $R'$.
2. (Steps 4 and 5) Let each element of a finite set $S \subseteq F$ be a quotient $a(t)/b(t)$ with $a$, $b$ and the products $ab'$ in $Z$, and let each $g \in Z$ satisfy the hypotheses of part 1. Then each element of $S$ is a monomial of $(R', D')$, and $S$ is totally ordered by divisibility in $R'$.

Status: proved in Lean (PR #717).

Lean: in the module `T9Steps`, namespace `Singularity.T9Steps`: `taylorCoeffs` (the set $\Sigma_E$), with `ne_zero_of_mem_taylorCoeffs` and `eval_mem_taylorCoeffs`, `div_mem_of_taylor` and `inv_div_mem_of_taylor` (Step 3), `IsUnitFactor`, `isMonomial_aeval` and `dividesIn_aeval` (Step 4), and `isMonomial_and_isTotallyOrdered` (Steps 4 and 5).

These are Lemma 10.6.1, parts 2 and 3, and Step 5 (e) and (h). The Lean proof follows the three remarks after Lemma 10.6.1: $\Sigma_E$ does not contain $\mu$, and Step 3 uses only the weak inequality. It differs from the text in two places. In Step 3 the text shows that the bracket $1 + \sum_i(b_i/a)t'^i$ is a unit by Lemma 10.5.4, part 8. Lean shows that $g(t)/g(c)$ lies in $R'$ and has the value $0$, and then rule (U) gives the unit. So the Lean proof does not need $1 + t'R' \subseteq R'^\times$. In Steps 4 and 5 the text compares values and then uses rule (C). Lean does not compare values. The elements $g(c)$ and $h(c)$ are comparable in $R_E$, so their images are comparable in $R'$, and Step 3 moves this to $g(t)$ and $h(t)$. For $s = a(t)/b(t)$ and $s' = a'(t)/b'(t)$ the same argument for $ab'$ and $a'b$ makes $s$ and $s'$ comparable.

### The module T9Assembly

**Theorem 10.8.11 (the assembly).** Theorem 10.8.1 follows from Proposition 10.8.5 (in the form `TaylorBound`) and Proposition 10.8.7 (in the form `PolynomialStateExists`). Both forms hold, so Theorem 10.8.1 holds.

Status: proved in Lean (PR #717), with no hypothesis. `#print axioms` of `propertyMPseudoLimitStep_holds` gives only `propext`, `Classical.choice` and `Quot.sound`.

Lean: in the module `T9Assembly`, namespace `Singularity.T9Assembly`: the named propositions `TaylorBound` and `PolynomialStateExists`, the conditional theorem `propertyMPseudoLimitStep_of_hypotheses (h₁ : TaylorBound) (h₂ : PolynomialStateExists) : PropertyMPseudoLimitStep`, which applies the general form `hasPropertyM_of_hypotheses` (PR #730), the proofs `taylorBound_holds` (from `T9TaylorBound.exists_taylorBound` with $\rho = \rho_0$ and $\sigma = \rho_0 + 1$) and `polynomialStateExists_holds` (from `PolynomialState.exists_isState_polynomial`), and the final theorem `propertyMPseudoLimitStep_holds : PropertyMPseudoLimitStep`.

The proof of `propertyMPseudoLimitStep_of_hypotheses`, which is the proof of `hasPropertyM_of_hypotheses` after PR #730, follows Steps 1 to 4 of the proof of Theorem 10.1.1 in Section 10.6, but it does not follow Step 5. Step 5 of the text starts from a given state $(A_0, D_0)$ of $E(t)$ and a finite set $\Sigma$, and it builds a state that is later than $(A_0, D_0)$, in which $\Sigma$ is a set of monomials, totally ordered by divisibility. The Lean proof does not build a later state. It proves the finite set form of M: for each finite set $S$ of nonzero elements of $F$ there is one state of $F$ in which $S$ is a set of monomials, totally ordered by divisibility in its ring. Then `T2Transfer.hasPropertyM_of_forall_finset` (Proposition 10.8.6, part 4, which is Volume 9, Lemma 5.9.3) turns the finite set form into M. That lemma does the work of Step 5 (a), (b), (f) and (g): it puts $D_0$ and the generators of $A_0$ into the finite set, and it shows that the state for the larger set is later than $(A_0, D_0)$. So the Lean proof and the text do the same work, but Lean does this part once for all valued fields, before the proof of Theorem 10.8.1 starts. The map from the steps of the text to the Lean proof is the following.

1. Step 0. Only the transcendence of $t$ enters, through `TaylorBound`: it gives that $t'$ is transcendental over $E$ and that $E(t') = E(t)$. The other claims of Step 0 are not in Lean.
2. The finite set form. `T2Transfer.hasPropertyM_of_forall_finset` reduces M($F$) to a finite set $S$ of nonzero elements of $F$. The proof writes each $s \in S$ as $a_s(t)/b_s(t)$ (`IntermediateField.mem_adjoin_simple_iff`), and it puts into $Z$ the polynomials $a_s$, $b_s$ and the products $a_sb_{s'}$. This is Step 5 (c) for $\Sigma = S$, without the polynomials for the generators of $A_0$ and for $D_0$.
3. Step 1 and Step 5 (d). `TaylorBound` for $Z$ gives $c = c_{\rho_0 + 1}$, $\mu = c_{\rho_0 + 1} - c_{\rho_0}$ and $t'$. `HasPropertyM.exists_isState` gives a state of $E$, and M($E$) for this state and the set $\Sigma_E$ (`T9Steps.taylorCoeffs`) gives the state $(R_E, D_E)$.
4. Step 2 and Step 5 (d). `PolynomialStateExists` for $t'$ and $(R_E, D_E)$ gives the state $(R', D')$ of $F$, with $R_E$ mapped into $R'$, $t' \in R'$ and $D_E$ mapped into $D'$.
5. Step 3. `T9Steps.div_mem_of_taylor` and `T9Steps.inv_div_mem_of_taylor` show that $g(t)/g(c)$ is a unit of $R'$ for each $g \in Z$ (`T9Steps.IsUnitFactor`).
6. Step 4 and Step 5 (e) and (h). `T9Steps.isMonomial_and_isTotallyOrdered` shows that each $s \in S$ is a monomial of $(R', D')$ and that $S$ is totally ordered by divisibility in $R'$ (Proposition 10.8.10).
7. Step 5 (a), (b), (f) and (g). These are inside `T2Transfer.hasPropertyM_of_forall_finset`, and Step 5 (b) is `IsState.ne_zero` (Proposition 10.8.6).

The proof does not use `IsFunctionField k F`, `ringKrullDim W = 1` or $k \subseteq W$. The final theorem `propertyMPseudoLimitStep_holds` applies `propertyMPseudoLimitStep_of_hypotheses` to `taylorBound_holds` and `polynomialStateExists_holds`, so it has no hypothesis.

**Remark 10.8.12 (how the Lean proof differs from Section 10.6).** We list the differences in the order of the text.

1. Step 0. The proof of Theorem 10.8.1 does not prove that $E(t)|E$ is immediate or the claim on $E^h$, because Theorem 10.8.1 does not contain them. Propositions 10.8.13 and 10.8.14 prove them as separate theorems (PR #730). The transcendence of $t$ is used, and it comes from the module `TranscendentalDistance` (Proposition 10.8.4).
2. A state exists. The text applies Lemma 10.6.1 to $Z = \{1\}$. Lean takes $S = \emptyset$ in Proposition 10.8.6, part 4, and this gives the same state.
3. Step 1. Lean takes the indices $\rho = \rho_0$ and $\sigma = \rho_0 + 1$, and $\Sigma_E$ without $\mu$.
4. Step 2. The state of $F$ is $(R, D_E \cup \{t'\})$ of Proposition 10.8.7, not $(R', D_E)$. A larger set of parameters does no harm: each element of $D_E$ is still a monomial, and the ring is the same. The dimension formula of Lemma 10.5.4 is not used.
5. Step 3. The unit comes from rule (U), not from $1 + t'R' \subseteq R'^\times$ (Proposition 10.8.10).
6. Step 4 and Step 5 (h). Comparability in $R'$ comes from comparability in $R_E$, without values (Proposition 10.8.10).
7. Step 5 (a), (b), (f) and (g). The given state $(A_0, D_0)$ never enters the proof of Theorem 10.8.1. Proposition 10.8.6, part 4, treats it once for all fields. So the set $Z$ of Lean contains only the polynomials for $\Sigma$ and the products, not the polynomials for the generators of $A_0$ and for $D_0$.

Status: a comparison of two proofs. It is a result of this project.

Lean: the module documentation of `T9Assembly` and `T9Steps` lists these differences.

### The other claims: the modules T9Immediate, T9Henselization, T9Subfield and T9Tower

Theorem 10.8.1 contains only the claim M($E(t)$) for $F = E(t)$. The pull request #730 proves the other claims of Theorem 10.1.1 and parts 1 and 2 of Corollary 10.7.7, each as a separate theorem. Each pCs is indexed by $\mathbb{N}$, as in Theorem 10.8.1. The next subsection passes to any index set.

**Proposition 10.8.13 (the step is immediate).** Let $E \subseteq F$ be fields, let $W$ be a valuation ring of $F$, and let $t \in F$ be a limit of a pCs $(c_n)_{n \in \mathbb{N}}$ in $E$ of transcendental type. Then each nonzero $z \in E(t)$ has $a \in E$ with $\nu(z - a) > \nu(z)$. So $\nu(z) = \nu(a)$, and if $\nu(z) = 0$, then $z$ and $a$ have the same residue. Thus $E(t)|E$ is immediate.

Status: proved in Lean (PR #730).

Lean: in the module `T9Immediate`, namespace `Singularity.T9Immediate`: `exists_valuation_sub_lt` (the element $a$), `isImmediateWithin_adjoin` (the conclusion in the form `Singularity.IsImmediateWithin` of the module `T1AlgebraicMaximal`), `exists_valuation_eq` (no new values), `exists_valuation_sub_lt_one` (no new residues) and `valuation_aeval_sub_lt`.

This is Lemma 10.3.8, part 3, in the situation of part 1, and the claim of Theorem 10.1.1 that $E(t)|E$ is immediate. The Lean form does not ask that $F$ be a function field or that $W$ have rank one. The Lean proof differs from the text in one place. The text uses Lemma 10.3.8, part 1, to find $c \in E$ with $\nu(f(t) - f(c)) > \nu(f(t))$. Lean writes $z = p(t)/q(t)$ and takes the center $c = c_\sigma$ and the scale $\mu$ of the Taylor bound for $Z = \{p, q\}$ (Proposition 10.8.5, `T9TaylorBound.exists_isTaylorCenter`). Each term $g^{[i]}(c)\mu^it'^i$ with $i \ge 1$ has a value larger than $\nu(g(c)) = \nu(g(t))$, because $\nu(t') > 0$. So $\nu(g(t) - g(c)) > \nu(g(t))$ for $g = p, q$ (`valuation_aeval_sub_lt`). With $a = p(c)/q(c)$, the identity $(z - a)q(t)q(c) = (p(t) - p(c))q(c) - p(c)(q(t) - q(c))$ gives $\nu(z - a) > \nu(z)$. The text proves the claims on the values and on the residues one after the other. Lean proves the one condition $\nu(z - a) > \nu(z)$, and both claims follow from it.

**Proposition 10.8.14 (transcendental type over $E$ and over $E^h$).**

1. Let $E \subseteq L$ be fields, let $W$ be a valuation ring of $L$, and let $H$ be an intermediate field of $L|E$ that is algebraic over $E$, with $E$ dense in $H$: each $z \in H$ is a limit of elements of $E$. Let $t \in L$ be a limit of a pCs $(c_n)_{n \in \mathbb{N}}$ in $E$. Then $(c_n)$ is of transcendental type over $E$ if and only if it is of transcendental type over $H$.
2. Let $\Omega$ be an algebraically closed field with a valuation ring $W$, and let $K \subseteq \Omega$ be a subfield such that $\Omega|K$ is algebraic and $W \cap K$ has Krull dimension $1$. Let $E \subseteq \Omega$ be a subfield, and let $E^h$ be the henselization of $E$ in $\Omega$. Let $t \in \Omega$ be a limit of a pCs $(c_n)_{n \in \mathbb{N}}$ in $E$. Then $(c_n)$ is of transcendental type over $E$ if and only if it is of transcendental type over $E^h$.

Status: proved in Lean (PR #730).

Lean: in the module `T9Henselization`, namespace `Singularity.T9Henselization`: `isTranscendentalType_iff_of_dense` (part 1), `isTranscendentalType_henselization_iff` (part 2), with `isTranscendentalPseudoLimit_of_dense`, `isTranscendentalType_of_map` and `isAlgebraic_henselizationOver`. The density of $E$ in $H$ is `Singularity.IsValuationLimit`. In part 2, $E^h$ is `Singularity.henselizationOver W`, the fixed field of the decomposition group inside the separable closure of $E$ in $\Omega$, and the density comes from `Singularity.henselizationOver_le_valuationClosure` (module `T1HenselizationDense`, #578).

Part 2 is Lemma 10.3.11, part 3, with $K = L$ and $\Omega$ an algebraic closure of $L^h$. Then `Singularity.henselizationOver W` is the field $E^h$ of Definition 10.9.1, for the henselian field $L^h$. Part 2 is also the first claim of Corollary 10.9.7, part 2: there $K$ is the henselian field $\Omega$ of Corollary 10.9.7, and the Lean field $\Omega$ is its algebraic closure $\bar\Omega$. As in the text, the rank enters only through the density. The Lean proof is shorter than the text, and it does not use parts 1 and 2 of Lemma 10.3.11. Let $g \in H[X]$ be nonzero. The element $t$ is transcendental over $E$ (Proposition 10.8.4), and $H$ is algebraic over $E$, so $g(t) \ne 0$. By density, Lean takes $g' \in E[X]$ with coefficients so near to those of $g$ that $\nu(g(x) - g'(x)) > \nu(g(t))$ for $x = t$ and for each $x = c_n$. Then $\nu(g'(t)) = \nu(g(t))$, and Lemma 10.3.7, part 3, over $E$ (`T9Kaplansky.exists_valuation_eval_eq_aeval`) gives $\nu(g'(c_n)) = \nu(g(t))$ for large $n$. So $\nu(g(c_n)) = \nu(g(t))$ for large $n$.

**Proposition 10.8.15 (the step for a subfield).** Let $k \subseteq E \subseteq F$ be fields, let $W$ be a valuation ring of $F$, and let $t \in F$ be a limit of a pCs $(c_n)_{n \in \mathbb{N}}$ in $E$ of transcendental type. If $E$ has the property M for $W \cap E$, then $E(t)$ has the property M for $W \cap E(t)$. If $F = E(t)$, then $F$ has the property M for $W$.

Status: proved in Lean (PR #730).

Lean: `Singularity.T9Subfield.hasPropertyM_adjoin` in the module `T9Subfield`, with `T9Subfield.isPseudoLimit_comap` and `T9Subfield.adjoin_eq_top`. The case $F = E(t)$ is `Singularity.T9Assembly.hasPropertyM_of_isPseudoLimit` in the module `T9Assembly`.

This is the claim M($E(t)$) of Theorem 10.1.1 for a subfield $E(t) \subseteq F$ (Remark 10.8.2, item 4). The Lean form does not ask that $F$ be a function field, that $W$ have rank one, or that $W$ contain $k$. The case $F = E(t)$ is Theorem 10.8.1 without these three hypotheses, and Remark 10.8.2 shows that the proof of Theorem 10.8.11 does not use them. The subfield form follows from the case $F = E(t)$ applied to the field $E(t)$ with the valuation ring $W \cap E(t)$. The pCs $(c_n)$, its limit $t$ and its transcendental type do not change when $W$ is replaced by $W \cap E(t)$ (`T9Subfield.isPseudoLimit_comap`), because the values of elements of $E(t)$ are the same for both rings. So Lean does not need Lemma 10.2.2 for this step.

**Proposition 10.8.16 (towers of transcendental type).** Let $k \subseteq E \subseteq K$ be fields, and let $V$ be a valuation ring of $K$ such that $E$ has the property M for $V \cap E$. Let $t_1 \in K$ be a limit of a pCs indexed by $\mathbb{N}$ in $E$ of transcendental type, and let $t_2 \in K$ be a limit of a pCs indexed by $\mathbb{N}$ in $E(t_1)$ of transcendental type.

1. $E(t_1)$ and $E(t_1, t_2)$ have the property M for the restrictions of $V$, $E(t_1, t_2)|E$ is immediate in the sense of Proposition 10.8.13, and $t_1, t_2$ are algebraically independent over $E$.
2. Let in addition $K$ be a function field over $k$, let $\Omega$ be an algebraically closed field that is algebraic over $K$, with a valuation ring $W$ such that $V = W \cap K$ has Krull dimension $1$, and let $K$ lie in the henselization of $E(t_1, t_2)$ in $\Omega$. Then $K$ has the property M for $V$, and $V$ has local uniformization.

Status: proved in Lean (PR #730).

Lean: in the module `T9Tower`, namespace `Singularity.T9Tower`: `tower` (part 1) and `tower_le_henselization` (part 2), with `hasPropertyM_adjoin_insert`, `isImmediateWithin_adjoin_insert`, `algebraicIndependent_pair` and `hasPropertyM_of_le_henselization`. A tower of immediate extensions is immediate by `Singularity.IsImmediateWithin.trans`. Local uniformization is `Singularity.HasLocalUniformization`.

Part 1 is Corollary 10.7.7, part 1. The Lean form does not ask that $K$ be a function field or that $V$ have rank one. The field $E(t_1, t_2)$ is generated over $E$ by $t_1$ and $t_2$, so their algebraic independence says that $E(t_1, t_2)|E$ is purely transcendental of transcendence degree $2$. Part 2 is Corollary 10.7.7, part 2, where the field $K$ of Proposition 10.8.16 is the field $F'$ of the corollary, and $E(t_1, t_2)$ is the field $K$ of the corollary. The proof of part 1 is the proof of the text: Proposition 10.8.15 twice, Proposition 10.8.13 twice, and the transcendence of $t_1$ and $t_2$ (Proposition 10.8.4). The proof of part 2 differs from the text. The text uses Lemma 3.45.8 for $E(t_1, t_2)$ and $K$. Lean shows that $K|E(t_1, t_2)$ is finite and separable and that $E(t_1, t_2)$ is dense in $K$ (`T2Assembly.finite_separable_dense_of_le_henselization`). Then the transfer of Volume 9, Theorem 5.10.3 (`T2Transfer.hasPropertyM_of_denseSubfield`) gives M($K$), and Lemma 3.45.6 (`Singularity.hasLocalUniformization_of_hasPropertyM`) gives local uniformization. Proposition 10.8.25 gives Corollary 10.7.7 for each index set, with part 3.

### The passage from an index set $\Lambda$ to $\mathbb{N}$: the module T9Family

The Lean forms above are for a pCs indexed by $\mathbb{N}$. Theorem 10.1.1 and Corollary 10.7.7 are for a pCs indexed by a totally ordered set $\Lambda$ with no largest element. The pull request #770 proves them for each such $\Lambda$, with all their claims and with part 3 of Corollary 10.7.7. The proofs pass to a cofinal subsequence indexed by $\mathbb{N}$, as on paper (Remark 10.1.2), and then use the forms for $\mathbb{N}$. In this subsection $E \subseteq F$ are fields, $W$ is a valuation ring of $F$, and $\Lambda$ is a totally ordered set with no largest element. All Lean names are in the module `T9Family`, and the names that start with `T9Family.` are in the namespace `Singularity.T9Family`.

The module has three definitions. `Singularity.IsPseudoCauchyFamily W c` is Definition 10.3.3, part 1, for a family $c$ indexed by a type $\Lambda$ with a linear order. `Singularity.IsPseudoLimitFamily W c t` asks $\nu(t - c_\rho) = \nu(c_\sigma - c_\rho)$ for all $\rho < \sigma$, as in Remark 10.8.2, item 6. `Singularity.IsTranscendentalTypeFamily W c` is Definition 10.3.5: for each $f \in E[X]$ there is $\rho_0$ with $\nu(f(c_\rho)) = \nu(f(c_{\rho_0}))$ for all $\rho \ge \rho_0$, with the values taken in $F$. The condition that $\Lambda$ has no largest element is the class `NoMaxOrder Λ`, and each lemma asks it only if its proof uses it. For $\Lambda = \mathbb{N}$ the three notions are `IsPseudoCauchySeq`, `IsPseudoLimit` and `IsTranscendentalType` by definition (`T9Family.isPseudoCauchyFamily_nat_iff`, `T9Family.isPseudoLimitFamily_nat_iff` and `T9Family.isTranscendentalTypeFamily_nat_iff`).

**Proposition 10.8.17 (the distances to a limit increase).** Let $(c_\rho)_{\rho \in \Lambda}$ be a pCs in $E$ with the limit $t \in F$. Then $\rho \mapsto \nu(t - c_\rho)$ is strictly increasing. So $\nu(t - c_\sigma) > \nu(t - c_\rho)$ implies $\sigma > \rho$.

Status: proved in Lean (PR #770).

Lean: `T9Family.strictAnti_valuation_sub`. The Lean conclusion is `StrictAnti`, because Lean writes the valuation multiplicatively.

*Proof.* Let $\rho < \sigma$, and take $\tau > \sigma$ in $\Lambda$. The limit and the definition of a pCs give $\nu(t - c_\rho) = \nu(c_\sigma - c_\rho) < \nu(c_\tau - c_\sigma) = \nu(t - c_\sigma)$. For the second claim, $\sigma \le \rho$ would give $\nu(t - c_\sigma) \le \nu(t - c_\rho)$, because $\Lambda$ is totally ordered. $\square$

This is Lemma 10.3.4, part 2, for the values $\gamma_\rho = \nu(t - c_\rho)$ at a limit.

**Proposition 10.8.18 (a cofinal sequence of indices).** Let $\nu$ have rank one, let $\Lambda$ be nonempty, and let $(c_\rho)_{\rho \in \Lambda}$ be a pCs in $E$ with the limit $t \in F$. Then there is a strictly increasing map $e : \mathbb{N} \to \Lambda$ that is cofinal: for each $\rho \in \Lambda$ there is $n$ with $e(n) > \rho$.

Status: proved in Lean (PR #770).

Lean: `T9Family.exists_cofinal_nat`, with `T9Family.exists_strictAnti_coinitial`. Rank one is the hypothesis `MulArchimedean V.ValueGroup`, that is, the value group is archimedean. The order embedding of an archimedean value group into the real numbers is `Singularity.exists_strictMono_nnreal`.

*Proof.* The value group is archimedean, so by Hölder's theorem we may take the values in $\mathbb{R}$ (Section 10.2, after Definition 10.2.1). Let $S = \{\nu(t - c_\rho) : \rho \in \Lambda\}$. It is a nonempty set of real numbers. It has no largest element by Proposition 10.8.17, because $\Lambda$ has no largest element. Let $s \in \mathbb{R} \cup \{\infty\}$ be its supremum. Choose $s_0 \in S$. For $n \ge 0$ we have $s_n < s$, so we can choose $s_{n+1} \in S$ with $s_{n+1} > s_n$ and $s_{n+1} > s - 1/(n+1)$, or with $s_{n+1} > s_n$ and $s_{n+1} > n$ if $s = \infty$. Then $(s_n)$ is strictly increasing with the limit $s$. Choose $e(n) \in \Lambda$ with $\nu(t - c_{e(n)}) = s_n$. By Proposition 10.8.17, $e$ is strictly increasing. Let $\rho \in \Lambda$. Then $\nu(t - c_\rho) < s$, because $S$ has no largest element. So $s_n > \nu(t - c_\rho)$ for some $n$, and $e(n) > \rho$ by Proposition 10.8.17. $\square$

This is the last sentence of Lemma 10.3.8, part 2, for a pCs with a limit. The Lean proof is the same proof in the multiplicative form. It embeds the value group into the nonnegative real numbers and takes indices whose values tend to the infimum of the values $v(t - c_\rho)$.

**Proposition 10.8.19 (the subsequence).** Let $(c_\rho)_{\rho \in \Lambda}$ be a pCs in $E$ with the limit $t \in F$, and let $e : \mathbb{N} \to \Lambda$ be strictly increasing. Then $(c_{e(n)})_{n \in \mathbb{N}}$ is a pCs with the limit $t$.

Status: proved in Lean (PR #770).

Lean: `T9Family.isPseudoCauchySeq_comp` and `T9Family.isPseudoLimit_comp`.

*Proof.* For $m < n$ we have $e(m) < e(n)$. So each defining condition for the indices $e(n)$ is a defining condition for the indices in $\Lambda$. $\square$

This is Lemma 10.3.4, part 4, for the set $e(\mathbb{N})$. Part 4 asks that the subset be cofinal only to get a subset with no largest element, and $\mathbb{N}$ has no largest element.

**Proposition 10.8.20 (the ball claim).** Let $(c_n)_{n \in \mathbb{N}}$ be a pCs in $E$ of transcendental type with the limit $t \in F$, and let $f \in E[X]$. Then there is $N$ such that each $a \in E$ with $\nu(t - a) \ge \nu(t - c_N)$ has $\nu(f(a)) = \nu(f(t))$.

Status: proved in Lean (PR #770).

Lean: `T9Family.exists_valuation_eval_eq_of_le`, with `T9Kaplansky.exists_valuation_aeval_hasseDeriv_mul_lt` (Lemma 10.3.7, parts 3 and 4) and `T9Kaplansky.aeval_eq_sum_hasseDeriv` (the Taylor formula, Lemma 10.3.2, part 3).

*Proof.* If $f = 0$, take $N = 0$. Let $f \ne 0$. Then $f(t) \ne 0$, because $t$ is transcendental over $E$ (Proposition 10.8.4). Lemma 10.3.7, parts 3 and 4, give $N$ with $\nu(f^{[i]}(t)) + i\nu(t - c_N) > \nu(f(t))$ for each $i \ge 1$. Let $a \in E$ with $\nu(t - a) \ge \nu(t - c_N)$. The Taylor formula at $t$ gives
$$f(a) - f(t) = \sum_{i \ge 1}f^{[i]}(t)\,(a - t)^i.$$
The term of index $i$ has the value $\nu(f^{[i]}(t)) + i\nu(a - t) \ge \nu(f^{[i]}(t)) + i\nu(t - c_N) > \nu(f(t))$. So $\nu(f(a) - f(t)) > \nu(f(t))$, and $\nu(f(a)) = \nu(f(t))$. $\square$

This is the second claim of Lemma 10.3.8, part 1, for a pCs indexed by $\mathbb{N}$, with the conclusion $\nu(f(a)) = \nu(f(t))$. The proof is the proof of the text.

**Proposition 10.8.21 (the family and the subsequence have the same type).** Let $(c_\rho)_{\rho \in \Lambda}$ be a pCs in $E$ with the limit $t \in F$, and let $e : \mathbb{N} \to \Lambda$ be strictly increasing.

1. If $e$ is cofinal and $(c_\rho)$ is of transcendental type, then $(c_{e(n)})$ is of transcendental type.
2. If $(c_{e(n)})$ is of transcendental type, then $(c_\rho)$ is of transcendental type.
3. Let $\nu$ have rank one, and let $(c_\rho)$ be of transcendental type. Then $\Lambda$ is nonempty, and there is a strictly increasing cofinal $e : \mathbb{N} \to \Lambda$ such that $(c_{e(n)})$ is a pCs in $E$ of transcendental type with the limit $t$.

Status: proved in Lean (PR #770).

Lean: `T9Family.isTranscendentalType_comp` (part 1), `T9Family.isTranscendentalTypeFamily_of_comp` (part 2), `T9Family.isTranscendentalTypeFamily_iff_comp` (parts 1 and 2 together), `T9Family.nonempty_of_isTranscendentalTypeFamily` and `T9Family.exists_isTranscendentalPseudoLimit` (part 3). The conclusion of part 3 is the structure `IsTranscendentalPseudoLimit` of Remark 10.8.2, item 7.

*Proof.* (1) Let $f \in E[X]$, and let $\nu(f(c_\rho)) = \nu(f(c_{\rho_0}))$ for all $\rho \ge \rho_0$. Take $n_0$ with $e(n_0) > \rho_0$. For $n \ge n_0$ we have $e(n) \ge e(n_0) > \rho_0$. So $\nu(f(c_{e(n)})) = \nu(f(c_{\rho_0}))$ for all $n \ge n_0$.

(2) By Proposition 10.8.19, $(c_{e(n)})$ is a pCs with the limit $t$, and it is of transcendental type. Let $f \in E[X]$, and take $N$ for $(c_{e(n)})$ and $f$ as in Proposition 10.8.20. Let $\rho \ge e(N)$. Then $\nu(t - c_\rho) \ge \nu(t - c_{e(N)})$ by Proposition 10.8.17, so $\nu(f(c_\rho)) = \nu(f(t))$. So the value $\nu(f(c_\rho))$ is constant for $\rho \ge e(N)$.

(3) The definition of the transcendental type for $f = 0$ gives an index, so $\Lambda$ is nonempty. Proposition 10.8.18 gives a strictly increasing cofinal $e$. Proposition 10.8.19 and part 1 give the claim. $\square$

Part 3 is the passage of Remark 10.1.2. Part 2 does not use that $e$ is cofinal. On paper, part 2 follows from Lemma 10.3.8, part 1, for $(c_{e(n)})$ and Lemma 10.3.8, part 2, for $(c_\rho)$, through the approximation type. Lean does not use the approximation type. It uses only the ball claim of Proposition 10.8.20.

**Proposition 10.8.22 (a limit in the field).** Let $(c_\rho)_{\rho \in \Lambda}$ be a pCs in $E$ with a limit $b \in E$. Then $(c_\rho)$ is of algebraic type.

Status: proved in Lean (PR #770).

Lean: `T9Family.not_isTranscendentalTypeFamily_of_mem`.

*Proof.* Put $f = X - b \in E[X]$. Then $\nu(f(c_\rho)) = \nu(b - c_\rho)$, and this value is strictly increasing in $\rho$ by Proposition 10.8.17 for the limit $b$. Let $\rho_0 \in \Lambda$, and take $\rho_1 > \rho_0$. Then $\nu(f(c_{\rho_1})) \ne \nu(f(c_{\rho_0}))$. So the value of $f$ is not eventually constant. $\square$

This is the remark after Definition 10.3.5, and the claim of Lemma 10.3.8, part 1, that no $b \in E$ is a limit of a pCs of transcendental type.

**Theorem 10.8.23 (Theorem 10.1.1 for each index set).** Let $k \subseteq E \subseteq F$ be fields, let $W$ be a valuation ring of $F$ of Krull dimension $1$, and let $t \in F$ be a limit of a pCs $(c_\rho)_{\rho \in \Lambda}$ in $E$ of transcendental type.

1. $t$ is transcendental over $E$, and $E(t)|E$ is immediate in the sense of Proposition 10.8.13.
2. If $E$ has the property M for $W \cap E$, then $E(t)$ has the property M for $W \cap E(t)$.
3. Let in addition $F$ be finitely generated over $k$, let $k \subseteq W$, and let $F = E(t)$. If $E$ has the property M for $W \cap E$, then $F$ has the property M for $W$.

Status: proved in Lean (PR #770).

Lean: part 3 is the statement `Singularity.PropertyMPseudoLimitStepFamily`, and its proof is `T9Family.propertyMPseudoLimitStepFamily_holds : PropertyMPseudoLimitStepFamily`. The statement is Theorem 10.8.1 with a family `c : Λ → E` for each type `Λ` with `[LinearOrder Λ] [NoMaxOrder Λ]`, and with `IsPseudoCauchyFamily`, `IsPseudoLimitFamily` and `IsTranscendentalTypeFamily` in place of `IsPseudoCauchySeq`, `IsPseudoLimit` and `IsTranscendentalType`. It is a definition of type `Prop`, not an axiom. Part 1 is `T9Family.transcendental` and `T9Family.isImmediateWithin_adjoin`, and part 2 is `T9Family.hasPropertyM_adjoin`. The conjunction of parts 1 and 2 is `T9Family.stepOfTranscendentalType`.

*Proof.* A valuation ring of Krull dimension $1$ has an archimedean value group (`T5Bridge.mulArchimedean_valueGroup`). Proposition 10.8.21, part 3, gives a strictly increasing cofinal $e : \mathbb{N} \to \Lambda$ such that $(c_{e(n)})$ is a pCs in $E$ of transcendental type with the limit $t$. The forms for $\mathbb{N}$ apply to it. Part 1 is Propositions 10.8.4 and 10.8.13, part 2 is Proposition 10.8.15, and part 3 is Theorem 10.8.1, proved in Theorem 10.8.11. $\square$

Theorem 10.8.23 and Proposition 10.8.24 give all the claims of Theorem 10.1.1 for each index set $\Lambda$. So the step of Remark 10.8.2, item 5, is now in Lean. The forms for each index set ask that $W$ have rank one, and the forms for $\mathbb{N}$ in Propositions 10.8.13 and 10.8.15 do not. The rank enters only through the passage to $\mathbb{N}$ in Proposition 10.8.18. On paper the proof of M needs no rank one and no passage to $\mathbb{N}$ (Remark 10.6.3). As in Theorem 10.8.1, the Lean proof of part 3 does not use that $F$ is finitely generated or that $k \subseteq W$.

**Proposition 10.8.24 (the claim on $E^h$ for each index set).** Let $\Omega$ be an algebraically closed field with a valuation ring $W$, and let $K \subseteq \Omega$ be a subfield such that $\Omega|K$ is algebraic and $W \cap K$ has Krull dimension $1$. Let $E \subseteq \Omega$ be a subfield, and let $E^h$ be the henselization of $E$ in $\Omega$. Let $t \in \Omega$ be a limit of a pCs $(c_\rho)_{\rho \in \Lambda}$ in $E$. Then $(c_\rho)$ is of transcendental type over $E$ if and only if it is of transcendental type over $E^h$.

Status: proved in Lean (PR #770).

Lean: `T9Family.isTranscendentalTypeFamily_henselization_iff`, with `T9Family.mulArchimedean_of_comap` and `T9Family.mulArchimedean_of_pow_lt` for the value group of $\Omega$. As in Proposition 10.8.14, part 2, $E^h$ is `Singularity.henselizationOver W`.

*Proof.* First, the value group of $\Omega$ is archimedean. The value group $\nu(K^\times)$ is archimedean, because $W \cap K$ has Krull dimension $1$. The field $\Omega$ is algebraic over $K$, so its value group lies in the divisible hull of $\nu(K^\times)$ (Volume 3, Corollary 2.1.3, as in Section 10.9). Let $\gamma, \delta > 0$ be values of $\Omega$. Take $n, m \ge 1$ with $n\gamma, m\delta \in \nu(K^\times)$. Then $Nn\gamma > m\delta \ge \delta$ for some $N$. So the value group of $\Omega$ is archimedean.

Let $(c_\rho)$ be of transcendental type over $E$. Proposition 10.8.21, part 3, over $E$ inside $\Omega$, gives a strictly increasing cofinal $e$ such that $(c_{e(n)})$ is a pCs in $E$ of transcendental type with the limit $t$. By Proposition 10.8.14, part 2, $(c_{e(n)})$ is of transcendental type over $E^h$. The family $(c_\rho)$ is a pCs in $E^h$ with the limit $t$. So Proposition 10.8.21, part 2, over the base $E^h$, shows that $(c_\rho)$ is of transcendental type over $E^h$. Conversely, $E[X] \subseteq E^h[X]$, and a polynomial of $E[X]$ has the same values at the $c_\rho$ in both readings. So the transcendental type over $E^h$ gives the transcendental type over $E$. $\square$

This is Lemma 10.3.11, part 3, and the claim on $E^h$ of Theorem 10.1.1, for each index set, in the Lean form of Proposition 10.8.14, part 2. For Theorem 10.1.1 take $K = F$ and an algebraic closure of $F^h$ as $\Omega$. The Lean proof of the archimedean property is different: it shows that for each $x$ with $\nu(x) > 0$ and each $y \ne 0$ some $n$ has $n\nu(x) > \nu(y)$ (`T9Family.mulArchimedean_of_pow_lt`), from the Krull dimension of $W \cap K$.

**Proposition 10.8.25 (Corollary 10.7.7 for each index set).** Let $k \subseteq E \subseteq K$ be fields, and let $V$ be a valuation ring of $K$ of Krull dimension $1$ such that $E$ has the property M for $V \cap E$. Let $\Lambda_1$ and $\Lambda_2$ be totally ordered sets with no largest element. Let $t_1 \in K$ be a limit of a pCs $(c_\rho)_{\rho \in \Lambda_1}$ in $E$ of transcendental type, and let $t_2 \in K$ be a limit of a pCs indexed by $\Lambda_2$ in $E(t_1)$ of transcendental type.

1. The conclusions of Proposition 10.8.16, part 1, hold.
2. Under the additional hypotheses of Proposition 10.8.16, part 2, $K$ has the property M for $V$, and $V$ has local uniformization.
3. Let $\Omega$ and $W$ be as in Proposition 10.8.24, with a subfield $K'$ in place of $K$, let $E_1 \subseteq \Omega$ be a subfield, and let $t_2 \in \Omega$ be a limit of a pCs indexed by $\Lambda_2$ in $E_1$. Then this pCs is of transcendental type over $E_1$ if and only if it is of transcendental type over $E_1^h$. In addition, $t_1$ is a limit of a pCs in $E$ of transcendental type, namely $(c_\rho)$, but no pCs in $E(t_1)$ of transcendental type, indexed by any totally ordered set with no largest element, has the limit $t_1$.

Status: proved in Lean (PR #770).

Lean: `T9Family.tower` (part 1), `T9Family.tower_le_henselization` (part 2), `T9Family.tower_hypothesis_henselization_iff` (the first claim of part 3) and `T9Family.tower_hypothesis_not_of_base` (the second claim of part 3), with `T9Family.not_isTranscendentalTypeFamily_of_mem`. In Lean $E(t_1)$ is `IntermediateField.adjoin k (insert t₁ E)`, as in Proposition 10.8.16.

*Proof.* (1) and (2). The value group of $V$ is archimedean, because $V$ has Krull dimension $1$. Proposition 10.8.21, part 3, applied twice, gives pCs indexed by $\mathbb{N}$ of transcendental type, in $E$ with the limit $t_1$ and in $E(t_1)$ with the limit $t_2$. Proposition 10.8.16 applies to them.

(3) The first claim is Proposition 10.8.24 for the base $E_1$. For the second claim, $(c_\rho)$ is a pCs in $E$ of transcendental type with the limit $t_1$ by hypothesis. Let $(d_\sigma)$ be a pCs in $E(t_1)$ with the limit $t_1$. Since $t_1 \in E(t_1)$, Proposition 10.8.22 for the base $E(t_1)$ and $b = t_1$ shows that $(d_\sigma)$ is of algebraic type. $\square$

Part 3 is Corollary 10.7.7, part 3. Its first claim for $E_1 = E(t_1)$ says that the hypothesis on $t_2$ can be checked over $E(t_1)^h$. Its second claim says that for $t_2 = t_1$ the same condition over $E$ holds and the hypothesis on $t_2$ fails. This is the proof of the text. Unlike Proposition 10.8.16, part 1, the Lean form of part 1 asks rank one, because of the passage to $\mathbb{N}$.

What PR #770 does not prove. The example of Test 2 (Proposition 10.7.4) is not in Lean. It is a stronger example for part 3 of Corollary 10.7.7, with $t_1$ and $t_2$ algebraically independent, and the proof of part 3 does not need it. The claim on $E^h$ is stated in Lean inside an algebraically closed field $\Omega$ that is algebraic over a field of rank one, as in Proposition 10.8.14, part 2. Lemma 10.3.8, part 2, is in Lean only in the form of Proposition 10.8.18, for a pCs with a limit in rank one. The construction of a pCs from a transcendental approximation type and the cofinal well ordered subset in any rank are not in Lean. The claims of Lemma 10.3.8, part 1, on the approximation type, parts 1 and 2 of Lemma 10.3.11, Lemma 10.3.9 and Remark 10.3.10 are not in Lean either.

| Statement | Lean name |
|---|---|
| Definitions 10.3.3 and 10.3.5 for each $\Lambda$ | `IsPseudoCauchyFamily`, `IsPseudoLimitFamily`, `IsTranscendentalTypeFamily` |
| Proposition 10.8.17 | `T9Family.strictAnti_valuation_sub` |
| Proposition 10.8.18 | `T9Family.exists_cofinal_nat`, `T9Family.exists_strictAnti_coinitial` |
| Proposition 10.8.19 | `T9Family.isPseudoCauchySeq_comp`, `T9Family.isPseudoLimit_comp` |
| Proposition 10.8.20 | `T9Family.exists_valuation_eval_eq_of_le` |
| Proposition 10.8.21 | `T9Family.isTranscendentalType_comp`, `T9Family.isTranscendentalTypeFamily_of_comp`, `T9Family.isTranscendentalTypeFamily_iff_comp`, `T9Family.exists_isTranscendentalPseudoLimit` |
| Proposition 10.8.22 | `T9Family.not_isTranscendentalTypeFamily_of_mem` |
| Theorem 10.8.23 | `PropertyMPseudoLimitStepFamily`, `T9Family.propertyMPseudoLimitStepFamily_holds`, `T9Family.stepOfTranscendentalType` |
| Proposition 10.8.24 | `T9Family.isTranscendentalTypeFamily_henselization_iff` |
| Proposition 10.8.25 | `T9Family.tower`, `T9Family.tower_le_henselization`, `T9Family.tower_hypothesis_henselization_iff`, `T9Family.tower_hypothesis_not_of_base` |

### The axioms

The pull request #717 reports that `#print axioms Singularity.T9Assembly.propertyMPseudoLimitStep_holds` gives only `propext`, `Classical.choice` and `Quot.sound`. The pull requests #694, #700 and #729 report the same for their main theorems. The pull request #730 reports the same for the 25 theorems of `T9Immediate`, `T9Henselization`, `T9Subfield` and `T9Tower`, and for `T9Assembly.hasPropertyM_of_isPseudoLimit`. These are the standard axioms of Lean and Mathlib. There is no `sorry` and no new axiom. The pull request #770 reports the same for `T9Family.propertyMPseudoLimitStepFamily_holds`, `T9Family.stepOfTranscendentalType`, `T9Family.isTranscendentalTypeFamily_henselization_iff`, `T9Family.tower`, `T9Family.tower_le_henselization`, `T9Family.tower_hypothesis_henselization_iff` and `T9Family.tower_hypothesis_not_of_base`. The named propositions `TaylorBound` and `PolynomialStateExists` of Theorem 10.8.11 are definitions of type `Prop`, not axioms, and `taylorBound_holds` and `polynomialStateExists_holds` prove them.

### The table

| Handbook result | Lean name | Module | Status |
|---|---|---|---|
| Theorem 10.1.1, M part, for $F = E(t)$ and $\Lambda = \mathbb{N}$ (Theorem 10.8.1) | `PropertyMPseudoLimitStep` | `PropertyM` (#433) | stated in Lean (PR #433); proved in Lean (PR #717) |
| Proof of Theorem 10.1.1 (Theorem 10.8.11) | `T9Assembly.propertyMPseudoLimitStep_holds`, `propertyMPseudoLimitStep_of_hypotheses`, `taylorBound_holds`, `polynomialStateExists_holds` | `T9Assembly` (#717) | proved in Lean (PR #717) |
| Theorem 10.1.1, M part, for $F = E(t)$ and $\Lambda = \mathbb{N}$, with no function field or rank one (Proposition 10.8.15) | `T9Assembly.hasPropertyM_of_isPseudoLimit`, `T9Assembly.hasPropertyM_of_hypotheses` | `T9Assembly` (#730) | proved in Lean (PR #730) |
| Theorem 10.1.1, M part, for a subfield $E(t) \subseteq F$ and $\Lambda = \mathbb{N}$ (Proposition 10.8.15) | `T9Subfield.hasPropertyM_adjoin` | `T9Subfield` (#730) | proved in Lean (PR #730) |
| Theorem 10.1.1, M part, for $F = E(t)$ and each $\Lambda$ (Theorem 10.8.23, part 3) | `PropertyMPseudoLimitStepFamily`, `T9Family.propertyMPseudoLimitStepFamily_holds` | `T9Family` (#770) | stated and proved in Lean (PR #770) |
| Theorem 10.1.1, M part, $t$ transcendental and $E(t)\vert E$ immediate, for a subfield $E(t) \subseteq F$ and each $\Lambda$ (Theorem 10.8.23, parts 1 and 2) | `T9Family.hasPropertyM_adjoin`, `T9Family.transcendental`, `T9Family.isImmediateWithin_adjoin`, `T9Family.stepOfTranscendentalType` | `T9Family` (#770) | proved in Lean (PR #770) |
| Theorem 10.1.1, $t$ transcendental | `IsTranscendentalPseudoLimit.transcendental` | `TranscendentalDistance` (#517) | proved in Lean (PR #517) |
| Theorem 10.1.1, $E(t)\vert E$ immediate, for $\Lambda = \mathbb{N}$; Lemma 10.3.8, part 3, in the situation of part 1 (Proposition 10.8.13) | `T9Immediate.isImmediateWithin_adjoin`, `T9Immediate.exists_valuation_eq`, `T9Immediate.exists_valuation_sub_lt_one` | `T9Immediate` (#730) | proved in Lean (PR #730) |
| Theorem 10.1.1, the claim on $E^h$, for $\Lambda = \mathbb{N}$; Lemma 10.3.11, part 3; Corollary 10.9.7, part 2, first claim (Proposition 10.8.14) | `T9Henselization.isTranscendentalType_henselization_iff`, `T9Henselization.isTranscendentalType_iff_of_dense` | `T9Henselization` (#730) | proved in Lean (PR #730) |
| Theorem 10.1.1, the claim on $E^h$, and Lemma 10.3.11, part 3, for each $\Lambda$ (Proposition 10.8.24) | `T9Family.isTranscendentalTypeFamily_henselization_iff` | `T9Family` (#770) | proved in Lean (PR #770) |
| Definition 10.2.1, Lemma 10.2.2 | none | none | not in Lean, not needed |
| Definitions 10.2.3 and 10.2.5 (Remark 10.8.3) | `IsState`, `IsMonomial`, `IsLaterState`, `DividesIn`, `IsTotallyOrderedByDivisibility`, `HasPropertyM` | `PropertyM` (#433) | definitions in Lean |
| Lemma 10.2.4, parts 1, 2 for $a = 1$, 6 (Proposition 10.8.6) | `IsState.isUnit_of_valuation_eq_one`, `IsState.inv_mem`, `IsState.mem_of_dividesIn`, `IsState.mem` | `PropertyMLocalUniformization` (#683) | proved in Lean (PR #683) |
| Second remark after Definition 10.2.3, Step 5 (b) | `IsState.ne_zero` | `T2Transfer` (#602) | proved in Lean (PR #602) |
| Step 5 (a), (f), (g); Volume 9, Lemma 5.9.3 (Proposition 10.8.6, part 4) | `T2Transfer.hasPropertyM_of_forall_finset` | `T2Transfer` (#602) | proved in Lean (PR #602) |
| Lemma 10.2.4, parts 1 to 4 in general form (Proposition 10.8.9) | `T9Rules.isState_dividesIn_of_valuation_le`, `T9Rules.inv_mem_of_mem_of_valuation_eq_one`, `T9Rules.inv_mem_map`, `IsMonomial.mul`, `IsMonomial.map` | `T9Rules` (#717) | proved in Lean (PR #717) |
| Lemma 10.2.4, part 5 | none | none | not in Lean, not needed |
| Lemma 10.3.2, part 3 (Proposition 10.8.4) | `T9Kaplansky.aeval_eq_sum_hasseDeriv` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Definitions 10.3.3 and 10.3.5, for $\Lambda = \mathbb{N}$ | `IsPseudoCauchySeq`, `IsPseudoLimit`, `IsTranscendentalType` | `PropertyM` (#433) | definitions in Lean |
| Definitions 10.3.3 and 10.3.5, for each $\Lambda$ | `IsPseudoCauchyFamily`, `IsPseudoLimitFamily`, `IsTranscendentalTypeFamily` | `T9Family` (#770) | definitions in Lean |
| Lemma 10.3.4, parts 1 and 2 | `T9Kaplansky.valuation_sub_eq`, `IsPseudoCauchySeq.strictAnti`, `IsPseudoLimit.strictAnti` | `T9Kaplansky` (#694), `PropertyM` (#433) | proved in Lean (PR #694) |
| Lemma 10.3.4, part 2 at a limit, and part 4 for a strictly increasing $e : \mathbb{N} \to \Lambda$, for each $\Lambda$ (Propositions 10.8.17 and 10.8.19) | `T9Family.strictAnti_valuation_sub`, `T9Family.isPseudoCauchySeq_comp`, `T9Family.isPseudoLimit_comp` | `T9Family` (#770) | proved in Lean (PR #770) |
| Lemma 10.3.7, part 1 (Proposition 10.8.4) | `T9Kaplansky.exists_valuation_eval_ne_zero` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemma 10.3.7, part 2 | `T9Kaplansky.exists_dominant_index` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemma 10.3.7, part 3 | `T9Kaplansky.exists_valuation_eval_eq_aeval` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemma 10.3.7, part 4 | `T9Kaplansky.exists_valuation_eval_hasseDeriv_mul_lt`, `exists_valuation_aeval_hasseDeriv_mul_lt` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemma 10.3.8, part 1, the ball claim for $\Lambda = \mathbb{N}$ (Proposition 10.8.20) and no limit in $E$ for each $\Lambda$ (Proposition 10.8.22) | `T9Family.exists_valuation_eval_eq_of_le`, `T9Family.not_isTranscendentalTypeFamily_of_mem` | `T9Family` (#770) | proved in Lean (PR #770) |
| Lemma 10.3.8, part 2, last sentence, for a pCs with a limit in rank one; the passage of Remark 10.1.2 (Propositions 10.8.18 and 10.8.21) | `T9Family.exists_cofinal_nat`, `T9Family.isTranscendentalTypeFamily_iff_comp`, `T9Family.exists_isTranscendentalPseudoLimit` | `T9Family` (#770) | proved in Lean (PR #770) |
| Lemma 10.3.8, part 1, the claims on the approximation type, part 2 for approximation types, and part 3 in the situation of part 2; Lemma 10.3.9; Remark 10.3.10; Lemma 10.3.11, parts 1 and 2 | none | none | not in Lean |
| Lemma 10.4.1 (Proposition 10.8.5) | `T9TaylorBound.exists_taylorBound`, `IsTaylorCenter` | `T9TaylorBound` (#694) | proved in Lean (PR #694) |
| Lemma 10.4.3 | none | none | not in Lean, not needed |
| Theorem 10.5.2, regularity with a part of a regular system of parameters | `isPart_polynomial_of_isRegularSystemOfParameters` | `ToricStepRegular` (#332) | proved in Lean (PR #332) |
| Theorem 10.5.2, part 3 and the full regular system of parameters of part 4 (Proposition 10.8.8) | `PolynomialRegular.isRegularSystemOfParameters_union_X` | `PolynomialRegular` (#729) | proved in Lean (PR #729), not needed |
| Lemma 10.5.4, parts 3, 4, 6 and $R_E \subseteq R'$, for $D_E \cup \{t'\}$ (Proposition 10.8.7) | `PolynomialState.exists_isState_polynomial` | `PolynomialState` (#700) | proved in Lean (PR #700) |
| Lemma 10.5.4, the dimension in part 2, and part 8 (Proposition 10.8.8) | `T9PolynomialState.exists_isState_polynomial_regular` | `T9PolynomialState` (#729) | proved in Lean (PR #729), not needed |
| Lemma 10.6.1, Step 1 and Step 2 | inside the proof of `T9Assembly.hasPropertyM_of_hypotheses` | `T9Assembly` (#717, #730) | proved in Lean (PR #717), not as a separate statement |
| Lemma 10.6.1, parts 2 and 3; Step 5 (e), (h) (Proposition 10.8.10) | `T9Steps.div_mem_of_taylor`, `T9Steps.inv_div_mem_of_taylor`, `T9Steps.isMonomial_and_isTotallyOrdered` | `T9Steps` (#717) | proved in Lean (PR #717); the equivalence with $\nu(g(t)) \le \nu(h(t))$ in part 3 is not in Lean |
| Corollary 10.7.7, parts 1 and 2, for $\Lambda = \mathbb{N}$ (Proposition 10.8.16) | `T9Tower.tower`, `T9Tower.tower_le_henselization` | `T9Tower` (#730) | proved in Lean (PR #730) |
| Corollary 10.7.7, parts 1 to 3, for each $\Lambda$ (Proposition 10.8.25) | `T9Family.tower`, `T9Family.tower_le_henselization`, `T9Family.tower_hypothesis_henselization_iff`, `T9Family.tower_hypothesis_not_of_base` | `T9Family` (#770) | proved in Lean (PR #770) |
| Section 10.7, the other statements, with Test 2 (Proposition 10.7.4) | none | none | not in Lean; Test 2 is not needed for Corollary 10.7.7, part 3 |

### What this section does not prove

- This section gives no new mathematics. It describes the Lean statements and proofs and compares them with Sections 10.2 to 10.6.
- It does not give Lean forms for each index set $\Lambda$ without rank one. The passage to $\mathbb{N}$ uses the rank (Theorem 10.8.23). The Lean form of the claim on $E^h$ lives inside an algebraically closed field that is algebraic over a field of rank one (Propositions 10.8.14 and 10.8.24).
- It does not cover the claims of Lemma 10.3.8, parts 1 and 2, on approximation types, parts 1 and 2 of Lemma 10.3.11, Lemma 10.3.9, Remark 10.3.10, or the example of Test 2 (Proposition 10.7.4). They are not in Lean. Part 3 of Corollary 10.7.7 does not need Test 2 (Proposition 10.8.25).
- It does not cover the steps of algebraic type. That case is the defect case, and it is open (Section 10.7). The chapter does not prove local uniformization in characteristic $p$ in dimension 4 or more, and the Lean work does not prove it either.

### Status

- The Lean statements, names, modules and pull requests were read from `main` of tamnd/singularity-lean after #717 (merge commit deceab0), which adds the modules `T9Rules`, `T9Steps` and `T9Assembly` and proves Theorem 10.8.1. Propositions 10.8.13 to 10.8.16 were read from the branch `t9-level6` of #730 (commit 9467e00, merged as 04c65ec), which adds the modules `T9Immediate`, `T9Henselization`, `T9Subfield` and `T9Tower` and the general form in `T9Assembly`. Propositions 10.8.17 to 10.8.25 were read from the file `Singularity/Valuation/T9Family.lean` on the branch `t9-family` of PR #770 (release 0.7.4 of singularity-lean). The earlier parts are #694 (Kaplansky's lemma and the Taylor bound) and #700 (the polynomial state for Target T4). The issue tamnd/singularity-lean#677 lists the name `T9Proof.propertyMPseudoLimitStep_holds` for the final theorem. The name on `main` is `T9Assembly.propertyMPseudoLimitStep_holds`.
- The Lean proofs were not run for this section. The list of axioms is the one that #694, #700, #717, #729, #730 and #770 report.
- Remark 10.1.2 and the introduction of the chapter now point to this section. No second reader has checked this section.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Pseudo Cauchy sequences of transcendental type and the lemma on the values of a polynomial, in the form of Proposition 10.8.4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Lemma 3.9 is the step that Theorem 10.1.1 puts into the language of the property M. Lean does not use it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Valuation rings of rank one, used in Remark 10.8.2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Regular local rings and the dimension of a polynomial ring, used in Proposition 10.8.8.
- The tracking issue of the Lean proof is tamnd/singularity-lean#677. In its proof tree, the boxes B1 to B5 are Proposition 10.8.4, C1 to C3 are Proposition 10.8.5, and D1 to D4 are Proposition 10.8.7. Proposition 10.8.8 is a stronger form of Proposition 10.8.7 that the proof tree does not need. It is box D1, and PR #729 proves it. The boxes E1 and E2 are Propositions 10.8.6 and 10.8.9, E3 is Step 1 in Theorem 10.8.11, E4 and E5 are Proposition 10.8.10, and E6 and E7 are Proposition 10.8.6, part 4, with Proposition 10.8.10. The boxes A1 and A2 are Theorem 10.8.11, and they are proved in Lean (PR #717). The box A3 is the form for a subfield (Proposition 10.8.15), and the boxes F1 to F3 are the claims of Theorem 10.1.1 on immediacy and on $E^h$ and the towers of Corollary 10.7.7 (Propositions 10.8.13, 10.8.14 and 10.8.16). They are not needed for A2. They are proved in Lean (PR #730) for a pCs indexed by $\mathbb{N}$. The module `T9Family` (PR #770, Propositions 10.8.17 to 10.8.25) proves them for each index set, with part 3 of Corollary 10.7.7.
