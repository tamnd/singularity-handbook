---
title: The union base without the stability theorem
nodes: []
sources: [Kuh10, Kap42, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The union base without the stability theorem

Section 5.2 proves that the henselization $B$ of a union base is defectless and algebraically maximal (Theorem 5.2.6). The proof reduces to the levels, and at a level it cites [Kuh10, Theorem 1.1] through Lemma 5.2.5. Volume 5, Theorem 4.5.24, gives a second proof of algebraic maximality for the henselization of a field $k(u_1, \dots, u_m)$ with a monomial valuation, and that proof does not use [Kuh10]. This section moves Theorem 4.5.24 and its lemmas to $B$, and it then proves defectlessness without [Kuh10].

The plan has three parts. First, a finite extension of a level inside an immediate extension of $B$ is an immediate extension of the henselization of a larger level (Lemma 5.11.2). With Volume 5, Theorem 4.5.24, at that level, this gives that $B$ is algebraically maximal and that each pseudo Cauchy sequence in $B$ with no limit in $B$ is of transcendental type (Theorem 5.11.3). Proposition 5.11.4 and Remark 5.11.5 port Lemmas 4.5.20 to 4.5.23 of Volume 5 and the steps of the proof of Theorem 4.5.24 directly. Step 3 of that proof does not port as written when $G_0$ is not finitely generated, and Remark 5.11.5 gives the exact reason and a replacement. Second, each finite extension of the henselization of a level is again the henselization of a monomial field, so it is algebraically maximal (Proposition 5.11.6). A henselian field all of whose finite extensions are algebraically maximal is defectless (Lemma 5.11.7). This gives Lemma 5.2.5, and so Theorem 5.2.6, without [Kuh10] (Theorem 5.11.8). Third, algebraic maximality with the written step of Kaplansky (Lemma 6.23.3) gives the separation of Proposition 4.2.41 over $B_0$ (Proposition 5.11.9). Remark 5.11.10 lists the uses of Theorem 5.2.6, part 1, in Chapter 5 and says which of them need only algebraic maximality.

### The setting of the section

We use the Setting and notation of Section 5.1 and the setting of Section 5.2. So $k$ is algebraically closed of characteristic $p > 0$. Let $(G_0, \Gamma_0)$ be a union base pair (Definition 5.2.1), and let $L$ be a henselian field that contains $K_{G_0}$. The valuation $\nu$ of $L$ is trivial on $k$ and has real values. The map $g \mapsto x^g$ is a homomorphism $G_0 \to L^\times$ with $\nu(x^g) = g$. Let $\bar L$ be an algebraic closure of $L$, with the unique extension of $\nu$ (Theorem 4.2.11, part 4). Let $(G_i)_{i \ge 1}$ be a chain of levels as in Lemma 5.2.2, part 6, and put $B = h_L(K_{G_0})$ and $B_i = h_L(K_{G_i})$. For a level $A$ we put $K_A = k(x^A)$ and $B_A = h_L(K_A)$.

For a subfield $E_1 \subseteq L$ we have $h_L(E_1) = h_{\bar L}(E_1)$, by Lemma 3.52.1, part 3, for the inclusion $L \to \bar L$. So $h_L(E_1)$ lies in each henselian subfield of $\bar L$ that contains $E_1$ (Lemma 3.52.1, part 1). With the inclusion of $E_1$, the field $h_L(E_1)$ is a henselization of $E_1$ (the first paragraph of the proof of Lemma 3.52.1). As in the proof of Theorem 5.2.6 (the paragraph "The fields"), $B_i$ and $B$ have the value groups $G_i$ and $G_0$ and the residue field $k$, each finite extension of $B_i$ or of $B$ in $\bar L$ is henselian with the residue field $k$, and $B = \bigcup_iB_i$ (Lemma 5.2.4, part 3).

For a henselian field $N$ and a finite extension $E$ of $N$ we use the defect $d(E | N) = [E : N]/(ef)$ of Volume 3, Definition 3.2.1. By Volume 3, Corollary 3.2.2, it is a power of $p$ when the residue field of $N$ has characteristic $p$, and it is $1$ when $[E : N]$ is prime to $p$. For a tower $N \subseteq E \subseteq E'$ of finite extensions, $E$ is henselian (Theorem 4.2.11, part 4), and the degrees, the ramification indices and the residue degrees are multiplicative. So $d(E' | N) = d(E' | E)\,d(E | N)$, and $d(E | N)$ divides $d(E' | N)$. We call this rule (T).

### Algebraic maximality

**Lemma 5.11.1 (henselized monomial fields).** Let $N$ be a henselian valued field that contains $k$, such that $\nu$ is trivial on $k$ and has real values. Let $w_1, \dots, w_m \in N^\times$, assume that $\nu(w_1), \dots, \nu(w_m)$ are linearly independent over $\mathbb{Q}$, and put $K' = k(w_1, \dots, w_m) \subseteq N$.

