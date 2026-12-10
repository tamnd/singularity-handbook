---
title: What is known on the step by a p-th root
nodes: []
sources: [KR23, CP19, CJS20, KK05, Tem13, Kuh-book, Eis95]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What is known on the step by a $p$-th root

Section 7.4 reduced the case $d = m + 1$ of Target T3 to one question on complete fields. Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime. Is each element $c \in \mathbb{F} \setminus \mathbb{F}^p$ good, that is, is $\mathbb{F}(c^{1/p})$ again a rational complete field of rational rank $m$? This is (UP$_m$). It holds for $m \le 2$ through Theorem 3.48.7, which rests on the work of Cossart and Piltant [CP19] and of Cossart, Jannsen and Saito [CJS20]. It was open for each $m \ge 3$ when this section was written (Problem 6.11.13). This section collects what is known on the question for $m \ge 3$. It does not answer it. Section 7.14 later proves (UP$_m$) for each $m$ (Theorem 7.14.1, part 2), as a result of this project that no outside expert has read.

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

The results so far work with the norm and with distances. This part works with exponents. A Laurent polynomial in a system is a finite sum of monomials, and Lemma 6.12.6 says that a single monomial with an exponent outside $p\mathbb{Z}^N$ is good. Proposition 6.12.7 adds a unit factor. The idea is to choose a new system, made of monomials in the old one, in which a given polynomial becomes a monomial times a unit. The lattice lemma (Lemma 2.1.4) gives such a system when the terms of least value do not cancel. The only obstruction comes from the one relation among the values of the coordinates. The results come from research-C. They are consequences of Proposition 6.12.7 and the lattice lemma, and their content is the choice of the chart. We do not claim that they are deep.

#### Monomial data

Let $\zeta$ be a system. Put $\varphi(e) = \nu(\zeta^e) = \sum_le_l\tau_l$ for $e \in \mathbb{Z}^N$, and $\Gamma_\zeta = \varphi(\mathbb{Z}^N)$. The values $w_1, \dots, w_m$ are linearly independent over $\mathbb{Q}$, and $\Gamma \otimes \mathbb{Q}$ has dimension $m$. So $\ker\varphi$ is a subgroup of rank $1$ of $\mathbb{Z}^N$, and it is saturated. Let $\kappa$ be its generator with $\kappa_0 > 0$. Here $\kappa_0 \ne 0$, because $\varphi$ is injective on $0 \times \mathbb{Z}^m$. The element $\zeta^\kappa$ has the value $0$, and it is not in $k$, because $\zeta$ is algebraically independent over $k$. Let $\theta \in k^\times$ be its residue. A system is *positive* if $\tau_l > 0$ for each $l$, as in Section 6.12.

For $s \in k[\zeta^{\pm 1}]$ write $s = b_0^p + s_1$, where $s_1$ is the sum of the terms of $s$ whose exponents are not in $p\mathbb{Z}^N$. The other terms are $p$-th powers, because $k$ is perfect. If $s_1 \ne 0$, let $\mu = \mu(s_1)$ be the least value of $\varphi$ on the support of $s_1$, and let $L_1 \subseteq \mathbb{Z}^N$ be the subgroup generated by the differences of the elements of the support.

**Lemma 7.6.17 (monomial data; research-C).** Let $\zeta$ be a system, and let $s \in k[\zeta^{\pm 1}]$ with $s \notin \mathbb{F}^p$.

1. $s_1 \ne 0$, $\mathbb{F}^p(s) = \mathbb{F}^p(s_1)$, and $s$ is good if and only if $s_1$ is good.
2. The exponents in the support of $s_1$ with the value $\mu$ lie in one class $\gamma_0 + \mathbb{Z}\kappa$. We can choose $\gamma_0$ such that their sum is $c\,\zeta^{\gamma_0}P(\zeta^\kappa)$ with $c \in k^\times$, $P \in k[z]$ and $P(0) = 1$. Then $\nu(s_1) = \mu$ if and only if $P(\theta) \ne 0$.
3. $\mu \in p\Gamma_\zeta$ if and only if $\gamma_0 \in p\mathbb{Z}^N + \mathbb{Z}\kappa$.

Status: a claim with a written proof, no check by a second person. From research-C. The facts are elementary. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) We have $s - s_1 = b_0^p \in \mathbb{F}^p$. So $s_1 \notin \mathbb{F}^p$, and $s_1 \ne 0$. The fields $\mathbb{F}^p(s)$ and $\mathbb{F}^p(s_1)$ are equal, and Proposition 7.4.28, part 3, gives the last claim.

(2) Two exponents with the same value differ by an element of $\ker\varphi = \mathbb{Z}\kappa$. Choose $\gamma_0$ in the class such that the exponents of the class are $\gamma_0 + t\kappa$ with $t \ge 0$, and such that $t = 0$ occurs. This gives $c$ and $P$. The element $P(\zeta^\kappa)$ has a value $\ge 0$ and the residue $P(\theta)$. So the sum over the class has the value $\mu$ if $P(\theta) \ne 0$, and a value $> \mu$ otherwise. The other terms have values $> \mu$.

(3) If $\gamma_0 = pa + j\kappa$, then $\mu = p\varphi(a)$. Conversely, if $\mu = p\varphi(a)$ with $a \in \mathbb{Z}^N$, then $\gamma_0 - pa \in \ker\varphi = \mathbb{Z}\kappa$. $\square$

**Lemma 7.6.18 (toric changes; Remark 6.12.5, part 2).** Let $\zeta$ be a system, let $f_0, \dots, f_m$ be a basis of $\mathbb{Z}^N$, put $\zeta'_j = \zeta^{f_j}$, and write $\kappa = \sum_jc_jf_j$.

