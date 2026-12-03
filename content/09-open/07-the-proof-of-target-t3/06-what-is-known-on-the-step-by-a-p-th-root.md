---
title: What is known on the step by a p-th root
nodes: []
sources: [KR23, CP19, CJS20, KK05, Tem13, Kuh-book, Eis95]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What is known on the step by a $p$-th root

Section 7.4 reduced the case $d = m + 1$ of Target T3 to one question on complete fields. Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime. Is each element $c \in \mathbb{F} \setminus \mathbb{F}^p$ good, that is, is $\mathbb{F}(c^{1/p})$ again a rational complete field of rational rank $m$? This is (UP$_m$). It holds for $m \le 2$ through Theorem 3.48.7, which rests on the work of Cossart and Piltant [CP19] and of Cossart, Jannsen and Saito [CJS20]. It is open for each $m \ge 3$ (Problem 6.11.13). This section collects what is known on the question for $m \ge 3$. It does not answer it.

The section has five parts. First we state the open core exactly. By Proposition 7.4.30 and Corollary 7.4.31, one link of the tower of Section 7.4 is one instance of (UP$_m$), and by Lemma 7.4.29 only the elements with a distance that is not attained can fail. We show that these elements are exactly the elements whose $p$-th root gives an immediate extension (Proposition 7.6.2). Second we prove new partial results on this core. They come from three research notes of the project, which we call research-A, research-B and research-C. Each result is a sufficient condition for goodness, or a reduction of (UP$_m$) to fewer elements. Third we give a criterion by toric charts. It decides many polynomial elements, among them an example that Section 6.14 left open. Fourth we bound the number of ramified links of a tower, and we relate the open links to the defect in the sense of Kuhlmann and Rzepka [KR23]. Fifth we sort the known partial results of Sections 6.12 to 6.32 by method, we explain why the problem is hard, and we state open problems and lines of attack.

This section is item C6 of the checklist of tamnd/singularity-handbook#715. Each new statement has the status line "a claim with a written proof, no check by a second person". We checked each result of the research notes again. Where a note had a gap, we repaired it, and Remark 7.6.38 lists each gap and each repair. Two results of research-B are not in this section, and Remark 7.6.38 says why.

### Setting and notation

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $\mathbb{F}$ is a rational complete field of rational rank $m \ge 1$ of the analytic regime (Definition 7.4.8 and the text before it). We write $\Gamma$ for its value group and $s_{\mathbb{F}} = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$. The letter $s$ is kept for this invariant, as in Section 7.1. Elements of $\mathbb{F}$ are $a, b, c, g, h$, and polynomials are $f$ or $P$. The set of good elements is $\mathcal{G}(\mathbb{F})$ of Section 7.4. Chapter 6 writes $\mathcal{S}$ for it. We write
$$\operatorname{dist}(c) = \operatorname{dist}(c, \mathbb{F}^p) = \sup_{b \in \mathbb{F}}\nu(c - b^p).$$
Chapter 6 writes $d(s)$ for this number. It is finite for $c \notin \mathbb{F}^p$ (Lemma 7.4.29, part 1).

We call a rational coordinate system of $\mathbb{F}$ simply a *system*. A system is $\zeta = (\zeta_0, \zeta_1, \dots, \zeta_m) = (T, X_1, \dots, X_m)$. We put $N = m + 1$, $\tau_l = \nu(\zeta_l)$ and $w_i = \nu(X_i) = \tau_i$ for $i \ge 1$, and $K_l = k(\zeta_j : j \ne l)$, the field of the coordinates other than $\zeta_l$. For $e \in \mathbb{Z}^N$ we write $\zeta^e = \prod_l\zeta_l^{e_l}$. A system is a $p$-basis of $\mathbb{F}$ (Lemma 7.4.10, part 1). So each derivation of $\mathbb{F}$ is determined by its values on $\zeta$, and there are derivations $D_0, \dots, D_m$ with $D_i(\zeta_j) = 1$ for $j = i$ and $D_i(\zeta_j) = 0$ for $j \ne i$. These are the *dual derivations* of $\zeta$. They vanish on $\mathbb{F}^p$. We write $\Omega_{\mathbb{F}}$ for the $\mathbb{F}$-space of the differentials of $\mathbb{F}$ over $\mathbb{F}^p$, as in (K2) of Section 6.19. It has the basis $d\zeta_0, \dots, d\zeta_m$, and $dc = \sum_iD_i(c)\,d\zeta_i$. A form $dc$ is $0$ if and only if $c \in \mathbb{F}^p$ ((K3) of Section 6.19). We put $\delta_i = \operatorname{dist}(\zeta_i)$. Since $\nu(\zeta_i - 0^p) = \tau_i$, we have $\delta_i \ge \tau_i$.

### The open core

We first fix the words for the three kinds of elements that Section 7.4 met. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$, and let $\theta = c^{1/p}$ in an algebraic closure of $\mathbb{F}$. The field $\mathbb{F}(\theta)$ has the unique extension of $\nu$ of (R1). It is complete by (F1), and its residue field is $k$ by (F4). Each element $v$ of $\mathbb{F}(\theta)$ has $v^p \in \mathbb{F}$. So $\Gamma \subseteq \Gamma_{\mathbb{F}(\theta)} \subseteq p^{-1}\Gamma$, and the index $[\Gamma_{\mathbb{F}(\theta)} : \Gamma]$ is $1$ or $p$, as in the proof of Proposition 7.4.30, part 4.

**Definition 7.6.1 (attained, immediate and ramified elements).** Let $c \in \mathbb{F} \setminus \mathbb{F}^p$ and $\theta = c^{1/p}$.

1. The element $c$ is *attained* if there is $b \in \mathbb{F}$ with $\nu(c - b^p) = \operatorname{dist}(c)$.
2. The element $c$ is *immediate* if $\Gamma_{\mathbb{F}(\theta)} = \Gamma$. Then $\mathbb{F}(\theta) | \mathbb{F}$ is an immediate extension, because both residue fields are $k$.
3. The element $c$ is *ramified* if $[\Gamma_{\mathbb{F}(\theta)} : \Gamma] = p$.

Status: a definition, new in this text.

This statement is not in Lean.

Each element is either immediate or ramified, and not both. The three properties depend only on the field $\mathbb{F}^p(c)$: the field $\mathbb{F}(\theta)$ depends only on $\mathbb{F}^p(c)$ (proof of Proposition 7.4.28, part 3), and Proposition 7.6.2 below shows that attained means ramified.

**Proposition 7.6.2 (the open core).** Let $c \in \mathbb{F} \setminus \mathbb{F}^p$ and $\theta = c^{1/p}$.

1. $\operatorname{dist}(c) = p \operatorname{dist}(\theta, \mathbb{F})$, where $\operatorname{dist}(\theta, \mathbb{F}) = \sup_{b \in \mathbb{F}}\nu(\theta - b)$.
2. These conditions are equivalent: (a) $c$ is attained; (b) $\nu(c - b^p) \notin p\Gamma$ for some $b \in \mathbb{F}$; (c) $c$ is ramified.
3. If $c$ is ramified, then $c$ is good.
4. If $c$ is not good, then $c$ is immediate, $c$ is not attained, and $\nu(c - b^p) \in p\Gamma$ for each $b \in \mathbb{F}$.
5. (UP$_m$) holds for $\mathbb{F}$ if and only if each immediate element of $\mathbb{F}$ is good.
6. If $\Gamma = p\Gamma$, then each element of $\mathbb{F} \setminus \mathbb{F}^p$ is immediate.

Status: a claim with a written proof, no check by a second person. Parts 1, 3 and 4 restate Lemma 7.4.29 and Proposition 7.4.30, part 4, in the words of Definition 7.6.1. The proof of the step from (c) to (b) in part 2 is new in this text. Part 3 depends on Proposition 7.4.28, part 5, and so on Section 3.50, with its status. The other parts do not use Section 3.50. No outside expert has read it.