1. The elements $w_1, \dots, w_m$ are algebraically independent over $k$, and $(K', \nu)$ is a field of the setting of Volume 5, Section 4.5, with $u_i = w_i$. Its value group is $\bigoplus_i\mathbb{Z}\nu(w_i)$, and its residue field is $k$.
2. The field $h_N(K')$ is algebraically maximal, and each pseudo Cauchy sequence in $h_N(K')$ with no limit in $h_N(K')$ is of transcendental type.
3. In particular, let $A$ be a level of a union base pair, with a basis $b_1, \dots, b_m$ of positive numbers, and let $L$ be as in the setting. Then $h_L(K_A)$ has the two properties of part 2. Also $K_0^h$ has these properties for each monomial base $K_0$ of Definition 4.2.1. This is Theorem 4.2.5.

Status: a result of this project, from the research notes. It is a corollary of Volume 5, Theorem 4.5.24, which is a second proof of a known statement, written in this project. The proof does not use [Kuh10, Theorem 1.1]. We do not claim that the statement is new. The proof is not yet in a journal, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* (1) For $n \in \mathbb{Z}^m$ put $w^n = \prod_jw_j^{n_j}$. Then $\nu(w^n) = \sum_jn_j\nu(w_j)$, and this map is injective on $\mathbb{Z}^m$, because the values are linearly independent over $\mathbb{Q}$. Let $P = \sum_na_nw^n$ be a finite sum with $a_n \in k$, not all $0$. The nonzero terms have the pairwise distinct values $\nu(w^n)$, because $\nu(a_n) = 0$ for $a_n \ne 0$. So $\nu(P)$ is the least of these values, and $P \ne 0$. So the $w_j$ are algebraically independent over $k$, and $K'$ is a field of rational functions in $m$ variables. The valuation on $K'$ is trivial on $k$, has real values, and the values $\nu(w_j)$ are linearly independent over $\mathbb{Q}$. The field $k$ is the algebraically closed field of characteristic $p$ of Section 5.1. This is the setting of Volume 5, Section 4.5, with $u_i = w_i$, and that setting gives the value group and the residue field.

(2) With the inclusion of $K'$, the field $h_N(K')$ is a henselization of $K'$ (the first paragraph of the proof of Lemma 3.52.1). Volume 5, Lemmas 4.5.20 to 4.5.23 hold for each field of the setting and for each henselization of it (the paragraph before Theorem 4.5.24), and so does the proof of Volume 5, Theorem 4.5.24. That theorem for $K_0 = K'$ and $K = h_N(K')$ gives part 2. Its proof does not use [Kuh10, Theorem 1.1] (Volume 5, Remark 4.5.25, part 1). For the transcendental type it uses the step of Kaplansky in the form of Lemma 6.23.3, which has a written proof.

(3) By Lemma 5.2.4, part 1, $K_A = k(x^{b_1}, \dots, x^{b_m})$. The numbers $b_j$ form a basis of $A$, so they are linearly independent over $\mathbb{Z}$, and so over $\mathbb{Q}$: a relation with rational coefficients gives one with integer coefficients. Part 2 with $N = L$ and $w_j = x^{b_j}$ gives the claim. For a monomial base $K_0 = k(z_1, \dots, z_m)$ the values $\gamma_j = \nu(z_j)$ are linearly independent over $\mathbb{Q}$ (Definition 4.2.1). Part 2 with $N = K_0^h$ and $w_j = z_j$ gives the claim, because $h_N(K_0) = N$ (Lemma 3.52.1, part 0). $\square$

**Lemma 5.11.2 (the reduction to a level).** In the setting, let $i \ge 1$, let $L' \subseteq \bar L$ be a finite extension of $B_i$, and assume that $\Gamma_{L'} \subseteq G_0$. Put $A = \Gamma_{L'}$.

1. $A$ is a level of $(G_0, \Gamma_0)$, it has a basis $b_1, \dots, b_m$ of positive numbers, and $K_A = k(x^{b_1}, \dots, x^{b_m})$.
2. $x^a \in L'$ for each $a \in A$. So $K_A \subseteq L'$, and $B_i \subseteq B_A \subseteq L' \cap B$.
3. $L'$ is a finite immediate extension of $B_A$.

Status: a result of this project. The proof is the first half of the proof of Theorem 5.2.6, without the third inequality of its degree chain. We do not claim that the statement is new. The proof is not yet in a journal.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* (1) The field $L'$ is henselian with the residue field $k$ (the setting). The value group of $B_i$ is $G_i$, so $G_i \subseteq A$. By the fundamental inequality (Theorem 4.2.10), $(A : G_i) \le [L' : B_i]$ is finite. So $A$ is finitely generated, because $G_i$ is finitely generated. Also $\Gamma_0 \subseteq G_i \subseteq A \subseteq G_0$. So $A$ is a level. The proof of Lemma 5.2.2, part 6, shows that each level is free of rank $m$ (Lemma 3.55.6, part 4) and has a basis of positive numbers. Lemma 5.2.4, part 1, gives $K_A = k(x^{b_1}, \dots, x^{b_m})$.

(2) Let $a \in A$. By part 2 of Definition 5.2.1 there is $d \ge 1$ prime to $p$ with $da \in \Gamma_0$. So $(x^a)^d = x^{da} \in K_{G_i} \subseteq B_i \subseteq L'$. Since $a \in \Gamma_{L'}$, there is $z \in L'$ with $\nu(z) = a = \nu(x^a)$. Lemma 3.55.10, part 3, with $N = L'$, the extension $\bar L$, $y = x^a$ and $z$, gives $x^a \in L'$. So $K_A \subseteq L'$. Also $K_A \subseteq K_{G_0} \subseteq B$. The fields $L'$ and $B$ are henselian subfields of $\bar L$ that contain $K_A$, so they contain $B_A$ (the setting). Since $G_i \subseteq A$, we have $K_{G_i} \subseteq K_A \subseteq B_A$, and $B_A$ is henselian, so $B_i \subseteq B_A$.

(3) By part 1 and Lemma 5.2.3, part 1, $(A, \Gamma_0)$ is a union base pair, and $A$ is its own level. By part 1, $A$ has a basis $b_1, \dots, b_m$ of positive numbers, and $K_A = k(x^{b_1}, \dots, x^{b_m})$. The $b_j$ form a basis of $A$, so they are linearly independent over $\mathbb{Z}$, and so over $\mathbb{Q}$. Lemma 5.11.1, part 1, with $N = L$ and $w_j = x^{b_j}$, gives that $K_A$ has the value group $\bigoplus_j\mathbb{Z}b_j = A$ and the residue field $k$. The extension $B_A | K_A$ is immediate (fact (a) of Section 3.45). So $B_A$ has the value group $A$ and the residue field $k$. The field $L'$ has the value group $A$ and the residue field $k$. By part 2, $B_i \subseteq B_A \subseteq L'$, so $[L' : B_A] \le [L' : B_i]$ is finite. $\square$

