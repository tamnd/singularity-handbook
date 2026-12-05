---
title: "Peeling, attainment and the boundary cases of the balanced case"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Peeling, attainment and the boundary cases of the balanced case

Sections 9.42 and 9.43 reduce the balanced case (Bal) of Definition 9.40.2 to a small number of cells. In a standard frame $(B, N_2, W)$ of a balanced step, the frame supremum $D_B(g)$ is the class supremum $s_g$. The partner $z$ with $B_z = B$ exists if and only if the class contains a t-coordinate of $N_2$ over $B$ (Lemma 9.32.2, part 4). Proposition 9.42.17 shows that such a t-coordinate forces $D_B(g)$ to be attained, and it puts each polynomial maximizer into one of three cells. Three questions stayed open there. The first asks whether a peeling ends (Section 9.43, What stays open, item 5). The second asks whether the boundary $\rho = \chi$ of the region (b) of Theorem 9.36.13 can be decided (item 6 there, and Remark 9.42.20). The third asks whether $\lambda \in \Gamma$ is sufficient for a t-coordinate in the last region of the table (III) of Theorem 9.38.18 (Remark 9.42.5).

This section shows that the three questions meet in one question: in (Bal), is the frame supremum $D_B(g) = s_g$ attained? Attainment decides the partner in every cell but one cell of (Dom). We state the question and that cell together as Question 9.52.20. This question is the thread of the section. Section 9.68 later decides that cell negatively and removes the exception (Corollaries 9.68.3 and 9.68.4).

The results are these. Some finite sequence of monomial peelings takes a polynomial representative to a polynomial maximizer if and only if the frame supremum is attained (Proposition 9.52.2). At the frame supremum $0$ with $\lambda \in \Gamma$, attainment gives a t-coordinate (Theorem 9.52.4). This needs no tie hypothesis and no hypothesis on the kind of the class. So at $D_B(g) = 0$ the class contains a t-coordinate if and only if $D_B(g)$ is attained and $\lambda \in \Gamma$ (Corollary 9.52.5). The last region of the table (III) is not empty, and it contains no representative of degree at most $p$ and no $p$-th power (Example 9.52.8 and Proposition 9.52.9). On the boundary $\rho = \chi$, two representatives in one frame can have the same numbers $\delta$, $\chi$, $\xi$ and $\rho$, both with $(A_L)$ failing, and opposite answers (Examples 9.52.10 and 9.52.11 and Remark 9.52.12). Such frames exist when $\Gamma$ is dense (Proposition 9.52.13). In a balanced step, attainment decides the partner except in one cell of (Dom) (Proposition 9.52.19). Corollary 9.68.4 removes this exception.

The last part treats generating pairs that may be dependent. We translate $t_2$ by elements $c \in N_1$. A comparison lemma bounds the loss $\Delta$ of Theorem 9.45.14 by a multiple of the defect of independence $\varepsilon(c)$ of the translate (Lemma 9.52.15). With Theorem 9.45.14, part 2, this gives a gap lemma for each translate (Proposition 9.52.16). The infimum of $\varepsilon(c)$ is $0$ (Proposition 9.52.17), but a bound on the multiplier is open. In the data of Theorem 9.28.23 the loss of Example 9.45.16 is at least $p + 1/2$ (Example 9.52.18).

The section does not answer Question 9.52.20. It does not prove that the greedy peeling ends, it does not decide the boundary $\rho = \chi$ at the level of a step, and it gives no gap lemma without the condition (H) and without a loss. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.40, 9.42, 9.43 and 9.45. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one with the value group $\Gamma$, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$. For $z \in N_2$ we put $E_z = h(k(x, z))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. For a defect step $\wp(\theta) = g$ over $N_2$, $s_g$ is the supremum of the values of $[g]_{N_2}$.

Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$, the values $\beta_i$, the weights $w_i$, the numbers $\mu_P$, $M(P)$ and $J(P)$, frame suprema, maximizers, polynomial representatives and polynomial maximizers are those of Definition 9.32.1. A constant polynomial has $\mu = \infty$. The derivatives $P^{[i]}$ are the Hasse derivatives used there. The numbers $y$, $\vartheta$, $\delta$, $\chi$, $\xi$ and $\rho$ of a polynomial, the polynomials $F_b$ and the condition $(A_L)$ are those of Definition 9.36.8. The cells (T), (Mb), (Dom) and (A4) and the tables (I) to (V) are those of Theorem 9.38.18. For a subfield $E$ and $g \in N_2$ we write $D_E(g) = \sup_{e \in [g]_{N_2}}\operatorname{dist}(e, E)$, as in Theorem 9.45.14, part 2.

The hypothesis (Imm) says that $N_2/K_0$ is immediate. The hypothesis (Ind) of Section 9.40 says that $(t_1, t_2)$ is independent over $h(K_0)$ and that (Imm) holds. Under (Ind) the standard frames are $\mathcal{F}_1 = (B_2, N_2, t_1)$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$, with $\lambda_1 = \operatorname{dist}(t_1, B_2)$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$. A standard frame of a balanced step is as in Proposition 9.42.17. In such a frame $(B, N_2, W)$, the partner $z$ with $B_z = B$ is as in Proposition 9.42.19.

We use two elementary facts many times.