This statement is not in Lean.

The idea. The identity $c - b^p = (\theta - b)^p$ turns questions on $c$ into questions on the distance of $\theta$ to $\mathbb{F}$. A value outside $p\Gamma$ is a value of $\theta - b$ outside $\Gamma$. For the converse we write $\theta$ in a basis of $\mathbb{F}(\theta)$ over $\mathbb{F}$ whose members have values in different cosets of $\Gamma$. Then the value of $\theta$ minus its constant term is visibly new.

*Proof.* (1) For $b \in \mathbb{F}$ we have $c - b^p = \theta^p - b^p = (\theta - b)^p$, so $\nu(c - b^p) = p\nu(\theta - b)$. Take the supremum over $b$.

(2) Assume (a), with $\nu(c - b^p) = \operatorname{dist}(c)$. If this value were in $p\Gamma$, then Lemma 7.4.29, part 3, would give $b'$ with a larger value, which is false. So (b) holds. Conversely, (b) gives (a) by Lemma 7.4.29, part 2.

Assume (b), with $\nu(c - b^p) \notin p\Gamma$. By the proof of part 1 this value is $p\nu(\theta - b)$. If $\nu(\theta - b)$ were in $\Gamma$, then $p\nu(\theta - b)$ would be in $p\Gamma$. So $\nu(\theta - b) \notin \Gamma$, and $c$ is ramified.

Assume (c). Take $v \in \mathbb{F}(\theta)$ with $\gamma = \nu(v) \notin \Gamma$. Then $p\gamma \in \Gamma$, so the class of $\gamma$ in $\Gamma_{\mathbb{F}(\theta)}/\Gamma$ has the order $p$. The values $i\gamma$, $0 \le i \le p - 1$, lie in pairwise different cosets of $\Gamma$. So for $a_0, \dots, a_{p-1} \in \mathbb{F}$, not all $0$, the nonzero terms $a_iv^i$ have pairwise different values, and
$$\nu\Bigl(\sum_{i=0}^{p-1}a_iv^i\Bigr) = \min_i\bigl(\nu(a_i) + i\gamma\bigr) < \infty.$$
So $1, v, \dots, v^{p-1}$ are linearly independent over $\mathbb{F}$. Since $[\mathbb{F}(\theta) : \mathbb{F}] = p$, they form a basis. Write $\theta = \sum_ia_iv^i$. Since $\theta \notin \mathbb{F}$, some $a_i$ with $i \ge 1$ is not $0$. Then
$$\nu(\theta - a_0) = \min_{i \ge 1,\, a_i \ne 0}\bigl(\nu(a_i) + i\gamma\bigr) \notin \Gamma,$$
because each term of this minimum lies in a coset $i\gamma + \Gamma \ne \Gamma$. Hence $\nu(c - a_0^p) = p\nu(\theta - a_0)$. If this were $p\beta$ with $\beta \in \Gamma$, then $\nu(\theta - a_0) = \beta$, since $\mathbb{R}$ has no torsion. This is false. So (b) holds with $b = a_0$.

(3) By part 2, condition (b) holds. Proposition 7.4.28, part 5, shows that $c$ is good.

(4) If $c$ is not good, then $c$ is not ramified by part 3, so it is immediate, and it is not attained by part 2. Condition (b) fails, so each value $\nu(c - b^p)$ lies in $p\Gamma$.

(5) By part 3 each ramified element is good. Each element is ramified or immediate.

(6) Each value $\nu(c - b^p)$ lies in $\Gamma = p\Gamma$. So (b) fails, and $c$ is immediate by part 2. $\square$

So the open core of (UP$_m$) is the set of immediate elements. For these, $\theta$ is a limit of a pseudo-Cauchy sequence in $\mathbb{F}$ in the sense of Kaplansky, with no limit in $\mathbb{F}$, and $\mathbb{F}(\theta) | \mathbb{F}$ is an immediate purely inseparable extension of degree $p$. Proposition 7.6.29 below relates these extensions to the defect. By Remark 6.11.14, part 1, a field with $s_{\mathbb{F}} = m$ has no open core at all: each step from it is known. So the open class is $s_{\mathbb{F}} < m$, and in it the immediate elements are the only ones to study.

**Example 7.6.3 (immediate does not mean bad).** Let $\Gamma = p\Gamma$. By Proposition 7.6.2, part 6, each element of $\mathbb{F} \setminus \mathbb{F}^p$ is immediate. But the coordinate $T$ of a system is good by Proposition 7.4.28, part 4. So the open core contains good elements, and it is not the set of bad elements. Fields with $\Gamma = p\Gamma$ exist in each rank. Theorem 6.20.15 gives one of rational rank $1$ with $\Gamma_0 = \mathbb{Z}[1/p]$, in which the coordinate $t$ has the distance $d_0(t) = \alpha \notin \Gamma_0 \otimes \mathbb{Q}$, and this distance is not attained. Theorem 6.32.15 gives, for each $m \ge 2$, a field $\mathbb{F}_m$ with $\Gamma = p\Gamma$, $s_{\mathbb{F}} = 0$ and essential rank $m$, and it proves (UP) for this one field. Example 7.4.33 is an immediate link with $m = 1$.

Status: a remark on known statements, new in this text, with no check by a second person.

This statement is not in Lean.

### The norm on the differentials

The main tool of Sections 6.19 to 6.22 is a norm on $\Omega_{\mathbb{F}}$ that measures distances. We quote what we need. For a derivation $D \ne 0$ of $\mathbb{F}$ over $\mathbb{F}^p$, Section 6.19 defines a real number $|D|$, the best constant with $\nu(D(h)) \ge \nu(h) + |D|$ in a suitable sense (Lemma 6.19.1). For $\omega \in \Omega_{\mathbb{F}}$ it puts $|\omega| = \inf_{D \ne 0}(\nu(D(\omega)) - |D|)$. This is Definition 6.19.2.

**Theorem 7.6.4 (the norm, quoted; Proposition 6.19.3, Lemma 6.19.4, Theorem 6.19.5 and Lemma 6.22.10).** Let $\mathbb{F}$ be as in the Setting and notation above.