The hypothesis on the orders in $G_0/\Gamma_0$ enters only in part 2, through Lemma 3.55.10, part 3, which needs $d$ prime to $p$. Part 2 fails without it. Take the data of Example 5.2.7: $m = 1$, $\nu(x_1) = 1$, $\Gamma_0 = \mathbb{Z}$, $G_0 = \mathbb{Z}[1/p]$, $L = H_{G_0}$, $G_i = p^{-i}\mathbb{Z}$, $B_i = h_L(K_{G_i})$, and $\tilde\theta \in L$ with $\wp(\tilde\theta) = x_1^{-1}$. Let $i \ge 1$ and $L' = B_i(\tilde\theta)$. Example 5.2.7 gives $[L' : B_i] = p$ and a ramification index $p$, with $-1/p^{i+1} \in \Gamma_{L'}$. So $\Gamma_{L'} = p^{-i-1}\mathbb{Z} \subseteq G_0$, by the fundamental inequality. Assume that $y = x_1^{1/p^{i+1}}$ lies in $L'$. Then $y \notin B_i$, because $\nu(y) \notin G_i$, and $y^p = x_1^{1/p^i} \in B_i$. A monic factor of $X^p - y^p = (X - y)^p$ over $B_i$ of degree $n$ with $0 < n < p$ is $(X - y)^n$, and its coefficient $-ny$ at $X^{n-1}$ would put $y$ in $B_i$. So $B_i(y)$ is purely inseparable of degree $p$ over $B_i$, and $B_i(y) = L'$ by the degrees. But $\tilde\theta \in L' \setminus B_i$ is separable over $B_i$, because the derivative of $X^p - X - x_1^{-1}$ is $-1$. An element that is separable and purely inseparable over $B_i$ lies in $B_i$. This is a contradiction. So $x_1^{1/p^{i+1}} \notin L'$, and part 2 fails. The least $d \ge 1$ with $d/p^{i+1} \in \Gamma_0$ is $p^{i+1}$.

**Theorem 5.11.3 (the union base is algebraically maximal).** In the setting:

1. $B$ is algebraically maximal: it has no proper immediate algebraic extension.
2. Each pseudo Cauchy sequence in $B$ with no limit in $B$ is of transcendental type.

The proof uses neither Lemma 5.2.5 nor Theorem 5.2.6. So it does not use [Kuh10, Theorem 1.1]. It does not cite [Kap42, Theorem 3]; it uses the written proof of Lemma 6.23.3.

Status: a result of this project, from the research notes. Part 1 is Theorem 5.2.6, part 2, with a second proof. The proof rests on Volume 5, Theorem 4.5.24, through Lemma 5.11.1, and on Lemma 3.55.10, part 3. We do not claim that the statement is new. The proof is not yet in a journal. The text had no check by a reader of the project who did not write it, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* (1) Let $E$ be an immediate algebraic extension of $B$. There is an embedding $\sigma$ of $E$ in $\bar L$ over $B$, because $\bar L$ is algebraically closed and $E | B$ is algebraic. The valuation of $E$, moved by $\sigma$, and the restriction of the valuation of $\bar L$ are two extensions of the valuation of $B$ to $\sigma(E)$. The field $B$ is henselian, so they agree (Theorem 4.2.11, part 4). So we may assume that $E \subseteq \bar L$. Let $\alpha \in E$. The minimal polynomial of $\alpha$ over $B$ has finitely many coefficients. Since $B = \bigcup_iB_i$ and the $B_i$ form a chain, they lie in one field $B_i$. Put $L' = B_i(\alpha)$. It is a finite extension of $B_i$, and $L' \subseteq E$, so $\Gamma_{L'} \subseteq \Gamma_E = G_0$. Lemma 5.11.2 applies. Put $A = \Gamma_{L'}$. By Lemma 5.11.2, part 3, $L'$ is a finite immediate extension of $B_A$. By Lemma 5.11.2, part 1, and Lemma 5.11.1, part 3, $B_A$ is algebraically maximal. So $L' = B_A$, and $\alpha \in B_A \subseteq B$ by Lemma 5.11.2, part 2. So $E = B$.

(2) The field $B$ is henselian, and its values lie in $G_0 \subseteq \mathbb{R}$. Let $(d_n)$ be a pseudo Cauchy sequence in $B$ with no limit in $B$. If it were of algebraic type, Lemma 6.23.3 would show that $B$ is not algebraically maximal. This contradicts part 1. $\square$

**Proposition 5.11.4 (Volume 5, Lemmas 4.5.20 to 4.5.23, over the union base).** In the setting, let $M$ be a valued field extension of $B$ with the value group $G_0$.

1. For each $a \in B$ there are $c, a' \in B$ with $a = \wp(c) + a'$, such that $\nu(a') \ge 0$ or $\nu(a') \notin pG_0$.
2. Each $a \in B$ with $\nu(a) \ge 0$ lies in $\wp(B)$.
3. Let $\vartheta \in M$ with $\wp(\vartheta) \in B$. Then $\vartheta \in B$.
4. Let $y \in M$ with $y^p \in B$. Then $y \in B$.

Status: a result of this project. Parts 1, 3 and 4 move Volume 5, Lemma 4.5.20, Theorem 4.5.22 and Proposition 4.5.23 to the union base. Part 2 is Lemma 4.2.19. The proofs use the levels and the equality $G_i \cap pG_0 = pG_i$ of Lemma 5.2.2, part 6. We do not claim that the statements are new. The proofs are not yet in a journal.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* Fix $i$, and let $b_1, \dots, b_m$ be a basis of $G_i$ of positive numbers (Lemma 5.2.2, part 6). By Lemma 5.11.1, part 1, with $N = L$ and $w_j = u_j = x^{b_j}$, the field $K_{G_i} = k(u_1, \dots, u_m)$ is a field of the setting of Volume 5, Section 4.5. There $\Gamma = \bigoplus_j\mathbb{Z}b_j = G_i$, and $s_i(n) = \sum_jn_jb_j$ is the map $s$. The field $B_i$ is a henselization of $K_{G_i}$ (the setting). So Volume 5, Lemmas 4.5.2 and 4.5.20, hold for $K = B_i$ with $\Gamma = G_i$ (the paragraph before Volume 5, Theorem 4.5.24).

(1) Take $i$ with $a \in B_i$. Volume 5, Lemma 4.5.20, gives $c, a' \in B_i$ with $a = \wp(c) + a'$, such that $\nu(a') \ge 0$ or $\nu(a') \notin pG_i$. Assume that $\nu(a') < 0$ and $\nu(a') \in pG_0$. Then $a' \ne 0$, so $\nu(a') \in G_i \cap pG_0 = pG_i$, which is false. So $\nu(a') \ge 0$ or $\nu(a') \notin pG_0$, and $c, a' \in B$.

(2) This is Lemma 4.2.19, for the henselian field $B$ with the residue field $k$.

