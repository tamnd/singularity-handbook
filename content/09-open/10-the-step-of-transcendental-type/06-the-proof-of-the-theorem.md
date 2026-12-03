---
title: The proof of the theorem
nodes: []
sources: [KK09, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The proof of the theorem

This section proves Theorem 10.1.1. The parts are ready. Section 10.2 gives the rules (U), (C) and (D). Section 10.4 gives the Taylor bound (Lemma 10.4.1). Section 10.5 gives the state $R' = R_E[t']_{(\mathfrak{m}, t')}$ (Lemma 10.5.4). Lemma 10.6.1 puts them together for one finite set $Z$ of polynomials: this is Steps 1 to 4 of the plan in Section 10.1. The proof of the theorem then does Step 5, and it collects the facts on pseudo Cauchy sequences of Section 10.3. Remarks 10.6.2 and 10.6.3 say where each hypothesis is used.

### Setting

In this section $(F, \nu)$ is a valued function field over $k$ (Definition 10.2.1), with the valuation ring $\mathcal{O}_F$ and its maximal ideal $\mathfrak{m}_F$. The field $E$ satisfies $k \subseteq E \subseteq F$, and $t \in F$ is a limit of a pCs $(c_\rho)_{\rho \in \Lambda}$ in $E$ of transcendental type, with the distances $\gamma_\rho$. By Lemma 10.2.2 and Definition 10.2.1, part 3, $(E, \nu)$ and $(E(t), \nu)$ are valued function fields over $k$, so the notions of Section 10.2 apply to them. Lemma 10.6.1 does not assume that the rank is one.

### The ring for a finite set of polynomials

**Lemma 10.6.1 (Steps 1 to 4).** In this setting, assume M($E$). Let $Z \subseteq E[X] \setminus \{0\}$ be finite. Then there are $c \in E$, $\mu \in E^\times$ and a state $(R_E, D_E)$ of $E$ with the maximal ideal $\mathfrak{m}$ such that, with $t' = (t - c)/\mu$ and $R' = R_E[t']_{(\mathfrak{m}, t')}$, the following hold.

1. $\nu(t') > 0$, $t'$ is transcendental over $E$, $E(t') = E(t)$, and $(R', D_E)$ is a state of $E(t)$.
2. For each $g \in Z$, $g(c) \ne 0$, $g(c)$ is a monomial of $(R_E, D_E)$, $\nu(g(t)) = \nu(g(c))$, and $g(t)/g(c) \in R'^\times$. So $g(t)$ is a monomial of $(R', D_E)$.
3. The set $\{g(c) : g \in Z\}$ is totally ordered by divisibility in $R_E$, and the set $\{g(t) : g \in Z\}$ is totally ordered by divisibility in $R'$. For $g, h \in Z$, $g(t)$ divides $h(t)$ in $R'$ if and only if $\nu(g(t)) \le \nu(h(t))$, and then $g(c)$ divides $h(c)$ in $R_E$.

This is Steps 1 to 4 of the proof of Theorem 3.58.7.

Status: a result of this project. It is the part of the proof of Theorem 3.58.7 before Step 5, stated as a lemma. The proof is new in this form, and it is not yet in a journal.

Lean: Lemma 10.6.1 is not one statement in Lean. For $F = E(t)$ and a pCs indexed by $\mathbb{N}$, Steps 1 and 2 are inside the proof of `Singularity.T9Assembly.propertyMPseudoLimitStep_of_hypotheses`, and parts 2 and 3 for fixed $c$, $\mu$ and states are `Singularity.T9Steps.div_mem_of_taylor`, `Singularity.T9Steps.inv_div_mem_of_taylor`, `Singularity.T9Steps.isMonomial_aeval` and `Singularity.T9Steps.dividesIn_aeval` (PR #717). Lean uses the state $(R', D_E \cup \{t'\})$ in place of $(R', D_E)$. The equivalence with $\nu(g(t)) \le \nu(h(t))$ in part 3 is not in Lean. Section 10.8 describes this (Proposition 10.8.10 and Theorem 10.8.11).

*Proof.* Step 1: the choice of $c$, $\mu$ and $(R_E, D_E)$. Let $\rho_0$ be the largest of the indices $\rho_2(g)$, $g \in Z$. By the last sentence of Lemma 10.4.1, this index has the property of Lemma 10.4.1 for $Z$. Take indices $\rho_0 \le \rho < \sigma$, put $c = c_\sigma$ and $\mu = c_\sigma - c_\rho$, so that $\nu(\mu) = \gamma_\rho$ and $\mu \ne 0$, and put $t' = (t - c)/\mu$. Let
$$\Sigma_E = \{\mu\} \cup \{g^{[i]}(c)\mu^i : g \in Z,\ i \ge 0,\ g^{[i]} \ne 0\}.$$
This is a finite subset of $E$. Its elements are nonzero. Indeed, $\mu \ne 0$. Let $g \in Z$ and $i \ge 0$ with $g^{[i]} \ne 0$. Since $\sigma > \rho_0 \ge \rho_2(g)$, Lemma 10.3.7, part 4, gives $\nu(g^{[i]}(c_\sigma)) = \beta_i(g)$, and this is finite by Lemma 10.3.7, part 1. So $g^{[i]}(c) \ne 0$. By M($E$) (Definition 10.2.5), $E$ has a state $(A, D_A)$. Apply M($E$) to this state and to $\Sigma_E$. It gives a state $(R_E, D_E)$ of $E$, later than $(A, D_A)$, such that each element of $\Sigma_E$ is a monomial of $(R_E, D_E)$ and $\Sigma_E$ is totally ordered by divisibility in $R_E$. Let $\mathfrak{m}$ be the maximal ideal of $R_E$, and put $R' = R_E[t']_{(\mathfrak{m}, t')}$.

Step 2: $(R', D_E)$ is a state of $E(t)$. By Lemma 10.4.1, $\nu(t') = \gamma_\sigma - \gamma_\rho > 0$, $t'$ is transcendental over $E$, and $E(t') = E(t)$. So Lemma 10.5.4 applies to $(R_E, D_E)$ and $t'$. By its part 6, $(R', D_E)$ is a state of $E(t') = E(t)$. This proves part 1.

Step 3: each $g(t)$ is a monomial. Let $g \in Z$. Put $a = g(c)$, and let $I$ be the set of the $i \ge 1$ with $g^{[i]} \ne 0$. For $i \in I$ put $b_i = g^{[i]}(c)\mu^i$. The elements $a = g^{[0]}(c)\mu^0$ and $b_i$ lie in $\Sigma_E$. By Lemma 10.4.1, part 3, $a \ne 0$, $\nu(a) = \nu(g(t))$, and $\nu(b_i) > \nu(a)$ for $i \in I$. The elements $a$ and $b_i$ are comparable in $R_E$, because $\Sigma_E$ is totally ordered by divisibility. So rule (C) (Lemma 10.2.4, part 2) gives $a \mid b_i$, that is, $b_i/a \in R_E$. By Lemma 10.4.1, part 2,
$$g(t) = a + \sum_{i \in I}b_it'^i = a\Big(1 + \sum_{i \in I}\frac{b_i}{a}\,t'^i\Big).$$
The sum $\sum_{i \in I}(b_i/a)t'^i$ lies in $t'R'$, because $b_i/a \in R_E \subseteq R'$ and $i \ge 1$. By Lemma 10.5.4, part 8, the bracket is a unit of $R'$. So $g(t)/g(c) \in R'^\times$. The element $a$ is a monomial of $(R_E, D_E)$, so it is a monomial of $(R', D_E)$ by Lemma 10.5.4, part 7. The product of a monomial and a unit is a monomial (Lemma 10.2.4, part 4, with the unit as a monomial with exponent $0$). So $g(t)$ is a monomial of $(R', D_E)$. This proves part 2.

Step 4: comparison. The set $\{g(c) : g \in Z\}$ is a subset of $\Sigma_E$, so it is totally ordered by divisibility in $R_E$. Let $g, h \in Z$, and write $g(t) = g(c)v_g$ and $h(t) = h(c)v_h$ with $v_g, v_h \in R'^\times$ (Step 3). The elements $g(c)$ and $h(c)$ are comparable in $R_E$. Assume that $\nu(g(t)) \le \nu(h(t))$. Then $\nu(g(c)) \le \nu(h(c))$ by part 2, and rule (C) in $R_E$ gives $h(c)/g(c) \in R_E$. So
$$\frac{h(t)}{g(t)} = \frac{h(c)}{g(c)} \cdot \frac{v_h}{v_g} \in R',$$
and $g(t)$ divides $h(t)$ in $R'$. Conversely, if $g(t)$ divides $h(t)$ in $R'$, then $\nu(h(t)/g(t)) \ge 0$, because $R' \subseteq \mathcal{O}_F$ (Lemma 10.2.4, part 6). Since one of $\nu(g(t)) \le \nu(h(t))$ and $\nu(h(t)) \le \nu(g(t))$ holds, any two elements $g(t)$, $h(t)$ are comparable in $R'$. This proves part 3. $\square$

Three remarks on the proof.

- The nonzero coefficients. Section 3.58 puts into $\Sigma_E$ "the nonzero elements $g^{[i]}(c)\mu^i$". Step 1 shows that $g^{[i]}(c)\mu^i$ is nonzero whenever $g^{[i]}$ is a nonzero polynomial. So the word "nonzero" only removes the indices $i$ with $g^{[i]} = 0$. Without this remark, Step 3 would have to treat a nonzero $g^{[i]}$ with $g^{[i]}(c) = 0$. That term is $0$, so it would do no harm, but the remark makes the bookkeeping exact.
- The element $\mu$. Section 3.58 puts $\mu$ into $\Sigma_E$. The proof never uses that $\mu$ is a monomial of $(R_E, D_E)$. Steps 3 and 4 use only the elements $g^{[i]}(c)\mu^i$. So $\mu$ can be removed from $\Sigma_E$. It does no harm.
- The weak inequality. Step 3 uses $\nu(b_i) > \nu(a)$ only through rule (C), which needs only $\nu(b_i) \ge \nu(a)$. So Step 3 works with the weak inequality. In Lemma 10.4.1 the equality $\nu(g(t)) = \nu(g(c))$ comes from Lemma 10.3.7, part 3, and not from the strict inequality. With only the weak inequality and $g(c) \ne 0$, Step 3 itself gives this equality, because the bracket is a unit and a unit has the value $0$ (Remark 10.4.4, part 2). So the proof of Theorem 10.1.1 does not need the strict form of Lemma 10.4.1, part 3.

### The proof of Theorem 10.1.1

*Proof of Theorem 10.1.1.* Step 0: the facts on the pCs. By Lemma 10.3.7, part 3, $t$ is transcendental over $E$. By Lemma 10.3.8, part 3, $E(t)|E$ is immediate. Lemma 10.3.11, part 3, with $L = F$, gives the last claim: a pCs in $E$ with the limit $t$ is of transcendental type over $E$ if and only if it is of transcendental type over $E^h$. Here we use that $F$ has rank one. The valuation is not trivial on $E$, because the values $\gamma_\rho = \nu(c_\sigma - c_\rho)$ form a strictly increasing family in $\nu(E^\times)$ (Lemma 10.3.4, part 2), so $\nu(E^\times)$ has at least two elements. So $E$ and $E(t)$ are valued function fields over $k$ of rank one: their value groups are nonzero subgroups of the archimedean group $\Gamma_F$.

It remains to prove M($E(t)$). By Definition 10.2.5 we must show two things: $E(t)$ has a state, and for each state $(A_0, D_0)$ of $E(t)$ and each finite $\Sigma \subseteq E(t)^\times$ there is a later state in which $\Sigma$ is a set of monomials, totally ordered by divisibility.

A state exists. Lemma 10.6.1 for $Z = \{1\}$ gives a state $(R', D_E)$ of $E(t)$.

Step 5. Let $(A_0, D_0)$ be a state of $E(t)$, and let $\Sigma \subseteq E(t)^\times$ be finite.

(a) The generators of $A_0$. By Definition 10.2.3, part 1, $A_0 = B_{\mathfrak{q}}$ for a finitely generated $k$-algebra $B$ and a prime ideal $\mathfrak{q}$ of $B$. As in the proof of Lemma 10.5.4, part 3, we may take $B \subseteq A_0$ and $\mathfrak{q} = \mathfrak{m}_{A_0} \cap B$. Write $B = k[g_1, \dots, g_r]$, and omit the $g_i$ that are $0$. Since $\nu$ dominates $A_0$, we have $\mathfrak{m}_{A_0} = \mathfrak{m}_F \cap A_0$, and so $\mathfrak{q} = \mathfrak{m}_F \cap B$.

(b) The elements of $D_0$ are nonzero. Let $D_0 = \{y_1, \dots, y_e\}$, part of a regular system of parameters $y_1, \dots, y_n$ of $A_0$, with $n = \dim A_0$. If some $y_j$ were $0$, then the maximal ideal of $A_0$ would be generated by the $n - 1$ other elements, and Krull's height theorem (Section 10.5, fact 2) would give $\dim A_0 \le n - 1$. This is not possible. So $D_0 \subseteq E(t)^\times$.

(c) The set $Z$. The element $t$ is transcendental over $E$ (Step 0). So each element of $E(t)^\times$ can be written $a(t)/b(t)$ with $a, b \in E[X] \setminus \{0\}$. Write in this way each element of the finite set $\{g_1, \dots, g_r\} \cup D_0 \cup \Sigma$. Let $Z$ be the finite set of all these polynomials $a$ and $b$, together with the products $ab'$ and $a'b$ for each two elements $a(t)/b(t)$ and $a'(t)/b'(t)$ of $\Sigma$. All of them are nonzero.

(d) The state. Lemma 10.6.1 for this $Z$ gives $c$, $\mu$, a state $(R_E, D_E)$ of $E$ and the state $(R', D') = (R', D_E)$ of $E(t)$.

(e) Each element of $D_0$ and of $\Sigma$ is a monomial of $(R', D')$. Let $x = a(t)/b(t)$ be one of them. By Lemma 10.6.1, part 2, $a(t) = a(c)v_a$ and $b(t) = b(c)v_b$ with $v_a, v_b \in R'^\times$, and $a(t)$ and $b(t)$ are monomials of $(R', D')$. By Lemma 10.2.4, part 4, the quotient $x$ is a monomial of $(R', D')$.

(f) $A_0 \subseteq R'$. Let $g_i = a(t)/b(t)$. Since $g_i \in A_0$ and $\nu$ dominates $A_0$, $\nu(g_i) \ge 0$ (Lemma 10.2.4, part 6). By Lemma 10.6.1, part 2, $\nu(a(c)) - \nu(b(c)) = \nu(a(t)) - \nu(b(t)) = \nu(g_i) \ge 0$. By Lemma 10.6.1, part 3, $a(c)$ and $b(c)$ are comparable in $R_E$, and rule (C) gives $a(c)/b(c) \in R_E$. So
$$g_i = \frac{a(c)}{b(c)} \cdot \frac{v_a}{v_b} \in R'.$$
So $B = k[g_1, \dots, g_r] \subseteq R'$, because $k \subseteq R_E \subseteq R'$. Let $s \in B \setminus \mathfrak{q}$. Then $s \in \mathcal{O}_F$ and $s \notin \mathfrak{m}_F$, by (a), so $\nu(s) = 0$. Since $s \in R'$, rule (U) (Lemma 10.2.4, part 1) for the state $(R', D')$ gives $s \in R'^\times$. So $A_0 = B_{\mathfrak{q}} \subseteq R'$.

(g) $(R', D')$ is later than $(A_0, D_0)$. This follows from (e) and (f) and Definition 10.2.3, part 5.

(h) $\Sigma$ is totally ordered by divisibility in $R'$. Let $\sigma_1 = a(t)/b(t)$ and $\sigma_2 = a'(t)/b'(t)$ be two elements of $\Sigma$, with $\nu(\sigma_1) \ge \nu(\sigma_2)$. Then $\nu(a(t)b'(t)) \ge \nu(a'(t)b(t))$. The polynomials $ab'$ and $a'b$ lie in $Z$. By Lemma 10.6.1, part 3, applied to $g = a'b$ and $h = ab'$, the element $(a'b)(t)$ divides $(ab')(t)$ in $R'$. So
$$\frac{\sigma_1}{\sigma_2} = \frac{a(t)b'(t)}{a'(t)b(t)} \in R',$$
and $\sigma_2$ divides $\sigma_1$ in $R'$. Any two elements of $\Sigma$ are comparable in this way.

By (g), (e) and (h), $(R', D')$ is a state later than $(A_0, D_0)$, each element of $\Sigma$ is a monomial of it, and $\Sigma$ is totally ordered by divisibility in $R'$. So M($E(t)$) holds. $\square$

Part (h) is the reason for the products $ab'$ and $a'b$ in $Z$. The elements $a(t)$, $b(t)$, $a'(t)$ and $b'(t)$ are monomials, and they are pairwise comparable by Lemma 10.6.1, part 3. But comparability of the four elements does not give comparability of the two quotients $\sigma_1$ and $\sigma_2$ in general. Lemma 10.6.1, part 3, for the two products gives it directly (Exercise 2).

### Where the hypotheses are used

**Remark 10.6.2 (where each hypothesis is used).** We go through the hypotheses of Theorem 10.1.1 and the facts that the proof uses.

1. M($E$) is used once, in Step 1 of the proof of Lemma 10.6.1. Step 5 applies Lemma 10.6.1 once, so M($E$) is used once for each pair $(A_0, D_0)$, $\Sigma$, and once more for the existence of a state. It is applied to the state $(A, D_A)$ of $E$ that M($E$) itself provides, and the proof does not need the state $(R_E, D_E)$ to be later than a given state of $E$.
2. The transcendental type is used only through Lemma 10.4.1, that is, through Lemma 10.3.7, part 4. It gives the center $c$, the scale $\mu$ and the three facts $\nu(t') > 0$, $\nu(g(c)) = \nu(g(t))$ and $\nu(g^{[i]}(c)\mu^i) > \nu(g(c))$. It is also used in Step 0, for the transcendence of $t$ and for the immediate extension.
3. The condition $\nu(t') > 0$ is used only in Lemma 10.5.4, part 5, to show that $\nu$ dominates $R'$. The domination is part of the claim that $(R', D_E)$ is a state, and it is then used through $R' \subseteq \mathcal{O}_F$ in Step 4 of the proof of Lemma 10.6.1, and through rule (U) for the state $(R', D_E)$ in Step 5 (f). Part 8 of Lemma 10.5.4, for the units $1 + t'R'$, does not use it: $t'$ lies in the maximal ideal of $R'$ by the choice of the localization.
4. The transcendence of $t$ over $E$ is used in Lemma 10.5.4, part 1, for the polynomial ring $R_E[t']$, and in Step 5 (c), to write each element of $E(t)^\times$ as $a(t)/b(t)$.
5. That $F$ is a valued function field over $k$ is used to make $E$ and $E(t)$ valued function fields (Lemma 10.2.2). That $F$ has rank one is used only in Step 0, for the claim on the henselization (Lemma 10.3.11) and for the rank of $E$ and $E(t)$.
6. Krull's height theorem is used in Theorem 10.5.2, for the upper bound of the dimension, and in Step 5 (b), to see that the elements of $D_0$ are nonzero.
7. The proof does not use that $k$ is algebraically closed or perfect, and it does not use the characteristic of $k$. It has no condition of separability and no $p$-basis: the extension $E(t)|E$ is purely transcendental. Separability enters only when one passes from $E(t)$ to a finite extension, through Lemma 3.45.8 or Lemma 3.45.11, as in Corollary 10.7.7.
8. The proof of M($E(t)$) does not use density, and it does not use Lemma 10.3.8, part 2. So it does not use the axiom of choice beyond the choices of finitely many elements. The claim on the henselization in Step 0 uses the density of $E$ in $E^h$ (Lemma 10.3.11, part 1). It uses Lemma 10.3.8, part 2, only for the transcendence of $t$ in the proof of Lemma 10.3.11, part 2, and Lemma 10.3.7, part 3, gives this transcendence directly, as the end of Section 10.3 notes.

Status: a reading of the proof. Points 1, 2, 5 and 7 are in the text after the proof of Theorem 3.58.7. Points 3, 4, 6 and 8 are added here.

This statement is not yet in Lean.

**Remark 10.6.3 (the rank is not used in the proof of M).** The proof of M($E(t)$) in Step 5 uses Lemma 10.6.1, the rules of Lemma 10.2.4, and Krull's height theorem. Lemma 10.6.1 uses Lemma 10.4.1, Lemma 10.3.7 and Lemma 10.5.4. None of these results assumes that the rank is one. The rules and the notions of state and of M in Section 10.2 make sense for a valued function field of any rank (Definitions 10.2.1, 10.2.3 and 10.2.5). So the proof gives the following statement: let $(F, \nu)$ be a valued function field over $k$ of any rank, let $k \subseteq E \subseteq F$, and let $t \in F$ be a limit of a pCs in $E$ of transcendental type. If M($E$) holds, then M($E(t)$) holds. Rank one is used only in Lemma 10.3.11, that is, for the claim on the henselization, and in the setting of Section 3.45, where M is studied for valued function fields of rank one.

Status: a result of this project, by a reading of the proof above. It is not stated in Section 3.58. A reading inside the project (research notes, full-reading-1-chapter10) checked that no step of the proof of M($E(t)$) uses the rank. An outside expert has not read it. We do not claim that it gives a new case of local uniformization: Lemma 3.45.6, which passes from M to local uniformization, is stated in Section 3.45 for rank one.

This statement is not yet in Lean.

### Exercises

1. Let $Z = \{X - b\}$ with $b \in E$. Follow Lemma 10.6.1 for this $Z$. Show that $t - b = (c - b)(1 + \mu t'/(c - b))$, and that $\mu/(c - b) \in R_E$. Hint: by Exercise 1 of Section 10.4, $\nu(c - b) = \nu(t - b) < \gamma_\rho = \nu(\mu)$.
2. Let $A = k[x_1, x_2]_{(x_1, x_2)}$, with a valuation $\nu$ of $k(x_1, x_2)$ that dominates $A$ and has $\nu(x_1) = \nu(x_2) = 1$ (for example the monomial valuation). Write $\sigma_1 = x_2 = a/b$ with $a = x_1x_2$ and $b = x_1$, and $\sigma_2 = x_1 = a'/b'$ with $a' = x_1$ and $b' = 1$. Show that the four elements $a$, $b$, $a'$ and $b'$ are monomials of $(A, \{x_1, x_2\})$ that are pairwise comparable in $A$, and that $\nu(\sigma_1) = \nu(\sigma_2)$, but that $\sigma_1$ and $\sigma_2$ are not comparable in $A$. Show that the products $ab' = x_1x_2$ and $a'b = x_1^2$ are not comparable in $A$. Explain how Step 5 (c) avoids this problem.
3. In the setting of Lemma 10.6.1, let $g, h \in Z$ with $\nu(g(t)) = \nu(h(t))$. Show that $g(t)/h(t)$ is a unit of $R'$. Hint: rule (C) in both directions, or rule (U).
4. Show that the conclusion of Lemma 10.6.1, part 2, holds for each product of elements of $Z$, with the same $c$, $\mu$ and $(R_E, D_E)$. Does part 3 hold for the products as well? Hint: for part 3, compare with Exercise 2.
5. Assume, in addition to the hypotheses of Theorem 10.1.1, that $(A_E, D_{A_E})$ is a given state of $E$. Modify Step 1 of the proof of Lemma 10.6.1 so that $(R_E, D_E)$ is later than $(A_E, D_{A_E})$. Show that then the state $(R', D_E)$ contains $A_E$, and that each element of $D_{A_E}$ is a monomial of $(R', D_E)$.

### What this section does not prove

- It does not prove M($E(t)$) when the approximation type of $t$ over $E$ is algebraic. Section 10.7 shows where the proof stops in that case (Remark 10.7.5).
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more. That problem is open.
- It does not give a formal proof. Section 10.8 describes the Lean proof `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` of `Singularity.PropertyMPseudoLimitStep` (PR #717). That proof follows Steps 1 to 4, and it replaces Step 5 by the finite set form of M and `Singularity.T2Transfer.hasPropertyM_of_forall_finset`.

### Status

- Lemma 10.6.1 is Steps 1 to 4 of the proof of Theorem 3.58.7, stated as a lemma. The proof of Theorem 10.1.1 is the proof of Theorem 3.58.7, with the details of Steps 1 to 5 written out. It is a result of this project, new in this form, and not yet in a journal. It was read inside the project only: the reading of Section 3.58 (research notes, full-reading-2-chapter3) and the reading of this chapter (research notes, full-reading-1-chapter10). Neither found a false step. An outside expert has not read it.
- Remark 10.6.2 restates the text after the proof of Theorem 3.58.7, with four points added. Remark 10.6.3 is a reading of the proof, and the reading of this chapter checked it.
- Parts 2 and 3 of Lemma 10.6.1 are in Lean for fixed data, without the equivalence with the values in part 3, and Steps 1 and 2 are inside the Lean proof of Theorem 10.1.1 (PR #717). The proof of Theorem 10.1.1 in this section is not in Lean in this form: the Lean proof replaces Step 5 (Section 10.8, Theorem 10.8.11). The remarks of this section are not in Lean.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. The method of this section is theirs, with the lemma of Kaplansky in place of density. Lemma 3.9 there treats the step of transcendental type in the language of smooth uniformization. No proof of this section uses it.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Krull's height theorem (Section 13), through Section 10.5.