1. For $f \in \mathbb{F}$ and $\omega, \omega' \in \Omega_{\mathbb{F}}$ we have $|f\omega| = \nu(f) + |\omega|$ and $|\omega + \omega'| \ge \min(|\omega|, |\omega'|)$. The norm $|\omega|$ is a real number for $\omega \ne 0$, and $|0| = \infty$. For each $c \in \mathbb{F}$, $|dc| = \operatorname{dist}(c)$. This is Proposition 6.19.3, parts 1 to 3.
2. Let $\omega_1, \dots, \omega_r \ne 0$ have norms in pairwise different cosets of $\Gamma$ in $\mathbb{R}$. Then $|\sum_if_i\omega_i| = \min_i(\nu(f_i) + |\omega_i|)$ for all $f_i \in \mathbb{F}$, and the $\omega_i$ are linearly independent. This is Lemma 6.19.4.
3. The set $\Delta(\mathbb{F}) = \{\operatorname{dist}(c) : c \in \mathbb{F} \setminus \mathbb{F}^p\}$ lies in at most $N$ cosets of $\Gamma$. If $c_1, \dots, c_r \notin \mathbb{F}^p$ have distances in pairwise different cosets of $\Gamma$, then they are $p$-independent. This is Theorem 6.19.5, parts 2 and 3.
4. For a system $\zeta$ with dual derivations $D_i$ and distances $\delta_i$, these conditions are equivalent: (a) $|\sum_if_i\,d\zeta_i| = \min_i(\nu(f_i) + \delta_i)$ for all $f_i \in \mathbb{F}$; (b) $\operatorname{dist}(g) = \min_i(\nu(D_ig) + \delta_i)$ for each $g \in \mathbb{F}$; (c) $\nu(D_ih) \ge \nu(h) - \delta_i$ for each $i$ and each $h \in \mathbb{F}^\times$. This is Lemma 6.22.10. A system with these properties has *orthogonal differentials*, and we call it an *orthogonal system*.

Status: a claim with a written proof. This restates Proposition 6.19.3, Lemma 6.19.4, Theorem 6.19.5 and Lemma 6.22.10. Each had one line by line check inside the project by a reader of the project who did not write it. Proposition 6.19.3 depends on Proposition 6.15.10, and parts of that proof had no check by a second person. This text did not check these proofs again. No outside expert has read them.

This statement is not in Lean.

Part 1 says that the map $c \mapsto dc$ is an isometry from $\mathbb{F}$, with the distance to $\mathbb{F}^p$, into the normed space $\Omega_{\mathbb{F}}$. Part 4 is the hope of Sections 6.21 and 6.22: in an orthogonal system the distance of each element is read off from its partial derivatives. Whether each field of the open class has an orthogonal system is open (Problem 6.22.23).

### Directions

Two elements have the same direction if one of them agrees with a $p$-th power multiple of the other up to a term of smaller norm. Goodness only depends on the direction. So directions are the right objects to count.

**Definition 7.6.5 (directions; Definition 6.22.1).** Let $c, c' \in \mathbb{F} \setminus \mathbb{F}^p$. We write $c' \parallel c$ if there is $a \in \mathbb{F}^\times$ with $\operatorname{dist}(c' - a^pc) > \operatorname{dist}(c')$. A *direction* is a class of this relation.

Status: a definition. This is Definition 6.22.1.

This statement is not in Lean.

**Lemma 7.6.6 (directions; Lemma 6.22.2).** Let $c, c' \in \mathbb{F} \setminus \mathbb{F}^p$.

1. If $\operatorname{dist}(c' - a^pc) > \operatorname{dist}(c')$ with $a \in \mathbb{F}^\times$, then $\operatorname{dist}(c') = p\nu(a) + \operatorname{dist}(c)$.
2. The relation $\parallel$ is an equivalence relation on $\mathbb{F} \setminus \mathbb{F}^p$.
3. If $c' \parallel c$, then $c'$ is good if and only if $c$ is good. So $\mathcal{G}(\mathbb{F})$ is a union of directions.

Status: a claim with a written proof. This is Lemma 6.22.2. It had one line by line check inside the project by a reader of the project who did not write it. Part 3 depends on Corollary 6.15.5, and so on Theorem 6.15.3, with their status. This text gives the proofs of parts 1 and 2 again and had no check by a second person. No outside expert has read it.

This statement is not in Lean.

The idea. The norm is ultrametric and $|d(a^pc)| = p\nu(a) + |dc|$. If two forms differ by a form of larger norm, they have the same norm. For part 3, Corollary 6.15.5 says that goodness does not change when we add an element of distance larger than the distance of $c'$.

*Proof.* (1) By Theorem 7.6.4, part 1, and $d(a^pc) = a^p\,dc$, we have $\operatorname{dist}(a^pc) = p\nu(a) + \operatorname{dist}(c)$. Put $\omega = dc'$ and $\omega' = d(a^pc)$. Then $|\omega - \omega'| > |\omega|$. If $|\omega'| > |\omega|$, then $|\omega| \ge \min(|\omega - \omega'|, |\omega'|) > |\omega|$, which is false. If $|\omega'| < |\omega|$, then $|\omega - \omega'| = |\omega'| < |\omega|$, which is false. So $|\omega'| = |\omega|$.

(2) Take $a = 1$ for reflexivity. Let $\operatorname{dist}(c' - a^pc) > \operatorname{dist}(c')$. Then $c - a^{-p}c' = -a^{-p}(c' - a^pc)$ has the distance $\operatorname{dist}(c' - a^pc) - p\nu(a) > \operatorname{dist}(c') - p\nu(a) = \operatorname{dist}(c)$, by part 1. So $c \parallel c'$. Let also $\operatorname{dist}(c'' - b^pc') > \operatorname{dist}(c'')$. Then
$$c'' - (ba)^pc = (c'' - b^pc') + b^p(c' - a^pc),$$
and both terms have distance larger than $\operatorname{dist}(c'') = p\nu(b) + \operatorname{dist}(c')$. So $c'' \parallel c$.

(3) This is Lemma 6.22.2, part 3. The element $a^pc$ is good exactly when $c$ is good (Proposition 7.4.28, part 3), and $c' = a^pc + (c' - a^pc)$ with $\operatorname{dist}(c' - a^pc) > \operatorname{dist}(a^pc)$. Corollary 6.15.5 shows that $c'$ is good exactly when $a^pc$ is good. $\square$

### New results on the open core

This subsection proves the results of research-A that Section 7.4 lacks. The direction theory of Section 6.22 assumes $\Gamma = p\Gamma$. Most fields of the open class have $\Gamma \ne p\Gamma$: the spectator fields of Section 6.16 are of this kind (Proposition 6.16.4, part 5). We show which parts of the theory survive without the assumption, and we add sufficient conditions for goodness. None of the results decides an immediate direction in general.

#### Graded pieces

For $\gamma \in \mathbb{R}$ put $\Omega_{\ge\gamma} = \{\omega \in \Omega_{\mathbb{F}} : |\omega| \ge \gamma\}$ and $\Omega_{>\gamma} = \{\omega : |\omega| > \gamma\}$. By Theorem 7.6.4, part 1, both are modules over the valuation ring $\mathcal{O}$ of $\mathbb{F}$, and the maximal ideal of $\mathcal{O}$ maps $\Omega_{\ge\gamma}$ into $\Omega_{>\gamma}$. So $V_\gamma = \Omega_{\ge\gamma}/\Omega_{>\gamma}$ is a vector space over the residue field $k$. We write $[\omega]$ for the class of $\omega \in \Omega_{\ge\gamma}$. Let $E_\gamma \subseteq V_\gamma$ be the set of the classes $[dc]$ with $c \in \mathbb{F}$ and $\operatorname{dist}(c) \ge \gamma$. For $\lambda \in k$ we have $\lambda \in \mathbb{F}^p$, since $k$ is perfect, so $\lambda\,dc = d(\lambda c)$. Also $dc + dc' = d(c + c')$ and $\operatorname{dist}(c + c') \ge \min(\operatorname{dist}(c), \operatorname{dist}(c'))$. So $E_\gamma$ is a $k$-subspace.

**Theorem 7.6.7 (graded pieces and directions for each $\Gamma$).** Let $\mathbb{F}$ be as in the Setting and notation, with no condition on $\Gamma/p\Gamma$.

1. If $c' \parallel c$, then $\operatorname{dist}(c') - \operatorname{dist}(c) \in p\Gamma$.
2. Fix $\gamma \in \mathbb{R}$. For each $c \notin \mathbb{F}^p$ with $\operatorname{dist}(c) \in \gamma + p\Gamma$ choose $b \in \mathbb{F}^\times$ with $p\nu(b) = \gamma - \operatorname{dist}(c)$. The rule that sends the direction of $c$ to the line $k\,[b^p\,dc]$ is well defined, and it is a bijection from the set of the directions with distances in $\gamma + p\Gamma$ onto the projective space $\mathbb{P}(E_\gamma)$.
3. Let $\gamma_1, \dots, \gamma_r$ lie in pairwise different cosets of $\Gamma$. Then $\sum_a\dim_kV_{\gamma_a} \le N$. If $\gamma' - \gamma \in \Gamma$, then $V_\gamma \cong V_{\gamma'}$ as $k$-spaces.
4. The set $\Delta(\mathbb{F})$ meets at most $N \cdot p^{s_{\mathbb{F}}}$ cosets of $p\Gamma$, and $s_{\mathbb{F}} \le m$.
5. Let $c_1, \dots, c_r$ have $\operatorname{dist}(c_l) = \gamma$, with classes $[dc_l]$ that are linearly independent over $k$ in $V_\gamma$. Then $|\sum_lf_l\,dc_l| = \min_l(\nu(f_l) + \gamma)$ for all $f_l \in \mathbb{F}$. In particular $\operatorname{dist}(\sum_l\lambda_lc_l) = \gamma$ for each $\lambda \in k^r \setminus \{0\}$.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. Part 1 is Lemma 6.22.2, part 1. Part 2 follows the proof of Proposition 6.22.6, part 1, which assumed $\Gamma = p\Gamma$. The result depends on Theorem 7.6.4, with its status. Parts 3 and 5 are close to known facts on graded modules, and we do not claim them as new. No outside expert has read it.