(3) By part 1, $\wp(\vartheta) = \wp(c) + a'$ with $c, a' \in B$, where $\nu(a') \ge 0$ or $\nu(a') \notin pG_0$. Put $\vartheta' = \vartheta - c$. Then $\wp(\vartheta') = a'$, because $\wp$ is additive. Assume that $\nu(a') < 0$. Then $\nu(a') \notin pG_0$. If $\nu(\vartheta') \ge 0$, then $\nu(a') \ge 0$ by Lemma 4.2.21, part 2, which is false. So $\nu(\vartheta') < 0$, and $\nu(a') = p\nu(\vartheta')$ by Lemma 4.2.21, part 2. The value $\nu(\vartheta')$ lies in $G_0$, because $M$ has the value group $G_0$. So $\nu(a') \in pG_0$, which is false. So $\nu(a') \ge 0$. By part 2 there is $r \in B$ with $\wp(r) = a'$. Then $\wp(\vartheta' - r) = 0$, so $\vartheta' - r \in \mathbb{F}_p$ (Lemma 4.2.21, part 1). So $\vartheta = c + r + (\vartheta' - r) \in B$.

(4) Take $i$ with $y^p \in B_i$. Let $E = \{0, \dots, p-1\}^m$, and write $u^e = \prod_ju_j^{e_j}$. Volume 5, Lemma 4.5.2, part 2, for $K = B_i$, gives $y^p = \sum_{e \in E}u^e\beta_e^p$ with $\beta_e \in B_i$. Let $e \in E$ with $\beta_e \ne 0$. Then $\nu(u^e\beta_e^p) = s_i(e) + p\nu(\beta_e)$ with $\nu(\beta_e) \in G_i$. We show that for $e \ne e'$ in $E$ with $\beta_e, \beta_{e'} \ne 0$ these two values lie in distinct classes modulo $pG_0$. Assume the contrary. Then $s_i(e - e') \in G_i \cap pG_0 = pG_i = s_i(p\mathbb{Z}^m)$. The map $s_i$ is injective on $\mathbb{Z}^m$, so $e - e' \in p\mathbb{Z}^m$, and $e = e'$, because the entries lie in $\{0, \dots, p-1\}$. The same argument with $e' = 0$ and $\beta_{e'} = 1$ shows that $s_i(e) + p\nu(\beta_e) \notin pG_0$ for $e \ne 0$. Now $(y - \beta_0)^p = y^p - \beta_0^p = \sum_{e \ne 0}u^e\beta_e^p$. Assume that the right side is not $0$. Its nonzero terms have pairwise distinct values, so its value is $s_i(e) + p\nu(\beta_e)$ for some $e \ne 0$, and this value is not in $pG_0$. The left side has the value $p\nu(y - \beta_0)$, and it lies in $pG_0$, because $M$ has the value group $G_0$. This is a contradiction. So both sides are $0$, and $y = \beta_0 \in B$. $\square$

Parts 3 and 4 also follow from Theorem 5.11.3, part 1: the field $B(\vartheta)$ or $B(y)$ is a finite extension of $B$ inside $M$, so its residue field is algebraic over $k$, and equal to $k$, and its value group is $G_0$. So it is an immediate algebraic extension of $B$. We give the direct proofs, because they follow Volume 5 line by line and show where $G_i \cap pG_0 = pG_i$ enters.

**Remark 5.11.5 (the steps of Volume 5, Theorem 4.5.24, over the union base).** The proof of Volume 5, Theorem 4.5.24, read over $B$ with $\Gamma$ replaced by $G_0$, gives a second proof of Theorem 5.11.3, part 1, with one changed step. Let $E \subseteq \bar L$ be a finite immediate extension of $B$ with $E \ne B$.

1. Step 1 (the inseparable part) holds with Proposition 5.11.4, part 4, in place of Volume 5, Proposition 4.5.23.
2. Step 2 (a Sylow subgroup) holds as it is. It uses the theorems of Sylow and the theorem of Ostrowski (Volume 3, Theorem 3.1.4). It gives the fixed field $K_P$ of a Sylow $p$-subgroup $P$, with $[K_P : B]$ prime to $p$.
3. Step 3 does not port as written when $G_0$ is not finitely generated. The exact reason: it applies the theorem of elementary divisors to $\Gamma \subseteq \Gamma_P$, and this theorem is about free abelian groups of finite rank. Here the value group $\Gamma_P$ of $K_P$ contains $G_0$ with a finite index $e$, so it is not finitely generated, because a subgroup of a finitely generated abelian group is finitely generated. Also the conclusion of Step 3, that $K_P$ is the henselization of a field of the setting of Volume 5, Section 4.5, is false then, because such a field has a finitely generated value group. An example of such a pair: $m = 1$, $\Gamma_0 = \mathbb{Z}$, and $G_0 = \mathbb{Z}[1/\ell]$ for a prime $\ell \ne p$. The replacement is item 4.
4. Step 3 over $B$. The argument of Step 3 with Ostrowski gives $[K_P : B] = e = (\Gamma_P : G_0)$ with $e$ prime to $p$. For $\gamma \in \Gamma_P$ we have $e\gamma \in G_0$, and there is $d$ prime to $p$ with $de\gamma \in \Gamma_0$. So $(\Gamma_P, \Gamma_0)$ is a union base pair. We extend $g \mapsto x^g$ to a homomorphism $\Gamma_P \to K_P^\times$, $\gamma \mapsto x^\gamma$, with $\nu(x^\gamma) = \gamma$. Write the finite group $\Gamma_P/G_0$ as a direct sum of cyclic groups of orders $n_1, \dots, n_r$ with generators $\bar\gamma_1, \dots, \bar\gamma_r$, and lift them to $\gamma_j \in \Gamma_P$. Each $n_j$ divides $e$, so it is prime to $p$, and $n_j\gamma_j \in G_0$. Take $y_j \in K_P$ with $\nu(y_j) = \gamma_j$. The unit $y_j^{n_j}/x^{n_j\gamma_j}$ is $c(1 + \mu)$ with $c \in k^\times$ and $\mu$ in the maximal ideal (Lemma 3.55.10, part 1, for the henselian field $K_P$ with the residue field $k$). The field $k$ is algebraically closed, and $1 + \mu$ has an $n_j$-th root in $K_P$ (Lemma 3.55.10, part 2). So there is a unit $v_j$ with $v_j^{n_j} = y_j^{n_j}/x^{n_j\gamma_j}$. Put $\xi_j = y_j/v_j$. Then $\xi_j^{n_j} = x^{n_j\gamma_j}$ and $\nu(\xi_j) = \gamma_j$. Put $x^{g + \sum_ja_j\gamma_j} = x^g\prod_j\xi_j^{a_j}$ for $g \in G_0$ and $a_j \in \mathbb{Z}$. This is well defined: if $g + \sum_ja_j\gamma_j = g' + \sum_ja_j'\gamma_j$, then $\sum_j(a_j - a_j')\bar\gamma_j = 0$, so $a_j - a_j' = n_jt_j$ with $t_j \in \mathbb{Z}$, and $x^{g'}/x^g = x^{g' - g} = \prod_j(x^{n_j\gamma_j})^{t_j} = \prod_j\xi_j^{a_j - a_j'}$. It is a homomorphism with $\nu(x^\gamma) = \gamma$. So $K_{\Gamma_P} = k(x^{\Gamma_P}) \subseteq K_P$, and $B \subseteq h_{\bar L}(K_{\Gamma_P}) \subseteq K_P$. The field $h_{\bar L}(K_{\Gamma_P})$ has the value group $\Gamma_P$ and the residue field $k$, as $K_P$ has. So $K_P$ is immediate over it, of a degree that divides $[K_P : B]$, which is prime to $p$. Ostrowski gives $K_P = h_{\bar L}(K_{\Gamma_P})$, the henselization of a union base.
5. Step 4 holds as it is, with $\Gamma$ and $\Gamma_P$ replaced by $G_0$ and $\Gamma_P$: the composite $EK_P$ is immediate over $K_P$.
6. Step 5 holds with Proposition 5.11.4, part 3, for the union base pair $(\Gamma_P, \Gamma_0)$ and the henselian field $\bar L$, in place of Volume 5, Theorem 4.5.22. It gives the contradiction.

Status: a result of this project. Items 1, 2, 5 and 6 follow the proof of Volume 5, Theorem 4.5.24, and item 4 is new in this text. We do not claim that the statement is new. The text had no check by a reader of the project who did not write it.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

The proof of Theorem 5.11.3 avoids item 4: it reduces to a level, where Volume 5, Theorem 4.5.24, applies as it is.

### Defectlessness

**Proposition 5.11.6 (henselian rationality in the immediate case).** Let $N$ be a henselian valued field that contains $k$, such that $\nu$ is trivial on $k$ and has real values. Assume that $N$ has the residue field $k$, that $\operatorname{trdeg}_kN = m$, and that $\Gamma_N$ is free abelian of rank $m$. Let $w_1, \dots, w_m \in N$ have values that form a basis of $\Gamma_N$. Then $N = h_N(k(w_1, \dots, w_m))$. So $N$ is algebraically maximal, and each pseudo Cauchy sequence in $N$ with no limit in $N$ is of transcendental type.

Status: a result of this project. The statement is a simple case of henselian rationality, and we do not claim that it is new. The proof rests on Lemma 5.11.1. It is not yet in a journal.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* The values $\nu(w_j)$ form a basis of $\Gamma_N$, so they are linearly independent over $\mathbb{Z}$, and so over $\mathbb{Q}$. Put $K' = k(w_1, \dots, w_m)$. By Lemma 5.11.1, part 1, the $w_j$ are algebraically independent over $k$, and $K'$ has the value group $\bigoplus_j\mathbb{Z}\nu(w_j) = \Gamma_N$ and the residue field $k$. Since $\operatorname{trdeg}_kN = m$, the field $N$ is algebraic over $K'$. The extension $h_N(K') | K'$ is immediate (fact (a) of Section 3.45), so $h_N(K')$ has the value group $\Gamma_N$ and the residue field $k$. So $N$ is an immediate algebraic extension of $h_N(K')$. By Lemma 5.11.1, part 2, $h_N(K')$ is algebraically maximal, so $N = h_N(K')$. The last claims are Lemma 5.11.1, part 2. $\square$

**Lemma 5.11.7 (a criterion for defectlessness).** Let $N$ be a henselian valued field whose residue field has characteristic $p$, and let $\bar N$ be an algebraic closure of $N$ with the unique extension of $\nu$.

1. If $N$ is defectless, then each finite extension of $N$ is algebraically maximal.
2. If each finite extension of $N$ in $\bar N$ is algebraically maximal, then $N$ is defectless.

Status: standard. We give the proof, and we do not claim that it is new. It uses only the theorem of Ostrowski (Volume 3, Theorem 3.1.4), the theorems of Sylow and fact (V5) of Section 6.23.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* (1) Let $E$ be a finite extension of $N$, and let $E'$ be an immediate algebraic extension of $E$. Let $\alpha \in E'$. The extension $E(\alpha) | E$ is finite and immediate, because its value group and its residue field lie between those of $E$ and $E'$. The field $E$ is henselian (Theorem 4.2.11, part 4). By rule (T), $d(E(\alpha) | N) = d(E(\alpha) | E)\,d(E | N)$. Both $d(E(\alpha) | N)$ and $d(E | N)$ are $1$, so $[E(\alpha) : E] = d(E(\alpha) | E) = 1$, and $\alpha \in E$. So $E' = E$.

(2) Let $E \subseteq \bar N$ be a finite extension of $N$. Let $N' \subseteq \bar N$ be the normal closure of $E$ over $N$, and let $S$ be the separable closure of $N$ in $N'$. Then $S | N$ is a finite Galois extension, and $N' | S$ is finite and purely inseparable [Lan02, Chapter V, Section 6]. By rule (T) it suffices to show $d(N' | N) = 1$, and for this it suffices to find a chain of fields from $N$ to $N'$ in which each step has the defect $1$.

(a) Let $P$ be a Sylow $p$-subgroup of the Galois group of $S | N$, and let $F_0$ be its fixed field. Then $[F_0 : N]$ is prime to $p$, so $d(F_0 | N) = 1$ by Volume 3, Corollary 3.2.2.

(b) Choose subgroups $P = P_0 \supsetneq P_1 \supsetneq \cdots \supsetneq P_r = 1$ such that $P_{j+1}$ is a maximal proper subgroup of $P_j$. By fact (V5) of Section 6.23, $[P_j : P_{j+1}] = p$. Let $F_j$ be the fixed field of $P_j$. Then $F_0 \subseteq F_1 \subseteq \cdots \subseteq F_r = S$, and $[F_{j+1} : F_j] = p$.

(c) Put $S_0 = S$. If $S_l \ne N'$, take $y \in N' \setminus S_l$, and let $r \ge 1$ be the least integer with $y^{p^r} \in S_l$. It exists, because $N' | S$ is purely inseparable. Then $y' = y^{p^{r-1}}$ has $y' \notin S_l$ and $y'^p \in S_l$. A monic factor of $X^p - y'^p = (X - y')^p$ over $S_l$ of degree $n$ with $0 < n < p$ is $(X - y')^n$, and its coefficient $-ny'$ at $X^{n-1}$ would put $y'$ in $S_l$. So $[S_l(y') : S_l] = p$. Put $S_{l+1} = S_l(y')$. The degrees $[S_l : S]$ increase strictly and divide $[N' : S]$, so the chain reaches $N'$.

(d) Let $F \subseteq F'$ be one step of (b) or (c). Then $[F' : F] = p$, and $F$ is a finite extension of $N$, so $F$ is algebraically maximal by the hypothesis. The defect $d(F' | F)$ is a power of $p$ that divides $p$. If $d(F' | F) = p$, then $e = f = 1$, and $F'$ is a proper immediate algebraic extension of $F$. This is false. So $d(F' | F) = 1$.

