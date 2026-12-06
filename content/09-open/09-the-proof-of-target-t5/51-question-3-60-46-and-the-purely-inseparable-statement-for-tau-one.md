---
title: "Question 3.60.46 and the purely inseparable statement for $\tau = 1$"
nodes: []
sources: [Kap42, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Question 3.60.46 and the purely inseparable statement for $\tau = 1$

Section 3.60 asks a question about the cell $\lambda_1 < \infty = \lambda_2$ (Question 3.60.46): does each finite immediate extension $F'$ of $N_2$ contain an element $V$ such that $F'$ lies in the closure of $k(x, V)$? Section 9.24 shows why the question matters for Target T5-HR. For $\tau(F) = 2$, the statements (TERM) and (SEP) give (HR-R) with no use of (PURE) (Proposition 9.24.34, part 3). For $\tau(F) = 1$ the same argument can lead to data with an infinite distance, so it needs the separable form of (HR-R) in the cell of Question 3.60.46, or (PURE) (Remark 9.24.35).

This section answers Question 3.60.46 with yes, and it removes (PURE) for $\tau = 1$. The tool is Section 9.10. Its results on the completion $\hat F$ hold with $\hat F$ replaced by the completion $\hat L$ of any field $L$ that is immediate over $K_0$, also when $\lambda_2 = \infty$ (Proposition 9.51.1). Assume that $\hat F = L_u$ for some $u \notin \operatorname{cl}(\emptyset)$. Then each finite immediate extension $L$ of $N_2$ has an element $V$ with $\hat L = L_V$, and $L$ is henselian rational with $x$ kept (Theorem 9.51.2). This holds when exactly one of the two distances is infinite, and for every datum of T5-R with condition (C). Question 3.60.46 is the first case (Corollary 9.51.3). With a remark on the invariant $\tau$ under a change of data (Lemma 9.51.4), we get: (TERM) and (SEP) on all data of T5-R give (HR-R) on all data of T5-R, for every $\tau$, so (PURE) is not needed (Theorem 9.51.5).

The second half of the section treats the flat field of a generalized Hahn datum. A valued isomorphism $\hat U \to \hat B$ that maps $t_2$ to $Y$ moves distances over $U$ to distances over $B$ (Lemma 9.51.7 and Corollary 9.51.8). For Example 9.34.7 this gives $\operatorname{dist}(Z, U) = \frac12$, below the threshold $1$ of Corollary 9.44.13. So the element $z$ has algebraic type over $U$, and neither of the two natural pairs is good (Theorem 9.51.9). The cell of $F^\flat$ stays open. For each member $z = b + x'$ with $b \in B^{ac}$ and $x' \in \hat K_0$, both fields are algebraic over $L_{t_1}$ and over $L_{t_2}$, $\tau = 1$, and M holds (Proposition 9.51.11). This gives M for the members of Theorem 9.44.6 and of Example 9.39.22 (Corollary 9.51.12). Last, the scope of the question (MS1) of Section 9.27 is exactly $\tau = 2$ (Proposition 9.51.13), and the emptiness of (O2) is equivalent to (MS1) at the level $p$ together with a statement (LV) on the Frobenius levels (Proposition 9.51.14). This last result is a reformulation, not progress on (O2).

The section does not prove (TERM), (SEP) or (PURE). It does not decide the cell of any flat field, and it does not prove that (O2) is empty. All results with $\tau = 1$ rest on Section 9.10, which has had no outside reading.

### Setting

In Parts A to C we use the data of Target T5 (Definition 9.1.1) with $m \ge 2$, and we allow $\lambda_1 = \infty$ or $\lambda_2 = \infty$. We put $E = K_0(t_1)$, $N_1 = h(E)$ and $N_2 = h(F)$. Let $\tilde\Omega$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$, and let $\mathbb{M} = \mathbb{M}_0$ be the completion of $\tilde\Omega$. It is a big field in the sense of Section 9.8. For $S \subseteq \mathbb{M}$ and $u \in \mathbb{M}$ we use $\operatorname{cl}(S)$, $L_u$ and $\tau(F)$ of Definition 9.8.1, and we write $L_\emptyset$ for the closure of $K_0$, which is $\hat K_0$. We write $\Lambda^{ac}(V) = \operatorname{dist}(V, K_0^{ac})$ as in Section 9.10. Henselizations of subfields of $\mathbb{M}$ are taken in $\mathbb{M}$. For a subfield of $\hat F$ this is the henselization in $\hat F$ (Theorem 4.2.11, part 1). We use the statements (TERM), (PURE), (HR-R) and (SEP) of Definition 9.24.17, condition (C) of Section 9.10, and the class (O) of Definition 9.10.15.

In Parts D to F we use the Setting of Section 9.37. So $(Y, z)$ is a generalized Hahn datum in $\mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$ (Definition 9.37.1), $B = K_0(Y)$, $L = h(B)$, $F^\sharp = K_0(Y, z)$, $t_1 = \varphi(Y)$, $t_2 = Y + z$, $F^\flat = K_0(t_1, t_2)$, $E = K_0(t_1)$ and $U = K_0(t_2)$. The field $\mathbb{M}_\Gamma$ is complete, algebraically closed and of rank one, so it is a big field for $F^\sharp$ and for $F^\flat$. We take $\operatorname{cl}$, $L_u$ and $\tau$ in $\mathbb{M}_\Gamma$. By Lemma 9.8.2, part 2, this choice changes neither the statements $y \in \operatorname{cl}(S)$ for $y$ in the completion nor $\tau$. For a subfield $A$ of $\mathbb{M}_\Gamma$ we write $\hat A$ for its closure in $\mathbb{M}_\Gamma$, and $A^{ac}$ for its algebraic closure in $\mathbb{M}_\Gamma$. So $\hat B$ is the completion of $L$, and $\hat K_0 = L_\emptyset$. As Section 9.46 does, we write $x'$ for an element of $\hat K_0$, because $x$ is the tuple $(x_1, \dots, x_m)$.

### Part A. The transfer of Section 9.10

Section 9.10 assumes $\lambda_2 < \infty$, and it works inside $\hat F$. Its first paragraph says that $\lambda_2 < \infty$ enters only through $m \ge 2$ (Theorem 9.2.4). We now list the properties of $\hat F$ that its proofs use.

**Proposition 9.51.1 (the transfer to the completion of an immediate field).** Assume the data of Target T5 with $m \ge 2$, with $\lambda_2 = \infty$ allowed. Let $L$ be a field with $K_0 \subseteq L \subseteq \tilde\Omega$ that is immediate over $K_0$, and let $\hat L$ be its closure in $\mathbb{M}$.

1. Definition 9.8.1, Lemma 9.8.2, Lemmas 9.10.1 and 9.10.2 and Theorem 9.10.3 hold as stated. Their proofs do not use $\lambda_2 < \infty$.
2. Proposition 9.8.6 holds for each $y \in \hat L$: if $y$ is transcendental over $K_0$ and $\operatorname{dist}(y, K_0) < \infty$, then $\operatorname{dist}(y, K_0^{ac}) = \operatorname{dist}(y, K_0)$, and $y \notin \operatorname{cl}(\emptyset)$.
3. Lemma 9.10.1, part 3, holds for each $V \in \hat L \setminus \operatorname{cl}(\emptyset)$.
4. Lemma 9.10.7 and Proposition 9.10.8 hold with $\hat F$ replaced by $\hat L$. In particular, let $u \in \hat L \setminus \operatorname{cl}(\emptyset)$, and let $M$ be a field with $L_u \subseteq M \subseteq \hat L$ and $[M : L_u] < \infty$. Then $M = L_{V'}$ for some $V' \in M \setminus \operatorname{cl}(\emptyset)$.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, which read the proofs of Section 9.10 line by line for this purpose. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $\hat L$ is a complete subfield of $\mathbb{M}$ of rank one that contains $K_0$. Its value group is $\Gamma$ and its residue field is $k$, because $L$ is immediate over $K_0$ and a field of rank one is dense in its completion. It is henselian, because it is complete of rank one (Lemma 10.9.3). These are the facts that we use.

(1) Definition 9.8.1 and Lemma 9.8.2 concern a big field and subsets of it. Lemmas 9.10.1 and 9.10.2 and Theorem 9.10.3 concern an element $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$ and the field $L_V$. None of these proofs uses the second generator $t_2$ or its distance. Lemma 9.10.1, part 3, uses only that the value group of $L_V$ is $\Gamma$, through Lemma 9.8.19.

(2) The proof of Proposition 9.8.6 uses of $y$ only that $y$ lies in a valued extension of $K_0$ with the value group $\Gamma$ and the residue field $k$, that $y$ is transcendental over $K_0$ with a finite distance, and that $m \ge 2$. The field $\hat L$ has these properties.

(3) For $V \in \hat L$ the field $L_V$ lies in $\hat L$, so its value group is $\Gamma$, and Lemma 9.10.1, part 3, applies.

(4) We go through the proof of Lemma 9.10.7 with $W \in \hat L \setminus \operatorname{cl}(\emptyset)$ and $L_W \subseteq M \subseteq \hat L$. Steps 1 to 3 use only that $L_W$ is complete, that $M/L_W$ is finite and separable, and Theorem 4.2.9 (Krasner's lemma) over the complete field $L_W(b)$. Step 4 uses that $F_2 = K_0(W, b)$ and $K^h(W)$ are immediate over $K_0$ and over $K^h$. This holds because both fields lie in $\hat L$, which is henselian and immediate over $K_0$. It also uses Theorem 4.1.2, which needs $m \ge 2$. Step 5 uses that the field that contains $F_2$ is complete of rank one, hence henselian, and Theorem 4.2.11, part 1. The field $\hat L$ has this property, and the element $V'$ then lies in $h(F_2) \subseteq \hat L$. Steps 6 and 7 use only Theorem 4.2.11, part 3, the equivalence of norms on the finite dimensional space $M$ over $L_W$, and $W \notin \operatorname{cl}(\emptyset)$. The proof of Proposition 9.10.8 uses Lemmas 9.8.18 and 9.8.19, Lemma 9.10.1, Theorem 9.10.3 and Lemma 9.10.7. Lemma 9.8.18 is a statement about $p$-bases of any field. Lemma 9.8.19 needs the value group $\Gamma$, which every field between $K_0$ and $\hat L$ has. The other inputs hold in $\hat L$ by parts 1 and 3 and by the reading of Lemma 9.10.7 above. No step uses a trace or a discriminant of $M/L_u$, so inseparable extensions $M/L_u$ are allowed, as in Proposition 9.10.8 itself. $\square$

The proof of Theorem 9.10.9 uses only Proposition 9.10.8 and Theorem 3.57.5. So Theorem 9.10.9 also holds for data with $\lambda_2 = \infty$ and $m \ge 2$. We use this only through Theorem 9.51.2.

### Part B. Finite immediate extensions of $N_2$, and Question 3.60.46

We state the main hypothesis.

(HF) $\hat F = L_u$ for some $u \in \hat F \setminus \operatorname{cl}(\emptyset)$.

**Theorem 9.51.2 (finite immediate extensions under (HF)).** Assume the data of Target T5 with $m \ge 2$, with $\lambda_2 = \infty$ allowed, and assume (HF). Let $L$ be a field with $N_2 \subseteq L \subseteq \tilde\Omega$ such that $L/N_2$ is finite and immediate, separable or not. Then:

1. $\hat L = L_u(L)$, and $\hat L$ is finite over $L_u$.
2. There is $V \in L \setminus \operatorname{cl}(\emptyset)$ with $\hat L = L_V$. In particular $L$ lies in the closure of $k(x, V)$.
3. There are $z, s \in L$ with $L = h(k(x, z, s))$. So $L$ is henselian rational with $x$ kept.
4. Let $F''$ be a valued function field over $k$ with $F \subseteq F'' \subseteq L$. Then M($F''$) holds, and $\nu$ has local uniformization on $F''$.

Condition (HF) holds in each of these cases:

- (i) $\lambda_1 < \infty = \lambda_2$, with $u = t_1$;
- (ii) $\lambda_1 = \infty > \lambda_2$, with $u = t_2$;
- (iii) the data are data of T5-R, and condition (C) holds at some $V \in \hat F$. Such fields have $\tau(F) = 1$. For $\tau(F) = 1$ these are exactly the fields that are not of pure Type I (the text after Proposition 9.10.11).

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them. It rests on Section 9.10 through Proposition 9.51.1, on Theorem 4.1.2 and on Theorem 3.57.5. Section 9.10 has had no outside reading. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 0 (the three cases). (i) Since $\lambda_2 = \infty$, the element $t_2$ lies in the closure of $E = K_0(t_1)$, which is $L_{t_1}$. So $F = K_0(t_1, t_2) \subseteq L_{t_1}$. Since $t_1 \in F$ and $\hat F$ is closed in $\mathbb{M}$, $L_{t_1} \subseteq \hat F$. So $\hat F = L_{t_1}$. The element $t_1$ is transcendental over $K_0$ with $\operatorname{dist}(t_1, K_0) = \lambda_1 < \infty$, so $t_1 \notin \operatorname{cl}(\emptyset)$ by Proposition 9.51.1, part 2, with $L = F$. (ii) Since $\lambda_1 = \infty$, $t_1 \in \hat K_0 \subseteq L_{t_2}$. So $F \subseteq L_{t_2}$, and $\hat F = L_{t_2}$ as in (i). Also $\operatorname{dist}(t_2, K_0) \le \lambda_2 < \infty$, so $t_2 \notin \operatorname{cl}(\emptyset)$. (iii) This is Corollary 9.10.10, part 1, from (a) to (b), with $V \notin \operatorname{cl}(\emptyset)$ by its proof. If (C) holds at $V$, then $F \subseteq L_V \subseteq \operatorname{cl}(V)$, so $\tau(F) \le 1$, and $\tau(F) = 1$ by Proposition 9.8.6. For $\tau(F) = 1$, a field is not of pure Type I if and only if it is algebraic over some $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and by Corollary 9.10.10, part 1, this is (C).

Step 1 (part 1). The extensions $L/N_2$, $N_2/F$ and $F/K_0$ are immediate (Theorem 4.2.11, part 2, for the middle one). So $L$ is immediate over $K_0$, and Proposition 9.51.1 applies to $L$. Write $L = N_2(\theta_1, \dots, \theta_r)$. The field $L_u = \hat F$ is complete of rank one, hence henselian (Lemma 10.9.3), and it contains $F$. So it contains $N_2$ (Theorem 4.2.11, part 1). The field $M = L_u(\theta_1, \dots, \theta_r)$ is finite over $L_u$, so it is complete [Kuh-book]. It contains $N_2$ and the $\theta_i$, so it contains $L$, and so $\hat L \subseteq M$. Conversely $L_u = \hat F \subseteq \hat L$ and $\theta_i \in L$, so $M \subseteq \hat L$. Hence $\hat L = M = L_u(L)$, and it is finite over $L_u$.

Step 2. We have $u \in \hat F \subseteq \hat L$ and $u \notin \operatorname{cl}(\emptyset)$, and $\hat L$ is finite over $L_u$. Proposition 9.51.1, part 4, with $M = \hat L$, gives $V' \in \hat L \setminus \operatorname{cl}(\emptyset)$ with $\hat L = L_{V'}$.

Step 3 (part 2). Put $\Lambda = \Lambda^{ac}(V')$. It is finite by Lemma 9.8.2, part 3. The field $L$ is dense in $\hat L$, so there is $V \in L$ with $\nu(V - V') > \Lambda$. Then $V \in L_{V'}$, and Lemma 9.10.2 gives $L_V = L_{V'} = \hat L$ and $V \notin \operatorname{cl}(\emptyset)$. Since $L_V$ is the closure of $K_0(V)$, it is also the closure of $k(x, V)$.

Step 4 (part 3). Put $F_1 = F(\theta_1, \dots, \theta_r, V) \subseteq L$. It is a valued function field over $k$ of transcendence degree $m + 2$, and $x$ has values that are linearly independent over $\mathbb{Q}$. The field $L$ is finite over the henselian field $N_2$, so it is henselian (Theorem 4.2.11, part 4), and it contains $F_1$. So $h(F_1) \subseteq L$ (Theorem 4.2.11, part 1). Conversely $h(F_1)$ is henselian and contains $F$, so it contains $N_2$, and it contains the $\theta_i$. So $h(F_1) = L$. A field of rank one is dense in its henselization (Theorem 4.2.11, part 3), so $\hat F_1 = \hat L = L_V$. The element $V$ lies in $F_1$. The extension $K_0(V)/K_0$ is immediate, because $V \in L$. Also $\Lambda(V) = \operatorname{dist}(V, K_0) \le \Lambda^{ac}(V) < \infty$. So Theorem 3.57.5 applies to $F_1$, with $\Omega = \hat F_1$, $t_1 := V$, $E_1 = K_0(V)$, $\bar E_1 = L_V \supseteq F_1$ and $s = 2$. Its part 3 gives $z, s \in F_1$ with $F_1^h = h(k(x, z, s))$, where the henselizations are taken in $\hat F_1$. The henselization of $F_1$ in $\mathbb{M}$ is $L$, and it lies in the henselian field $\hat F_1$. By Theorem 4.2.11, part 1, the henselizations of $F_1$ and of $k(x, z, s)$ in $\hat F_1$ are those in $\mathbb{M}$. So $L = h(k(x, z, s))$ with $z, s \in L$. If $V \notin F_1^p(x)$, then $z = V$ is allowed.

Step 5 (part 4). The field $F''$ is finitely generated and algebraic over $F$, so it is finite over $F$. So $L'' = h(F'') = N_2(F'')$ is finite over $N_2$, and it is immediate over $N_2$, because $L'' \subseteq L$. Part 2 for $L''$ gives $V'' \in L''$ with $\hat L'' = L_{V''}$. So $\hat F'' = L_{V''}$, $F''$ lies in the closure of $K_0(V'')$, $V'' \in \hat F''$, and $K_0(V'')/K_0$ is immediate. Theorem 3.57.5 and Corollary 3.57.6 give M($F''$) and local uniformization. $\square$

Context. Theorem 9.51.2 gives, for these data, the kind of coordinate that Hypothesis 3.57.7 asks for at the first level: an element $V$ of the field $L$ itself, not only of its completion, with $L$ in the closure of $k(x, V)$. It also supplies the case 1(c) of Proposition 9.24.34 where $L$ is not contained in $\hat F$. That case asks for $L$ in the completion of $K_0(t)$ for one $t$. Under (HF) this holds for every finite immediate $L$, so it is a condition on $F$, not on $L$. Hypothesis 3.57.7 itself holds by Theorem 4.1.2, part 1 (Section 3.57).

Three remarks. First, the element $V$ is not explicit. It comes from Theorem 4.1.2 through Lemma 9.10.7, and then from an approximation in $L$. For a dense step $L/N_2$ in case (i) one may take $V = t_1$ (Exercise 1). Second, a separable immediate step $L/N_2$ is never dense. Indeed, $N_2$ is henselian of rank one, and Krasner's lemma (Lemma 9.5.27) shows that an element of $\hat N_2$ that is separable over $N_2$ lies in $N_2$. So for these steps $V \ne t_1$ is needed, and Theorem 9.51.2 supplies one. Third, the cell $\lambda_1 = \lambda_2 = \infty$ of Proposition 3.60.17, part 2, is not covered. There $F \subseteq \hat K_0 \subseteq \operatorname{cl}(\emptyset)$, so $\tau(F) = 0$. Such data never come from data of T5-R (Lemma 9.51.4 below), so we do not need this cell.

The worked examples of Section 3.60 agree with the theorem. In Example 3.60.15, $\lambda_1 = 1$, $\lambda_2 = \infty$, and $F' = N_2(\theta)$ is not dense and not descended. Its part 7 gives $F' = h(k(x, \theta, \varepsilon))$ through Theorem 3.57.5 with $\theta$ in the role of $t_1$. This is Theorem 9.51.2 with $V = \theta$. In Example 3.60.14, part 9, $N_2$ has the generators $(t_2, \varepsilon^2)$ with the distances $1$ and $\infty$. The step $F' = N_2(u)$ is dense over $N_2$, because $u = t_2 - \varepsilon$ and $\varepsilon \in \hat K_0$. So $V = t_2$ works, and the result $F' = h(k(x, u, \varepsilon))$ of that example agrees.

**Corollary 9.51.3 (Question 3.60.46 has the answer yes).** In Setting H of Section 3.60, let $\lambda_1 < \infty = \lambda_2$, and let $F' \subseteq \bar H$ be a finite immediate extension of $N_2$. Then:

1. There is $V \in F'$ with $\operatorname{dist}(y, k(x, V)) = \infty$ for each $y \in F'$. If $F' \subseteq H$, this says $F' \subseteq \widehat{k(x, V)}$, the closure in $H$.
2. There are $z, s \in F'$ with $F' = h(k(x, z, s))$. In particular $F'$ is HR in the sense of Definition 3.60.1, part 3, with $x$ kept.
3. M holds on each valued function field $F''$ over $k$ with $k(x, t_1, t_2) \subseteq F'' \subseteq F'$, and $\nu$ has local uniformization on $F''$.

So Question 3.60.46 has the answer yes, and Proposition 3.60.17, part 1, extends from the dense steps to all finite immediate steps, separable or not.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, with the repair that says where the closure is taken. It rests on Theorem 9.51.2, and so on Section 9.10, which has had no outside reading. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $F = k(x, t_1, t_2) \subseteq H$. Setting H gives data of Target T5 with $m \ge 2$: the valuation has rank one and is trivial on $k$, the values of $x$ are independent, $t_1$ and $t_2$ are transcendental as required, and every subfield of $H$ that contains $K_0$ is immediate over $K_0$. The closure $\hat F$ of $F$ in $H$ is a completion of $F$, because $H$ is complete. Let $\tilde\Omega$ be the algebraic closure of $\hat F$ in $\bar H$. It is an algebraic closure of $\hat F$, with the unique extension of $\nu$. Let $\mathbb{M}$ be the closure of $\tilde\Omega$ in a completion of $\bar H$. It is a completion of $\tilde\Omega$.

The henselizations agree. For $A \subseteq \tilde\Omega$, the field $\tilde\Omega$ is algebraically closed, so it is henselian, and $h(A) = h_{\bar H}(A)$ lies in $\tilde\Omega$ and is the henselization of $A$ in $\tilde\Omega$ (Lemma 3.52.1, part 1). Since $\hat F \subseteq H$ is henselian, $h_{\bar H}(F) = h_H(F) = h_{\hat F}(F)$, by the same lemma and the text of the Setting of Section 3.60. So $N_2$ of Section 3.60 is $N_2$ of Definition 9.1.1. The field $F'$ is finite over $N_2$, so it is algebraic over $\hat F$, and $F' \subseteq \tilde\Omega$. In Setting H, $\lambda_2 = \operatorname{dist}(t_2, N_1) = \operatorname{dist}(t_2, E)$, because $E$ is dense in $N_1$. So we are in case (i) of Theorem 9.51.2.

Part 2 of that theorem gives $V \in F'$ with $F' \subseteq L_V$. For $y \in F'$ this means $\operatorname{dist}(y, k(x, V)) = \infty$, and this statement does not depend on the complete field in which the closure is taken. If $F' \subseteq H$, then each $y \in F'$ is a limit of elements of $k(x, V)$ in the complete field $H$, so $y \in \widehat{k(x, V)}$. This is part 1. Parts 3 and 4 of the theorem give parts 2 and 3. $\square$

So the item "Not covered" of Remark 3.60.18, in the cell $(< \infty, \infty)$, is now covered: every finite immediate step there is HR with $x$ kept, and M holds. By the swap of Lemma 3.60.16 the same holds in the cell $(\infty, < \infty)$. Remark 3.60.33, part 2, asked for this in its case (i).

### Part C. The purely inseparable statement is not needed for $\tau = 1$

**Lemma 9.51.4 (a change of data keeps $\tau$).** Let the data be data of T5-R. Let $(x, s_1, s_2)$ be data of Target T5 for a field $F' = k(x, s_1, s_2) \subseteq \tilde\Omega$ such that $F$ is algebraic over $F'$. For example, $F \subseteq L$ for a finite extension $L$ of $h(F')$.

1. The field $\tilde\Omega$ is an algebraic closure of the closure $\hat F'$ of $F'$ in $\mathbb{M}$, and $\mathbb{M}$ is its completion. So the Setting of this section holds for the data $(x, s_1, s_2)$, with the same $\tilde\Omega$ and $\mathbb{M}$.
2. $\tau(F') = \tau(F)$, and $\tau(F') \in \{1, 2\}$.
3. At most one of $\operatorname{dist}(s_1, K_0)$ and $\operatorname{dist}(s_2, k(x, s_1))$ is infinite.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them. It is the analogue of Lemma 9.24.16 for $\tau(F) = 1$. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Both fields have the transcendence degree $m + 2$ over $k$ (Lemma 9.1.2, part 3). Since $F$ is algebraic over $F'$, the field $F'(F)$ is algebraic over $F'$, so it has the transcendence degree $m + 2$, and so it is algebraic over $F$. Hence $F$ and $F'$ are algebraic over each other.

(1) The field $F'(F)$ is finitely generated and algebraic over $F$, so it is finite over $F$. Its closure is $\hat F(F')$, which is finite over $\hat F$ and so lies in $\tilde\Omega$. So $\hat F' \subseteq \tilde\Omega$. In the same way $\hat F$ lies in $\hat F'(F)$, which is finite over $\hat F'$. So $\tilde\Omega$ is algebraic over $\hat F'$. It is algebraically closed, so it is an algebraic closure of $\hat F'$.

(2) Each $\operatorname{cl}(S)$ is algebraically closed (Lemma 9.8.2, part 1). So $F \subseteq \operatorname{cl}(S)$ if and only if $F' \subseteq \operatorname{cl}(S)$, and $\tau(F') = \tau(F)$ by Definition 9.8.1. Proposition 9.8.6 gives $\tau(F) \in \{1, 2\}$.

(3) If both distances are infinite, then $s_1 \in \hat K_0 \subseteq \operatorname{cl}(\emptyset)$, and $s_2$ lies in $L_{s_1} \subseteq \operatorname{cl}(s_1) = \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, parts 1 and 4). So $F' \subseteq \operatorname{cl}(\emptyset)$, and $\tau(F') = 0$, against part 2. $\square$