(D-close) Let $B$ be a subfield, let $a, a' \in \tilde\Omega$, and assume that $\operatorname{dist}(a, B) < \nu(a - a')$. Then $\operatorname{dist}(a', B) = \operatorname{dist}(a, B)$. Indeed, for each $b \in B$ we have $\nu(a - b) \le \operatorname{dist}(a, B) < \nu(a - a')$, so $\nu(a' - b) = \nu(a - b)$.

(Luc) Let $r \ge 0$. The derivatives of positive order of $X^{p^r}$ vanish except at the index $p^r$, where the derivative is $1$. Indeed, $(X + Y)^{p^r} = X^{p^r} + Y^{p^r}$ in characteristic $p$.

### Part A. Monomial peeling and attainment

A peeling changes a polynomial representative by an Artin-Schreier term, so that the weights can rise. Proposition 9.26.23 and the proof of Proposition 9.42.17 use a peeling at the top index with a special coefficient. Here we allow every monomial. Then a finite peeling reaches a maximizer exactly when the frame supremum is attained. The price is that this says nothing about a rule for the choice of the monomials.

**Definition 9.52.1 (monomial peeling).** Let $(B, L, W)$ be a frame, and let $F \in B[X]$. For $q \in B$ and an integer $m \ge 0$, the *monomial peeling* of $F$ by $qX^m$ is the polynomial
$$F - \wp(qX^m) = F - q^pX^{pm} + qX^m.$$

A *peeling sequence* is a finite or infinite sequence $F_0, F_1, \dots$ in $B[X]$ in which each $F_{n + 1}$ is a monomial peeling of $F_n$. The choice of $q$ and $m$ is free at each step.

Status: a definition of this project from the research notes peel, checked by the referee report on them. We use the repair of the report: the definition allows every $q \in B$ and every $m \ge 0$.

This statement is not in Lean.

We have $(F - \wp(qX^m))(W) = F(W) - \wp(qW^m)$, and $qW^m \in L$. So a peeling keeps the class: if $F$ is a polynomial representative of $[g]_L$, then so is each term of a peeling sequence that starts at $F$. The polynomial $F_b = F - b^pX^p + bX$ of Definition 9.36.8 is the monomial peeling of $F$ by $bX$. The step $f_{new} = f - D^pS^J + DS^{J/p}$ of Proposition 9.26.23 is the monomial peeling by $DS^{J/p}$, with a special choice of the coefficient and of the exponent.

**Proposition 9.52.2 (a finite peeling reaches a maximizer if and only if the frame supremum is attained).** Let $(B, L, W)$ be a frame, let $g \in L$ with $D = D_B(g) < \infty$, and let $F$ be a polynomial representative of $[g]_L$. Then some finite sequence of monomial peelings, by monomials $qX^m$ with $q \in B$ and $m \ge 0$, takes $F$ to a polynomial maximizer if and only if $D$ is attained.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repair of the report: the statement says that some finite peeling reaches a maximizer, and the remark after the proof says what the proposition is.

This statement is not in Lean.

*Proof.* Assume that a finite peeling sequence takes $F$ to a polynomial maximizer $F'$. Then $F'(W) \in [g]_L$ and $\mu_{F'} = D < \infty$, so $F'$ is not constant. By Proposition 9.26.6, $\operatorname{dist}(F'(W), B) = \mu_{F'} = D$. So $F'(W)$ attains $D$.

Conversely, let $e \in [g]_L$ with $\operatorname{dist}(e, B) = D$. Write $e = F(W) - \wp(Z)$ with $Z \in L$. Fix a real number $\Lambda > \max(0, D)$. Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B$), gives $Q \in B[X]$ with $\nu(Z - Q(W)) > \Lambda$. Put $\eta = \wp(Z - Q(W))$. Since $\nu(Z - Q(W)) > 0$, we have $\nu(\eta) = \nu(Z - Q(W)) > \Lambda > D$. By the additivity of $\wp$,
$$F(W) - \wp(Q(W)) = e + \wp(Z) - \wp(Q(W)) = e + \eta.$$

By (D-close), $\operatorname{dist}(e + \eta, B) = D$. Write $Q = \sum_mq_mX^m$. In characteristic $p$ we have $\wp(Q) = \sum_m\wp(q_mX^m)$ as polynomials. So $F' = F - \wp(Q)$ is reached from $F$ by the finite sequence of the monomial peelings by the $q_mX^m$. We have $F'(W) = e + \eta$. If $F'$ were constant, then $\operatorname{dist}(F'(W), B) = \infty$, against $D < \infty$. So $F'$ is not constant, and $\mu_{F'} = \operatorname{dist}(F'(W), B) = D$ by Proposition 9.26.6. So $F'$ is a polynomial maximizer. $\square$

The proposition is Proposition 9.32.3, part 1, combined with the additivity of $\wp$. It is not a statement about the peeling step of Proposition 9.26.23. It does not say that a rule for the choice of $q$ and $m$ reaches a maximizer. Question 9.52.21 asks this for the greedy rule.

**Proposition 9.52.3 (peeling at an unattained frame supremum).** Let $(B, L, W)$, $g$, $D < \infty$ and $F$ be as in Proposition 9.52.2, and assume that $D$ is not attained.

1. No polynomial representative $G$ of $[g]_L$ has $\mu_G = D$. So no finite peeling sequence from $F$ reaches the weight $D$.
2. There is an infinite peeling sequence $F = F_0, F_1, F_2, \dots$ with $\sup_n\mu_{F_n} = D$. Along a subsequence, $\mu_{F_n}$ increases strictly.

With Proposition 9.52.2: no finite peeling from $F$ reaches a polynomial maximizer if and only if $D$ is not attained.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repair of the report. The notes said that $\mu_{F_n}$ increases to $D$ along the whole sequence, and that infinite peeling occurs exactly in the unattained cases. Both sentences are false as written. The proof of the notes gives the statement above, and the remark after the proof gives the counterexample of the report.

This statement is not in Lean.

*Proof.* (1) Let $G$ be a polynomial representative with $\mu_G = D$. Since $D < \infty$, $G$ is not constant. By Proposition 9.26.6, $\operatorname{dist}(G(W), B) = D$, so $G(W)$ attains $D$. This is false. Each term of a peeling sequence from $F$ is a polynomial representative, so none has the weight $D$.

(2) Since $D$ is finite and not attained, there are $e_k \in [g]_L$, for $k \ge 1$, such that $\operatorname{dist}(e_k, B)$ increases strictly with the limit $D$. Fix $k$. Write $e_k = F(W) - \wp(Z_k)$ with $Z_k \in L$, and choose $Q_k$ as in the proof of Proposition 9.52.2, with a real number $\Lambda_k > \max(0, D)$. That proof uses only $\operatorname{dist}(e_k, B) < \Lambda_k$. It shows that $G_k = F - \wp(Q_k)$ is not constant and that $\mu_{G_k} = \operatorname{dist}(e_k, B)$. Put $Q_0 = 0$ and $G_0 = F$. Then
$$G_k = G_{k - 1} - \wp(Q_k - Q_{k - 1}).$$

Write $Q_k - Q_{k - 1}$ as a sum of monomials. So $G_k$ is reached from $G_{k - 1}$ by a finite block of monomial peelings. For $k \ge 2$ the block is not empty, since $\mu_{G_k} \ne \mu_{G_{k - 1}}$. The blocks together form an infinite peeling sequence. Its terms $G_k$ have the weights $\operatorname{dist}(e_k, B)$, which increase strictly with the limit $D$. Each term $F_n$ is a nonconstant polynomial representative, so $\mu_{F_n} = \operatorname{dist}(F_n(W), B) \le D$ by Proposition 9.26.6. Hence $\sup_n\mu_{F_n} = D$. $\square$

Inside a block the weight can drop. For example, the peeling by $qX^m$ followed by the peeling by $-qX^m$ returns to the start, and the middle term can have a smaller weight when $\nu(q)$ is small. Infinite peeling sequences that never reach $D$ also exist when $D$ is attained. Take Example 9.36.10, with $F = X^{2p}$. There $\xi = \nu(W) + \lambda < 2\lambda < 0$, $w_p(F) = p\xi$ and $w_{2p}(F) = \chi = 2p\lambda > p\xi$, so $\mu_F = p\xi < \xi = D$, and $W^2$ attains $D$. The peeling by a constant $q \in B$ (the exponent $m = 0$) changes only the constant term, so it keeps $\mu$. So $F$, $F - \wp(q_1)$, $F - \wp(q_1) - \wp(q_2)$, and so on, is an infinite peeling sequence with the weight $\mu_F < D$ at each term. For $\nu(W) = (2p - 1)\lambda$ this weight is $2p^2\lambda$, and $D = 2p\lambda$. So the right statements are about finite peeling sequences, as above.

### Part B. The frame supremum zero

Proposition 9.32.3, parts 4 and 5, finds a t-coordinate from a polynomial maximizer when $D < 0$. The tool is the peeling at the top index $J$, and it needs $\beta_J \in p\Gamma$. At $D = 0$ nothing was known. Remark 9.42.5 shows that $\lambda \in \Gamma$ is necessary in the last region of the table (III). We now show that at $D = 0$ the top-index peeling always works when $\lambda \in \Gamma$. The new term of a peeling step has the weight $\mu/p$. For $\mu < 0$ this is larger than $\mu$. For $\mu = 0$ it equals $\mu$, and this is harmless.

**Theorem 9.52.4 (Theorem D0).** Let $(B, L, W)$ be a frame with $\lambda \in \Gamma$, and let $g \in L$. Assume that $D_B(g) = 0$ and that $D_B(g)$ is attained. Then $[g]_L$ contains a t-coordinate of $L$ over $B$ with the distance $0$.

Status: a result of this project from the research notes peel, checked by the referee report on them. The report checked that the proof uses no tie hypothesis, no bound on the degree and no hypothesis on the kind of the class, and that both hypotheses are needed. We add the remark on cancellation that the report asks for.

This statement is not in Lean.

*Proof.* Step 1. By Proposition 9.32.3, part 1, there is a polynomial representative $F$ such that $F(W)$ attains $D = 0$. Then $F$ is not constant, and $\mu_F = \operatorname{dist}(F(W), B) = 0$ by Proposition 9.26.6. So $F$ is a polynomial maximizer. If $M(F) = \{1\}$, then $F(W)$ is a t-coordinate of $L$ over $B$ by Lemma 9.26.10, part 2, and its distance is $\mu_F = 0$. This ends the proof in this case.

Step 2. Let $J = J(F) > 1$. By Proposition 9.26.18, part 2, $J = p^s$ with $s \ge 1$. Then $\beta_J(F) = \mu_F - J\lambda = p\gamma$ with $\gamma = -p^{s - 1}\lambda$, and $\gamma \in \Gamma$ because $\lambda \in \Gamma$. The field $B$ has the value group $\Gamma$, so there is $d \in B$ with $\nu(d) = \gamma$. The element $F^{[J]}(W)/d^p$ of $L$ has the value $0$. The extension $L/B$ is immediate, so its residue lies in $k$. The field $k$ is algebraically closed, so the residue is $c_0^p$ with $c_0 \in k^\times$. Since $k \subseteq K_0 \subseteq B$, the element $q = c_0d$ lies in $B$, with $\nu(q) = \gamma$ and $\nu(F^{[J]}(W) - q^p) > p\gamma = \beta_J(F)$.

Step 3. Put
$$F_{new} = F - \wp(qX^{J/p}) = F - q^pX^J + qX^{J/p}.$$

This is a monomial peeling, so $F_{new}(W) \in [g]_L$.

Step 4. By (Luc), the derivatives of positive order of $X^J$ and of $X^{J/p}$ vanish except at $J$ and at $J/p$. So $F_{new}^{[J]} = F^{[J]} - q^p$, $F_{new}^{[J/p]} = F^{[J/p]} + q$, and $F_{new}^{[i]} = F^{[i]}$ for each other $i \ge 1$. At the index $J$,
$$w_J(F_{new}) = \nu(F^{[J]}(W) - q^p) + J\lambda > \beta_J(F) + J\lambda = 0.$$

At the index $J/p$, $w_{J/p}(F_{new}) \ge \min(w_{J/p}(F), \nu(q) + (J/p)\lambda) = \min(w_{J/p}(F), 0) = 0$, since $\nu(q) + p^{s - 1}\lambda = 0$ and $w_{J/p}(F) \ge \mu_F = 0$. The other weights are those of $F$, so they are at least $0$.

Step 5. If $F_{new}$ were constant, or had $\mu_{F_{new}} > 0$, then $F_{new}(W)$ would have a distance greater than $0$ to $B$ (Proposition 9.26.6 in the second case). Then Proposition 9.32.3, part 2, would give $D = \infty$, against $D = 0$. So $F_{new}$ is not constant, $\mu_{F_{new}} = 0$, and $F_{new}$ is a polynomial maximizer. Let $i \in M(F_{new})$. Then $i \ne J$, because $w_J(F_{new}) > 0$. If $i \ne J/p$, then $w_i(F) = w_i(F_{new}) = 0$, so $i \in M(F)$. Hence $M(F_{new}) \subseteq (M(F) \setminus \{J\}) \cup \{J/p\}$, and $J(F_{new}) < J$.

Step 6. Repeat Steps 2 to 5 with $F_{new}$ in the place of $F$. The numbers $J(F)$ form a strictly decreasing sequence of powers of $p$. So after at most $s$ steps we reach a polynomial maximizer with $M = \{1\}$, and Step 1 ends the proof. $\square$

Four remarks.

- The new term $qX^{J/p}$ has the weight $\nu(q) + (J/p)\lambda = \mu/p$. For $\mu < 0$ this is larger than $\mu$, and this is why Proposition 9.26.23, part 1, gives $M(f_{new}) = M(f) \setminus \{J\}$. For $\mu = 0$ it equals $\mu$, and $J/p$ can enter $M(F_{new})$. This is harmless, because $J/p < J$.
- When $\lambda \in \Gamma$, the value $\beta_J = -J\lambda$ lies in $p\Gamma$ for every $J = p^s$ with $s \ge 1$. So the tie hypothesis (P) of Proposition 9.32.3, part 4, holds without being assumed. The theorem is the analogue at $D = 0$ of Proposition 9.32.3, part 5, with $D \in p\Gamma$. Note that $0 \in p\Gamma$.
- The proof uses neither the kind of the class nor the degree of $F$. In particular it does not assume that $[g]_L$ is a defect class.
- Step 5 excludes a cancellation. A priori one step could raise all weights above $0$, or make the polynomial constant. Then the class would have a distance greater than $0$ to $B$, and $D = 0$ forbids this.

Both hypotheses of the theorem are needed. A t-coordinate in a class with a finite frame supremum attains it (Proposition 9.42.1), so attainment is needed. In (D-33) at $s_g = 0$ both frame suprema are attained, both standard partners fail, and the distance of each t-coordinate of $N_2$ over $B_2$ lies outside $\Gamma$ (Proposition 9.42.7, parts 1, 2 and 4). So $\lambda \in \Gamma$ cannot be dropped.

For a frame $(B, L, W)$ we put $\mathcal{C}(B) = \lambda + \Gamma$. By Lemma 9.40.5 this coset contains the distance of each t-coordinate of $L$ over $B$, so it does not depend on the choice of $W$. For $L = N_2$ it is the coset of Definition 9.43.2.

**Corollary 9.52.5 (the criterion at the frame supremum zero).** Let $(B, L, W)$ be a frame, and let $g \in L$ with $D_B(g) = 0$. Then $[g]_L$ contains a t-coordinate of $L$ over $B$ if and only if $D_B(g)$ is attained and $\lambda \in \Gamma$, that is, $\mathcal{C}(B) = \Gamma$.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repairs of the report: the coset $\mathcal{C}(B)$ is defined through Lemma 9.40.5, because Definition 9.43.2 covers only $L = N_2$, and the proof of the converse uses the given $W$.

This statement is not in Lean.

*Proof.* Let $W'$ be a t-coordinate of $L$ over $B$ in $[g]_L$. By Proposition 9.42.1, $W'$ has the distance $D = 0$, it attains $D$, and $0 - \lambda \in \Gamma$. So $\lambda \in \Gamma$. Conversely, if $D_B(g)$ is attained and $\lambda \in \Gamma$, Theorem 9.52.4 in the frame $(B, L, W)$ gives a t-coordinate. $\square$

This answers the question of Remark 9.42.5 up to attainment. In the last region of the table (III) with $D_B = 0$, the condition $\lambda \in \Gamma$ is sufficient for a t-coordinate if and only if $D_B = 0$ is attained. Whether it is attained is Question 9.52.23.

**Remark 9.52.6 (the top-index peeling from a maximizer).** Let $(B, L, W)$ be a frame, let $g \in L$ with $D = D_B(g) < \infty$, and let $F$ be a polynomial maximizer with $J = J(F) > 1$. The top-index peeling replaces $F$ by $F - \wp(qX^{J/p})$, with $q \in B$ and $\nu(F^{[J]}(W) - q^p) > \beta_J(F)$. Such a $q$ exists when $\beta_J(F) \in p\Gamma$ (Step 2 of the proof of Theorem 9.52.4).

1. The top-index peeling reaches a polynomial maximizer with $M = \{1\}$ in at most $\log_pJ$ steps in three cases:
   - (a) $[g]_L$ is a defect class, $D < 0$, and the tie hypothesis (P) holds. This is the proof of Proposition 9.32.3, part 4.
   - (b) $[g]_L$ is a defect class, $D < 0$, $\lambda \in \Gamma$ and $D \in p\Gamma$. Then $\beta_J = D - J\lambda \in p\Gamma$ for every polynomial maximizer, so (P) holds, and (a) applies. This is Proposition 9.32.3, part 5.
   - (c) $D = 0$ and $\lambda \in \Gamma$. This is Theorem 9.52.4.
2. Let $D < 0$, $\lambda \in \Gamma$ and $D \notin p\Gamma$. Then $J\lambda \in p\Gamma$, so $\beta_J(F) = D - J\lambda \notin p\Gamma$, and the peeling cannot start. The class contains no t-coordinate of $L$ over $B$. Indeed, $D = \mu_F \in \Gamma \setminus p\Gamma$, and a t-coordinate in the class would have the distance $D$ (Proposition 9.32.3, part 3). Then the same part 3 would give $M(F) = \{1\}$, against $J(F) > 1$. For a defect class this is also Proposition 9.32.3, part 5. For every $\lambda$, at $D < 0$, a polynomial maximizer $F$ with $\beta_j(F) \notin p\Gamma$ for some $j \in M(F)$ with $j \ge 2$ certifies that the class contains no t-coordinate of $L$ over $B$ (Theorem 9.68.1).
3. Let $D = 0$ and $\lambda \notin \Gamma$. The step at $J = p^s$ needs $\beta_J = -J\lambda \in p\Gamma$, that is, $(J/p)\lambda \in \Gamma$. Steps 2 to 5 of the proof of Theorem 9.52.4 use $\lambda \in \Gamma$ only through this condition. So the peeling continues while $(J/p)\lambda \in \Gamma$, and it stops at some $J > 1$, at the latest at $J = p$. The class contains no t-coordinate of $L$ over $B$, by Proposition 9.42.1: such a t-coordinate would have the distance $0$, and $0 - \lambda \in \Gamma$.

So in the cases 2 and 3 the peeling stops at a polynomial maximizer with $J > 1$, and this is a true end.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repair of the report: the remark gives the reason for each case, and case 3 cites Proposition 9.42.1.

This statement is not in Lean.

**Corollary 9.52.7 (the step form at the frame supremum zero).** Assume (Ind), and let $\wp(\theta) = g$ be a defect step over $N_2$.

1. If $D_{B_2}(g) = 0$, then (Alt3) holds with the partner $t_2$ if and only if $D_{B_2}(g)$ is attained and $\lambda_1 \in \Gamma$.
2. If $D_{N_1}(g) = 0$, then (Alt3) holds with the partner $t_1$ if and only if $D_{N_1}(g)$ is attained and $\lambda_2 \in \Gamma$.

Status: a result of this project from the research notes peel, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 9.32.2, part 4, in the frame $\mathcal{F}_1$ (respectively $\mathcal{F}_2$), the partner $t_2$ (respectively $t_1$) exists if and only if the class contains a t-coordinate of $N_2$ over $B_2$ (respectively $N_1$). Corollary 9.52.5 in that frame ends the proof. $\square$

The corollary agrees with the earlier results at $s_g = 0$.

- (A4) with $\chi = 0$. There $\lambda \notin \Gamma$ (Theorem 9.42.4, part 1). So Corollary 9.52.5 gives no t-coordinate when $D = 0$, as Theorem 9.42.4, part 3, says. In Proposition 9.42.6, part 3, the partner $t_1$ needs $\lambda_2 \in \Gamma$. Corollary 9.52.7 adds that this is sufficient once $D_{N_1}(g) = 0$ is attained.
- (D-33) at $s_g = 0$. Both frame suprema are attained (Proposition 9.42.7, part 2), and both standard partners fail (part 1 there). By Corollary 9.52.7, $\lambda_1 \notin \Gamma$ and $\lambda_2 \notin \Gamma$. By Corollary 9.52.5 in the frame $(B_2, N_2, W)$, the distance of each t-coordinate $W$ of $N_2$ over $B_2$ lies outside $\Gamma$. Part 4 there gives the finer statement $\lambda_W \in \frac1p\Gamma \setminus \Gamma$. So, given parts 1 and 2 there, Corollaries 9.52.5 and 9.52.7 give a second proof of the part "not in $\Gamma$" of part 4.
- (Dom) with a polynomial maximizer at $s_g = 0$. Proposition 9.42.19 assumes $s_g < 0$. At $s_g = 0$ the maximizer attains $D = 0$, and Corollary 9.52.7 decides the partner: it exists if and only if $\lambda \in \Gamma$.

### Part C. The last region of the table (III)

The last region of the table (III) of Theorem 9.38.18 is the cell where $\delta$ is finite and not attained, $\chi = 0$, $\xi \ge 0$ and $\rho \ge 0$. There $\rho = 0$, $(A_L)$ fails, and $D_B(F(W)) \in \{0, \infty\}$. By Proposition 9.40.18, part 1, the cell matters for a step only when $s_g = D_B = 0$. By the proof of Proposition 9.42.17, case (c), the cell contains no polynomial maximizer when $D = 0$. By Corollary 9.52.5, a t-coordinate exists there if and only if $D = 0$ is attained and $\lambda \in \Gamma$. We show that the cell is not empty, also with a t-coordinate, and we exclude two kinds of polynomials.

**Example 9.52.8 (a representative in the last region).** Let $p \ge 3$, let $(B, L, W)$ be a frame with $\lambda \in \Gamma$, and let $a, c \in B$ with $\nu(a) = -\lambda$ and $\nu(c) = -2\lambda$. Put
$$F = aX + \wp(cX^2) = aX - cX^2 + c^pX^{2p}.$$

1. $F^{[1]} = a - 2cX$, $F^{[2]} = -c$, $F^{[p]} = 2c^pX^p$ and $F^{[2p]} = c^p$, and the other derivatives of positive order vanish. The numbers of $F$ are $\vartheta = 2cW$, $\delta = -\lambda$ (not attained), $\chi = 0$, $\xi = 0$ and $\rho = 0$. So $F$ is in the last region of the table (III).
2. The class $[F(W)]_L$ contains the t-coordinate $aW$ of $L$ over $B$, with the distance $0$. So either $D_B(F(W)) = 0$ and $aW$ attains it, or $D_B(F(W)) = \infty$.
3. $w_1(F) = \nu(W) - \lambda < 0$. So $F$ is not a polynomial maximizer.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repair of the report: part 3 is added, in agreement with the proof of Proposition 9.42.17, case (c).

This statement is not in Lean.

*Proof.* (1) The derivatives of $X^2$ of positive order are $2X$ and $1$. By the theorem of Lucas, $\binom{2p}{i} \not\equiv 0$ modulo $p$ only for $i \in \{0, p, 2p\}$, and $\binom{2p}{p} \equiv 2$ (Lemma 9.38.1, part 3). This gives the derivatives. So $y = a - 2cW$ and $U = 2c^pW^p = (2cW)^p$, since $2^p = 2$ in $k$. Hence $\vartheta = 2cW$. By Lemma 9.26.7, part 2, $2cW$ is a t-element over $B$ with the distance $\nu(2c) + \lambda = -\lambda$. The distance of a t-element is not attained, by the algebraic point test with $\alpha \in B$. So $\delta = -\lambda$ is not attained, and $\chi = p(\delta + \lambda) = 0$. Next, $\vartheta + y = a$, so $\xi = \nu(a) + \lambda = 0$. The indices $i \ge 2$ with $i \ne p$ and $F^{[i]} \ne 0$ are $2$ and $2p$, with $w_2(F) = \nu(c) + 2\lambda = 0$ and $w_{2p}(F) = p\nu(c) + 2p\lambda = 0$. So $\rho = 0$.

(2) $F(W) = aW + \wp(cW^2)$, so $aW \in [F(W)]_L$. By Lemma 9.26.7, part 2, $aW$ is a t-element over $B$ with the distance $\nu(a) + \lambda = 0$, and $L = B(W)^h = B(aW)^h$. So $aW$ is a t-coordinate of $L$ over $B$. If $D_B(F(W)) < \infty$, Proposition 9.42.1 shows that $D_B(F(W)) = 0$ and that $aW$ attains it. Otherwise $D_B(F(W)) = \infty$.

(3) Since $W$ is a t-element, $\nu(W) < \lambda$. So $\nu(2cW) = \nu(W) - 2\lambda < -\lambda = \nu(a)$, and $\beta_1(F) = \nu(a - 2cW) = \nu(W) - 2\lambda$. Hence $w_1(F) = \nu(W) - \lambda < 0 \le D_B(F(W))$, and $F$ is not a polynomial maximizer. $\square$

In the example one peeling reaches a maximizer: $F - \wp(cX^2) = aX$ has $M = \{1\}$ and the weight $0$.

**Proposition 9.52.9 (two kinds of polynomials outside the last region).** Let $(B, L, W)$ be a frame, and let $F \in B[X]$ be nonconstant.

1. If $\deg F \le p$, then $F$ is not in the last region of the table (III).
2. If $F = H^p$ with $H \in B[X]$, then $F$ is not in the last region of the table (III).

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repairs of the report: part 1 cites Proposition 9.38.13, and part 2 states that $H \in B[X]$.

This statement is not in Lean.

*Proof.* (1) Put $\Phi = F^{[p]}$. Since $\deg F \le p$, $\Phi$ is constant. Assume that $F$ is in the last region. Then $\delta$ is finite and not attained, so Proposition 9.38.13 gives $(A_L)$. By the first remark after Definition 9.36.8, $\xi < \chi/p = 0$. This contradicts $\xi \ge 0$.

(2) The polynomial $H$ is not constant. In $B[X, Y]$,
$$F(X + Y) = H(X + Y)^p = \Big(\sum_jH^{[j]}(X)Y^j\Big)^p = \sum_jH^{[j]}(X)^pY^{pj}.$$

So $F^{[pj]} = (H^{[j]})^p$, and $F^{[i]} = 0$ when $p \nmid i$. Hence $y = 0$, $\vartheta = H^{[1]}(W)$ and $\xi = \beta_1(H) + \lambda = w_1(H)$. Also $w_{pj}(F) = p\beta_j(H) + pj\lambda = pw_j(H)$, so $\rho = p\min\{w_j(H) : j \ge 2\}$. If $H^{[1]}$ is constant, then $\vartheta \in B$ and $\delta = \infty$, so $F$ is not in the last region. Otherwise Proposition 9.26.6 gives $\delta = \mu_{H^{[1]}}$. The identity $(H^{[1]})^{[i]} = (i + 1)H^{[i + 1]}$ shows that the weight of $H^{[1]}$ at the index $i$ is $w_{i + 1}(H) - \lambda$ when $p \nmid i + 1$, and $\infty$ otherwise. So
$$\delta + \lambda = \min\{w_j(H) : j \ge 2, p \nmid j\}.$$

Assume that $F$ is in the last region. Then $\chi = 0$, $\rho = 0$ and $\xi \ge 0$. So $\min\{w_j(H) : j \ge 2, p \nmid j\} = 0$, $\min\{w_j(H) : j \ge 2\} = 0$ and $w_1(H) \ge 0$. Hence $\mu_H = 0$, and it is attained at some $j \ge 2$ with $p \nmid j$. Such a $j$ is not a power of $p$. This contradicts Proposition 9.26.18, part 2. $\square$

So a representative in the last region has degree greater than $p$ and is not a $p$-th power over $B$. Example 9.52.8 has $D = 0$ attained, or $D = \infty$. We know no example in this region with $D = 0$ not attained (Question 9.52.23).

### Part D. The boundary $\rho = \chi$

The region (b) of Theorem 9.36.13 is the cell where $\delta$ is finite and not attained, $\chi < 0$, $\xi \ge \chi$ and $\rho \ge \chi$. Under $(A_L)$, $D = \chi$ and it is not attained (Theorem 9.36.9). By Corollary 9.38.15, part 2, $(A_L)$ can fail in this region only on the boundary $\rho = \chi$. On the boundary $D \ge \chi$, and the cell matters for a step only when $s_g = D \ge \chi$ (Proposition 9.40.18, part 2). Remark 9.42.20 gives a necessary condition for the partner there. We now show that the numbers do not decide the boundary in a frame.

The standing data of Example 9.52.11 are these. Let $p \ge 3$, and let $(B, L, W)$ be a frame with $\lambda < 0$. Let $u \in B$, put $\tau = u^{1/p}$, and assume that $\delta_u = \operatorname{dist}(\tau, B)$ is finite and not attained. Assume:

- (E-a) $\nu(\tau) > \lambda$;
- (E-b) $\delta_u < (2 - p)\lambda/p$;
- (E-c) $p\delta_u + (p - 1)\lambda \le \nu(W) < \lambda$.

The condition (E-b) says that $p\delta_u + (p - 1)\lambda < \lambda$, so the interval of (E-c) is not empty. By (E-a), $\delta_u \ge \nu(\tau) > \lambda$.

**Example 9.52.10 (E1 at the edge).** Let $p \ge 3$, let $(B, L, W)$ be a frame with $\lambda < 0$ and $\nu(W) = (2p - 1)\lambda$, and let $F = X^{2p}$.

1. $\delta = \lambda$ is not attained, $\chi = \rho = 2p\lambda$, $\xi = \nu(W) + \lambda = \chi$, and $(A_L)$ fails. So $F$ is on the boundary $\rho = \chi$ with $\xi = \chi$. The class $[F(W)]_L$ contains the t-coordinate $W^2$ of $L$ over $B$, and $D_B(F(W)) = \chi$ is attained by it.
2. $\mu_F = 2p^2\lambda < D_B(F(W))$. The peeling by $X^2$ gives $F - \wp(X^2) = X^2$, with $M(X^2) = \{1\}$ and $\mu_{X^2} = D_B(F(W))$.
3. If $\lambda \in \Gamma \setminus p\Gamma$, then $[F(W)]_L$ is not a defect class of $L$.

Status: a result of this project from the research notes peel, checked by the referee report on them. Part 3 is the remark that the report asks for.

This statement is not in Lean.

*Proof.* (1) Example 9.36.10 applies, since $\nu(W) \ge (2p - 1)\lambda$. It gives all claims, with $\xi = (2p - 1)\lambda + \lambda = 2p\lambda = \chi$.

(2) By (Luc) and Lemma 9.38.1, part 3, the weights of $F$ are $w_p(F) = \nu(2W^p) + p\lambda = 2p^2\lambda$ and $w_{2p}(F) = 2p\lambda$. Since $\lambda < 0$, $\mu_F = 2p^2\lambda < 2p\lambda$. Next, $F - \wp(X^2) = X^{2p} - X^{2p} + X^2 = X^2$. Its weights are $w_1 = \nu(2W) + \lambda = 2p\lambda$ and $w_2 = 2\lambda > 2p\lambda$.

(3) $W^2 = F(W) - \wp(W^2)$ lies in the class, and $\nu(W^2) = 2(2p - 1)\lambda$. The integer $2(2p - 1)$ is prime to $p$, since $p \ge 3$. If $\nu(W^2) \in p\Gamma$, write $1 = 2(2p - 1)a + pb$ with integers $a$ and $b$. Then $\lambda = a\nu(W^2) + bp\lambda \in p\Gamma$, which is false. So $\nu(W^2) \notin p\Gamma$. The field $L$ is henselian with the value group $\Gamma$ and the residue field $k$, and it contains $K_0$. By Lemma 9.28.1, part 3, each element of a defect class of $L$ has a value in $p\Gamma$. So $[F(W)]_L$ is not a defect class. $\square$

**Example 9.52.11 (E2).** Assume the standing data (E-a), (E-b) and (E-c). Put
$$F = X^{2p} + uX^p, \qquad G = F - \wp(X^2) = X^2 + uX^p.$$

1. The numbers of $F$ are $y = 0$, $\vartheta = 2W + \tau$, $\delta = \lambda$ (not attained), $\chi = 2p\lambda$, $\xi = \nu(W) + \lambda > \chi$ and $\rho = \chi$. The condition $(A_L)$ fails for $F$. So $F$ is on the boundary $\rho = \chi$, with $(A_L)$ failing.
2. The numbers of $G$ are $y_G = 2W$, $\vartheta_G = \tau$, $\delta_G = \delta_u$, $\chi_G = p(\delta_u + \lambda)$, $\xi_G = \nu(W) + \lambda$ and $\rho_G = 2\lambda$. The polynomial $G$ satisfies the hypotheses of Theorem 9.36.9, with $\rho_G > \chi_G$.
3. $D_B(F(W)) = p(\delta_u + \lambda)$, and this is larger than $\chi = 2p\lambda$. It is not attained, and $[F(W)]_L$ contains no t-coordinate of $L$ over $B$.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the remark of the report: the kind of the class $[F(W)]_L$ is not determined, and E2 is an example at the level of a frame. We also note that $\xi > \chi$ is strict.

This statement is not in Lean.

*Proof.* (1) By (Luc) and Lemma 9.38.1, part 3, $F^{[p]} = 2X^p + u$, $F^{[2p]} = 1$, and the other derivatives of positive order vanish. So $y = 0$ and $U = 2W^p + u = (2W + \tau)^p$, and $\vartheta = 2W + \tau$. Let $b \in B$. Then $\nu(2(W - b/2)) = \nu(W - b/2) < \lambda < \nu(\tau)$, by (E-a). So $\nu(\vartheta - b) = \nu(W - b/2) < \lambda$, and the supremum over $b$ is $\operatorname{dist}(W, B) = \lambda$. So $\delta = \lambda$, not attained, and $\chi = 2p\lambda$. With $b = 0$ the same computation gives $\nu(\vartheta) = \nu(W)$, so $\xi = \nu(W) + \lambda$. The only index $i \ge 2$ with $i \ne p$ and $F^{[i]} \ne 0$ is $2p$, so $\rho = w_{2p}(F) = 2p\lambda = \chi$. By (E-c) and $\delta_u > \lambda$, $\nu(W) \ge p\delta_u + (p - 1)\lambda > (2p - 1)\lambda$, so $\xi > 2p\lambda = \chi$. The element $c = 2W$ lies in $L$, and $\nu(\vartheta - c) = \nu(\tau) > \lambda = \delta$. So $(A_L)$ fails.

(2) Since $p \ge 3$, $G^{[1]} = 2X$, $G^{[2]} = 1$, $G^{[p]} = u$, and the other derivatives of positive order vanish. So $y_G = 2W$, $U_G = u$ and $\vartheta_G = \tau$, with $\delta_G = \delta_u$ finite and not attained, and $\chi_G = p(\delta_u + \lambda)$. Since $\nu(W) < \lambda < \nu(\tau)$, $\xi_G = \nu(\tau + 2W) + \lambda = \nu(W) + \lambda$. The only index $i \ge 2$ with $i \ne p$ and $G^{[i]} \ne 0$ is $2$, so $\rho_G = w_2(G) = 2\lambda$. By (E-b), $p\delta_u < (2 - p)\lambda$, so $\chi_G < 2\lambda = \rho_G$, and $\chi_G < 0$. By (E-c), $\xi_G \ge \chi_G$. By Corollary 9.38.15, part 1, $\rho_G > \chi_G$ gives $(A_L)$ for $\vartheta_G$. So all hypotheses of Theorem 9.36.9 hold for $G$.

(3) $G(W) = F(W) - \wp(W^2)$, so $G(W) \in [F(W)]_L$. By Theorem 9.36.9, $D_B(F(W)) = \chi_G$, it is not attained, and the class contains no t-coordinate of $L$ over $B$. Finally $\chi_G - \chi = p(\delta_u - \lambda) > 0$. $\square$

The frame supremum of E2 is larger than $\chi$, as Proposition 9.40.18, part 2, allows. In both examples one peeling by $\wp(X^2)$ takes the representative off the boundary to a polynomial whose class is decided: $X^2$ with $M = \{1\}$ in E1, and $G$ under Theorem 9.36.9 in E2.

**Remark 9.52.12 (the numbers do not decide the boundary).** Assume the standing data (E-a), (E-b) and (E-c). By the proof of Example 9.52.11, part 1, $\nu(W) > (2p - 1)\lambda$, so Example 9.36.10 applies to $X^{2p}$ in the same frame.

1. The polynomials $X^{2p}$ and $X^{2p} + uX^p$ have the same numbers $\delta = \lambda$, $\chi = \rho = 2p\lambda$ and $\xi = \nu(W) + \lambda$, and $(A_L)$ fails for both. The class of $X^{2p}$ contains the t-coordinate $W^2$, and its frame supremum $\xi$ is attained (Example 9.36.10). The class of $X^{2p} + uX^p$ has the frame supremum $p(\delta_u + \lambda)$, not attained, and no t-coordinate (Example 9.52.11). So no rule in terms of $\delta$, $\chi$, $\xi$, $\rho$ and $(A_L)$ alone decides the boundary at the level of a frame.
2. E1 at the edge has $D = \chi$, $(A_L)$ fails, and its class contains a t-coordinate, as Lemma 9.40.5 allows. So $(A_L)$ cannot be proved on the boundary from $D = \chi$ and Lemma 9.40.5 by an argument that does not use the defect property. For $\lambda \in \Gamma \setminus p\Gamma$ the class of E1 at the edge is not a defect class (Example 9.52.10, part 3).
3. The kind of the class is not determined in E2, nor in E1 at the edge outside the case $\lambda \in \Gamma \setminus p\Gamma$. Both are examples at the level of a frame. They say nothing on a balanced step with a boundary representative and $(A_L)$ failing (Question 9.52.22).

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repairs of the report: part 2 says "by an argument that does not use the defect property", part 1 says "at the level of a frame", and part 3 states what is not determined.

This statement is not in Lean.

**Proposition 9.52.13 (the boundary examples exist).** Work in the Hahn field $H = k((x^\Gamma))$ of Setting H, with $p \ge 3$ and $\Gamma$ dense in $\mathbb{R}$. Let $k_0$ be the algebraic closure of $\mathbb{F}_p$ in $k$, and let $H_0 = k_0((x^\Gamma))$, as in Lemma 9.28.22.

1. Let $\eta_1 < \eta_2 < \dots$ be elements of $\Gamma$ with a finite limit $\ell$. Put $\tau = \sum_ix^{\eta_i} \in H$, $u = \tau^p$ and $t_1 = u$, so that $N_1 = h(k(x, u))$. Then $u$ is transcendental over $K_0$, $\nu(\tau) = \eta_1$, and $\delta_u = \operatorname{dist}(\tau, N_1) = \ell$ is not attained.
2. Let $\lambda$ be a real number with $\lambda < \min(0, \eta_1, -p\ell/(p - 2))$, and let $\gamma \in \Gamma$ with $p\ell + (p - 1)\lambda \le \gamma < \lambda$. There is $t_2 \in H_0$ such that, with $L = h(k(x, t_1, t_2))$, the triple $(N_1, L, t_2)$ is a frame with $\operatorname{dist}(t_2, N_1) = \lambda$ and $\nu(t_2) = \gamma$. With $W = t_2$, this frame and $u$ satisfy (E-a), (E-b) and (E-c).
3. Let $\lambda \in \Gamma$ with $\lambda < 0$. There is a frame $(N_1, L, W)$ with $\operatorname{dist}(W, N_1) = \lambda$ and $\nu(W) = (2p - 1)\lambda$. If $\lambda \notin p\Gamma$, the class of $W^{2p}$ in this frame is not a defect class.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repairs of the report: the statement assumes that $\Gamma$ is dense, and the element $\tau$ is explicit. The notes claimed without proof that $\tau$ can be taken with coefficients in $k_0$ for an uncountable field $k$. The explicit $\tau$ closes this gap.

This statement is not in Lean.

*Proof.* (1) The coefficients of $\tau$ are $0$ and $1$, so $\tau \in H_0 = k_0((x^\Gamma))$ and $u \in H_0$. The support of $\tau$ is $\{\eta_i\}$, so $\nu(\tau) = \eta_1$ and $\operatorname{acc}(\tau) = \ell < \infty$ (Definition 3.54.9). By Lemma 3.54.10, part 1, $\tau \notin \hat K_0$. By Lemma 3.60.7, part 4, condition (C) holds for $(\tau, h(K_0))$ with the distance $\operatorname{acc}(\tau) = \ell$. By Lemma 3.60.7, part 1, $\tau$ is transcendental over $h(K_0)$, so $u = \tau^p$ is transcendental over $K_0$. Lemma 3.60.8 with $N' = h(K_0)$ gives $\nu(\tau - c) < \ell$ for each $c \in h(h(K_0)(u)) = N_1$. Since $h(K_0) \subseteq N_1$, $\operatorname{dist}(\tau, N_1) \ge \operatorname{dist}(\tau, h(K_0)) = \ell$. So $\delta_u = \ell$, and it is not attained.

(2) Since $\Gamma$ is dense and $\gamma < \lambda$, there are $\zeta_1 = \gamma < \zeta_2 < \dots$ in $\Gamma$ with the limit $\lambda$. Lemma 9.28.22, part 2, applies to $t_1 = u \in H_0$. It gives $t_2 = t_\kappa \in H_0$ with the properties (E): $t_2$ is a t-element over $N_1$, $\operatorname{dist}(t_2, N_1) = \lambda$ and $\nu(t_2) = \zeta_1 = \gamma$. The field $H$ is henselian, so $L$ lies in $H$. It contains $K_0$, so it has the value group $\Gamma$ and the residue field $k$, and it is immediate over $N_1$. The field $N_1$ is henselian and contains $h(K_0)$. So $(N_1, L, t_2)$ is a frame. (E-a) is $\eta_1 > \lambda$. Since $p - 2 > 0$, the bound $\lambda < -p\ell/(p - 2)$ is equivalent to $p\ell < (2 - p)\lambda$, which is (E-b). (E-c) is the choice of $\gamma$. The interval for $\gamma$ is not empty by (E-b), and it contains elements of $\Gamma$ because $\Gamma$ is dense.

(3) Take $N_1$ as in part 1. Then $(2p - 1)\lambda \in \Gamma$ and $(2p - 1)\lambda < \lambda$. Apply Lemma 9.28.22, part 2, with $\zeta_1 = (2p - 1)\lambda$ and $\zeta_i \in \Gamma$ increasing to $\lambda$. As in part 2 this gives the frame. The last claim is Example 9.52.10, part 3. $\square$

**Example 9.52.14 (an explicit instance).** Let $p = 3$, $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so that $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, as in Theorem 9.28.23. Take $\eta_1 = 0 < \eta_2 < \dots$ in $\Gamma$ with the limit $1/2$, and $\tau$ and $u = \tau^3$ as in Proposition 9.52.13, part 1. So $\nu(\tau) = 0$ and $\delta_u = 1/2$. Take $\lambda = -2$ and $\gamma = 2 - 3\sqrt2$.

1. The bound of Proposition 9.52.13, part 2, is $\min(0, 0, -3/2) = -3/2 > -2$, and $\gamma \approx -2.243$ lies in $[-5/2, -2)$. So (E-a), (E-b) and (E-c) hold.
2. For $F = X^{6} + uX^3$: $\delta = -2$, $\chi = \rho = -12$ and $\xi = -3\sqrt2$. For $G = X^2 + uX^3$: $\chi_G = 3(1/2 - 2) = -9/2$, $\xi_G = -3\sqrt2 \ge -9/2$ and $\rho_G = -4$. So $D_{N_1}(F(W)) = -9/2$, it is not attained, and the class contains no t-coordinate of $L$ over $N_1$.
3. E1 at the edge in the same base: take $\nu(W) = -10$. Then $\xi = \chi = -12$, and $W^2$ attains the frame supremum. Since $-2 \in \Gamma \setminus 3\Gamma$, the class of $W^6$ is not a defect class.

Status: a computation of this project from the research notes peel, checked by the referee report on them. The report gave this instance.

This statement is not in Lean.

### Part E. Translates of $t_2$ and the comparison lemma

The gap lemma of Theorem 9.40.3 needs an independent pair. Theorem 9.45.14 proves a gap lemma without the condition (H), at the loss $\Delta$. Corollary 9.42.25 shows that a translate $(t_1, t_2 - c)$ with $c \in N_1$ is independent if and only if $\operatorname{dist}(t_2 - c, h(K_0)) = \lambda_2$. We measure how far a translate is from independence, and we compare this number with the loss.

The setting of this part is the following. Assume (Imm), assume that $t_1$ is a t-element over $h(K_0)$ with the finite distance $\lambda_1^0 = \operatorname{dist}(t_1, h(K_0))$, and assume that $t_2$ is a t-element over $N_1$ with the finite distance $\lambda_2 = \operatorname{dist}(t_2, N_1)$. Under the hypotheses of Remark 9.42.21 these hold by Lemma 9.42.22. By (Imm), $N_1$ is immediate over $h(K_0)$ and $N_1 = h(K_0)(t_1)^h$, so $(h(K_0), N_1, t_1)$ is a frame. Also $(N_1, N_2, t_2)$ is a frame.

For $c \in N_1$ we put $s = t_2 - c$, $E_s = h(k(x, s))$ and $d(c) = \operatorname{dist}(s, h(K_0))$, and
$$\varepsilon(c) = \lambda_2 - d(c), \qquad \Delta(c) = \operatorname{dist}(t_1, E_s) - \lambda_1^0.$$

By Lemma 9.26.7, part 2, $s$ is a t-element over $N_1$ with $\operatorname{dist}(s, N_1) = \lambda_2$. Since $t_2 = s + c$, $N_2 = h(k(x, t_1, s))$, and $(N_1, N_2, s)$ is a frame. Since $h(K_0) \subseteq N_1$, $d(c) \le \lambda_2$, so $\varepsilon(c) \ge 0$. Since $h(K_0) \subseteq E_s$, $\Delta(c) \ge 0$, with $\Delta(c) = \infty$ allowed. We call $\varepsilon(c)$ the *defect of independence* of the translate.

The condition (Tc) says that $s$ is a t-element over $h(K_0)$. Then $(h(K_0), E_s, s)$ is a frame, by (Imm). For $P \in h(K_0)[X]$ we read the values $\beta_i(P) = \nu(P^{[i]}(s))$, the weights $\beta_i(P) + i\,d(c)$ and the set $M(P)$ in this frame. Put
$$m(c) = \sup\{\min M(P) : P \in h(K_0)[X] \text{ nonconstant}, \ \nu(t_1 - P(s)) > \lambda_1^0\},$$

with $\sup\emptyset = 0$. We read $m(c)\varepsilon(c)$ as $\infty$ when $m(c) = \infty$ and $\varepsilon(c) > 0$. Part 3 of the next lemma shows that $m(c) = 0$ when $\varepsilon(c) = 0$.

The condition (Tc) holds when $\varepsilon(c) = 0$. Then $d(c) = \lambda_2$ is finite. Let $\alpha \in \tilde\Omega$ be algebraic over $h(K_0)$. Then $\alpha$ is algebraic over $N_1$, and the algebraic point test for $s$ over $N_1$ gives $\nu(s - \alpha) < \lambda_2 = d(c)$. So $s$ passes the algebraic point test over $h(K_0)$, and it is a t-element over $h(K_0)$ (Definition 9.26.2 and Lemma 9.6.1). This is the situation of Corollary 9.42.25.

**Lemma 9.52.15 (the comparison lemma).** Assume the setting of this part, let $c \in N_1$, and assume (Tc).

1. Let $P \in h(K_0)[X]$ with $\nu(t_1 - P(s)) > \lambda_1^0$. Then $P$ is not constant, and
$$\nu(t_1 - P(s)) < \lambda_1^0 + \min M(P) \cdot \varepsilon(c).$$
2. $\Delta(c) \le m(c)\varepsilon(c)$.
3. If $\varepsilon(c) = 0$, then $\Delta(c) = 0$ and $t_1 \notin E_s$.
4. Assume moreover that $(E_s, N_2, t_1)$ is a frame. Read the weights of $P \in h(K_0)[X]$ at $t_1$ in the frame $(h(K_0), N_1, t_1)$, and put
$$m'(c) = \sup\{\min M(P) : P \in h(K_0)[X] \text{ nonconstant}, \ \nu(s - P(t_1)) > d(c)\},$$

   with $\sup\emptyset = 0$. Then $\varepsilon(c) \le m'(c)\Delta(c)$. So $\Delta(c) = 0$ if and only if $\varepsilon(c) = 0$.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repairs of the report: the inequality in part 1 is strict, the conventions on $\sup\emptyset$ and on (Tc) are stated, and the symmetric form in part 4 assumes the frames $(h(K_0), N_1, t_1)$ and $(E_s, N_2, t_1)$, with no bound on $m$ or $m'$.

This statement is not in Lean.

*Proof.* (1) Since $\operatorname{dist}(t_1, h(K_0)) = \lambda_1^0 < \nu(t_1 - P(s))$, (D-close) gives $\operatorname{dist}(P(s), h(K_0)) = \lambda_1^0 < \infty$. So $P(s) \notin h(K_0)$, and $P$ is not constant. Let $j = \min M(P)$. By (Tc) and Proposition 9.26.6 over $h(K_0)$, $\lambda_1^0 = \mu_P = \beta_j(P) + j\,d(c)$. The values $\beta_i(P)$ do not depend on the base. The element $s$ is a t-element over $N_1$ with the distance $\lambda_2 = d(c) + \varepsilon(c)$. So Proposition 9.26.6 over $N_1$ gives
$$\operatorname{dist}(P(s), N_1) = \min_i(\beta_i(P) + i\lambda_2) \le \beta_j(P) + j\lambda_2 = \lambda_1^0 + j\varepsilon(c).$$

By the same proposition, $P(s)$ is a t-element over $N_1$, so its distance to $N_1$ is not attained. Since $t_1 \in N_1$, $\nu(P(s) - t_1) < \operatorname{dist}(P(s), N_1) \le \lambda_1^0 + j\varepsilon(c)$.

(2) If $\operatorname{dist}(t_1, E_s) = \lambda_1^0$, then $\Delta(c) = 0$. Otherwise there is $e \in E_s$ with $\nu(t_1 - e) > \lambda_1^0$. First let $e \ne t_1$, and put $\Lambda = \nu(t_1 - e)$. Lemma 9.26.10, part 1, in the frame $(h(K_0), E_s, s)$, gives $P \in h(K_0)[X]$ with $\nu(e - P(s)) > \Lambda$. Then $\nu(t_1 - P(s)) = \Lambda > \lambda_1^0$, and part 1 gives $\Lambda < \lambda_1^0 + \min M(P)\varepsilon(c) \le \lambda_1^0 + m(c)\varepsilon(c)$. Next let $t_1 \in E_s$. For each real $\Lambda > \lambda_1^0$ the same lemma gives $P$ with $\nu(t_1 - P(s)) > \Lambda$, and part 1 gives $\Lambda < \lambda_1^0 + m(c)\varepsilon(c)$. So $m(c)\varepsilon(c) = \infty$. In both cases, the supremum over $e$ gives $\operatorname{dist}(t_1, E_s) \le \lambda_1^0 + m(c)\varepsilon(c)$.

(3) Let $\varepsilon(c) = 0$. If some $P$ had $\nu(t_1 - P(s)) > \lambda_1^0$, part 1 would give $\nu(t_1 - P(s)) < \lambda_1^0$. So no such $P$ exists, and $m(c) = 0$. The proof of part 2 then shows that no $e \in E_s$ has $\nu(t_1 - e) > \lambda_1^0$. So $\Delta(c) = 0$ and $t_1 \notin E_s$.

(4) Exchange the roles. The frame $(h(K_0), N_1, t_1)$ takes the place of $(h(K_0), E_s, s)$, and the frame $(E_s, N_2, t_1)$ takes the place of $(N_1, N_2, s)$. So $t_1$ is a t-element over $E_s$ with the distance $\lambda_1^0 + \Delta(c)$, and $\Delta(c) < \infty$. The element $s$ lies in $E_s$, and $d(c)$ is finite by (Tc). The proof of part 1 gives, for $P \in h(K_0)[X]$ with $\nu(s - P(t_1)) > d(c)$, the bound $\nu(s - P(t_1)) < d(c) + \min M(P)\Delta(c)$. The proof of part 2, with Lemma 9.26.10, part 1, in the frame $(h(K_0), N_1, t_1)$, gives $\lambda_2 = \operatorname{dist}(s, N_1) \le d(c) + m'(c)\Delta(c)$. This is $\varepsilon(c) \le m'(c)\Delta(c)$. If $\Delta(c) = 0$, the proof of part 3 gives $\varepsilon(c) = 0$. With part 3 this proves the equivalence. $\square$

**Proposition 9.52.16 (the gap lemma for a translate).** Assume the setting of this part, let $c \in N_1$ and $s = t_2 - c$, and let $\wp(\theta) = g$ be a defect step over $N_2$ with the class supremum $s_g$.

1. Assume that $(E_s, N_2, t_1)$ is a frame. If $D_{N_1}(g) > s_g + \Delta(c)$, then $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_s$, and $s$ is a partner.
2. If $D_{E_s}(g) > s_g + \varepsilon(c)$, then $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $N_1$, and $t_1$ is a partner.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repairs of the report: both parts are cases of Theorem 9.45.14, part 2, part 2 does not need (Tc), and the partner comes from Lemma 9.43.1.

This statement is not in Lean.

*Proof.* The proof of Theorem 9.45.14, part 2, uses only (Imm), the equality $N_2 = h(k(x, z, w))$ and the frame $(E_w, N_2, z)$. It does not use the frame $(B_2, N_2, t_1)$ of the statement of that theorem. It ends with Lemma 9.43.1 in the frame $(E_w, N_2, z)$.

(1) Take $(z, w) = (t_1, s)$. Then $N_2 = h(k(x, t_1, s))$, $E_w = E_s$, and $(E_s, N_2, t_1)$ is a frame by hypothesis. Here $d_z = \lambda_1^0$, $\Delta_z = \operatorname{dist}(t_1, E_s) - \lambda_1^0 = \Delta(c)$ and $E_z = N_1$.

(2) Take $(z, w) = (s, t_1)$. Then $E_w = N_1$, and $(N_1, N_2, s)$ is a frame. Here $d_z = d(c)$, $\Delta_z = \operatorname{dist}(s, N_1) - d(c) = \varepsilon(c)$ and $E_z = E_s$. The hypotheses of Theorem 9.45.14, part 2, are (Imm), the equality $N_2 = h(k(x, z, w))$ and the frame $(E_w, N_2, z)$. They do not include (Tc), so (Tc) is not needed. $\square$

Under the hypotheses of Remark 9.42.21, $\varepsilon(c) = 0$ means that the translate $(t_1, s)$ is independent over $h(K_0)$ (Corollary 9.42.25). Then $\Delta(c) = 0$ by Lemma 9.52.15, part 3, and part 1 has no loss. For a dependent pair, the gap lemmas of Theorem 9.45.14 are known only with a shifted threshold.

**Proposition 9.52.17 (translates with a small defect of independence).** Assume the setting of this part.

1. Let $c_n \in N_1$ with $\nu(t_2 - c_n) \to \lambda_2$. Then $\varepsilon(c_n) \to 0$. In particular $\inf_{c \in N_1}\varepsilon(c) = 0$.
2. Let $(c_n)$ be as in part 1, and put $s_n = t_2 - c_n$. Assume that for all large $n$ the condition (Tc) holds for $c_n$ and $(E_{s_n}, N_2, t_1)$ is a frame, and that $\sup_nm(c_n) < \infty$. Then $\Delta(c_n) \to 0$. So, for each defect step over $N_2$ with $D_{N_1}(g) > s_g$, the element $t_2 - c_n$ is a partner for all large $n$.

Status: a result of this project from the research notes peel, checked by the referee report on them. Part 2 is a conditional statement. Its hypotheses are open (Question 9.52.24).

This statement is not in Lean.

*Proof.* (1) Such $c_n$ exist, since $\lambda_2 = \operatorname{dist}(t_2, N_1)$. Since $0 \in h(K_0)$, $d(c_n) \ge \nu(t_2 - c_n)$. So $0 \le \varepsilon(c_n) \le \lambda_2 - \nu(t_2 - c_n)$, and this tends to $0$.

(2) Let $\bar m = \sup_nm(c_n)$. By Lemma 9.52.15, part 2, $\Delta(c_n) \le \bar m\varepsilon(c_n)$, and this tends to $0$. If $D_{N_1}(g) > s_g$, then $D_{N_1}(g) > s_g + \Delta(c_n)$ for all large $n$, and Proposition 9.52.16, part 1, gives the partner $t_2 - c_n$. $\square$

**Example 9.52.18 (the loss in Example 9.45.16 is at least $p + 1/2$).** Take the data of Theorem 9.28.23, put $t'_2 = t_1 + t_2$ and $B'_2 = h(k(x, t'_2))$, and assume (Imm), as Example 9.45.16 does. Use the setting of this part with $t'_2$ in the place of $t_2$, and write $\varepsilon'$ and $\Delta'$.

1. The setting holds, with $\lambda_1^0 = -p$ and $\operatorname{dist}(t'_2, N_1) = 1/2$.
2. For $c = 0$, (Tc) holds, $\varepsilon'(0) = p + 1/2$ and $\Delta'(0) = \operatorname{dist}(t_1, B'_2) + p \ge p + 1/2$. So the loss $\Delta_{t_1}$ of Example 9.45.16 is at least $p + 1/2$.
3. Assume that $(B'_2, N_2, t_1)$ is a frame. Let $\wp(\theta) = g$ be a defect step over $N_2$ with $s_g > -p - 1/2$. Then the hypothesis $D_{N_1}(g) > s_g + \Delta_{t_1}$ of Theorem 9.45.14, part 2, for $(z, w) = (t_1, t'_2)$ holds only when $D_{N_1}(g) = \infty$, that is, when the class meets $N_1$. Example 9.45.16 states this for $s_g > -p$.
4. Let $a_r \in K_0$ be the partial sums of $t_2$ in Lemma 9.28.22. The polynomial $P = X - a_r$ has $M(P) = \{1\}$, and $\nu(t_1 - P(t'_2)) = \nu(t_2 - a_r)$ tends to $1/2 = \lambda_1^0 + \varepsilon'(0)$. So the bound of Lemma 9.52.15, part 1, is sharp for $M(P) = \{1\}$.
5. Let $a \in h(K_0)$ and $c = t_1 + a$. Then $t'_2 - c = t_2 - a$, $E_{t_2 - a} = B_2$, and $\varepsilon'(c) = \Delta'(c) = 0$. For $c = t_1$ and $g = t_1 + \kappa_0t_2^p$, Proposition 9.52.16, part 1, gives the partner $t_2$. This is Theorem 9.28.23, part 4, as in Remark 9.40.4, part 1.

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repair of the report: the notes claimed a gain even when $D_{N_1}(g) = 0$, and the report showed that the gain is the range $s_g > -p - 1/2$. The frame $(B'_2, N_2, t_1)$ is assumed, as in Example 9.45.16. We have not checked it.

This statement is not in Lean.

*Proof.* (1) By Example 9.28.40, $t_1$ is a t-element over $h(K_0)$ with the distance $\lambda_1 = -p$, and $t'_2$ is a t-element over $N_1$ with the distance $1/2$.

(2) By Example 9.28.40, $d'(0) = \operatorname{dist}(t'_2, h(K_0)) = -p$. So $\varepsilon'(0) = 1/2 + p$. For (Tc), let $\alpha$ be algebraic over $h(K_0)$. The algebraic point test for $t_1$ over $h(K_0)$ gives $\nu(t_1 - \alpha) < -p < 0 = \nu(t_2)$. So $\nu(t'_2 - \alpha) = \nu(t_1 - \alpha) < -p = d'(0)$, and $t'_2$ passes the test. By the properties (E) of Lemma 9.28.22, the partial sums $a_r \in K_0$ satisfy $\nu(t_2 - a_r) = \zeta_{r + 1}$, which tends to $1/2$. The element $t'_2 - a_r$ lies in $B'_2$, and $t_1 - (t'_2 - a_r) = a_r - t_2$. So $\operatorname{dist}(t_1, B'_2) \ge 1/2$, and $\Delta'(0) \ge p + 1/2$. This $\Delta'(0)$ is the loss $\Delta_{t_1}$ of Example 9.45.16.

(3) By Example 9.45.16, $(N_1, N_2, t_2)$ is a frame. By Proposition 9.32.3, part 2, a finite $D_{N_1}(g)$ is at most $0$. Since $s_g + \Delta_{t_1} > -p - 1/2 + p + 1/2 = 0$, the hypothesis forces $D_{N_1}(g) > 0$. So $D_{N_1}(g) = \infty$, and the class meets $N_1$ by the same part 2. The same argument works for $s_g = -p - 1/2$.

(4) $P(t'_2) = t'_2 - a_r$, so $t_1 - P(t'_2) = a_r - t_2$, with the value $\zeta_{r + 1} > -p$. The bound of Lemma 9.52.15, part 1, with $\min M(P) = 1$ is $-p + p + 1/2 = 1/2$.

(5) Since $a \in h(K_0) \subseteq B_2$, the fields $h(k(x, t_2 - a))$ and $B_2$ contain each other. The partial sums give $\operatorname{dist}(t_2 - a, h(K_0)) \ge 1/2$, and this distance is at most $\operatorname{dist}(t_2, N_1) = 1/2$. So $\varepsilon'(c) = 0$, and $\Delta'(c) = 0$ by Lemma 9.52.15, part 3. Let $c = t_1$. The pair $(t_1, t_2)$ is independent over $h(K_0)$ (Theorem 9.28.41, part 1), so $(B_2, N_2, t_1)$ is the standard frame $\mathcal{F}_1$. By Remark 9.40.4, part 1, $s_g = -p < \nu(\kappa_0) \le D_{N_1}(g)$. So Proposition 9.52.16, part 1, gives the partner $t'_2 - t_1 = t_2$. $\square$

So in one field the loss is at least $p + 1/2$ for one generating pair and $0$ for a translate. The choice of the translate matters, and Question 9.52.24 asks how to make it in general.

### Part F. Attainment in the balanced case

We now collect what attainment decides in (Bal). This gives the organizing question of the section.

**Proposition 9.52.19 (what attainment decides in the balanced case).** Let $(B, N_2, W)$ be a standard frame of a balanced step $\wp(\theta) = g$, so that $D = D_B(g) = s_g$, and let $z$ be the partner with $B_z = B$.

1. If $D$ is not attained, then (Alt3) fails with the partner $z$.
2. Let $D$ be attained. Then a finite sequence of monomial peelings takes each polynomial representative to a polynomial maximizer. Let $F'$ be a polynomial maximizer. Then:
   - if $F'$ is in (T), then (Alt3) holds with the partner $z$;
   - if $F'$ is in (A4) with $\chi' = s_g$, then (Alt3) fails with the partner $z$;
   - if $F'$ is in (Dom) at an index $p^s$ with $s \ge 2$ and $s_g < 0$, then: for $\lambda \in \Gamma$, (Alt3) holds with the partner $z$ if and only if $s_g \in p\Gamma$; for $\lambda \notin \Gamma$, it holds if and only if (P) holds, and then $(p^s - 1)\lambda \in \Gamma$ and $s_g - p^s\lambda \in p\Gamma$ (Theorem 9.68.1);
   - if $F'$ is in (Dom) and $s_g = 0$, then (Alt3) holds with the partner $z$ if and only if $\lambda \in \Gamma$.

So attainment decides the partner $z$ in every cell (Corollary 9.68.4).

Status: a result of this project from the research notes peel, checked by the referee report on them. We use the repairs of the report: the cell of (Dom) with $s_g = 0$ and $\lambda \notin \Gamma$ is decided, negatively, by Proposition 9.42.1; the cell with $s_g < 0$, $\lambda \notin \Gamma$ and (P) failing was left open here, and Corollary 9.68.3 decides it negatively; and the partner question is called reduced to attainment, not equivalent to it.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.42.17, part 2. (2) Proposition 9.52.2 gives the finite peeling. Proposition 9.42.17, part 3, puts $F'$ in one of the three cells, and it says whether the class contains a t-coordinate of $N_2$ over $B$ in (T) and in (A4). Lemma 9.32.2, part 4, turns this into the partner $z$. The class is a defect class, so $s_g \le 0$ (Lemma 9.28.1, part 3). For (Dom) with $s_g < 0$ use Proposition 9.42.19 and Theorem 9.68.1. For (Dom) with $s_g = 0$, the maximizer attains $D = 0$, and Corollary 9.52.7 decides the partner. $\square$

The proposition is stated for the standard frames. For a candidate frame $(E_z, N_2, W)$ of Section 9.43 the equality $D_{E_z}(g) = s_g$ is not automatic. Under it as an assumption, the proofs of Propositions 9.42.17 and 9.42.19 work at the level of the frame, and Lemma 9.43.1 turns a t-coordinate over $E_z$ into the partner $z$. So the partner question in (Bal) is reduced to the next question, part 1. Part 2 of the next question is answered by Corollary 9.68.3.

**Question 9.52.20 (attainment in the balanced case).** Let $\wp(\theta) = g$ be a balanced defect step, and let $(B, N_2, W)$ be a standard frame of it.

1. Is the frame supremum $D_B(g) = s_g$ attained?
2. Let $s_g < 0$ and $\lambda \notin \Gamma$, let a polynomial maximizer be in (Dom) at an index $p^s$ with $s \ge 2$, and let the tie hypothesis (P) fail. Does $[g]_{N_2}$ contain a t-coordinate of $N_2$ over $B$?

Status: a question of this project from the research notes peel, checked by the referee report on them. It is open. We use the repair of the report: part 2 is listed beside part 1. Part 2 is answered, negatively: in this cell the class contains no t-coordinate of $N_2$ over $B$ (Corollary 9.68.3). Part 1 stays open. Section 9.68 answers it for classes that meet $V_1$ and $V_2$ (Theorem 9.68.13).

This statement is not in Lean.

By Proposition 9.52.19 the answers decide the partner $z$ with $B_z = B$. Part 1 contains the three questions of the introduction. The end of a peeling in (Bal) is attainment (Proposition 9.52.2). On the boundary $\rho = \chi$, attainment decides the partner (Question 9.52.22, part (b)). In the last region of the table (III), attainment at $s_g = 0$ is the whole question (Question 9.52.23).

**Question 9.52.21 (the greedy peeling).** Let $(B, L, W)$ be a frame, let $g \in L$ with $D = D_B(g) < \infty$ attained, and let $F$ be a polynomial representative with $\mu_F < D$. The greedy rule peels at the top index $J(F)$ with a coefficient $q$ chosen as in Proposition 9.26.23, whenever $\beta_{J(F)}(F) \in p\Gamma$. Does the greedy rule reach a polynomial maximizer after a finite number of steps?

Status: a question of this project from the research notes peel, checked by the referee report on them. It is open.

This statement is not in Lean.

Proposition 9.52.2 shows that some finite peeling reaches a maximizer. It does not show that the greedy rule finds one. The paragraph after Proposition 9.42.17 explains why the values alone do not force an end. Proposition 9.52.19 does not need an answer to this question.

**Question 9.52.22 (the boundary in a step).** Assume (Ind).

- (a) Is there a balanced defect step whose standard frame $(B, N_2, W)$ has a polynomial representative on the boundary $\rho = \chi$ of the region (b) of Theorem 9.36.13 with $(A_L)$ failing, with $s_g = \chi$ or with $s_g > \chi$?
- (b) In such a step, is $D_B(g) = s_g$ attained?

Status: a question of this project from the research notes peel, checked by the referee report on them. It is open.

This statement is not in Lean.

Part (a) is the question of Remark 9.42.20 and Proposition 9.43.18, part 3. Remark 9.52.12 shows that the numbers alone cannot answer it. By Proposition 9.52.19 and Corollary 9.68.4, part (b) decides the partner.

**Question 9.52.23 (the last region at the frame supremum zero).** Let $(B, L, W)$ be a frame with $\lambda \in \Gamma$, and let $g \in L$ have a polynomial representative in the last region of the table (III), with $D_B(g) = 0$. Is $D_B(g)$ attained?

Status: a question of this project from the research notes peel, checked by the referee report on them. It is open. We use the repair of the report on the evidence below. For classes that also meet $B + BW + BW^p$ the answer is yes (Corollary 9.68.10). For the other classes it stays open.

This statement is not in Lean.

By Corollary 9.52.5 this is the whole question of the sufficiency of $\lambda \in \Gamma$ in Remark 9.42.5. At the level of a step it is Question 9.52.20, part 1, at $s_g = 0$. Three facts bear on it. Attainment at $D = 0$ is known in (D-33) (Proposition 9.42.7, part 2). For classes that also meet $B + BW + BW^p$, $D = 0$ is attained, and the answer is yes (Corollary 9.68.10); in case (iii) of Theorem 9.35.4, $D = 0$ is attained by $a_0 + (cW)^p$ (Proposition 9.68.6, part 3), and Theorem 9.32.19, part 1, gives attainment only at a negative frame supremum. The only known mechanism for an unattained frame supremum, Theorem 9.36.9, needs $(A_L)$, and $(A_L)$ is impossible in the last region, because it forces $\xi < \chi/p = 0$. We know no frame with an unattained frame supremum $0$.

**Question 9.52.24 (translates).** Assume the setting of Part E.

- (a) Is there a sequence $c_n \in N_1$ with $\varepsilon(c_n) \to 0$, such that (Tc) holds for $c_n$, $(E_{t_2 - c_n}, N_2, t_1)$ is a frame, and $m(c_n)$ is bounded?
- (b) Is there $c \in N_1$ with $\varepsilon(c) = 0$? Under the hypotheses of Remark 9.42.21, such a $c$ gives an independent translate (Corollary 9.42.25).
- (c) Is there a field $N_2$ under the hypotheses of Remark 9.42.21 with no independent generating pair, and a defect step over $N_2$ with $s_g = D_{N_1}(g) = D_{E_{t_2 - c}}(g)$ for every $c \in N_1$?

Status: a question of this project from the research notes peel, checked by the referee report on them. It is open.

This statement is not in Lean.

A positive answer to (a) gives the partner $t_2 - c_n$ at every strict gap $D_{N_1}(g) > s_g$ (Proposition 9.52.17, part 2). A step as in (c) is outside every gap lemma of this section, and the analysis of (Bal) in Sections 9.40 to 9.43 needs an independent pair (Proposition 9.42.24). It is part of (L2) in Remark 9.42.26.

### What stays open

1. Whether the frame supremum $s_g$ of a balanced step is attained (Question 9.52.20). The cell of (Dom) with $s_g < 0$, $\lambda \notin \Gamma$ and (P) failing is decided negatively by Corollary 9.68.3.
2. Whether the greedy peeling reaches a maximizer (Question 9.52.21).
3. Whether a balanced step has a boundary representative with $(A_L)$ failing, and whether its frame supremum is attained (Question 9.52.22).
4. Whether the frame supremum $0$ in the last region of the table (III) with $\lambda \in \Gamma$ is attained (Question 9.52.23). It is open only for classes that do not meet $B + BW + BW^p$ (Corollary 9.68.10).
5. A bound on $m(c)$ along translates, an independent translate, and steps that are balanced for every translate (Question 9.52.24).
6. The kind of the class in E2, and in E1 at the edge outside the case $\lambda \in \Gamma \setminus p\Gamma$ (Remark 9.52.12, part 3).
7. Whether $(B'_2, N_2, t_1)$ is a frame in Example 9.52.18, that is, whether $t_1$ is a t-element over $B'_2$. Answered: it is a frame, and the loss is exactly $p + 1/2$ (Lemma 9.56.1).

### Exercises

1. Prove (Luc): for $r \ge 0$ and $0 < i < p^r$, the binomial coefficient $\binom{p^r}{i}$ is divisible by $p$. *Hint:* compare the coefficients in $(X + Y)^{p^r} = (X^p + Y^p)^{p^{r - 1}}$ and use induction on $r$.
2. Prove (D-close). Show also that, under its hypothesis, $\operatorname{dist}(a', B)$ is attained if and only if $\operatorname{dist}(a, B)$ is attained. *Hint:* show that $\nu(a' - b) = \nu(a - b)$ for each $b \in B$.
3. In the proof of Theorem 9.52.4 let $J = p$. Show that one step gives $M(F_{new}) = \{1\}$. *Hint:* $M(F) \subseteq \{1, p\}$, and $M(F_{new}) \subseteq (M(F) \setminus \{p\}) \cup \{1\}$ is not empty.
4. In Example 9.52.8 show that $F - \wp(cX^2) = aX$. Show that, if $D_B(F(W)) = 0$, one monomial peeling takes $F$ to a polynomial maximizer with $M = \{1\}$. *Hint:* $w_1(aX) = \nu(a) + \lambda$.
5. Let $H \in B[X]$. Show that $(H^p)^{[pj]} = (H^{[j]})^p$ for $j \ge 1$, and that $(H^p)^{[i]} = 0$ when $p \nmid i$. Show also that $(H^{[1]})^{[i]} = (i + 1)H^{[i + 1]}$. *Hint:* expand $H(X + Y)^p$, and compare the coefficients of $Y^{i + 1}$ in $H(X + Y)$ after a derivative in $Y$.
6. In Example 9.52.10 let $\lambda \in p\Gamma$. Show that $\nu(W^2) \in p\Gamma$, so that the proof of part 3 does not apply. *Hint:* $\nu(W^2) = 2(2p - 1)\lambda$.
7. Check the numbers of Example 9.52.14. Show that $2 - 3\sqrt2$ lies in $[-5/2, -2)$ and that $-3\sqrt2 > -9/2$. *Hint:* $1.41 < \sqrt2 < 1.42$.
8. In the setting of Part E, show directly that $\varepsilon(c) = 0$ implies (Tc). *Hint:* an element algebraic over $h(K_0)$ is algebraic over $N_1$.
9. In Example 9.52.18, part 5, show that $h(k(x, t_2 - a)) = B_2$ for $a \in h(K_0)$. *Hint:* each field contains the generator of the other.
10. Prove Proposition 9.52.17, part 1, without the sequence: for each real $\epsilon > 0$ find $c \in N_1$ with $\varepsilon(c) < \epsilon$. *Hint:* take $c \in N_1$ with $\nu(t_2 - c) > \lambda_2 - \epsilon$, and use $0 \in h(K_0)$.

### What this section does not prove

1. It does not prove that the frame supremum $s_g$ of a balanced step is attained, and it does not prove the contrary.
2. It does not prove that the greedy peeling ends. Proposition 9.52.2 is about some finite peeling, not about a rule.
3. It does not decide the boundary $\rho = \chi$ at the level of a step. Examples 9.52.10 and 9.52.11 live at the level of a frame, and the kind of the class is not determined, except at the edge with $\lambda \in \Gamma \setminus p\Gamma$, where the class is not a defect class.
4. It does not decide the last region of the table (III) at $D = 0$ with $\lambda \in \Gamma$. It gives no proof of attainment and no example with $D = 0$ not attained.
5. It does not decide the cell of (Dom) with $s_g < 0$, $\lambda \notin \Gamma$ and (P) failing. Section 9.68 decides it negatively (Corollary 9.68.3).
6. It gives no gap lemma without the condition (H) and without a loss. Proposition 9.52.17, part 2, is conditional.
7. It does not check that $(B'_2, N_2, t_1)$ is a frame in Example 9.52.18. Lemma 9.56.1 checks it.

### The next step

The proved part is this. A finite peeling reaches a maximizer exactly when the frame supremum is attained (Proposition 9.52.2). At the frame supremum $0$, a t-coordinate exists exactly when the supremum is attained and $\lambda \in \Gamma$ (Corollary 9.52.5). In a balanced step, attainment decides the partner $z$ with $B_z = B$, except in one cell of (Dom) (Proposition 9.52.19); Corollary 9.68.4 removes the exception. The numbers $\delta$, $\chi$, $\xi$, $\rho$ and $(A_L)$ do not decide the boundary $\rho = \chi$ in a frame (Remark 9.52.12). For translates, the loss is at most $m(c)\varepsilon(c)$ (Lemma 9.52.15).

So the next step is Question 9.52.20. The first test case is the last region of the table (III) with $\lambda \in \Gamma$ (Question 9.52.23). There Corollary 9.52.5 reduces everything to attainment, and the only known mechanism for an unattained frame supremum is not available. For dependent pairs the next step is a bound on $m(c)$ along translates (Question 9.52.24, part (a)).

### Status

- Definition 9.52.1, Propositions 9.52.2 and 9.52.3, Theorem 9.52.4, Corollary 9.52.5, Remark 9.52.6, Corollary 9.52.7, Example 9.52.8, Proposition 9.52.9, Examples 9.52.10 and 9.52.11, Remark 9.52.12, Proposition 9.52.13, Example 9.52.14, Lemma 9.52.15, Propositions 9.52.16 and 9.52.17, Example 9.52.18, Proposition 9.52.19 and Questions 9.52.20 to 9.52.24 come from the research notes peel. A referee report checked the notes. It found no result wrong. It found two sentences of one statement false as written, with a correct proof, and two gaps: one in the construction of the boundary examples, closed by an explicit element, and one in the evidence for Question 9.52.23, removed by a change of wording.
- The section uses every repair of the report, R1 to R16: the definition of monomial peeling in the statement and the reading of Proposition 9.52.2 (R1); the corrected statement of Proposition 9.52.3 with the counterexample (R2); the reasons in Remark 9.52.6 (R3); the cell of (Dom) at $s_g = 0$, the assumption for candidate frames and the word "reduced" in Proposition 9.52.19 (R4); the remark that E1 at the edge is not a defect class, and the restated consequences in Remark 9.52.12 (R5); the kind of the class in E2 (R6); the density of $\Gamma$, the explicit $\tau$ and the explicit instance (R7); the coset $\mathcal{C}(B)$ and the use of the given $W$ (R8); the citations and the hypothesis $H \in B[X]$ in Example 9.52.8 and Proposition 9.52.9 (R9); the evidence for Question 9.52.23 (R10); the conventions, the strict inequality and the hypotheses of the symmetric form in Lemma 9.52.15 (R11); the citations in Proposition 9.52.16, without (Tc) in its part 2 (R12); the range $s_g > -p - 1/2$ in Example 9.52.18 (R13); the wording "a second proof", "known only" and "reduced" (R14); the heuristic under Question 9.52.24 is left out (R15); and the paragraph on the bases of the test sections of the notes is left out, since the report did not check it (R16).
- Left out: the heuristic part of the notes on the boundary in a step; the heuristic paragraph under Question 9.52.24, part (a); the paragraph of the notes on special bases, which the report did not check against Section 9.41; the first item of the original evidence for Question 9.52.23, which the report found unproved; the list of the notes on which parts of the gap lemmas fail for a dependent pair, except the one sentence after Proposition 9.52.16; the two false sentences of Proposition 9.52.3; the word "equivalent" in the reduction to attainment; the phrase "frame-free proof"; and the claimed gain "even when $D_{N_1}(g) = 0$" of Example 9.52.18.
- No statement of this section is in Lean. No proof rests on a script.
- No outside expert has read this section.

### Notes and references

The section has three ideas. The first is that a peeling by any monomials is only a change of representative inside the class, so it reaches a maximizer exactly when the frame supremum is attained. The second is that at the frame supremum $0$ the top-index peeling never gets stuck when $\lambda \in \Gamma$: the term it adds has the weight $\mu/p = 0$, which does not spoil the maximizer, and the value it needs lies in $p\Gamma$ by itself. The third is a comparison of two losses for a translate of $t_2$: the loss of the gap lemma is at most a multiple of the defect of independence of the translate.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their limits, through Lemma 9.26.10 (Lemma 4.5.8 over a base) and Lemma 9.28.22, in Propositions 9.52.2, 9.52.3 and 9.52.13 and Lemma 9.52.15.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Definition 9.26.2, Lemma 9.6.1 and Proposition 9.26.6, in Lemma 9.52.15 and Example 9.52.18.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier classes over a henselian base and their kinds, through Lemma 9.28.1, in Example 9.52.10 and Proposition 9.52.19.