(e) By rule (T), $d(N' | N)$ is the product of $d(F_0 | N)$ and of the defects of the steps of (b) and (c). So $d(N' | N) = 1$, and $d(E | N) = 1$ by rule (T).

(f) Now let $E$ be any finite extension of $N$. There is an embedding $\sigma$ of $E$ in $\bar N$ over $N$. The field $N$ is henselian, so the valuation of $N$ extends uniquely to $E$ (Theorem 4.2.11, part 4). So the valuation of $E$ is the restriction of the valuation of $\bar N$ moved by $\sigma$, and $\sigma$ is an isomorphism of valued fields over $N$ from $E$ to $\sigma E$. This isomorphism keeps the degree, the ramification index and the residue degree. So $d(E | N) = d(\sigma E | N) = 1$ by (e), and $N$ is defectless. $\square$

**Theorem 5.11.8 (Lemma 5.2.5 and Theorem 5.2.6 without the stability theorem).**

1. Let $K_1$ be a monomial base in the sense of Definition 4.2.1, and let $L$ be a henselian field that contains $K_1$. Then each finite extension of $h_L(K_1)$ is algebraically maximal, and $h_L(K_1)$ is defectless. This is Lemma 5.2.5.
2. In the setting, $B$ is defectless, and parts 1 to 3 of Theorem 5.2.6 hold, with the proof of Section 5.2 and with part 1 of this theorem in place of Lemma 5.2.5.