This statement is not in Lean.

The idea. A direction with distance in $\gamma + p\Gamma$ can be scaled by a $p$-th power to distance exactly $\gamma$. Then it gives a nonzero class in the graded piece $V_\gamma$, up to a constant. The only place where Section 6.22 used $\Gamma = p\Gamma$ was the existence of the scaling factor $b$. Here $b$ exists because we stay in one coset of $p\Gamma$. What we lose is the comparison of different cosets of $p\Gamma$ inside one coset of $\Gamma$: to move between them we would multiply by an element whose value is not in $p\Gamma$, and such an element is not a $p$-th power.

*Proof.* (1) This is Lemma 7.6.6, part 1.

(2) Let $c$ and $b$ be as stated. Then $b^p\,dc = d(b^pc)$ has the norm $p\nu(b) + \operatorname{dist}(c) = \gamma$, so its class is a nonzero element of $E_\gamma$.

The line does not depend on $b$. Let $\nu(b') = \nu(b)$. Then $b'/b = \rho + v$ with $\rho \in k^\times$ and $\nu(v) > 0$, so $b'^p = \rho^pb^p + v^pb^p$. The form $v^pb^p\,dc$ has norm larger than $\gamma$. So $[b'^p\,dc] = \rho^p[b^p\,dc]$.

The line depends only on the direction. Let $c' \parallel c$, with $\operatorname{dist}(c' - a^pc) > \operatorname{dist}(c')$, and choose $b'$ for $c'$. Then
$$|b'^p\,dc' - (b'a)^p\,dc| = p\nu(b') + \operatorname{dist}(c' - a^pc) > p\nu(b') + \operatorname{dist}(c') = \gamma.$$
By Lemma 7.6.6, part 1, $p\nu(b'a) = \gamma - \operatorname{dist}(c') + p\nu(a) = \gamma - \operatorname{dist}(c)$. So $b'a$ is a valid choice of $b$ for $c$, and $[b'^p\,dc'] = [(b'a)^p\,dc]$.

The map is injective. Let $[b'^p\,dc'] = \rho[b^p\,dc]$ with $\rho \in k^\times$, and write $\rho = \sigma^p$ with $\sigma \in k$. Then $|b'^p\,dc' - (\sigma b)^p\,dc| > \gamma$. Multiply by $b'^{-p}$. We get $\operatorname{dist}(c' - (\sigma b/b')^pc) > \gamma - p\nu(b') = \operatorname{dist}(c')$. So $c' \parallel c$.

The map is onto. A nonzero element of $E_\gamma$ is $[dc]$ with $\operatorname{dist}(c) \ge \gamma$, and since the class is not $0$, $\operatorname{dist}(c) = |dc| = \gamma$. It is the image of the direction of $c$, with $b = 1$.

(5) Let $f_1, \dots, f_r \in \mathbb{F}$, not all $0$, and choose $l_0$ with $\nu(f_{l_0})$ least. Put $g_l = f_l/f_{l_0}$. Then $\nu(g_l) \ge 0$, so $g_l = \lambda_l + u_l$ with $\lambda_l \in k$, $\nu(u_l) > 0$ and $\lambda_{l_0} = 1$. The class of $\sum_l\lambda_l\,dc_l$ is $\sum_l\lambda_l[dc_l] \ne 0$, so this form has the norm $\gamma$. The form $\sum_lu_l\,dc_l$ has norm larger than $\gamma$. So $|\sum_lg_l\,dc_l| = \gamma$, and $|\sum_lf_l\,dc_l| = \nu(f_{l_0}) + \gamma$. The last claim is the case $f_l = \lambda_l$, with $d(\sum_l\lambda_lc_l) = \sum_l\lambda_l\,dc_l$.

(3) The proof of part 5 uses only that the forms have norm $\gamma$ and $k$-independent classes. So a lift $\omega_{a,1}, \dots, \omega_{a,r_a}$ of a $k$-basis of $V_{\gamma_a}$, with $|\omega_{a,i}| = \gamma_a$, satisfies $|\sum_if_i\omega_{a,i}| = \min_i(\nu(f_i)) + \gamma_a$. Here we take any finite $k$-independent family in $V_{\gamma_a}$, so the argument also shows that $V_{\gamma_a}$ is finite dimensional. Let $\eta_a = \sum_if_{a,i}\omega_{a,i}$ for $f_{a,i} \in \mathbb{F}$, and assume $\sum_a\eta_a = 0$. Each nonzero $\eta_a$ has a norm in $\gamma_a + \Gamma$. If some $\eta_a$ were nonzero, Theorem 7.6.4, part 2, applied to the nonzero $\eta_a$, would give $|\sum_a\eta_a| = \min_a|\eta_a| < \infty$. So each $\eta_a = 0$, and then each $f_{a,i} = 0$. So the union of the families is linearly independent over $\mathbb{F}$. The space $\Omega_{\mathbb{F}}$ has the basis $d\zeta_0, \dots, d\zeta_m$, so its dimension is $N$. This gives the bound. For the isomorphism take $f \in \mathbb{F}$ with $\nu(f) = \gamma' - \gamma$. Multiplication by $f$ maps $\Omega_{\ge\gamma}$ onto $\Omega_{\ge\gamma'}$ and $\Omega_{>\gamma}$ onto $\Omega_{>\gamma'}$, and it is $k$-linear.

(4) By Theorem 7.6.4, part 3, $\Delta(\mathbb{F})$ meets at most $N$ cosets of $\Gamma$. Each coset of $\Gamma$ is the union of $[\Gamma : p\Gamma] = p^{s_{\mathbb{F}}}$ cosets of $p\Gamma$. For the bound on $s_{\mathbb{F}}$, let $\gamma_1, \dots, \gamma_{m+1} \in \Gamma$. Since $\Gamma \otimes \mathbb{Q}$ has dimension $m$, there are integers $n_1, \dots, n_{m+1}$, not all $0$, with $\sum_in_i\gamma_i = 0$. Divide by their greatest common divisor. Then not all $n_i$ are divisible by $p$, and the reduction of the relation modulo $p$ is a nontrivial relation among the classes of the $\gamma_i$ in $\Gamma/p\Gamma$. So any $m + 1$ classes are dependent over $\mathbb{F}_p$. $\square$

**Corollary 7.6.8 (a finite reduction).** For each coset $C$ of $p\Gamma$ that meets $\Delta(\mathbb{F})$ fix $\gamma_C \in C$ and elements $c_{C,1}, \dots, c_{C,r_C}$ with $\operatorname{dist}(c_{C,l}) = \gamma_C$ whose classes form a $k$-basis of $E_{\gamma_C}$. There are at most $N p^{s_{\mathbb{F}}}$ such cosets, and $r_C \le N$. Then (UP$_m$) holds for $\mathbb{F}$ if and only if $\sum_l\lambda_lc_{C,l}$ is good for each $C$ and each $\lambda \in k^{r_C} \setminus \{0\}$.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. It depends on Theorem 7.6.7 and Lemma 7.6.6, part 3, with their status. No outside expert has read it.

This statement is not in Lean.

*Proof.* The bounds are Theorem 7.6.7, parts 3 and 4. One direction is clear. For the other, let $c \notin \mathbb{F}^p$, and let $C$ be the coset of $\operatorname{dist}(c)$. Theorem 7.6.7, part 2, with $\gamma = \gamma_C$ sends the direction of $c$ to a line $k\sum_l\lambda_l[dc_{C,l}]$ with $\lambda \ne 0$. By part 5 the element $c' = \sum_l\lambda_lc_{C,l}$ has $\operatorname{dist}(c') = \gamma_C$, so part 2 sends the direction of $c'$ to the same line, with $b = 1$. By the injectivity in part 2, $c \parallel c'$. Lemma 7.6.6, part 3, shows that $c$ is good. $\square$

