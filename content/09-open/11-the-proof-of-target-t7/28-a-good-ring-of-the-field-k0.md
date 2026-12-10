---
title: A good ring of the field K0
nodes: []
sources: [Tem13, KK05, KK09, Kuh10, Kuh-book, Mat, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A good ring of the field $K_0$

Problem 11.9.8 asks for a good ring of the field $K_0 = L^q$ of Proposition 11.1.6, for a wild pair $(F, \nu)$ of the Setting with $m \ge 3$. The field $L$ comes from the theorem of Temkin (Theorem 11.1.5, [Tem13]). It is a finite purely inseparable extension of $F$ on which the extension $w$ of $\nu$ has a regular center that contains a given finite set $S$. The Frobenius map $y \mapsto y^q$ carries $L$ onto the subfield $K_0$ of $F$. Proposition 11.8.5, part 3, then climbs from $K_0$ to $F$ along a tower of steps of degree $p$. So a good ring of $K_0$ and the form M of Target T7 along the tower give M($F$). Section 11.9 lists the good ring of $K_0$ as an open problem, and it gives M($L$) for one wild field $L$ with $m = 3$ and $d(L) = 4$ as the smallest open statement.

This section studies the link between the theorem of Temkin and the property M. The results are these.

1. The statement of Problem 11.9.8 has two readings. In the reading (E), we may choose the field $L$ of Theorem 11.1.5. In the reading (A), each field $L$ that Theorem 11.1.5 allows must work. Proposition 11.8.5 needs only the reading (E). Definition 11.28.1 makes the two readings precise.
2. The Frobenius descent keeps everything that we can state on one field: the Setting, $m$, $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$, the $p$-degree $d$, good rings, regular centers, HR, M and local uniformization. It loses the field. The field $K_0$ is a proper subfield of $F$ in general, and $F$ is reached only through steps of degree $p$. The steps of case D are the loss (Proposition 11.28.3). The set $S$ matters little. A set of $q$-th powers gives the same admissible fields. In the reading (A) a larger $S$ gives fewer admissible fields, but the reading (A) for all finite $S$ is the reading (A) for $S = \emptyset$. In the reading (E) the set $S$ can be dropped, given Proposition 3.50.7 (Lemma 11.28.2).
3. Given claims of Chapter 7, the reading (E) holds for each field of the Setting. The field $L = F(x^{1/q})$ for an admissible family $x$ and a large $q$ has HR by Theorem 7.4.19, which quotes the stronger form of the theorem of Temkin [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4]. So $K_0 = F^q(x)$ has a good ring (Theorem 11.28.5, Corollary 11.28.6). Problem 11.9.8 in the form that Proposition 11.8.5 uses is therefore not an independent open problem. But the reading (E) is weaker than the literal reading of the problem, and it gives no progress toward M($F$): the good ring sits on a proper subfield $K_0$ of $F$ in general, and the climb from $K_0$ to $F$ through the steps of case D is Problem 11.9.9.
4. The reading (A), which is the literal reading of Problem 11.9.8, is exactly the statement that a regular center gives a good ring for the wild fields (Theorem 11.28.7). This equivalence is unconditional. The reading (A) was open for $m \ge 3$ when this section was written. Theorem 7.14.1, part 1, now solves it for each $m$: it gives M on each wild field of the Setting, and Proposition 3.50.7 turns M into a good ring (see Problem 11.9.8).
5. Given the same claims and Proposition 11.8.3, M for all wild fields with the rational rank $m$ is equivalent to Problem 11.9.9 for these fields (Theorem 11.28.8). It is also equivalent to Problem 11.28.9 for all data, which asks a good ring on one immediate link of a Frobenius tower (Theorem 11.28.10). One instance of Problem 11.28.9 asks whether one explicit element $t^{p^j}$ is good in one explicit complete field. Problem 11.28.9 is a case of Problem 11.9.9, not of Problem 11.9.8. Theorem 7.14.1, part 1, gives M for all wild fields of the Setting, so it solves Problem 11.9.9 and Problem 11.28.9 as well (see Problem 11.9.9).

We are honest about the value of the results. The section proves M($F$) for no new wild field, and it gives no new case of local uniformization. Its gain is a clearer list of open problems: given the claims of Chapter 7, the good ring of $K_0$ in the reading (E) is not an obstacle, and all difficulty of the form M of Target T7 for the wild fields lies in the steps of case D. When this section was written, the literal reading (A) of Problem 11.9.8 was open, and local uniformization for the wild pairs with $m \ge 3$ was open in general. Theorem 7.14.1, part 1, now gives M and local uniformization for each wild pair of the Setting, and so the reading (A). Theorem 7.14.1 is a result of this project with a complete written proof. The proof is new, it is not yet in a journal, and no outside expert has read it. Lean proves its Lean form with no named hypothesis (`Singularity.T3Main.propertyMWildCorankOne_holds` and `Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065). For $m \le 2$ the pairs have dimension at most $3$, and local uniformization is known ([CP08], [CP09] in dimension $3$). There Theorem 11.8.8 gives the good rings.

### The setting

Let $(F, \nu)$ be in the Setting of Definition 7.1.1, with the rational rank $m$. We write $\delta(F) = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$, because the letter $s$ has another meaning in Chapter 11. The pair is wild if $\delta(F) < m$. We write $\mathcal{W}_m$ for the set of the wild pairs of the Setting with the rational rank $m$. By Lemma 11.8.1, part 3, the value group of a pair of $\mathcal{W}_m$ is not finitely generated.

Let $\Omega$ be the completion of an algebraic closure of $\hat F$, as in Section 7.4. It is algebraically closed, so each element of $\Omega$ has exactly one $q$-th root in $\Omega$ for each power $q = p^N$. Each finite purely inseparable extension of $F$ has exactly one embedding in $\Omega$ over $F$, and we take all such extensions inside $\Omega$. On such a field $L$ the valuation $\nu$ has exactly one extension $w$: if $y^q \in F$, then $w(y) = \nu(y^q)/q$. We write $w$ for the restriction of the valuation of $\Omega$ to $L$, and $\nu$ for its restriction to a subfield of $F$. For a set $S$ and a power $q$ we put $S^q = \{s^q : s \in S\}$.

A *regular center* of $\nu$ on a field $E$ of the Setting is the local ring $B_\mathfrak{p}$ of an affine model $B$ of $E/k$ with $B \subseteq \mathcal{O}_\nu$ at the center $\mathfrak{p} = \mathfrak{m}_\nu \cap B$, when this local ring is regular.

### The two readings

**Definition 11.28.1 (the admissible fields and the two readings).** Let $(F, \nu)$ be in the Setting, and let $S \subseteq \mathcal{O}_\nu$ be finite.

1. $\mathrm{Adm}(F, S)$ is the set of the fields $L \subseteq \Omega$ with $F \subseteq L$ and $L/F$ finite and purely inseparable, such that there is an affine model $B$ of $L/k$ with $S \subseteq B \subseteq \mathcal{O}_w$ whose local ring at the center of $w$ is regular. By Theorem 11.1.5, $\mathrm{Adm}(F, S)$ is not empty.
2. For $L \in \mathrm{Adm}(F, S)$, a power $q = p^N$ with $N \ge 0$ is *allowed* if $L^q \subseteq F$. Then we put $K_0(L, q) = L^q$.
3. The reading (E) of Problem 11.9.8 for $(F, S)$ is: there are $L \in \mathrm{Adm}(F, S)$ and an allowed $q$ such that $K_0(L, q)$ has a good ring.
4. The reading (A) of Problem 11.9.8 for $(F, S)$ is: for each $L \in \mathrm{Adm}(F, S)$ and each allowed $q$, the field $K_0(L, q)$ has a good ring.
5. RM($m$) is the statement: each pair of $\mathcal{W}_m$ on which $\nu$ has a regular center has a good ring.

This statement is not in Lean.

Status: a definition of this section.

The fields $L$, $K_0$ and the powers $q$ of Proposition 11.1.6 are exactly the fields of $\mathrm{Adm}(F, S)$, the fields $K_0(L, q)$ and the allowed powers. The proof of Proposition 11.1.6 works for each allowed power, not only for the power of Volume 1, Lemma 2.4.1. Problem 11.9.8 says "let $L$ and $K_0 = L^q$ be as in Proposition 11.1.6". The problem does not fix a choice of $L$, so a solution must work for each $L$ that Theorem 11.1.5 allows. Thus the literal reading of the problem is the reading (A). Proposition 11.8.5 and the chain of Section 2.8 need only one good field $K_0$, that is, the reading (E), which is weaker. The reading (E) is enough for the hypothesis "$K_0$ has a good ring" of Proposition 11.8.5, but it does not make the climb from $K_0$ to $F$ easier. Remark 11.1.9 notes that $K_0$ depends on $S$ through $L$. We treat both readings.

**Lemma 11.28.2 (the role of $S$, of $q$ and of the Frobenius map).** Let $(F, \nu)$ be in the Setting, and let $S \subseteq \mathcal{O}_\nu$ be finite.

1. Let $L \subseteq \Omega$ be a finite purely inseparable extension of $F$. Then $L \in \mathrm{Adm}(F, S)$ if and only if $w$ has a regular center $R$ on $L$ with $S \subseteq R$.
2. If $S \subseteq S'$ with $S'$ finite, then $\mathrm{Adm}(F, S') \subseteq \mathrm{Adm}(F, S) \subseteq \mathrm{Adm}(F, \emptyset)$.
3. Let $T \subseteq \mathcal{O}_\nu$ be finite. Assume that each $s \in S$ has a power $s^e$ with $e \ge 1$ in $k[T]$, and that each $t \in T$ has a power in $k[S]$. Then $\mathrm{Adm}(F, S) = \mathrm{Adm}(F, T)$. In particular $\mathrm{Adm}(F, S^q) = \mathrm{Adm}(F, S)$ for each power $q$ of $p$.
4. Let $L \subseteq \Omega$ be a finite purely inseparable extension of $F$, let $q = p^N$ with $L^q \subseteq F$, and put $K_0 = L^q$. Then $L$ has a good ring if and only if $K_0$ has a good ring, and $w$ has a regular center on $L$ if and only if $\nu$ has a regular center on $K_0$. So whether $K_0(L, q)$ has a good ring depends only on $L$. It does not depend on $q$, on $S$ or on the model $B$.
5. Assume that $S \subseteq R$ for a regular center $R$ of $\nu$ on $F$. For example, $S$ may consist of monomials with exponents in $\mathbb{N}$ in a regular system of parameters of $R$. Then $F \in \mathrm{Adm}(F, S)$, the power $q = 1$ is allowed, and the reading (A) for $(F, S)$ asks a good ring of $F$ itself.
6. Assume Proposition 3.50.7. Let $L \in \mathrm{Adm}(F, \emptyset)$, let $q$ be allowed, and assume that $K_0(L, q)$ has a good ring. Then $L \in \mathrm{Adm}(F, S')$ for each finite $S' \subseteq \mathcal{O}_\nu$. So the reading (E) for $(F, S)$ is equivalent to the reading (E) for $(F, \emptyset)$.

This statement is not in Lean. The closest Lean form of part 3 is `Singularity.HasRegularCenter.union_of_pow_mem`, which is Lemma 11.1.7. Good rings are defined in Lean (`Singularity.IsGoodRing`).

Status: parts 1 to 5 are proved in this handbook. They are elementary, and we do not claim that they are new. Part 6 has the status of Proposition 3.50.7, a result of this project with cited input, and of Lemma 3.45.6. In the wild case Proposition 3.50.7 uses Theorem 3.47.2 in case (a), which is Theorem 7.5.30, a claim with a written proof. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. If $L \in \mathrm{Adm}(F, S)$ with the model $B$, then $S \subseteq B \subseteq R = B_\mathfrak{p}$. Conversely, let $R = B_\mathfrak{p}$ be a regular center of $w$ on $L$ with $S \subseteq R$, and put $B' = B[S]$. Then $B \subseteq B' \subseteq R \subseteq \mathcal{O}_w$, and $B'$ is an affine model of $L/k$, because it is generated over $k$ by the generators of $B$ and the finite set $S$. The second paragraph of the proof of Lemma 11.1.7 uses only $A \subseteq A' \subseteq R$ and $R = A_\mathfrak{p}$. With $A = B$ and $A' = B'$ it gives that the local ring of $B'$ at the center of $w$ is $R$. So $L \in \mathrm{Adm}(F, S)$ with the model $B'$.

Part 2. A model that contains $S'$ contains $S$, and each model contains $\emptyset$.

Part 3. Let $L \in \mathrm{Adm}(F, S)$, with a model $B \supseteq S$ and the regular center $R$. Let $t \in T$, with $t^e \in k[S]$. Then $t^e \in B \subseteq R$, and $t \in F \subseteq L$, which is the fraction field of $R$. A regular local ring is integrally closed, and an element of its fraction field with a power in the ring lies in the ring (Volume 1, Corollary 1.3.13). So $t \in R$. Thus $T \subseteq R$, and part 1 gives $L \in \mathrm{Adm}(F, T)$. The other inclusion is the same proof with $S$ and $T$ exchanged. For the last claim take $T = S^q$. Each $s \in S$ has the power $s^q \in k[S^q]$, and each $s^q$ lies in $k[S]$. Also $S^q \subseteq \mathcal{O}_\nu$.

Part 4. Let $\varphi(y) = y^q$. The proof of Proposition 11.1.6, part 1, uses only that $L/F$ is finite and purely inseparable with $L^q \subseteq F$. So $\varphi$ is a ring isomorphism from $L$ onto $K_0$ with $\varphi(k) = k$, $\nu(\varphi(y)) = q\,w(y)$, $\varphi(\mathcal{O}_w) = \mathcal{O}_\nu \cap K_0$ and $\varphi(\mathfrak{m}_w) = \mathfrak{m}_\nu \cap K_0$. With these facts, the proof of Proposition 11.8.4, part 2, carries a good ring of $L$ to a good ring of $K_0$, and $\varphi^{-1}$ carries a good ring of $K_0$ back to a good ring of $L$. The proof of Proposition 11.1.6, part 2, carries a regular center of $w$ on $L$ to a regular center of $\nu$ on $K_0$, and the same proof with $\varphi^{-1}$ gives the converse. A good ring of $L$ is a property of $L$ alone. So the last claim holds.

Part 5. Part 1 with $L = F$ gives $F \in \mathrm{Adm}(F, S)$. The power $q = 1 = p^0$ is allowed, because $F^1 = F$. Then $K_0(F, 1) = F$.

Part 6. By part 4, $L$ has a good ring. The pair $(L, w)$ is in the Setting by Proposition 11.2.6 and Lemma 11.8.1, part 1. By Proposition 3.50.7, M($L$) holds, and Lemma 3.45.6 gives local uniformization of $w$ on $L$. Let $S' \subseteq \mathcal{O}_\nu$ be finite. Then $S' \subseteq \mathcal{O}_w$, and local uniformization gives an affine model $B'$ of $L/k$ with $S' \subseteq B' \subseteq \mathcal{O}_w$ and a regular local ring at the center of $w$. So $L \in \mathrm{Adm}(F, S')$. For the last claim, the reading (E) for $(F, S)$ gives the reading (E) for $(F, \emptyset)$ by part 2, and the converse is the first claim with $S' = S$. $\square$

So a special set $S$ does not help much. A set of $q$-th powers gives the same admissible fields (part 3). In the reading (A) a larger set $S$ gives a smaller set $\mathrm{Adm}(F, S)$ (part 2), so the reading (A) for one fixed $S$ can be weaker than for $S = \emptyset$. But the reading (A) for all finite $S$ together is the reading (A) for $S = \emptyset$, because $\mathrm{Adm}(F, \emptyset)$ contains each $\mathrm{Adm}(F, S)$. A set of monomials in the parameters of a regular center of $F$ makes $F$ itself admissible, and then the reading (A) asks, among other things, a good ring of $F$, that is M($F$) given Proposition 3.50.7 (part 5). The values of a finite set $S$ always generate a finitely generated subgroup of $\Gamma_F$, so a condition of this kind on $\nu(S)$ is empty. In the reading (E) the set $S$ has no role, given Proposition 3.50.7 (part 6).

### What the Frobenius descent keeps and what it loses

**Proposition 11.28.3 (what the Frobenius descent keeps and loses).** Let $(F, \nu)$ be in the Setting with the rational rank $m$, and put $\delta = \delta(F)$. Let $L \subseteq \Omega$ be a finite purely inseparable extension of $F$, let $q = p^N$ with $L^q \subseteq F$, and put $K_0 = L^q$.

1. $\Gamma_{K_0} = q\Gamma_L$, and $q\Gamma_F \subseteq \Gamma_{K_0} \subseteq \Gamma_F \subseteq \Gamma_L \subseteq \frac{1}{q}\Gamma_F$.
2. $(L, w)$, $(K_0, \nu)$ and each field $M$ with $K_0 \subseteq M \subseteq L$, with the restriction of $w$, are in the Setting with the rational rank $m$, with $\delta(M) = \delta$ and $d(M) = d(F)$. The value group of $M$ is finitely generated if and only if $\Gamma_F$ is. In particular these pairs are wild if and only if $(F, \nu)$ is wild.
3. $[L : K_0] = q^{m+1}$, so $[L : F]\,[F : K_0] = q^{m+1}$.
4. $(\Gamma_F : q\Gamma_F) = q^\delta$. Let $K_0 = M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_r = F$ be a tower with $[M_i : M_{i-1}] = p$ for each $i$. Then $r = \log_p[F : K_0]$, at most $N\delta$ steps are in case R, and at least $\log_p[F : K_0] - N\delta$ steps are in case D. If $\delta = 0$, then each step is in case D, and $\Gamma_{K_0} = \Gamma_F = \Gamma_L$.
5. The map $\varphi(y) = y^q$ is an isomorphism of valued fields from $(L, qw)$ onto $(K_0, \nu)$ over the map $\varphi|_k$ of $k$ onto $k$. The field $L$ has a good ring if and only if $K_0$ has one. HR($L$) holds if and only if HR($K_0$) holds. M($L$) holds if and only if M($K_0$) holds. The valuation $w$ has local uniformization on $L$ if and only if $\nu$ has local uniformization on $K_0$.

Lean: the equality $\Gamma_{K_0} = q\Gamma_L$ of part 1 is `Singularity.T7ClassGeneral.valueSubgroup_frobeniusField`. `Singularity.IsInT7Class.frobenius` puts $K_0$ in the class of Chapter 11. The equivalence for HR in part 5 is `Singularity.T3FrobeniusLink.hrWith_frobenius_iff`, which is Lemma 7.4.12, part 4. The rest is not in Lean.

Status: proved in this handbook, from Propositions 11.2.5 and 11.2.6, Lemma 11.8.1, Theorem 11.3.6 and Lemmas 7.4.1 and 7.4.12. The claims on HR use Lemma 7.4.12, part 4, a claim with a written proof. The claim on M uses Proposition 3.50.7, a result of this project with cited input. The rest is elementary, and we do not claim that it is new. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. For $y \in L^\times$ we have $\nu(y^q) = q\,w(y)$, so $\Gamma_{K_0} = q\Gamma_L$. Since $F \subseteq L$, we have $F^q \subseteq K_0$, so $q\Gamma_F \subseteq \Gamma_{K_0}$. The inclusions $K_0 \subseteq F \subseteq L$ give $\Gamma_{K_0} \subseteq \Gamma_F \subseteq \Gamma_L$. Finally $\Gamma_L = \frac{1}{q}\Gamma_{K_0} \subseteq \frac{1}{q}\Gamma_F$.

Part 2. By Proposition 11.2.6, $(L, w)$ is in $\mathcal{C}(m + 1, k)$ with the same rational rank, the same $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$ and the same finite generation as $(F, \nu)$. The field $L$ is finite over $K_0$, because $[L : K_0] = q^{m+1}$ by part 3. So each $M$ is a subfield of $L$ of finite index, and Proposition 11.2.5, parts 1 to 3, applied to $M \subseteq L$, gives the same properties for $(M, \nu)$. Lemma 11.8.1, part 1, puts each of these pairs in the Setting. The field $L$ is a finite extension of $F$ and of $M$, so Lemma 7.4.1, part 2, gives $d(L) = d(F)$ and $d(L) = d(M)$. The pairs are wild if and only if $\delta < m$, and $\delta$ and $m$ are the same for all of them.

Part 3. The field $L$ is a function field of transcendence degree $m + 1$ over the perfect field $k$. By (F3) of Section 7.2, $[L : L^p] = p^{m+1}$. For each $i \ge 0$ the map $y \mapsto y^{p^i}$ is an isomorphism from $L$ onto $L^{p^i}$ that maps $L^p$ onto $L^{p^{i+1}}$, so $[L^{p^i} : L^{p^{i+1}}] = p^{m+1}$. The degrees multiply in the tower $L^q \subseteq \dots \subseteq L^p \subseteq L$, so $[L : L^q] = p^{N(m+1)} = q^{m+1}$.

Part 4. The group $\Gamma_F$ is torsion free. For $0 \le i < N$ the map $\gamma \mapsto p^i\gamma$ is an isomorphism from $\Gamma_F$ onto $p^i\Gamma_F$ that maps $p\Gamma_F$ onto $p^{i+1}\Gamma_F$. So $(p^i\Gamma_F : p^{i+1}\Gamma_F) = (\Gamma_F : p\Gamma_F) = p^\delta$, and $(\Gamma_F : q\Gamma_F) = p^{N\delta} = q^\delta$. The degrees multiply in the tower, so $p^r = [F : K_0]$. By Proposition 11.2.9, part 3, and Theorem 11.3.6, part 3, each index $e_i = (\Gamma_{M_i} : \Gamma_{M_{i-1}})$ is $1$ or $p$, and the step $M_i/M_{i-1}$ is in case R if and only if $e_i = p$. The proof of Corollary 11.3.8 uses only these facts, and it shows that the number of the steps in case R is $\log_p(\Gamma_F : \Gamma_{K_0})$. By part 1, $(\Gamma_F : \Gamma_{K_0}) \le (\Gamma_F : q\Gamma_F) = q^\delta$. So at most $N\delta$ steps are in case R, and the others are in case D. If $\delta = 0$, then $\Gamma_F = p\Gamma_F = q\Gamma_F$. Part 1 gives $\Gamma_F = q\Gamma_F \subseteq \Gamma_{K_0} \subseteq \Gamma_F$, and $\Gamma_L = \frac{1}{q}\Gamma_{K_0} = \frac{1}{q}\Gamma_F = \Gamma_F$. So $(\Gamma_F : \Gamma_{K_0}) = 1$, and each step is in case D.

Part 5. The first claim is the computation in the proof of Lemma 11.28.2, part 4. The claim on good rings is Lemma 11.28.2, part 4. The fields $L$ and $K_0$ lie in $\Omega$, and $\varphi$ is the restriction of the map $\varphi_N$ of Section 7.4. Lemma 7.4.12, part 4, gives the claim on HR. Proposition 3.50.7 for $L$ and for $K_0$ turns the claim on good rings into the claim on M. For local uniformization, let $Z \subseteq \mathcal{O}_w$ be finite, and let $B$ be an affine model of $L/k$ with $Z \subseteq B \subseteq \mathcal{O}_w$ and a regular local ring at the center of $w$. The proof of Proposition 11.1.6, part 2, shows that $\varphi(B)$ is an affine model of $K_0/k$ with $\varphi(Z) \subseteq \varphi(B) \subseteq \mathcal{O}_\nu$ and a regular local ring at the center of $\nu$. Each finite subset of $\mathcal{O}_\nu \cap K_0$ is $\varphi(Z)$ for a finite $Z \subseteq \mathcal{O}_w$. The converse is the same with $\varphi^{-1}$. $\square$

So the descent itself loses nothing that we can state on one field. The valuation changes by the factor $q$, and the parameters of a good ring keep their linear independence over $\mathbb{Q}$. The residue field stays $k$, because $k$ is perfect and $\varphi(k) = k$. The set $S$ becomes $S^q$, and Lemma 11.1.7 and Lemma 11.28.2, part 3, repair this. What the descent loses is the field $F$. The field $K_0$ is a subfield of $F$, and we reach $F$ only through the tower. The steps of case R keep a good ring (Proposition 11.8.3). The steps of case D are Problem 11.9.9. Part 4 counts them, and it shows that in the wild case most steps can be of case D.

### A rational subfield of finite index

The next proposition gives the easiest source of good fields $K_0$. It needs no claim for the good ring.

**Proposition 11.28.4 (a rational subfield of finite index).** Let $(F, \nu)$ be in the Setting with the rational rank $m$. Let $y_1, \dots, y_m, u \in F$ with $y_i \ne 0$ for each $i$, such that $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$. Put $E = k(y, u)$, and assume that $F^q \subseteq E$ for a power $q = p^N$.

1. The elements $y_1, \dots, y_m, u$ are algebraically independent over $k$. The pair $(E, \nu)$ is in the Setting with the rational rank $m$, with $\delta(E) = \delta(F)$ and $d(E) = d(F)$. The extension $F/E$ is finite and purely inseparable.
2. Put $y_i' = y_i$ if $\nu(y_i) > 0$ and $y_i' = y_i^{-1}$ if $\nu(y_i) < 0$. Put $u' = u$ if $\nu(u) > 0$, $u' = u^{-1}$ if $\nu(u) < 0$, and $u' = u - c$ if $\nu(u) = 0$, where $c \in k$ is the residue of $u$. Then $R_E = k[y', u']_{(y', u')}$ is a good ring of $E$ with the parameters $(y', u')$.
3. Put $L = \{z \in \Omega : z^q \in E\}$. Then $L = k(y^{1/q}, u^{1/q})$, $F \subseteq L$, $L/F$ is finite and purely inseparable, $L^q = E$, and $L$ has a good ring.
4. Assume Proposition 3.50.7. Then $L \in \mathrm{Adm}(F, S)$ for each finite $S \subseteq \mathcal{O}_\nu$, the power $q$ is allowed, and $K_0(L, q) = E$. So the reading (E) holds for $(F, S)$, with a good ring of $K_0$ that part 2 gives explicitly.

This statement is not in Lean.

Status: parts 1 to 3 are proved in this handbook, with no claim. They are elementary, and we do not claim that they are new. Part 4 has the status of Proposition 3.50.7, through Lemma 11.28.2, part 6. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Distinct monomials $y^a$ with $a \in \mathbb{N}^m$ have the distinct values $\sum_ia_i\nu(y_i)$, so a nonzero polynomial in $y$ over $k$ has a term of least value, and its value is finite. So $y_1, \dots, y_m$ are algebraically independent over $k$. Each $z \in F$ is a root of $X^q - z^q \in E[X]$, so $F$ is algebraic and purely inseparable over $E$. The field $F$ is finitely generated over $k$, so $F/E$ is finite, and $\operatorname{trdeg}_kE = \operatorname{trdeg}_kF = m + 1$. So $u$ is transcendental over $k(y)$, and the $m + 1$ elements $y, u$ are algebraically independent. Proposition 11.2.5, parts 1 and 3, and Lemma 11.8.1, part 1, put $(E, \nu)$ in the Setting with the rational rank $m$ and $\delta(E) = \delta(F)$. Lemma 7.4.1, part 2, gives $d(E) = d(F)$.

Part 2. The values $\nu(y_i)$ are not $0$, because they are linearly independent over $\mathbb{Q}$. So $\nu(y_i') = |\nu(y_i)| > 0$. If $\nu(u) = 0$, then the residue of $u$ lies in the residue field $k$ of $(E, \nu)$, so there is $c \in k$ with $\nu(u - c) > 0$, and $u - c \ne 0$ because $u$ is transcendental over $k$. So $\nu(u') > 0$ in each case. The fields $k(y', u')$ and $k(y, u)$ are equal, so $y', u'$ are $m + 1$ algebraically independent generators of $E$. The ring $P = k[y', u']$ is a polynomial ring in $m + 1$ variables, and $\mathfrak{n} = (y', u')$ is a maximal ideal of $P$. So $R_E = P_\mathfrak{n}$ is a regular local ring of dimension $m + 1$ with the regular system of parameters $(y', u')$. It is essentially of finite type over $k$, and its fraction field is $E$. Each element of $P$ has a value at least $0$, and each element of $\mathfrak{n}$ has a positive value. An element $f \in P \setminus \mathfrak{n}$ is $f = c_0 + g$ with $c_0 \in k^\times$ and $g \in \mathfrak{n}$, so $\nu(f) = 0$, and $f$ is a unit of $\mathcal{O}_\nu$. Thus $R_E \subseteq \mathcal{O}_\nu$, and the maximal ideal $\mathfrak{n}R_E$ lies in $\mathfrak{m}_\nu$. So $\nu$ dominates $R_E$. The values $\nu(y_i') = \pm\nu(y_i)$ are linearly independent over $\mathbb{Q}$. By Definition 3.50.1, $R_E$ is a good ring of $E$.

Part 3. The map $z \mapsto z^q$ is an injective ring homomorphism of $\Omega$, so $L$ is a subfield of $\Omega$, and it contains $k$ because $k$ is perfect. It contains $y^{1/q}$ and $u^{1/q}$. Conversely, let $z \in L$, and write $z^q = f(y, u)/g(y, u)$ with polynomials $f, g$ over $k$ and $g(y, u) \ne 0$. Let $f^{(q)}$ and $g^{(q)}$ be the polynomials whose coefficients are the $q$-th roots in $k$ of the coefficients of $f$ and $g$. Then $f^{(q)}(y^{1/q}, u^{1/q})^q = f(y, u)$, and the same holds for $g$. By the uniqueness of $q$-th roots in $\Omega$, $z = f^{(q)}(y^{1/q}, u^{1/q})/g^{(q)}(y^{1/q}, u^{1/q})$. So $L = k(y^{1/q}, u^{1/q})$, and $L^q = E$. Since $F^q \subseteq E$, we have $F \subseteq L$. The field $L$ is finitely generated over $k$ and algebraic over $F$, so $L/F$ is finite, and it is purely inseparable because $L^q \subseteq F$. Part 2 gives a good ring of $E = L^q$, and Lemma 11.28.2, part 4, gives a good ring of $L$.

Part 4. The power $q$ is allowed, because $L^q = E \subseteq F$. By part 3, $K_0(L, q) = E$ has a good ring. The pair $(L, w)$ is in the Setting (Proposition 11.28.3, part 2). So Lemma 11.28.2, part 6, applies with $\mathrm{Adm}(F, \emptyset)$ replaced by the set of all finite purely inseparable extensions: its proof uses only the good ring of $K_0$. It gives $L \in \mathrm{Adm}(F, S)$. $\square$

So the reading (E) holds for each field that has a rational subfield $k(y, u)$ of the form above that contains some $F^q$. Such fields need not satisfy any known case of M. Let $F = k(x_1, x_2, x_3, t)$ be the field of Example 11.9.11, let $a \in F \setminus F^p$, and put $F' = F(a^{1/p})$. Then $F'^p = F^p(a) \subseteq F$, so $F'$ has the rational subfield $E = F$ with $y = x$ and $u = t$. For a general $a$ the property M($F'$) is open (Example 11.9.11). For some $a$ the field $F'$ is rational again, and then M($F'$) is known (Example 11.28.12).

### The Frobenius tower of Chapter 7

Theorem 11.1.5 gives a regular center on some field $L$, and it says nothing more on $L$. Chapter 7 uses a stronger form of the theorem of Temkin, through Theorem 7.4.19, and it gives HR on an explicit field $L$. HR is M (Theorem 7.1.3, part 3). This is the link between the theorem of Temkin and the property M that the next theorem uses. We recall the notation of Section 7.4. Let $x \in F^m$ be admissible for $F$ with $t$: the values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$, and $(x, t)$ is a $p$-basis of $F$. For $N \ge 0$ and $q = p^N$ put $F_N = F(x^{1/q})$ and $E_N = F^q(x)$.

**Theorem 11.28.5 (a good ring of $K_0$ from Chapter 7).** Let $(F, \nu)$ be in the Setting with the rational rank $m$. By Proposition 7.4.23, part 2, there is a family $x$ that is admissible for $F$ with some $t$.

1. For each $N \ge 0$, the field $F_N$ is a finite purely inseparable extension of $F$, the power $q = p^N$ satisfies $F_N^q = E_N$, and $F^q \subseteq E_N \subseteq F$. Also $[F_N : F] = q^m$ and $[F : E_N] = q$.
2. There is $n_0 \ge 0$ such that for each $N \ge n_0$, HR($F_N$) and HR($E_N$) hold, the fields $F_N$ and $E_N$ have good rings, M($F_N$) and M($E_N$) hold, and $F_N \in \mathrm{Adm}(F, S)$ for each finite $S \subseteq \mathcal{O}_\nu$. If $d(F) \le m$, then $n_0 = 0$ works, and M($F$) holds.
3. For $j \ge 1$ we have $E_{j-1} = E_j(t^{p^{j-1}})$, with $t^{p^{j-1}} \notin E_j$ and $[E_{j-1} : E_j] = p$. So $E_N \subsetneq E_{N-1} \subsetneq \dots \subsetneq E_0 = F$ is a tower of steps of degree $p$ as in Proposition 11.1.6, part 3, with $M_i = E_{N-i}$, $b_i = t^{p^{N-i}}$ and $a_i = t^{p^{N-i+1}} \in M_{i-1} \setminus M_{i-1}^p$.

Lean: the field $F_N$ and HR for $F_N$ and $E_N$ in the case $d = m + 1$ are `Singularity.T3BaseChangeSplit.hrWith_fieldFn_of_temkin` and `Singularity.T3PerturbDischarged.hrWith_fieldFn_of_temkin`, with the theorem of Temkin and the theorem of Knaf and Kuhlmann as named hypotheses. The shift of the tower is `Singularity.T3TowerShift.hrWith_of_hrWith_shift`. The admissible family is `Singularity.T3InseparableBase.exists_isAdmissibleWith`, and the links of part 3 are `Singularity.T3InseparableBase.towerField_link`. The good rings and M of part 2 are not in Lean in this form.

Status: a claim, with a written proof. Part 1 uses Lemma 7.4.21, part 1, for the degrees, and part 3 is Lemma 7.4.21, part 2. Both are claims with a written proof. Part 2 rests on Theorem 7.4.19, a claim with a written proof that quotes [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4], on Theorem 7.3.12 for $d \le m$, a claim with a written proof, and on Proposition 3.50.7 and Lemma 3.45.6, results of this project with cited input. In the wild case Proposition 3.50.7 uses Theorem 7.5.30, a claim with a written proof. The existence of $x$ is Proposition 7.4.23, part 2, a claim with a written proof. The assembly here is new. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Put $u = x^{1/q} \in \Omega^m$. Then $u_i^q = x_i \in F$, so $F_N = F(u)$ is finite and purely inseparable over $F$. Since $F_N = F(u)$, we have $F_N^q = F^q(u^q) = F^q(x) = E_N$. Clearly $F^q \subseteq E_N \subseteq F$. The family $x$ is admissible, so $F | k(x)$ is separable (Section 7.4), and Lemma 7.4.21, part 1, gives $[E_{j-1} : E_j] = p$ for $1 \le j \le N$. The degrees multiply, so $[F : E_N] = p^N = q$. By Proposition 11.28.3, part 3, with $L = F_N$, we have $[F_N : E_N] = q^{m+1}$, so $[F_N : F] = q^m$.

Part 2. By Theorem 7.4.19 there is $n_0$ such that HR($F_N$) and HR($E_N$) hold for each $N \ge n_0$, and $n_0 = 0$ works if $d \le m$. Let $N \ge n_0$. By Lemma 7.4.12, part 1, $F_N$ and $E_N$ are in the Setting. By Lemma 7.4.12, part 3, HR($F_N$) with some $(y, t')$ means that the values of $y$ are linearly independent over $\mathbb{Q}$ and $k(y, t') \subseteq F_N \subseteq k(y, t')^h$. This is statement 3 of Proposition 3.50.7 for $F_N$. So M($F_N$) holds and $F_N$ has a good ring. The same holds for $E_N$. Lemma 3.45.6 gives local uniformization of $w$ on $F_N$. Let $S \subseteq \mathcal{O}_\nu$ be finite. Then $S \subseteq \mathcal{O}_w$, and local uniformization gives a model $B$ of $F_N/k$ with $S \subseteq B \subseteq \mathcal{O}_w$ and a regular local ring at the center of $w$. So $F_N \in \mathrm{Adm}(F, S)$. If $d \le m$, take $N = 0$: then $F_0 = F$, and M($F$) holds.

Part 3. This is Lemma 7.4.21, part 2. If $a_i = c^p$ with $c \in M_{i-1}$, then $b_i = c$ by the injectivity of the Frobenius map, which is false because $b_i = t^{p^{N-i}} \notin E_{N-i+1} = M_{i-1}$. So $a_i \notin M_{i-1}^p$. $\square$

**Corollary 11.28.6 (Problem 11.9.8 in the form that Proposition 11.8.5 uses).** Let $(F, \nu)$ be in the Setting, and let $S \subseteq \mathcal{O}_\nu$ be finite. Let $x$, $t$ and $n_0$ be as in Theorem 11.28.5, let $N \ge n_0$, and put $q = p^N$.

1. The field $L = F_N$ lies in $\mathrm{Adm}(F, S)$, the power $q$ is allowed, and $K_0 = L^q = E_N$ has a good ring. So the reading (E) of Problem 11.9.8 holds for $(F, S)$, for each wild pair with $m \ge 3$ and also for the tame pairs.
2. The data $L = F_N$, $w$, $q$ and the tower of Theorem 11.28.5, part 3, satisfy the conclusions of Theorem 11.1.5 and of Proposition 11.1.6. So Proposition 11.8.5 applies to them. If T7$^{\mathrm{M}}$ holds in a set of pairs that contains each $(E_j, \nu)$ with $0 \le j \le N$, then M($F$) holds, and $\nu$ has local uniformization.
3. If M($F$) holds, then the reading (E) holds for $(F, S)$ with $L = F$ and $q = 1$.

This statement is not in Lean.

Status: a claim, with the status of Theorem 11.28.5. Part 3 has the status of Proposition 3.50.7 and Lemma 3.45.6. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1 is Theorem 11.28.5, parts 1 and 2. Part 2. Theorem 11.28.5, part 2, gives the affine model $B$ of Theorem 11.1.5 for $L = F_N$ and the set $S$. The proof of Proposition 11.1.6 works for each allowed power and each tower of steps of degree $p$ from $K_0$ to $F$, so parts 1 to 4 of Proposition 11.1.6 hold with $q = p^N$, $K_0 = E_N$ and the tower of Theorem 11.28.5, part 3. The proof of Proposition 11.8.5, part 3, uses only these parts and a good ring of $K_0$. Part 3. By Lemma 3.45.6, M($F$) gives local uniformization of $\nu$ on $F$, so $F \in \mathrm{Adm}(F, S)$. The power $1$ is allowed, and $K_0(F, 1) = F$ has a good ring by Proposition 3.50.7. $\square$

So, given the claims of Chapter 7, Problem 11.9.8 in the form that Proposition 11.8.5 and the chain of Section 2.8 use is not an independent open problem. This form is the reading (E). The literal reading (A) is not touched by Corollary 11.28.6. The theorem of Temkin in the form of Theorem 11.1.5 gives only a regular center. The stronger form inside Theorem 7.4.19 gives HR on the explicit field $F_N$, and HR is M. Corollary 11.28.6 does not give M($F$). The good ring sits on the subfield $E_N$, and the climb from $E_N$ to $F$ passes through steps of case D (Example 11.28.13).

### The reading (A)

**Theorem 11.28.7 (the reading (A) is the regular-center form of M).** Let $m \ge 1$. These statements are equivalent.

(a) The reading (A) of Problem 11.9.8 holds for each pair $(F, \nu)$ of $\mathcal{W}_m$ and each finite $S \subseteq \mathcal{O}_\nu$.

(b) The reading (A) holds for each pair of $\mathcal{W}_m$ and $S = \emptyset$.

(c) RM($m$): each pair of $\mathcal{W}_m$ on which $\nu$ has a regular center has a good ring.

Assume Proposition 3.50.7. Then they are also equivalent to this statement.

(d) M($E$) holds for each pair $(E, \nu)$ of $\mathcal{W}_m$ on which $\nu$ has a regular center.

This statement is not in Lean.

Status: the equivalence of (a), (b) and (c) is proved in this handbook, with no claim. It is elementary once Lemma 11.28.2 is given. The equivalence with (d) has the status of Proposition 3.50.7. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* (a) gives (b), because $\emptyset$ is a finite subset of $\mathcal{O}_\nu$.

(b) gives (c). Let $(E, \nu)$ be in $\mathcal{W}_m$, with a regular center $R$. Take $F = E$ and $S = \emptyset$. By Lemma 11.28.2, part 1, $E \in \mathrm{Adm}(E, \emptyset)$, and the power $q = 1$ is allowed. The reading (A) for $(E, \emptyset)$ gives a good ring of $K_0(E, 1) = E$.

(c) gives (a). Let $(F, \nu)$ be in $\mathcal{W}_m$, let $S \subseteq \mathcal{O}_\nu$ be finite, let $L \in \mathrm{Adm}(F, S)$, and let $q$ be allowed. By Proposition 11.28.3, part 2, $(L, w)$ is in $\mathcal{W}_m$. By the definition of $\mathrm{Adm}(F, S)$, $w$ has a regular center on $L$. RM($m$) gives a good ring of $L$, and Lemma 11.28.2, part 4, gives a good ring of $K_0(L, q)$.

(c) and (d) are equivalent by Proposition 3.50.7, statements 1 and 2. $\square$

RM($m$) holds for $m \le 2$, because each pair of the Setting with $m \le 2$ has a good ring (Theorem 11.8.8, part 2). For the tame pairs of the cell 4, each pair has a good ring with the standing of Theorem 5.1.1, by Theorem 11.12.2, part 1. So the analogue of RM($m$) holds there. For $m \ge 3$ the statement RM($m$) is open. It asks that the theorem of Temkin, which gives only a regular center, can always be improved to a good ring on the same field.

### The wild fields and Problem 11.9.9

**Theorem 11.28.8 (the good rings of $\mathcal{W}_m$ and Problem 11.9.9).** Let $m \ge 3$. Consider these statements.

(i) Each pair of $\mathcal{W}_m$ has a good ring.

(ii) Problem 11.9.9 holds for $\mathcal{W}_m$: for each $(E, \nu) \in \mathcal{W}_m$ with a good ring and each $a \in E \setminus E^p$ such that the step $E(a^{1/p})/E$ is in case D, the field $E(a^{1/p})$ has a good ring.

(iii) For each $(E, \nu) \in \mathcal{W}_m$ with a good ring and each $a \in E \setminus E^p$, the field $E(a^{1/p})$ has a good ring.

(iv) RM($m$) holds, and $\nu$ has a regular center on each pair of $\mathcal{W}_m$.

Then:

1. (i) and (iv) are equivalent, (i) gives (iii), and (iii) gives (ii).
2. (ii) gives (iii).
3. Given the claims of Theorem 11.28.5 and Proposition 11.8.3, (ii) gives (i). So the four statements are equivalent.
4. Given Proposition 3.50.7, (i) is M($F$) for each $(F, \nu) \in \mathcal{W}_m$, and (iii) is T7$^{\mathrm{M}}$ in $\mathcal{W}_m$.

This statement is not in Lean. The equivalence of T7$^{\mathrm{M}}$ with its case D is `Singularity.T7RadicalStepM.propertyMPthRootStep_iff_defect` (Theorem 11.8.7, tamnd/singularity-lean#1128), with no open Prop.

Status: part 1 is proved in this handbook, with no claim. Part 2 has the status of Proposition 11.8.3, a result of this project with cited input. Proposition 11.8.3 rests on Proposition 3.50.7, and for these wild fields Proposition 3.50.7 uses Theorem 3.47.2 in case (a), which is Theorem 7.5.30, a claim with a written proof. Part 3 is a claim, with the status of Theorem 11.28.5 and Proposition 11.8.3. Part 4 has the status of Proposition 3.50.7, and so also rests on Theorem 7.5.30. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Let $R$ be a good ring of $(F, \nu) \in \mathcal{W}_m$. It is essentially of finite type over $k$, so $R = B_\mathfrak{p}$ for a finitely generated $k$-algebra $B \subseteq R$ and a prime $\mathfrak{p}$ of $B$. The fraction field of $B$ is $F$, so $B$ is an affine model of $F/k$, and $B \subseteq R \subseteq \mathcal{O}_\nu$. Since $\nu$ dominates $R$, the center $\mathfrak{m}_\nu \cap B$ is $\mathfrak{m}_R \cap B = \mathfrak{p}$. So $R$ is a regular center of $\nu$ on $F$. Thus (i) gives the second half of (iv), and it gives RM($m$) trivially. Conversely, (iv) gives (i) by RM($m$). Next, let $E$ and $a$ be as in (iii). By Lemma 11.8.1, part 4, $E(a^{1/p})$ is in the Setting with $\delta(E(a^{1/p})) = \delta(E) < m$, so it lies in $\mathcal{W}_m$, and (i) gives it a good ring. Finally (ii) is a part of (iii).

Part 2. Let $E$ and $a$ be as in (iii). If the step is in case D, (ii) applies. If it is in case R, Proposition 11.8.3 gives a good ring of $E(a^{1/p})$.

Part 3. Let $(F, \nu) \in \mathcal{W}_m$. Theorem 11.28.5 gives an admissible $x$ with $t$, a power $q = p^N$ and a good ring of $E_N$. Each $E_j$ with $0 \le j \le N$ is a subfield of $F$ of finite index, so it lies in $\mathcal{W}_m$ by Proposition 11.2.5, parts 1 and 3, and Lemma 11.8.1, part 1. We show by descending induction on $j$ that $E_j$ has a good ring. For $j = N$ this is given. Let $1 \le j \le N$, and assume that $E_j$ has a good ring. By Theorem 11.28.5, part 3, $E_{j-1} = E_j(a^{1/p})$ with $a = t^{p^j} \in E_j \setminus E_j^p$. By part 2, which uses (ii), $E_{j-1}$ has a good ring. For $j = 1$ we get a good ring of $E_0 = F$.

Part 4. Proposition 3.50.7 turns good rings into M. Statement (i) is then M($F$) for each $(F, \nu) \in \mathcal{W}_m$. Statement (iii) is then T7$^{\mathrm{M}}$ in the set $c = \mathcal{W}_m$, that is, statement 1 of Theorem 11.8.7 for $c$, and $c$ is closed under steps by Lemma 11.8.1, part 4. In the same way (ii) is statement 2 of Theorem 11.8.7 for $c$. $\square$

So, given the claims, the half on M of T3($m$) for the wild fields, the reading (A) of Problem 11.9.8 together with a regular center on each wild field, and Problem 11.9.9 are one problem. It was open when this section was written, and Theorem 7.14.1, part 1, now solves it, since it gives M on each wild field. The reading (A) alone, that is RM($m$), follows from Problem 11.9.9. Before Section 7.14 we did not know whether RM($m$) gives Problem 11.9.9. RM($m$) would need a regular center on the field $E(a^{1/p})$, and no result before Section 7.14 gives one.

### One immediate link

The proof of Theorem 11.28.8, part 3, uses Problem 11.9.9 only for the links of a Frobenius tower. A link that adds a new value is in case R, and Proposition 11.8.3 treats it. So only the immediate links remain. This gives a sharper form of the open problem.

**Problem 11.28.9 (one immediate link of a Frobenius tower).** Let $(F, \nu)$ be in $\mathcal{W}_3$ with $d(F) = 4$. Let $x$ be admissible for $F$ with $t$, and let $E_j = F^{p^j}(x)$ for $j \ge 0$. Let $j \ge 1$, assume that $E_j$ has a good ring, and assume that the link $E_{j-1} = E_j(t^{p^{j-1}})$ is immediate, that is, $\Gamma_{E_{j-1}} = \Gamma_{E_j}$. Show that $E_{j-1}$ has a good ring.

Status: solved by Theorem 7.14.1, part 1. The field $E_{j-1}$ is a subfield of $F$ of finite index, so it lies in $\mathcal{W}_3$ (Proposition 11.2.5, parts 1 and 3, as in the proof of Theorem 11.28.10, part 1). Theorem 7.14.1, part 1, gives M($E_{j-1}$), and Proposition 3.50.7, a result of this project with cited input, turns M($E_{j-1}$) into a good ring of $E_{j-1}$. The hypotheses that $E_j$ has a good ring and that the link is immediate are not needed. Theorem 7.14.1 is a result of this project with a complete written proof. The proof is new, it is not yet in a journal, and no outside expert has read it. The problem was open when this section was written, and we keep its statement as it was. This statement is not in Lean.

Given Proposition 3.50.7, a good ring is HR, and Proposition 7.4.30, part 2, says that the conclusion is equivalent to $t^{p^j} \in \mathcal{G}(\hat E_j)$: the element $t^{p^j}$ is good in the rational complete field $\hat E_j$. Since the link is immediate, Proposition 7.4.30, part 4, shows that the distance $\operatorname{dist}(t^{p^j}, \hat E_j^p)$ is finite and not attained. We write Problem 11.28.9 with $m$ in place of $3$ and $d(F) = m + 1$ for the same statement with the rational rank $m$.

**Theorem 11.28.10 (Problem 11.28.9 is Problem 11.9.9).** Let $m \ge 3$.

1. If Problem 11.9.9 holds for $\mathcal{W}_m$, then Problem 11.28.9 holds with $m$ in place of $3$, for all data.
2. Given the claims of Theorem 11.28.5, Corollary 7.3.14 and Proposition 11.8.3, if Problem 11.28.9 holds with $m$ in place of $3$ for all data, then each pair of $\mathcal{W}_m$ has a good ring, and Problem 11.9.9 holds for $\mathcal{W}_m$.
3. Given Proposition 3.50.7, (UP$_m$) gives Problem 11.28.9 with $m$ in place of $3$, for all data.

So, given the claims, Problem 11.28.9 for all data with $m = 3$ is equivalent to Problem 11.9.9 with $m = 3$, to M($F$) for each pair of $\mathcal{W}_3$, and to the reading (A) of Problem 11.9.8 with a regular center on each pair of $\mathcal{W}_3$.

This statement is not in Lean.

Status: part 1 has the status of Lemma 7.4.21, part 2, a claim with a written proof. Part 2 is a claim, with the status of Theorem 11.28.5, Corollary 7.3.14 and Proposition 11.8.3. For these wild fields Corollary 7.3.14 and Proposition 11.8.3 rest on Proposition 3.50.7 and so on Theorem 7.5.30, a claim with a written proof. Part 3 has the status of Corollary 7.4.31 and Proposition 3.50.7, claims and results of this project with cited input. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Let $F$, $x$, $t$ and $j$ be as in Problem 11.28.9. The field $E_j$ is a subfield of $F$ of finite index, so it lies in $\mathcal{W}_m$ (Proposition 11.2.5, parts 1 and 3). By Lemma 7.4.21, part 2, $E_{j-1} = E_j(a^{1/p})$ with $a = t^{p^j}$, and $a \notin E_j^p$ as in the proof of Theorem 11.28.5, part 3. The link is immediate, so by Theorem 11.3.6, part 3, the step is in case D. Problem 11.9.9 for $E = E_j$ gives a good ring of $E_{j-1}$.

Part 2. Let $(F, \nu) \in \mathcal{W}_m$. By Section 7.2, $d(F) \le m + 1$. If $d(F) \le m$, then Theorem 7.3.12 and Corollary 7.3.14 give a good ring of $F$. Let $d(F) = m + 1$. Theorem 11.28.5 gives $x$, $t$, $N$ and a good ring of $E_N$. We go down the tower as in the proof of Theorem 11.28.8, part 3. Let $E_j$ have a good ring. By Proposition 7.4.30, part 4, the index $(\Gamma_{E_{j-1}} : \Gamma_{E_j})$ is $1$ or $p$. If it is $p$, then the step is in case R by Theorem 11.3.6, part 3, and Proposition 11.8.3 gives a good ring of $E_{j-1}$. If it is $1$, Problem 11.28.9 gives a good ring of $E_{j-1}$. So $F = E_0$ has a good ring. This is statement (i) of Theorem 11.28.8, and part 1 of that theorem gives Problem 11.9.9 for $\mathcal{W}_m$.

Part 3. By Proposition 3.50.7, a good ring of $E_j$ gives HR($E_j$), and HR($E_{j-1}$) gives a good ring of $E_{j-1}$. By Lemma 7.4.12, part 1, $d(E_j) = d(F) = m + 1$. Statement 2 of Corollary 7.4.31, which (UP$_m$) gives, applies with $L = E_j$ and $w = t^{p^{j-1}}$. It gives HR($E_{j-1}$). $\square$

**Corollary 11.28.11 (the open statements of this section).** Let $m \ge 3$.

1. Given the claims of Theorem 11.28.5, the reading (E) of Problem 11.9.8 holds for each pair of the Setting and each finite $S$. It is not an independent open problem.
2. The reading (A) of Problem 11.9.8 for $\mathcal{W}_m$, which is the literal reading, is RM($m$), with no claim. It was open when this section was written. Theorem 7.14.1, part 1, solves it: it gives M on each pair of $\mathcal{W}_m$, and Proposition 3.50.7 gives a good ring. Given the claims of Theorem 11.28.5 and Proposition 11.8.3, it follows from Problem 11.9.9 for $\mathcal{W}_m$.
3. Given the claims, M($F$) for each pair of $\mathcal{W}_m$, Problem 11.9.9 for $\mathcal{W}_m$, T7$^{\mathrm{M}}$ in $\mathcal{W}_m$ and Problem 11.28.9 with this $m$ for all data are equivalent.
4. Given the claims, (UP$_m$) gives all of these statements (Theorem 7.1.3, parts 2 and 3, and Theorem 11.28.10, part 3). Hypotheses H1, H2, H3 and H5 give (UP$_m$) (Theorem 7.12.7).

This statement is not in Lean.

Status: a summary of Corollary 11.28.6 and Theorems 11.28.7, 11.28.8 and 11.28.10, with their status. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1 is Corollary 11.28.6, part 1. Part 2 is Theorem 11.28.7 and Theorem 11.28.8, parts 3 and 1, with (ii), (i) and (iv). Part 3 is Theorem 11.28.8 and Theorem 11.28.10. Part 4: Theorem 7.1.3, part 2, gives HR($F$) for each $F$ in the Setting with the rational rank $m$, and part 3 gives M($F$), which is statement (i) of Theorem 11.28.8 by Proposition 3.50.7. $\square$

When this section was written, a small and explicit open statement after it was Problem 11.28.9 for one field $F$ of $\mathcal{W}_3$ with $d(F) = 4$, one admissible family $x$ and one index $j$. In the terms of Chapter 7 it asks whether the explicit element $t^{p^j}$ is good in the explicit rational complete field $\hat E_j$. It is a case of Problem 11.9.9 with $m = 3$ and $d = 4$. It is also an instance of (UP$_3$), and Corollary 7.4.31 shows that the top links of such towers already contain each instance of (UP$_3$). It is not a case of Problem 11.9.8. For Problem 11.9.8 in the reading (A) the smallest open statement stays that of Section 11.9: M($L$), or a good ring of $L$, for one wild field $L$ with $m = 3$ and $d(L) = 4$ on which $w$ has a regular center. This is RM($3$) for one field. Given the claims, Problem 11.9.9 for $\mathcal{W}_3$ would give it (Theorem 11.28.8, parts 3 and 1). We do not know that one instance of Problem 11.28.9 gives it. Theorem 7.14.1, part 1, has since solved Problems 11.9.8, 11.9.9 and 11.28.9, since it gives M on each wild field of the Setting.

### Examples

**Example 11.28.12 (Example 11.9.11 again: the choice of $L$ matters).** Let $m = 3$, and let $F = k(x_1, x_2, x_3, t)$ be the field of Corollary 6.10.17, a claim with a written proof. So $\nu(x_1) = 1$, $\nu(x_i) = \gamma_i$ for $i = 2, 3$, $\nu(t) = -1/p$, $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$, $\delta(F) = 2$ and $d(F) = 4$. Let $a = x_1 + t^px_2$ and $F' = F(b)$ with $b^p = a$.

1. $a \notin F^p$, so $[F' : F] = p$, and $(F', \nu) \in \mathcal{W}_3$ with $d(F') = 4$.
2. With $E = F$, Proposition 11.28.4 gives $L_A = k(x^{1/p}, t^{1/p}) \supseteq F'$, the allowed power $q = p$ and $K_0 = L_A^p = F$. Its good ring $k[x_1, x_2', x_3', t^{-1}]_{(x_1, x_2', x_3', t^{-1})}$, with $x_i' = x_i^{\pm1}$ such that $\nu(x_i') > 0$, needs no claim beyond Corollary 6.10.17. The tower from $K_0$ to $F'$ has one step, $F \subseteq F'$.
3. The field $L_B = k(x^{1/p}, t)$ contains $F'$, because $b = x_1^{1/p} + t\,x_2^{1/p}$. The power $p$ is allowed, and $L_B^p = k(x, t^p)$. This rational field has a good ring by Proposition 11.28.4, part 2. The tower from $K_0 = k(x, t^p)$ to $F'$ has two steps, $k(x, t^p) \subsetneq F \subsetneq F'$, and the first step is in case D.
4. The family $x$ is not admissible for $F'$.
5. $F' = k(b, x_2, x_3, t)$ is a rational function field, $\nu(b) = \min(1, \gamma_2 - 1)/p$, and the values $\nu(b)$, $\gamma_2$, $\gamma_3$ are linearly independent over $\mathbb{Q}$. So $F'$ has a good ring by Proposition 11.28.4, part 2, with $E = F'$, $y = (b, x_2, x_3)$, $u = t$ and $q = 1$. This needs no claim beyond Corollary 6.10.17. If $\gamma_2 < 2$, then $\nu(b) \notin \Gamma_F$, and the step $F \subseteq F'$ is in case R.

Given Proposition 3.50.7, M($F'$) holds, and $L_A$, $L_B$ and $L_C = F'$ lie in $\mathrm{Adm}(F', S)$ for each $S$. With $L_C$ the power $q = 1$ is allowed, $K_0 = F'$, and the tower has no step. So the three choices of $L$ give towers with $1$, $2$ and $0$ steps. The step $F \subseteq F'$ is no obstacle here, because its upper field $F'$ is rational. For a general $a \in F \setminus F^p$ the field $F(a^{1/p})$ need not be rational, and M($F(a^{1/p})$) is open (Example 11.9.11). Part 2 holds for each $a \in F \setminus F^p$, and part 3 holds for each such $a$ in $k(x, t^p)$, with the same proofs except the formula for $b$.

*Proof.* Part 1. The field $F$ is a rational function field in $x_1, x_2, x_3, t$, so $(x_1, x_2, x_3, t)$ is a $p$-basis of $F$ by (F3). The element $a = x_1 + t^p\cdot x_2$ has the nonzero coefficient $1$ at the monomial $x_1$ and the coefficient $t^p$ at the monomial $x_2$ in the basis of the monomials of the $p$-basis over $F^p$. So $a \notin F^p$, and $[F' : F] = p$ by Lemma 11.3.1, part 1. Lemma 11.8.1, part 4, puts $F'$ in the Setting with $\delta(F') = 2 < 3$, and Lemma 7.4.1, part 2, gives $d(F') = 4$.

Part 2. We have $F'^p = F^p(a) \subseteq F$. Proposition 11.28.4 with $y = x$, $u = t$, $q = p$ and the field $F'$ in place of $F$ applies, with $E = F$. Its part 3 gives $L_A = k(x^{1/p}, t^{1/p})$, and $L_A \supseteq F'$. The values $\nu(x_1) = 1$, $\gamma_2$ and $\gamma_3$ are linearly independent over $\mathbb{Q}$, and $\nu(t) = -1/p < 0$, so part 2 of the proposition gives the good ring with $u' = t^{-1}$.

Part 3. In characteristic $p$, $(x_1^{1/p} + t\,x_2^{1/p})^p = x_1 + t^px_2 = a$. So $b = x_1^{1/p} + t\,x_2^{1/p} \in L_B$, and $F' = F(b) \subseteq L_B$. Also $L_B^p = k(x, t^p) \subseteq F \subseteq F'$, so $p$ is allowed. The field $k(x, t^p)$ is a rational function field in $x$ and $t^p$, and the values of $x$ are linearly independent over $\mathbb{Q}$, so Proposition 11.28.4, part 2, gives its good ring. We have $[F : k(x, t^p)] = p$. The group $\Gamma_{k(x, t^p)}$ contains $\nu(x_1) = 1$, $\gamma_2$, $\gamma_3$ and $p\Gamma_F = \mathbb{Z}[1/p] \oplus p\mathbb{Z}\gamma_2 \oplus p\mathbb{Z}\gamma_3$. So it contains $\Gamma_F$, and the step $k(x, t^p) \subseteq F$ is immediate. By Theorem 11.3.6, part 3, it is in case D.

Part 4. If $x$ were admissible for $F'$, Lemma 7.4.21, part 1, would give $[F' : F'^p(x)] = p$. But $F'^p(x) = F^p(a, x) = k(x, t^p)$, because $a \in k(x, t^p)$. So $[F' : F'^p(x)] = [F' : F]\,[F : k(x, t^p)] = p^2$.

Part 5. We have $x_1 = b^p - t^px_2 \in k(b, x_2, x_3, t)$, so $F' = F(b) = k(x_1, x_2, x_3, t, b) = k(b, x_2, x_3, t)$. The field $F'$ has the transcendence degree $4$ over $k$, so the four generators $b, x_2, x_3, t$ are algebraically independent. The values $\nu(x_1) = 1$ and $\nu(t^px_2) = \gamma_2 - 1$ are distinct, because $1$ and $\gamma_2$ are linearly independent over $\mathbb{Q}$. So $\nu(a) = \min(1, \gamma_2 - 1)$ and $\nu(b) = \nu(a)/p$. In both cases $\nu(b)$ is $1/p$ or $(\gamma_2 - 1)/p$, and the elements $\nu(b)$, $\gamma_2$, $\gamma_3$ span the same space over $\mathbb{Q}$ as $1$, $\gamma_2$, $\gamma_3$, which has the dimension $3$. So they are linearly independent over $\mathbb{Q}$. The pair $(F', \nu)$ is in the Setting with $m = 3$ by part 1, and $F'^1 \subseteq F'$. Proposition 11.28.4, part 2, gives the good ring. If $\gamma_2 < 2$, then $\nu(b) = -1/p + \gamma_2/p$. An element of $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$ has an integer coefficient at $\gamma_2$, because $1$, $\gamma_2$, $\gamma_3$ are linearly independent over $\mathbb{Q}$. So $\nu(b) \notin \Gamma_F$, the index $(\Gamma_{F'} : \Gamma_F)$ is $p$, and Theorem 11.3.6, part 3, puts the step in case R. $\square$

In part 3 the first step $k(x, t^p) \subseteq F$ is in case D, but its upper field $F$ has a good ring anyway, because it is rational. In the same way the step $F \subseteq F'$ has the rational upper field $F'$ (part 5). So a case D step in the tower of a chosen $L$ need not be a real obstacle. It shows that the count of Proposition 11.28.3, part 4, depends on $L$, and that a good choice of $L$ avoids steps.

**Example 11.28.13 (the descent can create steps of case D).** Let $F = k(x, t)$ be the field of Example 7.4.24. So $m = 1$, $\nu(x) = 1$, $\nu(t) = -1/p$, $\Gamma_F = \mathbb{Z}[1/p]$, $\delta(F) = 0$ and $d(F) = 2$. The pair is wild, because $\delta(F) < m$. The family $x$ is admissible with $t$. Let $N \ge 1$ and $q = p^N$.

1. $F_N = k(x^{1/q}, t)$ and $E_N = k(x, t^q)$. Both are rational function fields with good rings, and $[F_N : F] = [F : E_N] = q$.
2. $\Gamma_{F_N} = \Gamma_F = \Gamma_{E_N} = \mathbb{Z}[1/p]$. Each of the $N$ steps of the tower $E_N \subsetneq \dots \subsetneq E_0 = F$ is in case D.
3. With $L = F$ and $q = 1$ the tower has no step.

*Proof.* Part 1. $F_N = F(x^{1/q}) = k(x^{1/q}, t)$, and $E_N = F^q(x) = k(x^q, t^q)(x) = k(x, t^q)$. Both are rational function fields in two variables, and $\nu(x^{1/q}) = 1/q \ne 0$ and $\nu(x) = 1 \ne 0$. So Proposition 11.28.4, part 2, gives good rings. The degrees are those of Theorem 11.28.5, part 1, with $m = 1$. Part 2. $\delta(F) = 0$, so Proposition 11.28.3, part 4, applied with $L = F_N$, gives $\Gamma_{E_N} = \Gamma_F = \Gamma_{F_N}$ and the case D for each step. This is also Example 7.4.24, part 2. Part 3. $F$ is a rational function field with $\nu(x) \ne 0$, so it has a good ring by Proposition 11.28.4, part 2, and Lemma 11.28.2, part 5, applies. $\square$

The example has $m = 1$, so it is not a case of Problem 11.9.8, and M($F$) and local uniformization are known for it (Theorem 11.8.8, part 2). It shows a general point. The field $F_N$ of Theorem 11.28.5 is a safe choice, because HR holds for it when $N \ge n_0$. But it can create $N$ steps of case D that a better choice of $L$ avoids. In Example 7.4.24 each of these steps has a good ring above it, because each $E_j$ is rational. For a general wild field we do not know this, and this is Problem 11.28.9.

### Exercises

1. Let $\Gamma$ be a torsion free abelian group with $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = \delta$ finite. Show that $(\Gamma : p^N\Gamma) = p^{N\delta}$. For the field $F$ of Example 11.28.12, compute $\delta(F)$, and give the bound of Proposition 11.28.3, part 4, on the number of the steps in case R for $q = p^2$.
2. Let $(F, \nu)$ be in the Setting, and let $x, y \in \mathcal{O}_\nu$. Show that $\mathrm{Adm}(F, \{x^2, y^3\}) = \mathrm{Adm}(F, \{x, y\}) \subseteq \mathrm{Adm}(F, \{xy\})$. Hint: $(xy)^6 = (x^2)^3(y^3)^2$.
3. In Proposition 11.28.4, part 2, let $m = 2$, $\nu(y_1) = -1$, $\nu(y_2) = \sqrt{2}$ and $\nu(u) = 0$, and let the residue of $u$ be $1$. Write down the good ring $R_E$ and its parameters, and check directly that $\nu$ dominates $R_E$. Show that $k[y_1, y_2, u]_{(y_1, y_2, u)}$ is not dominated by $\nu$.
4. In Example 11.28.13, check that $[F_N : F] = q$ and $[F : E_N] = q$ with Proposition 11.28.3, part 3, and compute the number of the steps of case D in the tower from $E_N$ to $F$ with Corollary 11.3.8.
5. Let $(F, \nu)$ be in the Setting, and let $F' \subseteq \Omega$ be a finite purely inseparable extension of $F$. Show that some finite purely inseparable extension of $F$ has a good ring if and only if some finite purely inseparable extension of $F'$ has a good ring. Hint: if $F'^{q_1} \subseteq F$ and $L$ is the first extension, consider $L^{1/q_1} = \{z \in \Omega : z^{q_1} \in L\}$. Conclude with Theorem 11.28.5 that, given its claims, each field of the Setting has such an extension.
6. Let $(F, \nu)$ be in the Setting with M($F$). Show that the reading (E) of Problem 11.9.8 holds for $(F, S)$ with $L = F$ and $q = 1$, for each finite $S$. Explain why Corollary 11.28.6 does not give M($F$) for a wild field with $d(F) = m + 1$, and why Proposition 11.8.5, part 2, does not apply in Example 11.28.13.

### What this section does not prove

- It does not prove M($F$), HR($F$) or a good ring for any new wild field of interest. The good rings that it gives sit on subfields $K_0$ of $F$, on fields that were known to have them, or on rational fields with parameters of linearly independent values, such as the field $F'$ of Example 11.28.12, part 5, which is of the same kind as the fields of Example 11.9.11 with $a = t$ and of Exercise 11.9.5.
- It does not prove the reading (E) of Problem 11.9.8 with no claim. Corollary 11.28.6 rests on Theorems 7.4.19 and 7.3.12, Proposition 7.4.23 and Proposition 3.50.7, which are claims or results of this project with cited input. Only Proposition 11.28.4, parts 1 to 3, is free of claims, and it applies only to fields with a rational subfield of the right form.
- It does not prove the reading (A) or RM($m$) for any $m \ge 3$. The reading (A) is the literal reading of Problem 11.9.8. Theorem 7.14.1, part 1, solves Problem 11.9.8 as stated (see Problem 11.9.8). The reading (E), which Corollary 11.28.6 gives, is weaker, and it gives M($F$) for no new field. It does not show that RM($m$) gives Problem 11.9.9.
- It does not prove Problem 11.9.9, Problem 11.28.9 or (UP$_3$). Theorem 7.14.1 solves all three (see Problems 11.9.9 and 11.28.9). It does not decide the case of the step $F \subseteq F'$ in Example 11.28.12 when $\gamma_2 > 2$. The example does not need it, because $F'$ is rational. Problem 11.28.9 is a case of Problem 11.9.9. It is not a new smallest open statement for Problem 11.9.8.
- It gives no new case of local uniformization. Local uniformization for the wild pairs with $m \ge 3$ was open in general before Section 7.14. Theorem 7.14.1, part 1, now gives it. For $m \le 2$ it is known, in dimension $3$ by [CP08], [CP09], and Theorem 11.8.8 gives the good rings there. For a finitely generated value group the pairs are tame, and Theorem 11.8.8, part 1, applies.
- It does not use the theorem of Temkin beyond Theorem 11.1.5 and the quotation of [Tem13, Theorem 3.2.6] inside Theorem 7.4.19. It does not check that quotation again.

### Status

- Lemma 11.28.2, parts 1 to 5, Proposition 11.28.3, parts 1 to 4, Proposition 11.28.4, parts 1 to 3, Theorem 11.28.7, equivalence of (a), (b) and (c), and Theorem 11.28.8, part 1, are proved here in full, with no claim. They are elementary, and we do not claim that the ideas are new. Result of this project, not in a journal. No outside referee has read this proof.
- Lemma 11.28.2, part 6, Proposition 11.28.3, part 5, Proposition 11.28.4, part 4, and the equivalence with (d) in Theorem 11.28.7 rest on Proposition 3.50.7, Lemma 3.45.6 and Lemma 7.4.12. In the wild case Proposition 3.50.7 uses Theorem 7.5.30, a claim. Result of this project, not in a journal. No outside referee has read this proof.
- Theorem 11.28.5, Corollaries 11.28.6 and 11.28.11, Theorem 11.28.8, parts 2 to 4, and Theorem 11.28.10 rest on the claims of Chapter 7 named in their Status lines: Theorem 7.4.19, which quotes [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4], Theorem 7.3.12, Lemma 7.4.21, Proposition 7.4.23, Proposition 7.4.30 and Corollary 7.4.31, and on Propositions 3.50.7 and 11.8.3. For the wild fields Proposition 11.8.3 and Proposition 3.50.7 rest on Theorem 7.5.30, a claim with a written proof. Result of this project, not in a journal. No outside referee has read this proof.
- Problem 11.28.9 and RM($m$) for $m \ge 3$, and with it Problem 11.9.8 in its literal reading (A), were open when this section was written. Theorem 7.14.1, part 1, solves them, since it gives M on each wild field of the Setting (see Problems 11.9.8, 11.9.9 and 11.28.9).
- The Frobenius identities of Example 11.28.12, the degrees of Theorem 11.28.5, part 1, and Proposition 11.28.3, part 3, for the rational fields of Examples 11.28.12 and 11.28.13, the indices of Proposition 11.28.3, part 4, the count of Example 11.28.13 and the identity of Exercise 2 were checked by a computer with sympy, for $p \in \{2, 3, 5, 7\}$ where a prime enters. This check is part of this project. It is not an outside referee.
- Nothing new in this section is in Lean. The Lean names in the statements are earlier results that this section uses.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: Theorem 1.3.2, through Theorem 11.1.5, in Definition 11.28.1, and Theorem 3.2.6, through Theorem 7.4.19, in Theorem 11.28.5.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Theorem 3.4, through Theorem 7.4.19, in Theorem 11.28.5.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Mentioned: through Section 3.45, the henselization of a field of rank one, which Proposition 3.50.7 uses.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727, arXiv 1003.5678. Mentioned: Theorem 1.1, through Theorem 3.47.2, which Proposition 3.50.7 uses.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through Section 3.45, the henselization and the uniqueness of the extension of a valuation to a purely inseparable extension.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: the regularity of a polynomial ring localized at a maximal ideal, in Proposition 11.28.4, part 2, and through (F3) the $p$-degree of a function field.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, for the pairs with $m = 2$.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned as [CP08].
- The two readings of Problem 11.9.8, the sets $\mathrm{Adm}(F, S)$ and the statement RM($m$) are devices of this section. The use of the field $F(x^{1/q})$ of Chapter 7 as the field $L$ of Proposition 11.1.6 is the observation of Theorem 11.28.5. We do not claim that the ideas are new. The Frobenius map and the uniqueness of $q$-th roots in a perfect field are standard.