The proof uses neither [Kuh10, Theorem 1.1] nor Theorem 2.3 of Kuhlmann, The defect.

Status: a result of this project, from the research notes. The statements are known: they are Lemma 5.2.5 and Theorem 5.2.6. The proof is a second proof, and it rests on Volume 5, Theorem 4.5.24, through Lemma 5.11.1. The proof is not yet in a journal. The text had no check by a reader of the project who did not write it, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* (1) Put $N = h_L(K_1)$, and write $K_1 = k(z_1, \dots, z_m)$ with the values $\gamma_j = \nu(z_j)$, a basis of $\Gamma_0$. By Lemma 5.11.1, part 1, the $z_j$ are algebraically independent over $k$, and $K_1$ has the value group $\Gamma_0$ and the residue field $k$. So $N$ has the value group $\Gamma_0$ and the residue field $k$ (fact (a) of Section 3.45). Let $\bar N$ be an algebraic closure of $N$ with the unique extension of $\nu$, and let $F \subseteq \bar N$ be a finite extension of $N$. Then $F$ is henselian (Theorem 4.2.11, part 4), it contains $k$, and $\nu$ is trivial on $k$. The values of $F$ lie in the divisible hull of $\Gamma_0$, so they are real. The residue field of $F$ is algebraic over $k$, so it is $k$. By the fundamental inequality (Theorem 4.2.10), $(\Gamma_F : \Gamma_0) \le [F : N]$. So $\Gamma_F \subseteq \mathbb{R}$ is a finitely generated torsion free group of rational rank $m$, and it is free of rank $m$ by Lemma 3.55.6, part 4. The field $F$ is algebraic over $K_1$, so $\operatorname{trdeg}_kF = m$. Choose $w_1, \dots, w_m \in F$ whose values form a basis of $\Gamma_F$. Proposition 5.11.6 shows that $F$ is algebraically maximal. Each finite extension of $N$ is isomorphic over $N$ to a subfield of $\bar N$ with the restricted valuation (Theorem 4.2.11, part 4), so each finite extension of $N$ is algebraically maximal. The residue field $k$ has the characteristic $p$. Lemma 5.11.7, part 2, gives that $N$ is defectless.