So (UP$_m$) for one field is a question on at most $Np^{s_{\mathbb{F}}}$ projective spaces over $k$, each of dimension less than $N$. This is a reduction, not a solution: each projective space has infinitely many points, and Remark 7.6.15 explains why no compactness argument applies.

#### The attained directions

**Proposition 7.6.9 (the attained directions).** Let $C$ be a coset of $p\Gamma$ in $\Gamma$ with $C \ne p\Gamma$.

1. The elements $c$ with $\nu(c) \in C$ lie in one direction $A_C$. Each element of $A_C$ is good, and its distance lies in $C$.
2. An element $c \in \mathbb{F} \setminus \mathbb{F}^p$ is attained if and only if $c \in A_C$ for some $C \ne p\Gamma$.
3. So the attained elements form exactly $p^{s_{\mathbb{F}}} - 1$ directions. All of them are good, and all other directions consist of immediate elements.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. It refines Lemma 7.4.29, part 4. The goodness in part 1 depends on Proposition 7.4.28, part 5, and so on Section 3.50, with its status. No outside expert has read it.

This statement is not in Lean.

The idea. If $\nu(c) \notin p\Gamma$, then $0$ is a best approximation of $c$, and $\operatorname{dist}(c) = \nu(c)$. Two such elements with values in one coset of $p\Gamma$ differ, after scaling by a $p$-th power and a constant, by a term of larger value.

*Proof.* (1) Let $\nu(c) \in C$. Then $\nu(c - 0^p) \notin p\Gamma$, so by Lemma 7.4.29, part 2, the distance is attained at $0$, $\operatorname{dist}(c) = \nu(c)$, and $c$ is good. Let also $\nu(c') \in C$. Then $\nu(c') - \nu(c) \in p\Gamma$, so there is $a$ with $p\nu(a) = \nu(c') - \nu(c)$. The element $c'/(a^pc)$ has the value $0$, so $c'/(a^pc) = \mu + u$ with $\mu \in k^\times$ and $\nu(u) > 0$. Write $\mu = \mu_1^p$. Then $c' - (\mu_1a)^pc = a^pcu$, and
$$\operatorname{dist}(c' - (\mu_1a)^pc) \ge \nu(a^pcu) > \nu(c') = \operatorname{dist}(c').$$
So $c' \parallel c$. Let $A_C$ be this direction. By Theorem 7.6.7, part 1, each element of $A_C$ has its distance in $\nu(c) + p\Gamma = C$. By Lemma 7.6.6, part 3, each element of $A_C$ is good.

(2) Let $c$ be attained. By Proposition 7.6.2, part 2, there is $b$ with $\nu(c - b^p) \notin p\Gamma$. Let $C$ be its coset. Then $\operatorname{dist}(c - (c - b^p)) = \operatorname{dist}(b^p) = \infty$, so $c \parallel c - b^p$, and $c - b^p \in A_C$ by part 1. Conversely, let $c' \parallel c$ with $\nu(c) \in C$, so $\operatorname{dist}(c' - a^pc) > \operatorname{dist}(c')$ for some $a$. By Lemma 7.6.6, part 1, and part 1, $\operatorname{dist}(c') = p\nu(a) + \nu(c) = \nu(a^pc)$. By the definition of the distance as a supremum there is $b$ with $\nu(c' - a^pc - b^p) > \operatorname{dist}(c')$. Then $c' - b^p = a^pc + (c' - a^pc - b^p)$ has the value $\nu(a^pc) \notin p\Gamma$. So $c'$ is attained by Proposition 7.6.2, part 2.

(3) The directions $A_C$ for different $C$ are different, because by Theorem 7.6.7, part 1, the coset of the distance modulo $p\Gamma$ is an invariant of a direction. There are $p^{s_{\mathbb{F}}} - 1$ cosets $C \ne p\Gamma$. The last claim is Proposition 7.6.2, part 2. $\square$

The immediate directions can have distances in any coset of $p\Gamma$, also in the cosets $C \ne p\Gamma$. So Proposition 7.6.9 does not say that the immediate directions lie in $p\Gamma$.

#### One slot and a Hensel move

The simplest source of good elements is Proposition 7.4.28, part 4: a member of a system is good. The next two lemmas produce members of systems. Lemma 7.6.10 replaces one coordinate. Lemma 7.6.11 does it when the new element only generates a dense field after completion.

**Lemma 7.6.10 (one slot).** Let $\zeta$ be a system, let $0 \le l \le m$, and let $g \in \mathbb{F}$ be such that the elements $\zeta_j$, $j \ne l$, and $g$ are algebraically independent over $k$, and the field $k(\zeta_j : j \ne l)(g)$ is dense in $\mathbb{F}$. Then $g$ is good in each of these cases.

- (i) $l = 0$.
- (ii) $l \ge 1$, and the value group of $K_l$ has the rational rank $m$.
- (iii) $l \ge 1$, and $\nu(g)$ is not in the $\mathbb{Q}$-span of the $w_j$ with $j \ge 1$, $j \ne l$.

In cases (i) and (iii) the family $\zeta$ with $\zeta_l$ replaced by $g$ is a system.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. It is elementary. No outside expert has read it.

This statement is not in Lean.

*Proof.* (i) The family $(g, X_1, \dots, X_m)$ is algebraically independent and generates a dense field, and its $X$-part has the old values. So it is a system by Definition 7.4.8, and $g$ is good by Proposition 7.4.28, part 4.

(iii) The values $w_j$, $j \ne l$, are linearly independent over $\mathbb{Q}$, and $\nu(g)$ is not in their span. So the values of the new $X$-part are linearly independent, and the family is a system by Definition 7.4.8. Proposition 7.4.28, part 4, applies.

(ii) The group $\Gamma \otimes \mathbb{Q}$ has the basis $w_1, \dots, w_m$. If the value group of $K_l$ has the rational rank $m$, it spans $\Gamma \otimes \mathbb{Q}$, so there is $e \in K_l^\times$ with $\nu(e) = \sum_ja_jw_j$, $a_j \in \mathbb{Q}$ and $a_l \ne 0$. Write $\nu(g) = \sum_jb_jw_j$ with $b_j \in \mathbb{Q}$, and choose $n \in \{0, 1\}$ with $b_l + pna_l \ne 0$. Put $g' = e^{pn}g$. Then $k(\zeta_j : j \ne l)(g') = k(\zeta_j : j \ne l)(g)$, so $g'$ satisfies the hypotheses of the lemma, and $\nu(g') = \sum_j(b_j + pna_j)w_j$ satisfies (iii). So $g'$ is good. Since $e^{pn} \in \mathbb{F}^p$ is not $0$, Proposition 7.4.28, part 3, shows that $g$ is good. $\square$

