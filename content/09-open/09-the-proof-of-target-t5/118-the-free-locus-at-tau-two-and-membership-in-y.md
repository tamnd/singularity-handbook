---
title: "The free locus at tau = 2 and membership in Y"
nodes: []
sources: [Kap42, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The free locus at $\tau = 2$ and membership in Y

Section 9.113 joined three leaves of Target T5 into one statement, M2: property M holds on each pair of $\mathcal P_m$ with $\tau = 2$ (Definition 9.113.1, part 2). The leaf HR-NG2 led there to the class $X$ of the NG bases with $\tau = 2$ and M (Definition 9.113.8), and to the statement (MG)$_2$ that $X$ is empty. A field of $X$ has M, but its henselization has no henselian good pair for the fixed value basis $x$. This section asks what happens when we allow any value basis and any base of transcendence degree $m + 1$.

The answer has two halves. The first half is a change of value basis. At full $p$-degree, a henselian good pair of $N = F^h$ for one value basis gives a henselian good pair for each value basis in $N^m$ (Corollary 9.118.10). The proof moves the basis by a valued automorphism of $N$ that fixes the two generators. So the class $\mathcal Y$ of the fields whose henselization has a henselian good pair for some value basis does not depend on the basis, and each member of $\mathcal Y$ has M. The second half is a closure theorem. Each step of the handbook that proves M at full $p$-degree keeps a field in $\mathcal Y$. This includes the ramified steps of Theorem 11.31.6 of degree $p$, which were the last open case.

We prove these things.

- Full $p$-degree (Lemmas 9.118.1 and 9.118.2). For a pair of $\mathcal P_m$, $\tau = 2$ for one value basis if and only if the completion has $p$-degree $p^{m+2}$. At full $p$-degree each base of a presentation has transcendence degree $m + 1$, and the distance of the generator to it is finite.
- Generalized good pairs (Theorem 9.118.5). A generalized good pair over $N$ gives a henselian good pair of $N$ for some value basis, and a cell 2 datum with the same henselization.
- The change of value basis (Theorem 9.118.9 and Corollary 9.118.10). If $N$ has a henselian good pair for one value basis, it has one for each value basis in $N^m$. This is the statement (BC). Each member of $\mathcal Y$ has M (Corollary 9.118.11), and (MG)$_2$ is the narrow free statement (MG)$_2^{\rm free}$ (Corollary 9.118.12).
- The descent (RD$_2$) (Corollaries 9.118.14 and 9.118.15, Theorem 9.118.16). (RD$_2$) holds whenever the upper field lies in $\mathcal Y$. The broad free class is empty if and only if (MG)$_2$ and (RD$_2$) both hold.
- The forms of M2 (Theorem 9.118.17).
- Closure of $\mathcal Y$ (Theorems 9.118.21 and 9.118.25, Corollaries 9.118.26 and 9.118.27). Each step of Theorem 11.31.6 keeps a field in $\mathcal Y$, and so does each step of Corollary 11.31.7, Proposition 11.31.8, each flag and each step that keeps the henselization.
- Explicit bases (Theorems 9.118.30 and 9.118.31, Corollary 9.118.33, Example 9.118.34). For a cell 2 field with $\nu(t_2) > 0$, the perturbed basis $x'_1 = x_1(1 + t_2)$ gives cell 2 data of the same field, in the stated cases. For the exchanged field $F_*$ of Section 9.8 we compute all invariants.

None of this proves M2, (MG)$_2$, HR-NG2 or $\mathrm{Res}(p, 4)$. What stays open is listed at the end of the section.

No proof here uses SecondLevelExchange, the degree reduction of Remark 9.86.16, (LOC*), or any statement that Section 9.104 refutes.

### Setting

We keep the setting of Sections 9.99 and 9.113. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ has values that form a basis of $\Gamma$, and $K_0 = k(x)$. The valuation $\nu$ has rank one and real values. The field $\tilde\Omega$ is an algebraic closure of $\hat F$ with the unique extension of $\nu$, and $\mathbb{M}$ is its completion. All henselizations are taken in $\tilde\Omega$, and all closures in $\mathbb{M}$. We write $h(B)$ for the henselization of a field $B$. The cells, the class (O) and its parts are as in Sections 9.1, 9.10, 9.11 and 9.13. HR, the NG bases and (SEP-NG) are as in Definition 9.99.1, and the henselian good pairs, (HR-R) and (SEP) as in Definition 9.24.17. We write HGP for a henselian good pair. The class $\mathcal P_m$ and the T5 fields are as in Definition 11.31.9, and Setting G is as in Section 9.60. We use the facts (H), (Fact A), (T) and (P) of Section 9.113.

Notation. Let $(G, \nu) \in \mathcal P_m$. A *value basis* of $G$ in a field $L \supseteq G$ is an element $x' \in L^m$ whose values form a basis of $\Gamma_G$. The pair $G$ has *full $p$-degree* if $[\hat G : \hat G^p] = p^{m+2}$. When a statement concerns a pair $G \in \mathcal P_m$, we take $\tilde\Omega$ and $\mathbb M$ for $G$ in the same way, and all the fields that we compare lie in this big field. An element $\eta$ is *good* over a field $B$ if it is transcendental over $B$, and dense over $B$ or of transcendental approximation type over $B$ (Section 9.1). For a value basis $x$ we write $\tau_x$ for the invariant of Section 9.60, and $\tau$ when $x$ is clear.

### Part A. Full $p$-degree and generalized good pairs

**Lemma 9.118.1 ($\tau = 2$ is a property of the $p$-degree).** Let $(G, \nu) \in \mathcal P_m$, and let $x \in G^m$ be a value basis of $G$. Then $\tau_x(G) = 2$ if and only if $[\hat G : \hat G^p] = p^{m+2}$. So $\tau_x(G) = 2$ holds for one value basis in $G^m$ if and only if it holds for each value basis in $G^m$.

Status: a result of this project from the mg2 research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Theorem 11.31.12, part 1, gives a T5 field $K = k(x, t_1, t_2)$ of $G$ for the basis $x$. So $G/K$ is finite and $\Gamma_K = \Gamma_G$. The field $\hat K G$ is finite over the complete field $\hat K$, so it is complete (Lemma 9.85.1), and it contains $G$. So $\hat G = \hat K G$ is finite over $\hat K$, and Lemma 6.2.1 gives $[\hat G : \hat G^p] = [\hat K : \hat K^p]$. By Lemma 9.60.1, part 2, $\tau_x(G) = \tau(K)$.

Let $\tau(K) = 2$. Corollary 9.60.8, part 1, says that $K$ is a datum of T5-R. Theorem 9.93.2, part 2, gives $[\hat K : \hat K^p] = p^{m+2}$.

Conversely, let $[\hat K : \hat K^p] = p^{m+2}$. Theorem 9.93.1, in its general setting with $E = K$, $N = m + 2$ and the family $(x, t_1, t_2)$, gives $\operatorname{dist}(t_2, K_0(t_1)^{ac}) < \infty$. So $\lambda_2 < \infty$, and $K$ is a datum of T5-R (Definition 9.1.4). Theorem 9.93.2, part 2, now gives $\tau(K) = 2$. The $p$-degree does not depend on $x$, so the last claim follows. $\square$

**Lemma 9.118.2 (the distance is automatic at full $p$-degree).** Let $(G, \nu) \in \mathcal P_m$ have full $p$-degree. Let $B \subseteq G^h$ be a subfield that is finitely generated over $k$, let $\eta \in G^h$ be transcendental over $B$, and let $G \subseteq h(B(\eta))$. Then $\operatorname{trdeg}_k B = m + 1$ and $\operatorname{dist}(\eta, B^{ac}) < \infty$. In particular $\eta$ is not dense over $B$.

Status: a result of this project from the mg2 research notes, checked by the referee report on them, which found the proof correct. It extends Lemma 9.60.2 and Theorem 9.93.1.

This statement is not in Lean.

*Proof.* The field $G^h$ is algebraic over $G$, so it has transcendence degree $m + 2$ over $k$. The field $G$ is algebraic over $B(\eta)$, and $B(\eta) \subseteq G^h$. So $\operatorname{trdeg}_k B(\eta) = m + 2$, and $\operatorname{trdeg}_k B = m + 1$ because $\eta$ is transcendental over $B$.

Let $z$ be a transcendence basis of $B$ over $k$, with $m + 1$ elements, and put $K = k(z)$. Then $B^{ac} = K^{ac}$. Suppose that $\operatorname{dist}(\eta, B^{ac}) = \infty$. Let $C$ be the closure of $K^{ac}$ in $\mathbb M$. It is complete and algebraically closed, by the argument of Lemma 9.8.2, part 1. Then $\eta \in C$ and $B \subseteq C$, so $B(\eta) \subseteq C$, and $h(B(\eta)) \subseteq C$ because $h(B(\eta))$ is algebraic over $B(\eta)$. So $H = G^h$ lies in $C$. The field $H$ is henselian of rank one, and it contains $z$. Theorem 7.2.12, with the elements $z$ and the notation of Proposition 7.2.11 for $K$, gives $[\hat H : \hat H^p] \le p^{m+1}$. But $\hat H = \hat G$, since $H$ lies in the closure of $G$ (Theorem 4.2.11, part 3). This contradicts full $p$-degree. $\square$

If $\eta$ is algebraic over $B$, then $\operatorname{dist}(\eta, B^{ac}) = \infty$. A good element is transcendental by definition, so the hypothesis of Lemma 9.118.2 holds for each good element below.

**Definition 9.118.3 (generalized good pairs, the class $\mathcal Y$ and the free classes).** Let $(F, \nu) \in \mathcal P_m$ have full $p$-degree, and put $N = F^h$.

1. Let $x' \in N^m$ be a value basis of $F$. An *HGP$_{x'}$* of $N$ is a pair $(s_1, s_2)$ of elements of $N$ such that $s_2$ is transcendental over $k(x', s_1)$, $N = h(k(x', s_1, s_2))$, and $s_2$ is good over $h(k(x', s_1))$. By Lemma 9.24.15 the last condition is the same as: $s_2$ is good over $k(x', s_1)$. For a datum of T5-R and its basis $x$, an HGP$_x$ is a henselian good pair of Definition 9.24.17, part 1.
2. A *generalized good pair over $N$* (GGP) of $F$ is a pair $(B, \eta)$, where $B \subseteq N$ is a subfield finitely generated over $k$, $\eta \in N$ is good over $B$, and $F \subseteq h(B(\eta))$. Then $h(B(\eta)) = N$, because $B(\eta) \subseteq N$ and $h(B(\eta))$ is a henselian field that contains $F$. A GGP *of $F$* is a GGP over $N$ with $B \subseteq F$. A GGP *for* a value basis $x$ is a GGP with $x \in h(B)^m$.
3. $\mathcal Y$ is the class of the pairs $(G, \nu)$ in some $\mathcal P_m$ with full $p$-degree such that $G^h$ has an HGP$_{x'}$ for some value basis $x' \in (G^h)^m$. Membership in $\mathcal Y$ depends only on $G^h$.
4. Let $F$ be a datum of T5-R for $x$. Then $X_x$ is the class of these $F$ with $\tau(F) = 2$, M($F$), and no HGP$_x$ of $N$.
5. The *narrow free class* is $X^{\rm free}_N = \{F \in X_x : N \text{ has no HGP}_{x'} \text{ for any value basis } x' \in N^m\}$.
6. The *broad free class* $X^{\rm free}_N(m)$ is the class of the pairs $G \in \mathcal P_m$ with full $p$-degree such that M($G$) holds and $G \notin \mathcal Y$.
7. Narrow (MG)$_2^{\rm free}$ is the statement that the narrow free class is empty for all data. Broad (MG)$_2^{\rm free}$ is the statement that $X^{\rm free}_N(m)$ is empty for each $m \ge 2$.
8. (RD$_2$)$_m$ is the statement: let $K = k(x, t_1, t_2)$ be a datum of T5-R with $\tau = 2$ and this $m$, and let $G \in \mathcal P_m$ with $K \subseteq G \subseteq K^h$. Then M($G$) implies M($K$).
9. (BC) is the statement: let $F \in \mathcal P_m$ have full $p$-degree, and let $x, x' \in N^m$ be value bases. If $N$ has an HGP$_{x'}$, then $N$ has an HGP$_x$.

Status: definitions of this project from the mg2 and mg2b research notes, in the form of the referee reports on them. The base of a GGP may lie in $N$ by the repair Q7 of the report on mg2. The two free classes are separated by the repair R3 of the report on mg2d.

The narrow free class consists of rational fields with data, and each of its members lies in $X_x$. A member of the broad free class need not be rational. (RD$_2$) is a case of Question 3.59.15.

**Lemma 9.118.4 (data and M at $\tau = 2$).** Let $F$ be a datum of T5-R for $x$ with $\tau(F) = 2$.

1. $F$ has a datum of Theorem 9.4.6 if and only if M($F$) holds.
2. A datum of Theorem 9.4.6 for $F$ is a pair $(B, \eta)$ with $k \subseteq B \subseteq F$, $\eta \in F^h$ transcendental over $B$, $F \subseteq h(B(\eta))$ and M($B(\eta)$). The distance condition holds automatically, and $\operatorname{trdeg}_k B = m + 1$.
3. $X_x$ is the class of the fields of $X$ (Definition 9.113.8) with the basis $x$. Each field of $X_x$ lies in cell 4. (MG)$_2$ holds if and only if $X_x$ is empty for each $x$ and all data.

Status: a result of this project from the mg2 research notes, checked by the referee report on them, which found the proof correct. Part 3 uses the repair R1 of the report on the ng2 research notes: $x$ is fixed.

This statement is not in Lean.

*Proof.* (1) A datum gives M($F$) by Theorem 9.4.6. Conversely, let M($F$) hold. Take $B = E = K_0(t_1)$ and $\eta = t_2$. Then $B(\eta) = F$, M($F$) holds, and $\operatorname{dist}(t_2, E^{ac}) < \infty$ by Lemma 9.60.2.

(2) By Lemma 9.118.1, $F$ has full $p$-degree. Lemma 9.118.2 gives the distance condition and $\operatorname{trdeg}_k B = m + 1$.

(3) Lemma 9.99.3, part 3, says that at $\tau = 2$ a datum is an NG base exactly when $h(F)$ has no HGP, and that such a datum lies in cell 4. So $X_x$ is the class of the NG bases with $\tau = 2$, the basis $x$ and M, which is $X$ for this $x$. Let $F$ be a datum of T5-R with $\tau = 2$ and M. If $F$ lies in cell 1, 2 or 3, then $h(F)$ has an HGP$_x$ (Lemma 9.99.2). If $F$ lies in cell 4, then $h(F)$ has an HGP$_x$ if and only if $F$ has an exchange pair (Theorem 9.113.9, part 2). So (MG)$_2$ says exactly that no such $F$ lies in $X_x$. $\square$

**Theorem 9.118.5 (a generalized good pair gives a henselian good pair).** Let $(F, \nu) \in \mathcal P_m$ have full $p$-degree, and put $N = F^h$.

1. Let $(B, \eta)$ be a GGP over $N$ of $F$. Then $\operatorname{trdeg}_k B = m + 1$, $\Gamma_B = \Gamma_F$, and the residue field of $B$ is $k$. There are a value basis $x' \in B^m$ and an element $w \in B$ such that $(w, \eta)$ is an HGP$_{x'}$ of $N$. The field $K^* = k(x', w, \eta)$ is a datum of T5-R for $x'$ in cell 2 with $\tau(K^*) = 2$ and $h(K^*) = N$. M($B$) and M($K^*$) hold, and M($F$) holds if $B \subseteq F$.
2. Let $(B, \eta)$ be a GGP over $N$ for a value basis $x \in N^m$. Then $N$ has an HGP$_x$.
3. Let $x \in F^m$ be a value basis, and let $(s_1, s_2)$ be an HGP$_x$ of $N$. Then there are $s'_1, s'_2 \in F$ such that $K' = K_0(s'_1, s'_2)$ is a T5 field of $F$, its data $(x, s'_1, s'_2)$ are data of T5-R in cell 2 with $\tau = 2$, and $h(K') = N$. So $(k(x, s'_1), s'_2)$ is a GGP of $F$ for $x$.
4. Let $x \in F^m$ be a value basis. These are equivalent: (i) $N$ has an HGP$_x$; (ii) $F$ has a GGP for $x$; (iii) $F$ contains a T5 field for $x$ in cell 2 whose henselization is $N$. Also, $F \in \mathcal Y$ if and only if $F$ has a GGP over $N$.

Status: a result of this project from the mg2 research notes, checked by the referee report on them, with its repairs Q1, Q2, Q3 and Q7, which we apply. Q1 corrects the citation of Kaplansky's lemma, Q2 names the datum $K^*$, Q3 replaces the route to M($F$), and Q7 allows the base in $N$. The input for M($B$) is Theorem 5.1.1 with $\Gamma_B \cong \mathbb Z^m$, where the route T1 through Theorem 4.8.24 also applies (repair Q8).

This statement is not in Lean.

*Proof.* (1) Step 1 (the base). The element $\eta$ is transcendental over $B$, and $F$ is algebraic over $B(\eta)$. Lemma 9.118.2 gives $\operatorname{trdeg}_k B = m + 1$ and $\operatorname{dist}(\eta, B^{ac}) < \infty$. So $\eta$ is not dense over $B$, and it has the transcendental type over $B$. Lemma 3.58.4, part 3, makes $B(\eta)/B$ immediate. The henselization is immediate too. So $\Gamma_F \subseteq \Gamma_N = \Gamma_{h(B(\eta))} = \Gamma_B \subseteq \Gamma_N = \Gamma_F$, and $\Gamma_B = \Gamma_F \cong \mathbb Z^m$. The residue field of $B$ lies in that of $N$, which is $k$. So $(B, \nu)$ is a valued function field of rank one with residue field $k$, transcendence degree $m + 1$ and $\Gamma_B \cong \mathbb Z^m$, and Theorem 5.1.1 gives M($B$).

Step 2 (a full good ring). Lemma 11.31.3 for $B$, with $A = k$, gives a full good ring of corank $1$ with parameters $(x', w)$, $x' \in B^m$ and $w \in B$. Since the ring is full, the values $\nu(x'_i)$ form a basis of $\Gamma_B = \Gamma_F$. Proposition 11.31.5 gives $E' = k(x', w) \subseteq B \subseteq E'^h$. So $h(E') \subseteq h(B) \subseteq h(E'^h) = h(E')$, and $h(B) = h(E')$ (Lemma 3.52.1).

Step 3 (the HGP). The element $\eta$ is transcendental over $E'$, since it is transcendental over $B$. By Lemma 9.24.15, applied two times, $\eta$ is good over $h(B) = h(E')$ and so over $E'$. Also $E'(\eta) \subseteq B(\eta) \subseteq h(E')(\eta) \subseteq h(E'(\eta))$, so $h(B(\eta)) = h(E'(\eta))$. By Definition 9.118.3, part 2, $h(B(\eta)) = N$. So $N = h(k(x', w, \eta))$, and $(w, \eta)$ is an HGP$_{x'}$ of $N$.

Step 4 (the datum $K^*$). Put $K^* = k(x', w, \eta) \subseteq N$. Its value group is $\Gamma_N$ and its residue field is $k$, so it is immediate over $k(x')$. The element $w$ is transcendental over $k(x')$, and $\eta$ over $k(x', w)$, since $\operatorname{trdeg}_k K^* = m + 2$. So $(x', w, \eta)$ are data of Target T5 for $K^*$, as in Lemma 9.6.5, part 1. The field $N$ lies in the closure of $K^*$, so $\hat{K^*} = \hat N = \hat F$ has full $p$-degree. Lemma 9.118.1 gives $\tau(K^*) = 2$, and Corollary 9.60.8, part 1, with $K^*$ as its own T5 field, gives finite distances. The element $\eta$ has the transcendental type over $k(x', w)$ by Step 1 and Lemma 9.24.15. So $K^*$ lies in cell 2, and Theorem 9.3.3 gives M($K^*$).

Step 5 (M of $F$). Let $B \subseteq F$. Then $x' \in F^m$, and $\tau_{x'}(F) = 2$ by Lemma 9.118.1. So $(F, x')$ is in Setting G with $\tau = 2$, and $F^h = h(k(x', w, \eta))$. Theorem 9.60.4, part 3, with M($K^*$), gives M($F$). A second route is Corollary 9.4.8, part 1, with M($B$) from Step 1.

(2) Put $B' = B(x)$. Then $B \subseteq B' \subseteq h(B)$, so $h(B') = h(B)$ (Lemma 3.52.1), and $B' \subseteq N$ is finitely generated over $k$. By Lemma 9.24.15, applied two times, $\eta$ is good over $B'$. Also $h(B'(\eta)) = h(B(\eta)) \supseteq F$. So $(B', \eta)$ is a GGP over $N$ with $x \in B'^m$. Run Steps 1 and 2 of part 1 for $B'$, with $Z = \{x_1, \dots, x_m\}$ in Lemma 11.31.3. Steps 2 to 5 of the proof of Theorem 9.77.2 are written for corank $2$. They use only the unimodularity of the exponent matrix, the change of parameters by units, and Proposition 11.31.5, and these hold in each corank. Run for corank $1$, they give $w \in B'$ with $h(B') = h(K_0(w))$. Step 3 of part 1, with $x' = x$, makes $(w, \eta)$ an HGP$_x$ of $N$.

(3) Theorem 9.60.4, parts 1 and 2, with $t'_1 = s_1$ and $t'_2 = s_2$, gives $s'_1, s'_2 \in F$ and a $K_0$-isomorphism $\varphi$ from $K_0(s_1, s_2)$ onto $K' = K_0(s'_1, s'_2)$ with $\varphi(s_i) = s'_i$ that keeps $\nu$. Also $K' \subseteq F$, $h(K') = N$, and $K'$ is a T5 field of $F$. Goodness of $s_2$ over $K_0(s_1)$ is a property of the valued field $K_0(s_1, s_2)$ and its subfield $K_0(s_1)$, so $\varphi$ carries it to $K'$: $s'_2$ is good over $K_0(s'_1)$. By Lemma 9.118.2, $s'_2$ is not dense over $K_0(s'_1)$, so it has the transcendental type. By Corollary 9.60.8, part 1, $K'$ is a datum of T5-R with $\tau = 2$. So $K'$ lies in cell 2.

(4) (i) implies (iii) by part 3. (iii) implies (ii) with $B = K_0(s'_1)$ and $\eta = s'_2$. (ii) implies (i) by part 2. If $F \in \mathcal Y$, part 3 for the basis $x'$ of the HGP, applied to the field $F(x')$, which has the same henselization, gives a GGP over $N$. Conversely a GGP over $N$ gives an HGP$_{x'}$ by part 1. $\square$

The field $K^*$ of part 1 may lie outside $F$. Then part 1 gives M($F(x')$) by Theorem 9.60.4, part 3, for $(F(x'), x')$, and the passage to M($F$) is a descent inside $N$. Corollary 9.118.11 removes this descent.

### Part B. The change of value basis

Theorem 9.118.5 gives a henselian good pair for some value basis $x'$, but the basis $x'$ comes from a good ring of the base and is not under our control. In this part we show that the basis does not matter at full $p$-degree. The tool is a valued automorphism of $N$ that multiplies each $x_i$ by a $1$-unit and fixes the two generators. It exists when the $1$-units are close to $1$ compared with two constants $D$ and $D_2$ of the data. A translation of the generators makes these constants as small as we like.

**Setting B.** Let $(x, t_1, t_2)$ be data of Target T5 (Definition 9.1.1) for the field $K = K_0(t_1, t_2)$. Assume that $\lambda_1 = \operatorname{dist}(t_1, K_0) < \infty$, that $\lambda_2 = \operatorname{dist}(t_2, K_0(t_1)) < \infty$, and that $t_2$ has the transcendental type over $K_0(t_1)$. Put $\Gamma = \sum_i\mathbb Z\nu(x_i)$, $\mu_1 = \nu(t_1)$, $\mu_2 = \nu(t_2)$, $D = \lambda_1 - \mu_1$, $D_2 = \lambda_2 - \mu_2$ and $C = D + D_2$. We use three facts.

- (F1) $D > 0$ and $D_2 > 0$. The field $K$ is immediate over $K_0$, so $\mu_1 \in \Gamma$ and the residue field of $K_0(t_1)$ is $k$. So there are $c \in k^\times$ and a monomial $x^a$ with $\nu(t_1 - cx^a) > \mu_1$, and $\lambda_1 > \mu_1$. The same argument for $t_2$ over $K_0(t_1)$ gives $\lambda_2 > \mu_2$.
- (F2) The element $t_1$ has the transcendental type over $K_0$. Indeed Proposition 9.8.6 gives $\nu(t_1 - a) < \lambda_1$ for each $a \in K_0^{ac}$, and Lemma 9.6.1, part 2, applies. By Lemma 3.58.4, part 2, there is a pCs $(c_n)$ in $K_0$ of transcendental type with the limit $t_1$, whose values $\gamma_n = \nu(t_1 - c_n)$ increase to $\lambda_1$. Since $\lambda_1 > \mu_1$, eventually $\gamma_n > \mu_1$ and $\nu(c_n) = \mu_1$.
- (F3) In the same way there is a pCs $(w_\rho)$ in $K_0(t_1)$ of transcendental type with the limit $t_2$, whose values $\gamma'_\rho$ increase to $\lambda_2$. Since $\gamma'_\rho \to \lambda_2 > \mu_2$, eventually $\nu(w_\rho) = \mu_2$.

The embedding. Let $\mathbb H = k((u^{\mathbb Q\Gamma}))$ be the field of Hahn series with exponents in $\mathbb Q\Gamma \subseteq \mathbb R$. We write $u^\gamma$ for the monomial of value $\gamma \in \mathbb Q\Gamma$, and $u_i = u^{\nu(x_i)}$. The field $\mathbb H$ is algebraically closed, because $k$ is algebraically closed and $\mathbb Q\Gamma$ is divisible, and it is a maximal immediate extension of the algebraic closure of $k(u_1, \dots, u_m)$ in $\mathbb H$ [Kap42]. The map $x_i \mapsto u_i$ is a valued isomorphism of $K_0$ onto $k(u_1, \dots, u_m)$, since distinct monomials have distinct values, and it extends to a valued isomorphism of $K_0^{ac}$ onto that algebraic closure. The field $K^{ac}$ is an immediate extension of $K_0^{ac}$, since $K/K_0$ is immediate. This value group is divisible and this residue field is algebraically closed, so by Kaplansky's uniqueness theorem [Kap42] the isomorphism extends to a valued embedding of $K^{ac}$ into $\mathbb H$. Distances and types do not change under valued isomorphisms. So in Part B we assume that $K \subseteq \mathbb H$ with $x_i = u_i$, and we take henselizations and closures inside $\mathbb H$. The field $\mathbb H$ is complete, so it is henselian. We put $N = h(K)$. It lies in the closure of $K$ (Theorem 4.2.11, part 3), so the closure of $N$ in $\mathbb H$ is the closure of $K$, and this closure is a completion of $K$.

**Lemma 9.118.6 (an HGP gives Setting B).** Let $(F, \nu) \in \mathcal P_m$ have full $p$-degree, put $N = F^h$, and let $(s_1, s_2)$ be an HGP$_x$ of $N$ for a value basis $x \in N^m$. Then $K = k(x, s_1, s_2)$ with the data $(x, s_1, s_2)$ satisfies Setting B, $h(K) = N$, and $[\hat K : \hat K^p] = p^{m+2}$.

Status: a result of this project from the mg2d research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* The field $K$ lies in $N$, so its value group lies in $\Gamma_N = \sum_i\mathbb Z\nu(x_i)$ and its residue field is $k$. So $K$ and $K_0(s_1)$ are immediate over $K_0$. The field $N$ is algebraic over $K$ and has transcendence degree $m + 2$, so $s_1$ is transcendental over $K_0$ and $s_2$ over $K_0(s_1)$. So $(x, s_1, s_2)$ are data of Target T5 for $K$. By definition $h(K) = N$. The field $N$ lies in the closure of $K$, so $\hat K = \hat N = \hat F$ has full $p$-degree.

Suppose that $\operatorname{dist}(s_1, K_0) = \infty$. Then $s_1$ lies in the closure of $K_0$, so $K$ lies in the closure of $K_0(s_2)$. Theorem 9.85.3, with the bound $[\hat K_0 : \hat K_0^p] \le p^m$ of the text after it and $r = 1$, gives $[\hat K : \hat K^p] \le p^{m+1}$. This is false, so $\lambda_1 < \infty$. The element $s_2$ is good over $k(x, s_1)$. By Lemma 9.118.2 with $B = k(x, s_1)$ and $\eta = s_2$, it is not dense. So its type is transcendental and $\lambda_2 < \infty$. $\square$

**Lemma 9.118.7 (the two-level substitution).** Assume Setting B. Let $\varepsilon_1, \dots, \varepsilon_m \in \mathbb H$ with $l = \min_i\nu(\varepsilon_i) > C$. Then the substitution
$$u_i \mapsto u_i(1 + \varepsilon_i), \quad t_1 \mapsto t_1, \quad t_2 \mapsto t_2,$$
with the identity on $k$, defines a valued embedding $\sigma : K \to \mathbb H$. For each $b \in K$,
$$\nu(\sigma(b) - b) \ge \nu(b) + l - C. \qquad (*)$$

Status: a result of this project from the mg2d research notes, checked by the referee report on them, which redid the estimates, with its repair R6 (the reason why $\nu(w_\rho)$ is eventually $\mu_2$, and the choice $\rho \ge n_0(f)$), which we apply. It extends Lemmas 1 and 2 of the mg2c research notes, which their referee report checked, to several coordinates.

This statement is not in Lean.

*Proof.* Step 1 (level 0). Let $b = \sum_ac_au^a$ be a Laurent polynomial over $k$. The values $\nu(u^a)$ are distinct, because $x$ is a value basis. So $\nu(b) = \min_a\nu(c_au^a)$. Also $\sigma(c_au^a) - c_au^a = c_au^a(\prod_i(1 + \varepsilon_i)^{a_i} - 1)$, and the bracket has value at least $l$, because the $1$-units form a group. So $\nu(\sigma b - b) \ge \nu(b) + l$. In particular $\nu(\sigma b) = \nu(b)$, so the images of $u_1, \dots, u_m$ are algebraically independent over $k$, and $\sigma$ extends to $K_0$. For a quotient,
$$\sigma(f/g) - f/g = \frac{(\sigma f - f)g - f(\sigma g - g)}{g\sigma(g)},$$
and this has value at least $\nu(f/g) + l$.

Step 2 (level 1). Since $l > C > D$, the following holds. By (F2), for large $n$ we have $\nu(\sigma c_n - c_n) \ge \mu_1 + l > \mu_1 + D = \lambda_1 > \gamma_n$. So $\nu(t_1 - \sigma c_n) = \gamma_n$, and $t_1$ is a limit of the pCs $(\sigma c_n)$ in $\sigma(K_0)$. This pCs is the image of $(c_n)$ under a valued isomorphism, so it has the transcendental type over $\sigma(K_0)$. Let $f \in K_0[X]$ be nonzero, and let $f^\sigma$ be its image under $\sigma$. Lemma 3.58.3, part 3, applied to $(c_n)$ over $K_0$ and to $(\sigma c_n)$ over $\sigma(K_0)$, gives $f(t_1) \ne 0$, $f^\sigma(t_1) \ne 0$, and
$$\nu(f(t_1)) = \lim_n\nu(f(c_n)) = \lim_n\nu(f^\sigma(\sigma c_n)) = \nu(f^\sigma(t_1)).$$
So $f(t_1) \mapsto f^\sigma(t_1)$ is a valued embedding of $K_0(t_1)$ that extends $\sigma$ and fixes $t_1$. For the estimate, let $b = f(t_1) \ne 0$ and expand $f(X) = \sum_ib_i(X - c_n)^i$ with $b_i \in K_0$. By Lemma 9.3.4, part 3, for $n \ge n_0(f)$ we have $\beta_0 = \nu(b_0) = \nu(b)$ and $\nu(b_i) + i\gamma_n > \beta_0$ for $i \ge 1$. Put $A = t_1 - c_n$ and $e = c_n - \sigma c_n$. Then $\nu(A) = \gamma_n$, $\nu(e) \ge \mu_1 + l > \gamma_n$, and
$$\sigma(b) - b = \sum_i(\sigma b_i - b_i)(A + e)^i + \sum_{i \ge 1}b_i\big((A + e)^i - A^i\big).$$
Each term of the first sum has value at least $\nu(b_i) + l + i\gamma_n \ge \beta_0 + l$. In the second sum, $(A + e)^i - A^i$ has value at least $(i - 1)\gamma_n + \mu_1 + l > i\gamma_n + l - D$, since $\gamma_n < \lambda_1 = \mu_1 + D$. So each term is above $\beta_0 + l - D$, and $\nu(\sigma b - b) \ge \nu(b) + l - D$ on $K_0(t_1)$. Quotients follow as in Step 1.

Step 3 (extension to $t_2$). Put $L = K_0(t_1)$. By (F3), for large $\rho$ we have $\nu(w_\rho) = \mu_2$, and Step 2 gives
$$\nu(\sigma w_\rho - w_\rho) \ge \mu_2 + l - D > \mu_2 + D_2 = \lambda_2 > \gamma'_\rho.$$
Here we use $l > C$. So $\nu(t_2 - \sigma w_\rho) = \gamma'_\rho$, and $t_2$ is a limit of the pCs $(\sigma w_\rho)$ in $\sigma(L)$, which has the transcendental type over $\sigma(L)$. As in Step 2, Lemma 3.58.3, part 3, on both sides shows that $f(t_2) \mapsto f^\sigma(t_2)$, for $f \in L[X]$, is a valued embedding of $K = L(t_2)$ that extends $\sigma$ and fixes $t_2$.

Step 4 (the estimate). Let $b = f(t_2) \ne 0$ with $f \in L[X]$, and expand $f(X) = \sum_ib_i(X - w_\rho)^i$ with $b_i \in L$. Take $\rho \ge n_0(f)$ of Lemma 9.3.4, part 3, and so large that Step 3 applies. Then $\beta_0 = \nu(b_0) = \nu(b)$ and $\nu(b_i) + i\gamma'_\rho > \beta_0$ for $i \ge 1$. Put $A = t_2 - w_\rho$ and $e = w_\rho - \sigma w_\rho$. Then $\nu(A) = \gamma'_\rho$ and $\nu(e) \ge \mu_2 + l - D > \gamma'_\rho$, and the same identity as in Step 2 holds. Each term of the first sum has value at least $\nu(b_i) + l - D + i\gamma'_\rho \ge \beta_0 + l - D$. In the second sum, $(A + e)^i - A^i$ has value at least $(i - 1)\gamma'_\rho + \mu_2 + l - D > i\gamma'_\rho + l - C$, since $\gamma'_\rho < \lambda_2 = \mu_2 + D_2$. So each term is above $\beta_0 + l - C$, and $\nu(\sigma b - b) \ge \nu(b) + l - C$. For quotients we use the identity of Step 1, since $l - C > 0$. $\square$

**Lemma 9.118.8 (the Generation Lemma).** Assume Setting B, and assume also that $[\hat K : \hat K^p] = p^{m+2}$. In Lemma 9.118.7, let each $\varepsilon_i$ lie in $N = h(K)$. Put $x'_i = x_i(1 + \varepsilon_i)$, $K' = k(x', t_1, t_2)$ and $N' = h(K')$. Then:

1. $\sigma$ extends in a unique way to a valued embedding $\sigma : N \to \mathbb H$, and $\sigma(N) = N'$;
2. $N' = N$;
3. so $\sigma$ is a valued automorphism of $N$ with $\sigma(x_i) = x'_i$, $\sigma(t_1) = t_1$ and $\sigma(t_2) = t_2$.

Status: a result of this project from the mg2d research notes, checked by the referee report on them, with its repair R1, which we apply. R1 adds the hypothesis of full $p$-degree, which the last step uses. The last step here is Theorem 9.113.15 in place of the Krasner argument of the notes, which the notes give as the shorter route.

This statement is not in Lean.

*Proof.* (1) The field $\mathbb H$ is henselian, so the valued embedding $\sigma : K \to \mathbb H$ extends in a unique way to the henselization $N$ of $K$ (Theorem 4.2.11, part 1). The image is a henselization of $\sigma(K) = K'$ inside $\mathbb H$, so it is $N'$.

The estimate on $N$. Put $g = l - C > 0$. Let $b \in N$ be nonzero, and let $b_n \in K$ with $b_n \to b$. Then $\nu(b_n) = \nu(b)$ for large $n$, and $(*)$ gives $\nu(\sigma b_n - b_n) \ge \nu(b) + g$. The map $\sigma$ keeps $\nu$, so $\sigma b_n \to \sigma b$. In the limit,
$$\nu(\sigma b - b) \ge \nu(b) + g \quad \text{for all } b \in N. \qquad (**)$$

(2) First, $N' \subseteq N$. The elements $x'_i$, $t_1$ and $t_2$ lie in $N$, so $K' \subseteq N$, and $N' \subseteq N$ because $N$ is henselian.

Next, $N$ lies in the closure of $N'$. Let $b \in N$, put $b_0 = b$, and put $b_{j+1} = b_j - \sigma(b_j)$. Each $b_j$ lies in $N$, because $\sigma(N) = N' \subseteq N$. By $(**)$, $\nu(b_{j+1}) \ge \nu(b_j) + g$. By induction
$$b = \sigma(b_0 + b_1 + \dots + b_{n-1}) + b_n,$$
with the first term in $N'$ and $\nu(b_n) \ge \nu(b) + ng \to \infty$. So $b$ lies in the closure of $N'$.

Last, $N \subseteq N'$. Let $L$ be the closure of $N$ in $\mathbb H$. It is complete of rank one, and it is a completion of $K$, so $[L : L^p] = [\hat K : \hat K^p] = p^{m+2}$. The field $N'$ is dense in $L$ by the last paragraph, and it is henselian. The map $\sigma$ is injective on $K$, so $x', t_1, t_2$ are algebraically independent over $k$, and $K'$ is purely transcendental of transcendence degree $m + 2$ over $k$. By (P) it has a $p$-basis of $m + 2$ elements. The field $N'$ is separable algebraic over $K'$, so $[N' : N'^p] = p^{m+2}$. Theorem 9.113.15, with $L$, $M = N'$ and $n = m + 2$, says that $N'$ is relatively algebraically closed in $L$. Both $N$ and $N'$ have transcendence degree $m + 2$, so $N$ is algebraic over $N'$, and $N \subseteq L$. So $N \subseteq N'$.

(3) follows from (1) and (2). $\square$

The last step can also be done by hand, as in the mg2d notes. Lemma 9.113.14 shows that $L/N'$ is separable, and then Krasner's lemma over the henselian field $N'$ (Theorem 4.2.9) puts each element of $N$ into $N'$. Without full $p$-degree the $p$-basis of $N'$ can become dependent in $L$, and then neither route works.

**Theorem 9.118.9 (moving the value basis).** Let $(F, \nu) \in \mathcal P_m$ have full $p$-degree, put $N = F^h$, and let $(s_1, s_2)$ be an HGP$_x$ of $N$ for a value basis $x \in N^m$. Let $x''$ be any value basis in $N^m$. Then there are $y \in N^m$ with $k(y) = k(x)$, an element $c_1 \in k(y)$ and an element $c_2 \in k(y, s_1)$ with this property. Put $s'_1 = s_1 - c_1$ and $s'_2 = s_2 - c_2$. Then:

1. $(y, s'_1, s'_2)$ are data of $K = k(y, s'_1, s'_2) = k(x, s_1, s_2)$ that satisfy Setting B, with the same $\lambda_1$ and $\lambda_2$ as $(x, s_1, s_2)$;
2. there is a valued automorphism $\sigma$ of $N$ with $\sigma(k(y)) = k(x'')$, $\sigma(s'_1) = s'_1$ and $\sigma(s'_2) = s'_2$;
3. $(x'', s'_1, s'_2)$ are data of $K'' = k(x'', s'_1, s'_2)$ that satisfy Setting B, with the distances $\lambda_1$ and $\lambda_2$, and $h(K'') = N$.

So $(s'_1, s'_2)$ is an HGP$_{x''}$ of $N$.

Status: a result of this project from the mg2d research notes, checked by the referee report on them, with its repair R2 (the case $l = \infty$), which we apply. The theorem allows $x''$ in $N^m$, not only in $F^m$. Theorem 9.118.21 needs this.

This statement is not in Lean.

*Proof.* (a) The monomial basis. Both $\nu(x'')$ and $\nu(x)$ are bases of $\Gamma_N$, so $\nu(x''_i) = \sum_jA_{ij}\nu(x_j)$ with $A \in GL_m(\mathbb Z)$. Put $y_i = \prod_jx_j^{A_{ij}}$. Then $k(y) = k(x)$, and $\nu(y_i) = \nu(x''_i)$. So $x''_i/y_i$ is a unit of $N$. Its residue is some $r_i \in k^\times$, and $x''_i = r_iy_i(1 + \varepsilon_i)$ with $\varepsilon_i \in N$ and $\nu(\varepsilon_i) > 0$. Put $l = \min_i\nu(\varepsilon_i) \in (0, \infty]$.

(b) The data $(y, s_1, s_2)$. Since $k(y) = k(x)$, Lemma 9.118.6 shows that they satisfy Setting B, with the same distances and types as $(x, s_1, s_2)$.

(c) The translation. If $l = \infty$, then all $\varepsilon_i$ are $0$ and $k(x'') = k(y)$. Take $c_1 = c_2 = 0$ and $\sigma = \mathrm{id}$, and parts 1 to 3 hold by (b). Now let $l < \infty$. The distance $\lambda_1$ is the supremum of $\nu(s_1 - k(y))$, so there is $c_1 \in k(y)$ with $\nu(s_1 - c_1) > \lambda_1 - l/2$. Put $s'_1 = s_1 - c_1$. Then $k(y, s'_1) = k(y, s_1)$. A translation by an element of the base moves the set $\nu(s_1 - k(y))$ and the pCs, and nothing else, so the distance and the type do not change. In the same way choose $c_2 \in k(y, s_1)$ with $\nu(s_2 - c_2) > \lambda_2 - l/2$, and put $s'_2 = s_2 - c_2$. The new constants are $D' = \lambda_1 - \nu(s'_1) < l/2$ and $D'_2 = \lambda_2 - \nu(s'_2) < l/2$, so $C' = D' + D'_2 < l$. This proves part 1.

(d) The automorphism. Embed $K^{ac}$ into $\mathbb H$ as in Setting B for the data $(y, s'_1, s'_2)$, with $y_i \mapsto u_i$. The embedding maps $N$ onto the henselization of the image of $K$, and we work with the image. The field $K$ has full $p$-degree by Lemma 9.118.6. Lemmas 9.118.7 and 9.118.8, for these data and the $\varepsilon_i$, give a valued automorphism $\sigma$ of $N$ with $\sigma(y_i) = y_i(1 + \varepsilon_i)$ that fixes $s'_1$ and $s'_2$. Then $\sigma(k(y)) = k(y_1(1 + \varepsilon_1), \dots, y_m(1 + \varepsilon_m)) = k(x'')$, because $r_i \in k^\times$. This proves part 2.

(e) Transport. The map $\sigma$ sends $k(y)$ onto $k(x'')$ and $k(y, s'_1)$ onto $k(x'', s'_1)$, it fixes $s'_1$ and $s'_2$, and it keeps $\nu$. So for $a \in k(y)$ we have $\nu(s'_1 - \sigma a) = \nu(\sigma(s'_1 - a)) = \nu(s'_1 - a)$, and the same holds for the values of polynomials. So the set $\nu(s'_1 - k(x''))$ and the type of $s'_1$ over $k(x'')$ are those over $k(y)$. The same holds for $s'_2$ over $k(x'', s'_1)$. Also $K'' = \sigma(K)$ is immediate over $k(x'')$, and $h(K'') = \sigma(N) = N$. This proves part 3. Since $s'_2$ has the transcendental type over $k(x'', s'_1)$ with a finite distance, it is good over $k(x'', s'_1)$, and $(s'_1, s'_2)$ is an HGP$_{x''}$ of $N$. $\square$

No new constants enter this proof. The automorphism $\sigma$ is the identity on $k$, and the translations $c_1$ and $c_2$ lie in the base fields.

**Corollary 9.118.10 ((BC) holds).** Let $(F, \nu) \in \mathcal P_m$ have full $p$-degree. If $N = F^h$ has an HGP$_{x'}$ for one value basis $x' \in N^m$, then $N$ has an HGP$_x$ for each value basis $x \in N^m$. In particular (BC) of Definition 9.118.3 holds.

Status: a result of this project from the mg2d research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Theorem 9.118.9. $\square$

**Corollary 9.118.11 (the members of $\mathcal Y$ have M).** Let $(G, \nu) \in \mathcal Y$, with $G \in \mathcal P_m$. Then for each value basis $x \in G^m$, the field $G$ contains a T5 field $K'$ for $x$ in cell 2, whose data are data of T5-R with $\tau = 2$ and whose henselization is $G^h$. Also M($G$) holds.

Status: a result of this project from the mg2, mg2b and mg2d research notes, checked by the referee reports on them. The proof combines Theorem 9.118.5 with Corollary 9.118.10.

This statement is not in Lean.

*Proof.* The value group $\Gamma_G$ is isomorphic to $\mathbb Z^m$, so a value basis $x \in G^m$ exists. By definition $G^h$ has an HGP$_{x'}$ for some value basis $x'$. Corollary 9.118.10 gives an HGP$_x$ of $G^h$, say $(s_1, s_2)$. Theorem 9.118.5, part 3, gives the field $K'$. By Lemma 9.118.6 the field $K_0(s_1, s_2)$ lies in cell 2, so Theorem 9.3.3 gives M($K_0(s_1, s_2)$). By Lemma 9.118.1, $\tau_x(G) = 2$, so $(G, x)$ is in Setting G with $\tau = 2$, and $G^h = h(K_0(s_1, s_2))$. Theorem 9.60.4, part 3, gives M($G$). $\square$

**Corollary 9.118.12 ((MG)$_2$ is the narrow free statement).** Let $x$ be a value basis.

1. For each datum $F$ of T5-R for $x$ with $\tau(F) = 2$, $N = F^h$ has an HGP$_x$ if and only if $N$ has an HGP$_{x'}$ for some value basis $x' \in N^m$. So $X_x$ is the narrow free class: $X_x = \{F \in X_x : N \text{ has no HGP}_{x'} \text{ for any } x'\}$.
2. $X_x$ is the class of the data of T5-R for $x$ with $\tau = 2$ that lie in the broad free class $X^{\rm free}_N(m)$.
3. (MG)$_2$ holds if and only if narrow (MG)$_2^{\rm free}$ holds.
4. An NG base $F$ with $\tau(F) = 2$ is not in $\mathcal Y$. So it has no GGP over $F^h$, for any value basis.

Status: a result of this project from the mg2d research notes, in the form of the repair R3 of the referee report on them, which we apply. A member of the broad free class need not be a datum, since it need not be rational over $k(x')$ for any value basis $x'$. So the broad free class is not a subclass of $X_x$, and part 2 is the correct form of the claim "$X_x = X^{\rm free}_N$" of the notes.

This statement is not in Lean.

*Proof.* (1) One direction is trivial, and the other is Corollary 9.118.10. Each datum of T5-R with $\tau = 2$ has full $p$-degree by Lemma 9.118.1.

(2) Let $F \in X_x$. Then $F \in \mathcal P_m$ has full $p$-degree and M($F$), and by part 1 it is not in $\mathcal Y$. So $F$ is in the broad free class. Conversely, a datum of T5-R for $x$ with $\tau = 2$ in the broad free class has M and has no HGP for any basis, so it lies in $X_x$.

(3) By Lemma 9.118.4, part 3, (MG)$_2$ says that each $X_x$ is empty. By part 1 this is narrow (MG)$_2^{\rm free}$.

(4) By Lemma 9.99.3, part 3, $F^h$ has no HGP$_x$. By Corollary 9.118.10 it has no HGP$_{x'}$ for any value basis $x'$, so $F \notin \mathcal Y$. By Theorem 9.118.5, part 4, $F$ has no GGP over $F^h$. $\square$

Part 4 makes the transfer of Proposition 3.3 of the mg2 notes vacuous. That proposition derives (SEP-NG) over an NG base at $\tau = 2$ that has a GGP for some basis, and no NG base at $\tau = 2$ has one.

### Part C. The descent (RD$_2$) and the forms of M2

**Proposition 9.118.13 ((RD$_2$) and the henselization).** Fix $m$.

1. If (O2)$_m$ is empty, then (RD$_2$)$_m$ holds. M2$_m$ gives (RD$_2$)$_m$.
2. (RD$_2$)$_m$ holds if and only if, for all pairs $G, G' \in \mathcal P_m$ of full $p$-degree with $G^h = G'^h$, M($G$) implies M($G'$).

Status: a result of this project from the mg2b research notes (Proposition 4.1, parts 1 and 2), checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* (1) Let $K$ be a datum of T5-R with $\tau = 2$ and this $m$. If $K$ lies in cell 1, 2 or 3, then $K^h$ has an HGP (Lemma 9.99.2), and Corollary 9.60.7, part 1, gives M($K$). If $K$ lies in cell 4 and M($K$) fails, then $K$ lies in (O2) by Remark 9.19.1. So if (O2)$_m$ is empty, each such $K$ has M, and (RD$_2$)$_m$ holds. M2$_m$ gives M($K$) directly.

(2) Let the condition hold. In (RD$_2$)$_m$, we have $K \subseteq G \subseteq K^h$, so $K^h = G^h$, and M($G$) gives M($K$). Conversely, let (RD$_2$)$_m$ hold, and let $G, G'$ be as stated with M($G$). Put $N = G^h$, and take a value basis $x' \in G'^m$. The field $G(x')$ lies in $N$ and is finite over $G$, so Lemma 3.45.8 gives M($G(x')$). It lies in $\mathcal P_m$, with the value group $\Gamma_N$. Theorem 9.77.2 for $(G(x'), x')$ gives $t_1, t_2 \in G(x')$ such that $K' = k(x', t_1, t_2)$ is a T5 field of $G(x')$ with $h(K') = N$. So $K' \subseteq G(x') \subseteq K'^h$. By Lemma 9.118.1, $\tau_{x'}(G(x')) = 2$, and Corollary 9.60.8, part 1, makes $K'$ a datum of T5-R with $\tau = 2$. (RD$_2$)$_m$ gives M($K'$). By Lemma 9.118.1, $\tau_{x'}(G') = 2$, and $G'^h = N = h(K')$. Theorem 9.60.4, part 3, for $(G', x')$ gives M($G'$). $\square$

**Corollary 9.118.14 ((RD$_2$) holds on $\mathcal Y$).** Let $K = k(x, t_1, t_2)$ be a datum of Target T5 with $\tau(K) = 2$, and let $G$ be a field with $K \subseteq G \subseteq K^h$. If $G \in \mathcal Y$, then M($K$) holds. So each counterexample $(K, G)$ to (RD$_2$) has $G$ in the broad free class.

Status: a result of this project from the mg2d research notes (Corollary E1), checked by the referee report on them, with its repair R6, which we apply: Lemma 9.24.16 gives both finite distances.

This statement is not in Lean.

*Proof.* The field $K^h = G^h$ has an HGP for some value basis. Corollary 9.118.10 gives an HGP$_x$ for the basis $x$ of $K$. Lemma 9.24.16, applied with $F' = F = K$, shows that both distances of $K$ are finite, so $K$ is a datum of T5-R. Corollary 9.60.7, part 1, gives M($K$). For the last claim, let $(K, G)$ be a counterexample. Then $G \in \mathcal P_m$, M($G$) holds, and $\hat G = \hat K$ has full $p$-degree by Lemma 9.118.1. By the first claim $G \notin \mathcal Y$, so $G$ lies in the broad free class. $\square$

**Corollary 9.118.15 (an empty broad free class gives (RD$_2$)).** If $X^{\rm free}_N(m)$ is empty, then (RD$_2$)$_m$ holds.

Status: a result of this project from the mg2d research notes (Corollary E2), checked by the referee report on them, which found it correct. It is Proposition 4.1, part 3, of the mg2b notes, with (BC) from Corollary 9.118.10.

This statement is not in Lean.

*Proof.* Corollary 9.118.14. $\square$

The converse, that (RD$_2$)$_m$ gives an empty broad free class, is open. (RD$_2$) moves M down to $K$, and it gives no generalized good pair. By Theorem 9.118.16 the converse is the same as the statement that (RD$_2$)$_m$ gives (MG)$_2$ at $m$.

**Theorem 9.118.16 (the broad free statement).** Fix $m$. The broad free class $X^{\rm free}_N(m)$ is empty if and only if (MG)$_2$ holds for this $m$ and (RD$_2$)$_m$ holds.

Status: a result of the referee report on the mg2d research notes (repair R3), which states and proves it.

This statement is not in Lean.

*Proof.* Let the broad class be empty. By Corollary 9.118.12, part 2, each $X_x$ with this $m$ is empty, so (MG)$_2$ holds for this $m$. Corollary 9.118.15 gives (RD$_2$)$_m$.

Conversely, let (MG)$_2$ and (RD$_2$)$_m$ hold, and let $F$ lie in the broad class. Take a value basis $x' \in F^m$. Since M($F$) holds, Theorem 9.77.2 for $(F, x')$ gives $t_1, t_2 \in F$ such that $K = k(x', t_1, t_2)$ is a T5 field of $F$ with $h(K) = F^h$. So $K \subseteq F \subseteq K^h$ (Proposition 11.31.5). By Lemma 9.118.1, $\tau_{x'}(F) = 2$, and Corollary 9.60.8, part 1, makes $K$ a datum of T5-R with $\tau = 2$. (RD$_2$)$_m$ gives M($K$). The field $N = K^h$ has no HGP for any basis, so $K \in X_{x'}$. This contradicts (MG)$_2$. $\square$

**Theorem 9.118.17 (forms of M2).** Fix $m$. These statements are equivalent.

1. M2$_m$ (Definition 9.113.1, part 2).
2. M holds on each $(G, \nu) \in \mathcal P_m$ of full $p$-degree.
3. Each $(G, \nu) \in \mathcal P_m$ of full $p$-degree has a value basis $x' \in G^m$ and a T5 field $K'$ for $x'$ with $K' \subseteq G \subseteq K'^h$ and $K'$ not in (O2) for $x'$.
4. (O2)$_m$ is empty, (SEP) holds, and (SEP-NG)$_{\tau=2}$ holds over the NG bases with $\tau = 2$. This is part (iii) of Theorem 9.113.4.

Status: a result of this project from the mg2 research notes (Theorem 3.4), checked by the referee report on them, which found it correct relative to Theorem 9.113.4.

This statement is not in Lean.

*Proof.* (1) $\Leftrightarrow$ (2). By Lemma 9.118.1, $\tau_x(G) = 2$ for one value basis $x \in G^m$ if and only if $G$ has full $p$-degree.

(2) $\Rightarrow$ (3). Let $x$ be a value basis in $G^m$. M($G$) holds. Theorem 9.77.2 for $(G, x)$ gives $t_1, t_2 \in G$ such that $K = K_0(t_1, t_2)$ is a T5 field of $G$ with $h(K) = G^h$, so $K \subseteq G \subseteq K^h$. By Lemma 9.60.1, part 2, $\tau(K) = 2$, so $K$ has full $p$-degree and M($K$) holds by (2). Fields of (O2) do not have M (Remark 9.19.1). So $K$ is not in (O2).

(3) $\Rightarrow$ (2). By Lemma 9.118.1 and Corollary 9.60.8, part 1, $K'$ is a datum of T5-R with $\tau = 2$. In cells 1 to 3 it has M by Lemma 9.99.2 and Corollary 9.60.7, part 1. In cell 4 it has M by Remark 9.19.1, since it is not in (O2). Also $G^h = K'^h$, and Theorem 9.60.4, part 3, for $(G, x')$ gives M($G$).

(1) $\Leftrightarrow$ (4). This is Theorem 9.113.4, (i) $\Leftrightarrow$ (iii). $\square$

**Remark 9.118.18 (on the form with the free class).** The mg2 notes also state (4) with (SEP-NG) only over the NG bases in the free class, and they derive it over the other NG bases by a transfer through a change of basis (Proposition 3.3 of those notes). By Corollary 9.118.12, part 4, there are no other NG bases at $\tau = 2$. If (O2)$_m$ is empty, then by Theorem 9.113.9, part 3, each NG base with $\tau = 2$ lies in $X$, so in $X_x$ for its basis $x$, which is the narrow free class. So that form of (4) is part (iii) of Theorem 9.113.4 again, and the transfer adds nothing. In particular (O2)$_m = \emptyset$, (SEP) and narrow (MG)$_2^{\rm free}$ at $m$ together give M2$_m$, since (SEP-NG)$_{\tau=2}$ is then vacuous.

### Part D. Closure of $\mathcal Y$

In this part we go through the statements of the handbook that prove M for a field of $\mathcal P_m$ at full $p$-degree, and we show that each of them gives a field in $\mathcal Y$ when its input fields are in $\mathcal Y$. The main new case is a ramified step of degree $p$.

**Proposition 9.118.19 (a step of Theorem 11.31.6 over a fixed base).** Let $(E, \nu) \in \mathcal P_m$ have full $p$-degree, let $(B, \eta)$ be a GGP of $E$ over $E^h$, and let $F = E(\theta)$ be a step of Theorem 11.31.6, with $E^h \subseteq F^h$.

1. If $\theta^\ell = g$ with a prime $\ell \ne p$ and $\nu(g) \notin \ell\Gamma_E$, then $F \in \mathcal Y$.
2. If $\theta^p = g$ with $\nu(g) \notin p\Gamma_E$, and (Rad$_B$) holds, that is $g = bv^p$ with $b \in h(B)$ and $v \in E^h$, then $F \in \mathcal Y$.
3. If $\wp(\theta) = f$ is a step of Theorem 11.31.6, part 2, and (AS$_B$) holds, that is $f = b + \wp(v)$ with $b \in h(B)$ and $v \in E^h$, then $F \in \mathcal Y$.

Status: a result of this project from the mg2b research notes (Proposition 2.4), checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* The field $F$ lies in $\mathcal P_m$: its value group contains $\Gamma_E$ with finite index and is torsion free, so it is isomorphic to $\mathbb Z^m$, and its residue field is $k$. It has full $p$-degree by Lemma 6.2.1, since $\hat F$ is finite over $\hat E$. By Theorem 9.118.5, part 1, $\Gamma_B = \Gamma_E$.

In each case we find $b \in h(B)$ and an element $\beta \in F^h$, algebraic over $B$, such that $\theta$ lies in the field generated by $h(B(b, \beta))$ and $E^h$. Put $B_1 = B(b, \beta)$. It is finitely generated over $k$, it lies in $F^h$, and it is algebraic over $B$. By Lemma 9.118.2 for $E$, $\eta$ is not dense over $B$, so it has the transcendental type over $B$ with a finite distance. Lemma 9.6.1, part 3, gives the same over $B_1$, so $\eta$ is good over $B_1$. The field $h(B_1(\eta))$ in $F^h$ is henselian and contains $E$, so it contains $E^h$. It contains $b$ and $\beta$, so it contains $\theta$ and $F$. So $(B_1, \eta)$ is a GGP of $F$ over $F^h$, and $F \in \mathcal Y$ by Theorem 9.118.5, part 4.

(1) Take $b \in B$ with $\nu(b) = \nu(g)$. The residue of $u = g/b$ is some $c \in k^\times$, and $c = c_0^\ell$ with $c_0 \in k$. The polynomial $X^\ell - u/c_0^\ell$ has the simple residue root $1$, because $\ell \ne p$. Hensel's lemma in $E^h$ gives $v \in E^h$ with $v^\ell = u/c_0^\ell$. Put $\beta = \theta/(c_0v)$. Then $\beta^\ell = b$ and $\theta = c_0v\beta$.

(2) Put $\beta = \theta/v$. Then $\beta^p = b$ and $\theta = v\beta$.

(3) Put $\beta = \theta - v$. Then $\wp(\beta) = b$ and $\theta = \beta + v$. $\square$

**Proposition 9.118.20 (what (Rad$_B$) costs for a fixed base).** In Proposition 9.118.19, part 2, (Rad$_B$) puts $g$ into the subfield $\hat E^p(\hat B)$ of $\hat E$, and $[\hat E^p(\hat B) : \hat E^p] \le p^{m+1} < [\hat E : \hat E^p]$.

Example. Let $E = K_0(t_1, t_2)$ be a datum of T5-R in cell 2 with $\tau(E) = 2$ and $\nu(t_2) > 0$. Let $B = K_0(t_1)$ and $g = x_1(1 + t_2)$. Then $\nu(g) = \nu(x_1) \notin p\Gamma_E$, and (Rad$_B$) fails.

Status: a result of this project from the mg2b research notes (Proposition 2.5), checked by the referee report on them, with its repair: the example needs $\nu(1 + t_2) = 0$. We normalize by $\nu(t_2) > 0$. If $\nu(t_2) \le 0$, an affine change $t_2 \mapsto (t_2 - c)/b$ with $c \in K_0(t_1)$ and $b \in K_0^\times$ reaches this normalization. It keeps the field, the distance up to a shift and the type, so it keeps cell 2. This is repair 6 of the referee report on the mg2c notes.

This statement is not in Lean.

*Proof.* The field $h(B)$ lies in the closure $\hat B$ (Theorem 4.2.11, part 3), and $(E^h)^p \subseteq \hat E^p$. So $h(B)(E^h)^{\times p} \subseteq \hat E^p(\hat B)$. By the text after Theorem 9.85.3, $[\hat B : \hat B^p] \le p^{m+1}$, so $\hat B = \hat B^p(\beta_B)$ for a set $\beta_B$ of at most $m + 1$ elements. Since $\hat B^p \subseteq \hat E^p$, we get $\hat E^p(\hat B) = \hat E^p(\beta_B)$, of degree at most $p^{m+1}$ over $\hat E^p$.

Example. We have $E = E^p(x, t_1, t_2)$. So $\hat E^p(x, t_1, t_2)$ is a finite extension of the complete field $\hat E^p$ that contains $E$. It is closed (Lemma 9.85.1), so it is $\hat E$. Its degree over $\hat E^p$ is at most $p^{m+2}$, and $[\hat E : \hat E^p] = p^{m+2}$ (Theorem 9.93.2, part 2). So $(x, t_1, t_2)$ is $p$-independent in $\hat E$. The field $\hat E^p(x, t_1)$ is closed (Lemma 9.85.1) and contains $B$, so it contains $\hat B$ and $\hat E^p(\hat B)$. If $g$ were in $\hat E^p(\hat B)$, then $1 + t_2 = g/x_1$ and $t_2$ would lie in $\hat E^p(x, t_1)$. This contradicts the $p$-independence. $\square$

So for a fixed base, (Rad$_B$) is a condition of positive codimension on $g$. Theorem 9.118.21 does not keep the base fixed. It changes the value basis so that $g$ becomes a basis element up to a unit, and Corollary 9.118.10 gives a base for the new basis.

**Theorem 9.118.21 (Theorem Q: the steps of Theorem 11.31.6 keep $\mathcal Y$).** Let $E \in \mathcal Y$, and let $F = E(\theta)$ be a step of Theorem 11.31.6 of either kind, for any prime $\ell$, with $E^h \subseteq F^h$. Then $F \in \mathcal Y$. This covers the steps $\theta^p = g$ with any unit part of $g$, and the Artin-Schreier steps.

Status: a result of this project from the mg2d research notes (Theorem Q), checked by the referee report on them, which redid the arithmetic of both cases and found the proof correct. The arithmetic of the $p$-radical case is Proposition 5.3 of the mg2c notes, which the referee report on them also checked.

This statement is not in Lean.

*Proof.* As in the proof of Proposition 9.118.19, $F \in \mathcal P_m$ has full $p$-degree. Put $N_E = E^h$, and fix a value basis $x \in E^m$. By Corollary 9.118.10, $N_E$ has an HGP for each value basis in $N_E^m$.

Case $\ell \ne p$. Proposition 9.118.19, part 1, with any GGP of $E$ over $N_E$ (Theorem 9.118.5, part 4).

Case $\ell = p$. Write $\nu(g) = \sum_ic_i\nu(x_i)$ with $c \in \mathbb Z^m$, and $c = dc^0$ with $c^0$ primitive and $d \ge 1$. Since $\nu(g) \notin p\Gamma_E$, $p$ does not divide $d$. Complete $c^0$ to a matrix in $GL_m(\mathbb Z)$, and let $x''$ be the monomial basis with $x''_1 = x^{c^0}$. Then $k(x'') = k(x)$, and $g = (x''_1)^dw$ with $w \in E$ and $\nu(w) = 0$. Choose integers $r, s$ with $rd + sp = 1$, and put $y' = \theta^r(x''_1)^s \in F$. Then
$$y'^p = g^r(x''_1)^{sp} = (x''_1)^{rd + sp}w^r = x''_1w^r, \qquad y'^d = \theta^{rd}(x''_1)^{sd} = \theta^{1 - sp}(x''_1)^{sd} = \theta w^{-s}.$$
So $\theta = y'^dw^s \in E(y')$, and $F = E(y')$. Put $x'''_1 = x''_1w^r \in E$. Then $\nu(x'''_1) = \nu(x''_1)$, so $x''' = (x'''_1, x''_2, \dots, x''_m)$ is a value basis in $E^m$, and $\nu(x'''_1) \notin p\Gamma_E$ because $c^0$ is primitive. By Corollary 9.118.10, $N_E$ has an HGP$_{x'''}$, say $(s_1, s_2)$. Put $B = k(x''', s_1)$. Then $(B, s_2)$ is a GGP of $E$ over $N_E$, and $y'^p = x'''_1 \in B$. So (Rad$_B$) holds for the step $F = E(y')$ with $v = 1$, and Proposition 9.118.19, part 2, gives $F \in \mathcal Y$. No condition on $w$ is used.

Artin-Schreier case. By Step 1 of the proof of Theorem 11.31.6, there is $a_0 \in E$ such that $f' = f - \wp(a_0)$ has $\nu(f') < 0$ and $\nu(f') \notin p\Gamma_E$. Put $y = \theta - a_0$. Then $\wp(y) = f'$ and $F = E(y)$. As in the last case, write $\nu(f') = -d\nu(x''_1)$ with $x''_1$ a primitive monomial in $x$, $d \ge 1$, $p \nmid d$, and $k(x'') = k(x)$. Then $f' = (x''_1)^{-d}v$ with a unit $v \in E$. Let $c \in k^\times$ be the residue of $v$, and write $v = c(1 + \varepsilon)$ with $\nu(\varepsilon) > 0$. The polynomial $X^d - (1 + \varepsilon)$ has the simple residue root $1$, because $p \nmid d$. Hensel's lemma in $N_E$ gives $z \in N_E$ with $z^d = 1 + \varepsilon$. Choose $c_0 \in k$ with $c_0^{-d} = c$. Then
$$f' = c_0^{-d}(x''_1)^{-d}z^d = (x'''_1)^{-d}, \qquad x'''_1 = c_0x''_1/z \in N_E.$$
Since $\nu(x'''_1) = \nu(x''_1)$, $x''' = (x'''_1, x''_2, \dots, x''_m)$ is a value basis in $N_E^m$. It need not lie in $E^m$, and Corollary 9.118.10 allows this. It gives an HGP$_{x'''}$ of $N_E$, say $(s_1, s_2)$. Put $B = k(x''', s_1) \subseteq N_E$. Then $(B, s_2)$ is a GGP of $E$ over $N_E$, and $f = f' + \wp(a_0)$ with $f' \in B$ and $a_0 \in E$. So (AS$_B$) holds, and Proposition 9.118.19, part 3, gives $F \in \mathcal Y$. $\square$

**Proposition 9.118.22 (flags).** Let $(F, \nu) \in \mathcal P_m$ have full $p$-degree, and let $(K, y)$ be a flag of $F$ in the sense of Section 9.84, with $y = (y_1, \dots, y_r)$. Put $s = \operatorname{rr}\Gamma_K$.

1. $s = m - r$, $K \in \mathcal P_s$, and $K$ has full $p$-degree, that is $[\hat K : \hat K^p] = p^{s+2}$. Also $s \ge 2$. So a flag needs $m \ge 3$, and there is no flag at $m = 2$.
2. If $K \in \mathcal Y$, then $F \in \mathcal Y$.
3. If $F$ lies in the broad free class $X^{\rm free}_N(m)$, then $K$ lies in $X^{\rm free}_{K^h}(s)$, with $2 \le s \le m - 1$.

Status: a result of this project from the mg2b research notes (Proposition 2.3), checked by the referee report on them, which found all three parts correct.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.84.1, part 1, $y$ is algebraically independent over $K$, and $\Gamma_{K(y)} = \Gamma_K \oplus \bigoplus_j\mathbb Zw_j$ with $w_j = \nu(y_j)$. As in the proof of Proposition 9.84.4, $F$ is algebraic over $K(y)$ and $\Gamma_F = \Gamma_{K(y)}$. So $\operatorname{trdeg}_kK + r = m + 2$ and $s + r = m$. The group $\Gamma_K$ is a subgroup of $\Gamma_F \cong \mathbb Z^m$, so $\Gamma_K \cong \mathbb Z^s$. The residue field of $K$ is $k$, and $K$ is finitely generated over $k$. So $K \in \mathcal P_s$. By the text after Theorem 9.85.3, $[\hat K : \hat K^p] \le p^{s+2}$. The field $h(K(y))$ lies in the closure of $K(y)$ (Theorem 4.2.11, part 3), so $F$ does too, and Theorem 9.85.3 gives $p^{m+2} \le [\hat K : \hat K^p]p^r$. So $[\hat K : \hat K^p] = p^{s+2}$. If $s = 1$, then $\Gamma_K$ is cyclic, and Lemma 9.85.2 gives $[\hat K : \hat K^p] = p < p^3$. So $s \ge 2$, and $r \ge 1$ gives $m \ge 3$.

(2) By Theorem 9.118.5, part 4, $K$ has a GGP $(L, \eta)$ over $K^h$. We work inside $N = F^h$, which contains $K^h$. By Lemma 9.118.2 for $K$, $\eta$ is not dense over $L$. So $\lambda = \operatorname{dist}(\eta, L)$ is finite, and the type of $\eta$ over $L$ is transcendental. By Lemma 3.58.4, part 3, $L(\eta)/L$ is immediate, so each value $\nu(\eta - a)$ with $a \in L$ is less than $\lambda$. The group $\Gamma_{L(\eta)}$ lies in $\Gamma_{K^h} = \Gamma_K$, so the values $w_j$ are $\mathbb Q$-independent modulo $\Gamma_{L(\eta)}$. Put $L' = L(y)$.

(a) By Lemma 6.16.1, part 4, $y$ is algebraically independent over $L(\eta)$. So $\eta$ is transcendental over $L'$.

(b) Let $a = P(y)/Q(y) \in L'$, with $P = \sum_\alpha p_\alpha y^\alpha$ and $Q = \sum_\alpha q_\alpha y^\alpha$ over $L$ and $Q \ne 0$. By Lemma 6.16.1 over $L$, one index $\alpha_0$ gives the least value among the terms of $Q(y)$, and $\nu(Q(y)) = \nu(q_{\alpha_0}) + \alpha_0 \cdot w$. By Lemma 6.16.1 over $L(\eta)$, $\nu(Q(y)\eta - P(y))$ is the least of the values $\nu(q_\alpha\eta - p_\alpha) + \alpha \cdot w$. So $\nu(\eta - a) \le \nu(\eta - p_{\alpha_0}/q_{\alpha_0}) < \lambda$. Since $L \subseteq L'$, $\operatorname{dist}(\eta, L') = \lambda$, and the supremum is not attained.

(c) By Lemma 3.58.4, part 2, there is a pCs $(c_n)$ in $L$ of transcendental type over $L$ with the limit $\eta$, whose values increase and are cofinal in $\nu(\eta - L)$. By (b) they are cofinal in $\nu(\eta - L')$. Let $f \in L'[X]$ be nonzero. Choose $Q \in L[y]$, nonzero, with $Q(y)f = \sum_\alpha f_\alpha(X)y^\alpha$, $f_\alpha \in L[X]$, not all zero. For each $f_\alpha \ne 0$, $\nu(f_\alpha(c_n))$ is constant for large $n$. By Lemma 6.16.1, $\nu(Q(y)) + \nu(f(c_n))$ is the least of the values $\nu(f_\alpha(c_n)) + \alpha \cdot w$, so it is constant for large $n$. So $(c_n)$ is a pCs in $L'$ of transcendental type, and Lemma 3.58.4, part 1, makes the type of $\eta$ over $L'$ transcendental. By (b) it is not dense.

So $\eta$ is good over $L'$, and $L' \subseteq N$ is finitely generated over $k$. Also $K \subseteq h(L(\eta)) \subseteq h(L'(\eta))$ and $y \in L'$, so $K(y) \subseteq h(L'(\eta))$ and $F \subseteq h(K(y)) \subseteq h(L'(\eta))$. So $(L', \eta)$ is a GGP of $F$ over $N$, and $F \in \mathcal Y$.

(3) A flag includes M($K$). By part 1, $K \in \mathcal P_s$ has full $p$-degree. If $K$ were in $\mathcal Y$, part 2 would put $F$ in $\mathcal Y$. $\square$

**Proposition 9.118.23 (the routes that never act at full $p$-degree).** Let $(G, \nu) \in \mathcal P_m$ have full $p$-degree.

1. Let $U \subseteq G$ be a subfield with $\operatorname{trdeg}_kU = m + 1$, and let $t \in G$ with $G$ algebraic over $U(t)$. Then $\operatorname{dist}(t, U^{ac}) < \infty$.
2. Let $K_0(t_1, t_2)$ be a T5 presentation inside $G^h$ that has full $p$-degree, for any value basis and in either order of $t_1$ and $t_2$. Put $U = K_0(t_2)$. No sequence $(b_n)$ of elements algebraic over $U$ has $\nu(t_1 - b_n) \to \infty$. So (R4) of Definition 9.96.1 fails, the Krasner towers of Definition 9.100.1 do not exist, the cofinal Krasner approximation of Definition 9.98.3 fails, $t_1$ is not Krasner approximable over the closure of $U$ (Lemma 9.98.4), and $G$ lies neither in the Krasner class of Definition 9.69.1, part 1, nor in its mirror class.
3. The field $G$ is not algebraic over a field $E(y)$ with $E$ dense in $E(y)$, as in Proposition 3.45.10. Condition (C) holds at no element.
4. Let $G$ lie in cell 4 with $\tau = 2$ and outside (O). Then the source of M($G$) in Theorem 9.10.16, part 1, is a datum $(B, \eta)$ of Theorem 9.4.6 with $h(B(\eta)) = G^h$.

Status: a result of this project from the mg2b research notes (Propositions 2.1 and 2.2), checked by the referee report on them, with its repairs, which we apply. The list of part 2 includes Section 9.100, and the argument for dense steps in part 3 is the repaired one.

This statement is not in Lean.

*Proof.* (1) The field $U(t)$ lies in $G$, and $G$ is finite over $U(t)$, so $U(t) \in \mathcal P_m$, and $U(t)$ has full $p$-degree by Lemma 6.2.1 for the completions. Lemma 9.118.2 for $U(t)$, with $B = U$ and $\eta = t$, gives $\operatorname{dist}(t, U^{ac}) < \infty$.

(2) Part 1 for the field $K_0(t_1, t_2) = U(t_1)$ gives $\operatorname{dist}(t_1, U^{ac}) < \infty$. A sequence as stated would give $\operatorname{dist}(t_1, U^{ac}) = \infty$. Each of the named conditions asks for such a sequence: (R4) with $b_n$ algebraic over $U$; a Krasner tower with $b_n$ separable algebraic over $U$; cofinal Krasner approximation with approximants in $U^{\rm sep}$; Krasner approximability, which is cofinal Krasner approximation by Lemma 9.98.4; and the Krasner class and its mirror class, which ask for Krasner approximability. So none of them holds, and the theorems of Sections 9.96, 9.98 and 9.100 that assume them do not apply.

(3) In the situation of Proposition 3.45.10, $E(y)$ lies in the closure $\hat E$, and $\operatorname{trdeg}_kE \le m + 1$. Let $g_1, \dots, g_r$ generate $G$ over $E(y)$, and put $K = E(g_1, \dots, g_r)$. Then $G \subseteq K(y)$ lies in the closure of $K$, and $\operatorname{trdeg}_kK \le m + 1$. Theorem 9.85.3 with $r = 0$ and the text after it give $[\hat G : \hat G^p] \le p^{m+1}$. This contradicts full $p$-degree. Condition (C) is excluded by Proposition 9.8.20 and Proposition 9.8.8, part 2.

(4) Theorem 9.10.16, part 1, gives M($G$) from (C) or from a datum $(B, \eta)$ of Theorem 9.4.6. (C) is excluded by part 3. For a datum, $B(\eta) \subseteq G^h$ and $G \subseteq h(B(\eta))$, so $h(B(\eta)) = G^h$. $\square$

So the routes of Sections 9.92 and 9.96 to 9.102 to M work at $\tau \le 1$ only, and at $\tau = 2$ the route of Theorem 9.10.16 moves M between fields with the same henselization.

**Definition 9.118.24 (the inventory).** These are the statements of the handbook that prove M for a field of some $\mathcal P_m$, in seven groups.

- (I1) Good elements over a base of transcendence degree $m + 1$: Theorem 3.58.7, Corollary 9.4.8, part 1, Theorem 10.1.1, Corollary 10.7.7, Proposition 3.59.25, Theorem 3.59.13, Proposition 3.59.22, Corollary 3.59.11, Theorem 3.59.14, part 2 (for M($F'$)), Proposition 11.37.6, and Theorem 9.7.2, cases 1 to 4, 8 and 9.
- (I2) Steps that keep the henselization: Lemma 3.45.8, Theorem 9.4.6, Theorem 9.60.4, part 3, Corollary 9.60.6, Proposition 11.31.5, Theorem 5.10.3, Corollary 5.10.4, Lemma 7.5.5, Lemma 8.4.3, Proposition 14.9.6.
- (I3) Flags: Theorem 9.84.1 and Corollary 9.84.3.
- (I4) Ramified and tame steps: Theorem 11.31.6, Corollary 11.31.7, parts 1 to 3, Proposition 11.31.8.
- (I5) Routes that need an element at infinite distance from the algebraic closure of a base of transcendence degree $m + 1$: dense steps (Proposition 3.45.10, Proposition 8.4.7), (C), Krasner towers and cofinal Krasner approximation (Sections 9.92 and 9.96 to 9.102), dense towers (Setting 9.85.11, Theorem 9.85.14, Proposition 9.85.18, Corollary 9.85.20), and Theorem 9.7.2, case 7.
- (I6) Leaves at other ranks or levels: Theorem 5.1.1, Theorem 7.14.1, Theorem 3.47.2, Theorem 3.48.7, Theorem 4.8.24. They give M at full $p$-degree only as M of a base in (I1) or (I3).
- (I7) Descents that keep the henselization and are not proved in general: Question 3.59.15, and Question 9.85.25 with M$^h$ of Definition 9.85.13.

The list comes from a search of the statement headers of the handbook for the conclusion M, by the mg2b notes and by the referee report on them. We do not claim that it is complete.

**Theorem 9.118.25 (Theorem D: closure of $\mathcal Y$).** All fields below are in some $\mathcal P_s$ and have full $p$-degree.

1. A field that (I1) gives at full $p$-degree is in $\mathcal Y$.
2. If $G \in \mathcal Y$ and $G'$ is finitely generated over $k$ with $G'^h = G^h$, then $G' \in \mathcal Y$. So (I2) keeps $\mathcal Y$.
3. If the base $K$ of a flag of $F$ is in $\mathcal Y$, then $F \in \mathcal Y$.
4. Let $E \in \mathcal Y$, and let $F$ be a field over $E$, finite over $E$, with $E^h \subseteq F^h$.
   - (a) If $F/E$ is a step of Theorem 11.31.6, then $F \in \mathcal Y$.
   - (b) If $F/E$ is a tower of steps of the types (a) to (d) of Corollary 3.50.15, as in Corollary 11.31.7, part 1, then $F \in \mathcal Y$.
   - (c) If $F = E(a^{1/p})$ is a step in case R, as in Corollary 11.31.7, part 3, then $F \in \mathcal Y$.
   - (d) If $[F^h : E^h]$ is prime to $p$, as in Proposition 11.31.8, then $F \in \mathcal Y$, and M($F$) holds with no descent.
   - (e) If $F/E$ is Galois and the decomposition group $D$ has an order prime to $p$, as in Corollary 11.31.7, part 2, then $F \in \mathcal Y$.
5. No statement of (I5) applies to a field at full $p$-degree.
6. Let $F$ be finitely generated over $k$. If M($F$) comes from (I7) fed by a field $G \in \mathcal Y$ with $G^h = F^h$ (for Question 3.59.15, $G = F'$ with $F \subseteq F' \subseteq F^h$; for Question 9.85.25, a field $G$ with $F \subseteq G \subseteq F^h$, $G/F$ finite and M($G$), as in Remark 9.85.26, part 1), then $F \in \mathcal Y$, and M($F$) holds with no descent.

Status: a result of this project from the mg2d research notes (Theorem D), checked by the referee report on them, which checked parts 4(b) to 4(e) against the proofs of Corollary 11.31.7 and Proposition 11.31.8 and found the theorem correct. Parts 1, 3 and 5 come from the mg2b notes and the referee report on them, whose Section 6 extends the inventory.

This statement is not in Lean.

*Proof.* Along each finite step the field stays in some $\mathcal P_s$ with full $p$-degree, by finite index, torsion freeness and Lemma 6.2.1.

(1) Each statement of (I1) gives M to a field $G$ through an element $\eta$ of the transcendental type, not dense, over a base $B$ with $G \subseteq h(B(\eta))$. At full $p$-degree, Lemma 9.118.2 makes $\operatorname{trdeg}_kB = m + 1$. So $(B, \eta)$ is a GGP of $G$ over $G^h$, and $G \in \mathcal Y$ by Theorem 9.118.5, part 4. For Proposition 11.37.6 the field gets M through such an element over $K_0(y)$ or $K_0(\theta')$, followed by Lemma 3.45.8, which keeps the henselization. The cases 8 and 9 of Theorem 9.7.2 are compositions of (I1) and (I2).

(2) $\mathcal Y$ is defined through $G^h$, and $\hat{G'} = \hat G$ has full $p$-degree.

(3) Proposition 9.118.22, part 2.

(4)(a) Theorem 9.118.21.

(b) By induction along the tower. A step of type (a) keeps the henselization, so part 2 applies. Steps of types (b) and (d) are steps of Theorem 11.31.6, and (a) applies. A step of type (c), $\theta^\ell = g$ with $\ell \ne p$, is a step of Theorem 11.31.6 if $\nu(g) \notin \ell\Gamma$. Otherwise $\theta \in E_i^h$, as in the proof of Corollary 11.31.7, part 1, and the step keeps the henselization.

(c) In the proof of Corollary 11.31.7, part 3, $E' = E(y)$ with $\nu(y^p) \notin p\Gamma_E$, which is a step of Theorem 11.31.6, part 1, with $\ell = p$ and $g = y^p$. Apply (a).

(d) The proof of Proposition 11.31.8 builds a field $G$ with $E \subseteq G \subseteq F^h$, such that $G/E$ is a tower of steps of type (c) of Corollary 3.50.15 and $G^h = F^h$. By (b), $G \in \mathcal Y$. Since $F^h = G^h$, $F \in \mathcal Y$ by part 2. Corollary 9.118.11 gives M($F$).

(e) Let $Z = F \cap E^h$ be the decomposition field. The valuation $\nu|_Z$ has one extension to $F$, so $[F^h : E^h] = [F^h : Z^h] = [F : Z] = |D|$, which is prime to $p$. Apply (d).

(5) Proposition 9.118.23, parts 1 to 3. The dense towers of Section 9.85 and the case 7 of Theorem 9.7.2 need an element in the closure of a union of fields algebraic over a base of transcendence degree $m + 1$, so at infinite distance from its algebraic closure, which Proposition 9.118.23, part 1, excludes.

(6) $F^h = G^h$, so part 2 gives $F \in \mathcal Y$, and Corollary 9.118.11 gives M($F$). $\square$

**Corollary 9.118.26 (derivations stay in $\mathcal Y$).** Let $G$ be a field at full $p$-degree whose M is obtained by finitely many steps of (I1) to (I4) and (I7), starting from fields in $\mathcal Y$ or from leaves of (I6) that enter through (I1) or (I3). Then $G \in \mathcal Y$. So $G$ does not lie in the broad free class.

Status: a result of this project from the mg2d research notes (Corollary D1), checked by the referee report on them, with its repair R4, which we apply. The mg2b notes named two places where a field of the broad free class could hide: (a) a $p$-step of Theorem 11.31.6 that fails (Rad$_B$) and (AS$_B$) for each base, and (b) a mechanism outside the inventory, for example an answer to Question 3.59.15 or Question 9.85.25 used as a descent. This corollary closes (a) completely. It closes (b) only for the descents of Question 3.59.15 and Question 9.85.25. A general mechanism outside the inventory is not touched, and the statement that no such mechanism gives M to a field outside $\mathcal Y$ is broad (MG)$_2^{\rm free}$ itself.

This statement is not in Lean.

*Proof.* Induction on the number of steps, with Theorem 9.118.25. A field of a flag base has M by an earlier step, so by induction it lies in $\mathcal Y$. By Proposition 9.118.22, part 1, the flag base has full $p$-degree, so the induction stays at full $p$-degree. $\square$

**Corollary 9.118.27 (descents at full $p$-degree).**

1. Let $F \subseteq F' \subseteq F^h$ with $F'/F$ finite and $F$ at full $p$-degree. If $F' \in \mathcal Y$, then M($F$) holds. So a counterexample to Question 3.59.15 at full $p$-degree needs $F'$ in the broad free class.
2. In Proposition 11.31.8, if $E \in \mathcal Y$ and $E$ has full $p$-degree, then M($F$) holds with no descent. The same holds for Theorem 3.59.14, part 2, when its field has full $p$-degree and its M($F'$) comes from a GGP over the henselization.
3. Question 9.85.25 at full $p$-degree: if M$^h$($F$) comes from a field $G \in \mathcal Y$ with $F \subseteq G \subseteq F^h$ and $G/F$ finite, then M($F$) holds.

Status: a result of this project from the mg2d research notes (Corollary E3), checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Each member of $\mathcal Y$ has M (Corollary 9.118.11), and $\mathcal Y$ depends only on the henselization (Theorem 9.118.25, part 2). Part 2 is Theorem 9.118.25, part 4(d), and for Theorem 3.59.14, part 2, a GGP over the henselization puts $F'$ in $\mathcal Y$ by Theorem 9.118.5, part 4. $\square$

**Remark 9.118.28 (completeness of the inventory).** The mg2d notes call the following statement (COMP): for each $m \ge 2$, each field $G \in \mathcal P_m$ at full $p$-degree with M($G$) has a derivation, that is, a finite list of fields at full $p$-degree that ends with $G$, in which each field has a GGP over its henselization (I1), or has the henselization of an earlier field (I2, I7), or is the top of a flag whose base is an earlier field (I3), or comes from an earlier field by a step of (I4). The first clause is membership in $\mathcal Y$ (Theorem 9.118.5, part 4), and the other clauses keep $\mathcal Y$ (Theorem 9.118.25). So a field has a derivation if and only if it lies in $\mathcal Y$, and (COMP) is a restatement of broad (MG)$_2^{\rm free}$. By Theorem 9.118.16 this is (MG)$_2$ together with (RD$_2$). Restricted to the data of T5-R, it is (MG)$_2$ (Corollary 9.118.12). So (COMP) is not a reduction of (MG)$_2$, and it says nothing about the handbook. This follows the repair R5 of the referee report on the mg2d notes.

A statement about the handbook is this: the inventory lists each statement of the handbook that proves M at full $p$-degree. Its status is HEURISTIC. It rests on a search of the statement headers, it does not see a proof of M placed inside the proof of another statement, and it must be done again after new sections. If it holds, Corollary 9.118.26 says that no field whose M the handbook proves lies in the broad free class.

### Part E. Explicit bases

Corollary 9.118.10 says that some HGP exists for each value basis, but its proof does not name the generators for a given new basis. In this part we name them in one useful case. Let $(x, t_1, t_2)$ be data in cell 2 with $\nu(t_2) > 0$, and put $x'_1 = x_1(1 + t_2)$. Then $K = k(x'_1, x_2, \dots, x_m, t_1, t_2)$, because $x_1 = x'_1/(1 + t_2)$. The mg2b notes asked whether the old generators still work for the new basis. We call this question Q$_{\rm pert}$: are $(x', t_1, t_2)$, with $x' = (x'_1, x_2, \dots, x_m)$, data in cell 2 of the same field? Equivalently, is $t_2$ of transcendental type over $B_d = k(x', t_1)$? The answer is yes in the cases of Theorems 9.118.30 and 9.118.31. The proofs use a valued embedding that sends $x_1$ to $x_1(1 + \delta)$ and fixes $B_d$, and one new constant $\alpha$ in the coefficient field.

**Setting E.** We keep Setting B, with $K = K_0(t_1, t_2) \subseteq \mathbb H$ and $x_i = u_i$, and we assume $\mu_2 = \nu(t_2) > 0$. So $D = \lambda_1 - \mu_1 > 0$, and the pCs $(c_n)$ in $K_0$ for $t_1$ and $(w_\rho)$ in $K_0(t_1)$ for $t_2$ are as in (F2) and (F3). Let $\alpha$ be transcendental over $k$, let $k_+$ be an algebraic closure of $k(\alpha)$, and put $\mathbb H_+ = k_+((u^{\mathbb Q\Gamma})) \supseteq \mathbb H$. The field $\mathbb H_+$ is algebraically closed and complete [Kap42]. For a subfield $L$ of $\mathbb H$ we write $L_+ = k_+L$ for the compositum in $\mathbb H_+$. So $K_{0+} = k_+(u_1, \dots, u_m)$. For a subfield $L$ of $\mathbb H$, $L^{ac}$ is its algebraic closure in $\mathbb H$, and for $e \in \mathbb Q\Gamma$ and $\theta \in \mathbb H_+$ we write $\theta_e$ for the coefficient of $u^e$ in $\theta$.

If $\nu(t_2) \le 0$, an affine change $t_2 \mapsto (t_2 - c)/b$ with $c \in K_0(t_1)$ and $b \in K_0^\times$ reaches $\nu(t_2) > 0$, as in the status of Proposition 9.118.20. When $\lambda_2 \le 0$, a translation alone does not reach it.

**Lemma 9.118.29 (the substitution with new constants).** Assume Setting E.

1. Let $L$ be a subfield of $\mathbb H$ with $K_0 \subseteq L$. Let $y \in \mathbb H$ be of transcendental type over $L$ with $\Lambda = \operatorname{dist}(y, L) < \infty$, and let $(w_\rho)$ be a pCs in $L$ with the limit $y$ whose values are cofinal in $\nu(y - L)$. Then $\operatorname{dist}(y, L_+) = \Lambda$, $y$ is of transcendental type over $L_+$, and $(w_\rho)$ is of transcendental type over $L_+$ with values cofinal in $\nu(y - L_+)$.
2. Let $\delta_1, \dots, \delta_m \in \mathbb H_+$, and let $l > 0$ with $\nu(\delta_i) \ge l$ for each $i$. Then the substitution $u_i \mapsto u_i(1 + \delta_i)$, with the identity on $k_+$, defines a valued embedding $\sigma : K_{0+} \to \mathbb H_+$, and $\nu(\sigma(b) - b) \ge \nu(b) + l$ for each $b \in K_{0+}$.
3. If also $l > D$, then $\sigma$ extends to a valued embedding $\sigma : K_{0+}(t_1) \to \mathbb H_+$ with $\sigma(t_1) = t_1$, and $\nu(\sigma(b) - b) \ge \nu(b) + l - D$ for each $b \in K_{0+}(t_1)$.

Status: part 1 is Lemma 9.20.14, which is stated in the Setting of Section 9.20, that is for $p = 2$, $\Gamma_0 = \mathbb Z + \mathbb Z\sqrt2$ and $m = 2$. Its proof is valid for any $p$, any $m$ and any value group, with $K_+ = k_+(u_1, \dots, u_m)$ in place of $k_+(u_1, u_2)$. This is repair 1 of the referee report on the mg2c research notes. Parts 2 and 3 are Lemmas 1 and 2 of the mg2c notes, checked by that report, with its repair 2 (the two-sided use of Lemma 3.58.3, part 3).

This statement is not in Lean.

*Proof.* (1) The proof of Lemma 9.20.14 uses three things. The first is the Gauss property: for a transcendence basis $A$ of $k_+$ over $k$ and elements $c_i \in \mathbb H$, $\nu(\sum_ic_i\alpha^i) = \min_i\nu(c_i)$, which holds because the coefficients of the $c_i$ lie in $k$. The second is Lemma 3.58.4, and the third is Lemma 9.6.1, part 3, in the algebraically closed field $\mathbb H_+$. None of them uses $p = 2$, $m = 2$ or the value group $\mathbb Z + \mathbb Z\sqrt2$. So the proof holds word for word.

(2) and (3). These are Steps 1 and 2 of the proof of Lemma 9.118.7, with $k_+$ in place of $k$ and $\delta_i$ in place of $\varepsilon_i$. In Step 1 the monomials $u^a$ have distinct values, and a nonzero coefficient in $k_+$ has the value $0$. Step 2 uses only $l > D$, the pCs $(c_n)$ of (F2), and its transcendental type over $K_{0+}$, which part 1 gives with $(L, y) = (K_0, t_1)$. Step 2 applies Lemma 3.58.3, part 3, on both sides: to $(c_n)$ over $K_{0+}$ and to $(\sigma c_n)$ over $\sigma(K_{0+})$. $\square$

If $k_+$ is replaced by $k$, parts 2 and 3 hold with $\mathbb H$ in place of $\mathbb H_+$, by the same proof. We use this form in Steps 0 and 6 below.

**Theorem 9.118.30 (Theorem B: the perturbed basis).** Assume Setting E and $\mu_2 > D$. Put $x'_1 = x_1(1 + t_2)$, $x' = (x'_1, x_2, \dots, x_m)$, $K'_0 = k(x')$ and $B_d = K'_0(t_1)$. Then:

1. $t_1$ is of transcendental type over $K'_0$, and $\operatorname{dist}(t_1, K'_0) = \lambda_1$;
2. $\operatorname{dist}(t_2, B_d) = \operatorname{dist}(t_2, B_d^{ac}) = \lambda_2$, the supremum is not attained in $B_d^{ac}$, and $t_2$ is of transcendental type over $B_d$;
3. $(x', t_1, t_2)$ are data of T5-R in cell 2 for the same field $K$, with the distances $\lambda_1$ and $\lambda_2$. So Q$_{\rm pert}$ has the answer yes.

Status: a result of this project from the mg2c research notes (Theorem B), checked by the referee report on them, which found it correct, with its repairs 2 and 3, which we apply.

This statement is not in Lean.

*Proof.* Step 0 (part 1). Lemma 9.118.29, parts 2 and 3, over $k$, with $\delta_1 = t_2$, $\delta_i = 0$ for $i \ge 2$ and $l = \mu_2 > D$, gives a valued embedding $\sigma_0$ of $K_0(t_1)$ into $\mathbb H$ with $\sigma_0(u_1) = x'_1$, $\sigma_0(u_i) = u_i$ for $i \ge 2$, and $\sigma_0(t_1) = t_1$. It maps $K_0$ onto $K'_0$. Extend it to a valued embedding of $K_0(t_1)^{ac}$ into $\mathbb H$, as in Step 4 below. The image of $K_0^{ac}$ is algebraically closed and algebraic over $K'_0$, so it is $K'^{ac}_0$. For $a' = \sigma_0(a)$ with $a \in K_0^{ac}$ we get $\nu(t_1 - a') = \nu(\sigma_0(t_1 - a)) = \nu(t_1 - a) < \lambda_1$ by (F2). In the same way the set $\nu(t_1 - K'_0)$ is the set $\nu(t_1 - K_0)$, so $\operatorname{dist}(t_1, K'_0) = \lambda_1$. Lemma 9.6.1, part 2, with $L = K'_0$ and $\Omega' = \mathbb H$, gives part 1.

Step 1 (the perturbation). Fix $J \ge 1$. The group $\mathbb Q\Gamma$ is dense in $\mathbb R$, for each $m \ge 1$. Choose $l \in \mathbb Q\Gamma$ with $\lambda_2 < l < \lambda_2 + 1/J$. Put $\Delta = \alpha u^l \in \mathbb H_+$, $\theta = t_2 + \Delta$ and
$$\delta = \frac{-\Delta}{1 + t_2 + \Delta}, \qquad \text{so} \qquad 1 + \delta = \frac{1 + t_2}{1 + t_2 + \Delta}.$$
Since $\nu(1 + t_2 + \Delta) = 0$, we have $\nu(\delta) = l$. Also $l > \lambda_2 > \mu_2 > D$ by (F1). Lemma 9.118.29, parts 2 and 3, with $\delta_1 = \delta$ and $\delta_i = 0$ for $i \ge 2$, gives $\sigma$ on $K_{0+}(t_1)$ with $\sigma(t_1) = t_1$.

Step 2 (extension to $t_2$). For large $\rho$, $\nu(w_\rho) = \mu_2$ by (F3), and Lemma 9.118.29, part 3, gives
$$\nu(\sigma w_\rho - w_\rho) \ge \mu_2 + l - D > l > \lambda_2 > \gamma'_\rho.$$
Also $\nu(\Delta) = l > \gamma'_\rho$. So $\nu(\theta - \sigma w_\rho) = \gamma'_\rho$, and $\theta$ is a limit of the pCs $(\sigma w_\rho)$. By Lemma 9.118.29, part 1, with $(L, y) = (K_0(t_1), t_2)$, the pCs $(w_\rho)$ is of transcendental type over $K_{0+}(t_1)$, so its image is of transcendental type over $\sigma(K_{0+}(t_1))$. Lemma 3.58.3, part 3, on both sides, as in Step 3 of the proof of Lemma 9.118.7, extends $\sigma$ to a valued embedding of $K_+ = K_{0+}(t_1, t_2)$ into $\mathbb H_+$ with $\sigma(t_2) = \theta$.

Step 3 ($\sigma$ fixes $B_d$). We have
$$\sigma(x'_1) = u_1(1 + \delta)(1 + \theta) = u_1\frac{1 + t_2}{1 + t_2 + \Delta}(1 + t_2 + \Delta) = u_1(1 + t_2) = x'_1.$$
Also $\sigma$ fixes $x_2, \dots, x_m$, $t_1$ and $k_+$. So $\sigma$ is the identity on $B_d$ and on $k_+B_d$.

Step 4 (algebraic closures). Extend $\sigma$ to a field embedding $\tilde\sigma$ of the algebraic closure $K_+^{ac}$ of $K_+$ in $\mathbb H_+$ into $\mathbb H_+$. The valuations $\nu$ and $\nu \circ \tilde\sigma$ on $K_+^{ac}$ extend the same valuation of $K_+$, so they are conjugate under an automorphism of $K_+^{ac}$ over $K_+$ [EP]. After a composition with such an automorphism, $\tilde\sigma$ keeps $\nu$. This is Step 4 of the proof of Theorem 9.20.15. Let $a \in B_d^{ac}$. Then $a \in K_+^{ac}$, and $\tilde\sigma(a)$ is a root of the minimal polynomial of $a$ over $B_d$, because $\sigma$ fixes $B_d$. All roots of this polynomial lie in the algebraically closed field $\mathbb H$, so $\tilde\sigma(a) \in B_d^{ac} \subseteq \mathbb H$.

Step 5 (the upper bound). Let $a \in B_d^{ac}$. Then
$$\nu(t_2 - a) = \nu(\tilde\sigma(t_2 - a)) = \nu(\theta - \tilde\sigma(a)).$$
The coefficient $\theta_l = (t_2)_l + \alpha$ is not in $k$, since $(t_2)_l \in k$ and $\alpha \notin k$. The coefficient $\tilde\sigma(a)_l$ lies in $k$, since $\tilde\sigma(a) \in \mathbb H$. So $\theta - \tilde\sigma(a)$ has a nonzero coefficient at $u^l$, and $\nu(t_2 - a) \le l < \lambda_2 + 1/J$. Since $J$ is arbitrary, $\nu(t_2 - a) \le \lambda_2$ for each $a \in B_d^{ac}$. One new constant is enough, so Lemma 9.8.13 is not used.

Step 6 (the lower bound). Fix a large $\rho$, and write $w_\rho = R_\rho(u_1, x_2, \dots, x_m, t_1)$ with a rational function $R_\rho$ over $k$. Let $Y \in B_d$ with $\nu(t_2 - Y) \ge \mu_2$, for example $Y = 0$. Then $\nu(Y) \ge \mu_2 > 0$, and $1 + Y$ is a unit. Put $\varepsilon = (t_2 - Y)/(1 + Y)$. Then $\nu(\varepsilon) = \nu(t_2 - Y) \ge \mu_2 > D$, and $u_1(1 + \varepsilon) = x'_1/(1 + Y)$. Lemma 9.118.29, parts 2 and 3, over $k$, with $\delta_1 = \varepsilon$ and $\delta_i = 0$ for $i \ge 2$, gives a valued embedding $\sigma^\varepsilon$ of $K_0(t_1)$. Put
$$\Phi(Y) = \sigma^\varepsilon(w_\rho) = R_\rho\Big(\frac{x'_1}{1 + Y}, x_2, \dots, x_m, t_1\Big) \in B_d.$$
Then $\nu(w_\rho - \Phi(Y)) \ge \mu_2 + \nu(t_2 - Y) - D$, so
$$\nu(t_2 - \Phi(Y)) \ge \min\big(\gamma'_\rho, \nu(t_2 - Y) + \mu_2 - D\big).$$
Put $Y_0 = 0$ and $Y_{j+1} = \Phi(Y_j)$. Since $\gamma'_\rho > \mu_2$ for large $\rho$, each $Y_j$ satisfies $\nu(t_2 - Y_j) \ge \mu_2$, and each step raises the lower bound by $\mu_2 - D > 0$ until it reaches $\gamma'_\rho$. So some $Y_j \in B_d$ has $\nu(t_2 - Y_j) \ge \gamma'_\rho$. Since $\gamma'_\rho \to \lambda_2$, $\operatorname{dist}(t_2, B_d) \ge \lambda_2$. This is the contraction of Proposition 9.20.12, with the fixed gain $\mu_2 - D$.

Step 7 (strictness and type). By Steps 5 and 6, $\operatorname{dist}(t_2, B_d) = \operatorname{dist}(t_2, B_d^{ac}) = \lambda_2$. Suppose that $\nu(t_2 - a) = \lambda_2$ for some $a \in B_d^{ac}$. The field $B_d$ lies in $K$ and contains $x'_1, x_2, \dots, x_m$, so its value group is $\Gamma$, and $\lambda_2 \in \mathbb Q\Gamma$. Choose $b \in B_d^{ac}$ with $\nu(b) = \lambda_2$, and let $c \in k^\times$ be the residue of $(t_2 - a)/b$. Then $a + cb \in B_d^{ac}$ and $\nu(t_2 - a - cb) > \lambda_2$, against Step 5. So $\nu(t_2 - a) < \lambda_2$ for each $a \in B_d^{ac}$, and Lemma 9.6.1, part 2, with $\Omega' = \mathbb H$, gives part 2.

Part 3. Since $\nu(1 + t_2) = 0$, $x'$ is a value basis. Also $K = B_d(t_2)$, because $x_1 = x'_1/(1 + t_2)$. By part 1 and Lemma 3.58.4, part 3, $t_1$ is transcendental over $K'_0$, and by part 2 $t_2$ is transcendental over $B_d$. The fields $B_d$ and $K$ lie in $K$, so they have the value group $\Gamma$ and the residue field $k$, and they are immediate over $K'_0$. So $(x', t_1, t_2)$ are data of Target T5 (Definition 9.1.1) for $K$. Parts 1 and 2 give the finite distances $\lambda_1$ and $\lambda_2$ and the transcendental type of $t_2$ over $B_d$, which is cell 2. $\square$

The proof does not use $\tau = 2$. It uses $\lambda_1 < \infty$, which gives $D < \infty$.

**Theorem 9.118.31 (Theorem A: the case $\operatorname{dist}(t_2, K_0) = \lambda_2$).** Assume Setting E, $\operatorname{dist}(t_2, K_0) = \lambda_2$ and $D \le \lambda_2$. We do not assume $\mu_2 > D$. Then parts 2 and 3 of Theorem 9.118.30 hold, with this change in part 3: $(x', t_1, t_2)$ are data of Target T5 in cell 2 for $K$. If $\tau(K) = 2$, they are data of T5-R.

Status: a result of this project from the mg2c research notes (Theorem A), checked by the referee report on them, with its repair 4, which we apply. Repair 4 supplies the two facts in part 3 that do not come from part 1 of Theorem 9.118.30, and the finite distance at $\tau = 2$.

This statement is not in Lean.

*Proof.* The supremum $\lambda_2$ of $\nu(t_2 - K_0(t_1))$ is not attained, and it is also the supremum of $\nu(t_2 - K_0)$. So there is a pCs $(w_\rho)$ in $K_0$ with the limit $t_2$ whose values $\gamma'_\rho$ increase to $\lambda_2$, and its values are cofinal in $\nu(t_2 - K_0(t_1))$. The type of $t_2$ over $K_0(t_1)$ is transcendental, so by Lemma 3.58.4, part 2, $(w_\rho)$ is of transcendental type over $K_0(t_1)$. By Lemma 9.118.29, part 1, it is of transcendental type over $K_{0+}(t_1)$. We run the proof of Theorem 9.118.30 with this pCs and these changes.

In Step 1, $l > \lambda_2 \ge D$, so Lemma 9.118.29, part 3, still gives $\sigma$ on $K_{0+}(t_1)$ with $\sigma(t_1) = t_1$. In Step 2, $w_\rho \in K_0$, and part 2 of that lemma gives $\nu(\sigma w_\rho - w_\rho) \ge \mu_2 + l > \lambda_2 > \gamma'_\rho$. Steps 3, 4, 5 and 7 do not change. In Step 6, $w_\rho = R_\rho(u_1, x_2, \dots, x_m)$ does not involve $t_1$, so part 2 of the lemma over $k$ applies to each $\varepsilon$ with $\nu(\varepsilon) > 0$, and each step of the contraction raises the bound by $\mu_2 > 0$. This gives part 2.

Part 3. By part 2, $t_2$ is transcendental over $B_d$. Since $\operatorname{trdeg}_kK = m + 2$ and $K = B_d(t_2)$, $\operatorname{trdeg}_kB_d = m + 1$. So $t_1$ is transcendental over $K'_0$. The field $B_d$ lies in $K$, so it has the value group $\Gamma$ and the residue field $k$, and it is immediate over $K'_0$. So $(x', t_1, t_2)$ are data of Target T5 for $K$, and part 2 puts them in cell 2. Cell 2 does not ask that $\operatorname{dist}(t_1, K'_0)$ is finite. If $\tau(K) = 2$, then $\tau_{x'}(K) = 2$ by Lemma 9.118.1, and Lemma 9.24.16 for the basis $x'$, with $F' = F = K$, gives $\operatorname{dist}(t_1, K'_0) < \infty$. $\square$

Part 1 of Theorem 9.118.30 is not claimed under the hypotheses of Theorem 9.118.31.

**Proposition 9.118.32 (several coordinates).** Assume Setting E and $\mu_2 > D$. Let $h_1, \dots, h_m \in k(X)$ be regular at $0$ with $h_i(0) \ne 0$, and put $x'_i = x_ih_i(t_2)$. Then $x'$ is a value basis, $K = k(x', t_1, t_2)$, $t_1$ is of transcendental type over $k(x')$ with the distance $\lambda_1$, and $t_2$ is of transcendental type over $k(x', t_1)$ with the distance $\lambda_2$, not attained in $k(x', t_1)^{ac}$. So $(x', t_1, t_2)$ are data of T5-R in cell 2 for $K$.

Status: a result of this project from the mg2c research notes (Proposition 5.2), checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The residue of $h_i(t_2)$ is $h_i(0) \ne 0$, so $h_i(t_2)$ is a unit, $x'$ is a value basis, and $x_i = x'_i/h_i(t_2)$ gives $K = k(x', t_1, t_2)$. A factor in $k^\times$ does not change $k(x')$, so we may assume $h_i(0) = 1$. Write $h_i(X) = 1 + Xq_i(X)$ with $q_i$ regular at $0$. We run the proof of Theorem 9.118.30 with these changes. In Step 0, $\delta_i = h_i(t_2) - 1 = t_2q_i(t_2)$ has $\nu(\delta_i) \ge \mu_2 > D$. In Step 1, put $1 + \delta_i = h_i(t_2)/h_i(t_2 + \Delta)$. The difference $h_i(t_2 + \Delta) - h_i(t_2)$ is $\Delta$ times an element of the valuation ring, because $h_i$ is regular at $0$ and $\nu(t_2), \nu(\Delta) > 0$. So $\nu(\delta_i) \ge l$, and Lemma 9.118.29 applies with this $l$. In Step 3, $\sigma(x'_i) = u_i(1 + \delta_i)h_i(\theta) = u_ih_i(t_2) = x'_i$. In Step 6, put $1 + \varepsilon_i = h_i(t_2)/h_i(Y)$. Then $\nu(\varepsilon_i) \ge \nu(t_2 - Y)$, and $u_i(1 + \varepsilon_i) = x'_i/h_i(Y)$ lies in $k(x', t_1)$. Steps 2, 4, 5 and 7 and part 3 do not change. $\square$

**Corollary 9.118.33 (every datum of Setting E after a translation).** Assume Setting E. Choose $c \in K_0$ with $\nu(t_1 - c) > \lambda_1 - \mu_2$, and put $t'_1 = t_1 - c$.

1. $(x, t'_1, t_2)$ satisfy Setting E, with the same $\lambda_1$, $\lambda_2$ and $\mu_2$, and with $D' = \lambda_1 - \nu(t'_1) < \mu_2$.
2. With $x'_1 = x_1(1 + t_2)$, the data $(x', t'_1, t_2)$ are data of T5-R in cell 2 for $K$, with the distances $\lambda_1$ and $\lambda_2$. The same holds for $x'_i = x_ih_i(t_2)$ as in Proposition 9.118.32.
3. Let $\tau(K) = 2$. Then $F = K(y)$ with $y^p = x_1(1 + t_2)$ has the GGP $(k(y, x_2, \dots, x_m, t'_1), t_2)$, and $F \in \mathcal Y$.
4. Let $\tau(K) = 2$, let $x''$ be a value basis with $k(x'') = K_0$, and let $F = K(y)$ with $y^p = x''_1w$, where $w$ is a unit of $K$ with $w = h(t_2)bv^p$. Here $h \in k(X)$ is regular at $0$ with $h(0) \ne 0$, $b \in h(B'')$, $v \in K^h$, and $B'' = k(x''_1h(t_2), x''_2, \dots, x''_m, t'_1)$. Then $F \in \mathcal Y$.

Status: a result of this project from the mg2c research notes (Corollaries 5.1 and 5.4), checked by the referee report on them, with its repair 5, which we apply: parts 3 and 4 need $\tau(K) = 2$, because $\mathcal Y$ is defined only at full $p$-degree. Parts 1 and 2 need only $\lambda_1 < \infty$ and $\nu(t_2) > 0$. Theorem 9.118.21 contains parts 3 and 4 as special cases.

This statement is not in Lean.

*Proof.* (1) The element $c$ exists because the values $\nu(t_1 - K_0)$ are cofinal in $\lambda_1 > \lambda_1 - \mu_2$. A translation by an element of $K_0$ does not change $K_0(t_1)$, the distance of $t_1$ to $K_0$ or its type. So $\lambda_2$ and the type of $t_2$ over $K_0(t_1)$ also do not change. Since $\nu(t'_1) > \lambda_1 - \mu_2$, we get $0 < D' < \mu_2$.

(2) Theorem 9.118.30 and Proposition 9.118.32 for $(x, t'_1, t_2)$. Also $k(x', t'_1, t_2) = K$, since $c \in K_0 \subseteq K$.

(3) Put $B'_d = k(x', t'_1)$ with $x'_1 = x_1(1 + t_2)$, and $B_y = k(y, x_2, \dots, x_m, t'_1)$. Since $y^p = x'_1$, $B_y$ is algebraic over $B'_d$. By part 2, $t_2$ is of transcendental type over $B'_d$ with the finite distance $\lambda_2$. Lemma 9.6.1, part 3, gives the same over $B_y$, so $t_2$ is good over $B_y$. Also $F = B_y(t_2)$, because $x_1 = y^p/(1 + t_2)$ and $t_1 = t'_1 + c$ with $c \in K_0$. The field $F$ is finite over $K$. Its value group $\Gamma + \mathbb Z\nu(x_1)/p$ is torsion free of rank $m$, and its residue field is $k$, so $F \in \mathcal P_m$. By Lemma 9.118.1, $K$ has full $p$-degree, and Lemma 6.2.1 gives the same for $F$. So $(B_y, t_2)$ is a GGP of $F$, and $F \in \mathcal Y$ by Theorem 9.118.5, part 4.

(4) The value $\nu(t_1)$, the distance $\lambda_1$ and the field $K_0 = k(x'')$ do not depend on the basis, so the element $t'_1$ of part 1 is the same for the data $(x'', t_1, t_2)$. Part 2 for $(x'', t'_1, t_2)$, with $h_1 = h$ and $h_i = 1$ for $i \ge 2$, shows that $t_2$ is good over $B''$, and $K = B''(t_2)$. So $(B'', t_2)$ is a GGP of $K$, and $K$ has full $p$-degree by Lemma 9.118.1. Now $y^p = (x''_1h(t_2)b)v^p$ with $x''_1h(t_2)b \in h(B'')$, and $\nu(y^p) = \nu(x''_1) \notin p\Gamma$. So (Rad$_{B''}$) holds, and Proposition 9.118.19, part 2, gives $F \in \mathcal Y$. $\square$

So Q$_{\rm pert}$ has the answer yes for each datum of Setting E after a translation of $t_1$ by an element of $K_0$. For the original $t_1$ the answer is yes when $\mu_2 > D$ (Theorem 9.118.30) or when $\operatorname{dist}(t_2, K_0) = \lambda_2 \ge D$ (Theorem 9.118.31).

**Example 9.118.34 (the exchanged field $F_*$).** Take $p = 2$, $m = 2$, the Setting of Section 9.20, and the field $F_* = K_0(t_1, t_2)$ of Section 9.8, with $t_1 = \vartheta'^2 + \vartheta'$, $t_2 = \vartheta' + z$, $z = \sum_nr_nu_1\tau_n$ and $z_N = \sum_{n \le N}r_nu_1\tau_n \in K_0$. By Proposition 9.20.27, the exchanged data $(x, T_1, t_1)$ with $T_1 = t_2$ are data of T5-R in cell 2, with $\operatorname{dist}(T_1, K_0) = -1$ and $\operatorname{dist}(t_1, K_0(T_1)) = \Lambda_0 = 2$ (Example 9.20.21). Since $\nu(t_1) = 2\nu(\vartheta') < 0$, we change the second generator. Put $\varphi(X) = X^2 + X$, which is additive in characteristic $2$, and
$$\zeta = t_1 + \varphi(T_1) = \varphi(\vartheta') + \varphi(\vartheta') + \varphi(z) = z^2 + z.$$
Then $K_0(T_1, \zeta) = F_*$, and $\zeta - t_1 \in K_0(T_1)$. So $\zeta$ has the distance $2$ and the transcendental type over $K_0(T_1)$, and $(x, T_1, \zeta)$ are data of T5-R in cell 2 for $F_*$, with $\tau(F_*) = 2$ (Theorem 9.8.15, part 2). For these data:

- $\mu_1 = \nu(T_1) = \nu(\vartheta') = s_1 - 2 = -\sqrt2$, since $\nu(z) > 0 > \nu(\vartheta')$, and $\lambda_1 = -1$. So $D = \sqrt2 - 1 \approx 0.4142$.
- $\mu_2 = \nu(\zeta) = \nu(z) = 1 + s_1 = 3 - \sqrt2 \approx 1.5858$, since $\nu(z) > 0$. So $\mu_2 > D$, and Setting E holds.
- $\lambda_2 = \operatorname{dist}(\zeta, K_0(T_1)) = 2$, and also $\operatorname{dist}(\zeta, K_0) = 2$. Indeed $w_N = z_N^2 + z_N \in K_0$, and $\zeta - w_N = \varphi(z - z_N)$ has the value $\nu(z - z_N) = 1 + s_{N+1} = 2 - (\sqrt2 - 1)^{N+1}$ (Lemma 9.8.14, part 3). For $N = 1, 2, 3, 4, 5$ these values are approximately $1.8284$, $1.9289$, $1.9706$, $1.9878$ and $1.9949$. They increase to $2$, and $\operatorname{dist}(\zeta, K_0) \le \operatorname{dist}(\zeta, K_0(T_1)) = 2$.

Put $x'_1 = u_1(1 + \zeta) = u_1(1 + z + z^2)$ and $B_d = k(x'_1, u_2, T_1)$. Then:

1. $\zeta$ is of transcendental type over $B_d$, with $\operatorname{dist}(\zeta, B_d) = \operatorname{dist}(\zeta, B_d^{ac}) = 2$, not attained, and $T_1$ is of transcendental type over $k(x'_1, u_2)$ with the distance $-1$. So $(x'_1, u_2, T_1, \zeta)$ are data of T5-R in cell 2 for $F_*$.
2. Let $F = F_*(y)$ with $y^2 = u_1(1 + \zeta)$, and put $B_* = k(y, u_2, T_1)$. Then $(B_*, \zeta)$ is a GGP of $F$, and $F \in \mathcal Y$.
3. For $B = K_0(T_1)$ and $g = u_1(1 + \zeta)$, (Rad$_B$) fails (Proposition 9.118.20). So the failure of (Rad$_B$) for one base does not keep a field out of $\mathcal Y$.

Status: a result of this project from the mg2c research notes (Section 4, Proposition 4.1 and Corollary 4.2), checked by the referee report on them, which recomputed the numbers and found them correct, with its repair 8 (the upper bound for $\operatorname{dist}(\zeta, K_0)$), which we apply.

This statement is not in Lean.

*Proof.* (1) Theorem 9.118.30, since $\mu_2 = 3 - \sqrt2 > \sqrt2 - 1 = D$. Theorem 9.118.31 applies too, since $\operatorname{dist}(\zeta, K_0) = 2 = \lambda_2$ and $D < 2$.

(2) Corollary 9.118.33, part 3, with $c = 0$. This choice is allowed, because $\nu(T_1) = -\sqrt2 > \sqrt2 - 4 = \lambda_1 - \mu_2$. The field $F_*$ has $\tau = 2$. A second route: $F_*$ is in $\mathcal Y$ by Theorem 9.118.5, part 4, with the GGP $(K_0(T_1), \zeta)$, and $F/F_*$ is a step of Theorem 11.31.6, part 1, with $\ell = 2$ and $\nu(g) = \nu(u_1) \notin 2\Gamma$. Theorem 9.118.21 gives $F \in \mathcal Y$.

(3) The data $(x, T_1, \zeta)$ are as in the example of Proposition 9.118.20. $\square$

**Proposition 9.118.35 (a change of basis with named generators).** Let $(F, \nu) \in \mathcal P_m$ have full $p$-degree, let $x \in F^m$ be a value basis, and let $N = F^h$ have an HGP$_x$. By Theorem 9.118.5, part 3, there are $s_1, s_2 \in F$ such that $(x, s_1, s_2)$ are data of T5-R in cell 2 with $\tau = 2$ and $h(K_0(s_1, s_2)) = N$. After an affine change $s_2 \mapsto (s_2 - c)/b$ with $c \in k(x, s_1)$ and $b \in K_0^\times$, we have $\nu(s_2) > 0$, and $s_1, s_2 \in F$. Let $h_1, \dots, h_m$ be as in Proposition 9.118.32, and put $x'_i = x_ih_i(s_2)$. Then $x' \in F^m$ is a value basis, and $N$ has an HGP$_{x'}$ with the entries $s_1 - c'$ and $s_2$ for some $c' \in K_0$.

The relation is symmetric: let $x$ and $x'$ be value bases in $F^m$, let $s_2$ be the normalized second entry of such data in $F$ for one of them, and let the other basis come from it by the factors $h_i(s_2)$ or $1/h_i(s_2)$. Then $N$ has an HGP for the other basis.

Status: a result of this project from the mg2c research notes (Proposition 7.1), checked by the referee report on them, with its repairs 6 and 7, which we apply. Repair 6 is the affine normalization, which a translation by a constant does not give when $\nu(s_2) < 0$. Repair 7 moves the entries into $F$ through Theorem 9.118.5, part 3, so that $x' \in F^m$, and replaces the literal "if and only if" of the notes by the symmetric statement. The proposition is a special case of Corollary 9.118.10, with the generators named.

This statement is not in Lean.

*Proof.* The affine change keeps the field $K_0(s_1, s_2)$, the transcendental type and the finiteness of the distance, so it keeps the data in cell 2. The new $s_2$ lies in $F$. By Theorem 9.118.5, part 3, and Lemma 9.118.6, the data satisfy Setting B, and after the embedding of Setting B they satisfy Setting E. Corollary 9.118.33, part 1, gives $s'_1 = s_1 - c'$ with $c' \in K_0$ and $D' < \nu(s_2)$. Proposition 9.118.32 for $(x, s'_1, s_2)$ shows that $x'$ is a value basis, that $k(x', s'_1, s_2) = K_0(s_1, s_2)$, and that $s_2$ is of transcendental type over $k(x', s'_1)$ with a finite distance, so good over it. So $(s'_1, s_2)$ is an HGP$_{x'}$ of $N$ (Definition 9.118.3, part 1). Also $x' \in F^m$, since $s_2 \in F$. For the symmetric form, $x_i = x'_i \cdot (1/h_i)(s_2)$, and $1/h_i$ is regular at $0$ with a nonzero value there. $\square$

**Proposition 9.118.36 (a criterion that never applies).** Let $m = 2$, let $K = k(x_1, x_2, t_1, t_2)$ be a datum of Target T5 with $\tau(K) = 2$, and put $L = k(x_2, t_1, t_2)$. Then $\nu(x_1) \in \mathbb Q\Gamma_L$.

Status: a result of this project from the mg2c research notes (Remark 8.1), checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Suppose that $\nu(x_1) \notin \mathbb Q\Gamma_L$. The group $\Gamma_L$ lies in $\Gamma \cong \mathbb Z^2$ and contains $\nu(x_2) \ne 0$. If $\mathbb Q\Gamma_L$ had dimension $2$, it would contain $\nu(x_1)$. So $\Gamma_L$ is infinite cyclic. Choose $\pi \in L$ such that $\nu(\pi)$ generates $\Gamma_L$, and let $\tilde L$ be the closure of $L$ in $\mathbb M$. It is complete, with the value group $\Gamma_L$ and the residue field $k$, and $k \subseteq L$. Let $a \in \tilde L$ be nonzero, with $\nu(a) = n\nu(\pi)$. The residue of $a/\pi^n$ is some $c \in k^\times$, and $\nu(a - c\pi^n) > \nu(a)$. Since $\Gamma_L$ is discrete, repeating this step gives elements of $k[\pi, \pi^{-1}]$ that converge to $a$. So $\tilde L$ is the closure of $k(\pi)$, and $L$ lies in the closure of $K_0(\pi)^{ac}$, which is $\operatorname{cl}(\pi)$. Also $x_1 \in K_0 \subseteq \operatorname{cl}(\pi)$. So $K = L(x_1) \subseteq \operatorname{cl}(\pi)$, and $\tau(K) \le 1$ by Definition 9.8.1. This is a contradiction. $\square$

So at $m = 2$ and $\tau = 2$ the value $\nu(x_1)$ is never independent of the value group of the other three generators, and a test for (MG)$_2$ cannot start from such independence.

**Remark 9.118.37 (directions and the literal question).**

1. If $t_2$ is good over $B_d$, then it is good over each algebraic extension $B_*$ of $B_d$ inside $N$, with the same distance (Lemma 9.6.1, part 3). Corollary 9.118.33, part 3, and Example 9.118.34, part 2, use only this direction. The converse direction, from $B_*$ down to $B_d$, is not claimed. This is Remark 8.2 of the mg2c notes, which the referee report on them checked.
2. The literal question Q$_{\rm pert}$, with the original $t_1$, is open when $\mu_2 \le D$ and Theorem 9.118.31 does not apply, that is when $\operatorname{dist}(t_2, K_0) < \lambda_2$ or $D > \lambda_2$. It has no consequence for $\mathcal Y$. A datum $K$ in cell 2 with $\tau(K) = 2$ lies in $\mathcal Y$, and Theorem 9.118.21 puts each step of Theorem 11.31.6 over $K$ in $\mathcal Y$, whatever the answer.

### What stays open

M2 (Definition 9.113.1, part 2) is not proved. HR-NG2 is not proved. Target T5 is not proved, and the open problem of this volume, $\mathrm{Res}(p, 4)$ (Definition 2.2.1, Conjecture 2.2.2), is not proved. These items stay open.

1. (MG)$_2$, that is narrow (MG)$_2^{\rm free}$ (Corollary 9.118.12, part 3). No field of $X_x$ is known, and no proof that $X_x$ is empty is known.
2. (RD$_2$). It holds whenever the upper field lies in $\mathcal Y$ (Corollary 9.118.14). The converse of Corollary 9.118.15, that (RD$_2$)$_m$ gives an empty broad free class, is open. By Theorem 9.118.16 it is the statement that (RD$_2$)$_m$ gives (MG)$_2$ at $m$, and broad (MG)$_2^{\rm free}$ is (MG)$_2$ together with (RD$_2$).
3. The completeness of the inventory (Definition 9.118.24, Remark 9.118.28). Its status is HEURISTIC. If it holds, no field whose M the handbook proves lies in the broad free class.
4. The literal question Q$_{\rm pert}$ with the original $t_1$, when $\mu_2 \le D$ and Theorem 9.118.31 does not apply (Remark 9.118.37, part 2).
5. The general descents, Question 3.59.15 and Question 9.85.25. This section answers them only when the upper field lies in $\mathcal Y$ (Corollary 9.118.27).

### Exercises

1. In Step 1 of the proof of Theorem 9.118.30, check that $1 + \delta = (1 + t_2)/(1 + t_2 + \Delta)$ and that $\nu(\delta) = l$. *Hint:* write $1 + \delta$ over the denominator $1 + t_2 + \Delta$, which is a unit because $\nu(t_2) > 0$ and $\nu(\Delta) > 0$.
2. Let $\delta \in \mathbb H$ with $\nu(\delta) \ge l > 0$. Show that $\nu((1 + \delta)^a - 1) \ge l$ for each $a \in \mathbb Z$. *Hint:* the $1$-units $\{w : \nu(w - 1) \ge l\}$ form a group under multiplication.
3. In characteristic $2$, show that $\varphi(X) = X^2 + X$ is additive, and that $\zeta = t_1 + \varphi(t_2) = z^2 + z$ for the field $F_*$. *Hint:* $(a + b)^2 = a^2 + b^2$, and $t_1 = \varphi(\vartheta')$, $t_2 = \vartheta' + z$.
4. Compute $2 - (\sqrt2 - 1)^{N+1}$ for $N = 1, \dots, 5$ to four decimal places. *Hint:* $(\sqrt2 - 1)^2 = 3 - 2\sqrt2$ and $(\sqrt2 - 1)^3 = 5\sqrt2 - 7$.
5. Let $p = 3$, $m = 2$ and $\nu(g) = 2\nu(x_1) + 4\nu(x_2)$. Follow the case $\ell = p$ of the proof of Theorem 9.118.21: find $c^0$, $d$, a basis $x''$, and integers $r, s$, and check that $y'^3 = x''_1w^r$. *Hint:* $c^0 = (1, 2)$, $d = 2$, $x''_1 = x_1x_2^2$, $x''_2 = x_2$, and $r = -1$, $s = 1$.
6. In Proposition 9.118.32, show that $h(t_2 + \Delta) - h(t_2)$ is $\Delta$ times an element of the valuation ring, for $h \in k(X)$ regular at $0$ and $\nu(t_2), \nu(\Delta) > 0$. *Hint:* write $h = P/Q$ with $Q(0) \ne 0$, and use $P(X + Y) - P(X) = Y\cdot R(X, Y)$ with a polynomial $R$.
7. In Example 9.118.34, check that $c = 0$ is allowed in Corollary 9.118.33. *Hint:* compare $\nu(T_1) = -\sqrt2$ with $\lambda_1 - \mu_2 = -1 - (3 - \sqrt2)$.

### What this section does not prove

1. It does not prove M2 (Definition 9.113.1, part 2). It does not prove (MG)$_2$, HR-NG2 or Target T5.
2. It does not prove $\mathrm{Res}(p, 4)$. The open problem of this volume (Definition 2.2.1, Conjecture 2.2.2) stays open.
3. It does not prove (RD$_2$), and it does not prove that (RD$_2$) gives (MG)$_2$.
4. It does not prove that the inventory of Definition 9.118.24 is complete. Remark 9.118.28 shows that (COMP) is a restatement of broad (MG)$_2^{\rm free}$, not a reduction of (MG)$_2$.
5. It does not answer the literal question Q$_{\rm pert}$ when $\mu_2 \le D$ and Theorem 9.118.31 does not apply.
6. It does not answer Question 3.59.15 or Question 9.85.25 in general.
7. It does not change the earlier sections, and it does not edit Section 9.5.
8. It does not formalize any statement in Lean.

### The next step

The tests come in this order.

1. Look for a field of $X_x$ among the data of T5-R in cell 4 with $\tau = 2$. By Corollary 9.118.26, such a field cannot come from a field of $\mathcal Y$ by the steps of the inventory, so its M must come from a proof outside the inventory. The search should look for such proofs.
2. Test (RD$_2$) on fields $G$ with $K \subseteq G \subseteq K^h$ and $G \notin \mathcal Y$. By Corollary 9.118.14 these are the only possible counterexamples.
3. Repeat the search of the inventory after each new section that proves M, as Remark 9.118.28 asks.

### Status

- Lemmas 9.118.1, 9.118.2 and 9.118.4, Definition 9.118.3 and Theorem 9.118.5 are results and definitions of this project from the mg2 research notes, checked by the referee report on them. The report found no false claim. The repairs Q1 to Q8 of that report, which we apply: the citation of Kaplansky's lemma (Q1), the name of the datum $K^*$ (Q2), the route to M($F$) (Q3), the base in $N$ in two cases of the inventory of the notes (Q4), the HEURISTIC status of the claim about mechanisms outside the inventory (Q5), a value basis in the field itself for the converse direction, as in Theorem 9.118.5, part 4 (Q6), the base of a GGP in $N$ (Q7), and the route T1 through Theorem 4.8.24 (Q8).
- Propositions 9.118.13, 9.118.19, 9.118.20, 9.118.22 and 9.118.23 and Definition 9.118.24 come from the mg2b research notes, checked by the referee report on them. The repairs of that report, which we apply: only the upward direction of the passage between bases (Remark 9.118.37, part 1); the normalization of $\nu(t_2)$ in the example of Proposition 9.118.20; Section 9.100 in the list of Proposition 9.118.23, part 2; the argument for dense steps; and the extension of the inventory.
- Lemma 9.118.29, Theorems 9.118.30 and 9.118.31, Propositions 9.118.32, 9.118.35 and 9.118.36, Corollary 9.118.33, Example 9.118.34 and Remark 9.118.37 come from the safe list of the referee report on the mg2c research notes, with its repairs 1 to 8: the Setting of Lemma 9.20.14 (1), the two-sided use of Lemma 3.58.3, part 3 (2), the density of $\mathbb Q\Gamma$ for each $m \ge 1$ (3), the two facts of part 3 of Theorem 9.118.31 (4), $\tau(K) = 2$ in Corollary 9.118.33, parts 3 and 4 (5), the affine normalization (6), the form of Proposition 9.118.35 (7), and the upper bound in Example 9.118.34 (8). Nothing outside that safe list is used.
- Lemmas 9.118.6, 9.118.7 and 9.118.8, Theorem 9.118.9, Corollaries 9.118.10 to 9.118.12, 9.118.14, 9.118.15, 9.118.26 and 9.118.27, Theorems 9.118.21 and 9.118.25, and Remark 9.118.28 come from the mg2d research notes, checked by the referee report on them, which found no false claim. Its repairs R1 to R6, which we apply: full $p$-degree in the Generation Lemma (R1), the case $l = \infty$ in Theorem 9.118.9 (R2), $X_x$ as the narrow free class and the broad class as a separate class (R3), the wording of Corollary 9.118.26 (R4), (COMP) as a restatement and not a reduction (R5), and the details of Lemma 9.118.7 and Corollary 9.118.14 (R6). Theorem 9.118.16 is stated and proved in that report.
- Written for this section: the motivation of each part, the exercises, Remark 9.118.18, the use of Theorem 9.113.15 in Lemma 9.118.8, the proof of Proposition 9.118.23, part 1, through Lemma 9.118.2 for the field $U(t)$, the direct argument in place of the Cohen structure theorem in Proposition 9.118.36, and the list in "What stays open".
- Relativity: the results rest on the cited handbook statements, each with its own status. In particular they use Sections 9.8, 9.20, 9.24, 9.60, 9.77, 9.99 and 9.113 and Theorem 11.31.6, Corollary 11.31.7 and Proposition 11.31.8.
- No proof uses SecondLevelExchange, AlgebraicTypeTermination, Remark 9.86.16, (LOC*), Lemma 9.8.13 or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

At full $p$-degree, the henselization of a field carries all the information that the method of good pairs can use, and the choice of value basis does not matter. The reason is that a $1$-unit change of the basis, small compared with the two distances, is realized by a valued automorphism of the henselization that fixes both generators. This is the Kaplansky extension of a valued isomorphism to a limit of a pseudo-Cauchy sequence of transcendental type, used two times, and then a closedness theorem for fields of full $p$-degree. So the class $\mathcal Y$ is natural, and the steps of the handbook that prove M keep it. What remains is the question whether M can hold at full $p$-degree for a reason that does not come from a good element, and this is (MG)$_2$ and (RD$_2$).

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: maximal immediate extensions and their uniqueness, and Hahn fields, in Parts B and E.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma, and the conjugacy of the extensions of a valuation to an algebraic closure, in Parts D and E.

Cross-references: Section 2.2 (Definition 2.2.1, Conjecture 2.2.2), Section 3.45 (Lemma 3.45.8, Proposition 3.45.10), Section 3.50 (Corollary 3.50.15), Section 3.52 (Lemma 3.52.1), Section 3.58 (Lemmas 3.58.3 and 3.58.4), Section 3.59 (Question 3.59.15), Section 4.2 (Theorems 4.2.9 and 4.2.11), Section 5.1 (Theorem 5.1.1), Section 6.2 (Lemma 6.2.1), Section 6.16 (Lemma 6.16.1), Section 9.1 (Definition 9.1.1), Section 9.3 (Theorem 9.3.3, Lemma 9.3.4), Section 9.4 (Theorem 9.4.6, Corollary 9.4.8), Section 9.6 (Lemma 9.6.1), Section 9.8 (Definition 9.8.1, Proposition 9.8.6, Lemma 9.8.14, Theorem 9.8.15), Section 9.20 (Proposition 9.20.12, Lemma 9.20.14, Theorem 9.20.15, Example 9.20.21, Proposition 9.20.27), Section 9.24 (Lemmas 9.24.15 and 9.24.16, Definition 9.24.17), Section 9.60 (Lemma 9.60.1, Theorem 9.60.4, Corollaries 9.60.7 and 9.60.8), Section 9.77 (Theorem 9.77.2), Section 9.84 (Theorem 9.84.1), Section 9.85 (Theorem 9.85.3, Question 9.85.25), Section 9.99 (Definition 9.99.1, Lemmas 9.99.2 and 9.99.3), Section 9.113 (Definitions 9.113.1 and 9.113.8, Theorems 9.113.4, 9.113.9 and 9.113.15), Section 11.31 (Lemma 11.31.3, Proposition 11.31.5, Theorem 11.31.6, Corollary 11.31.7, Proposition 11.31.8, Definition 11.31.9).