**Theorem 9.51.5 ((TERM) and (SEP) give (HR-R) for every $\tau$).** Let the data be data of T5-R.

1. If condition (C) holds for $F$, then (HR-R) holds for $F$, with no further hypothesis.
2. Let $\tau(F) = 1$. If (TERM) and (SEP) hold for all data of T5-R with $\tau = 1$, then (HR-R) holds for $F$.
3. If (TERM) and (SEP) hold for all data of T5-R, then (HR-R) holds for all data of T5-R. In particular (PURE) holds. So (PURE) is not needed as a hypothesis for (HR-R).

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, with its repair: the hypothesis asks for (TERM) and (SEP) on all data of T5-R with $\tau = 1$, not only on $F$, because the proof applies them to new data. The result rests on Section 9.10 through Theorem 9.51.2, and Section 9.10 has had no outside reading. Part 3 uses Proposition 9.24.34, part 3, for $\tau = 2$. The proof has not had an outside reading. The hypotheses of parts 2 and 3 are false: (TERM) fails at the field $F_{ex}$ of Section 9.71, which has $\tau = 1$ (Corollary 9.79.5). The proof applies (TERM) to new data, so a restriction of (TERM) to (O) does not save these parts (Remark 9.79.10).

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.51.2, case (iii), part 3.