The monomials are the other basic source. Lemma 6.12.6 says: if $v \in \mathbb{Z}^N \setminus p\mathbb{Z}^N$, then $\zeta^v$ is good. We use it in this form below.

**Lemma 7.6.11 (a Hensel move).** Let $\zeta$ be a system, let $0 \le l \le m$, let $F \subseteq \mathbb{Z}$ be finite, and let $N_n \in K_l$ for $n \in F$, with $\nu(N_n\zeta_l^n) > \tau_l$ for each $n \in F \setminus \{0\}$. Put
$$g = \zeta_l + \sum_{n \in F}N_n\zeta_l^n.$$
If $l \ge 1$, assume that $\nu(g)$ is not in the $\mathbb{Q}$-span of the $w_j$ with $j \ge 1$, $j \ne l$. This holds if $0 \notin F$ or $\nu(N_0) > \tau_l$, since then $\nu(g) = \tau_l$. Then the family $\zeta$ with $\zeta_l$ replaced by $g$ is a system, and $g$ is good.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. No outside expert has read it.

This statement is not in Lean.

The idea. The equation $Z = g - \sum_nN_nZ^n$ has the solution $Z = \zeta_l$. Near $\zeta_l$ the right side is a contraction, because each term $N_nZ^n$ with $n \ne 0$ is small. So the fixed point $\zeta_l$ is a limit of elements of $k(\zeta_j : j \ne l)(g)$. This replaces the equality of fields in Remark 6.12.5, part 2, by an equality of closures.

*Proof.* Step 1: a contraction. Let $\nu(a) = \nu(b) = \tau$ and $n \in \mathbb{Z}$. We claim
$$\nu(a^n - b^n) \ge \nu(a - b) + (n - 1)\tau.$$
For $n = 0$ the left side is $\infty$. For $n \ge 1$, $a^n - b^n = (a - b)\sum_{i=0}^{n-1}a^{n-1-i}b^i$, and each term of the sum has the value $(n - 1)\tau$. For $n = -q \le -1$, $a^n - b^n = (b^q - a^q)/(a^qb^q)$ has the value at least $\nu(a - b) + (q - 1)\tau - 2q\tau = \nu(a - b) + (n - 1)\tau$. Let $\varepsilon = \min_{n \in F \setminus \{0\}}(\nu(N_n\zeta_l^n) - \tau_l)$, with $\varepsilon = 1$ if $F \subseteq \{0\}$. Then $\varepsilon > 0$. For $a \ne 0$ put $\Phi(a) = g - \sum_{n \in F}N_na^n$. If $\nu(a) = \nu(b) = \tau_l$, the terms with $n = 0$ cancel in $\Phi(a) - \Phi(b)$, and by the claim
$$\nu(\Phi(a) - \Phi(b)) \ge \min_{n \ne 0}\bigl(\nu(N_n) + (n - 1)\tau_l\bigr) + \nu(a - b) \ge \nu(a - b) + \varepsilon.$$
Also $\Phi(\zeta_l) = \zeta_l$ by the definition of $g$.

Step 2: density. Let $L = k(\zeta_j : j \ne l)(g)$. Put $a_0 = g - N_0 \in L$, with $N_0 = 0$ if $0 \notin F$. Then $a_0 - \zeta_l = \sum_{n \ne 0}N_n\zeta_l^n$ has the value at least $\tau_l + \varepsilon$. Put $a_{j+1} = \Phi(a_j)$. By induction, $\nu(a_j - \zeta_l) \ge \tau_l + (j + 1)\varepsilon$: this gives $\nu(a_j) = \tau_l$, so $\Phi(a_j)$ is defined, and Step 1 gives $\nu(a_{j+1} - \zeta_l) = \nu(\Phi(a_j) - \Phi(\zeta_l)) \ge \tau_l + (j + 2)\varepsilon$. Each $a_j$ lies in $L$, because the $N_n$ do. So $\zeta_l$ lies in the closure $\bar L$ of $L$. The closure of a subfield of $\mathbb{F}$ is a subfield. So $\bar L$ contains $k(\zeta)$, and $\bar L = \mathbb{F}$.

Step 3: algebraic independence. Let $M \ge 0$ with $M + n \ge 0$ for each $n \in F$, and put $P(Z) = Z^M(Z + \sum_{n \in F}N_nZ^n - g) \in L[Z]$. Then $P(\zeta_l) = 0$. The coefficient of $Z^{M+1}$ in $P$ is $1 + N_1$, with $N_1 = 0$ if $1 \notin F$. If $1 \in F$, then $\nu(N_1) > 0$. So $1 + N_1 \ne 0$, and $P \ne 0$. So $\zeta_l$ is algebraic over $L$, and so is $k(\zeta)$. Hence $L$ has the transcendence degree $m + 1$ over $k$, and its $m + 1$ generators are algebraically independent.

Step 4. Steps 2 and 3 give the hypotheses of Lemma 7.6.10. For $l = 0$ apply case (i). For $l \ge 1$ apply case (iii). If $0 \notin F$ or $\nu(N_0) > \tau_l$, then each term of $g - \zeta_l$ has the value larger than $\tau_l$, so $\nu(g) = \tau_l = w_l$, which is not in the span of the other $w_j$. $\square$

The field $k(\zeta')$ of the new system need not be $k(\zeta)$. Only the closures agree.

#### A monomial correction

Theorem 6.22.11 decides each element when $\Gamma = p\Gamma$ and the system is orthogonal with equal distances in each coset of $\Gamma$. Its proof subtracts $c^pg$ with $p\nu(c) = \operatorname{dist}(s) - \delta$, and it is here that it uses $\Gamma = p\Gamma$. We replace $c^p$ by a $p$-th power times a monomial $\zeta^e$ that does not involve the slots that carry the leading terms.

**Theorem 7.6.12 (a monomial correction).** Let $\zeta$ be an orthogonal system with dual derivations $D_i$ and distances $\delta_i$, and assume that $\delta_i = \delta_j$ whenever $\delta_i - \delta_j \in \Gamma$. Let $c \in \mathbb{F} \setminus \mathbb{F}^p$, and let $I$ be the set of the indices $i$ with $\nu(D_ic) + \delta_i = \operatorname{dist}(c)$. Then $I$ is not empty, all $\delta_i$ with $i \in I$ equal one number $\delta$, and $\nu(D_ic) = \operatorname{dist}(c) - \delta$ for $i \in I$. Put $\nu_c = \operatorname{dist}(c) - \delta$ and $\varepsilon_l = \delta_l - \tau_l \ge 0$. Assume that there are $b \in \mathbb{F}^\times$ and $e \in \mathbb{Z}^N$ with these properties.

- (C1) $e_i = 0$ for each $i \in I$.
- (C2) $\nu_c = p\nu(b) + \sum_le_l\tau_l$.
- (C3) $\varepsilon_l > \max_{i \in I}\varepsilon_i$ for each $l \notin I$ with $p \nmid e_l$.

Then $c$ is good.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. It depends on Theorem 7.6.4, part 4, Lemma 7.6.6, part 3, Lemma 6.12.6 and Remark 6.12.5, part 2, with their status. The proof that $\zeta^eg \notin \mathbb{F}^p$ is simpler than the one in research-A. No outside expert has read it.

This statement is not in Lean.

The idea. The leading part of $dc$ is $\sum_{i \in I}D_ic\,d\zeta_i$, and all $D_ic$, $i \in I$, have the value $\nu_c$. If $\nu_c \in p\Gamma$, the leading part is $b^p\,dg$ with $g = \sum_I\lambda_i\zeta_i$, as in Theorem 6.22.11. If not, (C2) writes $\nu_c$ as the value of $b^p\zeta^e$. Since $\zeta^e$ does not involve the slots of $I$, it behaves like a constant for $D_i$, $i \in I$. It does contribute to $D_l$ for $l \notin I$, and (C3) makes this contribution small.

*Proof.* By Theorem 7.6.4, part 4(b), $\operatorname{dist}(c) = \min_i(\nu(D_ic) + \delta_i)$. This minimum is finite and is attained, so $I \ne \emptyset$, and $D_ic \ne 0$ for $i \in I$. For $i, j \in I$ we get $\delta_i - \delta_j = \nu(D_jc) - \nu(D_ic) \in \Gamma$, so $\delta_i = \delta_j$.

Put $c' = b^p\zeta^e$, so $\nu(c') = \nu_c$ by (C2). For $i \in I$, $D_i(b^p) = 0$ and $D_i(\zeta^e) = e_i\zeta^e/\zeta_i = 0$ by (C1), so $D_ic' = 0$. The element $D_ic/c'$ has the value $0$. Let $\lambda_i \in k^\times$ be its residue. Put $g = \sum_{i \in I}\lambda_i\zeta_i$ and $h = c - c'g$. We show $\operatorname{dist}(h) > \operatorname{dist}(c)$ by Theorem 7.6.4, part 4(b).

