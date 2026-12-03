---
title: The Taylor bound
nodes: []
sources: [Kap42, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Taylor bound

This section proves the Taylor bound of transcendental type (Lemma 10.4.1). It is the only place where the proof of Theorem 10.1.1 uses the transcendental type. For a finite set $Z$ of nonzero polynomials, it gives a center $c \in E$ and a scale $\mu \in E^\times$ such that the new variable $t' = (t - c)/\mu$ has a positive value, and such that in the Taylor expansion of each $g(t)$, $g \in Z$, in powers of $t'$ the constant term has the strictly smallest value. The section then discusses the choice of the center and of the scale, and it compares the lemma with the dense case (Lemma 3.45.9) and with the normalization of Knaf and Kuhlmann [KK09, Lemma 2.18].

### Setting

In this section $(L, \nu)$ is a valued field, $E \subseteq L$ is a subfield, and $t \in L$ is a limit of a pCs $(c_\rho)_{\rho \in \Lambda}$ in $E$ of transcendental type, with the distances $\gamma_\rho$ (Definition 10.3.3). We do not assume that the rank is one. For a nonzero $g \in E[X]$ we write $\beta_i(g)$ for the numbers of Lemma 10.3.7 and $\rho_2(g)$ for an index as in Lemma 10.3.7, part 4.

### The lemma

**Lemma 10.4.1 (the Taylor bound of transcendental type).** Let $Z \subseteq E[X] \setminus \{0\}$ be finite. Then there is $\rho_0 \in \Lambda$ with the following property. Let $\rho_0 \le \rho < \sigma$, put $c = c_\sigma$, take any $\mu \in E^\times$ with $\nu(\mu) = \gamma_\rho$ (for example $\mu = c_\sigma - c_\rho$), and put $t' = (t - c)/\mu$. Then:

1. $\nu(t') = \gamma_\sigma - \gamma_\rho > 0$;
2. $g(t) = \sum_{i \ge 0}g^{[i]}(c)\,\mu^i\,t'^i$ for each $g \in Z$;
3. for each $g \in Z$: $g(c) \ne 0$, $\nu(g(c)) = \nu(g(t))$, and $\nu(g^{[i]}(c)\mu^i) > \nu(g(c))$ for each $i \ge 1$ with $g^{[i]} \ne 0$.

The element $t'$ is transcendental over $E$, and $E(t') = E(t)$. The largest of the indices $\rho_2(g)$, $g \in Z$, is an index $\rho_0$ with this property.

This is Lemma 3.58.6, with the last sentence added.

Status: a result of this project. It is a form of [KK09, Lemma 2.18], with the normalization $\nu(t') > 0$ and the least value at the constant term. The proof is new in this form, and it is not yet in a journal.

Lean: for a pCs indexed by $\mathbb{N}$ and $\mu = c_\sigma - c_\rho$, this is `Singularity.T9TaylorBound.exists_taylorBound`. It is proved in Lean (PR #694). The Lean proof of Theorem 10.1.1 uses it through `Singularity.T9Assembly.taylorBound_holds` (PR #717). Section 10.8 describes it.

*Proof.* Let $\rho_0$ be the largest of the finitely many indices $\rho_2(g)$, $g \in Z$. Let $\rho_0 \le \rho < \sigma$, and let $c$, $\mu$ and $t'$ be as in the statement. An element $\mu$ with $\nu(\mu) = \gamma_\rho$ exists: $\mu = c_\sigma - c_\rho$ is one, by the definition of $\gamma_\rho$.

(1) Since $t$ is a limit, $\nu(t - c_\sigma) = \gamma_\sigma$. So $\nu(t') = \gamma_\sigma - \gamma_\rho$, and this is positive, because $(\gamma_\rho)$ is strictly increasing (Lemma 10.3.4, part 2).

(2) This is the Taylor formula at $c$ (Lemma 10.3.2, part 3), with $t - c = \mu t'$.

(3) Let $g \in Z$, and write $\beta_i = \beta_i(g)$. By Lemma 10.3.7, part 4, every index $\tau \ge \rho_2(g)$ has $\nu(g^{[i]}(c_\tau)) = \beta_i$ for all $i \ge 0$. Both $\sigma$ and $\rho$ are such indices, because $\sigma > \rho \ge \rho_0 \ge \rho_2(g)$. At the index $\sigma$ this gives $\nu(g(c)) = \beta_0$ and $\nu(g^{[i]}(c)) = \beta_i$. By Lemma 10.3.7, parts 1 and 3, $\beta_0 = \nu(g(t))$ and $\beta_0$ is finite. So $g(c) \ne 0$ and $\nu(g(c)) = \nu(g(t))$. At the index $\rho$, Lemma 10.3.7, part 4, gives $\beta_0 < \beta_i + i\gamma_\rho$ for each $i \ge 1$ with $g^{[i]} \ne 0$. So
$$\nu(g^{[i]}(c)\mu^i) = \beta_i + i\gamma_\rho > \beta_0 = \nu(g(c)).$$

The last sentence. By Lemma 10.3.7, part 3, $t$ is transcendental over $E$. The map $t \mapsto t' = (t - c)/\mu$ is an affine change of the variable with coefficients in $E$. So $t'$ is transcendental over $E$, and $E(t') = E(t)$, because $t = c + \mu t'$. $\square$

The proof uses the two indices in different ways. The center $c = c_\sigma$ is taken at the later index $\sigma$. There, the values of $g(c)$ and of the $g^{[i]}(c)$ are the stable values $\beta_0$ and $\beta_i$. The scale $\mu$ has the value $\gamma_\rho$ of the earlier index. Lemma 10.3.7, part 4, at the index $\rho$ says that the coefficients $g^{[i]}(c)\mu^i$ with $i \ge 1$ have values larger than $\beta_0$. The gap $\gamma_\sigma - \gamma_\rho$ is the value of $t'$.

Section 3.58 takes, for $\rho_0$, the largest of the indices $\rho_2(g)$ and of further indices after which $\nu(g^{[i]}(c_\rho))$ is constant. These further indices are not needed: Lemma 10.3.7, part 4, already includes the constancy of $\nu(g^{[i]}(c_\rho))$ for $\rho \ge \rho_2(g)$. The extra indices do no harm.

### The choice of the center and of the scale

**Remark 10.4.2 (why two indices).** The lemma takes the center at the index $\sigma$ and the scale at the earlier index $\rho$. The two simpler choices do not work. With the center $c_\rho$ and a scale $\mu$ with $\nu(\mu) = \gamma_\rho$, the new variable $(t - c_\rho)/\mu$ has the value $0$. With the center $c_\sigma$ and a scale of the value $\gamma_\sigma$, it has the value $0$ again. A variable of the value $0$ does not lie in the maximal ideal of a ring dominated by $\nu$. So the ring $R_E[t']_{(\mathfrak{m}, t')}$ of Step 2 of the proof of Theorem 10.1.1 would not be dominated by $\nu$ (Remark 10.5.5). The value of the scale must be strictly below the value $\nu(t - c)$, because $\nu(t') = \nu(t - c) - \nu(\mu)$. It is enough that it is also at least $\gamma_{\rho^*}$ for the index $\rho^*$ of Lemma 10.4.3. That lemma makes this precise.

The value of the scale need not be positive. Lemma 3.45.9, in the dense case, asks $\nu(\mu) > 0$. Here $\nu(\mu) = \gamma_\rho$ can be negative, and in Proposition 10.7.4 all the values $\gamma_\rho$ are negative. Steps 2 to 5 of the proof of Theorem 10.1.1 use only $\nu(t') > 0$.

Status: elementary.

This statement is not yet in Lean.

**Lemma 10.4.3 (a free choice of the center and of the scale).** Let $Z \subseteq E[X] \setminus \{0\}$ be finite, and let $\rho^* \in \Lambda$ be an index with $\rho^* \ge \rho_2(g)$ and $\rho^* \ge \rho_2(g^{[i]})$ for each $g \in Z$ and each $i$ with $g^{[i]} \ne 0$. Let $\mu \in E^\times$ with $\nu(\mu) \ge \gamma_{\rho^*}$, let $c \in E$ with $\nu(t - c) > \nu(\mu)$, and put $t' = (t - c)/\mu$. Then $\nu(t') > 0$, and parts 2 and 3 of Lemma 10.4.1 hold for this $c$ and this $\mu$.

This is a variant of Lemma 3.58.6. Section 3.58 does not state it.

Status: a result of this project, proved here. A reading inside the project (research notes, full-reading-1-chapter10) checked the proof line by line and found no false step. An outside expert has not read it.

This statement is not yet in Lean.

*Proof.* First, $\nu(t') = \nu(t - c) - \nu(\mu) > 0$. Part 2 is the Taylor formula. For part 3 let $g \in Z$. We have $\nu(t - c) > \nu(\mu) \ge \gamma_{\rho^*}$. Lemma 10.3.8, part 1, for the polynomial $g$ and the index $\rho^* \ge \rho_2(g)$ gives $\nu(g(c)) = \nu(g(t)) = \beta_0(g)$, which is finite. So $g(c) \ne 0$. For each $i$ with $g^{[i]} \ne 0$, Lemma 10.3.8, part 1, for the polynomial $g^{[i]}$ and the index $\rho^* \ge \rho_2(g^{[i]})$ gives $\nu(g^{[i]}(c)) = \nu(g^{[i]}(t))$, and this is $\beta_i(g)$ by Lemma 10.3.7, part 3, for $g^{[i]}$. Let $i \ge 1$. Since $\nu(\mu) \ge \gamma_{\rho^*}$ and $i \ge 1$, Lemma 10.3.7, part 4, at the index $\rho^*$ gives
$$\nu(g^{[i]}(c)\mu^i) = \beta_i(g) + i\nu(\mu) \ge \beta_i(g) + i\gamma_{\rho^*} > \beta_0(g) = \nu(g(c)). \qquad \square$$

So the center can be any element of $E$ nearer to $t$ than the scale, and the scale can be any element of $E^\times$ whose value is at least $\gamma_{\rho^*}$. The center need not be an element of the pCs. Lemma 10.4.1 is the case $c = c_\sigma$ and $\nu(\mu) = \gamma_\rho$ with $\rho^* \le \rho < \sigma$, except that Lemma 10.4.1 needs the smaller index $\max_g\rho_2(g)$.

### Comparison with the dense case and with Knaf and Kuhlmann

**Remark 10.4.4 (comparisons).** Three comparisons.

1. The dense case. Lemma 3.45.9 gives, for $E$ dense in $E(y)$, a center $c$ and a scale $\mu$ with $\nu(\mu) > 0$ such that $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$ for $i \ge 1$, the weak inequality. Density gives centers as near to $y$ as we like, so there is no bound like $\gamma_{\rho_0}$. Lemma 10.4.1 replaces density by Lemma 10.3.7, and it gives the strict inequality.
2. The weak inequality is enough for Step 3 of the proof of Theorem 10.1.1. If $g(c) \ne 0$, $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$ for each $i \ge 1$, and $\nu(t') > 0$, then the bracket in Step 3 lies in $1 + t'R'$, so it is a unit, and then also $\nu(g(t)) = \nu(g(c))$. Example 10.7.3, part 7, shows a case of equality in which Step 3 still works.
3. Knaf and Kuhlmann. [KK09, Lemma 2.18] gives, for an element of transcendental approximation type, a center $a$ and a scale $b$ with $\nu((z - a)/b) = 0$, such that the values $\nu(f^{[i]}(a)b^i)$ are pairwise distinct and $\nu(f(z))$ is their minimum, for finitely many $f$ at once. That normalization does not give a monomial in a state, because the new variable has the value $0$, and a state needs it in the maximal ideal. Lemma 10.4.1 uses $\nu(t') > 0$ and puts the least value at the constant term.

Status: comparisons. Part 2 is elementary.

This statement is not yet in Lean.

### Exercises

1. Let $b \in E$ and $Z = \{X - b\}$. Show that $\beta_0 = \nu(t - b)$, and that each index $\rho_0$ with $\gamma_{\rho_0} > \nu(t - b)$ works in Lemma 10.4.1. Hint: Lemma 10.3.8, part 1, says that $\nu(t - b) < \gamma_\rho$ for some $\rho$.
2. Let $\rho < \sigma$ and $\mu = c_\sigma - c_\rho$. Show that $T = (t - c_\rho)/\mu$ has the value $0$ and the residue $1$, and that $T - 1 = (t - c_\sigma)/\mu$ is the variable $t'$ of Lemma 10.4.1. This is the shift from $\psi$ to $\psi''$ in the proof of Proposition 3.47.8.
3. In the setting of Lemma 10.4.1, let $Z = \{g\}$ and assume that $\rho$ is an index with $\nu(g^{[i]}(c_\sigma)\mu^i) < \nu(g(c_\sigma))$ for some $i \ge 1$ and some $\sigma > \rho$. Show that $g(t)$ is not $g(c_\sigma)$ times a unit of $R' = R_E[t']_{(\mathfrak{m}, t')}$ for any state $(R_E, D_E)$ of $E$ in which $g^{[i]}(c_\sigma)\mu^i$ and $g(c_\sigma)$ are monomials. Hint: for large $\sigma$ the values $\nu(g(t))$ and $\nu(g(c_\sigma))$ are equal, so the values alone do not decide. Use the Gauss valuation $w(\sum_je_jt'^j) = \min_j\nu(e_j)$ on $E(t')$ (Volume 3, Lemma 3.3.2). Show that $w \ge 0$ on $R'$, and that $w$ is negative on the bracket $g(t)/g(c_\sigma)$.
4. Prove Lemma 10.4.1 for $Z = \{g\}$ with $g$ of degree 1 without Lemma 10.3.7.

### What this section does not prove

- It does not give a bound for $\rho_0$ in terms of $Z$. The index comes from Lemma 10.3.7, which is not effective. In the examples of Section 10.7 we compute it by hand.
- It does not treat a pCs of algebraic type. Then the conclusion of part 3 fails for some $g$ (Remark 10.7.5).

### Status

- Lemma 10.4.1 is Lemma 3.58.6. It is a result of this project, a form of [KK09, Lemma 2.18]. The proof is new in this form, and it is not yet in a journal.
- Lemma 10.4.3 is a variant of Lemma 3.58.6 that Section 3.58 does not state. It is proved here, and a reading inside the project (research notes, full-reading-1-chapter10) checked it. The proof of Theorem 10.1.1 does not use it.
- Remarks 10.4.2 and 10.4.4 are comparisons. Lemma 10.4.1 is proved in Lean for a pCs indexed by $\mathbb{N}$ (PR #694, Section 10.8). The other statements of this section are not in Lean.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Used: through Lemma 10.3.7.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Lemma 2.18, for comparison in Remark 10.4.4. No proof of this section uses it.
