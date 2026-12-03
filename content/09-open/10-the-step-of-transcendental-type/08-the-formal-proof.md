---
title: The formal proof
nodes: []
sources: [Kap42, KK09, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof

This section is for a reader who knows the proof of Sections 10.2 to 10.6 and wants to read the Lean proof of Theorem 10.1.1 in the project tamnd/singularity-lean (tracking issue tamnd/singularity-lean#677). Theorem 10.8.1 states the Lean target `Singularity.PropertyMPseudoLimitStep`. Remark 10.8.2 compares each hypothesis with Theorem 10.1.1, and it names the hypotheses that the Lean proof does not use. Remark 10.8.3 compares the Lean definitions with Section 10.2. The next subsections take the Lean modules one at a time. Each one states the part of the chapter that the module proves, with a Status line and a Lean line, and a paragraph says where the Lean proof follows the text and where it differs. Two differences matter most. Lean proves part 1 of Kaplansky's lemma from part 3, not from the roots (Proposition 10.8.4). Lean replaces Step 5 of the proof of Theorem 10.1.1, the later state of a given state, by a general lemma on finite sets (Proposition 10.8.6 and Remark 10.8.12). A table at the end lists each statement of the chapter with its Lean name, its module and its status. Only the Status lines and the Status column record the state of the Lean work. The rest of the text describes the Lean statements and proofs.

### Conventions

Lean writes valuations multiplicatively. We write $v$ for the Lean valuation `W.valuation` and translate each Lean statement into the additive valuation $\nu$ of this chapter. A large additive value is a small multiplicative value. So $v(x) < 1$ in Lean is $\nu(x) > 0$ here, $v(x) = 1$ is $\nu(x) = 0$, and $v(a) < v(b)$ is $\nu(a) > \nu(b)$. Each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean, except `PolynomialRegular`, which is `Singularity/Algebra/PolynomialRegular.lean`. All names are in the namespace `Singularity`. A number like #694 is a pull request of tamnd/singularity-lean. In Lean the set $\Sigma$ of Definition 10.2.5 is called `S`, and the field of Theorem 10.1.1 is the field `F` of the Lean statement, with $F = E(t)$.

### The Lean statement

**Theorem 10.8.1 (the Lean form of Theorem 10.1.1).** Let $k$, $E$ and $F$ be fields with $k \subseteq E \subseteq F$. Let $F$ be finitely generated over $k$, and let $W$ be a valuation ring of $F$ with $k \subseteq W$ and Krull dimension $1$. Let $t \in F$ with $F = E(t)$, and let $(c_n)_{n \in \mathbb{N}}$ be a pCs in $E$ with the limit $t$, of transcendental type. If $E$ has the property M for the restriction of $W$ to $E$, then $F$ has the property M for $W$.

Status: this is Theorem 10.1.1 for $F = E(t)$ and a pCs indexed by $\mathbb{N}$, without the last three claims. The Lean proof is in progress (tamnd/singularity-lean#677).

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

The planned proof is `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (Theorem 10.8.11).

**Remark 10.8.2 (the hypotheses, one by one).** We go through the hypotheses of Theorem 10.8.1 in the order of the Lean statement.

1. `IsFunctionField k F`. This is the predicate `Singularity.IsFunctionField` of the module `Singularity.Statements.LocalUniformization`, not the predicate of Mathlib with the same short name. It says that $F$ is finitely generated over $k$ as a field, with any finite transcendence degree. With the next two hypotheses it makes $(F, \nu)$ a valued function field over $k$ of rank one, as in Definition 10.2.1. The Lean proof does not use it.
2. `∀ a : k, algebraMap k F a ∈ W`. This is $k \subseteq W$. For a field $k$ it gives $\nu(a) = 0$ for each $a \in k^\times$, because $a$ and $a^{-1}$ lie in $W$. So it is the condition of Definition 10.2.1, part 1. The Lean proof does not use it. The Lean notions of state and of M need no condition on $k$: a state is a $k$-subalgebra dominated by $W$, and this already puts $k$ inside $W$.
3. `ringKrullDim W = 1`. A valuation ring of Krull dimension $1$ is a valuation ring of rank one. This is the rank one of Definition 10.2.1, part 2. The Lean proof does not use it. This agrees with Remark 10.6.3: the proof of M does not use the rank. In the chapter the rank enters only in the claim on $E^h$ (Lemma 10.3.11) and in the passage to a pCs indexed by $\mathbb{N}$ (Lemma 10.3.8, part 2), and the Lean statement contains neither.
4. `IntermediateField.adjoin E {t} = ⊤`. This says that the field $E(t)$ generated by $t$ over $E$ inside $F$ is all of $F$. It replaces the subfield $E(t) \subseteq F$ of Theorem 10.1.1. The reason is technical. In Lean a subfield is a different type from the field around it, and the property M of a subfield $E(t)$ would need the valuation ring $W \cap E(t)$ and a coercion at each step. With $F = E(t)$ the conclusion is M for $W$ itself. Theorem 10.1.1 for a larger $F$ follows from this case and Lemma 10.2.2 on paper, but Lean does not prove this step.
5. `IsPseudoCauchySeq W (fun n => algebraMap E F (c n))`. This is Definition 10.3.3, part 1, for $\Lambda = \mathbb{N}$: $\nu(c_\sigma - c_\rho) < \nu(c_\tau - c_\sigma)$ for $\rho < \sigma < \tau$. The values are taken in $F$, through the map $E \to F$. A pCs in a field of rank one has a cofinal subsequence indexed by $\mathbb{N}$ (Lemma 10.3.8, part 2), so the index set $\mathbb{N}$ loses nothing on paper. Lean does not prove this step.
6. `IsPseudoLimit W (fun n => algebraMap E F (c n)) t`. This is $\nu(t - c_\rho) = \nu(c_\sigma - c_\rho)$ for all $\rho < \sigma$. Definition 10.3.3, part 2, first defines $\gamma_\rho$ and then asks $\nu(t - c_\rho) = \gamma_\rho$. The Lean form asks the equality for each $\sigma > \rho$. So it contains the fact that $\gamma_\rho$ does not depend on $\sigma$ (Lemma 10.3.4, part 1), and in Lean this fact is a one line consequence (`T9Kaplansky.valuation_sub_eq`).
7. `IsTranscendentalType W c`. This is Definition 10.3.5: for each $f \in E[X]$ there is $N$ with $\nu(f(c_n)) = \nu(f(c_N))$ for all $n \ge N$. The values are taken in $F$. The three hypotheses 5 to 7 together are the structure `IsTranscendentalPseudoLimit W c t` of the module `TranscendentalDistance` (#517), which the Lean work on Target T1 introduced (`T9Kaplansky.isTranscendentalPseudoLimit_iff`).
8. `HasPropertyM k (W.comap (algebraMap E F))`. The valuation ring `W.comap (algebraMap E F)` is $W \cap E$, the valuation ring of the restriction of $\nu$ to $E$. So this is M($E$). In the chapter $E$ is a valued function field by Lemma 10.2.2. In Lean no such fact is needed, because `HasPropertyM` is defined for any field.

The conclusion `HasPropertyM k W` is M($E(t)$), since $F = E(t)$. Theorem 10.8.1 does not contain the other claims of Theorem 10.1.1: $t$ is transcendental over $E$, $E(t)|E$ is immediate, and the claim on $E^h$. The first one is proved in Lean as a step (Proposition 10.8.4). The other two are not in Lean.

Theorem 10.1.1 implies Theorem 10.8.1. The converse needs the two paper steps of items 4 and 5, which Lean does not prove. Remark 10.1.2 says the same.

Status: a comparison of two statements. It is a result of this project.

Lean: the module documentation of `PropertyM` (#433) explains the index set $\mathbb{N}$ and the hypothesis $F = E(t)$.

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

### The modules ToricStepRegular, PolynomialRegular and PolynomialState

**Proposition 10.8.7 (the polynomial state for one variable).** Let $t' \in F$ be transcendental over $E$ with $F = E(t')$ and $\nu(t') > 0$, and let $(R_E, D_E)$ be a state of $E$ for the restriction of $\nu$. Let $R$ be the localization of $R_E[t']$ at the center of $\nu$ on $R_E[t']$. Then $(R, D_E \cup \{t'\})$ is a state of $F$, and $R_E \subseteq R$.

Status: proved in Lean (PR #700).

Lean: `Singularity.PolynomialState.exists_isState_polynomial` and `Singularity.IsState.mono` in the module `PolynomialState` (#700), with `isPart_polynomial_of_isRegularSystemOfParameters` in the module `ToricStepRegular` (#332).

The center of $\nu$ on $R_E[t']$ is the ideal $(\mathfrak{m}, t')$ of Lemma 10.5.4, part 5, so $R$ is the ring $R' = R_E[t']_{(\mathfrak{m}, t')}$ of the text. Proposition 10.8.7 gives Lemma 10.5.4, parts 3, 4, 6 and the first claim of part 7, for the set $D_E \cup \{t'\}$. This set is part of a regular system of parameters of $R'$, which is a weak form of part 2. It does not give the dimension formula $\dim R' = d + 1$ of part 2, or part 8, and the proof of M does not need them. The regularity comes from `isPart_polynomial_of_isRegularSystemOfParameters`, the one variable case of Step 5 of the toric step of Volume 5, Lemma 4.3.12. It works for any prime $P$ of $R_E[X]$ that lies over $\mathfrak{m}$. The module `PolynomialState` was written for Target T4 (tamnd/singularity-lean#676), where `CompletionPrinciple` uses it for Proposition 3.45.10 in one variable. This is the dense case of Remark 10.3.10, with the same method.

**Proposition 10.8.8 (Theorem 10.5.2 and Lemma 10.5.4 with the dimension).** Let $(R, \mathfrak{m})$ be a Noetherian local ring with a regular system of parameters $s$, and let $B = R[X]_{(\mathfrak{m}, X)}$. Then the images of $s$ and $X$ are a regular system of parameters of $B$, and $\dim B = \dim R + 1$. For the state $(R_E, D_E)$ and $t'$ of Proposition 10.8.7, the ring $R' = R_E[t']_{(\mathfrak{m}, t')}$ is a regular local ring of dimension $\dim R_E + 1$, $(R', D_E)$ is a state of $F$, $D_E \cup \{t'\}$ is part of a regular system of parameters of $R'$, $R_E^\times \subseteq R'^\times$, and $1 + t'R' \subseteq R'^\times$.

Status: the Lean proof is in progress (tamnd/singularity-lean#677), and the names below are planned names.

Lean: in the module `PolynomialRegular` (namespace `Singularity.PolynomialRegular`): `originIdeal`, `mem_originIdeal`, `originIdeal_eq`, `isRegularSystemOfParameters_union_X`, `isPart_image_union_X`, `isRegularLocalRing` and `ringKrullDim_eq`. In the module `PolynomialState`: `extension` (the ring $R'$), `mem_extension_iff`, `isRegularLocalRing_extension`, `ringKrullDim_extension`, `isState_extension`, `isUnit_one_add_mul` and `exists_isState_polynomial_regular`, with the transport lemmas `isMonomial_map`, `dividesIn_map` and `isTotallyOrderedByDivisibility_map`.

The proof of the dimension differs from Theorem 10.5.2. The text gets the lower bound $\dim B \ge d + 1$ from a chain of extended prime ideals (Lemma 10.5.3) and the upper bound from Krull's height theorem. The Lean proof gets the upper bound from the number of generators: the maximal ideal of $B$ is generated by the images of $s$ and $X$, which are $d + 1$ elements. It gets the height $\operatorname{ht}(\mathfrak{m}, X) = \operatorname{ht}\mathfrak{m} + 1$ from Mathlib (`Polynomial.height_eq_height_add_one`), and a squeeze lemma (`isRegularSystemOfParameters_union_of_card_le`) ends the proof. The regularity of $B$ alone is also in Mathlib (`Polynomial.isRegularLocalRing_localization_atPrime_of_comap_eq_maximalIdeal`). The ring $R'$ is built as a subalgebra of $F$: the elements $z$ with $zc \in R_E[t']$ for some $c \in R_E[t']$ with $\nu(c) = 0$. Domination comes from the fact that $f(t')$ has a positive value if and only if $f(0) \in \mathfrak{m}$, as in Lemma 10.5.4, part 5. The module is written for a general local ring, so that the induction for several variables of Lemma 3.45.17 can use it.

### The module T9Rules

**Proposition 10.8.9 (the rules in general form, and the transport from $E$ to $F$).** Let $(A, D)$ be a state of $K$ for $V$.

1. (C) Let $a, b \in K^\times$ be comparable in $A$ with $\nu(a) \le \nu(b)$. Then $a$ divides $b$ in $A$.
2. (U) If $x \in A$ and $\nu(x) = 0$, then $x^{-1} \in A$.
3. If the elements of $D$ are nonzero, the monomials of $(A, D)$ form a group under multiplication, and each element of $D$ is a monomial.
4. (D) Let $R$ be the ring of a state of $E$ and $R'$ the ring of a state of $F$, with $R$ mapped into $R'$ by $E \to F$. Then the units of $R$ map to units of $R'$. A monomial of $(R, D)$ maps to a monomial of $(R', D')$ if each element of $D$ does. Divisibility in $R$ and total order by divisibility in $R$ go to $R'$.

Status: the Lean proof is in progress (tamnd/singularity-lean#677), and the names below are planned names.

Lean: in the module `T9Rules` (namespace `Singularity.T9Rules`): `isState_dividesIn_of_valuation_le` and `isState_dividesIn_of_div_mem` (C), `inv_mem_of_mem_of_valuation_eq_one` (U), `inv_mem_map` (D), `isMonomial_of_mem`, `IsMonomial.mul`, `IsMonomial.inv`, `IsMonomial.div`, `IsMonomial.zpow`, `IsMonomial.prod_zpow`, `IsMonomial.map`, `DividesIn.map` and `IsTotallyOrderedByDivisibility.map`.

These are Lemma 10.2.4, parts 1 to 4, and the first claims of Lemma 10.5.4, part 7. The Lean rule (D) differs from the text. The text proves $A^\times \subseteq A'^\times$ with the valuation: a unit has the value $0$, and $A'$ is dominated by $\nu$. In Lean the ring $R$ of $E$ maps into $R'$ by a ring map, and a ring map sends units to units. So the Lean rule (D) does not use the valuation. Lemma 10.2.4, part 5 (later than is transitive) is not needed and not in Lean.

### The module T9Steps

**Proposition 10.8.10 (Steps 3 to 5 for fixed data).** Let $Z \subseteq E[X]$ be finite, let $c \in E$ and $\mu \in E^\times$, and let $\Sigma_E$ be the set of the nonzero elements $g^{[i]}(c)\mu^i$ with $g \in Z$. Let $(R_E, D_E)$ be a state of $E$ in which the elements of $\Sigma_E$ are monomials and $\Sigma_E$ is totally ordered by divisibility. Let $(R', D')$ be a state of $F$ with $R_E$ mapped into $R'$, $t' \in R'$ and $D_E$ mapped into $D'$.

1. (Step 3) Let $g \in Z$ satisfy the Taylor formula of Lemma 10.4.1, part 2, with $g(c) \ne 0$ and $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$ for each $i$. Then $g(t)/g(c) \in R'$. If also $\nu(g(c)) = \nu(g(t))$, then $g(t)/g(c)$ is a unit of $R'$.
2. (Steps 4 and 5) Let each element of a finite set $S \subseteq F$ be a quotient $a(t)/b(t)$ with $a$, $b$ and the products $ab'$ in $Z$, and let each $g \in Z$ satisfy the hypotheses of part 1. Then each element of $S$ is a monomial of $(R', D')$, and $S$ is totally ordered by divisibility in $R'$.

Status: the Lean proof is in progress (tamnd/singularity-lean#677), and the names below are planned names.

Lean: in the module `T9Steps` (namespace `Singularity.T9Steps`): `taylorCoeffs` (the set $\Sigma_E$), `div_mem_of_taylor` and `inv_div_mem_of_taylor` (Step 3), `IsUnitFactor`, `isMonomial_aeval` and `dividesIn_aeval` (Step 4), and `isMonomial_and_isTotallyOrdered` (Steps 4 and 5).

These are Lemma 10.6.1, parts 2 and 3, and Step 5 (e) and (h). The Lean proof follows the three remarks after Lemma 10.6.1: $\Sigma_E$ does not contain $\mu$, and Step 3 uses only the weak inequality. It differs from the text in two places. In Step 3 the text shows that the bracket $1 + \sum_i(b_i/a)t'^i$ is a unit by Lemma 10.5.4, part 8. Lean shows that $g(t)/g(c)$ lies in $R'$ and has the value $0$, and then rule (U) gives the unit. So the Lean proof does not need $1 + t'R' \subseteq R'^\times$. In Steps 4 and 5 the text compares values and then uses rule (C). Lean does not compare values. The elements $g(c)$ and $h(c)$ are comparable in $R_E$, so their images are comparable in $R'$, and Step 3 moves this to $g(t)$ and $h(t)$. For $s = a(t)/b(t)$ and $s' = a'(t)/b'(t)$ the same argument for $ab'$ and $a'b$ makes $s$ and $s'$ comparable.

### The module T9Assembly

**Theorem 10.8.11 (the assembly).** Theorem 10.8.1 follows from Proposition 10.8.5 (in the form `TaylorBound`) and Proposition 10.8.7 (in the form `PolynomialStateExists`). Both forms hold, so Theorem 10.8.1 holds.

Status: the Lean proof is in progress (tamnd/singularity-lean#677), and the names below are planned names.

Lean: in the module `T9Assembly` (namespace `Singularity.T9Assembly`): the named propositions `TaylorBound` and `PolynomialStateExists`, the conditional theorem `propertyMPseudoLimitStep_of_hypotheses (h₁ : TaylorBound) (h₂ : PolynomialStateExists) : PropertyMPseudoLimitStep`, the proofs `taylorBound_holds` (from `T9TaylorBound.exists_taylorBound` with $\rho = \rho_0$ and $\sigma = \rho_0 + 1$) and `polynomialStateExists_holds` (from `PolynomialState.exists_isState_polynomial`), and the final theorem `propertyMPseudoLimitStep_holds : PropertyMPseudoLimitStep`.

The proof of `propertyMPseudoLimitStep_of_hypotheses` is the proof of Theorem 10.1.1 in Section 10.6, with Step 5 moved into Proposition 10.8.6, part 4. It applies `T2Transfer.hasPropertyM_of_forall_finset`, so it must find, for a finite set $S$ of nonzero elements of $F$, one state of $F$ in which $S$ is a set of monomials, totally ordered by divisibility. It writes each $s \in S$ as $a_s(t)/b_s(t)$ (`IntermediateField.mem_adjoin_simple_iff`), and it puts into $Z$ the polynomials $a_s$, $b_s$ and the products $a_sb_{s'}$. Step 1 uses `TaylorBound` for $Z$, takes a state of $E$ by M($E$), and applies M($E$) to it and to $\Sigma_E$. Step 2 uses `PolynomialStateExists` for $t'$. Steps 3 to 5 are Proposition 10.8.10. The proof does not use `IsFunctionField k F`, `ringKrullDim W = 1` or $k \subseteq W$.

**Remark 10.8.12 (how the Lean proof differs from Section 10.6).** We list the differences in the order of the text.

1. Step 0. Lean does not prove that $E(t)|E$ is immediate or the claim on $E^h$, because Theorem 10.8.1 does not contain them. The transcendence of $t$ is used, and it comes from the module `TranscendentalDistance` (Proposition 10.8.4).
2. A state exists. The text applies Lemma 10.6.1 to $Z = \{1\}$. Lean takes $S = \emptyset$ in Proposition 10.8.6, part 4, and this gives the same state.
3. Step 1. Lean takes the indices $\rho = \rho_0$ and $\sigma = \rho_0 + 1$, and $\Sigma_E$ without $\mu$.
4. Step 2. The state of $F$ is $(R, D_E \cup \{t'\})$ of Proposition 10.8.7, not $(R', D_E)$. A larger set of parameters does no harm: each element of $D_E$ is still a monomial, and the ring is the same. The dimension formula of Lemma 10.5.4 is not used.
5. Step 3. The unit comes from rule (U), not from $1 + t'R' \subseteq R'^\times$ (Proposition 10.8.10).
6. Step 4 and Step 5 (h). Comparability in $R'$ comes from comparability in $R_E$, without values (Proposition 10.8.10).
7. Step 5 (a), (b), (f) and (g). The given state $(A_0, D_0)$ never enters the proof of Theorem 10.8.1. Proposition 10.8.6, part 4, treats it once for all fields. So the set $Z$ of Lean contains only the polynomials for $\Sigma$ and the products, not the polynomials for the generators of $A_0$ and for $D_0$.

Status: a comparison of two proofs. It is a result of this project.

Lean: the module documentation of `T9Assembly` and `T9Steps` lists these differences.

### The axioms

The pull requests #694 and #700 report that `#print axioms` of their main theorems gives only `propext`, `Classical.choice` and `Quot.sound`. These are the standard axioms of Lean and Mathlib. There is no `sorry` and no new axiom. The named propositions `TaylorBound` and `PolynomialStateExists` of Theorem 10.8.11 are definitions of type `Prop`, not axioms.

### The table

| Handbook result | Lean name | Module | Status |
|---|---|---|---|
| Theorem 10.1.1, M part, for $F = E(t)$ and $\Lambda = \mathbb{N}$ (Theorem 10.8.1) | `PropertyMPseudoLimitStep` | `PropertyM` (#433) | stated in Lean; the Lean proof is in progress (tamnd/singularity-lean#677) |
| Proof of Theorem 10.1.1 (Theorem 10.8.11) | `T9Assembly.propertyMPseudoLimitStep_holds`, `propertyMPseudoLimitStep_of_hypotheses` | `T9Assembly` | the Lean proof is in progress (tamnd/singularity-lean#677) |
| Theorem 10.1.1, $t$ transcendental | `IsTranscendentalPseudoLimit.transcendental` | `TranscendentalDistance` (#517) | proved in Lean (PR #517) |
| Theorem 10.1.1, $E(t)\vert E$ immediate, and the claim on $E^h$ | none | none | not in Lean |
| Definition 10.2.1, Lemma 10.2.2 | none | none | not in Lean, not needed |
| Definitions 10.2.3 and 10.2.5 (Remark 10.8.3) | `IsState`, `IsMonomial`, `IsLaterState`, `DividesIn`, `IsTotallyOrderedByDivisibility`, `HasPropertyM` | `PropertyM` (#433) | definitions in Lean |
| Lemma 10.2.4, parts 1, 2 for $a = 1$, 6 (Proposition 10.8.6) | `IsState.isUnit_of_valuation_eq_one`, `IsState.inv_mem`, `IsState.mem_of_dividesIn`, `IsState.mem` | `PropertyMLocalUniformization` (#683) | proved in Lean (PR #683) |
| Second remark after Definition 10.2.3, Step 5 (b) | `IsState.ne_zero` | `T2Transfer` (#602) | proved in Lean (PR #602) |
| Step 5 (a), (f), (g); Volume 9, Lemma 5.9.3 (Proposition 10.8.6, part 4) | `T2Transfer.hasPropertyM_of_forall_finset` | `T2Transfer` (#602) | proved in Lean (PR #602) |
| Lemma 10.2.4, parts 1 to 4 in general form (Proposition 10.8.9) | `isState_dividesIn_of_valuation_le`, `inv_mem_of_mem_of_valuation_eq_one`, `inv_mem_map`, `IsMonomial.mul` | `T9Rules` | the Lean proof is in progress (tamnd/singularity-lean#677) |
| Lemma 10.2.4, part 5 | none | none | not in Lean, not needed |
| Lemma 10.3.2, part 3 (Proposition 10.8.4) | `T9Kaplansky.aeval_eq_sum_hasseDeriv` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Definitions 10.3.3 and 10.3.5, for $\Lambda = \mathbb{N}$ | `IsPseudoCauchySeq`, `IsPseudoLimit`, `IsTranscendentalType` | `PropertyM` (#433) | definitions in Lean |
| Lemma 10.3.4, parts 1 and 2 | `T9Kaplansky.valuation_sub_eq`, `IsPseudoCauchySeq.strictAnti`, `IsPseudoLimit.strictAnti` | `T9Kaplansky` (#694), `PropertyM` (#433) | proved in Lean (PR #694) |
| Lemma 10.3.7, part 1 (Proposition 10.8.4) | `T9Kaplansky.exists_valuation_eval_ne_zero` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemma 10.3.7, part 2 | `T9Kaplansky.exists_dominant_index` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemma 10.3.7, part 3 | `T9Kaplansky.exists_valuation_eval_eq_aeval` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemma 10.3.7, part 4 | `T9Kaplansky.exists_valuation_eval_hasseDeriv_mul_lt`, `exists_valuation_aeval_hasseDeriv_mul_lt` | `T9Kaplansky` (#694) | proved in Lean (PR #694) |
| Lemmas 10.3.8, 10.3.9, 10.3.11, Remark 10.3.10 | none | none | not in Lean |
| Lemma 10.4.1 (Proposition 10.8.5) | `T9TaylorBound.exists_taylorBound`, `IsTaylorCenter` | `T9TaylorBound` (#694) | proved in Lean (PR #694) |
| Lemma 10.4.3 | none | none | not in Lean, not needed |
| Theorem 10.5.2, regularity with a part of a regular system of parameters | `isPart_polynomial_of_isRegularSystemOfParameters` | `ToricStepRegular` (#332) | proved in Lean (PR #332) |
| Theorem 10.5.2 with the dimension (Proposition 10.8.8) | `PolynomialRegular.isRegularSystemOfParameters_union_X`, `PolynomialRegular.ringKrullDim_eq` | `PolynomialRegular` | the Lean proof is in progress (tamnd/singularity-lean#677) |
| Lemma 10.5.4, parts 3, 4, 6 and $R_E \subseteq R'$, for $D_E \cup \{t'\}$ (Proposition 10.8.7) | `PolynomialState.exists_isState_polynomial` | `PolynomialState` (#700) | proved in Lean (PR #700) |
| Lemma 10.5.4 in full (Proposition 10.8.8) | `PolynomialState.exists_isState_polynomial_regular` | `PolynomialState` | the Lean proof is in progress (tamnd/singularity-lean#677) |
| Lemma 10.6.1, Step 1 and Step 2 | `T9Assembly.propertyMPseudoLimitStep_of_hypotheses` | `T9Assembly` | the Lean proof is in progress (tamnd/singularity-lean#677) |
| Lemma 10.6.1, parts 2 and 3; Step 5 (e), (h) (Proposition 10.8.10) | `T9Steps.div_mem_of_taylor`, `inv_div_mem_of_taylor`, `isMonomial_and_isTotallyOrdered` | `T9Steps` | the Lean proof is in progress (tamnd/singularity-lean#677) |
| Section 10.7 | none | none | not in Lean |

### What this section does not prove

- This section gives no new mathematics. It describes the Lean statements and proofs and compares them with Sections 10.2 to 10.6.
- It does not prove that Theorem 10.8.1 implies Theorem 10.1.1. This needs Lemma 10.2.2 and Lemma 10.3.8, part 2, in Lean, and neither is in Lean.
- It does not cover the claims of Theorem 10.1.1 that $E(t)|E$ is immediate and on $E^h$. They are not in Lean.
- It does not cover the steps of algebraic type. That case is the defect case, and it is open (Section 10.7). The chapter does not prove local uniformization in characteristic $p$ in dimension 4 or more, and the Lean work does not prove it either.

### Status

- The Lean statements, names, modules and pull requests of the merged parts were read from `main` of tamnd/singularity-lean after #694 (Kaplansky's lemma and the Taylor bound) and #700 (the polynomial state for Target T4). The names of the parts with the status "in progress" were read from the work in progress on tamnd/singularity-lean#677. They can change before they are merged. The issue lists the name `T9Proof.propertyMPseudoLimitStep_holds` for the final theorem, and the work in progress has it as `T9Assembly.propertyMPseudoLimitStep_holds`.
- The Lean proofs were not run for this section. The list of axioms is the one that #694 and #700 report.
- Remark 10.1.2 and the introduction of the chapter now point to this section. No second reader has checked this section.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Pseudo Cauchy sequences of transcendental type and the lemma on the values of a polynomial, in the form of Proposition 10.8.4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Lemma 3.9 is the step that Theorem 10.1.1 puts into the language of the property M. Lean does not use it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Valuation rings of rank one, used in Remark 10.8.2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Regular local rings and the dimension of a polynomial ring, used in Proposition 10.8.8. Lean takes these facts from Mathlib.
- The tracking issue of the Lean proof is tamnd/singularity-lean#677. In its proof tree, the boxes B1 to B5 are Proposition 10.8.4, C1 to C3 are Proposition 10.8.5, and D1 to D4 are Propositions 10.8.7 and 10.8.8. The boxes E1 and E2 are Propositions 10.8.6 and 10.8.9, E3 is Step 1 in Theorem 10.8.11, E4 and E5 are Proposition 10.8.10, and E6 and E7 are Proposition 10.8.6, part 4, with Proposition 10.8.10. The boxes A1 and A2 are Theorem 10.8.11. The box A3 is the form for a subfield (Remark 10.8.2, item 4), and the boxes F1 to F3 are the claims of Theorem 10.1.1 on immediacy and on $E^h$ and the towers of Corollary 10.7.7. They are not needed for A2.
