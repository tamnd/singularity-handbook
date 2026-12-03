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