1. $k(\zeta') = k(\zeta)$. The family $\zeta'$, with $\zeta'_0$ in the slot of $T$, is a system if and only if $c_0 \ne 0$. It is positive if and only if $\varphi(f_j) > 0$ for each $j$.
2. For $v \in \mathbb{Z}^N$ let $v'$ be its coordinate vector in the basis $f$. Then $\zeta^v = \zeta'^{v'}$, and $v \in p\mathbb{Z}^N$ if and only if $v' \in p\mathbb{Z}^N$.

Status: a claim with a written proof, no check by a second person. It restates Remark 6.12.5, part 2, with the exact condition $c_0 \ne 0$. From research-C. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The change of basis matrix lies in $GL_N(\mathbb{Z})$, so each $\zeta_l$ is a monomial in $\zeta'$, and $k(\zeta') = k(\zeta)$. The map $\varphi \otimes \mathbb{Q}$ has the kernel $\mathbb{Q}\kappa$. So $\varphi(f_1), \dots, \varphi(f_m)$ are linearly independent over $\mathbb{Q}$ if and only if $\kappa$ is not in the $\mathbb{Q}$-span of $f_1, \dots, f_m$, that is, if and only if $c_0 \ne 0$. Remark 6.12.5, part 2, now gives the claim. Positivity is the definition. (2) The coordinate map lies in $GL_N(\mathbb{Z})$, and its reduction modulo $p$ is invertible. $\square$

**Lemma 7.6.19 (the chart of $\kappa$; research-C).** Let $\zeta$ be a system, and let $\Lambda = \mathbb{Z}^N/\mathbb{Z}\kappa$, with the order given by $\bar\varphi(\bar e) = \varphi(e)$. Let $D \subseteq \Lambda$ be a finite set of elements $\ge 0$. Then there are $f_1, \dots, f_m \in \mathbb{Z}^N$ with these properties. The classes $\bar f_i$ form a basis of $\Lambda$ with $\bar\varphi(\bar f_i) > 0$, and each element of $D$ is a combination of them with coefficients in $\mathbb{N}$. Put $f_0 = \kappa + f_1$, $X'_i = \zeta^{f_i}$ and $T_1 = \zeta^{f_0}/X'_1 - \theta = \zeta^\kappa - \theta$. Then $(T_1, X')$ is a positive system. For $\delta = t\kappa + \sum_in_if_i$ we have
$$\zeta^\delta = (\theta + T_1)^tX'^n,$$
and $(\theta + T_1)^t$ is the image of a unit of $k[[T_1]]$ under the embedding of Lemma 6.12.3 for $(T_1, X')$.

Status: a claim with a written proof, no check by a second person. From research-C, with a shorter proof. No outside expert has read it.

This statement is not in Lean.

*Proof.* The group $\Lambda$ is free of rank $m$, because $\kappa$ is primitive. The map $\bar\varphi$ is injective, so it orders $\Lambda$. Lemma 2.1.4 gives the basis $\bar f_i$, and we lift it. Then $(\kappa, f_1, \dots, f_m)$ and $(f_0, f_1, \dots, f_m)$ are bases of $\mathbb{Z}^N$, and $\kappa = f_0 - f_1$ has the coefficient $1$ on $f_0$. By Lemma 7.6.18, $(\zeta^{f_0}, X')$ is a positive system, since $\varphi(f_0) = \varphi(f_1) > 0$. The element $T_1$ is not $0$, it has a positive value, and $k(T_1, X') = k(\zeta^{f_0}, X')$. The values of $X'$ do not change. So $(T_1, X')$ is a positive system by Remark 6.12.5, part 2. This is the change of Remark 6.14.8, part 2. The formula follows from $\zeta^\kappa = \theta + T_1$. Since $\theta \ne 0$, $\theta + T_1$ is a unit of $k[[T_1]]$, and the embedding is a ring map. $\square$

**Theorem 7.6.20 (a toric criterion; research-C).** Let $\zeta$ be a system, which need not be positive, and let $s \in k[\zeta^{\pm 1}]$ with $s \notin \mathbb{F}^p$. Then $s$ is good in each of the following cases.

- (a) $P(\theta) \ne 0$ and $\mu(s_1) \notin p\Gamma_\zeta$.
- (b) The support of $s_1$ lies in one class $\gamma_0 + \mathbb{Z}\kappa$.
- (c) $\kappa$ is not in the $\mathbb{Q}$-span of $L_1$.

Status: a claim with a written proof, no check by a second person. From research-C. It depends on Proposition 6.12.7 and Lemma 2.1.4, with their status. No outside expert has read it.

This statement is not in Lean.

The idea. In case (a) the least terms do not cancel, and the chart of Lemma 7.6.19 turns $s_1$ into a monomial with an exponent outside $p\mathbb{Z}^N$ times a unit. In case (b) all terms live on one line, so $s_1$ is a monomial times a series in the single variable $T_1$. In case (c) the relation $\kappa$ plays no role, and a chart of the lattice spanned by the support does the job.

*Proof.* By Lemma 7.6.17, part 1, it is enough to show that $s_1$ is good.

(a) Apply Lemma 7.6.19 with $D = \{\bar\delta - \bar\gamma_0 : \delta \in \operatorname{supp}(s_1)\}$. These classes are $\ge 0$ because $\varphi(\delta) \ge \mu = \varphi(\gamma_0)$. Let $n_0 = n(\gamma_0)$. Then
$$s_1 = X'^{n_0}U, \qquad U = \sum_\delta c_\delta(\theta + T_1)^{t_\delta}X'^{n(\delta) - n_0},$$
with $n(\delta) - n_0 \in \mathbb{N}^m$. The constant term of $U$ comes from the $\delta$ with $\bar\delta = \bar\gamma_0$, that is, from the class of $\gamma_0$, and it is $c\,\theta^{t_0}P(\theta) \ne 0$, where $t_0$ is the $\kappa$-coordinate of $\gamma_0$. So $U$ is a unit of $k[[T_1, X']]$. Next, $\mu = \varphi(\gamma_0) = \sum_in_{0,i}\varphi(f_i)$. If $n_0 \in p\mathbb{Z}^m$, then $\mu \in p\Gamma_\zeta$, which is false. So $v = (0, n_0) \notin p\mathbb{Z}^N$, and Proposition 6.12.7 for the positive system $(T_1, X')$ shows that $s_1$ is good. Negative entries of $v$ are allowed there.

(b) Apply Lemma 7.6.19 with $D = \emptyset$. Each $\delta$ in the support has $n(\delta) = n_0$. So $s_1 = X'^{n_0}g$ with $g = \sum_\delta c_\delta(\theta + T_1)^{t_\delta}$. The element $\theta + T_1$ is transcendental over $k$, so $g \ne 0$. If $n_0 \notin p\mathbb{Z}^m$, write $g = T_1^ru$ with a unit $u$ of $k[[T_1]]$, and apply Proposition 6.12.7 with $v = (r, n_0)$. If $n_0 \in p\mathbb{Z}^m$, then $X'^{n_0}$ is a $p$-th power. If all exponents of $g$ as a series in $T_1$ were divisible by $p$, then $g$ would be a $p$-th power in $k[[T_1]]$, since $k$ is perfect, and $s_1$ would lie in $\mathbb{F}^p$. So there is a least exponent $r'$ with $p \nmid r'$ and a nonzero coefficient. Then $g = b^p + T_1^{r'}w'$, where $b^p$ is the sum of the terms of degree $< r'$ and $w'$ is a unit. So $s_1 = (X'^{n_0/p}b)^p + X'^{n_0}T_1^{r'}w'$, and Proposition 6.12.7 applies with $v = (r', n_0) \notin p\mathbb{Z}^N$.

(c) Let $L = (L_1 \otimes \mathbb{Q}) \cap \mathbb{Z}^N$ be the saturation of $L_1$, of rank $r$. By hypothesis $L \cap \mathbb{Z}\kappa = 0$. So $\varphi$ is injective on $L$, and $r \le m$. If $r = 0$, then $s_1$ is one term $c\zeta^{\gamma_0}$ with $\gamma_0 \notin p\mathbb{Z}^N$, and Lemma 6.12.6 with Proposition 7.4.28, part 3, applies. Let $r \ge 1$. Two exponents with equal values differ by an element of $L \cap \ker\varphi = 0$. So the minimum $\mu$ is attained at one exponent $\gamma_0$. Lemma 2.1.4 for the ordered group $(L, \varphi)$ and the set $\{\delta - \gamma_0\}$ gives a basis $g_1, \dots, g_r$ of $L$ with $\varphi(g_i) > 0$ and $\delta - \gamma_0 \in \sum_i\mathbb{N}g_i$ for each $\delta$ in the support. The quotient $Q = \mathbb{Z}^N/L$ is free of rank $N - r \ge 1$, because $L$ is saturated, and the class $\bar\kappa$ is not $0$. Choose a basis of $Q$ in which $\bar\kappa$ has a nonzero first coordinate, and lift it to $h_0, \dots, h_{m-r}$. Replace $h_j$ by $h_j + M_jg_1$ with $M_j \in \mathbb{N}$ so large that $\varphi(h_j) > 0$. The classes in $Q$ do not change, so the coefficient of $\kappa$ on $h_0$ in the basis $(h_0, g_1, \dots, g_r, h_1, \dots, h_{m-r})$ is still not $0$. By Lemma 7.6.18 this basis, with $h_0$ in the slot of $T$, gives a positive system $\zeta'$. In it
$$s_1 = c\,\zeta^{\gamma_0}(1 + w),$$
where $w$ is a polynomial without constant term in the coordinates $\zeta^{g_i}$. So $1 + w$ is a unit of $k[[\zeta']]$. By Lemma 7.6.18, part 2, the exponent of $\zeta^{\gamma_0}$ in $\zeta'$ is not in $p\mathbb{Z}^N$. Since $c = (c^{1/p})^p$, Proposition 6.12.7 applies. $\square$

None of the three cases needs the distance of $s$ to be attained. When $\Gamma = p\Gamma$ each $s$ is immediate (Proposition 7.6.2, part 6), and case (a) still applies whenever some system has $\nu(s_1) = \mu(s_1) \in p\Gamma \setminus p\Gamma_\zeta$. The group $\Gamma_\zeta \cong \mathbb{Z}^m$ is finitely generated, and in the open class $\Gamma$ is not. So the set $p\Gamma \setminus p\Gamma_\zeta$ is large. Case (c) contains Proposition 6.12.10 for polynomials: if $s_1 \in k[X^{\pm 1}]$, then $L_1 \subseteq 0 \times \mathbb{Z}^m$, and $\kappa_0 \ne 0$.

**Corollary 7.6.21 (binomials; research-C).** Let $\zeta$ be a system, and let $s \in k[\zeta^{\pm 1}]$ with $s \notin \mathbb{F}^p$. If $s_1$ has at most two terms, then $s$ is good. In particular, $X_1 + T^2$ is good for each $m \ge 1$, each $p$ and each system.

Status: a claim with a written proof, no check by a second person. From research-C. It decides the example of Remark 6.14.7, part 5, also in the case $q_1 = 0$ that Section 6.14 leaves open. No outside expert has read it.

This statement is not in Lean.

*Proof.* One term: case (c) with $r = 0$. Two terms $\delta, \delta'$: if $\delta - \delta' \in \mathbb{Q}\kappa$, then $\delta - \delta' \in \mathbb{Z}\kappa$, because $\kappa$ is primitive, and case (b) applies. Otherwise case (c) applies. For $s = X_1 + T^2$: if $p = 2$, then $s_1 = X_1$, which is good by Proposition 7.4.28, part 4. If $p$ is odd, then $e_1, 2e_0 \notin p\mathbb{Z}^N$, and $s_1 = s$ has two terms. $\square$

**Example 7.6.22 (three squares).** Let $m = 2$, let $p$ be odd, let $\zeta = (T, X_1, X_2)$ be a positive system, and let $s = T^2 + X_1^2 + X_2^2$. Here $s_1 = s$, and $L_1 \otimes \mathbb{Q}$ is the plane $H = \{x : x_0 + x_1 + x_2 = 0\}$. We claim that $s$ is good, except possibly when $\tau_0 = w_i < w_j$ for $\{i, j\} = \{1, 2\}$ and the residue of $T/X_i$ is a square root of $-1$.

If $\kappa \notin H$, case (c) applies. Let $\kappa \in H$. Suppose first that the least of the values $2\tau_0, 2w_1, 2w_2$ is attained at one exponent $2e_l$ only. Then $P = 1$. If $2e_l = pa + j\kappa$, reduce modulo $p$. Since $p$ is odd, $p \nmid j$, and $\kappa \equiv (2/j)e_l$ modulo $p$. The sum of the coordinates of $\kappa$ is $0$, but modulo $p$ it is $2/j \not\equiv 0$. This is a contradiction. So $\mu \notin p\Gamma_\zeta$ by Lemma 7.6.17, part 3, and case (a) applies. The values $w_1, w_2$ are independent over $\mathbb{Q}$, so the only possible tie is $\tau_0 = w_i$, and then $\kappa = e_0 - e_i$. If $w_j < w_i$, the minimum is at $2e_j$ only, and we are done. If $w_i < w_j$, the class of least value gives $T^2 + X_i^2 = X_i^2((T/X_i)^2 + 1)$, so $\gamma_0 = 2e_i$ and $P(z) = 1 + z^2$. If $2e_i = pa + j(e_0 - e_i)$, the coordinate $0$ gives $p \mid j$, and then the coordinate $i$ gives $p \mid 2$, which is false. So $\mu \notin p\Gamma_\zeta$, and case (a) applies unless $\theta^2 = -1$.

The derivation data of Section 6.14 are $h = (2T, 2X_1^2, 2X_2^2)$ and $\eta = (2T^2, 2X_1^2, 2X_2^2)$. No entry divides the others in $k[[\zeta]]$, so (A) and (B) of Theorem 6.14.6 fail in the system $\zeta$. So the toric criterion decides elements that the logarithmic gradient does not decide in the given system. An exercise at the end of the section continues the open sub-case by one step.

**Corollary 7.6.23 (the finite reduction made polynomial; research-C).** Fix a coset $C$ of $p\Gamma$ that meets $\Delta(\mathbb{F})$, and $\gamma_C$, $r_C$ as in Corollary 7.6.8. Fix a system $\zeta$.

1. There are $g \in k[\zeta] \setminus \{0\}$ and $P_1, \dots, P_{r_C} \in k[\zeta]$ such that the elements $c_{C,l} = g^{-p}P_l$ satisfy the hypotheses of Corollary 7.6.8. So (UP$_m$) holds for $\mathbb{F}$ if and only if $P_\lambda = \sum_l\lambda_lP_l$ is good for each such $C$ and each $\lambda \in k^{r_C} \setminus \{0\}$.
2. Let $\mu_*$ be the least value of $\varphi$ on the union of the supports of the $(P_l)_1$, fix an exponent $\gamma_*$ of this value, and let $c_{l,t}$ be the coefficient of $\zeta^{\gamma_* + t\kappa}$ in $(P_l)_1$. Put $a_l = \sum_tc_{l,t}\theta^t$. If $\mu_* \notin p\Gamma_\zeta$, then $P_\lambda$ is good for each $\lambda$ with $\sum_l\lambda_la_l \ne 0$.

Status: a claim with a written proof, no check by a second person. From research-C. It depends on Corollary 7.6.8 and Theorem 7.6.20, with their status. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Start from any elements $c'_l$ as in Corollary 7.6.8. The field $k(\zeta)$ is dense in $\mathbb{F}$, so there are $f_l, g \in k[\zeta]$ with $\nu(c'_l - f_l/g) > \gamma_C$ for each $l$. By Theorem 7.6.4, $|dc'_l - d(f_l/g)| = \operatorname{dist}(c'_l - f_l/g) \ge \nu(c'_l - f_l/g) > \gamma_C$. So $f_l/g$ has the distance $\gamma_C$ and the same class as $c'_l$ in $V_{\gamma_C}$. Put $P_l = f_lg^{p-1}$. Then $f_l/g = g^{-p}P_l$, and $\sum_l\lambda_lf_l/g = g^{-p}P_\lambda$ is good if and only if $P_\lambda$ is good, by Proposition 7.4.28, part 3.

(2) The map $P \mapsto P_1$ is $k$-linear, so $(P_\lambda)_1 = \sum_l\lambda_l(P_l)_1$. If $\sum_l\lambda_la_l \ne 0$, then the class $\gamma_* + \mathbb{Z}\kappa$ survives in $(P_\lambda)_1$, it is the class of least value, $\mu((P_\lambda)_1) = \mu_*$, and its polynomial does not vanish at $\theta$. Theorem 7.6.20, case (a), applies. $\square$

So for $m = 2$ and $\mu_* \notin p\Gamma_\zeta$ the undecided $\lambda$ lie in one hyperplane of $k^{r_C}$, with $r_C \le 3$. The hyperplane depends on the choice of the $P_l$, while the answer does not. We know no bound on the number of restarts that the hyperplane needs.

#### The derivation module for $m = 2$

The proof of (UP$_1$) in Section 6.13 begins with the module of the derivations that kill $s$. For $m = 1$ it is free of rank $1$, with the generator $E$ of Lemma 6.13.2. The next result shows that this first step fails for $m = 2$. Example 7.6.22 shows that the failure does not stop $s$ from being good. So freeness is a feature of the method, not of the problem.

**Proposition 7.6.24 (the derivation module for $m = 2$; research-C).** Let $m = 2$, let $\zeta$ be a positive system, let $A = k[[\zeta]]$, and let $s \in A$ with $s \notin \mathbb{F}^p$. Let $\mathcal{D}(A)$ be the set of the derivations $D$ of $\mathbb{F}$ with $D(A) \subseteq A$, and let $\mathcal{D}_s = \{D \in \mathcal{D}(A) : D(s) = 0\}$. Let $g$ be a greatest common divisor of $D_0(s), D_1(s), D_2(s)$ in $A$, and let $I_\omega$ be the ideal of $A$ generated by $\omega_i = D_i(s)/g$.

1. $\mathcal{D}(A) = AD_0 \oplus AD_1 \oplus AD_2$, and $\mathcal{D}_s$ is isomorphic to the module of the syzygies of $(\omega_0, \omega_1, \omega_2)$.
2. If $I_\omega$ is primary to the maximal ideal of $A$, then $\mathcal{D}_s$ is not a free $A$-module. This holds for $s = T^2 + X_1^2 + X_2^2$ when $p$ is odd.

Status: a claim with a written proof, no check by a second person. From research-C, reduced to the case that we need. It uses the formula of Auslander and Buchsbaum [Eis95, Theorem 19.9]. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.14.1, $D_i(A) \subseteq A$, where $D_i$ is $\partial_i$ of Chapter 6. A derivation of $\mathbb{F}$ is $D = \sum_iD(\zeta_i)D_i$, since $\zeta$ is a $p$-basis. If $D(A) \subseteq A$, then $D(\zeta_i) \in A$. This gives the first claim. Now $D = \sum_ia_iD_i$ kills $s$ if and only if $g\sum_ia_i\omega_i = 0$, that is, if and only if $(a_i)$ is a syzygy. Here $g \ne 0$, because $s \notin \mathbb{F}^p$ and $A$ is a domain.

(2) The ring $A$ is regular local of dimension $3$. There is an exact sequence $0 \to \mathcal{D}_s \to A^3 \to I_\omega \to 0$. If $\mathcal{D}_s$ is free, then $I_\omega$ has projective dimension at most $1$, so $A/I_\omega$ has projective dimension at most $2$. By the formula of Auslander and Buchsbaum, $\operatorname{depth}(A/I_\omega) \ge 1$. But $A/I_\omega$ has dimension $0$ when $I_\omega$ is primary to the maximal ideal, so its depth is $0$. For $s = T^2 + X_1^2 + X_2^2$ we have $D_i(s) = 2\zeta_i$, $g = 1$, and $I_\omega = (T, X_1, X_2)$. $\square$

For $m = 1$ the same module is free of rank $1$, by Lemma 6.13.2, part 2. We do not claim a description of the free case for $m = 2$.

#### A conjecture on elementary moves

Theorems 6.14.6 and 7.6.20 are tests on $s$ in a fixed system. Both can fail in one system and succeed in another. The question is whether a finite sequence of simple changes always reaches a system where one test succeeds. We use three moves on a positive system $\zeta$. E1 is a formal change of coordinates (Proposition 6.12.4). E2 is a toric change with a positive result (Lemma 7.6.18). E3 is a T-chart (Remark 6.14.8, part 2).

**Conjecture 7.6.25 (reaching a test by moves; research-C).** Let $m \ge 1$. For each positive system $\zeta$ of $\mathbb{F}$ and each $s \in k[\zeta] \setminus k[\zeta^p]$ there are a finite sequence of moves E1, E2, E3 that ends in a positive system $\zeta'$, and elements $b, c \in \mathbb{F}$ with $c \ne 0$, such that $s' = c^{-p}(s - b^p)$ satisfies (A) or (B) of Theorem 6.14.6 for $\zeta'$, or lies in $k[\zeta'^{\pm 1}]$ and satisfies (a), (b) or (c) of Theorem 7.6.20 for $\zeta'$. We call this statement R$_m$.

Status: an open conjecture. From research-C. No proof is known for any $m \ge 2$. For $m = 1$ we expect that it follows from the proof of Section 6.13, because the moves should give the quadratic transforms along $\nu$, but we have not written this out.

This statement is not in Lean.

**Proposition 7.6.26 (R$_m$ gives (UP$_m$); research-C).** If R$_m$ holds for $\mathbb{F}$, then (UP$_m$) holds for $\mathbb{F}$.

Status: a claim with a written proof, no check by a second person. From research-C. No outside expert has read it.

This statement is not in Lean.

*Proof.* Positive systems exist (the text before Lemma 6.12.3). Fix one, $\zeta$. By Proposition 6.12.11, part 2, it is enough to show that each $s \in k[\zeta] \setminus k[\zeta^p]$ is good. R$_m$ gives $\zeta'$, $b$, $c$ and $s'$. Then $s'$ is good by Theorem 6.14.6 or by Theorem 7.6.20, and $s$ is good by Proposition 7.4.28, part 3. $\square$

**Remark 7.6.27 (Algorithm N; heuristic).** This remark is heuristic. It describes a procedure, and it proves no termination. Start with a positive system $\zeta$ and $s \in k[\zeta] \setminus k[\zeta^p]$.

1. Replace $s$ by $s_1$.
2. If (A) or (B) of Theorem 6.14.6 holds, or (a), (b) or (c) of Theorem 7.6.20, stop: $s$ is good.
3. If $P(\theta) \ne 0$ and $\mu \in p\Gamma_\zeta$, write $\gamma_0 = pa + j\kappa$, and subtract the $p$-th power $\rho\zeta^{pa}$ with $\rho = c\theta^jP(\theta)$. The new polynomial of the least class is $cz^jP(z) - \rho$, and it vanishes at $\theta$.
4. If $P(\theta) = 0$, pass to the chart of Lemma 7.6.19. There $s_1 = X'^{n_0}U$ with $U(0) = 0$. So each term of $U$ has a positive value, and the new least monomial value $\mu'$ is $> \mu$. Truncate $U$ at a value above $C_s$ (Proposition 7.4.28, part 6), and go to step 1.

The value $\mu$ increases strictly at each pass through step 4, and it stays $\le \nu(s - b^p) \le \operatorname{dist}(s) < \infty$ for the current $b$. But the values lie in the groups $\Gamma_{\zeta_n}$ of the successive systems. These groups grow, because the value of $T_1$ enters, so a bounded increasing sequence of values need not be finite. This is the defect phenomenon of Section 6.11 again. A proof of R$_m$ along these lines would need a new invariant that decreases. One can run Algorithm N by computer on the explicit fields of Sections 6.20 and 6.31, where the values are computable.

Status: a heuristic remark, new in this text, from research-C. No check by a second person.

This statement is not in Lean.

### The ramification budget and the defect

Proposition 7.4.30 splits the links of a tower into two kinds. A ramified link moves HR up for free (part 4). An immediate link is an instance of the open core. The next result shows that only finitely many links of a tower can be ramified, with a bound that depends on $F$ and $x$ only. So for a long tower most links are immediate, and the open core cannot be avoided by a clever choice of the tower length.

Let $(F, \nu)$ be in the Setting with $d = m + 1$, and let $x$ be admissible for $F$ (Section 7.4), with the tower $E_j = k(x).F^{p^j}$. Each link $E_j \subseteq E_{j-1}$ has the degree $p$ (Lemma 7.4.21). We call it *ramified* if $[\Gamma_{E_{j-1}} : \Gamma_{E_j}] = p$, and *immediate* if the two value groups are equal. Since $E_{j-1}^p \subseteq E_j$, the group $\Gamma_{E_{j-1}}/\Gamma_{E_j}$ is killed by $p$, and by (F4) its order is at most $p$. So there is no other case.

**Proposition 7.6.28 (the ramification budget; research-B).** Put $\Gamma_x = \bigoplus_i\mathbb{Z}\nu(x_i)$ and $A = \Gamma_F/\Gamma_x$. Let $A_p$ be the $p$-primary part of $A$.

1. $A$ embeds into $(\mathbb{Q}/\mathbb{Z})^m$, and $A_p = D \oplus R$ with $D$ divisible and $R$ finite. Put $p^c = |R|$.
2. For each $n \ge 0$ we have $[\Gamma_F : \Gamma_{E_n}] \le p^c$. So at most $c$ links of the tower are ramified, for each tower length.
3. If $\Gamma_F = p\Gamma_F$, then $c = 0$, and each link is immediate.

Status: a claim with a written proof, no check by a second person. From research-B, with a proof of the splitting $A_p = D \oplus R$ written out here. Part 3 is also in Remark 6.9.15. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The group $\Gamma_F$ has rational rank $m$, and $\Gamma_x$ is free of rank $m$. So each $\gamma \in \Gamma_F$ has a multiple in $\Gamma_x$, and $\Gamma_F \subseteq \Gamma_x \otimes \mathbb{Q} \cong \mathbb{Q}^m$ with $\Gamma_x$ mapped onto $\mathbb{Z}^m$. This gives the embedding, and $A_p \subseteq (\mathbb{Z}[1/p]/\mathbb{Z})^m$. The group $\mathbb{Z}[1/p]/\mathbb{Z}$ satisfies the descending chain condition on subgroups, so the same holds for $(\mathbb{Z}[1/p]/\mathbb{Z})^m$ and for $A_p$. So the chain $p^nA_p$ is constant from some $n_1$ on. Let $D = p^{n_1}A_p$. Then $pD = D$, so $D$ is divisible, and a divisible subgroup is a direct summand. So $A_p = D \oplus R$. Now $p^{n_1}R \subseteq p^{n_1}A_p \cap R = D \cap R = 0$, so $R$ lies in the elements of order dividing $p^{n_1}$ of $(\mathbb{Z}[1/p]/\mathbb{Z})^m$, a group of order $p^{mn_1}$. So $R$ is finite.

(2) We have $F^{p^n} \subseteq E_n$ and $x \in E_n^m$. So $\Gamma_{E_n} \supseteq p^n\Gamma_F + \Gamma_x$, and
$$[\Gamma_F : \Gamma_{E_n}] \le [\Gamma_F : p^n\Gamma_F + \Gamma_x] = |A/p^nA| = |A_p/p^nA_p| = |R/p^nR| \le p^c.$$
The second equality holds because multiplication by $p$ is bijective on the $\ell$-primary parts for $\ell \ne p$, and the third because $D$ is divisible. The index $[\Gamma_F : \Gamma_{E_n}]$ is the product of the indices of the links $E_j \subseteq E_{j-1}$ for $j = 1, \dots, n$, and each of them is $1$ or $p$. So at most $c$ of them are $p$.

(3) If $\Gamma_F = p\Gamma_F$, then $A = pA$, so $R/pR = A_p/pA_p = 0$. A finite $p$-group with $R = pR$ is $0$. $\square$

So in the tower of Proposition 7.4.30, part 2, of length $n_0$, at least $n_0 - c$ links are immediate. The number $n_0$ comes from Theorem 7.4.19, through Temkin's theorem [Tem13], and it is not effective. Example 7.4.33 shows the case $c = 0$ with $m = 1$.

The immediate links are defect extensions of degree $p$. The theory of the defect gives words for them, but not a method. Kuhlmann and Rzepka [KR23] split the Galois defect extensions of degree $p$, which in characteristic $p$ are Artin-Schreier extensions, into those with independent defect and those with dependent defect. A field of characteristic $p$ is an *independent defect field* if all its Galois defect extensions of degree $p$ have independent defect [KR23, introduction, before Remark 1.9]. A purely inseparable extension is not Galois, so a link of the tower has no type of its own. The next result says what the theory does give.

**Proposition 7.6.29 (open links and the defect; research-B).** Let $L$ be in the Setting with $d(L) = m + 1$ and HR($L$). Let $g \in L \setminus L^p$, put $\theta = g^{1/p}$ and $L' = L(\theta)$, and assume that $\Gamma_{L'} = \Gamma_L$.

1. $L' | L$ is an immediate purely inseparable extension of degree $p$. So its defect is $p$.
2. None of the fields $L$, $L^h$ and $\hat L$ is an independent defect field in the sense of [KR23]. So each of them has a Galois defect extension of degree $p$ with dependent defect.

Status: a claim with a written proof, no check by a second person. From research-B, with the citation corrected. It depends on [KR23, Proposition 1.14, part 2], a published result that we did not check line by line. No outside expert has read this text.

This statement is not in Lean.

*Proof.* (1) The degree is $p$ by Proposition 7.4.30, part 1, since $g \notin L^p$. The residue fields are $k$, and the value groups are equal by hypothesis. So $e = f = 1$, and the defect is $[L' : L]/(ef) = p$.

(2) We use [KR23, Proposition 1.14, part 2]: "A valued field (K, v) of equal positive characteristic is an independent defect field if and only if every immediate purely inseparable extension of (K, v) lies in its completion." By Proposition 7.4.30, part 1, $g \notin \hat L^p$, so $\theta \notin \hat L$, and $\hat L(\theta) = \hat L'$. Its value group is $\Gamma_{L'} = \Gamma_L$, since a field and its completion have the same value group. So $\hat L(\theta) | \hat L$ is immediate and purely inseparable, and it does not lie in the completion $\hat L$. For $L$ the same holds with $L(\theta) = L'$, since $\theta \notin \hat L$. The valuation has rank $1$, so $L^h \subseteq \hat L$, and $\hat L$ is also the completion of $L^h$. The extension $L^h(\theta) | L^h$ has a value group between $\Gamma_L$ and $\Gamma_{\hat L(\theta)} = \Gamma_L$ and the residue field $k$, so it is immediate, and $\theta \notin \hat L$. The last claim of part 2 is the definition of an independent defect field. $\square$

So an open link forces dependent Artin-Schreier defect over the same field. By [KR23, Theorem 1.10], deeply ramified fields are independent defect fields, so no open link occurs over a deeply ramified field. Our fields are far from that case: $\hat L$ has the finite $p$-degree $p^{m+1}$. A plan that sorts the links by the type of their defect and treats the independent ones first does not apply as it stands. Also, the coordinate $T$ of a system is good although its link can be immediate (Example 7.6.3). So no invariant of the link alone (immediate, attained, the coset of the distance) decides goodness.

### The known partial results

This list sorts the partial results of Sections 6.12 to 6.32 and of this section by method. Inside each group the entries are ranked by how much of the open core they reach for $m \ge 3$, the widest first. The groups are ranked in the same way. Unless an entry says otherwise, the status of a result of Chapter 6 is: a claim with a written proof, one line by line check inside the project by a reader who did not write it, no outside expert. We write (G) if the result uses the readings (G1) to (G4) of Giraud's theorem in Section 6.13, and (U2) if it uses (UP$_2$) in the form of Remark 6.11.14, part 2, and so Theorem 3.48.7 with [CP19] and [CJS20]. The results of this section have the status "no check by a second person".

Group 1. Whole fields.

1. Remark 6.11.14, part 1: HR($F$) holds for each $F$ in the Setting with $s_F = m$, or with $d \le m$. So the open fields have $s_F < m$ and $d = m + 1$. Status: through Theorem 5.1.1, Proposition 3.50.7 and Theorem 6.8.3, with their status.
2. Theorem 6.21.13: (UP$_m$) holds if $\Gamma = p\Gamma$ and some system has distances $\delta_i$ in pairwise different cosets of $\Gamma$.
3. Theorem 6.22.11: (UP$_m$) holds if $\Gamma = p\Gamma$ and some system satisfies the conditions of Lemma 6.22.10 with $\delta_i = \delta_j$ whenever $\delta_i - \delta_j \in \Gamma$.
4. Theorem 6.22.18 and Theorem 6.32.15: (UP$_m$) holds for the explicit fields of Section 6.22 with (G$_T$), $m \ge 2$, and for the fields $\mathbb{F}_m$ of the cyclic design, $m \ge 2$, which have $\Gamma = p\Gamma$, $s_{\mathbb{F}} = 0$ and essential rank $m$.
5. Corollary 6.26.12: (UP$_m$) holds if $\operatorname{er}(\mathbb{F}) = 1$. Hypotheses: (G), (U2).
6. Corollary 6.25.16: (UP) holds for $\mathbb{F}_0\langle z\rangle$ with $\mathbb{F}_0$ of rational rank $1$ and $J$ finite. Hypotheses: (G), (U2).
7. Conditional criteria. Proposition 6.18.14: (SUP) gives (TAME), and (TAME) gives (UP$_m$). Proposition 6.26.17: (NF) gives (UP$_m$). Proposition 7.6.26: R$_m$ gives (UP$_m$). None of (SUP), (TAME), (NF), R$_m$ is known for $m \ge 3$ in general.
8. Reductions. Corollary 6.22.7 ($\Gamma = p\Gamma$) and Corollary 7.6.8 (each $\Gamma$) reduce (UP$_m$) to at most $Np^{s_{\mathbb{F}}}$ families, each parametrized by $\mathbb{P}^{r-1}(k)$ with $r \le N$. Corollary 7.6.23 makes the families polynomial.

Group 2. The norm and the distances.

1. Theorem 7.6.7 and Proposition 7.6.9: the directions with distances in one coset of $p\Gamma$ form a projective space, and the attained elements form exactly $p^{s_{\mathbb{F}}} - 1$ directions, all good. Each $\Gamma$. New here.
2. Theorem 6.22.5 to Corollary 6.22.8: the distance basis and the directions, under (A) of Section 6.22, with $\Gamma = p\Gamma$.
3. Theorem 7.6.12, Corollaries 7.6.13 and 7.6.14: for an orthogonal system with equal distances in each coset, each $c$ with $\nu_c \in p\Gamma$ is good, and some monomial corrections of a coordinate are good. New here. This extends Theorem 6.22.11, part 2, to each $\Gamma$, and it is a partial answer to Problem 6.22.24.
4. Corollary 6.15.5: goodness is constant on the balls $\{s + r : \operatorname{dist}(r) > \operatorname{dist}(s)\}$.
5. Proposition 6.19.3 to Theorem 6.19.5: the norm on $\Omega_{\mathbb{F}}$, and the distances lie in at most $m + 1$ cosets of $\Gamma$.

Group 3. Coordinates and monomials.

1. Theorem 7.6.20 and Corollary 7.6.21: the toric criterion and the binomials. Each system. New here.
2. Proposition 6.12.7 and Lemma 6.12.6: a monomial with an exponent outside $p\mathbb{Z}^N$, times a unit of $k[[\zeta]]$, is good. Positive system for 6.12.7.
3. Proposition 6.12.10: each element of the closure of $k(X)$ outside $\mathbb{F}^p$ is good.
4. Proposition 6.12.9: an element of $k[[T, X]]$ with a nonzero coefficient of $T$, or of $X_i$ with $q_i \ne 0$, is good.
5. Proposition 7.4.28, part 5 (= 6.11.11, part 5), and Lemma 6.12.15, part 2: a value outside $p\Gamma$, or a logarithmic form $ds \in \mathbb{F}\sum_iv_i\zeta_i^{-1}d\zeta_i$ with $v \notin p\mathbb{Z}^N$, gives a good element.
6. Proposition 6.12.11 and Proposition 6.12.4: polynomials in one system are enough, and formal changes of coordinates give systems.

Group 4. Derivations.

1. Theorem 6.14.6: (A) or (B) for a positive system gives a good element. Remark 6.14.8 says how the modules change under the moves E2 and E3.
2. Corollary 6.13.10: (UP$_1$). Hypothesis: (G).
3. Proposition 7.6.24: for $m = 2$ the module of the derivations that kill $s$ need not be free. New here. It is a negative result for the method.

Group 5. Tame projections.

1. Theorem 6.18.1: goodness transfers from $\mathbb{F}'$ to $\mathbb{F}$ along a degree prime to $p$.
2. Theorem 6.18.16 and Theorem 6.17.9: $s$ is good if its order in $T$ is less than $p$, or if $s$ has degree less than $p$ in $T$ over the closure of $k(X)$.

Group 6. Spectators and ties.

1. Theorem 6.16.10 and Corollary 6.29.6: an element of $\mathbb{F}_0\langle y\rangle$ with no tie is good, if (UP) holds for $\mathbb{F}_0$, or (NF) for $\mathbb{F}_0$.
2. Theorem 6.29.17 and Theorem 6.29.7: mixed ties with two terms, under (NF) for the base.
3. Theorems 6.30.9, 6.30.12 and 6.30.20: pure ties reduce to members, (Q) gives (NF), and (NF) ascends along a degree prime to $p$.
4. Proposition 6.20.17 and Example 7.6.16: some mixed ties, such as $t + z$ and $t + \lambda Y$, are good.
5. Proposition 6.26.21: (NF) for $m = 1$. Hypothesis: (G).

Group 7. Test fields. These give no positive result for a class, but each new method must pass them. Theorems 6.10.15 and 6.10.17 and Theorem 6.10.25 give fields of the Setting with prescribed $s$ and $d = m + 1$. Theorem 6.20.15 gives a field of rational rank $1$ with $\Gamma_0 = \mathbb{Z}[1/p]$ and a coordinate distance that is not attained and lies outside $\Gamma_0 \otimes \mathbb{Q}$. Theorem 6.31.10 gives a base of rational rank $2$ in the open class with a distance outside $\Gamma \otimes \mathbb{Q}$, and Corollary 6.31.13 a field of rational rank $3$ and essential rank $2$ with a mixed tie.

### Why the problem is hard

The step by a $p$-th root is a statement on one hypersurface at a time. The next proposition makes this exact. It shows that (UP$_m$) is local uniformization of the hypersurfaces $W^p = f$, which have dimension $m + 1$. For $m \le 2$ this is dimension at most $3$, where Cossart and Piltant proved local uniformization. For $m = 3$ it is dimension $4$, where the question is open.

**Proposition 7.6.30 (the step as a hypersurface).** Let $\zeta = (T, X)$ be a system of $\mathbb{F}$, and put $R = k(\zeta)$. For $f \in k[\zeta]$ with $f \notin k[\zeta^p]$ let $R_f = R(f^{1/p})$, the function field of the hypersurface $W^p = f$ over $k$, with the unique extension of $\nu$.

1. $R_f$ is in the Setting with $d(R_f) = m + 1$, and HR($R_f$) holds if and only if $f$ is good.
2. (UP$_m$) holds for $\mathbb{F}$ if and only if $R_f$ has a good ring for each such $f$, that is, if and only if M($R_f$) holds for each such $f$.
3. If $m \le 2$, then M($R_f$) holds for each such $f$, and so (UP$_m$) holds for $\mathbb{F}$.

Status: a claim with a written proof, no check by a second person. It combines Proposition 7.4.30, part 1, Theorem 7.5.36 and Proposition 6.12.11, part 2, with their status. Part 3 depends on Theorem 3.48.7, which quotes [CP19] and [CJS20]. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) By Lemma 7.4.10, part 1, $R$ is in the Setting with $\hat R = \mathbb{F}$ and $d(R) = m + 1$. HR($R$) holds, because $R = k(X, T)$ lies in its own henselization. By Proposition 6.12.11, part 1, $k[\zeta] \cap \mathbb{F}^p = k[\zeta^p]$, so $f \notin \mathbb{F}^p$, and $f \notin R^p$. Proposition 7.4.30, part 1, with $L = R$ and $g = f$, gives the claim.

(2) By Proposition 6.12.11, part 2, (UP$_m$) holds for $\mathbb{F}$ if and only if each such $f$ is good. By part 1 this means HR($R_f$) for each $f$, and Theorem 7.5.36 says that HR($R_f$), M($R_f$) and the existence of a good ring of $R_f$ are equivalent.

(3) The field $R_f$ has the transcendence degree $m + 1 \le 3$ over $k$. Theorem 3.48.7 gives M($R_f$). Part 2 gives the claim. $\square$

Part 3 is a second route to the known case $m \le 2$, beside Remark 6.11.14, part 2. Both routes use Theorem 3.48.7. Research-C asked whether the case $m = 2$ has a proof without it, and found none.

**Remark 7.6.31 (dimension four; heuristic).** This remark is heuristic, except for the fact in point 4, which we prove.

1. For $m = 3$ the field $R_f$ has the transcendence degree $4$. Local uniformization of valuations of function fields of transcendence degree $4$ in characteristic $p$ is open in general. Theorem 3.48.7 stops at $3$.
2. The valuation $\nu$ on $R_f$ has the rational rank $m$, the residue field $k$ and the transcendence degree $m + 1$. So its transcendence defect is $1$, and it is not an Abhyankar valuation. Knaf and Kuhlmann proved local uniformization for Abhyankar valuations in each characteristic [KK05]. Their result does not apply to $R_f$.
3. Temkin's inseparable local uniformization [Tem13] gives HR after a purely inseparable extension of the base. This is Theorem 7.4.19. The open core is exactly the descent from that extension, so [Tem13] cannot close it by itself.
4. Two inductions on $m$ suggest themselves, and neither lowers the rank. The spectator route of Sections 6.16 and 6.26 reduces (UP) for $\mathbb{F}_0\langle y\rangle$ to the elements with ties, and to fields of essential rank $m$. If one fixes a coordinate instead, the base does not shrink. The fact: let $m \ge 2$, let $\operatorname{er}(\mathbb{F}) = m$, let $\zeta$ be a system, and let $1 \le l \le m$. Then $\nu$ on $K_l = k(\zeta_j : j \ne l)$ has the rational rank $m$, so it is an Abhyankar valuation of $K_l$. Proof: the set $I = \{1, \dots, m\} \setminus \{l\}$ has $|I| = m - 1 < m = \operatorname{er}(\mathbb{F})$, so $I$ is not essential for $\zeta$ (Definition 6.26.5). So the rational rank of $\Gamma_{K_l}$ is at least $|I| + 1 = m$. It is at most $\operatorname{trdeg}_kK_l = m$. The residue field is $k$. $\square$ So the base $K_l$ has local uniformization by [KK05], but it has the full rational rank $m$, and $\mathbb{F}$ is not of smaller rational rank over it. What remains is a transcendence degree one extension of an Abhyankar base, with a wild inseparable step on top.

Status: a heuristic remark, new in this text, from research-C. The fact in point 4 is a claim with a written proof, no check by a second person.

This statement is not in Lean.

### Open problems and lines of attack

We rank the problems by one rule. A problem comes first if a positive answer gives (UP$_m$) for more fields with fewer further steps. Within that rule, the easier problem comes first. Problem 7.6.32 is the open core itself. Problems 7.6.33 and 7.6.34 would each settle a large part of it. Problems 7.6.35 and 7.6.36 ask whether the toric method can work at all. Problem 7.6.37 is a test case.

**Problem 7.6.32 (the immediate elements).** Let $m \ge 3$, and let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime. Show that each immediate element of $\mathbb{F}$ is good.

Status: solved by Theorem 7.14.1, part 2, which proves (UP$_m$) for each $m \ge 1$. By Proposition 7.6.2, part 5, (UP$_m$) for $\mathbb{F}$ is the statement that each immediate element of $\mathbb{F}$ is good. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The problem was open when this section was written, and we keep its statement as it was. Lean proves (UP$_m$) for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035).

This statement is not in Lean.

By Proposition 7.6.2, part 5, this problem is equivalent to (UP$_m$) for $\mathbb{F}$, so it is Problem 6.11.13 in the words of Definition 7.6.1. By Proposition 7.4.30 and Corollary 7.4.31 it would close the case $d = m + 1$ of Target T3. By Proposition 7.6.9 the immediate elements fill all directions except $p^{s_{\mathbb{F}}} - 1$ of them. By Proposition 7.6.28, part 3, all links of the tower are immediate when $\Gamma = p\Gamma$. So no ramification argument can avoid this problem.

**Problem 7.6.33 (orthogonal systems for each value group).** Let $m \ge 3$, and let $\mathbb{F}$ be as in Problem 7.6.32. Is there an orthogonal system $\zeta$ of $\mathbb{F}$ with $\delta_i = \delta_j$ whenever $\delta_i - \delta_j \in \Gamma$?

Status: open.

This statement is not in Lean.

For $\Gamma = p\Gamma$ this is the second question of Problem 6.22.23. For $\Gamma \ne p\Gamma$ it is a precise form of Problem 6.22.25. A positive answer gives the hypothesis of Theorem 7.6.12 and Corollary 7.6.13. Then each $c$ with $\nu_c \in p\Gamma$ is good, and for the other elements Corollary 7.6.13, part 2, gives an invariant of $\mathbb{F}^p(c)$. So a positive answer would reduce Problem 7.6.32 to the elements with $\nu_c \notin p\Gamma$, and it would control them by the class of $\nu_c$ modulo $p\Gamma$. Problem 6.22.24 and Problem 6.32.26 ask for fields with $\delta_i - \delta_j \in \Gamma \setminus \{0\}$. A field of this kind shows that the hypothesis can fail for a given system. It does not show that it fails for each system.

**Problem 7.6.34 (the projective families).** Let $C$, $\gamma_C$, $r_C$ and $c_{C,1}, \dots, c_{C,r_C}$ be as in Corollary 7.6.8. Let $G_C$ be the set of the $\lambda \in k^{r_C}$ such that $\lambda = 0$ or $\sum_l\lambda_lc_{C,l}$ is good. Is $G_C$ closed in the Zariski topology of $k^{r_C}$?

Status: open.

This statement is not in Lean.

The set $G_C$ is a union of lines through $0$ (Exercise 6). By Corollary 7.6.8, (UP$_m$) holds for $\mathbb{F}$ if and only if $G_C = k^{r_C}$ for each of the finitely many cosets $C$. Corollary 7.6.23, part 2, gives the nonempty open set $\{\lambda : \sum_l\lambda_la_l \ne 0\}$ inside $G_C$ when $\mu_* \notin p\Gamma_\zeta$ and some $a_l \ne 0$. An open set that is not empty is dense in $k^{r_C}$. So a positive answer would give $G_C = k^{r_C}$ in this case. We have no heuristic for either answer. Goodness is a property of the completion, and it is not clear that it varies in an algebraic way with $\lambda$.

**Problem 7.6.35 (the conjecture R$_m$ in low rank).** Prove R$_2$ (Conjecture 7.6.25 for $m = 2$) without Theorem 3.48.7. Then prove or disprove R$_3$.

Status: open.

This statement is not in Lean.

R$_2$ is not a consequence of (UP$_2$) in any way that we know. A proof of R$_2$ by moves would give a second proof of (UP$_2$) through Proposition 7.6.26, and this proof would not use [CP19] or [CJS20]. It would test whether the moves E1, E2 and E3 together with Theorem 7.6.20 can replace resolution in dimension three. R$_3$ gives (UP$_3$) by Proposition 7.6.26. The case $m = 1$ should follow from Section 6.13, as the status of Conjecture 7.6.25 says. A written proof for $m = 1$ is the first step.

**Problem 7.6.36 (an invariant for Algorithm N).** Find an invariant of the pairs $(\zeta, s)$ with values in a well ordered set that decreases strictly at each pass through step 4 of Remark 7.6.27, after a suitable choice of the charts of Lemma 7.6.19. Or find a field of Theorem 6.20.15 or Theorem 6.31.10, a system $\zeta$ and an element $s$ for which Algorithm N does not stop for any choice of the charts.

Status: open.

This statement is not in Lean.

Remark 7.6.27 shows that the value $\mu$ alone is not such an invariant, because the groups $\Gamma_{\zeta_n}$ grow. An invariant would prove R$_m$, and with it (UP$_m$). A field on which Algorithm N does not stop would not disprove (UP$_m$). It would show that the moves of R$_m$ must include steps of another kind. The fields of Theorems 6.20.15 and 6.31.10 are explicit, and one can compute their values. So a computer search is possible.

**Problem 7.6.37 (one coordinate over an Abhyankar base).** Let $m \ge 3$, let $s_{\mathbb{F}} < m$, and let $\operatorname{er}(\mathbb{F}) = m$. Let $\zeta$ be a system, and let $1 \le l \le m$. Is each element of $K_l[\zeta_l] \setminus \mathbb{F}^p$ good?

Status: open.

This statement is not in Lean.

By Remark 7.6.31, point 4, the base $K_l$ is an Abhyankar valued field of rational rank $m$. So Lemma 7.6.10, case (ii), applies to each slot $l \ge 1$, and it decides the elements $a\zeta_l + b$ with $a, b \in K_l$, $a \ne 0$ and $a\zeta_l + b \notin \mathbb{F}^p$. The problem asks for the elements of higher degree in $\zeta_l$. It contains Problem 6.12.17 for these fields, since $k[\zeta] \subseteq K_l[\zeta_l]$. Problem 6.26.31 asks whether such a field exists for $m = 3$. If no such field exists, the problem is empty for $m = 3$, and this answer is also of interest.

The three lines of attack below match the three groups of new results. We do not claim that any of them leads to a proof.

1. Orthogonal systems for $\Gamma \ne p\Gamma$. Start from Section 6.22 and look for a system with the property of Problem 7.6.33. The tools are the slot lemma and the Hensel move (Lemmas 7.6.10 and 7.6.11). Each of them changes one coordinate and keeps a system, and the new coordinate is good. Proposition 7.6.9 handles the directions of the attained elements, so only the classes in $p\Gamma$ need new work. One would try to separate two distances $\delta_i \ne \delta_j$ with $\delta_i - \delta_j \in \Gamma$ by a Hensel move in the slot $i$ or $j$. The fields of Section 6.32 are the natural test cases, because their distances are known.
2. R$_m$ and Algorithm N. Run Algorithm N by computer on the fields of Sections 6.20 and 6.31, and record the groups $\Gamma_{\zeta_n}$ and the values $\mu$. If the runs stop, look in them for an invariant for Problem 7.6.36. The invariants of Cossart and Piltant for the characteristic polyhedron in dimension three [CP19] are one possible model. We do not claim that they adapt to dimension four.
3. A relative method over an Abhyankar base. When $\operatorname{er}(\mathbb{F}) = m$, the base $K_l$ has local uniformization by [KK05], and it has the full rational rank. One would monomialize the base first, and then treat $s$ as a polynomial in the one variable $\zeta_l$ by the key polynomials of Section 3.46. This is heuristic. The extension $K_l(\zeta_l) | K_l$ adds no rational rank and no residue transcendence, since $\Gamma_{K_l(\zeta_l)} \otimes \mathbb{Q} = \Gamma_{K_l} \otimes \mathbb{Q}$ and both residue fields are $k$. This is the case in which key polynomials can have limits. The first test is Problem 7.6.37.

### Gaps found and repaired

**Remark 7.6.38 (gaps in the research notes, and the results that we dropped).** We checked each result of research-A, research-B and research-C that this section uses. Items 1 and 2 are gaps: a step of a proof was missing, or a dependence was not stated. Items 3 to 10 are changes of form or of scope, or additions.

1. Research-A, Theorem C, deduced $\zeta^eg \notin \mathbb{F}^p$ from $\operatorname{dist}(g) < \infty$ and from the fact that $\zeta^e$ does not involve the slots of $I$. This does not exclude that the product is a $p$-th power. The proof of Theorem 7.6.12 uses $D_i(\zeta^eg) = \zeta^e\lambda_i \ne 0$ for $i \in I$ instead.
2. Research-A, Proposition A', is part 3 of Proposition 7.6.2. It depends on Proposition 7.4.28, part 5, and so on Section 3.50. The note did not say so. The status lines of Propositions 7.6.2 and 7.6.9 and of Corollary 7.6.13 now say so.
3. Research-B, Proposition 3, took the splitting $A_p = D \oplus R$ from the structure theorem for artinian abelian groups. The proof of Proposition 7.6.28 proves the splitting directly, by the descending chain condition and the fact that a divisible subgroup is a direct summand. It also writes out why the index of each link is $1$ or $p$: the index is at most $p$ by (F4), and $\Gamma_{E_{j-1}}/\Gamma_{E_j}$ is killed by $p$.
4. Research-B proved that the distance of an immediate step is not attained. Proposition 7.6.2, part 2, adds the converse. Its proof of the step from (c) to (b), by a valuation basis, is new in this text. The note itself observes that an immediate element can be good, and Example 7.6.3 shows this for $T$. So immediate never means not good in this section.
5. Research-C, Theorem 3, case (c), assumes $L_1 \cap \mathbb{Q}\kappa = 0$. We state this as $\kappa \notin L_1 \otimes \mathbb{Q}$, which is the same condition. The proof of Theorem 7.6.20 treats the case $L_1 = 0$ apart, because there the lattice lemma has no content.
6. The proof of Theorem 7.6.20 uses Proposition 6.12.7 for exponents with negative entries. Remark 6.14.7, part 2, allows this, and we checked it.
7. Research-C, Proposition 4, also gives a criterion for freeness and a remark on the theorem of Hilbert and Burch. Proposition 7.6.24 keeps only the case in which $\mathcal{D}_s$ is not free, which is all that we use.
8. Research-B cited [KR23] by an equation number and by Proposition 3.9 for the definition of a dependent defect. We cite only Proposition 1.14, part 2, Theorem 1.10, and the definition in the introduction before Remark 1.9. We checked these three places in the text of [KR23].
9. Section 6.31 says twice that it does not decide $t + Y$. Example 7.6.16, from research-A, Remark D, decides it, and also $t + \lambda Y$.
10. In the example of three squares we replaced the argument of the note by the sum of the coordinates, which is shorter. The note left the sub-case $\theta^2 = -1$ open, and so do we. Exercise 1 moves it one step.

We dropped four items of research-B. Its Proposition 4 is on HR systems and says nothing about goodness. Its Proposition 7 rests on two theorems of a preprint on elimination of ramification that we could not check. Its Observation 8 restates Problem 7.6.32. Its Theorem 1 is Proposition 7.4.30, and its Corollary 5 is Corollary 6.15.5 with Proposition 7.4.30, part 1. So these two items are not new, and we cite the older statements.

Status: a list of editorial findings, new in this text. No check by a second person.

This statement is not in Lean.

### Exercises

1. In Example 7.6.22, let $\tau_0 = w_i < w_j$, and let the residue $\theta$ of $T/X_i$ satisfy $\theta^2 = -1$. Put $T'' = T - \theta X_i$ and $\zeta'' = (T'', X_1, X_2)$. Show that $\zeta''$ is a positive system with $\tau''_0 > w_i$, and that $s = T''^2 + 2\theta T''X_i + X_j^2$. Show that $s$ is good unless $\tau''_0 = 2w_j - w_i$ and the residue of $T''X_i/X_j^2$ is $-1/(2\theta)$. Hint: the exponents are $2e_0$, $e_0 + e_i$ and $2e_j$, and the sum of the coordinates of each of them is $2$. If $2e_0 = pa + j\kappa''$ or a similar relation holds with $\kappa''$ in the plane $H$, the coordinate sums give $2 \equiv 0$ modulo $p$. The tie $\tau''_0 = w_j$ is harmless, since then $\tau''_0 + w_i < 2w_j$. In the remaining tie $\kappa'' = e_0 + e_i - 2e_j$, $\gamma_0 = 2e_j$ and $P(z) = 1 + 2\theta z$.
2. Prove Corollary 7.6.21 for $s = X_1 + T^2$ and $p$ odd straight from Theorem 7.6.20. Hint: $L_1 = \mathbb{Z}(2e_0 - e_1)$. If $w_1 \ne 2\tau_0$, then $\kappa \notin L_1 \otimes \mathbb{Q}$, and case (c) applies. If $w_1 = 2\tau_0$, then $\kappa = 2e_0 - e_1$, and case (b) applies. For $p = 2$, $s_1 = X_1$.
3. Let $m = 1$, let $\zeta = (T, X)$ with $\tau_0 = \frac{3}{2}w_1$, and let $f_0 = (1, -1)$ and $f_1 = (-1, 2)$. Show with Lemma 7.6.18 that $\zeta' = (T/X, T^{-1}X^2)$ is a positive system. Write $s = T^2 + X^3$ in $\zeta'$, and show that case (b) of Theorem 7.6.20 applies in both systems. Hint: $T = \zeta_0'^2\zeta_1'$, $X = \zeta_0'\zeta_1'$, and $\kappa = 2e_0 - 3e_1 = f_0 - f_1$.
4. In Proposition 7.6.28, compute $A_p$, $D$, $R$ and $c$ for $m = 2$, $\Gamma_x = \mathbb{Z} \oplus \mathbb{Z}w$ with $w \notin \mathbb{Q}$, and for each of the groups $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}w$ and $\Gamma_F = p^{-2}\mathbb{Z} \oplus \mathbb{Z}w$. Hint: the first quotient is the divisible group $\mathbb{Z}[1/p]/\mathbb{Z}$, so $c = 0$. The second quotient is cyclic of order $p^2$, so $c = 2$, and at most two links are ramified.
5. State and prove Proposition 7.6.24, part 1, for $m = 1$. Then show that $\mathcal{D}_s$ is free of rank one. Hint: $A = k[[T, X]]$ is a unique factorization domain, and $\omega_0$, $\omega_1$ have no common factor. If $a\omega_0 + b\omega_1 = 0$, then $\omega_1$ divides $a$.
6. Show that the set $G_C$ of Problem 7.6.34 is stable under the multiplication by $k^\times$. Conclude that $G_C \in \{\{0\}, k\}$ when $r_C = 1$. Hint: $k$ is perfect, so $\lambda = a^p$ with $a \in k$, and $\mathbb{F}((\lambda c)^{1/p}) = \mathbb{F}(c^{1/p})$.
7. Let $m = 2$, and assume $\Gamma = \mathbb{Z}w_1 \oplus \mathbb{Z}w_2$. Show that the attained elements form exactly $p^2 - 1$ directions, and that the monomials $X_1^aX_2^b$ with $0 \le a, b < p$ and $(a, b) \ne (0, 0)$ lie in pairwise different ones. Hint: Proposition 7.6.9, part 3, with $s_{\mathbb{F}} = 2$. The values $aw_1 + bw_2$ meet each coset of $p\Gamma$ other than $p\Gamma$ once.

### What this section does not prove

- It does not prove (UP$_m$) for any field of rational rank $m \ge 3$ in the open class. It does not prove Target T3 in the case $d = m + 1$ for $m \ge 3$.
- It does not prove R$_m$ for any $m$, and it does not prove that Algorithm N stops.
- It does not decide the sub-case $\theta^2 = -1$ of Example 7.6.22. Exercise 1 moves it one step and leaves one tie.
- It does not prove that an orthogonal system with the property of Theorem 7.6.12 exists for any field outside Section 6.22.
- It does not give a new proof of (UP$_2$). Part 3 of Proposition 7.6.30 uses Theorem 3.48.7, as Remark 6.11.14 does.
- It does not check the quoted results of [KR23], [KK05], [Tem13], [CP19], [CJS20] and [Eis95] line by line.

### Status

- Definition 7.6.1 is a definition. Conjecture 7.6.25 and Problems 7.6.32 to 7.6.37 are open. Remarks 7.6.27 and 7.6.31 are heuristic, except for the fact in Remark 7.6.31, point 4.
- The restated results from Chapter 6 and Section 7.4 keep the status of their sources. This text proves some of them again, with no check by a second person.
- The new results from research-A, research-B and research-C are claims with a written proof, with no check by a second person. Each of them was checked again for this section, and Remark 7.6.38 lists the repairs.
- Propositions 7.6.2, part 3, and 7.6.9, and Corollary 7.6.13, part 2, depend on Section 3.50 through Proposition 7.4.28, part 5.
- No outside expert has read this section. No statement of this section is in Lean.

### Notes and references

The open core in the form of Proposition 7.6.2 comes from research-A. The toric criterion and the conjecture R$_m$ come from research-C. The ramification budget and the link to the defect come from research-B. The distances and the directions are those of Sections 6.19 and 6.22. The lattice lemma is Lemma 2.1.4. The defect of a purely inseparable immediate extension is the standard one; see [Kuh-book].

- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: Proposition 1.14, part 2, Theorem 1.10, and the definition of an independent defect field in the introduction before Remark 1.9, in Proposition 7.6.29.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Theorem 1.1, through Theorem 3.48.7, in Proposition 7.6.30, part 3. Named as a model in the second line of attack.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: Corollary 0.4, through Theorem 3.48.7, in Proposition 7.6.30, part 3.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846, arXiv math/0304159. Used: Theorem 1.1, for the comparison in Remark 7.6.31 and the third line of attack. No proof here depends on it.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Theorem 1.3.2, through Theorem 7.4.19, for the comparison in Remark 7.6.31. No proof here depends on it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the fundamental equality and the defect, through (F4), in Propositions 7.6.28 and 7.6.29.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Theorem 19.9, the formula of Auslander and Buchsbaum, in Proposition 7.6.24.
