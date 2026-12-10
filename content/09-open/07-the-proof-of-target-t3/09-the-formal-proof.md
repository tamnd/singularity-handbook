---
title: The formal proof
nodes: []
sources: [Kuh10, Tem13, KK05, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof

This section describes the Lean form of Target T3 in the project tamnd/singularity-lean. The milestone is tamnd/singularity-lean#673. On paper, (UP$_m$) and T3($m$) are proved in Theorem 7.14.1, a result of this project that no outside expert has read. Later Lean work proves the Lean form of (UP$_m$) for each $m$ with no named hypothesis (tamnd/singularity-lean#1035), and it proves Target T3 with no named hypothesis (tamnd/singularity-lean#1065, the subsection "The final assembly on main"). Lean has on `main` the statement of Target T3, the statement of (UP$_m$), a part of the criterion of the step (tamnd/singularity-lean#690), the first facts on the completion (tamnd/singularity-lean#709), and the assembly of Theorem 7.1.3 from four named hypotheses (tamnd/singularity-lean#720). We describe the assembly because it shows exactly which inputs of this chapter Lean needed. Definition 7.9.1 gives the Lean statement of Target T3, and the text after it compares each line with Problem 6.1.2 and Definitions 7.1.1 and 7.1.2. Definitions 7.9.3 to 7.9.6 give the named hypotheses and the structure `T3Hypotheses`. Lemma 7.9.7 to Corollary 7.9.12 give the steps that the assembly proves. A table lists each numbered statement of Sections 7.1 to 7.5 that has a Lean counterpart, with its status. The part after the table lists the later Lean work on the inputs, and the next part describes the final assembly `T3Proof` on `main`. The last parts say what Lean does not prove and how a reader checks the axioms.

### Why a formal proof of a conditional theorem

Theorem 7.1.3 has a long chain of inputs. Some are quoted from the literature, some have a written proof in this volume, and one, (UP$_m$), was open when this section was first written. Section 7.12 and Theorem 7.14.1 give it a written proof. In a chain of this length a reader can easily lose one hypothesis. For example, part 3 of Theorem 7.1.3 uses Theorem 3.47.2 in case (a), and a reader can forget that this case has no literature support known to the project.

A formal proof from named hypotheses removes this risk for the assembly. Each input that is not proved becomes a field of one Lean structure. The Lean kernel then checks that the fields, and nothing else, give Target T3. If a step of the assembly used a fact that is not in the list, the kernel would reject the proof. So the list of fields is the exact list of the open or unformalized inputs. This is the main use of the assembly: it does not prove Target T3, but it states precisely what a proof of Target T3 in Lean still needs.

### Conventions

Lean writes valuations multiplicatively, with values in a linearly ordered group with zero, and a smaller value means a nearer point. The additive valuation $\nu$ of this chapter has the opposite order. So the Lean inequality $v(a) < v(b)$ is $\nu(a) > \nu(b)$ here. The Lean letter $r$ is the rational rank $m$ of this chapter. The Lean field $K$ is the field $F$ of Definition 7.1.1, and $V$ is its valuation ring $\mathcal{O}_F$. The field $\Omega$ is an algebraic closure of $K$, and $W$ is a valuation ring of $\Omega$ with $W \cap K = V$.

A module name such as `T3StepCriterion` is the file `Singularity/Valuation/T3StepCriterion.lean` of tamnd/singularity-lean. "On `main`" means that the statement and its proof are in the branch `main` at commit 363d9b0. This is the merge commit of tamnd/singularity-lean#720. The next commit is the release v0.5.5, and it changes only the changelog. The modules that have no pull request number in this section came to `main` before #673 started. The module `T3Assembly` came to `main` in #720. The same pull request added `PropertyMWildCorankOne` and `propertyM_of_tame_of_wild` to the module `TameCorankOne`. All names start with `Singularity.`, and we often omit this prefix.

### The statement in Lean

**Definition 7.9.1 (Target T3 in Lean; Problem 6.1.2).** Let $p$ and $r$ be natural numbers. The Lean statement of Target T3 for local uniformization is the proposition `LocalUniformizationWildCorankOne p r`:

```lean
def LocalUniformizationWildCorankOne (p r : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [IsAlgClosed k] [CharP k p] [Field K] [Algebra k K],
    IsFunctionField k K → Algebra.trdeg k K = (r + 1 : ℕ) →
      ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K],
        ringKrullDim V = 1 → Function.Surjective (algebraMap k (ResidueField V)) →
          rationalRank V = r →
            (¬ ∃ g : Fin r → Additive V.ValueGroupˣ, IsIndependentModP p g) →
              HasLocalUniformization k V
```

The proposition `PropertyMWildCorankOne p r` has the same hypotheses and the conclusion `HasPropertyM k V`.

Lean: `Singularity.LocalUniformizationWildCorankOne` and `Singularity.PropertyMWildCorankOne` in the module `TameCorankOne` (on `main`). At commit 363d9b0 they are statements with no proof, and later `Singularity.T3Main` proves them with no named hypothesis (tamnd/singularity-lean#1065). `PropertyMWildCorankOne` came to `main` in tamnd/singularity-lean#720.

We read the statement line by line, and we compare each line with Problem 6.1.2 and with Definitions 7.1.1 and 7.1.2.

1. `(p r : ℕ)`. The prime $p$ and the rational rank $m = r$. Problem 6.1.2 asks $m \ge 3$. The Lean statement is for each $r$. For $r \le 2$ it is T3($r$) of Definition 7.1.2, part 1, which the handbook gets from Theorem 3.48.7 (Remark 7.1.4, part 1). Lean does not have that proof.
2. `[IsAlgClosed k] [CharP k p]`. The field $k$ is algebraically closed of characteristic $p$, as in Definition 7.1.1. Lean does not ask that $p$ is a prime. A field has characteristic $0$ or a prime, and in characteristic $0$ the wild condition in line 8 is false (Lemma 7.9.7). So the Lean statement says nothing new for $p$ that is not a prime.
3. `IsFunctionField k K`. The field $K$ is finitely generated over $k$. This is "$F$ is a function field over $k$" in Definition 7.1.1.
4. `Algebra.trdeg k K = (r + 1 : ℕ)`. The transcendence degree is $m + 1$.
5. `∀ (V : ValuationSubring K) [Algebra k V]`. The valuation ring $\mathcal{O}_F$ contains $k$. This is the condition that $\nu$ is trivial on $k$: if $c$ and $c^{-1}$ are in $\mathcal{O}_F$, then $\nu(c) = 0$.
6. `ringKrullDim V = 1`. The valuation has rank one. The values are then real numbers, as Definition 7.1.1 says.
7. `Function.Surjective (algebraMap k (ResidueField V))` and `rationalRank V = r`. The residue field is $k$, and the value group $\Gamma_F$ has the rational rank $m$.
8. The negation of `∃ g : Fin r → Additive V.ValueGroupˣ, IsIndependentModP p g`. Here `V.ValueGroupˣ` is the value group $\Gamma_F$ in multiplicative form, and `Additive` writes it additively. A family $g_1, \dots, g_m$ is independent modulo $p$ (`IsIndependentModP`) if each relation $\sum_i c_ig_i = ph$ with $c_i \in \mathbb{Z}$ and $h \in \Gamma_F$ has $p \mid c_i$ for each $i$. This says that the classes of the $g_i$ in $\Gamma_F/p\Gamma_F$ are linearly independent over $\mathbb{F}_p$. So the line says that $\Gamma_F/p\Gamma_F$ has no $m$ independent classes, that is $s < m$ in Definition 7.1.1, part 2. The field is wild.
9. `HasLocalUniformization k V`. The valuation has local uniformization on $K$. For `PropertyMWildCorankOne` the conclusion is M($F$) of Definition 7.1.1, part 5.

So `LocalUniformizationWildCorankOne p m` together with `PropertyMWildCorankOne p m` is T3($m$) of Definition 7.1.2, part 1. Problem 6.1.2 asks M($F$). By Lemma 3.45.6, M($F$) gives local uniformization, and in Lean this is `hasLocalUniformization_of_hasPropertyM` (Lemma 7.5.3). So `PropertyMWildCorankOne p r` gives `LocalUniformizationWildCorankOne p r` in Lean.

Lean does not ask for the invariant $d$ of Definition 7.1.1, part 3, or for HR($F$). They enter only through the hypotheses of the assembly.

**Definition 7.9.2 (the step by a $p$-th root in Lean; Definition 6.11.7 and Problem 6.11.13).** Let $\mathbb{F}$ be a field over $k$ with a valuation $v$ with values in the nonnegative real numbers.

1. A *rational coordinate system* of a subfield $E$ (`IsRationalCoordinateSystem k v E ζ`) is a family $\zeta = (T, X_1, \dots, X_m)$ such that $k(\zeta) \subseteq E$, $\zeta$ is algebraically independent over $k$, the values $v(X_i)$ are not zero and are multiplicatively independent, and $k(\zeta)$ is dense in $E$.
2. `IsRationalCompleteField k v m` says: $v$ is trivial on $k$ and not trivial on $\mathbb{F}$, each Cauchy sequence has a limit, the residue field is $k$, $\mathbb{F}$ has a rational coordinate system $\zeta$, and each nonzero value has a positive power in the group that $v(X_1), \dots, v(X_m)$ generate.
3. `IsAnalyticRegime F p m` says $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$.
4. `IsGoodElement k v p m c` says: $c$ is not a $p$-th power, and the field $\mathbb{F}^p(c)$ has a rational coordinate system with $m + 1$ entries.
5. `StepByPthRootStatement k p v m` says: if $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, then each $c$ that is not a $p$-th power is good. `StepByPthRootProblem p m` says this for each prime $p$, each $k$ and each $(\mathbb{F}, v)$.

Lean: `Singularity.IsRationalCoordinateSystem`, `Singularity.IsRationalCompleteField`, `Singularity.IsAnalyticRegime`, `Singularity.IsGoodElement`, `Singularity.StepByPthRootStatement` and `Singularity.StepByPthRootProblem` in the module `StepByPthRoot` (on `main`). At commit 363d9b0, `StepByPthRootProblem` is a statement with no proof. Later Lean work proves it for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035, Section 7.12).

Part 2 is Definition 7.1.2, part 2, which is Definition 6.11.7. The last condition of part 2 is the rational rank $m$ of the value group. Part 1 for $E = \mathbb{F}$ is Definition 7.4.8. Part 5 is (UP$_m$) of Definition 7.1.2, part 3, but with $\mathbb{F}^p(c)$ in place of $\mathbb{F}(c^{1/p})$. The map $u \mapsto u^p$ is an isomorphism from $\mathbb{F}(c^{1/p})$ onto $\mathbb{F}^p(c)$, and it multiplies the additive values by $p$. Proposition 7.9.3 proves in Lean that the two forms agree.

**Proposition 7.9.3 (the two forms of the step agree; Section 6.11).** Let $k$ be perfect of characteristic $p$, let $c \in \mathbb{F}$, let $L = \mathbb{F}(y)$ with $y^p = c$, and let $w$ be a valuation of $L$ that extends $v$.

1. $c$ is good if and only if $c$ is not a $p$-th power and $L$ has a rational coordinate system with $m + 1$ entries for $w$.
2. `StepByPthRootStatement k p v m` holds if and only if (UP$_m$) holds for $(\mathbb{F}, v)$ in the form of Definition 7.1.2, part 3: for each $c$ that is not a $p$-th power, each field $L = \mathbb{F}(y)$ with $y^p = c$ has a rational coordinate system for each valuation $w$ that extends $v$.

Status: proved in Lean on `main`. This is the form in Lean of the remark after Definition 7.1.2 and of Definition 7.4.26, part 1.

Lean: `Singularity.T3StepCriterion.isGoodElement_iff` (part 1) and `Singularity.T3StepCriterion.stepByPthRootStatement_iff` (part 2), tamnd/singularity-lean#690, on `main`.

*Proof.* (1) The map $\phi(u) = u^p$ is a field isomorphism from $L$ onto $\mathbb{F}^p(c)$, because $L = \mathbb{F}(y)$ and $\phi(y) = c$. It satisfies $v(\phi(u)) = w(u)^p$. The transport lemma `isRationalCoordinateSystem_map_iff` says: if $v(\phi(u)) = w(u)^n$ with $n \ge 1$, then $\zeta$ is a rational coordinate system of $L$ if and only if $\phi(\zeta)$ is a rational coordinate system of $\phi(L)$. Algebraic independence is kept, because $k$ is perfect and so $\phi(k(\zeta)) = k(\phi(\zeta))$. The values $w(X_i)^p$ are multiplicatively independent if and only if the values $w(X_i)$ are, because the value group has no torsion. Density is kept, because $w(u) < \varepsilon$ if and only if $v(\phi(u)) < \varepsilon^p$. (2) By `eq_extensionValuation` there is exactly one valuation $w$ of $L$ that extends $v$, because $L | \mathbb{F}$ is purely inseparable. So part 1 applies to each $L$ and each $w$ of part 2. $\square$

### The named hypotheses

The module `T3Assembly` states two conditions and five statements. Each statement is a Lean proposition. It is not an axiom: a theorem that uses it must take it as a hypothesis.

**Definition 7.9.4 (HR and the analytic case in Lean; Proposition 3.50.7 and Lemma 6.1.3).** Let $(k, K, V)$ be as in Definition 7.9.1, and let $\Omega$ and $W$ be as in the conventions.

1. `HasRationalHenselianSubfield r k K V W` says: there are $x_1, \dots, x_r, t \in K$ such that each $x_i \ne 0$, the values of the $x_i$ are linearly independent over $\mathbb{Z}$, and the image of $K$ in $\Omega$ lies in the henselization of $k(x, t)$ for $W$. This is HR($F$) of Definition 7.1.1, part 4, which is statement 3 of Proposition 3.50.7.
2. `IsAnalyticCompletion p r V` says: there are a field $L$ over $K$ and a valuation $w$ of $L$ with values in the nonnegative real numbers such that the restriction of $w$ to $K$ is equivalent to the valuation of $V$, each Cauchy sequence of $L$ has a limit, $K$ is dense in $L$, and $[L : L^p] = p^{r+1}$. This is the condition $d = m + 1$ of Definition 7.1.1, part 3.

Lean: `Singularity.T3Assembly.HasRationalHenselianSubfield` and `Singularity.T3Assembly.IsAnalyticCompletion` (on `main`, tamnd/singularity-lean#720).

In an ordered group, linear independence over $\mathbb{Z}$ is linear independence over $\mathbb{Q}$, so part 1 has the condition of Definition 7.1.1. HR asks an embedding of $K$ in $k(x, t)^h$, and Lean takes the henselization inside $\Omega$. The two forms agree, because two extensions of $V$ to $\Omega$ are conjugate over $K$. A field $L$ as in part 2 is a completion of $K$. The completion is unique up to an isomorphism of valued fields over $K$, so part 2 holds if and only if $d = m + 1$. By Lemma 7.2.3 (Lemma 6.1.3), $d \le m + 1$, so the negation of part 2 is $d \le m$. Proposition 7.3.21 proves these facts on the completion in the text. In Lean they are box B3a of tamnd/singularity-lean#673, and they are not on `main`. The module `T3CompletionDegree` (tamnd/singularity-lean#709, on `main`) proves the bound $d \le m + 1$ for the completion `UniformSpace.Completion F` of Mathlib (`pDegree_completion_le_of_isAnalyticRegime`, Lemma 7.2.3). The direction that the bridge to `HRSmall` uses, from the negation of part 2 to $d \le m$, is `Singularity.T3HRSmall.le_of_not_isAnalyticCompletion` (tamnd/singularity-lean#945). The other direction is not in Lean. The assembly uses part 2 only to split HR into two cases, and the split is valid for each proposition (Proposition 7.9.8).

**Definition 7.9.5 (the five statements).** Let $p$ and $r$ be natural numbers.

1. `RationalM p r` (Theorem 7.5.30, which is Theorem 3.47.2, part 3, in case (a)). Let $p$ be a prime, let $(k, K, V)$ be as in Definition 7.9.1 without the wild condition, and let $\Gamma_F$ be not finitely generated. Let $x_1, \dots, x_r, t \in K$ with $x_i \ne 0$ and linearly independent values, and let $K$ be finite over $E = k(x, t)$. Then $E$ has the property M for the restriction of $V$.
2. `HRSmall p r` (Theorem 7.3.12, which is Theorem 6.8.3, with Lemma 6.1.3, in the form of Theorem 7.3.22). For each wild $(k, K, V)$ with $\Omega$ and $W$, if `IsAnalyticCompletion p r V` is false, then HR($K$) holds.
3. `HRLarge p r`. For each wild $(k, K, V)$ with $\Omega$ and $W$, if `IsAnalyticCompletion p r V` holds, then HR($K$) holds. This is the case of Target T3 that Remark 6.11.14, part 1, left open. Section 7.14 proves it on paper (Theorem 7.14.1), as a result of this project.
4. `HRLargeOfStep p r` (Theorem 7.4.27, part 4, which is Theorem 6.11.10, part 4). `StepByPthRootProblem p r` implies `HRLarge p r`.
5. `HRWild p r` (Problem 6.1.2 in the form of Proposition 3.50.7). For each wild $(k, K, V)$ with $\Omega$ and $W$, HR($K$) holds.

Lean: `Singularity.T3Assembly.RationalM`, `Singularity.T3Assembly.HRSmall`, `Singularity.T3Assembly.HRLarge`, `Singularity.T3Assembly.HRLargeOfStep` and `Singularity.T3Assembly.HRWild` (on `main`, tamnd/singularity-lean#720).

`RationalM` has the premise "$p$ is a prime", because Section 7.5 works in characteristic $p > 0$. It asks M only for $E = k(x, t)$ with $K | E$ finite and $\Gamma_F$ not finitely generated. Then $E$ is in Setting RF in case (a) (Definition 7.5.9 and Proposition 7.5.44, parts 2 and 3). Proposition 7.5.44 is `RationalM` in plain mathematics, with a full proof. The hypotheses `ChainM` and `FiniteChainM` of Target T2 in Lean do not give `RationalM`. They ask that the values of $x$ are independent modulo $p$, and in the wild case this is false.

**Definition 7.9.6 (the hypotheses of Target T3).** `T3Hypotheses p r` is the structure with these four fields:

```lean
structure T3Hypotheses (p r : ℕ) : Prop where
  rationalM : RationalM.{u} p r
  hrSmall : HRSmall.{u} p r
  stepByPthRoot : StepByPthRootProblem.{u} p r
  hrLarge : HRLargeOfStep.{u} p r
```

| Field | Statement | Handbook | Source | Status |
|---|---|---|---|---|
| `rationalM` | M of $k(x, t)$ in case (a) | Theorem 7.5.30 (Theorem 3.47.2, part 3, case (a)) | written proof in this volume, with Corollary 5.12.4, part 1, Lemma 7.5.45 and [Har, Chapter I, Theorem 1.8A], and without the quoted Theorems 7.5.11 to 7.5.13; case (a) has no literature support known to the project | named hypothesis at commit 363d9b0; proved later by `T3RankOneDefectless.rationalM_holds` (tamnd/singularity-lean#1013) |
| `hrSmall` | HR when $d \le m$ | Theorem 7.3.12 (Theorem 6.8.3) with Lemma 7.2.3 (Lemma 6.1.3) | written proof in this volume, with no open step | named hypothesis at commit 363d9b0; proved later by `T3CompletionAlgClosed.hrSmall_holds` (tamnd/singularity-lean#997) |
| `stepByPthRoot` | (UP$_m$) | Definition 7.1.2, part 3; Problem 6.11.13 | for $m \ge 3$ proved in Theorem 7.14.1, part 2, a result of this project with no outside reading; for $m \le 2$ also through Theorem 3.48.7, which quotes [CP19, Theorem 1.1] and [CJS20, Corollary 0.4] (Remark 7.1.4) | statement only at commit 363d9b0; proved later by `T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035) |
| `hrLarge` | (UP$_m$) gives HR when $d = m + 1$ | Theorem 7.4.27, part 4 (Theorem 6.11.10, part 4), with Theorem 7.4.19 (Theorem 6.9.9) | written proof in this volume. The first proof quotes [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4]. The second proof, through Corollary 7.4.48 and Theorem 7.13.36, has no quoted input | named hypothesis at commit 363d9b0; proved later from `TemkinSplitDiscOver` by `T3RankOneDefectless.hrLargeOfStep_of_temkinOver_holds` (tamnd/singularity-lean#1013) |

Lean: `Singularity.T3Assembly.T3Hypotheses` (on `main`, tamnd/singularity-lean#720).

At commit 363d9b0 the field `stepByPthRoot` was open for $m \ge 3$, and Theorem 7.14.1, part 2, now proves it on paper. The other three fields have written proofs in this volume. At commit 363d9b0 none of the four fields is proved in Lean, so `T3Hypotheses p r` is not proved in Lean for any $r \ge 1$ at that commit. The subsection "The final assembly on main" gives the later state. Even for $r = 1$ and $r = 2$, where the handbook knows (UP$_r$) on paper, the Lean field `stepByPthRoot` is not proved at this commit. Later Lean work proves the field `stepByPthRoot` for each $r$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035).

### The proved steps

The steps of this part are proved in the module `T3Assembly`, from the named hypotheses where the statement says so. In the language of the module documentation of `T3Assembly`, these are steps 1, 3, 5 and 6 of the proof. Steps 2 and 4 are the named hypotheses.

**Lemma 7.9.7 (the wild value group; Lemma 7.2.1, part 1, and Corollary 7.5.23, part 1).** Let $V$ be a valuation ring of $K$ with rational rank $r$, and let no $r$ elements of $\Gamma_F$ be independent modulo $p$.

1. $\Gamma_F$ is not finitely generated.
2. If $k \subseteq K$ has the characteristic $p$, then $p$ is a prime.

Status: proved in Lean on `main`.

Lean: `Singularity.T3Assembly.not_finite_of_wild` (part 1) and `Singularity.T3Assembly.prime_of_wild` (part 2), with `Singularity.T3Assembly.exists_isIndependentModP_zero` (on `main`, tamnd/singularity-lean#720). Part 1 uses `Singularity.isIndependentModP_of_linearEquiv` in the module `TameCorankOne` (on `main`).

*Proof.* (1) Assume that $\Gamma_F$ is finitely generated. It has no torsion and the rational rank $r$, so there is an isomorphism $e : \Gamma_F \to \mathbb{Z}^r$. Let $g_i = e^{-1}(\epsilon_i)$, where $\epsilon_i$ is the $i$-th standard basis vector. If $\sum_i c_ig_i = ph$, then $e$ gives $(c_1, \dots, c_r) = p\,e(h)$, so $p \mid c_i$ for each $i$. So $g_1, \dots, g_r$ are independent modulo $p$, which contradicts the hypothesis. (2) The characteristic of a field is $0$ or a prime. Let it be $0$. The rational rank is $r$, so there are $g_1, \dots, g_r \in \Gamma_F$ that are linearly independent over $\mathbb{Z}$. Independence modulo $0$ asks: each relation $\sum_i c_ig_i = 0 \cdot h = 0$ has $0 \mid c_i$, that is $c_i = 0$. This is linear independence. So the $g_i$ are independent modulo $0$, which contradicts the hypothesis. $\square$

**Proposition 7.9.8 (HR in the wild case from the two cases of $d$; Theorem 6.11.10, part 4, the case split).**

1. `HRSmall p r` and `HRLarge p r` give `HRWild p r`.
2. `T3Hypotheses p r` gives `HRWild p r`.

Status: proved in Lean from the named hypotheses, on `main`.

Lean: `Singularity.T3Assembly.hrWild_of_hrSmall_of_hrLarge` (part 1) and `Singularity.T3Assembly.hrWild_of_hypotheses` (part 2) (on `main`, tamnd/singularity-lean#720).

*Proof.* (1) Let $(k, K, V)$ be wild with $\Omega$ and $W$. Either `IsAnalyticCompletion p r V` holds or it does not. In the first case `HRLarge` gives HR($K$), and in the second case `HRSmall` gives HR($K$). (2) The field `hrLarge` applied to the field `stepByPthRoot` gives `HRLarge p r`. Part 1 with the field `hrSmall` gives `HRWild p r`. $\square$

The case split in part 1 uses the law of the excluded middle. So the proof uses the axiom `Classical.choice` of Lean. This is standard in Mathlib, and it is the reason why `Classical.choice` appears in the axiom check below.

**Proposition 7.9.9 (M and local uniformization go up inside the henselization; Lemmas 3.45.8, 7.5.5 and 7.5.37).** Let $(k, K, V)$ be as in Definition 7.9.1 without the wild condition, with $\Omega$ and $W$. Let $x_1, \dots, x_r, t \in K$, let $E = k(x, t)$, and let $K \subseteq E^h$ in $\Omega$.

1. If $E$ has the property M for the restriction of $V$, then $K$ has the property M for $V$.
2. If the restriction of $V$ to $E$ has local uniformization, then $V$ has local uniformization.

Status: proved in Lean on `main`. The two steps that it joins were on `main` before #720.

Lean: `Singularity.T3Assembly.hasPropertyM_of_le_henselization` (part 1) and `Singularity.T3Assembly.hasLocalUniformization_of_le_henselization` (part 2) (on `main`, tamnd/singularity-lean#720). The steps are `Singularity.T2Assembly.finite_separable_dense_of_le_henselization`, `Singularity.T2Assembly.exists_valuation_sub_lt`, `Singularity.T2Transfer.hasPropertyM_of_denseSubfield` and `Singularity.T1EtaleLift.hasLocalUniformization_of_denseSubfield` (on `main`).

*Proof.* The field $E$ is dense in $E^h$ (Lemma 4.5.1; in Lean `exists_valuation_sub_lt`). The theorem `finite_separable_dense_of_le_henselization` uses this and $K \subseteq E^h$ to prove three facts: $K | E$ is finite, $K | E$ is separable, and $E$ is dense in $K$. This is the direction from left to right of Lemma 7.5.7. (1) The transfer `hasPropertyM_of_denseSubfield` (Theorem 5.10.3, which is Lemma 3.45.8 in this case) moves M from $E$ to $K$ along a finite separable extension in which $E$ is dense. (2) The étale lift `hasLocalUniformization_of_denseSubfield` moves local uniformization from $E$ to $K$ under the same conditions. It uses an étale generator of $K$ over $E$, and not Lemma 7.5.4. $\square$

**Proposition 7.9.10 (HR gives M and local uniformization; Proposition 3.50.7 and Lemma 3.45.6).** Let $p$ be a prime, and assume `RationalM p r`. Let $(k, K, V)$ be as in Definition 7.9.1 without the wild condition, with $\Omega$ and $W$. Let $\Gamma_F$ be not finitely generated, and let HR($K$) hold. Then $K$ has the property M for $V$, and $V$ has local uniformization.

Status: proved in Lean from the named hypothesis `RationalM`, on `main`. This is the step from statement 3 to statement 1 of Theorem 7.5.36 (Proposition 3.50.7), with Lemma 7.5.3.

Lean: `Singularity.T3Assembly.hasPropertyM_of_hasRationalHenselianSubfield` and `Singularity.T3Assembly.hasLocalUniformization_of_hasRationalHenselianSubfield` (on `main`, tamnd/singularity-lean#720). Lean proves `RationalM` (`Singularity.T3RankOneDefectless.rationalM_holds`), and `Singularity.T3Main.hasPropertyM_of_hasRationalHenselianSubfield_holds` and `Singularity.T3Main.hasLocalUniformization_of_hasRationalHenselianSubfield_holds` (tamnd/singularity-lean#2974) state the proposition with it supplied, with no named hypothesis.

*Proof.* HR($K$) gives $x$ and $t$ with $K \subseteq E^h$ for $E = k(x, t)$. As in the proof of Proposition 7.9.9, $K | E$ is finite. `RationalM` gives M($E$). Proposition 7.9.9, part 1, gives M($K$). Lemma 7.5.3 (`hasLocalUniformization_of_hasPropertyM`, tamnd/singularity-lean#683, on `main`) gives local uniformization. $\square$

The Lean proof of local uniformization goes through M. It does not use the direct route of Corollary 7.5.39, which needs Proposition 7.5.38, and Proposition 7.5.38 is not in Lean.

**Theorem 7.9.11 (Target T3 from the four named hypotheses; Problem 6.1.2 and Theorem 7.1.3).** Let $p$ and $r$ be natural numbers. Then `T3Hypotheses p r` gives `PropertyMWildCorankOne p r` and `LocalUniformizationWildCorankOne p r`.

Status: proved in Lean from the named hypotheses, on `main`. Alone, this is not a proof of Target T3. The hypotheses are not proved at this commit, and later Lean work proves them (tamnd/singularity-lean#1065). The field `stepByPthRoot` is (UP$_m$), which has a written proof in Theorem 7.14.1, part 2, and later Lean work proves it (tamnd/singularity-lean#1035).

Lean: `Singularity.T3Assembly.propertyMWildCorankOne_of_hypotheses` and `Singularity.T3Assembly.localUniformizationWildCorankOne_of_hypotheses` (on `main`, tamnd/singularity-lean#720), through `Singularity.T3Assembly.propertyMWildCorankOne_of_hrWild` and `Singularity.T3Assembly.localUniformizationWildCorankOne_of_hrWild`.

*Proof.* Let $(k, K, V)$ satisfy the hypotheses of Definition 7.9.1. Let $\Omega$ be the algebraic closure of $K$ that Mathlib constructs (`AlgebraicClosure K`). There is a valuation ring $W$ of $\Omega$ with $W \cap K = V$ (`ValuationSubring.exists_comap_eq`). So the data are in the setting `IsT2Setting r k K Ω V W` of Target T2.

Step 1, the value group. Lemma 7.9.7 shows that $p$ is a prime and that $\Gamma_F$ is not finitely generated.

Step 2, HR. Proposition 7.9.8, part 2, gives `HRWild p r`, so HR($K$) holds for $\Omega$ and $W$. This step uses the fields `hrSmall`, `stepByPthRoot` and `hrLarge`.

Steps 3 to 6, from HR to M and local uniformization. Proposition 7.9.10 with the field `rationalM` gives M($K$) and local uniformization. $\square$

Compare this proof with the proof of Theorem 7.1.3. Part 1 of Theorem 7.1.3 is the field `hrSmall`. Part 2 is the field `hrLarge` applied to `stepByPthRoot`. Part 3 is Proposition 7.9.10, for the case where $\Gamma_F$ is not finitely generated. This case covers each wild field, by Lemma 7.9.7. Part 4 of Theorem 7.1.3, the converse, is not in Lean. So Lean has the direction from (UP$_m$) to T3($m$) of Corollary 7.1.5, and only together with the other three fields.

**Corollary 7.9.12 (the case $d \le m$ and the class of all valuations; Corollary 7.3.14 and Theorem 7.3.12).**

1. Assume `RationalM p r` and `HRSmall p r`. Let $(k, K, V)$ be wild, and let `IsAnalyticCompletion p r V` be false. Then $K$ has the property M for $V$, and $V$ has local uniformization. This part does not use (UP$_m$).
2. The statement of Target T2 for local uniformization and `T3Hypotheses p r` give local uniformization for each $(k, K, V)$ of Definition 7.9.1 without the wild condition.
3. The statement of Target T1, the hypotheses `T2Hypotheses p r` of Target T2 and `T3Hypotheses p r` give local uniformization and the property M for each $(k, K, V)$ of Definition 7.9.1 without the wild condition.

Status: proved in Lean from the named hypotheses, on `main`. No part is a proof of Target T2 or Target T3.

Lean: `Singularity.T3Assembly.localUniformization_of_pDegree_le` (part 1), `Singularity.T3Assembly.localUniformization_of_tame_of_hypotheses` (part 2), `Singularity.T3Assembly.localUniformization_of_t2Hypotheses_of_t3Hypotheses` and `Singularity.T3Assembly.propertyM_of_t2Hypotheses_of_t3Hypotheses` (part 3) (on `main`, tamnd/singularity-lean#720).

*Proof.* (1) As in the proof of Theorem 7.9.11, with `HRSmall` in place of Proposition 7.9.8. (2) Split on the wild condition. If it is false, the field is tame, and Target T2 applies. If it is true, Theorem 7.9.11 applies. In Lean this split is `localUniformization_of_tame_of_wild` in the module `TameCorankOne` (on `main`). (3) The statement of Target T1 and `T2Hypotheses p r` give the statement of Target T2 (`localUniformizationTameCorankOne_of_hypotheses` and `propertyMTameCorankOne_of_hypotheses` in the module `T2Assembly`, on `main`). Then part 2 applies, and for M the same split with `propertyM_of_tame_of_wild` in the module `TameCorankOne` (on `main`, tamnd/singularity-lean#720). $\square$

Part 1 is the Lean form of Theorem 7.1.3, part 1, followed by part 3, for the wild fields. Corollary 7.3.14 also gives a good ring, and Lean does not. The module `T3Assembly` takes the statement of Target T1 as a hypothesis in part 3. For a prime $p$ it is the theorem `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` on `main` (Section 4.8). The module does not import it, to keep the file small. For a prime $p$ the statement of Target T2 is also a theorem: `Singularity.T2Proof.localUniformizationTameCorankOne_holds` and `Singularity.T2Proof.propertyMTameCorankOne_holds` (tamnd/singularity-lean#698, Section 5.18), as results of this project. So for a prime $p$ the hypotheses on Target T2 in parts 2 and 3 are proved, and part 2 reduces local uniformization for these valuations to `T3Hypotheses p r`, that is to Target T3. `Singularity.T3Main.t3Hypotheses_holds` (tamnd/singularity-lean#1065) proves `T3Hypotheses p r` with no named hypothesis.

### The criterion of the step on main

The module `T3StepCriterion` (tamnd/singularity-lean#690, on `main`) proves a part of Section 7.4 that does not depend on (UP$_m$). Besides Proposition 7.9.3 it proves these statements. In each, $k$ is perfect of characteristic $p$, and $p$ is a prime.

- Proposition 7.4.28, part 1: if $\sigma$ is an automorphism of $\mathbb{F}$ over $k$ that keeps $v$, then $\sigma(c)$ is good if and only if $c$ is good (`isGoodElement_algEquiv_iff`, a case of `isGoodElement_map_iff`).
- Proposition 7.4.28, part 3: if $c$ and $c'$ are not $p$-th powers, then $\mathbb{F}^p(c) = \mathbb{F}^p(c')$ if and only if $\mathbb{F}(c^{1/p}) = \mathbb{F}(c'^{1/p})$ (`adjoin_eq_adjoin_iff`). Goodness depends only on this field (`isGoodElement_iff_of_pthPowerAdjoin_eq` in `StepByPthRoot`), and $a^pc + b^p$ is good if and only if $c$ is good, for $a \ne 0$ (`isGoodElement_pow_mul_add_pow_iff` in `StepByPthRoot`).
- Proposition 7.4.28, part 4: an entry $\zeta_j$ of a rational coordinate system that is not a $p$-th power is good (`isGoodElement_coordinate`). The handbook gets "not a $p$-th power" from completeness. Lean takes it as a hypothesis.
- Lemma 7.4.29, parts 2 and 3, without the claim that $c$ is good: `valuation_sub_pow_le`, `exists_valuation_sub_pow_lt` and the dichotomy `forall_valuation_sub_pow_le_iff`. The last says that $b$ gives the largest value $\nu(c - b^p)$ if and only if $\nu(c - b^p) \notin p\Gamma$.
- Proposition 6.12.1, part 1: after a purely inseparable step $L | \mathbb{F}$ with a finite index of value groups, $[\Gamma : p\Gamma] = [\Gamma' : p\Gamma']$ (`relIndex_valueGroup_eq`).

The module does not prove parts 2, 5 and 6 of Proposition 7.4.28, part 1 of Lemma 7.4.29, part 2 of Proposition 6.12.1, Theorem 7.4.27 or (UP$_m$). A later module, `T3StepFiniteGeneration` (tamnd/singularity-lean#834), proves part 2 of Proposition 6.12.1 and (UP$_m$) for every $m$ when the value group is finitely generated, by the theorem `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds`, with Target T1 in the place of Theorem 5.1.1 (Section 7.12, Proposition 7.12.27). The next part lists the parts of Proposition 7.4.28 and Lemma 7.4.29 that the module `T3CompletionDegree` proves. Later Lean work proves part 2 of Proposition 7.4.28, and part 6 with one radius (tamnd/singularity-lean#863). Part 5 and Theorem 7.4.27 are not in Lean. The module `T3NonFGAssembly` (tamnd/singularity-lean#1025) proves (UP$_m$) for every $m$ with the one named hypothesis `LimitStepFactsRF`, and the module `T3StepByPthRootProof` (tamnd/singularity-lean#1035) removes this hypothesis (Section 7.12, "The proof in Lean").

### The completion on main

The module `T3CompletionDegree` (tamnd/singularity-lean#709, on `main`) proves the first facts of Section 7.2 on the completion. A valued field there is a field with a valuation with values in the nonnegative real numbers that is not trivial, so the valuation has rank one. The completion of $F$ is `UniformSpace.Completion F` of Mathlib. In each statement $p$ is a prime, and the field has the characteristic $p$.

- Lemma 7.2.2, part 1: in a complete field $N$, the field $N^p$ is closed and complete (`isClosed_pthPowers`, `completeSpace_pthPowers`).
- Lemma 7.2.2, part 2, in the form of a span: let $E$ be dense in a complete field $N$. If a finite set spans $E$ over $E^p$, then its image spans $N$ over $N^p$ (`span_image_eq_top`).
- Lemma 7.2.3, parts 1 and 2, in the form of a bound: if $[F : F^p]$ is finite, then $[\hat F : \hat F^p]$ is finite and $[\hat F : \hat F^p] \le [F : F^p]$ (`pDegree_completion_le`). For $[F : F^p] = p^{m+1}$ this is the bound $d \le m + 1$ (`pDegree_completion_le_of_isAnalyticRegime`).
- Lemma 7.2.7, in multiplicative form, for the family of the monomials $b^\alpha$ (`exists_valuation_sub_pow_le`). The equivalence of norms in its proof is `exists_valuation_coeff_le`.
- Proposition 7.4.28, part 2, the first claim: $\mathbb{F}^p$ is closed in $\mathbb{F}$ (`isClosed_pthPowers`).
- Proposition 7.4.28, part 6, and Lemma 7.4.29, part 1, with some bound in place of the constant $C_c$. If $c$ is not a $p$-th power in a complete field, then the values $\nu(c - b^p)$ have an upper bound (`exists_pos_le_valuation_sub_pow`). If $c'$ is nearer to $c$ than this bound, then $\nu(c' - b^p) = \nu(c - b^p)$ for each $b$ (`valuation_sub_pow_eq_of_lt`).

The module does not prove part 3 of Lemma 7.2.2, the claim of Lemma 7.2.3, part 2, on the maximal $p$-independent subfamilies, part 3 of Lemma 7.2.3 ($s \le d$), the other results of Section 7.2, or the claims of Proposition 7.4.28, part 2, on the automorphisms. Later Lean work proves these claims of part 2 (tamnd/singularity-lean#863), Theorem 7.2.15 for $d = m + 1$ (tamnd/singularity-lean#866, tamnd/singularity-lean#870, tamnd/singularity-lean#889), and Proposition 7.2.14 and the other direction of Theorem 7.2.15 (tamnd/singularity-lean#941, tamnd/singularity-lean#942). It also proves Lemma 7.2.2, part 3, and Lemma 7.2.3 in full (tamnd/singularity-lean#734), Remark 7.2.20 and the first step of Corollary 7.2.18 (tamnd/singularity-lean#736), Lemma 7.2.8 and Theorem 7.2.9 (tamnd/singularity-lean#789), Lemma 7.2.10 and Proposition 7.2.11 (tamnd/singularity-lean#800), and Theorem 7.2.12 and Corollary 7.2.13 (tamnd/singularity-lean#811). No theorem links `UniformSpace.Completion F` to the field $L$ of `IsAnalyticCompletion`.

### The table

The table lists each numbered statement of Sections 7.1 to 7.5 that has a Lean counterpart. "Defined on `main`" and "proved on `main`" refer to commit 363d9b0, the merge commit of tamnd/singularity-lean#720. "Named hypothesis" means a field or a premise of the module `T3Assembly`, with no Lean proof. "Not in Lean" means that the part has no Lean counterpart.

| Handbook statement | Lean name | Status |
|---|---|---|
| Definition 7.1.1, the Setting, $s < m$, M($F$) | `T2Assembly.IsT2Data`, `IsIndependentModP`, `HasPropertyM` | defined on `main` |
| Definition 7.1.1, HR($F$), $d = m + 1$ | `T3Assembly.HasRationalHenselianSubfield`, `T3Assembly.IsAnalyticCompletion` | defined on `main` (#720); $s$ and $d$ as numbers not in Lean |
| Definition 7.1.2, part 1, T3($m$) | `LocalUniformizationWildCorankOne`, `PropertyMWildCorankOne` (#720) | stated on `main`; proved later from the one named hypothesis `TemkinTypeFourSplit p` (tamnd/singularity-lean#1042), and then with no named hypothesis (tamnd/singularity-lean#1065) |
| Definition 7.1.2, parts 2 and 3 | `IsRationalCompleteField`, `IsAnalyticRegime`, `StepByPthRootProblem` | defined on `main`; (UP$_m$) not in Lean at this commit, and proved later (tamnd/singularity-lean#1035) |
| Theorem 7.1.3, part 1 | `T3Assembly.HRSmall` | named hypothesis |
| Theorem 7.1.3, part 2 | `T3Assembly.HRLargeOfStep` | named hypothesis |
| Theorem 7.1.3, part 3, $\Gamma_F$ not finitely generated | `T3Assembly.hasPropertyM_of_hasRationalHenselianSubfield`, `T3Assembly.hasLocalUniformization_of_hasRationalHenselianSubfield` | proved on `main` (#720) from the named hypothesis `RationalM` |
| Theorem 7.1.3, part 4 | none | not in Lean |
| Theorem 7.1.3, last claim | `T3Assembly.localUniformizationWildCorankOne_of_hypotheses`, `T3Assembly.propertyMWildCorankOne_of_hypotheses` | proved on `main` (#720) from `T3Hypotheses` |
| Corollary 7.1.5, (UP$_m$) gives T3($m$) | the same two theorems | proved on `main` (#720), with three more named hypotheses; the converse not in Lean |
| Lemma 7.2.1, part 1 | `T3Assembly.not_finite_of_wild` | proved on `main` (#720); part 2 not in Lean |
| Lemma 7.2.2, parts 1 and 2 | `T3CompletionDegree.isClosed_pthPowers`, `completeSpace_pthPowers`, `span_image_eq_top` | proved on `main` (#709); part 3 not in this module |
| Lemma 7.2.3, the bound of parts 1 and 2 | `T3CompletionDegree.pDegree_completion_le`, `pDegree_completion_le_of_isAnalyticRegime` | proved on `main` (#709); the maximal subfamilies and part 3 not in Lean |
| Lemma 7.2.7 | `T3CompletionDegree.exists_valuation_sub_pow_le`, `exists_valuation_coeff_le` | proved on `main` (#709), in multiplicative form |
| Lemma 7.3.9, the step in the value group | `exists_linearIndependent_add_nsmul_real` | proved on `main`; the step in the field not in Lean |
| Theorem 7.3.12 | `T3Assembly.HRSmall` | named hypothesis; later proved as `T3CaseDAtMostM.caseDAtMostM` (#882); the bridge to `HRSmall` (Theorem 7.3.22) is #945, with the named hypothesis `CompletionIsAlgClosed` |
| Corollary 7.3.14, wild fields | `T3Assembly.localUniformization_of_pDegree_le` | proved on `main` (#720) from `RationalM` and `HRSmall`; the good ring not in Lean |
| Definition 7.4.8 | `IsRationalCoordinateSystem`; `T3StepCriterion.isRationalCoordinateSystem_map_iff` | defined on `main`; transport proved on `main` (#690) |
| Definition 7.4.26, part 1 | `StepByPthRootStatement`; `T3StepCriterion.stepByPthRootStatement_iff` | defined on `main`; the equivalence proved on `main` (#690); part 2 not in Lean |
| Theorem 7.4.27, part 4 | `T3Assembly.HRLargeOfStep`; `T3Assembly.hrWild_of_hrSmall_of_hrLarge` | named hypothesis; the case split proved on `main` (#720); parts 1 to 3 not in Lean |
| Proposition 7.4.28, parts 1, 3 and 4 | `T3StepCriterion.isGoodElement_iff`, `isGoodElement_algEquiv_iff`, `adjoin_eq_adjoin_iff`, `isGoodElement_iff_of_pthPowerAdjoin_eq`, `isGoodElement_pow_mul_add_pow_iff`, `isGoodElement_coordinate` | proved on `main` (#690); parts 2 and 6 in the next row; part 5 not in Lean; later Lean work proves all of part 2, and part 6 with one radius (#863) |
| Proposition 7.4.28, part 2, first claim, and part 6 | `T3CompletionDegree.isClosed_pthPowers`, `exists_pos_le_valuation_sub_pow`, `valuation_sub_pow_eq_of_lt` | proved on `main` (#709), part 6 with some bound in place of $C_c$; the rest of part 2 not in Lean |
| Lemma 7.4.29, parts 1 to 3 | `T3CompletionDegree.exists_pos_le_valuation_sub_pow` (part 1); `T3StepCriterion.valuation_sub_pow_le`, `exists_valuation_sub_pow_lt`, `forall_valuation_sub_pow_le_iff` (parts 2 and 3) | proved on `main`, part 1 (#709) with some bound in place of $C_c$, parts 2 and 3 (#690) without "$c$ is good"; part 4 not in Lean |
| Proposition 7.4.30, part 4, first claim | `relIndex_valueGroup_eq_one_or_eq` (Volume 5, Lemma 4.6.4, part 2) | proved on `main`; the rest not in Lean |
| Definition 7.5.1 | `IsState`, `IsMonomial`, `DividesIn`, `IsTotallyOrderedByDivisibility`, `IsLaterState`, `HasPropertyM` | defined on `main` |
| Lemma 7.5.3 | `hasLocalUniformization_of_hasPropertyM` | proved on `main` (#683) |
| Lemma 7.5.5 | `T2Transfer.hasPropertyM_of_denseSubfield` with `T2Assembly.finite_separable_dense_of_le_henselization`; `T3Assembly.hasPropertyM_of_le_henselization` | proved on `main`; the joined form proved on `main` (#720) |
| Lemma 7.5.7, from left to right | `T2Assembly.finite_separable_dense_of_le_henselization` | proved on `main`; the converse not in Lean |
| Corollary 7.5.23, part 1 | `T3Assembly.not_finite_of_wild` | proved on `main` (#720); part 2 not in Lean |
| Theorem 7.5.30 | `T3Assembly.RationalM` | named hypothesis; Proposition 7.5.29 not in Lean; later Lean work proves M($E$) in rank one from `LimitStepFacts` (#881), and `RationalM` from `LimitStepFacts` for Setting RF (box R1, #950); box L1 (Lemma 7.5.45, #991) gives `RationalM` from `AbhyankarDefectless`, which box L2 proves in rank one (#993) |
| Theorem 7.5.36, step from 3 to 1 | `T3Assembly.hasPropertyM_of_hasRationalHenselianSubfield` | proved on `main` (#720) from `RationalM`; the other steps not in Lean |
| Lemma 7.5.37 | `T1EtaleLift.hasLocalUniformization_of_denseSubfield` with `T2Assembly.finite_separable_dense_of_le_henselization`; `T3Assembly.hasLocalUniformization_of_le_henselization` | proved on `main`; the joined form proved on `main` (#720) |
| Corollary 7.5.39 | `T3Assembly.hasLocalUniformization_of_hasRationalHenselianSubfield` | proved on `main` (#720), through M and `RationalM`, not by the direct route |

These statements of Sections 7.1 to 7.5 have no Lean counterpart: Remark 7.1.4, the results of Section 7.2 other than Lemmas 7.2.1, 7.2.2, 7.2.3 and 7.2.7, the results of Section 7.3 other than Lemma 7.3.9, Theorem 7.3.12 and Corollary 7.3.14, Theorem 7.4.9, Theorem 7.4.19, Corollary 7.4.31, and in Section 7.5 Lemmas 7.5.4 and 7.5.6, Corollary 7.5.8, the key polynomial machinery, Proposition 7.5.29 and Proposition 7.5.38. Later Lean work proves some of them. The next part lists it.

### Later Lean work on the inputs

The table above describes commit 363d9b0. Later pull requests of tamnd/singularity-lean prove large parts of the inputs of the fields `rationalM`, `hrSmall` and `hrLarge`, and parts of the route to (UP$_m$) of Section 7.12. They do not change `T3Assembly`. tamnd/singularity-lean#1025 proves the field `stepByPthRoot` from the one named hypothesis `LimitStepFactsRF`, and tamnd/singularity-lean#1035 proves it with no named hypothesis. The bullets below give the state of each field. The Lean lines of Sections 7.2 to 7.5, 7.11 and 7.12 and of Sections 6.7 and 6.12 give the theorem names. The checklist of the milestone tamnd/singularity-lean#673 gives the boxes. This list groups the pull requests by field.

- The field `rationalM` (box B2, done). The chain structures of Section 5.13 without monomial data modulo $p$ are tamnd/singularity-lean#868, and the step of the charts is tamnd/singularity-lean#879. The elementary chain of key polynomials and the three cases of Proposition 7.5.19 are tamnd/singularity-lean#878. `Singularity.T3RFKeyChain.hasPropertyM_of_not_fg` (tamnd/singularity-lean#881) proves the claim M($E$) of Theorem 7.5.30 for a valuation of rank one, with Lemma 7.5.20 in rank one. Its only named hypothesis is `Singularity.T3CaseAInfinite.LimitStepFacts`, which is part 4 of Lemma 7.5.45 for Setting RF. Proposition 7.5.44 writes the step from Theorem 7.5.30 to `RationalM`: the elements $x, t$ are algebraically independent, and the value group of $E$ has a finite index in $\Gamma_F$, so it is not finitely generated. Its Lean proof is box R1 of tamnd/singularity-lean#673, done in tamnd/singularity-lean#950: `Singularity.T3RationalMProof.rationalM_of_limitStepFactsRF` proves `RationalM` from `LimitStepFacts` for Setting RF, and `IsT2Data` gives rank one, so Lemma 7.5.20 in higher rank is not needed. Box L1 of tamnd/singularity-lean#673, Lemma 7.5.45, is done: `Singularity.T3LimitStepRF.rationalM_of_defectlessRF` (tamnd/singularity-lean#991) proves `RationalM` from the named hypothesis `Singularity.T3QuotedInputs.AbhyankarDefectless`, the defectless henselization of Corollary 5.12.4, part 1. Box L2 proves `AbhyankarDefectless` for an archimedean value group, `Singularity.T3MonomialBaseDefectless.abhyankarDefectless_of_mulArchimedean` (tamnd/singularity-lean#993, with tamnd/singularity-lean#977 and tamnd/singularity-lean#987). The case of higher rank stays the named hypothesis `AbhyankarDefectlessHigherRank`, and the field does not need it. `Singularity.T3RankOneDefectless.abhyankarDefectlessRankOne_holds` and `Singularity.T3RankOneDefectless.limitStepFactsRF_holds` (tamnd/singularity-lean#1013) prove the rank one case, and `Singularity.T3RankOneDefectless.rationalM_holds` (tamnd/singularity-lean#1013) proves `RationalM p r` with no named hypothesis. So the field `rationalM` is discharged in Lean.
- The field `hrSmall` (box B4, done). `Singularity.T3CaseDAtMostM.caseDAtMostM` (tamnd/singularity-lean#882) proves Theorem 7.3.12, and `Singularity.T3NoInseparableDefect.noInseparableDefect` (tamnd/singularity-lean#908) proves Corollary 7.3.13. They have no named hypothesis. They take a complete algebraically closed field $\Omega$ with ordinary hypotheses. The inputs of box B4 are Lemma 7.3.1 and part 1 of Theorem 7.3.4 (tamnd/singularity-lean#754), Lemma 7.3.3 and Theorem 7.3.4 (tamnd/singularity-lean#796, tamnd/singularity-lean#817, tamnd/singularity-lean#824), Lemma 7.3.6 and steps of Proposition 7.3.7 and Lemma 7.3.10 (tamnd/singularity-lean#818), Proposition 7.3.7 (tamnd/singularity-lean#836), Lemmas 7.3.9 and 7.3.10 (tamnd/singularity-lean#843), and the link between the completion of Mathlib and the closure in $\Omega$ (tamnd/singularity-lean#858). The inputs of box B5, the bound $d \le m$ for a field in $C_z$, are Lemma 7.2.8 and Theorem 7.2.9 (tamnd/singularity-lean#789), Lemma 7.2.10 and Proposition 7.2.11 (tamnd/singularity-lean#800), and Theorem 7.2.12 and Corollary 7.2.13 (tamnd/singularity-lean#811). The bridge from these theorems to the named hypothesis `HRSmall` is Theorem 7.3.22, with Lemma 7.3.17 and Propositions 7.3.19 and 7.3.21. Its Lean proof is the boxes B3a, B6a, B6b and B6d of tamnd/singularity-lean#673, in tamnd/singularity-lean#945. There `Singularity.T3HRSmall.hrSmall` proves `HRSmall` from the named hypothesis `CompletionIsAlgClosed`, the algebraic closedness of the completion (Proposition 7.3.18). `Singularity.T3CompletionAlgClosed.completionIsAlgClosed_holds` (tamnd/singularity-lean#997) proves `CompletionIsAlgClosed`, and `Singularity.T3CompletionAlgClosed.hrSmall_holds` (tamnd/singularity-lean#997) proves `HRSmall p r` with no named hypothesis. So the field `hrSmall` is discharged in Lean.
- The field `hrLarge` (boxes B3, B6, B7.2 and B8, done; the last named hypothesis is removed in tamnd/singularity-lean#1065). Theorem 7.2.15 for $d = m + 1$ and Corollary 7.2.16, parts 1 and 3, are tamnd/singularity-lean#866, tamnd/singularity-lean#870 and tamnd/singularity-lean#889. Proposition 7.2.14 is tamnd/singularity-lean#941, and the direction "bounded implies $d = m + 1$" of Theorem 7.2.15 is tamnd/singularity-lean#942. Proposition 7.4.28, part 2, and part 6 with one radius are tamnd/singularity-lean#863. Box B6, the rational complete fields, is Theorem 7.4.5 and Lemma 7.4.4, part 1 (tamnd/singularity-lean#775), Lemma 7.4.10 and the first claims of Corollary 7.4.7 (tamnd/singularity-lean#778, tamnd/singularity-lean#807, tamnd/singularity-lean#845), Theorems 7.4.2 and 7.4.9 and the last step of Corollary 7.4.7 (tamnd/singularity-lean#799, tamnd/singularity-lean#847), Lemmas 7.4.3 and 7.4.4 (tamnd/singularity-lean#821, tamnd/singularity-lean#848), and Lemma 7.4.1 in the cases that Lemma 7.4.10 uses (tamnd/singularity-lean#845). Theorem 7.4.2, part 3, and Corollary 7.2.16, part 2, for each $d$ are in the module `T3DenseRationalAll` (tamnd/singularity-lean#973), with the named hypothesis `CompletionIsAlgClosed`. For box B8, Proposition 7.4.23 is tamnd/singularity-lean#774, Lemma 7.4.21 is tamnd/singularity-lean#779 and tamnd/singularity-lean#794, Lemma 7.4.12, parts 2 to 5, and Proposition 7.4.22 are tamnd/singularity-lean#794 and tamnd/singularity-lean#832, and the first claim of Corollary 7.4.20 is tamnd/singularity-lean#859. Theorems 7.4.13 and 7.4.14 are the named hypotheses `TemkinSplitDisc` and `KnafKuhlmannTrivialBase` (tamnd/singularity-lean#849), and the fact (A1) is tamnd/singularity-lean#853. Box L3 derives `KnafKuhlmannTrivialBase` from `AbhyankarDefectless` (tamnd/singularity-lean#974), and `Singularity.T3MonomialBaseDefectless.knafKuhlmannTrivialBase_of_higherRank` (tamnd/singularity-lean#993) derives it from `AbhyankarDefectlessHigherRank`, a case of [Kuh10, Theorem 1.1]. Fact (F2) for a complete field of rank one is tamnd/singularity-lean#892, and the lemma of Krasner is tamnd/singularity-lean#893. Proposition 7.4.15 under the named hypothesis `TemkinSplitDisc` is tamnd/singularity-lean#873, Lemma 7.4.16 is tamnd/singularity-lean#896, and Lemma 7.4.17 under the named hypothesis `KnafKuhlmannTrivialBase` is tamnd/singularity-lean#871. Proposition 7.4.18 is in Lean in full under the named hypothesis `KnafKuhlmannTrivialBase` (tamnd/singularity-lean#916). Its Step 1 is tamnd/singularity-lean#907. Steps 2 and 6 are tamnd/singularity-lean#912, which also proves Lemma 3.45.11 and Lemma 3.52.1, parts 0, 2 and 4, for henselizations in $\Omega$. Steps 3 and 4 are tamnd/singularity-lean#913. The perturbation step of Theorem 7.4.19 is tamnd/singularity-lean#875, and the step from statement 2 to statement 1 of Proposition 7.4.25 is tamnd/singularity-lean#877. Theorem 7.4.19 in the case $d = m + 1$ is `Singularity.T3BaseChangeSplit.hrWith_fieldFn_of_temkin` (tamnd/singularity-lean#928), with the step from the data of Proposition 7.4.15 in tamnd/singularity-lean#923. Proposition 7.4.25 in full is `Singularity.T3HRCriterionSplit.hr_tfae` (tamnd/singularity-lean#929). The second claim of Corollary 7.4.20 is tamnd/singularity-lean#876. In box B3, Theorem 3.52.6 is `Singularity.T3PerturbGenerators.perturbationOfGenerators_holds` (tamnd/singularity-lean#935), with the first claim and Lemma 3.52.5, part 3, in tamnd/singularity-lean#932 and the rigidity step in tamnd/singularity-lean#934, and Lemma 3.52.8, parts 2 and 3, is tamnd/singularity-lean#931. So the statement `PerturbationOfGenerators` is proved in Lean, with no named hypothesis. The theorems of box B8 keep it as a parameter, and `perturbationOfGenerators_holds` gives it. The module `T3PerturbDischarged` (tamnd/singularity-lean#943) states Theorem 7.4.19 for $d = m + 1$ and Proposition 7.4.25 with it supplied. Their other named hypotheses are `TemkinSplitDisc` and `KnafKuhlmannTrivialBase`, which are quoted. `TemkinSplitDisc` is false as stated, because it does not ask that $k \subseteq K$ (Remark 7.4.50). Its correction `TemkinSplitDiscOver` and the same proofs under it are tamnd/singularity-lean#1005, and the proof of `HRLargeOfStep` under `TemkinSplitDiscOver` and `KnafKuhlmannTrivialBase` is tamnd/singularity-lean#1006. Lemma 7.4.1, part 3, Theorem 7.4.27, part 2, in the Frobenius form, and the proof of Theorem 7.4.27, part 4, from it are boxes B7a to B7c of tamnd/singularity-lean#673 (tamnd/singularity-lean#963, tamnd/singularity-lean#1006). This proof does not use part 5 of Proposition 7.4.28. `Singularity.T3RankOneDefectless.knafKuhlmannTrivialBaseRankOne_holds` (tamnd/singularity-lean#1013) proves Theorem 7.4.14 in rank one with no named hypothesis, and `Singularity.T3RankOneDefectless.hrLargeOfStep_of_temkinOver_holds` (tamnd/singularity-lean#1013) proves `HRLargeOfStep p r` from the one named hypothesis `TemkinSplitDiscOver p`. Box K1 of tamnd/singularity-lean#673 is done: `Singularity.T3SplitDiscOfTypeFour.temkinSplitDiscOver_of_typeFour` (tamnd/singularity-lean#1038) proves `TemkinSplitDiscOver p` from `TemkinTypeFourSplit p`, by Theorem 7.4.47, part 2, and Remark 7.4.49. So the field `hrLarge` is discharged in Lean up to the named hypothesis `TemkinTypeFourSplit p`, which is Theorem 7.13.36, and `Singularity.T3Main.temkinSplitDiscOver_holds` (tamnd/singularity-lean#1065) removes this hypothesis.
- The field `stepByPthRoot` (box B9.6, done). For a value group that is not finitely generated, the boxes D2 and D9 of the route of Section 7.12 are complete. Box D2 adds Step 4 of Case 1 of Theorem 6.7.4 (tamnd/singularity-lean#869) and the regularity claims of Step 5 (tamnd/singularity-lean#888). Box D9 adds the relative $p$-bases and the set $A$ (tamnd/singularity-lean#883), the line over the power series ring (tamnd/singularity-lean#904) and the ideal $J$ with the equivalence of statements 1 and 2 of Theorem 7.11.5 (tamnd/singularity-lean#909). Lemma 6.12.3, part 1, is tamnd/singularity-lean#894. Statement 1 of Theorem 7.11.5 is the conjecture (J$_m$), and it is not in Lean. Box D6, the toric chart of Proposition 7.5.27, is done: `Singularity.T3ToricChartData.exists_isToricChartData` (tamnd/singularity-lean#937) gives the data of the chart from an admissible sequence of box D4, by Lemmas 7.5.24 and 7.5.26 and the proof of Proposition 7.5.27. Lemma 7.5.20 enters as the hypothesis that the coefficients lie in $L_0$. Box D7, the chart adapted to $D'$, is `Singularity.T3AdaptedChart.exists_adapted_chart_principal` (tamnd/singularity-lean#970, tamnd/singularity-lean#989), with the coefficients in $L_0$, the degree bound $C$ and the $p$-basis as hypotheses. Box D8, the step from a good ring to HR (Theorem 6.7.4), is `Singularity.T3GoodRingStep.hasRationalHenselianSubfield_of_isGoodRing` (tamnd/singularity-lean#981). Box D13, the density lemmas 7.12.18 to 7.12.21, is the module `T3DensityRoute` (tamnd/singularity-lean#985). Box D12 is done. Gap G1 is tamnd/singularity-lean#986, gaps G2 and G3 are tamnd/singularity-lean#992, gap G4, the degree bound $C$ from the form of $D'$, is tamnd/singularity-lean#999, and link L9 is tamnd/singularity-lean#979 and tamnd/singularity-lean#983. Theorem 6.7.4 in Setting RF is `Singularity.T3RFChartStep.hasRationalHenselianSubfield_of_settingRF` (tamnd/singularity-lean#1002). Link L1 for the data of the step is tamnd/singularity-lean#1009, and the coordinate step, HR for the step field of $k(\zeta)$, is `Singularity.T3CoordinateStep.hasRationalHenselianSubfield_stepFieldOver` (tamnd/singularity-lean#1011). The assembly `T3NonFGAssembly` (tamnd/singularity-lean#1025) joins them. `Singularity.T3NonFGAssembly.stepByPthRootProblem_holds` proves `StepByPthRootProblem p m` for each $p$ and $m$, if `Singularity.T3RationalMProof.LimitStepFactsRF m` holds for each $m$. Box D10 is not needed, because the Lean definition of a good element uses the subfield $\mathbb{F}^p(s)$ of $\mathbb{F}$ (Remark 7.12.31). `Singularity.T3RankOneDefectless.limitStepFactsRF_holds` (tamnd/singularity-lean#1013) proves `LimitStepFactsRF r` with no named hypothesis. `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035) applies it to `stepByPthRootProblem_holds` and proves `StepByPthRootProblem p m` for each $p$ and $m$ with no named hypothesis. `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`. So the field `stepByPthRoot` is discharged in Lean.

### The final assembly on main

This part describes `main` of tamnd/singularity-lean at commit 6fe8ca8. The module `Singularity.T3Proof` (tamnd/singularity-lean#1039, tamnd/singularity-lean#1042) is the final assembly A4′ of tamnd/singularity-lean#673. It fills the four fields of `T3Hypotheses p r` with the theorems of the part "Later Lean work on the inputs", and it applies Theorem 7.9.11.

- `Singularity.T3Proof.t3Hypotheses_of_typeFour` gives `T3Hypotheses p r` from the one named hypothesis `Singularity.T3QuotedInputs.TemkinTypeFourSplit p`. The version `Singularity.T3Proof.t3Hypotheses_of_temkinOver` takes `TemkinSplitDiscOver p` instead.
- `Singularity.T3Proof.localUniformizationWildCorankOne_of_typeFour` and `Singularity.T3Proof.propertyMWildCorankOne_of_typeFour` give `LocalUniformizationWildCorankOne p r` and `PropertyMWildCorankOne p r` from `TemkinTypeFourSplit p` alone. The versions `_of_temkinOver` and `_of_temkinSplitDiscOver` take `TemkinSplitDiscOver p`.
- `Singularity.T3Proof.localUniformization_rankOne_of_typeFour` and `Singularity.T3Proof.propertyM_rankOne_of_typeFour` join Target T3 with Target T2 for the cell $(r, 1)$, for a prime $p$.
- `Singularity.T3Proof.localUniformization_of_pDegree_le_holds` gives local uniformization for the wild fields with $d \le m$, with no named hypothesis.

The named hypothesis `TemkinTypeFourSplit p` is Theorem 7.13.36. The module `Singularity.T3TypeFourSplit` (tamnd/singularity-lean#1043) proves it from five statements by `temkinTypeFourSplit_of_parts`. Four of them are `Singularity.T3TameKummer.kummerRegularStatement_holds` (Lemma 7.13.33, part 1) and `Singularity.T3TameKummer.tameKummerDescentStatement_holds` (Theorem 7.4.41, part 1, in the Kummer case) (tamnd/singularity-lean#1050), and `tameClosedStatement_holds` and `tameTypeFourStatement_holds` in `Singularity.T3TameClosureType` (tamnd/singularity-lean#1048). `Singularity.T3TameKummer.temkinTypeFourSplit_of_generator` proves `TemkinTypeFourSplit p` from the fifth statement `T3TypeFourSplit.TypeFourGeneratorStatement p` (Theorem 7.13.29) alone. `Singularity.T3TypeFourTower.typeFourGeneratorStatement_of_step` (tamnd/singularity-lean#1060) proves this statement from the claim (*) of the proof of Theorem 7.13.29, `T3TypeFourTower.GeneratorStepStatement`. Box K3 of tamnd/singularity-lean#673 proves the claim (*): `Singularity.T3TypeFourGenerator.generatorStepStatement_holds` (tamnd/singularity-lean#1063), with the modules of tamnd/singularity-lean#1059 and tamnd/singularity-lean#1062. `Singularity.T3TypeFourGenerator.typeFourGeneratorStatement_holds` (tamnd/singularity-lean#1063) is Theorem 7.13.29 with no named hypothesis.

The module `Singularity.T3Main` (tamnd/singularity-lean#1065) closes the chain. `Singularity.T3Main.temkinTypeFourSplit_holds` and `Singularity.T3Main.temkinSplitDiscOver_holds` prove `TemkinTypeFourSplit p` and `TemkinSplitDiscOver p`. `Singularity.T3Main.t3Hypotheses_holds` proves `T3Hypotheses p r` for each $p$ and $r$. `Singularity.T3Main.localUniformizationWildCorankOne_holds` and `Singularity.T3Main.propertyMWildCorankOne_holds` prove `LocalUniformizationWildCorankOne p r` and `PropertyMWildCorankOne p r` for each $p$ and $r$, with no named hypothesis. `Singularity.T3Main.localUniformization_rankOne_holds` and `Singularity.T3Main.propertyM_rankOne_holds` give the cell $(r, 1)$ with Target T2, for a prime $p$. So Target T3 is proved in Lean. The pull request reports that `#print axioms` of each theorem of `T3Main` shows only `propext`, `Classical.choice` and `Quot.sound`. We did not run Lean for this section. The module `T3Proof` alone keeps the named hypothesis `TemkinTypeFourSplit p`, and since tamnd/singularity-lean#1067 its documentation points to `T3Main`. Section 7.14 gives the paper proof of Target T3 and compares it with this Lean route.

### What Lean does not prove

We say this plainly. Target T3 is proved in Lean with no named hypothesis (tamnd/singularity-lean#1065). On paper Theorem 7.14.1 proves it, as a result of this project that no outside expert has read. The Lean proof checks the Lean statements of Definition 7.9.1. It does not replace an outside reading of the written proof, and no outside expert has compared the Lean statements with Problem 6.1.2.

- (UP$_m$) for $m \ge 3$ is proved on paper in Theorem 7.14.1, part 2, with no outside reading. In Lean it is the proposition `StepByPthRootProblem p m`. Theorem 7.9.11 takes it as the field `stepByPthRoot`. The case of a finitely generated value group is proved in Lean as `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834), with no named hypothesis. The case of a value group that is not finitely generated, which contains the open class of Corollary 6.12.2, is proved in Lean along the route of Section 7.12 (tamnd/singularity-lean#1025). `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035) proves (UP$_m$) for each $m$ with no named hypothesis. So the Lean field `stepByPthRoot` is proved.
- (UP$_1$) and (UP$_2$) are proved in Lean as cases of `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035). The Lean theorem of the finitely generated case alone is vacuous for $m = 1$, and for $m = 2$ it covers only the fields with a finitely generated value group. The handbook gets (UP$_1$) and (UP$_2$) on paper through Theorem 3.48.7, which quotes [CP19] and [CJS20], or for $m = 1$ through Section 6.13. Neither paper route is formalized.
- The four fields of `T3Hypotheses` are proved in Lean with no named hypothesis: `rationalM` and `hrSmall` in tamnd/singularity-lean#1013 and tamnd/singularity-lean#997, `stepByPthRoot` in tamnd/singularity-lean#1035, and `hrLarge` in tamnd/singularity-lean#1065, through the Lean proof of Theorem 7.13.36. Lean does not prove the paper route of Theorem 7.14.1, part 1, step by step: in Lean the field `hrLarge` uses Theorem 7.4.19 with the quoted theorems proved, and on paper Theorem 7.14.1 uses Corollary 7.4.48 (Section 7.14, "The proof in Lean").
- The facts on the completion that make `IsAnalyticCompletion` equal to $d = m + 1$ (Proposition 7.3.21, box B3a) are proved in Lean in one direction only. The module `T3CompletionDegree` proves the bound $d \le m + 1$ for the completion of Mathlib. The direction from the negation of `IsAnalyticCompletion` to $d \le m$ is `Singularity.T3HRSmall.le_of_not_isAnalyticCompletion` (tamnd/singularity-lean#945), and the bridge to `HRSmall` uses it. The other direction is not in Lean.
- Part 4 of Theorem 7.1.3 and the converse in Corollary 7.1.5 are not in Lean.
- The assembly is Level 0 of the milestone tamnd/singularity-lean#673, and that issue is still open. At commit 363d9b0 the proofs of the four fields of `T3Hypotheses` were the work that remained. These proofs are now on `main`. The final assembly A4′ (`T3Proof.lean`) is on `main` (tamnd/singularity-lean#1042), with the one named hypothesis `TemkinTypeFourSplit p`, and `T3Main.lean` removes it (tamnd/singularity-lean#1065).
- Local uniformization in characteristic $p$ in transcendence degree $4$ or more is open. Lean does not prove it.

### How to check the axioms

A Lean theorem can depend on axioms. Lean and Mathlib use three standard axioms: `propext` (equal propositions are equal), `Quot.sound` (the quotient rule, which gives function extensionality) and `Classical.choice`. A proof with a gap uses the axiom `sorryAx`. The command `#print axioms X` lists each axiom that the declaration `X` uses, through all the lemmas that it calls.

On `main`, a reader can check the criterion of the step and the assembly. In a clone of tamnd/singularity-lean, get the Mathlib cache with `lake exe cache get`, and write a file with these lines:

```lean
import Singularity.Valuation.T3StepCriterion

#print axioms Singularity.T3StepCriterion.isGoodElement_iff
#print axioms Singularity.T3StepCriterion.stepByPthRootStatement_iff
#print axioms Singularity.T3StepCriterion.isGoodElement_coordinate
```

Then run `lake env lean` on the file. The answer for each name should list at most `propext`, `Classical.choice` and `Quot.sound`. If `sorryAx` or any other axiom appears, the proof is not complete. We did not run Lean for this section, so we do not report the output here. The module documentation of `T1Proof` reports the same three axioms for the main theorems of Target T1.

The same check applies to the assembly, which is on `main` since tamnd/singularity-lean#720:

```lean
import Singularity.Valuation.T3Assembly

#print axioms Singularity.T3Assembly.localUniformizationWildCorankOne_of_hypotheses
#check @Singularity.T3Assembly.localUniformizationWildCorankOne_of_hypotheses
#print Singularity.T3Assembly.T3Hypotheses
```

The second and third lines are as important as the first. The four named hypotheses are not axioms. They are the argument `h : T3Hypotheses p r` of the theorem, so `#print axioms` does not show them. The command `#check` shows the hypothesis in the type of the theorem, and `#print` shows the four fields. A reader who checks only the axioms and not the type would miss the fact that the theorem is conditional. To be sure that the project declares no axiom of its own, the reader can also search the sources for a line that starts with `axiom`. At commit 363d9b0 the folder `Singularity` has no such line.

The same check applies to the final assembly, which is on `main` since tamnd/singularity-lean#1065:

```lean
import Singularity.Valuation.T3Main

#print axioms Singularity.T3Main.localUniformizationWildCorankOne_holds
#print axioms Singularity.T3Main.propertyMWildCorankOne_holds
#check @Singularity.T3Main.localUniformizationWildCorankOne_holds
```

Here the type of the theorem has no argument of type `T3Hypotheses p r`. The module documentation of `T3Main` reports that the answer lists only `propext`, `Classical.choice` and `Quot.sound`. We did not run this check.

### Examples

**Example 7.9.13 (the rank $r = 0$).** Let $r = 0$. The family $g$ is then the empty family, and the empty family is independent modulo $p$: the condition "for each $i$" has no $i$. So the wild condition of Definition 7.9.1 is false, and `LocalUniformizationWildCorankOne p 0` holds for a trivial reason. This agrees with the handbook. A valuation of rank one with rational rank $0$ has a trivial value group, and this is not possible for rank one, so the case $m = 0$ is empty. The case $m = 0$ is excluded in Definition 7.1.1 by $m \ge 1$.

**Example 7.9.14 (a wild value group).** Let $\Gamma = \mathbb{Z}[1/p] \subseteq \mathbb{R}$. Each element of $\Gamma$ is $p$ times an element of $\Gamma$, so $\Gamma/p\Gamma = 0$ and $s = 0$. The theorem `not_isIndependentModP_of_divisible` in the module `TameCorankOne` (on `main`) proves the general form: for $p \ge 2$, a group in which each element is $p$ times an element has no nonempty family that is independent modulo $p$. So a field of the Setting with $m = 1$ and $\Gamma_F = \mathbb{Z}[1/p]$ is wild. Lemma 7.9.7, part 1, agrees: $\mathbb{Z}[1/p]$ is not finitely generated. For $m = 1$ the handbook proves T3($1$) on paper (Remark 7.1.4). At commit 363d9b0 Lean did not, and later Lean work proves it for each $r$ (tamnd/singularity-lean#1065).

**Example 7.9.15 (characteristic $0$).** Let $p = 0$. Then `LocalUniformizationWildCorankOne 0 r` holds for a trivial reason. The value group has $r$ elements that are linearly independent over $\mathbb{Z}$, and these are independent modulo $0$ (`exists_isIndependentModP_zero`). So no field of characteristic $0$ is wild. This is why `HRSmall` and `HRLarge` need no premise "$p$ is a prime": for $p = 0$ they hold, because their wild condition is false.

### Exercises

1. Prove in words that `IsIndependentModP p g` for $g_1, \dots, g_m \in \Gamma$ holds if and only if the classes of the $g_i$ in $\Gamma/p\Gamma$ are linearly independent over $\mathbb{F}_p$, for $p$ a prime. Hint: a relation $\sum_i \bar c_i \bar g_i = 0$ in $\Gamma/p\Gamma$ lifts to $\sum_i c_ig_i = ph$.
2. Show that `PropertyMWildCorankOne p r` implies `LocalUniformizationWildCorankOne p r`. Hint: Lemma 7.5.3 and `hasLocalUniformization_of_hasPropertyM`.
3. Write in words a Lean statement for the converse in Corollary 7.1.5: T3($m$) gives (UP$_m$). List the named hypotheses that it would need. Hint: the proof of Corollary 7.1.5 uses Theorem 5.1.1, the steps from statement 1 to statement 3 of Proposition 3.50.7, and Theorem 7.4.27, part 3.
4. Explain why `#print axioms` of `localUniformizationWildCorankOne_of_hypotheses` does not show the field `stepByPthRoot`, and how a reader still sees that the theorem depends on (UP$_m$). Hint: compare an axiom with an argument of a theorem.
5. Show that the case split of Proposition 7.9.8 is valid even if `IsAnalyticCompletion p r V` is not the condition $d = m + 1$. Hint: the split uses only that a proposition is true or false.
6. Explain why the hypothesis `ChainM` of Target T2 does not give `RationalM`. Hint: `IsMonomialData` asks that the values of $x$ are independent modulo $p$. Use Lemma 7.9.7.
7. In Proposition 7.9.3, check that $u \mapsto u^p$ maps $\mathbb{F}(c^{1/p})$ onto $\mathbb{F}^p(c)$. Hint: the image of $\mathbb{F}$ is $\mathbb{F}^p$, and the image of $c^{1/p}$ is $c$.

### What this section does not prove

- It does not prove Target T3 for any $m \ge 3$, in Lean or on paper. Theorem 7.9.11 is conditional on four named hypotheses. Section 7.14 gives the paper proof, and tamnd/singularity-lean#1065 gives the Lean proof.
- It does not prove (UP$_m$) for any $m$ in Lean. After this section was written, Lean proves the case of a finitely generated value group (tamnd/singularity-lean#834), the case of a value group that is not finitely generated with the one named hypothesis `LimitStepFactsRF` (tamnd/singularity-lean#1025), and (UP$_m$) for each $m$ with no named hypothesis (tamnd/singularity-lean#1035), as Section 7.12 says. On paper, (UP$_m$) for $m \ge 3$ is proved in Theorem 7.14.1, part 2, a result of this project that no outside expert has read.
- It does not prove the fields `rationalM`, `hrSmall` and `hrLarge` in Lean. Later Lean work proves all three, as the parts "Later Lean work on the inputs" and "The final assembly on main" say.
- It does not prove in Lean the facts on the completion that relate `IsAnalyticCompletion` to the invariant $d$. Proposition 7.3.21 proves them in the text.
- It does not report the output of `#print axioms`. No Lean was run for this section.
- The table and the proofs of this section describe tamnd/singularity-lean at commit 363d9b0. The part "Later Lean work on the inputs" lists the later work. For the fields it goes up to tamnd/singularity-lean#1038, and the part "The final assembly on main" goes up to tamnd/singularity-lean#1065. A later commit can change the names of this section.
- It does not prove local uniformization in characteristic $p$ in dimension $4$ or more.

### Status

- The Lean statements and names of this section were read from `main` of tamnd/singularity-lean at commit 363d9b0, the merge commit of tamnd/singularity-lean#720. The names of the part "Later Lean work on the inputs" were read from `main` after tamnd/singularity-lean#937 and from the checklist of tamnd/singularity-lean#673. The names of the part "The final assembly on main" were read from `main` at commit 6fe8ca8. No Lean was run for this section.
- Lemma 7.9.7 to Corollary 7.9.12 are the proofs of the module `T3Assembly`, written in the language of this chapter. Proposition 7.9.3 is the proof of #690 in short form. Their author checked them against the Lean files. No second reader has checked this section.
- The fields of `T3Hypotheses` have the status of Theorems 7.5.30, 7.3.12 and 7.4.27 and of Problem 6.11.13, which Section 7.1 lists, and Section 7.14 gives each field a written proof.

### Notes and references

The form of this section follows Section 4.8, which describes the Lean proof of Target T1. There the named hypotheses are all proved. Here too all four are proved in Lean. The last one, `hrLarge`, needed the named hypothesis `TemkinSplitDiscOver p` until the Lean proof of Theorem 7.13.36 (tamnd/singularity-lean#1065).

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Quoted in Theorem 7.5.11. Theorem 7.5.30, which is the field `rationalM`, uses Corollary 5.12.4, part 1, in its place.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119. Used through Theorem 7.4.19 in Theorem 7.4.27, part 4, which is the field `hrLarge`. Theorem 3.2.3 is proved in field form as Theorem 7.13.36, and Corollary 7.4.48 uses it in place of the quote.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used through Theorem 7.4.19, as for [Tem13].
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used through Theorem 3.48.7 for (UP$_m$) with $m \le 2$, which is not in Lean.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used as [CP19].
- The milestone of the Lean work on Target T3 is tamnd/singularity-lean#673. The assembly is tamnd/singularity-lean#720, the first facts on the completion are tamnd/singularity-lean#709, the criterion of the step is tamnd/singularity-lean#690, and Lemma 7.5.3 in Lean is tamnd/singularity-lean#683.