(2) Let $L$ be a field with $N_2 \subseteq L \subseteq \tilde\Omega$, finite and immediate over $N_2$. Since $\lambda_2 < \infty$, $m \ge 2$ (Theorem 9.2.4). Proposition 9.24.31 gives data $(x, s_1, s_2)$ of Target T5 with $N'_2 = h(k(x, s_1, s_2)) \subseteq L$ and $L/N'_2$ finite, separable and immediate. Since $F \subseteq L$, $F$ is algebraic over $k(x, s_1, s_2)$. By Lemma 9.51.4 the Setting holds for the new data, $\tau = 1$ for them, and at most one of their distances is infinite.

Case A: one distance is infinite. Theorem 9.51.2, case (i) or (ii), for the data $(x, s_1, s_2)$ and the field $L$ over $N'_2$ gives $L = h(k(x, t'_1, t'_2))$ with $t'_1, t'_2 \in L$.

Case B: both distances are finite. Then $(x, s_1, s_2)$ are data of T5-R with $\tau = 1$ and $\operatorname{dist}(s_1, K_0) < \infty$. The element $s_2$ is not dense over $k(x, s_1)$, and $\nu(s_2 - k(x, s_1))$ has no largest element (Lemma 9.2.2, part 1). So the type of $s_2$ over $k(x, s_1)$ is transcendental or algebraic (Definition 3.58.2), and by Proposition 9.24.18, part 1, the type over $N'_1 = h(k(x, s_1))$ is the same.

