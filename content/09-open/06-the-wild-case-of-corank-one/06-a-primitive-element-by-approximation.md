---
title: A primitive element by approximation
nodes: []
sources: [Kap42, KK09, Kuh-book, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A primitive element by approximation

This section proves HR($F$) for each field $F$ of the Setting with $d = s$, where $[\hat F : \hat F^p] = p^d$ as in Lemma 6.1.3 and $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$ (Theorem 6.6.7). The condition $d = s$ says that the purely inseparable extension $\hat F | \hat F^p$ has no defect. It holds when $\hat F$ is perfect, and it holds for each field of dense type (Lemma 6.5.4). Through Proposition 3.50.7 we then get M($F$) (Corollary 6.6.8), with the same dependence on Theorem 3.47.2 in case (a) as in Corollary 6.3.4. The tool is a primitive element theorem in which a compactness argument takes the place of the count of embeddings (Lemma 6.6.1 and Theorem 6.6.3). All statements of this section are claims with a written proof. This section does not solve Problem 6.1.2: it does not treat the fields with $s < m$ and $d > s$, apart from those that Theorem 6.6.3 covers directly. Section 6.8 treats the fields with $d \le m$, and the fields with $d = m + 1$ stay open. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The idea

Let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, and assume that $F$ lies in the closure $C_x$ of the algebraic closure of $k(x)$. The automorphisms of the algebraic closure of $k(x)$ over the henselization of $k(x)$ form a compact group $G$, and $G$ acts on $C_x$. Take a primitive element $a$ of $F$ over $k(x, t)$, where $(x, t)$ is a $p$-basis of $F$. For all but finitely many $\lambda \in k$ the element $t' = a + \lambda t$ has the same stabilizer in $G$ as the pair $(t, a)$. Then a conjugate argument over the closure of $k(x, t')$ shows that $k(x, t')$ is dense in $F$, and the Krasner step (F2) gives $F \subseteq k(x, t')^h$. The second part of the section shows that $F \subseteq C_x$ for a good choice of $x$ when $d = s$. There the main step says that an element at a finite distance from the algebraic closure of $k(x)$ cannot be a limit of elements of $k(x, u^p)$ (Lemma 6.6.4).

### The setting of this section

We use the notation of Section 6.1 and the facts (F1) to (F5). We also quote this fact.

- (F6) Let $(L, \nu)$ be a valued field of rank one, and let $\bar L$ be an algebraic closure of $L$ with an extension of $\nu$. Then the value group of $\bar L$ is the divisible hull $\mathbb{Q}\Gamma_L$, and its residue field is an algebraic closure of the residue field of $L$. The completion of an algebraically closed valued field of rank one is algebraically closed [Kuh-book].

Let $(F, \nu)$ be in the Setting. Let $\Omega$ be the completion of an algebraic closure of $\hat F$, with the extension of $\nu$, which is unique by fact (b) of Section 3.45. By (F6) the field $\Omega$ is algebraically closed, its value group is $\mathbb{Q}\Gamma_F$, and its residue field is $k$. The field $\hat F$ is complete, so it is closed in $\Omega$, and it is the closure of $F$ in $\Omega$. For a subfield $L \subseteq \Omega$ we write $\tilde L$ for the algebraic closure of $L$ in $\Omega$. Closures are taken in $\Omega$. Stabilizers are pointwise stabilizers.

Let $x = (x_1, \dots, x_m) \in F^m$ have values that are linearly independent over $\mathbb{Q}$, and put $K = k(x)$ and $\Gamma_0 = \sum_i\mathbb{Z}\nu(x_i)$. Distinct monomials $x^a$ have distinct values, so the $x_i$ are algebraically independent over $k$, the value group of $K$ is $\Gamma_0$, and the residue field of $K$ is $k$ (Section 3.52, before Lemma 3.52.11). Let $C_x$ be the closure of $\tilde K$ in $\Omega$. The group $\Gamma_F/\Gamma_0$ is a torsion group, so $\mathbb{Q}\Gamma_0 = \mathbb{Q}\Gamma_F$. By (F6), $\tilde K$ has the value group $\mathbb{Q}\Gamma_F$ and the residue field $k$, and $C_x$ is algebraically closed. The field $\tilde K$ is algebraically closed, so it is henselian. Put $K^h = h_{\tilde K}(K)$, as in Lemma 3.52.1, and

$$G = \operatorname{Aut}(\tilde K | K^h).$$

The field $\tilde K$ is the perfect closure of the separable closure $K^s$ of $K^h$ in $\tilde K$, and each automorphism of $K^s$ has exactly one extension to $\tilde K$. So restriction is a bijection of $G$ onto the Galois group of $K^s | K^h$, and with the Krull topology $G$ is a compact topological group. The stabilizers of the finite subsets of $\tilde K$ are open subgroups (an element $y$ and its power $y^{p^e} \in K^s$ have the same stabilizer), and they form a base of the neighbourhoods of $1$. This is standard infinite Galois theory.