Let $i \in I$. Then $D_i(c'g) = c'D_ig = c'\lambda_i$. So $D_ih = c'(D_ic/c' - \lambda_i)$ has the value larger than $\nu_c$, and $\nu(D_ih) + \delta_i > \nu_c + \delta = \operatorname{dist}(c)$.

Let $l \notin I$. Then $\nu(D_lc) + \delta_l > \operatorname{dist}(c)$. Next, $D_lg = 0$, so $D_l(c'g) = gD_lc' = e_lc'g/\zeta_l$. If $p \mid e_l$ this is $0$. Otherwise its value is $\nu_c + \nu(g) - \tau_l \ge \nu_c + \min_{i \in I}\tau_i - \tau_l$. Since $\delta = \tau_i + \varepsilon_i$ for $i \in I$, we have $\delta - \min_{i \in I}\tau_i = \max_{i \in I}\varepsilon_i$. So
$$\nu(D_l(c'g)) + \delta_l \ge \nu_c + \min_{i \in I}\tau_i + \varepsilon_l > \nu_c + \min_{i \in I}\tau_i + \max_{i \in I}\varepsilon_i = \nu_c + \delta = \operatorname{dist}(c),$$
by (C3). So $\nu(D_lh) + \delta_l > \operatorname{dist}(c)$.

Hence $\operatorname{dist}(c - b^p\zeta^eg) > \operatorname{dist}(c)$. For $i \in I$ we have $D_i(\zeta^eg) = \zeta^e\lambda_i \ne 0$. The derivation $D_i$ vanishes on $\mathbb{F}^p$, so $\zeta^eg \notin \mathbb{F}^p$. So $c \parallel \zeta^eg$.

It remains to show that $\zeta^eg$ is good. If $0 \in I$, let $j_1 = 0$. Otherwise let $j_1 \in I$ be the index with the least $w_{j_1}$ among $w_i$, $i \in I$. These $w_i$ are pairwise different, so in the second case $\nu(g) = w_{j_1}$. Let $\zeta'$ be $\zeta$ with $\zeta_{j_1}$ replaced by $g$. Since $\lambda_{j_1} \ne 0$, $k(\zeta') = k(\zeta)$. The values of the $X$-part of $\zeta'$ are the values $w_1, \dots, w_m$ in both cases. By Remark 6.12.5, part 2, $\zeta'$ is a system. Since $e_{j_1} = 0$, we have $\zeta^eg = \zeta'^{e + u}$, where $u$ is the unit vector at $j_1$. The exponent $e + u$ has the entry $1$ at $j_1$, so it is not in $p\mathbb{Z}^N$. By Lemma 6.12.6, $\zeta^eg$ is good. By Lemma 7.6.6, part 3, $c$ is good. $\square$

**Corollary 7.6.13 (Theorem 6.22.11 for each $\Gamma$, and an invariant).** Let $\zeta$ be as in Theorem 7.6.12.

1. Each $c \in \mathbb{F} \setminus \mathbb{F}^p$ with $\nu_c \in p\Gamma$ is good. If $\Gamma = p\Gamma$, this is Theorem 6.22.11, part 2.
2. Let $c$ be not good, and let $h \in \mathbb{F}^p(c) \setminus \mathbb{F}^p$. Then $h$ is not good, the set $I$ of $h$ is the set $I$ of $c$, and $\nu_h \equiv \nu_c \pmod{p\Gamma}$.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. Part 1 extends Theorem 6.22.11 to each $\Gamma$. Part 2 depends on Proposition 7.6.2, part 4, and so on Section 3.50, with its status. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Take $e = 0$ and $b$ with $p\nu(b) = \nu_c$. Then (C1) to (C3) hold, the last one because no $l$ has $p \nmid e_l$.

(2) By Proposition 7.4.28, part 3, $h$ is not good. By Proposition 7.6.2, part 4, $c$ is immediate, so $\Gamma_{\mathbb{F}(\theta)} = \Gamma$ for $\theta = c^{1/p}$. The Frobenius map sends $\mathbb{F}(\theta)$ onto $\mathbb{F}^p(c)$ and multiplies the values by $p$, so the value group of $\mathbb{F}^p(c)$ is $p\Gamma$. Write $h = P(c)$ with $P \in \mathbb{F}^p[Z]$ of degree less than $p$. Since $h \notin \mathbb{F}^p$, $P$ is not constant, so its derivative $P'$ is a nonzero polynomial of degree less than $p - 1$. Since $c$ has the degree $p$ over $\mathbb{F}^p$, $P'(c) \ne 0$, and $\nu(P'(c)) \in p\Gamma$. The $D_i$ vanish on $\mathbb{F}^p$, so $D_ih = P'(c)D_ic$. By Theorem 7.6.4, part 4(b), $\operatorname{dist}(h) = \nu(P'(c)) + \operatorname{dist}(c)$, the minimum is attained at the same indices, and $\nu_h = \nu(P'(c)) + \nu_c$. $\square$

So the case $\nu_c \in \Gamma \setminus p\Gamma$ is the only obstruction for orthogonal systems with equal distances in each coset, and part 2 shows that it does not go away when we change the generator of $\mathbb{F}^p(c)$.

#### Two distances in one coset

Problem 6.22.24 asks for the elements $\zeta_i + \lambda a^p\zeta_j$ when $\delta_i - \delta_j = p\nu(a)$, $\delta_i \ne \delta_j$, and $\Gamma = p\Gamma$. These are the first elements that Theorem 6.22.11 cannot reach.

**Corollary 7.6.14 (two distances in one coset).** Let $\zeta$ be a system, let $i \ne j$, and assume that $|f\,d\zeta_i + f'\,d\zeta_j| = \min(\nu(f) + \delta_i, \nu(f') + \delta_j)$ for all $f, f' \in \mathbb{F}$. Let $\delta_i - \delta_j = p\gamma$ with $\gamma \in \Gamma$, let $a \in \mathbb{F}$ with $\nu(a) = \gamma$, let $\lambda \in k^\times$, and put $g = \zeta_i + \lambda a^p\zeta_j$. Then $\operatorname{dist}(g) = \delta_i$, and $g$ is good if (B1) or (B2) holds.

- (B1) There are $M \in K_i$ and $n \in \mathbb{Z}$ with $\nu(M\zeta_i^n) = \gamma$, and either $n \ne 0$ and $p\gamma + \tau_j > \tau_i$, or $n = 0$ and for each $\lambda' \in k^\times$ the element $\zeta_i + \lambda'M^p\zeta_j$ satisfies one of the cases (i) to (iii) of Lemma 7.6.10 in the slot $i$.
- (B2) There are $M \in K_j$ and $n \in \mathbb{Z}$ with $\nu(M\zeta_j^n) = -\gamma$, and either $n \ne 0$ and $\tau_i - p\gamma > \tau_j$, or $n = 0$ and for each $\lambda' \in k^\times$ the element $\zeta_j + \lambda'M^p\zeta_i$ satisfies one of the cases (i) to (iii) of Lemma 7.6.10 in the slot $j$.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. It is a partial answer to Problem 6.22.24, without the assumption $\Gamma = p\Gamma$. No outside expert has read it.

This statement is not in Lean.

*Proof.* The hypothesis gives $\operatorname{dist}(g) = |d\zeta_i + \lambda a^p\,d\zeta_j| = \min(\delta_i, p\gamma + \delta_j) = \delta_i$.

(B1) Put $a' = M\zeta_i^n$. Then $a/a' = \mu + u$ with $\mu \in k^\times$ and $\nu(u) > 0$. Put $g' = \zeta_i + \lambda\mu^pa'^p\zeta_j$. As for $g$, $\operatorname{dist}(g') = \delta_i$. Next, $g - g' = \lambda a'^p((a/a')^p - \mu^p)\zeta_j = \lambda a'^pu^p\zeta_j$, so
$$\operatorname{dist}(g - g') = |\lambda a'^pu^p\,d\zeta_j| = p\gamma + p\nu(u) + \delta_j > \delta_i = \operatorname{dist}(g).$$
So $g \parallel g'$. Now $g' = \zeta_i + N\zeta_i^{pn}$ with $N = \lambda\mu^pM^p\zeta_j \in K_i$. If $n \ne 0$, apply Lemma 7.6.11 with $l = i$ and $F = \{pn\}$: its condition is $\nu(N\zeta_i^{pn}) = \nu(\lambda\mu^pa'^p\zeta_j) = p\gamma + \tau_j > \tau_i$, and $0 \notin F$. If $n = 0$, then $k(\zeta_l : l \ne i)(g') = k(\zeta)$, so $g'$ satisfies the hypotheses of Lemma 7.6.10 in the slot $i$, and by assumption one of its cases. In both cases $g'$ is good, and $g$ is good by Lemma 7.6.6, part 3.

(B2) By Proposition 7.4.28, part 3, $g$ is good if and only if $\lambda^{-1}a^{-p}g = \zeta_j + \lambda^{-1}(a^{-1})^p\zeta_i$ is good. Here $\delta_j - \delta_i = p(-\gamma)$ and $\nu(a^{-1}) = -\gamma$. This is the situation of (B1) with $i$ and $j$ exchanged. $\square$

For $i = 0$ and $n = 0$, (B1) is the remark in Problem 6.22.24 that settles the case $a \in k(X)$. The case $n \ne 0$ and all of (B2) are new. The reach is small. For $i = 0$ the values $\nu(M\zeta_0^n)$ lie in $\Gamma_{k(X)} + \mathbb{Z}\tau_0$, where $\Gamma_{k(X)} = \bigoplus_l\mathbb{Z}w_l$, because distinct monomials in $X$ have distinct values. This group is finitely generated. In the open class $\Gamma$ is not finitely generated: a finitely generated torsion free group of rational rank $m$ is $\mathbb{Z}^m$, and then $s_{\mathbb{F}} = m$. So (B1) with $i = 0$ misses most values $\gamma$.

#### Where the method stops

**Remark 7.6.15 (limits of the method; heuristic).** This remark is heuristic. It contains no theorem.

1. A deficit. Take $i = 0$ in Problem 6.22.24, and try Lemma 7.6.11 with a general $a \in k(T, X)$ in place of $M\zeta_0^n$. The map $Z \mapsto T + \lambda a(Z)^pX_j$, with $a(Z)$ the element $a$ with $T$ replaced by $Z$, should be a contraction near $T$. Orthogonality gives $\nu(D_0a) \ge \gamma - \delta_0$ (Theorem 7.6.4, part 4(c)), which suggests a Lipschitz bound $\nu(a(z) - a(z')) \ge \nu(z - z') + \gamma - \delta_0$ for $z, z'$ near $T$. The iteration starts at the distance $\nu(g - T) = p\gamma + w_j$ from $T$. To first order the contraction needs $p\gamma + w_j > \delta_0$, that is, $w_j > \delta_j$. But $\delta_j \ge w_j$ always. So the first order estimate fails by exactly $\delta_j - w_j \ge 0$. It improves if $a$ is flat in $T$, for example $a \in k(X, T^{p^e})$, but we know no reason why such an $a$ of the right value should exist, and the higher Hasse terms of Lemma 7.4.4 are not controlled here.
2. No compactness. The set $k^{r_C} \setminus \{0\}$ of Corollary 7.6.8 carries no useful topology from $\mathbb{F}$. Distinct points $\lambda \ne \lambda'$ give elements $\sum_l\lambda_lc_{C,l}$ and $\sum_l\lambda'_lc_{C,l}$ whose difference has the distance $\gamma_C$ by Theorem 7.6.7, part 5. So the parameter set is discrete at the scale $\gamma_C$. Also $\mathbb{F}$ is not locally compact, because $k$ is infinite. The local constancy of goodness (Proposition 7.4.28, part 2, and Corollary 6.15.5) holds only at the scale of the distance, and it does not spread from one point of $\mathbb{P}(E_{\gamma_C})$ to the next.
3. Approximation by subfields. One can approximate $\mathbb{F}$ by the closures of $k(g, X')$ as in Setting C of Section 6.30. Then one needs a descent from the smaller field to $\mathbb{F}$. Theorem 6.30.20 gives it for degree prime to $p$ only, and Problem 6.30.28 asks for more.
4. Approximation by $p$-th roots. Passing to $\mathbb{F}(X^{1/p^n})$ needs (UP)-type statements for the larger field. So it is circular.

Status: a heuristic remark, new in this text, from research-A. No check by a second person.

This statement is not in Lean.

**Example 7.6.16 (the mixed tie $t + Y$ is good).** Let $\mathbb{F}$ be a field of Theorem 6.31.10, with the system $(t, x_1, x_2)$, and let $Y$ be a spectator coordinate with the weight $\operatorname{dist}(t)$, as in Corollary 6.31.13. By Corollary 6.31.13, part 1, the weight is independent modulo $\Gamma_{\mathbb{F}} \otimes \mathbb{Q}$. By Proposition 6.16.4, part 1, $(t, x_1, x_2, Y)$ is a system of $\mathbb{F}\langle Y\rangle$. Let $\lambda \in k^\times$. Then $k(t + \lambda Y, x_1, x_2, Y) = k(t, x_1, x_2, Y)$, and the $X$-part $(x_1, x_2, Y)$ does not change. By Remark 6.12.5, part 2, $(t + \lambda Y, x_1, x_2, Y)$ is a system, and $t + \lambda Y$ is good by Proposition 7.4.28, part 4. This is Lemma 7.6.10, case (i). The same argument shows that $T + g'y^n$ is good for each spectator field $\mathbb{F}_0\langle y\rangle$, each $g' \in k(X)^\times$ and each $n \in \mathbb{Z}$, where $(T, X)$ is a system of $\mathbb{F}_0$. So the content of Problem 6.16.16 lies in the cases $g \ne T$ or $g' \notin k(X)$.

Status: a claim with a written proof, no check by a second person. New in this text, from research-A. It corrects Section 6.31, which says twice that it does not decide whether $t + Y$ lies in $\mathcal{S}(\mathbb{F}\langle Y\rangle)$. The argument is the one of the proof of Proposition 6.20.17, part 3. No outside expert has read it.

This statement is not in Lean.

### A criterion by toric charts

### The ramification budget and the defect

### The known partial results

### Why the problem is hard

### Open problems and lines of attack

### Gaps found and repaired

### Exercises

### What this section does not prove

### Status

### Notes and references