- B1. The type is transcendental. Then (SEP) for $(x, s_1, s_2)$ applies to the finite separable immediate extension $L$ of $N'_2$, and it gives $L = h(k(x, t'_1, t'_2))$.
- B2. The type is algebraic. Then (TERM) for $(x, s_1, s_2)$ gives a henselian good pair $(s'_1, s'_2)$ of $N'_2$. By Lemma 9.6.5, part 1, for the data $(x, s_1, s_2)$ and the field $N'_2$, the triple $(x, s'_1, s'_2)$ are data of Target T5 for $F'' = k(x, s'_1, s'_2)$, and $h(F'') = N'_2$. The field $F$ lies in $L$, which is finite over $h(F'')$. By Lemma 9.51.4, $\tau = 1$ for these data, and at most one of their distances is infinite. If one is infinite, Theorem 9.51.2, case (i) or (ii), gives the claim for $L$ over $N'_2$. If both are finite, then $s'_2$ is good over $h(k(x, s'_1))$ and not dense, so it has transcendental type over $h(k(x, s'_1))$. These are data of T5-R with $\tau = 1$ in the situation of (SEP), and $L$ is finite, separable and immediate over $N'_2$. So (SEP) for $(x, s'_1, s'_2)$ gives $L = h(k(x, t'_1, t'_2))$.

(3) By Proposition 9.8.6, $\tau(F) \in \{1, 2\}$. For $\tau(F) = 2$ the claim is Proposition 9.24.34, part 3. For $\tau(F) = 1$ it is part 2. (PURE) is the case of (HR-R) where $L/N_2$ is purely inseparable. $\square$

By part 1, for $\tau(F) = 1$ only the fields of pure Type I need (TERM) and (SEP) for (HR-R) (Proposition 9.76.2). Since (TERM) is false on $\tau = 1$ (Corollary 9.79.5), (HR-R) on these fields has no reduction to an open statement here. For the Lean plan this is a remark on paper, not a Lean statement. The statement `Singularity.T5Assembly.HenselianSkeleton` asks for the grading, (TERM) and (PURE). Theorem 9.51.5 shows that on paper (TERM) and (SEP) suffice, so that (PURE) is redundant once (SEP) is available. The Lean statements of (TERM) and (HR-R) already quantify over all data, and the Lean data do not record $\tau$ (Remark 9.24.35). A Lean proof of Theorem 9.51.5 would need Theorem 9.51.2, hence Section 9.10, Theorem 4.1.2 and Theorem 3.57.5. None of this is in Lean, and we make no claim about the Lean skeleton.

### Part D. The flat field of a generalized Hahn datum

The cell of $F^\flat$ in regime (A) is a recurring question (Remark 9.39.10, Corollary 9.44.13). We first say where it enters the question whether (O2) is empty.

**Remark 9.51.6 (the cell of the flat field and (O2)).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$. Then $(x, Y, z)$ are data of T5-R (Theorem 9.37.5, part 4). The fields $F^\flat$ and $F^\sharp$ have the same henselization and the same $\tau$ (Theorem 9.37.5, part 2), and M($F^\flat$) holds if and only if M($F^\sharp$) holds (Theorem 9.37.5, part 3). By Lemma 9.37.4, (O2) is the class of the fields of data of T5-R with $\tau = 2$ for which M fails. So

$$F^\flat \in (O2) \iff F^\sharp \in (O2) \iff \text{M}(F^\sharp) \text{ fails}.$$

A field in cell 3 has M (Corollary 3.59.11 and Theorem 3.59.13), so it is not in (O2). So for $\tau = 2$ the cell of $F^\flat$ enters the question whether (O2) is empty only through "cell 3 gives M". For $\tau \le 1$ the cell of $F^\flat$ does not bear on (O2), and it does not bear on Question 9.8.26, which asks for $\tau = 2$. An algebraic type of $z$ over $U$ gives neither cell 4 nor (O2): Theorem 9.51.9 below has an algebraic type, $\tau = 1$ and M.

Status: a remark of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, with its repairs: the description of (O2) is cited from Lemma 9.37.4, and the data $(x, Y, z)$ are data of T5-R by Theorem 9.37.5, part 4.

This statement is not in Lean.

**Lemma 9.51.7 (the transfer isomorphism).** Let $(Y, z)$ be a generalized Hahn datum. There is a valued isomorphism $\sigma : U \to B$ over $K_0$ with $\sigma(t_2) = Y$. It extends to an isometric isomorphism $\sigma : \hat U \to \hat B$ that is the identity on $\hat K_0$, and further to an isometric isomorphism $\tilde\sigma : \hat U^{ac} \to \hat B^{ac}$.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.39.1, part 1, with $k_+ = k$, the partial sums $(Y_{\le M})$ form a pCs in $K_0$ of transcendental type with the limit $Y$, and $\nu(Y - Y_{\le M}) = e_{M+1} < \lambda \le 0$. The pCs has no limit in $K_0$. Indeed, a limit $c \in K_0$ would satisfy $\nu(c - Y) \ge e_{M+1}$ for each $M$, so $\nu(c - Y) \ge \lambda$, against Lemma 9.39.1, part 2. Since $\nu(z) > 0 > e_{M+1}$, we get $\nu(t_2 - Y_{\le M}) = \nu(Y - Y_{\le M} + z) = e_{M+1}$. So $t_2$ is also a limit. By (K3) of Section 9.23 [Kap42, Theorem 2], $Y \mapsto t_2$ gives a valued isomorphism $B \to U$ over $K_0$. Let $\sigma$ be its inverse. A valued isomorphism is isometric, so it extends uniquely to the completions, and the extension is the identity on the closure $\hat K_0$ of $K_0$. Extend $\sigma$ to a field isomorphism $\tilde\sigma$ of the algebraic closures in $\mathbb{M}_\Gamma$. Then $\nu \circ \tilde\sigma$ is a valuation on $\hat U^{ac}$ that extends $\nu$ on the complete field $\hat U$ of rank one. This field is henselian (Lemma 10.9.3), so $\nu$ has only one extension to the algebraic extension $\hat U^{ac}$, and $\nu \circ \tilde\sigma = \nu$. $\square$

**Corollary 9.51.8 (distances under the transfer).** For each $y \in \hat U^{ac}$ we have $\operatorname{dist}(y, U) = \operatorname{dist}(\tilde\sigma(y), B)$, and $y \in \hat U$ if and only if $\tilde\sigma(y) \in \hat B$.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them.

This statement is not in Lean.

*Proof.* The map $\tilde\sigma$ is isometric, and it maps $U$ onto $B$ and $\hat U$ onto $\hat B$. $\square$

We now apply the transfer to Example 9.34.7. In the notation of Section 9.34, $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $u_1 = u^1$ with $\nu(u_1) = 1$, $\lambda = \sqrt2 - 1$, $Y = \sum_nu^{-\lambda^{2n}}$, and $Z = \sum_nu^{(1 - \lambda^{2n})/2}$ with $Z^2 = u_1Y$. We write $x'$ for the element that Example 9.34.7 calls $x$. So $x' \in u_1k[[u_1]]$ is transcendental over $K_0(Y, Z)$, and $z = Z + x'$. This is the case E2 of Example 9.44.4, part 1, with $c_n = 1$, and Corollary 9.44.13 applies with $\mu = 1$, $g = 1$ and $r_0 = 1$. Let $\theta$ be the element of Example 9.44.4, part 1, with $\theta^2 - \theta = u_1^{-1}Y$ and $\operatorname{dist}(\theta, L) = -\frac12$.

**Theorem 9.51.9 (the threshold for Example 9.34.7).** For the member $z = Z + x'$ of Example 9.34.7:

1. $\operatorname{dist}(z, U) = \operatorname{dist}(Z, U) = \frac12 < r_0 = 1$. So $z \notin \hat U$, $F^\flat$ lies in case 2 of Proposition 9.44.12, and $z$ has algebraic type over $U$.
2. $\operatorname{dist}(t_1, U) = \frac12$, $t_1 \notin \hat U$, and $t_1$ has algebraic type over $U$.
3. Neither $(t_2, t_1)$ nor $(t_1, t_2)$ is a good pair.

So the threshold question of Corollary 9.44.13 is answered for this member. This theorem does not decide the cell of $F^\flat$; Corollary 9.61.4 puts it in cell 3, through the pair $(\zeta, t_2)$.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, which redid the computation by hand. The citations are those of the handbook, as the report asks: Example 9.44.4, part 1, Proposition 9.44.12 and Corollary 9.44.13. The value $\operatorname{dist}(t_1, U)$ in part 2 is a one-line addition of this section. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Since $x' \in u_1k[[u_1]] \subseteq \hat K_0 \subseteq \hat U$, we have $\operatorname{dist}(z, U) = \operatorname{dist}(Z, U)$, and $z \in \hat U$ if and only if $Z \in \hat U$. As in the proof of Corollary 9.44.13, $Z$ is a root of

$$f_t(X) = X^2 + u_1X + u_1(x' - t_2) \in \hat U[X].$$

So $Z \in \hat U^{ac}$. The map $\sigma$ of Lemma 9.51.7 fixes $u_1$ and $x'$, which lie in $\hat K_0$, and it maps $t_2$ to $Y$. So $\tilde\sigma(Z)$ is a root of

$$f_Y(X) = X^2 + u_1X + u_1(x' - Y).$$

We find the roots of $f_Y$. Put $X = u_1T$. Then $f_Y(u_1T) = u_1^2\bigl(T^2 + T - (Y - x')/u_1\bigr)$, so the roots are $u_1T$ with

$$T^2 + T = u_1^{-1}Y + x'/u_1,$$

since the characteristic is $2$. Write $x'/u_1 = c_0 + m$ with $c_0 \in k$ and $m \in u_1k[[u_1]]$. Put $s_1 = \sum_{i \ge 0}m^{2^i}$. It converges in $k[[u_1]]$, because $\nu(m) > 0$, and $s_1^2 + s_1 = m$. Since $k$ is algebraically closed, there is $s_0 \in k$ with $s_0^2 + s_0 = c_0$. Then $s = s_0 + s_1$ lies in $k[[u_1]] \subseteq \hat K_0$, and $s^2 + s = x'/u_1$. So $\varphi(\theta + s) = u_1^{-1}Y + x'/u_1$, and the two roots of $f_Y$ are $u_1(\theta + s)$ and $u_1(\theta + s + 1)$.

For $e \in \{0, 1\}$ multiplication by $u_1$ is a bijection of $B$, so $\operatorname{dist}(u_1(\theta + s + e), B) = 1 + \operatorname{dist}(\theta + s + e, B)$. The element $s + e$ lies in $\hat B$, and the distance to $B$ is the distance to $\hat B$. So this number is $1 + \operatorname{dist}(\theta, B)$. The field $B$ is dense in $L$ (Theorem 4.2.11, part 3), so $\operatorname{dist}(\theta, B) = \operatorname{dist}(\theta, L) = -\frac12$. Both roots of $f_Y$ have the distance $\frac12$ to $B$. Corollary 9.51.8 gives $\operatorname{dist}(Z, U) = \operatorname{dist}(\tilde\sigma(Z), B) = \frac12$. So $Z \notin \hat U$ and $z \notin \hat U$. Proposition 9.44.12, case 2, gives the algebraic type of $z$ over $U$.

(2) The map $\varphi$ is additive, so $t_1 = \varphi(Y) = \varphi(t_2) - \varphi(z)$, with $\varphi(t_2) \in U$. Put $T = Z/u_1$ and $a = (t_2 - x')/u_1 \in \hat U$. From $f_t(Z) = 0$ we get $T^2 = T + a$. Then

$$\varphi(z) = Z^2 + Z + x'^2 + x' = (u_1^2 + u_1)T + u_1^2a + x'^2 + x'.$$

The element $u_1^2 + u_1 \in U$ has the value $1$, and $u_1^2a + x'^2 + x' \in \hat U$. So $\varphi(z) \in \hat U$ if and only if $T \in \hat U$, if and only if $Z \in \hat U$. Hence $t_1 \notin \hat U$. The same formula gives $\operatorname{dist}(t_1, U) = \operatorname{dist}(\varphi(z), U) = 1 + \operatorname{dist}(T, U) = \operatorname{dist}(Z, U) = \frac12$. The element $t_1$ lies in $\hat U(T)$, so it is algebraic over $\hat U$. The field $U(t_1) \subseteq F^\flat$ is immediate over $U$, because $F^\flat$ is immediate over $K_0$. The proof of case 2 of Proposition 9.44.12 uses of $z$ only these three facts: it is algebraic over $\hat U$, it is not in $\hat U$, and $U(z)$ is immediate over $U$. So it applies to $t_1$ and gives the algebraic type of $t_1$ over $U$.

(3) A pair $(u, v)$ is good if $v$ is dense or of transcendental type over $k(x, u)$ (Section 9.1). By part 2, $(t_2, t_1)$ is not good. By Lemma 9.39.1, part 3, $t_2$ has algebraic type over $E$, so $(t_1, t_2)$ is not good. $\square$

**Remark 9.51.10 (what Theorem 9.51.9 does not decide).** For Example 9.34.7 neither natural pair is good. The field $F^\flat$ there has $\tau = 1$ and M (Proposition 9.34.6). So a verdict of cell 4 would not touch (O2) or Question 9.8.26. It would give the first field of T5-R that is proved to lie in cell 4. Section 9.1 says that no such field is known. Whether some other pair $(u', v')$ with $F^\flat = K_0(u', v')$ is good is not decided here. Corollary 9.61.4 answers it: the pair $(\zeta, t_2)$ is good, so $F^\flat$ lies in cell 3. Cell 4 does not depend on the choice of $t_1$ and $t_2$ (Proposition 9.20.6), but a proof of cell 4 needs all pairs.

Status: a remark of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them.

This statement is not in Lean.

### Part E. Property M for the known members with $\tau = 1$

**Proposition 9.51.11 (members with a center algebraic over $B$).** Let $(Y, z)$ be a generalized Hahn datum with $z = b + x'$, where $b \in B^{ac}$ and $x' \in \hat K_0$. Then:

1. $F^\flat$ and $F^\sharp$ are algebraic over $L_{t_1}$ and over $L_{t_2}$, and $t_1, t_2 \notin \operatorname{cl}(\emptyset)$. In particular $Y + b$ is transcendental over $K_0$, so Proposition 9.44.12 applies.
2. $\tau(F^\flat) = \tau(F^\sharp) = 1$.
3. Condition (C) holds for $F^\flat$, M($F^\flat$) and M($F^\sharp$) hold, and $\nu$ has local uniformization on $F^\flat$. The field $F^\flat$ is not in (O).
4. If $\operatorname{dist}(z, B) < \infty$, for example in regime (A), then $(x, Y, z)$ are data of T5-R, condition (C) holds for $F^\sharp$, and $F^\sharp$ is not in (O).

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, with its repairs: the shorter proof through $L_{t_1}$, the hypothesis $\operatorname{dist}(z, B) < \infty$ in part 4, and the name $x'$ for the element of $\hat K_0$. It is the form of Theorem 9.34.4 and Proposition 9.34.2 for generalized Hahn data with this kind of center. It rests on Theorem 9.10.9, and Section 9.10 has had no outside reading. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* By Theorem 9.37.5, parts 1 and 4, $(x, t_1, t_2)$ are data of T5-R. By Lemma 9.39.1, part 2, $\operatorname{dist}(Y, K_0^{ac}) = \lambda < \infty$, so $Y \notin \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 3). The element $Y$ is algebraic over $K_0(t_1)$, since $\varphi(Y) = t_1$, and $\operatorname{cl}(\emptyset)$ is algebraically closed (Lemma 9.8.2, part 1). So $t_1 \notin \operatorname{cl}(\emptyset)$. By Proposition 9.8.6, $t_2 \notin \operatorname{cl}(\emptyset)$.

(1) The field $L_{t_1}$ contains $\hat K_0$, so it contains $x'$. The element $Y$ is algebraic over $K_0(t_1)$, and $b$ is algebraic over $B = K_0(Y)$. So $Y$, $b$, $z = b + x'$ and $t_2 = Y + z$ are algebraic over $L_{t_1}$. Hence $F^\flat = K_0(t_1, t_2)$ and $F^\sharp = K_0(Y, z)$ are algebraic over $L_{t_1}$. For $L_{t_2}$: we have $Y + b = t_2 - x'$, and $x' \in \hat K_0 \subseteq L_{t_2} \cap \operatorname{cl}(\emptyset)$. So $Y + b \in L_{t_2}$, and $Y + b \notin \operatorname{cl}(\emptyset)$, because $t_2 \notin \operatorname{cl}(\emptyset)$. In particular $Y + b$ is transcendental over $K_0$. The field $K_0(Y, b)$ has the transcendence degree $1$ over $K_0$, so it is algebraic over $K_0(Y + b) \subseteq L_{t_2}$. So $Y$ and $b$ are algebraic over $L_{t_2}$, and so are $z$, $t_1$, $F^\flat$ and $F^\sharp$.

(2) The field $L_{t_1}$ lies in $\operatorname{cl}(t_1)$ (Lemma 9.8.2, part 4), and $\operatorname{cl}(t_1)$ is algebraically closed. So $F^\flat \subseteq \operatorname{cl}(t_1)$, and $\tau(F^\flat) \le 1$. Proposition 9.8.6 gives $\tau(F^\flat) \ge 1$. Theorem 9.37.5, part 2, gives $\tau(F^\sharp) = \tau(F^\flat)$.

(3) Theorem 9.10.9 with $u = t_1 \in F^\flat \setminus \operatorname{cl}(\emptyset)$ gives (C), M($F^\flat$) and local uniformization. Theorem 9.37.5, part 3, gives M($F^\sharp$). By Theorem 9.10.16, part 3, no field of (O) is algebraic over some $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. So $F^\flat$ is not in (O).

(4) If $\operatorname{dist}(z, B) < \infty$, then $\lambda_2(F^\sharp) = \operatorname{dist}(z, B) < \infty$, and the data $(x, Y, z)$ of Target T5 (Theorem 9.37.5, part 4) are data of T5-R. In regime (A), $z$ is not dense over $B$, so this holds. The element $Y \in F^\sharp$ is not in $\operatorname{cl}(\emptyset)$, and $F^\sharp$ is algebraic over $L_Y$, because $b$ is algebraic over $B$ and $x' \in \hat K_0 \subseteq L_Y$. Theorem 9.10.9 with $u = Y$ gives (C) for $F^\sharp$, and Theorem 9.10.16, part 3, shows that $F^\sharp$ is not in (O). $\square$

If $\operatorname{dist}(z, B) = \infty$, then $(x, Y, z)$ are not data of T5-R, and the class (O) does not apply to $F^\sharp$. Theorem 9.34.4 assumes that $z$ is algebraic over $L_\emptyset(Y)$, which holds for $z = b + x'$. Part 1 of the proof through $L_{t_1}$ uses only this. The passage to $L_{t_2}$ and part 4 use the form $z = b + x'$.

**Corollary 9.51.12 (M for the members listed in Proposition 9.44.12).** The members of regime (A) of Corollary 9.33.41, Proposition 9.33.42, Proposition 9.34.6, Theorem 9.39.21, part 4, Theorem 9.41.16 and Theorem 9.44.6 satisfy the hypotheses of Proposition 9.51.11. For each of them $\tau(F^\flat) = \tau(F^\sharp) = 1$, M($F^\flat$) and M($F^\sharp$) hold, and neither field is in (O). In particular:

1. For the members of Theorem 9.44.6, M($F^\flat$) holds and $F^\flat$ is not in (O). Example 9.46.8 gives the same for $F^\sharp$.
2. For the member of Example 9.39.22, $\tau(F^\sharp) = 1$ and M($F^\sharp$) holds. Here $F^\sharp \subseteq \operatorname{cl}(Y)$ directly.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, which added part 1 as a consequence that the notes do not state. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Proposition 9.44.12 lists these members. For each of them $z = b + x$ with $b = \mu Z$ or $b = \mu\theta$ in $B^{ac}$ and with the tail $x$ in $\hat K_0$ (the statement and the last paragraph of its proof). This tail is the element $x'$ of Proposition 9.51.11. Members of regime (A) are not dense over $B$, so $\operatorname{dist}(z, B) < \infty$. Proposition 9.51.11 gives the claims. For Example 9.39.22, $z = uZ + x'$ with $Z^2 = u^{-1}Y$ and $x' \in uk[[u]] \subseteq \hat K_0$. So $Z \in \operatorname{cl}(Y)$ and $x' \in \operatorname{cl}(\emptyset)$, and $F^\sharp \subseteq \operatorname{cl}(Y)$. $\square$

The members with $\tau = 2$ of Theorem 9.34.8 have M by Corollary 9.34.11, and Theorem 9.37.12 gives M for the decompositions it treats. So for the members listed here M is no longer open, and the cell of $F^\flat$ for them is a question about cell 4 alone, not about M.

### Part F. The scope of (MS1), and a reformulation of (LV)

Question 9.27.26 asks (MS1): let $F$ be data of T5-R in cell 4 with $\tau(F) = 2$, or data of T5-R with $F \not\subseteq \operatorname{cl}(t_1) \cup \operatorname{cl}(t_2)$, and let $q = p^l$; does M($F'_q$) imply M($F$)? Here $F'_q = K_0(t_1^q, t_2)$.

**Proposition 9.51.13 (the scope of (MS1)).**

1. The fields of Question 9.27.26 are exactly the fields of data of T5-R with $\tau(F) = 2$.
2. For a given $q$, (MS1) holds for all of them if and only if M($F'_q$) fails for each field $F$ of (O2) and each choice of data $(x, t_1, t_2)$ of $F$.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) A field of cell 4 with $\tau = 2$ has $\tau = 2$. Now let $F$ be a field of data of T5-R. The sets $F \cap \operatorname{cl}(t_1)$ and $F \cap \operatorname{cl}(t_2)$ are subgroups of the additive group $F$, and a group is never the union of two proper subgroups (Exercise 5). So $F \subseteq \operatorname{cl}(t_1) \cup \operatorname{cl}(t_2)$ if and only if $F \subseteq \operatorname{cl}(t_1)$ or $F \subseteq \operatorname{cl}(t_2)$. By Lemma 9.8.5 this holds if and only if $\tau(F) \le 1$. Since $F \subseteq \operatorname{cl}(t_1, t_2)$, $\tau(F) \le 2$. So the second clause of the question is exactly $\tau(F) = 2$, and it contains the first clause.

(2) If M($F$) holds, the implication holds trivially. By Lemma 9.37.4, the fields of data of T5-R with $\tau = 2$ for which M fails are exactly the fields of (O2). On such a field the implication holds if and only if M($F'_q$) fails. $\square$

So (MS1) has content only on (O2), and no field of (O2) is known. In particular Question 9.27.26 does not apply to the members with $\tau = 1$: those of Part B of Section 9.34 and the member of Example 9.39.22 (Corollary 9.51.12). The test that the end of Section 9.39 proposes, M at a Frobenius level in the form of Theorem 9.39.15, has content among the members of Section 9.34 only for the members with $\tau = 2$ of Theorem 9.34.8.

We fix three names. (MS1)$_p$ is the statement: for all data of T5-R with $\tau = 2$, M($F'_p$) implies M($F$). For a generalized Hahn datum $(Y, z)$ and $l \ge 1$ put

$$F_l = K_0(Y, z^{p^l}), \qquad F'_l = K_0(Y^{p^l}, z).$$

For $q = p^l$ the field $F'_l$ is the field $F'_q$ of the data $D = (x, Y, z)$, and $F_l$ is the field $F'_q$ of the swapped data $D' = (x, z, Y)$ of Lemma 9.39.11. (LV) is the statement: every generalized Hahn datum with $F^\sharp$ in (O2) has M($F_l$) or M($F'_l$) for some $l \ge 1$.

**Proposition 9.51.14 (a reformulation of (LV)).**

1. (O2) is empty if and only if (MS1)$_p$ and (LV) both hold.
2. The following are equivalent: (a) some generalized Hahn datum $(Y, z)$ with $F^\sharp$ in (O2) has M($F_l$) or M($F'_l$) for some $l \ge 1$; (b) (MS1)$_p$ fails.

By Theorem 9.37.7, part 1, every field of (O2) is valued isomorphic over $K_0$ to a field $F^\sharp$ as in (a), so (a) says that M holds at some Frobenius level of some field of (O2), read through this isomorphism. Since (LV) is itself a statement about (O2), the proposition is a reformulation. It does not advance the question whether (O2) is empty.

Status: a result of this project from the research notes on Question 3.60.46 and the class (O2), checked by the referee report on them, with its repairs: the step from $E$ to $F'_p$ in (b) to (a) is made explicit through the proof of Theorem 9.37.7, part 1, and the result is presented as a reformulation. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (a) gives (b). Let $(Y, z)$ be as in (a). Theorem 9.39.15, part 1 or part 3, gives a field $F_{j-1}$ of (O2) and data of it for which M($F'_p$) holds and M($F_{j-1}$) fails. A field of (O2) has data of T5-R with $\tau = 2$. So (MS1)$_p$ fails.

(b) gives (a). Let data of T5-R with $\tau = 2$ have M($F'_p$) and not M($F$). By Lemma 9.37.4, $F$ lies in (O2). Theorem 9.37.7, part 1, gives a generalized Hahn datum $(Y, z)$ and a valued isomorphism $\iota : F \to F^\sharp$ over $K_0$, with $F^\sharp$ in (O2). Its proof puts $Y_0 = t_1/m_1$ and $z_0 = m_2t_2$ with monomials $m_1, m_2$ of $K_0$, and sets $Y = \iota(Y_0)$ and $z = \iota(z_0)$. So $\iota(t_1) = m_1Y$ and $\iota(t_2) = z/m_2$, and

$$\iota(F'_p) = K_0(m_1^pY^p, z/m_2) = K_0(Y^p, z) = F'_1.$$

The property M is invariant under a valued isomorphism over $K_0$ (Definition 3.45.3), so M($F'_1$) holds. This is (a) with $l = 1$.

(1) Let (O2) be empty. By Lemma 9.37.4, M holds for every field of data of T5-R with $\tau = 2$. So (MS1)$_p$ holds, and (LV) holds because its hypothesis is never met. Conversely, let (MS1)$_p$ and (LV) hold, and assume that some $F$ lies in (O2). Theorem 9.37.7, part 1, gives a generalized Hahn datum with $F^\sharp$ in (O2), and (LV) gives (a) for it. By part 2, (MS1)$_p$ fails, a contradiction. $\square$

Both halves are needed. (LV) alone gives only "(O2) is empty, or (MS1)$_p$ fails". (MS1)$_p$ alone gives only the constraints of Corollary 9.39.16.

### What stays open

1. The cell of $F^\flat$ for Example 9.34.7, and more generally in case 2 of Proposition 9.44.12. Theorem 9.51.9 shows that neither natural pair is good there. A proof of cell 4 needs all pairs (Proposition 9.20.6). Corollary 9.61.4 settles Example 9.34.7 and the members that Proposition 9.44.12 lists: cell 3, through the pair $(\zeta, t_2)$. It stays open in case 2 for data with $Y$ not in the closure of $K_0(b)$ (Remark 9.61.5).
2. The type of $z$ over $U$ for the members with $\tau = 2$ of Theorem 9.34.8. A cell 4 answer there would answer Question 9.8.26 (Remark 9.39.10). Corollary 9.61.12, part 1, puts these fields in cell 3, so they do not answer Question 9.8.26; the type of $z$ over $U$ itself stays open.
3. Whether pure Type I occurs, and (HR-R) for the fields of pure Type I with no hypothesis.
4. (TERM) on cell 4, and (SEP), with the open parts named in Remark 9.24.35. Theorem 9.51.5, part 2, applied at the T5 field of a pair of $(\mathrm O)_G$, shows that kind (K4a) needs a failure of (TERM) or (SEP) on $\tau = 1$ (Theorem 9.74.10, part 2).
5. (MS1)$_p$ and (LV). Whether (O2) is empty (Question 9.11.18).
6. (HR-R) in the cell $\lambda_1 = \lambda_2 = \infty$ beyond Proposition 3.60.17, part 2. These data have $\tau = 0$, and they never come from data of T5-R (Lemma 9.51.4). Theorem 9.99.13 closes this item: every finite immediate extension of $N_2$ lies in $\hat K_0$ and is henselian rational with $x$ kept.
7. An outside reading of Section 9.10, on which Theorems 9.51.2 and 9.51.5 and Proposition 9.51.11 rest.

### Exercises

1. In case (i) of Theorem 9.51.2, let $L/N_2$ be a dense step, that is $L \subseteq \hat N_2$. Show that $V = t_1$ satisfies part 2. *Hint:* $\hat N_2 = \hat F = L_{t_1}$ by Step 0 and Theorem 4.2.11, part 3.
2. Let $\tau(F) = 2$ in Lemma 9.51.4. Show that both new distances are finite, as Lemma 9.24.16 says. *Hint:* if $\operatorname{dist}(s_2, k(x, s_1)) = \infty$, then $F' \subseteq \operatorname{cl}(s_1)$.
3. In the proof of Theorem 9.51.9, show that $s_1 = \sum_{i \ge 0}m^{2^i}$ converges in $k[[u_1]]$ and that $s_1^2 + s_1 = m$. *Hint:* $\nu(m^{2^i}) = 2^i\nu(m)$, and in characteristic $2$ the square of a sum is the sum of the squares.
4. Let $c \in K_0^\times$ and $y \in \mathbb{M}_\Gamma$. Show that $\operatorname{dist}(cy, B) = \nu(c) + \operatorname{dist}(y, B)$. *Hint:* multiplication by $c$ is a bijection of $B$.
5. Show that a group $G$ is not the union of two proper subgroups $G_1$ and $G_2$. *Hint:* take $a \in G_1 \setminus G_2$ and $b \in G_2 \setminus G_1$, and ask where $a + b$ lies.
6. In the proof of Theorem 9.51.5, explain why the case where both distances of the new data are infinite does not occur, and why the proof needs (TERM) and (SEP) on data other than the given data. *Hint:* Lemma 9.51.4, part 3, and Proposition 9.24.31.

### What this section does not prove

1. It does not prove (TERM), (SEP) or (PURE), and it does not prove (HR-R) for the fields of pure Type I. Target T5-HR stays open.
2. It does not decide the cell of $F^\flat$ for any member of regime (A), and it gives no field of cell 4. Section 9.61 decides it for the members listed in Corollaries 9.61.4 and 9.61.12.
3. It does not prove that (O2) is empty, and it does not find a field of (O2). Proposition 9.51.14 is a reformulation of (LV).
4. It does not treat the data with $\lambda_1 = \lambda_2 = \infty$ beyond Proposition 3.60.17, part 2.
5. It does not give an outside reading of Section 9.10, and it gives no Lean proof.

### The next step

By Theorem 9.51.5, (TERM) and (SEP) are now the whole content of (HR-R), for every $\tau$, and (PURE) is no longer a separate target. The first target stays (SEP), as in Section 9.24. On the side of (O2), the test of (MS1) at the level $p$ should be made on fields with $\tau = 2$ (Proposition 9.51.13): among the known members these are those of Theorem 9.34.8. Their fields lie in cell 3 (Corollary 9.61.12, part 1), so the open step towards Question 9.8.26 is now the type of $Y$ over $K_0(z)$ for the other data in regime (A) with $\tau = 2$ (Corollary 9.61.15).

### Status

- Propositions 9.51.1, 9.51.11, 9.51.13 and 9.51.14, Theorems 9.51.2, 9.51.5 and 9.51.9, Corollaries 9.51.3, 9.51.8 and 9.51.12, Lemmas 9.51.4 and 9.51.7 and Remarks 9.51.6 and 9.51.10 are results of this project from the research notes on Question 3.60.46 and the class (O2). The referee report on those notes checked them and found no wrong result.
- The section applies every repair of the report: the transfer of Section 9.10 is stated (Proposition 9.51.1, with a pointer after Corollary 9.10.10); the context of Theorem 9.51.2 through Hypothesis 3.57.7 and Proposition 9.24.34, part 1(c); the place of the closure in Corollary 9.51.3; the hypothesis on all data with $\tau = 1$ in Theorem 9.51.5, and the update of Proposition 9.24.33 and Remark 9.24.35; the citations of Lemma 9.37.4 and Theorem 9.37.5, part 4, in Remark 9.51.6; the handbook citations in Theorem 9.51.9, and the update of Section 9.44; the citations, the shorter proof, the hypothesis $\operatorname{dist}(z, B) < \infty$, the name $x'$ and the members of Theorem 9.44.6 in Proposition 9.51.11 and Corollary 9.51.12; and the explicit step and the reading as a reformulation in Proposition 9.51.14.
- Theorems 9.51.2 and 9.51.5, Corollary 9.51.3 and Proposition 9.51.11 rest on Section 9.10, which has had no outside reading, and on Theorem 4.1.2 and Theorem 3.57.5. This is the main risk of the section.
- Left out, as the report asks or because they are partial: the corrections that concern the plan of the project and not the handbook; a general criterion for the centers $\mu Z$ with $p = 2$; a partial study of the type of $z$ over $U$ for Theorem 9.34.8, whose main question is open, with a heuristic remark on it; a remark on the plan graph about side 1 of (G2); and a test of the Frobenius levels on Theorem 9.34.8 that this section does not check. The parts of the notes that the report rejects are left out: that Section 9.41 confuses cell 4 with (O2), that a column of the plan says what an item feeds, and that every member of Section 9.34 has $\tau = 1$.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first one is that the étale exchange of Section 9.10 does not need $\hat F$: it works in the completion of any immediate field. So a condition on $F$, that $\hat F$ is the completion of one $K_0(u)$, controls all finite immediate extensions of $N_2$. This answers Question 3.60.46 and removes (PURE) from the case $\tau = 1$. The second one is that the two generators $Y$ and $t_2 = Y + z$ of a generalized Hahn datum are limits of the same pseudo Cauchy sequence of transcendental type, so Kaplansky's theorem turns distances over $U$ into distances over $B$, where the Artin-Schreier defect of Section 9.44 is known.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 2, through (K3) of Section 9.23, in Lemma 9.51.7.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2 in Lemma 9.10.7, in Proposition 9.51.1 and Theorem 9.51.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a finite extension of a complete field of rank one is complete, and henselizations in rank one lie in the completion.