### The stabilizer lemma

**Lemma 6.6.1 (the stabilizer lemma).** Let $(L, \nu)$ be a valued field of rank one. Let $G$ be a compact topological group that acts on $L$ by field automorphisms, such that the map $G \times L \to L$, $(\sigma, y) \mapsto \sigma y$, is continuous. Let $K_0 \subseteq L$ be a subfield that $G$ fixes pointwise, and let $k \subseteq K_0$ be an infinite subfield on which $\nu$ is trivial. Let $t, a \in L$, and assume that there is $f \in K_0[T, Y]$ with $f(t, a) = 0$ and $\frac{\partial f}{\partial Y}(t, a) \ne 0$. Put $H = \mathrm{Stab}_G(t) \cap \mathrm{Stab}_G(a)$. Then for all but finitely many $\lambda \in k$ we have

$$\mathrm{Stab}_G(a + \lambda t) = H.$$

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text. No outside expert has read it, and it is not in a journal. We know no source for it. This does not show that it is new.

Lean: as for Lemma 7.3.1, `Singularity.T3PrimitiveElement.finite_stabilizer_ne_of_continuousSMul` (tamnd/singularity-lean#754). No named hypothesis.

*Proof.* See Lemma 7.3.1, which gives the full proof. $\square$

Remarks. These remarks refer to the proof of Lemma 7.3.1, which has the same Steps 1 to 3 and a Step 0 before them. (1) The proof uses the continuity of the two maps $\sigma \mapsto \sigma t$ and $\sigma \mapsto \sigma a$ only. It does not use that $G$ acts by isometries, and it uses no sequences, so $G$ need not be metrizable. It uses no hypothesis on the characteristic, on the residue field or on the value group. (2) The hypothesis on $f$ holds if and only if $a$ is separable algebraic over $K_0(t)$. If $f$ exists, then $f(t, Y)$ is a nonzero polynomial over $K_0(t)$ with the simple root $a$. Conversely, multiply the minimal polynomial of $a$ over $K_0(t)$ by a common denominator of its coefficients, and write $T$ for $t$. (3) The bound of the proof is: at most $|\varphi(G_{N_0}) \cap k| + 1$ bad values. If $c_{10} = 0$, the exceptional value of Step 3 can only be $\lambda = 0$. Example 6.6.10 shows that the exception of Step 3 occurs, and Example 6.6.11 shows that the hypothesis on $f$ is needed.

### The action on the closure

**Lemma 6.6.2 (the action on $C_x$).** In the notation of the setting of this section:

1. Each $\sigma \in G$ is an isometry of $\tilde K$: $\nu(\sigma y) = \nu(y)$ for each $y \in \tilde K$. Conversely, each automorphism of $\tilde K$ over $K$ that is an isometry lies in $G$.
2. Each $\sigma \in G$ has exactly one continuous extension $\hat\sigma \colon C_x \to C_x$. The map $\hat\sigma$ is a field automorphism and an isometry, and $\widehat{\sigma\tau} = \hat\sigma\hat\tau$. So $G$ acts on $C_x$.
3. The map $G \times C_x \to C_x$, $(\sigma, y) \mapsto \hat\sigma y$, is continuous.
4. Each $\hat\sigma$ fixes the closure of $K^h$ pointwise.

Status: standard facts. We give the proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text.

Lean: as for Lemma 7.3.3. Part 1 is `Singularity.T3IsometryGroup.mem_isometryGroup_iff`, and part 2 is `Singularity.T3ClosureAction.instMulSemiringActionFieldClosure` (tamnd/singularity-lean#817). The uniqueness in part 2 and parts 3 and 4 are in `Singularity.T3ActionClosure` (tamnd/singularity-lean#796) and `Singularity.T3ClosureAction` (tamnd/singularity-lean#817). The Lean line of Lemma 7.3.3 gives the names. No named hypothesis.

*Proof.* See Lemma 7.3.3, which gives the full proof. It also gives the reason why $G$ is compact (Remark 7.3.16, item 3). $\square$

### The primitive element theorem

**Theorem 6.6.3 (a primitive element by approximation).** Let $(F, \nu)$ be in the Setting. Let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, assume that $x$ is $p$-independent in $F$, and assume that $F \subseteq C_x$. Let $t \in F$ be such that $(x, t)$ is a $p$-basis of $F$, and let $a \in F$ with $F = k(x, t, a)$. Then there is a finite set $\Lambda \subset k$ such that for each $\lambda \in k \setminus \Lambda$ the element $t' = a + \lambda t$ has these properties.

1. $(x, t')$ is a $p$-basis of $F$, and $F | k(x, t')$ is finite and separable.
2. $k(x, t')$ is dense in $F$.
3. There is an embedding of $F$ in $k(x, t')^h$ over $k(x, t')$ that respects the valuations.

So HR($F$) holds with this $x$ and this $t'$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text. No outside expert has read it, and it is not in a journal. We know no source for it. This does not show that it is new.

Lean: as for Theorem 7.3.4. Parts 1 to 3 are `Singularity.T3DenseGenerator.exists_finite_forall_mem_henselizationOver` (tamnd/singularity-lean#817), with inputs from tamnd/singularity-lean#754, tamnd/singularity-lean#796 and tamnd/singularity-lean#824. No named hypothesis.

*Proof.* See Theorem 7.3.4, which gives the full proof. Its Steps B to E write out the automorphism $\tau$ and the equality $\hat\sigma = \tau$, which the earlier proof here stated in one sentence each (Remark 7.3.16, item 1). $\square$

Where each hypothesis is used. The hypothesis $F \subseteq C_x$ lets $G$ act on $F$ and on $\hat F$. The $p$-independence of $x$ gives the element $t$ and part 1. The field $k$ is infinite, so some $\lambda$ lies outside $\Lambda$. The rational rank and the residue field are used only to place $F$ in the Setting and to read the result as HR($F$). The theorem does not use $d$. It needs no base $P_{x,S}$ of Section 6.2 and no separability of $\hat F$ over a base.

### When F lies in the closure

**Lemma 6.6.4 (the distance to the $p$-th powers).** Let $(E, \nu)$ be a valued field of characteristic $p$, let $(c_\rho)$ be a pCs in $E$ of transcendental type (Definition 3.58.1), and let $u$ be a limit of $(c_\rho)$ in a valued field extension of $E$, with $\gamma_\rho = \nu(u - c_\rho)$. Then for each $r \in E(u^p)$ there is $\rho_0$ such that $\nu(u - r) < \gamma_\rho$ for each $\rho \ge \rho_0$.

Status: a claim with a written proof. An earlier proof had one line by line check inside the project by a reader of the project who did not write it. The proof below derives the lemma from Lemma 3.58.3 and had no check by a second person. We did not compare it with [Kap42].

Lean: as for Lemma 7.3.6, part 2, `Singularity.T3PthPowerDistance.exists_valuation_sub_lt` (tamnd/singularity-lean#818). No named hypothesis.

*Proof.* See Lemma 7.3.6, part 2, which gives the full proof. $\square$

**Proposition 6.6.5 (a $p$-basis among the $x_i$ puts $F$ in $C_x$).** Let $(F, \nu)$ be in the Setting, and let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$. Assume that a subset $B \subseteq \{x_1, \dots, x_m\}$ is a $p$-basis of $\hat F$, with $B = \emptyset$ when $\hat F$ is perfect. Then $\hat F \subseteq C_x$.

Status: a claim with a written proof. An earlier proof had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text. The proof in Chapter 6 used Lemma 3.58.4 in place of results of [Kap42]. The proof of Proposition 7.3.7 replaces those steps by Lemma 7.3.6, part 1, and this form had no check by a second person. No outside expert has read it.

Lean: as for Proposition 7.3.7, `Singularity.T3PBasisClosure.topologicalClosure_subset_closure_algClosure` (tamnd/singularity-lean#836). Lean follows the earlier proof of Chapter 6, with Lemma 7.3.6, part 2, and Lemma 3.58.4 from tamnd/singularity-lean#818. The conditions of the Setting enter as hypotheses. No named hypothesis.

*Proof.* See Proposition 7.3.7, which gives the full proof. Remark 7.3.16, items 2 and 7, list the changes to the earlier proof here. $\square$

**Lemma 6.6.6 (a good $x$ when $d = s$).** Let $(F, \nu)$ be in the Setting with $d = s$. Then there is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, such that $\{x_1, \dots, x_s\}$ is a $p$-basis of $\hat F$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

Lean: as for Lemma 7.3.10, part 2, `Singularity.T3PBasisChoice.exists_good_family_of_isIndependentModP` (tamnd/singularity-lean#843). No named hypothesis.

*Proof.* See Lemma 7.3.10, part 2, which gives the full proof. $\square$

**Theorem 6.6.7 (no inseparable defect).** Let $(F, \nu)$ be in the Setting with $d = s$, that is, $[\hat F : \hat F^p] = p^s$. Then there is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, with $F \subseteq C_x$. For this $x$ the conclusions of Theorem 6.6.3 hold, and HR($F$) holds. In particular HR($F$) holds when $\hat F$ is perfect.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text. No outside expert has read it, and it is not in a journal.

Lean: as for Corollary 7.3.13, `Singularity.T3NoInseparableDefect.noInseparableDefect` (tamnd/singularity-lean#908). The last claim, for a perfect $\hat F$, is `perfectCompletion`. No named hypothesis.

*Proof.* See Corollary 7.3.13, which gives the full proof. $\square$

Theorem 6.8.3 extends this theorem to each field with $d \le m$.

**Corollary 6.6.8 (the property M).** In Theorem 6.6.3, and so in Theorem 6.6.7, M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a claim with a written proof, with quoted input of the project: Proposition 3.50.7 and, through it, Theorem 3.47.2, part 3, and Lemma 3.45.8. When $\Gamma_F$ is not finitely generated, and so in each case with $s < m$, the proof uses Theorem 3.47.2 in case (a). The project knows no literature support for this case. It had one line by line check inside the project, and no outside reading.

This statement is not in Lean.

*Proof.* See Corollary 7.3.14, which gives the full proof. $\square$

**Corollary 6.6.9 (the dense type).** Let $(F, \nu)$ be in the Setting and of dense type, with $x$ and $S$ as in Definition 6.3.1. Then $d = s$, HR($F$) holds, and M($F$) holds. Also $\hat F \subseteq C_x$ for this $x$, and if this $x$ is $p$-independent in $F$, then Theorem 6.6.3 applies with this $x$, also when $\hat F | P_{x,S}$ is not separable.

Status: a claim with a written proof, with the input of Corollary 6.6.8. Lemma 6.5.4, which the proof uses, had no check by a second person.

This statement is not in Lean.

*Proof.* Lemma 6.5.4, part 3, gives $d = s$. Theorem 6.6.7 and Corollary 6.6.8 give HR($F$) and M($F$). For $i \in S$ the elements $x_i^{1/p^n}$ of $\hat F$ are algebraic over $K$, so they lie in $\tilde K$. So the field generated over $k$ by the $x_j$ and the $x_i^{1/p^n}$ lies in $\tilde K$, and its closure $P_{x,S}$ lies in $C_x$. The field $\hat F$ is finite over $P_{x,S}$, and $C_x$ is algebraically closed, so $\hat F \subseteq C_x$. The last claim is Theorem 6.6.3. $\square$

So Question 6.5.6 has a positive answer, as a claim with a written proof: each field of dense type has M($F$), with the dependence on Theorem 3.47.2 in case (a). Corollary 6.6.9 does not say that the $x$ of the dense type is $p$-independent in $F$. When it is not, Theorem 6.6.7 gives another $x$. Question 6.5.7 stays open as it is posed, since we do not show that $\hat F$ is finite over some $P_{x,\{1, \dots, m\}}$. But its aim, M($F$) for a field with a perfect completion, now follows from Theorem 6.6.7 and Corollary 6.6.8, with the same dependence.

For $s = m$ the picture is this. If $\Gamma_F$ is finitely generated, then Theorem 4.1.3 applies. If $\Gamma_F$ is not finitely generated, then Theorem 4.1.3 does not apply, because it needs a finitely generated value group. Then $d = m$ does not mean that $F$ lies in the completion of a field $k(x')$ (Example 6.6.12), but Theorem 6.6.7 covers $d = m$. For $s = m$, $d = m + 1$ and $\Gamma_F$ not finitely generated, the only source in this handbook is Theorem 5.1.1.

### Examples

**Example 6.6.10 (a check by hand).** Let $p$ be odd, $m = 1$, $x$ an element with $\nu(x) = 1$, $K = k(x)$, and let $\hat K$ be the closure of $K$ in $C_x$, with the value group $\mathbb{Z}$. Let $g \in \hat K$ be transcendental over $K$ with $\nu(g) \ge 0$. For example $g = \sum_{n \ge 1}x^{n!}$ is transcendental. Indeed, let $P \in k[x][Y]$ be nonzero with $P(x, g) = 0$, of degree $D$ in $Y$ and degree $B$ in $x$, and let $g_N = \sum_{n \le N}x^{n!}$. Then $P(x, g) - P(x, g_N) = (g - g_N)R$ with $\nu(R) \ge 0$, so $\nu(P(x, g_N)) \ge (N + 1)!$, and $P(x, g_N)$ is a polynomial in $x$ of degree at most $B + DN!$. A nonzero polynomial in $x$ has a value at most its degree, so $P(x, g_N) = 0$ for large $N$, and $P(x, Y)$ has infinitely many roots $g_N$, which is false. Let $x^{1/2} \in \tilde K$ be a square root of $x$, let $c \in k^\times$, and put

$$a = c + x^{1/2}g, \qquad t = a^2, \qquad F = k(x, a).$$

Then $F \subseteq \hat K(x^{1/2}) \subseteq C_x$, and $F$ is in the Setting with $m = 1$: $a$ is transcendental over $K$, the value group lies in $\frac12\mathbb{Z}$, and the residue field is $k$, because $\hat K(x^{1/2})$ is finite over $\hat K$. By Lemma 3.55.5, part 2, $(x, a)$ is a $p$-basis of $F$, since $F = F^p(x, a)$. Since $a = t^{(p+1)/2}/a^p \in F^p(t)$, also $(x, t)$ is a $p$-basis, and $F = k(x, t, a)$ with $f = Y^2 - T$.

1. The group $G$. By Lemma 3.52.1, parts 1 and 3, $K^h = h_{C_x}(K) \subseteq \hat K$, because $\hat K$ is complete, so henselian, and $C_x$ is henselian. The element $x^{1/2}$ has the value $\frac12 \notin \mathbb{Z}$, so it is not in $K^h$, and $X^2 - x$ is irreducible over $K^h$. So there is $\sigma \in G$ with $\sigma x^{1/2} = -x^{1/2}$. By Lemma 6.6.2, part 4, each $\hat\sigma$ fixes $\hat K$, the closure of $K^h$, so it fixes $g$. So $\hat\sigma a \in \{a, 2c - a\}$ for each $\sigma \in G$, and $H = \mathrm{Stab}_G(a)$.
2. The bad values. For $t' = a + \lambda a^2$ we have $\hat\sigma t' - t' = (\hat\sigma a - a)(1 + \lambda(\hat\sigma a + a))$. If $\sigma \notin H$, then $\hat\sigma a + a = 2c$. So exactly one $\lambda$ is bad, namely $\lambda = -1/(2c)$.
3. The exception is real. For $\lambda = -1/(2c)$ we get $t' = (2ca - a^2)/(2c) = (c^2 - xg^2)/(2c) = c/2 - xg^2/(2c) \in \hat K$. So the closure of $k(x, t')$ lies in $\hat K$, which does not contain $a$, and $k(x, t')$ is not dense in $F$.
4. No $\lambda$ has $a + \lambda a^2 \in F^p(x)$. The field $F$ has the basis $1, a, \dots, a^{p-1}$ over $F^p(x) = k(x, a^p)$, and $a + \lambda a^2$ has the coefficient $1$ at $a$, since $p \ge 3$. So Theorem 6.6.3 holds with $\Lambda = \{-1/(2c)\}$, and this $\Lambda$ cannot be smaller.
5. The steps of the proof of Lemma 7.3.1 (Lemma 6.6.1). From $f(T + E, Y + Z) = f + 2YZ + Z^2 - E$ we get $c_{10} = -1$, $c_{01} = 2a$ and $c_{02} = 1$, so $\beta = 0$ and $N_0 = \max(0, \nu(2a)) = 0$. The witness $\sigma$ has $\varepsilon_\sigma = (2c - a)^2 - a^2 = -4cx^{1/2}g$, with $\nu(\varepsilon_\sigma) = \frac12 + \nu(g) > 0 = N_0$. So the bad value is the exception of Step 3. Step 2 predicts it near $c_{10}/c_{01} = -1/(2a)$, and the residue of $-1/(2a)$ is $-1/(2c)$. Here $\lambda - c_{10}/c_{01} = -x^{1/2}g/(2ca)$ has the value $\nu(\varepsilon_\sigma)$, so the bound of Step 2 is sharp. If instead $\nu(g) < 0$, the same $\lambda$ is bad, but then $\nu(\varepsilon_\sigma) < 0 \le N_0$, and the exception comes from Step 1.

Status: a check by hand, with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check (the condition $\nu(g) \ge 0$ in part 5) is in the text. The proof of the transcendence of $g$ had no check by a second person. A computation with truncated series for $p = 3$ and $c = 1$ agreed with parts 2 and 3. It is a test only.

This statement is not in Lean.

**Example 6.6.11 (infinitely many bad values).** Let $m = 1$, $\nu(x) = 1$, $K = k(x)$, and let $\hat K$ be the closure of $K$ in $C_x$. Let $e_1 < e_2 < \dots$ be the positive integers prime to $p$. At most $n$ of the numbers $1, \dots, 2n$ are divisible by $p$, so $e_n \le 2n$. Let $r_n \in \tilde K$ with $r_n^p - r_n = x^{-e_n}$. Then $\nu(r_n) = -e_n/p$. Put $w_n = x^{2n}r_n$. Then $\nu(w_n) = 2n - e_n/p \ge n$. Let $c_1, c_2, \dots \in k$ be pairwise distinct, and put

$$t = \sum_{n \ge 1}w_n, \qquad a = \sum_{n \ge 1}c_nw_n,$$

two elements of $C_x$. We claim that for each $n$ there is $\sigma_n \in G$ with $\sigma_nr_n = r_n + 1$ and $\sigma_nr_j = r_j$ for each $j \ne n$. Then by continuity $\hat\sigma_nt = t + x^{2n}$ and $\hat\sigma_na = a + c_nx^{2n}$. So $\sigma_n \notin H$, and $\hat\sigma_n$ fixes $a + \lambda t$ if and only if $\lambda = -c_n$. So each $-c_n$ is bad, and there are infinitely many bad values. By Lemma 6.6.1 there is no $f \in K[T, Y]$ with $f(t, a) = 0$ and $\frac{\partial f}{\partial Y}(t, a) \ne 0$: the element $a$ is not separable algebraic over $K(t)$.

Proof of the claim. First, $K^h \subseteq \hat K$, as in Example 6.6.10, part 1, and $\hat K$ has the value group $\mathbb{Z}$. Second, let $h \in K$ with $\nu(h) = -e$, where $e > 0$ and $p \nmid e$. Then $\wp(y) = h$ has no solution $y \in \hat K$. Indeed, if $\nu(y) \ge 0$, then $\nu(\wp(y)) \ge 0$, and if $\nu(y) < 0$, then $\nu(\wp(y)) = p\nu(y) \in p\mathbb{Z}$. Third, let $J \subset \{1, 2, \dots\} \setminus \{n\}$ be finite, and let $M_J = K^h(r_j : j \in J)$. It is a finite Galois extension of $K^h$, the splitting field of the polynomials $X^p - X - x^{-e_j}$. The map $\rho \mapsto (\rho r_j - r_j)_{j \in J}$ is an injective homomorphism of $\operatorname{Gal}(M_J | K^h)$ into $\mathbb{F}_p^J$, because the roots of $X^p - X - x^{-e_j}$ are the $r_j + i$ with $i \in \mathbb{F}_p$. Assume that $r_n \in M_J$. Then $\chi_n(\rho) = \rho r_n - r_n$ is a homomorphism of $\operatorname{Gal}(M_J | K^h)$ into $\mathbb{F}_p$. An $\mathbb{F}_p$-linear form on a subspace of $\mathbb{F}_p^J$ extends to $\mathbb{F}_p^J$, so there are $a_j \in \mathbb{F}_p$ with $\chi_n(\rho) = \sum_ja_j(\rho r_j - r_j)$ for each $\rho$. Then $z = r_n - \sum_ja_jr_j$ is fixed by the Galois group, so $z \in K^h \subseteq \hat K$. But $\wp(z) = x^{-e_n} - \sum_ja_jx^{-e_j}$, and this element of $K$ has the value $-e$, where $e$ is the largest of $e_n$ and of the $e_j$ with $a_j \ne 0$. This contradicts the second point. So $r_n \notin M = K^h(r_j : j \ne n)$, because each element of $M$ lies in some $M_J$. Then $X^p - X - x^{-e_n}$ has no root in $M$. A polynomial $X^p - X - b$ over a field of characteristic $p$ without a root is irreducible: a monic factor of degree $j$ with $0 < j < p$ has the roots $r + i$ for $j$ values of $i \in \mathbb{F}_p$, so its coefficient at $X^{j-1}$ is $-(jr + \sum i)$, and $r$ would lie in the field. So there is an automorphism of $\tilde K$ over $M$ that maps $r_n$ to $r_n + 1$. It fixes $K^h$, so it lies in $G$, and it fixes each $r_j$ with $j \ne n$.

Status: a claim with a written proof. The example had one line by line check inside the project by a reader of the project who did not write it. The proof of the claim given here had no check by a second person.

This statement is not in Lean.

**Example 6.6.12 (a completion that is not the completion of a rational field of one variable).** Let $\ell \ne p$ be a prime, $m = 1$ and $\nu(x) = 1$. Let $R_\ell$ be the set of the formal sums $\sum_\gamma c_\gamma x^\gamma$ with $\gamma \in \mathbb{Z}[1/\ell]$ and $c_\gamma \in k$, with only finitely many $\gamma < b$ with $c_\gamma \ne 0$ for each $b \in \mathbb{R}$. The proofs of Lemma 6.2.6, parts 1 and 2, apply word for word with $\mathbb{Z}[1/\ell]$ in place of $\Gamma_S$. So $R_\ell$ is a complete valued field of rank one with the value group $\mathbb{Z}[1/\ell]$ and the residue field $k$, and the finite sums are dense in it. So $R_\ell$ is the closure of $k(x^{1/\ell^n} : n \ge 0) \subseteq \tilde K$, and $R_\ell \subseteq C_x$. Put

$$t = \sum_{i \ge 1}x^{i + 1/\ell^i} \in R_\ell, \qquad F = k(x, t).$$

1. Let $D$ be the closure of $F$ in $R_\ell$. Then $x^{1/\ell^n} \in D$ for each $n$. We use induction on $n$, and the case $n = 0$ is clear. Let $n \ge 1$, and assume $x^{1/\ell^{n-1}} \in D$. For $i < n$ the term $x^{i + 1/\ell^i} = x^i(x^{1/\ell^{n-1}})^{\ell^{n-1-i}}$ lies in $D$. So $y = x^{-n}\sum_{i \ge n}x^{i + 1/\ell^i} \in D$, and $y = x^{1/\ell^n}(1 + e)$ with $\nu(e) \ge 1 + 1/\ell^{n+1} - 1/\ell^n > 0$. Then $v = y^{\ell^n}/x = (1 + e)^{\ell^n} \in D$, and $\nu(v - 1) > 0$. The field $D$ is complete, and Hensel's lemma (fact (b) of Section 3.45) applies to $Z^{\ell^n} - v$: its reduction $Z^{\ell^n} - 1$ has the simple root $1$, because $\ell \ne p$. So it has a root $\omega \in D$ with the residue $1$. In $R_\ell$ its roots are the $\zeta(1 + e)$ with $\zeta^{\ell^n} = 1$, $\zeta \in k$. These $\ell^n$ roots of unity are distinct, and so are their residues. So $\omega = 1 + e$, and $x^{1/\ell^n} = y/\omega \in D$.
2. So $D = R_\ell$, $\hat F = R_\ell$, and $\Gamma_F = \mathbb{Z}[1/\ell]$ by Lemma 3.45.5, part 2. The element $t$ is transcendental over $K$: otherwise $F | K$ is finite, and (F4) gives $[\Gamma_F : \mathbb{Z}] < \infty$, which is false. So $F$ is in the Setting with $m = 1$.
3. The numbers. The group $\mathbb{Z}[1/\ell]/p\mathbb{Z}[1/\ell]$ is $\mathbb{Z}/p$, because $\ell$ is invertible modulo $p$. So $s = 1$. Split a sum in $R_\ell$ by the classes of the exponents modulo $p\mathbb{Z}[1/\ell]$, with the representatives $0, 1, \dots, p - 1$. The part of the class $i$ is $x^i$ times a sum with exponents in $p\mathbb{Z}[1/\ell]$, which is a $p$-th power, because $k$ is perfect. So $[R_\ell : R_\ell^p] \le p$, and by Lemma 6.1.3, $d = 1$. So $d = s = m = 1$, and $\Gamma_F$ is not finitely generated.
4. The field $F$ lies in no completion of a field $k(x')$ with $x' \in F$ and $\nu(x') \ne 0$: that completion has the cyclic value group $\mathbb{Z}\nu(x')$, and $\mathbb{Z}[1/\ell]$ is not cyclic. The field $F$ is not of dense type: by Lemma 6.5.4, part 1, $\Gamma_S$ would have a finite index in $\mathbb{Z}[1/\ell]$, but $\Gamma_S$ is $\mathbb{Z}\gamma$ or $\mathbb{Z}[1/p]\gamma$ with $\gamma \ne 0$, and $\mathbb{Z}\gamma$ has an infinite index in $\mathbb{Z}[1/\ell]$, while $\mathbb{Z}[1/p]\gamma \subseteq \mathbb{Z}[1/\ell]$ is impossible, because $\bigcap_np^n\mathbb{Z}[1/\ell] = 0$.
5. HR($F$) holds trivially, because $F = k(x, t)$. Let $F'$ be a finite separable extension of $F$ with an extension of $\nu$. Then $\hat F'$ is finite over $\hat F$, so $d' = 1$ by Lemma 6.2.1. The group $\Gamma_{F'}$ contains $\Gamma_F$ with a finite index, so $s' = 1$, by the argument of the proof of Lemma 6.5.4, part 2. So Theorem 6.6.7 gives HR($F'$). Theorem 5.1.1 also covers $F'$, because $s' = m$.

The example shows that for $s = m$ and a value group that is not finitely generated, $d = m$ does not mean that $F$ lies in the completion of a field $k(x')$. Chapter 4 does not apply to this field, because Theorem 4.1.3 needs a finitely generated value group.

Status: a claim with a written proof. The example had one line by line check inside the project by a reader of the project who did not write it, with another proof of part 1 (by Krasner's lemma). The proof of part 1 given here had no check by a second person.

This statement is not in Lean.

We know no field in the Setting for which Theorem 6.6.7 gives HR($F$) and no direct argument does. The fields of Examples 6.6.10 and 6.6.12 have the form $k(x, t)$, so HR($F$) is trivial for them, and their finite separable extensions are also covered by other results. The examples test the steps of the proofs. They do not show that the theorem reaches a new field.

### What stays open

After Theorem 6.6.3, the fields of the Setting that stay open are these: for each $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ and $p$-independent in $F$, we have $F \not\subseteq C_x$. So some $u \in F$ has a finite distance to the algebraic closure of $k(x)$. By Theorem 6.6.7 each such field has $d > s$. When $s < m$, the methods of Chapters 4 and 5 do not apply to them (Section 6.1). As a heuristic only, this case looks like the case of a finite distance in Chapter 4, over value groups with directions that are divisible by $p$. This is not a statement, and we do not prove it.

**Question 6.6.13 (the closure and the defect).** Let $(F, \nu)$ be in the Setting, and let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, with $F \subseteq C_x$. Does it follow that $d = s$? Does it follow that $d \le m$?

Status: answered. Section 6.10 answers the first part, and Section 6.8 answers the second part.

This statement is not in Lean.

Answer: the first part has the answer no, see Theorem 6.10.20: there is a field with $m = 1$, $s = 0$, $d = 1$ and $F \subseteq C_x$. Section 6.10 gives no such field with $m \ge 2$ (Question 6.10.28).

Answer: the second part has the answer yes, see Corollary 6.8.10.

**Question 6.6.14 (a bound for $d$).** Let $(F, \nu)$ be in the Setting. Is $d \le s + 1$, also when $\hat F$ is finite over no base $P_{x,S}$? For the fields of dense type $d = s$ by Lemma 6.5.4.

Status: answered in Section 6.10.

This statement is not in Lean.

Answer: no, see Theorem 6.10.15 ($m = 1$, $s = 0$, $d = 2$) and Corollary 6.10.17 (each $m \ge 1$, $s = m - 1$, $d = m + 1$).

**Question 6.6.15 (a $p$-independent $x$).** Let $(F, \nu)$ be in the Setting, and let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, with $F \subseteq C_x$, but assume that $x$ is not $p$-independent in $F$. Is there $x' \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, with $F \subseteq C_{x'}$?

Status: answered in Section 6.8. Theorem 6.6.7 does not need it, but a positive answer would let Theorem 6.6.3 apply to each field with $F \subseteq C_x$.

This statement is not in Lean.

Answer: yes, see Corollary 6.8.10 and Theorem 6.8.3.

Questions 6.5.6 and 6.5.7 are answered in part by Corollary 6.6.9 and Theorem 6.6.7, as described after Corollary 6.6.9. Question 6.5.5 stays open for the fields with $d = m + 1$ (Section 6.8).

### What this section does not prove

- It does not solve Problem 6.1.2. The fields with $s < m$ and $d > s$ for which no $p$-independent $x$ with $F \subseteq C_x$ exists stay open.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not prove M($F$) without Theorem 3.47.2 for the rational field $k(x, t')$. When $\Gamma_F$ is not finitely generated this is case (a) of that theorem, which has no literature support known to the project.
- It does not answer Questions 6.6.13, 6.6.14 and 6.6.15, and it does not answer Question 6.5.7 as it is posed.
- It does not give a field for which Theorem 6.6.7 gives HR($F$) and no direct argument does.

### Status

- Lemma 6.6.1, Theorem 6.6.3, Lemma 6.6.6 and Theorem 6.6.7 are claims with a written proof. They were read line by line by one reader of the project who did not write them, and the repairs of that reading are in the text. No outside expert has read them, and they are not in a journal.
- Lemma 6.6.4 and Proposition 6.6.5 are claims with a written proof. An earlier form of their proofs had the same reading. The forms given here use Lemmas 3.58.3 and 3.58.4 in place of results of [Kap42], and they had no check by a second person.
- Corollaries 6.6.8 and 6.6.9 depend on Proposition 3.50.7, on Theorem 3.47.2 in case (a), and on Lemma 3.45.8. Corollary 6.6.9 also depends on Lemma 6.5.4, which had no check by a second person.
- Lemma 6.6.2 gives standard facts. The quoted fact (F6) and the compactness of $G$ are standard, and we did not check where [Kuh-book] states (F6).
- Section 7.3 now gives the full proofs of the numbered statements of this section apart from Corollary 6.6.9 and the examples, and the notes above on repairs refer to those proofs.
- The parts of Examples 6.6.11 and 6.6.12 that are marked in their status lines had no check by a second person.
- Section 6.10 answers Question 6.6.14 and the first part of Question 6.6.13, both with no. Section 6.8 answers Question 6.6.15 and the second part of Question 6.6.13.
- Lemmas 6.6.1, 6.6.2, 6.6.4 and 6.6.6, Theorems 6.6.3 and 6.6.7 and Proposition 6.6.5 are in Lean in the form of the matching statements of Section 7.3 (the declarations named there). Corollaries 6.6.8 and 6.6.9 and the examples have no Lean line in this section. The map has no nodes for these statements yet.

### Notes and references

We know no source for Lemma 6.6.1 or for Theorem 6.6.3. This was not checked against the literature in full, and it does not show that they are new. A paper of Kuhlmann on henselian rationality (arXiv 1701.05508) and a paper of Dutta and Ghosh (arXiv 2609.03451, Corollary 9.1) prove henselian rationality for immediate function fields in a form that is close in spirit. We found no compactness argument in them. Their base fields differ from the field $k(x)$ of this section. The Krasner step (F2) is the mechanism of [KK09, Proposition 3.11].

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences of transcendental type, only through Lemmas 3.58.3 and 3.58.4. Not compared: we did not compare Lemma 6.6.4 and Proposition 6.6.5 with the paper.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types, through Definition 3.58.2 and Lemma 3.58.4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Proposition 3.11, for comparison only, through Lemma 3.45.11.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations, algebraic closures and the fundamental inequality, through (F1), (F4), (F5) and (F6).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through Lemmas 3.55.5 and 6.2.3.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Theorem 8.6A, through Lemma 3.55.5.
