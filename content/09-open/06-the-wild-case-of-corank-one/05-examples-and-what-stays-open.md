---
title: Examples and what stays open
nodes: []
sources: [KK09, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Examples and what stays open

This section gives a family of dense bases in each dimension (Proposition 6.5.1), and it shows that a condition of the family is needed (Example 6.5.2). It gives fields with $m = 3$ and $s = 0$ to which Section 6.3 applies (Example 6.5.3). It computes the numbers of a field of dense type (Lemma 6.5.4). It then lists the cases of Problem 6.1.2 that stay open, and what was checked by a computer.

### A family of dense bases

In this subsection $k$ is perfect, $m \ge 1$, the values $\gamma_i = \nu(x_i)$ are linearly independent over $\mathbb{Q}$, $S \ne \emptyset$, and $P = \Sigma_S$, with the notation of Lemma 6.2.6. For $a \in \mathbb{Z}^m$ we write $\nu(x^a) = \sum_ia_i\gamma_i$. Put $\mu = \max_{j \in S}|\gamma_j| > 0$.

**Proposition 6.5.1 (a family of dense bases).** Let $c_i \in k^\times$, $a_i \in \mathbb{Z}^m$ and $j_i \in S$ for $i \ge 1$. Assume that each $j \in S$ is equal to $j_i$ for infinitely many $i$, and that there is $\delta > \mu$ with $\nu(x^{a_{i+1}}) - \nu(x^{a_i}) \ge \delta$ for each $i$. Put

$$t = \sum_{i \ge 1}c_ix^{a_i}x_{j_i}^{1/p^i}.$$

Then $t \in P$, $t$ is transcendental over $k(x)$, and $E = k(x, t)$ is dense in $P$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it. The project does not know a source for it in this form, and this was not checked against the literature in full.

This statement is not in Lean.

*Proof.* Let $v_i = \nu(x^{a_i}) + \gamma_{j_i}/p^i$, the value of the term $i$. Then

$$v_{i+1} - v_i \ge \delta - \mu\Big(\frac1{p^{i+1}} + \frac1{p^i}\Big) \ge \delta - \mu\Big(\frac1p + \frac1{p^2}\Big) \ge \delta - \frac34\mu > \delta - \mu.$$

Put $\delta' = \delta - \mu > 0$. So the values $v_i$ increase, with gaps greater than $\delta'$, and they tend to infinity. Distinct elements of $\Gamma_S$ have distinct real values, so the exponents of the terms are distinct, and only finitely many of them lie below each bound. So $t \in \Sigma_S = P$.

Let $\bar E$ be the closure of $E$ in $P$, and for $n \ge 0$ let $K^{(n)} = k(x_i^{1/p^n}, x_j : i \in S, j \notin S)$. We show by induction on $n$ that $K^{(n)} \subseteq \bar E$. For $n = 0$ this is clear, because $K^{(0)} = k(x)$. Assume $K^{(n)} \subseteq \bar E$, and let $j \in S$. Choose $i \ge n + 1$ with $j_i = j$, and put $N = i - n - 1 \ge 0$. The Frobenius formula of Lemma 6.2.6, part 3, gives

$$t^{p^N} = \sum_{l \ge 1}c_l^{p^N}x^{p^Na_l}x_{j_l}^{p^{N-l}}.$$

For $l \le i - 1$ we have $N - l \ge -n$, so $x_{j_l}^{p^{N-l}}$ is an integer power of $x_{j_l}$ or a $p^e$-th root of it with $e \le n$. So these terms lie in $K^{(n)} \subseteq \bar E$. Let $w$ be $t^{p^N}$ minus the sum of the terms with $l \le i - 1$. Then $w \in \bar E$, and $w$ is the sum of the terms with $l \ge i$. The term with $l = i$ is $c_i^{p^N}x^{p^Na_i}x_j^{1/p^{n+1}}$. Divide $w$ by $c_i^{p^N}x^{p^Na_i} \in K^{(0)}$. The result $w'$ lies in $\bar E$, and $w' - x_j^{1/p^{n+1}}$ is the sum of the terms with $l > i$, divided by $c_i^{p^N}x^{p^Na_i}$. The term $l$ of $t^{p^N}$ has the value $p^Nv_l$, so this difference has a value at least

$$p^N(v_{i+1} - \nu(x^{a_i})) = p^N(v_{i+1} - v_i) + \gamma_j/p^{n+1} \ge p^N\delta' - \mu.$$

There are infinitely many $i$ with $j_i = j$, and $N \to \infty$ with $i$. So $x_j^{1/p^{n+1}}$ is a limit of elements of $\bar E$, and it lies in $\bar E$. This holds for each $j \in S$, so $K^{(n+1)} \subseteq \bar E$. So $\bar E$ contains $K_S = \bigcup_nK^{(n)}$, which is dense in $P$ by Lemma 6.2.6, part 1. So $\bar E = P$.

Assume that $t$ is algebraic over $k(x)$. Let $C_0$ be the closure of $k(x)$ in $P$. Then $C_0(t)$ is finite over $C_0$, so it is complete by (F1), and it is closed. It contains $E$, so $P = \bar E \subseteq C_0(t)$, and $P$ is finite over $C_0$. The value group of $C_0$ is $\Gamma_0$, by (F4). So by (F4) the group $\Gamma_S$ contains $\Gamma_0$ with a finite index, and it is finitely generated. But $S \ne \emptyset$, so $\Gamma_S$ contains $\mathbb{Z}[1/p]\gamma_j$ for some $j$, and it is not finitely generated. So $t$ is transcendental over $k(x)$. $\square$

The condition on $\delta$ is sufficient, and it is not necessary. In Example 6.4.3, part 1, the gaps are $1 = \mu$, so Proposition 6.5.1 does not apply, but Corollary 6.4.2 gives the density.

**Example 6.5.2 (the condition uses the absolute values).** The condition $\delta > \mu$ cannot be replaced by $\delta > \max_{j \in S}\gamma_j$. Let $m = 1$, $S = \{1\}$, $\gamma_1 = -1$, $\delta = -1/2$, $c_i = 1$ and $a_i = 0$ for each $i$. Then $\delta > \gamma_1$, and the gaps $\nu(x^{a_{i+1}}) - \nu(x^{a_i}) = 0$ are at least $\delta$. The sum $\sum_{i \ge 1}x_1^{1/p^i}$ has the values $-1/p^i$, which increase to $0$. So it has infinitely many terms below $0$, and it does not lie in $\Sigma_S$.

This statement is not in Lean.

**Example 6.5.3 (fields with $m = 3$ and $s = 0$).** Let $k$ be algebraically closed, $m = 3$, $S = \{1, 2, 3\}$ and $(\gamma_1, \gamma_2, \gamma_3) = (1, \sqrt2, \sqrt3)$. These numbers are linearly independent over $\mathbb{Q}$, and $\mu = \sqrt3 < 2$. Let $a_i = (2i, 0, 0)$, $c_i = 1$, and let $j_i \in \{1, 2, 3\}$ with $j_i \equiv i$ modulo $3$. Then the gaps are $\nu(x^{a_{i+1}}) - \nu(x^{a_i}) = 2$, and Proposition 6.5.1 applies with $\delta = 2$. So

$$t = \sum_{i \ge 1}x_1^{2i}x_{j_i}^{1/p^i}$$

is transcendental over $k(x)$, and $E = k(x, t)$ is dense in $P$. So $\operatorname{trdeg}_kE = 4$. By (F4) and Lemma 6.2.6, part 2, the value group of $E$ is

$$\Gamma_E = \Gamma_S = \mathbb{Z}[1/p] + \mathbb{Z}[1/p]\sqrt2 + \mathbb{Z}[1/p]\sqrt3,$$

and the residue field is $k$. So $E$ is in the Setting with $m = 3$. Since $\Gamma_E = p\Gamma_E$, we have $s = 0 < m$, so $E$ is in the wild case. Let $F | E$ be a finite separable extension with an extension of $\nu$. Corollary 6.3.7 gives HR($F$), and Corollary 6.3.4 gives M($F$). For $E$ itself, Theorem 3.47.2 gives M($E$) directly. For each $F$ with $E \subseteq F \subseteq E^h$, Proposition 3.50.7 gives M($F$), because $E = k(x, t)$. The project knows no other proof of M($F$) for the fields $F$ with $F \not\subseteq E^h$, and this was not checked against the literature.

This statement is not in Lean.

These fields are special cases of Problem 6.1.2 with $m = 3$. They are of separable dense type. For the fields that are not of this type, this section leaves Problem 6.1.2 open, and Theorem 7.14.1 solves it by another route.

### The numbers of the dense type

**Lemma 6.5.4 (the numbers of a field of dense type).** Let $(F, \nu)$ be in the Setting, and assume that $\hat F$ is finite over $P = P_{x,S}$ for some $x$ and $S$ with condition (a) of Definition 6.3.1. Let $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$. Then:

1. $\Gamma_S \subseteq \Gamma_F$, with a finite index;
2. $|S| = m - s$;
3. $[\hat F : \hat F^p] = p^s$;
4. $S \ne \emptyset$ if and only if $s < m$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had no check by a second person.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.2.6, parts 2 and 4, the value group of $P$ is $\Gamma_S$. The value group of $\hat F$ is $\Gamma_F$. By (F4), $[\Gamma_F : \Gamma_S] \le [\hat F : P]$.

(2) Put $A = \Gamma_F$ and $B = \Gamma_S$. Both are torsion free, and $A/B$ is finite. The snake lemma, applied to the multiplication by $p$ on the exact sequence $0 \to B \to A \to A/B \to 0$, gives the exact sequence

$$0 \to (A/B)[p] \to B/pB \to A/pA \to (A/B)/p(A/B) \to 0.$$

For a finite group $Q$, the groups $Q[p]$ and $Q/pQ$ have the same order, because multiplication by $p$ maps $Q$ onto $pQ$ with the kernel $Q[p]$. So $|B/pB| = |A/pA|$. As in the proof of Lemma 6.2.6, part 3, $|\Gamma_S/p\Gamma_S| = p^{m - |S|}$. So $s = m - |S|$.

(3) By Lemma 6.2.6, part 3, $[P : P^p] = p^{m - |S|}$. By Lemma 6.2.1, the finite extension $\hat F$ of $P$ has the same $p$-degree. By part 2 it is $p^s$.

(4) This follows from part 2. $\square$

So in Lemma 6.1.3 the lower bound $d = s$ holds for the fields of dense type. The index $[\Gamma_F : \Gamma_S]$ is finite, so the value group of a field of dense type has a special form: up to a finite index it is $\Gamma_S$ for one choice of the values $\gamma_i$.

### What stays open

**Question 6.5.5 (the fields that are not of dense type).** Let $(F, \nu)$ be in the Setting with $m \ge 3$ and $s < m$, and assume that $F$ is not of dense type: for no $x$ and $S$ with condition (a) is $\hat F$ finite over $P_{x,S}$. Does M($F$) hold? A sub-case is the *transcendental type*, where $\hat F$ is transcendental over each such $P_{x,S}$.

Status: answered with yes by Theorem 7.14.1, part 1, which gives M($F$) for each $(F, \nu)$ in the Setting with $s < m$. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The question was open when this section was written, and we keep its statement as it was. Before Theorem 7.14.1, Theorem 6.6.7 gave HR($F$), and Corollary 6.6.8 gave M($F$), for the fields of this kind with $d = s$, where $[\hat F : \hat F^p] = p^d$, as claims with a written proof, and Theorem 6.8.3 gave HR($F$) and M($F$) for the fields with $d \le m$. The Lean form of M for these fields is proved with no named hypothesis (`Singularity.T3Main.propertyMWildCorankOne_holds`, tamnd/singularity-lean#1065).

This statement is not in Lean.

**Question 6.5.6 (the dense type without the separable dense type).** Let $(F, \nu)$ be in the Setting with $m \ge 3$, of dense type and not of separable dense type. Does M($F$) hold? This contains two cases. In one case, $\hat F | P_{x,S}$ is inseparable for each choice of $x$ and $S$ with $\hat F | P_{x,S}$ finite. In the other case, $\hat F | P_{x,S}$ is separable for some choice, but for no such choice is $x$ $p$-independent in $F$.

Status: Theorem 6.3.3 uses both the separability and the $p$-independence of $x$, so it does not apply. Corollary 6.6.9 gives a positive answer by another method, as a claim with a written proof, with the same dependence on Theorem 3.47.2 in case (a) as Corollary 6.3.4.

This statement is not in Lean.

**Question 6.5.7 (a perfect completion).** Let $(F, \nu)$ be in the Setting, and assume that $\hat F$ is perfect. Then $s = 0$ by Lemma 6.1.3. Is $\hat F$ finite over $P_{x,\{1, \dots, m\}}$ for some $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$?

Status: open. A positive answer would put each such field in the dense type. The aim of the question, M($F$) for a field with a perfect completion, follows from Theorem 6.6.7 and Corollary 6.6.8, as a claim with a written proof.

This statement is not in Lean.

The dense type is a thin, structured part of the wild case. By Lemma 6.5.4 the value group has a finite index over $\Gamma_S$, and the completion is algebraic over a base that monomials and their $p$-power roots generate. The project does not know how large this part is for $m \ge 3$. Section 6.6 treats the larger class of the fields with $d = s$ by another method. This section does not solve Problem 6.1.2, and Theorem 7.14.1 solves it by another route. Local uniformization in characteristic $p$ in dimension 4 or more stays open.

### What was checked by a computer

Two scripts in Python computed with truncated series of $\hat K_\infty$, for $m = 1$. The scripts are not published with this text.

1. For $p = 2$ and $t = \sum_{i \ge 1}x^{i + 2^{-i}}$, one script computed $s = t/x^2$, $h = s^2 + s$, $u_1 = (h + x^{-1})^2 + x^{-1} + x$ and $(u_1^2 + x)/x^4$, as in Example 6.4.3, part 1. It gave $s = x^{-1/2} + x^{1/4} + x^{9/8} + \dots$, $h = x^{-1} + x^{-1/2} + x^{1/4} + x^{1/2} + x^{9/8} + \dots$, $u_1 = x^{1/2} + x^{9/4} + x^{33/8} + x^{9/2} + \dots$ and $(u_1^2 + x)/x^4 = x^{1/2} + x^{17/4} + x^5 + \dots$. So the error of the step has the value $17/4$. This value was also checked by hand. The script also tried a naive repetition of the step. The values of the errors were $2$, $13$, $32$ and then $15/2$, and the step needed factors such as $x^{-7/2}$, which do not lie in $k(x)$. So the repetition is not a procedure, and Example 6.4.3 gives one step only.
2. For $p = 3$, $t = \sum_{i \ge 1}x^{i + 3^{-i}}$ and $h = t^3 + x^2t^2 + xt$, the other script searched, by linear algebra, for a polynomial in $h$ of degree less than $D$, with Laurent series in $x$ as coefficients, that agrees with a target in all terms with an exponent less than $B$. For the target $x^{1/3}$ it found one with $D = 9$ for $B = 2$ and $B = 4$, and with $D = 27$ for $B = 6$. For $B = 6$ and $D = 9$ the lowest term that did not agree had the exponent $109/27$. For the target $t$ it found one with $D = 3$ for $B = 2$, $4$ and $6$. As a control, for $t_0 = \sum_{n \ge 1}x^{n!}$, which lies in $k((x))$, the target $x^{1/3}$ was not reached for $D \le 27$. These results agree with Corollaries 6.3.5 and 6.4.2, which give that $k(x, h)$ is dense in $\hat K_\infty$ and that $t$ lies in its henselization. The script ran in about 24 seconds.

A computation with truncated series does not prove a statement on limits. These computations are tests only.

### What was not checked

- No part of the chapter is in Lean.
- No outside expert has read the chapter.
- The literature was not searched in full. For Lemma 6.2.3, Theorem 6.3.3, Proposition 6.4.1 and Proposition 6.5.1 the project does not know a source in this form.
- Lemma 6.1.1, Example 6.2.7, part 3 of Corollary 6.3.6, Lemma 6.5.4 and the Hensel argument of Example 6.4.3, part 2, had no check by a second person.
- The heuristic on the closed subfields for $m \ge 2$ after Corollary 6.4.2 is not proved.
- The fact that $D \times \mathbb{P}^1$ is not rational, in Example 6.4.4, is quoted and not proved.
- Theorem 3.47.2 in case (a), on which Corollary 6.3.4 depends when $S \ne \emptyset$, has no literature support known to the project.

### What this section does not prove

- It does not solve Problem 6.1.2. It does not answer Questions 6.5.5, 6.5.6 and 6.5.7. Section 6.6 gives partial answers.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not show that the dense type is a large part of the wild case.

### Status

- Proposition 6.5.1 is a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no outside reading. An earlier form of the condition on $\delta$ used $\max_j\gamma_j$ in place of $\max_j|\gamma_j|$, and Example 6.5.2 shows that this form is false.
- Example 6.5.3 depends on Corollaries 6.3.4 and 6.3.7, so it depends on Proposition 3.50.7 and on Theorem 3.47.2 in case (a).
- Lemma 6.5.4 is elementary.
- Question 6.5.5 is open for the fields with $d = m + 1$ (Section 6.8), and Question 6.5.7 is open as it is posed. Section 6.6 gives a positive answer to Question 6.5.6 and the aim of Question 6.5.7, as claims with a written proof.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The method of Section 6.3 is close to the method of [KK09], where a field is approximated by a subfield over which it lies in the henselization, and where the Krasner step is used. [KK09, Theorem 1.5] treats a field that lies in the completion of a subfield with an Abhyankar valuation. The valuations of this chapter are not Abhyankar valuations: the rational rank is $m$, and the transcendence degree is $m + 1$.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5, for comparison only.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the fundamental inequality and completions.