(2) The proof of Theorem 5.2.6 uses Lemma 5.2.5 only in the third inequality of the degree chain, for the monomial base $K_{G_i}$ (Lemma 5.2.4, part 1) and the field $L' \supseteq B_i = h_L(K_{G_i})$. Part 1 gives $[L' : B_i] = (\Gamma_{L'} : G_i)$ there, because the residue degree is $1$. The other steps of that proof use Lemmas 5.2.4 and 3.55.10, part 3, and Theorems 4.2.10 and 4.2.11. So parts 1 to 3 of Theorem 5.2.6 hold, and $B$ is defectless. $\square$

Part 1 also gives a second proof of the claim "defectless" of Volume 5, Corollary 4.5.6, for $K = K_0^h$: the proof of part 1 holds with $K_0$ in place of $K_1$, by Lemma 5.11.1, part 1. Volume 5, Remark 4.5.25, part 2, says that Theorem 4.5.24 alone does not prove this claim. With Lemma 5.11.7 and Proposition 5.11.6 it does. We do not edit Volume 5.

### The separation over the union base

**Proposition 5.11.9 (Proposition 4.2.41 over $B_0$ from algebraic maximality).** Take the setting of Section 5.7, with $\Omega_*$, $B_0 = h_{\Omega_*}(K_{G_0})$ and $A_0$. Let $(K_{G_0}, s)$ be admissible with $s \in \Omega_*$ and $\delta = \operatorname{dist}(s, K_{G_0})$, and let $(a_r)$ be a sequence in $K_{G_0}$ such that $\gamma_r = \nu(s - a_r)$ increases strictly to $\delta$.

1. $\nu(s - \alpha) < \delta$ for each $\alpha \in A_0$. In particular $s \notin A_0$.
2. For each nonzero $P \in A_0[X]$ there is $r_1$ with $\nu(P(a_r)) = \nu(P(s)) < \infty$ for each $r \ge r_1$.

The proof uses Theorem 5.11.3 and Lemmas 6.23.3 and 4.2.22. It uses neither Theorem 5.2.6, Lemma 4.2.40 nor Theorem 4.2.6.

Status: a result of this project. It is the argument of Remark 5.7.7, with Lemma 6.23.3, which has a written proof, in place of Theorem 4.2.6 ([Kap42, Theorem 3]), and with Theorem 5.11.3 in place of Theorem 5.2.6. We do not claim that the statement is new. The proof is not yet in a journal.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

Lean PR tamnd/singularity-lean#588, which is open and not merged, has `Singularity.IsTranscendentalPseudoLimit.exists_valuation_sub_lt_of_isAlgebraic`, a form of part 1 over a general valued base with the transcendental type of the sequence as a hypothesis. This proposition proves that hypothesis over $B_0$ on paper only.

*Proof.* (1) Let $\alpha \in A_0$, and assume that $\nu(s - \alpha) \ge \delta$. For each $r$ we have $\gamma_r < \delta \le \nu(s - \alpha)$, so $\nu(\alpha - a_r) = \gamma_r$. Also $\nu(a_{r+1} - a_r) = \gamma_r$, because $\gamma_{r+1} > \gamma_r$. So $(a_r)$ is a pseudo Cauchy sequence, and $\alpha$ is a limit of it. Assume that $b \in B_0$ is a limit of it. By Lemma 6.23.2, part 2, $\nu(b - a_r) = \gamma_r$ for each $r$, so $\nu(s - b) \ge \min(\nu(s - a_r), \nu(a_r - b)) = \gamma_r$ for each $r$, and $\nu(s - b) \ge \delta$. The field $K_{G_0}$ is dense in $B_0$ (the setting of Section 5.7), so there is $b' \in K_{G_0}$ with $\nu(b - b') > \delta$. Then $\nu(s - b') \ge \delta$, and the supremum $\delta$ is attained. This contradicts the admissibility. So $(a_r)$ has no limit in $B_0$. The field $\Omega_*$ is henselian and contains $K_{G_0}$, and $g \mapsto x^g$ is a homomorphism with $\nu(x^g) = g$ (the setting of Section 5.7). So Theorem 5.11.3, part 1, with $L = \Omega_*$, shows that $B_0$ is algebraically maximal. The field $B_0$ is henselian with values in $G_0 \subseteq \mathbb{R}$. By Lemma 6.23.3, the sequence $(a_r)$ is of transcendental type over $B_0$: for each nonzero $P \in B_0[X]$ the value $\nu(P(a_r))$ is constant for large $r$. Lemma 4.2.22, for the field $B_0$, the sequence $(a_r)$ and $z = \alpha$, with $\nu(\alpha - a_r) = \gamma_r$ strictly increasing, gives $P(\alpha) \ne 0$ for each nonzero $P \in B_0[X]$. But $\alpha$ is algebraic over $K_{G_0} \subseteq B_0$, and its minimal polynomial over $B_0$ is a nonzero $P$ with $P(\alpha) = 0$. This is a contradiction. So $\nu(s - \alpha) < \delta$. For $\alpha = s$ the value would be $\infty$, so $s \notin A_0$.

(2) The proof of Proposition 4.2.41, part 2, uses only part 1 and the fact that $A_0$ is algebraically closed. The field $A_0$ is the algebraic closure of $K_{G_0}$ in the algebraically closed field $\Omega_*$, so it is algebraically closed. $\square$

So Proposition 5.11.9 can replace Proposition 5.7.2, item 8, in the proofs of Proposition 5.7.3 and of Theorem 5.7.5, part 1. Proposition 5.7.4 uses item 8 only through Proposition 5.7.3, and Theorem 5.7.5, part 3, only through part 1 and Proposition 5.7.3. Corollary 5.7.8 and Theorem 5.7.9 use it only through Proposition 5.7.3 and Theorem 5.7.5. So these statements hold without Theorem 5.2.6, part 1, and without [Kap42, Theorem 3]. The statement of Proposition 5.7.3 says that its proof does not use Theorem 5.2.6. Its proof uses Theorem 5.2.6, part 1, through Proposition 5.7.2, items 7 and 8, as its Status line says. With Proposition 5.11.9 in place of item 8 the claim of the statement holds.

### The uses of defectlessness in Chapter 5

**Remark 5.11.10 (which uses of Theorem 5.2.6, part 1, remain).** We read each place in Sections 5.1 to 5.10 that cites Theorem 5.2.6, Lemma 5.2.5, Lemma 5.4.1, part 3, or the algebraic maximality of a union base.

1. These places use only algebraic maximality (Theorem 5.2.6, part 2), so Theorem 5.11.3 can replace Theorem 5.2.6 there. Section 5.3: Proposition 5.3.3, items 5 and 8, and Proposition 5.3.6, item 8, through Corollary 4.3.11, part 2, for the pair $(p^{-E}G, p^{-E}\Gamma)$. Section 5.4: Lemma 5.4.2, part 1, Lemma 5.4.3, step (ii), and the step that gives $t \in B$ and $\lambda = \infty$ after Lemma 5.4.3, all through Lemma 5.4.1, part 3. Section 5.5: Lemma 5.5.2, step (c), and the use of Lemma 5.4.1, part 3, for $B_W$. Section 5.6: Example 5.6.1, item 3. Section 5.8: Lemma 5.8.4 and Theorem 5.8.5, and through them Theorem 5.8.3, Theorem 5.8.6 and Proposition 5.8.7. Section 5.9: Proposition 5.9.2, step 1, which uses Theorem 4.2.5 at the level $0$; Lemma 5.11.1, part 3, replaces it, and Lemma 6.23.3 can replace Theorem 4.2.6 there.
2. Section 5.7 uses part 1 through Remark 5.7.1 and Proposition 5.7.2, item 7, that is, Lemma 4.2.40 over $B_0$, and item 8 rests on item 7. After Proposition 5.11.9, only item 7 itself uses part 1. Remark 5.7.1 states the degree formula $[D : B_0] = (\Gamma_D : G_0)$, and only item 7 uses it.
3. Lemma 5.4.1, part 3, states that $K_{G_0}^h$ is defectless. The proof moves Theorem 5.2.6, parts 1 and 2, along $\iota_0$. We found no place that uses the word "defectless" of this part. The uses listed in item 1 need only algebraic maximality.
4. Theorem 5.2.6, part 3, is not cited in Chapter 5.
5. So the statements of Chapter 5 that still use Theorem 5.2.6, part 1, are: Theorem 5.2.6, parts 1 and 3, themselves; Remark 5.7.1; Proposition 5.7.2, item 7; and the word "defectless" in Lemma 5.4.1, part 3. By Theorem 5.11.8 these uses no longer need [Kuh10, Theorem 1.1].

Status: a reading of Chapter 5 inside the project. The list in item 1 may miss a place that cites these results without their numbers. The reading had no second reader.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

Before Section 5.12, [Kuh10, Theorem 1.1] also entered Chapter 5 in other places. Lemma 3.46.6, part 1, cites it through Theorem 3.46.3, for the field $K_0 = k(u_1, \dots, u_m)$ of Setting RF, and Section 3.47 uses Section 3.46. The proof of Theorem 5.1.1 in Section 5.5 uses Theorem 3.47.2 when $G$ is finitely generated (Section 5.1, the quoted input, item 7). Theorem 5.11.8, part 1, gives that $K_0^h$ is defectless. Lemma 3.46.6, part 1, asks that $K_0$ itself is defectless. Theorem 5.12.3 proves the step from $K_0^h$ to $K_0$, and Corollary 5.12.4 gives Lemma 3.46.6, part 1, without [Kuh10]. Chapter 4 also cites Theorem 4.2.5 and Lemma 4.2.40 with the proof through [Kuh10]. Lemma 5.11.1, part 3, and Theorem 5.11.8, part 1, give these two results without [Kuh10]. We do not edit Sections 3.46 and 4.2. Section 5.12 traces each use of [Kuh10] in the proof of Theorem 5.1.1 (Remark 5.12.6), and Sections 5.2 to 5.10 now cite Theorems 5.11.3 and 5.11.8.

### What this section does not prove

- It does not give a proof that an outside expert has read. The proofs rest on Volume 5, Theorem 4.5.24, which is a second proof written in this project, and on Lemma 6.23.3, which had one check inside the project. No reader other than the writer has checked the text of this section.
- By itself it does not remove [Kuh10, Theorem 1.1] from Section 3.46 or from Theorem 3.47.2, and it does not show that the proof of Theorem 5.1.1 is free of [Kuh10]. It proves that $K_0^h$ is defectless in Setting RF. The step to $K_0$ and the trace are in Section 5.12 (Theorem 5.12.3, Corollary 5.12.4 and Remark 5.12.6).
- It does not edit Sections 5.2 to 5.10. That edit came with Section 5.12: Lemma 5.2.5, Theorem 5.2.6 and Remark 5.7.1 now cite Theorem 5.11.8, and name [Kuh10, Theorem 1.1] only as the first proof.
- It covers no pair without the hypothesis on the orders in $G_0/\Gamma_0$. Example 5.2.7 and the paragraph after Lemma 5.11.2 show that the conclusions and the proof fail there.
- It does not remove the toric chart of Propositions 3.47.5 and 3.47.7 from the proof of Theorem 5.1.1. By itself it does not remove [Kuh10b, Proposition 2.8]; Proposition 5.12.5 does this with Theorem 5.11.3.
- It does not solve the problem of local uniformization in positive characteristic, and it says nothing on the wild case.

### Status

- Lemmas 5.11.1 and 5.11.2, Theorem 5.11.3, Proposition 5.11.4, Remark 5.11.5, Proposition 5.11.6, Lemma 5.11.7, Theorem 5.11.8 and Proposition 5.11.9 are results of this project with written proofs, or standard facts with written proofs. We do not claim that the statements are new. Theorems 5.11.3 and 5.11.8 are second proofs of Theorem 5.2.6 and Lemma 5.2.5.
- With this section, the algebraic maximality of the union base (Theorem 5.11.3) and its defectlessness (Theorem 5.11.8) no longer need [Kuh10, Theorem 1.1]. They rest on Volume 5, Theorem 4.5.24, on Lemma 3.55.10, part 3, and on standard facts.
- The text of this section had no check by a reader of the project who did not write it. No outside expert has read it. It is not in a journal.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The section comes from the research notes on the union base and on Volume 5, Theorem 4.5.24. We changed the notes in these points. The notes port the five steps of the proof of Theorem 4.5.24 to the union base. Step 3 does not port as written when $G_0$ is not finitely generated (Remark 5.11.5, item 3), so the main proof reduces to a level instead (Lemma 5.11.2), and Remark 5.11.5, item 4, gives a replacement for Step 3. The notes leave defectlessness open. Proposition 5.11.6 and Lemma 5.11.7 close it for the henselization of a level, and the degree chain of Theorem 5.2.6 moves it to the union base. The notes use Kaplansky's theorem for the separation over $B_0$. Proposition 5.11.9 uses the written Lemma 6.23.3 instead.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Not used in the proofs of this section. Named because Lemma 5.2.5, Theorem 5.2.6 and Section 3.46 cite Theorem 1.1, and Remark 5.11.10 lists where it still enters.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Not cited in the proofs. Lemmas 4.2.22, 6.23.2 and 6.23.3 follow its method and have written proofs.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: fact (a) of Section 3.45 on the henselization, through Lemma 3.52.1, and Hensel's lemma, through Theorem 4.2.11 and Volume 5.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: the separable closure in a normal extension [Chapter V, Section 6], in Lemma 5.11.7; the theorems of Sylow, in Lemma 5.11.7 and Remark 5.11.5; and the structure of finite abelian groups, in Remark 5.11.5.
