---
title: "(SEP) on cell 2: separable towers over a maximal first level"
nodes: []
sources: [ER2, Kuh10b, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## (SEP) on cell 2: separable towers over a maximal first level

The statement (SEP) of Definition 9.24.17, part 5, is the separable statement on cell 2 of Target T5-HR. Let the data be data of T5-R with $\lambda_1 < \infty$, and let $t_2$ have the transcendental approximation type over $N_1$. Then (SEP) asks that each finite, separable, immediate extension $L$ of $N_2$ in $\tilde\Omega$ is $h(k(x, t'_1, t'_2))$ for some $t'_1, t'_2 \in L$. Three results use it. Proposition 9.24.34, part 3, uses it on the data with $\tau = 2$. Theorem 9.51.5 uses it on the data with $\tau = 1$. Theorem 9.74.10 uses it for the kinds (K3) and (K4) of the class $(\mathrm O)_G$. Each of these proofs applies (SEP) to new data that the proof builds. So the hypothesis is always (SEP) on all data of a given $\tau$, not (SEP) for one field.

The first plan for (SEP) went through the dominant index at the second level (Question 9.6.11), the tame descent of Remark 9.6.8, and the obstructions of Question 9.6.18. Later sections answered or removed each of these. Remark 9.76.1 records that they are routes to (SEP) and not parts of it. So (SEP) needs a new reduction, and this section gives one.

The tools come from Sections 9.59 and 9.70. Section 9.59 looks for a first coordinate $s_1 \in N_2$ whose first level $E_{s_1} = h(k(x, s_1))$ is separable-algebraically maximal, and it proves a criterion for $N_2 = h(k(x, s_1, s))$ (Theorem 9.59.22). Section 9.70 shows that the tame base change keeps this maximality (Theorem 9.70.3). Theorem 9.76.3 extends the criterion from $N_2$ to every finite, separable, immediate $L \supseteq N_2$. Let $s_1$ have (FD) and (i), and let $N_2/E_{s_1}$ be separable. Then the statement (DEG-p) for the tower of $L$ gives $L = h(k(x, s_1, s))$. The first coordinate $s_1$ is the same for every $L$. Only the tower depends on $L$.

Corollary 9.76.4 treats the data whose first level $N_1$ is separable-algebraically maximal. There $s_1 = t_1$ works, and (SEP) reduces to (DEG-p) alone. Example 9.76.5 gives such data: the sharp data of a generalized Hahn datum over an algebraically maximal base. Corollary 9.76.6 collects the global consequences. (SEP) follows from a positive answer to Question 9.59.26 together with the existence of a first coordinate as in Theorem 9.76.3. For $\tau = 2$ the same two statements give (TERM)$_{\tau=2}$ too. For $\tau = 1$ we can only use the form (TERM)$_{(\mathrm O),\tau=1}$, because (TERM) and (TERM)$_{\tau=1}$ are false (Corollary 9.79.5).

The rest of the section is shorter. Lemma 9.76.7 proves Proposition 9.25.6 without its splitting hypothesis. Remarks 9.76.8 and 9.76.9 are heuristic. They explain where Kuhlmann's normal form breaks over our bases, and why the known hard steps live over first levels that are not maximal. Question 9.76.10 asks for a first coordinate with (i) on cell 2.

### Setting

We use the Setting of Section 9.59. So $k$ is algebraically closed of characteristic $p > 0$, and $(F, \nu, x, t_1, t_2)$ are data of Target T5 (Definition 9.1.1). We put $K_0 = k(x)$, $E = K_0(t_1)$, $\lambda_1 = \operatorname{dist}(t_1, K_0)$, $\lambda_2 = \operatorname{dist}(t_2, E)$, $N_1 = h(K_0(t_1))$ and $N_2 = h(F)$, all inside $\tilde\Omega$. For $z \in \tilde\Omega$ we put $E_z = h(k(x, z))$. The conditions (FD), (i) and (ii) on an element $s_1 \in N_2$ are those of the Setting of Section 9.59, and $N' = E_{s_1}$. Defect steps, classes, partners, t-coordinates and frames are as there. For $n_0 \ge 1$ prime to $p$, the elements $y = x^{1/n_0}$ and the group $\Gamma' = \bigoplus_i\mathbb{Z}\nu(y_i)$ are those of Proposition 9.6.7. We use the fact (HA): if $A \subseteq \tilde\Omega$ is a subfield and $\beta$ is algebraic over $A$, then $h(A)(\beta) = h(A(\beta))$.

T5-R and $\lambda_1$. The data are data of T5-R if $\lambda_2 < \infty$ (Definition 9.1.4). This does not give $\lambda_1 < \infty$: cell 1, with $\lambda_1 = \infty$, is allowed. The statement (SEP) has $\lambda_1 < \infty$ as an explicit hypothesis, and for $\lambda_1 = \infty$ it says nothing. So the data of (SEP) are the data of T5-R in cell 2 with $\lambda_1 < \infty$.

The global forms. As in Definition 9.24.17, (SEP) holds for $F$ if it holds for the given data, and (SEP) holds if it holds for all data of T5-R. (SEP)$_{\tau=1}$ is (SEP) for all data of T5-R with $\tau = 1$ (Definition 9.74.1, part 1). In the same way (SEP)$_{\tau=2}$ is (SEP) for all data of T5-R with $\tau = 2$.

The statement (S1). For data $F$ of Target T5 we write (S1)$_F$ for the statement: there is $s_1 \in N_2$, transcendental over $K_0$, with (FD) and (i), such that $N_2/E_{s_1}$ is separable.

Names. In this section (SEP) is always the statement of Definition 9.24.17, part 5. The exponent condition of the Setting of Section 9.33 has the same name (Remark 9.48.14). Where it appears we write "the (SEP) of Section 9.33". The obstructions of Question 9.6.18 are written (Ob0) to (Ob4), as in Section 9.59, to keep them apart from the classes (O), (O1) and (O2).

(TERM). The statements (TERM) and (TERM)$_{\tau=1}$ are false (Corollary 9.79.5), and so is (SLE$_w$) (Corollary 9.79.6). The witness is the field $F_{ex}$ of Theorem 9.71.8. It has $\tau = 1$, it lies in cell 4 (Corollary 9.79.3), and it is of pure Type I (Proposition 9.79.13, part 4). We use (TERM) only for a given field, and in the open forms (TERM)$_{\tau=2}$ and (TERM)$_{(\mathrm O),\tau=1}$ (Definition 9.79.8, part 1, and Definition 9.74.1, part 2).

### Part A. What (SEP) contains and where it is needed

**Remark 9.76.1 (three routes that are not parts of (SEP)).** An earlier form of Remark 9.24.35 said that (SEP) contains Question 9.6.11, the tame descent of Remark 9.6.8, and the obstructions (Ob0) to (Ob4). None of the three is a part of (SEP).

1. Question 9.6.11. It has a negative answer (Corollary 9.28.25, parts 1 and 2). In the data of Theorem 9.28.23 the step $\wp(\theta) = g$ is a defect step over $N_2$ of neither kind of Proposition 9.6.10. Yet $L = N_2(\theta)$ is $h(k(x, \theta, t_2))$ (Corollary 9.28.25, part 3). These data lie in cell 2 (Remark 9.59.11). So the conclusion of (SEP) holds for this $L$, while Question 9.6.11 fails for it. The question was a route to (SEP).
2. The obstructions. (Ob0) is resolved (Corollary 9.26.20). (Ob1) has a negative answer (Theorem 9.47.7). The conclusion that (Ob2) to (Ob4) aim at is false (Corollary 9.47.9). The descent that remains on this route is the partner exchange of Question 9.47.11, which is open.
3. The tame descent. Remark 9.6.8 notes that the base $N_1(y)$ loses the properties (B1) and (B2). Over a first level $E_{s_1}$ with (i), the tame base change keeps separable-algebraic maximality (Theorem 9.70.3). Proposition 9.50.13 then descends from $L(y)$ to $L$ as soon as $L(y) = E_{s_1}(y)(T)^h$ for some $T$. So over such a first level the tame descent is no obstruction. Over a first level without (i) the descents of Section 9.50 need extra hypotheses, for instance (G$^*$) in Theorem 9.50.10.

What is left of (SEP) is the subject of Theorem 9.76.3 and Corollary 9.76.6.

Status: a remark of this project from the sep research notes, checked by the referee report on them.

This statement is not in Lean.

The next proposition says which data really need (SEP), and how a single step at the top of the chain of Proposition 9.6.7 gives its conclusion.

**Proposition 9.76.2 (where (SEP) is needed).** Let the data be data of T5-R.

1. Let $\tau(F) = 1$, and let (C) hold for $F$. Then each finite immediate $L \supseteq N_2$ in $\tilde\Omega$, separable or not, is $h(k(x, z, s))$ for some $z, s \in L$. So the conclusion of (SEP) holds for $F$ with no hypothesis, and (SEP)$_{\tau=1}$ is equivalent to (SEP) for the data of T5-R with $\tau = 1$ and $\lambda_1 < \infty$, in cell 2, of pure Type I.
2. (SEP)$_{\tau=2}$ is the form of (SEP) that Proposition 9.24.34, part 3, uses. The data with $\tau = 2$ have $\lambda_1 < \infty$, so (SEP)$_{\tau=2}$ is (SEP) for the data of T5-R with $\tau = 2$ in cell 2.
3. Let $L \supseteq N_2$ be finite, separable and immediate, and take the chain $N_2(y) = L_0 \subseteq \dots \subseteq L_n = L(y)$ of Proposition 9.6.7, part 1, with $n \ge 1$. Assume that $[g_{n-1}]_{L_{n-1}}$ meets $\mathrm{Gen}_y(L_{n-1})$, and take $\theta'$ and $z$ as in Lemma 9.28.31, so that $L(y) = h(k(y, \theta', z))$.
   - If $n_0 = 1$, then $L = h(k(x, \theta', z))$.
   - If $z \in L$, the field $B = h(k(x, z))$ is separable-algebraically maximal, and $L/B$ is separable, then $L = h(k(x, z, V))$ for some $V \in L$.

Status: a result of this project from the sep research notes, checked by the referee report on them, with its repair R5: part 3 names the descent and its three hypotheses. Part 1 rests on Theorem 9.51.2, and so on Section 9.10, which has had no outside reading. Section 9.94 shows that the class of data in part 1 is empty, so (SEP)$_{\tau=1}$ holds (Corollary 9.94.11, part 3).

This statement is not in Lean.

*Proof.* (1) The data of T5-R have $m \ge 2$ (Theorem 9.2.4, part 2). For $\tau(F) = 1$, (C) holds exactly when $F$ is not of pure Type I, and then (HF) holds in case (iii) of Theorem 9.51.2. Part 3 of that theorem gives $L = h(k(x, z, s))$ for each finite immediate $L \supseteq N_2$. So (SEP) holds for each datum with $\tau = 1$ that is not of pure Type I, and (SEP)$_{\tau=1}$ needs only the others. The data with $\lambda_1 = \infty$ are outside the hypothesis of (SEP).

(2) Let $\tau(F) = 2$. Theorem 9.59.4, part 2, applied to $s_1 = t_1$, gives $\lambda_1 = \operatorname{dist}(t_1, K_0) < \infty$. The rest is the statement of Proposition 9.24.34, part 3.

(3) Since $L$ is separable over $N_2$, the field $L_s$ of Lemma 9.6.6 is $L$, and $L_n = L(y)$. If $n_0 = 1$, then $y = x$, and the claim is Proposition 9.49.16, part 2. In the second case, $z$ is transcendental over $K_0$, because $L(y)$ has transcendence degree $m + 2$ over $k$. By (HA) with $A = k(x, z)$ and $\beta = y$, and since $x \in k(y)$, we get $B(y) = h(k(x, z, y)) = h(k(y, z))$. So
$$L(y) = h(k(y, z, \theta')) = h(B(y)(\theta')) = B(y)(\theta')^h.$$
Proposition 9.50.13 with $c = z$ and $T = \theta' \in L(y)$ gives $V \in L$ with $L = h(k(x, z, V))$. $\square$

Part 3 is the descent at the top of the chain. Its weak point is the hypothesis that $h(k(x, z))$ is separable-algebraically maximal for the element $z$ that Lemma 9.28.31 produces. Theorem 9.76.3 avoids this. It fixes the first coordinate in advance and carries it through the whole tower.

### Part B. Separable towers over a maximal first level

**Theorem 9.76.3 (separable towers over a maximal first level).** Let the data be data of Target T5. Let $s_1 \in N_2$ be transcendental over $K_0$ with (FD) and (i), and let $N_2/N'$ be separable, where $N' = E_{s_1}$. Take $t \in \{t_1, t_2\}$ and $N'' = h(k(x, s_1, t))$ as in Proposition 9.59.14. Let $L \supseteq N_2$ be a finite, separable, immediate extension of $N_2$ in $\tilde\Omega$.

1. $L/N''$ is finite, separable and immediate.
2. There is $n_0 \ge 1$ prime to $p$ such that $L(y)$ is the top of a tower
$$N''(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = L(y)$$
of defect steps $L_{i+1} = L_i(\theta_i)$ with $\wp(\theta_i) = g_i \in L_i$. All the $L_i$ have the value group $\Gamma'$ and the residue field $k$. Moreover $L_0 = h(k(y, s_1, t))$, and $t$ is a t-element over $B = N'(y)$.
3. The field $B = N'(y) = h(k(y, s_1))$ is algebraically maximal.
4. Fix such a tower, and assume (DEG-p) for it, in the form of Theorem 9.59.22, part 2: for each $i$, if $L_i$ has a t-coordinate over $B$, then for some t-coordinate $W$ of $L_i$ over $B$ the class $[g_i]_{L_i}$ has a representative $a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$ and a $B$-point. By Proposition 9.70.9, part 1, this is the same as: $[g_i]_{L_i}$ contains a t-coordinate of $L_i$ over $B$. Then $L = h(k(x, s_1, s))$ for some $s \in L$. So the conclusion of (SEP) holds for $L$, with $t'_1 = s_1$, and T5-HR holds for $L$.

Status: a result of this project from the sep research notes, checked by the referee report on them, with its repair R2: the base is algebraically maximal by Corollary 9.70.4, the two forms of (DEG-p) agree by Proposition 9.70.9, and $\lambda_1 < \infty$ is a part of (FD), not a separate hypothesis. Part 4 is relative to Theorem 2.6.8 [ER2], through Proposition 9.50.13, and to Theorem 9.70.3, through Corollary 9.70.4. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.59.14, part 2, $N_2/N''$ is finite, separable and immediate. By hypothesis, so is $L/N_2$. Degrees multiply in the tower $N'' \subseteq N_2 \subseteq L$. A separable algebraic extension of a separable algebraic extension is separable algebraic. The three fields have the same value group $\Gamma$ and the same residue field $k$.

(2) This is the proof of Theorem 9.59.22, part 1, with the pair $(N'', N_2)$ replaced by $(N'', L)$. That proof is the proof of Proposition 9.6.7, part 1, and it uses four facts. The lower field is henselian with the residue field $k$. Each of its nonzero elements is $c_0x^e$ times a $1$-unit, because it is immediate over $K_0$. Its $1$-units have $n_0$-th roots in it, because it is henselian, $k$ is algebraically closed and $p \nmid n_0$. The upper field is finite, separable and immediate over it. The field $N''$ has the first three properties, and part 1 gives the fourth. So we get $n_0$ and the tower. Lemma 4.5.4 for $B_1 = N''$ and for $B_1 = L$ gives the value group $\Gamma'$ and the residue field $k$ at both ends. So each field of the tower has them, and each step is immediate. By (HA), $L_0 = N''(y) = h(k(x, s_1, t, y)) = h(k(y, s_1, t))$, and in the same way $N'(y) = h(k(y, s_1))$. By Proposition 9.59.14, part 1, $t$ is a t-element over $N'$. By Lemma 9.6.1, part 3, it stays a t-element over the algebraic extension $B = N'(y)$, with the same distance.

(3) This is Corollary 9.70.4, part 2, which rests on Theorem 9.70.3.

(4) We show by induction on $i$ that $L_i$ has a t-coordinate $W_i$ over $B$, so that $(B, L_i, W_i)$ is a frame over $k(y)$.

The base. Put $W_0 = t$. By (HA), $L_0 = h(k(y, s_1, t)) = h(B(t)) = B(t)^h$. The extension $L_0/B$ is immediate, and $t$ is a t-element over $B$ by part 2. So $(B, L_0, t)$ is a frame.

The step. Let $(B, L_i, W_i)$ be a frame. Then $L_i$ has a t-coordinate over $B$, and (DEG-p) gives a t-coordinate $W$ of $L_i$ over $B$ and a representative of degree $p$ form with a $B$-point. The triple $(B, L_i, W)$ is a frame. The field $L_i$ is henselian and immediate over $k(y)$, since $k(y)$ has the value group $\Gamma'$ and the residue field $k$. Proposition 9.59.20, part 2, read over $k(y)$ by its part 3, with $z = s_1$ and $E_z = h(k(y, s_1)) = B$, applies, because $B$ is algebraically maximal by part 3. It gives $\theta'_i$ with $\theta'_i - \theta_i \in L_i$ such that $(B, L_{i+1}, \theta'_i)$ is a frame. Put $W_{i+1} = \theta'_i$.

At the end, $L(y) = L_n = B(W_n)^h = N'(y)(W_n)^h$.

The descent. We apply Proposition 9.50.13 with $c = s_1$ and $T = W_n$. The field that Proposition 9.50.13 calls $B$ is $h(k(x, s_1)) = N'$ here. Its hypotheses hold.

- $L$ is a finite immediate extension of $N_2$, so it is as in Definition 9.1.5, and $s_1 \in N_2 \subseteq L$.
- $N'$ is separable-algebraically maximal by (i).
- $L/N'$ is separable: $N_2/N'$ is separable by hypothesis, $L/N_2$ is separable algebraic, and separability is transitive.
- $L(y) = N'(y)(W_n)^h$ with $W_n \in L(y)$.

So $L = h(k(x, s_1, V))$ for some $V \in L$. Put $s = V$. $\square$

Three comments on the theorem.

- For $L = N_2$ the theorem is Theorem 9.59.22, part 2, with Theorem 9.70.3 in the place of (AM-tame). The proof of Theorem 9.59.22 makes the descent by hand through Proposition 9.59.14, parts 3 and 4. Proposition 9.50.13 is the same argument in a general form.
- One first coordinate serves every $L$. The tower, and so the hypothesis (DEG-p), depends on $L$. Theorem 9.76.3 uses (DEG-p) only at the given data. So each result that gives (DEG-p) for the towers at some data also gives the conclusion of (SEP) there; see also Question 9.75.19.
- The conclusion fixes the first level at $s_1$. This is more than (SEP) asks. For $L = N_2$ it is the condition (ii), which is a form of (SEP) with the first level fixed (Remark 9.59.15).

The theorem does not look at the cell. On cell 4 with $L = N_2$ it is the input of Theorem 9.70.15, which turns (ii) into a henselian good pair. This link between (SEP) and (TERM) is the reason for Corollary 9.76.6.

**Corollary 9.76.4 (data with a maximal first level).** Let the data be data of T5-R with $\lambda_1 < \infty$, and let $N_1 = h(k(x, t_1))$ be separable-algebraically maximal.

1. $N_1$ is algebraically maximal. The element $t_2$ has the transcendental approximation type over $N_1$ and over $E$, so the data lie in cell 2. In particular the hypothesis of (TERM) fails for $F$.
2. $s_1 = t_1$ satisfies (FD) and (i), and $N_2/N_1$ is separable.
3. Let $L \supseteq N_2$ be finite, separable and immediate. If (DEG-p) holds for a tower of Theorem 9.76.3, part 2, for $L$ with $s_1 = t_1$, then $L = h(k(x, t_1, s))$ for some $s \in L$.
4. If Question 9.59.26 has a positive answer, then (SEP) holds for $F$, with $t'_1 = t_1$ for every $L$.

If $\lambda_1 = \infty$, then (SEP) for $F$ says nothing. So the hypothesis $\lambda_1 < \infty$ costs nothing.

Status: a result of this project from the sep research notes, checked by the referee report on them, with its repair R3: the hypothesis $\lambda_1 < \infty$ is stated, because T5-R allows $\lambda_1 = \infty$. Parts 3 and 4 are relative as Theorem 9.76.3 is.

This statement is not in Lean.

*Proof.* (1) The element $t_1$ is transcendental over $K_0$, and $\operatorname{dist}(t_1, K_0) = \lambda_1 < \infty$. So Corollary 9.59.5, part 2, with $s_1 = t_1$ and $E_{t_1} = N_1$, shows that $N_1$ is algebraically maximal. The element $t_2$ is transcendental over $E$, and $N_1$ is algebraic over $E$, so $t_2$ is transcendental over $N_1$. The extension $N_1(t_2)/N_1$ is immediate, because $N_2$ is immediate over $K_0$. By Lemma 9.59.3, $t_2$ is good over $N_1$. By Lemma 9.24.15, $\operatorname{dist}(t_2, N_1) = \lambda_2 < \infty$, so $t_2$ is not dense over $N_1$. Hence its type over $N_1$ is transcendental, and by Lemma 9.24.15 so is its type over $E$. This is cell 2. The hypothesis of (TERM) asks for the algebraic type, so it fails.

(2) (FD) for $s_1 = t_1$. We have $\lambda_1 < \infty$ and $\operatorname{dist}(t_1, K_0) = \lambda_1$. The only element of $\{t_1, t_2\}$ that is transcendental over $k(x, t_1) = E$ is $t_2$, and $\operatorname{dist}(t_2, E) = \lambda_2 < \infty$. Condition (i) for $t_1$ is the hypothesis, since $E_{t_1} = N_1$. Separability: $N_1(t_2)/N_1$ is purely transcendental, hence separable. We have $F \subseteq N_1(t_2) \subseteq N_2 = h(F)$, so $N_2$ is the henselization of $N_1(t_2)$. A henselization is separable algebraic. So $N_2/N_1$ is separable.

(3) This is Theorem 9.76.3, part 4, with $s_1 = t_1$.

(4) By part 1 the hypothesis of (SEP) holds for $F$. Let $L$ be as in part 3, and fix a tower of Theorem 9.76.3, part 2, with $s_1 = t_1$. By Theorem 9.76.3, part 3, the base $B = N_1(y) = h(k(y, t_1))$ is algebraically maximal. So Question 9.59.26 applies to $B$. Follow the induction of the proof of Theorem 9.76.3, part 4. At step $i$ the frame $(B, L_i, W_i)$ is given, and a positive answer gives a representative of degree $p$ form with a $B$-point in some frame $(B, L_i, W')$. This is (DEG-p) at step $i$. So (DEG-p) holds for the tower, and part 3 gives $L = h(k(x, t_1, s))$. $\square$

**Example 9.76.5 (the sharp data of a generalized Hahn datum).** Let $(Y, z)$ be a generalized Hahn datum (Definition 9.37.1), with the sharp field $F^\sharp = K_0(Y, z)$, its data $(x, Y, z)$, and the flat field $F^\flat$. Take $\tilde\Omega$ inside $\mathbb{M}_\Gamma$, as in Example 9.48.11, part 1. Assume that $h(K_0(Y))$ is algebraically maximal. Two cases of this are known.

- (a) $Y$ is a Hahn base whose exponents satisfy (H1'), (H2) and the (SEP) of Section 9.33, for example the series E5 of Example 9.33.38 (Corollary 9.41.5, part 3).
- (b) The coefficients of $Y$ satisfy (GEN), and $|R| \ge 2$ (Corollary 9.57.5, part 1). This case does not need the (SEP) of Section 9.33.

Assume moreover that $(x, Y, z)$ are data of T5-R, that is, $\operatorname{dist}(z, K_0(Y)) < \infty$. By Theorem 9.37.5, part 4, this holds when $\tau(F^\sharp) = 2$. Then:

1. For the sharp data, $\lambda_1 = \operatorname{dist}(Y, K_0) = \lambda \le 0$ (Theorem 9.37.5, part 4), and $N_1 = h(K_0(Y))$ is algebraically maximal. So Corollary 9.76.4 applies. The sharp data lie in cell 2. For each finite, separable, immediate $L \supseteq N_2$, (DEG-p) on a tower of $L$ gives $L = h(k(x, Y, s))$, and a positive answer to Question 9.59.26 gives (SEP) for $F^\sharp$.
2. $N_2 = h(F^\sharp) = h(F^\flat)$ (Theorem 9.37.5, part 2). So part 1 is also a statement on the finite, separable, immediate extensions of $(F^\flat)^h$. In cases (a) and (b) the flat field lies in cell 3 (Corollary 9.41.5, part 5, and Corollary 9.57.5, part 2), so (SEP) for $F^\flat$ says nothing. The conclusion for $L$ still holds, because it depends only on $L$.
3. For $L = N_2$ no hypothesis is needed. The element $z$ is transcendental over $h(K_0(Y))$, and $h(K_0(Y))(z)$ is immediate over it, so $z$ is good over $h(K_0(Y))$ by Lemma 9.59.3. So $(Y, z)$ is a henselian good pair of $N_2$. Condition (i) holds for $Y$, and (ii) holds with $s = z$. For E5 this is Example 9.48.11, part 1, and Example 9.59.29, part 1.

We do not show that such $z$ exists, for a given $Y$ as in (a) or (b). So we do not know whether this example has an instance with $\operatorname{dist}(z, K_0(Y)) < \infty$. Remark 9.82.10 gives such instances when $k$ has infinite transcendence degree over the field $k_Y$ generated by the coefficients of $Y$. For a given $k$ the question stays open.

Status: an example of this project from the sep research notes, in the form of the repair R4 of the referee report on them. The notes used the flat data and the good pair $(t_2, t_1)$ of Corollary 9.41.5, part 5. That pair has the first coordinate $Y + z$ and not $Y$. The report replaced the flat data by the sharp data. It did not check the existence of $z$.

This statement is not in Lean.

### Part C. The reduction of (SEP), and what it gives for (TERM)

**Corollary 9.76.6 (the reduction of (SEP)).**

1. Let $F$ be a datum of T5-R in cell 2 with $\lambda_1 < \infty$. If (S1)$_F$ holds and Question 9.59.26 has a positive answer, then (SEP) holds for $F$.
2. ($\tau = 2$.) Assume that Question 9.59.26 has a positive answer, and that (S1)$_F$ holds for each datum $F$ of T5-R with $\tau(F) = 2$ in cell 2 or in cell 4. For these data (FD) holds for every $s_1 \in N_2$ that is transcendental over $K_0$. So (S1)$_F$ asks only for such an $s_1$ with (i) and $N_2/E_{s_1}$ separable. Then (SEP)$_{\tau=2}$ and (TERM)$_{\tau=2}$ hold. Hence (HR-R) holds for each datum of T5-R with $\tau = 2$ (Proposition 9.24.34, part 3), and (O2) is empty (Proposition 9.79.9, part 2).
3. ($\tau = 1$, the separable statement.) Assume that Question 9.59.26 has a positive answer, and that (S1)$_F$ holds for each datum $F$ of T5-R with $\tau(F) = 1$ and $\lambda_1 < \infty$, in cell 2, of pure Type I. Then (SEP)$_{\tau=1}$ holds.
4. ($\tau = 1$, on (O).) Assume that Question 9.59.26 has a positive answer, and that (S1)$_F$ holds for each field $F$ of (O) with $\tau(F) = 1$. Then (TERM)$_{(\mathrm O),\tau=1}$ holds. Hence:
   - kind (K4b) is empty (Theorem 9.74.10, part 4), and case (a) of Theorem 9.74.8, part 3, does not occur (Theorem 9.74.8, part 4, second item);
   - M($F_{ex}$) holds (Corollary 9.79.5, part 3), so $F_{ex}$ does not lie in (O) (Corollary 9.71.11, part 3);
   - if the hypothesis of part 2 holds too, then (TERM)$'$ of Definition 9.79.8 holds, and with (EX-O) the class (O) is empty and T5-R holds (Proposition 9.79.9, part 3).

Status: a result of this project from the sep research notes, checked by the referee report on them, with its repair R6 in part 2: $s_1$ is transcendental over $K_0$, which Theorem 9.59.4 needs. Part 4 is not the form of the notes. The notes derived (TERM) on all data of T5-R with $\tau = 1$, and the repairs R7 and R8 of the report keep (TERM) on the data of pure Type I with $\tau = 1$. Both forms are refuted by $F_{ex}$, which is of pure Type I, lies in cell 4, and has no henselian good pair (Corollaries 9.79.3 and 9.79.5). So part 4 is restricted to (O) and stated with (TERM)$_{(\mathrm O),\tau=1}$. All parts are relative as Theorem 9.76.3 is. Section 9.94 shows that the conclusion of part 3 holds with no hypothesis, and that the conclusion of part 4 says that (O) has no field with $\tau = 1$ (Corollary 9.94.9, part 2, and Corollary 9.94.11, part 3).

This statement is not in Lean.

*Proof.* (1) The data lie in cell 2 with $\lambda_1 < \infty$, so the hypothesis of (SEP) holds. Let $s_1$ be as in (S1)$_F$, and let $L \supseteq N_2$ be finite, separable and immediate. Fix a tower of Theorem 9.76.3, part 2. Its base $B = h(k(y, s_1))$ is algebraically maximal (Theorem 9.76.3, part 3), so Question 9.59.26 applies to $B$. As in the proof of Corollary 9.76.4, part 4, a positive answer gives (DEG-p) at each step of the induction of Theorem 9.76.3, part 4. So $L = h(k(x, s_1, s))$ for some $s \in L$.

(2) Let $\tau(F) = 2$. By Theorem 9.59.4, part 2, applied to $s_1$ and to $t_1$, we have $\lambda_1 < \infty$, and each $s_1 \in N_2$ transcendental over $K_0$ satisfies (FD). (SEP)$_{\tau=2}$ follows from part 1. For (TERM)$_{\tau=2}$, let $F$ satisfy the hypothesis of (TERM). Then $F$ lies in cell 3 or in cell 4 (Proposition 9.24.18, part 1). In cell 3 the conclusion of (TERM) holds (Proposition 9.24.18, part 2). In cell 4, let $s_1$ be as in (S1)$_F$, and take a tower of Theorem 9.59.22, part 1. Its base is algebraically maximal (Corollary 9.70.4, part 2), and a positive answer to Question 9.59.26 gives (DEG-p) for it, as in part 1. Theorem 9.70.15 gives (TERM) for $F$. The last two claims are Proposition 9.24.34, part 3, and Proposition 9.79.9, part 2.

(3) Let $F$ be a datum of T5-R with $\tau(F) = 1$ and $\lambda_1 < \infty$, in cell 2. If $F$ is of pure Type I, part 1 gives (SEP) for $F$. If not, Proposition 9.76.2, part 1, gives the conclusion of (SEP) for $F$.

(4) A field of (O) is a datum of T5-R in cell 4 (Definition 9.10.15), so it has $\lambda_1 < \infty$ (Section 9.1). Let $F$ lie in (O) with $\tau(F) = 1$, and let $s_1$ be as in (S1)$_F$. As in part 2, Theorem 9.70.15 gives (TERM) for $F$. This is (TERM)$_{(\mathrm O),\tau=1}$. The first item is Theorem 9.74.10, part 4, and Theorem 9.74.8, part 4. The second item is Corollary 9.79.5, part 3, with Corollary 9.71.11, part 3. For the third item, part 2 gives (TERM)$_{\tau=2}$, so (TERM)$'$ holds (Definition 9.79.8, part 2), and Proposition 9.79.9, part 3, applies. $\square$

The hypothesis of part 4 is restricted to the fields of (O). Without this restriction it fails at the field $F_{ex}$ of Theorem 9.71.8. Here is the check. The field $F_{ex}$ is a datum of T5-R with $\tau = 1$ (Theorem 9.71.8, parts 4 and 6), it lies in cell 4 (Corollary 9.79.3), and it is of pure Type I. By Theorem 9.70.15, (S1)$_{F_{ex}}$ together with a positive answer to Question 9.59.26 would give a henselian good pair of $F_{ex}^h$, as in the proof of part 2. By Corollary 9.79.3 there is none. So (S1)$_{F_{ex}}$ and a positive answer to Question 9.59.26 cannot both hold. The natural candidates fail at once: neither $t_1$ nor $t_2$ satisfies (i) at $F_{ex}$, because $h(E)$ and $h(K_0(t_2))$ have proper separable immediate extensions (Theorem 9.71.8, part 1, Theorem 9.71.9, part 2, and Remark 9.79.26, part 3). This section does not decide which of the two hypotheses fails at $F_{ex}$.

On (O) itself the hypothesis is not known to hold either. No element with (i) is known on any field of (O) (Remark 9.70.17, part 2). At a field of (O) with $\tau = 1$, a proof of (TERM) through Theorem 9.70.15 would exhibit a failure of exchange (Remark 9.70.17, part 4, and Proposition 9.70.16). And part 4 implies M($F_{ex}$), which is open. So part 4 is a reduction of (TERM)$_{(\mathrm O),\tau=1}$ to two named statements, not evidence for it.

Part 4 does not give (TERM)$_{\tau=1}$, which is false, and it does not give (HR-R)$_{\tau=1}$. The reduction of (HR-R)$_{\tau=1}$ in Theorem 9.51.5 applies (TERM) to new data with $\tau = 1$, not only to the fields of (O), so its hypothesis is false (Remark 9.79.10). For the same reason Corollary 9.76.6 does not empty kind (K4a) of Theorem 9.74.10 or kind (K3) of Theorem 9.74.8.

### Part D. Dependent steps

Proposition 9.25.6 attaches an immediate purely inseparable extension to each dependent Artin-Schreier defect. It assumes that each polynomial of degree less than $p$ over the base splits. Its parts 1 and 2 do not use this, and its part 3 uses it through Kaplansky's lemmas. Over a field of rank one with an algebraically closed residue field, part 3 has a short proof without it.

**Lemma 9.76.7 (a dependent step has an immediate inseparable partner).** Let $L$ be a henselian field of rank one with the residue field $k$. Let $L(\theta)/L$ be an immediate Artin-Schreier extension of degree $p$, with $\wp(\theta) = a$, that is dependent: $d = \operatorname{dist}(\theta, L) < 0$. Then there are $c \in L$ and $\eta \in L^{1/p} \setminus L$ with $\eta^p = a - \wp(c)$, such that:

1. $\nu(\theta - c - \eta) > d$;
2. $\operatorname{dist}(\eta, L) = d$, and the supremum is not attained;
3. $L(\eta)/L$ is an immediate purely inseparable extension of degree $p$.

So Proposition 9.25.6 holds without its splitting hypothesis.

Status: a result of this project from the sep research notes, checked by the referee report on them, which found it correct. The construction is that of the proof of [Kuh10b, Proposition 4.2]. The proof of part 3 has not had an outside reading.

This statement is not in Lean.

*Proof.* Parts 1 and 2 are parts 1 and 2 of Proposition 9.25.6, with the same proof. That proof uses only $d < 0$ and Lemma 9.25.2, part 4, and not the splitting hypothesis. In particular $\eta \notin L$ and $\eta^p \in L$, so $L(\eta)/L$ is purely inseparable of degree $p$, and $\nu$ has a unique extension to $L(\eta)$.

Let $e$ be the ramification index and $f$ the residue degree of $L(\eta)/L$. For each $w \in L(\eta)$ we have $w^p \in L$. So the residue field of $L(\eta)$ is purely inseparable over $k$, and $f = 1$, because $k$ is algebraically closed. Also $p\nu(w) \in \nu(L^\times)$ for each $w \ne 0$, so the index $e$ is a power of $p$. Since $ef \le p$, we get $e \in \{1, p\}$.

Suppose that $e = p$. Choose $\pi \in L(\eta)$ with $\nu(\pi) \notin \nu(L^\times)$. Then $\nu(\pi)$ generates the group $\nu(L(\eta)^\times)/\nu(L^\times)$ of order $p$. Let $b_0, \dots, b_{p-1} \in L$, not all $0$. The values $\nu(b_j\pi^j)$ with $b_j \ne 0$ lie in distinct cosets of $\nu(L^\times)$, so they are distinct, and
$$\nu\Big(\sum_jb_j\pi^j\Big) = \min_j\nu(b_j\pi^j).$$
So $1, \pi, \dots, \pi^{p-1}$ is a basis of $L(\eta)$ over $L$. Write $\eta = \sum_jb_j\pi^j$, and put $\mu = \min_{j \ge 1}\nu(b_j\pi^j)$. Then $\mu = \nu(\eta - b_0) < \infty$, since $\eta \notin L$. For each $c' \in L$,
$$\nu(\eta - c') = \min(\nu(b_0 - c'), \mu) \le \mu = \nu(\eta - b_0).$$
So $\operatorname{dist}(\eta, L)$ is attained at $b_0$. This contradicts part 2. Hence $e = 1$, and $L(\eta)/L$ is immediate. $\square$

Lemma 9.76.7 applies to each field $L_i$ of a tower of Theorem 9.76.3. If the step $\wp(\theta_i) = g_i$ is dependent, then its class $[g_i]_{L_i}$ contains the $p$-th power $\eta^p$ of an element $\eta$ with $L_i(\eta)/L_i$ immediate and purely inseparable. This is the dependent half of Kuhlmann's classification [Kuh10b, Section 4]. Remark 9.76.8 explains why it does not decide (DEG-p).

### Part E. Heuristics

**Remark 9.76.8 (the Artin-Schreier induction and Kuhlmann's normal form).**

1. The induction. An induction on the Artin-Schreier steps after a tame base change is the induction of the proof of Theorem 9.76.3, part 4. The tame base change is $y = x^{1/n_0}$ of Proposition 9.6.7. Over a first level with (i), the base $B$ stays algebraically maximal (Corollary 9.70.4), and the descent from $L(y)$ to $L$ is Proposition 9.50.13. So the only open step is (DEG-p): at each step the class $[g_i]_{L_i}$ must contain a t-coordinate of $L_i$ over $B$ (Proposition 9.70.9).
2. The normal form. Over a tame base, Kuhlmann puts an Artin-Schreier generator in a normal form (Lemma 2.6.10). He removes a term $aW^{jp}$ with the substitution $\theta \mapsto \theta - a^{1/p}W^j$. This needs $a^{1/p}$ in the base. So Lemma 2.6.10 gives $K' = K$ only for a perfect or separably tame base $K$. The base $B$ is never perfect: its value group $\Gamma'$ is not $p$-divisible. This is the step K3 of Remark 9.59.16. A term $aW^{jp}$ with $j \ge 2$ and $a \notin B^p$ cannot be removed in this way. We expect this to be the main way in which (DEG-p) can fail.
3. Kuhlmann's example. Theorem 2.6.22 has a function field with the equation $x_0^p - x_0 = x - tx_1^p$. This is the shape of the step $g = t_1 + \kappa_0t_2^p$ of Theorem 9.28.23. There henselian rationality holds only with a new first coordinate: $L = h(k(x, \theta, t_2))$ (Corollary 9.28.25, part 3).
4. Dependent and independent steps. Over a field with (P$\infty$) each immediate Artin-Schreier extension has the distance $0$ (Lemma 9.70.1), so it is independent. The base $B$ is algebraically maximal, so it has no immediate Artin-Schreier extension at all. The defects live over the fields $L_i$, which are not maximal. A dependent step has the partner of Lemma 9.76.7 in its class. An independent step has the distance $0$ (Definition 9.25.3). This dichotomy is relative to $L_i$, while (DEG-p) is relative to $B$. We know no implication in either direction between "step $i$ is dependent" and (DEG-p) at step $i$. So Kuhlmann's classification alone does not decide (DEG-p).

Status: a heuristic of this project from the sep research notes. The referee report on them checked it as a heuristic. No later statement uses it.

This statement is not in Lean.

**Remark 9.76.9 (the hard steps live over first levels that are not maximal).** The known separable defect steps over $N_2$ that are not of the kinds of Proposition 9.6.10 live over a first level that is not maximal. In the data of Theorem 9.28.23, $N_1$ has the defect step $\wp(\theta_1) = t_1$, so $t_1$ fails (i) (Remark 9.59.11). Over a maximal first level the situation changes. By Proposition 9.59.17, the class of a defect step over a field that is immediate over $N'$ never meets $N'$. This removes the device of Proposition 9.6.10, part 1, which moves the class into $N_1$. Over a first level without (i), Theorem 9.76.3 has no base. So we expect that (SEP) at the data of Theorem 9.28.23, and at similar data, needs (S1) with a first coordinate other than $t_1$. For the step of Theorem 9.28.23 the generators that work for $L = N_2(\theta)$ are $(\theta, t_2)$, with the first coordinate $\theta \notin N_2$. Whether these data have some $s_1 \in N_2$ with (i) is open. Example 9.59.29, part 3, records the same question for the first coordinate $\theta$ of Example 9.6.19. On the known data, (i) holds only where cell 4 does not occur (Remark 9.59.11).

Status: a heuristic of this project from the sep research notes. The referee report on them checked it as a heuristic.

This statement is not in Lean.

**Question 9.76.10 ((S1) on cell 2).** Let the data be data of T5-R in cell 2 with $\lambda_1 < \infty$. Is there $s_1 \in N_2$, transcendental over $K_0$, with (FD) and (i), such that $N_2/E_{s_1}$ is separable?

Status: open. A question of this project from the sep research notes, checked by the referee report on them. It is the analogue on cell 2 of Question 9.59.28. If $N_1$ is separable-algebraically maximal, then $s_1 = t_1$ works (Corollary 9.76.4). If $\tau = 2$, then (FD) holds for each $s_1$ (Theorem 9.59.4, part 2). A positive answer on the data with $\tau = 1$ of pure Type I, with a positive answer to Question 9.59.26, gives (SEP)$_{\tau=1}$ (Corollary 9.76.6, part 3).

This statement is not in Lean.

### What stays open

1. Question 9.59.26 ((DEG-p$\forall$)), equivalently (PART$\forall$) (Proposition 9.70.9). For each class it is equivalent to positive answers to Questions 9.70.11 and 9.70.12.
2. Question 9.76.10, and its form on cell 4, Question 9.59.28.
3. (SEP) at the data with no $s_1$ as in (S1). There the routes are those of Remark 9.76.1: the form (b) of Theorem 9.28.27, Question 9.47.11, and the open items of Remark 9.49.18.
4. Whether (DEG-p) for one tower is necessary for $L = h(k(x, s_1, s))$. Theorem 9.76.3 gives only a sufficient condition. We do not know whether the intermediate fields $L_i$ have a t-coordinate over $B$ when $L$ has the first coordinate $s_1$.
5. (S1) on the fields of (O) with $\tau = 1$, which Corollary 9.76.6, part 4, asks for. With a positive answer to Question 9.59.26 it implies M($F_{ex}$).
6. (TERM)$_{\tau=2}$ and (TERM)$_{(\mathrm O),\tau=1}$ (Definition 9.79.8), and (HR-R) on the fields of pure Type I with $\tau = 1$.
7. Whether (S1)$_{F_{ex}}$ fails or Question 9.59.26 has a negative answer. By Corollary 9.76.6 and the paragraph after it, at least one of the two holds.

### Exercises

1. In Corollary 9.76.4, check (FD) for $s_1 = t_1$ directly from the definition. *Hint:* $k(x, t_1) = E$, so the distance of $t_2$ over $k(x, t_1)$ is $\lambda_2$.
2. Let $z \in \tilde\Omega$ be transcendental over $K_0$. Show that $h(k(y, z)) = h(k(x, z))(y)$. *Hint:* use (HA) with $A = k(x, z)$ and $\beta = y$, and note that $x \in k(y)$.
3. Prove the case $e = p$ of Lemma 9.76.7 for $p = 2$ by hand. Write $\eta = b_0 + b_1\pi$ and show that $\nu(\eta - c') \le \nu(b_1\pi)$ for each $c' \in L$. *Hint:* $\nu(b_0 - c')$ and $\nu(b_1\pi)$ lie in different cosets of $\nu(L^\times)$.
4. Let $\lambda_1 = \infty$. Show that (SEP) for $F$ says nothing. Which step of the proof of Corollary 9.76.4 needs $\lambda_1 < \infty$? *Hint:* Definition 9.24.17, part 5, and the hypothesis of Corollary 9.59.5.
5. Show that at $F_{ex}$ neither $t_1$ nor $t_2$ satisfies (i). *Hint:* $K^{(1)}/K^{(0)}$ in Theorem 9.71.8, part 1, and $N(U)(r_2)/N(U)$ in Theorem 9.71.9, part 2.
6. In Corollary 9.76.4, show that $N_2 = h(N_1(t_2))$ and that $N_2/N_1$ is separable. *Hint:* $F \subseteq N_1(t_2) \subseteq N_2$, and a henselization is separable algebraic.
7. Show that no datum lies in both cell 2 and cell 4. Conclude that $F_{ex}$ is not among the data of Corollary 9.76.6, part 3. *Hint:* compare the approximation types of $t_2$ over $E$ in the two cells (Section 9.1).

### What this section does not prove

1. It does not prove (SEP), (SEP)$_{\tau=1}$ or (SEP)$_{\tau=2}$. It reduces them to Question 9.59.26 and to (S1).
2. It does not prove (S1) on any datum outside the case of Corollary 9.76.4, and it does not decide Question 9.76.10.
3. It does not show that Example 9.76.5 has an instance: the existence of $z$ with $\operatorname{dist}(z, K_0(Y)) < \infty$ for an algebraically maximal $h(K_0(Y))$ is not proved here.
4. It does not give (TERM)$_{\tau=1}$, which is false, or (HR-R)$_{\tau=1}$, and it does not empty kind (K3) or kind (K4a).
5. It does not decide which of (S1)$_{F_{ex}}$ and a positive answer to Question 9.59.26 fails.

### The next step

After this section, Question 9.59.26 is the common open input of (SEP), of (TERM)$_{\tau=2}$ and of (TERM)$_{(\mathrm O),\tau=1}$. Its form for one class is Questions 9.70.11 and 9.70.12. The concrete test case is the sharp data of Example 9.76.5. There the base $h(k(y, Y))$ is algebraically maximal, and its elements are explicit Hahn series. The next step is to show that such data exist with $\operatorname{dist}(z, K_0(Y)) < \infty$, and then to test the classes of the tame tower of a separable extension of $N_2$ against the shape $x_0^p - x_0 = x - tx_1^p$ of Theorem 2.6.22. A failure of (DEG-p) there would be a term $aW^{jp}$ with $a \notin B^p$ that survives every change of t-coordinate (Remark 9.76.8, part 2).

### Status

- Remark 9.76.1, Proposition 9.76.2, Theorem 9.76.3, Corollaries 9.76.4 and 9.76.6, Example 9.76.5, Lemma 9.76.7, Remarks 9.76.8 and 9.76.9 and Question 9.76.10 come from the sep research notes. The referee report on these notes checked them. We apply its repairs R1 (the Setting states $\lambda_1 < \infty$ as a hypothesis of (SEP)), R2 (Theorem 9.76.3), R3 (Corollary 9.76.4), R4 (Example 9.76.5), R5 (Proposition 9.76.2, part 3), R6 (Corollary 9.76.6, part 2) and R9 (Remark 9.59.11 and Example 9.59.29, part 1, now say "the (SEP) of Section 9.33").
- The repairs R7 and R8 are superseded. They were written before Section 9.79, and both forms of R7 keep (TERM) on data of pure Type I with $\tau = 1$, which $F_{ex}$ refutes. Corollary 9.76.6, part 4, uses (TERM)$_{(\mathrm O),\tau=1}$ on (O) instead.
- Left out: the renaming of the exponent condition of Section 9.33 that the notes propose, since Remark 9.48.14 keeps both names; the form of the notes' Corollary C, part 4, that derives (TERM) on all data with $\tau = 1$; the sketch in the referee report of the existence of $z$ in Example 9.76.5, which the report did not check; the criterion for one step of (DEG-p) and its three failure modes, which come from other research notes that are not in this handbook; and the claim of other research notes that (S1) fails at $F_{ex}$, which is not in this handbook either. Corollary 9.76.6 proves only that (S1)$_{F_{ex}}$ and a positive answer to Question 9.59.26 cannot both hold.
- No statement of this section is in Lean. The Lean plan has no statement for (SEP) alone. The statement `Singularity.T5Assembly.HenselianSkeleton` holds only because one of its premises, (TERM), is false (Remark 9.79.7, part 4), so this section gives it nothing.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. The criterion of Section 9.59 for $N_2$ works for every finite separable immediate extension $L$ of $N_2$. Its two inputs are the tame reduction of Proposition 9.6.7 and a descent over a separable-algebraically maximal first level, and neither of them sees the difference between $N_2$ and $L$. After Theorem 9.70.3, the only open input is (DEG-p). The same input gives (TERM) on cell 4 through Theorem 9.70.15, so (SEP) and (TERM) now share their open leaves. Section 9.79 shows that this shared reduction cannot hold on all data with $\tau = 1$.

- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Theorem 1.4, through Theorem 2.6.8 and Proposition 9.50.13, in Theorem 9.76.3; Lemma 4.2, through Lemma 2.6.10, in Remark 9.76.8.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Lemma 9.59.3, in Corollary 9.76.4 and Example 9.76.5.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: Section 4 and Proposition 4.2, the dependent defects, in Lemma 9.76.7 and Remark 9.76.8.
